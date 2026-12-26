"""Zero-assumption Z12 · Scale and gravity of the Solar System

From the places of the Sun and the planets measured by the USNO transit circles 1977-1995 (W1J00, W2J00),
the Carlsberg Meridian Circle's places of five moons, UT1 and leap seconds, and what Z11 earned: the
power-law index of the force between the bodies, the rotation of the star frame, Earth's orbit, the light
time across it and the astronomical unit in km, the Sun's GM and mass (with G cited), and the planets'
mass ratios by two routes. Pre-registration: README sections 1-4 (2026-12-25).

Run with:      python -m astrolab run 015-z12-solar-system-scale-and-gravity
Explore with:  python -m astrolab explore 015-z12-solar-system-scale-and-gravity --tag <topic> --set KEY=VALUE
"""
import gzip
import math
import multiprocessing as mp
import os
import pickle
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from astrolab import ledger as L
import s12_orbits as O

# Tunable knobs (AGENTS.md section 2). Read inside main() at call time.
PARAMS = {
    "k": 5,                    # multiple of sigma in every interval (framework v1, C2)
    "step_d": 1.0,             # integration step, days (V0 halves it)
    "clip_k": 5.0,             # clipping threshold in sigma_g (V7: 4)
    "max_clip": 0.02,          # stop rule (a), overall
    "max_clip_set": 0.05,      # stop rule (a), per set with >= 20 coordinates
    "max_sigma": 1.5,          # stop rule (b), arcsec
    "moon_gap": 100.0,         # uniqueness of the Moon's frequencies, delta chi2
    "starts": [[1, 2.002], [2, 1.998], [3, 2.002]],   # README 4.3 step 4: seed, q0
    "workers": 6,
    "moon_floor": 1e-4,        # README 4.6 S6 (b): the moon's own mass and the planet's flattening
}

URLS = {
    "W1": "https://vizier.cfa.harvard.edu/ftp/cats/I/334/w1j00sol.dat",
    "W2": "https://vizier.cfa.harvard.edu/ftp/cats/I/334/w2j00sol.dat",
    "CMC": "https://vizier.cfa.harvard.edu/ftp/cats/I/256/planet.dat.gz",
    "C04": "https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now",
    "LEAP": "https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat",
}
C_KMS = 299792.458                       # SI defining constant (K02)
DAY_S = 86400.0
G_CODATA = (6.67430e-11, 0.00015e-11)    # CODATA 2022, m^3 kg^-1 s^-2; cited, not recomputed (K03)
YEAR_D = 365.25
MAS_PER_RAD = 180 / math.pi * 3600e3
Z11_DIST_MKM = (107.4, 185.1)            # z11.sun_distance (certain), comparison of README 2.1
Z11_ORBIT_SHAPE = (1.031, 1.0371)        # z11.orbit_shape, X2
# Dialogue claims (README 2.4; never inputs)
IAU_AU_KM = 149597870.7                  # IAU 2012 B2
DE440_GM = 132712440041.279419           # Park et al. 2021, AJ 161, 105
IAU2009_INV = {"Mercury": 6023600.0, "Venus": 408523.71, "EMB": 328900.56, "Mars": 3098703.59,
               "Jupiter": 1047.348644, "Saturn": 3497.9018, "Uranus": 22902.98, "Neptune": 19412.26}
HIPPARCOS_SPIN_MAS = 0.25                # Kovalevsky et al. 1997, A&A 323, 620
GR_Q_SHIFT = 1.6e-7                      # 43"/century of Mercury's perihelion as a power-law index shift


def text_of(path):
    p = Path(path)
    raw = p.read_bytes()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return raw.decode("utf-8", errors="replace")


def interval(x, sd, delta, k):
    w = k * sd + delta
    return x - w, x + w


def rnd(x, n=6):
    return float(f"{x:.{n}g}")


def _dec(x):
    from decimal import Decimal
    return Decimal(repr(float(x)))


def lo_s(x, nd=None, sig=None, sci=False):
    """A statement's lower end, rounded down (never above the computed end); nd decimals or sig figures."""
    return _round_s(x, nd, sig, sci, "ROUND_FLOOR")


def hi_s(x, nd=None, sig=None, sci=False):
    """A statement's upper end, rounded up."""
    return _round_s(x, nd, sig, sci, "ROUND_CEILING")


def _round_s(x, nd, sig, sci, mode):
    import decimal
    if not math.isfinite(x):
        return str(x)
    d = _dec(x)
    if sig is not None:
        e = d.adjusted()
        q = d.quantize(decimal.Decimal(1).scaleb(e - sig + 1), rounding=getattr(decimal, mode))
        return format(q, f".{sig - 1}e") if sci else format(q.normalize(), "f")
    q = d.quantize(decimal.Decimal(1).scaleb(-nd), rounding=getattr(decimal, mode))
    return format(q, "f")


# ------------------------------------------------------------------------------------------------ entries
def entries(r):
    """The ledger of README 2.1-2.4 from the results r."""
    certain = r["certain"]
    k02 = {"class": "L", "block": "K02",
           "what": "light travels at one finite speed c along every path (the delay of light from each planet); the SI value of c",
           "what_zh": "光沿每条路径以同一个有限速度 c 传播（来自每颗行星的光的延迟）；c 的 SI 值",
           "source": "BIPM SI (c exact); z11 (K02 earned in Z11)"}
    k03 = {"class": "L", "block": "K03",
           "what": "the constant of gravitation G = 6.67430(15) x 10^-11 m^3 kg^-1 s^-2, cited, not recomputed",
           "what_zh": "引力常数 G = 6.67430(15) × 10⁻¹¹ m³ kg⁻¹ s⁻²，引用、未复算",
           "source": "CODATA 2022"}
    places = {"class": "O", "what": "USNO transit-circle places of the Sun and the planets 1977-1995 (W1J00, W2J00), apparent "
                                    "places of date; reductions audited in README section 3 (rotation of date undone, aberration "
                                    "fitted as a nuisance term, the rest bounded by variants)",
              "what_zh": "USNO 子午环 1977–1995 年太阳与行星的位置（W1J00、W2J00），当日视位置；归算的审计见 README 第 3 节"
                         "（当日旋转已撤销，光行差作为冗余项拟合，其余由变体界定）",
              "source": "CDS I/334 (Rafferty, Holdenried & Urban 2016)"}
    eop = {"class": "O", "what": "UT1 - UTC (IERS EOP 20 C04) and leap seconds, to turn UT1 into TT",
           "what_zh": "UT1 − UTC（IERS EOP 20 C04）与闰秒，用来把 UT1 换成 TT", "source": "IERS"}
    fitm = {"class": "M", "what": "N-body integration (8th-order Runge-Kutta, step 1 d, checked against an independent barycentric "
                                  "integration), Levenberg-Marquardt fit, sigma_g per set, 5 sigma_g clipping, inflation for "
                                  "time-correlated errors, eight variants, interval value +- (5 sigma + delta)",
            "what_zh": "N 体积分（八阶龙格–库塔，步长 1 天，与独立的质心坐标积分核对过）、列文伯格–马夸特拟合、每个集合的 σ_g、"
                       "5σ_g 剔除、针对时间相关误差的放大、八个变体、区间 = 值 ±（5σ + δ）"}
    gi_in = {"class": "DER", "ref": "z12.gravity_index"}
    eo_in = {"class": "DER", "ref": "z12.earth_orbit"}
    lt_in = {"class": "DER", "ref": "z12.light_time"}
    au_in = {"class": "DER", "ref": "z12.au_km"}
    gm_in = {"class": "DER", "ref": "z12.sun_gm"}

    def frontier_if(e, needs, needs_zh):
        if not e["kind"] == "certain":
            e.update(frontier="measurement", needs=needs, needs_zh=needs_zh)
            e.pop("lean", None)
        return e

    s = r["statement"]
    rms = "; ".join(f"{k} {v}" for k, v in s["rms_by_body"].items())
    why_stop = r.get("why_not_certain") or ""
    stop_needs = f"a fit that passes the gates of README 4.4 and 4.3 step 4 ({why_stop})"
    stop_needs_zh = f"通过 README 4.4 与 4.3 第 4 步各项检验的拟合（{why_stop}）"
    gi = frontier_if({
        "id": "z12.gravity_index", "kind": "certain" if certain else "frontier",
        "statement": f"Over 1977-1995 the places of the Sun and the seven planets measured by the USNO transit circles are fitted by "
                     f"motions in which every body attracts every other with an acceleration proportional to a constant of the "
                     f"attracting body and to the distance to the power -q; within this family q lies between {s['q_lo']} and "
                     f"{s['q_hi']}. Residual rms (arcsec, RA and Dec, all groups): {rms}.",
        "statement_zh": f"1977–1995 年 USNO 子午环测得的太阳与七颗行星的位置，可以用这样一族运动来拟合：每个天体都吸引其他每个天体，"
                        f"加速度正比于吸引者的一个常数，并正比于距离的 −q 次方；在这一族中 q 介于 {s['q_lo']} 与 {s['q_hi']} 之间。"
                        f"残差均方根（角秒，赤经与赤纬，所有组）：{rms}。",
        "inputs": [places, eop, k02, fitm],
        "lean": "ledger/GravityIndex.lean"}, stop_needs, stop_needs_zh)
    sf = frontier_if({
        "id": "z12.star_frame", "kind": "certain" if certain else "frontier",
        "statement": f"Over 1977-1995 the star frame of the W1J00/W2J00 places turns, relative to the frame in which the fitted "
                     f"motions need no rotation, by less than {s['omega_max_arcsec_yr']} arcsec per year about any axis (the norm of the largest ends of the three "
                     f"components; about each equatorial axis separately, less than {s['omega_axis_max_arcsec_yr']}).",
        "statement_zh": f"1977–1995 年，W1J00/W2J00 位置所在的恒星参考架相对于\"拟合出的运动不需要任何转动\"的那个参考架，"
                        f"绕任何轴每年转动小于 {s['omega_max_arcsec_yr']} 角秒（三个分量最大端的模；"
                        f"绕每个赤道坐标轴分别小于 {s['omega_axis_max_arcsec_yr']}）。",
        "inputs": [places, eop, k02, fitm],
        "lean": "ledger/StarFrameSpin.lean"}, stop_needs, stop_needs_zh)
    eo = frontier_if({
        "id": "z12.earth_orbit", "kind": "certain" if certain else "frontier",
        "statement": f"Over 1977-1995 the fitted path of the Earth-Moon barycentre stays within {s['D_max_km']} km of one fixed "
                     f"ellipse with the Sun at a focus; its rate of sweeping area about the Sun stays constant to within "
                     f"{s['eps_area']} of itself; its semi-major axis lies between {s['aE_lo']} and {s['aE_hi']} U and its "
                     f"eccentricity between {s['eE_lo']} and {s['eE_hi']} (U: the unit of length fixed by the convention "
                     f"mu_Sun = (2 pi / 365.25)^2 U^3 d^-2).",
        "statement_zh": f"1977–1995 年拟合出的地月质心路径与一个太阳位于焦点的固定椭圆之差不超过 {s['D_max_km']} 千米；"
                        f"它绕太阳扫过面积的速率在自身的 {s['eps_area']} 以内保持不变；半长轴介于 {s['aE_lo']} 与 {s['aE_hi']} U，"
                        f"偏心率介于 {s['eE_lo']} 与 {s['eE_hi']}（U：由约定 μ☉ = (2π/365.25)² U³ d⁻² 确定的长度单位）。",
        "inputs": [gi_in, fitm],
        "lean": "ledger/EarthOrbit.lean"}, stop_needs, stop_needs_zh)
    lt = frontier_if({
        "id": "z12.light_time", "kind": "certain" if certain else "frontier",
        "statement": f"The places show the delay of light from each planet; fitted as one time per unit of distance, it gives "
                     f"the time light takes to cross Earth's semi-major axis over 1977-1995: between {s['T_lo_s']} and "
                     f"{s['T_hi_s']} s.",
        "statement_zh": f"这些位置显示出来自每颗行星的光的延迟；把它当作单位距离的一个时间来拟合，得到 1977–1995 年光走过地球"
                        f"轨道半长轴所需的时间：介于 {s['T_lo_s']} 与 {s['T_hi_s']} 秒之间。",
        "inputs": [gi_in, eo_in, dict(places, what="the light-time constant tau of the same fit of the USNO places "
                                                    "(README 4.2), at 5 sigma plus the largest variant",
                                      what_zh="同一次 USNO 位置拟合中的光行时间常数 τ（README 4.2），取 5σ 加最大变体"), k02, fitm],
        "lean": "ledger/LightTime.lean"}, stop_needs, stop_needs_zh)
    au = frontier_if({
        "id": "z12.au_km", "kind": "certain" if (certain and r["z11_comparison"]["inside"]) else "frontier",
        "statement": f"With the SI speed of light, the astronomical unit, Earth's semi-major axis over 1977-1995, lies between "
                     f"{s['AU_lo_km']} and {s['AU_hi_km']} km.",
        "statement_zh": f"用 SI 光速，1977–1995 年地球轨道的半长轴即天文单位介于 {s['AU_lo_km']} 与 {s['AU_hi_km']} 千米之间。",
        "inputs": [lt_in, k02, {"class": "M", "what": "AU = c T; monotone interval arithmetic", "what_zh": "AU = cT；单调区间算术"}],
        "lean": "ledger/AuKm.lean"},
        stop_needs + "; and the comparison with z11.sun_distance of README 2.1",
        stop_needs_zh + "；以及 README 2.1 与 z11.sun_distance 的对照")
    gm = frontier_if({
        "id": "z12.sun_gm", "kind": "certain" if au["kind"] == "certain" else "frontier",
        "statement": f"The Sun's gravitational parameter, its acceleration at Earth's semi-major axis times the square of that "
                     f"distance, over 1977-1995, lies between {s['GM_lo']} and {s['GM_hi']} km^3 s^-2.",
        "statement_zh": f"1977–1995 年太阳的引力参数（它在地球轨道半长轴处产生的加速度乘以该距离的平方）介于 {s['GM_lo']} 与 "
                        f"{s['GM_hi']} km³ s⁻² 之间。",
        "inputs": [au_in, eo_in, gi_in, {"class": "M", "what": "GM = mu_Sun a_E^(2-q) (AU_km / a_E)^3 / 86400^2 at the least "
                                                               "favourable ends of AU, a_E and q",
                                         "what_zh": "GM = μ☉ a_E^(2−q) (AU_km/a_E)³ / 86400²，取 AU、a_E 与 q 的最不利端"}],
        "lean": "ledger/SunGm.lean"}, "a certain z12.au_km", "确定的 z12.au_km")
    # amendment 2 (2026-12-26): the laboratory G is measured between kilogram masses over centimetres to metres; using it
    # for the Sun extrapolates it outside its tested domain (E), as K04 does for decay rates. The entry is an inference
    # frontier; the planets' ratios stay certain and their masses in kg join this entry.
    kg_parts = "; ".join(f"{b} {v}" for b, v in s["mass_kg_text"].items())
    kg_parts_zh = "；".join(f"{b} {v}" for b, v in s["mass_kg_text_zh"].items())
    sm = {
        "id": "z12.sun_mass", "kind": "frontier", "frontier": "inference",
        "statement": f"With the laboratory constant of gravitation G (CODATA 2022, cited and not recomputed), the Sun's mass lies "
                     f"between {s['M_lo_kg']} and {s['M_hi_kg']} kg, and the planets' masses (ratio times the Sun's) are: "
                     f"{kg_parts}.",
        "statement_zh": f"用实验室测得的引力常数 G（CODATA 2022，引用、未复算），太阳质量介于 {s['M_lo_kg']} 与 {s['M_hi_kg']} 千克之间；"
                        f"行星质量（质量比乘以太阳质量）为：{kg_parts_zh}。",
        "inputs": [gm_in, k03,
                   {"class": "E", "what": "the constant G measured with torsion balances between laboratory masses (kilograms, "
                                          "centimetres to metres) holds for the Sun and the planets; the fit measures only GM",
                    "what_zh": "用扭秤在实验室质量（千克量级、厘米到米的距离）之间测得的 G 对太阳与行星也成立；拟合只测得 GM"},
                   {"class": "M", "what": "M = GM / G, G at its CODATA value +- 5 sigma", "what_zh": "M = GM/G，G 取 CODATA 值 ± 5σ"}],
        "needs": "a measurement of G, or of a mass in kilograms, at the scale of the Solar System (no gravity-free route to a "
                 "planet's mass in kg is known)",
        "needs_zh": "在太阳系尺度上测得的 G，或以千克计的天体质量（目前没有不经引力得到行星千克质量的路线）",
        "lean": "ledger/SunMass.lean"}
    pm_parts = "; ".join(f"{b} {v}" for b, v in s["mass_ratio_text"].items())
    pm_parts_zh = "；".join(f"{b} {v}" for b, v in s["mass_ratio_text_zh"].items())
    pm = frontier_if({
        "id": "z12.planet_masses", "kind": "certain" if (gi["kind"] == "certain" and s["mass_ratio_text"]) else "frontier",
        "statement": f"The ratio of each planet's constant to the Sun's, from the planets' pulls on one another (route a) and, for "
                     f"Jupiter, Saturn and Uranus, from their moons' orbits (route b): {pm_parts}.",
        "statement_zh": f"每颗行星的常数与太阳常数之比，由行星之间的相互牵引（路线 a）以及木星、土星、天王星卫星的轨道"
                        f"（路线 b）得到：{pm_parts_zh}。",
        "inputs": [gi_in, dict(places, what="route (a): the mass ratios mu_i of the same fit of the USNO places, at 5 "
                                                    "sigma plus the largest variant",
                                      what_zh="路线 (a)：同一次 USNO 位置拟合中的质量比 μ_i，取 5σ 加最大变体"), {"class": "O", "what": "CMC places of Callisto, Ganymede, Titan, Iapetus and Oberon (CDS I/256), "
                                                       "apparent geocentric places of date",
                                  "what_zh": "CMC 测得的木卫四、木卫三、土卫六、土卫八与天卫四的位置（CDS I/256），当日视地心位置",
                                  "source": "CDS I/256"}, fitm],
        "lean": "ledger/PlanetMasses.lean"}, "a certain z12.gravity_index and overlapping routes (README 4.6)",
        "确定的 z12.gravity_index 以及相互重叠的两条路线（README 4.6）")
    beyond = {
        "id": "z12.law_beyond", "kind": "frontier", "frontier": "inference",
        "statement": f"Target beyond the frontier: the same law, with q between {s['q_lo']} and {s['q_hi']}, governs bodies beyond "
                     f"Neptune's distance and outside the Solar System.",
        "statement_zh": f"边界之外的目标：同样的定律（q 介于 {s['q_lo']} 与 {s['q_hi']}）也支配海王星距离以外以及太阳系以外的天体。",
        "inputs": [gi_in, {"class": "H", "what": "the power law measured between 0.39 and 30 U holds at larger distances",
                           "what_zh": "在 0.39 到 30 U 之间测得的幂律在更大的距离上也成立"}],
        "needs": "orbits measured at those distances (wide binaries, the Galaxy's rotation); hypothesised unseen bodies in the outer Solar System",
        "needs_zh": "在那些距离上测得的轨道（宽双星、银河系的转动）；太阳系外围的未知天体假说"}
    prec = {
        "id": "z12.index_precision", "kind": "frontier", "frontier": "measurement",
        "statement": f"Target beyond the measurement frontier: an interval for q narrower than {s['q_lo']}-{s['q_hi']}.",
        "statement_zh": f"测量边界之外的目标：比 {s['q_lo']}–{s['q_hi']} 更窄的 q 区间。",
        "inputs": [gi_in],
        "needs": r["precision_needs"], "needs_zh": r["precision_needs_zh"]}
    d = r["dialogue"]
    gravity_h = {"class": "H", "what": "relativistic N-body dynamics fitted to spacecraft ranging, VLBI and lunar laser ranging",
                 "what_zh": "相对论 N 体动力学，拟合航天器测距、VLBI 与月球激光测距"}
    d1 = {"id": "z12.dlg_de440", "kind": "dialogue_verdict", "verdict": d["d1_verdict"],
          "claim": "IAU 2012 B2 (AU = 149 597 870.7 km, defined); Park, Folkner, Williams & Boggs 2021, AJ 161, 105 (DE440 "
                   "GM_Sun = 132 712 440 041.279 km^3 s^-2); IAU 2009 system of mass ratios (Luzum et al. 2011, CeMDA 110, 293).",
          "statement": f"{d['d1_text']}",
          "statement_zh": f"{d['d1_text_zh']}",
          "inputs": [au_in, gm_in, {"class": "DER", "ref": "z12.planet_masses"}, gravity_h]}
    quasar_h = {"class": "H", "what": "objects at cosmological distances show, on average, no collective rotation",
                "what_zh": "宇宙学距离上的天体平均而言没有集体转动"}
    d2 = {"id": "z12.dlg_frame_spin", "kind": "dialogue_verdict", "verdict": "extended",
          "claim": "Kovalevsky et al. 1997, A&A 323, 620: the Hipparcos frame is tied to the extragalactic frame to within "
                   "+-0.25 mas per year in rotation.",
          "statement": d["d2_text"], "statement_zh": d["d2_text_zh"],
          "inputs": [{"class": "DER", "ref": "z12.star_frame"}, quasar_h]}
    gr_h = {"class": "H", "what": "general relativity (K11, not earned before Z43)", "what_zh": "广义相对论（K11，要到 Z43 才挣得）"}
    d3 = {"id": "z12.dlg_perihelion", "kind": "dialogue_verdict", "verdict": d["d3_verdict"],
          "claim": "General relativity advances Mercury's perihelion by about 43 arcsec per century beyond Newtonian "
                   "perturbations (Einstein 1915; Clemence 1947); a power-law force mimics it with q - 2 of about 1.6 x 10^-7.",
          "statement": d["d3_text"], "statement_zh": d["d3_text_zh"],
          "inputs": [gi_in, gr_h]}
    # README 4.9: every statement from the fit names amendment 1 (referee finding 3)
    for e in (gi, sf, eo, lt, au, gm, sm, pm):
        e["statement"] += " (Fit with amendment 1, README 4.9: free epoch offsets of the two W2J00 instruments.)"
        e["statement_zh"] += "（拟合含修订 1，README 4.9：W2J00 两台仪器的历元偏移自由。）"
    return [gi, sf, eo, lt, au, gm, sm, pm, beyond, prec, d1, d2, d3]


# ------------------------------------------------------------------------------------------------ main
def main(ctx):
    P = dict(PARAMS)
    k = P["k"]
    cfg = dict(pn="80", use_dt=True, offsets="disk", step_d=P["step_d"], clip_k=P["clip_k"], max_clip=P["max_clip"],
               max_clip_set=P["max_clip_set"], max_sigma=P["max_sigma"], moon_gap=P["moon_gap"])
    w1 = text_of(ctx.http(URLS["W1"], label="CDS I/334 W1J00 solar-system places", max_bytes=1_000_000))
    w2 = text_of(ctx.http(URLS["W2"], label="CDS I/334 W2J00 solar-system places", max_bytes=2_000_000))
    cmc = text_of(ctx.http(URLS["CMC"], label="CDS I/256 CMC 1-11 solar-system places", max_bytes=2_000_000))
    c04 = O.parse_c04(text_of(ctx.http(URLS["C04"], label="IERS EOP 20 C04 UT1-UTC", max_bytes=8_000_000)))
    leap = O.parse_leap(text_of(ctx.http(URLS["LEAP"], label="IERS leap seconds", max_bytes=20_000)))
    rows = O.parse_transit(w1, "W1") + O.parse_transit(w2, "W2")
    moon_rows = O.parse_cmc(cmc, set(O.MOONS))
    starts = {}
    for b, num in O.MINOR.items():
        t = text_of(ctx.http(O.HORIZONS_VEC.format(num=num, jd=O.T0_JD), label=f"JPL Horizons start state of {b} "
                             "(search start only)", max_bytes=50_000))
        starts[b] = O.parse_horizons_vector(t)
    ctx.log(f"{len(rows)} transit-circle rows, {len(moon_rows)} CMC moon rows, {len(starts)} minor-planet start states")

    # ---- S2: the pre-registered configuration and amendment 1 (README 4.3 steps 1-3, 4.4, 4.9), same start
    cfgA = dict(cfg, epoch_offsets=["W6", "B7"])
    O._DATA.update(rows=rows, c04=c04, leap=leap, cfgs={"prereg": cfg, "amend1": cfgA}, starts=starts)
    ck = os.environ.get("Z12_CHECKPOINT")        # development only: reuse the fits after a crash in the bookkeeping
    if ck and Path(ck + ".primary.pkl").exists():
        prim = pickle.loads(Path(ck + ".primary.pkl").read_bytes())
    else:
        with ProcessPoolExecutor(max_workers=2, mp_context=mp.get_context("fork")) as ex:
            prim = dict(zip(["prereg", "amend1"], ex.map(O.job, ["primary", "primary"], ["prereg", "amend1"])))
        if ck:
            Path(ck + ".primary.pkl").write_bytes(pickle.dumps(prim))
    report = {}
    for name, o in prim.items():
        ctx.log(f"primary {name}: ok {o['ok']}, {o['seconds']} s" + ("" if o["ok"] else f" ({o['result']['error']})"))
        if not o["ok"]:
            raise SystemExit(f"primary fit {name} failed: {o['result']['error']}")
        rr = o["result"]
        report[name] = dict(stopped=bool(rr.get("stopped")), why=rr.get("why"), moon=rr.get("moon"),
                            gates=rr.get("gates"), converged=bool(rr.get("converged")),
                            parameters={n_: float(rr["theta"][i]) for i, n_ in enumerate(rr["names"])
                                        if n_ in ("q", "tau", "tau_ab", "rot.x", "rot.y", "rot.z", "dt.W6", "dt.B7")
                                        or n_.startswith("mu.")},
                            log=o["log"][-12:])
    use = "amend1"
    rr = prim[use]["result"]
    if rr.get("stopped"):
        raise SystemExit(f"amended primary fit stopped: {rr.get('why')}")
    cfg = cfgA
    model, obs = O.build(rows, cfg, c04, leap)
    model.active_moon.update(rr["active_moon"])
    fit = {k_: rr[k_] for k_ in ("theta", "cov", "res", "w", "active", "finite", "sigma", "converged", "chi2", "rounds", "moon")}
    g0 = rr["gates"]
    sd, cov, F, per_F = O.param_sigma(model, fit, obs)
    th = fit["theta"]
    ctx.log(f"amended primary: chi2 {fit['chi2']:.1f}, clipped {g0['clipped_fraction']:.4f}, failing {g0['failing_sets']}, "
            f"F {F:.3f}; pre-registered: failing {report['prereg']['gates'] and report['prereg']['gates']['failing_sets']}")

    # ---- parallel: uniqueness starts, variants, known answer, minor planets (all in the amended configuration)
    O._DATA.update(cfg=cfg, model=model, obs=obs, fit=fit, theta=th)
    jobs = [("start", tuple(s)) for s in P["starts"]] + [("variant", v) for v in O.VARIANTS] + [("known", 0), ("minor", 0), ("qsplit", 0)]
    if ck and Path(ck + ".jobs.pkl").exists():
        outs = pickle.loads(Path(ck + ".jobs.pkl").read_bytes())
    else:
        with ProcessPoolExecutor(max_workers=P["workers"], mp_context=mp.get_context("fork")) as ex:
            outs = list(ex.map(O.job, [j[0] for j in jobs], [j[1] for j in jobs]))
        if ck:
            Path(ck + ".jobs.pkl").write_bytes(pickle.dumps(outs))
    res = {(o["kind"], str(o["arg"])): o for o in outs}
    for o in outs:
        ctx.log(f"job {o['kind']} {o['arg']}: ok {o['ok']}, {o['seconds']} s" + ("" if o["ok"] else f" ({o['result']['error']})"))

    names = model.names
    ix = model.ix
    keys = ["q", "tau", "tau_ab", "rot.x", "rot.y", "rot.z", "dt.W6", "dt.B7"] + [f"mu.{b}" for b in O.PLANETS]

    # uniqueness (README 4.3 step 4): chi2 of each start's solution under the primary's weights
    w0 = fit["w"]
    m0 = np.isfinite(fit["res"]) & (w0 > 0)
    chi2_p = float(np.sum((fit["res"][m0] * w0[m0]) ** 2))
    uniq = []
    for s in P["starts"]:
        o = res[("start", str(tuple(s)))]
        u = dict(seed=s[0], q0=s[1], ok=o["ok"])
        if o["ok"] and not o["result"].get("stopped"):
            ts = o["result"]["theta"]
            same_moon = o["result"]["active_moon"] == model.active_moon
            rs = model.residuals(ts[None], obs)[0] if same_moon else None
            c2 = float(np.sum((rs[m0] * w0[m0]) ** 2)) if same_moon else float("nan")
            dev = {kk: float(abs(ts[ix[kk]] - th[ix[kk]]) / sd[ix[kk]]) for kk in ["q", "tau"] + [f"mu.{b}" for b in O.PLANETS]}
            u.update(chi2=c2, chi2_rel=(c2 - chi2_p) / chi2_p if same_moon else None, max_dev_sigma=max(dev.values()),
                     dev_sigma=dev, same_moon_terms=same_moon,
                     agrees=bool(same_moon and abs(c2 - chi2_p) <= 1e-3 * chi2_p and max(dev.values()) <= 0.2),
                     lower=bool(same_moon and c2 < chi2_p * (1 - 1e-3)))
        else:
            u.update(agrees=False, lower=False, why=(o["result"].get("why") or o["result"].get("error")))
        uniq.append(u)
    unique_pass = sum(u["agrees"] for u in uniq) >= 2 and not any(u["lower"] for u in uniq)
    ctx.log(f"uniqueness: {[(u['seed'], u.get('chi2_rel'), u.get('max_dev_sigma')) for u in uniq]} -> pass {unique_pass}")

    # variants (README 4.5)
    var = {}
    for v in O.VARIANTS:
        o = res[("variant", v)]
        if not o["ok"]:
            var[v] = dict(ok=False, error=o["result"]["error"], passes=False)
            continue
        rv = o["result"]
        gv = rv["gates"]
        vix = {n: i for i, n in enumerate(rv["names"])}
        var[v] = dict(ok=True, passes=bool(gv["pass_"]), failing_sets=gv["failing_sets"],
                      clipped_fraction=gv["clipped_fraction"], converged=bool(rv.get("converged")),
                      values={kk: float(rv["theta"][vix[kk]]) for kk in keys},
                      shift={kk: float(rv["theta"][vix[kk]] - th[ix[kk]]) for kk in keys},
                      shift_sigma={kk: float((rv["theta"][vix[kk]] - th[ix[kk]]) / sd[ix[kk]]) for kk in keys})
        if v == "V6":
            var[v]["heavy_mu"] = {b: float(rv["theta"][vix[f"mu.{b}"]]) for b in O.HEAVY if f"mu.{b}" in vix}
        if v == "V3":
            var[v]["phase"] = {n: float(rv["theta"][vix[n]]) for n in rv["names"] if n.startswith(("phase.", "defl"))}
    all_var_ok = all(var[v]["passes"] for v in var)

    def delta(kk):
        if not all_var_ok:
            return float("inf"), "a variant failed"
        d = {v: abs(var[v]["shift"][kk]) for v in var}
        vmax = max(d, key=d.get)
        return d[vmax], vmax

    gates_pass = bool(g0["pass_"]) and bool(fit.get("converged"))
    known = res[("known", "0")]["result"] if res[("known", "0")]["ok"] else dict(error=res[("known", "0")]["result"]["error"])
    known_ok = known.get("flag") is False
    certain = gates_pass and unique_pass and all_var_ok and known_ok
    why = []
    if not g0["pass_"]:
        why.append(f"gates (a)-(c): clipped {g0['clipped_fraction']:.4f}, failing sets {g0['failing_sets']}")
    if not unique_pass:
        why.append("uniqueness of README 4.3 step 4 failed")
    if not all_var_ok:
        why.append("variant(s) failed: " + ", ".join(v for v in var if not var[v]["passes"]))
    if not known_ok:
        why.append("known-answer test failed or flagged")

    par = {}
    for kk in keys:
        dd, vmax = delta(kk)
        lo, hi = interval(th[ix[kk]], sd[ix[kk]], dd, k)
        par[kk] = dict(value=float(th[ix[kk]]), sigma=float(sd[ix[kk]]), delta=float(dd), delta_variant=vmax,
                       lo=float(lo), hi=float(hi))
    # S2
    q = par["q"]
    yr_rad_to_arcsec = YEAR_D / O.ARCSEC
    om = {a: dict(lo=par[f"rot.{a}"]["lo"] * yr_rad_to_arcsec, hi=par[f"rot.{a}"]["hi"] * yr_rad_to_arcsec,
                  value=par[f"rot.{a}"]["value"] * yr_rad_to_arcsec, sigma=par[f"rot.{a}"]["sigma"] * yr_rad_to_arcsec)
          for a in "xyz"}
    omega_axis_max = max(max(abs(om[a]["lo"]), abs(om[a]["hi"])) for a in "xyz")
    # a rotation about an oblique axis: the largest norm over the corners of the three intervals (referee finding 2)
    omega_max = math.sqrt(sum(max(abs(om[a]["lo"]), abs(om[a]["hi"])) ** 2 for a in "xyz"))
    sets = np.concatenate([obs["set_ra"], obs["set_de"]])
    rms = {}
    for b in ["Sun"] + O.PLANETS:
        if b == "EMB":
            continue
        bi = -1 if b == "Sun" else O.PLANETS.index(b)
        m = np.concatenate([obs["body"] == bi] * 2) & fit["active"]
        rms[b] = float(np.sqrt(np.mean(fit["res"][m] ** 2)))
    rms_set = {}
    for g, name in enumerate(obs["set_names"]):
        m = (sets == g) & fit["active"]
        if m.any():
            rms_set[name] = float(np.sqrt(np.mean(fit["res"][m] ** 2)))
    ctx.log(f"S2: q {q['lo']:.9f} .. {q['hi']:.9f}; Omega_max {omega_max:.4f} arcsec/yr")

    # ---- S3 Earth's orbit
    t_lo, t_hi = float(obs["t"].min()), float(obs["t"].max())
    eo0, eo_sd = O.earth_orbit_sigma(model, th, cov, t_lo, t_hi)
    eo_var = {}
    for v in var:
        if var[v].get("ok"):
            rv = res[("variant", v)]["result"]
            mv = O.Model(rv["bodies"], rv["nm"], [n[4:-3] for n in rv["names"] if n.startswith("off.") and n.endswith(".ra")],
                         dict(cfg, **O.VARIANTS[v]))
            mv.active_moon.update(rv["active_moon"])
            t, p, vv = O.emb_path(mv, rv["theta"][None], t_lo, t_hi)
            eo_var[v] = O.earth_orbit(t, p[0], vv[0])
    eo_iv = {}
    for kk in ("D_max_U", "eps_area", "a_E", "e_E", "ratio"):
        dd = max(abs(eo_var[v][kk] - eo0[kk]) for v in eo_var) if all_var_ok else float("inf")
        lo, hi = interval(eo0[kk], eo_sd[kk], dd, k)
        eo_iv[kk] = dict(value=eo0[kk], sigma=eo_sd[kk], delta=dd, lo=lo, hi=hi)
    # ---- S4
    tau = par["tau"]
    aE = eo_iv["a_E"]
    T_lo, T_hi = tau["lo"] * aE["lo"] * DAY_S, tau["hi"] * aE["hi"] * DAY_S
    AU_lo, AU_hi = C_KMS * T_lo, C_KMS * T_hi
    eE = eo_iv["e_E"]
    clamp = lambda e: min(max(e, 0.0), 1.0)                      # an unbounded interval stays unbounded below
    b_lo = AU_lo * math.sqrt(1 - clamp(eE["hi"]) ** 2) / 1e6
    b_hi = AU_hi * math.sqrt(1 - clamp(eE["lo"]) ** 2) / 1e6
    z11_inside = Z11_DIST_MKM[0] <= b_lo and b_hi <= Z11_DIST_MKM[1]
    ctx.log(f"S4: T {T_lo:.3f} .. {T_hi:.3f} s; AU {AU_lo:.0f} .. {AU_hi:.0f} km; semi-minor {b_lo:.2f}..{b_hi:.2f} Mkm "
            f"inside z11 {z11_inside}")
    # ---- S5
    gms = []
    for A in (AU_lo, AU_hi):
        for a in (aE["lo"], aE["hi"]):
            for qq in (q["lo"], q["hi"]):
                gms.append(O.MU_SUN * a ** (2 - qq) * (A / a) ** 3 / DAY_S ** 2)
    GM_lo, GM_hi = min(gms), max(gms)
    G_lo, G_hi = G_CODATA[0] - k * G_CODATA[1], G_CODATA[0] + k * G_CODATA[1]
    M_lo, M_hi = GM_lo * 1e9 / G_hi, GM_hi * 1e9 / G_lo
    ctx.log(f"S5: GM {GM_lo:.6e} .. {GM_hi:.6e} km3/s2; M {M_lo:.5e} .. {M_hi:.5e} kg")

    # ---- S6 (b): moons, with the planet from the primary and from every variant
    moons = {}
    for mn in O.MOONS:
        f0 = O.fit_moon(model, th, mn, moon_rows, t_lo, t_hi, clip_k=P["clip_k"], log=ctx.log)
        dv = {}
        for v in var:
            if var[v].get("ok"):
                rv = res[("variant", v)]["result"]
                mv = O.Model(rv["bodies"], rv["nm"], [n[4:-3] for n in rv["names"] if n.startswith("off.") and n.endswith(".ra")],
                             dict(cfg, **O.VARIANTS[v]))
                mv.active_moon.update(rv["active_moon"])
                fv = O.fit_moon(mv, rv["theta"], mn, moon_rows, t_lo, t_hi, clip_k=P["clip_k"])
                dv[v] = fv["mu_ratio"] - f0["mu_ratio"]
        dd = max(abs(x) for x in dv.values()) if all_var_ok else float("inf")
        lo, hi = interval(f0["mu_ratio"], f0["mu_ratio_sd"], dd + P["moon_floor"] * abs(f0["mu_ratio"]), k)
        moons[mn] = dict(planet=O.MOONS[mn], n=f0["n"], period_d=f0["period_d"], a_U=f0["a_U"], e=f0["e"],
                         sigma_arcsec=f0["sigma"], clipped_fraction=f0["clipped_fraction"], converged=f0["converged"],
                         stop=bool(f0["stop"]), mu_ratio=f0["mu_ratio"], mu_ratio_sd=f0["mu_ratio_sd"], delta=dd,
                         delta_by_variant=dv, lo=lo, hi=hi, start=f0["start"], chi2=f0["chi2"], sigma_other_start=f0["sigma_other_start"],
                         F=f0["F"], mu_ratio_sd_raw=f0["mu_ratio_sd_raw"])
    route_b = {}
    for pl in ("Jupiter", "Saturn", "Uranus"):
        ms = [m for m in moons.values() if m["planet"] == pl and not m["stop"]]
        if not ms:
            route_b[pl] = dict(frontier=True, why="every moon stopped")
            continue
        lo, hi = max(m["lo"] for m in ms), min(m["hi"] for m in ms)
        route_b[pl] = dict(lo=lo, hi=hi, empty=bool(lo > hi), moons=[mn for mn in moons if moons[mn]["planet"] == pl])
    # S6 (a) and the cross-check
    masses, mtext, mtext_zh, kgtext, kgtext_zh = {}, {}, {}, {}, {}
    for b in O.PLANETS:
        a_ = par[f"mu.{b}"]
        e = dict(route_a=dict(lo=a_["lo"], hi=a_["hi"], value=a_["value"], sigma=a_["sigma"], delta=a_["delta"],
                              delta_variant=a_["delta_variant"]))
        rb = route_b.get(b)
        if rb and "lo" in rb:
            e["route_b"] = rb
            e["overlap"] = bool(not rb["empty"] and rb["lo"] <= a_["hi"] and a_["lo"] <= rb["hi"])
        e["stated"] = bool(a_["lo"] > 0 and e.get("overlap", True))
        if e["stated"]:
            e["kg"] = [a_["lo"] * M_lo, a_["hi"] * M_hi]
            txt = f"(a) {lo_s(a_['lo'], sig=5, sci=True)} to {hi_s(a_['hi'], sig=5, sci=True)}"
            if rb and "lo" in rb and not rb["empty"]:
                txt += f", (b) {lo_s(rb['lo'], sig=6, sci=True)} to {hi_s(rb['hi'], sig=6, sci=True)}"
                e["kg_b"] = [rb["lo"] * M_lo, rb["hi"] * M_hi]
            kg = f"{lo_s(e['kg'][0], sig=4, sci=True)} to {hi_s(e['kg'][1], sig=4, sci=True)} kg"
            name = "Earth+Moon" if b == "EMB" else b
            zh = {"Mercury": "水星", "Venus": "金星", "EMB": "地球+月球", "Mars": "火星", "Jupiter": "木星",
                  "Saturn": "土星", "Uranus": "天王星", "Neptune": "海王星"}[b]
            mtext[name], mtext_zh[zh] = txt, txt
            kgtext[name], kgtext_zh[zh] = kg, kg
        masses[b] = e
    # ---- comparisons, dialogue, exploration
    x2 = dict(ratio_lo=eo_iv["ratio"]["lo"], ratio_hi=eo_iv["ratio"]["hi"], z11=Z11_ORBIT_SHAPE,
              overlap=bool(eo_iv["ratio"]["lo"] <= Z11_ORBIT_SHAPE[1] and Z11_ORBIT_SHAPE[0] <= eo_iv["ratio"]["hi"]))
    minor = res[("minor", "0")]["result"]
    # amendment 2, exploration X3 (decided 2026-12-26, after the entries were known): does one power hold inside and
    # outside? The outer planets (Jupiter-Neptune) feel every pull with q + dq; reported, never an input.
    qs = res[("qsplit", "0")]
    if qs["ok"]:
        qr = qs["result"]
        qi = qr["names"].index("q")
        di = qr["names"].index("dq_out")
        sq = qr["sigma_param"]
        x3 = dict(q_inner=float(qr["theta"][qi]), sigma_q_inner=float(sq[qi]), dq_out=float(qr["theta"][di]),
                  sigma_dq_out=float(sq[di]), q_outer=float(qr["theta"][qi] + qr["theta"][di]),
                  passed_gates=bool(qr["gates"]["pass_"]),
                  dq_over_5sigma=float(abs(qr["theta"][di]) / (5 * sq[di])) if sq[di] > 0 else None,
                  same_power=bool(abs(qr["theta"][di]) <= 5 * sq[di]))
    else:
        x3 = dict(error=qs["result"].get("error"))
    ctx.log(f"X3 q split: {x3}")
    d1_in = {"AU": AU_lo <= IAU_AU_KM <= AU_hi, "GM": GM_lo <= DE440_GM <= GM_hi}
    for b, inv in IAU2009_INV.items():
        # every route (a) interval, stated or not, and every route (b) interval (referee finding 8)
        d1_in[b] = bool(masses[b]["route_a"]["lo"] <= 1 / inv <= masses[b]["route_a"]["hi"])
        if b in route_b and "lo" in route_b[b] and not route_b[b]["empty"]:
            d1_in[f"{b} (b)"] = bool(route_b[b]["lo"] <= 1 / inv <= route_b[b]["hi"])
    d1_ok = all(d1_in.values())
    outside = [kk for kk, v in d1_in.items() if not v]
    q_width = q["hi"] - q["lo"]
    dialogue = dict(
        d1_verdict="proved" if d1_ok else "refuted", d1_inside=d1_in,
        d1_text=(f"The IAU astronomical unit (149 597 870.7 km) lies {'inside' if d1_in['AU'] else 'outside'} our "
                 f"{lo_s(AU_lo, 0)}-{hi_s(AU_hi, 0)} km; DE440's GM of the Sun lies {'inside' if d1_in['GM'] else 'outside'} our "
                 f"{lo_s(GM_lo, sig=7, sci=True)}-{hi_s(GM_hi, sig=7, sci=True)} km^3 s^-2; the IAU 2009 mass ratios of all eight planets "
                 + ("lie inside our route (a) and route (b) intervals." if not [x for x in outside if x not in ('AU', 'GM')]
                    else "are not all inside; outside: " + ", ".join(x for x in outside if x not in ('AU', 'GM')) + ".")
                 + " Their precision rests on relativistic dynamics and spacecraft ranging."),
        d1_text_zh=(f"IAU 的天文单位（149 597 870.7 km）{'在' if d1_in['AU'] else '不在'}我们的 {lo_s(AU_lo, 0)}–{hi_s(AU_hi, 0)} km 之内；"
                    f"DE440 的太阳 GM {'在' if d1_in['GM'] else '不在'}我们的 {lo_s(GM_lo, sig=7, sci=True)}–{hi_s(GM_hi, sig=7, sci=True)} km³ s⁻² 之内；"
                    f"IAU 2009 的行星质量比"
                    + ("全部落在我们路线 (a) 与路线 (b) 的区间内。" if not [x for x in outside if x not in ('AU', 'GM')]
                       else "以下几个落在区间外：" + "、".join(x for x in outside if x not in ('AU', 'GM')) + "。")
                    + "它们的精度依赖相对论动力学与航天器测距。"),
        d2_text=(f"Our dynamical bound on the rotation of the W1J00/W2J00 star frame, {hi_s(omega_max, sig=3)} arcsec per year, "
                 f"is {omega_max * 1000 / HIPPARCOS_SPIN_MAS:.0f} times the Hipparcos tie to the quasars (0.25 mas per "
                 f"year); the two routes reach the same frame property, ours from the planets' motions alone."),
        d2_text_zh=(f"我们由动力学得到的 W1J00/W2J00 恒星参考架转动上限为每年 {hi_s(omega_max, sig=3)} 角秒，是依巴谷与类星体连接精度"
                    f"（每年 0.25 mas）的 {omega_max * 1000 / HIPPARCOS_SPIN_MAS:.0f} 倍；两条路线到达同一个参考架性质，"
                    f"我们的只用行星的运动。"),
        d3_verdict="beyond_frontier" if q_width > GR_Q_SHIFT else "extended",
        d3_text=(f"Our q interval is {q_width:.2e} wide, "
                 + ("wider than the 1.6e-7 by which a power law would mimic the relativistic advance of Mercury's perihelion: "
                    "the relativistic correction lies beyond this frontier." if q_width > GR_Q_SHIFT else
                    "narrower than the 1.6e-7 by which a power law would mimic the relativistic advance of Mercury's perihelion.")),
        d3_text_zh=(f"我们的 q 区间宽 {q_width:.2e}，"
                    + ("比幂律模仿水星近日点相对论进动所需的 1.6 × 10⁻⁷ 更宽：相对论修正在这条边界之外。" if q_width > GR_Q_SHIFT else
                       "比幂律模仿水星近日点相对论进动所需的 1.6 × 10⁻⁷ 更窄。")))
    # what limits q (z12.index_precision)
    stat_q = k * q["sigma"]
    pn = (f"q's interval is {q_width:.2e} wide: 5 sigma = {stat_q:.2e} (statistical, with inflation F = {F:.2f}) and the largest "
          f"variant {q['delta_variant']} shifting q by {q['delta']:.2e}; narrower needs "
          + ("data with smaller time-correlated errors (radar ranging, longer arcs)" if stat_q >= q["delta"] else
             f"a better account of what {q['delta_variant']} bounds"))
    pn_zh = (f"q 的区间宽 {q_width:.2e}：5σ = {stat_q:.2e}（统计部分，放大因子 F = {F:.2f}），影响最大的变体 {q['delta_variant']} 使 q 移动 "
             f"{q['delta']:.2e}；更窄需要"
             + ("时间相关误差更小的数据（雷达测距、更长的弧段）" if stat_q >= q["delta"] else f"更好地处理 {q['delta_variant']} 所界定的因素"))

    statement = dict(
        q_lo=lo_s(q["lo"], 8), q_hi=hi_s(q["hi"], 8), rms_by_body={b: round(v, 2) for b, v in rms.items()},
        omega_max_arcsec_yr=hi_s(omega_max, sig=3), omega_axis_max_arcsec_yr=hi_s(omega_axis_max, sig=3),
        D_max_km=hi_s(eo_iv["D_max_U"]["hi"] * AU_hi / eo_iv["a_E"]["lo"], sig=3), eps_area=hi_s(eo_iv["eps_area"]["hi"], sig=3),
        aE_lo=lo_s(aE["lo"], 8), aE_hi=hi_s(aE["hi"], 8), eE_lo=lo_s(eE["lo"], 6), eE_hi=hi_s(eE["hi"], 6),
        T_lo_s=lo_s(T_lo, 3), T_hi_s=hi_s(T_hi, 3), AU_lo_km=lo_s(AU_lo, 0), AU_hi_km=hi_s(AU_hi, 0),
        GM_lo=lo_s(GM_lo, sig=7, sci=True), GM_hi=hi_s(GM_hi, sig=7, sci=True),
        M_lo_kg=lo_s(M_lo, sig=6, sci=True), M_hi_kg=hi_s(M_hi, sig=6, sci=True),
        mass_ratio_text=mtext, mass_ratio_text_zh=mtext_zh, mass_kg_text=kgtext, mass_kg_text_zh=kgtext_zh)
    r = dict(certain=bool(certain), why_not_certain="; ".join(why), statement=statement,
             z11_comparison=dict(semi_minor_mkm=[b_lo, b_hi], z11=Z11_DIST_MKM, inside=bool(z11_inside)),
             dialogue=dialogue, precision_needs=pn, precision_needs_zh=pn_zh)

    # residuals for the figures
    M = len(obs["t"])
    resid = dict(t=obs["t"].tolist(), body=obs["body"].tolist(), tel=obs["tel"],
                 ra=[None if not np.isfinite(x) else round(float(x), 3) for x in fit["res"][:M]],
                 de=[None if not np.isfinite(x) else round(float(x), 3) for x in fit["res"][M:]],
                 active_ra=fit["active"][:M].tolist(), active_de=fit["active"][M:].tolist())
    ua, geo = model.geometry(th[None], obs)
    resid["rho_U"] = [round(float(x), 5) for x in geo["rho"][0]]
    ctx.save("residuals", resid)
    tt, pp, vv = O.emb_path(model, th[None], t_lo, t_hi)
    el = O.ellipse_fit(pp[0])
    ctx.save("earth_path", dict(t=tt[::5].tolist(), x=pp[0, ::5, 0].round(7).tolist(), y=pp[0, ::5, 1].round(7).tolist(),
                                z=pp[0, ::5, 2].round(7).tolist(), r=np.linalg.norm(pp[0, ::5], axis=1).round(8).tolist(),
                                h=np.linalg.norm(np.cross(pp[0], vv[0]), axis=1)[::5].round(10).tolist(),
                                ellipse=dict(p=el["p"], e=el["e"], varpi=el["varpi"], a=el["a"], normal=el["normal"].tolist())))
    orbits = dict(
        params=P, cfg={kk: v for kk, v in cfg.items()}, configurations=report, amendment="amend1 (README 4.9)", n_obs=M, n_coords=int(np.isfinite(fit["res"]).sum()),
        n_params_free=len(O.free_list(model)), names=names,
        theta=[float(x) for x in th], sigma=[float(x) for x in sd], F=F, F_by_set={obs["set_names"][g]: v for g, v in per_F.items()},
        chi2=fit["chi2"], converged=bool(fit.get("converged")), rounds=fit["rounds"], moon=fit["moon"],
        active_moon=model.active_moon, gates=g0, gates_pass=gates_pass, uniqueness=dict(starts=uniq, chi2_primary=chi2_p,
                                                                                          passes=bool(unique_pass)),
        variants=var, all_variants_pass=bool(all_var_ok), known_answer=known, parameters=par,
        S2=dict(q=q, omega_arcsec_yr=om, omega_max_arcsec_yr=omega_max, omega_axis_max_arcsec_yr=omega_axis_max,
                rms_arcsec=rms, rms_by_set_arcsec=rms_set),
        S3=dict(primary=eo0, sigma=eo_sd, by_variant=eo_var, interval=eo_iv, D_max_km_hi=eo_iv["D_max_U"]["hi"] * AU_hi / eo_iv["a_E"]["lo"]),
        S4=dict(T_lo_s=T_lo, T_hi_s=T_hi, AU_lo_km=AU_lo, AU_hi_km=AU_hi, tau=tau,
                light_time_to_planets_min={b: [float(np.min(geo["rho"][0][obs["body"] == O.PLANETS.index(b)]) * tau["value"] * DAY_S / 60),
                                               float(np.max(geo["rho"][0][obs["body"] == O.PLANETS.index(b)]) * tau["value"] * DAY_S / 60)]
                                           for b in O.PLANETS if b != "EMB"}),
        S5=dict(GM_lo=GM_lo, GM_hi=GM_hi, G=G_CODATA, M_lo_kg=M_lo, M_hi_kg=M_hi),
        S6=dict(masses=masses, moons=moons, route_b=route_b),
        z11_comparison=r["z11_comparison"], certain=bool(certain), why_not_certain=r["why_not_certain"],
        statement=statement)
    ctx.save("orbits", orbits)
    ctx.save("exploration", dict(x1_minor_planets=minor, x2_orbit_ratio=x2, x3_q_split=x3,
                                 planets_sigma={obs["set_names"][g]: s for g, s in fit["sigma"].items()}))
    ctx.save("dialogue", dialogue)

    fw = L.load_framework(ctx.path.parent / "013-z00-zero-assumption-framework" / "framework.yaml")
    led = {"track": "main", "framework_version": fw["version"], "entries": entries(r)}
    ctx.save("ledger", led)
    ledgers = L.load_ledgers(ctx.path.parent)
    ledgers[ctx.path.name] = led
    errors = L.ledger_errors(ledgers, fw)
    ctx.log(f"ledger: {len(errors)} problems over {len(ledgers)} series ledgers")
    summary = dict(framework_version=fw["version"], certain=bool(certain), why_not_certain=r["why_not_certain"],
                   q=[statement["q_lo"], statement["q_hi"]], omega_max_arcsec_yr=statement["omega_max_arcsec_yr"],
                   T_s=[statement["T_lo_s"], statement["T_hi_s"]], AU_km=[statement["AU_lo_km"], statement["AU_hi_km"]],
                   GM=[statement["GM_lo"], statement["GM_hi"]], M_kg=[statement["M_lo_kg"], statement["M_hi_kg"]],
                   z11_inside=bool(z11_inside), dialogue={"d1": dialogue["d1_verdict"], "d3": dialogue["d3_verdict"]},
                   known_answer_flag=known.get("flag"), ledger_ok=not errors, errors=errors)
    ctx.save("summary", summary)
    return summary
