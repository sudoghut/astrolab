"""Offline tests of R2-RE-SN (README section 2, addendum 2026-11-29, T-066) on synthetic data only: the REML
decomposition identity (the conditional host-grouped REML equals the full-system REML up to a constant; J(0, tau_h)
equals the full-system Hubble-flow REML up to a constant); D >= 0; the Table 6 grouping rule (margin, single-partition
hosts, failures); every label branch and the critical-value fallback; the mock-exclusion rules; the guard of run.main;
the mocks read no y; the result-file size at the formal scale; the block end to end on a small system."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import csn  # noqa: E402
import nu  # noqa: E402
import shape  # noqa: E402
import test_nu  # noqa: E402


def _load(name, file="run.py"):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


RUN = _load("run003_csn_tests")
P0 = dict(csn.PREREGISTERED, csn_check=True, csn_only=True, csn_rerun_reason="")


@pytest.fixture(scope="module")
def ladder():
    """test_nu's synthetic ladder (37 hosts, calibrator rows with host effects, Hubble-flow rows with per-SN effects
    and duplicate light curves, six HF-calibrator correlations) with the structures R2-RE-SN needs."""
    L, y, C = test_nu._system(RUN, tau_hf=0.06, n_sn=40, seed=11)
    nz, cls, _ = RUN.row_classes(L, y)
    rows_a, _ = RUN.anchor_rows(nz, cls, y)
    host_rows = [np.flatnonzero(cls["calib"] & nz[:, j]) for j in range(RUN.NH)]
    names = [f"h{j:02d}" for j in range(RUN.NH)]
    # one Table 6 SN per host (each synthetic host's calibrator rows share one SN), m0_B = the mean of its rows
    t6 = {n: [float(np.mean(y[r]))] for n, r in zip(names, host_rows)}
    calib_groups = host_rows
    f_host = lambda t: RUN.reml_m2l(L, y, C, rows_a, calib_groups, t)
    g = csn.grid_of(0.5, 0.01)
    host_grid = [f_host(t) for t in g]
    host_tau = RUN.reml_tau(f_host, 0.5, 0.01, interval=False)["tau_hat"]
    hfg = nu.hf_groups(C, np.flatnonzero(cls["hflow"]), csn.HF_GROUP_CORR)
    f_hf = lambda t: RUN.reml_m2l(L, y, C, rows_a, hfg, t)
    hf_grid = [f_hf(t) for t in g]
    hf_tau = RUN.reml_tau(f_hf, 0.5, 0.01, interval=False)["tau_hat"]
    return {"L": L, "y": y, "C": C, "nz": nz, "cls": cls, "rows_a": rows_a, "names": names, "t6": t6,
            "host_grid": host_grid, "host_tau": host_tau, "hf_grid": hf_grid, "hf_tau": hf_tau, "hfg": hfg,
            "host_rows": host_rows, "grid": [float(t) for t in g]}


def _consts():
    return {"NH": RUN.NH, "C_MB": RUN.C_MB, "C_H0": RUN.C_H0}


def _small_expected(monkeypatch, lad):
    monkeypatch.setattr(csn, "N_SN_EXPECTED", sum(len(v) for v in lad["t6"].values()))
    monkeypatch.setattr(csn, "N_HF_GROUPS_EXPECTED", len(lad["hfg"]))
    monkeypatch.setattr(csn, "N_CAL_EXPECTED", int(lad["cls"]["calib"].sum()))
    monkeypatch.setattr(csn, "N_HF_EXPECTED", int(lad["cls"]["hflow"].sum()))
    monkeypatch.setattr(csn, "N_ROWS_A_EXPECTED", len(lad["rows_a"]))


# ---------------------------------------------------------------- the decomposition identity
def test_conditional_host_reml_equals_full_system_reml(ladder, monkeypatch):
    lad = ladder
    _small_expected(monkeypatch, lad)
    b, probs = csn.build(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], RUN.NH, RUN.C_MB,
                         RUN.C_H0)
    assert probs == []
    assert np.any(b["C_sh"] != 0)                          # the coupling is present in the synthetic C
    K = csn.contrast_basis(len(b["h"]))
    rt, Sc = csn.conditional(b["r"], b["y_h"], b["Sigma"], b["C_sh"], b["C_hh"], K)
    pos = {int(r): k for k, r in enumerate(b["s"])}
    host_rows = [np.flatnonzero(lad["cls"]["calib"] & lad["nz"][:, j]) for j in range(RUN.NH)]
    ZH = csn.design(len(b["s"]), [[pos[int(r)] for r in hr] for hr in host_rows])
    one = np.ones((len(b["s"]), 1))
    g = csn.grid_of(0.5, 0.01)
    cond = np.array([csn.reml_dense(rt, one, Sc + t * t * ZH @ ZH.T) for t in g])
    full = np.array(lad["host_grid"])
    assert np.max(np.abs((cond - cond[0]) - (full - full[0]))) < 1e-8
    # J(0, tau_h) on the stacked system equals the full-system HF REML up to a constant
    posh = {int(r): k for k, r in enumerate(b["h"])}
    Zh = csn.design(len(b["h"]), [[posh[int(r)] for r in gg] for gg in lad["hfg"]])
    st = csn.Stack(b["Sigma"], b["C_sh"], b["C_hh"], np.zeros((len(b["s"]), 1)), Zh)
    u = np.concatenate([b["r"], b["y_h"]])
    j0 = np.array([st.J(u, 0.0, t) for t in g])
    hf = np.array(lad["hf_grid"])
    assert np.max(np.abs((j0 - j0[0]) - (hf - hf[0]))) < 1e-8
    # R0 on the synthetic system
    r0, M, Caa = csn.r0_check(b, lad["C"], lad["rows_a"])
    assert r0["ok"]
    r3 = csn.r3_check(b, M, Caa, 7, lad["y"], lad["rows_a"],
                      lambda yy: yy[b["s"]] - b["A"] @ (b["G"] @ yy[b["c"]]))
    assert r3["ok"]


def test_propagated_sigma_matches_simulation(ladder, monkeypatch):
    lad = ladder
    _small_expected(monkeypatch, lad)
    b, _ = csn.build(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], RUN.NH, RUN.C_MB, RUN.C_H0)
    Caa = lad["C"][np.ix_(lad["rows_a"], lad["rows_a"])]
    K = np.linalg.cholesky(Caa)
    rng = np.random.default_rng(3)
    rs = []
    for _ in range(4000):
        yy = np.array(lad["y"], float)
        yy[lad["rows_a"]] = K @ rng.standard_normal(len(lad["rows_a"]))
        rs.append(yy[b["s"]] - b["A"] @ (b["G"] @ yy[b["c"]]))
    emp = np.cov(np.array(rs).T)
    d = np.sqrt(np.diag(b["Sigma"]))
    assert np.max(np.abs(emp - b["Sigma"]) / np.outer(d, d)) < 0.1


# ---------------------------------------------------------------- D >= 0
@pytest.mark.parametrize("seed", [0, 1, 2])
def test_d_is_nonnegative(seed):
    rng = np.random.default_rng(seed)
    ns, nh = 12, 15
    A = rng.normal(size=(ns + nh, ns + nh))
    W = A @ A.T / (ns + nh) * 0.01 + 0.01 * np.eye(ns + nh)
    Zs = np.eye(ns)[:, :ns]
    Zh = np.eye(nh)
    st = csn.Stack(W[:ns, :ns], W[:ns, ns:], W[ns:, ns:], Zs, Zh)
    u = rng.normal(size=ns + nh) * 0.15
    d = csn.minimise_d(lambda a, c: st.J(u, a, c), 0.30, 0.05)
    assert d["D"] >= 0.0
    assert d["m2l_two"] <= d["m2l_common"] + 1e-12


def test_d_uses_the_common_minimum_when_better(monkeypatch):
    f = lambda a, c: (a - 0.1) ** 2 + (c - 0.1) ** 2           # common optimum on the diagonal
    d = csn.minimise_d(f, 0.30, 0.05)
    assert d["D"] == pytest.approx(0.0, abs=1e-8) and d["D"] >= 0.0


# ---------------------------------------------------------------- the grouping rule
def _host(means_rows, noise=0.0):
    """y values for the rows of one host: means_rows = [(m, n_rows), ...]."""
    out = []
    for m, n in means_rows:
        out.extend([m + noise * (i - (n - 1) / 2) for i in range(n)])
    return np.array(out)


def test_grouping_by_identity():
    y = np.concatenate([_host([(15.0, 3)]), _host([(15.2, 2), (15.9, 2)], 0.004), _host([(14.0, 1), (14.5, 1)]),
                        _host([(13.0, 1), (13.4, 1), (13.9, 1)])])
    C = np.eye(len(y)) * 0.01
    host_rows = [np.arange(0, 3), np.arange(3, 7), np.arange(7, 9), np.arange(9, 12)]
    names = ["A", "B", "C", "D"]
    t6 = {"A": [15.0], "B": [15.2, 15.9], "C": [14.5, 14.0], "D": [13.9, 13.0, 13.4]}
    groups, per, prob = csn.table6_groups(host_rows, names, t6, y, C, 0.005, 0.005)
    assert prob is None and len(groups) == 1 + 2 + 2 + 3
    hb = next(h for h in per if h["host"] == "B")
    assert sorted(map(sorted, hb["blocks"])) == [[3, 4], [5, 6]] and hb["match"] < 1e-9
    hc = next(h for h in per if h["host"] == "C")
    assert hc["n_partitions"] == 1 and hc["next_best"] is None          # single partition: no margin applies
    hd = next(h for h in per if h["host"] == "D")
    assert hd["n_partitions"] == 1


def test_grouping_margin_and_tolerance_failures():
    # two SNe whose rows are nearly interchangeable: the next-best partition is within the margin
    y = np.array([15.0, 15.004, 15.004, 15.0])
    C = np.eye(4) * 0.01
    t6 = {"B": [15.002, 15.002]}
    _, _, prob = csn.table6_groups([np.arange(4)], ["B"], t6, y, C, 0.005, 0.005)
    assert prob and "next-best" in prob
    # the best match is beyond the tolerance
    t6 = {"B": [15.1, 16.0]}
    _, _, prob = csn.table6_groups([np.arange(4)], ["B"], t6, np.array([15.0, 15.0, 16.0, 16.0]), C, 0.005, 0.005)
    assert prob and "best Table 6 match" in prob
    # a wrong partition passes 0.10 mag but not 0.005 (the round-2 lesson): the identity rule picks the right one
    y = np.array([15.000, 15.020, 15.040, 15.300])
    t6 = {"B": [15.010, 15.170]}
    groups, per, prob = csn.table6_groups([np.arange(4)], ["B"], t6, y, C, 0.005, 0.005)
    assert prob is None and sorted(map(list, groups)) == [[0, 1], [2, 3]]
    # fewer rows than SNe
    _, _, prob = csn.table6_groups([np.arange(1)], ["B"], {"B": [15.0, 15.1]}, y[:1], C, 0.005, 0.005)
    assert prob and "cannot form" in prob


def test_set_partitions_count():
    # Stirling numbers of the second kind
    assert len(list(csn.set_partitions(range(4), 2))) == 7
    assert len(list(csn.set_partitions(range(5), 3))) == 25
    assert len(list(csn.set_partitions(range(3), 3))) == 1


# ---------------------------------------------------------------- labels, c and the known-answer rules
def _mocks(D_by_inj, bound_by_inj=None, B_by_inj=None, n=200):
    out = {}
    for inj in csn.INJECTIONS:
        Ds = list(D_by_inj.get(inj, [0.0] * n))
        bnd = list((bound_by_inj or {}).get(inj, [False] * n))
        Bs = list((B_by_inj or {}).get(inj, [csn.B3] * n))
        out[inj] = [{"D": d, "bound": bb, "B": bs if inj in ("P", "H") else None, "tau_s": 0.05, "tau_h": 0.01,
                     "tau_common": 0.03} for d, bb, bs in zip(Ds, bnd, Bs)]
    return out


def _d(frac, hi=6.0, lo=1.0, n=200):
    k = int(round(frac * n))
    return [hi] * k + [lo] * (n - k)


def test_known_answer_pass_and_c4():
    out, ka = csn.known_answer(_mocks({"N3": _d(0.05), "N5": _d(0.06), "P": _d(0.6)}), P0)
    assert out is None and ka["c"] == 4.0 and ka["c_rule"] == "4"
    assert csn.label_of(None, False, out, 4.0, ka["c"]) == csn.LBL_DIFFER
    assert csn.label_of(None, False, out, 3.99, ka["c"]) == csn.LBL_COMMON


def test_known_answer_calibration_and_power():
    out, _ = csn.known_answer(_mocks({"N3": _d(0.30), "N5": _d(0.05), "P": _d(0.9)}), P0)
    assert out == csn.LBL_METHOD.format("calibration")
    out, _ = csn.known_answer(_mocks({"N3": _d(0.05), "N5": _d(0.05), "P": _d(0.35)}), P0)
    assert out == csn.LBL_METHOD.format("power")
    assert csn.label_of(None, False, out, 9.0, 4.0) == out


def test_critical_value_fallback():
    n3 = list(np.linspace(0.0, 8.0, 200))                   # fraction with D >= 4 is 0.5: above 0.25 -> calibration
    out, _ = csn.known_answer(_mocks({"N3": n3, "N5": _d(0.0), "P": _d(1.0)}), P0)
    assert out == csn.LBL_METHOD.format("calibration")
    n3 = _d(0.15, hi=5.0)                                   # 0.15 in (0.10, 0.25]: c = the larger 95th percentile
    n5 = _d(0.12, hi=7.0)
    out, ka = csn.known_answer(_mocks({"N3": n3, "N5": n5, "P": _d(0.9, hi=8.0)}), P0)
    exp = max(float(np.quantile(n3, 0.95)), float(np.quantile(n5, 0.95)))
    assert ka["c_rule"] == "mock 95th percentile" and ka["c"] == pytest.approx(exp)
    assert out is None
    # the power fraction and the false-positive rate use c
    assert ka["injections"]["P"]["frac_D_ge_c"] == pytest.approx(float(np.mean(np.array(_d(0.9, hi=8.0)) >= exp)))
    assert ka["false_positive_rate"] == pytest.approx(max(float(np.mean(np.array(n3) >= exp)),
                                                          float(np.mean(np.array(n5) >= exp))))


def test_mock_exclusion_rules():
    bnd = [True] * 11 + [False] * 189                       # 5.5% > 5%
    out, _ = csn.known_answer(_mocks({"N3": _d(0.0), "N5": _d(0.0), "P": _d(1.0)}, {"N5": bnd}), P0)
    assert out == csn.LBL_METHOD.format("calibration: mock exclusions")
    out, _ = csn.known_answer(_mocks({"N3": _d(0.0), "N5": _d(0.0), "P": _d(1.0)}, {"P": bnd}), P0)
    assert out == csn.LBL_METHOD.format("power: mock exclusions")
    out, ka = csn.known_answer(_mocks({"N3": _d(0.0), "N5": _d(0.0), "P": _d(1.0)}, {"H": bnd}), P0)
    assert out is None and ka["b_override"] == csn.B_CALIB_EXCL       # H affects only qualifier B
    ok = [True] * 10 + [False] * 190                        # exactly 5%: allowed, and excluded from the rates
    out, ka = csn.known_answer(_mocks({"N3": _d(0.0), "N5": _d(0.0), "P": [9.0] * 10 + [1.0] * 190},
                                      {"P": ok}), P0)
    assert ka["injections"]["P"]["frac_D_ge_c"] == 0.0 and out == csn.LBL_METHOD.format("power")


def test_b_calibration_override():
    hb = [csn.B1] * 60 + [csn.B3] * 140                     # 30% > 25%
    out, ka = csn.known_answer(_mocks({"N3": _d(0.0), "N5": _d(0.0), "P": _d(1.0)}, B_by_inj={"H": hb}), P0)
    assert ka["b_override"] == csn.B_CALIB
    hb = [csn.B1] * 50 + [csn.B3] * 150                     # 25%: not above
    out, ka = csn.known_answer(_mocks({"N3": _d(0.0), "N5": _d(0.0), "P": _d(1.0)}, B_by_inj={"H": hb}), P0)
    assert ka["b_override"] is None


def test_label_order():
    assert csn.label_of("grouping: x", True, csn.LBL_METHOD.format("power"), 9, 4) == "not evaluable (grouping: x)"
    assert csn.label_of(None, True, csn.LBL_METHOD.format("power"), 9, 4) == "not evaluable (bound)"
    assert csn.label_of(None, False, csn.LBL_METHOD.format("power"), 9, 4) == csn.LBL_METHOD.format("power")


def test_b_profile_values():
    rng = np.random.default_rng(1)
    n = 12
    ZH = np.zeros((n, 4))
    for i in range(n):
        ZH[i, i // 3] = 1.0
    Zs = np.eye(n)
    Sc = 0.01 * np.eye(n)
    rt = rng.normal(size=n) * 0.1
    q = csn.b_profile(rt, Sc, ZH, Zs, 0.30, 0.02, 0.0767)
    assert q["value"] in (csn.B1, csn.B2, csn.B3)
    lo, hi = q["interval_68"]
    if q["value"] == csn.B2:
        assert lo == 0.0 and hi < 0.0767


# ---------------------------------------------------------------- the guard
def test_params_match_the_fixed_values():
    assert RUN.PARAMS["csn_check"] is False and RUN.PARAMS["csn_only"] is False
    assert csn.preregistered_problems(RUN.PARAMS) == []
    assert set(csn.PREREGISTERED).isdisjoint(csn.RUN_SWITCHES)


class _Ctx:
    max_save_bytes = None

    def __init__(self, results):
        self.results = results
        self.record_suffix = ""
        self.saved = {}

    def save(self, name, obj):
        self.saved[name] = obj

    def log(self, msg):
        pass


def test_main_csn_refusals(tmp_path, monkeypatch):
    run = _load("run003_csn_refuse")
    ctx = _Ctx(tmp_path)
    monkeypatch.setattr(run, "load", lambda c: pytest.fail("data loaded"))
    monkeypatch.setitem(run.PARAMS, "csn_check", True)
    with pytest.raises(ValueError, match="only standalone"):
        run.main(ctx)
    monkeypatch.setitem(run.PARAMS, "csn_check", False)
    monkeypatch.setitem(run.PARAMS, "csn_only", True)
    with pytest.raises(ValueError, match="csn_only needs csn_check"):
        run.main(ctx)
    monkeypatch.setitem(run.PARAMS, "csn_check", True)
    monkeypatch.setitem(run.PARAMS, "nu_only", True)
    monkeypatch.setitem(run.PARAMS, "nu_check", True)
    with pytest.raises(ValueError, match="cannot be combined"):
        run.main(ctx)
    monkeypatch.setitem(run.PARAMS, "nu_only", False)
    monkeypatch.setitem(run.PARAMS, "nu_check", False)
    monkeypatch.setitem(run.PARAMS, "csn_n_mocks", 20)
    with pytest.raises(RuntimeError, match=r"differ from the fixed values \(csn_n_mocks\)"):
        run.main(ctx)
    monkeypatch.setitem(run.PARAMS, "csn_n_mocks", 200)
    monkeypatch.setattr(nu, "one_thread_problems", lambda threads=None: ["OMP_NUM_THREADS='4'"])
    with pytest.raises(RuntimeError, match="one thread"):
        run.main(ctx)
    monkeypatch.setattr(nu, "one_thread_problems", lambda threads=None: [])
    # the first formal outcome stands: a rerun needs a reason present in log.md
    (tmp_path / "r2_re_sn.json").write_text(json.dumps({"stage": "full", "settings": {}}), encoding="utf-8")
    monkeypatch.setattr(run, "study_log_text", lambda: "nothing")
    with pytest.raises(RuntimeError, match="csn_rerun_reason"):
        run.main(ctx)
    monkeypatch.setitem(run.PARAMS, "csn_rerun_reason", "a reason")
    monkeypatch.setattr(run, "study_log_text", lambda: "log: a reason")
    with pytest.raises(RuntimeError, match="run the full study first"):          # no summary.json
        run.main(ctx)
    # an exploration before the formal r2_re_sn.json is refused before any data is loaded
    ctx.max_save_bytes = 1_000_000
    monkeypatch.setattr(run, "formal_csn_done", lambda path=None: False)
    with pytest.raises(RuntimeError, match="only after the formal"):
        run.main(ctx)


# ---------------------------------------------------------------- the block end to end (small) and the mocks
def _run_small(lad, monkeypatch, y=None, n_mocks=3, repro_ok=False, saved=None):
    _small_expected(monkeypatch, lad)
    P = dict(P0, csn_n_mocks=n_mocks, csn_grid_step=0.05)
    monkeypatch.setattr(shape, "RECORDED_TAU_OBS", lad["host_tau"])
    if repro_ok:
        monkeypatch.setattr(csn, "grid_repro",
                            lambda f, rec, t, fns, recorded_taus=None: {"ok": True, "max_grid_dev": 0.0})
    logs = []
    fns = {"reml_tau": RUN.reml_tau, "fit": RUN.fit}
    if saved is not None:
        fns["save_partial"] = saved.append
    out = csn.run(lad["L"], lad["y"] if y is None else y, lad["C"], lad["rows_a"], lad["cls"], lad["nz"],
                  lad["names"], lad["t6"], P, fns, logs.append,
                  {"grid": lad["grid"], "grid_m2l": lad["host_grid"]},
                  {"grid_m2l": lad["hf_grid"], "tau_hat": lad["hf_tau"]}, _consts())
    return out, logs


def test_block_end_to_end_small(ladder, monkeypatch):
    saved = []
    out, logs = _run_small(ladder, monkeypatch, saved=saved)
    # the mock record is written before the data's J: status "mocks done", no data result yet
    assert len(saved) == 1 and saved[0]["status"] == "mocks done" and saved[0]["stage"] == "mocks done"
    assert "mocks" in saved[0] and "known_answer" in saved[0] and "D" not in saved[0]
    for inj in csn.INJECTIONS:
        assert len(out["known_answer"]["injections"][inj]["tau_s_quantiles_5_50_95"]) == 3
    assert out["checks"]["problem"] is None, out["checks"]
    assert out["checks"]["R0"]["ok"] and out["checks"]["R1"]["ok"] and out["checks"]["R2"]["ok"]
    assert out["checks"]["grouping"]["n_groups"] == csn_n_hosts()
    assert out["status"] == "evaluated" and out["D"] >= 0.0
    assert out["label"] in (csn.LBL_DIFFER, csn.LBL_COMMON) or out["label"].startswith("not ")
    assert out["qualifier_B"]["value"] in (csn.B1, csn.B2, csn.B3, csn.B_CALIB, csn.B_CALIB_EXCL)
    assert set(out["mocks"]) == set(csn.INJECTIONS) and all(len(v) == 3 for v in out["mocks"].values())
    s = csn.summary(out)
    assert s["label"] == out["label"]
    json.dumps(nu.json_like(out))


def csn_n_hosts():
    return RUN.NH


def test_mocks_read_no_y(ladder, monkeypatch):
    lad = ladder
    a, _ = _run_small(lad, monkeypatch, n_mocks=2, repro_ok=True)
    y2 = np.array(lad["y"], float)
    keep = lad["cls"]["calib"]                               # the grouping reads the calibrator y only
    y2[~keep] += np.random.default_rng(9).normal(size=(~keep).sum()) * 0.3
    b, _ = _run_small(lad, monkeypatch, y=y2, n_mocks=2, repro_ok=True)
    assert a["mocks"] == b["mocks"]
    assert a["D"] != b["D"]                                  # the data part did change


def test_failed_check_gives_label_1(ladder, monkeypatch):
    lad = ladder
    _small_expected(monkeypatch, lad)
    monkeypatch.setattr(csn, "N_CAL_EXPECTED", 77)
    P = dict(P0, csn_n_mocks=2, csn_grid_step=0.05)
    out = csn.run(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], lad["names"], lad["t6"], P,
                  {"reml_tau": RUN.reml_tau, "fit": RUN.fit}, lambda m: None,
                  {"grid": lad["grid"], "grid_m2l": lad["host_grid"]},
                  {"grid_m2l": lad["hf_grid"], "tau_hat": lad["hf_tau"]}, _consts())
    assert out["label"].startswith("not evaluable (row classes") and "mocks" not in out


def test_result_file_size_at_formal_scale():
    """r2_re_sn.json at the formal scale (200 mocks x 4 injections, 31-point profiles) stays below 1 MB."""
    m = {"D": 1.234567, "bound": False, "tau_s": 0.123456, "tau_h": 0.012345, "tau_common": 0.034567, "B": csn.B3}
    out = {"stage": "full", "settings": nu.json_like(csn.PREREGISTERED), "checks": {"grouping": {"multi_sn_hosts": [
        {"host": "N3147", "blocks": [[1, 2, 3]] * 3, "corr_sum": 1.0}] * 4}},
        "mocks": {k: [dict(m) for _ in range(200)] for k in csn.INJECTIONS},
        "profiles": {"grid": [0.01 * i for i in range(31)], "tau_s": [1.0] * 31, "tau_h": [1.0] * 31},
        "qualifier_B": {"profile_W": [1.0] * 31}, "known_answer": {"injections": {k: {} for k in csn.INJECTIONS}}}
    from astrolab.results import to_jsonable
    size = len(json.dumps(to_jsonable(out), indent=1, ensure_ascii=False).encode("utf-8"))
    assert size < 1_000_000, size


# ---------------------------------------------------------------- code gate 1 (2026-11-29): label 1 instead of a crash
def _run_on(L, y, C, monkeypatch, n_mocks=2):
    nz, cls, _ = RUN.row_classes(L, y)
    rows_a, _ = RUN.anchor_rows(nz, cls, y)
    host_rows = [np.flatnonzero(cls["calib"] & nz[:, j]) for j in range(RUN.NH)]
    names = [f"h{j:02d}" for j in range(RUN.NH)]
    t6 = {n: [float(np.mean(y[r]))] for n, r in zip(names, host_rows)}
    monkeypatch.setattr(csn, "N_CAL_EXPECTED", int(cls["calib"].sum()))
    monkeypatch.setattr(csn, "N_HF_EXPECTED", int(cls["hflow"].sum()))
    monkeypatch.setattr(csn, "N_ROWS_A_EXPECTED", len(rows_a))
    monkeypatch.setattr(csn, "N_SN_EXPECTED", RUN.NH)
    g = [float(t) for t in csn.grid_of(0.5, 0.01)]
    P = dict(P0, csn_n_mocks=n_mocks, csn_grid_step=0.05)
    return csn.run(L, y, C, rows_a, cls, nz, names, t6, P, {"reml_tau": RUN.reml_tau, "fit": RUN.fit},
                   lambda m: None, {"grid": g, "grid_m2l": [0.0] * 51}, {"grid_m2l": [0.0] * 51, "tau_hat": 0.0},
                   _consts())


def test_singular_cepheid_design_gives_label_1(ladder, monkeypatch):
    L = ladder["L"].copy()
    ceph = ladder["cls"]["ceph"]
    L[ceph, RUN.C_ZW] = L[ceph, RUN.C_MH]                   # a column identical to M_H on every Cepheid row
    out = _run_on(L, ladder["y"], ladder["C"], monkeypatch)
    assert out["label"].startswith("not evaluable (rank"), out["label"]


def test_non_pd_hubble_flow_covariance_gives_label_1(ladder, monkeypatch):
    C = ladder["C"].copy()
    h = np.flatnonzero(ladder["cls"]["hflow"])
    a, b = h[1], h[2]
    C[a, b] = C[b, a] = 1.5 * np.sqrt(C[a, a] * C[b, b])    # a correlation of 1.5: C_hh is not positive definite
    out = _run_on(ladder["L"], ladder["y"], C, monkeypatch)
    assert out["label"].startswith("not evaluable (positive definiteness"), out["label"]


def test_bound_flag_uses_greater_or_equal():
    d = csn.minimise_d(lambda a, c: (a - 0.4) ** 2 + (c - 0.4) ** 2, 0.30, 0.05)    # minimum on the edge 0.30
    assert d["bound"]
    d = csn.minimise_d(lambda a, c: (a - 0.25) ** 2 + (c - 0.25) ** 2, 0.30, 0.05)  # interior minimum 0.25
    assert not d["bound"]


def test_grid_repro_refuses_a_wrong_recorded_grid():
    f = lambda t: t * t
    r = csn.grid_repro(f, [0.0] * 50, 0.0, {"reml_tau": RUN.reml_tau})
    assert not r["ok"] and "recorded grid" in r["problem"]
    g = list(csn.grid_of(0.5, 0.01))
    g[3] = 0.031
    r = csn.grid_repro(f, [0.0] * 51, 0.0, {"reml_tau": RUN.reml_tau}, recorded_taus=g)
    assert not r["ok"]


def test_mock_draws_use_the_registered_seeds_and_sizes():
    seeds = csn.PREREGISTERED["csn_mock_seeds"]
    eps, bc, bh, bo = csn.mock_draws(seeds, 7, 354, 42, 242, 37)
    assert np.array_equal(eps, np.random.default_rng(1_300_007).standard_normal(354))
    assert np.array_equal(bc, np.random.default_rng(1_310_007).standard_normal(42))
    assert np.array_equal(bh, np.random.default_rng(1_320_007).standard_normal(242))
    assert np.array_equal(bo, np.random.default_rng(1_330_007).standard_normal(37))
    assert seeds == {"eps": 1_300_000, "cal": 1_310_000, "hf": 1_320_000, "host": 1_330_000, "full": 1_340_000}


# ---------------------------------------------------------------- J against full-system references
def _stack_of(lad, monkeypatch):
    _small_expected(monkeypatch, lad)
    b, _ = csn.build(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], RUN.NH, RUN.C_MB, RUN.C_H0)
    pos = {int(r): k for k, r in enumerate(b["s"])}
    posh = {int(r): k for k, r in enumerate(b["h"])}
    gc = lad["host_rows"]
    Zs = csn.design(len(b["s"]), [[pos[int(r)] for r in g] for g in gc])
    Zh = csn.design(len(b["h"]), [[posh[int(r)] for r in g] for g in lad["hfg"]])
    return b, csn.Stack(b["Sigma"], b["C_sh"], b["C_hh"], Zs, Zh), np.concatenate([b["r"], b["y_h"]]), gc


def test_common_j_equals_full_system_reml(ladder, monkeypatch):
    lad = ladder
    b, st, u, gc = _stack_of(lad, monkeypatch)
    groups = list(gc) + list(lad["hfg"])
    ts = [0.0, 0.02, 0.05, 0.1, 0.2]
    full = np.array([RUN.reml_m2l(lad["L"], lad["y"], lad["C"], lad["rows_a"], groups, t) for t in ts])
    j = np.array([st.J(u, t, t) for t in ts])
    assert np.max(np.abs((j - j[0]) - (full - full[0]))) < 1e-8


def _dense_full(lad, gc, ts, th):
    idx = np.asarray(lad["rows_a"])
    pos = {int(r): k for k, r in enumerate(idx)}
    V = lad["C"][np.ix_(idx, idx)].copy()
    for t, groups in ((ts, gc), (th, lad["hfg"])):
        for g in groups:
            k = np.array([pos[int(r)] for r in g])
            V[np.ix_(k, k)] += t * t
    X = lad["L"][idx]
    X = X[:, np.any(X != 0.0, axis=0)]
    return csn.reml_dense(lad["y"][idx], X, V)


def test_two_scale_j_equals_dense_full_system_reference(ladder, monkeypatch):
    lad = ladder
    b, st, u, gc = _stack_of(lad, monkeypatch)
    pairs = [(0.0, 0.0), (0.05, 0.0), (0.0, 0.04), (0.08, 0.02), (0.15, 0.1)]
    ref = np.array([_dense_full(lad, gc, a, c) for a, c in pairs])
    j = np.array([st.J(u, a, c) for a, c in pairs])
    assert np.max(np.abs((j - j[0]) - (ref - ref[0]))) < 1e-8


# ---------------------------------------------------------------- multi-SN hosts and correlated Cepheid rows
def _ladder2(seed=4):
    """A ladder with multi-SN hosts (every fourth host has two SNe, two light curves each, with different SN offsets)
    and correlated Cepheid rows within each host, so that per-SN and per-host grouping differ."""
    rng = np.random.default_rng(seed)
    rows, mean, sig, ceph_by_host = [], [], [], {}
    mu = rng.uniform(30.5, 33.0, RUN.NH)
    m_h, m_b, q = -5.9, -19.25, 9.32

    def add(cols, val, s_):
        r = np.zeros(RUN.N_PAR)
        for c, v in cols:
            r[c] = v
        rows.append(r)
        mean.append(val)
        sig.append(s_)

    t6 = {}
    for j in range(RUN.NH):
        ceph_by_host[j] = []
        for _ in range(4):
            ceph_by_host[j].append(len(rows))
            add([(j, 1), (RUN.C_MH, 1)], mu[j] + m_h, 0.08)
        n_sn = 2 if j % 4 == 0 else 1
        t6[f"h{j:02d}"] = []
        for k in range(n_sn):
            off = rng.normal(0.0, 0.12)
            vals = []
            for _ in range(2 if n_sn == 2 else 1):
                vals.append(len(rows))
                add([(j, 1), (RUN.C_MB, 1)], mu[j] + m_b + off, 0.05)
            t6[f"h{j:02d}"].append(vals)
    for _ in range(6):
        add([(RUN.C_N4258, 1), (RUN.C_MH, 1)], 29.4 + m_h, 0.08)
    add([(RUN.C_N4258, 1)], 0.0, 0.03)
    maser = len(rows) - 1
    for k in range(30):
        add([(RUN.C_MB, 1), (RUN.C_H0, -1)], m_b - q + rng.normal(0, 0.03), 0.10)
    n = len(rows)
    sig = np.array(sig)
    C = np.diag(sig ** 2)
    for rr in ceph_by_host.values():
        for a in rr:
            for c in rr:
                if a != c:
                    C[a, c] = 0.3 * sig[a] * sig[c]
    for vals_list in t6.values():
        for vals in vals_list:
            for a in vals:
                for c in vals:
                    if a != c:
                        C[a, c] = 0.6 * sig[a] * sig[c]
    L = np.array(rows)
    y = np.array(mean) + np.linalg.cholesky(C) @ rng.standard_normal(n)
    y[maser] = 0.0
    for c, val in ((RUN.C_LMC, 0.0), (RUN.C_MH, -5.85), (RUN.C_MH, -5.80)):
        r = np.zeros(RUN.N_PAR)
        r[c] = 1.0
        L = np.vstack([L, r])
        y = np.append(y, val)
        C = np.pad(C, ((0, 1), (0, 1)))
        C[-1, -1] = 0.03 ** 2
    t6mb = {h: [float(np.mean(y[v])) for v in vl] for h, vl in t6.items()}
    return L, y, C, t6mb


def test_multi_sn_hosts_separate_d_from_host_grouping(monkeypatch):
    L, y, C, t6 = _ladder2()
    nz, cls, _ = RUN.row_classes(L, y)
    rows_a, _ = RUN.anchor_rows(nz, cls, y)
    names = [f"h{j:02d}" for j in range(RUN.NH)]
    hfg = nu.hf_groups(C, np.flatnonzero(cls["hflow"]), csn.HF_GROUP_CORR)
    monkeypatch.setattr(csn, "N_CAL_EXPECTED", int(cls["calib"].sum()))
    monkeypatch.setattr(csn, "N_HF_EXPECTED", int(cls["hflow"].sum()))
    monkeypatch.setattr(csn, "N_ROWS_A_EXPECTED", len(rows_a))
    monkeypatch.setattr(csn, "N_SN_EXPECTED", sum(len(v) for v in t6.values()))
    monkeypatch.setattr(csn, "N_HF_GROUPS_EXPECTED", len(hfg))
    monkeypatch.setattr(csn, "grid_repro",
                        lambda f, rec, t, fns, recorded_taus=None: {"ok": True, "max_grid_dev": 0.0})
    P = dict(P0, csn_n_mocks=2, csn_grid_step=0.05)
    out = csn.run(L, y, C, rows_a, cls, nz, names, t6, P, {"reml_tau": RUN.reml_tau, "fit": RUN.fit},
                  lambda m: None, {"grid": None, "grid_m2l": [0.0] * 51}, {"grid_m2l": [0.0] * 51, "tau_hat": 0.0},
                  _consts())
    assert out["checks"]["problem"] is None, out["checks"]
    assert out["checks"]["grouping"]["n_groups"] == RUN.NH + len([j for j in range(RUN.NH) if j % 4 == 0])
    assert all(h["match"] < 1e-9 for h in out["checks"]["grouping"]["multi_sn_hosts"])
    assert abs(out["D"] - out["reported"]["D_host_groups"]["D"]) > 1e-6


# ---------------------------------------------------------------- deterministic B1, B2, B3
def _b_design():
    n = 16                                                   # 4 hosts x 2 SNe x 2 rows
    ZH = np.zeros((n, 4))
    Zs = np.zeros((n, 8))
    for i in range(n):
        ZH[i, i // 4] = 1.0
        Zs[i, i // 2] = 1.0
    return n, ZH, Zs


def test_b_qualifier_deterministic_cases():
    n, ZH, Zs = _b_design()
    rt = np.array([0.3, 0.3, -0.3, -0.3] * 4)               # within-host SN offsets, host means 0
    q = csn.b_profile(rt, 0.02 ** 2 * np.eye(n), ZH, Zs, 0.30, 0.01, 0.0767)
    assert q["value"] == csn.B1 and q["interval_68"][0] > 0
    q = csn.b_profile(np.zeros(n), 0.02 ** 2 * np.eye(n), ZH, Zs, 0.30, 0.01, 0.0767)
    assert q["value"] == csn.B2 and q["interval_68"][0] == 0.0 and q["interval_68"][1] < 0.0767
    q = csn.b_profile(np.zeros(n), 0.5 ** 2 * np.eye(n), ZH, Zs, 0.30, 0.01, 0.0767)
    assert q["value"] == csn.B3


def test_two_scale_j_equals_dense_reference_on_multi_sn_ladder(monkeypatch):
    L, y, C, t6 = _ladder2()
    nz, cls, _ = RUN.row_classes(L, y)
    rows_a, _ = RUN.anchor_rows(nz, cls, y)
    hfg = nu.hf_groups(C, np.flatnonzero(cls["hflow"]), csn.HF_GROUP_CORR)
    monkeypatch.setattr(csn, "N_CAL_EXPECTED", int(cls["calib"].sum()))
    monkeypatch.setattr(csn, "N_HF_EXPECTED", int(cls["hflow"].sum()))
    monkeypatch.setattr(csn, "N_ROWS_A_EXPECTED", len(rows_a))
    b, _ = csn.build(L, y, C, rows_a, cls, nz, RUN.NH, RUN.C_MB, RUN.C_H0)
    host_rows = [np.flatnonzero(cls["calib"] & nz[:, j]) for j in range(RUN.NH)]
    names = [f"h{j:02d}" for j in range(RUN.NH)]
    groups, _, prob = csn.table6_groups(host_rows, names, t6, y, C, 0.005, 0.005)
    assert prob is None
    pos = {int(r): k for k, r in enumerate(b["s"])}
    posh = {int(r): k for k, r in enumerate(b["h"])}
    Zs = csn.design(len(b["s"]), [[pos[int(r)] for r in g] for g in groups])
    Zh = csn.design(len(b["h"]), [[posh[int(r)] for r in g] for g in hfg])
    st = csn.Stack(b["Sigma"], b["C_sh"], b["C_hh"], Zs, Zh)
    u = np.concatenate([b["r"], b["y_h"]])
    lad = {"rows_a": rows_a, "C": C, "L": L, "y": y, "hfg": hfg}
    pairs = [(0.0, 0.0), (0.07, 0.01), (0.12, 0.05)]
    ref = np.array([_dense_full(lad, groups, a, c) for a, c in pairs])
    j = np.array([st.J(u, a, c) for a, c in pairs])
    assert np.max(np.abs((j - j[0]) - (ref - ref[0]))) < 1e-8


def test_reported_variant_failure_is_recorded_only(ladder, monkeypatch):
    calls = {"n": 0}

    def bad_fit(*a, **k):
        raise np.linalg.LinAlgError("synthetic failure")

    lad = ladder
    _small_expected(monkeypatch, lad)
    monkeypatch.setattr(shape, "RECORDED_TAU_OBS", lad["host_tau"])
    P = dict(P0, csn_n_mocks=2, csn_grid_step=0.05)
    out = csn.run(lad["L"], lad["y"], lad["C"], lad["rows_a"], lad["cls"], lad["nz"], lad["names"], lad["t6"], P,
                  {"reml_tau": RUN.reml_tau, "fit": bad_fit}, lambda m: None,
                  {"grid": lad["grid"], "grid_m2l": lad["host_grid"]},
                  {"grid_m2l": lad["hf_grid"], "tau_hat": lad["hf_tau"]}, _consts())
    assert out["status"] == "evaluated"
    assert "error" in out["reported"]["D_full_system_distances"]
    assert "D" in out["reported"]["D_host_groups"]


def test_summary_of_an_unfinished_run(tmp_path):
    (tmp_path / "r2_re_sn.json").write_text(json.dumps({"stage": "mocks done", "status": "mocks done"}),
                                            encoding="utf-8")
    assert RUN.csn_summary_from_file(tmp_path) == {"status": "incomplete (mocks done; formal run not finished)"}
    assert not RUN.formal_csn_done(tmp_path / "r2_re_sn.json")
