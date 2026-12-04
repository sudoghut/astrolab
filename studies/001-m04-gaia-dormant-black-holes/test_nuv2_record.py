"""Offline tests of T-096 (README section 2, "Post-hoc NUV re-derivation and activity check"): the field-centre
coverage rule and its fallback, the known-answer check, the monotonic Mamajek sequence, the (b) summary rule, the four
predictions' arithmetic (against T-094's code and stored numbers), the activity reading, the freeze, and that T-094's
frozen nuv_record.json is untouched. No network, no writes to results/ (fixtures in tmp_path)."""
import hashlib
import importlib.util
import json
import shutil
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from astrolab.results import write_json

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import nuv  # noqa: E402
import nuv2  # noqa: E402

spec = importlib.util.spec_from_file_location("study001_run_t096", HERE / "run.py")
run = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = run
spec.loader.exec_module(run)

# sha256 of results/nuv_record.json as frozen by T-094 (commit 664c84b's run; README 5o), line endings normalised to
# LF (gate 1, S2: a formal run on Windows rewrites the file with CRLF through astrolab.results.write_json)
NUV_RECORD_SHA256 = "ec53ef51428877c64da6b98bcefffe7c69ffa45bdc1d9b18ed1b76b551718c11"


def lf_sha256(path):
    return hashlib.sha256(Path(path).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
T094 = json.loads((HERE / "results" / "nuv_record.json").read_text(encoding="utf-8"))
SRC = nuv2.t094_inputs(T094)
SID = SRC["source_id"]
RA0, DEC0 = SRC["ra"], SRC["dec"]
FC = (RA0 + 0.05, DEC0 - 0.05)              # synthetic field centre near the source
R_CUT = 0.5

MAMAJEK = """# Version 2022.04.16
#SpT   Teff  logT  Bp-Rp   M_G   Msun  #SpT
B9V   10700 4.029 -0.050  0.50  2.75  B9V
A0V    9700 3.987  0.000  1.11  2.18  A0V
A5V    8100 3.908  0.194  1.83  1.88  A5V
A7V    7760 3.890  0.263  2.06  1.77  A7V
A8V    7590 3.880  0.320  2.17  1.81  A8V
F0V    7220 3.859  0.377  2.42  1.61  F0V
F2V    6820 3.834  0.490  2.80  1.46  F2V
F5V    6550 3.816  0.587  3.24  1.33  F5V
G0V    5930 3.773  0.784  4.38  1.06  G0V
K5V    4440 3.647  1.433  6.75  0.69  K5V
#SpT   Teff  logT  Bp-Rp   M_G   Msun  #SpT
"""
COLS = list(nuv.GALEX_REQUIRED) + list(nuv.GALEX_OPTIONAL) + list(nuv2.GALEX_FIELD_COLS)


def asu(rows, cols=COLS):
    head = ("#INFO\tserver_software=VizieR\n#Table\tII_335_galex_ais:\n#Name: II/335/galex_ais\n"
            + "".join(f"#Column\t{c}\t(F10.6)\n" for c in cols))
    lines = ["\t".join(cols), "\t".join("x" for _ in cols), "\t".join("-" * 6 for _ in cols)]
    for r in rows:
        lines.append("\t".join("" if r.get(c) is None else f"{r[c]}" for c in cols))
    return head + "\n".join(lines) + "\n"


def at(r_deg, pa_deg, c=FC):
    """Point at distance r_deg and position angle pa_deg from c (small-angle, accurate enough at < 1 deg)."""
    d = c[1] + r_deg * np.cos(np.radians(pa_deg))
    return c[0] + r_deg * np.sin(np.radians(pa_deg)) / np.cos(np.radians(c[1])), d


def grow(ra, dec, nuv_=21.0, flags=0):
    r = nuv.sep_arcsec(FC[0], FC[1], ra, dec) / 3600.0
    return {"RAJ2000": f"{ra:.6f}", "DEJ2000": f"{dec:.6f}", "NUVmag": nuv_, "e_NUVmag": 0.05, "FUVmag": None,
            "e_FUVmag": None, "Nafl": flags, "Nexf": 0, "Fafl": 0, "NUVexp": 150.0, "FUVexp": 150.0,
            "r.fov": round(r, 5), "E(B-V)": 0.3, "RAfdeg": FC[0], "DEfdeg": FC[1], "tile": 50001, "img": 1}


def field(seed=2, giant_c=(8.5, 9.5), tmpl_c=3.0, n_gap=10, a_g=1.0, e_bp=0.5, act=None, n_red=0):
    """Synthetic field: (GALEX rows, Gaia window). All window stars lie within 0.42 deg of one field centre except
    n_gap bright blue stars at 0.53 deg (a tile gap), each with six GUVcat rows inside the field within 3 arcmin:
    T-094's rule calls them covered (non-detections), T-096's does not."""
    rng = np.random.default_rng(seed)
    gx, gaia = [], []
    plx_s = SRC["plx_s"]

    def bg(ra, dec, toward=False):
        r0 = nuv.sep_arcsec(FC[0], FC[1], ra, dec) / 3600.0
        pa0 = np.degrees(np.arctan2((ra - FC[0]) * np.cos(np.radians(FC[1])), dec - FC[1]))
        for k in range(6):
            rr = (0.485 + 0.002 * k) if toward else r0 + (0.02 if r0 < 0.4 else -0.02) * (1 + 0.1 * k)
            gx.append(grow(*at(rr, pa0 + (k - 2.5) * (0.6 if toward else 2.0))))

    def star(i, g, bp_rp, plx, nuv_minus_g, r=None, detect=True, mh=0.0):
        ra, dec = at(rng.uniform(0.02, 0.42) if r is None else r, rng.uniform(0, 360))
        gaia.append({"source_id": 1000 + i, "ra": ra, "dec": dec, "phot_g_mean_mag": g, "bp_rp": bp_rp,
                     "parallax": plx, "parallax_error": 0.02, "ruwe": 1.0, "ag_gspphot": a_g, "ebpminrp_gspphot": e_bp,
                     "teff_gspphot": 5000.0, "logg_gspphot": 3.0, "mh_gspphot": mh})
        bg(ra, dec, toward=r is not None and r > R_CUT)
        if detect:
            gx.append(grow(ra + 0.3 / 3600, dec + 0.2 / 3600, nuv_=round(g + nuv_minus_g, 4)))

    mg_src = SRC["mg_obs"]
    for i, c in enumerate(np.linspace(giant_c[0], giant_c[1], 20)):
        plx = plx_s * rng.uniform(0.9, 1.1)
        star(i, mg_src + rng.uniform(-0.5, 0.5) + 10 - 5 * np.log10(plx), SRC["bp_rp"] + rng.uniform(-0.1, 0.1), plx, c,
             mh=-0.1 + 0.01 * i)
    kept, _ = nuv2.monotonic_rows(nuv.parse_mamajek(MAMAJEK)[1], nuv2.DEFAULTS)
    rows = kept.to_dict(orient="records")
    for j in range(15):
        mp = nuv.member_props(rows, rng.uniform(1.4, 1.9), 0.1)
        plx = plx_s * rng.uniform(0.9, 1.1)
        for k, dm_ in enumerate((-0.2, 0.0, 0.2)):
            star(100 + 3 * j + k, mp["mg"] + a_g + dm_ + 10 - 5 * np.log10(plx), mp["bp_rp0"] + e_bp, plx, tmpl_c)
            star(500 + 3 * j + k, mp["mg_faint"] - 0.75 + a_g + dm_ + 10 - 5 * np.log10(plx),
                 mp["bp_rp0"] + 0.15 + e_bp, plx, tmpl_c)
    for j in range(40):                                        # bright blue stars inside the field: detected
        star(800 + j, 13.0, 0.4, plx_s, 2.5)
    for j in range(n_red):                                     # depth-limited red stars inside the field (S1)
        star(700 + j, 14.8, 0.9, plx_s, 6.0, detect=False)
    for j in range(n_gap):                                     # bright blue stars in a tile gap: no GUVcat row
        star(900 + j, 13.0, 0.4, plx_s, 2.5, r=0.53, detect=False)
    gx.append({**grow(RA0 + 0.2 / 3600, DEC0), "NUVmag": 19.2179, "e_NUVmag": 0.0916, "Nafl": 1})
    gaia.append({"source_id": SID, "ra": RA0, "dec": DEC0, "phot_g_mean_mag": SRC["g"], "bp_rp": SRC["bp_rp"],
                 "parallax": 0.30, "parallax_error": 0.03, "ruwe": 3.0, "ag_gspphot": 0.445, "ebpminrp_gspphot": 0.235,
                 "teff_gspphot": 4340.0, "logg_gspphot": 1.69, "mh_gspphot": -0.47})
    gx.sort(key=lambda r: nuv.sep_arcsec(RA0, DEC0, float(r["RAJ2000"]), float(r["DEJ2000"])))
    return gx, pd.DataFrame(gaia)


class Ctx:
    def __init__(self, tmp, replies, gaia, act=None, ref_count=500, bins=None):
        self.tmp, self.replies, self.gaia = tmp, list(replies), gaia
        self.act = act if act is not None else pd.DataFrame(
            [{"activityindex_espcs": np.nan, "activityindex_espcs_uncertainty": np.nan,
              "activityindex_espcs_input": None}])
        self.ref_count, self.bins = ref_count, bins
        self.urls, self.labels = [], []

    def http(self, url, label=None, **kw):
        self.urls.append(url)
        p = self.tmp / f"h{len(self.urls)}.txt"
        p.write_text(self.replies.pop(0) if "asu-tsv" in url else MAMAJEK, encoding="utf-8")
        return p

    def count(self, from_where, service="gaia"):
        if "activityindex_espcs IS NOT NULL" in from_where:
            self.labels.append("count ref")
            return self.ref_count
        assert "parallax BETWEEN" in from_where
        self.labels.append("count")
        return len(self.gaia) - 1

    def tap(self, adql, service="gaia", label=None, **kw):
        self.labels.append(label)
        if label == "T-096 Gaia DR3 window (T-094's query)":
            assert f"OR source_id = {SID}" in adql and kw.get("mode") == "async"
            return self.gaia
        if label == "T-096 ESP-CS activity index":
            assert "activityindex_espcs_uncertainty" in adql and f"source_id = {SID}" in adql
            return self.act
        if label == "T-096 ESP-CS reference histogram":
            assert "GROUP BY b" in adql and "FLOOR(ap.activityindex_espcs / 0.005)" in adql
            return pd.DataFrame(self.bins or [], columns=["b", "n"])
        raise AssertionError(label)


class NoNet:
    def http(self, *a, **k):
        raise AssertionError("no query expected")
    tap = count = http


# ---------------------------------------------------------------------------------------------

def test_monotonic_rows_synthetic_and_real():
    kept, dropped = nuv2.monotonic_rows(nuv.parse_mamajek(MAMAJEK)[1], nuv2.DEFAULTS)
    assert list(dropped.SpT) == ["A7V"]
    by_t = kept.sort_values("Teff")
    assert np.all(np.diff(by_t.Msun.to_numpy()) >= 0) and np.all(np.diff(kept.Msun.to_numpy()) >= 0)
    mp = nuv.member_props(kept.to_dict(orient="records"), 1.79, 0.1)
    assert mp["mg_faint"] == pytest.approx(2.17)          # A8V; A7V (2.06) dropped
    assert mp["bp_rp0"] == pytest.approx(0.377 + (0.320 - 0.377) * (1.79 - 1.61) / (1.81 - 1.61))
    # the frozen T-094 Mamajek rows (no new data): A7V and A3V are dropped; the 1.46 and 1.67 Msun members unchanged
    rk, rd = nuv2.monotonic_rows(pd.DataFrame(T094["mamajek_rows"]), nuv2.DEFAULTS)
    assert list(rd.SpT) == ["A7V", "A3V"]
    assert np.all(np.diff(rk.sort_values("Teff").Msun.to_numpy()) >= 0)
    new = nuv2.members(rk.to_dict(orient="records"), SRC["m2"], nuv2.DEFAULTS)
    for key in ("flame_x0.7", "flame", "flame_spec"):                                 # unchanged
        assert new[key]["mg"] == pytest.approx(T094["members"][key]["mg"])
        assert new[key]["mg_faint"] == pytest.approx(T094["members"][key]["mg_faint"])
    assert new["flame_x1.3"]["mg"] == pytest.approx(2.039, abs=1e-3)                   # T-094: 1.780
    assert new["flame_x1.3"]["bp_rp0"] == pytest.approx(0.209, abs=1e-3)               # T-094: 0.135
    # the alternative (dropping the cooler row of each pair, A8V and A4V, instead of A7V and A3V; README, gates 1-2):
    # flame_spec at 2.118 / 0.234 and flame_x1.3 back at T-094's 1.780 / 0.135 (M_G,faint 2.19)
    alt = pd.DataFrame(T094["mamajek_rows"])
    alt = alt[~alt.SpT.isin(["A8V", "A4V"])].sort_values(["Msun", "Teff"]).to_dict(orient="records")
    a = nuv.member_props(alt, SRC["m2"]["flame_spec"] / 2, 0.1)
    assert a["mg"] == pytest.approx(2.118, abs=1e-3) and a["bp_rp0"] == pytest.approx(0.234, abs=1e-3)
    a = nuv.member_props(alt, SRC["m2"]["flame_x1.3"] / 2, 0.1)
    assert a["mg"] == pytest.approx(T094["members"]["flame_x1.3"]["mg"], abs=1e-6)
    assert a["bp_rp0"] == pytest.approx(T094["members"]["flame_x1.3"]["bp_rp0"], abs=1e-6)
    assert a["mg_faint"] == pytest.approx(2.19)


def test_coverage_rule_and_fallback():
    gx, gaia = field()
    g = nuv.parse_asu_tsv(asu(gx))[1]
    df = pd.DataFrame([{c: nuv._num(r.get(c)) for c in COLS} for r in g])
    win = gaia[gaia.source_id != SID].reset_index(drop=True)
    cov, info = nuv2.coverage(win, df, (RA0, DEC0), 1.5, nuv2.DEFAULTS)
    gap = win.source_id >= 1900
    assert info["rule"] == "field centres" and info["fields"]["n_fields"] == 1 and info["fields"]["passed"]
    assert info["r_cut_deg"] == pytest.approx(R_CUT, abs=0.01) and info["r_edge_deg"] == pytest.approx(info["r_cut_deg"] - 0.02)
    assert cov.covered_t094[gap].all() and not cov.covered[gap].any()           # the tile gap: T-094 yes, T-096 no
    assert cov.covered[~gap].all()
    fb, info2 = nuv2.coverage(win, df.drop(columns=["RAfdeg", "DEfdeg", "tile", "img"]), (RA0, DEC0), 1.5,
                              nuv2.DEFAULTS)
    assert info2["rule"].startswith("fallback") and not fb.covered[gap].any()
    assert fb.covered[~gap].mean() > 0.95                  # triangle bound: sufficient, slightly stricter
    bad = df.copy()
    bad["r.fov"] = bad["r.fov"] + 0.05                     # r.fov inconsistent with the field centres
    _, info3 = nuv2.coverage(win, bad, (RA0, DEC0), 1.5, nuv2.DEFAULTS)
    assert info3["fields"]["passed"] is False


def test_known_answer_counts():
    st = pd.DataFrame({"covered": [True] * 40, "covered_t094": [True] * 40, "shared": [False] * 40,
                       "matched": [True] * 38 + [False] * 2})
    m = np.ones(40, bool)
    r = nuv2.known_answer(st, m, nuv2.DEFAULTS)
    assert r["reading"] == "passed" and r["max_unmatched"] == 2                       # floor(0.05 x 40)
    st.loc[0, "matched"] = False
    assert nuv2.known_answer(st, m, nuv2.DEFAULTS)["reading"] == "failed (3 of 40 unmatched)"
    r = nuv2.known_answer(st.iloc[18:38], m[18:38], nuv2.DEFAULTS)                     # n = 20: at least 1 allowed
    assert r["max_unmatched"] == 1 and r["reading"] == "passed"
    assert nuv2.known_answer(st.iloc[:19], m[:19], nuv2.DEFAULTS)["reading"] == nuv2.READ_KA[2]


def test_known_answer_box_excludes_depth_limited_red_stars(tmp_path):
    """Gate 1 (S1): red, faint stars inside the field that GALEX's depth misses fail T-094's box, not T-096's."""
    gx, gaia = field(n_red=8)
    rd, fr = nuv2.nuv2_record(Ctx(tmp_path, [asu(gx)], gaia), T094, dict(nuv2.DEFAULTS), tmp_path)
    ka = rd["known_answer"]
    assert ka["reading"] == "passed" and ka["n_unmatched"] == 0
    old = ka["t094_sample"]
    k = old["t096_coverage"]["n_unmatched"]          # the red stars (one may meet another star's row by chance)
    assert k >= 6 and old["t096_coverage"]["reading"].startswith("failed")
    assert old["t094_coverage"]["n_unmatched"] == k + 10                                 # plus the 10 in the gap


def test_robust_r_cut_and_fov_summary():
    prm = nuv2.DEFAULTS
    r = np.concatenate([np.linspace(0.0, 0.499, 5000), [0.61]])                          # one outlier row
    rc, summ = nuv2.robust_r_cut(r, prm)
    assert rc == 0.50 and summ["max"] == 0.61 and summ["n_above_r_cut"] == 1
    rc, _ = nuv2.robust_r_cut(np.linspace(0.0, 0.549, 5000), prm)
    assert rc == 0.55
    rc, _ = nuv2.robust_r_cut(np.linspace(0.0, 0.58, 5000), prm)
    assert rc == pytest.approx(np.percentile(np.linspace(0.0, 0.58, 5000), 99.9))        # above both snaps
    assert nuv2.robust_r_cut(np.array([np.nan]), prm)[0] is None
    base = np.linspace(0.0, 0.499, 5000)                                                 # several outliers (gate 2)
    rc, summ = nuv2.robust_r_cut(np.concatenate([base, [0.58, 0.60, 0.61]]), prm)        # 0.06% of rows: ignored
    assert rc == 0.50 and summ["n_above_r_cut"] == 3
    many = np.concatenate([base, np.full(10, 0.60)])                                     # 0.2% of rows: not ignored
    rc, summ = nuv2.robust_r_cut(many, prm)
    assert rc == pytest.approx(np.percentile(many, 99.9)) and rc > 0.555 and summ["n_above_r_cut"] < 10
    gx, gaia = field()
    g = nuv.parse_asu_tsv(asu(gx))[1]
    df = pd.DataFrame([{c: nuv._num(r_.get(c)) for c in COLS} for r_ in g])
    _, chk = nuv2.fields_of(df, prm)
    assert chk["abs_delta_median_deg"] < 1e-3 and chk["abs_delta_q99_deg"] < prm["fov_check_deg"]


def test_edge_margin_from_measured_delta_and_fallback_with_robust_r_cut():
    """Gate 2: edge margin = max(0.02 deg, the measured 99th percentile of |delta|); the fallback rule uses the robust
    R_cut (a stray row with r.fov 0.61 is ignored and counted)."""
    gx, gaia = field()
    g = nuv.parse_asu_tsv(asu(gx))[1]
    df = pd.DataFrame([{c: nuv._num(r_.get(c)) for c in COLS} for r_ in g])
    win = gaia[gaia.source_id != SID].reset_index(drop=True)
    gap = win.source_id >= 1900
    _, info = nuv2.coverage(win, df, (RA0, DEC0), 1.5, nuv2.DEFAULTS)
    assert info["edge_margin_deg"] == 0.02 and info["r_edge_deg"] == pytest.approx(info["r_cut_deg"] - 0.02)
    off = df.copy()
    idx = off.index[:max(1, int(0.015 * len(off)))]                                      # 1.5% of rows off by 0.03 deg
    off.loc[idx, "r.fov"] = off.loc[idx, "r.fov"] - 0.03
    loose = {**nuv2.DEFAULTS, "fov_check_deg": 0.05}     # with the registered 0.02 check, q99 > 0.02 fails it
    _, info = nuv2.coverage(win, off, (RA0, DEC0), 1.5, loose)
    assert info["fields"]["passed"] and info["fields"]["abs_delta_q99_deg"] > 0.02
    assert info["edge_margin_deg"] == pytest.approx(info["fields"]["abs_delta_q99_deg"])
    assert info["r_edge_deg"] == pytest.approx(info["r_cut_deg"] - info["edge_margin_deg"])
    stray = pd.DataFrame([{**{c: None for c in COLS}, "RAJ2000": RA0 + 1.2, "DEJ2000": DEC0, "NUVmag": 20.0,
                           "e_NUVmag": 0.1, "Nafl": 0, "Nexf": 0, "r.fov": 0.61}])
    fb_df = pd.concat([df, stray], ignore_index=True).drop(columns=list(nuv2.GALEX_FIELD_COLS))
    fb, info = nuv2.coverage(win, fb_df, (RA0, DEC0), 1.5, nuv2.DEFAULTS)
    assert info["rule"].startswith("fallback") and info["r_cut_deg"] == 0.50 and info["rfov"]["n_above_r_cut"] == 1
    assert info["edge_margin_deg"] == 0.02 and not fb.covered[gap].any() and fb.covered[~gap].mean() > 0.95


def test_histogram_adql_and_reference_too_large(tmp_path):
    fw = nuv2.act_reference_where(4340.0, 1.69, nuv2.DEFAULTS)
    assert "ap.teff_gspphot BETWEEN 4090.0 AND 4590.0" in fw and "ap.logg_gspphot BETWEEN 1.190 AND 2.190" in fw
    assert "gs.phot_g_mean_mag BETWEEN 10.5 AND 12.5" in fw and "activityindex_espcs IS NOT NULL" in fw
    assert nuv2.histogram_adql(fw, nuv2.DEFAULTS) == (
        "SELECT b, COUNT(*) AS n FROM (SELECT FLOOR(ap.activityindex_espcs / 0.005) AS b FROM " + fw
        + ") AS t GROUP BY b ORDER BY b")

    class TooLarge(RuntimeError):
        pass

    class Big(Ctx):
        def tap(self, adql, service="gaia", label=None, **kw):
            if label == "T-096 ESP-CS reference histogram":
                raise TooLarge("over the row cap")
            return super().tap(adql, service, label, **kw)
    gx, gaia = field()
    act = pd.DataFrame([{"activityindex_espcs": 0.2, "activityindex_espcs_uncertainty": 0.001,
                         "activityindex_espcs_input": "M2"}])
    rd, fr = nuv2.nuv2_record(Big(tmp_path, [asu(gx)], gaia, act=act), T094, dict(nuv2.DEFAULTS), tmp_path)
    assert fr["status"] == "frozen" and rd["activity"]["reading"] == nuv2.READ_ACT[5]


def test_full_flow_readings_and_freeze(tmp_path):
    gx, gaia = field()
    ctx = Ctx(tmp_path, [asu(gx)], gaia)
    res = tmp_path / "results"
    res.mkdir()
    rd, fr = nuv2.nuv2_record(ctx, T094, dict(nuv2.DEFAULTS), res)
    assert ctx.labels[:2] == ["count", "T-096 Gaia DR3 window (T-094's query)"]           # counted before fetching
    assert "T-096 ESP-CS reference histogram" not in ctx.labels                          # no index: no reference
    assert "RAfdeg" in ctx.urls[0] and fr["status"] == "frozen"
    ka = rd["known_answer"]
    assert ka["reading"] == "passed" and ka["n_unmatched"] == 0 and ka["n"] >= 40
    assert ka["t094_rule"]["n_unmatched"] == 10 and ka["t094_rule"]["reading"].startswith("failed")
    assert rd["a_reading"] == nuv.READ_A[1] and rd["a"]["p"] == 0.0
    mh = rd["a"]["comparison_mh_gspphot"]
    assert mh["n"] == 20 and mh["median"] == pytest.approx(-0.005) and mh["source_gspphot"] == -0.47
    assert rd["mamajek_dropped"] == ["A7V"]
    assert set(rd["b_summary"]) == set(nuv2.PREDICTIONS)
    assert all(v == nuv2.READ_SUMMARY[0] for v in rd["b_summary"].values())             # templates 3 mag: all excluded
    assert rd["bias_dependence"] == {"central": nuv2.READ_BIAS[0], "conservative": nuv2.READ_BIAS[0]}
    assert rd["activity"]["reading"] == nuv2.READ_ACT[3]
    assert rd["combined"] == nuv2.READ_COMB[2]
    assert "field_centres" not in rd["coverage"] and "field_centres" in fr["coverage"]
    blob = json.dumps(fr)
    assert len(blob.encode()) < 1024 ** 2 and "NaN" not in blob
    (res / "nuv2_record.json").write_text(blob, encoding="utf-8")
    rd2, fr2 = nuv2.nuv2_record(NoNet(), T094, dict(nuv2.DEFAULTS), res)                # frozen: no query
    assert fr2 == fr and json.dumps(rd2, sort_keys=True) == json.dumps(rd, sort_keys=True)
    rd3, _ = nuv2.nuv2_record(NoNet(), None, dict(nuv2.DEFAULTS), res)                   # frozen file needs no T-094
    assert json.dumps(rd3, sort_keys=True) == json.dumps(rd, sort_keys=True)


def test_coverage_failure_makes_a_and_b_not_evaluable(tmp_path):
    gx, gaia = field()
    for r in gx:                                            # every r.fov off by 0.05 deg: the consistency check fails
        r["r.fov"] = round(r["r.fov"] + 0.05, 5)
    rd, fr = nuv2.nuv2_record(Ctx(tmp_path, [asu(gx)], gaia), T094, dict(nuv2.DEFAULTS), tmp_path)
    assert rd["known_answer"]["reading"].startswith("not evaluable (field centres")
    assert rd["a_reading"] == nuv2.NE_COVERAGE and all(v == nuv2.NE_COVERAGE for v in rd["b_summary"].values())
    assert rd["combined"] == nuv.NE


def test_field_column_retry_and_failures(tmp_path):
    gx, gaia = field()
    plain = [{k: v for k, v in r.items() if k not in nuv2.GALEX_FIELD_COLS} for r in gx]
    ctx = Ctx(tmp_path, ["#INFO\tError=Unknown column RAfdeg\n", asu(plain, COLS[:13])], gaia)
    rd, fr = nuv2.nuv2_record(ctx, T094, dict(nuv2.DEFAULTS), tmp_path)
    assert "RAfdeg" in ctx.urls[0] and "RAfdeg" not in ctx.urls[1]
    assert ctx.urls[1] == nuv.galex_url(RA0, DEC0, nuv2.DEFAULTS)                       # T-094's URL exactly
    assert fr["coverage"]["rule"].startswith("fallback") and fr["status"] == "frozen"
    assert rd["known_answer"]["t094_rule"]["n_unmatched"] == 10

    class Down(Ctx):
        def tap(self, adql, service="gaia", label=None, **kw):
            if label == "T-096 ESP-CS activity index":
                raise ConnectionError("timeout")
            return super().tap(adql, service, label, **kw)
    rd, fr = nuv2.nuv2_record(Down(tmp_path, [asu(gx)], gaia), T094, dict(nuv2.DEFAULTS), tmp_path / "d")
    assert fr["status"] == "not frozen (query failed: activity)"
    assert rd["activity"]["reading"].startswith("not evaluable (ConnectionError")
    rd, fr = nuv2.nuv2_record(Ctx(tmp_path, ["<html>down</html>"], gaia), T094, dict(nuv2.DEFAULTS), tmp_path / "e")
    assert fr["status"] == "frozen" and "no table" in rd["a_reading"]                   # content error: an outcome

    class TooLarge(RuntimeError):
        pass

    class Big(Ctx):
        def http(self, url, label=None, **kw):
            raise TooLarge("over the cap")
    with pytest.raises(TooLarge):
        nuv2.nuv2_record(Big(tmp_path, [], gaia), T094, dict(nuv2.DEFAULTS), tmp_path / "f")


def test_summary_rule_cases():
    X, N, E = nuv.READ_B[0], nuv.READ_B[1], nuv.NE
    s = nuv2.summarise
    assert s({"a": X, "b": X}) == "excluded at every M2 key"
    assert s({"a": X, "b": E, "c": X}) == "excluded at every evaluable M2 key (2 of 3; not evaluable: b)"
    assert s({"a": X, "b": N, "c": E}) == "not excluded at some evaluable M2 key (b)"
    assert s({"a": E, "b": E}) == "not evaluable (no evaluable M2 key)"
    assert nuv2.combine_kinds([X, X]) == X and nuv2.combine_kinds([X, E]) == E and nuv2.combine_kinds([N, E]) == N
    b = nuv2.bias_dependence
    assert b(s({"a": X}), s({"a": N})) == nuv2.READ_BIAS[1]
    assert b(s({"a": X, "b": E}), s({"a": X, "b": E})) == nuv2.READ_BIAS[0]
    assert b(s({"a": X}), s({"a": X, "b": E})) == nuv2.READ_BIAS[1]     # "every key" vs "every evaluable key"
    assert b(nuv2.NE_COVERAGE, s({"a": X})) == nuv.NE


def test_prediction_arithmetic_against_t094():
    dms = nuv2.distances(SRC, nuv2.DEFAULTS)
    t94 = json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))["post_hoc_dr4"]["t094"]
    assert dms["central_corrected"] == pytest.approx(t94["dm"], abs=1e-9)                # 11.916
    assert dms["conservative_raw"] == pytest.approx(t94["dm_far"], abs=1e-9)             # 12.380 (T-094's choice)
    assert dms["conservative_corrected"] == pytest.approx(12.015, abs=0.001)
    assert dms["central_raw"] == pytest.approx(5 * np.log10(100 / SRC["parallax_dr4"]))  # 12.263
    # the T-094 cell window:flame_x0.7 (dwarf) from its stored quantiles: 18.46, 19.35 and, bias-corrected, 18.99
    c94 = t94["b"]["window:flame_x0.7"]["templates"]["dwarf"]
    mem = T094["members"]["flame_x0.7"]
    ext = {"a_g": t94["b"]["window:flame_x0.7"]["a_g"]}
    g = lambda mg, dm: mg + ext["a_g"] + dm - 2.5 * np.log10(2)                          # noqa: E731
    assert g(mem["mg"], dms["central_corrected"]) + c94["template_median"] == pytest.approx(c94["nuv_pair"], abs=1e-9)
    assert g(mem["mg_faint"], dms["conservative_raw"]) + c94["template_q"] == pytest.approx(c94["nuv_pair_faint"], abs=1e-9)
    assert g(mem["mg_faint"], dms["conservative_corrected"]) + c94["template_q"] == pytest.approx(18.99, abs=0.005)
    # kind_cell reproduces T-094's _pair_cell on the same templates (central = nuv_pair, conservative_raw = faint)
    vals = [4.0 + 0.03 * i for i in range(13)]
    mask = np.ones(len(vals), bool)
    prm = nuv2.DEFAULTS
    k96 = nuv2.kind_cell(vals, mask, mem, "dwarf", ext, prm, dms, 19.2179, 0.0916)["predictions"]
    k94 = nuv._pair_cell(vals, pd.DataFrame({"shared": [False] * 13, "covered": [True] * 13}), mask, mem, "dwarf", ext,
                         prm, dms["central_corrected"], dms["conservative_raw"], 19.2179, 0.0916)
    assert k96["central_corrected"]["nuv_pair"] == pytest.approx(k94["nuv_pair"])
    assert k96["conservative_raw"]["nuv_pair"] == pytest.approx(k94["nuv_pair_faint"])
    assert k96["conservative_raw"]["reading"] == k94["reading"]
    assert k96["central_raw"]["nuv_pair"] - k96["central_corrected"]["nuv_pair"] == pytest.approx(
        dms["central_raw"] - dms["central_corrected"])


def test_activity_reading():
    bins = [[i, 10] for i in range(-4, 16)]                  # uniform on [-0.02, 0.08) nm, 200 stars
    assert nuv2.hist_percentile(bins, 0.005, 50) == pytest.approx(0.03)
    assert nuv2.hist_percentile(bins, 0.005, 84) == pytest.approx(-0.02 + 0.84 * 0.1)
    prm = nuv2.DEFAULTS
    ref = {"count": 200, "bins": bins, "teff": 4340.0}
    r = lambda a, s=0.001: nuv2.activity_reading({"index": a, "uncertainty": s, "input": "M2"}, ref, prm)  # noqa: E731
    assert r(0.2)["reading"] == nuv2.READ_ACT[0] and set(r(0.2)) >= {"q50", "q84", "q97_7"}
    assert r(0.0)["reading"] == nuv2.READ_ACT[1]
    assert r(0.07)["reading"] == nuv2.READ_ACT[2]
    assert r(0.079, s=0.01)["reading"] == nuv2.READ_ACT[2]                               # A - 2s not above q97.7
    assert nuv2.activity_reading({"index": None}, None, prm)["reading"] == nuv2.READ_ACT[3]
    assert nuv2.activity_reading({"index": 0.1}, {"count": 50}, prm)["reading"] == nuv2.READ_ACT[4]
    c = nuv2.combined_reading
    assert c(nuv.READ_A[1], nuv2.READ_ACT[0]) == nuv2.READ_COMB[0]
    assert c(nuv.READ_A[1], nuv2.READ_ACT[1]) == nuv2.READ_COMB[1]
    assert c(nuv.READ_A[1], nuv2.READ_ACT[3]) == nuv2.READ_COMB[2]
    assert c(nuv.READ_A[0], nuv2.READ_ACT[0]) == nuv2.READ_COMB[3]
    assert c(nuv2.NE_COVERAGE, nuv2.READ_ACT[1]) == nuv.NE


def test_activity_reference_queried_when_the_source_has_an_index(tmp_path):
    gx, gaia = field()
    act = pd.DataFrame([{"activityindex_espcs": 0.2, "activityindex_espcs_uncertainty": 0.001,
                         "activityindex_espcs_input": "M2"}])
    ctx = Ctx(tmp_path, [asu(gx)], gaia, act=act, bins=[[i, 10] for i in range(-4, 16)], ref_count=200)
    rd, fr = nuv2.nuv2_record(ctx, T094, dict(nuv2.DEFAULTS), tmp_path)
    assert ctx.labels[-2:] == ["count ref", "T-096 ESP-CS reference histogram"]
    assert fr["act_reference"]["teff"] == 4340.0 and rd["activity"]["reading"] == nuv2.READ_ACT[0]
    assert rd["combined"] == nuv2.READ_COMB[0]
    ctx = Ctx(tmp_path, [asu(gx)], gaia, act=act, ref_count=50)
    rd, _ = nuv2.nuv2_record(ctx, T094, dict(nuv2.DEFAULTS), tmp_path / "s")
    assert "T-096 ESP-CS reference histogram" not in ctx.labels and rd["activity"]["reading"] == nuv2.READ_ACT[4]


def test_nuv_record_untouched(tmp_path):
    f = HERE / "results" / "nuv_record.json"
    assert lf_sha256(f) == NUV_RECORD_SHA256
    resaved = write_json(tmp_path / "resaved" / "nuv_record.json", T094)               # as a formal run rewrites it
    assert lf_sha256(resaved) == NUV_RECORD_SHA256
    assert nuv2.NUV2_RECORD != nuv.NUV_RECORD and T094["status"] == "frozen"
    res = tmp_path / "results"
    res.mkdir()
    shutil.copy(f, res / "nuv_record.json")
    gx, gaia = field()
    nuv2.nuv2_record(Ctx(tmp_path, [asu(gx)], gaia), T094, dict(nuv2.DEFAULTS), res)
    assert lf_sha256(res / "nuv_record.json") == NUV_RECORD_SHA256
    t94 = json.loads((HERE / "results" / "summary.json").read_text(encoding="utf-8"))["post_hoc_dr4"]["t094"]
    again = json.loads(json.dumps(nuv.t094_readings(T094), default=nuv._json_default))
    assert again["a_reading"] == t94["a_reading"] and again["b_summary"] == t94["b_summary"]


def test_run_wiring(tmp_path):
    assert "nuv2_record" in run.OUTPUTS and run.PARAMS["post_hoc"]["t096"] == nuv2.DEFAULTS
    assert run.POST_HOC_DEFAULTS["t096"] == nuv2.DEFAULTS
    rd, fr = run.t096_record(NoNet(), None, run.PARAMS, results_dir=tmp_path)
    assert fr is None and rd["status"] == "not evaluable (no frozen T-094 record)"
    rd, fr = run.t096_record(NoNet(), {**T094, "status": "not frozen (query failed: galex)"}, run.PARAMS,
                             results_dir=tmp_path)
    assert fr is None
    (tmp_path / "nuv2_record.json").write_text("{broken", encoding="utf-8")
    with pytest.raises(SystemExit):
        run.t096_record(NoNet(), T094, run.PARAMS, results_dir=tmp_path)
    src = (HERE / "run.py").read_text(encoding="utf-8")
    assert "t096_record(ctx, nuv_frozen, params)" in src


def test_reading_strings_are_the_registered_ones():
    text = (HERE / "README.md").read_text(encoding="utf-8")
    sec = text[text.index("### Post-hoc NUV re-derivation and activity check (T-096"):text.index("## 3. Data")]
    flat = " ".join(sec.split())
    for s in (nuv2.READ_KA + nuv2.READ_SUMMARY + nuv2.READ_BIAS + nuv2.READ_ACT + nuv2.READ_COMB
              + (nuv2.NE_COVERAGE,) + nuv.READ_A + nuv.READ_B):
        assert " ".join(s.split()) in flat, s
