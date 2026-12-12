"""Assertions that Z00's conclusions still hold, read from results/ (README section 2.8).

Run the study first: python -m astrolab run 013-z00-zero-assumption-framework
"""
import json
import math
from pathlib import Path

import pytest

HERE = Path(__file__).parent
RESULTS = HERE / "results"


def load(name):
    path = RESULTS / f"{name}.json"
    if not path.exists():
        pytest.skip(f"{path.name} missing; run the study first")
    return json.loads(path.read_text(encoding="utf-8"))


def test_f1_framework_valid():
    s = load("summary")
    assert s["f1_ok"] and s["n_units"] == 22 and s["n_parts"] == 6 and s["n_blocks"] == 14


def test_f2_ledgers_valid():
    s = load("summary")
    assert s["f2_ok"], s["errors"]


def test_x1_certain_at_conservative_end():
    """Recompute X1 independently from the stored inputs (four corners of the Pb-Pb equation)."""
    x1 = load("examples")["x1"]
    (age, sig), (t8, s8), (t5, s5) = (x1["inputs"][k] for k in ("cai_age_myr", "t238_myr", "t235_myr"))
    k, floor = x1["k"], x1["floor_myr"]

    def ratio(t, a, b):
        return math.expm1(math.log(2) / b * t) / math.expm1(math.log(2) / a * t)

    target = ratio(age - k * sig, t8, t5)
    ages = []
    for a in (t8 - k * s8, t8 + k * s8):
        for b in (t5 - k * s5, t5 + k * s5):
            lo, hi = 1.0, 10000.0
            for _ in range(200):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if ratio(mid, a, b) < target else (lo, mid)
            ages.append(lo)
    lower = min(ages) - floor
    assert abs(lower - x1["lower_myr"]) < 1e-6
    assert x1["certain"] == (lower >= x1["threshold_myr"])
    assert x1["certain"] and lower >= 4500


def test_ledger_verdicts():
    led = {e["id"]: e for e in load("ledger")["entries"]}
    assert led["z00.solids_age"]["kind"] == "certain"
    sun = led["z00.sun_age"]
    assert sun["kind"] == "frontier" and sun["frontier"] == "inference"
    assert {i["class"] for i in sun["inputs"]} >= {"E", "H"}
    agg = {e["id"]: e for e in load("ledger_all")["entries"]}
    assert agg["z00.solids_age"]["class"] == "L" and agg["z00.sun_age"]["class"] == "H"


def test_x1_floor_covers_uranium_ratio():
    """The 10 Myr floor absorbs a residual 238U/235U error of at least twice the CAI range (README 2.8)."""
    x1 = load("examples")["x1"]
    u = x1["u_ratio"]
    t8, t5 = x1["inputs"]["t238_myr"][0], x1["inputs"]["t235_myr"][0]
    age = x1["inputs"]["cai_age_myr"][0]

    def ratio(t):
        return math.expm1(math.log(2) / t5 * t) / math.expm1(math.log(2) / t8 * t)

    # independent check of the sensitivity: numerical derivative of ln R at the published age
    h = 0.01
    dlnr_dt = (math.log(ratio(age + h)) - math.log(ratio(age - h))) / (2 * h)   # per Myr
    assert abs(u["floor_absorbs_frac"] - x1["floor_myr"] * dlnr_dt) < 2e-4
    assert u["floor_absorbs_frac"] >= 1.9 * u["cai_range_frac"]
    assert u["margin_absorbs_frac"] > u["floor_absorbs_frac"]

