"""Reader-facing Markdown renders as intended on GitHub and Hugging Face (user request 2026-12-29, whole project).

1. A Chinese list that follows its English twin starts again at 1: no ordered list item numbered 1 may sit inside
   a list after other items (CommonMark joins two lists separated only by a blank line).
2. Math symbols in prose are real subscripts (astrolab.mathsub): applying the conversion changes nothing.

Scope: the wiki articles and the study READMEs. Logs, DONE, STATUS and design plans are records and keep their text.
"""
from __future__ import annotations

import re
import subprocess
from pathlib import Path

import pytest
from markdown_it import MarkdownIt

from astrolab import datasets as D
from astrolab.mathsub import subscript_markdown

ROOT = Path(__file__).resolve().parents[1]
FILES = [f for f in subprocess.check_output(["git", "ls-files", "*.md"], cwd=ROOT, text=True).split()
         if f.startswith("docs/wiki/") or re.fullmatch(r"studies/[^/]+/README(\.zh)?\.md", f)]
COLUMNS = {c[0] for s in D.studies_with_datasets() for t in D.load_spec(s).TABLES for c in t["columns"]}


def restarted_lists(text: str) -> list[int]:
    stack, hits = [], []
    for t in MarkdownIt("commonmark").parse(text):
        if t.type == "ordered_list_open":
            stack.append(0)
        elif t.type == "bullet_list_open":
            stack.append(None)
        elif t.type in ("ordered_list_close", "bullet_list_close"):
            stack.pop()
        elif t.type == "list_item_open" and stack and stack[-1] is not None:
            stack[-1] += 1
            if t.info == "1" and stack[-1] > 1:
                hits.append(t.map[0] + 1)
    return hits


def test_detector_sees_joined_lists():
    assert restarted_lists("1. a\n2. b\n\n1. 甲\n2. 乙\n") == [4]
    assert restarted_lists("1. a\n2. b\n\n<!-- -->\n\n1. 甲\n2. 乙\n") == []


@pytest.mark.parametrize("path", FILES)
def test_no_list_restarts_inside_a_list(path):
    assert restarted_lists((ROOT / path).read_text(encoding="utf-8")) == []


@pytest.mark.parametrize("path", FILES)
def test_math_symbols_are_subscripts(path):
    text = (ROOT / path).read_text(encoding="utf-8")
    new = subscript_markdown(text, COLUMNS)
    if new != text:
        bad = [b for a, b in zip(text.split("\n"), new.split("\n")) if a != b]
        pytest.fail(f"{len(bad)} lines still have underscore symbols, e.g. {bad[0][:200]}")
