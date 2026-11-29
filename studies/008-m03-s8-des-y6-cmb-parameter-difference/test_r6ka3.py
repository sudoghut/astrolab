"""Offline tests of R6-SHUF-KA3-KNN (README 2.11, T-068 kNN part): the rejection sampler (identity with
sur_train_rows under infinite cuts, cuts, draw order, acceptance fraction and its closed-form expectation), the data
kNN record checks, the per-variant outcomes and the label, phi_kNN, the end-to-end run on small inputs, run.py's
PARAMS and guard, and one timed 100,000-row kNN call. No TensorFlow, no network, no flows."""
import ast
import importlib.util
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import pytest

HERE = Path(__file__).parent


def _import(name, path=None):
    spec = importlib.util.spec_from_file_location(f"study008ka3_{name}", path or HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


fs = _import("flowshift")
sys.path.insert(0, str(HERE))
try:
    ka3 = _import("r6ka3")
finally:
    sys.path.remove(str(HERE))

SHA = "ba050dc4b15c945c2185398c21b97d0c8116208afc872bd71c842592323aff76"
OFFSETS = [8000, 9000]
SUR = ka3.load(HERE / "surrogate_t063.json", SHA)
INF = (-math.inf, math.inf)


def _ka2():
    return {"mixtures": SUR["mixtures"], "scale": SUR["scale"], "offsets": OFFSETS}


def test_load_has_centre_and_hash():
    assert SUR["ok"] and len(SUR["center"]) == 6
    assert not ka3.load(HERE / "surrogate_t063.json", "0" * 64)["ok"]


@pytest.mark.parametrize("variant", ["6", "S", "5"])
def test_infinite_cuts_reproduce_sur_train_rows(variant):
    for n in (2000, 100_000 if variant == "6" else 2000):
        mine, acc = ka3.edge_rows(SUR, n, 25, OFFSETS, variant, INF, INF, fs)
        ref = fs.sur_train_rows(_ka2(), n, variant, 25)
        assert mine.shape == ref.shape and np.array_equal(mine, ref)
        assert acc["des"]["fraction"] == 1.0 and acc["cmb"]["fraction"] == 1.0


def test_sampler_keeps_n_rows_inside_the_cut_in_draw_order():
    m = SUR["mixtures"]["des_3x2pt"]
    lo, hi = ka3.mnu_bounds_z(SUR, 0.06, 0.6)
    n = 5000
    rows, acc = ka3.truncated_draws(m, n, np.random.default_rng(123), lo, hi, fs)
    assert rows.shape == (n, 6)
    assert np.all(rows[:, ka3.MNU] >= lo) and np.all(rows[:, ka3.MNU] <= hi)
    # draw order: the same blocks filtered by hand
    rng = np.random.default_rng(123)
    blocks = []
    while sum(len(b) for b in blocks) < n:
        x = fs.sur_sample(m, n, rng)
        blocks.append(x[(x[:, ka3.MNU] >= lo) & (x[:, ka3.MNU] <= hi)])
    assert np.array_equal(rows, np.concatenate(blocks)[:n])
    # acceptance = kept among all rows drawn in all blocks / all rows drawn
    assert acc["drawn"] == n * len(blocks) and acc["accepted"] == sum(len(b) for b in blocks)
    assert acc["fraction"] == acc["accepted"] / acc["drawn"]


def test_closed_form_acceptance_matches_the_registered_display_values_and_sampling():
    des = ka3.expected_acceptance(SUR["mixtures"]["des_3x2pt"], *ka3.mnu_bounds_z(SUR, 0.06, 0.6))
    cmb = ka3.expected_acceptance(SUR["mixtures"]["cmb"], *ka3.mnu_bounds_z(SUR, 0.06, None))
    assert abs(des - 0.95848) < 5e-6 and abs(cmb - 0.99227) < 5e-6
    rng = np.random.default_rng(7)
    x = fs.sur_sample(SUR["mixtures"]["des_3x2pt"], 400_000, rng)
    lo, hi = ka3.mnu_bounds_z(SUR, 0.06, 0.6)
    frac = np.mean((x[:, ka3.MNU] >= lo) & (x[:, ka3.MNU] <= hi))
    assert abs(frac - des) < 0.002
    assert ka3.expected_acceptance(SUR["mixtures"]["cmb"], *INF) == pytest.approx(1.0, abs=1e-12)


def test_check_data_knn_on_the_recorded_file_and_failures(tmp_path):
    ok = ka3.check_data_knn(HERE / "results" / "r6_shuf.json", 100_000)
    assert ok["ok"] and set(ok["values"]) == {"D6", "DS", "D5"} and all(len(v) == 5 for v in ok["values"].values())
    assert not ka3.check_data_knn(HERE / "results" / "r6_shuf.json", 50_000)["ok"]
    d = json.loads((HERE / "results" / "r6_shuf.json").read_text(encoding="utf-8"))
    for mutate in (lambda e: e.pop("knn"),
                   lambda e: e["knn"].__setitem__("k", [20]),
                   lambda e: e["knn"]["per_seed"].pop("4"),
                   lambda e: e["knn"]["per_seed"]["0"].pop("5d"),
                   lambda e: e["knn"]["per_seed"]["0"].__setitem__("S", [0.8, float("nan")])):
        e = json.loads(json.dumps(d))
        mutate(e)
        p = tmp_path / "r6_shuf.json"
        p.write_text(json.dumps(e), encoding="utf-8")
        assert not ka3.check_data_knn(p, 100_000)["ok"]
    assert not ka3.check_data_knn(tmp_path / "missing.json", 100_000)["ok"]


DATA = [1.50, 1.52, 1.53, 1.54, 1.55]          # mean 1.528, se ~0.0084


def test_outcome_branches():
    p = [1.30, 1.31, 1.32, 1.33, 1.34]
    toward = ka3.outcome(p, [x + 0.10 for x in p], DATA)
    assert toward["outcome"] == "toward" and toward["M"] == pytest.approx(0.10) and not toward["overshoot"]
    away = ka3.outcome(p, [x - 0.10 for x in p], DATA)
    assert away["outcome"] == "away" and away["M"] == pytest.approx(-0.10)
    noisy = ka3.outcome(p, [x + d for x, d in zip(p, [0.05, -0.05, 0.04, -0.04, 0.0])], DATA)
    assert noisy["outcome"] == "none"
    over = ka3.outcome(p, [x + 0.40 for x in p], DATA)
    assert over["outcome"] == "toward" and over["overshoot"]
    inside = ka3.outcome([1.525, 1.528, 1.53, 1.527, 1.529], [1.6] * 5, DATA)
    assert inside["outcome"] == ka3.P_IN_SCATTER and inside["M"] is None
    # paired sigma from Delta's own scatter
    e = [x + d for x, d in zip(p, [0.10, 0.12, 0.08, 0.11, 0.09])]
    o = ka3.outcome(p, e, DATA)
    assert o["sigma_paired"] == pytest.approx(np.std([0.10, 0.12, 0.08, 0.11, 0.09], ddof=1) / math.sqrt(5))
    # data below P: the direction flips
    below = ka3.outcome([1.8] * 4 + [1.81], [1.7] * 4 + [1.71], DATA)
    assert below["outcome"] == "toward" and below["M"] > 0


def _o(x):
    return {"outcome": x}


def test_label_and_reading():
    assert ka3.label({v: _o("toward") for v in ("D6", "DS", "D5")}) == ka3.TOWARD
    assert ka3.label({"D6": _o("none"), "DS": _o(ka3.P_IN_SCATTER), "D5": _o("none")}) == ka3.NOMOVE
    mixed = {"D6": _o("none"), "DS": _o("toward"), "D5": _o("away")}
    lab = ka3.label(mixed)
    assert lab == "mixed (D6: none, DS: toward, D5: away)"
    assert "read only for DS" in ka3.reading(lab, mixed)
    no_toward = {"D6": _o("none"), "DS": _o("away"), "D5": _o("none")}
    assert ka3.reading(ka3.label(no_toward), no_toward) == "no flow test on E"
    assert ka3.reading(ka3.NE, {}) == "none (not evaluable)"


def test_phi_knn():
    assert ka3.phi_knn(1.5, 0.9, 0.5)["value"] == pytest.approx(0.6)
    assert ka3.phi_knn(1.0, 0.9, 0.9995)["value"] is None
    assert ka3.phi_knn(float("nan"), 0.9, 0.5)["reason"] == "a value is non-finite"


def test_run_end_to_end_small():
    data = {"ok": True, "values": {"D6": [1.53] * 4 + [1.54], "DS": [0.87] * 4 + [0.88], "D5": [0.50] * 4 + [0.51]}}
    out = ka3.run(SUR, data, 2000, [25, 26, 27], [20, 100], OFFSETS, [0.06, 0.6], 0.06, 0.03, fs, log=lambda *a: None)
    assert out["label"] != ka3.NE, out.get("reason")
    assert set(out["values"]) == {"P", "E", "E_D"} and len(out["values"]["E"]["D6"]["100"]) == 3
    assert all(a["cmb"] == 1.0 for a in out["acceptance"]["E_D"])
    assert set(out["phi_knn"]) == {"P", "E", "E_D", "data"}
    json.dumps(out)                               # serialisable
    assert len(json.dumps(out)) < 200_000
    # rule 1: acceptance tolerance and data failure
    bad = ka3.run(SUR, data, 2000, [25], [20, 100], OFFSETS, [0.06, 0.6], 0.06, 1e-9, fs, log=lambda *a: None)
    assert bad["label"] == ka3.NE and "acceptance" in bad["reason"]
    assert ka3.run(SUR, {"ok": False, "reason": "x"}, 2000, [25], [20, 100], OFFSETS, [0.06, 0.6], 0.06, 0.03,
                   fs)["label"] == ka3.NE


def test_run_params_and_guard():
    src = (HERE / "run.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    saves = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and ast.unparse(n.func) == "ctx.save"
             and n.args and ast.unparse(n.args[0]) == "'r6_ka3_knn'"]
    assert len(saves) == 1
    sys.path.insert(0, str(HERE))
    try:
        run = _import("run")
    finally:
        sys.path.remove(str(HERE))
    P = run.PARAMS
    assert P["r6_ka3_knn"] is False and P["r6_ka3_knn_seeds"] == [25, 26, 27, 28, 29]
    assert P["r6_ka3_knn_k"] == [20, 100] and P["r6_ka3_knn_des_range"] == [0.06, 0.6]
    assert P["r6_ka3_knn_cmb_min"] == 0.06 and P["r6_ka3_knn_accept_tol"] == 0.005
    assert P["r6_ka3_knn_accept_expected"] == {"des": 0.95848, "cmb": 0.99227}
    guard = [n for n in ast.walk(tree) if isinstance(n, ast.If)
             and ast.unparse(n.test).startswith("P['r6_ka3_knn'] and (")]
    assert len(guard) == 1 and all(f"P['{k}']" in ast.unparse(guard[0].test)
                                   for k in ("r6_retrain", "r6_nomnu_retrain", "r6_shuf_retrain", "r6_ka", "r6_ka2"))
    assert isinstance(guard[0].body[0], ast.Raise)


def test_timed_full_size_knn_call(capsys):
    """README 2.11: one 100,000-row knn_nsigma_multi call is timed (recorded in log.md and README section 8)."""
    rows = fs.sur_train_rows(_ka2(), 100_000, "6", 25)
    t0 = time.time()
    vals = fs.knn_nsigma_multi(rows, [20, 100])
    dt = time.time() - t0
    with capsys.disabled():
        print(f"\n[R6-SHUF-KA3-KNN] one 100,000-row knn_nsigma_multi call: {dt:.1f} s")
    assert all(math.isfinite(v) for v in vals) and dt < 600


# ---- failure paths through run() (README 2.11 rule 1) and the guard through main() ----
import types

DATA_OK = {"ok": True, "values": {"D6": [1.53] * 4 + [1.54], "DS": [0.87] * 4 + [0.88], "D5": [0.50] * 4 + [0.51]}}


def _fake_fs(**over):
    ns = types.SimpleNamespace(sur_sample=fs.sur_sample, sur_train_rows=fs.sur_train_rows,
                               knn_nsigma_multi=fs.knn_nsigma_multi)
    for k, v in over.items():
        setattr(ns, k, v)
    return ns


def _run(sur=SUR, data=DATA_OK, ks=(20, 100), flow=fs, tol=0.03):
    return ka3.run(sur, data, 2000, [25], list(ks), OFFSETS, [0.06, 0.6], 0.06, tol, flow, log=lambda *a: None)


def test_run_failure_paths():
    bad_hash = ka3.load(HERE / "surrogate_t063.json", "0" * 64)
    out = _run(sur=bad_hash)
    assert out["label"] == ka3.NE and "hash" in out["reason"]
    assert _run(ks=(20,))["reason"] == "k = 100 not among r6_ka3_knn_k"
    shifted = _fake_fs(sur_train_rows=lambda ka2, n, v, k: fs.sur_train_rows(ka2, n, v, k) + 1e-12)
    out = _run(flow=shifted)
    assert out["label"] == ka3.NE and "infinite cuts" in out["reason"]
    nan_knn = _fake_fs(knn_nsigma_multi=lambda x, ks: [float("nan")] * len(ks))
    out = _run(flow=nan_knn)
    assert out["label"] == ka3.NE and "non-finite" in out["reason"]
    # rule order: the identity is checked before the data record
    assert "infinite cuts" in _run(data={"ok": False, "reason": "data"}, flow=shifted)["reason"]
    # the stored expectations include E_D's CMB side (1) and the referee's values are carried
    ok = _run()
    assert ok["expected_acceptance"]["E_D"]["cmb"] == 1.0 and ok["referee_plain"]["25"]["D6"] == [1.36, 1.32]


@pytest.mark.parametrize("flags", [{"r6_ka3_knn": True, "r6_ka2": True}, {"r6_ka3_knn": True, "r6_retrain": True},
                                   {"r6_ka2": True, "r6_ka": True}, {"r6_ka": True, "r6_shuf_retrain": True}])
def test_guard_raises_in_main_before_any_work(monkeypatch, flags):
    sys.path.insert(0, str(HERE))
    try:
        run = _import("run")
    finally:
        sys.path.remove(str(HERE))
    for k, v in flags.items():
        monkeypatch.setitem(run.PARAMS, k, v)

    def boom(*a, **k):
        raise AssertionError("work started before the guard")
    monkeypatch.setattr(run, "_fetch", boom)
    with pytest.raises(ValueError):
        run.main(types.SimpleNamespace())
