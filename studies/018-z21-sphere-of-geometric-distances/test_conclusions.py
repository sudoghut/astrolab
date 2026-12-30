"""Assertions that this study's conclusions still hold, read from results/.

Run the study first: python -m astrolab run 018-z21-sphere-of-geometric-distances
"""
import json
from pathlib import Path

import pytest

RESULTS = Path(__file__).parent / "results"


def load(name):
    path = RESULTS / f"{name}.json"
    if not path.exists():
        pytest.skip(f"{path.name} missing; run the study first")
    return json.loads(path.read_text(encoding="utf-8"))


def test_summary_exists():
    assert load("summary")


def test_offset_bounds_and_zero_inside():
    s = load("summary")
    lo, hi = s["C_uas"]
    assert lo <= 0 <= hi                       # D1: DR4's calibration level lies inside
    assert hi <= 30.4 + 1e-9 and lo >= -97.9 - 1e-9


def test_geometry_failures_are_rare():
    c = load("summary")["counts"]
    assert c["n_neg"] <= 17 and c["n_pos"] >= 19878
    assert c["n_neg"] / c["n"] < 1e-4


def test_proxima_and_pleiades():
    s = load("summary")
    assert s["proxima_pc"][0] >= 1.3015 and s["proxima_pc"][1] <= 1.3022
    pl = load("pleiades")
    verdicts = {c["who"].split()[0]: c["verdict"] for c in pl["claims"]}
    assert verdicts["van"] == "refuted" and verdicts["Melis"] == "proved"


def test_checks_pass():
    s = load("summary")
    assert s["checks_pass"] and s["ledger_ok"]
