"""Offline tests of T2-POW (README 4.18, T-076): the power-law position sampler (distribution of m, axis
ratio), simulate's position hook (no change when unused), the readings with their boundaries, the σ_q rule
(inside the grid, extrapolated, no root), T2-CAL's compute_hours sum, the parts guard and dispatch, and a tiny
t2pow run on synthetic files that leaves every other results file byte-identical. No network."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest
from scipy.integrate import quad

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))


def _import(name):
    spec = importlib.util.spec_from_file_location(f"study012p_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


M = _import("model012")
PW = _import("pow012")
tcal = _import("test_t2cal012")
trun = tcal.trun

RC, ALPHA, QP, R0 = 1.391, 4.559, 0.2285, 8.2


def _gc(l, b, d, q):
    lr, br = np.radians(l), np.radians(b)
    x = d * np.cos(br) * np.cos(lr) - R0
    y = d * np.cos(br) * np.sin(lr)
    z = d * np.sin(br)
    return x, y, z, np.sqrt(x * x + y * y + (z / q) ** 2)


# ---------------------------------------------------------------------------------------------
# sampler

def test_power_law_m_distribution_matches_analytic_cdf():
    l, b, d = M.draw_positions_pow(np.random.default_rng(1), 200_000, RC, ALPHA, QP, R0, 40.0)
    _, _, _, m = _gc(l, b, d, QP)
    assert m.max() <= 40.0 + 1e-9
    p = lambda r: r * r * (r * r + RC * RC) ** (-ALPHA / 2.0)
    norm = quad(p, 0.0, 40.0, limit=200)[0]
    for r in (0.5, 1.0, 2.0, 3.0, 5.0, 10.0, 20.0):
        F = quad(p, 0.0, r, limit=200)[0] / norm
        assert np.mean(m <= r) == pytest.approx(F, abs=0.004), r
    # the grid CDF itself
    mg, cdf = M.pow_m_cdf(RC, ALPHA, 40.0)
    assert cdf[0] == 0.0 and cdf[-1] == 1.0 and np.all(np.diff(cdf) >= 0)
    assert np.interp(2.0, mg, cdf) == pytest.approx(quad(p, 0.0, 2.0)[0] / norm, abs=1e-6)


def test_power_law_axis_ratio_and_isotropy():
    l, b, d = M.draw_positions_pow(np.random.default_rng(2), 200_000, RC, ALPHA, QP, R0, 40.0)
    x, y, z, _ = _gc(l, b, d, QP)
    # isotropic direction, z scaled by q: the median |z| / median |x| is q, |y| and |x| alike
    assert np.median(np.abs(z)) / np.median(np.abs(x)) == pytest.approx(QP, rel=0.02)
    assert np.median(np.abs(y)) / np.median(np.abs(x)) == pytest.approx(1.0, rel=0.02)
    assert abs(np.mean(x)) < 0.02 and abs(np.mean(y)) < 0.02 and abs(np.mean(z)) < 0.01
    # the Centre is at l = 0, b = 0 at d = R0
    assert np.all((l > -180.0) & (l <= 180.0))


def test_mmax_truncates():
    l, b, d = M.draw_positions_pow(np.random.default_rng(3), 50_000, RC, ALPHA, 1.0, R0, 3.0)
    assert _gc(l, b, d, 1.0)[3].max() <= 3.0 + 1e-9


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


def test_simulate_without_pos_is_unchanged():
    lf, errs = _lf_errs()
    kw = dict(sigma=2.7, q=0.7, lf=lf, ext=(0.3, 5.0), errs=errs, R0=R0, bmin=0.0, completeness=True)
    a = M.simulate(np.random.default_rng(11), 500, **kw)
    b = M.simulate(np.random.default_rng(11), 500, **kw, pos=None)
    c = M.simulate(np.random.default_rng(11), 500, **kw, pos=lambda rng, n: M.draw_positions(rng, n, 2.7, 0.7, R0))
    for k in ("l", "b", "plx", "err", "g", "bp_rp", "bp"):
        assert np.array_equal(a[k], b[k]) and np.array_equal(a[k], c[k]), k
    assert a["drawn"] == b["drawn"] == c["drawn"]


def test_simulate_with_power_law_positions():
    lf, errs = _lf_errs()
    pos = lambda rng, n: M.draw_positions_pow(rng, n, RC, ALPHA, QP, R0, 40.0)
    s = M.simulate(np.random.default_rng(12), 400, sigma=None, q=None, lf=lf, ext=(0.3, 5.0), errs=errs, R0=R0,
                   pos=pos)
    assert s["l"].size == 400 and np.all(np.abs(s["l"]) < 30) and np.all(np.abs(s["b"]) < 30)


# ---------------------------------------------------------------------------------------------
# readings

def _s(lo, hi, n=100):
    return {"n": n, "median": 0.5 * (lo + hi), "p2_5": lo, "p97_5": hi}


def test_arm_reading_boundaries():
    assert PW.arm_reading(_s(2.6, 2.8), 2.713) == PW.READ_REPRO
    assert PW.arm_reading(_s(2.713, 2.8), 2.713) == PW.READ_REPRO          # ends inclusive
    assert PW.arm_reading(_s(2.6, 2.713), 2.713) == PW.READ_REPRO
    assert PW.arm_reading(_s(2.7131, 2.9), 2.713) == PW.READ_ABOVE
    assert PW.arm_reading(_s(2.2, 2.7129), 2.713) == PW.READ_BELOW
    assert PW.arm_reading({"n": 0}, 2.713).startswith("not evaluable")
    assert PW.READ_REPRO == "reproduces the data's σ̂"
    assert PW.READ_ABOVE == "σ̂ above the data" and PW.READ_BELOW == "σ̂ below the data"


def test_overall_reading_order():
    R, A, B = PW.READ_REPRO, PW.READ_ABOVE, PW.READ_BELOW
    est, mar, bad = "realism established", "marginal", "realism not established"
    o1 = ("a power law like T2b's reproduces the data's σ̂ and observables: T2-CAL's σ > 3.6 kpc reflects the "
          "Gaussian model family")
    o2 = "a power law reproduces σ̂ but not the observables (mock realism not established)"
    o3 = "a power law like T2b's does not reproduce the data's σ̂"
    assert (PW.OVERALL_1, PW.OVERALL_2, PW.OVERALL_3) == (o1, o2, o3)
    assert PW.overall_reading({"P1": R, "P2": B, "G2": R}, {"P1": est, "P2": bad, "G2": est}) == o1
    assert PW.overall_reading({"P1": B, "P2": R}, {"P1": est, "P2": mar}) == o1
    # P1 established but does not reproduce; P2 reproduces with a failed PPC -> 2
    assert PW.overall_reading({"P1": A, "P2": R}, {"P1": est, "P2": bad}) == o2
    assert PW.overall_reading({"P1": R, "P2": R}, {"P1": bad, "P2": bad}) == o2
    # G2 never counts
    assert PW.overall_reading({"P1": A, "P2": B, "G2": R}, {"P1": est, "P2": est, "G2": est}) == o3
    assert PW.overall_reading({"P1": "not evaluable (empty set)", "P2": B}, {}).startswith("not evaluable")


# ---------------------------------------------------------------------------------------------
# the σ_q rule

def test_sigma_q_rule_constant_ratio():
    grid = [2.7, 3.0, 3.3, 3.6]
    r = PW.sigma_q_rule(grid, [0.8 * g for g in grid], 2.6)
    assert r["value"] == pytest.approx(2.6 / 0.8, abs=1e-8) and r["extrapolated"] is False
    r = PW.sigma_q_rule(grid, [0.8 * g for g in grid], 3.2)        # beyond the grid: rho stays 0.8
    assert r["value"] == pytest.approx(4.0, abs=1e-8) and r["extrapolated"] is True


def test_sigma_q_rule_linear_extrapolation():
    grid = [3.0, 2.7, 3.3, 3.6]                                    # order does not matter
    rho = lambda s: 0.9 - 0.05 * (s - 2.7)                         # linear: extrapolation is exact
    r = PW.sigma_q_rule(grid, [g * rho(g) for g in grid], 3.2)
    s = r["value"]
    assert s > 3.6 and r["extrapolated"]
    assert s * rho(s) == pytest.approx(3.2, abs=1e-8)
    # kinked: only the last two points set the slope beyond the grid
    med = [2.7 * 0.8, 3.0 * 0.79, 3.3 * 0.78, 3.6 * 0.76]
    r = PW.sigma_q_rule([2.7, 3.0, 3.3, 3.6], med, 2.9)
    s = r["value"]
    assert s > 3.6 and s * (0.76 + (0.76 - 0.78) / 0.3 * (s - 3.6)) == pytest.approx(2.9, abs=1e-8)


def test_sigma_q_rule_no_root_on_t2cal_numbers():
    # T2-CAL's recorded Part A medians (README 4.18 'Seen before'): sigma rho(sigma) peaks near 3.06 kpc,
    # below the flattened sigma-hat 3.735 kpc
    r = PW.sigma_q_rule([2.7, 3.0, 3.3, 3.6], [2.2088, 2.3588, 2.4950, 2.6228], 3.735)
    assert r["value"] is None and r["n_roots"] == 0
    assert r["max_sigma_rho"] == pytest.approx(3.055, abs=0.002) and "never reaches" in r["reason"]


def test_sigma_q_rule_rejects_bad_grid():
    with pytest.raises(ValueError):
        PW.sigma_q_rule([2.7], [2.2], 3.0)
    with pytest.raises(ValueError):
        PW.sigma_q_rule([2.7, 3.0], [2.2, float("nan")], 3.0)


def test_arm_summary_counts_bounds():
    s = PW.arm_summary([0.52, 2.0, 2.1, 9.99, float("nan")], (0.5, 10.0))
    assert s["n"] == 4 and s["n_at_bound"] == 2


# ---------------------------------------------------------------------------------------------
# README 4.18 (3): T2-CAL's compute_hours sums every mock set

def test_t2cal_compute_hours_sums_every_set(tmp_path, monkeypatch):
    run, ctx, before = tcal._run_fake(tmp_path, monkeypatch, **tcal.PPC_OFF)
    fa, fb = run.t2cal_fit_a, run.t2cal_fit_b

    def slow(f):
        def wrap(*a, **k):
            g = f(*a, **k)
            return lambda: g() | {"secs": 360.0}
        return wrap
    monkeypatch.setattr(run, "t2cal_fit_a", slow(fa))
    monkeypatch.setattr(run, "t2cal_fit_b", slow(fb))
    run.main(ctx)
    res = tcal._res(ctx)
    # TINY: Part A 3 x 2 + closure 2 + Part B 3 x 2 + closure 2 + completeness 2 x 2 = 20 mocks x 360 s = 2 h
    # (the first Part B mocks are part of the grid set, not counted twice); the fake PPCs add milliseconds
    assert set(res["completeness_arm"]["sets"]) == {"1", "0.7"} and "closure" in res["part_b"]
    assert res["compute_hours"] == pytest.approx(2.0, abs=0.002)
    tcal._unchanged(ctx, before)


# ---------------------------------------------------------------------------------------------
# guard, dispatch and a tiny run

def test_t2pow_parts_guard_and_dispatch(tmp_path, monkeypatch):
    run = _import("run")
    for k, v in run.T2POW_REGISTERED.items():
        assert run.PARAMS[k] == v
    P = dict(run.PARAMS)
    run.check_t2pow_params(P)
    for bad in ({"t2pow_n": 50}, {"t2pow_n_ppc": 3}, {"t2pow_pow": [1.4, 4.559, 0.2285]}, {"t2pow_mmax_kpc": 30},
                {"t2pow_lf_mh_max": -1.0}, {"t2pow_g2_sigma": 3.0}, {"t2pow_err_scale": [1.1]},
                {"t2pow_zp": [0.0]}, {"t2cal_ks_good": 0.06}, {"t2cal_ext": [3.5, 2.5]}, {"grid_nodes": 100},
                {"first_download": True}):
        with pytest.raises(ValueError, match="README 4.18"):
            run.check_t2pow_params(dict(P, **bad))
    formal = trun._formal(run, tmp_path, monkeypatch)
    monkeypatch.setitem(run.PARAMS, "parts", ["t1", "t2pow"])
    with pytest.raises(ValueError, match="runs alone"):
        run.main(formal)
    monkeypatch.setitem(run.PARAMS, "parts", ["t2pow"])
    monkeypatch.setitem(run.PARAMS, "t2pow_n", 3)
    with pytest.raises(ValueError, match="README 4.18"):
        run.main(formal)
    assert not (tmp_path / "results").exists()
    monkeypatch.setitem(run.PARAMS, "t2pow_n", 100)
    monkeypatch.setattr(run, "main_t2pow", lambda ctx, P: {"reached": "main_t2pow", "parts": P["parts"]})
    assert run.main(formal) == {"reached": "main_t2pow", "parts": ["t2pow"]}


def test_t2pow_keys_not_compared_with_t2_record():
    run = _import("run")
    assert all(k.startswith(run.LATER_PREFIXES) for k in run.PARAMS if k.startswith(("t2pow_", "fwd", "t2cal_", "chk_")))


TINY = {"parts": ["t2pow"], "t2pow_n": 2, "t2pow_n_ppc": 1, "t2cal_ext": [0.3, 5.0], "grid_nodes": 60}


def _baseline_sigma(run, ctx):
    """The data's version (ii) sigma-hat built independently as the formal T2a fit."""
    P = dict(run.PARAMS)
    mh, _, _, _ = run.load_and_check(run.fetch_files(ctx, dict(P, first_download=False)), P, ctx)
    arr = run.t2_arrays(mh, *P["t2_mh_range"])
    return M.fit_sigma(run.lik_from(arr, "ii", P, int(P["grid_nodes"])), bounds=tuple(P["sigma_bounds_kpc"]))["sigma"]


def _set_t2_sigma(run, value):
    rec = run.t2_record_path()
    assert Path(rec).resolve().parent != (Path(run.HERE) / "results").resolve(), "never write the committed t2.json"
    t2 = json.loads(rec.read_text(encoding="utf-8"))
    t2["t2a"]["fits"]["ii"]["sigma"] = value
    rec.write_text(json.dumps(t2), encoding="utf-8")
    cp = Path(run.t2cal_record_path())     # keep the synthetic t2cal record in step, never the committed one
    if cp.resolve().parent != (Path(run.HERE) / "results").resolve() and cp.exists():
        cal = json.loads(cp.read_text(encoding="utf-8"))
        if "records" in cal:
            cal["records"]["sigma_hat_ii"] = value
            cp.write_text(json.dumps(cal), encoding="utf-8")


def _setup_t2pow(tmp_path, monkeypatch, match_baseline=True, **kw):
    run, ctx, before = tcal._setup_t2cal(tmp_path, monkeypatch, **(TINY | kw))
    monkeypatch.setattr(run, "T2POW_ALLOW_LF_FALLBACK", True)     # the tiny sample has too few metal-poor LF stars
    if match_baseline:          # the synthetic t2.json carries the data's own sigma-hat (ii)
        _set_t2_sigma(run, _baseline_sigma(run, ctx))
    t2 = json.loads(run.t2_record_path().read_text(encoding="utf-8"))
    recs = {"ext": [t2["mocks"]["extinction"]["a"], t2["mocks"]["extinction"]["b_d"]],
            "sigma_hat_ii": float(t2["t2a"]["fits"]["ii"]["sigma"])}
    cal = {"status": "evaluated", "compute_hours": 6.935, "records": recs,
           "part_a": {"sets": {f"{s:g}": {"ii": {"median": 0.8 * s, "mad": 0.01, "n": 100}}
                               for s in (2.7, 3.0, 3.3, 3.6)}},
           "ppc": {"spherical": {"sigma": 3.3, "class": "realism not established",
                                 "d_pooled": {"plx": 0.13, "g": 0.07, "bp_rp": 0.27, "abs_b": 0.07}}}}
    p = tmp_path / "t2cal_rec.json"
    p.write_text(json.dumps(cal), encoding="utf-8")
    monkeypatch.setattr(run, "t2cal_record_path", lambda: p)
    t2cal_out = ctx.results / "t2cal.json"
    t2cal_out.write_text(json.dumps({"formal": "t2cal"}), encoding="utf-8")
    before["t2cal"] = t2cal_out.read_bytes()
    return run, ctx, before


def test_t2pow_tiny_run_writes_only_t2pow(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2pow(tmp_path, monkeypatch)
    out = run.main(ctx)
    assert out["status"] == "evaluated", out
    assert ctx.record_suffix == "_t2pow" and ctx.saved == ["t2pow"]
    tcal._unchanged(ctx, before)
    p = ctx.results / "t2pow.json"
    assert p.stat().st_size < 1024 ** 2
    res = json.loads(p.read_text(encoding="utf-8"))
    assert set(res["arms"]) == {"P1", "P2", "G2"}
    for a in res["arms"].values():
        assert a["sigma_ii"]["n"] == 2 and a["n_ppc"] == 1
        assert a["reading"] in (PW.READ_REPRO, PW.READ_ABOVE, PW.READ_BELOW)
    assert res["reading"] in (PW.OVERALL_1, PW.OVERALL_2, PW.OVERALL_3)
    assert res["data_refits"][0]["passed"] and abs(res["data_refits"][0]["shift_kpc"]) <= 1e-12
    assert [(r["kind"], r["value"]) for r in res["data_refits"]] == [("baseline", 1.0),
        ("err_scale", 1.1), ("err_scale", 1.2), ("err_scale", 1.3), ("zp_mas", 0.0), ("zp_mas", 0.04)]
    assert res["lf_effect"]["t2cal_2_7_median_ii"] == pytest.approx(2.16)
    assert list(res["arms"]["P1"]["ppc"]["judged"]) == ["plx", "g", "bp_rp", "abs_b"]          # flattened arms
    assert list(res["arms"]["G2"]["ppc"]["judged"]) == ["plx", "g", "bp_rp"]
    assert res["lf_effect"]["median_shift_se_kpc"] is not None
    # flattened sigma-hat 3.0 of the synthetic t2.json, rho = 0.8 -> 3.75
    assert res["sigma_q_rule"]["value"] == pytest.approx(3.75, abs=1e-8)
    assert res["compute_hours"] >= 0 and res["params"]["parts"] == ["t2pow"]


def test_t2pow_refit_variants_one_at_a_time(tmp_path, monkeypatch):
    run = _import("run")
    P = dict(run.PARAMS)
    arr = {"parallax_error": np.array([0.1, 0.2]), "l": np.zeros(2)}
    v = run.t2pow_refit_variants(P, arr)
    assert [x[:2] for x in v] == [("err_scale", 1.1), ("err_scale", 1.2), ("err_scale", 1.3), ("zp_mas", 0.0),
                                  ("zp_mas", 0.04)]
    for kind, val, a, PP in v:
        if kind == "err_scale":
            assert np.allclose(a["parallax_error"], arr["parallax_error"] * val) and PP["plx_zp_mas"] == 0.02
        else:
            assert a is arr and PP["plx_zp_mas"] == val
    assert np.array_equal(arr["parallax_error"], [0.1, 0.2])        # the data arrays are not modified


def test_t2pow_missing_t2cal_record(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2pow(tmp_path, monkeypatch)
    monkeypatch.setattr(run, "t2cal_record_path", lambda: tmp_path / "missing.json")
    out = run.main(ctx)
    assert out["status"] == "not evaluable" and "t2cal.json missing" in out["reason"]
    assert ctx.saved == ["t2pow"]
    tcal._unchanged(ctx, before)


def test_t2pow_unexpected_exception_writes_nothing(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2pow(tmp_path, monkeypatch)

    def boom(*a, **k):
        raise RuntimeError("unexpected")
    monkeypatch.setattr(run, "run_t2pow", boom)
    with pytest.raises(RuntimeError):
        run.main(ctx)
    assert ctx.saved == [] and not (ctx.results / "t2pow.json").exists()
    tcal._unchanged(ctx, before)


def test_t2pow_baseline_refit_failure_runs_no_mock(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2pow(tmp_path, monkeypatch)
    base = _baseline_sigma(run, ctx)
    calls = []
    real = run.t2pow_gen
    monkeypatch.setattr(run, "t2pow_gen", lambda *a, **k: calls.append(1) or real(*a, **k))
    _set_t2_sigma(run, base + 1.5e-3)                  # beyond the 1e-3 kpc tolerance
    out = run.main(ctx)
    assert out["status"] == "not evaluable (baseline refit)" and calls == []
    res = json.loads((ctx.results / "t2pow.json").read_text(encoding="utf-8"))
    assert res["status"] == "not evaluable (baseline refit)" and "arms" not in res
    assert [r["kind"] for r in res["data_refits"]] == ["baseline"] and res["data_refits"][0]["passed"] is False
    assert res["data_refits"][0]["shift_kpc"] == pytest.approx(-1.5e-3, abs=1e-9)
    assert ctx.saved == ["t2pow"]
    tcal._unchanged(ctx, before)
    # within the tolerance the mocks run
    _set_t2_sigma(run, base + 0.9e-3)
    assert run.main(ctx)["status"] == "evaluated" and calls
    assert run.T2POW_BASELINE_TOL == 1e-3


def test_sampler_bound_covers_every_accepted_star():
    """README 4.18: with d < 30 kpc, |r_gc| <= R0 + 30, so m <= (R0 + 30)/q; the registered m bound covers it."""
    P_ = _import("run").PARAMS
    rc, alpha, q = P_["t2pow_pow"]
    assert P_["t2pow_mmax_kpc"] >= (P_["R0_kpc"] + 30.0) / q


def test_t2pow_restricted_lf_fallback_stops(tmp_path, monkeypatch):
    run, ctx, before = _setup_t2pow(tmp_path, monkeypatch)
    monkeypatch.setattr(run, "T2POW_ALLOW_LF_FALLBACK", False)
    out = run.main(ctx)
    assert out["status"] == "not evaluable" and "fell back" in out["reason"]


def test_committed_records_untouched_by_these_tests():
    """The T2-POW tests must never write the committed results: their formal values are still in place (this test
    runs after the module's other tests; README 4.15 and 4.4 values)."""
    res = HERE / "results"
    t2cal = json.loads((res / "t2cal.json").read_text(encoding="utf-8"))
    t2 = json.loads((res / "t2.json").read_text(encoding="utf-8"))
    assert t2cal["records"]["sigma_hat_ii"] == 2.712766044724425
    assert t2cal["compute_hours"] == 6.935 and t2cal["status"] == "evaluated"
    assert t2["t2a"]["fits"]["ii"]["sigma"] == 2.712766044724425
