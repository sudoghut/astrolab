"""Templated provenance format (T-033): exact round trip, and small logs keep the plain format."""
import json
from pathlib import Path

import pytest

from astrolab import provenance as P


def _doc(n):
    recs = [{"source": "tap:gaia", "release": "Gaia DR3", "request":
             f"SELECT a FROM t WHERE ra >= {i * 0.5} AND ra < {i * 0.5 + 0.5} AND dec > -30.0 AND x = 1e-3",
             "rows": i, "sha256": f"{i:064x}", "label": f"r{i:03d}"} for i in range(n)]
    recs.append({"source": "http", "request": "https://example.invalid/a_2.txt?v=3", "bytes": 5})
    recs.append({"source": "tap:gaia", "request": "SELECT {x}, '}{' FROM t2 WHERE z BETWEEN -3 AND 4.25"})
    return {"generated_at": "2026-11-16T00:00:00+00:00", "inputs": recs}


def test_compact_round_trip_is_exact():
    doc = _doc(50)
    c = P.compact(doc)
    assert c["format"] == P.COMPACT_FORMAT
    assert P.expand(json.loads(P._dump_compact(c))) == doc
    # constants are baked into the template; only the varying sky bounds are parameters
    first = next(r for r in c["inputs"] if r.get("label") == "r001")
    assert first["request_params"] == ["0.5", "1.0"]


def test_plain_format_passes_through_expand():
    doc = _doc(3)
    assert P.expand(doc) == doc


def test_write_switches_format_by_size(tmp_path, monkeypatch):
    log = P.ProvenanceLog()
    for r in _doc(5)["inputs"]:
        log.add(r)
    log.write(tmp_path / "small.json")
    small = json.loads((tmp_path / "small.json").read_text(encoding="utf-8"))
    assert "format" not in small and small["inputs"] == log.records

    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 100)
    log.write(tmp_path / "big.json")
    big = json.loads((tmp_path / "big.json").read_text(encoding="utf-8"))
    assert big["format"] == P.COMPACT_FORMAT
    assert P.expand(big)["inputs"] == log.records


def test_adversarial_requests_round_trip():
    reqs = ["a1 x2y 1e5 .5 5. -0 +3 0x1F 1E-7 '12' http://h:8080/p?a=1.5&b=-2", "{1}", "}{2{", "{{}}{}",
            "x{}5", "{-1}", "{} {0} {{1}}", "5e+", "1.2.3", "ü 7 ß", "", "no numbers"]
    doc = {"generated_at": "t", "inputs": [{"source": "s", "request": q, "n": i} for i, q in enumerate(reqs)]}
    assert P.expand(json.loads(P._dump_compact(P.compact(doc)))) == doc


def test_missing_field_is_not_hoisted_as_none():
    doc = {"generated_at": "t", "inputs": [{"source": "a", "release": None, "request": "1"},
                                           {"source": "a", "request": "2"}]}
    assert P.expand(P.compact(doc)) == doc


def test_uncompactable_records_keep_plain_format(tmp_path, monkeypatch):
    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 10)
    for bad in ({"source": "x"}, {"source": "x", "request": "1", "request_params": [1]}):
        log = P.ProvenanceLog()
        log.add(bad)
        log.write(tmp_path / "p.json")
        out = json.loads((tmp_path / "p.json").read_text(encoding="utf-8"))
        assert "format" not in out and out["inputs"] == [bad]


def test_study_004_provenance_expands_to_full_records():
    from pathlib import Path

    p = Path(__file__).parents[1] / "studies/004-m07-wide-binaries-gravity-test/results/provenance.json"
    doc = json.loads(p.read_text(encoding="utf-8"))
    recs = P.expand(doc)["inputs"]
    assert len(recs) == len(doc["inputs"]) > 1000
    assert all(r["request"].startswith("SELECT") and "sha256" in r for r in recs)


# --- digested form (T-071) ------------------------------------------------------------------

def _id_log(n_queries=3, n_ids=150):
    log = P.ProvenanceLog()
    for q in range(n_queries):
        ids = ", ".join(str(4035641195133202816 + 1000 * q + i) for i in range(n_ids))
        log.add({"source": "tap:datalab", "release": "Gaia DR3",
                 "request": f"SELECT source_id, parallax FROM gaia_dr3.gaia_source WHERE source_id IN ({ids})",
                 "rows": n_ids, "sha256": f"{q:064x}"}, label=f"addition {q + 1}/{n_queries}")
    log.add({"source": "http", "request": "https://example.invalid/big.csv", "bytes": 98513191})
    return log


def test_digested_write_archives_full_copy_and_expands_with_it(tmp_path, monkeypatch):
    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 100)
    monkeypatch.setattr(P, "SIZE_WARN_BYTES", 1000)
    log = _id_log()
    cache = tmp_path / "cache"
    out = tmp_path / "results" / "provenance.json"
    log.write(out, archive=(cache, "provenance_full/012-x"))
    dig = json.loads(out.read_text(encoding="utf-8"))
    assert dig["format"] == P.DIGEST_FORMAT
    loc = dig["digested_from"]["location"]
    assert loc.startswith("provenance_full/012-x/provenance-") and not Path(loc).is_absolute()
    written = out.read_text(encoding="utf-8")
    for form in (str(tmp_path), tmp_path.as_posix(), json.dumps(str(tmp_path))[1:-1]):
        assert form not in written
    import hashlib
    raw = (cache / loc).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == dig["digested_from"]["sha256"]   # file bytes as recorded
    assert len(raw) == dig["digested_from"]["bytes"]
    full_text = raw.decode("utf-8")
    assert json.loads(full_text)["format"] == P.COMPACT_FORMAT
    fps = [r["request_params_digest"] for r in dig["inputs"] if "request_params_digest" in r]
    assert len(fps) == 3 and all(f["count"] == 150 for f in fps)
    # every non-request field survives in the digested file
    assert [r.get("label") for r in dig["inputs"]] == [r.get("label") for r in log.records]
    assert P.expand(dig, full=full_text)["inputs"] == log.records
    with pytest.raises(ValueError, match="full copy"):
        P.expand(dig)


def test_digest_check_rejects_a_different_full_copy(tmp_path, monkeypatch):
    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 100)
    monkeypatch.setattr(P, "SIZE_WARN_BYTES", 1000)
    log = _id_log()
    log.write(tmp_path / "p.json", archive=(tmp_path, "full"))
    dig = json.loads((tmp_path / "p.json").read_text(encoding="utf-8"))
    full_text = (tmp_path / dig["digested_from"]["location"]).read_text(encoding="utf-8")
    # line endings changed: the bytes differ but the content still matches
    assert P.matches_digest(dig, full_text.replace("\n", "\r\n"))
    full = json.loads(full_text)
    full["inputs"][0]["request_params"][5] = "1"
    assert not P.matches_digest(dig, json.dumps(full))
    full = json.loads(full_text)
    full["inputs"][0]["rows"] = 1
    assert not P.matches_digest(dig, json.dumps(full))
    with pytest.raises(ValueError, match="does not match"):
        P.expand(dig, full=json.dumps(full))


def test_no_digest_below_the_size_line_or_without_archive(tmp_path, monkeypatch):
    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 100)
    log = _id_log()
    log.write(tmp_path / "a.json", archive=(tmp_path, "full"))   # far below 1 MB: templated only
    assert json.loads((tmp_path / "a.json").read_text(encoding="utf-8"))["format"] == P.COMPACT_FORMAT
    assert not (tmp_path / "full").exists()
    monkeypatch.setattr(P, "SIZE_WARN_BYTES", 1000)
    log.write(tmp_path / "b.json")                                 # no archive: full form, warning
    assert json.loads((tmp_path / "b.json").read_text(encoding="utf-8"))["format"] == P.COMPACT_FORMAT


def test_short_param_lists_stay_exact_in_the_digested_form():
    doc = P.compact(_doc(20))
    text = P._dump_compact(doc)
    dig = P.digest(doc, "full/x.json", text)
    assert all("request_params" in r for r in dig["inputs"])   # every list is shorter than 100
    assert P.matches_digest(dig, text)


def test_tampered_digest_or_malformed_full_copy_is_rejected(tmp_path, monkeypatch):
    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 100)
    monkeypatch.setattr(P, "SIZE_WARN_BYTES", 1000)
    _id_log().write(tmp_path / "p.json", archive=(tmp_path, "full"))
    dig = json.loads((tmp_path / "p.json").read_text(encoding="utf-8"))
    full_text = (tmp_path / dig["digested_from"]["location"]).read_bytes().decode("utf-8")
    assert P.matches_digest(dig, full_text)
    edited = json.loads(json.dumps(dig))
    edited["inputs"][0]["rows"] = 1                      # the full copy's bytes still match its sha256
    assert not P.matches_digest(edited, full_text)
    for bad in ("not json", "{}", "[]", "null", json.dumps({"format": P.COMPACT_FORMAT})):
        assert not P.matches_digest(dig, bad)
    with pytest.raises(ValueError, match="does not match"):
        P.expand(dig, full="{}")


def test_raw_record_with_the_digest_key_stays_plain(tmp_path, monkeypatch):
    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 10)
    log = P.ProvenanceLog()
    rec = {"source": "x", "request": "1", "request_params_digest": {"count": 1}}
    log.add(rec)
    log.write(tmp_path / "p.json", archive=(tmp_path, "full"))
    out = json.loads((tmp_path / "p.json").read_text(encoding="utf-8"))
    assert "format" not in out and out["inputs"] == [rec]


def test_archive_failure_falls_back_to_the_full_form(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 100)
    monkeypatch.setattr(P, "SIZE_WARN_BYTES", 1000)
    blocker = tmp_path / "file"
    blocker.write_text("x", encoding="utf-8")            # a file where the archive directory should be
    log = _id_log()
    log.write(tmp_path / "p.json", archive=(blocker, "full"))
    out = json.loads((tmp_path / "p.json").read_text(encoding="utf-8"))
    assert out["format"] == P.COMPACT_FORMAT and P.expand(out)["inputs"] == log.records
    assert "could not archive" in capsys.readouterr().out


def test_digested_output_below_the_line_prints_no_warning(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 100)
    monkeypatch.setattr(P, "SIZE_WARN_BYTES", 3000)      # templated form ~ 7 kB, digested ~ 1.5 kB
    log = _id_log()
    log.write(tmp_path / "p.json", archive=(tmp_path, "full"))
    out = (tmp_path / "p.json").read_text(encoding="utf-8")
    assert json.loads(out)["format"] == P.DIGEST_FORMAT and len(out.encode("utf-8")) < 3000
    assert "WARNING" not in capsys.readouterr().out


def test_study_run_archives_in_the_cache_under_the_study_id(tmp_path, monkeypatch):
    from astrolab import config, study

    monkeypatch.setattr(config, "STUDIES", tmp_path / "studies")
    monkeypatch.setattr(config, "TEMPLATE", Path(__file__).parent.parent / "studies" / "_template")
    cache = tmp_path / "cache"
    monkeypatch.setattr(config, "cache_dir", lambda: cache)
    monkeypatch.setattr(P, "COMPACT_ABOVE_BYTES", 100)
    monkeypatch.setattr(P, "SIZE_WARN_BYTES", 1000)
    s = study.new("digest", "Digest test", "L3")
    (s.path / "run.py").write_text(
        "def main(ctx):\n"
        "    ctx.record_suffix = '_r5'\n"
        "    for q in range(3):\n"
        "        ids = ', '.join(str(10**15 + 1000 * q + i) for i in range(150))\n"
        "        ctx.provenance.add({'source': 'tap:x', 'request': f'SELECT a FROM t WHERE id IN ({ids})'})\n"
        "    return {}\n", encoding="utf-8")
    study.run(s)
    dig = json.loads((s.results_dir / "provenance_r5.json").read_text(encoding="utf-8"))
    loc = dig["digested_from"]["location"]
    assert loc.startswith(f"provenance_full/{s.id}/provenance_r5-") and loc.endswith("Z.json")
    full = (cache / loc).read_bytes().decode("utf-8")
    assert len(P.expand(dig, full=full)["inputs"]) == 3


def test_study_012_committed_provenance_matches_its_archived_full_copy():
    import hashlib

    from astrolab import config

    p = Path(__file__).parents[1] / "studies/012-m12-poor-old-heart/results/provenance.json"
    dig = json.loads(p.read_text(encoding="utf-8"))
    assert dig["format"] == P.DIGEST_FORMAT and len(dig["inputs"]) == 237
    full_path = config.cache_dir() / dig["digested_from"]["location"]
    if not full_path.exists():
        pytest.skip("the full copy lives in the local astrolab cache only")
    raw = full_path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == dig["digested_from"]["sha256"]
    assert len(raw) == dig["digested_from"]["bytes"]
    assert P.expand(dig, full=raw.decode("utf-8")) == P.expand(json.loads(raw))


def test_archive_never_overwrites_a_different_copy(tmp_path):
    log = _id_log()
    doc = P.compact({"generated_at": "2026-11-29T00:00:00+00:00", "inputs": log.records})
    text = P._dump_compact(doc)
    d1 = json.loads(P.archive_and_digest(text, "provenance.json", tmp_path, "full"))
    d2 = json.loads(P.archive_and_digest(text, "provenance.json", tmp_path, "full"))   # same bytes
    assert d1["digested_from"]["location"] == d2["digested_from"]["location"] ==         "full/provenance-20261129T000000Z.json"
    other = json.loads(text)
    other["inputs"][0]["rows"] = 7
    d3 = json.loads(P.archive_and_digest(P._dump_compact(other), "provenance.json", tmp_path, "full"))
    assert d3["digested_from"]["location"] == "full/provenance-20261129T000000Z-1.json"
    assert P.matches_digest(d1, (tmp_path / d1["digested_from"]["location"]).read_text(encoding="utf-8"))
