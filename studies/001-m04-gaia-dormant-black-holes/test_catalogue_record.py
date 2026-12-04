"""Offline tests of the T-089 catalogue-record retry and freeze (README section 2, T-089): ASU TSV parsing, the
readings, the separation, and that a frozen file is read without any query."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
spec = importlib.util.spec_from_file_location("study001_run_t089", HERE / "run.py")
run = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = run
spec.loader.exec_module(run)

ASU = """#
#Table\tII_335_galex_ais:
#Name: II/335/galex_ais
#Column\tRAJ2000\t(F10.6)
RAJ2000\tDEJ2000\tNUVmag\te_NUVmag\tFUVmag\te_FUVmag
deg\tdeg\tmag\tmag\tmag\tmag
----------\t----------\t-------\t------\t-------\t------
137.196800\t-63.961400\t18.1234\t0.0500\t       \t
"""
ASU_EMPTY = """#INFO\trequest_date=2026-12-04T01:07:46\t  Query execution date
#Table\tII_335_galex_ais:
#Name: II/335/galex_ais
#Title: the revised GALEX catalog of UV sources (GUVcat_AIS) from GR6+7 (82,992,086 sources)
#Column\tRAJ2000\t(F10.6)\tSource's right ascension (J2000) (RA)\t[ucd=pos.eq.ra;meta.main]
#Column\tDEJ2000\t(F10.6)\tSource's declination (J2000) (DEC)\t[ucd=pos.eq.dec;meta.main]
#Column\tNUVmag\t(F7.4)\t[9.6/24.5] GALEX NUV calibrated magnitude in AB system (nuv_mag)\t[ucd=phot.mag]
"""                                                       # VizieR's real empty-result format (T-089 probe)
ASU_ERROR = """#INFO\tserver_software=VizieR/7.6.1\t  Software version
#INFO\tError=Table 'gr6x7' does not exist in catalog: II/335
"""


def test_parse_asu_tsv():
    names, rows = run.parse_asu_tsv(ASU)
    assert names[:3] == ["RAJ2000", "DEJ2000", "NUVmag"] and len(rows) == 1
    assert run._num(rows[0]["NUVmag"]) == pytest.approx(18.1234) and run._num(rows[0]["FUVmag"]) is None
    names, rows = run.parse_asu_tsv(ASU_EMPTY)
    assert names == ["RAJ2000", "DEJ2000", "NUVmag"] and rows == []
    with pytest.raises(RuntimeError, match="does not exist"):
        run.parse_asu_tsv(ASU_ERROR)
    assert run.parse_asu_tsv("#INFO only\n") == ([], [])


def test_separation_and_readings():
    assert run.sep_arcsec(10.0, 20.0, 10.0, 20.0 + 1 / 3600) == pytest.approx(1.0, rel=1e-6)
    assert run.uv_reading([], True).startswith("no GALEX row")
    assert run.uv_reading([{"nuvmag": 18.1}], True).startswith("GALEX has an NUV detection")
    assert run.uv_reading([{"nuvmag": None}], True).startswith("GALEX rows within 5 arcsec without")
    assert run.uv_reading([{"x": 1}], False) == "not evaluable"
    assert run.simbad_reading(None) == "SIMBAD does not list the source"
    assert run.simbad_reading({"sp_type": "K3III"}) == "SIMBAD lists a spectral type"
    assert run.simbad_reading({"sp_type": None}) == "SIMBAD lists the source without a spectral type"


class _Ctx:
    def __init__(self, tmp, replies):
        self.tmp, self.replies, self.calls = tmp, replies, []

    def http(self, url, label=None, **kw):
        self.calls.append(url)
        p = self.tmp / f"r{len(self.calls)}.txt"
        p.write_text(self.replies.pop(0), encoding="utf-8")
        return p

    def tap(self, *a, **k):
        raise AssertionError("no TAP query expected")


def test_t089_record_and_freeze(tmp_path):
    res = tmp_path / "results"
    res.mkdir()
    t088 = {"position": {"ra": 137.19676, "dec": -63.96137}, "uv_reading": "not evaluable",
            "simbad_reading": "not evaluable"}
    (res / "summary.json").write_text(json.dumps({"post_hoc_dr4": {"t088": {"record": t088}}}), encoding="utf-8")
    ctx = _Ctx(tmp_path, [ASU, "main_id,otype,sp_type,nbref\n\"Gaia DR3 x\",\"RG*\",\"\",\"3\"\n"])
    a, b, fr = run.catalogue_records(ctx, "dr4", results_dir=res)
    assert a == t088 and fr["status"] == "frozen" and fr["t088"] == t088 and fr["t089"] == b
    assert b["galex"]["n_rows"] == 1 and b["galex"]["rows"][0]["sep_arcsec"] < 1.0
    assert b["uv_reading"].startswith("GALEX has an NUV detection")
    assert b["simbad_reading"] == "SIMBAD lists the source without a spectral type" and b["simbad"]["nbref"] == 3
    assert "galex_ais" in ctx.calls[0] and "simbad.cfa.harvard.edu" in ctx.calls[1]
    (res / "catalogue_record.json").write_text(json.dumps(fr), encoding="utf-8")
    ctx2 = _Ctx(tmp_path, [])
    a2, b2, fr2 = run.catalogue_records(ctx2, "dr4", results_dir=res)
    assert ctx2.calls == [] and b2 == b and a2 == t088                       # frozen: no query at all


def test_t089_failures_are_recorded(tmp_path):
    class Bad(_Ctx):
        def http(self, url, label=None, **kw):
            raise RuntimeError("HTTP 404")
    rec = run.t089_record(Bad(tmp_path, []), {"ra": 1.0, "dec": 2.0})
    assert rec["uv_reading"] == "not evaluable" and rec["simbad_reading"] == "not evaluable"
    assert run.t089_record(Bad(tmp_path, []), {"status": "not evaluable"})["status"].startswith("not evaluable")
    rec = run.t089_record(_Ctx(tmp_path, ["#INFO Error=Table does not exist\n", "main_id\n",
                                           "main_id,sep_arcsec\n"]), {"ra": 1.0, "dec": 2.0})
    assert rec["uv_reading"] == "not evaluable" and rec["simbad_reading"] == "SIMBAD does not list the source"


def test_bad_replies_and_bad_frozen_file(tmp_path):
    html = "<!doctype html><title>Page unavailable</title>"
    rec = run.t089_record(_Ctx(tmp_path, ["#Table x\nA\tB\n-\t-\n", html]), {"ra": "1.0", "dec": 2.0})
    assert rec["uv_reading"] == "not evaluable" and "columns" in rec["galex"]["error"]
    assert rec["simbad_reading"] == "not evaluable" and "not the expected CSV" in rec["simbad"]["error"]
    assert run.t089_record(_Ctx(tmp_path, []), {"ra": "x", "dec": 2.0})["status"].startswith("not evaluable")
    res = tmp_path / "res"
    res.mkdir()
    (res / "catalogue_record.json").write_text("{broken", encoding="utf-8")
    with pytest.raises(SystemExit):
        run.catalogue_records(_Ctx(tmp_path, []), "dr4", results_dir=res)
    (res / "catalogue_record.json").write_text("{}", encoding="utf-8")
    with pytest.raises(SystemExit):
        run.catalogue_records(_Ctx(tmp_path, []), "dr4", results_dir=res)
    res2 = tmp_path / "res2"
    res2.mkdir()                                          # no committed T-088 record: never re-queried
    a, b, fr = run.catalogue_records(_Ctx(tmp_path, []), "dr4", results_dir=res2)
    assert a["status"].startswith("not available") and b["uv_reading"] == "not evaluable"


def test_empty_cone_reads_no_row(tmp_path):
    rec = run.t089_record(_Ctx(tmp_path, [ASU_EMPTY, "\ufeffmain_id,otype,sp_type,nbref\n\"G\",\"RG*\",\"K3III\",\"5\"\n"]),
                          {"ra": 1.0, "dec": 2.0})
    assert rec["galex"]["n_rows"] == 0 and rec["uv_reading"].startswith("no GALEX row")
    assert rec["simbad_reading"] == "SIMBAD lists a spectral type"           # a BOM does not break the header check
    rec = run.t089_record(_Ctx(tmp_path, [ASU_ERROR, "main_id\n", "main_id,sep_arcsec\n"]), {"ra": 1.0, "dec": 2.0})
    assert rec["uv_reading"] == "not evaluable" and "does not exist" in rec["galex"]["error"]


def test_catalogue_record_is_an_output():
    assert "catalogue_record" in run.OUTPUTS
