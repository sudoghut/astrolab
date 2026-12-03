"""Offline tests of R2-RE-SN-SC (README section 2, addendum 2026-12-03, T-073) on synthetic data only: the rescaled
stack equals R2-RE-SN's at a = b = c = 1 and stays positive definite; leave-one-out drops rows and empty groups; the
one-offset-host injection; the readouts and readings; the fixed values; the block end to end on a small system
(checks S1 and S2 against an R2-RE-SN run on the same system)."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import csn  # noqa: E402
import csnsc  # noqa: E402
import nu  # noqa: E402
import test_sn  # noqa: E402
from test_sn import ladder  # noqa: E402,F401  (fixture)

RUN = test_sn.RUN


def _parts(seed=0, ns=6, nh=5):
    rng = np.random.default_rng(seed)
    A = rng.standard_normal((ns + nh, ns + nh))
    W0 = A @ A.T + (ns + nh) * np.eye(ns + nh)
    B = rng.standard_normal((ns, 3))
    Prop = B @ B.T
    Zs = csn.design(ns, [[0, 1], [2], [3, 4], [5]])
    Zh = csn.design(nh, [[k] for k in range(nh)])
    return {"Css": W0[:ns, :ns], "Prop": Prop, "C_sh": W0[:ns, ns:], "C_hh": W0[ns:, ns:], "Zs": Zs, "Zh": Zh}


def test_scaled_stack_identity_and_positive_definite():
    pt = _parts()
    st1 = csnsc.scaled_stack(pt)
    ref = csn.Stack(pt["Css"] + pt["Prop"], pt["C_sh"], pt["C_hh"], pt["Zs"], pt["Zh"])
    assert np.allclose(st1.W, ref.W)
    for a in (0.5, 3):
        for b in (0.8, 1.2):
            for c in (0.9, 1.1):
                np.linalg.cholesky(csnsc.scaled_stack(pt, a, b, c).W)
    st = csnsc.scaled_stack(pt, 2.0, 0.8, 1.1)
    ns = 6
    assert np.allclose(st.W[:ns, :ns], 0.8 * pt["Css"] + 2.0 * pt["Prop"])
    assert np.allclose(st.W[:ns, ns:], np.sqrt(0.8 * 1.1) * pt["C_sh"])
    assert np.allclose(st.W[ns:, ns:], 1.1 * pt["C_hh"])


def test_leave_out_drops_rows_and_empty_groups():
    pt = _parts()
    st = csnsc.scaled_stack(pt, keep=np.array([0, 1, 3, 4, 5]))     # group [2] becomes empty
    assert st.ns == 5 and st.ZZs.shape == (5, 5)
    u = np.arange(11.0)
    assert np.allclose(csnsc.drop_rows(u, 6, np.array([0, 1, 3, 4, 5])), [0, 1, 3, 4, 5, 6, 7, 8, 9, 10])


def test_mock_o_adds_offset_on_the_host_rows_only():
    ns, nh = 4, 3
    KW = np.eye(ns + nh)
    Zs = csn.design(ns, [[0, 1], [2], [3]])
    Zh = csn.design(nh, [[0], [1], [2]])
    eps = np.zeros(ns + nh)
    draws = (eps, np.zeros(3), np.zeros(3), None)
    ind = np.array([0.0, 0.0, 1.0, 0.0])
    u = csnsc.mock_o(KW, ns, Zs, Zh, ind, draws, 0.3, 0.02)
    assert np.allclose(u, [0, 0, 0.3, 0, 0, 0, 0])
    draws = (eps, np.ones(3), np.ones(3), None)
    u = csnsc.mock_o(KW, ns, Zs, Zh, ind, draws, 0.0, 0.1)
    assert np.allclose(u, [0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1])


def test_percentile_inside_and_readings():
    assert csnsc.percentile([0, 0, 1, 2], 0.0) == 0.25                   # mid-rank: half of the 2 ties
    assert csnsc.percentile([0, 0, 1, 2], 1.5) == 0.75
    assert csnsc.percentile([0.0] * 9 + [1.0] * 191, 0.0) == 0.0225      # R2-RE-SN's P zero mass (S-1 case)
    assert csnsc.percentile([0.0] * 9 + [1.0] * 191, 5e-7) == 0.0225     # within the tie tolerance
    assert csnsc.zero_mass([0, 1e-7, 0.5, 2]) == 0.5
    assert csnsc.inside(0.5, 0.05, [0.05, 0.95]) and not csnsc.inside(0.5, 0.97, [0.05, 0.95])
    assert not csnsc.inside(None, 0.5, [0.05, 0.95])
    r = csnsc.reading_c
    assert r({"P": False, "O14": True, "O31": False}) == csnsc.READ_1
    assert r({"P": True, "O14": False, "O31": True}) == csnsc.READ_2
    assert r({"P": True, "O14": False, "O31": False}) == csnsc.READ_3
    assert r({"P": False, "O14": False, "O31": False}) == csnsc.READ_4
    assert csnsc.reading_a([3.9, 4.0]) == csnsc.READ_A_DEP
    assert csnsc.reading_a([1.0, 3.99]) == csnsc.READ_A_ONE and csnsc.reading_a([4.0, 8.0]) == csnsc.READ_A_ONE


def test_params_match_the_fixed_values():
    assert not csnsc.preregistered_problems(RUN.PARAMS)
    assert RUN.PARAMS["csc_check"] is False and RUN.PARAMS["csc_only"] is False
    assert csnsc.preregistered_problems(dict(RUN.PARAMS, csc_delta=0.3)) == ["csc_delta"]


def test_main_refuses_csc_check_without_only():
    class Ctx:
        results = HERE / "results"
    P = dict(RUN.PARAMS, csc_check=True)
    with pytest.raises(ValueError, match="standalone"):
        RUN.main.__wrapped__(Ctx(), P) if hasattr(RUN.main, "__wrapped__") else _main_with(P)


def _main_with(P):
    orig = dict(RUN.PARAMS)
    try:
        RUN.PARAMS.update(P)

        class Ctx:
            results = HERE / "results"
            record_suffix = ""

            def log(self, m):
                pass
        RUN.main(Ctx())
    finally:
        RUN.PARAMS.clear()
        RUN.PARAMS.update(orig)


def test_block_end_to_end_small(ladder, monkeypatch):
    lad = ladder
    names = list(lad["names"])
    names[5] = csnsc.OFFSET_HOST
    t6 = {(csnsc.OFFSET_HOST if k == lad["names"][5] else k): v for k, v in lad["t6"].items()}
    lad2 = dict(lad, names=names, t6=t6)
    sn_out, _ = test_sn._run_small(lad2, monkeypatch, n_mocks=3, repro_ok=True)
    assert sn_out["status"] == "evaluated"
    P = {**RUN.PARAMS, **csn.PREREGISTERED, "csn_n_mocks": 3, "csn_grid_step": 0.05}
    logs = []
    out = csnsc.run(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], names, t6, P, logs.append,
                    sn_out, test_sn._consts())
    assert out["status"] == "evaluated", out["checks"]
    assert out["checks"]["S1"]["ok"] and out["checks"]["S2"]["ok"] and out["checks"]["S3"]["ok"]
    assert len(out["grid"]["points"]) == 45 and set(out["grid"]["axes"]["a"]) == {"0.5", "1", "1.5", "2", "3"}
    assert len(out["loo"]["hosts"]) == RUN.NH and out["loo"]["D_without_offset_host"] >= 0
    assert set(out["table"]) == set(csnsc.INJECTIONS)
    assert all(out["table"][k]["n_included"] + out["table"][k]["n_excluded_bound"] == 3 for k in csnsc.INJECTIONS)
    assert out["reading"] in (csnsc.READ_1, csnsc.READ_2, csnsc.READ_3, csnsc.READ_4)
    s = csnsc.summary(out)
    assert set(s["inside"]) == set(csnsc.INJECTIONS)
    json.dumps(nu.json_like(out))


def test_s1_failure_is_not_evaluable(ladder, monkeypatch):
    lad = ladder
    names = list(lad["names"])
    names[5] = csnsc.OFFSET_HOST
    t6 = {(csnsc.OFFSET_HOST if k == lad["names"][5] else k): v for k, v in lad["t6"].items()}
    test_sn._small_expected(monkeypatch, lad)
    P = {**RUN.PARAMS, **csn.PREREGISTERED, "csn_n_mocks": 1, "csn_grid_step": 0.1}
    out = csnsc.run(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], names, t6, P,
                    lambda m: None, {"D": 99.0, "mocks": {"P": [{"D": 0.0}]}}, test_sn._consts())
    assert out["status"] == "not evaluable" and "S1" in out["checks"]["problem"]


def _summary_file(tmp_path):
    return tmp_path


def test_csc_summary_from_file(tmp_path):
    assert RUN.csc_summary_from_file(tmp_path)["status"].startswith("not run")
    (tmp_path / "r2_re_sn_sc.json").write_text(json.dumps({"status": "evaluated", "reading": "x", "reading_a": "y"}),
                                               encoding="utf-8")
    assert RUN.csc_summary_from_file(tmp_path)["reading"] == "x"


def test_preflight_refusals(tmp_path, monkeypatch):
    class Ctx:
        results = tmp_path

        def log(self, m):
            pass
    P = dict(RUN.PARAMS, csc_check=True, csc_only=True)
    monkeypatch.setenv("OMP_NUM_THREADS", "1")
    monkeypatch.setenv("MKL_NUM_THREADS", "1")
    monkeypatch.setenv("OPENBLAS_NUM_THREADS", "1")
    with pytest.raises(ValueError, match="csc_check"):
        RUN.csc_preflight(Ctx(), dict(P, csc_check=False))
    with pytest.raises(RuntimeError, match="fixed values"):
        RUN.csc_preflight(Ctx(), dict(P, csc_delta=0.3))
    with pytest.raises(RuntimeError, match="fixed values"):
        RUN.csc_preflight(Ctx(), dict(P, csn_n_mocks=10))
    with pytest.raises(RuntimeError, match="run the full study first"):
        RUN.csc_preflight(Ctx(), P)                      # no summary.json in tmp_path
    (tmp_path / "summary.json").write_text("{}", encoding="utf-8")
    (tmp_path / "r2_re_sn_sc.json").write_text(json.dumps({"stage": "full", "settings": {}}), encoding="utf-8")
    with pytest.raises(RuntimeError, match="csc_rerun_reason"):
        RUN.csc_preflight(Ctx(), P)
    monkeypatch.setenv("OMP_NUM_THREADS", "4")
    with pytest.raises(RuntimeError, match="one thread"):
        RUN.csc_preflight(Ctx(), P)


def test_preflight_exploration_reads_the_study_record(tmp_path, monkeypatch):
    class Ctx:
        results = tmp_path
        max_save_bytes = 10 ** 6
    monkeypatch.setattr(RUN, "formal_csc_done", lambda path=None: True)
    rec = RUN.csc_preflight(Ctx(), dict(RUN.PARAMS, csc_check=True, csc_only=True))
    assert rec["status"] == "evaluated" and "mocks" in rec        # from the study's results/, not tmp_path


def test_p_mocks_equal_csn_mock_u():
    ns, nh = 5, 4
    KW = np.tril(np.ones((ns + nh, ns + nh))) * 0.1 + np.eye(ns + nh)
    Zs = csn.design(ns, [[0, 1], [2], [3, 4]])
    Zh = csn.design(nh, [[0], [1], [2, 3]])
    ZH = csn.design(ns, [[0, 1, 2], [3, 4]])
    P = dict(RUN.PARAMS)
    draws = csn.mock_draws(P["csn_mock_seeds"], 7, ns + nh, 3, 3, 2)
    a = csn.mock_u("P", KW, ns, Zs, Zh, ZH, draws, P)
    o = csnsc.mock_o(KW, ns, Zs, Zh, np.zeros(ns), draws, 0.0, P["csn_tau_hf_ref"])
    eps, bc, bh, _ = draws
    assert np.allclose(a[ns:], o[ns:])                     # same HF part at tau_hf
    assert np.allclose(a[:ns] - (KW @ eps)[:ns], P["csn_tau_ref"] * (Zs @ bc))


def test_s3_failure_without_offset_host(ladder, monkeypatch):
    lad = ladder
    test_sn._small_expected(monkeypatch, lad)
    P = {**RUN.PARAMS, **csn.PREREGISTERED, "csn_n_mocks": 1, "csn_grid_step": 0.1}
    out = csnsc.run(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], lad["names"], lad["t6"], P,
                    lambda m: None, {"D": 0.0, "mocks": {"P": [{"D": 0.0}]}}, test_sn._consts())
    assert out["status"] == "not evaluable" and out["checks"]["problem"].startswith("S3")


def test_s2_failure_is_not_evaluable(ladder, monkeypatch):
    lad = ladder
    names = list(lad["names"])
    names[5] = csnsc.OFFSET_HOST
    t6 = {(csnsc.OFFSET_HOST if k == lad["names"][5] else k): v for k, v in lad["t6"].items()}
    sn_out, _ = test_sn._run_small(dict(lad, names=names, t6=t6), monkeypatch, n_mocks=2, repro_ok=True)
    bad = dict(sn_out, mocks={"P": [{"D": m["D"] + 1.0} for m in sn_out["mocks"]["P"]]})
    P = {**RUN.PARAMS, **csn.PREREGISTERED, "csn_n_mocks": 2, "csn_grid_step": 0.1}
    out = csnsc.run(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], names, t6, P,
                    lambda m: None, bad, test_sn._consts())
    assert out["status"] == "not evaluable" and out["checks"]["problem"].startswith("S2")
