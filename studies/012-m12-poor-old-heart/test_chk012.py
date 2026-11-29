"""Offline tests of R22-CHK (README 4.14, T-070): frame mapping against astropy, label rules on synthetic
inputs (every branch), the chk run route (only r22_chk.json written, also when a load check stops) and the
parts guard. No network, no download."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

HERE = Path(__file__).parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))


def _import(name):
    spec = importlib.util.spec_from_file_location(f"study012chk_{name}", HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


X = _import("chk012")


# ---------------------------------------------------------------------------------------------
# frame mapping

def _stars(n=400, seed=3):
    rng = np.random.default_rng(seed)
    l = rng.uniform(-30, 30, n)
    b = rng.uniform(-30, 30, n)
    d = rng.uniform(1, 14, n)
    return l, b, d


@pytest.mark.parametrize("z_sun", [0.0, 0.0208])
def test_gminus_matches_astropy_to_1e9(z_sun):
    import astropy.units as u
    from astropy.coordinates import ICRS, Galactic, Galactocentric
    R0 = 8.2
    l, b, d = _stars()
    # The Centre exactly at (l, b) = (0, 0): astropy's default galcen_coord (Sgr A*) is about 0.05 deg off it.
    centre = Galactic(l=0 * u.deg, b=0 * u.deg).transform_to(ICRS())

    def frame(roll_deg):
        return Galactocentric(galcen_coord=centre, galcen_distance=np.hypot(R0, z_sun) * u.kpc,
                              z_sun=z_sun * u.kpc, roll=roll_deg * u.deg)

    def xyz(c):
        return c.x.to_value(u.kpc), c.y.to_value(u.kpc), c.z.to_value(u.kpc)

    form = {"conv": "G-", "R0": R0, "z_sun": z_sun, "mirror": False}
    # roll = 0 relies on astropy's rounded reference angle, about 3e-7 rad away from the Galactic frame's
    # orientation (about x). Calibrate that residual roll on one probe star at the north Galactic pole, then
    # check every other star against the hand-written mapping to 1e-9.
    probe = Galactic(l=[0.0] * u.deg, b=[90.0] * u.deg, distance=[1.0] * u.kpc).transform_to(frame(0.0))
    vp = X.helio_vectors(*xyz(probe), form)[0]
    resid = np.degrees(np.arctan2(vp[1], vp[2]))
    assert abs(resid) < 1e-4                                   # a tiny residual, not a convention difference
    for roll in (resid, -resid):
        gc = Galactic(l=l * u.deg, b=b * u.deg, distance=d * u.kpc).transform_to(frame(roll))
        v = X.unit(X.helio_vectors(*xyz(gc), form))
        if np.max(np.abs(v - X.unit_lb(l, b))) < 1e-9:
            break
    else:
        pytest.fail("hand-written G- mapping differs from astropy's Galactocentric frame by more than 1e-9")
    assert np.max(np.radians(X.angle_deg(v, X.unit_lb(l, b)))) < 1e-7      # arccos is coarse near 0
    # the Sun-Centre direction maps to (l, b) = (0, 0)
    sun_to_centre = X.helio_vectors(np.zeros(1), np.zeros(1), np.zeros(1), form)
    assert np.allclose(X.unit(sun_to_centre), [[1, 0, 0]], atol=1e-12)


def _positions(conv, l, b, d, R0=8.2, z_sun=0.0, s=1, mirror=False):
    """Inverse of helio_vectors for building test files."""
    u = X.unit_lb(l, b) * d[:, None]
    if mirror:
        u = u * np.array([1, -1, 1])
    if conv == "H":
        return s * u[:, 0], s * u[:, 1], u[:, 2]
    th = np.arctan2(z_sun, R0)
    c, sn = np.cos(th), np.sin(th)                  # inverse tilt R_y(+theta)
    v = np.column_stack([c * u[:, 0] + sn * u[:, 2], u[:, 1], -sn * u[:, 0] + c * u[:, 2]])
    if conv == "G-":
        return v[:, 0] - R0, v[:, 1], v[:, 2] + z_sun
    return R0 - v[:, 0], -v[:, 1], v[:, 2] + z_sun


@pytest.mark.parametrize("conv,kw,expect", [
    ("G-", {}, {"z_sun": 0.0, "r0_free": False, "mirror": False}),
    ("G-", {"z_sun": 0.0208}, {"z_sun": 0.0208}),
    ("G+", {}, {"mirror": False}),
    ("G+", {"mirror": True}, {"mirror": True}),
    ("H", {"s": -1}, {"s": -1}),
    ("H", {"s": 1}, {"s": 1}),
])
def test_frame_test_accepts_the_true_convention(conv, kw, expect):
    l, b, d = _stars()
    x, y, z = _positions(conv, l, b, d, **kw)
    fr = X.frame_test(x, y, z, l, b, 8.2, [7.5 + 0.05 * i for i in range(31)], 1.0)
    assert fr["accepted"] == conv and fr["label"] == conv
    for k, v in expect.items():
        assert fr["chosen_form"][k] == v
    assert fr["convention_median_deg"][conv] < 1e-6
    # the chosen form puts the Centre at the origin
    r3, rc = X.galcen_radii(np.array([x[0]]), np.array([y[0]]), np.array([z[0]]), fr["chosen_form"])
    xg = d[0] * X.unit_lb(l[:1], b[:1])[0] - np.array([8.2, 0, 0])
    assert abs(r3[0] - np.linalg.norm(xg)) < 0.05


def test_frame_free_r0_and_tie_break():
    l, b, d = _stars()
    x, y, z = _positions("G-", l, b, d, R0=7.9)
    fr = X.frame_test(x, y, z, l, b, 8.2, [7.5 + 0.05 * i for i in range(31)], 1.0)
    assert fr["accepted"] == "G-"
    ch = fr["chosen_form"]
    assert ch["r0_free"] and abs(ch["R0"] - 7.9) < 1e-9 and ch["z_sun"] == 0.0


def test_frame_unclear_when_none_or_two_conventions_fit():
    rng = np.random.default_rng(1)
    l, b, d = _stars()
    x, y, z = rng.normal(0, 5, (3, l.size))
    fr = X.frame_test(x, y, z, l, b, 8.2, [8.2], 1.0)
    assert fr["accepted"] is None and fr["label"] == "unclear" and fr["chosen_form"] is None
    # a huge tolerance lets every convention pass: not unique, so unclear
    x, y, z = _positions("G-", l, b, d)
    fr = X.frame_test(x, y, z, l, b, 8.2, [8.2], 180.0)
    assert fr["label"] == "unclear"


def test_h_radius_with_negative_sign():
    form = {"conv": "H", "s": -1, "R0": 8.2, "z_sun": 0.0, "mirror": False}
    r3, rc = X.galcen_radii(np.array([-8.2]), np.array([0.0]), np.array([0.0]), form)
    assert r3[0] == pytest.approx(0.0, abs=1e-12) and rc[0] == pytest.approx(0.0, abs=1e-12)


# ---------------------------------------------------------------------------------------------
# Part A labels

def _vals(**kw):
    base = {v: (0.40, 0.70) for v in X.VARIANTS}
    base.update(kw)
    return base


def test_curve_no_gap():
    assert X.curve_label(_vals(V0=(0.27, 0.88)), 0.05)["label"] == "no gap at the quoted points"


def test_curve_matched_by_and_v7_excluded():
    lab = X.curve_label(_vals(V3=(0.26, 0.92), V7=(0.25, 0.9)), 0.05)
    assert lab["label"] == "matched by" and lab["variants"] == ["V3"]
    lab = X.curve_label(_vals(V7=(0.25, 0.9)), 0.05)
    assert lab["label"] == "not matched"


def test_curve_partly_route_i():
    # V0 matches point A only; V1 matches point B (which V0 does not)
    lab = X.curve_label(_vals(V0=(0.26, 0.70), V1=(0.40, 0.88)), 0.05)
    assert lab["label"] == "partly matched by" and lab["variants"] == ["V1"]
    # a variant matching only the point V0 already matches is not "partly" by route (i)
    lab = X.curve_label(_vals(V0=(0.26, 0.70), V1=(0.27, 0.69)), 0.05)
    assert "V1" not in lab["variants"]


def test_curve_partly_route_ii_and_its_conditions():
    # V0 summed |diff| = 0.15 + 0.20 = 0.35; V4 = 0.08 + 0.09 = 0.17 <= 0.175
    lab = X.curve_label(_vals(V0=(0.40, 0.70), V4=(0.33, 0.81)), 0.05)
    assert lab["label"] == "partly matched by" and lab["variants"] == ["V4"]
    # 0.18 > 0.175: not partly
    lab = X.curve_label(_vals(V0=(0.40, 0.70), V4=(0.33, 0.80)), 0.05)
    assert lab["label"] == "not matched"
    # V0 missing a value: route (ii) does not apply
    lab = X.curve_label(_vals(V0=(None, 0.70), V4=(0.33, 0.81)), 0.05)
    assert "V4" not in lab["variants"]


def test_curve_missing_values_cannot_match():
    # a missing point never matches and blocks "matched" and route (ii)
    lab = X.curve_label(_vals(V2=(None, 0.70), V5=None, V6=(float("nan"), 0.70)), 0.05)
    assert lab["label"] == "not matched"
    lab = X.curve_label(_vals(V2=(None, 0.9), V6=(float("nan"), 0.9)), 0.05)
    assert lab["label"] == "partly matched by" and lab["variants"] == ["V2", "V6"]   # route (i) at point B only


def test_pixel_average_none_without_a_qualifying_pixel():
    f = np.ones(30)
    rapo = np.linspace(3.0, 6.99, 30)
    assert X.pixel_average(f, rapo, [3.0 + 0.5 * i for i in range(9)], 20) is None
    assert X.pixel_average(f, np.full(30, 3.2), [3.0 + 0.5 * i for i in range(9)], 20) == 1.0


# ---------------------------------------------------------------------------------------------
# Part B labels

def _c(lt_m2, lt_m1p5, lt_m1):
    return {"lt_m2": lt_m2, "lt_m1p5": lt_m1p5, "m2p7_to_m1p5": lt_m1p5, "lt_m1": lt_m1}


def _labels(s7r, s7R=None):
    c = {"S0": _c(5606, 30589, 100458), "S7r": s7r, "S7R": s7R or _c(0, 0, 0)}
    return X.statement_labels(c)


def test_subset_supported():
    labs = _labels(_c(4100, 18000, 60000))
    out = X.subset_label(labs)
    assert out["label"] == "R_GC < 4 kpc subset supported" and out["supported_forms"] == ["S7r"]
    assert labs["s3_lt_m2"]["samples"]["S0"]["predetermined"] is True
    assert labs["s3_lt_m1"]["samples"]["S0"]["predetermined"] is True


def test_subset_partly_when_consistency_fails():
    out = X.subset_label(_labels(_c(3500, 18000, 60000)))      # ">4,000" fails
    assert out["label"] == "partly supported"


def test_subset_not_supported():
    out = X.subset_label(_labels(_c(3000, 15000, 60000)))
    assert out["label"] == "not supported"
    # ">4,000" alone cannot support: S0 already agrees with it
    assert out["supporting"]["abstract"] == [] and "s3_lt_m2" not in out["supporting"]


def test_secondary_tier_and_whole_sample_lists():
    labs = X.statement_labels({"S0": _c(5606, 30589, 100458), "S7r": _c(5100, 21500, 95000),
                               "S7R": _c(0, 0, 0)})
    row = labs["f4_lt_m1p5"]["samples"]["S7r"]
    assert row["primary"] == "disagrees" and row["secondary"] == "agrees"      # 21,500 vs 20,000
    assert labs["f4_lt_m1"]["samples"]["S7r"]["secondary"] == "agrees"         # 90,000-99,999 in both tiers
    assert labs["s3_lt_m1"]["samples"]["S0"]["secondary"] == "disagrees"       # 100,458
    out = X.subset_label(labs)
    assert out["whole_sample_agreeing"]["f4_lt_m2"] == ["S7r"]          # 5,100 in 4,750-5,250; S0 5,606 not


def test_s7_masks():
    l = np.array([0.0, 0.0, 0.0, 0.0])
    b = np.zeros(4)
    plx = np.array([1 / 8.2 - 0.02, -0.5, np.nan, 1 / 2.0 - 0.02])    # at the Centre, <= 0, none, 6.2 kpc away
    m3, mc, none, le0 = X.s7_masks(l, b, plx, 0.02, 8.2, 4.0)
    assert m3.tolist() == [True, False, False, False] and mc.tolist() == [True, False, False, False]
    assert none.tolist() == [False, False, True, False] and le0.tolist() == [False, True, False, False]


# ---------------------------------------------------------------------------------------------
# the run route

def _setup_chk(tmp_path, monkeypatch):
    trun = _import("test_s012_run")
    run, ctx = trun._setup(tmp_path, monkeypatch)
    # positions in the G- convention for the kinematics file
    url_mh, url_kin = run.FILES["mh"]["url"], run.FILES["kin"]["url"]
    mh = pd.read_csv(ctx.files[url_mh])
    kin = pd.read_csv(ctx.files[url_kin]).merge(mh[["source_id", "l", "b"]], on="source_id")
    rng = np.random.default_rng(2)
    d = rng.uniform(2, 12, len(kin))
    l = np.asarray(np.where(kin["l"] > 180, kin["l"] - 360, kin["l"]), float)
    x, y, z = _positions("G-", l, kin["b"].to_numpy(float), d)
    kin = kin.drop(columns=["l", "b"]).assign(x=x, y=y, z=z)
    kin.to_csv(ctx.files[url_kin], index=False)
    monkeypatch.setitem(run.FILES["kin"], "md5", trun.D.md5_of(ctx.files[url_kin]))
    monkeypatch.setitem(run.PARAMS, "parts", ["chk"])
    monkeypatch.setitem(run.PARAMS, "chk_boot", 5)
    # formal results already present must stay byte-identical
    before = {}
    for name in ("summary", "load", "t1", "t2", "t3", "t4", "t5", "t6"):
        p = ctx.results / f"{name}.json"
        p.write_text(json.dumps({"formal": name}), encoding="utf-8")
        before[name] = p.read_bytes()
    return run, ctx, before


def _unchanged(ctx, before):
    for name, data in before.items():
        assert (ctx.results / f"{name}.json").read_bytes() == data, name


def test_chk_run_writes_only_r22_chk(tmp_path, monkeypatch):
    run, ctx, before = _setup_chk(tmp_path, monkeypatch)
    out = run.main(ctx)
    assert out["status"] == "evaluated" and out["frame"] == "G-"
    assert ctx.record_suffix == "_chk"
    assert ctx.saved == ["r22_chk"]
    _unchanged(ctx, before)
    p = ctx.results / "r22_chk.json"
    assert p.stat().st_size < 1024 ** 2
    res = json.loads(p.read_text(encoding="utf-8"))
    assert set(res["curve"]["variants"]) == set(X.VARIANTS)
    for v in X.VARIANTS:
        assert isinstance(res["curve"]["variants"][v], dict), v
    assert res["counts"]["samples"]["S0"]["lt_m1p5"] == 300
    assert res["curve"]["label"]["label"] in ("no gap at the quoted points", "matched by", "partly matched by",
                                              "not matched")
    # no checkpoint folder was made
    assert not (tmp_path / "cache").exists()


def test_chk_run_failed_load_check_leaves_formal_results(tmp_path, monkeypatch):
    run, ctx, before = _setup_chk(tmp_path, monkeypatch)
    monkeypatch.setitem(run.FILES["kin"], "md5", "0" * 32)
    out = run.main(ctx)
    assert out["status"] == "not evaluable" and "L1" in out["reason"]
    assert ctx.saved == ["r22_chk"]
    _unchanged(ctx, before)
    res = json.loads((ctx.results / "r22_chk.json").read_text(encoding="utf-8"))
    assert res["status"] == "not evaluable"


def test_chk_frame_unclear_without_positions(tmp_path, monkeypatch):
    trun = _import("test_s012_run")
    run, ctx = trun._setup(tmp_path, monkeypatch)
    monkeypatch.setitem(run.PARAMS, "parts", ["chk"])
    monkeypatch.setitem(run.PARAMS, "chk_boot", 3)
    out = run.main(ctx)
    res = json.loads((ctx.results / "r22_chk.json").read_text(encoding="utf-8"))
    assert out["frame"] == "unclear"
    for v in X.FRAME_VARIANTS:
        assert res["curve"]["variants"][v] == "not computable (frame unclear)"
    for s in X.FRAME_SAMPLES:
        assert res["counts"]["samples"][s] is None


# ---------------------------------------------------------------------------------------------
# the parts guard

class Formal:
    max_save_bytes = None
    results = HERE / "results"


def test_parts_guard(monkeypatch):
    run = _import("run")
    assert run.PARAMS["parts"] == run.ALL_PARTS and run.FORMAL_FIXED["parts"] == run.ALL_PARTS
    for k, v in run.CHK_REGISTERED.items():
        assert run.PARAMS[k] == v
    assert run.PARAMS["chk_boot"] == 200 and run.CHK_BOOT_FLOOR == 200
    P = dict(run.PARAMS)
    run.check_chk_params(P)
    run.check_chk_params(dict(P, chk_boot=300))
    for bad in ({"chk_boot": 199}, {"chk_boot": 250.0}, {"chk_tol": 0.06}, {"chk_rgc_kpc": 5.0},
                {"chk_frame_r0_grid": [7.0, 9.0, 0.05]}):
        with pytest.raises(ValueError, match="README 4.14"):
            run.check_chk_params(dict(P, **bad))
    monkeypatch.setitem(run.PARAMS, "parts", ["t1", "chk"])
    with pytest.raises(ValueError, match="runs alone"):
        run.main(Formal())
    # a formal chk run with a non-registered value stops before touching any file
    monkeypatch.setitem(run.PARAMS, "parts", ["chk"])
    monkeypatch.setitem(run.PARAMS, "chk_tol", 0.1)
    with pytest.raises(ValueError, match="README 4.14"):
        run.main(Formal())
