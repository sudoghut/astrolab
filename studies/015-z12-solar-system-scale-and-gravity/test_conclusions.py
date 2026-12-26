"""Assertions that this study's conclusions still hold, read from results/.

Run the study first: python -m astrolab run 015-z12-solar-system-scale-and-gravity
The physics checks (two-body orbit, independent barycentric integration, moon ellipse) need no results.
"""
import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent
RESULTS = HERE / "results"
sys.path.insert(0, str(HERE))

# Pre-registered values (README sections 2-4); a change here is an amendment.
PINNED = {"k": 5, "step_d": 1.0, "clip_k": 5.0, "max_clip": 0.02, "max_clip_set": 0.05, "max_sigma": 1.5,
          "moon_gap": 100.0, "starts": [[1, 2.002], [2, 1.998], [3, 2.002]], "moon_floor": 1e-4}
C_KMS = 299792.458
G_CODATA = (6.67430e-11, 0.00015e-11)


def load(name):
    path = RESULTS / f"{name}.json"
    if not path.exists():
        pytest.skip(f"{path.name} missing; run the study first")
    return json.loads(path.read_text(encoding="utf-8"))


def orbits_module():
    spec = importlib.util.spec_from_file_location("z12_orbits_test", HERE / "s12_orbits.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_module():
    spec = importlib.util.spec_from_file_location("z12_run_test", HERE / "run.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ------------------------------------------------------------------------------------------------ physics
def test_two_body_orbit_matches_kepler():
    """README 4.2: on a two-body orbit of Mercury the integrator reproduces Kepler's solution."""
    O = orbits_module()
    y0 = O.kepler_state(O.START_ELEM["Mercury"], O.MU_SUN, 0.0)[None, None]
    t, pos, _, _ = O.integrate(y0, np.array([O.MU_SUN]), np.zeros((1, 1)), np.array([2.0]), 1, -10, 3400, 1.0)
    for tt in (-10.0, 1000.0, 3400.0):
        k = int(np.argmin(abs(t - tt)))
        exact = O.kepler_state(O.START_ELEM["Mercury"], O.MU_SUN, t[k])[:3]
        assert np.linalg.norm(pos[0, k, 0] - exact) < 1e-9


def test_heliocentric_equations_match_barycentric_integration():
    """log.md 2026-12-25: the heliocentric accelerations against an independent barycentric N-body integration
    (this test would have caught the double-counted indirect term)."""
    from scipy.integrate import solve_ivp
    O = orbits_module()
    bodies = ["Jupiter", "Saturn", "EMB"]
    mu = np.array([9.5e-4, 2.86e-4, 3.0e-6]) * O.MU_SUN
    y0 = np.array([O.kepler_state(O.START_ELEM[b], O.MU_SUN, 0.0) for b in bodies])[None]
    t, pos, _, _ = O.integrate(y0, np.array([O.MU_SUN]), mu[None], np.array([2.0]), 3, -10, 2000, 1.0)
    ms = np.concatenate([[O.MU_SUN], mu])
    R0 = np.vstack([np.zeros(3), y0[0, :, :3]])
    V0 = np.vstack([np.zeros(3), y0[0, :, 3:]])

    def f(_, y):
        r = y[:12].reshape(4, 3)
        a = np.zeros((4, 3))
        for i in range(4):
            for j in range(4):
                if i != j:
                    d = r[j] - r[i]
                    a[i] += ms[j] * d / np.linalg.norm(d) ** 3
        return np.concatenate([y[12:], a.ravel()])
    sol = solve_ivp(f, (0, 2000), np.concatenate([R0.ravel(), V0.ravel()]), method="DOP853", rtol=1e-13, atol=1e-16,
                    t_eval=[2000])
    r = sol.y[:12, -1].reshape(4, 3)
    k = int(np.argmin(abs(t - 2000)))
    assert np.max(np.linalg.norm(pos[0, k] - (r[1:] - r[0]), axis=1)) < 1e-10


def test_power_law_index_changes_the_orbit():
    """q enters the integration: a circular orbit of radius 1.5 U for q = 2 drifts for q = 2 + 1e-6 (at 1 U
    the power law does not depend on q)."""
    O = orbits_module()
    y0 = np.array([1.5, 0, 0, 0, math.sqrt(O.MU_SUN / 1.5), 0])[None, None]
    _, p2, _, _ = O.integrate(y0, np.array([O.MU_SUN]), np.zeros((1, 1)), np.array([2.0]), 1, 0, 1000, 1.0)
    _, p3, _, _ = O.integrate(y0, np.array([O.MU_SUN]), np.zeros((1, 1)), np.array([2.0 + 1e-6]), 1, 0, 1000, 1.0)
    assert np.allclose(np.linalg.norm(p2[0, :, 0], axis=1), 1.5, atol=1e-10)
    assert np.max(np.linalg.norm(p2 - p3, axis=-1)) > 1e-8


def test_ellipse_fit_on_a_kepler_path():
    O = orbits_module()
    el = (1.0000026, 0.0167, 0.0, 100.0, 102.9, 0.0)
    t = np.arange(0, 3 * 365.25)
    r = np.array([O.kepler_state(el, O.MU_SUN, x)[:3] for x in t])
    v = np.array([O.kepler_state(el, O.MU_SUN, x)[3:] for x in t])
    eo = O.earth_orbit(t, r, v)
    assert eo["D_max_U"] < 1e-9
    assert eo["eps_area"] < 1e-9
    assert abs(eo["ell_e"] - 0.0167) < 1e-7
    assert abs(eo["e_E"] - 0.0167) < 2e-4         # yearly extremes sampled daily
    assert abs(eo["a_E"] - 1.0000026) < 2e-5


def test_moon_ellipse_period():
    O = orbits_module()
    q = 2.0
    P = np.array([2 * math.pi / 16.0, 8.0, 0.01, 0.3, 1.0, 0.5, 0.0, 0.0, 0.0, 0, 0])
    el = O.moon_elements(P, q)
    s0 = O.moon_state(el, np.array([0.0]), q)
    s1 = O.moon_state(el, np.array([16.0]), q)
    assert np.linalg.norm(s0 - s1) < 1e-12
    assert math.isclose(el[0], (2 * math.pi / 16) ** 2 * (8e-3) ** 3, rel_tol=1e-12)


# ------------------------------------------------------------------------------------------------ results
def test_preregistered_values():
    r = load("orbits")
    mod = run_module()
    for key, val in PINNED.items():
        assert r["params"][key] == val, key
        assert mod.PARAMS[key] == val, key
    assert list(mod.G_CODATA) == list(G_CODATA)
    assert mod.C_KMS == C_KMS
    import yaml
    fw = yaml.safe_load((HERE.parent / "013-z00-zero-assumption-framework" / "framework.yaml").read_text(encoding="utf-8"))
    assert fw["criterion"]["k"] == PINNED["k"]


def test_intervals_are_value_plus_minus_5sigma_plus_delta():
    r = load("orbits")
    for k, p in r["parameters"].items():
        w = PINNED["k"] * p["sigma"] + p["delta"]
        if math.isfinite(w):
            assert math.isclose(p["lo"], p["value"] - w, rel_tol=1e-12, abs_tol=1e-18), k
            assert math.isclose(p["hi"], p["value"] + w, rel_tol=1e-12, abs_tol=1e-18), k
        if r["all_variants_pass"] and p["delta_variant"] != "a variant failed":
            dv = max(abs(v["shift"][k]) for v in r["variants"].values())
            assert math.isclose(p["delta"], dv, rel_tol=1e-12, abs_tol=1e-18), k


def test_light_time_au_gm_mass_recomputed():
    r = load("orbits")
    tau, aE = r["parameters"]["tau"], r["S3"]["interval"]["a_E"]
    T_lo, T_hi = tau["lo"] * aE["lo"] * 86400, tau["hi"] * aE["hi"] * 86400
    assert math.isclose(r["S4"]["T_lo_s"], T_lo, rel_tol=1e-12)
    assert math.isclose(r["S4"]["T_hi_s"], T_hi, rel_tol=1e-12)
    assert math.isclose(r["S4"]["AU_lo_km"], C_KMS * T_lo, rel_tol=1e-12)
    assert math.isclose(r["S4"]["AU_hi_km"], C_KMS * T_hi, rel_tol=1e-12)
    O = orbits_module()
    q = r["parameters"]["q"]
    gms = [O.MU_SUN * a ** (2 - qq) * (A / a) ** 3 / 86400 ** 2 for A in (r["S4"]["AU_lo_km"], r["S4"]["AU_hi_km"])
           for a in (aE["lo"], aE["hi"]) for qq in (q["lo"], q["hi"])]
    assert math.isclose(r["S5"]["GM_lo"], min(gms), rel_tol=1e-12)
    assert math.isclose(r["S5"]["GM_hi"], max(gms), rel_tol=1e-12)
    G_lo, G_hi = G_CODATA[0] - 5 * G_CODATA[1], G_CODATA[0] + 5 * G_CODATA[1]
    assert math.isclose(r["S5"]["M_lo_kg"], min(gms) * 1e9 / G_hi, rel_tol=1e-12)
    assert math.isclose(r["S5"]["M_hi_kg"], max(gms) * 1e9 / G_lo, rel_tol=1e-12)


def test_statements_contain_the_numbers():
    r = load("orbits")
    led = {e["id"]: e for e in load("ledger")["entries"]}
    s = r["statement"]
    assert s["q_lo"] in led["z12.gravity_index"]["statement"] and s["q_hi"] in led["z12.gravity_index"]["statement"]
    assert s["AU_lo_km"] in led["z12.au_km"]["statement"] and s["AU_hi_km"] in led["z12.au_km"]["statement"]
    assert s["T_lo_s"] in led["z12.light_time"]["statement"]
    # statements are rounded outward: never narrower than the computed interval
    assert float(s["q_lo"]) <= r["parameters"]["q"]["lo"] and float(s["q_hi"]) >= r["parameters"]["q"]["hi"]
    assert float(s["AU_lo_km"]) <= r["S4"]["AU_lo_km"] and float(s["AU_hi_km"]) >= r["S4"]["AU_hi_km"]
    assert float(s["T_lo_s"]) <= r["S4"]["T_lo_s"] and float(s["T_hi_s"]) >= r["S4"]["T_hi_s"]
    assert float(s["GM_lo"]) <= r["S5"]["GM_lo"] and float(s["GM_hi"]) >= r["S5"]["GM_hi"]
    assert float(s["M_lo_kg"]) <= r["S5"]["M_lo_kg"] and float(s["M_hi_kg"]) >= r["S5"]["M_hi_kg"]
    aE, eE = r["S3"]["interval"]["a_E"], r["S3"]["interval"]["e_E"]
    assert float(s["aE_lo"]) <= aE["lo"] and float(s["aE_hi"]) >= aE["hi"]
    assert float(s["eE_lo"]) <= eE["lo"] and float(s["eE_hi"]) >= eE["hi"]
    assert float(s["omega_max_arcsec_yr"]) >= r["S2"]["omega_max_arcsec_yr"]


def test_certainty_follows_the_gates():
    r = load("orbits")
    led = {e["id"]: e for e in load("ledger")["entries"]}
    want = r["gates_pass"] and r["uniqueness"]["passes"] and r["all_variants_pass"]
    assert r["certain"] == want
    for eid in ("z12.gravity_index", "z12.star_frame", "z12.earth_orbit", "z12.light_time"):
        assert (led[eid]["kind"] == "certain") == want, eid
    if not r["z11_comparison"]["inside"]:
        assert led["z12.au_km"]["kind"] == "frontier"
    assert led["z12.law_beyond"]["frontier"] == "inference"
    assert any(i["class"] == "H" for i in led["z12.law_beyond"]["inputs"])
    assert led["z12.index_precision"]["frontier"] == "measurement"


def test_amendment2_masses_in_kg_are_an_inference_frontier():
    """Amendment 2 (README 4.10): the orbits measure only G M, so the laboratory G applied to the Sun is E;
    the Sun's mass is an inference frontier whatever the gates, and the certain mass entry carries ratios only."""
    led = {e["id"]: e for e in load("ledger")["entries"]}
    sm = led["z12.sun_mass"]
    assert sm["kind"] == "frontier" and sm["frontier"] == "inference"
    assert any(i["class"] == "E" for i in sm["inputs"])
    assert any(i["class"] == "L" for i in sm["inputs"])
    pm = led["z12.planet_masses"]
    assert " kg" not in pm["statement"] and "z12.sun_mass" not in str(pm["inputs"])
    assert "kg" in sm["statement"] and "Jupiter" in sm["statement"]
    assert "z12.sun_mass" not in str(led["z12.sun_gm"]["inputs"])


def test_x3_q_split_is_reported_only():
    x = load("exploration")["x3_q_split"]
    assert math.isclose(x["q_outer"], x["q_inner"] + x["dq_out"], rel_tol=1e-15)
    assert x["same_power"] == (abs(x["dq_out"]) <= 5 * x["sigma_dq_out"])
    assert math.isclose(x["dq_over_5sigma"], abs(x["dq_out"]) / (5 * x["sigma_dq_out"]), rel_tol=1e-12)


def test_gates_recomputed_from_sets():
    r = load("orbits")
    g = r["gates"]
    bad = [n for n, s in g["sets"].items() if s["n"] >= 20 and (s["clipped_fraction"] > 0.05 or s["sigma_arcsec"] > 1.5)]
    assert sorted(bad) == sorted(g["failing_sets"])
    assert g["pass_"] == (g["clipped_fraction"] <= 0.02 and not bad and r["converged"])


def test_uniqueness_rule():
    u = load("orbits")["uniqueness"]
    agree = [s for s in u["starts"] if s.get("agrees")]
    lower = [s for s in u["starts"] if s.get("lower")]
    assert u["passes"] == (len(agree) >= 2 and not lower)


def test_moon_intervals_and_routes():
    r = load("orbits")
    for mn, m in r["S6"]["moons"].items():
        if math.isfinite(m["delta"]):
            w = 5 * m["mu_ratio_sd"] + m["delta"] + PINNED["moon_floor"] * abs(m["mu_ratio"])
            assert math.isclose(m["lo"], m["mu_ratio"] - w, rel_tol=1e-12), mn
            assert math.isclose(m["hi"], m["mu_ratio"] + w, rel_tol=1e-12), mn
    for pl, rb in r["S6"]["route_b"].items():
        if "lo" in rb:
            ms = [m for m in r["S6"]["moons"].values() if m["planet"] == pl and not m["stop"]]
            assert math.isclose(rb["lo"], max(m["lo"] for m in ms)) and math.isclose(rb["hi"], min(m["hi"] for m in ms))


def test_z11_comparison():
    r = load("orbits")
    c = r["z11_comparison"]
    eE = r["S3"]["interval"]["e_E"]
    clamp = lambda e: min(max(e, 0.0), 1.0)
    b_lo = r["S4"]["AU_lo_km"] * math.sqrt(1 - clamp(eE["hi"]) ** 2) / 1e6
    b_hi = r["S4"]["AU_hi_km"] * math.sqrt(1 - clamp(eE["lo"]) ** 2) / 1e6
    assert math.isclose(c["semi_minor_mkm"][0], b_lo) and math.isclose(c["semi_minor_mkm"][1], b_hi)
    assert c["inside"] == (107.4 <= b_lo and b_hi <= 185.1)


def test_dialogue_verdicts_follow_the_rules():
    r = load("orbits")
    d = load("dialogue")
    led = {e["id"]: e for e in load("ledger")["entries"]}
    assert d["d1_verdict"] == ("proved" if all(d["d1_inside"].values()) else "refuted")
    w = r["parameters"]["q"]["hi"] - r["parameters"]["q"]["lo"]
    assert d["d3_verdict"] == ("beyond_frontier" if w > 1.6e-7 else "extended")
    assert led["z12.dlg_frame_spin"]["verdict"] == "extended"
    assert led["z12.dlg_de440"]["verdict"] == d["d1_verdict"]


def test_known_answer_reported():
    r = load("orbits")
    ka = r["known_answer"]
    assert "pulls" in ka, ka.get("error")
    assert ka["flag"] == (ka["max_abs_pull"] > 5)
