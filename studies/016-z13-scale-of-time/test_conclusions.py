"""Assertions that this study's conclusions still hold, read from results/.

Run the study first: python -m astrolab run 016-z13-scale-of-time
The clock and regression checks need no results.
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
PINNED = {"k": 5, "floor_rel": 0.0069, "conc_k": 5, "ec002_select": "residues",
          "u_ec002": [137.8288, 0.0027], "u_zircon": [137.818, 0.0225]}
HL = {"t238": 4468.3, "s238": 2.4, "t235": 703.81, "s235": 0.48}


def load(name):
    path = RESULTS / f"{name}.json"
    if not path.exists():
        pytest.skip(f"{path.name} missing; run the study first")
    return json.loads(path.read_text(encoding="utf-8"))


def mod(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


C = mod("z13_clocks_test", "z13_clocks.py")


# ------------------------------------------------------------------------------------------------ clocks
def test_pre_registered_parameters_unchanged():
    R = mod("z13_run_test", "run.py")
    for k, v in PINNED.items():
        assert R.PARAMS[k] == v, k
    assert R.HL == HL


def test_ratio_clock_inverts():
    l5, l8 = C.lam(HL["t235"]), C.lam(HL["t238"])
    for t in (10.0, 1000.0, 4100.0, 4567.0):
        r = C.radiogenic_ratio(t, l5, l8, 137.8288)
        assert abs(C.t_from_ratio(r, l5, l8, 137.8288) - t) < 1e-5


def test_interval_ratio_below_production_ratio():
    """README 4.4: lead grown between s1 and s2 has 207/206 at most p(s2); s* inverts p."""
    l5, l8 = C.lam(HL["t235"]), C.lam(HL["t238"])
    rng = np.random.default_rng(1)
    for _ in range(2000):
        s1, s2 = sorted(rng.uniform(0, 8000, 2))
        if s2 - s1 < 1e-3:
            continue
        assert C.interval_ratio(s1, s2, l5, l8, 137.8) <= C.production_ratio(s2, l5, l8, 137.8) * (1 + 1e-12)
    for s in (100.0, 3000.0, 6000.0):
        assert abs(C.s_star(C.production_ratio(s, l5, l8, 137.8), l5, l8, 137.8) - s) < 1e-6


def test_york_recovers_a_known_line():
    rng = np.random.default_rng(7)
    x = np.linspace(0.001, 0.02, 25)
    sx, sy = np.full(25, 2e-5), np.full(25, 1e-4)
    y = 0.6246 + 4.0 * x
    f = C.york(x + rng.normal(0, sx), sx, y + rng.normal(0, sy), sy, np.zeros(25))
    assert abs(f["a"] - 0.6246) < 5 * f["sa"]
    assert abs(f["b"] - 4.0) < 5 * f["sb"]


def test_mswd_gate_formula():
    assert abs(C.mswd_gate(22) - (1 + 4 * math.sqrt(2 / 20))) < 1e-12


# ------------------------------------------------------------------------------------------------ results
def test_method_checks_passed():
    c = load("checks")
    assert c["york_pass"] and c["sstar_pass"]
    assert c["clock_inversion_max_err_myr"] < 1e-3
    assert c["interval_over_production_max"] <= 1.0


def test_ec002_line_and_bounds():
    e = load("ec002")
    p = e["primary"]
    assert e["u_string_found"]
    assert p["n"] == 22 and p["gate_pass"] and p["mswd"] <= p["gate"]
    assert p["r_lo"] >= 0.624425 and p["r_hi"] <= 0.624797
    assert 4565.0 < p["age_nominal"] < 4566.6
    assert e["variants"]["V1"]["n"] == 41
    assert e["T_solid"] >= 4519.1 and e["T_free"] >= 3104.8
    assert abs(e["T_solid"] - (p["solid_lower"] - e["solid_shift_myr"])) < 1e-6


def test_lean_numbers_are_conservative():
    lean, e = load("lean"), load("ec002")
    for key, full in (("solid", e["T_solid"]), ("free", e["T_free"])):
        b = lean[key]
        assert b["bound_dmyr"] == b["lower_nominal_dmyr"] - b["decay_shift_dmyr"]
        assert b["bound_myr"] <= full + 1e-9
    assert lean["zircon_abs_z_centi"] <= lean["conc_k_centi"]
    assert lean["mswd_centi"] <= lean["gate_centi"]


def test_zircon_bound():
    z = load("zircon")
    best = z["primary"]["best"]
    assert (best["set"], best["label"]) == ("RSES58", "z6.10d")
    assert z["primary"]["n"] == 36 and z["primary"]["n_concordant"] == 12
    assert abs(best["delta"]) <= PINNED["conc_k"] * best["sigma_delta"]
    assert best["t76_lower"] >= 4103.5


def test_summary_and_dialogue():
    s = load("summary")
    assert s["certain"] and s["checks_pass"] and s["ledger_ok"] and not s["errors"]
    assert s["T_solid_myr"] == "4519.1" and s["T_free_myr"] == "3104.8" and s["T_zircon_myr"] == "4103.5"
    assert s["dialogue"] == {"d1": "proved", "d2": "extended", "d3": "beyond_frontier"}
    assert not s["above_connelly"]
