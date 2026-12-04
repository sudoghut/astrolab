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
    # 4 grid sets x 100 + closure 100 + 2 completeness sets x 100 = 700 Part B mocks, 10 already done
    # (their time is in spent_s), 50 s per mock, 1 h spent
    full = T.reduction_decision(3600, 50, 4, 100, 100, 100, 50, 2, 15, done_b=10)
    assert full["reduced"] is False and full["comp_q"] == "all"
    assert full["projected_h"] == pytest.approx(1 + 690 * 50 / 3600)
    one = T.reduction_decision(3600, 80, 4, 100, 100, 100, 50, 2, 15, done_b=10)   # 690 x 80 s > 14 h; 590 x 80 s < 14 h
    assert one["comp_q"] == "q = 1.0 only" and one["n_b"] == 100 and not one["reduced"]
    red = T.reduction_decision(3600, 100, 4, 100, 100, 100, 50, 2, 15, done_b=10)
    assert red["reduced"] and red["n_b"] == red["n_close_b"] == red["n_comp"] == 50 and red["comp_q"] == "q = 1.0 only"
    assert red["projected_h"] == pytest.approx(1 + (50 * 4 + 50 + 50 - 10) * 100 / 3600)


# ---------------------------------------------------------------------------------------------
# the run: guard, isolation, failure path, pause and persistence

trun = _import("test_s012_run")
TINY = {"parts": ["t2cal"], "t2cal_sigma_grid": [2.7, 3.0, 3.3], "t2cal_n_sigma": 2, "t2cal_q_grid": [0.4, 0.7, 1.0],
        "t2cal_n_q": 2, "t2cal_n_close": 2, "t2cal_n_comp": 2, "t2cal_n_ppc": 1, "t2cal_rep_tol_kpc": 10.0,
        "t2cal_close_tol": [10.0, 10.0], "t2cal_sigq_tol": 10.0, "t2cal_ext": [0.3, 5.0], "t2b_starts": 2,
        "grid_nodes": 60}
FORMAL_FILES = ("summary", "load", "t1", "t2", "t3", "t4", "t5", "t6", "r22_chk")


T2_OVERRIDE = {}


def _setup_t2cal(tmp_path, monkeypatch, **kw):
    run, ctx = trun._setup(tmp_path, monkeypatch)
    for k, v in (TINY | kw).items():
        monkeypatch.setitem(run.PARAMS, k, v)
    rec = tmp_path / "t2.json"
    params = {k: v for k, v in run.PARAMS.items()
              if k not in run._RUN_ONLY and not k.startswith(("t2cal_", "chk_"))}
    t2 = {"mocks": {"extinction": {"a": 0.3, "b_d": 5.0}},
          "t2a": {"fits": {"ii": {"sigma": T2_OVERRIDE.get("sigma", 2.5)}},
                  "mock_bias": {"ii": {"median_sigma": 2.4}}},
          "t2b": {"data": {"flat": {"theta": [3.0, T2_OVERRIDE.get("q", 0.5)]}}}, "params": params}
    rec.write_text(json.dumps(t2), encoding="utf-8")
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
    assert (ctx.results / "t2cal.json").stat().st_size < 1024 ** 2
    _unchanged(ctx, before)
    (tmp_path / "b").mkdir()
    run2, ctx2, before2 = _setup_t2cal(tmp_path / "b", monkeypatch)
    monkeypatch.setattr(run2, "t2_record_path", lambda: tmp_path / "missing.json")
    out = run2.main(ctx2)
    assert out["status"] == "not evaluable" and "t2.json missing" in out["reason"]
    assert (ctx2.results / "t2cal.json").stat().st_size < 1024 ** 2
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
        assert (ctx.results / "t2cal.json").stat().st_size < 1024 ** 2
        assert not (ctx.results / "provenance_paused.json").exists()
    assert out["status"].startswith("evaluated")
    assert len(calls) == 1          # the decision is persisted and reused after every pause
    _unchanged(ctx, before)


def test_parts_guard(tmp_path, monkeypatch):
    run = _import("run")
    assert run.PARAMS["parts"] in (run.ALL_PARTS, run.CHK_PARTS, run.T2CAL_PARTS, run.T2POW_PARTS, run.T2PC_PARTS)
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


def test_t2cal_records_params_must_match(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2cal(tmp_path, monkeypatch)
    rec = run.t2_record_path()
    t2 = json.loads(rec.read_text(encoding="utf-8"))
    t2["params"]["R0_kpc"] = 8.0
    rec.write_text(json.dumps(t2), encoding="utf-8")
    out = run.main(ctx)
    assert out["status"] == "not evaluable" and "PARAMS differ" in out["reason"]
    assert (ctx.results / "t2cal.json").stat().st_size < 1024 ** 2
    _unchanged(ctx, before)


# ---------------------------------------------------------------------------------------------
# run-level paths with deterministic fake fits: recovered sigma = 0.8 x true, recovered q = 0.8 x true,
# flattened sigma = 0.8 x the mocks' sigma; every fit takes 1 s; OFF shifts a named set.

OFF = {}


def _fake(run, monkeypatch):
    OFF.clear()

    def gen_sim(P, mi, name, i, n_target, sigma, q, bmin=0.0, completeness=False):
        return lambda: {"name": name, "i": i, "sigma": sigma, "q": q, "comp": completeness}

    def fit_a(P, k, gen):
        def f():
            g = gen()
            v = 0.8 * g["sigma"] + 1e-4 * (g["i"] - 0.5) + OFF.get(g["name"].split("_")[1], 0.0)
            return {"i": v, "ii": v, "colour": [1.0] * 8, "secs": 1.0}
        return f

    def fit_b(P, k, gen, rng):
        def f():
            g = gen()
            key = g["name"].split("_")[1]
            q = 0.8 * g["q"] + 1e-4 * (g["i"] - 0.5) + OFF.get(key, 0.0)
            return {"q": q, "sigma_flat": 0.8 * g["sigma"] * OFF.get(key + "_sf", 1.0), "sigma_sph": 1.0,
                    "secs": 1.0}
        return f

    def ppc_mocks(P, mi, tag_, n, n_target, sigma, q, bmin):
        rng = np.random.default_rng(0)
        return [T.ppc_columns(np.zeros(50), rng.uniform(-30, 30, 50), rng.normal(0.1, 0.02, 50),
                              rng.normal(13, 1, 50), rng.normal(2, 0.3, 50)) for _ in range(n)]
    monkeypatch.setattr(run, "gen_sim", gen_sim)
    monkeypatch.setattr(run, "t2cal_fit_a", fit_a)
    monkeypatch.setattr(run, "t2cal_fit_b", fit_b)
    monkeypatch.setattr(run, "_ppc_mocks", ppc_mocks)


def _run_fake(tmp_path, monkeypatch, sigma=2.5, q=0.5, **kw):
    T2_OVERRIDE.clear()
    T2_OVERRIDE.update({"sigma": sigma, "q": q})
    tmp_path.mkdir(parents=True, exist_ok=True)
    run, ctx, before = _setup_t2cal(tmp_path, monkeypatch, **kw)
    T2_OVERRIDE.clear()
    _fake(run, monkeypatch)
    return run, ctx, before


def _res(ctx):
    return json.loads((ctx.results / "t2cal.json").read_text(encoding="utf-8"))


PPC_OFF = {"t2cal_ks_good": 1.0, "t2cal_ks_bad": 1.0}


def test_fake_full_path_and_projection_accounting(tmp_path, monkeypatch):
    run, ctx, before = _run_fake(tmp_path, monkeypatch, **PPC_OFF)
    run.main(ctx)
    res = _res(ctx)
    assert res["part_a"]["belt_pct"]["point"] == pytest.approx(2.5 / 0.8, abs=1e-3)
    lab = res["labels"]
    assert lab["sigma_true"] == "different from 2.7 kpc"
    assert lab["q_true"] == "flattened (calibrated; formal completeness model rejected as the cause)"
    assert lab["f5"] == "most within 5 kpc (calibrated; statistical interval only)"     # f5_sph(3.125) = 0.525
    # projection at the call site: A 3 x 2 + closure 2 = 8 s, first B mocks min(10, 2) = 2 s -> spent 10 s;
    # remaining B = 3 x 2 + 2 + 2 x 2 - 2 = 10 mocks x 1 s -> 20 s in all
    dec = res["part_b"]["reduction"]
    assert dec["done_b_at_decision"] == 2
    assert dec["projected_h"] == pytest.approx(20 / 3600)
    _unchanged(ctx, before)


def test_fake_reduction_forced(tmp_path, monkeypatch):
    run, ctx, before = _run_fake(tmp_path, monkeypatch, t2cal_reduce_h=1e-9, t2cal_n_reduced=2, **PPC_OFF)
    run.main(ctx)
    res = _res(ctx)
    assert res["part_b"]["reduction"]["reduced"] and res["part_b"]["band_for_labels"] == "normal"
    assert res["labels"]["q_true"].endswith("(2 mocks per set)")
    assert set(res["completeness_arm"]["sets"]) == {"1"}


def test_fake_check_b_failure(tmp_path, monkeypatch):
    run, ctx, _ = _run_fake(tmp_path, monkeypatch, t2cal_rep_tol_kpc=0.001)
    run.main(ctx)
    res = _res(ctx)
    assert res["status"] == "not evaluable (replication)"
    assert all(v == "not evaluable (replication)" for v in res["labels"].values())


def test_fake_closure_failures_and_check_c(tmp_path, monkeypatch):
    run, ctx, _ = _run_fake(tmp_path / "a", monkeypatch, t2cal_close_tol=[0.005, 0.005], t2cal_sigq_tol=0.03,
                            **PPC_OFF)
    OFF.update({"sclose": 0.05, "qclose": 0.05})
    run.main(ctx)
    lab = _res(ctx)["labels"]
    assert lab["sigma_true"] == lab["f5"] == "undetermined (interpolation)"
    assert lab["q_true"] == "undetermined (interpolation)"
    run2, ctx2, _ = _run_fake(tmp_path / "c", monkeypatch, t2cal_sigq_tol=0.03, **PPC_OFF)
    OFF.update({"qclose_sf": 1.1})
    run2.main(ctx2)
    assert _res(ctx2)["labels"]["q_true"] == "undetermined (σ_q mismatch)"


def test_fake_no_point_fallbacks(tmp_path, monkeypatch):
    run, ctx, _ = _run_fake(tmp_path, monkeypatch, sigma=5.0, q=0.95, **PPC_OFF)
    run.main(ctx)
    res = _res(ctx)
    assert res["part_a"]["belt_pct"]["point"] is None and "closure" not in res["part_a"]
    assert res["labels"]["sigma_true"] == "different from 2.7 kpc"          # the open interval still decides
    assert res["part_b"]["kappa"] == pytest.approx(2.7 / 2.4)
    assert res["labels"]["q_true"] == "undetermined (no q point value) (conditional: mock realism not checked)"
    assert res["part_b"]["check_c_no_point"]["grid_end"] == 1.0              # the grid end nearest q-hat
    assert res["ppc"]["flattened"] is None


def test_boundaries():
    # sigma band edges are inclusive for "consistent"
    assert T.sigma_label(None, True, E(2.4), E(3.0)) == "consistent with 2.7 kpc"
    assert T.sigma_label(None, True, E(3.0), E(3.2)) == "undetermined"
    # f5 = 0.5 exactly is neither above nor below
    assert T.f5_label("x", True, E(0.5), E(0.6)) == "undetermined"
    assert T.f5_label("x", True, E(0.4), E(0.5)) == "undetermined"
    # q = 0.8 exactly is not below 0.8
    ok = dict(checks=None, has_point=True, check_c_ok=True, closure_ok=True, lower=E(0.5), upper=E(0.8),
              completeness_ok=True)
    assert T.q_label(**ok) == "undetermined"
    # D exactly at the thresholds
    d = {"plx": 0.05, "g": 0.05, "bp_rp": 0.05, "abs_b": 0.0}
    assert T.ppc_classify(d, T.PPC_JUDGED_SPH, 0.05, 0.10) == "realism established"
    assert T.ppc_classify(d | {"plx": 0.10}, T.PPC_JUDGED_SPH, 0.05, 0.10) == "marginal"
    # an estimate exactly at a grid end is closed
    b = T.belt([2.7, 3.0], [_summ(2.2), _summ(2.5)], 2.25, "pct")         # the first high-curve value is 2.25
    assert b["lower"] == {"value": 2.7, "open": None}
