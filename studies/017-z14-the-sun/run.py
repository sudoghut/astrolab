"""Zero-assumption Z14 · The Sun

From the daily total solar irradiance measured by SORCE TIM and TSIS-1 TIM, the Sun's angular radius (cited), the
Earth's mean distance and the Sun's GM earned in Z12, Z13's age bound, and laboratory laws of thermal radiation (K05)
and reaction energies (K06): the irradiance at the Earth's mean distance, the angular radius, a lower bound on the
disc's brightness and hence on the temperature of the layers the light leaves from, the radius, the isotropic-
equivalent luminosity, and the energy budget by elimination (method v1): how long chemistry could last, how much
matter would have to fall in, and what any remaining source must supply per kg. Every E or H premise is a named
disjunct of a certain entry or sits on a frontier entry.
Pre-registration: README sections 1-4 (2026-12-29).

Run with:      python -m astrolab run 017-z14-the-sun
Explore with:  python -m astrolab explore 017-z14-the-sun --tag <topic> --set KEY=VALUE
"""
import csv
import json
import math
import re
from pathlib import Path

import numpy as np

from astrolab import ledger as L

# Tunable knobs (AGENTS.md section 2). Read inside main() at call time.
PARAMS = {
    "k": 5,                     # multiple of sigma in every interval (framework C2)
    "floor_tsi": 5.0,           # delta_F, W m^-2 (README 4.4)
    "floor_alpha": 0.50,        # delta_alpha, arcsec (README 4.4)
    "t_lab": 933.473,           # K05: top of the tested domain of Planck's law, K (Al freezing point; amendment 1, README 4.8)
    "eps_chem": 1.0e9,          # K06 (a): upper bound on chemical energy per kg, J/kg
    "polytrope_n": 3.0,         # README 4.6, H: structure used only in the frontier comparison and X2
    "tsis_provisional": False,  # V1 admits TSIS-1 provisional days
    "median_days": 81,          # X1: running median window, days
}

SIGMA_SB = 5.670374419e-8       # W m^-2 K^-4, exact in the SI (from h, k, c)
ARCSEC = math.pi / (180 * 3600)
JYEAR = 365.25 * 86400.0
H2_CHEM = 4.478 * 1.602176634e-19 / (2.01588 * 1.66053906660e-27)   # J/kg, K06 (a): H2 atomization per mass
FUSION_FRAC = (4 * 1.00782503 - 4.00260325) / (4 * 1.00782503)     # K06 (b): 4 H -> He, mass fraction released
C_LIGHT = 299792458.0
G_LAB = (6.67430e-11, 0.00015e-11)                                  # CODATA 2018/2022, 1 sigma (K03; only via z12.sun_mass)

URLS = {
    "sorce": "https://lasp.colorado.edu/lisird/latis/dap/sorce_tsi_24hr_l3.csv",
    "tsis": "https://lasp.colorado.edu/lisird/latis/dap/tsis_tsi_24hr.csv",
    "radius_abs": "https://arxiv.org/abs/1512.08743",
}
# S2: cited angular radii at 1 AU, arcsec, with 1 sigma where stated (README 3)
RADII = [
    {"value": 959.01, "sigma": 0.02, "method": "CCD solar astrolabe, drift-scan timing, Rio de Janeiro 1999-2000",
     "source": "Penna et al. 2002, A&A 384, 650", "check": None},
    {"value": 959.63, "sigma": 0.0, "method": "heliometer (Auwers 1891)",
     "source": "Sigismondi et al., arXiv:1512.08743 (abstract)", "check": "959.63"},
    {"value": 959.94, "sigma": 0.0, "method": "eclipses and Venus transits (2015)",
     "source": "Sigismondi et al., arXiv:1512.08743 (abstract)", "check": "959.94"},
]
# Dialogue claims (README 2.4; never inputs)
MARONGIU = (959.0, 994.0)                       # arcsec at 1 AU, 18-26 GHz (A&A 684, A122)
NU_RATIO = (1.038, 0.069, 0.060)                # L(neutrino-inferred)/L(photon), +1 sigma, -1 sigma (JHEP 02 (2024) 064)
NU_PHOTON_FLUX = 8.4984e11 * 1.602176634e-13 * 1e4   # MeV cm^-2 s^-1 -> W m^-2
# X2: candidate records of the Sun's power (README 2.2), cited lengths
RECORDS = [
    {"name": "spacecraft radiometers (S1)", "name_zh": "航天器辐射计（S1）", "years": None,
     "needs": "nothing beyond S1 while it lasts", "needs_zh": "在其期间不需要 S1 之外的东西"},
    {"name": "ground-based pyrheliometry, Smithsonian, 1902-1962 (cited)", "name_zh": "地面日射测量，史密森学会，1902–1962（引用）",
     "years": 1962 - 1902, "needs": "its absolute scale (about 1 % from the spacecraft's); even bridged to 2026 across the gap "
                                    "1962-2003 it would span 124 years",
     "needs_zh": "其绝对刻度（与航天器的相差约 1 %）；即使跨过 1962–2003 年的空缺衔接到 2026 年，也只有 124 年"},
    {"name": "tree rings, continuous yearly chronology (cited, about 12 000 yr)", "name_zh": "树轮，连续的逐年年表（引用，约 12 000 年）",
     "years": 12000, "needs": "how much sunlight reached the trees: the Earth's distance then (E) and the air's transparency (H)",
     "needs_zh": "到达树木的阳光有多少：当时地球的距离（E）与大气的透明度（H）"},
]


def floor_to(x, step):
    return math.floor(x / step) * step


def ceil_to(x, step):
    return math.ceil(x / step) * step


def sig_floor(x, n=3):
    e = math.floor(math.log10(abs(x))) - (n - 1)
    return math.floor(x / 10 ** e) * 10 ** e


def sig_ceil(x, n=3):
    e = math.floor(math.log10(abs(x))) - (n - 1)
    return math.ceil(x / 10 ** e) * 10 ** e


def sci(x, n=3):
    e = math.floor(math.log10(abs(x)))
    return f"{x / 10 ** e:.{n - 1}f}e+{e:02d}" if e >= 0 else f"{x / 10 ** e:.{n - 1}f}e{e:03d}"


# ------------------------------------------------------------------------------------------------ data
def read_tsi(path, instrument, admit_provisional, counts=None):
    rows = []
    with open(path, encoding="utf-8") as fh:
        rd = csv.reader(fh)
        head = [h.split(" (")[0] for h in next(rd)]
        ix = {h: i for i, h in enumerate(head)}
        for r in rd:
            f = float(r[ix["tsi_1au"]])
            u = float(r[ix["measurement_uncertainty_1au"]])
            prov = int(float(r[ix["provisional_flag"]])) if "provisional_flag" in ix else 0
            if counts is not None:
                counts["raw"] = counts.get("raw", 0) + 1
                counts["provisional_raw"] = counts.get("provisional_raw", 0) + bool(prov)
            if f <= 0 or u <= 0:
                continue
            if prov and not admit_provisional:
                continue
            rows.append(dict(jd=float(r[ix["time"]]), f=f, u=u, f_true=float(r[ix["tsi_true_earth"]]),
                             instrument=instrument, provisional=prov))
    return rows


def f_interval(rows, k, floor):
    lo = min(r["f"] - k * r["u"] for r in rows) - floor
    hi = max(r["f"] + k * r["u"] for r in rows) + floor
    return lo, hi


def jd_to_year(jd):
    return 2000.0 + (jd - 2451545.0) / 365.25


# ------------------------------------------------------------------------------------------------ geometry
def disc_factor(alpha):
    """Cosine-weighted solid angle of a disc of angular radius alpha (README 4.2)."""
    return math.pi * math.sin(alpha) ** 2


def checks():
    from scipy.integrate import quad
    worst = 0.0
    for a in np.logspace(-3, 0, 25):
        num = quad(lambda t: 2 * math.pi * math.cos(t) * math.sin(t), 0, a, epsabs=0, epsrel=1e-13)[0]
        worst = max(worst, abs(num / disc_factor(a) - 1))
    # monotonicity on a grid (README 4.7; amendment 1 extends it to every output): lowering one input end moves each
    # output end built from it in the direction the interval arithmetic assumes
    mono = True
    for f in np.linspace(1340, 1380, 5):
        for a in np.linspace(950, 970, 5) * ARCSEC:
            for au in np.linspace(1.3e11, 1.6e11, 4):
                for gm in (1.0e20, 1.4e20):
                    for m in (1.5e30, 2.1e30):
                        out = interval_outputs(f, a, au, gm, m)
                        for name, sign, inp in (("I", -1, "f"), ("T", -1, "f"), ("R", -1, "au"), ("L", -1, "f"),
                                                ("L", -1, "au"), ("t_chem", +1, "f"), ("mdot", -1, "f"),
                                                ("mdot", +1, "gm"), ("t_chem", -1, "m"), ("e_spec", +1, "m"),
                                                ("I", +1, "a"), ("R", -1, "a")):
                            kw = dict(f=f, a=a, au=au, gm=gm, m=m)
                            kw[inp] = kw[inp] * (1 - 1e-3)
                            moved = interval_outputs(**kw)[name] - out[name]
                            mono &= bool((moved < 0) if sign < 0 else (moved > 0))
    return dict(disc_integral_max_rel_err=worst, disc_pass=bool(worst < 1e-9), monotone=bool(mono))


def interval_outputs(f, a, au, gm, m):
    """The formulas of S3-S7 and the frontier specific energy, as functions of one end of each input."""
    r_ = au * math.sin(a)
    l_ = 4 * math.pi * au ** 2 * f
    return dict(I=f / disc_factor(a), T=(f / (SIGMA_SB * math.sin(a) ** 2)) ** 0.25, R=r_, L=l_,
                t_chem=1e9 * m / l_, mdot=l_ * r_ / gm, e_spec=l_ * 1e15 / m)


# ------------------------------------------------------------------------------------------------ the 1 au reduction
def kepler_r(t, A, e, tau, P):
    M = 2 * np.pi * (t - tau) / P
    E = M.copy()
    for _ in range(30):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return A * (1 - e * np.cos(E))


def orbit_check(rows, e_bounds):
    """Amendment 1 (README 4.8): the provider's daily Earth-Sun distance, r/1 au = sqrt(tsi_1au / tsi_true_earth), against
    a fixed ellipse with the eccentricity Z12 earned (z12.earth_orbit). Phase and period are fitted; the largest relative
    difference over all days, at either end of Z12's eccentricity interval, is returned and widens S1."""
    from scipy.optimize import least_squares
    t = np.array([r["jd"] for r in rows])
    r = np.sqrt(np.array([r["f"] / r["f_true"] for r in rows]))
    free = least_squares(lambda p: kepler_r(t, *p) - r, [1.0, 0.0167, 2451547.0, 365.2596])
    worst, fits = 0.0, {}
    for e in e_bounds:
        g = least_squares(lambda p: kepler_r(t, p[0], e, p[1], p[2]) - r, [free.x[0], free.x[2], free.x[3]])
        dev = float(np.max(np.abs(g.fun / r)))
        fits[f"{e:.6f}"] = dict(A_au=float(g.x[0]), tau_jd=float(g.x[1]), period_d=float(g.x[2]), max_rel_dev=dev)
        worst = max(worst, dev)
    return dict(e_free=float(free.x[1]), A_free_au=float(free.x[0]), period_free_d=float(free.x[3]),
                rms_free=float(np.sqrt(np.mean(free.fun ** 2))), z12_e=list(e_bounds), fits=fits, max_rel_dev=worst)


# ------------------------------------------------------------------------------------------------ X1
def heliographic_b0(jd):
    """Earth's heliographic latitude (Meeus ch. 29, low precision; an H input, exploration only)."""
    t = (jd - 2451545.0) / 36525
    l0 = 280.46646 + 36000.76983 * t
    m = math.radians(357.52911 + 35999.05029 * t)
    c = (1.914602 - 0.004817 * t) * math.sin(m) + 0.019993 * math.sin(2 * m) + 0.000289 * math.sin(3 * m)
    lam = math.radians(l0 + c)
    i = math.radians(7.25)
    kk = math.radians(73.6667 + 1.3958333 * (jd - 2396758.0) / 36525)
    return math.asin(math.sin(lam - kk) * math.sin(i))


def x1_isotropy(rows_by_inst, window, k):
    out = {}
    for inst, rows in rows_by_inst.items():
        rows = sorted(rows, key=lambda r: r["jd"])
        jd = np.array([r["jd"] for r in rows])
        f = np.array([r["f"] for r in rows])
        med = np.array([np.median(f[(jd >= j - window / 2) & (jd <= j + window / 2)]) for j in jd])
        resid = f - med
        sb = np.sin([heliographic_b0(j) for j in jd])
        a = np.vstack([np.ones_like(sb), sb, sb ** 2]).T
        coef, *_ = np.linalg.lstsq(a, resid, rcond=None)
        res = resid - a @ coef
        s2 = float(res @ res) / (len(res) - 3)
        cov = s2 * np.linalg.inv(a.T @ a)
        # daily residuals are correlated (activity on solar-rotation time scales): inflate sigma by the
        # square root of the effective correlation length (days at which the residual autocorrelation drops below 1/e)
        ac = [1.0]
        for lag in range(1, 60):
            ac.append(float(np.corrcoef(res[:-lag], res[lag:])[0, 1]))
            if ac[-1] < 1 / math.e:
                break
        ncorr = len(ac)
        sig = np.sqrt(np.diag(cov)) * math.sqrt(ncorr)
        smax = math.sin(math.radians(7.25))
        out[inst] = dict(n=len(rows), b1=float(coef[1]), s_b1=float(sig[1]), b2=float(coef[2]), s_b2=float(sig[2]),
                         corr_days=ncorr, resid_rms=float(math.sqrt(s2)),
                         ns_diff_5s_wm2=float((abs(coef[1]) + k * sig[1]) * 2 * smax),
                         pole_ward_5s_wm2=float((abs(coef[2]) + k * sig[2]) * smax ** 2),
                         ns_diff_rel_5s=float((abs(coef[1]) + k * sig[1]) * 2 * smax / np.mean(f)))
    return out


# ------------------------------------------------------------------------------------------------ ledger
def entries(s, r):
    k05 = {"class": "L", "block": "K05",
           "what": "thermal emission at temperature T has intensity at most sigma T^4 / pi (Planck's law integrated, Kirchhoff), "
                   "tested up to 933.473 K (the aluminium point, the top of gas thermometry); the disc integral pi sin^2(alpha); "
                   "the inverse-square dilution",
           "what_zh": "温度为 T 的热发射强度至多为 σT⁴/π（普朗克定律积分，基尔霍夫），检验到 933.473 K（铝点，气体测温的上端）；"
                      "圆面积分 π sin²α；平方反比稀释",
           "source": "Edsinger & Schooley 1989, Metrologia 26, 95 and Harvey 2023, Metrologia 60, 065005 (NIST gas thermometry "
                     "to 933 K); Fischer et al. 2011, Int. J. Thermophys. 32, 12 (T - T90 from several methods); SI value of sigma"}
    k06c = {"class": "L", "block": "K06",
            "what": "forming chemical bonds among neutral atoms releases at most 1e9 J/kg (H2: 2.14e8 J/kg, the largest per unit mass)",
            "what_zh": "中性原子之间形成化学键每千克至多释放 10⁹ J（H₂：2.14 × 10⁸ J/kg，每单位质量最大）",
            "source": "NIST Chemistry WebBook (H2 dissociation energy 4.478 eV)"}
    k06n = {"class": "L", "block": "K06",
            "what": "4 H -> He releases 0.71186 % of the mass, 6.40e14 J per kg of hydrogen",
            "what_zh": "4 H → He 释放质量的 0.71186 %，每千克氢 6.40 × 10¹⁴ J",
            "source": "Wang et al. 2021, Chin. Phys. C 45, 030003 (AME2020); Rainville et al. 2005, Nature 438, 1096"}
    k03 = {"class": "L", "block": "K03", "what": "the laboratory G (CODATA), used to turn GM into kg",
           "what_zh": "实验室的 G（CODATA），用来把 GM 换成千克", "source": "CODATA 2022"}
    tsi_o = {"class": "O", "what": "daily total solar irradiance reduced to 1 au, SORCE TIM 2003-2020 and TSIS-1 TIM 2018-, "
                                   "electrical-substitution radiometry; uncertainty columns taken as 1 sigma; the provider's daily "
                                   "Earth-Sun distances checked against z12.earth_orbit, the largest difference added (README 4.8)",
             "what_zh": "归算到 1 au 的逐日太阳总辐照度，SORCE TIM 2003–2020 与 TSIS-1 TIM 2018 起，电替代辐射测量；误差列按 1σ；"
                        "提供方的逐日日地距离与 z12.earth_orbit 比对，最大差值加入区间（README 4.8）",
             "source": "LASP LISIRD sorce_tsi_24hr_l3, tsis_tsi_24hr"}
    rad_o = {"class": "O", "what": "the Sun's angular radius at 1 au: 959.01 +- 0.02 (astrolabe), 959.63 (heliometer), 959.94 "
                                   "(eclipses and transits) arcsec; cited, not recomputed",
             "what_zh": "1 au 处太阳的角半径：959.01 ± 0.02（等高仪）、959.63（量日仪）、959.94（日食与凌日）角秒；引用、未复算",
             "source": "Penna et al. 2002, A&A 384, 650; Sigismondi et al., arXiv:1512.08743"}
    interval_m = {"class": "M", "what": "interval arithmetic at value +- (5 sigma + floor), rounded outward",
                  "what_zh": "在 值 ± (5σ + 下限) 处做区间算术，向外取整"}
    geom_m = {"class": "M", "what": "R = a sin(alpha); L_iso = 4 pi a^2 F; t = eps M / L; mdot = L R / GM",
              "what_zh": "R = a sin α；L_iso = 4π a² F；t = ε M / L；ṁ = L R / GM"}
    der = lambda ref: {"class": "DER", "ref": ref}
    isotropy_h = {"class": "H", "what": "the Sun emits per unit solid angle as much in every direction as towards the plane of "
                                        "the Earth's orbit", "what_zh": "太阳在每个方向上单位立体角的发射都与朝向地球轨道平面的一样多"}
    orb = "the Earth's orbit at the epochs used was not the one Z12 measured for 1977-1995"
    orb_zh = "所用年代地球的轨道不是 Z12 对 1977–1995 年测得的那一条"
    out = []
    out.append({"id": "z14.tsi", "kind": "certain",
                "statement": f"On each of {s['n_days']} valid days from {s['first']} to {s['last']} ({s['span_yr']} years), the total "
                             f"solar irradiance at the Earth's mean distance lay between {s['F_lo']} and {s['F_hi']} W m^-2, or {orb}.",
                "statement_zh": f"在 {s['first']} 至 {s['last']} 的 {s['n_days']} 个有效日（{s['span_yr']} 年）中的每一天，地球平均距离处的"
                                f"太阳总辐照度介于 {s['F_lo']} 与 {s['F_hi']} W m⁻² 之间，或者{orb_zh}。",
                "inputs": [tsi_o, der("z12.earth_orbit"), interval_m], "lean": "ledger/Tsi.lean"})
    out.append({"id": "z14.angular_radius", "kind": "certain",
                "statement": f"The angular radius of the Sun's visible disc at the Earth's mean distance lies between {s['a_lo']} and "
                             f"{s['a_hi']} arcsec.",
                "statement_zh": f"在地球的平均距离上，太阳可见圆面的角半径介于 {s['a_lo']} 与 {s['a_hi']} 角秒之间。",
                "inputs": [rad_o, interval_m], "lean": "ledger/AngularRadius.lean"})
    out.append({"id": "z14.hotter_than_lab", "kind": "certain",
                "statement": f"The Sun's visible disc sends on average at least {s['I_lo']} W m^-2 sr^-1, {s['I_ratio']} times the most a thermal "
                             f"emitter at {s['t_lab']} K can send ({s['I_lab']} W m^-2 sr^-1); so part of the layers the Sun's light leaves from "
                             f"is hotter than {s['t_lab']} K, the top of the laboratory's tested domain, or not all of the Sun's light is "
                             f"thermal emission, or {orb}.",
                "statement_zh": f"太阳可见圆面平均至少送出 {s['I_lo']} W m⁻² sr⁻¹，是 {s['t_lab']} K 的热辐射体至多能送出的（{s['I_lab']} W m⁻² sr⁻¹）"
                                f"的 {s['I_ratio']} 倍；所以太阳的光所离开的那些层中有一部分比 {s['t_lab']} K（实验室适用域的上端）更热，"
                                f"或者太阳的光并不都是热辐射，或者{orb_zh}。",
                "inputs": [der("z14.tsi"), der("z14.angular_radius"), k05], "lean": "ledger/HotterThanLab.lean"})
    out.append({"id": "z14.brightness_temperature", "kind": "frontier", "frontier": "inference",
                "statement": f"Target beyond the frontier: a perfect thermal emitter as bright as the Sun's disc on average has a temperature "
                             f"between {s['T_lo']} and {s['T_hi']} K.",
                "statement_zh": f"边界之外的目标：与太阳圆面平均一样亮的理想热辐射体，温度介于 {s['T_lo']} 与 {s['T_hi']} K 之间。",
                "inputs": [der("z14.tsi"), der("z14.angular_radius"), k05,
                           {"class": "E", "what": f"Planck's law (sigma T^4) holds up to about 5800 K, above its tested domain ({s['t_lab']} K)",
                            "what_zh": f"普朗克定律（σT⁴）在约 5800 K 仍成立，高于其检验范围（{s['t_lab']} K）"}],
                "needs": "a laboratory test of thermal emission against an independent thermodynamic temperature near 5800 K, "
                         "or a temperature of the photosphere measured without Planck's law (e.g. from line widths, Z23)",
                "needs_zh": "在约 5800 K 处用独立的热力学温度检验热发射的实验，或者不用普朗克定律测得的光球温度（例如由谱线宽度，Z23）"})
    out.append({"id": "z14.radius", "kind": "certain",
                "statement": f"The radius of the Sun's visible disc lies between {s['R_lo']} and {s['R_hi']} km, or the Earth's orbit at the "
                             f"epochs of the angular radii (the nineteenth century to 2015) was not the one Z12 measured for 1977-1995.",
                "statement_zh": f"太阳可见圆面的半径介于 {s['R_lo']} 与 {s['R_hi']} km 之间，或者在这些角半径的年代（19 世纪至 2015 年）"
                                f"地球的轨道不是 Z12 对 1977–1995 年测得的那一条。",
                "inputs": [der("z14.angular_radius"), der("z12.au_km"), geom_m], "lean": "ledger/Radius.lean"})
    out.append({"id": "z14.luminosity_iso", "kind": "certain",
                "statement": f"The Sun's isotropic-equivalent luminosity 4 pi a^2 F lies between {s['L_lo']} and {s['L_hi']} W, or the "
                             f"Earth's orbit in {s['first'][:4]}-{s['last'][:4]} was not the one Z12 measured for 1977-1995.",
                "statement_zh": f"太阳的各向同性等效光度 4π a² F 介于 {s['L_lo']} 与 {s['L_hi']} W 之间，或者 {s['first'][:4]}–{s['last'][:4]} 年"
                                f"地球的轨道不是 Z12 对 1977–1995 年测得的那一条。",
                "inputs": [der("z14.tsi"), der("z12.au_km"), k05, geom_m], "lean": "ledger/LuminosityIso.lean"})
    out.append({"id": "z14.luminosity", "kind": "frontier", "frontier": "inference",
                "statement": f"Target beyond the frontier: the Sun's total power lies between {s['L_lo']} and {s['L_hi']} W.",
                "statement_zh": f"边界之外的目标：太阳的总功率介于 {s['L_lo']} 与 {s['L_hi']} W 之间。",
                "inputs": [der("z14.luminosity_iso"), isotropy_h],
                "needs": "the Sun's irradiance measured from well outside the plane of the Earth's orbit (a radiometer on a "
                         "high-latitude spacecraft), or the emission of each part of the surface measured at all angles",
                "needs_zh": "在远离地球轨道平面处测得的太阳辐照度（高纬度航天器上的辐射计），或者在所有角度上测得的表面每一部分的发射"})
    out.append({"id": "z14.chemical_limit", "kind": "certain",
                "statement": f"Chemistry among neutral atoms could keep the Sun shining at {s['L_lo']} W for at most {s['t_chem']} years, "
                             f"or the laboratory G does not hold for the Sun (its mass exceeds {s['M_hi']} kg), or the Sun's total power "
                             f"is below {s['L_lo']} W, or {orb}.",
                "statement_zh": f"中性原子之间的化学反应至多能让太阳以 {s['L_lo']} W 发光 {s['t_chem']} 年，或者实验室的 G 对太阳不成立"
                                f"（它的质量超过 {s['M_hi']} kg），或者太阳的总功率低于 {s['L_lo']} W，或者{orb_zh}。",
                "inputs": [der("z14.luminosity_iso"), der("z12.sun_gm"), k06c, k03, geom_m], "lean": "ledger/ChemicalLimit.lean"})
    out.append({"id": "z14.infall_rate", "kind": "certain",
                "statement": f"If matter falling from rest far away and stopping at the visible surface supplied the Sun's power, at least "
                             f"{s['mdot']} kg would have to fall onto it every second ({s['mdot_yr']} kg a year), or the Sun's total power "
                             f"is below {s['L_lo']} W, or {orb}.",
                "statement_zh": f"如果太阳的功率由从远处静止落下、停在可见表面的物质提供，每秒至少要有 {s['mdot']} kg 落到它上面"
                                f"（每年 {s['mdot_yr']} kg），或者太阳的总功率低于 {s['L_lo']} W，或者{orb_zh}。",
                "inputs": [der("z14.luminosity_iso"), der("z14.radius"), der("z12.sun_gm"), geom_m], "lean": "ledger/InfallRate.lean"})
    cells = r["cells"]
    out.append({"id": "z14.energy_source", "kind": "in_resolution",
                "statement": "Target being resolved by elimination (method v1): the Sun's emission is powered by nuclear reactions in its "
                             "own matter. " + " ".join(c["text"] for c in cells),
                "statement_zh": "以排除法（方法 v1）消解中的目标：太阳的发射由它自身物质中的核反应供能。" + "".join(c["text_zh"] for c in cells),
                "resolution": {"route": "eliminate", "method_version": "v1", "status": r["elim_status"],
                               "cells": [{k: c[k] for k in ("cell", "excluded", "missing", "missing_class")} for c in cells]},
                "inputs": [der("z14.chemical_limit"), der("z14.infall_rate"), der("z14.luminosity_iso"), k06n],
                "needs": "C1: a certain mass in kg (the laboratory G for the Sun) and a certain record longer than the chemical "
                         "lifetime; C2: the interior structure (H) and the Sun's age (E); C3: a certain bound on infall and "
                         "incoming radiation; C5: the residual treated by z14.specific_energy",
                "needs_zh": "C1：确定的以千克计的质量（实验室的 G 对太阳成立）以及长于化学寿命的确定记录；C2：内部结构（H）与太阳的年龄（E）；"
                            "C3：对下落与入射辐射的确定界限；C5：残余由 z14.specific_energy 处理"})
    out.append({"id": "z14.specific_energy", "kind": "frontier", "frontier": "inference",
                "statement": f"Target beyond the frontier: whatever powers the Sun has released at least {s['e_spec']} J per kg of its "
                             f"mass, at least {s['x_chem']} times what chemistry can and {s['x_grav']} times what contraction of a polytrope "
                             f"of index {s['n']} can, and at least {s['frac_fusion']} of what fusing all of it from hydrogen into helium "
                             f"would release.",
                "statement_zh": f"边界之外的目标：给太阳供能的东西每千克太阳质量至少已经释放 {s['e_spec']} J，至少是化学能的 {s['x_chem']} 倍、"
                                f"指数为 {s['n']} 的多方球收缩能的 {s['x_grav']} 倍，至少是把它全部由氢聚变为氦所释放能量的 {s['frac_fusion']}。",
                "inputs": [der("z14.luminosity_iso"), der("z13.solids_age"), der("z12.sun_mass"), k06c, k06n, isotropy_h,
                           {"class": "E", "what": "the Sun has shone at no less than its present isotropic-equivalent luminosity for at "
                                                  "least as long as Erg Chech 002 has existed",
                            "what_zh": "太阳以不低于现在各向同性等效光度的功率发光的时间，至少与 Erg Chech 002 存在的时间一样长"},
                           {"class": "H", "what": f"for the comparison with contraction only: the Sun is a polytrope of index {s['n']}",
                            "what_zh": f"仅用于与收缩比较：太阳是指数为 {s['n']} 的多方球"}],
                "needs": "the Sun's age without assuming it formed with the meteorites; its luminosity history; its mass in kg; "
                         "equal emission in all directions",
                "needs_zh": "不预设与陨石同时形成的太阳年龄；它的光度历史；以千克计的质量；各方向发射相同"})
    d = r["dialogue"]
    out.append({"id": "z14.dlg_radio_radius", "kind": "dialogue_verdict", "verdict": d["d1_verdict"],
                "claim": "Marongiu et al. 2024, A&A 684, A122 (arXiv:2401.13198): the Sun's radius at 18.1-26.1 GHz, from single-dish "
                         "maps by the Medicina and Sardinia radio telescopes 2018-2023, lies between 959 and 994 arcsec at 1 AU.",
                "statement": d["d1_text"], "statement_zh": d["d1_text_zh"], "inputs": [der("z14.angular_radius")]})
    out.append({"id": "z14.dlg_neutrino_luminosity", "kind": "dialogue_verdict", "verdict": "beyond_frontier",
                "claim": "Gonzalez-Garcia et al. 2024, JHEP 02, 064 (arXiv:2311.16226): from solar neutrino fluxes including the final "
                         "Borexino results, without the luminosity constraint, L(neutrino-inferred)/L(photons) = 1.038 +0.069 -0.060 "
                         "(1 sigma), with L/(4 pi AU^2) = 8.4984e11 MeV cm^-2 s^-1.",
                "statement": d["d2_text"], "statement_zh": d["d2_text_zh"],
                "inputs": [der("z14.tsi"), {"class": "H", "what": "weak-interaction physics and the nuclear reaction network of the "
                                                                   "Sun's interior, used to turn neutrino fluxes into a power",
                                            "what_zh": "弱相互作用物理与太阳内部的核反应网络，用来把中微子通量换成功率"}]})
    return out


# ------------------------------------------------------------------------------------------------ main
def main(ctx):
    P = dict(PARAMS)
    k = P["k"]
    spath = ctx.http(URLS["sorce"], label="SORCE TIM daily TSI (LASP LISIRD)", suffix=".csv", max_bytes=5_000_000)
    tpath = ctx.http(URLS["tsis"], label="TSIS-1 TIM daily TSI (LASP LISIRD)", suffix=".csv", max_bytes=5_000_000)
    apath = ctx.http(URLS["radius_abs"], label="Sigismondi et al. arXiv:1512.08743 abstract (cited solar radii)", suffix=".html",
                     max_bytes=500_000)
    text = " ".join(re.sub(r"<[^>]+>", " ", Path(apath).read_text(encoding="utf-8", errors="replace")).split())
    found = {c["check"]: (c["check"] in text) for c in RADII if c["check"]}
    ctx.log(f"cited radii found in the abstract: {found}")
    if not all(found.values()):
        raise RuntimeError("a cited angular radius was not found in its source")

    cnt_s, cnt_t = {}, {}
    sorce = read_tsi(spath, "SORCE", False, cnt_s)
    tsis = read_tsi(tpath, "TSIS-1", False, cnt_t)
    tsis_all = read_tsi(tpath, "TSIS-1", True)
    prim = sorce + (tsis_all if P["tsis_provisional"] else tsis)
    ctx.log(f"valid days: SORCE {len(sorce)}, TSIS-1 {len(tsis)} (with provisional {len(tsis_all)}); raw rows "
            f"SORCE {cnt_s}, TSIS-1 {cnt_t}")

    # S1 and variants (README 4.4)
    f0 = f_interval(prim, k, P["floor_tsi"])
    var = {"V1_provisional": f_interval(sorce + tsis_all, k, P["floor_tsi"]),
           "V2_sorce": f_interval(sorce, k, P["floor_tsi"]), "V2_tsis": f_interval(tsis, k, P["floor_tsi"])}
    wid_lo = max(0.0, max(f0[0] - v[0] for v in var.values()))
    wid_hi = max(0.0, max(v[1] - f0[1] for v in var.values()))
    # amendment 1 (README 4.8): the 1 au reduction checked against Z12's earned orbit; the largest difference widens S1
    z12_led = json.loads((ctx.path.parent / "015-z12-solar-system-scale-and-gravity" / "results" / "ledger.json").read_text())
    orb_txt = next(e["statement"] for e in z12_led["entries"] if e["id"] == "z12.earth_orbit")
    e_bounds = tuple(float(x) for x in re.search(r"eccentricity between ([0-9.]+) and ([0-9.]+)", orb_txt).groups())
    orbit = orbit_check(sorce + tsis_all, e_bounds)
    w_orb = 2 * orbit["max_rel_dev"]                                   # F scales as r^2
    F_lo, F_hi = (f0[0] - wid_lo) * (1 - w_orb), (f0[1] + wid_hi) * (1 + w_orb)
    days = sorted({int(r["jd"] + 0.5) for r in prim})
    jd_first, jd_last = min(r["jd"] for r in prim), max(r["jd"] for r in prim)
    span_yr = (jd_last - jd_first) / 365.25
    from astropy.time import Time
    first, last = Time(jd_first, format="jd").iso[:10], Time(jd_last, format="jd").iso[:10]
    # overlap check (README 4.7)
    sd = {int(r["jd"] + 0.5): r for r in sorce}
    ov = [(sd[int(r["jd"] + 0.5)], r) for r in tsis if int(r["jd"] + 0.5) in sd]
    ov_diff = [a["f"] - b["f"] for a, b in ov]
    ov_pass = [abs(a["f"] - b["f"]) <= k * (a["u"] + b["u"]) for a, b in ov]

    # S2
    a_lo_as = min(c["value"] - k * c["sigma"] for c in RADII) - P["floor_alpha"]
    a_hi_as = max(c["value"] + k * c["sigma"] for c in RADII) + P["floor_alpha"]
    a_lo, a_hi = a_lo_as * ARCSEC, a_hi_as * ARCSEC

    # Z12, Z13 earned quantities
    z12 = json.loads((ctx.path.parent / "015-z12-solar-system-scale-and-gravity" / "results" / "summary.json").read_text())
    z13 = json.loads((ctx.path.parent / "016-z13-scale-of-time" / "results" / "summary.json").read_text())
    au_lo, au_hi = (float(x) * 1e3 for x in z12["AU_km"])          # m
    gm_lo, gm_hi = (float(x) * 1e9 for x in z12["GM"])             # m^3 s^-2
    m_lo, m_hi = (float(x) for x in z12["M_kg"])                   # kg (frontier: laboratory G)
    t_solid = float(z13["T_solid_myr"]) * 1e6 * JYEAR              # s

    # S3
    i_lo = F_lo / disc_factor(a_hi)
    i_lab = SIGMA_SB * P["t_lab"] ** 4 / math.pi
    hotter = i_lo > i_lab
    T_lo = (F_lo / (SIGMA_SB * math.sin(a_hi) ** 2)) ** 0.25
    T_hi = (F_hi / (SIGMA_SB * math.sin(a_lo) ** 2)) ** 0.25
    # S4, S5
    R_lo, R_hi = au_lo * math.sin(a_lo), au_hi * math.sin(a_hi)
    L_lo, L_hi = 4 * math.pi * au_lo ** 2 * F_lo, 4 * math.pi * au_hi ** 2 * F_hi
    # S6, S7
    t_chem = P["eps_chem"] * m_hi / L_lo
    mdot = L_lo * R_lo / gm_hi
    # frontier: specific energy and comparisons
    e_spec = L_lo * t_solid / m_hi
    grav_per_kg = 0.5 * 3 / (5 - P["polytrope_n"]) * gm_hi / R_lo
    fusion = FUSION_FRAC * C_LIGHT ** 2
    t_kh = grav_per_kg * m_hi / L_lo

    # rounded statement numbers (outward / conservative)
    st = dict(
        n_days=len(days), first=first, last=last, span_yr=f"{math.floor(span_yr * 10) / 10:.1f}",
        F_lo=f"{floor_to(F_lo, 0.1):.1f}", F_hi=f"{ceil_to(F_hi, 0.1):.1f}",
        a_lo=f"{floor_to(a_lo_as, 0.01):.2f}", a_hi=f"{ceil_to(a_hi_as, 0.01):.2f}",
        I_lo=sci(sig_floor(i_lo)), I_lab=sci(sig_ceil(i_lab)), I_ratio=f"{math.floor(sig_floor(i_lo) / sig_ceil(i_lab))}", t_lab=f"{P['t_lab']:.3f}",
        T_lo=f"{math.floor(T_lo)}", T_hi=f"{math.ceil(T_hi)}",
        R_lo=f"{floor_to(R_lo / 1e3, 100):.0f}", R_hi=f"{ceil_to(R_hi / 1e3, 100):.0f}",
        L_lo=sci(sig_floor(L_lo)), L_hi=sci(sig_ceil(L_hi)), M_hi=sci(sig_ceil(m_hi, 6), 6),
        t_chem=f"{ceil_to(t_chem / JYEAR, 1000):.0f}", mdot=sci(sig_floor(mdot)), mdot_yr=sci(sig_floor(mdot * JYEAR)),
        e_spec=sci(sig_floor(e_spec)), x_chem=f"{math.floor(e_spec / P['eps_chem'])}",
        x_grav=f"{math.floor(e_spec / grav_per_kg)}", n=f"{P['polytrope_n']:g}",
        frac_fusion=f"{math.floor(e_spec / fusion * 1000) / 10:.1f} %")

    # integer bindings for the ledger modules (results/lean.json)
    lean = dict(
        f_lo_dw=math.floor(F_lo * 10), f_hi_dw=math.ceil(F_hi * 10),
        a_lo_cas=math.floor(a_lo_as * 100), a_hi_cas=math.ceil(a_hi_as * 100),
        i_lo_kw=math.floor(i_lo / 1e3), i_lab_kw=math.ceil(i_lab / 1e3),
        r_lo_hkm=math.floor(R_lo / 1e5), r_hi_hkm=math.ceil(R_hi / 1e5),
        l_lo_e23=math.floor(L_lo / 1e23), l_hi_e23=math.ceil(L_hi / 1e23),
        t_chem_kyr=math.ceil(t_chem / JYEAR / 1e3), mdot_e12=math.floor(mdot / 1e12))

    # S8: the cells (README 2.2), excluded only by certain entries
    record_s = len(days) * 86400.0
    mass_certain = False                      # z12.sun_mass is a frontier entry (laboratory G for the Sun, E)
    c1_excluded = mass_certain and record_s >= t_chem
    cells = [
        dict(cell="C1 chemical", excluded=bool(c1_excluded), missing_class=["E", "H"],
             missing="the chemical capacity needs the mass in kg, which rests on the laboratory G applied to the Sun (E, "
                     "z12.sun_mass); and the certain record of the Sun's power (%d days) is %s times shorter than the chemical "
                     "lifetime" % (len(days), sci(t_chem / record_s, 2)),
             text=f"C1 chemical: not excluded; it would need a certain mass in kg (the laboratory G for the Sun is E) and a certain "
                  f"record longer than {st['t_chem']} years (the record is {st['span_yr']} years).",
             text_zh=f"C1 化学：未排除；需要确定的以千克计的质量（实验室的 G 对太阳成立是 E）以及长于 {st['t_chem']} 年的确定记录（记录为 {st['span_yr']} 年）。"),
        dict(cell="C2 gravitational and stored heat", excluded=False, missing_class=["H", "E"],
             missing="no upper bound without an interior structure (H): contraction onto a small dense core releases without limit",
             text="C2 gravitational and stored heat: not excluded; without the interior (H) its yield has no upper bound, and with a "
                  "structure it would still need the Sun's age (E).",
             text_zh="C2 引力与储热：未排除；不知道内部（H）其产能没有上限，有了结构仍需要太阳的年龄（E）。"),
        dict(cell="C3 brought from outside", excluded=False, missing_class=["O"],
             missing="no certain bound on infall (at least %s kg/s needed) or on radiation absorbed from outside: a "
                     "measurement not yet made in the series (O)" % st["mdot"],
             text=f"C3 brought from outside: not excluded; it needs at least {st['mdot']} kg/s falling in, and no certain entry bounds that.",
             text_zh=f"C3 从外面带来：未排除；需要每秒至少 {st['mdot']} kg 落入，而没有确定条目界定它。"),
        dict(cell="C5 residual", excluded=False, missing_class=["E", "H"],
             missing="characterised only by z14.specific_energy, a frontier entry (E: the Sun shone as long as Erg Chech 002 "
                     "existed, and the laboratory G; H: isotropy)",
             text="C5 residual: characterised by z14.specific_energy, which is beyond the frontier.",
             text_zh="C5 残余：由 z14.specific_energy 刻画，它在边界之外。"),
    ]
    elim_status = ("eliminated" if all(c["excluded"] for c in cells) else
                   "eliminated_to_residual" if all(c["excluded"] for c in cells[:3]) else "in_resolution")

    # dialogue
    d1_above = MARONGIU[1] > a_hi_as
    d1_inside = a_lo_as <= MARONGIU[0] and MARONGIU[1] <= a_hi_as
    d1_below = MARONGIU[1] < a_lo_as                                  # 'refuted' only if wholly below (README 2.4)
    d1_verdict = "proved" if d1_inside else ("refuted" if d1_below else "extended" if d1_above else "proved")
    nu_lo = (NU_RATIO[0] - k * NU_RATIO[2]) * NU_PHOTON_FLUX
    nu_hi = (NU_RATIO[0] + k * NU_RATIO[1]) * NU_PHOTON_FLUX
    nu_overlap = nu_lo <= F_hi and F_lo <= nu_hi
    dialogue = dict(
        d1_verdict=d1_verdict, d1_text=f"Their radio radii, {MARONGIU[0]:.0f}-{MARONGIU[1]:.0f} arcsec, reach above our interval for the "
                                       f"visible limb ({st['a_lo']}-{st['a_hi']} arcsec): at 1.3 cm the Sun's edge lies higher than the visible "
                                       f"limb, a quantity our entry does not cover; their lowest value lies inside it.",
        d1_text_zh=f"他们的射电半径 {MARONGIU[0]:.0f}–{MARONGIU[1]:.0f} 角秒高出我们对可见边缘的区间（{st['a_lo']}–{st['a_hi']} 角秒）："
                   f"在 1.3 cm 波长，太阳的边缘比可见边缘更高，这是我们的条目不涉及的量；他们的最低值在区间之内。",
        d2_overlap=bool(nu_overlap), d2_nu_flux_5s=[nu_lo, nu_hi], d2_photon_flux=NU_PHOTON_FLUX,
        d2_text=f"The neutrino-inferred irradiance at 1 AU, at 5 sigma, is {nu_lo:.0f}-{nu_hi:.0f} W m^-2; it "
                f"{'overlaps' if nu_overlap else 'does not overlap'} our certain {st['F_lo']}-{st['F_hi']} W m^-2. Their photon value, "
                f"{NU_PHOTON_FLUX:.1f} W m^-2, lies {'inside' if F_lo <= NU_PHOTON_FLUX <= F_hi else 'outside'} it. Reading neutrinos as "
                f"power needs weak-interaction physics and a model of the interior, not earned here.",
        d2_text_zh=f"由中微子推断的 1 AU 处辐照度在 5σ 下为 {nu_lo:.0f}–{nu_hi:.0f} W m⁻²，{'与' if nu_overlap else '不与'}我们确定的 "
                   f"{st['F_lo']}–{st['F_hi']} W m⁻² 重叠。他们的光子值 {NU_PHOTON_FLUX:.1f} W m⁻² {'在' if F_lo <= NU_PHOTON_FLUX <= F_hi else '不在'}"
                   f"区间之内。把中微子读成功率需要弱相互作用物理与内部模型，这里都没有挣得。")

    # exploration
    x1 = x1_isotropy({"SORCE": sorce, "TSIS-1": tsis}, P["median_days"], k)
    recs = []
    for rec in RECORDS:
        yrs = rec["years"] if rec["years"] is not None else span_yr
        recs.append(dict(rec, years=yrs, frac_of_t_chem=yrs * JYEAR / t_chem, frac_of_t_kh=yrs * JYEAR / t_kh))
    x2 = dict(t_chem_yr=t_chem / JYEAR, t_chem_h2_yr=H2_CHEM * m_hi / L_lo / JYEAR, t_kh_yr=t_kh / JYEAR,
              polytrope_n=P["polytrope_n"], records=recs)

    chk = checks()
    chk.update(orbit=orbit, orbit_widening_rel=w_orb, raw_rows=dict(SORCE=cnt_s, TSIS1=cnt_t), overlap_days=len(ov), overlap_mean_diff=float(np.mean(ov_diff)) if ov else None,
               overlap_frac_within_5s=float(np.mean(ov_pass)) if ov else None)
    ctx.log(f"F {F_lo:.3f}-{F_hi:.3f} (variant widening {wid_lo:.3f}/{wid_hi:.3f}); alpha {a_lo_as:.2f}-{a_hi_as:.2f}; "
            f"I_lo {i_lo:.4g} vs lab {i_lab:.4g}; T_b {T_lo:.1f}-{T_hi:.1f}; R {R_lo/1e3:.0f}-{R_hi/1e3:.0f} km; "
            f"L {L_lo:.4g}-{L_hi:.4g}; t_chem {t_chem/JYEAR:.4g} yr; mdot {mdot:.4g}; e_spec {e_spec:.4g}")

    r = dict(cells=cells, elim_status=elim_status, dialogue=dialogue)
    ctx.save("sun", dict(params=P, F=[F_lo, F_hi], F_primary=list(f0), F_variants={k_: list(v) for k_, v in var.items()},
                         variant_widening=[wid_lo, wid_hi], n_days=len(days), first=first, last=last, span_yr=span_yr,
                         n_sorce=len(sorce), n_tsis=len(tsis), n_tsis_with_provisional=len(tsis_all),
                         radii_cited=RADII, alpha_arcsec=[a_lo_as, a_hi_as], intensity_lo=i_lo, intensity_lab=i_lab,
                         hotter=bool(hotter), T_b=[T_lo, T_hi], au_m=[au_lo, au_hi], gm=[gm_lo, gm_hi], m_kg=[m_lo, m_hi],
                         R_m=[R_lo, R_hi], L_iso=[L_lo, L_hi], t_chem_s=t_chem, mdot=mdot, e_spec=e_spec,
                         grav_per_kg=grav_per_kg, fusion_per_kg=fusion, h2_chem_per_kg=H2_CHEM, t_solid_s=t_solid,
                         statement=st))
    # daily series, thinned to one row per day per instrument (for the web page and the dataset)
    ctx.save("tsi_daily", dict(columns=["jd", "instrument", "tsi_1au", "u_1au", "tsi_true_earth", "sin_b0"],
                               rows=[[round(r_["jd"], 3), r_["instrument"], round(r_["f"], 4), round(r_["u"], 4),
                                      round(r_["f_true"], 4), round(math.sin(heliographic_b0(r_["jd"])), 5)] for r_ in sorted(sorce + tsis_all, key=lambda q: q["jd"])],
                               provisional_jd=[round(r_["jd"], 3) for r_ in tsis_all if r_["provisional"]]))
    ctx.save("lean", lean)
    ctx.save("checks", chk)
    ctx.save("exploration", dict(x1_isotropy=x1, x2_records=x2))
    ctx.save("dialogue", dialogue)
    fw = L.load_framework(ctx.path.parent / "013-z00-zero-assumption-framework" / "framework.yaml")
    led = {"track": "main", "framework_version": fw["version"], "entries": entries(st, r)}
    ctx.save("ledger", led)
    ledgers = L.load_ledgers(ctx.path.parent)
    ledgers[ctx.path.name] = led
    errors = L.ledger_errors(ledgers, fw)
    ctx.log(f"ledger: {len(errors)} problems over {len(ledgers)} series ledgers")
    for e in errors:
        ctx.log(f"  {e}")
    summary = dict(framework_version=fw["version"], certain=bool(hotter), F=[st["F_lo"], st["F_hi"]],
                   alpha_arcsec=[st["a_lo"], st["a_hi"]], T_b=[st["T_lo"], st["T_hi"]], R_km=[st["R_lo"], st["R_hi"]],
                   L_iso=[st["L_lo"], st["L_hi"]], t_chem_yr=st["t_chem"], mdot=st["mdot"], e_spec=st["e_spec"],
                   energy_source=elim_status, dialogue={"d1": d1_verdict, "d2": "beyond_frontier"},
                   checks_pass=bool(chk["disc_pass"] and chk["monotone"]), ledger_ok=not errors, errors=errors)
    ctx.save("summary", summary)
    return summary
