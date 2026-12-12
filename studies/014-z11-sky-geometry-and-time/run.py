"""Zero-assumption Z11 · Sky geometry and time

The Earth-Sun distance from the annual aberration of starlight, the sidereal year, the range of the
Sun's daily motion among the stars and the laboratory-tested speed of light, at the conservative
ends of framework v1 (k = 5). Pre-registration: README sections 1-4 (2026-12-12).

Run with:      python -m astrolab run 014-z11-sky-geometry-and-time
Explore with:  python -m astrolab explore 014-z11-sky-geometry-and-time --tag <topic> --set KEY=VALUE
"""
import math
from pathlib import Path

from astrolab import ledger as L

# Tunable knobs (AGENTS.md section 2). Read inside main() at call time.
PARAMS = {
    "k": 5,                      # multiple of sigma in the conservative interval (framework v1, C2)
    "w_kms": 0.1,                # size of the excluded alternative: departure from the classical aberration pattern
    "omega_arcsec_per_yr": 1.0,  # size of the excluded alternative: rotation of the star frame
    "year_floor_d": 0.01,        # delta_sys of the sidereal year, days (gate-1 round 3: year-to-year return)
    "rho_floor": 0.03,           # delta_sys added to the measured ratio of the Sun's fastest to slowest daily motion
    "horizons_start": "1900-01-01",  # inside the epoch of the primary kappa (1889-1911; referee point 2)
    "horizons_stop": "1901-01-01",
}

# Verified inputs (README section 3, log.md 2026-12-12).
PE_TO_SIGMA = 1.4826                       # probable error -> standard deviation (normal)
KAPPA_PRIMARY = (20.525, 0.0043)           # arcsec, probable error; Doolittle 1912, AJ 27, 115
KAPPA_FLOOR_SET = {                        # arcsec; Boehme & Fricke 1965 Table IX; Chandler 1903
    "Spencer Jones, Cookson floating zenith telescope 1911-36": 20.489,
    "Spencer Jones, radial velocities 1906-08": 20.475,
    "Morgan, USNO transit 1908-25": 20.479,
    "Guinot, Paris astrolabe 1956-61": 20.511,
    "Sevarlic, Belgrade zenith telescope 1949-57": 20.528,
    "Kulikov, Pulkovo zenith telescope 1915-29": 20.5120,
    "Romanskaja, Pulkovo zenith telescope 1929-41": 20.511,
    "Struve 1840-42, re-reduced by Vashchilina": 20.4859,
    "Chandler 1903, mean of 43 determinations": 20.521,
}
SIDEREAL_YEAR_D = 365.256363004            # days of 86 400 s; IERS Earth-orientation constants
SIDEREAL_DAY_S = 86164.09053083288         # s; same page (reported, not used in the distance)
C_KMS = 299792.458                         # SI defining constant (BIPM)
ARCSEC = math.pi / (180 * 3600)
DAY_S = 86400.0
IAU_AU_KM = 149597870.7                    # IAU 2012 B2, comparison only
ECC_COMPARE = 0.0167                       # NSSDCA Earth fact sheet, comparison only

HORIZONS = ("https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND=%2710%27&OBJ_DATA=%27NO%27"
            "&MAKE_EPHEM=%27YES%27&EPHEM_TYPE=%27OBSERVER%27&CENTER=%27500@399%27"
            "&START_TIME=%27{start}%27&STOP_TIME=%27{stop}%27&STEP_SIZE=%271%20d%27"
            "&QUANTITIES=%2731%27&CSV_FORMAT=%27YES%27")


def kappa_interval(k):
    """kappa_p -/+ (k sigma + delta_sys); delta_sys = largest |kappa_i - kappa_p| over the floor set."""
    kp, pe = KAPPA_PRIMARY
    sigma = PE_TO_SIGMA * pe
    floor_name = max(KAPPA_FLOOR_SET, key=lambda n: abs(KAPPA_FLOOR_SET[n] - kp))
    floor = abs(KAPPA_FLOOR_SET[floor_name] - kp)
    half = k * sigma + floor
    return {"primary_arcsec": kp, "sigma_arcsec": sigma, "floor_arcsec": floor, "floor_from": floor_name,
            "half_width_arcsec": half, "lo_arcsec": kp - half, "hi_arcsec": kp + half,
            "floor_set": KAPPA_FLOOR_SET}


def ecliptic_longitudes(text):
    """Observer ecliptic longitudes (deg) between $$SOE and $$EOE of a Horizons CSV text reply."""
    body = text.split("$$SOE", 1)[1].split("$$EOE", 1)[0]
    lons, lats = [], []
    for line in body.strip().splitlines():
        cells = [c.strip() for c in line.split(",")]
        nums = []
        for c in cells[1:]:
            try:
                nums.append(float(c))
            except ValueError:
                continue
        lons.append(nums[0])  # quantity 31: ObsEcLon, ObsEcLat
        lats.append(nums[1])
    return lons, lats


def daily_motion_ratio(lons):
    """Ratio of the largest to the smallest daily change of longitude (unwrapped, degrees per day)."""
    steps = [((b - a) + 180.0) % 360.0 - 180.0 for a, b in zip(lons, lons[1:])]
    if min(steps) <= 0:
        raise ValueError("the Sun's longitude does not increase every day")
    return {"n_days": len(steps), "min_deg_per_day": min(steps), "max_deg_per_day": max(steps),
            "mean_deg_per_day": sum(steps) / len(steps), "ratio": max(steps) / min(steps)}


def distance_bounds(kappa_lo, kappa_hi, year_lo_d, year_hi_d, rho_hi, w_kms, omega_arcsec_per_yr):
    """Conservative ends of the longitude-averaged Earth-Sun distance (README 4.1-4.2), km.

    r_bar = (P / 2 pi) [K (1 - s^2) + w_bar], s <= (rho - 1) / pi, |w_bar| <= w. kappa c bounds the
    amplitude an error-free classical reduction would return, and the template puts the true K within w
    of it: K in [kappa_lo c - w, kappa_hi c + w]. A frame rotation below omega enters in P (factor
    1 -/+ f, f = omega P / 2 pi) and in the measured longitude rate, a term at most omega P r_bar_t with
    r_bar_t <= rho r_bar_lambda; so P becomes P (1 - f) / (1 + rho f) and P (1 + f) / (1 - rho f).
    Monotone: smallest at (P_lo, K_lo - w, s_max, -w), largest at (P_hi, K_hi + w, s = 0, +w).
    """
    if not (rho_hi >= 1 and rho_hi < 1 + math.pi):
        raise ValueError(f"rho_hi = {rho_hi} gives no bound on s")
    s_max = (rho_hi - 1) / math.pi
    k_lo, k_hi = kappa_lo * ARCSEC * C_KMS - w_kms, kappa_hi * ARCSEC * C_KMS + w_kms
    frame_frac = omega_arcsec_per_yr * ARCSEC / (2 * math.pi)
    # the rotation enters in P and in the measured longitude rate (README 4.1 step 3)
    p_lo = year_lo_d * DAY_S * (1 - frame_frac) / (1 + rho_hi * frame_frac)
    p_hi = year_hi_d * DAY_S * (1 + frame_frac) / (1 - rho_hi * frame_frac)
    lo = p_lo / (2 * math.pi) * (k_lo * (1 - s_max ** 2) - w_kms)
    hi = p_hi / (2 * math.pi) * (k_hi + w_kms)
    return {"K_lo_kms": k_lo, "K_hi_kms": k_hi, "s_max": s_max, "frame_frac": frame_frac,
            "monotone": k_lo * (1 - s_max ** 2) > w_kms, "lo_km": lo, "hi_km": hi,
            "au_hi_km": hi / math.sqrt(1 - s_max ** 2)}


def thresholds(kappa, year, rho_hi, lat_arcsec):
    """Lean thresholds, each input rounded outward (README 4.2)."""
    return {"lat_max_mas": math.ceil(lat_arcsec * 1000),"kappa_lo_mas": math.floor(kappa["lo_arcsec"] * 1000), "kappa_hi_mas": math.ceil(kappa["hi_arcsec"] * 1000),
            "year_lo_md": math.floor(year["lo_d"] * 1000), "year_hi_md": math.ceil(year["hi_d"] * 1000),
            "rho_hi_c": math.ceil(rho_hi * 100)}


def z11_ledger(fw_version, d, certain):
    lo_m, hi_m, au_hi_m = d["statement_lo_mkm"], d["statement_hi_mkm"], d["au_statement_hi_mkm"]
    w, om = d["w_kms"], d["omega_arcsec_per_yr"]
    k02 = {"class": "L", "block": "K02",
           "what": "aberration: light reaches an observer moving at v from a direction displaced toward v by "
                   "v_perp/c (first order), c the same in every direction for a moving observer",
           "what_zh": "光行差：光到达以速度 v 运动的观测者时，方向朝 v 偏转 v⊥/c（一阶）；对运动的观测者，c 在各个方向上都相同",
           "source": "BIPM SI (c exact); Herrmann et al. 2009 PRD 80 105011; Tobar et al. 2010 PRD 81 022003"}
    kappa_in = {"class": "O", "what": "annual aberration constant of the classical programmes, 20.525 arcsec "
                                       "(probable error 0.0043) with the floor of their mutual disagreement; at 5 sigma "
                                       "plus the floor it contains the amplitude an error-free classical reduction would return",
                "what_zh": "经典观测项目的周年光行差常数 20.525 角秒（概然误差 0.0043），加上它们相互差异给出的下限；取 5σ 加下限时，它包含无误差的经典归算会给出的幅度",
                "source": "Doolittle 1912 AJ 27 115; Boehme & Fricke 1965 IAU Symp 21 269 Table IX; Chandler 1903 AJ 23 1"}
    year_in = {"class": "O", "what": "sidereal year 365.256363 d (IERS mean value, pipeline trust; floor 0.01 d)", "what_zh": "恒星年 365.256363 日（IERS 平均值，信任管线；下限 0.01 日）",
               "source": "IERS Earth-orientation constants"}
    rho_in = {"class": "O", "what": "ratio of the Sun's fastest to slowest daily motion among the stars over one year "
                                     "(pipeline trust in the ephemeris; plus a 0.03 floor)",
              "what_zh": "一年中太阳在恒星间每日移动最快与最慢之比（信任历表管线；加 0.03 的下限）",
              "source": "JPL Horizons API, Sun from the geocentre, observer ecliptic longitude, 1900"}
    plane_in = {"class": "O", "what": "the Sun's ecliptic latitude stays below 1 arcsec over the year (motion in the ecliptic)",
                "what_zh": "一年中太阳的黄纬始终小于 1 角秒（运动在黄道面内）",
                "source": "JPL Horizons API, same series"}
    math_in = {"class": "M", "what": "kinematic identity r_bar = (P/2 pi)[K(1 - s^2) + w_bar] under the template and a "
                                     "steady frame, the bound s <= (rho - 1)/pi; K within w of the classical amplitude; the frame rotation "
                                     "in P and in the measured rate, bounded with r_bar_t <= rho r_bar_lambda; monotone interval arithmetic",
               "what_zh": "在样式成立、参考架不转时的运动学恒等式 r̄ = (P/2π)[K(1 − s²) + w̄]，界 s ≤ (ρ − 1)/π；K 在经典幅度的 w 以内；参考架转动进入 P 与测得的角速度，用 r̄_t ≤ ρ r̄_λ 界定；单调区间算术"}
    template_h = {"class": "H", "what": f"for some K, at every time of the year Earth's velocity relative to the Sun equals the "
                                        f"pattern K(t_hat - <t_hat>) to within {w} km/s, and a classical reduction of error-free "
                                        f"star positions over the observing epoch around 1900 would return an amplitude within {w} km/s of K",
                  "what_zh": f"存在一个 K，使一年中每个时刻，地球相对于太阳的速度都在 {w} km/s 以内等于样式 K(t̂ − ⟨t̂⟩)，"
                             f"并且对 1900 年前后观测时代的无误差恒星位置做经典归算，得到的幅度与 K 相差不超过 {w} km/s"}
    frame_h = {"class": "H", "what": f"the star frame rotates by less than {om} arcsec per year relative to inertial space",
               "what_zh": f"恒星参考架相对于惯性空间每年转动不到 {om} 角秒"}
    distance = {
        "id": "z11.sun_distance", "kind": "certain" if certain else "frontier",
        "statement": f"Around 1900 (the epoch of the aberration programmes), averaged over the Sun's longitude, the Earth-Sun "
                     f"distance lies between {lo_m} and {hi_m} million km, or Earth's motion departs from the classical "
                     f"aberration pattern by more than {w} km/s (no amplitude K fits Earth's velocity relative to the Sun to "
                     f"within {w} km/s all year and is returned to within {w} km/s by the classical reduction), or the star "
                     f"frame rotates relative to inertial space by more than {om} arcsec per year.",
        "statement_zh": f"在 1900 年前后（光行差观测项目的时代），按太阳黄经平均的日地距离介于 {lo_m} 与 {hi_m} 百万千米之间；"
                        f"或者地球的运动偏离经典光行差样式超过 {w} km/s（不存在一个幅度 K，使地球相对于太阳的速度全年在 {w} km/s "
                        f"以内符合样式、且经典归算返回的幅度与 K 相差不超过 {w} km/s）；或者恒星参考架相对于惯性空间每年转动超过 {om} 角秒。",
        "inputs": [kappa_in, year_in, rho_in, plane_in, k02, math_in],
        "lean": "ledger/SunDistance.lean",
    }
    if not certain:
        distance.update(frontier="measurement", needs="bounded measured inputs (README 2.1)",
                        needs_zh="可以界定的测量输入（README 2.1）")
        distance.pop("lean")
    template = {
        "id": "z11.velocity_template", "kind": "frontier", "frontier": "inference",
        "statement": f"For some amplitude K, Earth's velocity relative to the Sun follows the classical aberration pattern "
                     f"to within {w} km/s at every time of the year, and the classical reduction of error-free star positions "
                     f"returns K to within {w} km/s.",
        "statement_zh": f"存在一个幅度 K，使一年中每个时刻，地球相对于太阳的速度都在 {w} km/s 以内遵循经典光行差样式，"
                        f"并且对无误差的恒星位置做经典归算，返回的幅度与 K 相差不超过 {w} km/s。",
        "inputs": [template_h],
        "needs": "Z12: the law of gravitation (exact, the pattern is Kepler's first two laws) bounding the departures, "
                 "including the Sun's reflex motion; or a modern test of the pattern's shape at every phase",
        "needs_zh": "Z12：引力定律（样式精确成立就是开普勒第一、第二定律）界定偏离，包括太阳的反射运动；或在每个相位上对样式形状的现代检验",
    }
    frame = {
        "id": "z11.star_frame", "kind": "frontier", "frontier": "inference",
        "statement": f"The star frame rotates by less than {om} arcsec per year relative to inertial space.",
        "statement_zh": f"恒星参考架相对于惯性空间每年转动不到 {om} 角秒。",
        "inputs": [frame_h],
        "needs": "the extragalactic reference frame (quasars) and its rotation and stability; a dynamical (gyroscopic) "
                 "comparison of the star directions with inertial space",
        "needs_zh": "河外参考架（类星体）及其转动与稳定性；恒星方向与惯性空间的动力学（陀螺）比较",
    }
    au = {
        "id": "z11.au", "kind": "frontier", "frontier": "inference",
        "statement": f"Around 1900 the astronomical unit, the semi-major axis of Earth's orbit, lies between {lo_m} and {au_hi_m} million km.",
        "statement_zh": f"在 1900 年前后，天文单位（地球轨道的半长轴）介于 {lo_m} 与 {au_hi_m} 百万千米之间。",
        "inputs": [{"class": "DER", "ref": "z11.sun_distance"}, template_h, frame_h, rho_in,
                   {"class": "H", "what": "Kepler's first and second laws for Earth's orbit: an ellipse with the Sun at a focus, "
                                          "swept at a constant areal rate (then the longitude-averaged distance is the "
                                          "semi-minor axis and s is the eccentricity)",
                    "what_zh": "地球轨道满足开普勒第一、第二定律：太阳位于一个焦点的椭圆，面积速度恒定（这时按黄经平均的距离就是半短轴，s 就是偏心率）"}],
        "needs": "Z12: the law of gravitation measured from planetary orbits (Kepler's first and second laws); the template; a steady frame",
        "needs_zh": "Z12：由行星轨道测得的引力定律（开普勒第一、第二定律）；样式；参考架不转",
        "lean": "ledger/AuSemimajor.lean",
    }
    precision = {
        "id": "z11.distance_precision", "kind": "frontier", "frontier": "measurement",
        "statement": f"Target beyond the measurement frontier: an interval for the Earth-Sun distance from aberration alone "
                     f"narrower than {lo_m}-{hi_m} million km.",
        "statement_zh": f"测量边界之外的目标：只用光行差，把日地距离定在比 {lo_m}–{hi_m} 百万千米更窄的区间内。",
        "inputs": [kappa_in],
        "needs": "aberration determinations whose systematics are bounded independently: the classical programmes "
                 f"disagree by up to {d['kappa_floor_arcsec']:.3f} arcsec, far beyond their stated errors",
        "needs_zh": f"系统误差有独立界定的光行差测定：经典观测项目之间相差多达 {d['kappa_floor_arcsec']:.3f} 角秒，远大于它们自报的误差",
    }
    return {"track": "main", "framework_version": fw_version,
            "entries": [distance, template, frame, au, precision]}


def main(ctx):
    k, w, om = PARAMS["k"], PARAMS["w_kms"], PARAMS["omega_arcsec_per_yr"]
    year_floor, rho_floor = PARAMS["year_floor_d"], PARAMS["rho_floor"]

    kappa = kappa_interval(k)
    ctx.log(f"kappa: {kappa['lo_arcsec']:.4f} .. {kappa['hi_arcsec']:.4f} arcsec "
            f"(5 sigma {k * kappa['sigma_arcsec']:.4f}, floor {kappa['floor_arcsec']:.4f} from {kappa['floor_from']})")
    year = {"value_d": SIDEREAL_YEAR_D, "floor_d": year_floor,
            "lo_d": SIDEREAL_YEAR_D - year_floor, "hi_d": SIDEREAL_YEAR_D + year_floor}

    url = HORIZONS.format(start=PARAMS["horizons_start"], stop=PARAMS["horizons_stop"])
    text = Path(ctx.http(url, label="JPL Horizons: Sun ecliptic longitude", max_bytes=200_000)).read_text(
        encoding="utf-8", errors="replace")
    lons, lats = ecliptic_longitudes(text)
    motion = daily_motion_ratio(lons)
    motion["max_abs_lat_arcsec"] = max(abs(b) for b in lats) * 3600  # planarity (README 4.1 step 3)
    rho_hi = motion["ratio"] + rho_floor
    motion.update(floor=rho_floor, hi=rho_hi)
    ctx.log(f"daily motion {motion['min_deg_per_day']:.5f} .. {motion['max_deg_per_day']:.5f} deg/day over "
            f"{motion['n_days']} days, ratio {motion['ratio']:.5f}, with floor {rho_hi:.5f}")

    d = distance_bounds(kappa["lo_arcsec"], kappa["hi_arcsec"], year["lo_d"], year["hi_d"], rho_hi, w, om)
    th = thresholds(kappa, year, rho_hi, motion["max_abs_lat_arcsec"])
    d_th = distance_bounds(th["kappa_lo_mas"] / 1000, th["kappa_hi_mas"] / 1000, th["year_lo_md"] / 1000,
                           th["year_hi_md"] / 1000, th["rho_hi_c"] / 100, w, om)
    stmt_lo = math.floor(d_th["lo_km"] / 1e5) / 10      # million km, rounded outward to 0.1
    stmt_hi = math.ceil(d_th["hi_km"] / 1e5) / 10
    au_hi = math.ceil(d_th["au_hi_km"] / 1e5) / 10
    measured = d["lo_km"] > 0 and d["monotone"] and math.isfinite(d["hi_km"]) and motion["max_abs_lat_arcsec"] < 1.0
    semi_minor = IAU_AU_KM * math.sqrt(1 - ECC_COMPARE ** 2)
    # README 2.1: a certain interval that excluded the comparison value is demoted
    certain = measured and stmt_lo * 1e6 <= semi_minor <= stmt_hi * 1e6
    ctx.log(f"distance: {d['lo_km'] / 1e6:.3f} .. {d['hi_km'] / 1e6:.3f} million km; from Lean thresholds "
            f"{d_th['lo_km'] / 1e6:.3f} .. {d_th['hi_km'] / 1e6:.3f}; statement {stmt_lo} .. {stmt_hi}")

    comparison = {"iau_au_km": IAU_AU_KM, "semi_minor_km": semi_minor, "ecc_compare": ECC_COMPARE,
                  "semi_minor_inside": stmt_lo * 1e6 <= semi_minor <= stmt_hi * 1e6,
                  "au_inside_au_interval": stmt_lo * 1e6 <= IAU_AU_KM <= au_hi * 1e6,
                  "kappa_iau1976_arcsec": 20.49552, "kappa_iau1976_inside": kappa["lo_arcsec"] <= 20.49552 <= kappa["hi_arcsec"]}
    year_s = SIDEREAL_YEAR_D * DAY_S
    facts = {"sidereal_day_s": SIDEREAL_DAY_S, "sidereal_year_d": SIDEREAL_YEAR_D,
             "turns_vs_stars_per_year": year_s / SIDEREAL_DAY_S, "turns_vs_sun_per_year": SIDEREAL_YEAR_D,
             "extra_turn": year_s / SIDEREAL_DAY_S - SIDEREAL_YEAR_D,
             "note": "the IERS sidereal day is referred to the moving equinox, so the extra turn differs from 1 by "
                     "the precession of the equinox over a sidereal year"}

    result = {"params": dict(PARAMS), "kappa": kappa, "year": year, "rho": motion, "w_kms": w, "omega_arcsec_per_yr": om,
              "distance": {**d, "from_thresholds": d_th, "statement_lo_mkm": stmt_lo, "statement_hi_mkm": stmt_hi,
                           "au_statement_hi_mkm": au_hi, "certain": certain},
              "thresholds": th, "comparison": comparison, "facts": facts}
    ctx.save("sun_distance", result)

    fw = L.load_framework(ctx.path.parent / "013-z00-zero-assumption-framework" / "framework.yaml")
    led = z11_ledger(fw["version"], {"statement_lo_mkm": stmt_lo, "statement_hi_mkm": stmt_hi,
                                     "au_statement_hi_mkm": au_hi, "w_kms": w, "omega_arcsec_per_yr": om,
                                     "kappa_floor_arcsec": kappa["floor_arcsec"]}, certain)
    ctx.save("ledger", led)
    ledgers = L.load_ledgers(ctx.path.parent)
    ledgers[ctx.path.name] = led  # an explore run writes elsewhere: check the ledger it just built
    errors = L.ledger_errors(ledgers, fw)
    ctx.log(f"ledger: {len(errors)} problems over {len(ledgers)} series ledgers")

    summary = {"framework_version": fw["version"], "params": dict(PARAMS), "certain": certain,
               "distance_mkm": [stmt_lo, stmt_hi], "au_mkm": [stmt_lo, au_hi],
               "kappa_arcsec": [round(kappa["lo_arcsec"], 4), round(kappa["hi_arcsec"], 4)],
               "rho_hi": round(rho_hi, 5), "s_max": round(d["s_max"], 5),
               "semi_minor_inside": comparison["semi_minor_inside"], "au_inside": comparison["au_inside_au_interval"],
               "ledger_ok": not errors, "errors": errors}
    ctx.save("summary", summary)
    return summary
