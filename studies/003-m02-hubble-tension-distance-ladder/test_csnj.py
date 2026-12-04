"""Offline tests of R2-RE-SN-J (README section 2, addendum 2026-12-03, T-080) on synthetic data only: the injections,
the region count, the frequencies and ratio, the readings, the weighted scan, the checkpoints, the fixed values and
the block end to end on a small system (checks J1 and J2 against R2-RE-SN and R2-RE-SN-SC runs on the same system)."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import csn  # noqa: E402
import csnj  # noqa: E402
import csnsc  # noqa: E402
import nu  # noqa: E402
import test_sn  # noqa: E402
from test_sn import ladder  # noqa: E402,F401  (fixture)

RUN = test_sn.RUN


def test_params_match_the_fixed_values():
    assert not csnj.preregistered_problems(RUN.PARAMS)
    assert RUN.PARAMS["csj_check"] is False and RUN.PARAMS["csj_only"] is False
    assert csnj.preregistered_problems(dict(RUN.PARAMS, csj_nu=3)) == ["csj_nu"]


def test_pt_injection_variance_and_structure():
    ns, nh = 4, 3
    KW = np.eye(ns + nh)
    Zs = csn.design(ns, [[0, 1], [2], [3]])
    Zh = csn.design(nh, [[0], [1], [2]])
    P = dict(RUN.PARAMS)
    draws = (np.zeros(ns + nh), np.ones(3), np.zeros(3), None)
    u = csnj.inj_pt(KW, ns, Zs, Zh, draws, P, 5)
    assert u[0] == u[1] and np.all(u[ns:] == 0)                  # one offset per SN group; HF part from b_hf only
    g = np.random.default_rng(P["csj_seeds"]["t"] + 5).chisquare(4, size=3)
    assert np.allclose(u[[0, 2, 3]], P["csn_tau_ref"] * np.sqrt(0.5) / np.sqrt(g / 4))
    # variance matches (P): t_nu scaled by sqrt((nu-2)/nu) has variance tau_ref^2
    rng = np.random.default_rng(0)
    z = rng.standard_normal(200_000) / np.sqrt(rng.chisquare(4, 200_000) / 4) * np.sqrt(0.5)
    assert abs(z.var() - 1.0) < 0.1


def test_or_draw_ranges_and_determinism():
    P = dict(RUN.PARAMS)
    draws = [csnj.or_draw(P, s, 37) for s in range(400)]
    assert draws[3] == csnj.or_draw(P, 3, 37)
    js, mags, signs = zip(*draws)
    assert min(js) >= 0 and max(js) <= 36 and len(set(js)) > 30
    assert 0.2 <= min(mags) and max(mags) <= 0.5 and set(signs) == {1.0, -1.0}


def test_region_frequency_ratio_and_readings():
    P = dict(RUN.PARAMS)
    assert csnj.in_region(2.07, 0.0003, 2.0720, 0.0003, 1e-6) is False      # D below D_data - tie
    assert csnj.in_region(2.0719995, 0.0003005, 2.0720, 0.0003, 1e-6) is True
    assert csnj.jeffreys(0, 500) == pytest.approx(0.5 / 501)
    k = {"P": 0, "PT": 2, "OR": 5}
    assert csnj.reading(k, 100.0, P) == csnj.READ_RARE
    k = {"P": 0, "PT": 2, "OR": 40}
    assert csnj.reading(k, 10.0, P) == csnj.READ_FAV and csnj.reading(k, 9.99, P) == csnj.READ_MILD
    assert csnj.reading(k, 3.0, P) == csnj.READ_MILD and csnj.reading(k, 2.99, P) == csnj.READ_NONE
    assert csnj.reading(k, 1 / 3 + 1e-9, P) == csnj.READ_NONE and csnj.reading(k, 1 / 3, P) == csnj.READ_DIFF


def test_table_counts_and_bands():
    P = dict(RUN.PARAMS)
    data = {"D": 2.0, "M": 0.001}
    mk = lambda D, M, **kw: {"D": D, "M": M, "h": kw.pop("h", "A"), "bound": kw.pop("bound", False), **kw}
    res = {"P": [mk(3, 0.5), mk(1, 0), mk(2.5, 0.0005)],
           "PT": [mk(3, 0.0, bound=True), mk(0.1, 0.0)],
           "OR": [mk(3, 0, host="A", mag=0.25, sign=1.0, D_off=0.0),
                  mk(4, 0.001, h="B", host="A", mag=0.45, sign=-1.0, D_off=0.001),
                  mk(1, 0, host="C", mag=0.35, sign=1.0, D_off=0.5)]}
    tab, k, r = csnj.table_of(res, data, P)
    assert k == {"P": 1, "PT": 0, "OR": 2}
    assert tab["PT"]["n_excluded_bound"] == 1 and tab["PT"]["n_included"] == 1
    assert r == pytest.approx((2.5 / 4) / max(1.5 / 4, 0.5 / 2))
    assert tab["OR"]["k_by_band"] == {"[0.2,0.3)": 1, "[0.3,0.4)": 0, "[0.4,0.5]": 1}
    assert tab["OR"]["k_by_sign"] == {"+": 1, "-": 1}
    assert tab["OR"]["first_minimiser_is_offset_host"] == pytest.approx(1 / 3)
    assert tab["OR"]["offset_host_attains_M"] == pytest.approx(2 / 3)
    assert tab["OR"]["r_by_band"]["[0.2,0.3)"] == pytest.approx((1.5 / 2) / max(1.5 / 4, 0.5 / 2))


def test_weighted_scan():
    pts = [{"a": 1, "b": 1, "c": 1, "D": 2.0, "m2l_two": 10.0}, {"a": 2, "b": 1, "c": 1, "D": 0.4, "m2l_two": 6.0},
           {"a": 0.5, "b": 1, "c": 1, "D": 5.0, "m2l_two": 4.0}]
    s = csnj.weighted_scan(pts, 3445.0, 3445)
    assert s["with_cepheid_term"]["top"]["a"] == 1 and s["with_cepheid_term"]["weight_D_ge_4"] < 1e-50
    assert s["stack_only"]["top"]["a"] == 0.5
    w = np.exp(-0.5 * (np.array([10.0, 6.0, 4.0]) - 4.0))
    w /= w.sum()
    assert s["stack_only"]["weighted_mean_D"] == pytest.approx(w @ [2.0, 0.4, 5.0])


def test_checkpoint_resume(tmp_path):
    ck = csnj.Checkpoint(tmp_path, "k")
    ck.add(0, {"P": {"D": 1.0}})
    ck.add(1, {"P": {"D": 2.0}})
    ck2 = csnj.Checkpoint(tmp_path, "k")
    assert ck2.read_back == 2 and ck2.done[1]["P"]["D"] == 2.0
    with open(ck2.path, "a", encoding="utf-8") as fh:
        fh.write('{"s": 2, "P": {"D"')               # a write cut by an interruption
    ck3 = csnj.Checkpoint(tmp_path, "k")
    assert ck3.read_back == 2 and ck3.dropped == 1
    ck3.add(2, {"P": {"D": 3.0}})
    assert csnj.Checkpoint(tmp_path, "k").read_back == 3
    assert csnj.checkpoint_key(RUN.PARAMS, "a") != csnj.checkpoint_key(RUN.PARAMS, "b")
    assert csnj.checkpoint_key(dict(RUN.PARAMS, csj_check=True), "a") == csnj.checkpoint_key(RUN.PARAMS, "a")


def test_csj_summary_from_file(tmp_path):
    assert RUN.csj_summary_from_file(tmp_path)["status"].startswith("not run")
    (tmp_path / "r2_re_sn_j.json").write_text(json.dumps({"status": "evaluated", "reading": "x", "r": 2.0, "k": {}}),
                                              encoding="utf-8")
    assert RUN.csj_summary_from_file(tmp_path)["reading"] == "x"


def test_preflight_refusals(tmp_path, monkeypatch):
    class Ctx:
        results = tmp_path

        def log(self, m):
            pass
    P = dict(RUN.PARAMS, csj_check=True, csj_only=True)
    for k_ in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        monkeypatch.setenv(k_, "1")
    with pytest.raises(ValueError, match="csj_check"):
        RUN.csj_preflight(Ctx(), dict(P, csj_check=False))
    with pytest.raises(RuntimeError, match="fixed values"):
        RUN.csj_preflight(Ctx(), dict(P, csj_n_mocks=10))
    with pytest.raises(RuntimeError, match="run the full study first"):
        RUN.csj_preflight(Ctx(), P)
    (tmp_path / "summary.json").write_text("{}", encoding="utf-8")
    (tmp_path / "r2_re_sn_j.json").write_text(json.dumps({"stage": "full", "settings": {}}), encoding="utf-8")
    with pytest.raises(RuntimeError, match="csj_rerun_reason"):
        RUN.csj_preflight(Ctx(), P)
    monkeypatch.setenv("OMP_NUM_THREADS", "4")
    with pytest.raises(RuntimeError, match="one thread"):
        RUN.csj_preflight(Ctx(), P)


def test_block_end_to_end_small(ladder, monkeypatch, tmp_path):
    lad = ladder
    names = list(lad["names"])
    names[5] = csnsc.OFFSET_HOST
    t6 = {(csnsc.OFFSET_HOST if k == lad["names"][5] else k): v for k, v in lad["t6"].items()}
    sn_out, _ = test_sn._run_small(dict(lad, names=names, t6=t6), monkeypatch, n_mocks=3, repro_ok=True)
    P = {**RUN.PARAMS, **csn.PREREGISTERED, "csn_n_mocks": 3, "csn_grid_step": 0.05, "csj_n_mocks": 3}
    sc = csnsc.run(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], names, t6, P, lambda m: None,
                   sn_out, test_sn._consts())
    assert sc["status"] == "evaluated"
    grid = [dict(p, m2l_two=p.get("m2l_two", 0.0)) for p in sc["grid"]["points"]]
    sc = dict(sc, grid=dict(sc["grid"], points=grid))
    args = (lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], names, t6, P)
    out = csnj.run(*args, lambda m: None, sn_out, sc, {"chi2": 3445.0, "dof": 3445}, test_sn._consts(), tmp_path)
    assert out["status"] == "evaluated", out["checks"]
    assert out["checks"]["J1"]["ok"] and out["checks"]["J2"]["ok"]
    assert out["data"]["D"] == pytest.approx(sc["data"]["D"], abs=1e-6)
    assert out["data"]["M"] == pytest.approx(min(v["D"] for v in sc["loo"]["hosts"].values()), abs=1e-6)
    assert set(out["table"]) == set(csnj.INJECTIONS) and len(out["mocks"]["OR"]) == 3
    assert out["checkpoint"]["read_back"] == 0 and "path" not in out["checkpoint"]
    assert all("D_off" in m for m in out["mocks"]["OR"])
    again = csnj.run(*args, lambda m: None, sn_out, sc, {"chi2": 3445.0, "dof": 3445}, test_sn._consts(), tmp_path)
    assert again["checkpoint"]["read_back"] == 3 and again["k"] == out["k"]       # resumed from the checkpoints
    json.dumps(nu.json_like(out))
    bad = dict(sc, data=dict(sc["data"], D=sc["data"]["D"] + 1.0))
    out2 = csnj.run(*args, lambda m: None, sn_out, bad, {"chi2": 1.0, "dof": 1}, test_sn._consts(), tmp_path / "x")
    assert out2["status"] == "not evaluable" and out2["checks"]["problem"].startswith("J1")
