"""Offline tests of R1-KFREE (README 2.13, T-092)."""
import copy
import importlib.util
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))


def _import(name):
    spec = importlib.util.spec_from_file_location(f"study010kf_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


selaux = _import("selaux")
run = _import("run")
m0 = run.m0


def test_params_copy():
    P = dict(run.PARAMS)
    P2 = run.kfree_params(P)
    assert P2["kmax"] == 6 and P["kmax"] == 4
    assert P2["errcal_f"] == [2.0, 2.4, 2.81] and P2["errcal_bins"] == [1] and P2["errcal_n_mock"] == 50
    assert (P2["errcal_seed_tag"], P2["errcal_seed_tag_indep"]) == (92, 192)
    assert "kfree_stop_h" in selaux.NO_KEY_PARAMS
    # set numbering: f > variant > set, 54 sets; streams on tags 92 and 192
    sets = selaux.errcal_sets(P2["errcal_f"], P2["errcal_bins"], P2["mechs"])
    assert len(sets) == 54 and sets[18]["f"] == 2.4 and sets[18]["variant"] == "S15E" and sets[6]["variant"] == "S15N"
    a, b = run.errcal_rngs(P2["seed"], P2, 7, 3)
    assert a.random() == selaux.mock_rng(P2["seed"], 92, 7, 3).random()
    assert b.random() == np.random.default_rng([int(P2["seed"]), 192, 7, 3]).random()
    # recorded params of earlier parts still compare equal with the kfree_* keys added
    assert run.params_ok_except(P, {k: v for k, v in P.items() if not k.startswith("kfree_")}, ())


def _rec(rng):
    return {"fits": {str(K): list(rng.normal(size=3 * K - 1)) for K in range(1, 5)}, "k5": list(rng.normal(size=14))}


def test_data_check():
    rng = np.random.default_rng(3)
    rec = _rec(rng)
    rcal = {"f": [2.0, 2.81], "bins": [0, 1, 2], "data_fits": {"2.0": {"S15N": [None, rec, None]}}}
    x = {"f": 2.0, "variant": "S15N", "fits": {**rec["fits"], "5": rec["k5"], "6": list(rng.normal(size=17))}}
    P = dict(run.PARAMS)
    assert run.kfree_data_check(x, rcal, P, 1) == []
    y = copy.deepcopy(x)
    y["fits"]["3"][2] += 1e-6
    assert run.kfree_data_check(y, rcal, P, 1) == ["S15N_1@f=2.0.fits.3"]
    y = copy.deepcopy(x)
    y["fits"]["5"][0] += 1e-6
    assert run.kfree_data_check(y, rcal, P, 1) == ["S15N_1@f=2.0.fits.5"]
    rec2 = dict(rec, k5=None)                      # R1-ERRCAL had no K = 5 fit: K = 5 is not compared
    assert run.kfree_data_check(y, {"f": [2.0, 2.81], "bins": [0, 1, 2], "data_fits": {"2.0": {"S15N": [None, rec2, None]}}}, P, 1) == []
    assert run.kfree_data_check(dict(x, f=2.4), rcal, P, 1) == []          # no R1-ERRCAL record at 2.4
    assert run.kfree_data_check(dict(x, variant="Full"), rcal, P, 1) == ["Full_1@f=2.0.missing"]
    assert run.kfree_data_check(dict(x, f=2.81), rcal, P, 1) == ["S15N_1@f=2.81.missing"]   # ran, record missing


def _dec(binlohi, res, dis, edge, k=5):
    return {"bin": binlohi, "resolvable": res, "almost_disjoint": dis, "edge": edge, "k": k}


def test_post_readings_and_conditional_verdict():
    P2 = run.kfree_params(dict(run.PARAMS))
    bins = P2["r1_bins"]
    ev = {"variants": {}, "label": "x", "labels": {},
          "per_set": [{"variant": "Full", "f": 2.4, "fit_fail": 1}, {"variant": "S15E", "f": 2.4, "gen_fail": 1}]}
    rcal = {"variants": {}}
    cases = {"S15E": (True, True), "S15N": (True, False), "Full": (False, False)}
    for v, (res, dis) in cases.items():
        per_f = {}
        for fk in ("2.0", "2.4", "2.81"):
            per_f[fk] = {"status": "evaluated", "verdict": "stale", "median_edge": 1.0, "n_resolvable": 9,
                         "bins": [_dec(list(bins[1]), res, dis, 9.2, k=6 if (v, fk) == ("S15N", "2.81") else 5)]}
        per_f["2.4"] = {"status": selaux.ERRCAL_GENERATOR, "verdict": selaux.ERRCAL_GENERATOR}
        ev["variants"][v] = {"per_f": per_f}
        rc = {}
        for fk in ("2.0", "2.81"):
            rc[fk] = {"status": "evaluated", "verdict": "not reproduced",
                      "bins": [_dec(list(bins[0]), True, True, 9.0), _dec(list(bins[1]), True, False, 9.9),
                               _dec(list(bins[2]), True, True, 9.4)],
                      "metal_rich_from_r1_selfit": [_dec(list(bins[3]), True, False, None),
                                                    _dec(list(bins[4]), False, False, None)]}
        rcal["variants"][v] = {"per_f": rc}
    out = run.kfree_post(P2, ev, rcal)
    V = out["variants"]
    assert V["S15E"]["readings"] == {"2.0": "almost disjoint", "2.4": selaux.ERRCAL_GENERATOR, "2.81": "almost disjoint"}
    assert V["S15N"]["readings"]["2.0"] == "not almost disjoint"
    assert V["Full"]["readings"]["2.81"] == "cannot resolve"
    assert V["S15N"]["readings"]["2.81"] == "not almost disjoint (at the K = 6 cap)"
    assert V["Full"]["readings"]["2.4"] == run.KFREE_FIT and V["S15N"]["readings"]["2.4"] == selaux.ERRCAL_GENERATOR
    assert out["label"] == f"at f = 2.0: almost disjoint; at f = 2.4: {selaux.ERRCAL_GENERATOR}; at f = 2.81: almost disjoint"
    # conditional verdicts at 2.0 and 2.81 only; this bin replaces R1-ERRCAL's
    assert set(V["S15E"]["conditional_verdicts"]) == {"2.0", "2.81"}
    c = V["S15E"]["conditional_verdicts"]["2.81"]
    assert c["verdict"] == "reproduced" and c["n_almost_disjoint"] == 3 and c["median_edge"] == 9.2
    assert V["S15N"]["conditional_verdicts"]["2.0"]["verdict"] == "not reproduced"
    assert V["Full"]["conditional_verdicts"]["2.0"]["n_resolvable"] == 3
    assert "verdict" not in V["S15E"]["per_f"]["2.81"] and V["S15E"]["per_f"]["2.81"]["reading"] == "almost disjoint"


def test_k6_fit_path():
    """K = 1-6 fits and the K = 7 mode-matching fit run on a small synthetic bin."""
    rng = np.random.default_rng(5)
    n = 1500
    tau = np.concatenate([rng.normal(5.0, 1.0, n // 2), rng.normal(11.0, 0.8, n - n // 2)])
    age = np.clip(tau + rng.normal(0, 0.5, n), 0.05, 19.9)
    err = np.full(n, 0.5)
    P2 = run.kfree_params(dict(run.PARAMS))
    P2["nstart"] = 2
    C = run.Ctx(P2)
    model = run.onedim(C, age, err, False, f=1.0)
    A, w = model.cells.A, model.cells.w
    fits = run.fit_mixtures(C, model, A, w, P2["kmax"], nstart=2, rng=rng)
    assert sorted(fits) == [1, 2, 3, 4, 5, 6]
    v, p, k7 = run.shape_from_fits(C, model, fits, 6, A, w, rng=rng, nstart=2)
    assert v["k"] == 6 and v["cap"] and k7 is not None and len(k7) == 3 * 7 - 1
    assert run.mixture_bounds(fits[6][0], 6)["n_sig_hi"] >= 0
