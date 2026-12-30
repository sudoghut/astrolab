"""Zero-assumption Z21 · The sphere of geometric distances

From the parallaxes Gaia DR4 fitted to 66 months of positions, the Earth's orbit and astronomical unit earned in Z12,
and geometry: the residual parallax offset c (after Gaia's own tentative bias b) bounded from above by two populations
whose true parallaxes can only be >= 0 (Gaia-CRF4 quasars, LMC stars) and from below only if the quasars are farther
than 100 kpc (a named frontier); the sign test that selects finite distances; Proxima Centauri's distance in pc, km
and light-years; how many sources of a fixed random sample have certain distances; and the drawn surface beyond which
they stop being certain (the measurement frontier), by magnitude and direction.
Pre-registration: README sections 1-4 (2026-12-30).

Run with:      python -m astrolab run 018-z21-sphere-of-geometric-distances
Explore with:  python -m astrolab explore 018 --tag <topic> --set KEY=VALUE
"""
import json
import math

import numpy as np

from astrolab import ledger as L

# Tunable knobs (AGENTS.md section 2). Read inside main() at call time.
PARAMS = {
    "k": 5,                 # multiple of sigma in every interval (framework C2)
    "delta_c": 0.020,       # mas: how far b's variation may be wrong for any source (README 4.4)
    "q_max": 0.010,         # mas: threshold of the named disjunct of S3 (quasars farther than 100 kpc)
    "u_floor": 1.5,         # minimum inflation of the formal parallax errors (README 4.2)
    "ruwe_max": 1.4,
    "sample_level": 10,     # amendment 1 (README 4.9): the sample is every source in random HEALPix cells of this level
    "sample_cells": 2000,   # how many cells, drawn without replacement with seed 21
    "sample_batch": 100,    # cells per query
    "min_bin": 1000,        # minimum sources in a quasar or LMC bin
    "rows_saved_cells": 40, # sources of the first cells drawn are written to results/ row by row
    "tolerances": [2.0, 1.1],
}

TAP_MAX = 60000
SRC_L1 = 2 ** 35 * 4 ** 11          # source_id width of one HEALPix level-1 pixel (48 pixels)
LMC_CENTRE = (80.894, -69.756)
LMC_PM = (1.85, 0.30)
PROXIMA = (217.4289, -62.6795)
PLEIADES = (56.75, 24.12)
PLEIADES_PM = (19.9, -45.4)
PC_AU = 206264.806247               # astronomical units per parsec (1 au / 1 arcsec)
C_KMS = 299792.458                  # K02 (SI)
JYEAR_S = 365.25 * 86400.0          # K01

# Dialogue values (README 2.4; never inputs). Verified in log.md.
PLEIADES_CLAIMS = [
    {"who": "van Leeuwen 2009 (Hipparcos new reduction)", "ref": "A&A 497, 209", "pc": 1000 / 8.32, "pc_err": 1.9},
    {"who": "Melis et al. 2014 (VLBI)", "ref": "Science 345, 1029", "pc": 136.2, "pc_err": 1.2},
    {"who": "Alfonso & Garcia-Varela 2023 (Gaia DR3)", "ref": "A&A 677, A163", "pc": 135.74, "pc_err": 0.10},
]
PROXIMA_DR4_PAPER = (768.063, 0.012)  # mas, arXiv:2612.03619 Table 1 (bias-corrected at the epoch level)


def floor_to(x, step):
    return math.floor(x / step + 1e-9) * step


def ceil_to(x, step):
    return math.ceil(x / step - 1e-9) * step


# ---------------------------------------------------------------- queries

AGG = ("COUNT(*) AS n, SUM(1.0 / (s.parallax_error * s.parallax_error)) AS sw, "
       "SUM((s.parallax - s.tentative_parallax_bias) / (s.parallax_error * s.parallax_error)) AS swx, "
       "SUM(POWER(s.parallax - s.tentative_parallax_bias, 2) / (s.parallax_error * s.parallax_error)) AS swxx")


def qso_query(chunk, ruwe, lo=None, hi=None):
    lo = chunk * SRC_L1 if lo is None else lo
    hi = (chunk + 1) * SRC_L1 if hi is None else hi
    return (f"SELECT q.in_crf4 AS crf, s.astrometric_params AS ap, FLOOR(s.phot_g_mean_mag * 2) AS gbin, "
            f"FLOOR(SIN(RADIANS(s.ecl_lat)) * 5) AS ebin, FLOOR(s.nu_eff_used_in_astrometry * 10) AS nbin, {AGG} "
            f"FROM gaiadr4.gaia_crf4 AS q JOIN gaiadr4.gaia_source AS s ON q.source_id = s.source_id "
            f"WHERE q.source_id >= {lo} AND q.source_id < {hi} "
            f"AND s.astrometric_params IN (31, 95) AND s.ruwe < {ruwe} AND s.tentative_parallax_bias IS NOT NULL "
            f"AND s.phot_g_mean_mag >= 14.0 AND s.phot_g_mean_mag < 21.5 "
            f"GROUP BY crf, ap, gbin, ebin, nbin")


def offset_point(ra0, dec0, sep_deg, pa_deg):
    """Point at angular distance sep from (ra0, dec0) at position angle pa (east of north)."""
    r0, d0, s, p = map(math.radians, (ra0, dec0, sep_deg, pa_deg))
    d = math.asin(math.sin(d0) * math.cos(s) + math.cos(d0) * math.sin(s) * math.cos(p))
    ra = r0 + math.atan2(math.sin(p) * math.sin(s) * math.cos(d0), math.cos(s) - math.sin(d0) * math.sin(d))
    return math.degrees(ra) % 360.0, math.degrees(d)


def lmc_cones():
    return [offset_point(*LMC_CENTRE, 3.5, pa) for pa in range(0, 360, 45)]


def lmc_query(ra, dec, ruwe):
    return (f"SELECT FLOOR(s.phot_g_mean_mag * 2) AS gbin, {AGG} FROM gaiadr4.gaia_source AS s "
            f"WHERE 1 = CONTAINS(POINT(s.ra, s.dec), CIRCLE({ra:.4f}, {dec:.4f}, 0.3)) "
            f"AND s.astrometric_params IN (31, 95) AND s.ruwe < {ruwe} AND s.tentative_parallax_bias IS NOT NULL "
            f"AND POWER(s.pmra - {LMC_PM[0]}, 2) + POWER(s.pmdec - {LMC_PM[1]}, 2) < 1.0 "
            f"AND s.phot_g_mean_mag >= 13.0 AND s.phot_g_mean_mag < 20.5 GROUP BY gbin")


SAMPLE_COLS = ("source_id, phot_g_mean_mag AS g, astrometric_params AS ap, parallax AS plx, parallax_error AS eplx, "
               "tentative_parallax_bias AS tpb, ruwe, l, b AS glat")
SAMPLE_SEED = 21


def sample_cells(level, n):
    """The sample's HEALPix cells (nested, level `level`), in the order drawn: a uniform draw without replacement, so
    every source of the catalogue has the same chance n / (12 4^level) of being in the sample."""
    return [int(x) for x in np.random.default_rng(SAMPLE_SEED).choice(12 * 4 ** level, size=n, replace=False)]


def sample_query(cells, level, ruwe):
    """Every five- or six-parameter source with RUWE < ruwe in the given cells (source_id ranges, indexed)."""
    step = 2 ** 35 * 4 ** (12 - level)
    w = " OR ".join(f"(source_id >= {c * step} AND source_id < {(c + 1) * step})" for c in cells)
    return (f"SELECT {SAMPLE_COLS} FROM gaiadr4.gaia_source WHERE ({w}) "
            f"AND astrometric_params IN (31, 95) AND ruwe < {ruwe}")


def proxima_query():
    return (f"SELECT source_id, ra, dec, phot_g_mean_mag AS g, astrometric_params AS ap, parallax AS plx, "
            f"parallax_error AS eplx, tentative_parallax_bias AS tpb, ruwe FROM gaiadr4.gaia_source "
            f"WHERE 1 = CONTAINS(POINT(ra, dec), CIRCLE({PROXIMA[0]}, {PROXIMA[1]}, 0.1)) AND parallax > 500")


def pleiades_query(ruwe):
    return (f"SELECT source_id, phot_g_mean_mag AS g, parallax AS plx, parallax_error AS eplx, "
            f"tentative_parallax_bias AS tpb FROM gaiadr4.gaia_source "
            f"WHERE 1 = CONTAINS(POINT(ra, dec), CIRCLE({PLEIADES[0]}, {PLEIADES[1]}, 3.0)) "
            f"AND POWER(pmra - {PLEIADES_PM[0]}, 2) + POWER(pmdec - ({PLEIADES_PM[1]}), 2) < 25 "
            f"AND parallax > 5 AND parallax < 10 AND astrometric_params IN (31, 95) AND ruwe < {ruwe}")


# ---------------------------------------------------------------- bins

def bin_stats(rows, k, min_n):
    """rows: dicts with n, sw, swx, swxx summed per bin. Returns per-bin Z, u, s (mas) for bins with n >= min_n."""
    out = []
    for r in rows:
        n, sw, swx, swxx = r["n"], r["sw"], r["swx"], r["swxx"]
        if n < min_n or sw <= 0:
            continue
        z = swx / sw
        chi2 = max(swxx - swx * swx / sw, 0.0)
        u = math.sqrt(chi2 / (n - 1))
        s = u / math.sqrt(sw)
        out.append({**{kk: r[kk] for kk in r if kk not in ("sw", "swx", "swxx")}, "z": z, "u": u, "s": s,
                    "hi": z + k * s, "lo": z - k * s})
    return out


def sum_rows(df, keys):
    g = df.groupby(keys, dropna=False)[["n", "sw", "swx", "swxx"]].sum().reset_index()
    return [dict(zip(g.columns, [x.item() if hasattr(x, "item") else x for x in row])) for row in g.itertuples(index=False)]


# ---------------------------------------------------------------- per-source intervals

def intervals(plx, e, tpb, C, u, k, delta, bmax):
    """Conservative interval of the true parallax (mas) for arrays; null b -> b = 0 and delta + max|b|."""
    nullb = ~np.isfinite(tpb)
    b = np.where(nullb, 0.0, tpb)
    d = np.where(nullb, delta + bmax, delta)
    lo = plx - b - C[1] - k * u * e - d
    hi = plx - b - C[0] + k * u * e + d
    return lo, hi


def counts(lo, hi, tolerances):
    pos = lo > 0
    out = {"n": int(lo.size), "n_pos": int(pos.sum()), "n_neg": int((hi < 0).sum())}
    for R in tolerances:
        out[f"n_{R:g}"] = int((pos & (hi <= R * lo)).sum())
    return out


def radii(W, R):
    """Sphere radius (pc) for interval width W (mas): certain within R out to 2(R-1)/((R+1)W); finite out to 2/W."""
    if R is None:
        return 2000.0 / W
    return 2000.0 * (R - 1) / ((R + 1) * W)


def sphere_table(g, W, tolerances):
    rows = []
    for m in range(3, 21):
        sel = (g >= m) & (g < m + 1)
        if sel.sum() < 20:
            continue
        w = np.median(W[sel])
        rows.append({"g": m, "n": int(sel.sum()), "W_med_mas": float(w), "D_inf_pc": radii(w, None),
                     **{f"D_{R:g}_pc": radii(w, R) for R in tolerances}})
    return rows


def sky_map(l, b, g, W, R, nside=4, gband=(15.0, 16.0)):
    from astropy import units as u
    from astropy.coordinates import Galactic
    from astropy_healpix import HEALPix
    hp = HEALPix(nside=nside, order="nested", frame=Galactic())
    sel = (g >= gband[0]) & (g < gband[1])
    pix = hp.lonlat_to_healpix(l[sel] * u.deg, b[sel] * u.deg)
    D = radii(W[sel], R)
    out = []
    for p in range(hp.npix):
        m = pix == p
        lon, lat = hp.healpix_to_lonlat(p)
        out.append({"pix": p, "l": float(lon.to(u.deg).value), "b": float(lat.to(u.deg).value), "n": int(m.sum()),
                    "D_pc": float(np.median(D[m])) if m.sum() >= 5 else None})
    return out


# ---------------------------------------------------------------- ledger

def read_z12():
    import pathlib
    led = json.loads((pathlib.Path(__file__).parent.parent / "015-z12-solar-system-scale-and-gravity" / "results" /
                      "ledger.json").read_text(encoding="utf-8"))
    st = next(e for e in led["entries"] if e["id"] == "z12.au_km")["statement"]
    import re
    a_lo, a_hi = [float(x) for x in re.search(r"between (\d+) and (\d+) km", st).groups()]
    return a_lo, a_hi


def entries(s):
    der = lambda ref: {"class": "DER", "ref": ref}
    gaia_o = {"class": "O", "what": "Gaia DR4 five- and six-parameter parallaxes with RUWE < 1.4, minus Gaia's tentative bias b, "
                                    "intervals at 5 u sigma + delta_c (u = %.3f, delta_c = %.3f mas); the instrument is trusted "
                                    "(Z00 2.1), its net systematic measured as c" % (s["u"], s["delta_c"]),
              "what_zh": "Gaia DR4 五参数与六参数解的视差（RUWE < 1.4）减去 Gaia 的暂定偏差 b，区间取 5uσ + δ_c"
                         "（u = %.3f，δ_c = %.3f mas）；仪器被信任（Z00 2.1），其净系统误差作为 c 测量" % (s["u"], s["delta_c"]),
              "source": "ESA Gaia archive, gaiadr4.gaia_source (all sources in %d random HEALPix level-%d cells)"
                        % (s["sample_cells"], s["sample_level"])}
    qso_o = {"class": "O", "what": "Gaia-CRF4 sources: weighted mean of parallax - b per G bin and solution type, inflated by the "
                                   "bin's unit-weight error, at +- 5 s (in_crf4 and all rows, the wider)",
             "what_zh": "Gaia-CRF4 源：按 G 箱与解类型的 parallax − b 加权平均，用该箱的单位权误差放大，取 ± 5s（in_crf4 与全部行取宽者）",
             "source": "ESA Gaia archive, gaiadr4.gaia_crf4 joined to gaia_source, aggregated in 48 sky chunks"}
    lmc_o = {"class": "O", "what": "stars of eight 0.3-degree fields in the outer LMC disc selected by proper motion: weighted mean of "
                                   "parallax - b per G bin, at + 5 s",
             "what_zh": "按自行选出的 LMC 外盘八个 0.3° 天区中的恒星：按 G 箱的 parallax − b 加权平均，取 + 5s",
             "source": "ESA Gaia archive, gaiadr4.gaia_source, eight cones"}
    prox_o = {"class": "O", "what": "Gaia DR4 parallax of source %s (Proxima Centauri) %.4f +- %.4f mas, b = %.4f mas"
                                    % (s["prox_id"], s["prox_plx"], s["prox_e"], s["prox_b"]),
              "what_zh": "Gaia DR4 源 %s（比邻星）的视差 %.4f ± %.4f mas，b = %.4f mas" % (s["prox_id"], s["prox_plx"], s["prox_e"], s["prox_b"]),
              "source": "ESA Gaia archive, gaiadr4.gaia_source"}
    geo_m = {"class": "M", "what": "a true parallax A/d is >= 0; a population's mean parallax minus its offset is >= 0; interval "
                                   "arithmetic, rounded outward", "what_zh": "真视差 A/d ≥ 0；族群平均视差减去偏移 ≥ 0；区间算术，向外取整"}
    conv_m = {"class": "M", "what": "d [pc] = 1000 / parallax [mas]; km = pc x 206264.806 x a; years = km / (c x 365.25 d)",
              "what_zh": "d [pc] = 1000 / 视差 [mas]；千米 = pc × 206264.806 × a；年 = 千米 / (c × 365.25 天)"}
    k02 = {"class": "DER", "ref": "z12.au_km"}
    qn = "the Gaia-CRF4 sources' mean true parallax exceeds %.3f mas in some bin (z21.quasar_parallax fails)" % s["q_max"]
    qn_zh = "Gaia-CRF4 源在某一箱中的平均真视差超过 %.3f mas（z21.quasar_parallax 不成立）" % s["q_max"]
    orb = "the Earth's orbit in 2014-2020 was not the one Z12 measured for 1977-1995"
    orb_zh = "2014–2020 年地球的轨道不是 Z12 对 1977–1995 年测得的那一条"
    fail = "" if s["n_neg"] == 0 else (", or the intervals fail on the positive side for more than %d sources" % s["n_neg"])
    fail_zh = "" if s["n_neg"] == 0 else ("，或者在正侧失败的区间多于 %d 个" % s["n_neg"])
    # Referee 1 (README 6, 2026-12-30): c is measured only at G >= 15.5 (quasar and LMC bins); brighter, the intervals
    # trust Gaia's bias model b within delta_c. That trust is named as an escape clause, as for the quasars' distance.
    bb = ("Gaia's bias correction b errs by more than %.3f mas (delta_c) for sources brighter than G = 15.5, where neither "
          "population measures c" % s["delta_c"])
    bb_zh = "对比 G = 15.5 更亮、两个族群都没有测量 c 的源，Gaia 的偏差改正 b 的误差超过 %.3f mas（δ_c）" % s["delta_c"]
    out = []
    out.append({"id": "z21.offset_upper", "kind": "certain",
                "statement": "The offset c that Gaia DR4 parallaxes keep after Gaia's tentative bias correction is at most %+.1f "
                             "microarcsec (%d quasar bins, %d LMC bins; the larger of the two populations' bounds)."
                             % (s["c_hi_uas"], s["n_qbins"], s["n_lbins"]),
                "statement_zh": "Gaia DR4 视差在 Gaia 暂定偏差改正之后留下的偏移 c 至多为 %+.1f 微角秒（%d 个类星体箱、%d 个 LMC 箱；"
                                "取两个族群界限中较大者）。" % (s["c_hi_uas"], s["n_qbins"], s["n_lbins"]),
                "inputs": [qso_o, lmc_o, geo_m], "lean": "ledger/OffsetUpper.lean"})
    out.append({"id": "z21.offset_lower", "kind": "certain",
                "statement": "The same offset c is at least %+.1f microarcsec, or %s." % (s["c_lo_uas"], qn),
                "statement_zh": "同一偏移 c 至少为 %+.1f 微角秒，或者%s。" % (s["c_lo_uas"], qn_zh),
                "inputs": [qso_o, geo_m], "lean": "ledger/OffsetLower.lean"})
    out.append({"id": "z21.quasar_parallax", "kind": "frontier", "frontier": "inference",
                "statement": "Target beyond the frontier: the Gaia-CRF4 sources have on average a true parallax below %.3f mas "
                             "(they are farther than 100 kpc) in every bin." % s["q_max"],
                "statement_zh": "边界之外的目标：Gaia-CRF4 源在每一箱中的平均真视差都低于 %.3f mas（比 100 kpc 更远）。" % s["q_max"],
                "inputs": [der("z21.offset_upper"),
                           {"class": "E", "what": "the quasars' distances from their redshifts and an expansion law",
                            "what_zh": "由红移与膨胀定律得到的类星体距离"}],
                "needs": "distances of the quasars not from parallax: redshift and an expansion law (Z42), or any earned upper "
                         "bound on their parallax",
                "needs_zh": "不靠视差得到的类星体距离：红移与膨胀定律（Z42），或任何挣得的视差上限"})
    net = s["n_pos"] - s["n_neg"]
    if s["n_neg"]:
        fin_en = ("%d have an interval of true parallax wholly above zero and %d one wholly below zero, which geometry forbids "
                  "(each a failure of the interval). So at least %d sources of the sample are at finite distances, and their "
                  "fitted yearly displacement follows the observer's position, unless the intervals fail on the positive side "
                  "for more than %d sources, or %s" % (s["n_pos"], s["n_neg"], net, s["n_neg"], bb))
        fin_zh = ("%d 个的真视差区间整个在零之上，%d 个整个在零之下——这是几何所不允许的（每个都是区间的一次失败）。所以样本中至少有 "
                  "%d 个源在有限距离上，拟合出的周年位移随观察者的位置而变，除非在正侧失败的区间多于 %d 个，或者%s"
                  % (s["n_pos"], s["n_neg"], net, s["n_neg"], bb_zh))
    else:
        fin_en = ("%d have an interval of true parallax wholly above zero, so they are at finite distances and their fitted "
                  "yearly displacement follows the observer's position; none has one wholly below zero" % s["n_pos"])
        fin_zh = "%d 个的真视差区间整个在零之上，所以它们在有限距离上，拟合出的周年位移随观察者的位置而变；没有一个整个在零之下" % s["n_pos"]
    out.append({"id": "z21.finite_distances", "kind": "certain",
                "statement": "Of %d sources in a fixed random sample of Gaia DR4 (%s, five- and six-parameter solutions, "
                             "RUWE < 1.4), %s." % (s["n"], s["sample_desc"], fin_en),
                "statement_zh": "在 Gaia DR4 的一个固定随机样本（%s，五参数与六参数解，RUWE < 1.4）的 %d 个源中，%s。"
                                % (s["sample_desc_zh"], s["n"], fin_zh),
                "inputs": [gaia_o, der("z21.offset_upper"), geo_m], "lean": "ledger/FiniteDistances.lean"})
    out.append({"id": "z21.proxima", "kind": "certain",
                "statement": "Unless %s (Proxima is at G = %.2f): Gaia DR4 source %s, in the direction of Proxima Centauri, is "
                             "at most %.4f pc away, and at least %.4f pc unless %s. Unless that fails or %s, it is between %.4e "
                             "and %.4e km away and its light takes between %.3f and %.3f years to reach us."
                             % (bb, s["prox_g"], s["prox_id"], s["prox_pc_hi"], s["prox_pc_lo"], qn, orb, s["prox_km_lo"],
                                s["prox_km_hi"], s["prox_yr_lo"], s["prox_yr_hi"]),
                "statement_zh": "除非%s（比邻星为 G = %.2f）：Gaia DR4 源 %s（比邻星方向）至多在 %.4f pc 之外；除非%s，至少在 %.4f pc "
                                "之外。除非那一条不成立，或者%s，它离我们 %.4e 到 %.4e 千米，它的光要走 %.3f 到 %.3f 年才到达我们。"
                                % (bb_zh, s["prox_g"], s["prox_id"], s["prox_pc_hi"], qn_zh, s["prox_pc_lo"], orb_zh,
                                   s["prox_km_lo"], s["prox_km_hi"], s["prox_yr_lo"], s["prox_yr_hi"]),
                "inputs": [prox_o, der("z21.offset_upper"), der("z21.offset_lower"), k02, der("z12.earth_orbit"), conv_m],
                "lean": "ledger/Proxima.lean"})
    out.append({"id": "z21.sample_counts", "kind": "certain",
                "statement": "Of the %d sample sources, %d have an interval with hi <= 2 lo and %d one with hi <= 1.1 lo; so at "
                             "least %d have a distance certain within a factor 2 and at least %d within 10 %%, unless %s%s, or %s."
                             % (s["n"], s["n_2"], s["n_1.1"], s["n_2"] - s["n_neg"], s["n_1.1"] - s["n_neg"], qn, fail, bb),
                "statement_zh": "样本的 %d 个源中，%d 个的区间满足 hi <= 2 lo，%d 个满足 hi <= 1.1 lo；所以至少 %d 个的距离在 2 倍以内确定，"
                                "至少 %d 个在 10 %% 以内确定，除非%s%s，或者%s。" % (s["n"], s["n_2"], s["n_1.1"], s["n_2"] - s["n_neg"],
                                                                     s["n_1.1"] - s["n_neg"], qn_zh, fail_zh, bb_zh),
                "inputs": [gaia_o, der("z21.offset_upper"), der("z21.offset_lower"), geo_m], "lean": "ledger/SampleCounts.lean"})
    out.append({"id": "z21.sphere", "kind": "frontier", "frontier": "measurement",
                "statement": "The measurement frontier: a source with the median interval of its magnitude has a distance certain "
                             "within 10 %% out to %s pc at G = 8-9, %s pc at G = 12-13, %s pc at G = 15-16 and %s pc at G = 18-19 "
                             "(finite out to %s, %s, %s, %s pc); at G = 15-16 the 10 %% radius ranges over the sky from %s to %s pc."
                             % tuple(s["sphere_summary"]),
                "statement_zh": "测量边界：区间为其星等中位值的源，距离在 10 %% 以内确定，在 G = 8–9 可达 %s pc，G = 12–13 可达 %s pc，"
                                "G = 15–16 可达 %s pc，G = 18–19 可达 %s pc（有限距离分别可达 %s、%s、%s、%s pc）；G = 15–16 时"
                                "10 %% 半径在天空上从 %s 到 %s pc。" % tuple(s["sphere_summary"]),
                "inputs": [der("z21.sample_counts")],
                "needs": "smaller parallax errors (Gaia DR5, 10.5 years), a smaller floor delta_c on Gaia's bias model, and an "
                         "earned upper bound on the quasars' parallax",
                "needs_zh": "更小的视差误差（Gaia DR5，10.5 年）、Gaia 偏差模型更小的下限 δ_c，以及挣得的类星体视差上限"})
    for d in s["dialogue"]:
        out.append(d)
    return out


def dialogue_entries(s):
    out = []
    d1 = s["d1"]
    out.append({"id": "z21.dlg_dr4_bias", "kind": "dialogue_verdict", "verdict": d1["verdict"],
                "claim": "Gaia DR4 documentation (archive data model, known issue LargeNegativeParallaxes): parallax minus "
                         "tentative_parallax_bias is the corrected parallax, and corrected Gaia-CRF4 parallaxes are well centred "
                         "on 0; arXiv:2612.03619 Table 1: Proxima Centauri 768.063 +- 0.012 mas",
                "statement": "DR4's calibration implies a residual offset of 0 for the quasars; our interval for c is %+.1f to %+.1f "
                             "microarcsec (%s). DR4's bias-corrected parallax of Proxima, 768.063 mas, lies %s our certain "
                             "interval %.4f-%.4f mas. DR4 sets the quasars' parallax to zero; our upper bound does not need that."
                             % (s["c_lo_uas"], s["c_hi_uas"], "0 inside" if d1["zero_in"] else "0 outside",
                                "inside" if d1["prox_in"] else "outside", s["prox_lo"], s["prox_hi"]),
                "statement_zh": "DR4 的标定意味着类星体的剩余偏移为 0；我们对 c 的区间为 %+.1f 到 %+.1f 微角秒（%s）。DR4 改正后的比邻星视差 "
                                "768.063 mas %s我们的确定区间 %.4f–%.4f mas。DR4 把类星体视差设为零；我们的上限不需要这一点。"
                                % (s["c_lo_uas"], s["c_hi_uas"], "0 在其中" if d1["zero_in"] else "0 在其外",
                                   "落在" if d1["prox_in"] else "落在外面：", s["prox_lo"], s["prox_hi"]),
                "inputs": [{"class": "DER", "ref": "z21.offset_upper"}, {"class": "DER", "ref": "z21.offset_lower"},
                           {"class": "DER", "ref": "z21.proxima"}]})
    d2 = s["d2"]
    parts = "; ".join("%s %.2f pc: %s" % (c["who"], c["pc"], c["verdict"]) for c in d2["claims"])
    parts_zh = "；".join("%s %.2f pc：%s" % (c["who"], c["pc"], {"proved": "在区间内", "refuted": "在区间外"}[c["verdict"]])
                        for c in d2["claims"])
    verdict = "refuted" if any(c["verdict"] == "refuted" for c in d2["claims"]) else "proved"
    out.append({"id": "z21.dlg_pleiades", "kind": "dialogue_verdict", "verdict": verdict,
                "claim": "; ".join("%s (%s): %.1f +- %.2f pc" % (c["who"], c["ref"], c["pc"], c["pc_err"]) for c in PLEIADES_CLAIMS),
                "statement": "From %d DR4 members (position, proper motion, parallax window 5-10 mas), the Pleiades' mean distance is "
                             "certainly %.2f-%.2f pc (the near end unless the quasars are nearer than 100 kpc; both ends unless Gaia's bias "
                             "correction errs by more than 0.020 mas for its members brighter than G = 15.5). %s."
                             % (d2["n"], d2["pc_lo"], d2["pc_hi"], parts),
                "statement_zh": "由 %d 个 DR4 成员（位置、自行、视差窗口 5–10 mas），昴星团的平均距离确定为 %.2f–%.2f pc（近端除非类星体比 "
                                "100 kpc 更近；两端都除非 Gaia 的偏差改正对其中比 G = 15.5 亮的成员误差超过 0.020 mas）。%s。" % (d2["n"], d2["pc_lo"], d2["pc_hi"], parts_zh),
                "inputs": [{"class": "DER", "ref": "z21.offset_upper"}, {"class": "DER", "ref": "z21.offset_lower"},
                           {"class": "O", "what": "DR4 parallaxes of Pleiades members selected by position, proper motion and a "
                                                  "5-10 mas window (a choice)", "what_zh": "按位置、自行与 5–10 mas 窗口选出的昴星团成员的 DR4 视差（一种选择）",
                            "source": "ESA Gaia archive, gaiadr4.gaia_source"}]})
    return out


# ---------------------------------------------------------------- main

def main(ctx):
    P = dict(PARAMS)
    k, ruwe = P["k"], P["ruwe_max"]
    import pandas as pd

    # S2/S3/X2: quasars, 48 sky chunks
    parts = []
    def cached(adql):
        from astrolab import cache, fetch
        key = cache.key_for("tap", {"url": fetch.tap_url("gaia"), "adql": fetch._normalize_adql(adql)})
        return cache.get(key, ".parquet") is not None

    def split_tap(make, lo, hi, label, depth=0):
        """One range of source_id or of the sample's cells; if the archive stops the job at its 60 s limit, split it in two
        (sums and row lists over disjoint ranges add up, so the result is the same)."""
        mid = (lo + hi) // 2
        if depth < 6 and hi - lo > 1 and not cached(make(lo, hi)) and cached(make(lo, mid)):
            # split on an earlier run: go straight to the cached halves (same rows, no minute lost on the archive)
            return split_tap(make, lo, mid, label, depth + 1) + split_tap(make, mid, hi, label, depth + 1)
        try:
            return [ctx.tap(make(lo, hi), label=label + (f" [{lo}, {hi})" if depth else ""), mode="async",
                            max_rows=TAP_MAX)]
        except Exception as e:                      # noqa: BLE001 - archive abort or cancel
            if depth >= 6 or not any(w in str(e) for w in ("ABORTED", "canceling", "execution time")):
                raise
            ctx.log(f"{label} [{lo}, {hi}) stopped by the archive ({str(e)[:80]}...); splitting in two")
            return split_tap(make, lo, mid, label, depth + 1) + split_tap(make, mid, hi, label, depth + 1)

    for ch in range(48):
        parts += split_tap(lambda lo, hi, ch=ch: qso_query(ch, ruwe, lo, hi), ch * SRC_L1, (ch + 1) * SRC_L1,
                           f"CRF4 quasar sums, chunk {ch}")
    qso = pd.concat(parts, ignore_index=True)
    qso["crf"] = qso["crf"].astype(str).str.lower().isin(["true", "1"])
    n_qso_crf4 = int(qso.loc[qso.crf, "n"].sum())
    n_qso_all = int(qso["n"].sum())
    qb_crf = bin_stats(sum_rows(qso[qso.crf], ["ap", "gbin"]), k, P["min_bin"])
    qb_all = bin_stats(sum_rows(qso, ["ap", "gbin"]), k, P["min_bin"])

    # S2: LMC, eight cones
    lparts = []
    cones = lmc_cones()
    for i, (ra, dec) in enumerate(cones):
        lparts.append(ctx.tap(lmc_query(ra, dec, ruwe), label=f"LMC sums, cone {i}", mode="async", max_rows=TAP_MAX))
    lmc = pd.concat(lparts, ignore_index=True)
    lb = bin_stats(sum_rows(lmc, ["gbin"]), k, P["min_bin"])

    C_hi_crf = max([b["hi"] for b in qb_crf] + [b["hi"] for b in lb])
    C_hi_all = max([b["hi"] for b in qb_all] + [b["hi"] for b in lb])
    C_hi = max(C_hi_crf, C_hi_all)
    C_lo_crf = min(b["lo"] for b in qb_crf) - P["q_max"]
    C_lo_all = min(b["lo"] for b in qb_all) - P["q_max"]
    C_lo = min(C_lo_crf, C_lo_all)
    u_q = max([b["u"] for b in qb_crf + qb_all + lb])
    u = max(u_q, P["u_floor"])
    C = (C_lo, C_hi)
    ctx.log(f"C = [{C_lo*1e3:+.2f}, {C_hi*1e3:+.2f}] uas; u_Q = {u_q:.3f}, u = {u:.3f}")

    # S1/S5: random sample
    sparts = []
    cells = sample_cells(P["sample_level"], P["sample_cells"])
    nb = P["sample_batch"]
    for i in range(0, len(cells), nb):
        sparts += split_tap(lambda lo, hi, i=i: sample_query(cells[i + lo:i + hi], P["sample_level"], ruwe), 0,
                            min(nb, len(cells) - i), f"random sample, cells {i}-{i + nb - 1}")
    smp = pd.concat(sparts, ignore_index=True)
    plx, e = smp["plx"].to_numpy(float), smp["eplx"].to_numpy(float)
    tpb = smp["tpb"].to_numpy(float)
    g = smp["g"].to_numpy(float)
    bmax = float(np.nanmax(np.abs(tpb)))
    lo, hi = intervals(plx, e, tpb, C, u, k, P["delta_c"], bmax)
    cnt = counts(lo, hi, P["tolerances"])
    cnt["n_nullb"] = int((~np.isfinite(tpb)).sum())
    W = hi - lo
    sph = sphere_table(g, W, P["tolerances"])
    smap = sky_map(smp["l"].to_numpy(float), smp["glat"].to_numpy(float), g, W, 1.1)

    # S4: Proxima
    prox = ctx.tap(proxima_query(), label="Proxima Centauri region", mode="async")
    prox = prox.sort_values("plx", ascending=False)
    pid = int(prox["source_id"].iloc[0])           # an int64 column; a row Series would turn it into a float
    pr = prox.iloc[0]
    p_lo, p_hi = intervals(np.array([pr.plx]), np.array([pr.eplx]), np.array([pr.tpb]), C, u, k, P["delta_c"], bmax)
    p_lo, p_hi = float(p_lo[0]), float(p_hi[0])
    a_lo, a_hi = read_z12()
    pc_lo, pc_hi = 1000.0 / p_hi, 1000.0 / p_lo
    km_lo, km_hi = pc_lo * PC_AU * a_lo * (1 - 2e-5), pc_hi * PC_AU * a_hi * (1 + 2e-5)
    yr_lo, yr_hi = km_lo / C_KMS / JYEAR_S, km_hi / C_KMS / JYEAR_S

    # D2: Pleiades
    ple = ctx.tap(pleiades_query(ruwe), label="Pleiades members", mode="async")
    pb = ple["tpb"].to_numpy(float)
    ok = np.isfinite(pb)
    w = 1 / ple["eplx"].to_numpy(float)[ok] ** 2
    x = (ple["plx"].to_numpy(float) - pb)[ok]
    m = float((w * x).sum() / w.sum())
    sm = u / math.sqrt(w.sum())
    pl_lo = m - C_hi - k * sm - P["delta_c"]
    pl_hi = m - C_lo + k * sm + P["delta_c"]
    d2 = {"n": int(ok.sum()), "mean_plx": m, "plx": [pl_lo, pl_hi], "pc_lo": floor_to(1000 / pl_hi, 0.01),
          "pc_hi": ceil_to(1000 / pl_lo, 0.01), "claims": []}
    for c in PLEIADES_CLAIMS:
        inside = d2["pc_lo"] <= c["pc"] <= d2["pc_hi"]
        d2["claims"].append({**c, "verdict": "proved" if inside else "refuted"})

    # X0: scale to the catalogue
    frac = P["sample_cells"] / (12 * 4 ** P["sample_level"])          # exact: the cells are drawn uniformly
    x0 = {"fraction": frac, **{kk: v / frac for kk, v in cnt.items() if kk.startswith("n_")}}

    # X1: caution cost
    x1 = []
    for kk, dd, qq in ((5, P["delta_c"], P["q_max"]), (3, P["delta_c"], P["q_max"]), (3, 0.0, 0.0), (1, 0.0, 0.0)):
        lo_x = min(b["z"] - kk * b["s"] for b in qb_crf) - qq
        hi_x = max([b["z"] + kk * b["s"] for b in qb_crf] + [b["z"] + kk * b["s"] for b in lb])
        l2, h2 = intervals(plx, e, tpb, (lo_x, hi_x), u, kk, dd, bmax if dd else 0.0)
        tab = sphere_table(g, h2 - l2, P["tolerances"])
        x1.append({"k": kk, "delta_c": dd, "q_max": qq, "counts": counts(l2, h2, P["tolerances"]),
                   "D_1.1_pc_by_g": {r["g"]: round(r["D_1.1_pc"], 1) for r in tab}})

    # X2: quasar offset by ecliptic latitude and colour
    x2 = {"by_ecl": bin_stats(sum_rows(qso[qso.crf], ["ebin"]), k, P["min_bin"]),
          "by_nu": bin_stats(sum_rows(qso[qso.crf & (qso.ap == 31)], ["nbin"]), k, P["min_bin"])}

    # checks (README 4.8)
    chk = {"n_neg": cnt["n_neg"]}
    for kk in (4, 6):
        l4, h4 = intervals(plx, e, tpb, C, u, kk, P["delta_c"], bmax)
        chk[f"k{kk}"] = counts(l4, h4, P["tolerances"])
    chk["monotone"] = (chk["k6"]["n_pos"] <= cnt["n_pos"] <= chk["k4"]["n_pos"])
    per_ap = {}
    for ap in (31, 95):
        qa = [b for b in qb_crf + qb_all if b["ap"] == ap]
        if qa:                                   # a type with no bin of >= min_bin quasars has nothing to check
            per_ap[ap] = {"hi": max(b["hi"] for b in qa), "lo": min(b["lo"] for b in qa) - P["q_max"]}
    chk["per_solution_type"] = per_ap
    chk["solution_types_without_bins"] = [ap for ap in (31, 95) if ap not in per_ap]
    chk["n_qso_by_type"] = {int(ap): int(qso.loc[qso.ap == ap, "n"].sum()) for ap in (31, 95)}
    chk["types_contained"] = all(C_lo <= v["lo"] and v["hi"] <= C_hi for v in per_ap.values())

    # statement numbers, rounded outward
    c_hi_uas = ceil_to(C_hi * 1e3, 0.1)
    c_lo_uas = floor_to(C_lo * 1e3, 0.1)
    s = dict(u=u, delta_c=P["delta_c"], q_max=P["q_max"], sample_cells=P["sample_cells"], sample_level=P["sample_level"],
             sample_desc="every source in %d HEALPix level-%d cells drawn at random" % (P["sample_cells"], P["sample_level"]),
             sample_desc_zh="随机抽取的 %d 个 HEALPix 第 %d 层天区中的全部源" % (P["sample_cells"], P["sample_level"]),
             c_hi_uas=c_hi_uas, c_lo_uas=c_lo_uas,
             n_qbins=len(qb_crf), n_lbins=len(lb), n=cnt["n"], n_pos=cnt["n_pos"], n_neg=cnt["n_neg"],
             n_2=cnt["n_2"], **{"n_1.1": cnt["n_1.1"]},
             prox_id=str(pid), prox_g=float(pr.g), prox_plx=float(pr.plx), prox_e=float(pr.eplx), prox_b=float(pr.tpb),
             prox_lo=floor_to(p_lo, 0.0001), prox_hi=ceil_to(p_hi, 0.0001),
             prox_pc_lo=floor_to(pc_lo, 0.0001), prox_pc_hi=ceil_to(pc_hi, 0.0001),
             prox_km_lo=float("%.4e" % (km_lo * (1 - 1e-4))), prox_km_hi=float("%.4e" % (km_hi * (1 + 1e-4))),
             prox_yr_lo=floor_to(yr_lo, 0.001), prox_yr_hi=ceil_to(yr_hi, 0.001))

    def gpick(m_, key):
        r = next((r for r in sph if r["g"] == m_), None)
        return "%.0f" % r[key] if r else "n/a"
    finite = [gpick(m_, "D_inf_pc") for m_ in (8, 12, 15, 18)]
    ten = [gpick(m_, "D_1.1_pc") for m_ in (8, 12, 15, 18)]
    dvals = [p["D_pc"] for p in smap if p["D_pc"] is not None]
    s["sphere_summary"] = ten + finite + ["%.0f" % min(dvals), "%.0f" % max(dvals)]
    d1 = {"zero_in": C_lo <= 0 <= C_hi, "prox_in": s["prox_lo"] <= PROXIMA_DR4_PAPER[0] <= s["prox_hi"], "verdict": "proved" if C_lo <= 0 <= C_hi else "refuted"}  # README 2.4 D1
    s["d1"], s["d2"] = d1, d2
    s["dialogue"] = dialogue_entries(s)

    # per-population ends, 0.1 microarcsec, rounded outward (ledger OffsetUpper / OffsetLower)
    q_hi = max(b["hi"] for b in qb_crf + qb_all)
    l_hi = max(b["hi"] for b in lb)
    q_lo = min(b["lo"] for b in qb_crf + qb_all)
    lean = {"c_hi_dnas": int(round(c_hi_uas * 10)), "c_lo_dnas": int(round(c_lo_uas * 10)),
            "qso_hi_dnas": math.ceil(q_hi * 1e4 - 1e-9), "lmc_hi_dnas": math.ceil(l_hi * 1e4 - 1e-9),
            "qso_lo_dnas": math.floor(q_lo * 1e4 + 1e-9),
            "n_pos": cnt["n_pos"], "n_neg": cnt["n_neg"], "n_sample": cnt["n"], "n_2": cnt["n_2"], "n_11": cnt["n_1.1"],
            "prox_pc_lo_e4": int(round(s["prox_pc_lo"] * 1e4)), "prox_pc_hi_e4": int(round(s["prox_pc_hi"] * 1e4)),
            "prox_yr_lo_e3": int(round(s["prox_yr_lo"] * 1e3)), "prox_yr_hi_e3": int(round(s["prox_yr_hi"] * 1e3))}

    ctx.save("offset", dict(params=P, C=[C_lo, C_hi], C_crf4=[C_lo_crf, C_hi_crf], C_all_rows=[C_lo_all, C_hi_all],
                            u_q=u_q, u=u, n_qso_crf4=n_qso_crf4, n_qso_all=n_qso_all, qso_bins_crf4=qb_crf,
                            qso_bins_all=qb_all, lmc_bins=lb, lmc_cones=cones, n_lmc=int(lmc["n"].sum())))
    # Referee diagnostics (README 6, 2026-12-30; reported only): solution types, where c is measured, the failures
    bright = g < 15.5                                  # brighter than any quasar or LMC bin: c not measured there
    def _cnt(m_):
        c_ = counts(lo[m_], hi[m_], P["tolerances"])
        return {kk: int(vv) for kk, vv in c_.items()}
    diag = {"n_by_ap": {str(int(a_)): int((smp["ap"] == a_).sum()) for a_ in sorted(smp["ap"].unique())},
            "g_measured_min": 15.5, "bright": _cnt(bright), "faint": _cnt(~bright),
            "negatives": [{"source_id": str(int(r.source_id)), "g": round(float(r.g), 3), "ap": int(r.ap),
                           "plx": round(float(r.plx), 4), "eplx": round(float(r.eplx), 4), "ruwe": round(float(r.ruwe), 3),
                           "l": round(float(r.l), 3), "b": round(float(r.glat), 3), "plx_hi": round(float(h_), 4)}
                          for r, h_ in zip(smp.itertuples(index=False), hi) if h_ < 0]}
    ctx.save("sample", dict(counts=cnt, bmax_mas=bmax, sphere_by_g=sph, sky_map_g15=smap, diagnostics=diag))
    step = 2 ** 35 * 4 ** (12 - P["sample_level"])
    first = set(cells[:P["rows_saved_cells"]])
    keep = np.array([int(x) // step in first for x in smp["source_id"]])
    ctx.save("sample_rows", dict(note="every sample source in the first %d cells drawn (a random subset of the sample)"
                                      % P["rows_saved_cells"],
                                 columns=["source_id", "g", "ap", "plx", "eplx", "tpb", "ruwe", "l", "b", "plx_lo", "plx_hi"],
                                 rows=[[int(r.source_id), round(float(r.g), 3), int(r.ap), round(float(r.plx), 4),
                                        round(float(r.eplx), 4), None if not np.isfinite(r.tpb) else round(float(r.tpb), 4),
                                        round(float(r.ruwe), 3), round(float(r.l), 3), round(float(r.glat), 3),
                                        round(float(a_), 4), round(float(b_), 4)]
                                       for r, a_, b_, kp in zip(smp.itertuples(index=False), lo, hi, keep) if kp]))
    ctx.save("proxima", dict(row={**{kk: (v.item() if hasattr(v, "item") else v) for kk, v in pr.items()}, "source_id": str(pid)},
                             plx=[p_lo, p_hi], pc=[pc_lo, pc_hi], km=[km_lo, km_hi], years=[yr_lo, yr_hi], au_km=[a_lo, a_hi],
                             dr4_paper=PROXIMA_DR4_PAPER, n_rows=len(prox)))
    ctx.save("pleiades", d2)
    ctx.save("exploration", dict(x0_catalogue=x0, x1_caution=x1, x2_quasar_trends=x2))
    ctx.save("checks", chk)
    ctx.save("lean", lean)
    fw = L.load_framework(ctx.path.parent / "013-z00-zero-assumption-framework" / "framework.yaml")
    led = {"track": "main", "framework_version": fw["version"], "entries": entries(s)}
    ctx.save("ledger", led)
    ledgers = L.load_ledgers(ctx.path.parent)
    ledgers[ctx.path.name] = led
    errors = L.ledger_errors(ledgers, fw)
    ctx.log(f"ledger: {len(errors)} problems over {len(ledgers)} series ledgers")
    for er in errors:
        ctx.log(f"  {er}")
    summary = dict(framework_version=fw["version"], C_uas=[c_lo_uas, c_hi_uas], u=u, counts=cnt,
                   proxima_pc=[s["prox_pc_lo"], s["prox_pc_hi"]], proxima_years=[s["prox_yr_lo"], s["prox_yr_hi"]],
                   sphere=s["sphere_summary"], pleiades_pc=[d2["pc_lo"], d2["pc_hi"]],
                   dialogue={"d1": s["dialogue"][0]["verdict"], "d2": s["dialogue"][1]["verdict"]},
                   checks_pass=bool(chk["monotone"] and chk["types_contained"]), ledger_ok=not errors, errors=errors)
    ctx.save("summary", summary)
    return summary
