"""Certainty ledger of the zero-assumption series (design plan 030; framework study Z00).

Two kinds of files are checked here, both small JSON/YAML documents:

* the framework (``studies/013-z00-zero-assumption-framework/framework.yaml``): admission classes,
  the certainty criterion, knowledge blocks and the syllabus (parts and units with prerequisites);
* the ledger of each series study (``studies/<id>/results/ledger.json``), written by its run.py.

Every ledger entry records its inputs with their admission class. The class of an entry is the
weakest class among its inputs (``M < O < L < E < H``); a ``DER`` input inherits the class of the
entry it cites. An entry may be ``certain`` only if its class is M, O or L. One-way rule (framework
v2, per entry): a ``dialogue_verdict`` entry (in a unit's dialogue layer or a zdNN study) may cite
any entry; no other entry may cite a dialogue entry.

Functions return lists of problems (empty = valid); nothing here fetches data.
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

import yaml

from . import config

CLASSES = ("M", "O", "L", "E", "H")          # admission classes, weakest last
CERTAIN_CLASSES = ("M", "O", "L")
INPUT_CLASSES = CLASSES + ("DER",)
KINDS = ("certain", "frontier", "in_resolution", "dialogue_verdict")
FRONTIERS = ("measurement", "inference")
ROUTES = ("derive", "measure", "eliminate")
VERDICTS = ("proved", "refuted", "extended", "beyond_frontier")
TRACKS = ("framework", "main", "dialogue")
MAX_NEW_BLOCKS = 2

ID_RE = re.compile(r"^(z\d\d|zd\d\d)\.[a-z][a-z0-9_]*$")
UNIT_RE = re.compile(r"^Z\d\d$")
BLOCK_RE = re.compile(r"^K\d\d$")
SERIES_DIR_RE = re.compile(r"^\d{3}-(z\d\d|zd\d\d)-")
LEAN_PATH_RE = re.compile(r"^ledger/[A-Z][A-Za-z0-9]*\.lean$")

FRAMEWORK_DIR = "013-z00-zero-assumption-framework"


def rank(cls: str) -> int:
    return CLASSES.index(cls)


def weakest(classes: list[str]) -> str:
    """Weakest admission class of a list (M if the list is empty: pure mathematics)."""
    return max(classes, key=rank) if classes else "M"


def series_code(study_dir_name: str) -> str | None:
    """'014-z11-sky-geometry-and-time' -> 'z11'; None for studies outside the series."""
    m = SERIES_DIR_RE.match(study_dir_name)
    return m.group(1) if m else None


# ---------------------------------------------------------------- framework

def load_framework(path: Path | str | None = None) -> dict[str, Any]:
    path = Path(path) if path else config.STUDIES / FRAMEWORK_DIR / "framework.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def framework_errors(fw: dict[str, Any]) -> list[str]:
    """Structural checks of the framework: classes, criterion, blocks, syllabus DAG."""
    errs: list[str] = []
    if not isinstance(fw.get("version"), str) or not fw["version"]:
        errs.append("framework: version missing")
    codes = [c.get("code") for c in fw.get("classes") or []]
    if tuple(codes) != CLASSES:
        errs.append(f"framework: classes must be {CLASSES} in this order, got {codes}")
    crit = fw.get("criterion") or {}
    k = crit.get("k")
    if isinstance(k, bool) or not isinstance(k, (int, float)) or k <= 0:
        errs.append("framework: criterion.k must be a positive number")

    blocks = fw.get("knowledge_blocks") or []
    units = fw.get("units") or []
    unit_codes = [u.get("code") for u in units]
    if len(set(unit_codes)) != len(unit_codes):
        errs.append("framework: duplicate unit codes")
    bad_units = [c for c in unit_codes if not (isinstance(c, str) and UNIT_RE.match(c))]
    if bad_units:
        errs.append(f"framework: unit codes must look like Z11: {bad_units}")
    parts = {p.get("n") for p in fw.get("parts") or []}
    unit_by = {u.get("code"): u for u in units}

    block_ids = [b.get("id") for b in blocks]
    if len(set(block_ids)) != len(block_ids):
        errs.append("framework: duplicate knowledge block ids")
    for b in blocks:
        bid = b.get("id")
        if not (isinstance(bid, str) and BLOCK_RE.match(bid)):
            errs.append(f"framework: block id must look like K01: {bid!r}")
            continue
        cls = b.get("classes") or []
        if not cls or any(c not in CLASSES for c in cls):
            errs.append(f"framework: block {bid}: classes must be a non-empty list from {CLASSES}")
        if b.get("unit") not in unit_by:
            errs.append(f"framework: block {bid} enters at unknown unit {b.get('unit')!r}")
        for f in ("name", "name_zh", "evidence", "evidence_zh"):
            if not isinstance(b.get(f), str) or not b[f].strip():
                errs.append(f"framework: block {bid}: {f} missing")
        if b.get("marker") not in ("V", "U"):
            errs.append(f"framework: block {bid}: marker must be V or U")
        if b.get("marker") == "V" and not b.get("sources"):
            errs.append(f"framework: block {bid}: [V] needs sources")

    introduced: dict[str, list[str]] = {}
    for b in blocks:
        introduced.setdefault(b.get("unit"), []).append(b.get("id"))
    for u in units:
        code = u.get("code")
        if code != "Z00" and u.get("part") not in parts:
            errs.append(f"framework: unit {code}: unknown part {u.get('part')!r}")
        if code != "Z00" and str(code)[1:2] != str(u.get("part")):
            errs.append(f"framework: unit {code}: code does not start with its part number {u.get('part')}")
        for f in ("title", "title_zh"):
            if not isinstance(u.get(f), str) or not u[f].strip():
                errs.append(f"framework: unit {code}: {f} missing")
        new = u.get("blocks") or []
        if sorted(new) != sorted(introduced.get(code, [])):
            errs.append(f"framework: unit {code}: blocks {new} differ from the blocks entering there "
                        f"{introduced.get(code, [])}")
        if len(new) > MAX_NEW_BLOCKS:
            errs.append(f"framework: unit {code} introduces {len(new)} blocks (at most {MAX_NEW_BLOCKS})")
        for p in u.get("prereq") or []:
            if p not in unit_by:
                errs.append(f"framework: unit {code}: unknown prerequisite {p}")
        if u.get("status") not in ("planned", "active", "done", "paused", "dropped"):
            errs.append(f"framework: unit {code}: status must be planned/active/done/paused/dropped")

    # prerequisites form a DAG
    state: dict[str, int] = {}

    def visit(c: str, stack: list[str]) -> None:
        if state.get(c) == 2 or c not in unit_by:
            return
        if state.get(c) == 1:
            errs.append(f"framework: prerequisite cycle {' -> '.join(stack + [c])}")
            return
        state[c] = 1
        for p in unit_by[c].get("prereq") or []:
            visit(p, stack + [c])
        state[c] = 2

    for c in unit_by:
        visit(c, [])
    return sorted(set(errs))


def prerequisite_closure(fw: dict[str, Any], unit: str) -> set[str]:
    """The unit itself and every unit it depends on, directly or not."""
    by = {u["code"]: u for u in fw.get("units") or []}
    seen: set[str] = set()
    todo = [unit]
    while todo:
        c = todo.pop()
        if c in seen or c not in by:
            continue
        seen.add(c)
        todo.extend(by[c].get("prereq") or [])
    return seen


# ---------------------------------------------------------------- ledgers

def load_ledgers(studies_dir: Path | None = None) -> dict[str, dict[str, Any]]:
    """Ledgers of all series studies that have produced results/ledger.json, keyed by folder name."""
    studies_dir = studies_dir or config.STUDIES
    out = {}
    for d in sorted(studies_dir.iterdir()):
        if d.is_dir() and series_code(d.name) and (d / "results" / "ledger.json").exists():
            out[d.name] = json.loads((d / "results" / "ledger.json").read_text(encoding="utf-8"))
    return out


def _entries(ledgers: dict[str, dict[str, Any]]):
    for folder, led in ledgers.items():
        for e in led.get("entries") or []:
            yield folder, e


def entry_classes(ledgers: dict[str, dict[str, Any]]) -> tuple[dict[str, str], list[str]]:
    """Class of every entry (weakest input, DER resolved through the cited entry), plus problems
    (unknown references, cycles)."""
    by_id = {e.get("id"): e for _, e in _entries(ledgers)}
    cls: dict[str, str] = {}
    errs: list[str] = []
    state: dict[str, int] = {}

    def resolve(eid: str, stack: list[str]) -> str:
        if eid in cls:
            return cls[eid]
        if state.get(eid) == 1:
            errs.append(f"ledger: DER cycle {' -> '.join(stack + [eid])}")
            return "H"
        state[eid] = 1
        got = []
        for inp in by_id[eid].get("inputs") or []:
            c = inp.get("class")
            if c == "DER":
                ref = inp.get("ref")
                if ref not in by_id:
                    errs.append(f"ledger: {eid}: DER cites unknown entry {ref!r}")
                    got.append("H")
                else:
                    got.append(resolve(ref, stack + [eid]))
            elif c in CLASSES:
                got.append(c)
        state[eid] = 2
        cls[eid] = weakest(got)
        return cls[eid]

    for eid in by_id:
        resolve(eid, [])
    return cls, sorted(set(errs))


def ledger_errors(ledgers: dict[str, dict[str, Any]], fw: dict[str, Any]) -> list[str]:
    """All checks of the series ledgers against each other and against the framework."""
    errs: list[str] = []
    blocks = {b.get("id"): b for b in fw.get("knowledge_blocks") or []}
    ids: dict[str, str] = {}
    for folder, led in ledgers.items():
        code = series_code(folder)
        track = led.get("track")
        if track not in TRACKS:
            errs.append(f"{folder}: track must be one of {TRACKS}")
        if code and code.startswith("zd") != (track == "dialogue"):
            errs.append(f"{folder}: zdNN studies (and only they) have track dialogue")
        if code and (code == "z00") != (track == "framework"):
            errs.append(f"{folder}: Z00 (and only Z00) has track framework")
        if led.get("framework_version") != fw.get("version"):
            errs.append(f"{folder}: framework_version {led.get('framework_version')!r} is not the current "
                        f"{fw.get('version')!r} (rerun the study or record why it stays on the older version)")
        for e in led.get("entries") or []:
            eid = e.get("id")
            where = f"{folder}: {eid}"
            if not (isinstance(eid, str) and ID_RE.match(eid)):
                errs.append(f"{folder}: entry id {eid!r} must look like z11.name or zd01.name")
                continue
            if code and not eid.startswith(code + "."):
                errs.append(f"{where}: id must start with this study's code {code}.")
            if eid in ids:
                errs.append(f"{where}: duplicate id (also in {ids[eid]})")
            ids[eid] = folder
            for f in ("statement", "statement_zh"):
                if not isinstance(e.get(f), str) or not e[f].strip():
                    errs.append(f"{where}: {f} missing")
            if e.get("statement_zh") and not re.search(r"[一-鿿]", e["statement_zh"]):
                errs.append(f"{where}: statement_zh has no Chinese")
            kind = e.get("kind")
            if kind not in KINDS:
                errs.append(f"{where}: kind must be one of {KINDS}")
            # Framework v2: main-line units hold their own dialogue layer, so dialogue_verdict entries may
            # sit in main studies; dialogue studies hold nothing else, and Z00 holds none.
            if track == "dialogue" and kind != "dialogue_verdict":
                errs.append(f"{where}: every entry of a dialogue study is a dialogue_verdict")
            if track == "framework" and kind == "dialogue_verdict":
                errs.append(f"{where}: Z00 holds no dialogue_verdict entries")
            inputs = e.get("inputs") or []
            if not inputs:
                errs.append(f"{where}: no inputs")
            for inp in inputs:
                c = inp.get("class")
                if c not in INPUT_CLASSES:
                    errs.append(f"{where}: input class {c!r} not in {INPUT_CLASSES}")
                if c == "DER" and not isinstance(inp.get("ref"), str):
                    errs.append(f"{where}: DER input needs ref")
                if c != "DER" and not (isinstance(inp.get("what"), str) and inp["what"].strip()):
                    errs.append(f"{where}: {c} input needs what")
                if c in ("O", "L") and not inp.get("source"):
                    errs.append(f"{where}: {c} input needs a source")
                if c == "L":
                    b = inp.get("block")
                    if b not in blocks:
                        errs.append(f"{where}: L input must cite a knowledge block of the framework, got {b!r}")
                    elif "L" not in (blocks[b].get("classes") or []):
                        errs.append(f"{where}: block {b} is not an L block")
                    elif (code and code.startswith("z") and not code.startswith("zd") and code != "z00"
                          and kind != "dialogue_verdict"):
                        unit = "Z" + code[1:]
                        if blocks[b].get("unit") not in prerequisite_closure(fw, unit):
                            errs.append(f"{where}: block {b} enters at {blocks[b].get('unit')}, which is not "
                                        f"{unit} or one of its prerequisites")
            if kind in ("certain",) and not e.get("lean"):
                errs.append(f"{where}: certain entries need a Lean module (lean: ledger/<Name>.lean)")
            if e.get("lean") is not None and not (isinstance(e["lean"], str) and LEAN_PATH_RE.match(e["lean"])):
                errs.append(f"{where}: lean must look like ledger/<CamelCase>.lean, got {e.get('lean')!r}")
            if kind == "frontier" and e.get("frontier") == "measurement" and e.get("lean"):
                errs.append(f"{where}: measurement-frontier entries carry no Lean module (with only M/O/L "
                            "premises certain_insufficient cannot hold; the frontier is numerical)")
            if kind == "frontier":
                if e.get("frontier") not in FRONTIERS:
                    errs.append(f"{where}: frontier entries need frontier: {FRONTIERS}")
                if not (isinstance(e.get("needs"), str) and e["needs"].strip()):
                    errs.append(f"{where}: frontier entries need 'needs' (what would resolve it)")
                if not re.search(r"[一-鿿]", e.get("needs_zh") or ""):
                    errs.append(f"{where}: frontier entries need needs_zh (in Chinese)")
            if kind == "in_resolution":
                r = e.get("resolution") or {}
                if r.get("route") not in ROUTES:
                    errs.append(f"{where}: in_resolution needs resolution.route in {ROUTES}")
            if kind == "dialogue_verdict":
                if e.get("verdict") not in VERDICTS:
                    errs.append(f"{where}: verdict must be one of {VERDICTS}")
                if not e.get("claim"):
                    errs.append(f"{where}: dialogue verdict needs the claim (with its source)")

    all_entries = {e.get("id"): (f, e) for f, e in _entries(ledgers)}
    cls, cerrs = entry_classes(ledgers)
    errs += cerrs
    for eid, (folder, e) in all_entries.items():
        if eid not in cls:
            continue
        kind = e.get("kind")
        if kind == "certain" and cls[eid] not in CERTAIN_CLASSES:
            errs.append(f"{folder}: {eid}: marked certain but its class is {cls[eid]} (an E/H input on the chain)")
        if kind == "frontier" and e.get("frontier") == "inference" and cls[eid] in CERTAIN_CLASSES:
            errs.append(f"{folder}: {eid}: inference frontier without any E/H input on its chain")
        if kind == "frontier" and e.get("frontier") == "measurement" and cls[eid] not in CERTAIN_CLASSES:
            errs.append(f"{folder}: {eid}: measurement frontier with an E/H input on its chain (that is an "
                        "inference frontier)")
        if e.get("class") is not None and e.get("class") != cls[eid]:
            errs.append(f"{folder}: {eid}: recorded class {e.get('class')} but the chain gives {cls[eid]}")
        for inp in e.get("inputs") or []:
            if inp.get("class") != "DER" or inp.get("ref") not in all_entries:
                continue
            ref_folder, ref = all_entries[inp["ref"]]
            # One-way rule (framework v2, entry level): only dialogue entries may cite dialogue entries,
            # wherever they sit; certain, frontier and in_resolution entries never rest on a dialogue.
            if kind != "dialogue_verdict" and (ref.get("kind") == "dialogue_verdict"
                                               or ledgers[ref_folder].get("track") == "dialogue"):
                errs.append(f"{folder}: {eid}: a {kind} entry may not cite dialogue entry {inp['ref']} "
                            "(one-way rule)")
            if kind == "certain" and ref.get("kind") != "certain":
                errs.append(f"{folder}: {eid}: certain entry cites {inp['ref']}, which is not certain")
    return sorted(set(errs))


def aggregate(ledgers: dict[str, dict[str, Any]], fw: dict[str, Any]) -> dict[str, Any]:
    """The series-wide ledger Z00 publishes: every entry with its computed class, plus the frontier."""
    cls, _ = entry_classes(ledgers)
    by_id = {e.get("id"): e for _, e in _entries(ledgers)}

    def assumptions(eid: str, seen: set[str]) -> list[str]:
        """E/H inputs along the whole DER chain, nearest first."""
        if eid in seen or eid not in by_id:
            return []
        seen.add(eid)
        out = []
        for i in by_id[eid].get("inputs") or []:
            if i.get("class") in ("E", "H"):
                out.append(i.get("what"))
            elif i.get("class") == "DER":
                out += [a for a in assumptions(i.get("ref"), seen) if a not in out]
        return out

    entries, frontier = [], []
    for folder, e in _entries(ledgers):
        row = {"study": folder, "track": ledgers[folder].get("track"), "class": cls.get(e.get("id")),
               **{k: e.get(k) for k in ("id", "kind", "statement", "statement_zh", "frontier", "needs",
                                         "needs_zh", "verdict", "lean")}}
        row["inputs"] = e.get("inputs") or []
        entries.append(row)
        if e.get("kind") in ("frontier", "in_resolution"):
            frontier.append({"id": e.get("id"), "frontier": e.get("frontier"), "needs": e.get("needs"),
                             "needs_zh": e.get("needs_zh"),
                             "assumptions": assumptions(e.get("id"), set())})
    counts = {k: sum(1 for r in entries if r["kind"] == k) for k in KINDS}
    return {"framework_version": fw.get("version"), "studies": sorted(ledgers), "counts": counts,
            "entries": entries, "frontier": frontier}
