"""Assertions that this study's conclusions still hold, read from results/.

Run the study first: python -m astrolab run 014-z11-sky-geometry-and-time
"""
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent
RESULTS = HERE / "results"

# Pre-registered values (README sections 2-4, framework v1); a change here is an amendment.
PINNED = {"k": 5, "w_kms": 0.1, "omega_arcsec_per_yr": 1.0, "year_floor_d": 0.01, "rho_floor": 0.03}
KAPPA_PRIMARY = (20.525, 0.0043)
KAPPA_FLOOR_SET = [20.489, 20.475, 20.479, 20.511, 20.528, 20.5120, 20.511, 20.4859, 20.521]


def load(name):
    path = RESULTS / f"{name}.json"
    if not path.exists():
        pytest.skip(f"{path.name} missing; run the study first")
    return json.loads(path.read_text(encoding="utf-8"))


def run_module():
    spec = importlib.util.spec_from_file_location("z11_run", HERE / "run.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_preregistered_values():
    r = load("sun_distance")
    for key, val in PINNED.items():
        assert r["params"][key] == val, key
    mod = run_module()
    for key, val in PINNED.items():
        assert mod.PARAMS[key] == val, key  # run.py itself, not only the saved results
    assert mod.KAPPA_PRIMARY == KAPPA_PRIMARY
    assert sorted(mod.KAPPA_FLOOR_SET.values()) == sorted(KAPPA_FLOOR_SET)
    import yaml
    fw = yaml.safe_load((HERE.parent / "013-z00-zero-assumption-framework" / "framework.yaml").read_text(encoding="utf-8"))
    assert fw["criterion"]["k"] == PINNED["k"]  # the framework's k


def test_kappa_interval_recomputed():
    r = load("sun_distance")["kappa"]
    kp, pe = KAPPA_PRIMARY
    half = PINNED["k"] * 1.4826 * pe + max(abs(x - kp) for x in KAPPA_FLOOR_SET)
    assert math.isclose(r["lo_arcsec"], kp - half, abs_tol=1e-9)
    assert math.isclose(r["hi_arcsec"], kp + half, abs_tol=1e-9)


def test_distance_recomputed_and_statement_contains_it():
    r = load("sun_distance")
    mod = run_module()
    d = mod.distance_bounds(r["kappa"]["lo_arcsec"], r["kappa"]["hi_arcsec"], r["year"]["lo_d"], r["year"]["hi_d"],
                            r["rho"]["ratio"] + PINNED["rho_floor"], PINNED["w_kms"], PINNED["omega_arcsec_per_yr"])
    x = r["distance"]
    # independent of run.distance_bounds: README 4.2 written out from the saved inputs
    arcsec, day = math.pi / 648000, 86400.0
    w = PINNED["w_kms"]
    ff = PINNED["omega_arcsec_per_yr"] * arcsec / (2 * math.pi)
    rho_hi = r["rho"]["ratio"] + PINNED["rho_floor"]
    s_max = (rho_hi - 1) / math.pi
    # the true amplitude lies within w of the classical one (README 4.1 step 2)
    k_lo, k_hi = r["kappa"]["lo_arcsec"] * arcsec * 299792.458 - w, r["kappa"]["hi_arcsec"] * arcsec * 299792.458 + w
    # frame rotation: in P and in the measured rate, the latter at most rho times (README 4.1 step 3)
    lo = r["year"]["lo_d"] * day * (1 - ff) / (1 + rho_hi * ff) / (2 * math.pi) * (k_lo * (1 - s_max ** 2) - w)
    hi = r["year"]["hi_d"] * day * (1 + ff) / (1 - rho_hi * ff) / (2 * math.pi) * (k_hi + w)
    assert math.isclose(lo, x["lo_km"], rel_tol=1e-12) and math.isclose(hi, x["hi_km"], rel_tol=1e-12)
    assert math.isclose(r["year"]["lo_d"], 365.256363004 - PINNED["year_floor_d"], abs_tol=1e-12)
    assert math.isclose(d["lo_km"], x["lo_km"], rel_tol=1e-12) and math.isclose(d["hi_km"], x["hi_km"], rel_tol=1e-12)
    # the Lean thresholds are outward roundings, and the statement contains the threshold interval
    th = x["from_thresholds"]
    assert th["lo_km"] <= d["lo_km"] and th["hi_km"] >= d["hi_km"]
    assert x["statement_lo_mkm"] * 1e6 <= th["lo_km"] and x["statement_hi_mkm"] * 1e6 >= th["hi_km"]
    assert x["au_statement_hi_mkm"] * 1e6 >= th["au_hi_km"]
    assert d["monotone"] and r["rho"]["max_abs_lat_arcsec"] < 1.0
    assert x["certain"] == (d["lo_km"] > 0 and r["comparison"]["semi_minor_inside"])


def test_first_version_thresholds():
    """The first version (literature kappa, IERS year, ephemeris rho) is kept as a comparison (README 2.6 S6);
    its Lean module was rewritten for S6, so only its thresholds are checked here."""
    r = load("sun_distance")
    th = r["thresholds"]
    assert th == {"kappa_lo_mas": 20443, "kappa_hi_mas": 20607, "year_lo_md": 365246, "year_hi_md": 365267,
                  "rho_hi_c": 111, "lat_max_mas": th["lat_max_mas"]}
    assert th["lat_max_mas"] < 1000
    assert (r["distance"]["statement_lo_mkm"], r["distance"]["statement_hi_mkm"]) == (148.0, 151.5)


def test_ledger_verdicts():
    led = load("ledger")
    kinds = {e["id"]: (e["kind"], e.get("frontier")) for e in led["entries"]}
    assert kinds == {"z11.sun_distance": ("certain", None), "z11.velocity_template": ("frontier", "inference"),
                     "z11.star_frame": ("frontier", "inference"), "z11.au": ("frontier", "inference"),
                     "z11.distance_precision": ("frontier", "measurement"),
                     # amendment 3
                     "z11.orbit_shape": ("certain", None), "z11.dlg_de440": ("dialogue_verdict", None),
                     "z11.dlg_gaia_acceleration": ("dialogue_verdict", None), "z11.dlg_gaia_crf3": ("dialogue_verdict", None),
                     # amendment 5, S1
                     "z11.sky_rotation": ("certain", None),
                     # amendment 5, S2
                     "z11.sun_motion": ("certain", None),
                     # amendment 5, S3
                     "z11.aberration_loop": ("certain", None),
                     # amendment 6, S7 (stopped as pre-registered)
                     "z11.roemer_chord": ("frontier", "measurement"),
                     "z11.roemer_distance": ("frontier", "inference")}


def test_comparison_inside():
    """README 2.1: a certain interval that excluded the IAU-implied semi-minor axis would be demoted."""
    c = load("sun_distance")["comparison"]
    assert c["semi_minor_inside"] and c["au_inside_au_interval"]
    assert c["kappa_iau1976_inside"]  # the comparison at the level of kappa itself (referee point 3)


def test_extra_turn_per_year():
    f = load("sun_distance")["facts"]
    assert abs(f["extra_turn"] - 1) < 1e-4


# --- README 4.4: the identity and the bound on simulated closed orbits (no results needed) ---

def _orbit(lam_of_t, r_of_lam, n=200000):
    """Earth relative to the Sun at -r shat(lam); returns lam, r, the velocity and the time step."""
    t = np.linspace(0.0, 1.0, n, endpoint=False)
    dt = 1.0 / n
    lam = lam_of_t(t)
    r = r_of_lam(lam)
    pos = -r[:, None] * np.stack([np.cos(lam), np.sin(lam)], 1)
    vel = (np.roll(pos, -1, 0) - np.roll(pos, 1, 0)) / (2 * dt)
    return lam, r, vel, dt


def _check(lam_of_t, r_of_lam):
    lam, r, vel, dt = _orbit(lam_of_t, r_of_lam)
    that = np.stack([np.sin(lam), -np.cos(lam)], 1)       # 90 degrees west of the Sun direction -shat (direction of motion)
    tmean = that.mean(0)
    basis = that - tmean
    K = float((vel * basis).sum() / (basis * basis).sum())  # least-squares template amplitude
    # the template bounds the whole velocity residual, not only its component along t_hat (gate 2)
    w = float(np.linalg.norm(vel - K * basis, axis=1).max())
    lam_u = np.unwrap(lam)
    dlam = np.gradient(lam_u, dt)
    r_bar = float((r * dlam).sum() * dt / (2 * np.pi))
    s = float(np.linalg.norm(tmean))
    rho = float(dlam.max() / dlam.min())
    base = K * (1 - s * s) / (2 * np.pi)
    assert base - w / (2 * np.pi) - 1e-6 <= r_bar <= base + w / (2 * np.pi) + 1e-6
    assert s <= (rho - 1) / np.pi + 1e-9
    return w, K


def test_identity_kepler_orbit():
    e = 0.0167

    def lam_of_t(t):
        M = 2 * np.pi * t
        E = M.copy()
        for _ in range(40):
            E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))

    w, K = _check(lam_of_t, lambda lam: (1 - e * e) / (1 + e * np.cos(lam)))
    assert w < 1e-6 * K  # Kepler: the template holds exactly


@pytest.mark.parametrize("amp", [0.03, 0.12])
def test_identity_non_kepler_orbits(amp):
    w, K = _check(lambda t: 2 * np.pi * t + amp * np.sin(2 * np.pi * t) + 0.02 * np.sin(6 * np.pi * t + 1),
                  lambda lam: 1 + 0.02 * np.cos(2 * lam) + 0.01 * np.sin(lam))
    assert w > 1e-4 * K  # a non-Kepler orbit departs from the template, and the bound still holds


# ---- amendment 3 (framework v2): exploration and dialogue (README 2.4-2.5, 4.5-4.6) ----
PINNED_V2 = {"shape_eps": 1e-3, "sdo_offset_km": 42200.0, "sdo_min_sun_km": 1.0e8, "shape_k": 5,
             "shape_year": 2020, "min_valid_days": 300}


def test_v2_preregistered_values():
    mod = run_module()
    r = load("exploration")
    for key, val in PINNED_V2.items():
        assert mod.PARAMS[key] == val, key
        assert r["params"][key] == val, key


def test_orbit_shape_recomputed_from_daily_values():
    """README 4.6 step 4, independently of run.shape_interval."""
    r = load("exploration")
    s = r["shape"]
    days = sorted(r["daily"], key=lambda x: x["t_rec"])
    R = [x["R_px"] for x in days]
    assert len(R) == s["n_valid_days"] >= PINNED_V2["min_valid_days"]
    rmax, rmin = max(R), min(R)
    assert math.isclose(rmax / rmin, s["ratio_measured"], rel_tol=1e-6)  # daily values saved rounded to 1e-5 px
    eps, dsdo = PINNED_V2["shape_eps"], PINNED_V2["sdo_offset_km"] / PINNED_V2["sdo_min_sun_km"]
    import datetime
    doy = [(datetime.date(int(x["t_rec"][0:4]), int(x["t_rec"][5:7]), int(x["t_rec"][8:10]))
            - datetime.date(2020, 1, 1)).days for x in days]
    # sigma: rms second difference over consecutive days / sqrt(6), recomputed here
    sd = [R[i + 1] - 2 * R[i] + R[i - 1] for i in range(1, len(R) - 1)
          if doy[i + 1] - doy[i] == 1 and doy[i] - doy[i - 1] == 1]
    sigma = math.sqrt(sum(v * v for v in sd) / len(sd) / 6)
    assert math.isclose(sigma, s["sigma_px"], rel_tol=1e-2)  # daily values rounded to 1e-5 px

    def samp(i):
        return max(abs(R[j] - R[i]) / R[i] for j in (i - 1, i + 1) if 0 <= j < len(R) and abs(doy[j] - doy[i]) == 1)
    imax, imin = R.index(rmax), R.index(rmin)
    assert math.isclose(samp(imax), s["samp_max"], rel_tol=1e-3) and math.isclose(samp(imin), s["samp_min"], rel_tol=1e-3)
    have = set(doy)
    missing = sum(1 for i in (imax, imin) for j in range(-5, 6) if 0 <= doy[i] + j < 366 and doy[i] + j not in have)
    assert missing == s["cover_missing"] == 0
    a = 5 * sigma + samp(imax) * rmax
    b = 5 * sigma + samp(imin) * rmin
    fl = 1e-5 + 1.1e-5  # numeric floor + aberration of the apparent size by SDO's motion (amendment 4)
    lo = (rmax - a) / (rmin + b) * (1 - eps) / (1 + eps) * (1 - dsdo) / (1 + dsdo) * (1 - fl)
    hi = (rmax + a) / (rmin - b) * (1 + eps) / (1 - eps) * (1 + dsdo) / (1 - dsdo) * (1 + fl)
    assert math.isclose(lo, s["q_lo"], rel_tol=2e-6) and math.isclose(hi, s["q_hi"], rel_tol=2e-6)
    assert s["statement_q_lo"] <= s["q_lo"] and s["q_hi"] <= s["statement_q_hi"]  # rounded outward
    assert s["extremes_covered"] and s["q_lo"] > 1
    # the extremes fall near the start of January and of July, as a sanity check (not an input)
    assert s["day_of_R_max"].startswith("2020.01") and s["day_of_R_min"].startswith("2020.07")


def test_orbit_shape_geometry_on_simulated_orbit():
    """README 4.6 step 6: an orbit of known distance ratio, seen from a point offset by up to 42 200 km
    that circles daily, sampled once a day with limb-fit noise; the interval contains the true ratio, also with
    eps = 0, so that the scatter, sampling and SDO floors are tested without the eps cushion."""
    mod = run_module()
    rng = np.random.default_rng(1)
    a_sun, scale = 696000.0, 0.504 / 206264.806  # km; rad per pixel
    for e in (0.0, 0.0167, 0.05):
        t = np.arange(366.0)
        M = 2 * np.pi * (t - 3) / 365.25
        E = M.copy()
        for _ in range(30):
            E = M + e * np.sin(E)
        r = 1.496e8 * (1 - e * np.cos(E))
        sat = 42200.0 * np.cos(2 * np.pi * t * 1.0027 + 0.3)  # projection of SDO's offset on the Sun line
        d = r + sat
        R = np.arcsin(a_sun / d) / scale + rng.normal(0, 0.004, t.size)
        days = [{"day": int(i), "t_rec": f"day{i:03d}", "R_px": float(x), "dsun_m": float(y * 1000)}
                for i, (x, y) in enumerate(zip(R, d))]
        true_q = r.max() / r.min()
        for eps in (1e-3, 0.0):
            s = mod.shape_interval(days, eps, 42200.0, 1.0e8, 5)
            assert s["q_lo"] <= true_q <= s["q_hi"], (e, eps, s["q_lo"], true_q, s["q_hi"])
        # without the SDO floor and eps the interval must miss for an eccentric orbit: the floor is doing work
        if e > 0:
            bare = mod.shape_interval(days, 0.0, 0.0, 1.0e8, 5)
            assert not (bare["q_lo"] <= true_q <= bare["q_hi"]) or bare["q_hi"] - bare["q_lo"] < 2e-4


def test_orbit_shape_entry_and_comparison():
    s = load("exploration")["shape"]
    led = {e["id"]: e for e in load("ledger")["entries"]}
    assert s["comparison_inside"] and s["certain"]
    assert led["z11.orbit_shape"]["kind"] == "certain"
    assert str(s["statement_q_lo"]) in led["z11.orbit_shape"]["statement"]
    assert led["z11.orbit_shape"]["lean"] == "ledger/OrbitShape.lean"
    assert all(i["class"] in ("M", "O") for i in led["z11.orbit_shape"]["inputs"])


def test_dialogue_verdicts_follow_the_rules():
    d = load("dialogue")
    led = {e["id"]: e for e in load("ledger")["entries"]}
    # D1: extended iff both DE441 values inside our intervals (README 2.4)
    r = load("distance_s6")  # D1 compares DE441 with the rebuilt z11.sun_distance (S6)
    assert d["d1_rbar_inside"] == (r["statement_lo_mkm"] <= d["d1_rbar_1900_mkm"] <= r["statement_hi_mkm"])
    assert led["z11.dlg_de440"]["verdict"] == ("extended" if d["d1_rbar_inside"] and d["d1_q_inside"] else "refuted")
    # D2: the computed checks against their pre-registered thresholds
    k = load("sun_distance")["kappa"]
    assert math.isclose(d["d2_dkappa_mas"], 5.05 * 22 / 1000)
    assert math.isclose(d["d2_dkappa_threshold_mas"], 0.1 * k["floor_arcsec"] * 1000)
    assert math.isclose(d["d2_dv_ms"], 2.32e-10 * 120 * 365.25 * 86400)
    assert d["d2_negligible"] == (d["d2_dkappa_mas"] < d["d2_dkappa_threshold_mas"] and d["d2_dv_ms"] < 10.0)
    assert math.isclose(d["d3_margin"], 1e6 / 80)
    for eid in ("z11.dlg_gaia_acceleration", "z11.dlg_gaia_crf3"):
        assert led[eid]["verdict"] == "beyond_frontier"
    # one-way rule: no non-dialogue entry cites a dialogue entry
    dialogue_ids = {i for i, e in led.items() if e["kind"] == "dialogue_verdict"}
    for e in led.values():
        if e["kind"] != "dialogue_verdict":
            assert not any(i.get("ref") in dialogue_ids for i in e["inputs"])


def test_product_stability_reported():
    st = load("dialogue")["d1_product_stability"]
    assert st["below_eps"] == (st["peak_to_peak"] < PINNED_V2["shape_eps"])
    assert 0 <= st["annual_amplitude"] <= st["peak_to_peak"]


# ---------------------------------------------------------------- amendment 5 S1 (README 2.6, 4.7, amendment 5a)

S1_PINNED = {"NIGHT1_DAY": "2024-01-11", "NIGHT1_HOURS": [1, 3, 5, 7, 9], "MIN_MATCHED": 30,
             "CLOCK_SEED_S": 86400.0, "CLOCK_DISJUNCT_S": 2.0, "EXTRA_MIN_GAP_S": 30.0,
             "EXTRA_MONTHS": ["2024-03", "2024-05", "2024-06", "2024-08", "2024-09", "2024-11"]}


def s1_module():
    spec = importlib.util.spec_from_file_location("z11_s1", HERE / "s1_sky.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_s1_preregistered_values():
    mod = s1_module()
    for key, val in S1_PINNED.items():
        assert getattr(mod, key) == val, key
    assert [s for s, _ in mod.LATER_SLOTS] == ["2024-01-12", "2024-01-14", "2024-02-10", "2024-04-10",
                                               "2024-07-10", "2024-10-10", "2025-01-10"]
    assert all(len(c) <= 3 for _, c in mod.LATER_SLOTS)          # up to 3 tries (where the 20-frame cap allows)


def test_s1_frame_budget_and_selection():
    r = load("sky_rotation")
    assert r["n_frames_fetched"] <= 20                           # the user's cap
    used = {u["day"] for u in r["frames_used"]}
    for t in r["frames_tried"]:
        if t["outcome"] == "used":
            assert t["day"] in used
    assert all(u["n"] >= S1_PINNED["MIN_MATCHED"] for u in r["frames_used"])


def _s1_rows(r):
    rej = set(r["horizon"]["rejected"])
    rows = [dict(x, night1=x["label"].startswith("night1")) for x in r["fit"]["rows"]]
    return [x for x in rows if x["label"] not in rej], rows


def test_s1_fit_recomputed_from_rows():
    """T, alpha and chi2 from the saved per-frame angles, independently of the saved fit."""
    mod, r = s1_module(), load("sky_rotation")
    keep, _ = _s1_rows(r)
    sm = math.radians(r["horizon"]["sigma_m_used_deg"])
    # started away from the saved value (a direct start from 86 400 s needs the bootstrap of run_s1)
    sol = mod._solve_T(keep, keep[0]["exptime"], sm, r["fit"]["T_s"] + 0.5)
    assert math.isclose(sol["T"], r["fit"]["T_s"], abs_tol=1e-6)
    assert math.isclose(sol["alpha"], r["fit"]["alpha"], abs_tol=1e-6)
    # sigma_m from chi2: at the chi2 value chi2/dof = 1 (when it is the larger estimate)
    if r["horizon"]["sigma_m_chi2_deg"] >= r["horizon"]["sigma_m_perp_deg"]:
        assert math.isclose(sol["chi2"] / sol["dof"], 1.0, abs_tol=1e-6)


def test_s1_camera_turn_sign_fits_the_data():
    """The horizon correction m enters with the sign that makes the frames agree: flipping or dropping it
    must make the fit worse (the referee found chi2 8 / 10.6 / 48 for m, 0, -m)."""
    mod, r = s1_module(), load("sky_rotation")
    keep, _ = _s1_rows(r)
    sm = math.radians(r["horizon"]["sigma_m_perp_deg"])
    E1 = keep[0]["exptime"]
    chi = {}
    for k, fac in (("m", 1.0), ("none", 0.0), ("flip", -1.0)):
        rr = [dict(x, m=fac * x["m"]) for x in keep]
        chi[k] = mod._solve_T(rr, E1, sm, r["fit"]["T_s"])["chi2"]
    assert chi["m"] < chi["none"] < chi["flip"]


def test_s1_interval_recomputed():
    r = load("sky_rotation")
    f, iv = r["fit"], r["interval"]
    keep, _ = _s1_rows(r)
    g = iv["dT_dphi_s_per_rad"]
    assert len(g) == len(keep) == len(iv["dT_dt"])
    sm = math.radians(r["horizon"]["sigma_m_used_deg"])
    later = [abs(x) for x, row in zip(g, keep) if not row["night1"]]
    assert math.isclose(iv["floor_horizon_s"], 5 * sm * sum(later), rel_tol=1e-9)
    assert math.isclose(iv["floor_aberration_s"], math.radians(40 / 3600) * sum(later), rel_tol=1e-9)
    assert math.isclose(iv["floor_clock_s"], 2.0 * sum(abs(x) for x in iv["dT_dt"]), rel_tol=1e-9)
    stat = math.sqrt(sum((x * row["sigma"]) ** 2 for x, row in zip(g, keep)))
    assert math.isclose(iv["sigma_stat_s"], stat, rel_tol=1e-9)
    half = 5 * stat + iv["floor_horizon_s"] + iv["floor_aberration_s"] + iv["floor_clock_s"]
    assert math.isclose(iv["T_lo_s"], f["T_s"] - half, abs_tol=1e-9)
    assert math.isclose(iv["T_hi_s"], f["T_s"] + half, abs_tol=1e-9)
    assert r["statement_lo_s"] <= iv["T_lo_s"] and r["statement_hi_s"] >= iv["T_hi_s"]
    # the worst case must cover moving any one later frame by 5 sigma_m (first-order check, recomputed)
    mod = s1_module()
    for j, row in enumerate(keep):
        if row["night1"]:
            continue
        for sgn in (1, -1):
            rr = [dict(x) for x in keep]; rr[j]["m"] += sgn * 5 * sm
            T = mod._solve_T(rr, keep[0]["exptime"], sm, f["T_s"])["T"]
            assert iv["T_lo_s"] <= T <= iv["T_hi_s"]
    # leaving out any one frame stays inside
    for x in f["leave_one_out"]:
        assert iv["T_lo_s"] <= x["T"] <= iv["T_hi_s"], x


def test_s1_rough_start_from_the_clock_day():
    mod, r = s1_module(), load("sky_rotation")
    rs = r["rough_start"]
    assert rs["pair"] == list(mod.ROUGH_PAIR) and rs["matches"] >= 30
    assert 10 <= rs["pole_tilt_azimuth_deg"][0] < 80                 # searched over the whole grid
    assert not hasattr(mod, "ROUGH_CAM") and not hasattr(mod, "ROUGH_AXIS_DEG")


def test_s1_error_rule_followed():
    r = load("sky_rotation")
    h = r["horizon"]
    perps = [u["horizon_perp_deg"] for u in r["frames_used"]]
    lim = 5 * float(np.median(perps))
    assert math.isclose(h["reject_above_deg"], lim, rel_tol=1e-9)
    assert sorted(h["rejected"]) == sorted(u["day"] for u in r["frames_used"] if u["horizon_perp_deg"] > lim)
    kept = [p for p in perps if p <= lim]
    assert math.isclose(h["sigma_m_perp_deg"], math.sqrt(np.mean(np.square(kept))) / math.sqrt(2), rel_tol=1e-9)
    assert math.isclose(h["sigma_m_used_deg"], max(h["sigma_m_perp_deg"], h["sigma_m_chi2_deg"]), rel_tol=1e-12)
    assert r["fit"]["chi2"] / r["fit"]["dof"] <= 1.0 + 1e-6      # the larger of the two estimates was used


def test_s1_rigidity_reported_both_ways():
    rig = load("sky_rotation")["night1"]["rigidity"]
    assert rig["amendment_5a_pass"] == (rig["max_star_mean_residual_deg"] < 0.1)
    # the pre-registered test is reported, not hidden
    assert rig["preregistered_pass"] == (rig["clipped_fraction"] <= 0.02 and rig["max_kept_residual_deg"] < 0.1)


def test_s1_turn_counting_unambiguous():
    mod = s1_module()
    assert mod.TURN_ACCEPT == 0.2                                 # README 4.7 S1 step 4, enforced in run_s1
    for u in load("sky_rotation")["frames_used"]:
        assert u["pred_5sigma_turns"] < 0.2


def test_s1_bootstrap_recovers_a_simulated_period():
    """The period fit with turn counting from the clock's day, on simulated angles with known T and alpha."""
    mod = s1_module()
    rng = np.random.default_rng(3)
    T, alpha = 86170.0, -0.5
    days = [0, 0.0833, 0.1667, 0.25, 0.3333, 1.0, 3.0, 60.0, 120.0, 270.0, 300.0]
    rows = []
    for i, d in enumerate(days):
        E = 20.0 if i == 0 else float(rng.uniform(10, 80))
        dts = 0.0 if i == 0 else d * 86400.0 + rng.uniform(-60, 60)
        phi = -2 * math.pi * (dts + alpha * (E - 20.0)) / T
        phi = (phi + math.pi) % (2 * math.pi) - math.pi + (rng.normal(0, 2e-4) if i else 0.0)
        rows.append({"label": str(i), "night1": i < 5, "dt": dts, "exptime": E, "phi": phi,
                     "sigma": 2e-4 if i else 1e-9, "m": 0.0})
    sol = mod._solve_T(rows[:5], 20.0, 0.0, mod.CLOCK_SEED_S)
    for k in range(5, len(rows)):
        sol = mod._solve_T(rows[:k + 1], 20.0, 0.0, sol["T"])
    assert abs(sol["T"] - T) < 5 * sol["sT"] + 1e-3
    assert abs(sol["alpha"] - alpha) < 5 * sol["salpha"] + 1e-3


def test_s1_entry_and_comparison():
    r = load("sky_rotation")
    led = load("ledger")
    e = next(x for x in led["entries"] if x["id"] == "z11.sky_rotation")
    assert e["kind"] == ("certain" if r["certain"] else "frontier")
    assert f"{r['statement_lo_s']}" in e["statement"] and f"{r['statement_hi_s']}" in e["statement"]
    assert r["comparison"]["inside"] == (r["statement_lo_s"] <= 86164.09053083288 <= r["statement_hi_s"])


# ---------------------------------------------------------------- S2 (README 2.6, 4.7 S2; amendment 5c)

S2_PINNED = {"STEP_DAYS": 4, "N_DATES": 100, "TARGET_UTC_H": 12, "B_MAX_PASS_DEG": 0.1, "DELTA_P_FLOOR_D": 0.02,
             "RHO_FLOOR": 0.03, "GEOM_LIMIT": 1e-3}


def s2_module():
    spec = importlib.util.spec_from_file_location("z11_s2", HERE / "s2_sun.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_s2_preregistered_values():
    mod = s2_module()
    for key, val in S2_PINNED.items():
        assert getattr(mod, key) == val, key
    assert str(mod.FIRST_DATE) == "2020-01-01"
    import inspect
    assert inspect.signature(mod.lambda_fit).parameters["psa_lo"].default == 150.0
    assert inspect.signature(mod.lambda_fit).parameters["psa_hi"].default == 200.0


def test_s2_header_wcs_not_used():
    """README 3.1: CRPIX, CROTA and CDELT are read only for the audit, never in the analysis."""
    import inspect
    mod = s2_module()
    src = inspect.getsource(mod.run_s2)
    assert '"CDELT' not in src and '"CRPIX' not in src
    # CROTA is only stored in hdr and copied to the frames as crota_audit
    assert all("hdr" in line for line in src.splitlines() if "CROTA" in line)
    for fn in (mod.occulter, mod.find_stars, mod.match_pair, mod.bundle, mod.closure, mod.roll_state):
        f = inspect.getsource(fn)
        assert all(f'"{k}"' not in f for k in ("CROTA", "CDELT", "CRPIX1", "CRPIX2"))   # never read as keys


def test_s2_frames_and_roll_states():
    r = load("sun_motion")
    fr = r["frames"]
    assert len(fr) == 100
    assert all(f["filter"].lower().startswith("clear") for f in fr)
    # the roll state is measured from the pylon; it agrees with the header's roll (audit only) wherever
    # the header is not near a turn
    agree = [f["flipped"] == (abs(f["crota_audit"]) > 90) for f in fr]
    assert sum(agree) >= 97


def test_s2_closure_recomputed():
    r = load("sun_motion")
    c = r["closure"]
    P = [x["P_d"] for x in c["pairings"]]
    nE = len({x["E"] for x in c["pairings"]})
    assert nE == c["n_first_frames"] >= 5
    assert math.isclose(c["P_d"], float(np.mean(P)), rel_tol=1e-12)
    assert math.isclose(c["sigma_d"], float(np.std(P, ddof=1)) / math.sqrt(nE), rel_tol=1e-9)
    flipped = {i: f["flipped"] for i, f in enumerate(r["frames"])}
    assert all(not flipped[x["E"]] and not flipped[x["L"]] for x in c["pairings"])   # same roll state


def test_s2_rho_and_intervals_recomputed():
    r = load("sun_motion")
    mod = s2_module()
    lf, rh, iv, st = r["lambda_fit"], r["rho"], r["interval"], r["statement"]
    q = math.hypot(lf["p"][2], lf["p"][3])
    assert math.isclose(rh["q"], q, rel_tol=1e-12)
    assert math.isclose(rh["rho1"], (1 + q) / (1 - q), rel_tol=1e-12)
    A_hi = lf["A_sa_rad"] + 5 * lf["sA_sa_rad"]
    wP = 2 * math.pi / iv["P_d"]
    d_sa = 2 * (2 * math.pi / 150.0) * A_hi / wP
    assert math.isclose(rh["delta_sa"], d_sa, rel_tol=1e-12)
    assert math.isclose(rh["rho_hi"], rh["rho1"] + 5 * rh["srho"] + mod.RHO_FLOOR + d_sa, rel_tol=1e-12)
    dP = mod.DELTA_P_FLOOR_D + 2 * A_hi / wP
    assert math.isclose(iv["delta_P_d"], dP, rel_tol=1e-12)
    assert math.isclose(iv["P_lo_d"], iv["P_d"] - (5 * iv["sigma_d"] + dP), rel_tol=1e-12)
    assert math.isclose(iv["P_hi_d"], iv["P_d"] + (5 * iv["sigma_d"] + dP), rel_tol=1e-12)
    assert st["P_lo_d"] <= iv["P_lo_d"] and st["P_hi_d"] >= iv["P_hi_d"] and st["rho_hi"] >= rh["rho_hi"]
    # the fit's own period agrees with the closure within the interval
    assert iv["P_lo_d"] <= lf["P_fit_d"] <= iv["P_hi_d"]


def test_s2_lambda_fit_recomputed_from_frames():
    r = load("sun_motion")
    mod = s2_module()
    t = np.array([f["t_d"] for f in r["frames"]])
    lam = np.radians([f["lambda_deg"] for f in r["frames"]])
    lf = mod.lambda_fit(t, lam, r["closure"]["P_d"])
    assert math.isclose(lf["q"], r["rho"]["q"], rel_tol=1e-6)
    assert math.isclose(lf["P_fit_d"], r["lambda_fit"]["P_fit_d"], abs_tol=1e-5)
    assert 150.0 <= lf["P_sa_d"] <= 200.0


def test_s2_great_circle_reported_both_ways():
    r = load("sun_motion")
    mod = s2_module()
    gc = r["great_circle"]
    beta = np.array([f["beta_arcsec"] for f in r["frames"]])
    idx = np.arange(mod.GC_LAST + 1)
    assert math.isclose(gc["b_max_literal_deg"], float(np.abs(beta[idx]).max()) / 3600, rel_tol=1e-9)
    assert gc["pass_literal"] == (gc["b_max_literal_deg"] < 0.1)     # the pre-registered test, reported
    t = np.array([f["t_d"] for f in r["frames"]])
    hy = mod.half_year_fit(t[idx], beta[idx])
    assert math.isclose(hy["A_arcsec"], gc["half_year"]["A_arcsec"], rel_tol=1e-4)
    assert math.isclose(float(np.abs(hy["resid"]).max()) / 3600, gc["b_max_after_half_year_deg"], rel_tol=1e-4)
    assert r["statement"]["b_max_deg"] >= gc["b_max_after_half_year_deg"]


def test_s2_geometry_and_clipping():
    """Image geometry (amendment 5c after review): per-quarter scale and distortion changes from the bundle;
    the largest change of the mapping over the field, plus 5 sigma, must stay below 1e-3."""
    r = load("sun_motion")
    g = r["geometry"]
    worst = []
    for q in g["quarters"]:
        w = max(abs(q["ds"]), abs(q["ds"] + q["dk"]))
        assert math.isclose(q["max_change"], w, rel_tol=1e-12)
        worst.append(w + 5 * math.hypot(q["s_ds"], q["s_dk"]))
    assert len(g["quarters"]) == 4
    assert math.isclose(g["max_change_5sigma"], max(worst), rel_tol=1e-12)
    assert g["pass"] == (g["max_change_5sigma"] < 1e-3)
    assert r["bundle"]["frac_clipped"] <= 0.02                     # README 4.7 common rules
    n = sum(p["n"] for p in r["pairs"]); c = sum(p["n_clipped"] for p in r["pairs"])
    assert c <= 0.02 * (n + c)                                   # the matching step as a whole


def test_s2_closure_from_its_parts():
    """P = t_L - u / v - t_E recomputed from the saved offsets and steps (not only re-averaged)."""
    r = load("sun_motion")
    t = [f["t_d"] for f in r["frames"]]
    steps = {p["a"]: (p["step_px"], p["dt_d"]) for p in r["pairs"] if p["b"] == p["a"] + 1}
    for x in r["closure"]["pairings"]:
        s, dt_ = steps[x["E"]]
        v = math.hypot(*s) / dt_
        assert math.isclose(x["P_d"], t[x["L"]] - x["u_px"] / v - t[x["E"]], abs_tol=1e-9)


def test_s2_bundle_recovers_a_simulated_loop():
    """bundle(): simulated frames going once round a great circle, known scale, distortion and attitudes."""
    from scipy.spatial.transform import Rotation
    mod = s2_module()
    rng = np.random.default_rng(11)
    N, sig, k1, c = 24, math.radians(60 / 3600) * 30, -0.02, np.array([515.0, 492.0])
    stars = rng.normal(size=(6000, 3)); stars /= np.linalg.norm(stars, axis=1)[:, None]
    R = []
    for k in range(N):
        a = 2 * math.pi * k / N
        n = np.array([math.cos(a), math.sin(a), 0.0]); e1 = np.array([-math.sin(a), math.cos(a), 0.0]); e2 = np.array([0, 0, 1.0])
        tw = Rotation.from_rotvec(n * rng.normal(0, 0.02)).as_matrix()
        R.append(tw @ np.c_[e1, e2, n])
    R = np.array(R)

    def project(k):
        w = stars @ R[k]                            # camera coordinates
        ok = w[:, 2] > 0.5
        q = w[ok, :2] / w[ok, 2:3] / sig
        ok2 = (np.abs(q) < 480).all(axis=1)
        q = q[ok2]
        # invert q_u = q_d (1 + k1 |q_d|^2 / 512^2) by iteration
        qd = q.copy()
        for _ in range(20):
            qd = q / (1 + k1 * (qd ** 2).sum(axis=1) / 512.0 ** 2)[:, None]
        return np.nonzero(ok)[0][ok2], c + qd + rng.normal(0, 0.1, qd.shape)
    proj = [project(k) for k in range(N)]
    pairs = []
    for a in range(N):
        for b in (a + 1, a + 2):
            b %= N
            ia, xa = proj[a]; ib, xb = proj[b]
            common, ja, jb = np.intersect1d(ia, ib, return_indices=True)
            pairs.append((a, b, xa[ja], xb[jb]))
    R0 = np.array([Rotation.from_rotvec(rng.normal(0, 0.003, 3)).as_matrix() @ Rk for Rk in R])
    R0[0] = R[0]
    bd = mod.bundle(R0, pairs, c + 2.0, 0.0, sig * 1.01)
    assert abs(bd["sig"] / sig - 1) < 1e-3
    assert abs(bd["k1"] - k1) < 2e-3
    assert np.allclose(bd["c"], c, atol=0.5)
    assert bd["rms_px"] < 0.25                           # 0.1 px noise per axis in each frame: 0.2 px expected


def test_s2_certain_is_the_conjunction():
    r = load("sun_motion")
    want = (r["great_circle"]["pass_after_half_year"] and r["geometry"]["pass"] and r["bundle"]["frac_clipped"] <= 0.02
            and r["comparison"]["inside"])
    assert r["certain"] == want


def test_s2_match_pair_recovers_a_known_similarity():
    mod = s2_module()
    rng = np.random.default_rng(5)
    A = np.c_[rng.uniform(0, 1024, (250, 2)), rng.uniform(20, 200, 250)]
    th, s, t = math.radians(0.4), 1.0003, (253.0, -27.0)
    a = np.array([s * math.cos(th), s * math.sin(th), *t])
    B = mod.sim_apply(A[:, :2], a) + rng.normal(0, 0.3, (250, 2))
    keep = (B[:, 0] > 0) & (B[:, 0] < 1024) & (B[:, 1] > 0) & (B[:, 1] < 1024)
    Bs = np.c_[B[keep], A[keep, 2]]
    Bs = np.r_[Bs, np.c_[rng.uniform(0, 1024, (80, 2)), rng.uniform(20, 200, 80)]]   # unmatched sources
    m = mod.match_pair(A, Bs)
    assert m is not None and m["n"] >= 0.8 * keep.sum()
    assert np.allclose(m["sim"], a, atol=[2e-5, 2e-5, 0.2, 0.2])


def test_s2_lambda_fit_recovers_a_simulated_year():
    mod = s2_module()
    rng = np.random.default_rng(7)
    t = np.arange(100) * 4.0 + rng.uniform(-0.1, 0.1, 100)
    p = [0.0, 365.3, -0.002, 0.033, 0.004, 1.0, 178.0]
    lam = mod.lambda_model(p, t) + rng.normal(0, 50 / 206264.806, 100)
    lf = mod.lambda_fit(t, lam, 365.0)
    q_true = math.hypot(p[2], p[3])
    assert abs(lf["q"] - q_true) < 5 * lf["sq"]
    assert abs(lf["P_fit_d"] - p[1]) < 5 * lf["sP_fit_d"]


def test_s2_entry_comparison_and_one_more_turn():
    r = load("sun_motion")
    led = load("ledger")
    e = next(x for x in led["entries"] if x["id"] == "z11.sun_motion")
    st = r["statement"]
    assert e["kind"] == ("certain" if r["certain"] else "frontier")
    for v in (st["P_lo_d"], st["P_hi_d"], st["rho_hi"]):
        assert f"{v}" in e["statement"]
    assert r["comparison"]["inside"] == (st["P_lo_d"] <= 365.256363004 <= st["P_hi_d"])
    ck = r["check_one_more_turn"]
    T = load("sky_rotation")["fit"]["T_s"]
    assert math.isclose(ck["P_implied_d"], (T / 86400) / (1 - T / 86400), rel_tol=1e-12)
    assert ck["overlaps"]


# ---------------------------------------------------------------- amendment 5, S3 (README 4.7 S3, amendment 5d)

def s3_module():
    spec = importlib.util.spec_from_file_location("z11_s3_bradley", HERE / "s3_bradley.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def s3_rows():
    """The saved transcription as the row dicts the fit uses."""
    mod = s3_module()
    t = load("bradley_table")
    names = {mod.star_name(s): s for s in range(mod.KEW_STAR + 1)}
    rows = []
    for v in t["rows"]:
        d = dict(zip(t["columns"], v))
        rows.append({"star": names[d["star"]], "site": d["site"], "date": d["date"], "y_south": d["y_south_arcsec"],
                     "t_obs": d["t_obs_d_from_1737"], "pair": (d["division"], d["seconds"])})
    return mod, rows


def test_s3_preregistered_values():
    mod = s3_module()
    assert mod.SCALE_W == 0.98886 and mod.SCALE_K == 0.992226
    assert mod.ZENITH_LIMIT_DEG == 3.0 and mod.MIN_OBS == 40
    assert mod.TN_RANGE_D == (10 * 365.25, 30 * 365.25)
    assert mod.NUTATION_FLOOR == 0.06 and mod.RA_SHIFT_DEG == 0.5 and mod.SCALE_EPS == 1e-3
    assert mod.IDENT_SIGMA_LIMIT == 0.2 and mod.IDENT_CORR_LIMIT == 0.9
    assert mod.CLIP_SIGMA == 5.0 and mod.CLIP_MAX_FRAC == 0.02 and mod.MAD_K == 1.4826
    assert mod.PERIOD_YEARS == [(1727, 1731), (1732, 1735), (1736, 1740), (1741, 1747)]


def test_s3_transcription():
    r = load("aberration_loop")
    tr = r["transcription"]
    mod = s3_module()
    assert tr["n_rows"] == 2004 and tr["qa_flags"] == 0
    assert tr["image_checks_used"] == len({(c[0], c[1], c[2]) for c in mod.S3_IMAGE_CHECKS})
    assert len(tr["errata_applied"]) == len(mod.ERRATA) and all(v == 1 for v in tr["errata_applied"].values())
    # every star as many rows as Busch's count m, or one more (an observation Bradley marked doubtful)
    for name, c in r["counts_vs_busch"].items():
        assert c["busch_m"] <= c["ours_incl_left_out"] <= c["busch_m"] + 1, name
    assert sum(c["ours_incl_left_out"] > c["busch_m"] for c in r["counts_vs_busch"].values()) == 4


def test_s3_star_order_is_table_v_order():
    """The heading declinations and Busch's p. 6 declinations agree star by star (alpha Per before gamma Per)."""
    mod = s3_module()
    for s in range(mod.KEW_STAR):
        assert abs(mod.head_dec_deg(s) - mod.dms(*mod.STARS_P6[s][2])) < 0.1, mod.star_name(s)


def test_s3_sides_and_dot_steps():
    mod, rows = s3_rows()
    t = load("bradley_table")
    r = load("aberration_loop")
    cols = t["columns"]
    used = [dict(zip(cols, v)) for v in t["rows"]]
    for d in used:
        if d["y_south_arcsec"] is None:
            continue
        scale = mod.SCALE_W if d["site"] == "W" else mod.SCALE_K
        want = d["s2"] * (d["s1"] * float(d["division"]) * scale + mod.ARC_DOT * d["dot_step"])
        assert abs(want - d["y_south_arcsec"]) < 2e-3
    assert sum(d["side_from"] == "image" for d in used) == len(mod.S3_SIDE_CHECKS)
    steps = {d["star"] for d in used if d["dot_step"]}
    assert steps == {"zeta UMa"}
    assert r["side"]["gamma Dra"]["s2"] == 1           # Busch p. 3: gamma Dra south of its dot by the reading
    for name in r["stars"]:
        assert all(d["y_south_arcsec"] is not None for d in used if d["star"] == name)


def test_s3_selection_and_drops():
    r = load("aberration_loop")
    mod = s3_module()
    assert r["stars"] == ["tau Per", "alpha Per", "gamma Per", "35 Cam", "eta UMa", "beta Dra", "gamma Dra"]
    for s in r["star_ids"]:
        assert abs(mod.head_dec_deg(s) - r["phi_deg"]) <= 3.0
    assert all(v[0] <= 0.02 for v in r["drops"].values()) and r["left_for_drops"] == []
    assert math.isclose(r["phi_deg"], mod.latitude_from_stars(), rel_tol=1e-12)


def test_s3_identifiability_from_dates_only():
    """Step 4 needs only dates, positions and counts: recomputed with the readings replaced by zeros."""
    mod, rows = s3_rows()
    r = load("aberration_loop")
    for x in rows:
        if x["y_south"] is not None:
            x["y_south"] = 0.0
    D = mod.Data(rows, r["star_ids"], phi=r["phi_deg"])
    idn = mod.identifiability(D, load("sun_motion")["interval"]["P_d"])
    assert math.isclose(idn["worst_sigma_kappa"], r["identifiability"]["worst_sigma_kappa"], rel_tol=1e-3)
    assert idn["keep_I"] is False and r["with_I"] is False
    assert idn["worst_sigma_kappa"] > 0.2 and idn["worst_corr_kappa_I"] > 0.9


def test_s3_fit_recomputed_from_table():
    mod, rows = s3_rows()
    r = load("aberration_loop")
    D = mod.Data(rows, r["star_ids"], phi=r["phi_deg"])
    res = mod.fit_procedure(D, load("sun_motion")["interval"]["P_d"], False)
    assert not res["stopped"] and res["clipped"] == r["clipped"]
    assert abs(res["kappa"] - r["kappa"]) < 1e-3 and abs(res["sigma_kappa"] - r["sigma_kappa"]) < 1e-3
    assert abs(res["P_Y"] - r["P_Y"]) < 0.01
    assert r["n"] == len(D.t)


def test_s3_interval_and_common_law_recomputed():
    r = load("aberration_loop")
    f = r["floor"]
    assert math.isclose(f["delta"], f["a_halves"] + f["b_s_ext"] + f["c_ra"] + f["d_nutation"], rel_tol=1e-12)
    h = r["halves"]
    assert math.isclose(f["a_halves"], abs(h["1727-1737"]["kappa"] - h["1738-1747"]["kappa"]), rel_tol=1e-12)
    k, s = r["kappa"], r["sigma_kappa"]
    assert math.isclose(r["kappa_lo"], (k - 5 * s - f["delta"]) * (1 - 1e-3), rel_tol=1e-12)
    assert math.isclose(r["kappa_hi"], (k + 5 * s + f["delta"]) * (1 + 1e-3), rel_tol=1e-12)
    worst = 0.0
    for x in r["per_star"]:
        assert math.isclose(x["limit"], 5 * x["sigma"] + f["delta"], rel_tol=1e-12)
        assert x["pass"] == (abs(x["kappa"] - k) <= x["limit"])
        worst = max(worst, abs(x["kappa"] - k) / x["limit"])
    assert math.isclose(worst, r["common_law_worst_ratio"], rel_tol=1e-12)
    st = r["statement"]
    assert st["kappa_lo"] <= r["kappa_lo"] and st["kappa_hi"] >= r["kappa_hi"]
    assert st["kappa_hi"] - r["kappa_hi"] < 0.01 and r["kappa_lo"] - st["kappa_lo"] < 0.01


def test_s3_checks_reported():
    r = load("aberration_loop")
    s2 = load("sun_motion")
    assert r["P_Y_in_S2_interval"] == (s2["interval"]["P_lo_d"] <= r["P_Y"] <= s2["interval"]["P_hi_d"])
    assert 0 < r["obliquity_deg"] < 90
    assert r["simulation"]["within_5sigma"]
    cal = r["calendar"]
    assert abs(cal["diff"]) < 5 * cal["sigma"]
    assert cal["old_style_chi2"] > 2 * cal["new_style_chi2"]          # the New-Style year count fits; Old Style does not
    assert r["convention"] == min(r["convention_chi2"], key=r["convention_chi2"].get)
    k = r["kew"]
    assert k["first"] == "1726-01-01" and k["n"] + k["clipped"] == 63
    assert r["kew_in_interval"] == (r["kappa_lo"] <= k["kappa"] <= r["kappa_hi"])


def test_s3_certain_and_entry():
    r = load("aberration_loop")
    led = load("ledger")
    e = next(x for x in led["entries"] if x["id"] == "z11.aberration_loop")
    # README 4.7 S3: the common law, at most 2% clipped, and the simulated loop recovered within 5 sigma
    assert r["certain"] == ((not r["stopped"]) and r["common_law_pass"] and r["clipped_fraction"] <= 0.02
                            and r["simulation"]["within_5sigma"])
    assert e["kind"] == ("certain" if r["certain"] else "frontier")
    st = r["statement"]
    assert f"{st['kappa_lo']}" in e["statement"] and f"{st['kappa_hi']}" in e["statement"]
    assert ("larger than 0.2 arcsec" in e["statement"]) == (not r["with_I"])
    assert {i["class"] for i in e["inputs"]} == {"O", "M"}
    # step 4's decision shapes the statement and the Lean module alike (it is not a NUM premise, amendment 5d)
    lean = (HERE / "ledger" / "AberrationLoop.lean").read_text(encoding="utf-8")
    assert ("InstrumentSteady" in lean) == (not r["with_I"])
    ident = r["identifiability"]
    assert r["with_I"] == ident["keep_I"]
    # S2's year only places culminations: the sensitivity the entry quotes is the computed one
    sens = r["s2_year_sensitivity"]
    assert sens["max_abs"] == max(abs(v) for v in sens["dkappa_by_dP"].values()) < 0.05
    assert f"{sens['max_abs']:.3f}" in e["inputs"][-1]["what"]
    c = r["comparison"]
    for key, val in (("busch_kew_inside", c["busch_kew"]), ("busch_combined_inside", c["busch_combined"]),
                     ("iau_inside", c["iau_1976_kappa"])):
        assert c[key] == (st["kappa_lo"] <= val <= st["kappa_hi"])


def test_s3_fit_recovers_a_simulated_loop():
    """The fitting code on synthetic readings at Bradley's dates: known kappa, pole and period."""
    mod, rows = s3_rows()
    r = load("aberration_loop")
    D = mod.Data(rows, r["star_ids"], phi=r["phi_deg"])
    rng = np.random.default_rng(11)
    lon, lat, P, TN = math.radians(270.0), math.radians(66.5), 365.26, 6800.0
    X, nm = mod.design(D, lon, lat, P, TN, False)
    beta = rng.normal(0, 2.0, X.shape[1])
    beta[nm["A"]], beta[nm["B"]] = 15.0, 12.0
    D.y = X @ beta + rng.normal(0, 0.8, len(D.t))
    res = mod.fit_procedure(D, 365.0, False)
    assert abs(res["kappa"] - math.hypot(15.0, 12.0)) < 5 * res["sigma_kappa"]
    assert abs(res["P_Y"] - P) < 5 * res["sigma_P_Y"]


# ---- amendment 5, S6: the distance from our own S2 and S3 (README 2.6, 4.7) ----

PINNED_S6 = {"epoch_dP_d": 0.05, "epoch_drho": 0.1}


def test_s6_preregistered_values():
    mod = run_module()
    for key, val in PINNED_S6.items():
        assert mod.PARAMS[key] == val, key
    r = load("distance_s6")["inputs"]
    assert (r["epoch_dP_d"], r["epoch_drho"]) == (PINNED_S6["epoch_dP_d"], PINNED_S6["epoch_drho"])
    assert (r["w_kms"], r["omega_arcsec_per_yr"]) == (PINNED["w_kms"], PINNED["omega_arcsec_per_yr"])


def test_s6_inputs_are_the_s2_and_s3_statements():
    r = load("distance_s6")["inputs"]
    s2, s3 = load("sun_motion")["statement"], load("aberration_loop")["statement"]
    assert (r["kappa_lo"], r["kappa_hi"]) == (s3["kappa_lo"], s3["kappa_hi"])
    assert (r["P_lo_d"], r["P_hi_d"], r["rho_hi_s2"]) == (s2["P_lo_d"], s2["P_hi_d"], s2["rho_hi"])
    assert math.isclose(r["year_lo_d"], s2["P_lo_d"] - PINNED_S6["epoch_dP_d"], abs_tol=1e-9)
    assert math.isclose(r["year_hi_d"], s2["P_hi_d"] + PINNED_S6["epoch_dP_d"], abs_tol=1e-9)
    assert math.isclose(r["rho_hi"], s2["rho_hi"] + PINNED_S6["epoch_drho"], abs_tol=1e-9)
    assert r["b_max_deg"] < 0.1  # motion in one plane, to second order


def test_s6_distance_recomputed():
    """README 4.2 written out again, independent of run.distance_bounds."""
    r = load("distance_s6")
    x = r["inputs"]
    arcsec, day, c = math.pi / 648000, 86400.0, 299792.458
    w = x["w_kms"]
    ff = x["omega_arcsec_per_yr"] * arcsec / (2 * math.pi)
    s_max = (x["rho_hi"] - 1) / math.pi
    k_lo, k_hi = x["kappa_lo"] * arcsec * c - w, x["kappa_hi"] * arcsec * c + w
    lo = x["year_lo_d"] * day * (1 - ff) / (1 + x["rho_hi"] * ff) / (2 * math.pi) * (k_lo * (1 - s_max ** 2) - w)
    hi = x["year_hi_d"] * day * (1 + ff) / (1 - x["rho_hi"] * ff) / (2 * math.pi) * (k_hi + w)
    d = r["distance"]
    assert math.isclose(lo, d["lo_km"], rel_tol=1e-12) and math.isclose(hi, d["hi_km"], rel_tol=1e-12)
    assert d["monotone"] and r["measured"]
    assert r["statement_lo_mkm"] * 1e6 <= lo and r["statement_hi_mkm"] * 1e6 >= hi
    assert r["statement_lo_mkm"] * 1e6 > lo - 1e5 and r["statement_hi_mkm"] * 1e6 < hi + 1e5   # rounded to 0.1
    assert r["au_statement_hi_mkm"] * 1e6 >= hi / math.sqrt(1 - s_max ** 2)
    # the out-of-plane tilt S2 allows changes the identity at second order only
    assert r["plane_tilt_deg"] < 0.2 and r["plane_tilt_effect"] < 1e-5


def test_s6_width_is_mostly_kappa():
    w = load("distance_s6")["width_contributions"]
    tot_lo = sum(-v["lo_km"] for v in w.values())
    assert -w["kappa"]["lo_km"] > 0.9 * tot_lo


def test_s6_certain_entry_and_comparison():
    r = load("distance_s6")
    s2, s3 = load("sun_motion"), load("aberration_loop")
    c = r["comparison"]
    assert c["semi_minor_inside"] == (r["statement_lo_mkm"] * 1e6 <= c["semi_minor_km"] <= r["statement_hi_mkm"] * 1e6)
    assert r["certain"] == (r["measured"] and s2["certain"] and s3["certain"] and c["semi_minor_inside"])
    led = {e["id"]: e for e in load("ledger")["entries"]}
    e = led["z11.sun_distance"]
    assert e["kind"] == ("certain" if r["certain"] else "frontier")
    assert {(i["class"], i.get("ref")) for i in e["inputs"] if i["class"] == "DER"} == {
        ("DER", "z11.aberration_loop"), ("DER", "z11.sun_motion")}
    assert {i["class"] for i in e["inputs"]} == {"DER", "L", "M"}      # no literature value any more
    lo, hi = r["statement_lo_mkm"], r["statement_hi_mkm"]
    assert f"between {lo} and {hi} million km" in e["statement"]
    assert "1730s" in e["statement"] and "0.05 d" in e["statement"]
    au = led["z11.au"]
    assert f"between {lo} and {r['au_statement_hi_mkm']} million km" in au["statement"]
    assert "z11.sun_motion" in {i.get("ref") for i in au["inputs"]}


def _lean_conclusion(text):
    import re
    m = re.search(r"def Conclusion \(v : Vocab\) : Prop :=\s*(.*?)\n\n", text, flags=re.S)
    return " ".join(m.group(1).split())


def _lean_prem(text, field):
    import re
    m = re.search(r"\| \." + field + r", v => (.*?)\n  \|", text, flags=re.S)
    return " ".join(m.group(1).split())


def test_s6_lean_matches_results_and_cited_conclusions():
    """Text-level checks that also run without lake: numbers in the docs, DER premises equal to the cited
    modules' conclusions (tests/test_lean_ledger.py makes the same check from Lean's own output when lake is present)."""
    r = load("distance_s6")
    led = HERE / "ledger"
    sd, au = (led / "SunDistance.lean").read_text(encoding="utf-8"), (led / "AuSemimajor.lean").read_text(encoding="utf-8")
    loop, motion = (led / "AberrationLoop.lean").read_text(encoding="utf-8"), (led / "SunMotion.lean").read_text(encoding="utf-8")
    lo, hi, auhi = r["statement_lo_mkm"], r["statement_hi_mkm"], r["au_statement_hi_mkm"]
    assert f"between {lo} and {hi} million km" in sd and f"between {lo} and {auhi} million km" in au
    x = r["inputs"]
    assert f"between {x['kappa_lo']} and {x['kappa_hi']} arcsec" in sd
    assert f"between {x['P_lo_d']} and {x['P_hi_d']} days" in sd and f"below {x['rho_hi_s2']}" in sd
    assert _lean_prem(sd, "der_loop") == _lean_conclusion(loop)
    assert _lean_prem(sd, "der_motion") == _lean_conclusion(motion)
    assert _lean_prem(au, "der_distance") == _lean_conclusion(sd)
    assert _lean_prem(au, "der_motion") == _lean_conclusion(motion)
    for name in ("final", "final_nontrivial", "consistent", "alone_insufficient", "certain_sufficient"):
        assert f"theorem {name} " in sd
    assert "theorem certain_insufficient " in au


def test_s6_epoch_partly_tested_by_s3_period():
    """README 2.6 S6: S3's freely fitted period is a partial test of the epoch condition on the year."""
    r = load("distance_s6")
    s3 = load("aberration_loop")
    assert r["P_Y_s3_d"] == s3["P_Y"]
    assert r["P_Y_s3_in_epoch_interval"] == (r["inputs"]["year_lo_d"] <= s3["P_Y"] <= r["inputs"]["year_hi_d"])


# ---- amendment 6, S7: the pulsar route (README 2.7, 3.2, 4.8) ----
PINNED_S7 = {"SUN_GAP_D": 15.0, "N_HARM": 6, "N_HARM_B": 8, "LEG_DEG": 10, "LEG_DEG_B": 14, "N_MONTH": 2,
             "GAP_D": 30.0, "GAP_DCHI2": 100.0, "MAX_RESID_TURN": 0.25, "SEARCH_P_D": (20.0, 4 * 365.25),
             "SEARCH_GUARD": 0.02, "SEARCH_MAX": 20, "SEARCH_NSIG": 5.0, "CLIP_NSIG": 5.0, "CLIP_MAX": 0.02,
             "D_T_KM": 20000.0, "D_S_KM": 2000.0, "CLOCK_PP_S": 0.004, "BETA_MAX_DEG": 2.0, "EPOCH_DRHO": 0.1}


def s7_module():
    spec = importlib.util.spec_from_file_location("z11_s7", HERE / "s7_pulsar.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_s7_preregistered_values():
    mod = s7_module()
    for k, v in PINNED_S7.items():
        assert getattr(mod, k) == v, k
    assert mod.PAR_URL.endswith(".TDB.par")  # the TCB par would misnumber by hundreds of pulses
    assert len(mod.TIM_FILES) == 10


def test_s7_tim_parser_rules():
    mod = s7_module()
    text = ("FORMAT 1\nC skipped 1400.0 55000.1 1.0 g\nCC ?skipped 1400.0 55000.1 1.0 g\n"
            "a 1400.0 55000.5 2.0 g -group X -padd 0.1\nTIME +1\nb 1400.0 55001.5 2.0 g -group X\nTIME -1\n"
            "c 1400.0 55002.5 2.0 g -sys Y\n")
    t = mod.parse_tim(text, "f")
    assert [x["sys"] for x in t] == ["X", "X", "Y"]
    assert abs(t[1]["frac"] - (0.5 + 1 / 86400)) < 1e-12 and abs(t[2]["frac"] - 0.5) < 1e-12
    assert t[0]["padd"] == 0.1


def test_s7_search_start_numbers_cleanly():
    r = load("roemer")
    s = r["search"]
    assert s["n_toas"] == 648 and s["systems"] == 18
    # the published solution and JPL's Earth leave every TOA well within half a pulse
    assert s["wrapped_max_turn"] < 0.25 and s["wrapped_rms_turn"] < 0.02


def test_s7_stops_as_preregistered_and_entries_are_frontiers():
    r = load("roemer")
    led = load("ledger")
    ents = {e["id"]: e for e in led["entries"]}
    chord, dist = ents["z11.roemer_chord"], ents["z11.roemer_distance"]
    assert chord["kind"] == "frontier" and chord["frontier"] == "measurement" and "lean" not in chord
    assert dist["kind"] == "frontier" and dist["frontier"] == "inference" and "lean" not in dist
    assert {"class": "DER", "ref": "z11.roemer_chord"} in dist["inputs"]
    if r["stopped"]:
        assert r["clipped_fraction"] > PINNED_S7["CLIP_MAX"]
        assert "stopped" in chord["needs"]
        bc = r["before_clip"]
        # the reason in words: a gravity-free model does not follow the arrival times to within a pulse
        assert bc["max_abs_turn"] > PINNED_S7["MAX_RESID_TURN"]
        assert f"{bc['rms_ms']:.1f} ms" in chord["needs"]
    summ = load("summary")
    assert summ["roemer"]["certain"] is False


def test_s7_diagnostics_reported_not_used():
    r = load("roemer")
    if not r["stopped"]:
        pytest.skip("the pre-registered run passed")
    d = r["diagnostics"]
    assert len(d["configs"]) == len(s7_module().DIAG_CONFIGS)
    pps = [c["PP_s"] for c in d["configs"]]
    assert d["PP_min_s"] == min(pps) and d["PP_max_s"] == max(pps)
    # no variant brings every residual within a quarter pulse: the stop is not a matter of one setting
    assert all(c["max_abs_turn"] > PINNED_S7["MAX_RESID_TURN"] for c in d["configs"])
    # the swing itself is near 2 x 499 s in every variant (|beta| small): 0.1 s to 25 s spread, reported only
    assert all(950 < p < 1010 for p in pps)
    led = load("ledger")
    text = json.dumps([e for e in led["entries"] if e["id"].startswith("z11.roemer")])
    assert "PP_min" not in text and str(round(d["PP_max_s"], 3)) not in text
