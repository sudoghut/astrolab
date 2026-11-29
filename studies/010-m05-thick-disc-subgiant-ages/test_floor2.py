"""Offline tests of R1-FLOOR2 (README 2.11, T-067 step 2): synthetic data and the committed records only; no
catalogue, no network, no formal run."""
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
    spec = importlib.util.spec_from_file_location(f"study010f2_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


selaux = _import("selaux")
run = _import("run")
m0 = run.m0                                   # the module run.py itself uses
VARS = selaux.R1_VARIANTS


def _committed(name):
    return json.loads((HERE / "results" / f"{name}.json").read_text(encoding="utf-8"))


def test_params_parts_guard_and_key(monkeypatch):
    P = run.PARAMS
    assert P["parts"] == ["err"]
    assert P["floor2_g"] == [1.0, 1.5] and P["floor2_bins_a"] == [0, 1, 2] and P["floor2_bins_b"] == [1, 2]
    assert (P["floor2_n_mock_a"], P["floor2_n_mock_b"], P["floor2_n_mock_reduced"]) == (50, 50, 30)
    assert P["floor2_budget_h"] == 10.0 and P["floor2_match_max"] == 10.0 and P["floor2_floor_wide"] == 0.3
    assert P["floor2_seed_tags"] == [67, 167, 68, 168, 69, 169] and P["floor2_f"] == 2.81
    assert "floor2_stop_h" in selaux.NO_KEY_PARAMS
    used = {P[k] for k in P if k.endswith("_tag") or k.endswith("_tag_indep")}
    assert not set(P["floor2_seed_tags"]) & used
    for bad in (["floor2", "err"], ["floor", "floor2"], ["orig", "floor2"]):
        monkeypatch.setitem(run.PARAMS, "parts", bad)
        with pytest.raises(ValueError):
            run.main(None)


def _two_peak_theta():
    # young broad component and a narrow old one, with a valley between (K = 2)
    return np.array([5.0, 10.6, np.log(1.5), np.log(0.3), np.log(0.3 / 0.7)])


def test_sharp_latent_is_monotone_with_a_cliff_and_normalised():
    grid = m0.Grid(0.05, 20.0)
    th = _two_peak_theta()
    p = m0.mix_cells(grid, th, 2)
    v = m0.valley(grid, p, lo=5.0, hi=11.0, side_mass=0.1, prom=0.1)
    ps, info = run.floor2_sharp_latent(grid, th, 2, v["t"])
    assert info["t_l"] < info["t_v"] < info["t_r"]
    assert run.floor2_latent_ok(ps, info)
    jl, jr = info["j_l"], info["j_r"]
    assert np.all(np.diff(ps[jl:jr + 1]) >= 0) and np.all(ps[jr + 1:] == 0) and abs(ps.sum() - 1) < 1e-12
    assert info["fill_mass"] > 0 and info["cliff_mass"] > 0
    # raw cell maxima: p[j-1] <= p[j] > p[j+1]
    assert p[jl - 1] <= p[jl] > p[jl + 1] and p[jr - 1] <= p[jr] > p[jr + 1]
    np.testing.assert_allclose(ps[:jl], p[:jl] / (p.sum() - info["cliff_mass"] + info["fill_mass"]), rtol=1e-9)
    bad = ps.copy()
    bad[jl + 1] = 0.0
    assert not run.floor2_latent_ok(bad / bad.sum(), info)
    with pytest.raises(RuntimeError):
        run.floor2_sharp_latent(grid, np.array([5.0, np.log(1.5)]), 1, 9.0)       # one peak: no flanking peaks


def test_cell_sampler_stays_in_cells():
    grid = m0.Grid(0.05, 20.0)
    ps = np.zeros(grid.n)
    ps[[10, 200]] = [0.25, 0.75]
    x = run.floor2_cell_sampler(grid, ps, np.random.default_rng(1))(4000)
    assert set(np.unique(np.floor(x / 0.05).astype(int))) <= {10, 200}
    assert abs(np.mean(x > 5) - 0.75) < 0.03


def _model(seed=3, n=2500):
    rng = np.random.default_rng(seed)
    tau = np.where(rng.random(n) < 0.7, rng.normal(5.0, 1.5, n), rng.normal(10.6, 0.3, n)).clip(0.3, 19.5)
    e = 0.08 * tau
    A = np.clip(tau + e * rng.standard_normal(n), 0.2, 19.8)
    grid = m0.Grid(0.05, 20.0)
    return m0.OneD(grid, m0.compress(A, 0.08 * A, s15=False, step_a=0.05, nclass=20, cut=0.15), sel="none")


def test_split_bounds_stop_crossing():
    K, t_v, wide = 3, 9.0, 0.3
    th0 = np.array([4.0, 8.9, 10.5, 0.4, 0.4, 0.4, 0.0, 0.0])
    b = run.floor2_split_bounds(th0, K, t_v, wide)
    assert b[0] == (-5.0, 9.0) and b[1] == (-5.0, 9.0) and b[2] == (9.0, 25.0)
    assert b[3][0] == np.log(0.1) and b[4][0] == np.log(0.1) and b[5][0] == np.log(0.3)
    model = _model()
    r = model.fit_mixture_min(K, [th0], lambda t: run.floor2_split_bounds(t, K, t_v, wide))
    assert r.x[0] <= t_v + 1e-12 and r.x[1] <= t_v + 1e-12 and r.x[2] >= t_v - 1e-12     # no crossing
    assert np.exp(r.x[5]) >= wide * (1 - 1e-9)


def test_fit_mixture_min_takes_the_pure_minimum():
    model = _model()
    starts = m0.mixture_starts(model.cells.A, model.cells.w, 2, 4, np.random.default_rng(2))
    fun = [model.fit_mixture_min(2, [s]).fun for s in starts]
    assert model.fit_mixture_min(2, starts).fun == min(fun)


def test_three_stages_nest_and_give_nonnegative_statistics():
    model = _model()
    C = run.Ctx(dict(run.PARAMS))
    rngs = {m: (np.random.default_rng([1, m]), np.random.default_rng([2, m])) for m in (1, 2, 3)}
    fits = run.floor2_stages(C, model, {1: {}, 2: {}, 3: {}}, 8.5, rngs, 2, 0.3)
    assert model.sigma_floor == 0.1
    st = run.floor2_stats(fits)
    for K in range(1, 6):
        assert fits[3][K][1] <= fits[2][K][1] + 1e-6 and fits[2][K][1] <= fits[1][K][1] + 1e-6
    assert st["T5_old"] >= -1e-6 and st["T5_all"] >= -1e-6 and st["T4_all"] >= -1e-6
    assert st["T5_all"] >= st["T5_old"] - 1e-6
    for K in (4, 5):                                   # stage 1 respects the wide floor on every component
        assert np.all(np.exp(fits[1][K][0][K:2 * K]) >= 0.3 * (1 - 1e-9))
    summ = run.floor2_summary(C, fits, model.cells.nstar, 8.5, 0.3)
    assert set(summ) >= {"T5_old", "T5_all", "T4_all", "k", "d", "pinned", "collapse"}
    with pytest.raises(RuntimeError, match="no old-assigned start"):
        run.floor2_stages(C, model, {1: {}, 2: {}, 3: {}}, 24.9, rngs, 2, 0.3)


def test_embed5_keeps_the_k4_mixture():
    th4 = np.array([3.0, 5.0, 8.0, 10.6, 0.1, 0.2, 0.3, np.log(0.3), 0.2, -0.1, 0.4])
    th5 = run.floor2_embed5(th4, 6.0)
    mu4, s4, w4 = m0.mix_unpack(th4, 4)
    mu5, s5, w5 = m0.mix_unpack(th5, 5)
    np.testing.assert_allclose(mu5[:4], mu4)
    np.testing.assert_allclose(s5[:4], s4)
    assert mu5[4] == 6.0 and s5[4] == pytest.approx(1.0) and w5[4] < 1e-5
    np.testing.assert_allclose(w5[:4] / w5[:4].sum(), w4, rtol=1e-9)


def test_theta_from_components_inverts_mix_unpack():
    th = np.array([3.0, 5.0, 10.6, 0.2, -0.5, np.log(0.3), 0.4, -1.0])
    mu, s, w = m0.mix_unpack(th, 3)
    back = run.floor2_theta_from_components([{"mu": a, "sigma": b, "weight": c} for a, b, c in zip(mu, s, w)])
    np.testing.assert_allclose(back, th, atol=1e-12)


def test_label_a_and_q_s():
    A, N = selaux.FLOOR2_A_REPRO, selaux.FLOOR2_A_NOT
    assert selaux.floor2_label_a(50, False, False, 3) == A and selaux.floor2_label_a(50, False, False, 2) == N
    assert selaux.floor2_label_a(30, False, False, 2) == A and selaux.floor2_label_a(30, False, False, 1) == N
    assert selaux.floor2_label_a(40, True, True, 9) is None                       # unsupported n first
    assert selaux.floor2_label_a(50, True, False, 9) == selaux.FLOOR2_NE_GEN
    assert selaux.floor2_label_a(50, False, True, 9) == selaux.FLOOR2_NE_NONFINITE
    assert selaux.floor2_q_s([0.3, 0.1]) is None and selaux.floor2_q_s([0.3, 0.1, 0.2, 0.5]) == 0.3


def test_reading_a_branches():
    A, N, G = selaux.FLOOR2_A_REPRO, selaux.FLOOR2_A_NOT, selaux.FLOOR2_NE_GEN
    assert selaux.floor2_reading_a(False, [(1.0, A), (1.5, A)]) is None
    assert selaux.floor2_reading_a(True, [(1.0, A), (1.5, N)]).startswith("the deciding dip is what")
    assert selaux.floor2_reading_a(True, [(1.0, N), (1.5, N)]).startswith("this gap-free sharp-edge latent does not")
    r = selaux.floor2_reading_a(True, [(1.0, G), (1.5, N)])
    assert "does not" in r and "g = 1.5 only" in r
    assert selaux.floor2_reading_a(True, [(1.0, None), (1.5, G)]) is None


def test_p_and_power():
    tw = [0.0, 0.5, 1.0, 2.0]
    assert selaux.floor2_p(1.5, tw) == pytest.approx((1 + 1) / 5)
    assert selaux.floor2_p(5.0, tw) == pytest.approx(1 / 5)
    tw50 = list(np.linspace(0, 1, 50))
    assert selaux.floor2_p(2.0, tw50) == pytest.approx(1 / 51)
    assert selaux.floor2_power([2.0, 3.0, 0.5, 0.99], tw50) == pytest.approx(0.75)   # 0.99: p = 2/51
    assert selaux.floor2_power([2.0, 3.0, 0.5, 0.95], tw50) == pytest.approx(0.5)    # 0.95: p = 4/51
    assert selaux.floor2_power([], tw50) is None


def test_label_b_order():
    L = selaux.floor2_label_b
    assert L(40, True, True, 9, 5, 0.01, 1.0) is None                              # unsupported n first
    assert L(50, True, True, 9, 5, 0.01, 1.0) == selaux.FLOOR2_NE_DATA
    assert L(50, False, True, 9, 5, 0.01, 1.0) == selaux.FLOOR2_NE_GEN
    assert L(50, False, False, 6, 5, 0.01, 1.0) == selaux.FLOOR2_NE_FITS
    assert L(50, False, False, 5, 5, 0.01, 0.1) == selaux.FLOOR2_B_NARROW          # p before power
    assert L(30, False, False, 0, 5, 0.2, 0.79) == selaux.FLOOR2_B_POWER
    assert L(50, False, False, 0, 5, 0.2, 0.80) == selaux.FLOOR2_B_COLLAPSE
    assert selaux.floor2_reading_b(selaux.FLOOR2_NE_DATA, False) is None
    assert "pinned" in selaux.floor2_reading_b(selaux.FLOOR2_B_COLLAPSE, True)


def test_sets_and_reduction():
    P = dict(run.PARAMS)
    ok = {(v, b): True for v in VARS for b in (1, 2)}
    sets = run.floor2_sets(P, [0, 1, 2], [1, 2], ok)
    a = [s for s in sets if s["part"] == "A"]
    c = [s for s in sets if s["part"] == "control"]
    b = [s for s in sets if s["part"] == "B"]
    assert len(a) == 36 and len(c) == 9 and len(b) == 12
    assert [s["k"] for s in c] == list(range(36, 45)) and [s["kb"] for s in b] == list(range(12))
    assert a[0] == {"k": 0, "part": "A", "g": 1.0, "variant": "S15E", "bin": 0, "mech": "rtau", "group": "A@S15E"}
    b2 = run.floor2_sets(P, [0, 1, 2], [1, 2], {**ok, ("S15N", 1): False})
    assert len([s for s in b2 if s["part"] == "B"]) == 10                         # data fit failed: no sets, kb kept
    first = {s["k"]: 20.0 for s in sets}                                          # 15.5 h, then 11.4 h: both cuts
    red = run.floor2_reduce(P, sets, first, 0.0, 50, 50)
    assert red["reduced"] and red["n_a"] == 30 and len(red["keep_k"]) == 57 - 15
    red2 = run.floor2_reduce(P, sets, {k: 5.0 for k in first}, 0.0, 50, 50)       # 57 x 49 x 5 s = 3.9 h
    assert not red2["reduced"] and red2["n_a"] == 50
    first3 = {s["k"]: (12.0 if s["part"] != "B" else 6.0) for s in sets}          # just above: dropping bin 0 suffices
    red3 = run.floor2_reduce(dict(P, floor2_budget_h=7.0), sets, first3, 0.0, 50, 50)
    assert red3["reduced"] and red3["n_a"] == 50 and len(red3["keep_k"]) == 42


def _fake_results(sets, n, a_d=0.3, b_wide=1.0, b_narrow=30.0):
    res = {}
    for s in sets:
        if s["part"] in ("A", "control"):
            res[s["k"]] = [{"gen_fail": False, "d": a_d + 0.001 * j, "valley": True, "k": 4, "valley_t": 10.2,
                            "n_sig_lo": 1, "pass_rate": 0.9} for j in range(n)]
        else:
            base = b_wide if s["truth"] == "wide" else b_narrow
            res[s["k"]] = [{"gen_fail": False, "stage_fail": False, "T5_old": base + 0.01 * j, "T5_all": base + 1,
                            "T4_all": base + 2, "pinned": False, "collapse": j % 2 == 0} for j in range(n)]
    return res


def test_evaluate_labels_size_and_no_private_fields():
    P = dict(run.PARAMS)
    sets = run.floor2_sets(P, [0, 1, 2], [1, 2], {(v, b): True for v in VARS for b in (1, 2)})
    lat = {(v, b): {"matched": b != 0, "dnll_match": 3.0} for v in VARS for b in (0, 1, 2)}
    data_b = {(v, b): {"T5_old": 20.0, "T5_all": 21.0, "T4_all": 22.0, "pinned": False, "stage_fail": False}
              for v in VARS for b in (1, 2)}
    dd = {(v, b): 0.24 for v in VARS for b in (0, 1, 2)}
    vt = {(v, b): 10.2 for v in VARS for b in (0, 1, 2)}
    ev = run.floor2_evaluate(P, sets, _fake_results(sets, 50), {}, lat, data_b, 50, 50, dd, vt)
    assert set(ev["labels_a"].values()) == {selaux.FLOOR2_A_NOT}                 # d from 0.30: never <= 0.24
    assert ev["part_b"]["S15N_1"]["label"] == selaux.FLOOR2_B_NARROW and ev["part_b"]["S15N_1"]["T5_old"]["power"] == 1.0
    assert ev["readings_a"]["S15N_1"].startswith("this gap-free") and ev["part_b"]["S15N_1"]["reading"]
    ev2 = run.floor2_evaluate(P, sets, _fake_results(sets, 50, a_d=0.1), {}, lat, data_b, 50, 50, dd, vt)
    assert set(ev2["labels_a"].values()) == {selaux.FLOOR2_A_REPRO}
    ev3 = run.floor2_evaluate(P, sets, _fake_results(sets, 40), {}, lat, data_b, 40, 40, dd, vt)
    assert set(ev3["labels_a"].values()) == {None} and ev3["part_b"]["Full_2"]["label"] is None
    db = dict(data_b)
    db[("Full", 2)] = {"stage_fail": True}
    ev4 = run.floor2_evaluate(P, sets, _fake_results(sets, 30), {}, lat, db, 30, 30, dd, vt)
    assert ev4["part_b"]["Full_2"]["label"] == selaux.FLOOR2_NE_DATA
    text = json.dumps(ev, default=float, indent=1, ensure_ascii=False)
    assert len(text) < 0.9 * 1024 ** 2
    keys = set()

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                keys.add(str(k))
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(json.loads(text))
    assert not any(k.startswith("_") for k in keys)


class _Ctx:
    def __init__(self, results):
        self.saved, self.logs, self.record_suffix, self.results = {}, [], "", results

    def log(self, msg):
        self.logs.append(msg)

    def save(self, name, obj):
        self.saved[name] = json.loads(json.dumps(obj, default=float))


def test_check_a_fails_on_other_data_and_on_params(tmp_path):
    """With a catalogue that is not the study's, the recorded NLLs are not reproduced: "not evaluable
    (reproduction)", no mock and no checkpoint folder; a params mismatch is caught the same way."""
    import pandas as pd
    rng = np.random.default_rng(5)
    n = 4000
    age = rng.uniform(1.0, 13.0, n)
    df = pd.DataFrame({"age": age, "eage": 0.08 * age, "feh": rng.uniform(-0.69, -0.11, n), "afe": 0.1,
                       "jphi": 1800.0})
    R = {n_: _committed(n_) for n_ in run.FLOOR2_READ}
    P = dict(run.PARAMS, parts=["floor2"])
    ctx = _Ctx(tmp_path)
    res = run.main_floor2(ctx, P, store_root=tmp_path / "store", recorded=R, data=df)
    assert res["status"] == "not evaluable (reproduction)"
    bad = ctx.saved["r1_floor2"]["checks"]["input_and_fit_mismatches"]
    assert any(x.endswith(".nll_wide") for x in bad) and not (tmp_path / "store").exists()
    ctx2 = _Ctx(tmp_path)
    run.main_floor2(ctx2, dict(P, kmax=5), store_root=tmp_path / "store", recorded=R, data=df)
    assert "r1_errcal.params" in ctx2.saved["r1_floor2"]["checks"]["input_and_fit_mismatches"]


def test_committed_records_rebuild_and_params():
    """The records the run reads have the structures it uses, and their params pass the check."""
    P = dict(run.PARAMS)
    rcal, rfl = _committed("r1_errcal"), _committed("r1_floor")
    assert run.params_ok_except(P, rcal["params"], ("errmm_", "floor_", "floor2_"))
    assert run.params_ok_except(P, rfl["params"], ("errmm_", "floor2_"))
    for v in VARS:
        for i in (0, 1, 2):
            row = rfl["variants"][v]["per_floor"]["0.3"]["bins"][i]
            th = run.floor2_theta_from_components(row["components"])
            assert th.shape == (11,) and row.get("k5_fit") is not None and "nll" in row
            assert "4" in rcal["data_fits"]["2.81"][v][i]["fits"] and rcal["data_fits"]["2.81"][v][i].get("k5")
