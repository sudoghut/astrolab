"""Offline tests of R1-VFNULL (README 2.14, T-093). No test writes into results/ (checked by a module fixture)."""
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))


def _import(name):
    spec = importlib.util.spec_from_file_location(f"study010vf_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


selaux = _import("selaux")
run = _import("run")
m0 = run.m0


def _results_digest():
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((HERE / "results").glob("*.json"))}


@pytest.fixture(scope="module", autouse=True)
def results_untouched():
    before = _results_digest()
    yield
    assert _results_digest() == before, "a test changed results/"


def _P():
    return dict(run.PARAMS, kmax=int(run.PARAMS["vfnull_kmax"]))


def test_params_registered_and_guard(monkeypatch):
    P = run.PARAMS
    assert P["parts"] == ["err"]
    assert {k: P[k] for k in run.VFNULL_REGISTERED} == run.VFNULL_REGISTERED and run.vfnull_registered(P)
    assert not run.vfnull_registered(dict(P, vfnull_n_mock=2))
    assert "vfnull_stop_h" in selaux.NO_KEY_PARAMS
    used = set()
    for k, v in P.items():
        if k.startswith("vfnull_"):
            continue
        if k.endswith("_tag") or k.endswith("_tag_indep"):
            used.add(int(v))
        elif k.endswith("_tags"):
            used |= {int(x) for x in v}
    assert not set(P["vfnull_seed_tags"]) & used
    assert not set(P["vfnull_seed_tags"]) & {75, 1000, 1001, 1002, 1003, 1004}
    # the other parts' params checks ignore vfnull_* keys; R1-VFNULL's check ignores only parts and vfnull_*
    assert run.params_ok_except(P, {k: v for k, v in P.items() if not k.startswith("vfnull_")}, ())
    assert run.vfnull_params_ok(P, {k: v for k, v in P.items() if not k.startswith("vfnull_")})
    assert not run.vfnull_params_ok(P, dict({k: v for k, v in P.items() if not k.startswith("vfnull_")}, kmax=6))
    for bad in (["vfnull", "err"], ["kfree", "vfnull"]):
        monkeypatch.setitem(run.PARAMS, "parts", bad)
        with pytest.raises(ValueError):
            run.main(None)


def test_committed_kfree_record_passes_the_params_check():
    rk = json.loads((HERE / "results" / "r1_kfree.json").read_text(encoding="utf-8"))
    assert rk["status"] == "evaluated" and run.vfnull_params_ok(run.PARAMS, rk["params"])
    assert rk["bins"] == [1]
    for fk in ("2.0", "2.4", "2.81"):
        for v in run.PARAMS["vfnull_variants"]:
            x = rk["data_fits"][fk][v][0]
            assert sorted(int(K) for K in x["fits"]) == [1, 2, 3, 4, 5, 6] and "bic" in x and "peaks" in x
    for F in (2.4, 2.81):
        for v in run.PARAMS["vfnull_variants"]:
            for mech in run.PARAMS["mechs"]:
                rows = [r for r in rk["per_set"] if r["kind"] == "power" and r["f"] == F and r["variant"] == v
                        and r["mech"] == mech]
                assert len(rows) == 1 and len(rows[0]["d"]) == 50


def _mix(rng=None):
    return np.array([2.7, 4.6, 7.0, 10.5, np.log(0.3), np.log(0.8), np.log(1.4), np.log(0.45), 1.2, 1.6, 1.3])


def test_dip_ratio_bounds_the_rule_and_penalty_gradient():
    P = _P()
    C = run.Ctx(P)
    W = run.vf_window(C.grid, P)
    p = m0.mix_cells(C.grid, _mix(), 4)
    D, t = run.vf_dip(C.grid, p, W)
    v = m0.valley(C.grid, p)
    assert v["valley"] and abs(D - v["d"]) < 1e-12 and 5.0 <= t <= 11.0
    # D <= the rule's d (or no valley) on random mixtures
    rng = np.random.default_rng(2)
    for _ in range(200):
        K = int(rng.integers(1, 6))
        th = np.concatenate([rng.uniform(1, 14, K), np.log(rng.uniform(0.1, 3, K)), rng.normal(0, 1, K - 1)])
        q = m0.mix_cells(C.grid, th, K)
        Dq, _ = run.vf_dip(C.grid, q, W)
        vq = m0.valley(C.grid, q)
        assert vq["d"] >= Dq - 1e-12
    # the penalty gradient in p (no ties) and the objective's gradient in theta
    for target in (0.255, 0.905):
        f0, g0 = run.vf_penalty(p, W, target)
        assert f0 > 0
        for i in range(0, len(p), 7):
            e = np.zeros_like(p)
            e[i] = 1e-9 * max(p[i], 1e-6)
            num = (run.vf_penalty(p + e, W, target)[0] - run.vf_penalty(p - e, W, target)[0]) / (2 * e[i])
            assert abs(num - g0[i]) <= 1e-4 * (1 + abs(g0[i]))
    assert run.vf_penalty(p, W, 0.0)[0] == 0.0 and not run.vf_penalty(p, W, 0.0)[1].any()


def _bin(seed=1, n=6000):
    rng = np.random.default_rng(seed)
    tau = np.concatenate([rng.normal(4.53, 1.0, n // 2), rng.normal(10.47, 0.5, n - n // 2)])
    age = np.clip(tau + rng.normal(0, 0.6, n), 0.05, 19.9)
    return age, np.full(n, 0.6), rng


def test_constrained_fit_meets_the_constraint_and_T_is_nonnegative():
    P = dict(_P(), vfnull_k_lrt=[2, 3])
    C = run.Ctx(P)
    age, err, rng = _bin()
    model = run.onedim(C, age, err, False, f=1.0)
    W = run.vf_window(C.grid, P)
    fits = run.fit_mixtures(C, model, model.cells.A, model.cells.w, 3, nstart=4, rng=rng)
    for c in (0.25, 0.9):
        r = run.vf_fit(C, model, 3, [fits[3][0]] + m0.mixture_starts(model.cells.A, model.cells.w, 3, 3, rng), c)
        assert r is not None and r["D"] >= c and r["d_rule"] >= c and r["nll"] >= fits[3][1] - 1e-6
        D, _ = run.vf_dip(C.grid, m0.mix_cells(C.grid, r["theta"], 3), W)
        assert abs(D - r["D"]) < 1e-12
        cr = run.vf_mock_constrained(C, model, fits, {2: None, 3: r["theta"]}, c, np.random.default_rng(0))
        assert cr["T"] is not None and cr["T"] >= 0 and not cr["c_fail"] and cr["D_c"] >= c
        assert cr["nll_c3"] is not None and cr["nll_u"] == min(x[1] for x in fits.values())
    # the cap constraint is costly here (the synthetic dip is deep), the nodip one more so
    r25 = run.vf_fit(C, model, 3, [fits[3][0]], 0.25)
    r90 = run.vf_fit(C, model, 3, [fits[3][0]], 0.9)
    assert r90["nll"] > r25["nll"] > fits[3][1]
    # data fits: K = 1..kmax, the null latent by BIC among accepted fits
    P1 = dict(P, vfnull_kmax=2, nstart_r1_data=2)
    C1 = run.Ctx(P1)
    out = run.vf_data_fits(C1, model, {1: fits[1][0], 2: fits[2][0]}, 0.25, np.random.default_rng(4))
    assert sorted(out) == [1, 2] and out[1] is not None and out[1]["D"] == 1.0
    K, bics = run.vf_null_choice(out, model.cells.nstar)
    assert K == min(bics, key=lambda k: (bics[k], k))
    assert run.vf_null_choice({1: None, 2: None}, 100) is None


def test_embed_and_selfit_keep():
    th = _mix()
    e = run.vf_embed(th, 4, 6.0)
    mu, s, w = m0.mix_unpack(e, 5)
    mu4, s4, w4 = m0.mix_unpack(th, 4)
    assert np.allclose(mu[:4], mu4) and mu[4] == 6.0 and np.isclose(s[4], 1.0) and w[4] < 1e-5
    assert np.allclose(w[:4] / w[:4].sum(), w4)
    assert np.array_equal(run.vf_embed(list(th), 4, 6.0), e)
    # selfit_fits with keep_fits returns the same result plus the private per-K fits and model, also when the chosen
    # K is the cap (whose mode-matching code reuses a local name)
    age, err, _ = _bin(5, 1500)
    for kmax in (2, 3):
        P = dict(run.PARAMS, kmax=kmax)
        C = run.Ctx(P)
        model = run.onedim(C, age, err, False, f=1.0)
        fits = run.fit_mixtures(C, model, model.cells.A, model.cells.w, kmax + 1, nstart=2, rng=np.random.default_rng(1))
        D = {"variant": "Full", "_n": len(age), "_starts": {K: fits[K][0] for K in fits}}
        cat = {"A": age, "e": err}
        r0 = run.selfit_fits(C, D, cat, None, (np.random.default_rng(2), np.random.default_rng(3)), 2)
        r1 = run.selfit_fits(C, D, cat, None, (np.random.default_rng(2), np.random.default_rng(3)), 2, keep_fits=True)
        fk, mk = r1.pop("_fits"), r1.pop("_model")
        assert r0 == r1 and sorted(fk) == list(range(1, kmax + 1)) and mk.cells.nstar == len(age)
        assert not any(k.startswith("_") for k in r0)


def test_sets_and_streams():
    P = run.PARAMS
    sets = run.vfnull_sets(P)
    assert len(sets) == 32 and [s["k"] for s in sets] == list(range(32))
    A = [s for s in sets if s["part"] == "A"]
    B = [s for s in sets if s["part"] == "B"]
    Cb = [s for s in sets if s["part"] == "boot"]
    assert [s["k"] for s in A] == list(range(16)) and [s["k"] for s in B] == list(range(16, 24))
    assert [s["k"] for s in Cb] == list(range(24, 32))
    assert (A[0]["F"], A[0]["variant"], A[0]["null"], A[0]["mech"]) == (2.4, "S15E", "nodip", "rtau")
    assert (A[3]["null"], A[3]["mech"], A[4]["variant"], A[8]["F"]) == ("cap", "rA", "S15N", 2.81)
    assert all(s["mech"] == "rtau" and s["draw"] == 2.0 for s in B) and (B[1]["null"], B[2]["variant"]) == ("cap", "S15N")
    assert all(s["draw"] == s["F"] for s in A)
    assert [(s["F"], s["variant"], s["half"]) for s in Cb[:3]] == [(2.4, "S15E", 0), (2.4, "S15E", 1), (2.4, "S15N", 0)]
    seed = P["seed"]
    a, b = run.vfnull_rngs(seed, P, A[5], 7)
    assert a.random() == np.random.default_rng([seed, 93, 5, 7]).random()
    assert b.random() == np.random.default_rng([seed, 193, 5, 7]).random()
    s = Cb[3]                                     # 2.4, S15N, half 1 -> r = 50 + j
    rs, ro, ri, r = run.vfnull_rngs(seed, P, s, 4)
    code = 1 + 10 * 0 + selaux.R1_CODES["S15N"]
    assert r == 54 and rs.random() == np.random.default_rng([seed, 94, 1, 54]).random()
    assert ro.random() == np.random.default_rng([seed, 94, 1, 54, code]).random()
    assert ri.random() == np.random.default_rng([seed, 194, 1, 54, code]).random()
    s = Cb[6]                                     # 2.81, S15N, half 0: i_F = 1
    assert s["i_F"] == 1 and run.vfnull_rngs(seed, P, s, 0)[3] == 0
    assert run.vfnull_rngs(seed, P, s, 0)[1].random() == \
        np.random.default_rng([seed, 94, 1, 0, 1 + 10 + selaux.R1_CODES["S15N"]]).random()
    d = run.vfnull_data_rngs(seed, P, 2.81, "S15E", 2)
    assert d.random() == np.random.default_rng([seed, 95, 1, 0, 281, 2]).random()
    o, i = run.vfnull_data_rngs(seed, P, 2.4, "S15N", 1, mock_procedure=True)
    assert o.random() == np.random.default_rng([seed, 95, 1, 2, 240, 11]).random()
    assert i.random() == np.random.default_rng([seed, 195, 1, 2, 240, 11]).random()
    with pytest.raises(ValueError):
        run.vfnull_sets(dict(P, vfnull_n_boot=75))
    # cuts: part A cuts its (F, variant)'s part-A sets, part B only itself, the bootstrap never
    cut = run.vfnull_cut(A[1], {"gen_fail": True})
    assert cut(A[0]) and cut(A[3]) and not cut(A[4]) and not cut(B[0])
    cutb = run.vfnull_cut(B[1], {"gen_fail": True})
    assert cutb(B[1]) and not cutb(B[0])
    assert run.vfnull_cut(Cb[0], {"fit_fail": True}) is None and run.vfnull_cut(A[0], {"gen_fail": False}) is None


def _mock(d, valley=True, T=0.5, **kw):
    return {"d": d, "valley": valley, "k": 5, "pass_rate": 0.9, "gen_fail": False, "T": T, "c_fail": T is None,
            "valley_t": 9.3, **kw}


def _fake(P, sets, a_d, b_d, T_A, boot_d, nmock=50):
    res = {}
    for s in sets:
        if s["part"] == "A":
            res[s["k"]] = [_mock(a_d[s["null"]] + 0.001 * j, T=T_A[s["null"]] + 0.01 * j) for j in range(nmock)]
        elif s["part"] == "B":
            res[s["k"]] = [_mock(b_d + 0.001 * j, T=0.1) for j in range(nmock)]
        else:
            res[s["k"]] = [_mock(boot_d + 0.0001 * j, d_k5=boot_d, valley_k5=True) for j in range(nmock)]
    return res


def _edata(P, d=0.15, Tdata=None, power_d=0.005, invalid=False):
    Tdata = Tdata or {"nodip": 500.0, "cap": 30.0}
    ed = {"null_ok_g": {(v, n): True for v in P["vfnull_variants"] for n in ("nodip", "cap")}}
    for F in P["vfnull_f"]:
        for v in P["vfnull_variants"]:
            ed[(float(F), v)] = {"d": d, "valley": True, "power_model_invalid": invalid,
                                 "power": {m: ([power_d] * 50, [True] * 50) for m in P["mechs"]},
                                 "T_data": dict(Tdata), "null_ok": {"nodip": True, "cap": True}}
    return ed


def test_evaluate_readings():
    P = _P()
    sets = run.vfnull_sets(P)
    # nodip mocks without valleys, cap mocks with d from 0.20 up; the data d 0.15 < d* = 0.202
    res = _fake(P, sets, {"nodip": 1.0, "cap": 0.20}, 0.10, {"nodip": 1.0, "cap": 2.0}, 0.15)
    for s in sets:
        if s["part"] == "A" and s["null"] == "nodip":
            for r in res[s["k"]]:
                r["valley"] = False
    ev = run.vfnull_evaluate(P, sets, res, {}, _edata(P))
    c = ev["variants"]["S15E"]["per_f"]["2.81"]
    assert abs(c["d_star"] - 0.202) < 1e-12 and c["q"]["nodip_rtau"] == 0.25 and c["reading_bin"] == run.KFREE_DISJOINT
    assert c["lrt"]["nodip"]["reading"] == run.VF_READ_DIP[0] and abs(c["lrt"]["nodip"]["p"] - 1 / 51) < 1e-12
    assert c["lrt"]["cap"]["reading"] == run.VF_READ_CAP[0]
    assert c["over_deconvolution"]["cap"]["reading"] == run.VF_OD[0] and c["over_deconvolution"]["cap"]["n_reach"] == 50
    assert c["over_deconvolution"]["cap"]["reading_p"] == run.VF_OD_P[1]
    assert c["bootstrap"]["reading"] == "stable under resampling" and c["bootstrap"]["agree_at_d_star"] == 1.0
    assert c["summary"] == run.VF_CAL_DISJOINT
    assert ev["label"] == f"at f = 2.4: {run.VF_CAL_DISJOINT}; at f = 2.81: {run.VF_CAL_DISJOINT}"
    # the data's T within the cap mocks' range: "D >= 0.255 is consistent", summary "mixed"
    ev2 = run.vfnull_evaluate(P, sets, res, {}, _edata(P, Tdata={"nodip": 500.0, "cap": 2.2}))
    c2 = ev2["variants"]["S15N"]["per_f"]["2.4"]
    assert c2["lrt"]["cap"]["reading"] == run.VF_READ_CAP[1] and c2["summary"] == run.VF_MIXED
    # data d above d*: not almost disjoint; with the cap consistent: "not almost disjoint (calibrated)"
    ev3 = run.vfnull_evaluate(P, sets, res, {}, _edata(P, d=0.23, Tdata={"nodip": 500.0, "cap": 2.2}))
    c3 = ev3["variants"]["S15E"]["per_f"]["2.4"]
    assert c3["reading_bin"] == run.KFREE_NOT and c3["over_deconvolution"]["cap"]["reading"] == run.VF_OD[0]
    assert c3["bootstrap"]["reading"] == "unstable"            # the replicates (0.15) are almost disjoint, the data not
    assert c3["summary"] == run.VF_MIXED_BOOT                  # gate 1: both calibrated labels need a stable bootstrap
    # with replicates that agree (d 0.24 > d*): "not almost disjoint (calibrated)"
    res_b = _fake(P, sets, {"nodip": 1.0, "cap": 0.20}, 0.10, {"nodip": 1.0, "cap": 2.0}, 0.24)
    for s in sets:
        if s["part"] == "A" and s["null"] == "nodip":
            for r in res_b[s["k"]]:
                r["valley"] = False
    c3b = run.vfnull_evaluate(P, sets, res_b, {}, _edata(P, d=0.23, Tdata={"nodip": 500.0, "cap": 2.2}))
    assert c3b["variants"]["S15E"]["per_f"]["2.4"]["summary"] == run.VF_CAL_NOT
    # power too low: cannot resolve; invalid power model too
    ev4 = run.vfnull_evaluate(P, sets, res, {}, _edata(P, power_d=0.5))
    assert ev4["variants"]["S15E"]["per_f"]["2.4"]["summary"] == run.KFREE_CANNOT
    ev5 = run.vfnull_evaluate(P, sets, res, {}, _edata(P, invalid=True))
    assert ev5["variants"]["S15E"]["per_f"]["2.4"]["reading_bin"] == run.KFREE_CANNOT
    # an exploration gives no reading
    Px = dict(P, vfnull_alpha=0.1)
    ev6 = run.vfnull_evaluate(Px, sets, res, {}, _edata(P))
    assert ev6["label"] == run.VF_EXPLORATION and "computed_labels_not_used" in ev6


def test_evaluate_failures():
    P = _P()
    sets = run.vfnull_sets(P)
    res = _fake(P, sets, {"nodip": 0.6, "cap": 0.2}, 0.10, {"nodip": 1.0, "cap": 2.0}, 0.15)
    kA = [s["k"] for s in sets if s["part"] == "A" and s["F"] == 2.4 and s["variant"] == "S15E"]
    # a generator failure in one part-A set (the others cut, incomplete) -> not evaluable (generator)
    r2 = {k: list(v) for k, v in res.items()}
    r2[kA[1]] = r2[kA[1]][:3] + [{"gen_fail": True, "d": None, "valley": None, "k": None, "pass_rate": None}]
    for k in kA[2:]:
        r2[k] = r2[k][:1]
    c = run.vfnull_evaluate(P, sets, r2, {}, _edata(P))["variants"]["S15E"]["per_f"]["2.4"]
    assert c["reading_bin"] == selaux.ERRCAL_GENERATOR and c["summary"] == selaux.ERRCAL_GENERATOR
    assert c["lrt"]["cap"]["reading"] == selaux.ERRCAL_GENERATOR and c["bootstrap"]["reading"] == run.VF_NO_DSTAR
    r2[kA[1]][-1]["fit_fail"] = True
    c = run.vfnull_evaluate(P, sets, r2, {}, _edata(P))["variants"]["S15E"]["per_f"]["2.4"]
    assert c["reading_bin"] == run.KFREE_FIT
    # incomplete without a failure is a code error
    r3 = {k: list(v) for k, v in res.items()}
    r3[kA[0]] = r3[kA[0]][:10]
    with pytest.raises(RuntimeError):
        run.vfnull_evaluate(P, sets, r3, {}, _edata(P))
    # non-finite d
    r4 = {k: [dict(x) for x in v] for k, v in res.items()}
    r4[kA[0]][0]["d"] = float("nan")
    assert run.vfnull_evaluate(P, sets, r4, {}, _edata(P))["variants"]["S15E"]["per_f"]["2.4"]["reading_bin"] == \
        selaux.ERRCAL_NONFINITE
    # more than 5 c_fail mocks in a cap set -> the cap LRT is not evaluable; the bin reading still evaluates
    r5 = {k: [dict(x) for x in v] for k, v in res.items()}
    kcap = [s["k"] for s in sets if s["part"] == "A" and s["F"] == 2.4 and s["variant"] == "S15E" and s["null"] == "cap"]
    for x in r5[kcap[0]][:6]:
        x.update({"T": None, "c_fail": True})
    c = run.vfnull_evaluate(P, sets, r5, {}, _edata(P))["variants"]["S15E"]["per_f"]["2.4"]
    assert c["lrt"]["cap"]["reading"] == run.VF_CFIT and c["lrt"]["nodip"]["reading"] == run.VF_READ_DIP[0]
    assert c["reading_bin"] == run.KFREE_DISJOINT
    assert c["summary"] == "almost disjoint (calibration incomplete: cap likelihood ratio not evaluable)"
    # a missing null latent at F: its part-A sets are skipped up front, the (F, variant) is not evaluable (constrained
    # fits); part B needs only the null at g, so its 3-of-50 reading is still evaluated (p_OD needs T_data at F)
    nullat = {(f, v, n): (5, None) for f in (2.0, 2.4, 2.81) for v in ("S15E", "S15N") for n in ("nodip", "cap")}
    del nullat[(2.81, "S15N", "nodip")]
    sk = run.vfnull_skipped(sets, nullat, [("nodip", 0.9), ("cap", 0.25)], 2.0)
    assert sk == {s["k"] for s in sets if s["part"] == "A" and s["F"] == 2.81 and s["variant"] == "S15N"}
    del nullat[(2.0, "S15E", "cap")]
    sk2 = run.vfnull_skipped(sets, nullat, [("nodip", 0.9), ("cap", 0.25)], 2.0)
    assert sk2 - sk == {s["k"] for s in sets if s["part"] == "B" and s["variant"] == "S15E" and s["null"] == "cap"}
    r7 = {k: v for k, v in res.items() if k not in sk}
    ed = _edata(P)
    ed["skipped"] = sorted(sk)
    ed[(2.81, "S15N")]["null_ok"]["nodip"] = False
    ed[(2.81, "S15N")]["T_data"]["nodip"] = None
    ev7 = run.vfnull_evaluate(P, sets, r7, {}, ed)
    c = ev7["variants"]["S15N"]["per_f"]["2.81"]
    assert c["reading_bin"] == run.VF_CFIT and c["lrt"]["cap"]["reading"] == run.VF_CFIT
    assert c["summary"] == run.VF_CFIT
    assert c["over_deconvolution"]["nodip"]["reading"] == run.VF_OD[0]
    assert c["over_deconvolution"]["nodip"]["reading_p"] == run.VF_CFIT
    assert c["over_deconvolution"]["cap"]["reading_p"] == run.VF_OD_P[1]
    assert sum(r["skipped"] for r in ev7["per_set"]) == 4
    ed["null_ok_g"][("S15N", "cap")] = False
    c = run.vfnull_evaluate(P, sets, r7, {}, ed)["variants"]["S15N"]["per_f"]["2.4"]
    assert c["over_deconvolution"]["cap"]["reading"] == run.VF_CFIT
    # more than 5 failed bootstrap replicates -> not evaluable (fits)
    r6 = {k: [dict(x) for x in v] for k, v in res.items()}
    kb = [s["k"] for s in sets if s["part"] == "boot" and s["F"] == 2.4 and s["variant"] == "S15E"]
    for x in r6[kb[0]][:6]:
        x.update({"fit_fail": True, "d": None, "valley": None, "k": None})
    assert run.vfnull_evaluate(P, sets, r6, {}, _edata(P))["variants"]["S15E"]["per_f"]["2.4"]["bootstrap"]["reading"] \
        == selaux.ERRMM_FITS


def test_check_a_on_synthetic_records():
    """A record built from fits on a synthetic bin passes; a changed BIC, d, K or params is caught."""
    P = dict(run.PARAMS, vfnull_f=[2.4], vfnull_variants=["S15N"])
    P2 = dict(P, kmax=6, nstart=2)
    C = run.Ctx(P2)
    age, err, rng = _bin(3, 3000)
    model = run.onedim(C, age, err, False, f=1.0)
    fits = run.fit_mixtures(C, model, model.cells.A, model.cells.w, 6, nstart=2, rng=rng)
    kb, bics = run.choose_k(fits, model.cells.nstar)
    th7 = None
    if kb == 6:
        th7 = model.fit_mixture(7, m0.mixture_starts(model.cells.A, model.cells.w, 7, 2, rng)).x
    v = run.vf_rule_d(C, fits[kb][0], kb, th7)
    rec = {"n": len(age), "fits": {str(K): list(map(float, t)) for K, (t, _) in fits.items()},
           "bic": {str(K): float(x) for K, x in bics.items()}, "k": int(kb), "d": float(v["d"]),
           "k5": (list(map(float, th7)) if th7 is not None else None)}
    power = [{"kind": "power", "f": 2.4, "variant": "S15N", "mech": m, "bin": 1, "d": [0.01] * 50,
              "valley": [True] * 50} for m in P["mechs"]]
    rk = {"status": "evaluated", "params": {k: v_ for k, v_ in P.items() if not k.startswith("vfnull_")}, "bins": [1],
          "data_fits": {"2.0": {"S15N": [rec]}, "2.4": {"S15N": [rec]}}, "per_set": power,
          "variants": {"S15N": {"per_f": {"2.4": {"bins": [{"power_model_invalid": False}]}}}}}
    models = {(2.0, "S15N"): (model, len(age)), (2.4, "S15N"): (model, len(age))}
    bad, nll, pw = run.vfnull_check_a(C, P, rk, models, 1)
    assert bad == [] and set(pw) == {(2.4, "S15N")} and set(nll) == set(models) and pw[(2.4, "S15N")]["_invalid"] is False
    rk_m = json.loads(json.dumps(rk))                 # gate 1: a missing power_model_invalid stops (no silent default)
    del rk_m["variants"]["S15N"]["per_f"]["2.4"]["bins"][0]["power_model_invalid"]
    assert run.vfnull_check_a(C, P, rk_m, models, 1)[0] == ["power_model_invalid.S15N@f=2.4"]
    rk2 = json.loads(json.dumps(rk))
    rk2["data_fits"]["2.4"]["S15N"][0]["bic"]["3"] += 1e-3
    rk2["data_fits"]["2.0"]["S15N"][0]["d"] += 1e-6
    bad2 = run.vfnull_check_a(C, P, rk2, models, 1)[0]
    assert "S15N@f=2.4.bic" in bad2 and "S15N@f=2.0.d" in bad2
    rk3 = json.loads(json.dumps(rk))
    rk3["per_set"] = rk3["per_set"][:1]
    assert run.vfnull_check_a(C, P, rk3, models, 1)[0] == ["power.S15N@f=2.4.rA"]
    assert run.vfnull_check_a(C, dict(P, kmax=5), rk, models, 1)[0] == ["r1_kfree.params"]
    assert run.vfnull_check_a(C, P, dict(rk, status="x"), models, 1)[0][0].startswith("r1_kfree.status")


class _Ctx:
    def __init__(self, results):
        self.saved, self.logs, self.record_suffix, self.results = {}, [], "", results

    def log(self, msg):
        self.logs.append(msg)

    def save(self, name, obj):
        self.saved[name] = json.loads(json.dumps(obj, default=float))


def test_main_end_to_end_on_a_synthetic_bin(tmp_path):
    """main_vfnull on a small synthetic catalogue with a synthetic R1-KFREE record built by r1_data_refit (an
    exploration: one mock per set, two replicates): check (a) passes, the data fits, the mocks and the evaluation run,
    nothing is written outside tmp_path, a second session replays the checkpoints and reproduces the data fits."""
    import pandas as pd
    rng = np.random.default_rng(11)
    n = 2500
    tau = np.concatenate([rng.normal(4.5, 1.2, n // 2), rng.normal(10.4, 0.6, n - n // 2)])
    age = np.clip(tau + rng.normal(0, 0.05 * tau), 0.3, 19.5)
    df = pd.DataFrame({"age": age, "eage": 0.05 * age, "feh": rng.uniform(-0.49, -0.31, n), "afe": 0.1,
                       "jphi": 1800.0})
    P = dict(run.PARAMS, parts=["vfnull"], vfnull_f=[2.4], vfnull_variants=["S15N"], vfnull_n_mock=1,
             vfnull_n_boot=2, nstart_r1_data=2, selfit_nstart=2, vfnull_lambdas=[1e3, 1e5])
    P6 = dict(P, kmax=6)
    C = run.Ctx(P6)
    Fl = run.flags(df, P)
    with np.errstate(divide="ignore", invalid="ignore"):
        rel = df["eage"].to_numpy() / df["age"].to_numpy()
    Fl = dict(Fl, s15=Fl["s15"] & (df["age"].to_numpy() > 0))
    mask = Fl["valid"] & (df["feh"].to_numpy() >= -0.5) & (df["feh"].to_numpy() < -0.3)
    coef = m0.pass_coefs(run._pass_table(P, df["age"].to_numpy()[mask], rel[mask], None, 1))
    data_fits = {}
    for f in (2.0, 2.4):
        x = run.r1_data_refit(C, df, Fl, 1, "S15N", coef, f, floor=0.1)
        data_fits[selaux.ffmt(f)] = {"S15N": [x]}
    power = [{"kind": "power", "f": 2.4, "variant": "S15N", "mech": m, "bin": 1, "d": [0.01] * 50,
              "valley": [True] * 50} for m in P["mechs"]]
    rk = {"status": "evaluated", "params": {k: v for k, v in P.items() if not k.startswith("vfnull_")}, "bins": [1],
          "data_fits": data_fits, "per_set": power,
          "variants": {"S15N": {"per_f": {"2.4": {"bins": [{"power_model_invalid": False}]}}}}}
    ctx = _Ctx(tmp_path / "explore")
    res = run.main_vfnull(ctx, P, store_root=tmp_path / "store", recorded={"r1_kfree": rk}, data=df)
    out = ctx.saved["r1_vfnull"]
    assert out["checks"]["reproduction_mismatches"] == []
    assert res["status"] == "exploration (no reading)" and out["label"] == run.VF_EXPLORATION
    assert set(out["data_fits"]) == {f"{f}_S15N_{nm}" for f in ("2.0", "2.4") for nm in ("nodip", "cap")}
    for rec in out["data_fits"].values():
        if rec["null_ok"]:
            assert rec["null"]["D"] >= rec["c"] and rec["T40"] >= 0
    assert len(out["per_set"]) == 4 + 2 + 2 and all(r["n_run"] == 1 for r in out["per_set"])
    cell = out["variants"]["S15N"]["per_f"]["2.4"]
    assert "computed_summary_not_used" in cell and cell["bootstrap"]["n"] == 2
    assert len(json.dumps(out)) < 1_000_000
    # a second session replays the checkpoints (no new mock) and must reproduce the data fits
    ctx2 = _Ctx(tmp_path / "explore")
    run.main_vfnull(ctx2, P, store_root=tmp_path / "store", recorded={"r1_kfree": rk}, data=df)
    assert ctx2.saved["r1_vfnull"]["per_set"] == out["per_set"]
    # a record that does not reproduce stops before any constrained fit
    rk_bad = json.loads(json.dumps(rk))
    rk_bad["data_fits"]["2.4"]["S15N"][0]["d"] += 0.01
    ctx3 = _Ctx(tmp_path / "explore")
    r3 = run.main_vfnull(ctx3, P, store_root=tmp_path / "store3", recorded={"r1_kfree": rk_bad}, data=df)
    assert r3["status"] == "not evaluable (reproduction)" and not (tmp_path / "store3").exists()


def test_summary_rule():
    D, N = run.KFREE_DISJOINT, run.KFREE_NOT
    req, cons = run.VF_READ_CAP
    st, un = "stable under resampling", "unstable"
    assert run.vf_summary(D, req, st, run.VF_READ_DIP[0]) == run.VF_CAL_DISJOINT
    assert run.vf_summary(N, cons, st, run.VF_READ_DIP[1]) == run.VF_CAL_NOT
    assert run.vf_summary(D, cons, st, run.VF_READ_DIP[0]) == run.VF_MIXED
    assert run.vf_summary(N, req, st, run.VF_READ_DIP[0]) == run.VF_MIXED
    assert run.vf_summary(D, req, un, run.VF_READ_DIP[0]) == run.VF_MIXED_BOOT
    assert run.vf_summary(N, cons, un, run.VF_READ_DIP[0]) == run.VF_MIXED_BOOT
    assert run.vf_summary(N, cons, selaux.ERRMM_FITS, run.VF_CFIT) == \
        "not almost disjoint (calibration incomplete: nodip likelihood ratio, bootstrap not evaluable)"
    assert run.vf_summary(run.KFREE_CANNOT, req, st, run.VF_READ_DIP[0]) == run.KFREE_CANNOT
    assert run.vf_summary(run.VF_CFIT, None, run.VF_NO_DSTAR, None) == run.VF_CFIT


def test_polish_joins_the_unconstrained_minimum():
    """Gate 1: an unpenalised fit from each accepted constrained solution enters NLL_u*; with poor rule fits the polish
    improves NLL_u* and T stays >= 0."""
    P = dict(_P(), vfnull_k_lrt=[2, 3])
    C = run.Ctx(P)
    age, err, rng = _bin()
    model = run.onedim(C, age, err, False, f=1.0)
    good = run.fit_mixtures(C, model, model.cells.A, model.cells.w, 3, nstart=4, rng=rng)
    bad = {}
    for K in (1, 2, 3):                               # deliberately poor "rule" fits (one far-off start, no optimiser)
        th = np.concatenate([np.linspace(13.0, 15.0, K), np.full(K, np.log(4.0)), np.zeros(K - 1)])
        bad[K] = (th, float(model.mix_negll(th, K)[0]))
    cst = {K: good[K][0] for K in (2, 3)}
    cr = run.vf_mock_constrained(C, model, bad, cst, 0.25, np.random.default_rng(0))
    assert cr["polish_improved"] and cr["nll_u"] < cr["nll_u_rule"] - 1.0 and cr["T"] >= 0
    cr2 = run.vf_mock_constrained(C, model, good, cst, 0.25, np.random.default_rng(0))
    assert cr2["nll_u"] <= cr2["nll_u_rule"] and cr2["T"] >= 0
    assert run.vf_polish(model, 3, good[3][0]) <= good[3][1] + 1e-6
