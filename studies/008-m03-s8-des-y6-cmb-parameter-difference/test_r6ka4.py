"""Offline tests of R6-SHUF-KA3-KNN2 (README 2.12, T-068): the data rows (identical to R6-SHUF's kNN job), the
discreteness-matched sampler (pool sizes, permuted chain weights, repetition, Ed's cuts, streams), check (a) on
synthetic records, readings 1-3 with their boundaries, the end-to-end run on small synthetic chains, run.py's PARAMS
and guard, one timed 100,000-row kNN call with four k values, and that the committed results files are untouched.
No TensorFlow, no network, no real chains, no flows; nothing is written under results/."""
import ast
import hashlib
import importlib.util
import json
import math
import sys
import time
import types
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent
RESULTS = HERE / "results"


def _import(name, path=None):
    spec = importlib.util.spec_from_file_location(f"study008ka4_{name}", path or HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


fs = _import("flowshift")
sys.path.insert(0, str(HERE))
try:
    ka3 = _import("r6ka3")
    ka4 = _import("r6ka4")
finally:
    sys.path.remove(str(HERE))

# the committed results files, fingerprinted before any test of this module runs (checked by the last test)
GUARDED = ("r6_shuf.json", "r6_ka3_knn.json")
FINGERPRINT = {f: hashlib.sha256((RESULTS / f).read_bytes()).hexdigest() for f in GUARDED}
# the formal R6-SHUF-KA3-KNN2 result (2026-12-04, T-068), if present, must not change while the tests run
KNN2_FILE = RESULTS / "r6_ka3_knn2.json"
KNN2_FINGERPRINT = hashlib.sha256(KNN2_FILE.read_bytes()).hexdigest() if KNN2_FILE.exists() else None

SHA = "ba050dc4b15c945c2185398c21b97d0c8116208afc872bd71c842592323aff76"
SUR = ka3.load(HERE / "surrogate_t063.json", SHA)
KA2_OFF = [8000, 9000]
OFF = [12000, 13000, 14000]
SHUF_OFF = [1000, 2000, 3000]
PRIOR = [0.06, 0.6]
KS = [20, 50, 100, 200]
COLS = SUR["columns"]
DES_CUT = ka3.mnu_bounds_z(SUR, 0.06, 0.6)
CMB_CUT = ka3.mnu_bounds_z(SUR, 0.06, None)


def _fake_chains(na=1500, nb=1200, seed=5):
    """Small synthetic 'chains' in physical units (the surrogate's draws) with MCMC-like integer weights."""
    g = np.random.default_rng(seed)
    c, s = np.asarray(SUR["center"]), np.asarray(SUR["scale"])
    xa = c + s * fs.sur_sample(SUR["mixtures"]["des_3x2pt"], na, g)
    xb = c + s * fs.sur_sample(SUR["mixtures"]["cmb"], nb, g)
    arrays = {f"des_{k}": xa[:, i] for i, k in enumerate(COLS)}
    arrays.update({f"cmb_{k}": xb[:, i] for i, k in enumerate(COLS)})
    arrays["des_w"] = g.integers(1, 6, na).astype(float)
    arrays["cmb_w"] = g.integers(1, 4, nb).astype(float)
    return arrays


ARRAYS = _fake_chains()
CHAINS = ka4.data_chains(ARRAYS, list(COLS))


# ------------------------------------------------------------------ data rows ----
def test_data_chains_order_and_missing_mnu():
    assert CHAINS["ok"] and CHAINS["col"] == 2 and CHAINS["columns"] == COLS
    assert CHAINS["xa"].shape == (1500, 6) and np.array_equal(CHAINS["xa"][:, 3], ARRAYS["des_n_s"])
    assert not ka4.data_chains(ARRAYS, [c for c in COLS if c != "mnu"])["ok"]


def test_data_rows_reproduce_the_r6_shuf_knn_job_bit_for_bit(tmp_path):
    """The data's rows go through exactly the code of flowshift.run_job('knn') (R6-SHUF): same values."""
    inp = tmp_path / "input.npz"
    np.savez(inp, **ARRAYS)
    n = 3000
    cfg = {"n": n, "shuf": {"columns": list(COLS), "mnu": "mnu", "offsets": SHUF_OFF, "prior": PRIOR,
                            "knn_k": [20, 100]}}
    for seed in (0, 3):
        rec = fs.run_job(("knn", str(seed)), str(inp), cfg)
        assert "error" not in rec, rec
        for _, key in ka4.VARIANTS:
            x = ka4.rows(CHAINS, n, seed, key, SHUF_OFF, PRIOR, fs)
            assert fs.knn_nsigma_multi(x, [20, 100]) == rec["n_sigma"][key]
            # and four k values from one query give the same k = 20 and 100 values (check (a) at k in {20,...,200})
            four = fs.knn_nsigma_multi(x, KS)
            assert [four[0], four[2]] == rec["n_sigma"][key]
    with pytest.raises(ValueError):
        ka4.rows(CHAINS, n, 0, "P", SHUF_OFF, PRIOR, fs)


# ------------------------------------------------------------------ the matched sampler ----
@pytest.mark.parametrize("edge", [False, True])
def test_pools_sizes_weights_streams_and_units(edge):
    pools, acc = ka4.matched_pools(SUR, CHAINS, 31, OFF, edge, DES_CUT, CMB_CUT, fs)
    assert pools["xa"].shape == CHAINS["xa"].shape and pools["xb"].shape == CHAINS["xb"].shape
    assert len(pools["wa"]) == len(CHAINS["wa"]) and len(pools["wb"]) == len(CHAINS["wb"])
    # the chain's own weights, permuted with one generator default_rng(14000 + seed), DES first
    gw = np.random.default_rng(14000 + 31)
    assert np.array_equal(pools["wa"], CHAINS["wa"][gw.permutation(1500)])
    assert np.array_equal(pools["wb"], CHAINS["wb"][gw.permutation(1200)])
    assert not np.array_equal(pools["wa"], CHAINS["wa"])
    # pools from default_rng(12000 + seed) and default_rng(13000 + seed), converted to physical units
    c, s = np.asarray(SUR["center"]), np.asarray(SUR["scale"])
    if edge:
        za, _ = ka3.truncated_draws(SUR["mixtures"]["des_3x2pt"], 1500, np.random.default_rng(12031), *DES_CUT, fs)
        zb, _ = ka3.truncated_draws(SUR["mixtures"]["cmb"], 1200, np.random.default_rng(13031), *CMB_CUT, fs)
        # Ed's pools respect the cuts in physical Sigma m_nu
        assert np.all(pools["xa"][:, 2] >= 0.06 - 1e-12) and np.all(pools["xa"][:, 2] <= 0.6 + 1e-12)
        assert np.all(pools["xb"][:, 2] >= 0.06 - 1e-12)
        assert 0.9 < acc["des"]["fraction"] < 1.0 and 0.97 < acc["cmb"]["fraction"] <= 1.0
    else:
        za = fs.sur_sample(SUR["mixtures"]["des_3x2pt"], 1500, np.random.default_rng(12031))
        zb = fs.sur_sample(SUR["mixtures"]["cmb"], 1200, np.random.default_rng(13031))
        assert acc is None
        assert np.any(pools["xa"][:, 2] < 0.06) or np.any(pools["xa"][:, 2] > 0.6)   # the plain pool has tails
    assert np.array_equal(pools["xa"], c + s * za) and np.array_equal(pools["xb"], c + s * zb)


def test_matched_rows_repeat_like_the_data_and_pd_ed_are_paired():
    n = 4000
    small = ka4.data_chains(_fake_chains(na=40, nb=30, seed=9), list(COLS))   # few rows: pairs repeat often
    pd, _ = ka4.matched_pools(SUR, small, 30, OFF, False, DES_CUT, CMB_CUT, fs)
    ed, _ = ka4.matched_pools(SUR, small, 30, OFF, True, DES_CUT, CMB_CUT, fs)
    assert len(pd["wa"]) == 40 and len(ed["xb"]) == 30
    x_data = ka4.rows(small, n, 30, "none", SHUF_OFF, PRIOR, fs)
    x_pd = ka4.rows(pd, n, 30, "none", SHUF_OFF, PRIOR, fs)
    x_ed = ka4.rows(ed, n, 30, "none", SHUF_OFF, PRIOR, fs)
    for x in (x_data, x_pd, x_ed):
        assert x.shape == (n, 6)
    f_data, f_pd, f_ed = (ka4.repeated_fraction(x) for x in (x_data, x_pd, x_ed))
    assert f_data > 0.05 and f_pd > 0.05 and f_ed > 0.05
    # Pd and Ed share the permuted weights and the resampling seed: the same repetition pattern
    assert f_pd == f_ed
    assert ka4.repeated_fraction(fs.sur_train_rows({"mixtures": SUR["mixtures"], "scale": SUR["scale"],
                                                    "offsets": KA2_OFF}, n, "6", 30)) == 0.0
    # the rows are the pools' differences (the same function as the data's rows); here on the full-size pools
    pd, _ = ka4.matched_pools(SUR, CHAINS, 30, OFF, False, DES_CUT, CMB_CUT, fs)
    x_pd = ka4.rows(pd, n, 30, "none", SHUF_OFF, PRIOR, fs)
    assert np.array_equal(x_pd, fs.variant_difference(pd["xa"], pd["wa"], pd["xb"], pd["wb"], n, 30, "none", 2,
                                                      SHUF_OFF, PRIOR))
    d5 = ka4.rows(pd, n, 30, "5d", SHUF_OFF, PRIOR, fs)
    assert np.array_equal(d5, np.delete(x_pd, 2, axis=1))
    ds = ka4.rows(pd, n, 30, "S", SHUF_OFF, PRIOR, fs)
    assert np.array_equal(np.delete(ds, 2, axis=1), np.delete(x_pd, 2, axis=1))
    assert not np.array_equal(ds[:, 2], x_pd[:, 2])


def test_repeated_fraction_definition():
    x = np.array([[1.0, 2.0], [1.0, 2.0], [3.0, 4.0], [1.0, 2.0]])
    assert ka4.repeated_fraction(x) == 0.5


# ------------------------------------------------------------------ check (a) ----
def _record(per):
    return {"ok": True, "per_seed": per, "parameters": list(COLS)}


PER = {str(s): {"none": [1.2 + s / 10, 1.5], "S": [0.8, 0.85], "5d": [0.5, 0.49]} for s in range(5)}


def test_check_a_pass_and_fail():
    comp = json.loads(json.dumps(PER))
    assert ka4.check_a(comp, _record(PER))["ok"]
    comp["2"]["S"][1] += 5e-10
    assert ka4.check_a(comp, _record(PER))["ok"]
    comp["2"]["S"][1] += 2e-9
    bad = ka4.check_a(comp, _record(PER))
    assert not bad["ok"] and "seed 2 S k=100" in bad["mismatches"][0]
    comp = json.loads(json.dumps(PER))
    comp["4"]["5d"][0] = float("nan")
    assert not ka4.check_a(comp, _record(PER))["ok"]
    comp = json.loads(json.dumps(PER))
    del comp["3"]["none"]
    assert not ka4.check_a(comp, _record(PER))["ok"]


def test_check_record_on_the_recorded_file_and_failures(tmp_path):
    ok = ka4.check_record(RESULTS / "r6_shuf.json", 100_000)
    assert ok["ok"] and ok["parameters"] == COLS and ok["offsets"] == SHUF_OFF and ok["prior"] == PRIOR
    assert ok["per_seed"]["0"]["none"] == [1.2700972249893905, 1.5719161439224814]
    assert not ka4.check_record(RESULTS / "r6_shuf.json", 50_000)["ok"]
    d = json.loads((RESULTS / "r6_shuf.json").read_text(encoding="utf-8"))
    for mutate in (lambda e: e.pop("knn"),
                   lambda e: e["knn"].__setitem__("k", [20, 50]),
                   lambda e: e["knn"]["per_seed"].pop("4"),
                   lambda e: e["knn"]["per_seed"]["0"].pop("5d"),
                   lambda e: e["knn"]["per_seed"]["1"].__setitem__("S", [0.8, float("inf")])):
        e = json.loads(json.dumps(d))
        mutate(e)
        p = tmp_path / "r6_shuf.json"
        p.write_text(json.dumps(e), encoding="utf-8")
        assert not ka4.check_record(p, 100_000)["ok"]
    assert not ka4.check_record(tmp_path / "missing.json", 100_000)["ok"]


# ------------------------------------------------------------------ readings ----
def _const_se(mean, se, n=20):
    """n values with the given mean and standard error (sd = se * sqrt(n))."""
    base = np.array([(-1) ** i for i in range(n)], dtype=float)
    base = base / base.std(ddof=1)
    return (mean + base * se * math.sqrt(n)).tolist()


def test_reading1_branches_and_boundaries():
    se = 0.01                                 # each sample's SE; combined SE = sqrt(2) * 0.01
    cse = math.sqrt(2) * se
    data = _const_se(0.30, se)
    r = ka4.reading1(data, _const_se(0.30, se), _const_se(0.0, se))
    assert r["reading"] == ka4.EXPLAINS and r["cse_Pd"] == pytest.approx(cse)
    r = ka4.reading1(data, _const_se(0.10, se), _const_se(0.0, se))
    assert r["reading"] == ka4.NOT_EXPLAINS
    r = ka4.reading1(data, _const_se(0.30, se), _const_se(0.29, se))      # near both
    assert r["reading"] == ka4.UNDETERMINED
    r = ka4.reading1(data, _const_se(0.0, se), _const_se(0.30, se))      # near P only
    assert r["reading"] == ka4.UNDETERMINED
    # boundaries: exactly 2 combined SE from Pd counts as "within"; from P it is not "more than 2"
    assert ka4.reading1(data, [x - 2 * cse * (1 - 1e-9) for x in data], _const_se(0.0, se))["reading"] == ka4.EXPLAINS
    assert ka4.reading1(data, [x - 2 * cse * (1 + 1e-6) for x in data],
                        _const_se(0.0, se))["reading"] == ka4.NOT_EXPLAINS
    assert ka4.reading1(data, data, [x - 2 * cse * (1 - 1e-9) for x in data])["reading"] == ka4.UNDETERMINED


def test_reading2_gap_movement_share_and_no_gap():
    se = 0.01
    data, pd = _const_se(1.50, se), _const_se(1.30, se)
    ed = [x + 0.12 + 0.005 * (-1) ** i for i, x in enumerate(pd)]
    r = ka4.reading2(data, pd, ed)
    assert r["outcome"] == ka4.GAP and r["G"] == pytest.approx(0.20) and r["M"] == pytest.approx(0.12)
    assert r["c"] == pytest.approx(0.6)
    d = np.asarray(ed) - np.asarray(pd)
    assert r["sigma"] == pytest.approx(d.std(ddof=1) / math.sqrt(20))
    # data below Pd: the sign flips
    r = ka4.reading2(_const_se(1.10, se), pd, [x - 0.05 for x in pd])
    assert r["G"] < 0 and r["M"] == pytest.approx(0.05) and r["c"] == pytest.approx(0.25)
    # |G| <= 2 combined SE: no gap; boundary exactly at 2 combined SE is "no gap"
    cse = math.sqrt(2) * se
    r = ka4.reading2([x + 2 * cse * (1 - 1e-9) for x in pd], pd, ed)
    assert r["outcome"] == ka4.NO_GAP and r["c"] is None
    r = ka4.reading2([x + 2 * cse * (1 + 1e-6) for x in pd], pd, ed)
    assert r["outcome"] == ka4.GAP


def _o(outcome, M=0.0, sigma=0.01, c=None):
    return {"outcome": outcome, "M": M, "sigma": sigma, "c": c}


def test_decision_branches_and_boundaries():
    run = ka4.decision({"D6": _o(ka4.GAP, 0.1, 0.01, 0.6), "DS": _o(ka4.GAP, 0.1, 0.01, 0.5),
                        "D5": _o(ka4.NO_GAP)}, 0.5)
    assert run["run_flow_part"] is True and run["decision"] == ka4.RUN          # c = 0.5 is enough
    low_c = ka4.decision({"D6": _o(ka4.GAP, 0.1, 0.01, 0.6), "DS": _o(ka4.GAP, 0.1, 0.01, 0.4999)}, 0.5)
    assert low_c["run_flow_part"] is False and low_c["decision"] == ka4.NOT_RUN and "c = 0.500 < 0.5" in low_c["reason"]
    m_eq = ka4.decision({"D6": _o(ka4.GAP, 0.02, 0.01, 0.6), "DS": _o(ka4.GAP, 0.1, 0.01, 0.6)}, 0.5)
    assert m_eq["run_flow_part"] is False and "D6: M = 0.020 <= 2 sigma" in m_eq["reason"]   # M = 2 sigma: not run
    nogap = ka4.decision({"D6": _o(ka4.NO_GAP), "DS": _o(ka4.NO_GAP)}, 0.5)
    assert nogap["run_flow_part"] is False and nogap["reason"] == ka4.REASON_NO_GAP
    one = ka4.decision({"D6": _o(ka4.NO_GAP), "DS": _o(ka4.GAP, 0.1, 0.01, 0.9)}, 0.5)
    assert one["run_flow_part"] is False and "D6: no gap at matched discreteness" in one["reason"]
    away = ka4.decision({"D6": _o(ka4.GAP, -0.1, 0.01, -0.5), "DS": _o(ka4.GAP, 0.1, 0.01, 0.9)}, 0.5)
    assert away["run_flow_part"] is False


# ------------------------------------------------------------------ end to end ----
N_SMALL = 2000


def _data_record(chains=CHAINS, n=N_SMALL, shift=0.0):
    per = {}
    for s in ka4.CHECK_SEEDS:
        per[str(s)] = {}
        for _, key in ka4.VARIANTS:
            v = fs.knn_nsigma_multi(ka4.rows(chains, n, s, key, SHUF_OFF, PRIOR, fs), [20, 100])
            per[str(s)][key] = [v[0] + shift, v[1]]
    return _record(per)


REC = _data_record()


def _run(sur=SUR, chains=CHAINS, rec=REC, ks=KS, flow=fs, seeds_data=range(0, 7), seeds_sur=range(30, 33)):
    return ka4.run(sur, chains, rec, N_SMALL, list(seeds_data), list(seeds_sur), list(ks), KA2_OFF, OFF, SHUF_OFF,
                   PRIOR, [0.06, 0.6], 0.06, 0.5, flow, log=lambda *a: None)


def test_run_end_to_end_small():
    out = _run()
    assert out["status"] == "evaluated", out.get("reason")
    assert out["check_a"]["ok"] and out["check_a"]["max_abs_diff"] == 0.0
    assert set(out["values"]) == set(ka4.SAMPLES)
    assert len(out["values"]["data"]["D6"]["200"]) == 7 and len(out["values"]["Ed"]["D5"]["50"]) == 3
    # the data's values are in seed order: seed 0 first, equal to the record
    assert out["values"]["data"]["D6"]["20"][:5] == [REC["per_seed"][str(s)]["none"][0] for s in range(5)]
    assert out["repeated_fraction_mean"]["P"]["D6"] == 0.0 and out["repeated_fraction_mean"]["E"]["D6"] == 0.0
    assert out["repeated_fraction_mean"]["Pd"]["D6"] > 0 and out["repeated_fraction_mean"]["data"]["D6"] > 0
    assert len(out["acceptance"]["E"]) == 3 and len(out["acceptance"]["Ed"]) == 3
    assert out["reading1"]["reading"] in (ka4.EXPLAINS, ka4.NOT_EXPLAINS, ka4.UNDETERMINED)
    assert set(out["reading2"]) == {"D6", "DS", "D5"}
    assert out["reading3"]["decision"] in (ka4.RUN, ka4.NOT_RUN)
    assert set(out["paired"]) == {"Ed-Pd", "E-P"}
    s = out["slopes"]["Pd"]["D6"][0]
    assert s == pytest.approx(out["values"]["Pd"]["D6"]["20"][0] - out["values"]["Pd"]["D6"]["200"][0])
    text = json.dumps(out, allow_nan=False)
    assert len(text) < 1_000_000
    assert out["summary"]["decision"] == out["reading3"]["decision"]


def test_run_check_a_failure_stops_after_seed_4():
    calls = []

    def knn(x, ks):
        calls.append(1)
        return fs.knn_nsigma_multi(x, ks)
    out = _run(rec=_data_record(shift=1e-6), flow=types.SimpleNamespace(
        variant_difference=fs.variant_difference, sur_sample=fs.sur_sample, knn_nsigma_multi=knn))
    assert out["status"] == ka4.NE_DATA and not out["check_a"]["ok"]
    assert out["summary"]["decision"] == ka4.NOT_DECIDED and out["summary"]["run_flow_part"] is None
    assert len(calls) == 15                     # five data seeds x three variants, nothing else


def test_run_failure_paths():
    assert "k = 200" in _run(ks=[20, 50, 100])["reason"]
    assert _run(sur=ka3.load(HERE / "surrogate_t063.json", "0" * 64))["status"] == ka4.NE
    assert _run(rec={"ok": False, "reason": "r"})["reason"] == "r"
    assert _run(chains={"ok": False, "reason": "c"})["reason"] == "c"
    assert "data seeds" in _run(seeds_data=range(1, 6))["reason"]
    other = dict(CHAINS, columns=list(reversed(COLS)))
    assert "differ" in _run(chains=other)["reason"]
    rec = dict(REC, parameters=["x"] * 6)
    assert "R6-SHUF" in _run(rec=rec)["reason"]
    nan = types.SimpleNamespace(variant_difference=fs.variant_difference, sur_sample=fs.sur_sample,
                                knn_nsigma_multi=lambda x, ks: [float("nan")] * len(ks))
    out = _run(flow=nan)
    assert out["status"] == ka4.NE and "non-finite" in out["reason"]


def test_seed_list():
    assert ka4.seed_list([0, 19]) == list(range(20)) and ka4.seed_list([30, 49]) == list(range(30, 50))


# ------------------------------------------------------------------ run.py ----
def _run_module():
    sys.path.insert(0, str(HERE))
    try:
        return _import("run")
    finally:
        sys.path.remove(str(HERE))


def test_run_params_save_and_guard():
    src = (HERE / "run.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    saves = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and ast.unparse(n.func) == "ctx.save"
             and n.args and ast.unparse(n.args[0]) == "'r6_ka3_knn2'"]
    assert len(saves) == 1
    P = _run_module().PARAMS
    assert P["r6_ka3_knn2"] is False
    assert P["r6_ka3_knn2_seeds_data"] == [0, 19] and P["r6_ka3_knn2_seeds_sur"] == [30, 49]
    assert P["r6_ka3_knn2_k"] == [20, 50, 100, 200] and P["r6_ka3_knn2_offsets"] == [12000, 13000, 14000]
    assert P["r6_ka3_knn2_c_min"] == 0.5
    guard = [n for n in ast.walk(tree) if isinstance(n, ast.If)
             and ast.unparse(n.test).startswith("P['r6_ka3_knn2'] and (")]
    assert len(guard) == 1 and all(f"P['{k}']" in ast.unparse(guard[0].test)
                                   for k in ("r6_retrain", "r6_nomnu_retrain", "r6_shuf_retrain", "r6_ka", "r6_ka2",
                                             "r6_ka3_knn"))
    assert isinstance(guard[0].body[0], ast.Raise)
    # R6-SHUF-KA3-KNN's recorded settings keep their keys (no r6_ka3_knn2 key leaks into them)
    assert "not k.startswith('r6_ka3_knn2')" in src.replace('"', "'")


@pytest.mark.parametrize("flags", [{"r6_ka3_knn2": True, "r6_ka3_knn": True}, {"r6_ka3_knn2": True, "r6_ka2": True},
                                   {"r6_ka3_knn2": True, "r6_ka": True}, {"r6_ka3_knn2": True, "r6_retrain": True},
                                   {"r6_ka3_knn2": True, "r6_nomnu_retrain": True},
                                   {"r6_ka3_knn2": True, "r6_shuf_retrain": True}])
def test_guard_raises_in_main_before_any_work(monkeypatch, flags):
    run = _run_module()
    for k, v in flags.items():
        monkeypatch.setitem(run.PARAMS, k, v)

    def boom(*a, **k):
        raise AssertionError("work started before the guard")
    monkeypatch.setattr(run, "_fetch", boom)
    with pytest.raises(ValueError, match="README 2.12"):
        run.main(types.SimpleNamespace())


def test_guard_passes_with_the_switch_alone(monkeypatch):
    run = _run_module()
    monkeypatch.setitem(run.PARAMS, "r6_ka3_knn2", True)

    class Reached(Exception):
        pass

    def stop(*a, **k):
        raise Reached
    monkeypatch.setattr(run, "_fetch", stop)
    with pytest.raises(Reached):
        run.main(types.SimpleNamespace())


# ------------------------------------------------------------------ timing ----
def test_timed_full_size_knn_call_four_k(capsys):
    """README 2.12: one 100,000-row knn_nsigma_multi call with k = 20, 50, 100, 200 is timed (about 20 s measured
    2026-12-03). Seed 99, outside the registered seeds 30-49, so no registered value is computed here."""
    rows = fs.sur_train_rows({"mixtures": SUR["mixtures"], "scale": SUR["scale"], "offsets": KA2_OFF},
                             100_000, "6", 99)
    t0 = time.time()
    vals = fs.knn_nsigma_multi(rows, KS)
    dt = time.time() - t0
    with capsys.disabled():
        print(f"\n[R6-SHUF-KA3-KNN2] one 100,000-row knn_nsigma_multi call, k = {KS}: {dt:.1f} s")
    assert all(math.isfinite(v) for v in vals) and dt < 600


# ------------------------------------------------------------------ last: results untouched ----
def test_zz_committed_results_untouched():
    """Runs last in this module: the committed results files hold their recorded values and no R6-SHUF-KA3-KNN2
    file was written by the tests."""
    for f in GUARDED:
        assert hashlib.sha256((RESULTS / f).read_bytes()).hexdigest() == FINGERPRINT[f], f
    shuf = json.loads((RESULTS / "r6_shuf.json").read_text(encoding="utf-8"))
    assert shuf["knn"]["k"] == [20, 100]
    assert shuf["knn"]["per_seed"]["0"]["none"] == [1.2700972249893905, 1.5719161439224814]
    assert shuf["knn"]["per_seed"]["4"]["5d"] == [0.6364395034193149, 0.4887340415805096]
    knn = json.loads((RESULTS / "r6_ka3_knn.json").read_text(encoding="utf-8"))
    assert knn["label"] == "mixed (D6: toward, DS: none, D5: none)"
    assert knn["settings"]["r6_ka3_knn_seeds"] == [25, 26, 27, 28, 29]
    assert not any(k.startswith("r6_ka3_knn2") for k in knn["settings"])
    if KNN2_FINGERPRINT is None:
        assert not KNN2_FILE.exists()
    else:
        assert hashlib.sha256(KNN2_FILE.read_bytes()).hexdigest() == KNN2_FINGERPRINT
        assert json.loads(KNN2_FILE.read_text(encoding="utf-8"))["summary"]["run_flow_part"] is False
