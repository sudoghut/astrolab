"""Offline tests for Atlas footprints (design plan 011)."""
import json
import math

from astrolab import claims


def test_footprint_schema_accepts_valid():
    meta = {"footprint": {"scale": {"min_pc": 1, "max_pc": 10},
                          "sky": {"mode": "survey + targets", "survey": {"name": "S"},
                                  "targets": [{"name": "a", "ra": 10, "dec": 20}, {"name": "b"}]}}}
    assert claims.footprint_errors(meta) == []
    assert claims.footprint_errors({}) == []                   # footprint is optional


def test_footprint_schema_rejects_invalid():
    bad = [
        {"footprint": {"scale": {"min_pc": 10, "max_pc": 1}}},
        {"footprint": {"scale": {"min_pc": 0, "max_pc": 1}}},
        {"footprint": {"scale": {"min_pc": "x", "max_pc": 1}}},
        {"footprint": {"sky": {"mode": "everywhere"}}},
        {"footprint": {"sky": {"mode": "survey"}}},
        {"footprint": {"sky": {"mode": "targets"}}},
        {"footprint": {"sky": {"mode": "targets", "targets": [{"name": "a", "ra": 1}]}}},
        {"footprint": "all-sky"},
        {"footprint": {"scale": {"min_pc": 1, "max_pc": float("inf")}}},
        {"footprint": {"scale": {"min_pc": True, "max_pc": 10}}},
        {"footprint": {"sky": {"mode": "none + all-sky"}}},
        {"footprint": {"sky": {"mode": "all-sky + all-sky"}}},
        {"footprint": {"sky": {"mode": "targets", "targets": "x"}}},
        {"footprint": {"sky": {"mode": "targets", "targets": [{"name": "a", "ra": None, "dec": None}]}}},
        {"footprint": {"sky": {"mode": "targets", "targets": [{"name": "a", "ra": 10, "dec": 100}]}}},
        {"footprint": {"sky": {"mode": "targets", "targets": [{"name": "a", "ra": "x", "dec": 1}]}}},
        {"footprint": {"sky": {"mode": "all-sky", "targets": [{"name": "a", "ra": 1, "dec": 1}]}}},
        {"footprint": {"sky": {"mode": "survey", "survey": "DESI"}}},
        {"footprint": {"sky": {"mode": ""}}},
        {"footprint": {"sky": {"mode": " + "}}},
        {"footprint": {"sky": {"mode": "survey", "survey": {"name": ["x"]}}}},
        {"footprint": {"sky": {"mode": "targets", "targets": [{"name": ["a"]}]}}},
        {"footprint": {"sky": {"mode": "targets", "targets": [{"name": "  "}]}}},
        {"footprint": {"scale": {"min_pc": 1, "max_pc": 10 ** 400}}},
    ]
    for meta in bad:
        assert claims.footprint_errors(meta), meta


def test_resolve_footprint_uses_targets_file_and_galactic(tmp_path):
    (tmp_path / "results").mkdir()
    # the Galactic centre and the north Galactic pole in ICRS
    (tmp_path / "results" / "targets.json").write_text(json.dumps(
        [{"name": "GC", "ra": 266.40500, "dec": -28.93617}]), encoding="utf-8")
    meta = {"level": "L3", "footprint": {"scale": {"min_pc": 100, "max_pc": 1000},
            "sky": {"mode": "targets", "targets": [{"name": "GC"}, {"name": "NGP", "ra": 192.85948, "dec": 27.12825},
                                                   {"name": "unknown"}]}}}
    fp = claims.resolve_footprint(tmp_path, meta)
    assert fp["scale"]["log10_min"] == 2.0 and fp["scale"]["log10_max"] == 3.0 and not fp["scale"]["default"]
    gc, ngp, unk = fp["sky"]["targets"]
    assert min(gc["l"], 360 - gc["l"]) < 0.01 and abs(gc["b"]) < 0.01
    assert ngp["b"] > 89.99
    assert unk["ra"] is None and unk["l"] is None                # unresolved, not dropped


def test_resolve_footprint_level_default(tmp_path):
    fp = claims.resolve_footprint(tmp_path, {"level": "L0"})
    lo, hi = claims.LEVEL_SCALE_LOG10["L0"]
    assert fp["scale"] == {"log10_min": lo, "log10_max": hi, "note": None, "default": True}
    assert fp["sky"]["modes"] == [] and fp["sky"]["targets"] == []


def test_repo_studies_have_valid_footprints():
    problems = {k: v for k, v in claims.validate_all().items() if k.startswith("studies/")}
    assert problems == {}
    data = claims.atlas_data()
    for s in data["studies"]:
        sc = s["footprint"]["scale"]
        assert math.isfinite(sc["log10_min"]) and sc["log10_min"] < sc["log10_max"]
    assert set(data["level_scale_log10"]) == set(data["levels"])


def test_invalid_footprint_does_not_crash_atlas(tmp_path):
    for fp in ({"scale": {"min_pc": 1, "max_pc": float("inf")}},
               {"sky": {"mode": "targets", "targets": [{"name": "a", "ra": None, "dec": None}]}},
               {"sky": {"mode": "targets", "targets": [{"name": "a", "ra": 10, "dec": 100}]}},
               {"sky": {"mode": "targets", "targets": "x"}}):
        out = claims.resolve_footprint(tmp_path, {"level": "L4", "footprint": fp})
        assert out["scale"]["default"] and out["sky"]["targets"] == []
        json.dumps(out, allow_nan=False)                         # valid JSON for the page


def test_yaml_exponent_forms():
    import yaml
    assert claims.footprint_errors(yaml.safe_load("footprint: {scale: {min_pc: 4.0e+8, max_pc: 1.4e+10}}")) == []
    assert claims.footprint_errors(yaml.safe_load("footprint: {scale: {min_pc: 4e8, max_pc: 1e10}}")) == []  # strings


def test_study_001_targets_resolve():
    data = claims.atlas_data()
    s = next(s for s in data["studies"] if s["id"].startswith("001-"))
    names = {t["name"]: t for t in s["footprint"]["sky"]["targets"]}
    assert set(names) == {"Gaia BH1", "Gaia BH2", "Gaia BH3"}
    assert all(t["l"] is not None and t["b"] is not None for t in names.values())


def test_validated_footprints_serialise(tmp_path):
    import datetime
    import yaml
    metas = [
        {"level": "L1", "footprint": {"scale": {"min_pc": 1, "max_pc": 10, "note": datetime.date(2026, 1, 1)}}},
        {"level": "L1", "footprint": {"sky": {"mode": "survey", "survey": {"name": "S", "note": datetime.date(2026, 1, 1)}}}},
        yaml.safe_load("level: L1\nfootprint: {scale: {min_pc: 1, max_pc: 10, note: 2026-01-01}}"),
        {"level": "L1", "footprint": {"sky": {"mode": "survey", "survey": {"name": "S", "note": "ok"}}}},
    ]
    for meta in metas:
        out = claims.resolve_footprint(tmp_path, meta)
        json.dumps(out, allow_nan=False)
    assert claims.footprint_errors(metas[0]) and claims.footprint_errors(metas[1]) and claims.footprint_errors(metas[2])
    assert claims.footprint_errors(metas[3]) == []


def test_survey_extra_keys_and_bad_target_file(tmp_path):
    import datetime
    meta = {"level": "L1", "footprint": {"sky": {"mode": "survey", "survey": {
        "name": "S", "note": "n", "when": datetime.date(2026, 1, 1), "x": float("nan")}}}}
    assert claims.footprint_errors(meta) == []
    out = claims.resolve_footprint(tmp_path, meta)
    assert out["sky"]["survey"] == {"name": "S", "note": "n"}       # only validated fields emitted
    json.dumps(out, allow_nan=False)
    (tmp_path / "results").mkdir()
    (tmp_path / "results" / "targets.json").write_text(json.dumps(
        [{"name": ["bad"], "ra": 1, "dec": 1}, {"name": "ok", "ra": 10, "dec": 20}]), encoding="utf-8")
    meta = {"level": "L4", "footprint": {"sky": {"mode": "targets", "targets": [{"name": "ok"}]}}}
    out = claims.resolve_footprint(tmp_path, meta)
    assert out["sky"]["targets"][0]["ra"] == 10


def test_footprint_required_for_studies():
    assert claims.footprint_required_errors({})                                   # missing
    assert claims.footprint_required_errors({"footprint": {"scale": {"min_pc": 1, "max_pc": 10}}})
    assert claims.footprint_required_errors({"footprint": {"sky": {"mode": "none"}}})
    assert claims.footprint_required_errors({"footprint": {"scale": {"min_pc": 1, "max_pc": 10}, "sky": {"mode": "none"}}})
    ok = {"footprint": {"scale": {"min_pc": 1, "max_pc": 10}, "sky": {"mode": "none"}, "data": ["x"]}}
    assert claims.footprint_required_errors(ok) == []


def test_every_study_has_a_footprint():
    """T-051: every study under studies/ (not the template) has a valid footprint."""
    from astrolab import study
    for s in study.discover():
        assert claims.footprint_required_errors(s.meta) + claims.footprint_errors(s.meta) == [], s.id


def test_target_notes_bilingual_and_resolved(tmp_path):
    base = {"scale": {"min_pc": 1, "max_pc": 10}, "data": ["x"]}
    ok = {"footprint": {**base, "sky": {"mode": "targets", "target_note": "a study default", "target_note_zh": "研究默认说明",
                                        "targets": [{"name": "A", "ra": 10.0, "dec": 5.0, "note": "own", "note_zh": "自己的"},
                                                    {"name": "B", "ra": 20.0, "dec": -5.0}]}}}
    assert claims.footprint_errors(ok) == []
    bad_one = {"footprint": {**base, "sky": {"mode": "targets", "targets": [{"name": "A", "ra": 1.0, "dec": 1.0, "note": "x"}]}}}
    assert claims.footprint_errors(bad_one)                                    # note without note_zh
    bad_zh = {"footprint": {**base, "sky": {"mode": "targets", "target_note": "x", "target_note_zh": "not chinese",
                                            "targets": [{"name": "A", "ra": 1.0, "dec": 1.0}]}}}
    assert claims.footprint_errors(bad_zh)
    fp = claims.resolve_footprint(tmp_path, ok)
    a, b = fp["sky"]["targets"]
    assert (a["note"], a["note_zh"]) == ("own", "自己的")                     # own note wins
    assert (b["note"], b["note_zh"]) == ("a study default", "研究默认说明")     # study default


def test_targets_need_notes():
    base = {"scale": {"min_pc": 1, "max_pc": 10}, "data": ["x"]}
    no_note = {"footprint": {**base, "sky": {"mode": "targets", "targets": [{"name": "A", "ra": 1.0, "dec": 1.0}]}}}
    assert any("note" in e for e in claims.footprint_required_errors(no_note))
    shared = {"footprint": {**base, "sky": {"mode": "targets", "target_note": "x", "target_note_zh": "说明",
                                            "targets": [{"name": "A", "ra": 1.0, "dec": 1.0}]}}}
    assert claims.footprint_required_errors(shared) == []


def test_every_study_page_has_the_sky_box():
    """T-053: every study page (and the template) shows its sky targets with links to the Atlas sky."""
    from astrolab import config
    pages = sorted((config.ROOT / "studies").glob("*/web/index.html"))
    assert len(pages) >= 5 and any(p.parent.parent.name == "_template" for p in pages)
    for p in pages:
        text = p.read_text(encoding="utf-8")
        assert '<section id="skylinks"' in text and 'src="../../../atlas/web/skylinks.js"' in text, p


def _wiki_first_mentions(text, names):
    """Positions (line, column) of the first plain mention of any name, as in the T-053 linking:
    whole word, outside headings, code and existing link text."""
    import re
    fence = False
    for i, l in enumerate(text.split("\n")):
        if l.startswith("```"):
            fence = not fence
            continue
        if fence or l.startswith("#") or l.startswith("<!--"):
            continue
        hits = []
        for a in names:
            for m in re.finditer(r"(?<![\w/-])" + re.escape(a) + r"(?![\w+-])", l):
                pre = l[:m.start()]
                if pre.count("`") % 2 or pre.rfind("](") > pre.rfind(")"):
                    continue
                hits.append(m)
                break
        if hits:
            m = min(hits, key=lambda h: h.start())
            return l, m
    return None


def test_wiki_first_mentions_link_to_the_sky():
    """T-053: in each language of a study's wiki article, the first mention of each sky target is a link
    to the Atlas sky view centred on it."""
    import re
    from astrolab import config, study
    wiki = config.ROOT / "docs" / "wiki"
    for s in study.discover():
        art = (s.meta or {}).get("wiki")
        fp = claims.resolve_footprint(s.path, s.meta)
        if not art or not fp["sky"]["targets"] or not (wiki / f"{art}.md").exists():
            continue
        text = (wiki / f"{art}.md").read_text(encoding="utf-8")
        if (s.meta or {}).get("series") == "zero-assumption" and "\n## English" not in text:
            # Zero-assumption chapters interleave the languages paragraph by paragraph (AGENTS.md section 2):
            # lines with Chinese characters are the Chinese text, the others the English. The generated data
            # blocks (astrolab/datasets.py) are bilingual on one line and are left out.
            cjk = re.compile(r"[\u4e00-\u9fff]")
            body = re.sub(r"<!-- data: [a-z0-9_-]+ -->\n.*?<!-- /data -->", "", text.split("<!-- datasets:begin -->")[0], flags=re.S)
            lines = body.split("\n")
            body_en = "\n".join(l for l in lines if not cjk.search(l))
            body_zh = "\n".join(l for l in lines if cjk.search(l))
        else:
            assert "\n## English" in text and "\n## 中文" in text, f"{art}: needs '## English' and '## 中文' sections"
            body_en = text[text.index("\n## English"):text.index("\n## 中文")]
            body_zh = text[text.index("\n## 中文"):]
        for t in fp["sky"]["targets"]:
            name = re.sub(r"\s*\(CCHP host\)\s*$", "", t["name"])
            names = [name] + ([name[5:]] if name.startswith("Gaia BH") else []) + ([name[4:]] if name.startswith("PSR ") else [])
            m = re.fullmatch(r"(NGC|UGC|Mrk) (\d+)", name)        # R22 host labels: N5584, U9391, M1337
            if m:
                names.append({"NGC": "N", "UGC": "U", "Mrk": "M"}[m.group(1)] + m.group(2).zfill(4))
            for part in (body_en, body_zh):
                hit = _wiki_first_mentions(part, names)
                if hit is None:          # the target is not mentioned in this language: nothing to link
                    continue
                line, m = hit
                after = line[m.end():]
                assert line[:m.start()].endswith("[") and after.startswith("](https://sudoghut.github.io/astrolab/atlas/web/?view=sky&focus="), \
                    f"{art}: first mention of {name} is not a sky link: {line.strip()[:120]}"
