"""Offline tests of T2-CAL (README 4.15, T-069): the belt mapping and its open ends, every label branch and
tag, the PPC computations, the reduction rule, the parts guard, and that a t2cal run (also stopped or paused)
leaves every other results file byte-identical. No network; small synthetic files."""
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
    spec = importlib.util.spec_from_file_location(f"study012t_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


T = _import("t2cal012")


def _summ(med, half=0.05, mad=0.02):
    return {"median": med, "p2_5": med - half, "p97_5": med + half, "mad": mad}


# ---------------------------------------------------------------------------------------------
# belt

def test_belt_inverts_synthetic_curves():
    grid = [2.7, 3.0, 3.3, 3.6]
    sums = [_summ(0.8 * g) for g in grid]          # recovered = 0.8 x true, band +/- 0.05
    b = T.belt(grid, sums, 2.6, "pct")
    assert b["monotone"]
    assert b["point"] == pytest.approx(2.6 / 0.8)
    assert b["lower"] == {"value": pytest.approx((2.6 - 0.05) / 0.8), "open": None}
    assert b["upper"] == {"value": pytest.approx((2.6 + 0.05) / 0.8), "open": None}
    nb = T.belt(grid, sums, 2.6, "normal")
    w = 1.96 * 1.4826 * 0.02
    assert nb["lower"]["value"] == pytest.approx((2.6 - w) / 0.8)


def test_belt_open_ends():
    grid = [2.7, 3.0, 3.3, 3.6]
    sums = [_summ(0.8 * g) for g in grid]
    lowest = T.belt(grid, sums, 0.8 * 2.7, "pct")             # at the first median: lower end below the grid
    assert lowest["lower"] == {"value": 2.7, "open": "below"} and lowest["point"] == pytest.approx(2.7)
    above = T.belt(grid, sums, 5.0, "pct")                    # beyond every curve
    assert above["point"] is None
    assert above["lower"] == {"value": 3.6, "open": "above"} and above["upper"] == {"value": 3.6, "open": "above"}
    below = T.belt(grid, sums, 1.0, "pct")
    assert below["point"] is None and below["upper"] == {"value": 2.7, "open": "below"}


def test_belt_non_monotone():
    grid = [2.7, 3.0, 3.3]
    b = T.belt(grid, [_summ(2.2), _summ(2.1), _summ(2.6)], 2.3, "pct")
    assert not b["monotone"] and b["point"] is None


# ---------------------------------------------------------------------------------------------
# labels

E = T.end


def test_sigma_label_branches():
    assert T.sigma_label("replication", True, E(2.5), E(2.9)) == "not evaluable (replication)"
    assert T.sigma_label(None, False, E(2.5), E(2.9)) == "undetermined (interpolation)"
    assert T.sigma_label(None, True, E(2.5), E(2.9)) == "consistent with 2.7 kpc"
    assert T.sigma_label(None, True, E(3.1), E(3.4)) == "different from 2.7 kpc"
    assert T.sigma_label(None, True, E(2.9), E(3.2)) == "undetermined"
    # an open end that still decides, and one that does not
    assert T.sigma_label(None, None, E(3.1), E(3.6, "above")) == "different from 2.7 kpc"
    assert T.sigma_label(None, None, E(2.7, "below"), E(2.9)) == "undetermined (beyond the grid)"
    assert T.sigma_label(None, None, E(2.7, "below"), E(3.2)) == "undetermined"


def test_f5_interval_and_label():
    f = lambda s: 1.0 / s           # decreasing
    lo, hi = T.f5_interval(f, E(2.0), E(4.0, "above"))
    assert lo == {"value": 0.25, "open": "below"} and hi == {"value": 0.5, "open": None}
    assert T.f5_label("not evaluable (x)", True, E(0.6), E(0.7)) == "not evaluable (x)"
    assert T.f5_label("different from 2.7 kpc", False, E(0.6), E(0.7)) == "undetermined (interpolation)"
    assert T.f5_label("x", True, E(0.55), E(0.7)) == "most within 5 kpc (calibrated; statistical interval only)"
    assert T.f5_label("x", True, E(0.3), E(0.45)) == "not most within 5 kpc (calibrated; statistical interval only)"
    assert T.f5_label("x", True, E(0.45), E(0.55)) == "undetermined"
    assert T.f5_label("x", None, E(0.6, "below"), E(0.7)) == "undetermined (beyond the grid)"


def test_q_label_branches():
    ok = dict(checks=None, has_point=True, check_c_ok=True, closure_ok=True, lower=E(0.45), upper=E(0.6),
              completeness_ok=True)
    assert T.q_label(**ok) == "flattened (calibrated; formal completeness model rejected as the cause)"
    assert T.q_label(**(ok | {"checks": "replication"})) == "not evaluable (replication)"
    assert T.q_label(**(ok | {"has_point": False})) == "undetermined (no q point value)"
    assert T.q_label(**(ok | {"check_c_ok": False})) == "undetermined (σ_q mismatch)"
    assert T.q_label(**(ok | {"closure_ok": False})) == "undetermined (interpolation)"
    assert T.q_label(**(ok | {"upper": E(0.4, "below"), "lower": E(0.4, "below")})) == \
        "flattened (calibrated; formal completeness model rejected as the cause)"
    assert T.q_label(**(ok | {"upper": E(0.7, "above")})) == "undetermined (beyond the grid)"
    assert T.q_label(**(ok | {"upper": E(1.0, "above")})) == "undetermined"      # decidably not below 0.8
    assert T.q_label(**(ok | {"completeness_ok": False})) == "undetermined (completeness)"
    assert T.q_label(**(ok | {"upper": E(0.9)})) == "undetermined"


def test_tags():
    assert T.tag("L", "realism established") == "L"
    assert T.tag("L", "marginal") == "L (conditional: mock realism marginal)"
    assert T.tag("L", "realism not established") == "L (conditional: mock realism not established)"
    assert T.tag("L", None) == "L (conditional: mock realism not checked)"


# ---------------------------------------------------------------------------------------------
# PPC

def _cols(rng, n, shift=0.0):
    return T.ppc_columns(np.zeros(n), rng.uniform(-30, 30, n), rng.normal(0.1 + shift, 0.02, n),
                         rng.normal(13, 1, n), rng.normal(2, 0.3, n))


def test_ppc_distances_and_classes():
    rng = np.random.default_rng(1)
    data = _cols(rng, 4000)
    same = [_cols(rng, 2000) for _ in range(3)]
    out = T.ppc(data, same, T.PPC_JUDGED_SPH, T.PPC_B_BINS_SPH, 0.05, 0.10, per_bin_plx=True)
    assert out["class"] == "realism established" and len(out["d_per_mock"]) == 3
    assert set(out["d_plx_per_b_bin_note"]) == {"0-5", "5-10", "10-20", "20-30"}
    off = [_cols(rng, 2000, shift=0.02) for _ in range(3)]
    assert T.ppc(data, off, T.PPC_JUDGED_SPH, T.PPC_B_BINS_SPH, 0.05, 0.10)["class"] == "realism not established"
    # |b| is not judged by the spherical PPC
    d = {"plx": 0.01, "g": 0.01, "bp_rp": 0.01, "abs_b": 0.5}
    assert T.ppc_classify(d, T.PPC_JUDGED_SPH, 0.05, 0.10) == "realism established"
    assert T.ppc_classify(d, T.PPC_JUDGED_FLAT, 0.05, 0.10) == "realism not established"
    assert T.ppc_classify(d | {"abs_b": 0.07}, T.PPC_JUDGED_FLAT, 0.05, 0.10) == "marginal"


# ---------------------------------------------------------------------------------------------
# reduction rule

def test_reduction_decision():
    # 4 grid sets + closure + 2 completeness sets at 100 each, 50 s per mock, 1 h already spent
    full = T.reduction_decision(3600, 50, 4, 100, 50, 2, 15)
    assert full["reduced"] is False and full["comp_q"] == "all" and full["projected_h"] == pytest.approx(1 + 700 * 50 / 3600)
    one = T.reduction_decision(3600, 80, 4, 100, 50, 2, 15)          # 1 h + 700 x 80 s > 15 h; 1 h + 600 x 80 s < 15 h
    assert one["comp_q"] == "q = 1.0 only" and one["n_b"] == 100 and not one["reduced"]
    red = T.reduction_decision(3600, 100, 4, 100, 50, 2, 15)
    assert red["reduced"] and red["n_b"] == 50 and red["comp_q"] == "q = 1.0 only"


# ---------------------------------------------------------------------------------------------
# the run: guard, isolation, failure path, pause and persistence

trun = _import("test_s012_run")
TINY = {"parts": ["t2cal"], "t2cal_sigma_grid": [2.7, 3.0, 3.3], "t2cal_n_sigma": 2, "t2cal_q_grid": [0.4, 0.7, 1.0],
        "t2cal_n_q": 2, "t2cal_n_close": 2, "t2cal_n_comp": 2, "t2cal_n_ppc": 1, "t2cal_rep_tol_kpc": 10.0,
        "t2cal_close_tol": [10.0, 10.0], "t2cal_sigq_tol": 10.0, "t2cal_ext": [0.3, 5.0], "t2b_starts": 2,
        "grid_nodes": 60}
FORMAL_FILES = ("summary", "load", "t1", "t2", "t3", "t4", "t5", "t6", "r22_chk")


def _setup_t2cal(tmp_path, monkeypatch, **kw):
    run, ctx = trun._setup(tmp_path, monkeypatch)
    for k, v in (TINY | kw).items():
        monkeypatch.setitem(run.PARAMS, k, v)
    rec = tmp_path / "t2.json"
    rec.write_text(json.dumps({"mocks": {"extinction": {"a": 0.3, "b_d": 5.0}},
                               "t2a": {"fits": {"ii": {"sigma": 2.5}}, "mock_bias": {"ii": {"median_sigma": 2.4}}},
                               "t2b": {"data": {"flat": {"theta": [3.0, 0.5]}}}}), encoding="utf-8")
    monkeypatch.setattr(run, "t2_record_path", lambda: rec)
    before = {}
    for name in FORMAL_FILES:
        p = ctx.results / f"{name}.json"
        p.write_text(json.dumps({"formal": name}), encoding="utf-8")
        before[name] = p.read_bytes()
    return run, ctx, before


def _unchanged(ctx, before):
    for name, data in before.items():
        assert (ctx.results / f"{name}.json").read_bytes() == data, name


def test_t2cal_run_writes_only_t2cal(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2cal(tmp_path, monkeypatch)
    out = run.main(ctx)
    assert out["status"].startswith("evaluated"), out
    assert ctx.record_suffix == "_t2cal" and set(ctx.saved) == {"t2cal"}
    _unchanged(ctx, before)
    p = ctx.results / "t2cal.json"
    assert p.stat().st_size < 1024 ** 2
    res = json.loads(p.read_text(encoding="utf-8"))
    assert set(res["labels"]) >= {"sigma_true", "f5", "q_true"}
    assert set(res["part_a"]["sets"]) == {"2.7", "3", "3.3"}
    # the key folder is deleted after a complete run; nothing else under the cache root
    root = tmp_path / "cache" / "s012_checkpoints"
    assert not any(p.is_file() for p in root.rglob("*.pkl"))


def test_t2cal_failed_load_check_and_missing_record(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2cal(tmp_path, monkeypatch)
    monkeypatch.setitem(run.FILES["kin"], "md5", "0" * 32)
    out = run.main(ctx)
    assert out["status"] == "not evaluable" and "L1" in out["reason"]
    _unchanged(ctx, before)
    (tmp_path / "b").mkdir()
    run2, ctx2, before2 = _setup_t2cal(tmp_path / "b", monkeypatch)
    monkeypatch.setattr(run2, "t2_record_path", lambda: tmp_path / "missing.json")
    out = run2.main(ctx2)
    assert out["status"] == "not evaluable" and "t2.json missing" in out["reason"]
    _unchanged(ctx2, before2)


def test_t2cal_unexpected_exception_writes_nothing(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2cal(tmp_path, monkeypatch)

    def boom(*a, **k):
        raise RuntimeError("unexpected")
    monkeypatch.setattr(run, "run_t2cal", boom)
    with pytest.raises(RuntimeError):
        run.main(ctx)
    assert ctx.saved == [] and not (ctx.results / "t2cal.json").exists()
    _unchanged(ctx, before)


def test_t2cal_pause_resume_and_persisted_reduction(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2cal(tmp_path, monkeypatch, stop_after_hours=1e-9)
    calls = []
    real = run.T.reduction_decision

    def spy(*a, **k):
        calls.append(1)
        return real(*a, **k)
    monkeypatch.setattr(run.T, "reduction_decision", spy)
    for _ in range(200):
        out = run.main(ctx)
        if out["status"] != "paused":
            break
        res = json.loads((ctx.results / "t2cal.json").read_text(encoding="utf-8"))
        assert res["status"] == "paused"
        assert not (ctx.results / "provenance_paused.json").exists()
    assert out["status"].startswith("evaluated")
    assert len(calls) == 1          # the decision is persisted and reused after every pause
    _unchanged(ctx, before)


def test_parts_guard(tmp_path, monkeypatch):
    run = _import("run")
    assert run.PARAMS["parts"] in (run.ALL_PARTS, run.CHK_PARTS, run.T2CAL_PARTS)
    for k, v in run.T2CAL_REGISTERED.items():
        assert run.PARAMS[k] == v
    P = dict(run.PARAMS)
    run.check_t2cal_params(P)
    for bad in ({"t2cal_n_q": 50}, {"t2cal_ks_good": 0.06}, {"grid_nodes": 100}, {"first_download": True},
                {"t2cal_ext": [3.5, 2.5]}):
        with pytest.raises(ValueError, match="README 4.15"):
            run.check_t2cal_params(dict(P, **bad))
    formal = trun._formal(run, tmp_path, monkeypatch)
    monkeypatch.setitem(run.PARAMS, "parts", ["t1", "t2cal"])
    with pytest.raises(ValueError, match="runs alone"):
        run.main(formal)
    monkeypatch.setitem(run.PARAMS, "parts", ["t2cal"])
    monkeypatch.setitem(run.PARAMS, "t2cal_n_sigma", 3)
    with pytest.raises(ValueError, match="README 4.15"):
        run.main(formal)
    assert not (tmp_path / "results").exists()
