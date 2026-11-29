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
            "host_grid": host_grid, "host_tau": host_tau, "hf_grid": hf_grid, "hf_tau": hf_tau, "hfg": hfg}


def _consts():
    return {"NH": RUN.NH, "C_MB": RUN.C_MB, "C_H0": RUN.C_H0}


def _small_expected(monkeypatch, lad):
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
        out[inj] = [{"D": d, "bound": bb, "B": bs if inj in ("P", "H") else None} for d, bb, bs in zip(Ds, bnd, Bs)]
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
def _run_small(lad, monkeypatch, y=None, n_mocks=3, repro_ok=False):
    _small_expected(monkeypatch, lad)
    P = dict(P0, csn_n_mocks=n_mocks, csn_grid_step=0.05)
    monkeypatch.setattr(shape, "RECORDED_TAU_OBS", lad["host_tau"])
    if repro_ok:
        monkeypatch.setattr(csn, "grid_repro", lambda f, rec, t, fns: {"ok": True, "max_grid_dev": 0.0})
    logs = []
    out = csn.run(lad["L"], lad["y"] if y is None else y, lad["C"], lad["rows_a"], lad["cls"], lad["nz"],
                  lad["names"], lad["t6"], P, {"reml_tau": RUN.reml_tau, "fit": RUN.fit}, logs.append,
                  lad["host_grid"], {"grid_m2l": lad["hf_grid"], "tau_hat": lad["hf_tau"]}, _consts())
    return out, logs


def test_block_end_to_end_small(ladder, monkeypatch):
    out, logs = _run_small(ladder, monkeypatch)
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
                  {"reml_tau": RUN.reml_tau, "fit": RUN.fit}, lambda m: None, lad["host_grid"],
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
