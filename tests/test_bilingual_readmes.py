"""Study READMEs are bilingual: README.md (English, authoritative) plus README.zh.md (T-029, plan 023).
Zero-assumption series studies (NNN-zNN-*, NNN-zdNN-*; plan 030) instead interleave English and Chinese
paragraphs in README.md and have no README.zh.md.

A study listed in PENDING may still lack its Chinese file; the list only shrinks (one translation PR
removes its study) and the test fails if a listed study already has README.zh.md.
"""
import re
from pathlib import Path

import pytest

STUDIES = Path(__file__).resolve().parents[1] / "studies"

# the studies that existed without a Chinese README when the rule was adopted (2026-11-16); PENDING may
# only contain these (a new study gets README.zh.md from the template)
ORIGINAL = {
    "000-smoke-test_gaia-dr3-10pc-census",
    "001-m04-gaia-dormant-black-holes",
    "002-m01-desi-bao-evolving-dark-energy",
    "003-m02-hubble-tension-distance-ladder",
    "004-m07-wide-binaries-gravity-test",
    "005-m09-nanograv-gwb-power-law",
    "006-m08-z14-galaxies-number-density",
    "007-m10-gwtc4-bbh-mass-35msun",
    "008-m03-s8-des-y6-cmb-parameter-difference",
    "009-m06-mw-outer-rotation-curve-decline",
    "010-m05-thick-disc-subgiant-ages",
}

# studies whose README.zh.md is not written yet (plan 023, stage 2); remove an entry with its translation
PENDING: set[str] = set()   # all 11 translated (2026-11-16)

FOLDERS = sorted(p for p in STUDIES.iterdir() if p.is_dir() and (p / "README.md").exists())


def _sections(text: str) -> list[str]:
    """Numbers of the level-2 headings, in order ("## 5. Results" -> "5")."""
    return re.findall(r"^## (\d+)\.", text, flags=re.M)


def _tables(text: str) -> int:
    """Number of Markdown tables (separator rows like |---|---|, also indented inside lists)."""
    return len(re.findall(r"^[ \t]*\|(?:[ \t]*:?-+:?[ \t]*\|)+[ \t]*$", text, flags=re.M))


def _table_rows(text: str) -> int:
    """Number of table lines (header, separator and body rows)."""
    return len(re.findall(r"^[ \t]*\|.*\|[ \t]*$", text, flags=re.M))


def _subsections(text: str) -> int:
    """Number of level-3 headings (subsections, dated addenda)."""
    return len(re.findall(r"^### ", text, flags=re.M))


def test_pending_list_names_real_studies():
    names = {p.name for p in FOLDERS}
    assert PENDING <= names, sorted(PENDING - names)
    assert PENDING <= ORIGINAL, f"PENDING may only shrink: {sorted(PENDING - ORIGINAL)}"


SERIES_RE = re.compile(r"^\d{3}-zd?\d\d-")   # zero-assumption series (plan 030): interleaved README


def _is_series(folder: Path) -> bool:
    return bool(SERIES_RE.match(folder.name))


@pytest.mark.parametrize("folder", [f for f in FOLDERS if _is_series(f)], ids=lambda p: p.name)
def test_series_readme_interleaved(folder):
    """Zero-assumption series: English and Chinese interleaved in README.md, no README.zh.md (AGENTS.md section 2)."""
    text = (folder / "README.md").read_text(encoding="utf-8")
    assert not (folder / "README.zh.md").exists(), "series studies write both languages in README.md"
    head = "\n".join(text.splitlines()[:8])
    assert "以英文为准" in head and "English is authoritative" in head, "state the interleaving rule at the top"
    parts = re.split(r"^## ", text, flags=re.M)[1:]
    assert parts, "README.md has no numbered sections"
    for part in parts:
        title = part.splitlines()[0]
        assert re.search(r"[\u4e00-\u9fff]", title), f"section heading without Chinese: {title}"
        body = part.split("\n", 1)[1] if "\n" in part else ""
        assert re.search(r"[\u4e00-\u9fff]", body), f"section {title}: no Chinese text"
        assert re.search(r"[A-Za-z]{4}", body), f"section {title}: no English text"
    problems = interleaving_problems(text)
    assert not problems, "\n".join(problems[:10])


CJK = re.compile(r"[\u4e00-\u9fff]")
ITEM = re.compile(r"^(?:[-*]|\d+\.) ")


def _blocks(text: str) -> list[list[str]]:
    """Blank-line separated blocks, code fences dropped."""
    blocks, cur, fence = [], [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if line.strip():
            cur.append(line)
        elif cur:
            blocks.append(cur)
            cur = []
    if cur:
        blocks.append(cur)
    return blocks


def interleaving_problems(text: str) -> list[str]:
    """Every English paragraph is followed by a Chinese one; every heading, table row and list item
    carries both languages (zero-assumption series rule, AGENTS.md section 2)."""
    problems = []
    blocks = _blocks(text)
    for i, block in enumerate(blocks):
        first = block[0]
        if first.startswith("#"):
            if not CJK.search(first):
                problems.append(f"heading without Chinese: {first}")
        elif first.startswith("|"):
            for row in block[2:]:
                if not CJK.search(row):
                    problems.append(f"table row without Chinese: {row[:80]}")
        elif ITEM.match(first):
            items, cur = [], []
            for line in block:
                if ITEM.match(line) and cur:
                    items.append(cur)
                    cur = []
                cur.append(line)
            items.append(cur)
            for item in items:
                joined = " ".join(item)
                if not CJK.search(joined) or not re.search(r"[A-Za-z]{4}", joined):
                    problems.append(f"list item not in both languages: {item[0][:80]}")
        elif not CJK.search(" ".join(block)):
            nxt = blocks[i + 1] if i + 1 < len(blocks) else None
            if not nxt or nxt[0].startswith(("#", "|")) or ITEM.match(nxt[0]) or not CJK.search(" ".join(nxt)):
                problems.append(f"English paragraph not followed by its Chinese: {first[:80]}")
    return problems


def test_interleaving_checker():
    good = "## 1. Q · 问题\n\nAn English paragraph.\n\n一段中文。\n\n- item one\n  条目一\n"
    assert interleaving_problems(good) == []
    assert interleaving_problems("## 1. Q · 问题\n\nAn English paragraph.\n\nAnother one.\n\n中文。\n")
    assert interleaving_problems("## 1. Q · 问题\n\n- item only English\n")
    assert interleaving_problems("## 1. Q · 问题\n\n| a | b |\n|---|---|\n| x | y |\n")


@pytest.mark.parametrize("folder", [f for f in FOLDERS if not _is_series(f)], ids=lambda p: p.name)
def test_chinese_companion(folder):
    zh = folder / "README.zh.md"
    if folder.name in PENDING:
        assert not zh.exists(), f"{folder.name} has README.zh.md: remove it from PENDING"
        pytest.skip("translation pending (plan 023)")
    assert zh.exists(), f"{folder.name}: README.zh.md missing (AGENTS.md bilingual rule)"
    en_text = (folder / "README.md").read_text(encoding="utf-8")
    zh_text = zh.read_text(encoding="utf-8")
    assert "README.zh.md" in "\n".join(en_text.splitlines()[:6]), "README.md must link README.zh.md near the top"
    head = "\n".join(zh_text.splitlines()[:6])
    assert "README.md" in head and "以英文" in head, "README.zh.md must link README.md and say English is authoritative"
    assert _sections(en_text), "README.md has no numbered sections"
    assert _sections(zh_text) == _sections(en_text), "section numbers differ between README.md and README.zh.md"
    assert _subsections(zh_text) == _subsections(en_text), "### subsection count differs (an addendum missing?)"
    assert _tables(zh_text) == _tables(en_text), "table count differs between README.md and README.zh.md"
    assert _table_rows(zh_text) == _table_rows(en_text), "table row count differs between README.md and README.zh.md"
    if folder.name != "_template":
        title = zh_text.splitlines()[0]
        assert "TODO" not in title and re.search(r"[\u4e00-\u9fff]", title), "README.zh.md needs its Chinese title"


def test_online_page_links_point_to_own_study():
    """Every link to the online site in a study README names that study's own folder (T-050)."""
    import re
    root = Path(__file__).resolve().parents[1] / "studies"
    pat = re.compile(r"https://sudoghut\.github\.io/astrolab/studies/([^/\s)\]]*)/web/")
    for d in sorted(root.glob("[0-9][0-9][0-9]-*")):
        for name in ("README.md",) if _is_series(d) else ("README.md", "README.zh.md"):
            ids = pat.findall((d / name).read_text(encoding="utf-8"))
            assert ids, f"{d.name}/{name}: no link to the online page"
            assert all(i == d.name for i in ids), f"{d.name}/{name}: {ids}"
