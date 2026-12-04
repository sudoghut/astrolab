"""Offline tests of T2-PC (README 4.19, T-095): the stage update and clipping, the closure test, the best stage, the
budget rule, the readings with their boundaries, the |b| cut in the mocks, the parts guard and the registered
values, and tiny t2pc runs on synthetic files (real fits once; fake fits for the stage logic, failures, the budget
rule and pause/resume) that leave every other results file byte-identical. No network; nothing is written to the
study's results/ (checked against a snapshot taken at import)."""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))


def _snapshot():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((HERE / "results").glob("*")) if p.is_file()}


RESULTS_BEFORE = _snapshot()


def _import(name):
    spec = importlib.util.spec_from_file_location(f"study012pc_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _import("model012")
PC = _import("pc012")
tcal = _import("test_t2cal012")
trun = tcal.trun

TD = [1.3909, 4.5585, 0.2285]
TOL = [0.15, 0.15, 0.02]
BOUNDS = [[0.05, 5.0], [1.5, 8.0], [0.1, 1.5]]
FIT = [[0.05, 3.0], [1.0, 8.0], [0.2, 1.5]]


# ---------------------------------------------------------------------------------------------
# stage update, closure, best stage

def test_next_input_and_clipping():
    th, raw, _ = PC.next_input(TD, [1.2, 4.9, 0.25], TD, BOUNDS)
    assert th == pytest.approx([1.3909 + 0.1909, 4.5585 - 0.3415, 0.2285 - 0.0215]) and raw == pytest.approx(th)
    # each component clipped to its generator bound; the unclipped step is returned too
    th, raw, _ = PC.next_input([4.9, 1.6, 0.12], [1.0, 5.0, 0.5], TD, BOUNDS)
    assert th == [5.0, 1.5, 0.1]
    assert raw == pytest.approx([4.9 + 1.3909 - 1.0, 1.6 + 4.5585 - 5.0, 0.12 + 0.2285 - 0.5])
    th, _, _ = PC.next_input([0.06, 7.9, 1.45], [2.0, 2.0, 0.1], TD, BOUNDS)
    assert th == [0.05, 8.0, 1.5]
    # q may go below the fit's 0.2 bound (the generator accepts it)
    th, _, _ = PC.next_input([0.2285] * 3, [0.2285, 0.2285, 0.3], [0.2285] * 3, BOUNDS)
    assert th[2] == pytest.approx(0.157)


def test_closure_test_ends_inclusive():
    assert PC.closure_ok(TD, TD, TOL)
    assert PC.closure_ok([1.3909 + 0.15, 4.5585 - 0.15, 0.2285 + 0.02], TD, [0.15 + 1e-12, 0.15 + 1e-12, 0.02 + 1e-12])
    assert PC.closure_ok([1.5, 4.6, 0.24], TD, TOL)
    assert not PC.closure_ok([1.55, 4.5585, 0.2285], TD, TOL)
    assert not PC.closure_ok([1.3909, 4.3, 0.2285], TD, TOL)
    assert not PC.closure_ok([1.3909, 4.5585, 0.2085 - 1e-6], TD, TOL)
    assert PC.closure_distance([1.3909 + 0.15, 4.5585, 0.2285 - 0.04], TD, TOL) == pytest.approx(3.0)


def test_stage_medians_and_failures():
    th = [[1.0, 4.0, 0.2], [2.0, 5.0, 0.4], None, [3.0, 6.0, float("nan")], [1.5, 4.5, 0.3]]
    med, nf = PC.stage_medians(th)
    assert nf == 2 and med == pytest.approx([1.5, 4.5, 0.3])
    assert PC.stage_medians([None, None]) == (None, 2)


def test_best_stage():
    st = [{"k": 0, "distance": 5.0}, {"k": 1, "distance": 2.0}, {"k": 2, "distance": 2.0}, {"k": 3, "distance": None}]
    assert PC.best_stage(st) == 1            # the first on a tie
    assert PC.best_stage([{"k": 0, "distance": None}]) is None


def test_stage_record():
    mocks = [{"i": i, "sigma_ii": 2.0 + 0.1 * i, "theta": [1.4, 4.5 + 0.01 * i, 0.23], "secs": 10.0, "secs_sigma": 2.0}
             for i in range(5)] + [{"i": 5, "sigma_ii": 2.2, "theta": None, "secs": 9.0, "secs_sigma": 2.0}]
    r = PC.stage_record(0, TD, mocks, TD, TOL, FIT)
    assert r["n_failed"] == 1 and r["n_mocks"] == 6 and r["closure"]
    assert r["median_theta"] == pytest.approx([1.4, 4.52, 0.23]) and r["compute_s"] == pytest.approx(59.0)
    assert r["sigma_ii"]["n"] == 6 and len(r["per_mock"]) == 6 and r["per_mock"][5]["theta"] is None
    assert r["pinned"] == [False, False, False] and r["n_at_bound"] == [0, 0, 0] and r["noise"]["n_valid"] == 5
    json.dumps(r)


def test_fit_bounds_match_model():
    assert [list(b) for b in M.BOUNDS["pow"]] == FIT


def test_pinned_step_doubles():
    # q's median at the fit bound 0.2 (within 1e-3): pinned; r_c and alpha not
    med = [1.2, 4.9, 0.2005]
    pins = PC.pinned(med, FIT)
    assert pins == [False, False, True]
    assert PC.pinned([0.05 + 0.0011, 7.9995, 1.0], FIT) == [False, True, False]
    # stage 0 (no previous step): the normal step
    th, raw, step = PC.next_input(TD, med, TD, BOUNDS, pins, None)
    assert step == pytest.approx([1.3909 - 1.2, 4.5585 - 4.9, 0.2285 - 0.2005])
    # still pinned: max(|theta_D - median|, 2 x previous step) towards theta_D, doubling stage after stage
    th2, _, step2 = PC.next_input(th, med, TD, BOUNDS, pins, step)
    assert step2[2] == pytest.approx(2 * 0.028) and step2[:2] == pytest.approx(step[:2])
    assert th2[2] == pytest.approx(th[2] + 0.056)
    th3, _, step3 = PC.next_input(th2, med, TD, BOUNDS, pins, step2)
    assert step3[2] == pytest.approx(4 * 0.028)
    # the step points towards theta_D (median at the upper bound of alpha), and a large |diff| wins over doubling
    _, _, st = PC.next_input(TD, [1.3909, 8.0, 0.2285], TD, BOUNDS, [False, True, False], [0.0, 0.1, 0.0])
    assert st[1] == pytest.approx(-(8.0 - 4.5585))
    _, _, st = PC.next_input(TD, [1.3909, 8.0, 0.2285], TD, BOUNDS, [False, True, False], [0.0, -3.0, 0.0])
    assert st[1] == pytest.approx(-6.0)
    # clipped to the generator bounds as before
    th, raw, _ = PC.next_input([1.0, 4.5, 0.12], [1.0, 4.5, 0.2], [1.0, 4.5, 0.2285], BOUNDS, [False, False, True],
                               [0.0, 0.0, -0.5])
    assert raw[2] == pytest.approx(0.12 + 1.0) and th[2] == pytest.approx(1.12)


def test_pinned_blocks_closure():
    med = [1.3909, 4.5585, 0.2005]                       # q-hat median at the fit bound 0.2
    tgt = [1.3909, 4.5585, 0.21]
    assert PC.closure_ok(med, tgt, TOL)                  # within 0.02 ...
    assert not PC.closure_ok(med, tgt, TOL, PC.pinned(med, FIT))      # ... but pinned at q = 0.2: no closure
    mocks = [{"i": i, "theta": [1.3909, 4.5585, 0.2 + 1e-4 * i], "sigma_ii": 2.0, "secs": 1.0, "converged": i != 0}
             for i in range(5)]
    r = PC.stage_record(0, tgt, mocks, tgt, TOL, FIT)
    assert r["pinned"] == [False, False, True] and not r["closure"]
    assert r["n_at_bound"] == [0, 0, 5] and r["frac_any_at_bound"] == 1.0 and r["n_not_converged"] == 1


def test_effective_tolerance():
    th = [[1.0, 4.0, 0.3], [2.0, 5.0, 0.4], [3.0, 6.0, 0.5], [1.5, 4.5, 0.35], [2.5, 5.5, 0.45]]
    nz = PC.median_noise(th, TOL)
    # medians 2.0, 5.0, 0.4; MAD 0.5, 0.5, 0.05; SE = 1.2533 x 1.4826 x MAD / sqrt(5)
    se = [1.2533 * 1.4826 * m / np.sqrt(5) for m in (0.5, 0.5, 0.05)]
    assert nz["mad"] == pytest.approx([0.5, 0.5, 0.05]) and nz["se_median"] == pytest.approx(se)
    assert nz["eff_tol"] == pytest.approx([max(0.15, 2 * se[0]), max(0.15, 2 * se[1]), max(0.02, 2 * se[2])])
    assert nz["eff_tol"][0] > 0.15
    # a median off by more than the registered 0.15 but within 2 SE closes; the best-stage distance keeps t2pc_tol
    tgt = [2.0 + 0.5, 5.0, 0.4]
    r = PC.stage_record(0, tgt, [{"i": i, "theta": t, "sigma_ii": 2.0} for i, t in enumerate(th)], tgt, TOL, FIT)
    assert r["closure"] and r["distance"] == pytest.approx(0.5 / 0.15)
    # a quiet stage: the registered tolerance
    assert PC.median_noise([[1.0, 4.0, 0.3]] * 4, TOL)["eff_tol"] == TOL


# ---------------------------------------------------------------------------------------------
# budget rule (README 4.19 'Cost and run')

def test_budget_decision():
    # 300 s per closure mock x 80 = 6.67 h, + 100 x 30 s = 0.83 h -> 7.5 h: within 10 h
    d = PC.budget_decision([300.0] * 20, [30.0] * 20, 20, 4, 100, 10, 10)
    assert d["projected_h"] == pytest.approx(7.5) and not d["reduced"] and d["n_later_stages"] == 20
    # 420 s x 80 = 9.33 h + 100 x 30 s = 0.83 h -> 10.17 h: reduced
    d = PC.budget_decision([420.0] * 20, [30.0] * 20, 20, 4, 100, 10, 10)
    assert d["projected_h"] == pytest.approx(10.1667, abs=1e-3) and d["reduced"] and d["n_later_stages"] == 10
    # exactly at the budget: not reduced ("exceeds")
    d = PC.budget_decision([405.0] * 20, [36.0] * 20, 20, 4, 100, 10, 10)
    assert d["projected_h"] == pytest.approx(10.0) and not d["reduced"]


# ---------------------------------------------------------------------------------------------
# readings (README 4.19 'Readings')

def _s(lo, hi, n=100):
    return {"n": n, "median": 0.5 * (lo + hi), "p2_5": lo, "p97_5": hi}


def test_reading_strings():
    assert PC.closure_reading(2, 2) == "reached at stage 2"
    assert PC.closure_reading(None, 1) == "not reached (best stage 1)"
    assert PC.READ_REPRO == "reproduces the data's σ̂ (|b| ≥ 5°)"
    assert (PC.READ_BELOW, PC.READ_ABOVE) == ("σ̂ below the data", "σ̂ above the data")
    assert PC.OVERALL_1 == ("a closure-matched power law reproduces the data's σ̂ and observables at |b| ≥ 5°: T2-CAL's "
                            "σ beyond its grid reflects the Gaussian model family")
    assert PC.OVERALL_2 == "a closure-matched power law reproduces σ̂ but not the observables"
    assert PC.OVERALL_3 == "a closure-matched power law does not reproduce the data's σ̂ (|b| ≥ 5°)"
    assert PC.OVERALL_4 == "undetermined (closure not reached)"


def test_sigma_reading_boundaries():
    assert PC.sigma_reading(_s(2.6, 2.8), 2.695) == PC.READ_REPRO
    assert PC.sigma_reading(_s(2.695, 2.8), 2.695) == PC.READ_REPRO      # ends inclusive
    assert PC.sigma_reading(_s(2.5, 2.695), 2.695) == PC.READ_REPRO
    assert PC.sigma_reading(_s(2.2, 2.6949), 2.695) == PC.READ_BELOW
    assert PC.sigma_reading(_s(2.6951, 2.9), 2.695) == PC.READ_ABOVE
    assert PC.sigma_reading({"n": 0}, 2.695).startswith("not evaluable")


def test_overall_reading_order():
    R, B, A = PC.READ_REPRO, PC.READ_BELOW, PC.READ_ABOVE
    est, mar, bad = "realism established", "marginal", "realism not established"
    assert PC.overall_reading(True, R, est) == PC.OVERALL_1
    assert PC.overall_reading(True, R, mar) == PC.OVERALL_1
    assert PC.overall_reading(True, R, bad) == PC.OVERALL_2
    assert PC.overall_reading(True, B, est) == PC.OVERALL_3
    assert PC.overall_reading(True, A, bad) == PC.OVERALL_3
    # closure not reached wins over everything else
    for s in (R, B, A):
        for c in (est, bad):
            assert PC.overall_reading(False, s, c) == PC.OVERALL_4


# ---------------------------------------------------------------------------------------------
# the |b| cut in the mocks

def _lf_errs():
    rng = np.random.default_rng(7)
    n = 2000
    dd = rng.uniform(2, 4, n)
    mg = rng.uniform(-3.5, -1.0, n)
    c = rng.uniform(1.2, 2.0, n)
    g = mg + 5 * np.log10(dd * 100)
    lf = M.LFSample(g, c, g + 0.45 * c, 1 / dd - 0.02, rng.uniform(5, 30, n))
    errs = M.ErrSampler(rng.uniform(8, 16, 5000), rng.uniform(0.01, 0.04, 5000))
    return lf, errs


def test_mocks_keep_only_b_ge_bmin():
    run = _import("run")
    lf, errs = _lf_errs()
    mi = {"lf": lf, "errs": errs, "ext": (0.3, 5.0), "declared": {}}
    P = dict(run.PARAMS)
    for theta in (TD, [1.0, 3.4, 0.1], [0.3, 6.0, 1.0]):
        s1 = run.t2pc_gen(P, mi, "t2pc_test_0", 300, theta)()
        s2 = run.t2pc_gen(P, mi, "t2pc_test_0", 300, theta)()
        assert s1["l"].size == 300 and np.all(np.abs(s1["b"]) >= 5.0) and np.all(np.abs(s1["b"]) < 30.0)
        assert np.array_equal(s1["plx"], s2["plx"])                       # deterministic stream
    # the full footprint without the cut does give |b| < 5 stars for a flattened power law
    s0 = M.simulate(np.random.default_rng(1), 300, sigma=None, q=None, lf=lf, ext=(0.3, 5.0), errs=errs,
                    pos=lambda rng, n: M.draw_positions_pow(rng, n, *TD, 8.2, 170.0))
    assert np.any(np.abs(s0["b"]) < 5.0)


def test_mmax_covers_every_accepted_star_down_to_the_lowest_input_q():
    """|b| < 30 and d < 30 kpc: |z| <= 15 kpc and the cylindrical radius <= R0 + 30 kpc, so m <= sqrt((R0 + 30)^2 +
    (15 / q)^2); at the lowest generator q (0.1) that is 155 kpc, within the registered 170 kpc."""
    P = _import("run").PARAMS
    qmin = P["t2pc_in_bounds"][2][0]
    assert np.hypot(P["R0_kpc"] + 30.0, 15.0 / qmin) <= P["t2pow_mmax_kpc"]


# ---------------------------------------------------------------------------------------------
# parts guard and registered values

def test_t2pc_registered_values_and_guard(tmp_path, monkeypatch):
    run = _import("run")
    for k, v in run.T2PC_REGISTERED.items():
        assert run.PARAMS[k] == v, k
    assert set(k for k in run.PARAMS if k.startswith("t2pc_")) <= set(run.T2PC_REGISTERED)
    P = dict(run.PARAMS)
    run.check_t2pc_params(P)
    for bad in ({"t2pc_bmin_deg": 3}, {"t2pc_n_stage": 10}, {"t2pc_n_stage_reduced": 5}, {"t2pc_max_stages": 5},
                {"t2pc_tol": [0.2, 0.15, 0.02]}, {"t2pc_in_bounds": [[0.05, 3.0], [1.5, 8.0], [0.1, 1.5]]},
                {"t2pc_n_final": 50}, {"t2pc_n_ppc": 3}, {"t2pc_max_fail": 5}, {"t2pc_budget_h": 20},
                {"t2pow_lf_mh_max": -1.0}, {"t2pow_mmax_kpc": 40}, {"t2cal_ks_good": 0.06}, {"t2cal_ext": [3.5, 2.5]},
                {"t2b_starts": 2}, {"grid_nodes": 100}, {"t2_mh_range": [-99.0, -1.0]}, {"first_download": True}):
        with pytest.raises(ValueError, match="README 4.19"):
            run.check_t2pc_params(dict(P, **bad))
    formal = trun._formal(run, tmp_path, monkeypatch)
    for parts in (["t1", "t2pc"], ["t2pc", "t2pow"]):
        monkeypatch.setitem(run.PARAMS, "parts", parts)
        with pytest.raises(ValueError, match="runs alone"):
            run.main(formal)
    monkeypatch.setitem(run.PARAMS, "parts", ["t2pc"])
    monkeypatch.setitem(run.PARAMS, "t2pc_n_stage", 3)
    with pytest.raises(ValueError, match="README 4.19"):
        run.main(formal)
    assert not (tmp_path / "results").exists()
    monkeypatch.setitem(run.PARAMS, "t2pc_n_stage", 20)
    monkeypatch.setattr(run, "main_t2pc", lambda ctx, P: {"reached": "main_t2pc", "parts": P["parts"]})
    assert run.main(formal) == {"reached": "main_t2pc", "parts": ["t2pc"]}


def test_t2pc_keys_not_compared_with_t2_record():
    run = _import("run")
    assert "t2pc_" in run.LATER_PREFIXES
    assert all(k.startswith(run.LATER_PREFIXES) for k in run.PARAMS if k.startswith("t2pc_"))


def test_committed_t2_record_gives_the_registered_inputs():
    """Read-only: the committed t2.json passes t2pc_records with the committed PARAMS and carries README 4.19's
    numbers (n = 29,995; sigma-hat (ii) 2.6950 kpc; theta_D = (1.3909, 4.5585, 0.2285))."""
    run = _import("run")
    rec = run.t2pc_records(None, dict(run.PARAMS))
    assert rec["t2b_n"] == 29995 and rec["t2b_sigma_sph"] == pytest.approx(2.6950, abs=5e-5)
    assert rec["t2b_pow_theta"] == pytest.approx(TD, abs=5e-5)
    assert rec["ext"] == [3.6, 2.5]


# ---------------------------------------------------------------------------------------------
# tiny runs on synthetic files

TINY = {"parts": ["t2pc"], "t2pc_n_stage": 3, "t2pc_n_stage_reduced": 2, "t2pc_max_stages": 2, "t2pc_n_final": 3,
        "t2pc_n_ppc": 1, "t2pc_max_fail": 1, "t2cal_ext": [0.3, 5.0], "grid_nodes": 60, "t2b_starts": 2}
SYN_THETA = [1.39, 4.56, 0.4]


def _setup(tmp_path, monkeypatch, **kw):
    run, ctx, before = tcal._setup_t2cal(tmp_path, monkeypatch, **(TINY | kw))
    monkeypatch.setattr(run, "T2PC_ALLOW_LF_FALLBACK", True)      # the tiny sample has too few metal-poor LF stars
    rec = Path(run.t2_record_path())
    assert rec.resolve().parent != (HERE / "results").resolve(), "never write the committed t2.json"
    # the synthetic t2.json gets the data's own T2b record (the baseline check then passes)
    P = dict(run.PARAMS)
    mh, _, _, _ = run.load_and_check(run.fetch_files(ctx, dict(P, first_download=False)), P, ctx)
    arr = run.t2_arrays(mh, *P["t2_mh_range"])
    m5 = np.abs(arr["b"]) >= P["t2b_bmin_deg"]
    lik = run.lik_from(arr, "ii", P, int(P["grid_nodes"]), mask=m5)
    t2 = json.loads(rec.read_text(encoding="utf-8"))
    t2["t2b"]["data"] |= {"n": int(m5.sum()), "sph": {"sigma": M.fit_sigma(lik)["sigma"]},
                          "pow": {"theta": SYN_THETA, "lnl": lik.lnl("pow", SYN_THETA)}}
    rec.write_text(json.dumps(t2), encoding="utf-8")
    for name in ("t2cal", "t2pow"):
        p = ctx.results / f"{name}.json"
        p.write_text(json.dumps({"formal": name}), encoding="utf-8")
        before[name] = p.read_bytes()
    return run, ctx, before


def _res(ctx):
    return json.loads((ctx.results / "t2pc.json").read_text(encoding="utf-8"))


def _no_checkpoints(tmp_path):
    root = tmp_path / "cache" / "s012_t2pc_mocks"
    return not any(p.is_file() for p in root.rglob("*.pkl"))


def test_t2pc_tiny_run_real_fits_writes_only_t2pc(tmp_path, monkeypatch):
    run, ctx, before = _setup(tmp_path, monkeypatch, t2pc_tol=[100.0, 100.0, 100.0])
    out = run.main(ctx)
    assert out["status"] == "evaluated", out
    assert ctx.record_suffix == "_t2pc" and ctx.saved == ["t2pc"]
    tcal._unchanged(ctx, before)
    assert (ctx.results / "t2pc.json").stat().st_size < 1024 ** 2
    res = _res(ctx)
    assert res["baseline"]["passed"] and abs(res["baseline"]["sigma_shift_kpc"]) <= 1e-12
    assert res["baseline"]["lnl_rel_diff"] <= 1e-12
    st = res["stages"]
    # huge tolerances: closure at stage 0 unless a median is pinned at a fit bound (gate 1), as the tiny sample's
    # r_c often is
    assert st[0]["theta_in"] == SYN_THETA
    for s_ in st:
        assert s_["closure"] == (not any(s_["pinned"]))
    assert st[0]["n_mocks"] == 3 and all(len(m["theta"]) == 3 for m in st[0]["per_mock"])
    assert res["closure"]["reading"] in ("reached at stage 0", "reached at stage 1", "not reached (best stage 0)",
                                         "not reached (best stage 1)")
    assert res["final"]["n_mocks"] == 3 and res["final"]["sigma_ii"]["n"] == 3 and res["final"]["n_ppc"] == 1
    assert res["final"]["ppc"]["judged"] == ["plx", "g", "bp_rp", "abs_b"]
    assert set(res["final"]["ppc"]["bin_medians_mocks"]) == {"5-10", "10-20", "20-30"}
    assert res["reading"] in (PC.OVERALL_1, PC.OVERALL_2, PC.OVERALL_3, PC.OVERALL_4)
    assert res["readings"]["sigma"] in (PC.READ_REPRO, PC.READ_BELOW, PC.READ_ABOVE)
    assert res["footprint_control"]["t2pow_p2_median_sigma_ii"] == 2.057
    assert res["budget"]["n_later_stages"] in (3, 2) and res["compute_hours"] >= 0
    assert res["params"]["parts"] == ["t2pc"]
    assert _no_checkpoints(tmp_path)


def _fake_mock(run, monkeypatch, fail=(), secs=1.0, secs_sigma=0.5, calls=None):
    """Deterministic fake fits: theta-hat = (r_c + 0.3, alpha - 0.2, 0.8 q), sigma-hat (ii) = 2.0 + 0.1 q_in;
    the stream names in `fail` give a failed power-law fit."""
    def t2pc_mock(P, mi, k, name, n_target, theta, pow_fit):
        def go():
            if calls is not None:
                calls.append(name)
            rc, a, q = theta
            out = {"sigma_ii": 2.0 + 0.1 * q, "secs": secs, "secs_sigma": secs_sigma, "theta_in": list(theta)}
            if pow_fit:
                out["theta"] = None if name in fail else [rc + 0.3, a - 0.2, 0.8 * q]
            return out
        return go
    monkeypatch.setattr(run, "t2pc_mock", t2pc_mock)


def test_t2pc_stage_logic_closure_at_stage_1(tmp_path, monkeypatch):
    run, ctx, before = _setup(tmp_path, monkeypatch, t2pc_max_stages=4)
    _fake_mock(run, monkeypatch)
    out = run.main(ctx)
    res = _res(ctx)
    assert out["status"] == "evaluated" and ctx.saved == ["t2pc"]
    tcal._unchanged(ctx, before)
    st = res["stages"]
    q0 = SYN_THETA[2]
    assert st[0]["median_theta"] == pytest.approx([SYN_THETA[0] + 0.3, SYN_THETA[1] - 0.2, 0.8 * q0])
    assert not st[0]["closure"]
    th1 = [SYN_THETA[0] - 0.3, SYN_THETA[1] + 0.2, 1.2 * q0]
    assert st[0]["next_input"] == pytest.approx(th1) and st[1]["theta_in"] == pytest.approx(th1)
    # stage 1: r_c and alpha exact, q-hat = 0.96 q0, within 0.02 of q0 = 0.4 (0.016)
    assert st[1]["closure"] and len(st) == 2
    assert {k_: res["closure"][k_] for k_ in ("reached", "stage", "best_stage", "reading")} == {"reached": True, "stage": 1, "best_stage": 1, "reading": "reached at stage 1"}
    assert res["final"]["theta_in"] == pytest.approx(th1) and res["final"]["stage"] == 1
    assert [r_["k"] for r_ in res["stage_table"]] == [0, 1]
    assert res["stage_table"][1]["median_sigma_ii"] == pytest.approx(2.0 + 0.1 * th1[2])
    assert res["closure"]["closure_stage_frac_any_at_bound"] == 0.0 and len(res["closure"]["per_stage"]) == 2
    assert res["footprint_control"]["stage0_median_sigma_ii"] == pytest.approx(2.0 + 0.1 * q0)
    assert _no_checkpoints(tmp_path)


def test_t2pc_closure_not_reached_best_stage_and_reading_4(tmp_path, monkeypatch):
    run, ctx, before = _setup(tmp_path, monkeypatch, t2pc_max_stages=3, t2pc_tol=[1e-6, 1e-6, 1e-6])
    _fake_mock(run, monkeypatch)
    run.main(ctx)
    res = _res(ctx)
    st = res["stages"]
    assert len(st) == 3 and not any(s["closure"] for s in st) and "next_input" not in st[2]
    d = [s["distance"] for s in st]
    best = int(np.argmin(d))
    assert res["closure"]["reached"] is False and res["closure"]["best_stage"] == best
    assert res["closure"]["reading"] == f"not reached (best stage {best})"
    assert res["final"]["theta_in"] == pytest.approx(st[best]["theta_in"])
    assert res["reading"] == PC.OVERALL_4
    tcal._unchanged(ctx, before)


def test_t2pc_failed_fits_not_evaluable(tmp_path, monkeypatch):
    run, ctx, before = _setup(tmp_path, monkeypatch)
    calls = []
    _fake_mock(run, monkeypatch, fail={"t2pc_0_0", "t2pc_0_2"}, calls=calls)      # 2 > t2pc_max_fail = 1
    out = run.main(ctx)
    res = _res(ctx)
    assert out["status"] == "not evaluable (fits)" and res["reading"] == "not evaluable (fits)"
    assert res["stages"][0]["n_failed"] == 2 and "final" not in res
    assert not any(c.startswith("t2pc_final") for c in calls)
    tcal._unchanged(ctx, before)
    # one failure is within the limit; the failed mock is left out of the medians
    (tmp_path / "b").mkdir()
    run, ctx, before = _setup(tmp_path / "b", monkeypatch, t2pc_tol=[100.0] * 3)
    _fake_mock(run, monkeypatch, fail={"t2pc_0_1"})
    assert run.main(ctx)["status"] == "evaluated"
    assert _res(ctx)["stages"][0]["n_failed"] == 1


def test_t2pc_budget_rule_reduces_later_stages(tmp_path, monkeypatch):
    # TINY: 3 closure mocks per stage, 2 stages, 3 final mocks; 7200 s per closure mock x 6 = 12 h > 10 h
    run, ctx, before = _setup(tmp_path, monkeypatch, t2pc_tol=[1e-6] * 3)
    calls = []
    _fake_mock(run, monkeypatch, secs=7200.0, secs_sigma=10.0, calls=calls)
    run.main(ctx)
    res = _res(ctx)
    assert res["budget"]["reduced"] and res["budget"]["projected_h"] == pytest.approx(12.0 + 30.0 / 3600)
    assert [s["n_mocks"] for s in res["stages"]] == [3, 2]
    # within the budget every stage keeps its size
    (tmp_path / "b").mkdir()
    run, ctx, before = _setup(tmp_path / "b", monkeypatch, t2pc_tol=[1e-6] * 3)
    _fake_mock(run, monkeypatch, secs=60.0)
    run.main(ctx)
    assert [s["n_mocks"] for s in _res(ctx)["stages"]] == [3, 3] and not _res(ctx)["budget"]["reduced"]


def test_t2pc_generation_failures_count(tmp_path, monkeypatch):
    run, ctx, before = _setup(tmp_path, monkeypatch, t2pc_tol=[100.0] * 3)
    real = run.t2pc_gen
    bad = {"t2pc_0_1"}

    def gen(P, mi, name, n_target, theta):
        if name in bad:
            def g():
                raise RuntimeError("mock acceptance too low")
            return g
        return real(P, mi, name, n_target, theta)
    monkeypatch.setattr(run, "t2pc_gen", gen)
    assert run.main(ctx)["status"] == "evaluated"          # one failed generation of 3: within t2pc_max_fail = 1
    res = _res(ctx)
    assert res["stages"][0]["n_failed"] == 1 and res["stages"][0]["n_generation_failed"] == 1
    assert res["stages"][0]["per_mock"][1]["generation_failed"] is True
    # two in a stage: not evaluable (fits); no final mock
    bad.update({"t2pc_0_2"})
    assert run.main(ctx)["status"] == "not evaluable (fits)"
    # two in the final set: not evaluable (generation); one: the final set has the rest
    bad.clear()
    bad.update({"t2pc_final_0", "t2pc_final_2"})
    assert run.main(ctx)["status"] == "not evaluable (generation)"
    bad.discard("t2pc_final_2")
    assert run.main(ctx)["status"] == "evaluated"
    res = _res(ctx)
    assert res["final"]["n_generation_failed"] == 1 and res["final"]["sigma_ii"]["n"] == 2 and res["final"]["n_ppc"] == 1
    # any other exception propagates
    monkeypatch.setattr(run, "t2pc_gen", lambda *a, **k: (lambda: (_ for _ in ()).throw(RuntimeError("other"))))
    with pytest.raises(RuntimeError, match="other"):
        run.main(ctx)
    tcal._unchanged(ctx, before)


def test_t2pc_baseline_failure_runs_no_mock(tmp_path, monkeypatch):
    run, ctx, before = _setup(tmp_path, monkeypatch)
    calls = []
    _fake_mock(run, monkeypatch, calls=calls)
    rec = Path(run.t2_record_path())
    t2 = json.loads(rec.read_text(encoding="utf-8"))
    s0 = t2["t2b"]["data"]["sph"]["sigma"]
    for change, ok in (({"sph": {"sigma": s0 + 1.5e-3}}, False), ({"sph": {"sigma": s0 + 0.9e-3}}, True),
                       ({"pow": {"theta": SYN_THETA, "lnl": t2["t2b"]["data"]["pow"]["lnl"] * (1 + 2e-6)}}, False),
                       ({"n": t2["t2b"]["data"]["n"] + 1}, False)):
        calls.clear()
        t2b = json.loads(json.dumps(t2))
        t2b["t2b"]["data"] |= change
        rec.write_text(json.dumps(t2b), encoding="utf-8")
        out = run.main(ctx)
        if ok:
            assert out["status"] == "evaluated" and calls
        else:
            assert out["status"] == "not evaluable (baseline)" and calls == []
            res = _res(ctx)
            assert res["baseline"]["passed"] is False and "stages" not in res
    tcal._unchanged(ctx, before)


def test_t2pc_pause_and_resume(tmp_path, monkeypatch):
    run, ctx, before = _setup(tmp_path, monkeypatch, stop_after_hours=1e-9, t2pc_tol=[1e-6] * 3)
    calls = []
    real = run.PC.budget_decision
    monkeypatch.setattr(run.PC, "budget_decision", lambda *a, **k: calls.append(1) or real(*a, **k))
    _fake_mock(run, monkeypatch)
    for _ in range(100):
        out = run.main(ctx)
        if out["status"] != "paused":
            break
        assert _res(ctx)["status"] == "paused"
    assert out["status"] == "evaluated" and len(calls) == 1        # the budget decision persisted across pauses
    paused = _res(ctx)
    # the same result as an uninterrupted run
    (tmp_path / "b").mkdir()
    run2, ctx2, _ = _setup(tmp_path / "b", monkeypatch, t2pc_tol=[1e-6] * 3)
    _fake_mock(run2, monkeypatch)
    run2.main(ctx2)
    full = _res(ctx2)
    for key in ("stages", "closure", "final", "readings", "reading"):
        assert paused[key] == full[key], key
    tcal._unchanged(ctx, before)


def test_t2pc_missing_record_and_unexpected_exception(tmp_path, monkeypatch):
    run, ctx, before = _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(run, "t2_record_path", lambda: tmp_path / "missing.json")
    out = run.main(ctx)
    assert out["status"] == "not evaluable" and "t2.json missing" in out["reason"] and ctx.saved == ["t2pc"]
    (tmp_path / "b").mkdir()
    run, ctx, before = _setup(tmp_path / "b", monkeypatch)

    def boom(*a, **k):
        raise RuntimeError("unexpected")
    monkeypatch.setattr(run, "run_t2pc", boom)
    with pytest.raises(RuntimeError):
        run.main(ctx)
    assert ctx.saved == [] and not (ctx.results / "t2pc.json").exists()
    tcal._unchanged(ctx, before)


def test_t2pc_restricted_lf_fallback_stops(tmp_path, monkeypatch):
    run, ctx, before = _setup(tmp_path, monkeypatch)
    monkeypatch.setattr(run, "T2PC_ALLOW_LF_FALLBACK", False)
    out = run.main(ctx)
    assert out["status"] == "not evaluable" and "fell back" in out["reason"]


def test_zz_study_results_untouched():
    """Runs last in this module: no T2-PC test wrote into the study's results/ folder."""
    assert _snapshot() == RESULTS_BEFORE
