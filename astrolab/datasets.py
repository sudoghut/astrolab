"""Open datasets: build, describe and publish a study's derived tables (design/033).

A study registers its public tables in ``studies/<id>/datasets.py``. This module builds
them from ``results/`` into the system cache directory (never the project folder), writes
a bilingual Hugging Face dataset card, renders the matching "Data" block for the Wiki
article, and, on request, uploads the folder to Hugging Face.

Spec module contract (all text fields are ``{"en": ..., "zh": ...}``):

    REPO      dataset repository name (the owner is given at publish time)
    TITLE     dataset title
    SUMMARY   one paragraph on what the dataset is for
    WIKI      Wiki page name (``docs/wiki/<WIKI>.md``) that carries the Data block
    TAGS      extra Hugging Face tags
    SOURCES   {key: {"name", "url", "terms", "terms_url", "checked", "ack"[, "redistribute", "held"]}}
              ``terms`` and ``ack`` are bilingual; ``checked`` is the date the terms were read.
              ``redistribute: False`` (with a bilingual ``held`` reason) keeps every table that uses
              this source out of the published files; its description still appears, marked held back.
              ``licence_note`` (bilingual) publishes the tables of this source under that note instead
              of the dataset's CC BY 4.0 (used when the source grants nothing but the values are our
              measurements).
    TABLES    list of {"name", "title", "summary", "used_in", "sources", "preprocessing",
              "columns", "questions", "build"}; ``columns`` is a list of
              (name, dtype, unit, {"en", "zh"}); ``build(results_dir) -> pandas.DataFrame``
    USES      the steps of the article that use the data (see use_block): each names the tables and columns
              it uses and says how to reproduce its numbers and what to vary to explore them
    CITATION  BibTeX text for the study itself
"""
from __future__ import annotations

import csv
import importlib.util
import io
import json
import math
import re
import subprocess
from pathlib import Path

import pandas as pd

from . import config

ROOT = Path(__file__).resolve().parent.parent
BEGIN, END = "<!-- datasets:begin -->", "<!-- datasets:end -->"
DTYPES = {"string", "int", "float", "bool", "date", "datetime"}
LICENSE = "cc-by-4.0"
PREVIEW_ROWS = 5
OWNER = "oopus"  # the user's personal Hugging Face account (2026-12-25)


# ---------------------------------------------------------------- spec

def study_dir(study: str) -> Path:
    cands = [p for p in (ROOT / "studies").iterdir() if p.is_dir() and (p.name == study or p.name.startswith(study + "-"))]
    if len(cands) != 1:
        raise SystemExit(f"study {study!r}: expected one match, found {[p.name for p in cands]}")
    return cands[0]


def studies_with_datasets() -> list[Path]:
    return sorted(p.parent for p in (ROOT / "studies").glob("*/datasets.py"))


def load_spec(study: str | Path):
    d = study if isinstance(study, Path) else study_dir(study)
    path = d / "datasets.py"
    spec = importlib.util.spec_from_file_location(f"datasets_{d.name.replace('-', '_')}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.STUDY_DIR = d
    return mod


def _bi(x, where: str) -> list[str]:
    errs = []
    if not isinstance(x, dict) or set(x) != {"en", "zh"} or not all(isinstance(v, str) and v.strip() for v in x.values()):
        errs.append(f"{where}: needs non-empty 'en' and 'zh'")
    return errs


def validate(spec) -> list[str]:
    """Return a list of problems (empty if the spec is complete)."""
    errs = []
    for attr in ("REPO", "TITLE", "SUMMARY", "WIKI", "SOURCES", "TABLES", "CITATION"):
        if not hasattr(spec, attr):
            errs.append(f"missing {attr}")
    if errs:
        return errs
    errs += _bi(spec.TITLE, "TITLE") + _bi(spec.SUMMARY, "SUMMARY")
    if not (ROOT / "docs" / "wiki" / f"{spec.WIKI}.md").exists():
        errs.append(f"WIKI page {spec.WIKI}.md not found")
    for k, s in spec.SOURCES.items():
        for f in ("url", "terms_url", "checked"):
            if not s.get(f):
                errs.append(f"source {k}: missing {f}")
        for f in ("name", "terms", "ack"):
            errs += _bi(s.get(f), f"source {k}.{f}")
        if s.get("redistribute", True) is False:
            errs += _bi(s.get("held"), f"source {k}.held")
        if "licence_note" in s:
            errs += _bi(s.get("licence_note"), f"source {k}.licence_note")
    names = set()
    for t in spec.TABLES:
        n = t.get("name", "?")
        if not re.fullmatch(r"[a-z][a-z0-9_]*", n) or n in names:
            errs.append(f"table name {n!r} invalid or repeated")
        names.add(n)
        for f in ("title", "summary", "used_in"):
            errs += _bi(t.get(f), f"{n}.{f}")
        if not t.get("sources") or any(s not in spec.SOURCES for s in t["sources"]):
            errs.append(f"{n}: sources must name keys of SOURCES")
        if not t.get("preprocessing"):
            errs.append(f"{n}: preprocessing steps missing")
        for i, step in enumerate(t.get("preprocessing", [])):
            errs += _bi(step, f"{n}.preprocessing[{i}]")
        for i, q in enumerate(t.get("questions", [])):
            errs += _bi(q, f"{n}.questions[{i}]")
        cols = t.get("columns") or []
        if not cols:
            errs.append(f"{n}: columns missing")
        for c in cols:
            if len(c) != 4:
                errs.append(f"{n}: column {c!r} must be (name, dtype, unit, text)")
                continue
            cn, dt, unit, text = c
            if dt not in DTYPES:
                errs.append(f"{n}.{cn}: dtype {dt!r} not in {sorted(DTYPES)}")
            if not unit:
                errs.append(f"{n}.{cn}: unit missing (write '—' for none)")
            errs += _bi(text, f"{n}.{cn}")
        if not callable(t.get("build")):
            errs.append(f"{n}: build is not callable")
    return errs


def held_reasons(spec, t) -> list[dict]:
    """Bilingual reasons a table is held back (empty if it may be published)."""
    return [spec.SOURCES[k]["held"] for k in t["sources"] if spec.SOURCES[k].get("redistribute", True) is False]


def licence_notes(spec, t) -> list[dict]:
    """Bilingual licence notes that replace CC BY 4.0 for this table (empty: CC BY 4.0 applies)."""
    return [spec.SOURCES[k]["licence_note"] for k in t["sources"] if spec.SOURCES[k].get("licence_note")]


def published(spec) -> list[dict]:
    return [t for t in spec.TABLES if not held_reasons(spec, t)]


# ---------------------------------------------------------------- build

def build_table(spec, t) -> pd.DataFrame:
    df = t["build"](spec.STUDY_DIR / "results")
    want = [c[0] for c in t["columns"]]
    if list(df.columns) != want:
        raise ValueError(f"{t['name']}: built columns {list(df.columns)} != declared {want}")
    return df.reset_index(drop=True)


def _num(x) -> str:
    if x is None or (isinstance(x, float) and not math.isfinite(x)):
        return ""
    if isinstance(x, (bool,)):
        return str(x)
    if isinstance(x, int) or (isinstance(x, float) and x.is_integer() and abs(x) < 1e15):
        return f"{int(x)}"
    return f"{x:.6g}"


def profile(df: pd.DataFrame, cols) -> list[dict]:
    """Per-column summary, like a Kaggle column card."""
    out = []
    for name, dt, unit, _ in cols:
        s = df[name]
        row = {"name": name, "dtype": dt, "unit": unit, "count": int(s.notna().sum()), "missing": int(s.isna().sum())}
        if dt in ("int", "float") and s.notna().any():
            v = pd.to_numeric(s, errors="coerce").dropna()
            row.update(min=_num(v.min()), median=_num(float(v.median())), mean=_num(float(v.mean())), max=_num(v.max()))
        elif dt in ("date", "datetime") and s.notna().any():
            v = s.dropna().astype(str)
            row.update(min=v.min(), max=v.max())
        else:
            vc = s.dropna().astype(str).value_counts()
            row["distinct"] = int(len(vc))
            row["top"] = ", ".join(f"{k} ({v})" for k, v in vc.head(4).items())
        out.append(row)
    return out


def _cell(x) -> str:
    if x is None or x is pd.NA or x is pd.NaT:
        return ""
    if isinstance(x, float):
        return _num(x)
    return str(x).replace("|", "\\|").replace("\n", " ")


# Ends a Markdown ordered list without showing anything: without it the Chinese list right after the English one
# continues the same list and is numbered from n + 1 instead of 1 (CommonMark: an HTML block ends the list).
LIST_BREAK = "<!-- -->"


def _prose(spec, text: str) -> str:
    """Math symbols in the prose as real subscripts (mathsub); column names, code and the YAML header untouched."""
    from .mathsub import subscript_markdown
    keep = {c[0] for t in spec.TABLES for c in t["columns"]}
    if text.startswith("---\n"):
        i = text.index("\n---\n", 4) + 5
        return text[:i] + subscript_markdown(text[i:], keep)
    return subscript_markdown(text, keep)


def _md_table(header: list[str], rows: list[list]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(_cell(c) for c in r) + " |" for r in rows]
    return "\n".join(lines)


def _overview(p: dict, zh: bool = False) -> str:
    if "distinct" in p:
        return (f"{p['distinct']} 个不同值；最多：{p['top']}" if zh else f"{p['distinct']} distinct; most common: {p['top']}")
    if "median" in p:
        return f"{p['min']} … {p['median']} … {p['max']}"
    if "min" in p:
        return f"{p['min']} … {p['max']}"
    return ""


def _git_commit() -> str:
    try:
        return subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    except OSError:
        return "unknown"


def _size_category(n: int) -> str:
    return "n<1K" if n < 1000 else "1K<n<10K" if n < 10000 else "10K<n<100K" if n < 100000 else "100K<n<1M"


# ---------------------------------------------------------------- card

def _sources_md(spec, keys) -> list[str]:
    out = []
    for k in keys:
        s = spec.SOURCES[k]
        out.append(f"- **{s['name']['en']} · {s['name']['zh']}**: <{s['url']}>  \n"
                   f"  Terms: {s['terms']['en']} ([checked {s['checked']}]({s['terms_url']}))  \n"
                   f"  条款：{s['terms']['zh']}（{s['checked']} 核实）  \n"
                   f"  Acknowledgement · 致谢：{s['ack']['en']} / {s['ack']['zh']}")
    return out


def card(spec, owner: str, tables: dict[str, pd.DataFrame], commit: str) -> str:
    repo = f"{owner}/{spec.REPO}"
    pub = published(spec)
    total = sum(len(tables[t['name']]) for t in pub)
    tags = ["astronomy", "zero-assumption", "astrolab"] + list(getattr(spec, "TAGS", []))
    if any(licence_notes(spec, t) for t in pub):
        # Some tables carry their own licence note: say so in the metadata instead of claiming CC BY for all.
        lic = ["license: other", f"license_name: {LICENSE}-with-exceptions",
               f"license_link: https://huggingface.co/datasets/{repo}#licence-and-acknowledgements--许可与致谢"]
    else:
        lic = [f"license: {LICENSE}"]
    y = ["---"] + lic + [f"pretty_name: \"{spec.TITLE['en']}\"", "language:", "- en", "- zh",
         "tags:"] + [f"- {t}" for t in tags] + ["size_categories:", f"- {_size_category(total)}", "configs:"]
    for t in pub:
        y += [f"- config_name: {t['name']}", "  data_files:", f"  - split: train",
              f"    path: data/{t['name']}.parquet"]
    y.append("---")
    L = y + ["", f"# {spec.TITLE['en']} · {spec.TITLE['zh']}", "", spec.SUMMARY["en"], "", spec.SUMMARY["zh"], "",
             "Every table below was computed by the study's own code from public data; this card says where each came from, "
             "how we processed it, and what every column means. The raw upstream files are not redistributed here: "
             "`provenance.csv` lists every request the study made, with its sha256, so you can fetch and check them yourself.",
             "",
             "下面每张表都由研究自己的代码从公开数据算出；本卡片说明每张表的来源、我们怎样处理，以及每一列的含义。"
             "上游原始文件不在这里再分发：`provenance.csv` 列出研究发出的每个请求及其 sha256，你可以自己取回并核对。",
             "",
             "These tables are value-added products of this study, not the original data products of the missions and archives they come from.",
             "",
             "这些表是本研究的增值产品（value-added product），不是所依据的任务与档案馆的原始数据产品。",
             "",
             f"Study code and article · 研究代码与文章：<https://github.com/sudoghut/astrolab/tree/main/studies/{spec.STUDY_DIR.name}> · "
             f"<https://github.com/sudoghut/astrolab/wiki/{spec.WIKI}>  ",
             f"Generated from commit · 生成自提交 `{commit}`.", "",
             "## Tables · 数据表", "",
             _md_table(["config", "rows · 行", "columns · 列", "what it is", "内容"],
                       [[f"`{t['name']}`", len(tables[t['name']]), len(t["columns"]), t["title"]["en"], t["title"]["zh"]]
                        for t in pub]),
             "", "```python",
             "from datasets import load_dataset",
             f"ds = load_dataset(\"{repo}\", \"{pub[0]['name']}\", split=\"train\")",
             "df = ds.to_pandas()",
             "# or, without the datasets library · 或者不用 datasets 库：",
             "import pandas as pd",
             f"df = pd.read_csv(\"https://huggingface.co/datasets/{repo}/resolve/main/data/{pub[0]['name']}.csv\")",
             "```", ""]
    for t in spec.TABLES:
        df = tables[t["name"]]
        prof = profile(df, t["columns"])
        hold = held_reasons(spec, t)
        L += [f"## `{t['name']}` · {t['title']['en']} · {t['title']['zh']}", "",
              t["summary"]["en"], "", t["summary"]["zh"], "",
              f"Used in the article · 文章中用于：{t['used_in']['en']} · {t['used_in']['zh']}. " +
              (f"Rows · 行数：{len(df)}. Files · 文件：`data/{t['name']}.parquet`, `data/{t['name']}.csv`." if not hold else
               f"Rows · 行数：{len(df)}. **Held back · 暂不公开**：" + " ".join(f"{h['en']} {h['zh']}" for h in hold)), "",
              "### Source · 来源", ""] + _sources_md(spec, t["sources"]) + (
              ["", "**Licence of this table · 本表的许可**：" + " ".join(f"{n['en']} {n['zh']}" for n in licence_notes(spec, t))]
              if licence_notes(spec, t) else []) + [
              "", "### Preprocessing · 预处理", ""]
        L += [f"{i}. {s['en']}" for i, s in enumerate(t["preprocessing"], 1)] + ["", LIST_BREAK, ""]
        L += [f"{i}. {s['zh']}" for i, s in enumerate(t["preprocessing"], 1)] + [""]
        L += ["### Columns · 字段", "",
              _md_table(["column · 列", "type · 类型", "unit · 单位", "meaning", "含义"],
                        [[f"`{c[0]}`", c[1], c[2], c[3]["en"], c[3]["zh"]] for c in t["columns"]]), "",
              ]
        if hold:
            if t.get("questions"):
                L += ["### Try it · 动手试试", ""] + [f"- {q['en']}  \n  {q['zh']}" for q in t["questions"]] + [""]
            continue
        L += ["### Overview · 概况", "",
              _md_table(["column · 列", "non-null · 非空", "missing · 缺失", "min", "median · 中位", "mean · 平均", "max",
                         "values · 取值"],
                        [[f"`{p['name']}`", p["count"], p["missing"], p.get("min", ""), p.get("median", ""), p.get("mean", ""),
                          p.get("max", ""), p.get("top", "")] for p in prof]), "",
              "### Preview · 预览", "",
              _md_table([f"`{c}`" for c in df.columns], df.head(PREVIEW_ROWS).values.tolist()), ""]
        if t.get("questions"):
            L += ["### Try it · 动手试试", ""] + [f"- {q['en']}  \n  {q['zh']}" for q in t["questions"]] + [""]
    L += ["## Licence and acknowledgements · 许可与致谢", "",
          "The tables are released under CC BY 4.0. Please also acknowledge the upstream sources as each one asks (listed under each table).",
          "", "数据表以 CC BY 4.0 发布。请同时按各上游来源的要求致谢（见每张表的来源一节）。", ""] + (
          ["**Exceptions · 例外**：" + "; ".join(f"`{t['name']}`" for t in pub if licence_notes(spec, t)) +
           " are not under CC BY 4.0; see the licence note in each table's section. · 这些表不以 CC BY 4.0 发布，见各表一节中的许可说明。", ""]
          if any(licence_notes(spec, t) for t in pub) else []) + ["",
          "## Citation · 引用", "", "```bibtex", spec.CITATION.strip(), "```", ""]
    return _prose(spec, "\n".join(L))


# ---------------------------------------------------------------- wiki block

def wiki_block(spec, owner: str, tables: dict[str, pd.DataFrame]) -> str:
    url = f"https://huggingface.co/datasets/{owner}/{spec.REPO}"
    L = [BEGIN, "",
         f"The tables this chapter computed are published as an open dataset: **[{owner}/{spec.REPO}]({url})**. "
         "Each can be previewed and downloaded there (Parquet and CSV), with the same description as below. "
         "The raw upstream files are not redistributed; the dataset's `provenance.csv` lists every request with its sha256.",
         "",
         f"本章算出的表公开为一个数据集：**[{owner}/{spec.REPO}]({url})**。每张表都可以在那里预览和下载（Parquet 与 CSV），"
         "说明与下面相同。上游原始文件不再分发；数据集中的 `provenance.csv` 列出每个请求及其 sha256。", ""]
    for t in spec.TABLES:
        df = tables[t["name"]]
        prof = {p["name"]: p for p in profile(df, t["columns"])}
        hold = held_reasons(spec, t)
        note_en = " Not in the published dataset yet: " + " ".join(h["en"] for h in hold) if hold else ""
        note_zh = "暂未放入公开的数据集：" + "".join(h["zh"] for h in hold) if hold else ""
        for n in licence_notes(spec, t):
            note_en += " Licence: " + n["en"]
            note_zh += "许可：" + n["zh"]
        L += [f"### `{t['name']}` · {t['title']['en']} · {t['title']['zh']}", "",
              f"{t['summary']['en']} Used in {t['used_in']['en']}; {len(df)} rows.{note_en}", "",
              f"{t['summary']['zh']}用于{t['used_in']['zh']}；共 {len(df)} 行。{note_zh}", "",
              "**Source · 来源.** " + "; ".join(f"[{spec.SOURCES[k]['name']['en']}]({spec.SOURCES[k]['url']})"
                                                for k in t["sources"]) + " · " +
              "；".join(spec.SOURCES[k]["name"]["zh"] for k in t["sources"]), "",
              "<details><summary><b>Preprocessing · 预处理</b></summary>", ""]
        L += [f"{i}. {s['en']}" for i, s in enumerate(t["preprocessing"], 1)] + ["", LIST_BREAK, ""]
        L += [f"{i}. {s['zh']}" for i, s in enumerate(t["preprocessing"], 1)] + ["", "</details>", "",
              "<details><summary><b>Columns · 字段</b></summary>", ""]
        L += [_md_table(["column · 列", "unit · 单位", "meaning", "含义", "range or values · 范围或取值"],
                        [[f"`{c[0]}`", c[2], c[3]["en"], c[3]["zh"], _overview(prof[c[0]])] for c in t["columns"]]),
              "", "</details>", ""]
    L.append(END)
    return _prose(spec, "\n".join(L))


# Reproduce-and-explore blocks (user decision 2026-12-26): the data are woven into the article. Each step of
# the argument that uses the data cites the tables it uses, says how to recompute its numbers from them, and
# what to change to test the conclusion. The study's spec lists them in USES:
#     {"id", "tables": {table: [columns used]}, "reproduce": [{"en", "zh"}, ...], "explore": [{"en", "zh"}, ...]}
# In the article write  <!-- data: <id> -->  and  <!-- /data -->  on the next line; --wiki fills the block.
INLINE_RE = re.compile(r"<!-- data: ([a-z0-9_-]+) -->\n(.*?)<!-- /data -->", re.S)


def uses(spec) -> list[dict]:
    return list(getattr(spec, "USES", []))


def use_block(spec, owner: str, u: dict, tables: dict[str, pd.DataFrame]) -> str:
    url = f"https://huggingface.co/datasets/{owner}/{spec.REPO}"
    byname = {t["name"]: t for t in spec.TABLES}
    cites = []
    for name, cols in u["tables"].items():
        used = ", ".join(f"`{c}`" for c in cols)
        if held_reasons(spec, byname[name]):
            cites.append(f"`{name}` ({len(tables[name])} rows · 行; not yet published · 暂未公开): {used}")
        else:
            cites.append(f"[`{name}`]({url}/viewer/{name}/train) ({len(tables[name])} rows · 行; "
                         f"[CSV]({url}/resolve/main/data/{name}.csv)): {used}")
    L = ["**Data · 数据.** " + "; ".join(cites) + ".", "",
         "<details><summary><b>Reproduce and explore · 复现与探索</b></summary>", "",
         "*Reproduce · 复现*", ""]
    L += [f"{i}. {s['en']}<br>{s['zh']}" for i, s in enumerate(u["reproduce"], 1)]
    L += ["", "*Explore · 探索*", ""]
    L += [f"- {s['en']}<br>{s['zh']}" for s in u["explore"]]
    L += ["", "</details>", ""]
    return _prose(spec, "\n".join(L))


def inline_problems(spec, text: str) -> list[str]:
    """Every use is placed in the body once, its tables and columns exist, and every published table is used."""
    body = text.split(BEGIN, 1)[0]
    byname = {t["name"]: t for t in spec.TABLES}
    byid = {u["id"]: u for u in uses(spec)}
    errs, placed, cited = [], [], set()
    for u in uses(spec):
        if not u.get("reproduce") or not u.get("explore"):
            errs.append(f"use {u['id']}: needs reproduce and explore steps")
        for name, cols in u["tables"].items():
            if name not in byname:
                errs.append(f"use {u['id']}: unknown table {name!r}")
                continue
            cited.add(name)
            have = {c[0] for c in byname[name]["columns"]}
            errs += [f"use {u['id']}: {name} has no column {c!r}" for c in cols if c not in have]
            if not cols:
                errs.append(f"use {u['id']}: no columns named for {name}")
        for s in u.get("reproduce", []) + u.get("explore", []):
            if not (s.get("en") and s.get("zh")):
                errs.append(f"use {u['id']}: a step lacks en or zh")
    for m in INLINE_RE.finditer(body):
        if m.group(1) not in byid:
            errs.append(f"data marker names an unknown use {m.group(1)!r}")
        placed.append(m.group(1))
    errs += [f"use {i} is not placed in the article body (<!-- data: {i} -->)" for i in byid if i not in placed]
    errs += [f"use {i} is placed more than once" for i in set(placed) if placed.count(i) > 1]
    errs += [f"table {t['name']} is used by no step of the article" for t in published(spec) if t["name"] not in cited]
    return errs


def _fill_inline(spec, owner: str, tables, text: str) -> str:
    byid = {u["id"]: u for u in uses(spec)}

    def rep(m):
        u = byid.get(m.group(1))
        if u is None:
            return m.group(0)
        return f"<!-- data: {u['id']} -->\n{use_block(spec, owner, u, tables)}<!-- /data -->"
    pre, sep, post = text.partition(BEGIN)
    return INLINE_RE.sub(rep, pre) + sep + post


def sync_wiki(spec, owner: str, tables, check: bool = False) -> bool:
    """Write (or, with check, compare) the Data block between the markers and the inline data lines in
    the body. Returns True if in sync."""
    path = ROOT / "docs" / "wiki" / f"{spec.WIKI}.md"
    text = path.read_text(encoding="utf-8")
    if BEGIN not in text or END not in text:
        raise SystemExit(f"{path.name}: add the markers {BEGIN} and {END} where the Data section goes")
    pre, rest = text.split(BEGIN, 1)
    _, post = rest.split(END, 1)
    new = _fill_inline(spec, owner, tables, pre + wiki_block(spec, owner, tables) + post)
    if check:
        return new == text
    path.write_text(new, encoding="utf-8")
    return True


# ---------------------------------------------------------------- driver

def build(study: str, owner: str, out: Path | None = None) -> tuple[Path, object, dict]:
    spec = load_spec(study)
    errs = validate(spec)
    if errs:
        raise SystemExit("dataset spec incomplete:\n  " + "\n  ".join(errs))
    out = out or config.cache_dir() / "hf" / spec.REPO
    (out / "data").mkdir(parents=True, exist_ok=True)
    for old in (out / "data").iterdir():
        old.unlink()
    tables = {}
    for t in spec.TABLES:
        df = build_table(spec, t)
        tables[t["name"]] = df
        if held_reasons(spec, t):
            continue
        df.to_parquet(out / "data" / f"{t['name']}.parquet", index=False)
        df.to_csv(out / "data" / f"{t['name']}.csv", index=False, quoting=csv.QUOTE_MINIMAL)
    prov = json.loads((spec.STUDY_DIR / "results" / "provenance.json").read_text())
    pd.DataFrame([{k: i.get(k) for k in ("label", "source", "request", "retrieved_at", "bytes", "sha256")}
                  for i in prov.get("inputs", [])]).to_csv(out / "provenance.csv", index=False)
    (out / "README.md").write_text(card(spec, owner, tables, _git_commit()), encoding="utf-8")
    return out, spec, tables


def publish(out: Path, spec, owner: str) -> str:
    from huggingface_hub import HfApi  # optional dependency, only needed to publish
    api = HfApi()
    repo = f"{owner}/{spec.REPO}"
    api.create_repo(repo, repo_type="dataset", exist_ok=True)
    api.upload_folder(folder_path=str(out), repo_id=repo, repo_type="dataset",
                      commit_message=f"astrolab {spec.STUDY_DIR.name} at {_git_commit()}")
    return f"https://huggingface.co/datasets/{repo}"


def main(args) -> None:
    args.owner = args.owner or OWNER
    if not args.owner:
        raise SystemExit("no Hugging Face owner: pass --owner or set datasets.OWNER")
    out, spec, tables = build(args.study, args.owner, Path(args.out) if args.out else None)
    print(f"built {len(tables)} tables in {out}")
    for n, df in tables.items():
        print(f"  {n}: {len(df)} rows x {df.shape[1]} columns")
    if args.wiki:
        sync_wiki(spec, args.owner, tables)
        print(f"wrote the Data block in docs/wiki/{spec.WIKI}.md")
    if args.publish:
        print("published:", publish(out, spec, args.owner))
