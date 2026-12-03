"""Offline tests of R-PFREE (README 4.13, T-074)."""
import math

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import pfree011 as PF  # noqa: E402


def test_location_and_overshoot_labels():
    assert PF.location_label(1000.0, 797.78, 67.28, 62.43) == "above K24"
    assert PF.location_label(600.0, 797.78, 67.28, 62.43) == "below K24"
    assert PF.location_label(850.0, 797.78, 67.28, 62.43) == "near K24"
    assert PF.overshoot_label({"2": {"delta": 800.0}, "4": {"delta": 900.0}}, 797.78, 67.28) == \
        "more weight overshoots K24's delta"
    assert PF.overshoot_label({"2": {"delta": 800.0}, "4": {"delta": 850.0}}, 797.78, 67.28) == \
        "more weight does not overshoot K24's delta"
    assert PF.overshoot_label({"2": {"delta": 800.0}}, 797.78, 67.28) == "not evaluable"


class _Setup:
    free = ["ln_delta", "A"]


class _Model:
    setup = _Setup()

    def logpost(self, th):
        # Gaussian prior on ln_delta (6.5, 0.1) and A (215, 20) plus a flat likelihood
        return -0.5 * ((th[0] - 6.5) / 0.1) ** 2 - 0.5 * ((th[1] - 215.0) / 20.0) ** 2


def test_objective_without_removes_only_the_freed_prior():
    f = PF.objective_without(_Model())
    assert math.isclose(f(np.array([7.5, 215.0])), 0.0, abs_tol=1e-12)          # ln_delta prior removed
    assert math.isclose(f(np.array([6.5, 235.0])), -0.5, abs_tol=1e-12)         # A prior kept
