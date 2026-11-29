"""Offline tests of R1-FLOOR (README 2.10, T-067 step 1): synthetic fits and the committed records only; no
catalogue, no network, no real fit at a raised floor."""
import copy
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))


def _import(name):
    spec = importlib.util.spec_from_file_location(f"study010fl_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


m0 = _import("m0")
selaux = _import("selaux")
run = _import("run")
VARS = selaux.R1_VARIANTS
L_UNCH_REP = selaux.FLOOR_LABELS[("reproduced", "reproduced")]
L_UNCH_NOT = selaux.FLOOR_LABELS[("not reproduced", "not reproduced")]
L_LOST = selaux.FLOOR_LABELS[("reproduced", "not reproduced")]
L_GAIN = selaux.FLOOR_LABELS[("not reproduced", "reproduced")]


def _committed(name):
    return json.loads((HERE / "results" / f"{name}.json").read_text(encoding="utf-8"))


def test_floor_params_and_parts_guard(monkeypatch):
    P = run.PARAMS
    assert P["floor_sigma"] == [0.2, 0.3] and P["floor_bins"] == [0, 1, 2] and P["floor_f"] == 2.81
    assert P["parts"] == ["err"]
    for bad in (["floor", "err"], ["errmm", "floor"], ["orig", "floor"]):
        monkeypatch.setitem(run.PARAMS, "parts", bad)
        with pytest.raises(ValueError):
            run.main(None)


def test_default_bounds_are_bit_identical_and_a_raised_floor_holds():
    for K in range(1, 6):
        old = [(-5.0, 25.0)] * K + [(np.log(0.1), np.log(10.0))] * K + [(-12.0, 12.0)] * (K - 1)
        assert m0.mixture_param_bounds(K) == old
        assert m0.mixture_param_bounds(K, m0.OneD.sigma_floor) == old
    assert m0.OneD.sigma_floor == 0.1
    rng = np.random.default_rng(5)
    A = np.concatenate([rng.normal(4.0, 1.0, 600), rng.normal(11.0, 0.3, 400)]).clip(0.5, 19.5)
    e = 0.08 * A
    grid = m0.Grid(0.05, 20.0)
    cells = m0.compress(A, e, s15=True)
    starts = m0.mixture_starts(cells.A, cells.w, 2, 4, np.random.default_rng(1))
    a = m0.OneD(grid, cells, sel="none").fit_mixture(2, starts)
    mod = m0.OneD(grid, cells, sel="none")
    mod.sigma_floor = 0.1
    b = mod.fit_mixture(2, starts)
    assert np.array_equal(a.x, b.x) and a.fun == b.fun          # the explicit default is the same fit
    mod.sigma_floor = 0.3
    c = mod.fit_mixture(2, starts)
    assert np.all(np.exp(c.x[2:4]) >= 0.3 * (1 - 1e-12)) and c.fun >= a.fun - 1e-6


def test_mixture_bounds_at_a_floor():
    th = np.array([9.0, 11.0, np.log(0.2), np.log(0.1), 0.0])
    assert run.mixture_bounds(th, 2)["n_sig_lo"] == 1
    assert run.mixture_bounds(th, 2, floor=0.2)["n_sig_lo"] == 1
    assert run.mixture_bounds(th, 2, floor=0.3)["n_sig_lo"] == 0


def test_failure_rule_keeps_a_refit_without_valley():
    ok = {"d": 1.0, "k": 4, "valley": False, "valley_t": None, "edge": None}
    assert not run.floor_fit_failed(ok)
    assert not run.floor_fit_failed({"d": 0.2, "k": 4, "valley": True, "valley_t": 10.1, "edge": 9.3})
    assert run.floor_fit_failed(None)
    assert run.floor_fit_failed({"d": float("nan"), "k": 4, "valley": False})
    assert run.floor_fit_failed({"d": 0.2, "k": 4, "valley": True, "valley_t": 10.1, "edge": None})
    assert run.floor_fit_failed({"d": 0.2, "k": 4, "valley": True, "valley_t": float("inf"), "edge": 9.0})


def test_labels_and_every_reading_row():
    assert selaux.floor_label("reproduced", "reproduced") == L_UNCH_REP
    assert selaux.floor_label("not reproduced", "not reproduced") == L_UNCH_NOT
    assert selaux.floor_label("reproduced", "not reproduced") == L_LOST
    assert selaux.floor_label("not reproduced", "reproduced") == L_GAIN
    assert selaux.floor_label("reproduced", None) == selaux.FLOOR_FIT_FAIL
    with pytest.raises(ValueError):
        selaux.floor_label("undetermined", "reproduced")
    assert selaux.floor_variant_label([0.2, 0.3], {0.2: "A", 0.3: "B"}) == "floor 0.2 Gyr: A; floor 0.3 Gyr: B"
    R, N = "reproduced", "not reproduced"
    rd = selaux.floor_reading
    assert rd(R, [(0.2, R), (0.3, R)]).startswith("not floor-driven up to 0.3 Gyr")
    assert rd(R, [(0.2, N), (0.3, N)]).startswith("rests on the width floor")
    assert rd(R, [(0.2, R), (0.3, N)]) == "rests on the floor between 0.2 and 0.3 Gyr"
    assert rd(R, [(0.2, N), (0.3, R)]) == "floor-sensitive, non-monotone"
    assert rd(N, [(0.2, N), (0.3, N)]) == "unchanged"
    for mixed in ([(0.2, R), (0.3, N)], [(0.2, N), (0.3, R)], [(0.2, R), (0.3, R)]):
        assert rd(N, mixed).startswith("uncalibrated change")
    # single evaluable floor
    assert rd(R, [(0.2, N), (0.3, None)]) == "rests on the floor up to 0.2 Gyr"
    assert rd(R, [(0.2, None), (0.3, R)]) == "not floor-driven up to 0.3 Gyr (uncalibrated)"
    assert rd(N, [(0.2, None), (0.3, R)]).startswith("uncalibrated change")
    assert rd(N, [(0.2, N), (0.3, None)]) == "unchanged"
    assert rd(R, [(0.2, None), (0.3, None)]) is None


class _Ctx:
    def __init__(self):
        self.saved, self.logs, self.record_suffix = {}, [], ""

    def log(self, msg):
        self.logs.append(msg)

    def save(self, name, obj):
        self.saved[name] = json.loads(json.dumps(obj, default=float))


def _records():
    return {n: _committed(n) for n in run.FLOOR_READ}


def _base(rcal, v, b, nll_shift=0.0):
    x = copy.deepcopy(rcal["data_fits"]["2.81"][v][b])
    x["nll"] = {K: 1000.0 + nll_shift - 10.0 * int(K) for K in x["fits"]}
    x["k5_converged"] = True
    return x


def _fake_refit(rcal, raised, calls=None):
    """At the default floor: R1-ERRCAL's recorded fit; at a raised floor: raised(v, b, s, base) -> dict or exception."""
    def refit(v, b, s):
        if calls is not None:
            calls.append((v, b, s))
        base = _base(rcal, v, b)
        if s == 0.1:
            return base
        return raised(v, b, s, base)
    return refit


def _no_thread_env(monkeypatch):
    for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        monkeypatch.delenv(k, raising=False)


def _shift(base, d=None, valley=None, edge=None, nll_up=1.0):
    x = copy.deepcopy(base)
    if d is not None:
        x["d"] = d
    if valley is not None:
        x["valley"] = valley
        if not valley:
            x.update({"d": 1.0, "valley_t": None, "edge": None})
    if edge is not None:
        x["edge"] = edge
    x["nll"] = {K: v + nll_up for K, v in x["nll"].items()}
    return x


def test_main_floor_on_the_committed_records(monkeypatch):
    """Check (a) passes on R1-ERRCAL's recorded fits; with bin [-0.5, -0.3) above 0.25 at both raised floors,
    term N and Full read "no longer reproduced" and "rests on the width floor", term E "unchanged". The saved
    file has no private fields and stays far below 1 MB."""
    _no_thread_env(monkeypatch)
    R = _records()
    rcal = R["r1_errcal"]
    assert run.floor_params_ok(run.PARAMS, rcal["params"])

    def raised(v, b, s, base):
        return _shift(base, d=0.30) if b == 1 else _shift(base)
    calls = []
    ctx = _Ctx()
    res = run.main_floor(ctx, dict(run.PARAMS, parts=["floor"]), recorded=R, refit=_fake_refit(rcal, raised, calls))
    assert ctx.record_suffix == "_floor" and res["status"] == "evaluated"
    out = ctx.saved["r1_floor"]
    assert out["checks"]["input_and_fit_mismatches"] == []
    assert len(calls) == 9 + 18
    assert out["labels"]["S15E"] == f"floor 0.2 Gyr: {L_UNCH_NOT}; floor 0.3 Gyr: {L_UNCH_NOT}"
    for v in ("S15N", "Full"):
        assert out["labels"][v] == f"floor 0.2 Gyr: {L_LOST}; floor 0.3 Gyr: {L_LOST}"
        assert out["readings"][v].startswith("rests on the width floor")
        pf = out["variants"][v]["per_floor"]["0.2"]
        assert pf["bins_no_longer_almost_disjoint"] == ["[-0.5, -0.3)"]
        row = pf["bins"][1]
        assert row["crosses_cap"] and abs(row["delta_d"] - (0.30 - rcal["data_fits"]["2.81"][v][1]["d"])) < 1e-12
        assert row["dnll_same_k"] == pytest.approx(1.0) and not row["local_optimum_flag"]
        assert row["k_at_0p1"] == 4 and set(row["components"][0]) == {"mu", "sigma", "weight"}
        assert row["wall_s"] is not None
    assert out["readings"]["S15E"] == "unchanged"
    text = json.dumps(out)
    assert '"_p"' not in text and '"_starts"' not in text
    assert len(json.dumps(out, indent=1, ensure_ascii=False)) < 0.9 * 1024 ** 2


def test_valleyless_refit_is_valid_not_a_failure(monkeypatch):
    _no_thread_env(monkeypatch)
    R = _records()
    rcal = R["r1_errcal"]

    def raised(v, b, s, base):
        return _shift(base, valley=False) if b == 1 else _shift(base)
    ctx = _Ctx()
    run.main_floor(ctx, dict(run.PARAMS), recorded=R, refit=_fake_refit(rcal, raised))
    out = ctx.saved["r1_floor"]
    for v in VARS:
        for s in ("0.2", "0.3"):
            pf = out["variants"][v]["per_floor"][s]
            assert pf["status"] == "evaluated" and not pf["bins"][1]["fit_fail"]
            assert pf["bins"][1]["almost_disjoint"] is False
    assert out["readings"]["S15N"].startswith("rests on the width floor")


def test_fit_failure_at_one_floor_uses_the_other(monkeypatch):
    _no_thread_env(monkeypatch)
    R = _records()
    rcal = R["r1_errcal"]

    def raised(v, b, s, base):
        if s == 0.3 and v == "S15N" and b == 2:
            raise RuntimeError("all optimiser starts gave a non-finite objective")
        return _shift(base)
    ctx = _Ctx()
    run.main_floor(ctx, dict(run.PARAMS), recorded=R, refit=_fake_refit(rcal, raised))
    out = ctx.saved["r1_floor"]
    assert out["labels"]["S15N"] == f"floor 0.2 Gyr: {L_UNCH_REP}; floor 0.3 Gyr: {selaux.FLOOR_FIT_FAIL}"
    assert out["readings"]["S15N"] == "not floor-driven up to 0.2 Gyr (uncalibrated)"
    assert out["labels"]["Full"] == f"floor 0.2 Gyr: {L_UNCH_REP}; floor 0.3 Gyr: {L_UNCH_REP}"


def test_check_a_mismatch_gives_not_evaluable_and_no_refit(monkeypatch):
    _no_thread_env(monkeypatch)
    R = _records()
    rcal = R["r1_errcal"]
    calls = []

    def refit(v, b, s):
        calls.append(s)
        x = _base(rcal, v, b)
        if v == "Full" and b == 0:
            x["d"] += 1e-6
        return x
    ctx = _Ctx()
    res = run.main_floor(ctx, dict(run.PARAMS), recorded=R, refit=refit)
    out = ctx.saved["r1_floor"]
    assert res["status"].startswith("not evaluable (reproduction)")
    assert out["labels"] == {v: selaux.ERRCAL_REPRODUCTION for v in VARS}
    assert "Full_0.d" in out["checks"]["input_and_fit_mismatches"]
    assert set(calls) == {0.1}                                    # no raised-floor refit


def test_check_a_thread_settings_and_params(monkeypatch):
    R = _records()
    rcal = R["r1_errcal"]
    monkeypatch.setenv("OMP_NUM_THREADS", "1")
    ctx = _Ctx()
    run.main_floor(ctx, dict(run.PARAMS), recorded=R, refit=_fake_refit(rcal, lambda v, b, s, x: x))
    assert "threads" in ctx.saved["r1_floor"]["checks"]["input_and_fit_mismatches"]
    _no_thread_env(monkeypatch)
    ctx = _Ctx()
    run.main_floor(ctx, dict(run.PARAMS, kmax=5), recorded=R, refit=_fake_refit(rcal, lambda v, b, s, x: x))
    assert "r1_errcal.params" in ctx.saved["r1_floor"]["checks"]["input_and_fit_mismatches"]


def test_negative_same_k_dnll_is_flagged():
    P = dict(run.PARAMS)
    R = _records()
    rcal = R["r1_errcal"]
    base = {(v, b): _base(rcal, v, b) for v in VARS for b in (0, 1, 2)}
    refits = {(s, v, b): _shift(base[(v, b)], nll_up=-1e-3) for s in (0.2, 0.3) for v in VARS for b in (0, 1, 2)}
    out = run.floor_evaluate(P, base, refits, {}, rcal, R["r1_selfit"], R["r1_errmm"])
    row = out["S15E"]["per_floor"]["0.2"]["bins"][0]
    assert row["local_optimum_flag"] and row["dnll_same_k"] == pytest.approx(-1e-3)
