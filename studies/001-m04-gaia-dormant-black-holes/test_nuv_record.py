"""Offline tests of the T-094 NUV test (README section 2, T-094): parsing, matching and coverage, the readings, the
query flow (count first, stop rule, optional-column retry, truncation) and the freeze. No network, no writes to
results/ (fixtures in tmp_path, in VizieR's ASU TSV and Mamajek's table formats)."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import nuv  # noqa: E402

spec = importlib.util.spec_from_file_location("study001_run_t094", HERE / "run.py")
run = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = run
spec.loader.exec_module(run)

SID = 5296919570584886016
RA0, DEC0 = 137.19676132118937, -63.96137351520097
SRC = {"source_id": SID, "parallax_dr4": 0.3526845574264784, "parallax_error_dr4": 0.0119,
       "parallax_bias": -0.06120123637348886, "plx_floor_mas": 0.007,
       "m2": {"flame": 3.337, "flame_spec": 3.626, "flame_x0.7": 2.925, "flame_x1.3": 3.706},
       "ra": RA0, "dec": DEC0, "g": 11.485440254211426, "bp_rp": 1.5922832489013672}
PLX_S = SRC["parallax_dr4"] - SRC["parallax_bias"]

MAMAJEK = """# A Modern Mean Dwarf Stellar Color and Effective Temperature Sequence
# Eric Mamajek
# Version 2022.04.16
#SpT   Teff  logT  Bp-Rp   M_G   Msun  #SpT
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
L0V    2250 3.352    ...  ...    ...  L0V
#SpT   Teff  logT  Bp-Rp   M_G   Msun  #SpT
"""
COLS = list(nuv.GALEX_REQUIRED) + list(nuv.GALEX_OPTIONAL)


def asu(rows, cols=COLS):
    head = ("#INFO\tserver_software=VizieR\n#Table\tII_335_galex_ais:\n#Name: II/335/galex_ais\n"
            + "".join(f"#Column\t{c}\t(F10.6)\n" for c in cols))
    lines = ["\t".join(cols), "\t".join("x" for _ in cols), "\t".join("-" * 6 for _ in cols)]
    for r in rows:
        lines.append("\t".join("" if r.get(c) is None else f"{r[c]}" for c in cols))
    return head + "\n".join(lines) + "\n"


def offset(ra, dec, dra_arcsec, ddec_arcsec):
    return ra + dra_arcsec / 3600 / np.cos(np.radians(dec)), dec + ddec_arcsec / 3600


def field(seed=1, giant_c=(7.0, 8.6), tmpl_c=3.0, n_giant=20, n_tmpl=15, a_g=1.0, e_bp=0.5, flag_source=False,
          tmpl_detect=True, tmpl_ev_c=None, giant_detect=None):
    """Synthetic field: (GALEX rows, Gaia window DataFrame). Each window star gets six background GALEX rows
    within 1-2 arcmin (coverage); giants and templates are detected with the given NUV - G."""
    rng = np.random.default_rng(seed)
    gx, gaia = [], []

    def bg(ra, dec):
        for k in range(6):
            r_, d_ = offset(ra, dec, 60 + 10 * k, -50 + 15 * k)
            gx.append({"RAJ2000": f"{r_:.6f}", "DEJ2000": f"{d_:.6f}", "NUVmag": 21.0, "e_NUVmag": 0.3,
                       "Nafl": 0, "Nexf": 0, "Fafl": 0, "NUVexp": 150.0, "FUVexp": 0.0, "r.fov": 0.3, "E(B-V)": 0.3})

    def star(i, g, bp_rp, plx, nuv_minus_g, detect=True):
        ra, dec = offset(RA0, DEC0, rng.uniform(-2400, 2400), rng.uniform(-2400, 2400))
        gaia.append({"source_id": 1000 + i, "ra": ra, "dec": dec, "phot_g_mean_mag": g, "bp_rp": bp_rp, "parallax": plx,
                     "parallax_error": 0.02, "ruwe": 1.0, "ag_gspphot": a_g, "ebpminrp_gspphot": e_bp,
                     "teff_gspphot": 5000.0, "logg_gspphot": 3.0, "mh_gspphot": 0.0})
        bg(ra, dec)
        if detect:
            r_, d_ = offset(ra, dec, 0.3, 0.2)
            gx.append({"RAJ2000": f"{r_:.6f}", "DEJ2000": f"{d_:.6f}", "NUVmag": round(g + nuv_minus_g, 4),
                       "e_NUVmag": 0.05, "Nafl": 0, "Nexf": 0, "Fafl": 0, "NUVexp": 150.0, "FUVexp": 0.0,
                       "r.fov": 0.3, "E(B-V)": 0.3})
    mg_src = SRC["g"] + 5 * np.log10(PLX_S) - 10
    for i, c in enumerate(np.linspace(giant_c[0], giant_c[1], n_giant)):
        plx = PLX_S * rng.uniform(0.9, 1.1)
        star(i, mg_src + rng.uniform(-0.5, 0.5) + 10 - 5 * np.log10(plx), SRC["bp_rp"] + rng.uniform(-0.1, 0.1), plx, c,
             detect=giant_detect is None or giant_detect(i))
    for j in range(n_tmpl):                                    # templates for every member mass (1.46-1.85 Msun)
        m = rng.uniform(1.4, 1.9)
        tab = nuv.mamajek_relation(nuv.parse_mamajek(MAMAJEK)[1], nuv.DEFAULTS).to_dict(orient="records")
        mp = nuv.member_props(tab, m, 0.1)
        plx = PLX_S * rng.uniform(0.9, 1.1)
        for k, dm_ in enumerate((-0.2, 0.0, 0.2)):
            star(100 + 3 * j + k, mp["mg"] + a_g + dm_ + 10 - 5 * np.log10(plx), mp["bp_rp0"] + e_bp, plx, tmpl_c,
                 detect=tmpl_detect or k == 0)
            star(500 + 3 * j + k, mp["mg_faint"] - 0.75 + a_g + dm_ + 10 - 5 * np.log10(plx),   # evolved templates
                 mp["bp_rp0"] + 0.15 + e_bp, plx, tmpl_c if tmpl_ev_c is None else tmpl_ev_c,
                 detect=tmpl_detect or k == 0)
    r_, d_ = offset(RA0, DEC0, 0.2, 0.1)                       # the source's own row
    gx.append({"RAJ2000": f"{r_:.6f}", "DEJ2000": f"{d_:.6f}", "NUVmag": 19.2179, "e_NUVmag": 0.0916,
               "Nafl": 4 if flag_source else 0, "Nexf": 0, "Fafl": 0, "NUVexp": 168.0, "FUVexp": 0.0,
               "r.fov": 0.41, "E(B-V)": 0.35})
    bg(RA0, DEC0)
    gaia.append({"source_id": SID, "ra": RA0, "dec": DEC0, "phot_g_mean_mag": SRC["g"], "bp_rp": SRC["bp_rp"],
                 "parallax": 0.30, "parallax_error": 0.03, "ruwe": 3.0, "ag_gspphot": 1.1, "ebpminrp_gspphot": 0.55,
                 "teff_gspphot": 4500.0, "logg_gspphot": 2.0, "mh_gspphot": -0.2})
    gx.sort(key=lambda r: nuv.sep_arcsec(RA0, DEC0, float(r["RAJ2000"]), float(r["DEJ2000"])))
    return gx, pd.DataFrame(gaia)


class Ctx:
    def __init__(self, tmp, galex_replies, gaia, neighbours=None, count=None):
        self.tmp, self.galex_replies, self.gaia = tmp, list(galex_replies), gaia
        self.neighbours = neighbours if neighbours is not None else pd.DataFrame(
            [{"source_id": SID, "ra": RA0, "dec": DEC0, "phot_g_mean_mag": 11.49, "bp_rp": 1.59, "parallax": 0.3,
              "sep_arcsec": 0.0},
             {"source_id": 7, "ra": RA0, "dec": DEC0, "phot_g_mean_mag": 19.0, "bp_rp": 1.4, "parallax": 0.2,
              "sep_arcsec": 4.1}])
        self.n = count if count is not None else len(gaia) - 1
        self.urls, self.labels = [], []

    def http(self, url, label=None, **kw):
        self.urls.append(url)
        p = self.tmp / f"h{len(self.urls)}.txt"
        p.write_text(self.galex_replies.pop(0) if "asu-tsv" in url else MAMAJEK, encoding="utf-8")
        return p

    def count(self, from_where, service="gaia"):
        assert "parallax BETWEEN" in from_where and "phot_g_mean_mag < 17" in from_where
        self.labels.append("count")
        return self.n

    def tap(self, adql, service="gaia", label=None, **kw):
        self.labels.append(label)
        if label == "T-094 Gaia DR3 window":
            assert f"OR source_id = {SID}" in adql and kw.get("mode") == "async"
            return self.gaia
        if label == "T-094 Gaia DR3 neighbours":
            return self.neighbours
        if label == "T-094 GSP-Spec":
            return pd.DataFrame([{"teff_gspspec": 4400.0, "logg_gspspec": 1.9, "mh_gspspec": -0.3,
                                  "flags_gspspec": "0000"}])
        raise AssertionError(label)


class NoNet:
    def http(self, *a, **k):
        raise AssertionError("no query expected")
    tap = count = http


def test_parse_mamajek_and_members():
    version, tab = nuv.parse_mamajek(MAMAJEK)
    assert version == nuv.MAMAJEK_VERSION_READ and len(tab) == 11 and np.isnan(tab.Msun.iloc[-1])
    rel = nuv.mamajek_relation(tab, nuv.DEFAULTS)
    assert list(rel.SpT) == ["G0V", "F5V", "F2V", "F0V", "A7V", "A8V", "A5V", "A0V"]   # Teff 5,000-10,000 K
    mp = nuv.member_props(rel.to_dict(orient="records"), 1.79, 0.1)
    assert mp["mg_faint"] == pytest.approx(2.17)        # A7V, A8V, A5V within 0.1 Msun of 1.79: the faintest is A8V
    assert mp["mg_faint"] >= mp["mg"] - 1e-12
    mp2 = nuv.member_props(rel.to_dict(orient="records"), 1.70, 0.1)
    assert mp2["mg_faint"] == pytest.approx(2.42)       # F0V (1.61) is within 0.1 of 1.70
    with pytest.raises(ValueError):
        nuv.member_props(rel.to_dict(orient="records"), 3.0, 0.1)
    with pytest.raises(RuntimeError):
        nuv.parse_mamajek("# Version x\nno table\n")


def test_galex_url_and_window_where():
    u = nuv.galex_url(RA0, DEC0, nuv.DEFAULTS)
    assert "II%2F335%2Fgalex_ais" in u and "-c.rd=1.5" in u and "-sort=_r" in u and "-out.max=100000" in u
    assert "r.fov" in u and "r.fov" not in nuv.galex_url(RA0, DEC0, nuv.DEFAULTS, optional=False)
    w = nuv.gaia_window_where(RA0, DEC0, PLX_S, nuv.DEFAULTS)
    assert "BETWEEN 0.310414 AND 0.517357" in w and "ruwe < 1.4" in w and "parallax_over_error > 5" in w


def test_full_flow_readings_and_freeze(tmp_path):
    gx, gaia = field()
    ctx = Ctx(tmp_path, [asu(gx)], gaia)
    res = tmp_path / "results"
    res.mkdir()
    rd, fr = nuv.nuv_record(ctx, SRC, dict(nuv.DEFAULTS), res)
    assert ctx.labels[0] == "count" and ctx.labels[1] == "T-094 Gaia DR3 window"        # counted before fetching
    assert fr["status"] == "frozen" and fr["queries"]["galex"]["truncated"] is False
    assert fr["source_galex"]["NUVmag"] == pytest.approx(19.2179)
    assert fr["extinction"]["window"]["a_g"] == pytest.approx(1.0) and fr["extinction"]["source"]["a_g"] == 1.1
    assert rd["d_reading"] == nuv.READ_D[0] and rd["d_row"]["FUVexp"] == 0.0
    assert rd["c_reading"] == nuv.READ_C[1] and len(rd["c_neighbours"]) == 1           # the source itself dropped
    assert rd["a_reading"] == nuv.READ_A[0] and rd["a"]["n"] == 20 and 0.05 <= rd["a"]["p"] <= 0.95
    w = [k for k in rd["b"] if k.startswith("window:")]
    assert len(w) == 4 and all(rd["b"][k]["reading"] == nuv.READ_B[0] for k in w)
    assert rd["b"]["window:flame"]["reading"] == nuv.READ_B[0]
    assert set(rd["b"]["window:flame"]["templates"]) == {"dwarf", "evolved"}
    cell = rd["b"]["window:flame"]["templates"]["dwarf"]
    assert cell["template_q"] == pytest.approx(3.0) and cell["n_templates"] >= 10
    assert cell["nuv_pair_faint"] < cell["threshold"] and cell["g_pair_faint"] > cell["g_pair"]
    assert rd["b_summary"] in nuv.READ_B_SUMMARY
    assert rd["e_parameters"]["gspspec"]["teff"] == 4400.0
    blob = json.dumps(fr)
    assert len(blob.encode()) < 1024 ** 2 and "NaN" not in blob
    (res / "nuv_record.json").write_text(blob, encoding="utf-8")
    rd2, fr2 = nuv.nuv_record(NoNet(), SRC, dict(nuv.DEFAULTS), res)                   # frozen: no query
    assert fr2 == fr and json.dumps(rd2, sort_keys=True) == json.dumps(rd, sort_keys=True)


def test_excess_faint_templates_and_censoring(tmp_path):
    gx, gaia = field(giant_c=(8.5, 9.5), tmpl_c=6.5)            # the source is bluer than every giant
    rd, _ = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)
    assert rd["a_reading"] == nuv.READ_A[1] and rd["a"]["p"] == 0.0
    assert all(c["reading"] == nuv.READ_B[1] for k, c in rd["b"].items() if k.startswith("window:"))
    assert rd["b_summary"] == nuv.READ_B_SUMMARY[1]
    gx, gaia = field(tmpl_detect=False)                          # two thirds of the templates undetected
    rd, _ = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path / "x")
    assert rd["b"]["window:flame"]["reading"] == nuv.NE                     # most templates undetected
    assert rd["b"]["window:flame"]["templates"]["dwarf"]["why"] == "the template percentile is a non-detection"
    assert rd["a"]["n_non_detected"] == 0


def test_flagged_source_and_blue_neighbour(tmp_path):
    gx, gaia = field(flag_source=True)
    nb = pd.DataFrame([{"source_id": 8, "ra": RA0, "dec": DEC0, "phot_g_mean_mag": 20.1, "bp_rp": np.nan,
                        "parallax": np.nan, "sep_arcsec": 3.0}])
    rd, _ = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia, neighbours=nb), SRC, dict(nuv.DEFAULTS), tmp_path)
    assert rd["d_reading"] == nuv.READ_D[1] and rd["d_row"]["Nafl"] == 4
    assert rd["c_reading"] == nuv.READ_C[2]
    rd, _ = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia, neighbours=nb.iloc[:0]), SRC, dict(nuv.DEFAULTS), tmp_path)
    assert rd["c_reading"] == nuv.READ_C[0]


def test_stop_rule_retry_and_failures(tmp_path):
    gx, gaia = field()
    ctx = Ctx(tmp_path, ["#INFO\tError=Unknown column r.fov\n", asu(gx, list(nuv.GALEX_REQUIRED))], gaia, count=60000)
    rd, fr = nuv.nuv_record(ctx, SRC, dict(nuv.DEFAULTS), tmp_path)
    assert "r.fov" in ctx.urls[0] and "r.fov" not in ctx.urls[1]                      # one retry without optionals
    assert fr["queries"]["galex"]["optional_columns"] is False
    assert "T-094 Gaia DR3 window" not in ctx.labels and fr["queries"]["gaia"]["count"] == 60000
    assert rd["a_reading"].startswith(nuv.NE) and rd["b_summary"].startswith(nuv.NE)
    assert rd["d_reading"] == nuv.READ_D[0] and fr["status"] == "frozen"
    ctx = Ctx(tmp_path, ["<html>down</html>"], gaia)
    rd, fr = nuv.nuv_record(ctx, SRC, dict(nuv.DEFAULTS), tmp_path)
    assert fr["queries"]["galex"]["status"] == nuv.NE and "failed" not in fr["queries"]["galex"]
    assert fr["status"] == "frozen"                      # a reply without a table is an outcome (gate 2)
    assert rd["d_reading"] == rd["a_reading"] == f"{nuv.NE} ({fr['queries']['galex']['error']})"
    assert "no table in the ASU reply" in rd["a_reading"]

    class TooLarge(RuntimeError):
        pass

    class Big(Ctx):
        def http(self, url, label=None, **kw):
            raise TooLarge("over the cap")
    with pytest.raises(TooLarge):
        nuv.nuv_record(Big(tmp_path, [], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)


def test_truncated_reply(tmp_path):
    gx, gaia = field()
    prm = {**nuv.DEFAULTS, "out_max": len(gx)}
    rd, fr = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), SRC, prm, tmp_path)
    g = fr["queries"]["galex"]
    assert g["truncated"] is True and g["analysis_radius_deg"] < 1.5
    rev = list(reversed(gx))
    rd, fr = nuv.nuv_record(Ctx(tmp_path, [asu(rev)], gaia), SRC, prm, tmp_path)
    assert "not sorted" in fr["queries"]["galex"]["error"]


def test_bad_frozen_file(tmp_path):
    (tmp_path / "nuv_record.json").write_text("{broken", encoding="utf-8")
    with pytest.raises(SystemExit):
        nuv.nuv_record(NoNet(), SRC, dict(nuv.DEFAULTS), tmp_path)
    (tmp_path / "nuv_record.json").write_text(json.dumps({"release": "dr3", "status": "n/a"}), encoding="utf-8")
    with pytest.raises(SystemExit):
        nuv.nuv_record(NoNet(), SRC, dict(nuv.DEFAULTS), tmp_path)


def test_run_wiring(tmp_path):
    assert "nuv_record" in run.OUTPUTS and run.PARAMS["post_hoc"]["t094"] == nuv.DEFAULTS
    assert run.parse_asu_tsv is nuv.parse_asu_tsv
    rd, fr = run.t094_record(NoNet(), {k: v for k, v in SRC.items() if k not in ("ra", "dec", "g", "bp_rp")},
                             run.PARAMS, {"position": {"status": "not evaluable"}}, results_dir=tmp_path)
    assert fr is None and rd["status"].startswith("not evaluable")


def test_reading_strings_are_the_registered_ones():
    text = (HERE / "README.md").read_text(encoding="utf-8")
    sec = text[text.index("### Post-hoc NUV test of the inner-pair alternative (T-094"):text.index("## 3. Data")]
    flat = " ".join(sec.split())
    for s in nuv.READ_A + nuv.READ_B + nuv.READ_B_SUMMARY + nuv.READ_C + nuv.READ_D:
        assert " ".join(s.split()) in flat, s


def test_gate1_failed_query_is_not_frozen_and_is_retried(tmp_path):
    gx, gaia = field()

    class MamajekDown(Ctx):
        def http(self, url, label=None, **kw):
            if "emamajek" in url:
                raise RuntimeError("HTTP 503")
            return super().http(url, label, **kw)
    rd, fr = nuv.nuv_record(MamajekDown(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)
    assert fr["status"] == "not frozen (query failed: mamajek)" and rd["b_summary"].startswith(nuv.NE)
    (tmp_path / "nuv_record.json").write_text(json.dumps(fr), encoding="utf-8")
    ctx = Ctx(tmp_path, [asu(gx)], gaia)
    rd, fr = nuv.nuv_record(ctx, SRC, dict(nuv.DEFAULTS), tmp_path)                    # queried again
    assert fr["status"] == "frozen" and len(ctx.urls) == 2 and rd["b_summary"] == nuv.READ_B_SUMMARY[0]
    _, fr = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia, count=60000), SRC, dict(nuv.DEFAULTS), tmp_path / "s")
    assert fr["status"] == "frozen"                      # the registered count stop rule is an outcome, not a failure


def test_gate1_missing_nuv_error(tmp_path):
    gx, gaia = field()
    for r in gx:
        if r["NUVmag"] == 19.2179:
            r["e_NUVmag"] = None
    rd, _ = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)
    assert rd["b_summary"] == "not evaluable (no NUV error)"
    assert all(c["reading"] == nuv.NE and c["why"] == "no NUV error" for c in rd["b"].values())
    assert rd["a_reading"] == nuv.READ_A[0]


def test_gate1_evolved_templates_can_veto(tmp_path):
    gx, gaia = field(tmpl_ev_c=7.0)                     # evolved templates faint in NUV: not excluded
    rd, _ = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)
    c = rd["b"]["window:flame"]
    assert c["templates"]["dwarf"]["reading"] == nuv.READ_B[0] and c["templates"]["evolved"]["reading"] == nuv.READ_B[1]
    assert c["reading"] == nuv.READ_B[1] and rd["b_summary"] == nuv.READ_B_SUMMARY[1]
    ev = c["templates"]["evolved"]
    assert ev["bp_rp0"] == pytest.approx(c["templates"]["dwarf"]["bp_rp0"] + 0.15)
    assert ev["mg_pair"] == pytest.approx(c["templates"]["dwarf"]["mg_pair"] - 0.75)


def test_gate1_far_distance_uses_the_smaller_parallax(tmp_path):
    gx, gaia = field()
    rd, fr = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)
    s = fr["source_inputs"]
    assert s["plx_far_base"] == pytest.approx(SRC["parallax_dr4"])
    assert rd["dm_far"] == pytest.approx(5 * np.log10(100 / (SRC["parallax_dr4"] - 2 * s["sigma_plx"])))


def test_gate1_non_detections_both_ways(tmp_path):
    # 20 giants: 4 detected and bluer than the source, 16 not detected -> p = 0.2 with non-detections ranked
    # redder, 1.0 with them excluded: neither excess nor deficit
    gx, gaia = field(giant_c=(6.0, 6.5), giant_detect=lambda i: i < 4)
    rd, _ = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)
    a = rd["a"]
    assert a["n"] == 20 and a["n_non_detected"] == 16 and a["p"] == pytest.approx(0.2)
    assert a["p_detections_only"] == 1.0 and rd["a_reading"] == nuv.READ_A[0]
    gx, gaia = field(giant_c=(8.0, 9.0), giant_detect=lambda i: i < 12)   # redder detections: excess both ways
    rd, _ = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path / "e")
    assert rd["a"]["p"] == 0.0 and rd["a"]["p_detections_only"] == 0.0 and rd["a_reading"] == nuv.READ_A[1]


def test_gate1_shared_match_dropped(tmp_path):
    gx, gaia = field()
    ra1, dec1 = offset(gaia.ra.iloc[0], gaia.dec.iloc[0], 1.0, 0.0)    # a second Gaia star 1 arcsec from giant 0
    gaia = pd.concat([gaia, gaia.iloc[[0]].assign(source_id=999, ra=ra1, dec=dec1)], ignore_index=True)
    rd, fr = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)
    assert fr["queries"]["gaia"]["n_shared_matches_window"] == 2
    assert rd["a"]["n_shared_dropped"] == 2 and rd["a"]["n"] == 19


def test_gate1_dr3_m1_keys(tmp_path):
    gx, gaia = field()
    src = {**SRC, "m2": {"dr3_m1": 3.3, "flame_spec": 3.6, "dr3_m1_x0.7": 2.9, "dr3_m1_x1.3": 3.7}}
    rd, fr = nuv.nuv_record(Ctx(tmp_path, [asu(gx)], gaia), src, dict(nuv.DEFAULTS), tmp_path)
    assert fr["m2_keys"] == ["dr3_m1", "flame_spec", "dr3_m1_x0.7", "dr3_m1_x1.3"]
    assert sorted(rd["b"]) == sorted(f"{v}:{k}" for v in ("window", "source") for k in fr["m2_keys"])
    assert rd["b"]["window:dr3_m1"]["reading"] == nuv.READ_B[0]


def test_gate2_content_errors_are_frozen_network_errors_are_not(tmp_path):
    gx, gaia = field()
    err = "#INFO\tError=Unknown column\n"
    _, fr = nuv.nuv_record(Ctx(tmp_path, [err, err], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)
    assert fr["status"] == "frozen" and "VizieR error" in fr["queries"]["galex"]["error"]
    rev = list(reversed(gx))
    rd, fr = nuv.nuv_record(Ctx(tmp_path, [asu(rev)], gaia), SRC, {**nuv.DEFAULTS, "out_max": len(gx)}, tmp_path)
    assert fr["status"] == "frozen" and "not sorted" in rd["a_reading"]

    class Timeout(Ctx):
        def tap(self, adql, service="gaia", label=None, **kw):
            if label == "T-094 Gaia DR3 neighbours":
                raise TimeoutError("read timed out")
            return super().tap(adql, service, label, **kw)
    _, fr = nuv.nuv_record(Timeout(tmp_path, [asu(gx)], gaia), SRC, dict(nuv.DEFAULTS), tmp_path)
    assert fr["status"] == "not frozen (query failed: neighbours)"


def test_gate2_no_position_guard_before_a_retry(tmp_path):
    (tmp_path / "nuv_record.json").write_text(json.dumps({"status": "not frozen (query failed: galex)"}),
                                               encoding="utf-8")
    src = {k: v for k, v in SRC.items() if k not in ("ra", "dec", "g", "bp_rp")}
    rd, fr = run.t094_record(NoNet(), src, run.PARAMS, {"position": {"status": "not evaluable"}}, results_dir=tmp_path)
    assert fr is None and rd["status"] == "not evaluable (no position)"
    rd, fr = run.t094_record(NoNet(), {**src, "parallax_bias": float("nan")}, run.PARAMS,
                             {"position": {k: SRC[k] for k in ("ra", "dec", "g", "bp_rp")}}, results_dir=tmp_path)
    assert fr is None and rd["status"] == "not evaluable (no parallax bias)"
