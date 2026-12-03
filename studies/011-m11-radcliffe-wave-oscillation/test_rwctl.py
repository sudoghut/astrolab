"""Code checks of README 4.12 (R-WCTL, T-065) before the run: synthetic data only."""
import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))


def _import(name):
    spec = importlib.util.spec_from_file_location(f"study011w_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


W = _import("wave011")
F = _import("fit011")
WC = _import("wctl011")
run = _import("run")
TR = _import("test_rdiag")
P0 = dict(run.PARAMS)


def _syn(n_co, seed=3):
    g = W.Grid()
    wv = W.wave_on_grid(W.k24_vector(3), g)
    vi = np.flatnonzero(wv["valid"])
    r = np.random.default_rng(seed)
    k = r.choice(vi[150:1500], n_co)
    e = np.zeros(0)
    d = W.Data(cx=e, cy=e, cz=e, cvz=e, csig=np.zeros((0, 4)), ox=wv["x"][k] + r.normal(0, 47, n_co),
               oy=wv["y"][k] + r.normal(0, 47, n_co), oz=wv["z"][k] + r.normal(0, 20, n_co))
    return g, d


# --- the reweighting ------------------------------------------------------------------------------

def test_tempering_identity_and_weight_sums():
    r = 149 / 79
    for n, total in ((79, 149.0), (149, 79.0)):
        g, d = _syn(n)
        _, wo = W.fixed_weights(d, g, P0["bandwidth_pc"])
        assert abs(wo.sum() - n) < 1e-9
        m = W.Model(run.setups(P0)["col3"], d, g, None, wo)
        fac = r if n == 79 else 1 / r
        mt = m.clone(w_clouds=m.w_co * fac)
        assert abs(mt.w_co.sum() - total) < 1e-9
        rng = np.random.default_rng(1)
        for th in [m.theta_of(W.k24_vector(3))] + [m.prior_draw(rng) for _ in range(10)]:
            a, b = mt.loglike(th), m.loglike(th)
            assert WC.rel_equal(a, fac * b, 1e-12)
            assert mt.logprior(th) == m.logprior(th)


def test_rel_equal_handles_infinities():
    assert WC.rel_equal(-math.inf, -math.inf, 1e-12)
    assert not WC.rel_equal(-math.inf, -1.0, 1e-12)
    assert WC.rel_equal(1.0, 1.0 + 1e-13, 1e-12) and not WC.rel_equal(1.0, 1.0 + 1e-9, 1e-12)


# --- labels and flags -----------------------------------------------------------------------------

def L(ff, fs, sff=0.01, sfs=0.01, shift=1.0, h=1.0):
    return WC.label(ff, fs, sff, sfs, shift, h)[0]


def test_label_branches_and_boundaries():
    assert L(2 / 3, 1.0) == "weight explains the shift"
    assert L(1 / 3, 0.0) == "sample explains the shift"
    assert L(0.5, 0.5) == "weight and sample both contribute"
    assert L(0.2, 0.5) == "weight and sample both contribute (path-dependent)"       # one <= 1/3, other > 1/3
    assert L(1 / 3, 0.34) == "weight and sample both contribute (path-dependent)"
    assert L(0.7, 0.5) == "weight and sample both contribute (path-dependent)"       # one >= 2/3, other < 2/3
    assert L(0.4, 0.6) == "weight and sample both contribute"


def test_flags_order_and_suppression():
    assert L(1.5, 1.4) == "weight explains the shift (overshoot: F) (overshoot: S)"
    assert L(-0.1, -0.2) == "sample explains the shift (opposite direction: F) (opposite direction: S)"
    assert L(-0.5, 1.5) == ("weight and sample both contribute (path-dependent) (overshoot: S) "
                            "(opposite direction: F)")
    assert WC.label(2.0, -1.0, 0.01, 0.01, 0.4, 1.0) == ("undetermined", "floor")          # no flags
    assert WC.label(2.0, -1.0, 0.5, 0.01, 1.0, 1.0) == ("undetermined", "sigma_f")         # no flags either
    assert WC.label(0.5, 0.5, 0.01, 0.34, 1.0, 1.0)[0] == "undetermined"
    assert WC.label(0.5, 0.5, 0.01, 0.01, -0.5, 1.0)[0] != "undetermined"                  # |shift| = 0.5 h


# --- uncertainties --------------------------------------------------------------------------------

def _rec(med, lo, hi, tau=200.0, walkers=48, steps=12000, burn=4000):
    par = {"median": med, "p16": med - lo, "p84": med + hi}
    return {"parameters": {"delta": par, "phi": par}, "chain": {"tau_max": tau, "n_walkers": walkers,
                                                                "n_steps": steps, "n_burn": burn}}


def test_sigma_formulas_on_synthetic_medians():
    par = {"median": 10.0, "p16": 8.0, "p84": 13.0}
    assert WC.half_width(par) == 2.5
    ch = {"tau_max": 100.0, "n_walkers": 10, "n_steps": 1100, "n_burn": 100}
    assert math.isclose(WC.median_se(par, ch), 1.2533 * 2.5 / math.sqrt(100.0))
    assert WC.pair_variance(0.2, 0.2, 1.0, 1.0) == pytest.approx(0.02)
    assert WC.pair_variance(0.0, 0.0, 1.0, 2.0) == pytest.approx(0.25)
    s = WC.pooled_seed_variance(2.0, (1.0, 1.0), (2.0, 1.0), (0.0, 4.0), (2.0, 4.0))
    assert s == pytest.approx(0.5 * ((1.0 / 2) * 4.0 + (4.0 / 2) * 0.25))
    lg = WC.legs(0.0, 10.0, 4.0, 7.0, 0.1, 0.2, 0.3, 0.4)
    assert lg["f_F"] == pytest.approx(0.4) and lg["f_S"] == pytest.approx(0.3)
    assert lg["sigma_fF"] == pytest.approx(math.sqrt(0.3 + 0.36 * 0.1 + 0.16 * 0.2) / 10)
    assert lg["sigma_fS"] == pytest.approx(math.sqrt(0.4 + 0.49 * 0.2 + 0.09 * 0.1) / 10)


def test_evaluate_legs_end_to_end_numbers():
    recs = {"F": _rec(600.0, 60, 60), "S": _rec(800.0, 60, 60), "W1": _rec(680.0, 50, 50),
            "W2": _rec(690.0, 50, 50), "S79a": _rec(720.0, 70, 70), "S79b": _rec(710.0, 70, 70)}
    ev = WC.evaluate_legs(recs, W.K24_TABLE2[3], P0)
    d = ev["per_parameter"]["delta"]
    assert d["f_F"] == pytest.approx((685.0 - 600.0) / 200.0)
    assert d["f_S"] == pytest.approx((800.0 - 715.0) / 200.0)
    assert ev["reading"].startswith(d["label"] + "; φ: ")


# --- record checks --------------------------------------------------------------------------------

def _good(free):
    par = {k: {"median": 2.0, "p16": 1.0, "p84": 3.0} for k in WC.T1_KEYS}
    return {"n_points": 149, "sigma_scaled_differences": {k: 0.0 for k in WC.T1_KEYS}, "parameters": par,
            "chain": {"tau_max": 200.0, "n_steps": 12000, "n_burn": 4000, "n_walkers": 48, "free": free}}


def test_record_check_failures():
    free = ["a", "b"]
    assert WC.check_record(_good(free), "x", free=free, n_points=149) == []
    bad = [("n_points", 79), ("chain", {"tau_max": 0.0, "n_steps": 12000, "n_burn": 4000, "n_walkers": 48, "free": free}),
           ("chain", {"tau_max": 200.0, "n_steps": 4000, "n_burn": 4000, "n_walkers": 48, "free": free}),
           ("chain", {"tau_max": 200.0, "n_steps": 12000, "n_burn": 4000, "n_walkers": 0, "free": free}),
           ("chain", {"tau_max": 200.0, "n_steps": 12000, "n_burn": 4000, "n_walkers": 48, "free": ["a"]}),
           ("sigma_scaled_differences", {}), ("parameters", None)]
    for k, v in bad:
        r = _good(free)
        r[k] = v
        assert WC.check_record(r, "x", free=free, n_points=149), k
    r = _good(free)
    r["sigma_scaled_differences"]["phi"] = float("inf")
    assert WC.check_record(r, "x", free=free) == ["x: sigma_scaled_differences not finite"]
    r = _good(free)
    r["parameters"]["delta"]["p84"] = float("nan")
    assert WC.check_record(r, "x", free=free)
    assert WC.check_record(None, "x") == ["x: missing"]


def test_wctl_records_missing_files_and_wrong_name(tmp_path):
    free = list(run.setups(P0)["col3"].free)
    _, _, _, probs = run.wctl_records(tmp_path / "rdiag.json", tmp_path / "rconv.json", free)
    assert len(probs) == 2
    (tmp_path / "rdiag.json").write_text(json.dumps({"part_b": {"fits": {"S": _good(free)}}}), encoding="utf-8")
    rc = {"conventions": [_good(free) | {"index": 0, "name": "L-F-R"}]}
    (tmp_path / "rconv.json").write_text(json.dumps(rc), encoding="utf-8")
    _, _, _, probs = run.wctl_records(tmp_path / "rdiag.json", tmp_path / "rconv.json", free)
    assert probs == ["rconv convention 0 is not named L-F-W"]


# --- the standalone guard -------------------------------------------------------------------------

def test_wctl_is_a_standalone_part():
    run.check_standalone(P0, {"wctl"}, True)
    run.check_standalone(P0, {"wctl", "diag"}, False)
    with pytest.raises(ValueError):
        run.check_standalone(P0, {"wctl", "diag"}, True)
    with pytest.raises(ValueError):
        run.check_standalone(P0, {"wctl", "t5"}, False)
    assert run.STANDALONE_KEYS["wctl"] == ("rwctl", "R_WCTL") and run.standalone_tag({"wctl"}) == "wctl"
    assert "wctl" not in run.PARAMS["parts"]
    assert run.PARAMS["rwctl_ratio"] == [149, 79] and len(set(run.PARAMS["rwctl_seeds"])) == 4


# --- the "wctl" path end to end on the synthetic R-DIAG world ------------------------------------

def _fake_mcmc_factory(chains):
    def fake_mcmc(model, center_vec, *, seed, n_walkers, n_steps, n_burn, store, name, **kw):
        chains[name] = seed
        r = np.random.default_rng(seed)
        th = model.theta_of(center_vec) + 0.3 * model.scales() * r.standard_normal((400, len(model.setup.free)))
        return {"samples": th, "lnp": np.zeros(400), "tau": [10.0] * th.shape[1], "tau_max": 10.0, "n_steps": n_steps,
                "n_burn": n_burn, "n_walkers": n_walkers, "thin": 10, "acceptance": 0.3, "long_enough": True,
                "free": list(model.setup.free), "rerun": False, "chain_short": False}
    return fake_mcmc


@pytest.fixture(scope="module")
def wctl_world(tmp_path_factory):
    root = tmp_path_factory.mktemp("rwctl")
    paths, rconv = TR._world(root)
    free = list(run.setups(P0)["col3"].free)
    k24 = W.K24_TABLE2[3]
    for n, v in rconv["conventions"][0]["parameters"].items():
        v.update(p16=v["median"] - k24[n][1], p84=v["median"] + k24[n][2])
    rconv["conventions"][0]["chain"] = {"n_walkers": 48, "n_steps": 12000, "n_burn": 4000, "tau_max": 200.0,
                                        "free": free, "chain_short": True}
    res = root / "results"
    res.mkdir()
    (res / "rconv.json").write_text(run._dump(rconv), encoding="utf-8")
    summary = {"status": "complete", "parts": ["t1t2"], "R_CONV": {"label": rconv["label"]}, "overall": {"reading": "x"},
               "load_check": {"passed": True}, "params": {"seed": 1}}
    (res / "summary.json").write_text(run._dump(summary), encoding="utf-8")
    chains = {}
    out = {}
    orig_ref = run.diag_formal_reference
    orig_wctl = run.wctl_run
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(run.F, "run_mcmc", _fake_mcmc_factory(chains))
        mp.setattr(run, "is_formal_run", lambda ctx: True)
        mp.setattr(run, "checkpoint_root", lambda cache, P, ctx: root / "ck")
        mp.setattr(run, "diag_formal_reference", lambda P, path: orig_ref(P, res / "rconv.json"))
        mp.setattr(run, "wctl_run", lambda *a, **k: orig_wctl(*a, rdiag_path=res / "rdiag.json",
                                                              rconv_path=res / "rconv.json", **k))
        P = dict(P0, ml_nm_maxfev=40, ml_lbfgs_maxfun=15, timing_evals=5)
        run.main_standalone(TR._Ctx(res, paths), dict(P, parts=["diag"]), {"diag"})
        chains.clear()
        n_s = json.loads((res / "rdiag.json").read_text(encoding="utf-8"))["part_b"]["fits"]["S"]["n_points"]
        P = dict(P, rwctl_ratio=[n_s, 79], rwctl_n_s=n_s)   # the synthetic S has n_s points (the real one 149)
        old = (res / "summary.json").read_text(encoding="utf-8")
        before = sorted(p.name for p in res.iterdir())
        out["bytes_before"] = {p.name: p.read_bytes() for p in res.iterdir()}
        ctx = TR._Ctx(res, paths)
        out["ret"] = run.main_standalone(ctx, dict(P, parts=["wctl"]), {"wctl"})
        out["saved"] = ctx.saved
        out["after"] = sorted(p.name for p in res.iterdir())
        # check (a) fails when the recorded lnL at v_P is wrong
        rd = json.loads((res / "rdiag.json").read_text(encoding="utf-8"))
        rd["part_a"]["vectors"]["P"]["lnL"] += 1.0
        bad = root / "bad"
        bad.mkdir()
        (bad / "rdiag.json").write_text(run._dump(rd), encoding="utf-8")
        mp.setattr(run, "wctl_run", lambda *a, **k: orig_wctl(*a, rdiag_path=bad / "rdiag.json",
                                                              rconv_path=res / "rconv.json", **k))
        (bad / "summary.json").write_text(old, encoding="utf-8")
        out["bad"] = run.main_standalone(TR._Ctx(bad, paths), dict(P, parts=["wctl"]), {"wctl"})
    out.update(res=res, old=json.loads(old), before=before, chains=chains, P=P)
    return out


def test_wctl_path_writes_only_rwctl_and_the_r_wctl_key(wctl_world):
    w = wctl_world
    assert w["saved"] == ["rwctl", "summary"]
    assert sorted(set(w["after"]) - set(w["before"])) == ["rwctl.json"]
    for name, data in w["bytes_before"].items():          # every other results file is byte-identical
        if name != "summary.json":
            assert (w["res"] / name).read_bytes() == data, name
    new = json.loads((w["res"] / "summary.json").read_text(encoding="utf-8"))
    for k, v in w["old"].items():
        assert run._dump(new[k]) == run._dump(v)
    assert list(new).index("R_WCTL") == list(new).index("overall") - 1
    rw = json.loads((w["res"] / "rwctl.json").read_text(encoding="utf-8"))
    assert rw["status"] == "evaluated", rw.get("problems")
    assert set(rw["fits"]) == {"W1", "W2", "S79a", "S79b"}
    n_s = w["P"]["rwctl_ratio"][0]
    assert abs(rw["fits"]["W1"]["weight_sum"] - n_s) < 1e-9 and abs(rw["fits"]["S79a"]["weight_sum"] - 79) < 1e-9
    assert set(rw["labels"]) == {"delta", "phi"} and new["R_WCTL"]["reading"] == rw["reading"]
    assert set(rw["halfwidth_over_prior_sigma"]) == {"F", "S", "W1", "W2", "S79a", "S79b"}
    assert (w["res"] / "rwctl.json").stat().st_size < 1024 ** 2


def test_wctl_path_chain_names_and_seeds(wctl_world):
    w = wctl_world
    assert set(w["chains"]) == {"mcmc_" + c for c in run.PARAMS["rwctl_seeds"]}
    for name, seed in w["chains"].items():
        assert seed == int(run.rng_for(w["P"]["seed"], name).integers(2 ** 31))


def test_wctl_check_a_failure_is_not_evaluable(wctl_world):
    assert wctl_world["bad"]["R_WCTL"]["status"] == "not evaluable (reweighting)"


# --- gate-1 additions -----------------------------------------------------------------------------

def test_prior_ratio_on_the_real_formal_delta():
    rc = HERE / "results" / "rconv.json"
    if not rc.exists():
        pytest.skip("rconv.json not committed")
    row = [r for r in json.loads(rc.read_text(encoding="utf-8"))["conventions"] if r["index"] == 0][0]
    ratio = WC.prior_ratio(row["parameters"], W.PRIOR_GAUSS)
    assert ratio["delta"] == pytest.approx(0.921, abs=0.001)


def test_nan_sigma_and_zero_shift_are_undetermined():
    assert WC.label(0.5, 0.5, float("nan"), 0.01, 1.0, 1.0) == ("undetermined", "sigma_f")
    assert WC.label(0.5, 0.5, 0.01, 0.01, float("nan"), 1.0) == ("undetermined", "floor")
    assert math.isnan(WC.n_eff({"tau_max": float("inf"), "n_walkers": 48, "n_steps": 10, "n_burn": 5}))
    recs = {k: _rec(700.0, 50, 50) for k in ("F", "S", "W1", "W2", "S79a", "S79b")}
    ev = WC.evaluate_legs(recs, W.K24_TABLE2[3], P0)
    d = ev["per_parameter"]["delta"]
    assert d["label"] == "undetermined" and d["label_reason"] == "floor" and math.isnan(d["f_F"])


def test_wctl_run_with_check_b_failing(tmp_path):
    g, d = _syn(79)
    _, wo = W.fixed_weights(d, g, P0["bandwidth_pc"])
    mods = {"col3": W.Model(run.setups(P0)["col3"], d, g, None, wo)}
    ctx = TR._Ctx(tmp_path, {})
    out = run.wctl_run(dict(P0), None, d, g, mods, None, {"v_P": W.k24_vector(3)}, ctx,
                       rdiag_path=tmp_path / "rdiag.json", rconv_path=tmp_path / "rconv.json")
    assert out["status"] == "not evaluable (records)" and out["problems"]


def test_check_a_catches_a_wrong_weight_scaling():
    g, d79 = _syn(79, seed=4)
    _, w79 = W.fixed_weights(d79, g, P0["bandwidth_pc"])
    m79 = W.Model(run.setups(P0)["col3"], d79, g, None, w79)
    g, dS = _syn(149, seed=5)
    _, wS = W.fixed_weights(dS, g, P0["bandwidth_pc"])
    mS = W.Model(run.setups(P0)["col3"], dS, g, None, wS)
    v = W.k24_vector(3)
    pts = [{"x": x, "y": y, "z": z, "weight": w} for x, y, z, w in zip(dS.ox, dS.oy, dS.oz, wS)]
    lnl = m79.loglike(m79.theta_of(v))
    good = run.wctl_check_a(P0, m79, m79, mS, m79.clone(w_clouds=w79 * 149 / 79), mS.clone(w_clouds=wS * 79 / 149),
                            v, lnl, pts, 149, 79)
    assert good == []
    bad = run.wctl_check_a(P0, m79, m79, mS, m79.clone(w_clouds=w79 * 2.0), mS.clone(w_clouds=wS * 79 / 149),
                           v, lnl, pts, 149, 79)
    assert any("W lnL" in p for p in bad) and any("weight sums" in p for p in bad)
    bad = run.wctl_check_a(P0, m79, m79, mS, m79.clone(w_clouds=w79 * 149 / 79), mS.clone(w_clouds=wS * 0.5),
                           v, lnl, pts, 149, 79)
    assert any("S79 lnL" in p for p in bad)


def test_walkers_that_cannot_be_placed_give_not_evaluable(monkeypatch, tmp_path):
    def boom(*a, **k):
        raise RuntimeError("could not place walkers at a finite posterior")
    monkeypatch.setattr(run, "wctl_records", lambda *a, **k: ({}, {}, {"part_a": {}, "part_b": {}}, []))
    monkeypatch.setattr(run, "wctl_check_a", lambda *a, **k: [])
    monkeypatch.setattr(run.F, "init_walkers", boom)
    g, d = _syn(79)
    _, wo = W.fixed_weights(d, g, P0["bandwidth_pc"])
    mods = {"col3": W.Model(run.setups(P0)["col3"], d, g, None, wo)}
    g2, dS = _syn(149, seed=6)
    inputs = {"samples": {"S": {"x": dS.ox, "y": dS.oy, "z": dS.oz}}}
    store = run.F.Store(tmp_path / "ck", "k", None)
    out = run.wctl_run(dict(P0), store, d, g, mods, inputs, {"v_P": W.k24_vector(3)}, TR._Ctx(tmp_path, {}))
    assert out["status"] == "not evaluable (initialisation)"

    def other(*a, **k):
        raise RuntimeError("something else")
    monkeypatch.setattr(run.F, "init_walkers", other)
    with pytest.raises(RuntimeError, match="something else"):
        run.wctl_run(dict(P0), store, d, g, mods, inputs, {"v_P": W.k24_vector(3)}, TR._Ctx(tmp_path, {}))


def test_nan_seed_variance_propagates():
    recs = {"F": _rec(600.0, 60, 60), "S": _rec(800.0, 60, 60), "W1": _rec(680.0, 50, 50),
            "W2": _rec(float("nan"), 50, 50), "S79a": _rec(720.0, 70, 70), "S79b": _rec(710.0, 70, 70)}
    d = WC.evaluate_legs(recs, W.K24_TABLE2[3], P0)["per_parameter"]["delta"]
    assert math.isnan(d["variance"]["F"]) and d["label"] == "undetermined"
