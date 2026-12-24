"""Zero-assumption Z11 · Sky geometry and time

The Earth-Sun distance from the annual aberration of starlight, the sidereal year, the range of the
Sun's daily motion among the stars and the laboratory-tested speed of light, at the conservative
ends of framework v1 (k = 5). Pre-registration: README sections 1-4 (2026-12-12). Amendment 3
(framework v2, T-104) adds the dialogue layer (README 2.4, 4.5) and the exploration layer: the ratio of
the largest to the smallest Earth-Sun distance over 2020 from the Sun's apparent size in SDO/HMI
images, without any law of gravitation (README 2.5, 4.6).

Run with:      python -m astrolab run 014-z11-sky-geometry-and-time
Explore with:  python -m astrolab explore 014-z11-sky-geometry-and-time --tag <topic> --set KEY=VALUE
"""
import importlib.util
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
    # amendment 3 (README 2.5, 4.6)
    "shape_eps": 1e-3,           # size of the excluded alternative: change of (Sun's limb radius / HMI image scale) over the year
    "sdo_offset_km": 42200.0,    # SDO's largest distance from the geocentre (inclined geosynchronous orbit, 42 164 km)
    "sdo_min_sun_km": 1.0e8,     # lower bound on any Sun-SDO distance used to scale the offset
    "shape_k": 5,                # multiple of the limb-fit scatter added at each extreme
    "shape_year": 2020,
    "min_valid_days": 300,
    # amendment 5, S6 (README 2.6): what one epoch's data cannot test, named in the statement, not floors
    "epoch_dP_d": 0.05,          # the sidereal year may differ between the 1730s and 2020 by at most this
    "epoch_drho": 0.1,           # the ratio of the Sun's fastest to slowest motion, likewise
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

HMI_KEYS = ("http://jsoc.stanford.edu/cgi-bin/ajax/jsoc_info?ds=hmi.Ic_720s[{year}.01.01_00:00:00_TAI/{days}d@1d]"
            "&op=rs_list&key=T_REC,RSUN_OBS,CDELT1,DSUN_OBS,QUALITY")
HORIZONS_DIST = ("https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND=%2710%27&OBJ_DATA=%27NO%27"
                 "&MAKE_EPHEM=%27YES%27&EPHEM_TYPE=%27OBSERVER%27&CENTER=%27500@399%27"
                 "&START_TIME=%27{start}%27&STOP_TIME=%27{stop}%27&STEP_SIZE=%271%20d%27"
                 "&QUANTITIES=%2720,31%27&RANGE_UNITS=%27KM%27&CSV_FORMAT=%27YES%27")
NUMERIC_FLOOR = 1e-5                        # README 4.6 step 1 (arcsin vs angle, keyword rounding)
ABERRATION_FLOOR = 1.1e-5                   # README 4.6 step 4, amendment 4: SDO's orbital speed (3.07 km/s) / c
# Note: JSOC's https endpoint fails the TLS handshake from this machine, so HMI_KEYS uses http; the reply's
# sha256 is in provenance.json.
# Dialogue claims (README 2.4; verified, log.md 2026-12-12)
GLIDE_UAS_PER_YR = 5.05                     # Klioner et al. 2021, A&A 649, A9
ACCEL_M_S2 = 2.32e-10                       # same
PRIMARY_PROGRAMME_YR = 22                   # Doolittle's series 1889-1911
EPOCH_SPAN_YR = 120                         # 1900 to 2020
BRIGHT_SPIN_UAS_PER_YR = 80.0               # Gaia-CRF3 paper, citing Cantat-Gaudin & Brandt 2021
CRF3_SPIN_UAS_PER_YR = 0.8                  # Gaia Collaboration, Klioner et al. 2022, A&A 667, A148
YEAR_S = 365.25 * 86400.0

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


def hmi_radii(text):
    """Daily (date, R) with R = RSUN_OBS / CDELT1, the Sun's measured radius in HMI pixels (JSOC keyword
    documentation: for HMI, CDELT1 = IM_SCALE is computed from the limb-fit R_SUN and DSUN_OBS, and
    RSUN_OBS = arcsin(RSUN_REF / DSUN_OBS); so RSUN_OBS / CDELT1 = R_SUN). QUALITY != 0 or missing values dropped.
    Also returns DSUN_OBS (m, DE441-based; dialogue only)."""
    import json
    kw = {k["name"]: k["values"] for k in json.loads(text)["keywords"]}
    out = []
    for t, r, c, d, q in zip(kw["T_REC"], kw["RSUN_OBS"], kw["CDELT1"], kw["DSUN_OBS"], kw["QUALITY"]):
        try:
            r, c, d = float(r), float(c), float(d)
            qv = int(q, 16) if isinstance(q, str) else int(q)
        except (TypeError, ValueError):
            continue
        if qv != 0 or not (r > 0 and c > 0 and d > 0) or not all(map(math.isfinite, (r, c, d))):
            continue
        out.append({"t_rec": t, "day": _day_index(t), "R_px": r / c, "dsun_m": d})
    return out


def _day_index(t_rec):
    """Day of the year (0-based) from a JSOC T_REC such as 2020.03.01_00:00:00_TAI."""
    import datetime
    d = datetime.date(int(t_rec[0:4]), int(t_rec[5:7]), int(t_rec[8:10]))
    return (d - datetime.date(d.year, 1, 1)).days


def shape_interval(days, eps, sdo_offset_km, sdo_min_sun_km, k, n_year_days=366):
    """Conservative interval of Q = largest / smallest Earth-Sun distance (README 4.6).

    sigma is the rms second difference over consecutive days / sqrt(6); it includes the orbit's own curvature
    and so overestimates the random day-to-day scatter (amendment 4). Slow, correlated errors of the limb fit are
    not covered by any floor: they fall under the eps condition of the statement."""
    days = sorted(days, key=lambda x: x["day"])
    R = [x["R_px"] for x in days]
    idx = {x["day"]: i for i, x in enumerate(days)}
    i_max = max(range(len(R)), key=lambda i: R[i])   # largest image: smallest distance
    i_min = min(range(len(R)), key=lambda i: R[i])
    # scatter of the limb fit from second differences over consecutive days
    sd = [R[i + 1] - 2 * R[i] + R[i - 1] for i in range(1, len(R) - 1)
          if days[i + 1]["day"] - days[i]["day"] == 1 and days[i]["day"] - days[i - 1]["day"] == 1]
    sigma = math.sqrt(sum(v * v for v in sd) / len(sd) / 6.0) if sd else float("inf")

    def samp(i):
        nb = [j for j in (i - 1, i + 1) if 0 <= j < len(R) and abs(days[j]["day"] - days[i]["day"]) == 1]
        return max(abs(R[j] - R[i]) / R[i] for j in nb) if nb else float("inf")

    def missing_near(i):
        d0 = days[i]["day"]
        return sum(1 for j in range(-5, 6) if 0 <= d0 + j < n_year_days and (d0 + j) not in idx)

    a = k * sigma + samp(i_max) * R[i_max]
    b = k * sigma + samp(i_min) * R[i_min]
    delta_sdo = sdo_offset_km / sdo_min_sun_km
    ratio = R[i_max] / R[i_min]
    fl = NUMERIC_FLOOR + ABERRATION_FLOOR
    q_lo = (R[i_max] - a) / (R[i_min] + b) * (1 - eps) / (1 + eps) * (1 - delta_sdo) / (1 + delta_sdo) * (1 - fl)
    q_hi = (R[i_max] + a) / (R[i_min] - b) * (1 + eps) / (1 - eps) * (1 + delta_sdo) / (1 - delta_sdo) * (1 + fl)
    cover_missing = missing_near(i_max) + missing_near(i_min)
    return {"n_valid_days": len(R), "R_max_px": R[i_max], "R_min_px": R[i_min],
            "day_of_R_max": days[i_max]["t_rec"], "day_of_R_min": days[i_min]["t_rec"],
            "ratio_measured": ratio, "sigma_px": sigma, "samp_max": samp(i_max), "samp_min": samp(i_min),
            "delta_sdo": delta_sdo, "eps": eps, "numeric_floor": NUMERIC_FLOOR, "aberration_floor": ABERRATION_FLOOR,
            "cover_missing": cover_missing, "extremes_covered": cover_missing == 0,
            "q_lo": q_lo, "q_hi": q_hi,
            "ecc_lo": (q_lo - 1) / (q_lo + 1), "ecc_hi": (q_hi - 1) / (q_hi + 1)}


def product_stability(days, eps):
    """Dialogue D1 (an H input): R_px times DE441's Sun-SDO distance over the year, relative to its mean;
    peak-to-peak and a least-squares fit of mean + trend + annual sinusoid."""
    import numpy as np
    t = np.array([x["day"] for x in days], float)
    g = np.array([x["R_px"] * x["dsun_m"] for x in days])
    rel = g / g.mean() - 1
    w = 2 * math.pi / 365.25
    A = np.column_stack([np.ones_like(t), t - t.mean(), np.cos(w * t), np.sin(w * t)])
    coef, *_ = np.linalg.lstsq(A, rel, rcond=None)
    resid = rel - A @ coef
    return {"peak_to_peak": float(rel.max() - rel.min()), "rms": float(rel.std()),
            "annual_amplitude": float(math.hypot(coef[2], coef[3])), "trend_per_year": float(coef[1] * 365.25),
            "resid_rms": float(resid.std()), "below_eps": bool(rel.max() - rel.min() < eps)}


def horizons_dist_lon(text):
    """Distance (km) and ecliptic longitude (deg) of the Sun from Horizons quantities 20 and 31."""
    body = text.split("$$SOE", 1)[1].split("$$EOE", 1)[0]
    dist, lon = [], []
    for line in body.strip().splitlines():
        nums = []
        for c in [c.strip() for c in line.split(",")][1:]:
            try:
                nums.append(float(c))
            except ValueError:
                continue
        dist.append(nums[0])   # delta (km), deldot, ObsEcLon, ObsEcLat
        lon.append(nums[2])
    return dist, lon


def longitude_average(dist, lon):
    """(1/2 pi) times the integral of the distance over one full turn of longitude (trapezoid rule)."""
    unwrapped = [lon[0]]
    for a, b in zip(lon, lon[1:]):
        unwrapped.append(unwrapped[-1] + ((b - a) + 180.0) % 360.0 - 180.0)
    total, end = 0.0, unwrapped[0] + 360.0
    for i in range(len(dist) - 1):
        l0, l1 = unwrapped[i], unwrapped[i + 1]
        if l1 >= end:
            frac = (end - l0) / (l1 - l0)
            d_end = dist[i] + frac * (dist[i + 1] - dist[i])
            total += 0.5 * (dist[i] + d_end) * (end - l0)
            return total / 360.0
        total += 0.5 * (dist[i] + dist[i + 1]) * (l1 - l0)
    raise ValueError("the series does not cover one full turn of longitude")


def _plus_days(date, n):
    import datetime
    return (datetime.date.fromisoformat(date) + datetime.timedelta(days=n)).isoformat()


def thresholds(kappa, year, rho_hi, lat_arcsec):
    """Lean thresholds, each input rounded outward (README 4.2)."""
    return {"lat_max_mas": math.ceil(lat_arcsec * 1000),"kappa_lo_mas": math.floor(kappa["lo_arcsec"] * 1000), "kappa_hi_mas": math.ceil(kappa["hi_arcsec"] * 1000),
            "year_lo_md": math.floor(year["lo_d"] * 1000), "year_hi_md": math.ceil(year["hi_d"] * 1000),
            "rho_hi_c": math.ceil(rho_hi * 100)}


def s6_distance(s2, s3, w_kms, omega, dP, drho):
    """Amendment 5 S6 (README 2.6, 4.7): 4.2 unchanged, with kappa from S3's statement, P from S2's statement
    widened by dP and rho_hi from S2's statement plus drho (the epoch disjunct). The statements are already
    rounded outward, so they are the thresholds."""
    st2, st3 = s2["statement"], s3["statement"]
    year_lo, year_hi = round(st2["P_lo_d"] - dP, 6), round(st2["P_hi_d"] + dP, 6)
    rho_hi = round(st2["rho_hi"] + drho, 6)
    d = distance_bounds(st3["kappa_lo"], st3["kappa_hi"], year_lo, year_hi, rho_hi, w_kms, omega)
    lo, hi = math.floor(d["lo_km"] / 1e5) / 10, math.ceil(d["hi_km"] / 1e5) / 10
    au_hi = math.ceil(d["au_hi_km"] / 1e5) / 10
    # how much each input moves each end (README 4.2 order: kappa, w, P, rho, frame), from the same function
    base = (st3["kappa_lo"], st3["kappa_hi"], year_lo, year_hi, rho_hi, w_kms, omega)
    mid_k = 0.5 * (st3["kappa_lo"] + st3["kappa_hi"])
    mid_p = 0.5 * (year_lo + year_hi)
    variants = {"kappa": (mid_k, mid_k, year_lo, year_hi, rho_hi, w_kms, omega),
                "w": base[:5] + (0.0, omega),
                "P": (st3["kappa_lo"], st3["kappa_hi"], mid_p, mid_p, rho_hi, w_kms, omega),
                "rho": base[:4] + (1.0,) + base[5:],
                "frame": base[:6] + (0.0,)}
    width = {}
    for key, args in variants.items():
        v = distance_bounds(*args)
        width[key] = {"lo_km": d["lo_km"] - v["lo_km"], "hi_km": d["hi_km"] - v["hi_km"]}
    return {"inputs": {"kappa_lo": st3["kappa_lo"], "kappa_hi": st3["kappa_hi"], "P_lo_d": st2["P_lo_d"],
                       "P_hi_d": st2["P_hi_d"], "rho_hi_s2": st2["rho_hi"], "b_max_deg": st2["b_max_deg"],
                       "epoch_dP_d": dP, "epoch_drho": drho, "year_lo_d": year_lo, "year_hi_d": year_hi,
                       "rho_hi": rho_hi, "w_kms": w_kms, "omega_arcsec_per_yr": omega},
            "distance": d, "statement_lo_mkm": lo, "statement_hi_mkm": hi, "au_statement_hi_mkm": au_hi,
            "width_contributions": width,
            # out of the plane: S2's b_max plus its half-year wobble (README 4.1 step 3 needs one plane)
            "plane_tilt_deg": st2["b_max_deg"] + s2["great_circle"]["half_year"]["A_arcsec"] / 3600,
            "plane_tilt_effect": 1 - math.cos(math.radians(st2["b_max_deg"]
                                                          + s2["great_circle"]["half_year"]["A_arcsec"] / 3600)),
            "P_Y_s3_d": s3["P_Y"], "sigma_P_Y_s3_d": s3["sigma_P_Y"],
            "P_Y_s3_in_epoch_interval": year_lo <= s3["P_Y"] <= year_hi,
            "measured": bool(d["lo_km"] > 0 and d["monotone"] and math.isfinite(d["hi_km"])
                             and st2["b_max_deg"] < 0.1
                             and st2["b_max_deg"] + s2["great_circle"]["half_year"]["A_arcsec"] / 3600 < 0.2)}


def z11_ledger(fw_version, d, certain):
    """The five entries of README 2.1, with z11.sun_distance as rebuilt by amendment 5 S6 (README 2.6)."""
    lo_m, hi_m, au_hi_m = d["statement_lo_mkm"], d["statement_hi_mkm"], d["au_statement_hi_mkm"]
    w, om, dP, drho = d["w_kms"], d["omega_arcsec_per_yr"], d["epoch_dP_d"], d["epoch_drho"]
    k02 = {"class": "L", "block": "K02",
           "what": "aberration: light reaches an observer moving at v from a direction displaced toward v by "
                   "v_perp/c (first order), c the same in every direction for a moving observer",
           "what_zh": "光行差：光到达以速度 v 运动的观测者时，方向朝 v 偏转 v⊥/c（一阶）；对运动的观测者，c 在各个方向上都相同",
           "source": "BIPM SI (c exact); Herrmann et al. 2009 PRD 80 105011; Tobar et al. 2010 PRD 81 022003"}
    loop_in = {"class": "DER", "ref": "z11.aberration_loop"}
    motion_in = {"class": "DER", "ref": "z11.sun_motion"}
    math_in = {"class": "M", "what": f"kinematic identity r_bar = (P/2 pi)[K(1 - s^2) + w_bar] under the template and a "
                                     f"steady frame, with motion in one plane (S2's great circle; a departure below 0.2 deg, "
                                     f"b_max plus the half-year wobble, changes the distance by less than 1e-5); the bound s <= (rho - 1)/pi; K within w of "
                                     f"kappa c; P widened by {dP} d and rho_hi raised by {drho} for the epoch; the frame "
                                     f"rotation in P and in the measured rate, bounded with r_bar_t <= rho r_bar_lambda; "
                                     f"monotone interval arithmetic",
               "what_zh": f"在样式成立、参考架不转、运动在一个平面内（S2 的大圆；偏离小于 0.2°，即 b_max 加半年摆动，对距离的影响小于 10⁻⁵）时的"
                          f"运动学恒等式 r̄ = (P/2π)[K(1 − s²) + w̄]，界 s ≤ (ρ − 1)/π；K 在 κc 的 w 以内；为时代把 P 加宽 "
                          f"{dP} d、ρ_hi 加上 {drho}；参考架转动进入 P 与测得的角速度，用 r̄_t ≤ ρ r̄_λ 界定；单调区间算术"}
    template_h = {"class": "H", "what": f"for some K, at every time of the year Earth's velocity relative to the Sun equals the "
                                        f"pattern K(t_hat - <t_hat>) to within {w} km/s, and the fit of S3 to error-free "
                                        f"readings would return an amplitude within {w} km/s of K",
                  "what_zh": f"存在一个 K，使一年中每个时刻，地球相对于太阳的速度都在 {w} km/s 以内等于样式 K(t̂ − ⟨t̂⟩)，"
                             f"并且 S3 的拟合用于无误差的读数时，得到的幅度与 K 相差不超过 {w} km/s"}
    frame_h = {"class": "H", "what": f"the star frame rotates by less than {om} arcsec per year relative to inertial space",
               "what_zh": f"恒星参考架相对于惯性空间每年转动不到 {om} 角秒"}
    inherited = ("or the Wanstead sector's scale is wrong by more than 1e-3 of itself, or the sector had a yearly change "
                 "common to all stars larger than 0.2 arcsec (z11.aberration_loop), or the LASCO C3 image geometry changed "
                 "during 2020 by more than 1e-3 of itself, or the occulter wandered from the Sun's centre by more than "
                 "1 arcmin within a roll state (z11.sun_motion)")
    inherited_zh = ("或者 Wanstead 扇形仪的尺度误差超过自身的 10⁻³，或者扇形仪有一个对所有星共同、大于 0.2 角秒的周年变化"
                    "（z11.aberration_loop），或者 LASCO C3 的成像几何在 2020 年内变化超过自身的 10⁻³，或者遮光板在同一滚转"
                    "状态内相对太阳中心漂移超过 1′（z11.sun_motion）")
    distance = {
        "id": "z11.sun_distance", "kind": "certain" if certain else "frontier",
        "statement": f"In the 1730s (the epoch of Bradley's readings), averaged over the Sun's longitude, the Earth-Sun "
                     f"distance lies between {lo_m} and {hi_m} million km; or Earth's motion departs from the aberration "
                     f"pattern by more than {w} km/s (no amplitude K fits Earth's velocity relative to the Sun to within "
                     f"{w} km/s all year and is returned to within {w} km/s by the fit of S3), or the star frame rotates "
                     f"relative to inertial space by more than {om} arcsec per year, or between the 1730s and 2020 the "
                     f"sidereal year changed by more than {dP} d or the ratio of the Sun's fastest to slowest motion by "
                     f"more than {drho}; {inherited}.",
        "statement_zh": f"18 世纪 30 年代（布拉德雷读数的时代），按太阳黄经平均的日地距离介于 {lo_m} 与 {hi_m} 百万千米之间；"
                        f"或者地球的运动偏离光行差样式超过 {w} km/s（不存在一个幅度 K，使地球相对于太阳的速度全年在 {w} km/s "
                        f"以内符合样式、且 S3 的拟合返回的幅度与 K 相差不超过 {w} km/s）；或者恒星参考架相对于惯性空间每年转动"
                        f"超过 {om} 角秒；或者从 18 世纪 30 年代到 2020 年，恒星年的变化超过 {dP} d，或太阳最快与最慢移动之比的"
                        f"变化超过 {drho}；{inherited_zh}。",
        "inputs": [loop_in, motion_in, k02, math_in],
        "lean": "ledger/SunDistance.lean",
    }
    if not certain:
        distance.update(frontier="measurement", needs="certain S2 and S3 entries and a bounded interval (README 2.6 S6)",
                        needs_zh="确定的 S2 与 S3 条目，以及有界的区间（README 2.6 S6）")
        distance.pop("lean")
    template = {
        "id": "z11.velocity_template", "kind": "frontier", "frontier": "inference",
        "statement": f"For some amplitude K, Earth's velocity relative to the Sun follows the aberration pattern "
                     f"to within {w} km/s at every time of the year, and the fit of S3 to error-free readings "
                     f"returns K to within {w} km/s.",
        "statement_zh": f"存在一个幅度 K，使一年中每个时刻，地球相对于太阳的速度都在 {w} km/s 以内遵循光行差样式，"
                        f"并且 S3 的拟合用于无误差的读数时，返回的幅度与 K 相差不超过 {w} km/s。",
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
        "statement": f"In the 1730s the astronomical unit, the semi-major axis of Earth's orbit, lies between {lo_m} and "
                     f"{au_hi_m} million km; or between the 1730s and 2020 the sidereal year changed by more than {dP} d "
                     f"or rho by more than {drho}; {inherited}.",
        "statement_zh": f"18 世纪 30 年代，天文单位（地球轨道的半长轴）介于 {lo_m} 与 {au_hi_m} 百万千米之间；或者从 18 世纪 "
                        f"30 年代到 2020 年，恒星年的变化超过 {dP} d 或 ρ 的变化超过 {drho}；{inherited_zh}。",
        "inputs": [{"class": "DER", "ref": "z11.sun_distance"}, motion_in, template_h, frame_h,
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
        "statement": f"Target beyond the measurement frontier: an interval for the Earth-Sun distance from our own "
                     f"aberration readings narrower than {lo_m}-{hi_m} million km.",
        "statement_zh": f"测量边界之外的目标：只用我们自己复算的光行差读数，把日地距离定在比 {lo_m}–{hi_m} 百万千米更窄的区间内。",
        "inputs": [loop_in],
        "needs": f"aberration readings whose systematics are bounded by the data themselves: in Bradley's readings the "
                 f"two halves differ by {d['floor_a_arcsec']:.2f} arcsec (floor (a)), most of it the later half's own noise "
                 f"(150 readings, mostly of three stars); a longer or denser series, or a rule for floor (a) that "
                 f"separates noise from systematics, decided before the data are seen",
        "needs_zh": f"系统误差能由数据本身界定的光行差读数：布拉德雷的读数中前后两半相差 {d['floor_a_arcsec']:.2f} 角秒（下限 (a)），"
                    f"其中大部分是后一半自己的噪声（150 个读数，主要来自三颗星）；需要更长或更密的序列，或者在看数据之前"
                    f"定下能把噪声与系统误差分开的下限 (a) 规则",
    }
    return {"track": "main", "framework_version": fw_version,
            "entries": [distance, template, frame, au, precision]}


def v2_entries(shape, dlg):
    """Amendment 3: the exploration entry and the three dialogue verdicts (README 2.4-2.5)."""
    eps, yr = shape["eps"], shape["year"]
    hmi_in = {"class": "O", "what": f"the Sun's radius in SDO/HMI pixels from the limb fit of one image a day over {yr} "
                                     f"(RSUN_OBS / CDELT1 = R_SUN), {shape['n_valid_days']} valid days; scatter and daily "
                                     "sampling floors computed from the data",
              "what_zh": f"{yr} 年每天一幅 SDO/HMI 图像边缘拟合得到的以像素计的太阳半径（RSUN_OBS / CDELT1 = R_SUN），"
                         f"有效 {shape['n_valid_days']} 天；离散与每日抽样的下限由数据算出",
              "source": "JSOC hmi.Ic_720s keywords; JSOC Keywords for metadata (2013)"}
    sdo_in = {"class": "O", "what": "SDO is at most 42 200 km from the geocentre (inclined geosynchronous orbit)",
              "what_zh": "SDO 离地心至多 42 200 km（倾斜地球同步轨道）",
              "source": "Pesnell, Thompson & Chamberlin 2012, Solar Physics 275, 3; scaled by a Sun distance of at least "
                        "1e8 km: z11.sun_distance (at least 107.4 million km in the 1730s; amendment 5 S6) over Q exceeds "
                        "1.03e8 km, so this needs that the orbit did not shrink by more than 3% between the 1730s and 2020 "
                        "(amendment 4, disclosed; the first version's 148 million km around 1900 gave 1.4e8 km)"}
    geo_in = {"class": "M", "what": "a sphere of fixed size seen from distance d has angular radius arcsin(a/d); "
                                    "the ratio of distances is the inverse ratio of the radii in pixels when a / (image scale) "
                                    "is constant to within eps; conservative interval arithmetic",
              "what_zh": "大小固定的球从距离 d 处看，角半径为 arcsin(a/d)；当 a 与像元角尺度之比在 eps 以内不变时，"
                         "距离之比等于像素半径之比的倒数；保守的区间算术"}
    q_lo, q_hi = shape["statement_q_lo"], shape["statement_q_hi"]
    orbit = {
        "id": "z11.orbit_shape", "kind": "certain" if shape["certain"] else "frontier",
        "statement": f"Over {yr}, sampled at 00:00 TAI on each day with a valid image, the ratio of the largest to the "
                     f"smallest distance between the Earth's centre and the Sun's centre lies between {q_lo} and {q_hi}, or HMI's fitted limb radius, relative to the Sun's true angular "
                     f"radius over the image scale (the Sun's size, the instrument's scale and slow errors of the limb fit "
                     f"together), changed during {yr} by more than {eps:g} of itself.",
        "statement_zh": f"在 {yr} 年，按每个有有效图像的日子的 00:00 TAI 取样，地心与日心之间最大与最小距离之比介于 {q_lo} 与 {q_hi} 之间；或者 HMI 拟合的边缘半径"
                        f"相对于太阳真实角半径与像元角尺度之比（太阳的大小、仪器的尺度与边缘拟合的缓慢误差合在一起）"
                        f"在 {yr} 年中的变化超过其自身的 {eps:g}。",
        "inputs": [hmi_in, sdo_in, geo_in],
        "lean": "ledger/OrbitShape.lean",
    }
    if not shape["certain"]:
        orbit.update(frontier="measurement", needs="enough valid HMI days around both extremes (README 2.5)",
                     needs_zh="两个极值附近有足够的有效 HMI 日（README 2.5）")
        orbit.pop("lean")
    gravity_h = {"class": "H", "what": "the law of gravitation and relativistic N-body dynamics fitted to ranging, VLBI and optical data",
                 "what_zh": "引力定律与相对论 N 体动力学，拟合测距、VLBI 与光学数据"}
    d1 = {
        "id": "z11.dlg_de440", "kind": "dialogue_verdict", "verdict": dlg["d1_verdict"],
        "claim": "Park, Folkner, Williams & Boggs 2021, AJ 161, 105 (DE440/DE441): planetary orbits fitted to spacecraft "
                 "ranging, VLBI, lunar laser ranging and optical data with relativistic dynamics; inner-planet orbits aligned "
                 "with ICRF3 to about 0.2 mas. Horizons serves DE441.",
        "statement": f"DE441's longitude-averaged Earth-Sun distance over 1900, {dlg['d1_rbar_1900_mkm']:.3f} million km, lies "
                     f"{'inside' if dlg['d1_rbar_inside'] else 'outside'} our certain interval; its ratio of largest to smallest "
                     f"distance over {yr}, {dlg['d1_q_2020']:.5f}, lies {'inside' if dlg['d1_q_inside'] else 'outside'} "
                     f"the interval measured without gravity. Modes: exposing the premises of our own input rho (a gravitational "
                     f"fit, used as pipeline-trusted O), comparison, redoing with data. Its precision rests on the law of gravitation.",
        "statement_zh": f"DE441 给出的 1900 年按黄经平均的日地距离 {dlg['d1_rbar_1900_mkm']:.3f} 百万千米，"
                        f"{'在' if dlg['d1_rbar_inside'] else '不在'}我们的确定区间之内；它给出的 {yr} 年最大与最小距离之比 "
                        f"{dlg['d1_q_2020']:.5f}，{'在' if dlg['d1_q_inside'] else '不在'}不用引力测得的区间之内。"
                        f"对话方式：揭示我们自己的输入 ρ 的前提（引力拟合，作为信任管线的 O 使用）、对照、借数据重做。它的精度依赖引力定律。",
        "inputs": [{"class": "DER", "ref": "z11.sun_distance"}, {"class": "DER", "ref": "z11.orbit_shape"}, gravity_h],
    }
    quasar_h = {"class": "H", "what": "objects at cosmological distances show, on average, no collective proper motion or rotation",
                "what_zh": "宇宙学距离上的天体平均而言没有集体自行或转动"}
    gaia_o = {"class": "O", "what": "Gaia EDR3 astrometry (pipeline trust; Earth's barycentric velocity from the INPOP10e ephemeris)",
              "what_zh": "Gaia EDR3 天体测量（信任管线；地球的质心速度取自 INPOP10e 历表）",
              "source": "Gaia Collaboration, Lindegren et al. 2021"}
    d2 = {
        "id": "z11.dlg_gaia_acceleration", "kind": "dialogue_verdict", "verdict": "beyond_frontier",
        "claim": "Gaia Collaboration, Klioner et al. 2021, A&A 649, A9: the proper motions of quasar-like sources show a glide "
                 "of 5.05 +/- 0.35 microarcsec per year, an acceleration of the Solar System barycentre of "
                 "(2.32 +/- 0.16) x 10^-10 m/s^2 toward RA 269.1 deg, Dec -31.6 deg.",
        "statement": f"Aberration (K02) on the timescale of the Galactic year. Over the 22-year primary programme the secular "
                     f"aberration changes by {dlg['d2_dkappa_mas']:.3f} mas (threshold {dlg['d2_dkappa_threshold_mas']:.1f}); over "
                     f"120 years the barycentre's velocity changes by {dlg['d2_dv_ms']:.2f} m/s (threshold "
                     f"{dlg['d2_dv_threshold_ms']:.0f}): {'negligible for this unit' if dlg['d2_negligible'] else 'NOT negligible'}. "
                     "Beyond the frontier: reading the glide as acceleration needs the premise that distant sources have no "
                     "collective motion, and Gaia's pipeline.",
        "statement_zh": f"时间尺度为银河年的光行差（K02）。在 22 年的主值观测项目中，长期光行差变化 {dlg['d2_dkappa_mas']:.3f} mas"
                        f"（阈值 {dlg['d2_dkappa_threshold_mas']:.1f}）；120 年里质心速度变化 {dlg['d2_dv_ms']:.2f} m/s"
                        f"（阈值 {dlg['d2_dv_threshold_ms']:.0f}）：{'对本单元可以忽略' if dlg['d2_negligible'] else '不可忽略'}。"
                        "在边界之外：把滑移读成加速度，需要遥远的源没有集体运动这一前提，以及 Gaia 的管线。",
        "inputs": [{"class": "DER", "ref": "z11.sun_distance"}, quasar_h, gaia_o],
    }
    d3 = {
        "id": "z11.dlg_gaia_crf3", "kind": "dialogue_verdict", "verdict": "beyond_frontier",
        "claim": "Gaia Collaboration, Klioner et al. 2022, A&A 667, A148: Gaia-CRF3 fixes the rotational state of Gaia EDR3 with "
                 "about 1.6 million quasar-like sources, assuming objects at cosmological distances show on average no "
                 "rotation; residual spin about 0.8 microarcsec per year; bright stars (G < 13) spin by up to 80 microarcsec "
                 "per year relative to fainter ones (Cantat-Gaudin & Brandt 2021).",
        "statement": f"Our excluded alternative is a star-frame rotation faster than 1 arcsec per year; the bright-star frame of "
                     f"Gaia is fixed to the quasars to 80 microarcsec per year, a margin of {dlg['d3_margin']:.0f}. Beyond the "
                     "frontier: z11.star_frame would hold with this margin if the no-rotation premise and Gaia's bright-star "
                     "calibration were admitted; neither is M, O or L here.",
        "statement_zh": f"我们排除的那一支是恒星参考架每年转动快于 1 角秒；Gaia 的亮星参考架相对类星体固定到每年 80 微角秒以内，"
                        f"余量为 {dlg['d3_margin']:.0f} 倍。在边界之外：若接受不转动的前提与 Gaia 对亮星的定标，z11.star_frame "
                        "就以这一余量成立；但两者在这里都不是 M、O 或 L。",
        "inputs": [{"class": "DER", "ref": "z11.star_frame"}, quasar_h, gaia_o],
    }
    return [orbit, d1, d2, d3]


def _s1_module():
    spec = importlib.util.spec_from_file_location("z11_s1_sky", Path(__file__).with_name("s1_sky.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sky_rotation_entry(s1):
    """Amendment 5 S1 (README 2.6, 4.7; amendment 5a): the ledger entry z11.sky_rotation."""
    lo, hi = s1["statement_lo_s"], s1["statement_hi_s"]
    sm = s1["horizon"]["sigma_m_used_deg"]
    entry = {
        "id": "z11.sky_rotation", "kind": "certain" if s1["certain"] else "frontier",
        "statement": f"Seen from the all-sky camera MASN01 (Maryland) over 2024, one rigid rotation of a sphere about "
                     f"one axis fits the stars of the first night to {s1['night1']['rms_px']:.2f} pixel rms, and the sky "
                     f"returns to the same place after a time between {lo} and {hi} seconds of UTC; or the camera clock "
                     f"(DATE-OBS) is wrong by more than 2 s at a frame used, or the horizon misjudges the camera's turning "
                     f"about that axis by more than 5 times its error estimated from the data ({sm:.3f} deg) at a frame "
                     f"used, or the stars move on the sphere by more than 40 arcsec within the year.",
        "statement_zh": f"从马里兰的全天相机 MASN01 看，2024 年中一个球面绕一根轴的刚性转动，拟合第一夜的星到 "
                        f"{s1['night1']['rms_px']:.2f} 像素（均方根），天空经过 {lo} 到 {hi} 秒（UTC）回到同一位置；"
                        f"或者相机时钟（DATE-OBS）在所用的某一帧上误差超过 2 s，或者在所用的某一帧上，地平线对相机绕这根轴转动的"
                        f"测量误差超过由数据估计的误差（{sm:.3f}°）的 5 倍，或者一年之内恒星在球面上移动超过 40 角秒。",
        "inputs": [
            {"class": "O", "what": "MASN01 raw FITS frames (pixels, DATE-OBS, EXPTIME) of 2024-01-11 to 2025-01-10; "
                                   "CRVAL1/CRVAL2 never read",
             "what_zh": "MASN01 原始 FITS 帧（像素、DATE-OBS、EXPTIME），2024-01-11 到 2025-01-10；从不读 CRVAL1/CRVAL2",
             "source": "Maryland All-Sky Network archive, mdallsky.astro.umd.edu/masn01-archive"},
            {"class": "M", "what": "fisheye camera model, rigid rotation of a sphere (Rodrigues), least squares, turn "
                                   "counting by bootstrap from the clock's day, interval value +- (5 sigma + floor)",
             "what_zh": "鱼眼相机模型、球面的刚性转动（罗德里格斯公式）、最小二乘、从钟表的一天出发自举数圈数、区间 = 值 ±（5σ + 下限）"}],
        "lean": "ledger/SkyRotation.lean",
    }
    if not s1["certain"]:
        entry.update(frontier="measurement", needs="the rigidity and horizon checks of README 4.7 S1 (amendments 5a, 5b)",
                     needs_zh="README 4.7 S1 的刚性与地平线检验（修订 5a、5b）")
        entry.pop("lean")
    return entry


def _s2_module():
    spec = importlib.util.spec_from_file_location("z11_s2_sun", Path(__file__).with_name("s2_sun.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sun_motion_entry(s2):
    """Amendment 5 S2 (README 2.6, 4.7; amendment 5c): the ledger entry z11.sun_motion."""
    plo, phi, rh = s2["statement"]["P_lo_d"], s2["statement"]["P_hi_d"], s2["statement"]["rho_hi"]
    bm, A = s2["statement"]["b_max_deg"], s2["great_circle"]["half_year"]["A_arcsec"]
    entry = {
        "id": "z11.sun_motion", "kind": "certain" if s2["certain"] else "frontier",
        "statement": f"Seen from SOHO in 2020, the Sun moves among the stars along a great circle, apart from a "
                     f"half-year wobble of {A:.0f} arcsec across it, departing from it by less than {bm:.2f} deg after that "
                     f"wobble; it returns to the same stars after a time between {plo} and {phi} days of UTC; the ratio of "
                     f"its fastest to slowest motion over the year is below {rh}; both bounds include the half-year term "
                     f"that one year of data cannot separate from SOHO's own orbit. Or the LASCO C3 image geometry (scale "
                     f"and distortion) changed during 2020 by more than 1e-3 of itself, or SOHO's pointing let the "
                     f"occulter wander relative to the Sun's centre by more than 1 arcmin between frames of the same "
                     f"roll state.",
        "statement_zh": f"从 SOHO 看，2020 年太阳在恒星之间沿一个大圆移动：除去横向 {A:.0f} 角秒的半年摆动之后，偏离这个大圆"
                        f"不超过 {bm:.2f}°；它经过 {plo} 到 {phi} 天（UTC）回到同一批恒星旁；一年中最快与最慢移动之比低于 "
                        f"{rh}；两个界限都包含一年数据无法与 SOHO 自身轨道分开的半年项。或者 LASCO C3 的成像几何（像元尺度"
                        f"与畸变）在 2020 年内变化超过自身的 10⁻³，或者 SOHO 的指向使遮光板在同一滚转状态的各帧之间相对太阳"
                        f"中心漂移超过 1′。",
        "inputs": [
            {"class": "O", "what": "SOHO/LASCO C3 quicklook frames (Helioviewer JPEG2000; star pixels, the occulter's "
                                   "shadow, DATE_OBS), one every 4 days 2020-01-01 to 2021-01-31; WCS keywords and "
                                   "CDELT never used",
             "what_zh": "SOHO/LASCO C3 快视帧（Helioviewer JPEG2000；恒星像素、遮光板阴影、DATE_OBS），2020-01-01 至 "
                        "2021-01-31 每 4 天一帧；从不使用 WCS 关键字与 CDELT",
             "source": "api.helioviewer.org/jp2/LASCO-C3/"},
            {"class": "M", "what": "similarity matching of star pairs, one bundle of camera attitudes on the sphere "
                                   "(gnomonic projection, one radial term), least squares, interval value +- (5 sigma + floor)",
             "what_zh": "恒星对的相似变换匹配、球面上相机姿态的整体平差（日心投影、一个径向项）、最小二乘、区间 = 值 ±（5σ + 下限）"}],
        "lean": "ledger/SunMotion.lean",
    }
    if not s2["certain"]:
        entry.update(frontier="measurement", needs="the great-circle and geometry checks of README 4.7 S2 (amendment 5c)",
                     needs_zh="README 4.7 S2 的大圆与成像几何检验（修订 5c）")
        entry.pop("lean")
    return entry


def _s7_module():
    spec = importlib.util.spec_from_file_location("z11_s7_pulsar", Path(__file__).with_name("s7_pulsar.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def roemer_entries(s7):
    """Amendment 6 (README 2.7, 4.8): z11.roemer_chord and z11.roemer_distance. The pre-registered run stops
    or fails a pass condition, so both are frontier entries; the Lean modules of 4.8 step 11 are written only
    for a run that passes."""
    if s7["stopped"]:
        why = s7["why"]
    else:
        why = ("pass conditions: unique numbering " + str(s7["unique"]["pass_i"] and s7["unique"]["pass_ii"])
               + f", clipped {s7['clipped_fraction']:.4f}, simulation {s7['simulation']['within_5sigma']}")
    bc = s7.get("before_clip") or {}
    detail = (f"; before the clip the model left {bc['rms_ms']:.1f} ms rms, at most {bc['max_abs_ms']:.0f} ms "
              f"({bc['max_abs_turn']:.1f} pulse periods)") if bc else ""
    detail_zh = (f"；剔除之前模型残差 {bc['rms_ms']:.1f} ms rms，最大 {bc['max_abs_ms']:.0f} ms"
                 f"（{bc['max_abs_turn']:.1f} 个脉冲周期）") if bc else ""
    chord = {
        "id": "z11.roemer_chord", "kind": "frontier", "frontier": "measurement",
        "statement": "Target: the swing PP of the yearly part of the arrival times of the pulsar J1730-2304, 1994-2014, "
                     "from a model of the Earth's motion that uses no law of gravitation (README 2.7 S7a).",
        "statement_zh": "目标：在不用任何引力定律的地球运动模型下，得到 1994–2014 年脉冲星 J1730-2304 到达时间周年部分的摆动 PP"
                        "（README 2.7 S7a）。",
        "inputs": [{"class": "O", "what": "IPTA DR2 VersionA arrival times of J1730-2304 (ten tim files)",
                    "what_zh": "IPTA DR2 VersionA 中 J1730-2304 的到达时间（十个 tim 文件）",
                    "source": "gitlab.com/IPTA/DR2 release/VersionA/J1730-2304/tims"},
                   {"class": "O", "what": "ITRF site positions (tempo2 observatories.dat), quoted",
                    "what_zh": "ITRF 台站位置（tempo2 observatories.dat），引用",
                    "source": "bitbucket.org/psrsoft/tempo2 T2runtime/observatory"}],
        "needs": f"a fit that passes the gates of README 4.8 (stopped: {why}{detail}); the pre-registered gravity-free model of the "
                 f"Earth's motion does not follow these arrival times to within a pulse period",
        "needs_zh": f"通过 README 4.8 各项检验的拟合（已停止：{why}{detail_zh}）；预注册的、不用引力的地球运动模型跟不上这些到达时间，"
                    f"误差超过一个脉冲周期"}
    dist = {
        "id": "z11.roemer_distance", "kind": "frontier", "frontier": "inference",
        "statement": "Target: the Earth-Sun distance averaged over the Sun's longitude, 1994-2014, from the swing of "
                     "z11.roemer_chord and S2's rho, under an ellipse template of 20 000 km (README 2.7 S7b).",
        "statement_zh": "目标：由 z11.roemer_chord 的摆动与 S2 的 ρ，在 20 000 km 的椭圆样式下，得到 1994–2014 年按太阳黄经平均的"
                        "日地距离（README 2.7 S7b）。",
        "inputs": [{"class": "DER", "ref": "z11.roemer_chord"}, {"class": "DER", "ref": "z11.sun_motion"},
                   {"class": "H", "what": "the Earth's yearly path is, within 20 000 km, an ellipse with the Sun at a focus "
                                          "swept at equal areas in equal times",
                    "what_zh": "地球的周年路径在 20 000 km 以内是一个太阳位于焦点、相等时间扫过相等面积的椭圆"}],
        "needs": "a certain z11.roemer_chord", "needs_zh": "确定的 z11.roemer_chord"}
    return [chord, dist]


def _s3_module():
    spec = importlib.util.spec_from_file_location("z11_s3_bradley", Path(__file__).with_name("s3_bradley.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod



def _s3_statement(s3):
    """S3 statement rounded outward, comparisons, and the certain gate (README 4.7 S3: common law, clipping,
    the simulated loop recovered within 5 sigma)."""
    s3["statement"] = {"kappa_lo": math.floor(s3["kappa_lo"] * 100) / 100, "kappa_hi": math.ceil(s3["kappa_hi"] * 100) / 100}
    lo, hi = s3["statement"]["kappa_lo"], s3["statement"]["kappa_hi"]
    s3["comparison"].update({"iau_1976_kappa": 20.49552,
                             "busch_kew_inside": lo <= s3["comparison"]["busch_kew"] <= hi,
                             "busch_combined_inside": lo <= s3["comparison"]["busch_combined"] <= hi,
                             "iau_inside": lo <= 20.49552 <= hi})
    s3["certain"] = ((not s3["stopped"]) and s3["common_law_pass"] and s3["clipped_fraction"] <= 0.02
                     and s3["simulation"]["within_5sigma"])

def aberration_loop_entry(s3):
    """Amendment 5 S3 (README 2.6, 4.7; amendment 5d): the ledger entry z11.aberration_loop."""
    if s3["stopped"]:
        return {"id": "z11.aberration_loop", "kind": "frontier", "frontier": "measurement",
                "statement": "Target: one yearly law with a common kappa fitted to Bradley's Wanstead readings, 1727-1747.",
                "statement_zh": "目标：用同一条周年规律与共同的 κ 拟合布拉德雷 1727–1747 年在 Wanstead 的读数。",
                "inputs": [{"class": "O", "what": "Busch 1838, Table V (transcribed)", "what_zh": "Busch 1838 表 V（转录）",
                            "source": "archive.org reductionofobser00buscrich, reductionobserv00buscgoog"}],
                "needs": f"a fit with at most 2% of readings clipped (stopped: {s3.get('why')})",
                "needs_zh": f"剔除不超过 2% 读数的拟合（已停止：{s3.get('why')}）"}
    lo, hi = s3["statement"]["kappa_lo"], s3["statement"]["kappa_hi"]
    n, ns = s3["n"], len(s3["stars"])
    instr = "" if s3["with_I"] else (", or the sector had a yearly change common to all stars larger than 0.2 arcsec")
    instr_zh = "" if s3["with_I"] else "，或者扇形仪有一个对所有星共同、大于 0.2 角秒的周年变化"
    entry = {
        "id": "z11.aberration_loop", "kind": "certain" if s3["certain"] else "frontier",
        "statement": f"In Bradley's zenith-sector readings at Wanstead, 1727-1747 ({n} readings of {ns} stars within 3 deg "
                     f"of the zenith), every star's position, after its slow terms are removed, moves through a yearly "
                     f"cycle fitted by one common law kappa e.u(t), with u(t) turning once per {s3['P_Y']:.2f} days in one "
                     f"plane fitted from the stars, and kappa lies between {lo} and {hi} arcsec; or the Wanstead sector's "
                     f"scale (1 division = 0.98886 arcsec) is wrong by more than 1e-3 of itself{instr}.",
        "statement_zh": f"在布拉德雷 1727–1747 年于 Wanstead 的天顶扇形仪读数中（天顶 3° 以内 {ns} 颗星的 {n} 次读数），每颗星"
                        f"的位置去掉缓慢项之后都做一年一周的运动，由同一条规律 κ ê·u(t) 拟合：u(t) 每 {s3['P_Y']:.2f} 天在"
                        f"一个由这些星拟合出的平面内转一圈；κ 在 {lo} 与 {hi} 角秒之间；或者 Wanstead 扇形仪的尺度"
                        f"（1 格 = 0.98886 角秒）误差超过自身的 10⁻³{instr_zh}。",
        "inputs": [
            {"class": "O", "what": "Busch 1838, Table V: day of observation and division of the micrometer, as printed, "
                                   "transcribed from two scans (Internet Archive, UC and Oxford copies) with a third OCR "
                                   "text, Busch's printed corrections and rows checked on the page images; the side of "
                                   "the arc dot and the 5' dot steps read from the signs of Busch's last two columns",
             "what_zh": "Busch 1838 表 V：观测日期与测微器格数（照印出的），由两份扫描（Internet Archive 的加州本与牛津本）"
                        "及第三份 OCR 文本转录，用上 Busch 印出的勘误与对页面图像的核对；星在弧上点的哪一侧与 5′ 点的换点"
                        "取自 Busch 最后两列的符号",
             "source": "archive.org reductionofobser00buscrich, reductionobserv00buscgoog; distantreader.org uc2 ark 13960/t7dr2r44m"},
            {"class": "O", "what": "the sector's scale, 1 division = 0.98886 arcsec (Bradley's calibration, 1747, Busch p. 3); "
                                   "star declinations from Busch's table headings, right ascensions for 1730 from his p. 6",
             "what_zh": "扇形仪的尺度 1 格 = 0.98886 角秒（布拉德雷 1747 年的标定，Busch 第 3 页）；恒星赤纬取自 Busch 的表头，"
                        "1730 年赤经取自其第 6 页",
             "source": "Busch 1838, Reduction of the observations made by Bradley at Kew and Wansted, pp. 3, 6 (same scans)"},
            {"class": "M", "what": "least squares with variable projection (plane's pole, period, long period), weights per "
                                   "period, interval value +- (5 sigma + floor); S2's year places each culmination within "
                                   "its day and starts the period search only (the period is fitted freely; a change of "
                                   f"S2's year by one day moves kappa by {s3['s2_year_sensitivity']['max_abs']:.3f} arcsec)",
             "what_zh": "变量投影的最小二乘（平面的极、周期、长周期）、按时期加权、区间 = 值 ±（5σ + 下限）；S2 的年只用来把每次"
                        "中天放进当天的正确时刻、并作为周期搜索的起点"
                        f"（周期自由拟合；S2 的年改变一天，κ 变化 {s3['s2_year_sensitivity']['max_abs']:.3f} 角秒）"}],
        "lean": "ledger/AberrationLoop.lean",
    }
    if not s3["certain"]:
        entry.update(frontier="measurement", needs="the common-law test of README 4.7 S3",
                     needs_zh="README 4.7 S3 的同一规律检验")
        entry.pop("lean")
    return entry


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

    # ---- amendment 3: exploration (README 2.5, 4.6) ----
    yr = PARAMS["shape_year"]
    ndays = 366 if (yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)) else 365
    hmi_text = Path(ctx.http(HMI_KEYS.format(year=yr, days=ndays), label=f"JSOC HMI keywords {yr}", max_bytes=300_000,
                             suffix=".json")).read_text(encoding="utf-8", errors="replace")
    days = hmi_radii(hmi_text)
    n_year_days = 366 if (yr % 4 == 0 and (yr % 100 != 0 or yr % 400 == 0)) else 365
    shape = shape_interval(days, PARAMS["shape_eps"], PARAMS["sdo_offset_km"], PARAMS["sdo_min_sun_km"], PARAMS["shape_k"],
                           n_year_days)
    shape.update(year=yr, q_lo_t=math.floor(shape["q_lo"] * 1e4), q_hi_t=math.ceil(shape["q_hi"] * 1e4))
    shape.update(statement_q_lo=shape["q_lo_t"] / 1e4, statement_q_hi=shape["q_hi_t"] / 1e4)
    shape_measured = (shape["n_valid_days"] >= PARAMS["min_valid_days"] and shape["extremes_covered"]
                      and shape["q_lo"] > 1 and math.isfinite(shape["q_hi"]))
    ctx.log(f"HMI {yr}: {shape['n_valid_days']} valid days, R {shape['R_min_px']:.3f}..{shape['R_max_px']:.3f} px, "
            f"ratio {shape['ratio_measured']:.5f}, Q in [{shape['q_lo']:.5f}, {shape['q_hi']:.5f}]")
    # dialogue D1: DE441 over 1900 and over the exploration year
    # one full turn of longitude of date takes a tropical year, so the series runs 5 days past the year
    h1900 = Path(ctx.http(HORIZONS_DIST.format(start=PARAMS["horizons_start"], stop=_plus_days(PARAMS["horizons_stop"], 5)),
                          label="JPL Horizons DE441: Sun distance and longitude 1900", max_bytes=200_000)).read_text(
        encoding="utf-8", errors="replace")
    hyr = Path(ctx.http(HORIZONS_DIST.format(start=f"{yr}-01-01", stop=f"{yr + 1}-01-01"),
                        label=f"JPL Horizons DE441: Sun distance and longitude {yr}", max_bytes=200_000)).read_text(
        encoding="utf-8", errors="replace")
    dist1900, lon1900 = horizons_dist_lon(h1900)
    rbar1900 = longitude_average(dist1900, lon1900)
    dist_yr, lon_yr = horizons_dist_lon(hyr)
    q_de = max(dist_yr) / min(dist_yr)
    rho_yr = daily_motion_ratio(lon_yr)["ratio"]
    shape["comparison_q_de441"] = q_de
    shape["comparison_inside"] = shape["statement_q_lo"] <= q_de <= shape["statement_q_hi"]
    shape["certain"] = shape_measured and shape["comparison_inside"]
    stab = product_stability(days, PARAMS["shape_eps"])
    dlg = {"d1_rbar_1900_mkm": rbar1900 / 1e6, "d1_rbar_inside": stmt_lo * 1e6 <= rbar1900 <= stmt_hi * 1e6,
           "d1_q_2020": q_de, "d1_q_inside": shape["comparison_inside"],
           "d1_rho_yr": rho_yr, "d1_rho_over_q2": rho_yr / q_de ** 2, "d1_rho_over_qmeas2": rho_yr / shape["ratio_measured"] ** 2,
           "d1_product_stability": stab,
           "d2_dkappa_mas": GLIDE_UAS_PER_YR * PRIMARY_PROGRAMME_YR / 1000,
           "d2_dkappa_threshold_mas": 0.1 * kappa["floor_arcsec"] * 1000,
           "d2_dv_ms": ACCEL_M_S2 * EPOCH_SPAN_YR * YEAR_S, "d2_dv_threshold_ms": 0.1 * w * 1000,
           "d3_margin": om * 1e6 / BRIGHT_SPIN_UAS_PER_YR, "d3_crf3_spin_uas_per_yr": CRF3_SPIN_UAS_PER_YR}
    dlg["d2_negligible"] = (dlg["d2_dkappa_mas"] < dlg["d2_dkappa_threshold_mas"]
                            and dlg["d2_dv_ms"] < dlg["d2_dv_threshold_ms"])
    dlg["d1_verdict"] = "extended" if (dlg["d1_rbar_inside"] and dlg["d1_q_inside"]) else "refuted"
    ctx.log(f"D1: DE441 r_bar(1900) {rbar1900 / 1e6:.3f} Mkm, Q({yr}) {q_de:.6f}, rho {rho_yr:.5f}; "
            f"HMI x DE441 product peak-to-peak {stab['peak_to_peak']:.2e}, annual {stab['annual_amplitude']:.2e}")
    ctx.save("exploration", {"params": dict(PARAMS), "shape": shape,
                             "daily": [{"t_rec": x["t_rec"], "R_px": round(x["R_px"], 5)} for x in days]})
    ctx.save("dialogue", {"params": dict(PARAMS), **dlg})

    # ---- amendment 5, S1: the stellar day from our own frames (README 2.6, 4.7; amendment 5a) ----
    s1 = _s1_module().run_s1(ctx)
    s1["statement_lo_s"] = math.floor(s1["interval"]["T_lo_s"] * 100) / 100
    s1["statement_hi_s"] = math.ceil(s1["interval"]["T_hi_s"] * 100) / 100
    s1["comparison"] = {"iers_sidereal_day_s": SIDEREAL_DAY_S,
                        "inside": s1["statement_lo_s"] <= SIDEREAL_DAY_S <= s1["statement_hi_s"],
                        "note": "IERS value is referred to the moving equinox; relative to the stars the day is longer "
                                "by the precession over one day, about 0.008 s"}
    s1["certain"] = (s1["night1"]["rms_px"] <= 0.30 and s1["fit"]["n_later"] >= 3
                     and s1["comparison"]["inside"])
    ctx.log(f"S1 statement: T* in [{s1['statement_lo_s']}, {s1['statement_hi_s']}] s; certain {s1['certain']}")
    ctx.save("sky_rotation", s1)

    # ---- amendment 5, S2: the Sun among the stars, the year and rho (README 2.6, 4.7; amendment 5c) ----
    s2 = _s2_module().run_s2(ctx)
    iv, gc = s2["interval"], s2["great_circle"]
    s2["statement"] = {"P_lo_d": math.floor(iv["P_lo_d"] * 100) / 100, "P_hi_d": math.ceil(iv["P_hi_d"] * 100) / 100,
                       "rho_hi": math.ceil(s2["rho"]["rho_hi"] * 1000) / 1000,
                       "b_max_deg": math.ceil(gc["b_max_after_half_year_deg"] * 100) / 100}
    tstar_d = s1["fit"]["T_s"] / 86400.0
    s2["check_one_more_turn"] = {
        "T_star_s": s1["fit"]["T_s"], "P_implied_d": tstar_d / (1 - tstar_d),
        "P_implied_range_d": [s1["statement_lo_s"] / (86400 - s1["statement_lo_s"]),
                              s1["statement_hi_s"] / (86400 - s1["statement_hi_s"])],
        "note": "one more turn per year against the stars than against the Sun: 1/T* - 1/86400 s = 1/P; "
                "P_implied = T* / (86400 s - T*) in days, compared with S2's interval"}
    ck = s2["check_one_more_turn"]
    ck["overlaps"] = ck["P_implied_range_d"][0] <= s2["statement"]["P_hi_d"] and ck["P_implied_range_d"][1] >= s2["statement"]["P_lo_d"]
    s2["comparison"] = {"iers_sidereal_year_d": SIDEREAL_YEAR_D,
                        "inside": s2["statement"]["P_lo_d"] <= SIDEREAL_YEAR_D <= s2["statement"]["P_hi_d"],
                        "note": "made after the fit; the IERS value is the Earth's, not SOHO's"}
    s2["certain"] = (gc["pass_after_half_year"] and s2["geometry"]["pass"] and s2["bundle"]["frac_clipped"] <= 0.02
                     and s2["comparison"]["inside"])
    ctx.log(f"S2 statement: P in [{s2['statement']['P_lo_d']}, {s2['statement']['P_hi_d']}] d, rho_hi "
            f"{s2['statement']['rho_hi']}, b_max {s2['statement']['b_max_deg']} deg (literal {gc['b_max_literal_deg']:.3f}); "
            f"certain {s2['certain']}")
    ctx.save("sun_motion", s2)

    # ---- amendment 5, S3: the aberration loop from Bradley's readings (README 2.6, 4.7; amendment 5d) ----
    s3, table = _s3_module().run_s3(ctx, s2["interval"]["P_d"], (s2["interval"]["P_lo_d"], s2["interval"]["P_hi_d"]))
    if s3["stopped"]:
        # README 4.7 S3: more than 2% clipped stops the fit; the entry is then a measurement frontier
        s3.update(certain=False, statement=None)
        ctx.log(f"S3 stopped ({s3.get('why')}); the entry is a measurement frontier")
    else:
        _s3_statement(s3)
        ctx.log(f"S3 statement: kappa in [{s3['statement']['kappa_lo']}, {s3['statement']['kappa_hi']}] arcsec "
                f"(kappa {s3['kappa']:.3f} +- {s3['sigma_kappa']:.3f}, floor {s3['floor']['delta']:.3f}); "
                f"P_Y {s3['P_Y']:.3f} d; obliquity {s3['obliquity_deg']:.3f} deg; certain {s3['certain']}")
    ctx.save("aberration_loop", s3)
    ctx.save("bradley_table", table)

    # ---- amendment 5, S6: the distance from our own S2 and S3 (README 2.6, 4.7) ----
    if s3["stopped"]:
        raise RuntimeError("S3 stopped (more than 2% clipped): S6 has no kappa interval; see results/aberration_loop.json")
    s6 = s6_distance(s2, s3, w, om, PARAMS["epoch_dP_d"], PARAMS["epoch_drho"])
    lo6, hi6, au6 = s6["statement_lo_mkm"], s6["statement_hi_mkm"], s6["au_statement_hi_mkm"]
    s6["comparison"] = {"iau_au_km": IAU_AU_KM, "semi_minor_km": semi_minor, "ecc_compare": ECC_COMPARE,
                        "semi_minor_inside": lo6 * 1e6 <= semi_minor <= hi6 * 1e6,
                        "au_inside_au_interval": lo6 * 1e6 <= IAU_AU_KM <= au6 * 1e6,
                        "de441_rbar_1900_mkm": rbar1900 / 1e6,
                        "first_version_mkm": [stmt_lo, stmt_hi],
                        "note": "made after the computation; none of these values is an input"}
    # README 2.1 rule kept: a certain interval that excluded the comparison value is demoted
    s6["certain"] = (s6["measured"] and s2["certain"] and s3["certain"] and s6["comparison"]["semi_minor_inside"])
    ctx.log(f"S6: distance {s6['distance']['lo_km'] / 1e6:.3f} .. {s6['distance']['hi_km'] / 1e6:.3f} million km; "
            f"statement {lo6} .. {hi6}; AU up to {au6}; certain {s6['certain']}")
    ctx.save("distance_s6", s6)
    # dialogue D1 now compares DE441 with S6's interval (the first version's stays in sun_distance.json)
    dlg["d1_rbar_inside"] = lo6 * 1e6 <= rbar1900 <= hi6 * 1e6
    dlg["d1_compared_with"] = "z11.sun_distance as rebuilt by S6"
    dlg["d1_verdict"] = "extended" if (dlg["d1_rbar_inside"] and dlg["d1_q_inside"]) else "refuted"
    ctx.save("dialogue", {"params": dict(PARAMS), **dlg})

    # ---- amendment 6, S7: the pulsar route (README 2.7, 3.2, 4.8) ----
    s7mod = _s7_module()

    def fetch(url, label, max_bytes):
        return Path(ctx.http(url, label=label, max_bytes=int(max_bytes))).read_text(encoding="utf-8", errors="replace")
    st2 = s2["statement"]
    s7 = s7mod.run_s7(fetch, st2, s2_P_d=0.5 * (st2["P_lo_d"] + st2["P_hi_d"]))
    s7["comparison"] = {"s6_mkm": [lo6, hi6], "semi_minor_km": semi_minor,
                        "note": "made after the computation; none of these values is an input"}
    ctx.log(f"S7: stopped {s7['stopped']} ({s7.get('why')}); diagnostics PP "
            f"{(s7.get('diagnostics') or {}).get('PP_min_s')} .. {(s7.get('diagnostics') or {}).get('PP_max_s')} s")
    ctx.save("roemer", s7)

    fw = L.load_framework(ctx.path.parent / "013-z00-zero-assumption-framework" / "framework.yaml")
    led = z11_ledger(fw["version"], {"statement_lo_mkm": lo6, "statement_hi_mkm": hi6, "au_statement_hi_mkm": au6,
                                     "w_kms": w, "omega_arcsec_per_yr": om, "epoch_dP_d": PARAMS["epoch_dP_d"],
                                     "epoch_drho": PARAMS["epoch_drho"], "floor_a_arcsec": s3["floor"]["a_halves"]},
                     s6["certain"])
    led["entries"] += v2_entries(shape, dlg)
    led["entries"].append(sky_rotation_entry(s1))
    led["entries"].append(sun_motion_entry(s2))
    led["entries"].append(aberration_loop_entry(s3))
    led["entries"] += roemer_entries(s7)
    ctx.save("ledger", led)
    ledgers = L.load_ledgers(ctx.path.parent)
    ledgers[ctx.path.name] = led  # an explore run writes elsewhere: check the ledger it just built
    errors = L.ledger_errors(ledgers, fw)
    ctx.log(f"ledger: {len(errors)} problems over {len(ledgers)} series ledgers")

    summary = {"framework_version": fw["version"], "params": dict(PARAMS), "certain": s6["certain"],
               "distance_mkm": [lo6, hi6], "au_mkm": [lo6, au6], "epoch": "1730s (Bradley) with S2's year and rho (2020)",
               "kappa_arcsec": [s3["statement"]["kappa_lo"], s3["statement"]["kappa_hi"]],
               "rho_hi": s6["inputs"]["rho_hi"], "s_max": round(s6["distance"]["s_max"], 5),
               "semi_minor_inside": s6["comparison"]["semi_minor_inside"],
               "au_inside": s6["comparison"]["au_inside_au_interval"],
               "first_version": {"distance_mkm": [stmt_lo, stmt_hi], "au_mkm": [stmt_lo, au_hi], "certain_then": certain,
                                 "kappa_arcsec": [round(kappa["lo_arcsec"], 4), round(kappa["hi_arcsec"], 4)],
                                 "note": "literature kappa, IERS year and an ephemeris rho; kept as a comparison (README 2.6 S6)"},
               "orbit_shape_certain": shape["certain"], "q": [shape["statement_q_lo"], shape["statement_q_hi"]],
               "dialogue_verdicts": {"d1": dlg["d1_verdict"], "d2": "beyond_frontier", "d3": "beyond_frontier"},
               "sky_rotation_s": [s1["statement_lo_s"], s1["statement_hi_s"]], "sky_rotation_certain": s1["certain"],
               "sun_motion": {"P_d": [s2["statement"]["P_lo_d"], s2["statement"]["P_hi_d"]], "rho_hi": s2["statement"]["rho_hi"],
                              "b_max_deg": s2["statement"]["b_max_deg"], "certain": s2["certain"]},
               "aberration_loop": ({"stopped": True, "certain": False} if s3["stopped"] else
                                   {"kappa_arcsec": [s3["statement"]["kappa_lo"], s3["statement"]["kappa_hi"]],
                                    "kappa": round(s3["kappa"], 4), "P_Y_d": round(s3["P_Y"], 3),
                                    "obliquity_deg": round(s3["obliquity_deg"], 3), "certain": s3["certain"]}),
               "roemer": {"stopped": s7["stopped"], "why": s7.get("why"), "certain": False,
                          "PP_diagnostic_s": ([round(s7["diagnostics"]["PP_min_s"], 3), round(s7["diagnostics"]["PP_max_s"], 3)]
                                              if s7.get("diagnostics") else None)},
               "ledger_ok": not errors, "errors": errors}
    ctx.save("summary", summary)
    return summary
