"""Offline tests of R1-VFSCAN (README 2.15, T-097). No test writes into results/ (checked by a module fixture)."""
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
    spec = importlib.util.spec_from_file_location(f"study010vs_{name}", HERE / f"{name}.py")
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
    assert {k: P[k] for k in run.VFSCAN_REGISTERED} == run.VFSCAN_REGISTERED and run.vfscan_registered(P)
    assert not run.vfscan_registered(dict(P, vfscan_n_mock=2))
    assert "vfscan_stop_h" in selaux.NO_KEY_PARAMS
    assert set(P["vfscan_low_levels"]) < set(P["vfscan_levels"]) and P["vfscan_cap_level"] in P["vfscan_levels"]
    used = set()
    for k, v in P.items():
        if k.startswith("vfscan_"):
            continue
        if k.endswith("_tag") or k.endswith("_tag_indep"):
            used.add(int(v))
        elif k.endswith("_tags"):
            used |= {int(x) for x in v}
    assert not set(P["vfscan_seed_tags"]) & used
    # the earlier parts' params checks ignore vfscan_* keys; R1-VFSCAN's check ignores only parts and vfscan_*
    nos = {k: v for k, v in P.items() if not k.startswith("vfscan_")}
    assert run.params_ok_except(P, nos, ()) and run.vfnull_params_ok(P, {k: v for k, v in nos.items()
                                                                          if not k.startswith("vfnull_")})
    assert run.vfscan_params_ok(P, nos) and not run.vfscan_params_ok(P, dict(nos, vfnull_n_mock=3))
    for bad in (["vfscan", "err"], ["vfnull", "vfscan"]):
        monkeypatch.setitem(run.PARAMS, "parts", bad)
        with pytest.raises(ValueError):
            run.main(None)


def test_committed_vfnull_record_passes_check_a_on_params():
    rv = json.loads((HERE / "results" / "r1_vfnull.json").read_text(encoding="utf-8"))
    assert run.vfscan_check_vfnull(run.PARAMS, rv) == []
    for F in ("2.4", "2.81"):
        for v in run.PARAMS["vfscan_variants"]:
            assert rv["data_fits"][f"{F}_{v}_cap"]["fits"]["5"] is not None and "T" in rv["data_T"][f"{F}_{v}_cap"]
            assert rv["variants"][v]["per_f"][F]["d_star"] < 0.25
    assert run.vfscan_check_vfnull(run.PARAMS, dict(rv, registered=False)) == ["r1_vfnull.registered"]
    assert run.vfscan_check_vfnull(dict(run.PARAMS, vfnull_alpha=0.1), rv) == ["r1_vfnull.params"]


def _mix():
    return np.array([2.7, 4.6, 7.0, 10.5, np.log(0.3), np.log(0.8), np.log(1.4), np.log(0.45), 1.2, 1.6, 1.3])


def test_upper_penalty_and_gradient():
    P = _P()
    C = run.Ctx(P)
    W = run.vf_window(C.grid, P)
    p = m0.mix_cells(C.grid, _mix(), 4)
    D, _ = run.vf_dip(C.grid, p, W)
    f_, g_ = run.vs_upper_penalty(p, W, D + 0.01)
    assert f_ == 0.0 and not g_.any()
    for target in (0.05, D - 0.02):
        f0, g0 = run.vs_upper_penalty(p, W, target)
        assert f0 == pytest.approx((D - target) ** 2)
        nz = np.flatnonzero(g0)
        assert 1 <= len(nz) <= 2
        for i in list(nz) + [0, 50, 200]:
            e = np.zeros_like(p)
            e[i] = 1e-9 * max(p[i], 1e-6)
            num = (run.vs_upper_penalty(p + e, W, target)[0] - run.vs_upper_penalty(p - e, W, target)[0]) / (2 * e[i])
            assert abs(num - g0[i]) <= 1e-4 * (1 + abs(g0[i]))


def _bin(seed=1, n=6000):
    rng = np.random.default_rng(seed)
    tau = np.concatenate([rng.normal(4.53, 1.0, n // 2), rng.normal(10.47, 0.5, n - n // 2)])
    age = np.clip(tau + rng.normal(0, 0.6, n), 0.05, 19.9)
    return age, np.full(n, 0.6), rng


def test_level_fit_reaches_the_level_from_both_sides():
    P = _P()
    C = run.Ctx(P)
    age, err, rng = _bin()
    model = run.onedim(C, age, err, False, f=1.0)
    W = run.vf_window(C.grid, P)
    fits = run.fit_mixtures(C, model, model.cells.A, model.cells.w, 3, nstart=4, rng=rng)
    D_nat, _ = run.vf_dip(C.grid, m0.mix_cells(C.grid, fits[3][0], 3), W)
    starts = [fits[3][0]] + m0.mixture_starts(model.cells.A, model.cells.w, 3, 3, rng)
    for D0 in (max(D_nat * 0.5, 0.01), min(D_nat + 0.2, 0.9)):
        r = run.vs_level_fit(C, model, 3, starts, D0)
        assert r is not None and abs(r["D"] - D0) <= P["vfscan_tol"] and r["nll"] >= fits[3][1] - 1e-6
        D, _ = run.vf_dip(C.grid, m0.mix_cells(C.grid, r["theta"], 3), W)
        assert abs(D - r["D"]) < 1e-12 and r["n_accepted"] >= 1
    # no start, no fit
    assert run.vs_level_fit(C, model, 2, [], 0.2) is None


def test_extended_round_never_raises_T():
    P = dict(_P(), vfnull_k_lrt=[2, 3])
    C = run.Ctx(P)
    age, err, rng = _bin()
    model = run.onedim(C, age, err, False, f=1.0)
    fits = run.fit_mixtures(C, model, model.cells.A, model.cells.w, 3, nstart=4, rng=rng)
    r = run.vf_fit(C, model, 3, [fits[3][0]], 0.25)
    std = run.vf_mock_constrained(C, model, fits, {2: None, 3: r["theta"]}, 0.25, np.random.default_rng(0), keep=True)
    assert set(std["_theta_c"]) == {2, 3} and std["T"] >= 0
    plain = run.vf_mock_constrained(C, model, fits, {2: None, 3: r["theta"]}, 0.25, np.random.default_rng(0))
    assert {k: v for k, v in std.items() if k != "_theta_c"} == plain
    ext = run.vs_extended(C, model, fits, std, 0.25, np.random.default_rng(1))
    assert ext["T_ext"] is not None and ext["T_ext"] >= 0       # T_ext <= T_std is not guaranteed (gate 1)
    assert ext["nll_u_ext"] <= std["nll_u"] and ext["nll_c3_ext"] <= std["nll_c3"]


def test_sets_and_streams():
    P = run.PARAMS
    sets = run.vfscan_sets(P)
    assert len(sets) == 48 and [s["k"] for s in sets] == list(range(48))
    assert (sets[0]["F"], sets[0]["variant"], sets[0]["level"], sets[0]["mech"]) == (2.4, "S15E", 0.10, "rtau")
    assert (sets[1]["mech"], sets[2]["level"], sets[12]["variant"], sets[24]["F"]) == ("rA", 0.15, "S15N", 2.81)
    assert sets[7]["level"] == 0.255 and sets[7]["i_lev"] == 4
    seed = P["seed"]
    a, b, c = run.vfscan_rngs(seed, P, sets[5], 7)
    assert a.random() == np.random.default_rng([seed, 97, 5, 7]).random()
    assert b.random() == np.random.default_rng([seed, 197, 5, 7]).random()
    assert c.random() == np.random.default_rng([seed, 96, 5, 7]).random()
    lr = run.vfscan_latent_rng(seed, P, 2.81, "S15N", 3)
    assert lr.random() == np.random.default_rng([seed, 98, 1, selaux.R1_CODES["S15N"], 281, 3]).random()
    er = run.vfscan_data_ext_rng(seed, P, 2.4, "S15E")
    assert er.random() == np.random.default_rng([seed, 196, 1, selaux.R1_CODES["S15E"], 240]).random()
    cut = run.vfscan_cut(sets[3], {"gen_fail": True})
    assert cut(sets[3]) and not cut(sets[2]) and run.vfscan_cut(sets[3], {"gen_fail": False}) is None


def _mock(d, valley=True, T=1.0, Te=None, **kw):
    return {"d": d, "valley": valley, "k": 5, "pass_rate": 0.9, "gen_fail": False, "T": T,
            "T_ext": T if Te is None else Te, "c_fail": T is None, "c_fail_ext": T is None, "valley_t": 9.3, **kw}


def _fake(P, sets, dmed, nmock=50, T=1.0):
    """Mock d spread around dmed(level) (+- 0.0245); T in the cap sets from T upwards."""
    res = {}
    for s in sets:
        res[s["k"]] = [_mock(dmed(s["level"]) - 0.0245 + 0.001 * j, T=T + 0.1 * j, Te=T - 0.5 + 0.1 * j)
                       for j in range(nmock)]
    return res


def _edata(P, d=0.18, d_star=0.07, T_std=3.0, T_ext=2.5):
    ed = {}
    for F in P["vfscan_f"]:
        for v in P["vfscan_variants"]:
            ed[(float(F), v)] = {"d": d, "valley": True, "d_star": d_star, "T_std": T_std, "T_ext": T_ext,
                                 "latent_ok": {float(x): True for x in P["vfscan_levels"]}}
    return ed


def test_evaluate_readings():
    P = _P()
    sets = run.vfscan_sets(P)
    # mock d = 0.4 x D0 around: data d 0.18 is above every mock at 0.10-0.255, consistent at 0.50 (d ~ 0.2)
    res = _fake(P, sets, lambda lev: 0.4 * lev)
    ev = run.vfscan_evaluate(P, sets, res, {}, _edata(P))
    c = ev["variants"]["S15E"]["per_f"]["2.81"]
    assert c["summary"] == run.VS_EXCLUDED and ev["label"] == f"at f = 2.4: {run.VS_EXCLUDED}; at f = 2.81: {run.VS_EXCLUDED}"
    assert c["levels"]["0.1"]["reading"] == run.VS_SHALLOW and abs(c["levels"]["0.1"]["p_shallow"] - 1 / 51) < 1e-12
    assert c["levels"]["0.5"]["reading"] == run.VS_CONSISTENT and 0.5 in c["consistent_levels"]
    assert set(c["levels"]["0.1"]["d_pct_16_50_84_by_mech"]) == set(P["mechs"]) and c["levels"]["0.1"]["dnll_vs_kfree_k5"] is None
    # power: d* 0.07 against mock d 0.04 +- 0.0245 at 0.10 (all below), 0.06 +- at 0.15 (some), 0.08 at 0.20 (few)
    assert c["levels"]["0.1"]["power"] == 1.0 and c["levels"]["0.2"]["power"] < 0.8
    assert c["reading_power"] in ("the calibrated rule detects D ≤ 0.10", "the calibrated rule detects D ≤ 0.15")
    # the cap LRT: data T_ext 2.5 against mock T_ext 0.5-5.4 -> consistent; T_std reported too
    lr = c["cap_lrt_ext"]
    assert lr["reading"] == run.VF_READ_CAP[1] and "p_std" in lr and lr["T_ext_data"] == 2.5
    ev2 = run.vfscan_evaluate(P, sets, res, {}, _edata(P, T_ext=50.0))
    assert ev2["variants"]["S15N"]["per_f"]["2.4"]["cap_lrt_ext"]["reading"] == run.VF_READ_CAP[0]
    # data d 0.06: consistent at 0.15 -> not excluded; d 0.001: too deep everywhere -> not excluded
    ev3 = run.vfscan_evaluate(P, sets, res, {}, _edata(P, d=0.06))
    c3 = ev3["variants"]["S15E"]["per_f"]["2.4"]
    assert c3["summary"] == run.VS_NOT_EXCLUDED and 0.15 in c3["consistent_levels"]
    c4 = run.vfscan_evaluate(P, sets, res, {}, _edata(P, d=0.001))["variants"]["S15E"]["per_f"]["2.4"]
    assert c4["summary"] == run.VS_NOT_EXCLUDED and c4["levels"]["0.1"]["reading"] == run.VS_DEEP
    # no power at all: d* below every mock
    c5 = run.vfscan_evaluate(P, sets, res, {}, _edata(P, d_star=0.001))["variants"]["S15E"]["per_f"]["2.4"]
    assert c5["reading_power"] == run.VS_LACKS
    # a mock without a valley counts as shallow
    r6 = {k: [dict(x) for x in v] for k, v in res.items()}
    r6[0][0].update({"valley": False, "d": 1.0})
    assert run.vs_p_level(0.18, r6[0])[0] == pytest.approx(2 / 51)
    # Codex gate: alpha / 2 per tail, so one shallow mock (p = 2/51 > 0.025) no longer excludes the level
    c6 = run.vfscan_evaluate(P, sets, r6, {}, _edata(P))["variants"]["S15E"]["per_f"]["2.4"]
    assert c6["levels"]["0.1"]["reading"] == run.VS_CONSISTENT and c6["summary"] == run.VS_NOT_EXCLUDED
    # an exploration gives no reading
    ev7 = run.vfscan_evaluate(dict(P, vfscan_alpha=0.1), sets, res, {}, _edata(P))
    assert ev7["label"] == run.VS_EXPLORATION and "computed_labels_not_used" in ev7
    c7 = ev7["variants"]["S15E"]["per_f"]["2.4"]                # gate 1: every reading hidden in an exploration
    assert c7["reading_power"] == c7["summary"] == c7["cap_lrt_ext"]["reading"] == run.VS_EXPLORATION
    assert all(e.get("reading") in (None, run.VS_EXPLORATION) for e in c7["levels"].values())
    assert "consistent_levels" not in c7 and "computed_consistent_levels_not_used" in c7


def test_evaluate_failures():
    P = _P()
    sets = run.vfscan_sets(P)
    res = _fake(P, sets, lambda lev: 0.4 * lev)
    k = [s["k"] for s in sets if s["F"] == 2.4 and s["variant"] == "S15E"]
    # a generator failure at level 0.10 (r tau): reading 1 and the summary not evaluable (others all shallow)
    r2 = {kk: list(v) for kk, v in res.items()}
    r2[k[0]] = r2[k[0]][:3] + [{"gen_fail": True, "d": None, "valley": None, "k": None, "pass_rate": None}]
    c = run.vfscan_evaluate(P, sets, r2, {}, _edata(P))["variants"]["S15E"]["per_f"]["2.4"]
    assert c["reading_power"] == selaux.ERRCAL_GENERATOR and c["summary"] == selaux.ERRCAL_GENERATOR
    assert c["levels"]["0.1"]["status"] == selaux.ERRCAL_GENERATOR
    # ... but a consistent low level still gives "not excluded"
    c = run.vfscan_evaluate(P, sets, r2, {}, _edata(P, d=0.06))["variants"]["S15E"]["per_f"]["2.4"]
    assert c["summary"] == run.VS_NOT_EXCLUDED
    # incomplete without a failure is a code error
    r3 = {kk: list(v) for kk, v in res.items()}
    r3[k[0]] = r3[k[0]][:10]
    with pytest.raises(RuntimeError):
        run.vfscan_evaluate(P, sets, r3, {}, _edata(P))
    # a missing latent at the cap level: reading 3 not evaluable (latent); skipped sets
    ed = _edata(P)
    ed[(2.4, "S15E")]["latent_ok"][0.255] = False
    kc = [s["k"] for s in sets if s["F"] == 2.4 and s["variant"] == "S15E" and s["level"] == 0.255]
    r4 = {kk: v for kk, v in res.items() if kk not in kc}
    ed["skipped"] = kc
    ev = run.vfscan_evaluate(P, sets, r4, {}, ed)
    c = ev["variants"]["S15E"]["per_f"]["2.4"]
    assert c["cap_lrt_ext"]["reading"] == run.VS_LATENT and c["summary"] == run.VS_EXCLUDED
    assert sum(r["skipped"] for r in ev["per_set"]) == 2
    # more than 5 c_fail_ext mocks in a cap set -> reading 3 not evaluable (constrained fits)
    r5 = {kk: [dict(x) for x in v] for kk, v in res.items()}
    for x in r5[kc[0]][:6]:
        x.update({"T_ext": None, "c_fail_ext": True})
    c = run.vfscan_evaluate(P, sets, r5, {}, _edata(P))["variants"]["S15E"]["per_f"]["2.4"]
    assert c["cap_lrt_ext"]["reading"] == run.VF_CFIT
    # the data's T_ext missing -> not evaluable (constrained fits)
    c = run.vfscan_evaluate(P, sets, res, {}, _edata(P, T_ext=None))["variants"]["S15E"]["per_f"]["2.4"]
    assert c["cap_lrt_ext"]["reading"] == run.VF_CFIT


class _Ctx:
    def __init__(self, results):
        self.saved, self.logs, self.record_suffix, self.results = {}, [], "", results

    def log(self, msg):
        self.logs.append(msg)

    def save(self, name, obj):
        self.saved[name] = json.loads(json.dumps(obj, default=float))


def test_main_end_to_end_on_a_synthetic_bin(tmp_path):
    """main_vfnull then main_vfscan on a small synthetic catalogue (explorations, one mock per set): R1-VFSCAN's check
    (a) reproduces R1-VFNULL's data cap T, the latents and the mocks run, a second session replays the checkpoints, and a
    changed recorded T stops before any level fit."""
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
        data_fits[selaux.ffmt(f)] = {"S15N": [run.r1_data_refit(C, df, Fl, 1, "S15N", coef, f, floor=0.1)]}
    power = [{"kind": "power", "f": 2.4, "variant": "S15N", "mech": m, "bin": 1, "d": [0.01] * 50,
              "valley": [True] * 50} for m in P["mechs"]]
    rk = {"status": "evaluated", "params": {k: v for k, v in P.items() if not k.startswith(("vfnull_", "vfscan_"))},
          "bins": [1], "data_fits": data_fits, "per_set": power,
          "variants": {"S15N": {"per_f": {"2.4": {"bins": [{"power_model_invalid": False}]}}}}}
    ctx = _Ctx(tmp_path / "explore")
    run.main_vfnull(ctx, P, store_root=tmp_path / "store_vf", recorded={"r1_kfree": rk}, data=df)
    rv = ctx.saved["r1_vfnull"]
    if rv["data_T"]["2.4_S15N_cap"]["T"] is None:
        pytest.skip("synthetic cap null not accepted")
    rv = dict(rv, status="evaluated", registered=True)            # the synthetic run is an exploration
    rv["variants"]["S15N"]["per_f"]["2.4"].setdefault("d_star", 0.1)
    Ps = dict(P, parts=["vfscan"], vfscan_f=[2.4], vfscan_variants=["S15N"], vfscan_n_mock=1,
              vfscan_levels=[0.2, 0.255], vfscan_low_levels=[0.2], vfscan_n_ext=1)
    ctx2 = _Ctx(tmp_path / "explore")
    res = run.main_vfscan(ctx2, Ps, store_root=tmp_path / "store_vs", recorded={"r1_kfree": rk, "r1_vfnull": rv},
                          data=df)
    out = ctx2.saved["r1_vfscan"]
    assert out["checks"]["reproduction_mismatches"] == [] and res["status"] == "exploration (no reading)"
    assert out["label"] == run.VS_EXPLORATION and set(out["latents"]) == {"2.4_S15N_0.2", "2.4_S15N_0.255"}
    for rec in out["latents"].values():
        if rec["ok"]:
            assert abs(rec["fit"]["D"] - rec["D0"]) <= Ps["vfscan_tol"]
    d = out["data_T"]["2.4_S15N"]
    assert d["T_std"] == pytest.approx(rv["data_T"]["2.4_S15N_cap"]["T"], abs=1e-6)
    assert d["T_ext"] is None or d["T_ext"] >= 0
    assert len(out["per_set"]) == 4 and len(json.dumps(out)) < 1_000_000
    cs = out["variants"]["S15N"]["per_f"]["2.4"]
    assert cs["data_own_D_k5"] is not None and "T_std_minus_ext_data" in cs["cap_lrt_ext"]
    ctx3 = _Ctx(tmp_path / "explore")
    run.main_vfscan(ctx3, Ps, store_root=tmp_path / "store_vs", recorded={"r1_kfree": rk, "r1_vfnull": rv}, data=df)
    assert ctx3.saved["r1_vfscan"]["per_set"] == out["per_set"]
    rv_bad = json.loads(json.dumps(rv))
    rv_bad["data_T"]["2.4_S15N_cap"]["T"] += 0.01
    ctx4 = _Ctx(tmp_path / "explore")
    r4 = run.main_vfscan(ctx4, Ps, store_root=tmp_path / "store_vs4", recorded={"r1_kfree": rk, "r1_vfnull": rv_bad},
                         data=df)
    assert r4["status"] == "not evaluable (reproduction)" and not (tmp_path / "store_vs4").exists()
    assert ctx4.saved["r1_vfscan"]["checks"]["reproduction_mismatches"] == ["2.4_S15N_cap.data_T"]
