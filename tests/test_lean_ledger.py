"""Machine checks for the Lean ledger modules of the zero-assumption series (plan 030 section 10;
framework Z00, README section 4.4).

A series study keeps one Lean module per Lean-checked ledger entry in `ledger/` (namespace `Ledger`).
Order, as for paper studies (tests/test_lean_arguments.py, whose helpers are reused): 1. scan the
source before any build; 2. `lake build --wfail` on a copy outside Dropbox (the module is copied as
Ledger.lean); 3. audit with tests/lean_audit/LedgerAudit.lean (which does not import the module);
4. check the report in Python: class tags, shapes, NUM bindings, knowledge blocks, and agreement
with the study's results/ledger.json entry (verdict, classes, DER references, blocks).

Skipped when `lake` or the template's Lean toolchain is not installed (never downloads).
"""
from __future__ import annotations

import importlib.util
import json
import math
import re
import shutil
import sys
import subprocess
import tempfile
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
STUDIES = ROOT / "studies"
TEMPLATE = STUDIES / "_template_ledger" / "ledger"
AUDIT = Path(__file__).resolve().parent / "lean_audit" / "LedgerAudit.lean"
LAKE_FILES = ("lakefile.toml", "lean-toolchain")
MODULE_RE = re.compile(r"^[A-Z][A-Za-z0-9]*\.lean$")

_spec = importlib.util.spec_from_file_location("_lean_args", Path(__file__).with_name("test_lean_arguments.py"))
H = importlib.util.module_from_spec(_spec)
sys.modules["_lean_args"] = H  # dataclasses look the module up by name
_spec.loader.exec_module(H)

sys.path.insert(0, str(ROOT))
from astrolab import ledger as L  # noqa: E402

TAG_CLS = {"MATH": "math", "OBS": "obs", "LAW": "law", "DER": "der", "EXTRAP": "extrap", "HYPO": "hypo"}
CLS_LEDGER = {"math": "M", "obs": "O", "law": "L", "der": "DER", "extrap": "E", "hypo": "H"}
DOC_RE = re.compile(r"^(?P<tag>MATH|OBS|LAW|DER|EXTRAP|HYPO)(?:\[(?P<arg>[^\]\s]+)\])?(?P<rest>.*)$")


# ---------------------------------------------------------------- 1. source scan

def fixed_blocks() -> tuple[str, str]:
    code = H.normalise(H.strip_comments((TEMPLATE / "Example.lean").read_text(encoding="utf-8")))
    a = re.search(r"inductive Cls where .*? deriving DecidableEq", code)
    b = re.search(r"def Premises .*?def Certain .*?prem f v", code)
    assert a and b, "ledger template lost its fixed blocks"
    return a.group(0), b.group(0)


def scan_module(src: str) -> list[str]:
    """Problems found before building; the paper-study scan with the ledger's fixed blocks."""
    problems = []
    try:
        code = H.strip_comments(src)
    except AssertionError as e:
        return [str(e)]
    for ch in sorted({c for c in code if ord(c) > 127 and c not in H.ALLOWED_UNICODE}):
        problems.append(f"character {ch!r} (U+{ord(ch):04X}) outside comments; identifiers must be ASCII")
    for ch, what in (('"', "string literal"), ("'", "character literal or primed name"), ("«", "quoted name")):
        if ch in code:
            problems.append(f"{what} ({ch}) outside comments")
    if "@[" in code:
        problems.append("attributes (@[...]) are not allowed")
    for m in re.finditer(r"#[A-Za-z_]+", code):
        problems.append(f"command {m.group(0)} is not allowed")
    if re.search(r"\+\s*native", code):
        problems.append("decide +native is not allowed")
    for ident in re.findall(r"[A-Za-z_][A-Za-z0-9_!?]*(?:\.[A-Za-z_][A-Za-z0-9_!?]*)*", code):
        for part in ident.split("."):
            if part in H.BANNED_IDENTS:
                problems.append(f"forbidden token {part!r}")
    for m in re.finditer(r"\bset_option\s+([A-Za-z_][A-Za-z0-9_.]*)", code):
        if not (m.group(1).startswith("linter.") or m.group(1) == "maxHeartbeats"):
            problems.append(f"set_option {m.group(1)} is not allowed")
    norm = H.normalise(code)
    a, b = fixed_blocks()
    if a not in norm:
        problems.append("fixed block A (inductive Cls) differs from the template")
    if b not in norm:
        problems.append("fixed block B (Premises/Without/Certain) differs from the template")
    if not re.search(r"\bnamespace Ledger\b", norm):
        problems.append("the module must use namespace Ledger")
    return sorted(set(problems))


def modules(folder: Path) -> list[Path]:
    return sorted(p for p in folder.iterdir() if p.suffix == ".lean")


def scan_folder(folder: Path) -> list[str]:
    problems = []
    for name in LAKE_FILES:
        if not (folder / name).is_file():
            problems.append(f"ledger/ is missing {name}")
            continue
        mine = (folder / name).read_text(encoding="utf-8").replace("\r\n", "\n").strip()
        tpl = (TEMPLATE / name).read_text(encoding="utf-8").replace("\r\n", "\n").strip()
        if mine != tpl:
            problems.append(f"{name} differs from the ledger template (changing it needs the user's consent)")
    extra = sorted(p.name for p in folder.iterdir() if p.name not in LAKE_FILES and not MODULE_RE.match(p.name))
    if extra:
        problems.append(f"unexpected files in ledger/: {extra} (only lakefile.toml, lean-toolchain and "
                        "CamelCase .lean modules; build outside the project)")
    mods = [p for p in modules(folder) if MODULE_RE.match(p.name)]
    if not mods:
        problems.append("ledger/ has no .lean module")
    for p in mods:
        problems += [f"{p.name}: {x}" for x in scan_module(p.read_text(encoding="utf-8"))]
    return problems


# ---------------------------------------------------------------- 2/3. build and audit

def lean_available() -> str | None:
    return H.lean_available()


def build_and_audit(module: Path) -> str:
    with tempfile.TemporaryDirectory(prefix="astrolab-ledger-") as tmp:
        work = Path(tmp) / "ledger"
        work.mkdir()
        for name in LAKE_FILES:
            shutil.copy2(TEMPLATE / name, work / name)
        shutil.copy2(module, work / "Ledger.lean")
        shutil.copy2(AUDIT, work / "Audit.lean")
        r = subprocess.run(["lake", "build", "--wfail"], cwd=work, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=600)
        if r.returncode != 0:
            raise AssertionError(f"lake build --wfail failed:\n{r.stdout[-4000:]}\n{r.stderr[-2000:]}")
        r = subprocess.run(["lake", "env", "lean", "Audit.lean"], cwd=work, capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=600)
        return r.stdout + r.stderr


# Session-wide cache keyed by resolved path: a test that rewrites a module in place must pop its entry.
_AUDITS: dict[Path, str] = {}


def audit_text(module: Path) -> str:
    """build_and_audit, once per module per test session (DER checks read other modules' audits)."""
    key = module.resolve()
    if key not in _AUDITS:
        _AUDITS[key] = build_and_audit(module)
    return _AUDITS[key]


# ---------------------------------------------------------------- 4. report checks

def verdict_of(text: str) -> list[str]:
    return re.findall(r"^VERDICT (certain_sufficient|certain_insufficient)\s*$", text, flags=re.M)


def check_report(text: str, study_dir: Path | None, meta: dict, entry: dict | None,
                 fw: dict) -> tuple[list[str], list[str], dict]:
    """Return (problems, notes, facts) for one module; facts feed the ledger-link check."""
    rep = H.parse_report(text)
    problems = [f"audit: {e}" for e in rep.errors]
    notes: list[str] = []
    if not rep.ok:
        problems.append("audit did not finish with AUDIT_OK")
    blocks = {b.get("id"): b for b in fw.get("knowledge_blocks") or []}
    status = meta.get("status", "planned")
    facts = {"classes": set(), "der": set(), "blocks": set()}
    for p in rep.premises:
        where = f"premise {p.name}"
        m = DOC_RE.match(p.doc)
        if not m:
            problems.append(f"{where}: doc comment must start with MATH, OBS, LAW[Kxx], DER[<id>], EXTRAP or HYPO: {p.doc!r}")
            continue
        tag, arg, rest = m["tag"], m["arg"], m["rest"].strip()
        if TAG_CLS[tag] != p.prov:
            problems.append(f"{where}: doc says {tag} but cls gives .{p.prov}")
        if tag == "LAW":
            if not arg or arg not in blocks:
                problems.append(f"{where}: LAW[Kxx] must name a knowledge block of the framework, got {arg!r}")
            elif "L" not in (blocks[arg].get("classes") or []):
                problems.append(f"{where}: block {arg} is not an L block")
            else:
                facts["blocks"].add(arg)
        elif tag == "DER":
            if not arg or not L.ID_RE.match(arg):
                problems.append(f"{where}: DER[<entry id>] needs a ledger entry id such as z11.name, got {arg!r}")
            else:
                facts["der"].add(arg)
        elif arg:
            problems.append(f"{where}: only LAW and DER take a bracketed argument")
        if tag in ("OBS", "LAW", "EXTRAP", "HYPO") and not re.sub(H.NUM_RE, "", rest).strip():
            problems.append(f"{where}: {tag} needs a source or description after the tag")
        if tag == "OBS" and not p.literal:
            problems.append(f"{where}: OBS must be a literal (atom, negated atom or comparison), got head {p.head}")
        if p.head == "and":
            problems.append(f"{where}: split top-level conjunctions into separate premises")
        if not p.proj:
            problems.append(f"{where}: body mentions no Vocab field")
        if p.forbidden not in ("[]", ""):
            problems.append(f"{where}: helper or foreign constants in prem: {p.forbidden}")
        if p.prov in CLS_LEDGER and p.prov != "math":
            facts["classes"].add(CLS_LEDGER[p.prov])
        bindings = H.NUM_RE.findall(p.doc)
        if bindings and p.num == "none":
            problems.append(f"{where}: NUM[...] bindings need the form 'field op literal'")
        if bindings and p.num != "none":
            lean_op, lean_val = p.num.split(":")
            for path, key, op, val in bindings:
                v = float(val)
                if op != lean_op or not any(math.isclose(v, int(lean_val) / 10 ** k, rel_tol=1e-9, abs_tol=1e-12)
                                            for k in range(10)):
                    problems.append(f"{where}: binding {op} {val} does not match the Lean threshold {lean_op} {lean_val}")
                if study_dir is None:
                    continue
                f = study_dir / path
                if not f.exists():
                    if status in ("reproduced", "concluded", "active"):
                        problems.append(f"{where}: {path} missing but the study is {status}")
                    else:
                        notes.append(f"{where}: {path} not produced yet; binding not checked")
                    continue
                try:
                    x = H._json_get(json.loads(f.read_text(encoding="utf-8")), key)
                except KeyError:
                    problems.append(f"{where}: key {key} missing in {path}")
                    continue
                if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
                    problems.append(f"{where}: {path}:{key} is not a finite number")
                elif not H._compare(float(x), op, v):
                    problems.append(f"{where}: {path}:{key} = {x} fails {op} {val}")
    c = rep.conclusion
    if not c:
        problems.append("audit printed no CONCLUSION line")
    else:
        if c.get("forbidden") not in ("[]", ""):
            problems.append(f"Conclusion uses helper or foreign constants: {c.get('forbidden')}")
        if c.get("proj") != "true":
            problems.append("Conclusion mentions no Vocab field")
        if not c.get("doc", "").strip():
            problems.append("Conclusion needs a doc comment stating the entry")
    verdicts = verdict_of(text)
    if len(verdicts) != 1:
        problems.append(f"expected one VERDICT line, got {verdicts}")
    facts["verdict"] = verdicts[0] if len(verdicts) == 1 else None
    if entry is not None:
        problems += link_problems(entry, facts)
    return problems, notes, facts


def link_problems(entry: dict, facts: dict) -> list[str]:
    """The Lean module and its ledger entry must say the same thing."""
    out = []
    eid = entry.get("id")
    want = "certain_sufficient" if entry.get("kind") == "certain" else "certain_insufficient"
    if facts.get("verdict") and facts["verdict"] != want:
        out.append(f"{eid}: Lean proves {facts['verdict']} but the ledger entry is {entry.get('kind')}")
    inputs = entry.get("inputs") or []
    e_classes = {i.get("class") for i in inputs} - {"M"}
    if facts["classes"] != e_classes:
        out.append(f"{eid}: Lean premise classes {sorted(facts['classes'])} differ from the entry's inputs {sorted(e_classes)} (M excluded)")
    e_der = {i.get("ref") for i in inputs if i.get("class") == "DER"}
    if facts["der"] != e_der:
        out.append(f"{eid}: Lean DER references {sorted(facts['der'])} differ from the entry's {sorted(e_der)}")
    e_blocks = {i.get("block") for i in inputs if i.get("class") == "L"}
    if facts["blocks"] != e_blocks:
        out.append(f"{eid}: Lean LAW blocks {sorted(facts['blocks'])} differ from the entry's {sorted(e_blocks)}")
    return out


def check_module(module: Path, study_dir: Path | None, meta: dict, entry: dict | None, fw: dict) -> list[str]:
    problems = scan_folder(module.parent) if study_dir is None else []
    problems += [f"{module.name}: {x}" for x in scan_module(module.read_text(encoding="utf-8"))]
    if problems:
        return problems
    text = audit_text(module)
    problems, notes, _ = check_report(text, study_dir, meta, entry, fw)
    for n in notes:
        print(f"[{module.name}] note: {n}")
    if not H.parse_report(text).premises:
        problems.append(f"audit output:\n{text[-3000:]}")
    return problems


# ---------------------------------------------------------------- tests

def _series_with_ledger():
    return [d for d in sorted(STUDIES.iterdir())
            if d.is_dir() and L.series_code(d.name) and (d / "ledger").is_dir()]


def _meta(d: Path) -> dict:
    return yaml.safe_load((d / "study.yaml").read_text(encoding="utf-8")) or {}


def _ledger_entries(d: Path) -> list[dict]:
    f = d / "results" / "ledger.json"
    if not f.exists():
        return []
    return json.loads(f.read_text(encoding="utf-8")).get("entries") or []


def _entries(d: Path) -> dict[str, dict]:
    return {e.get("lean"): e for e in _ledger_entries(d) if e.get("lean")}


def _series_dirs():
    return [d for d in sorted(STUDIES.iterdir()) if d.is_dir() and L.series_code(d.name)
            and ((d / "ledger").is_dir() or (d / "results" / "ledger.json").exists())]


def path_problems(study_dir: Path) -> list[str]:
    """Ledger entries and Lean modules point at each other one to one (no Lean needed)."""
    problems = []
    seen: dict[str, str] = {}
    for e in _ledger_entries(study_dir):
        path = e.get("lean")
        if not path:
            continue
        if path in seen:
            problems.append(f"{e.get('id')} and {seen[path]} share {path}: one module per entry")
        seen[path] = e.get("id")
        if not (study_dir / path).is_file():
            problems.append(f"{e.get('id')}: results/ledger.json cites {path}, which does not exist")
    folder = study_dir / "ledger"
    if folder.is_dir():
        for mod in modules(folder):
            if f"ledger/{mod.name}" not in seen:
                problems.append(f"{mod.name}: no entry in results/ledger.json with lean: ledger/{mod.name}")
    return problems


def der_problems(module: Path, all_ledgers: dict[str, dict]) -> list[str]:
    """Each DER[id] premise states exactly the Conclusion of the module behind the cited entry, so
    certainty (or its absence) carries over unchanged (plan 030 section 10.3)."""
    rep = H.parse_report(audit_text(module))
    by_id = {e.get("id"): (folder, e) for folder, led in all_ledgers.items() for e in led.get("entries") or []}
    out = []
    for p in rep.premises:
        m = DOC_RE.match(p.doc)
        if not m or m["tag"] != "DER" or not m["arg"]:
            continue
        cited = by_id.get(m["arg"])
        if cited is None:
            out.append(f"{module.name}: premise {p.name} cites unknown entry {m['arg']}")
            continue
        folder, e = cited
        if not e.get("lean"):
            # a measurement-frontier or in-resolution entry has no module; citing it can never yield
            # certainty (ledger.py: certain entries cite only certain ones), so there is nothing to compare
            if e.get("kind") == "certain":
                out.append(f"{module.name}: premise {p.name} cites certain entry {m['arg']}, which has no Lean module")
            continue
        theirs = H.parse_report(audit_text(STUDIES / folder / e["lean"])).conclusion.get("body", "")
        if " ".join(p.body.split()) != " ".join(theirs.split()):
            out.append(f"{module.name}: premise {p.name} states {p.body!r} but {m['arg']} concludes {theirs!r} "
                       "(use the cited module's field names and its exact conclusion)")
    return out


@pytest.fixture(scope="module")
def lean():
    reason = lean_available()
    if reason:
        pytest.skip(reason)


@pytest.fixture(scope="module")
def fw():
    return L.load_framework()


def test_template_scans_clean():
    assert scan_folder(TEMPLATE) == []


def test_template_passes(lean, fw):
    assert check_module(TEMPLATE / "Example.lean", None, {"status": "planned"}, None, fw) == []


def test_template_lake_files_match_paper_template():
    """Same toolchain as the paper-study template (one installed Lean for the project)."""
    a = (TEMPLATE / "lean-toolchain").read_text(encoding="utf-8").strip()
    b = (STUDIES / "_template" / "argument" / "lean-toolchain").read_text(encoding="utf-8").strip()
    assert a == b


@pytest.mark.parametrize("study_dir", _series_with_ledger(), ids=lambda d: d.name)
def test_series_ledger_scan(study_dir):
    assert scan_folder(study_dir / "ledger") == []


@pytest.mark.parametrize("study_dir", _series_dirs(), ids=lambda d: d.name)
def test_series_ledger_paths(study_dir):
    assert path_problems(study_dir) == []


@pytest.mark.parametrize("study_dir", _series_with_ledger(), ids=lambda d: d.name)
def test_series_ledger_modules(study_dir, lean, fw):
    meta = _meta(study_dir)
    entries = _entries(study_dir)
    all_ledgers = L.load_ledgers()
    problems = []
    for mod in modules(study_dir / "ledger"):
        entry = entries.get(f"ledger/{mod.name}")
        if entry is None:
            continue  # reported by test_series_ledger_paths
        problems += check_module(mod, study_dir, meta, entry, fw)
        problems += der_problems(mod, all_ledgers)
    assert problems == [], "\n".join(problems)


def test_framework_and_ledgers_valid():
    fw = L.load_framework()
    assert L.framework_errors(fw) == []
    assert L.ledger_errors(L.load_ledgers(), fw) == []


# --- the checker must reject known shortcuts ---

def _mutated(tmp_path: Path, pairs) -> Path:
    folder = tmp_path / "ledger"
    shutil.copytree(TEMPLATE, folder)
    src = (folder / "Example.lean").read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in src, old
        src = src.replace(old, new, 1)
    (folder / "Example.lean").write_text(src, encoding="utf-8")
    return folder / "Example.lean"


SCAN_MUTATIONS = {
    "sorry": [("fun h => h ⟨0, False⟩", "sorry")],
    "import": [("\nnamespace Ledger", "\nimport Lean\nnamespace Ledger")],
    "block_a": [("  | extrap\n", "")],
    "block_b": [("def Certain (v : Vocab) : Prop := ∀ f, cls f ≠ .extrap → cls f ≠ .hypo → prem f v",
                 "def Certain (v : Vocab) : Prop := ∀ f, prem f v")],
}


@pytest.mark.parametrize("name", sorted(SCAN_MUTATIONS))
def test_scan_rejects(name, tmp_path):
    mod = _mutated(tmp_path, SCAN_MUTATIONS[name])
    assert scan_folder(mod.parent), f"scan accepted mutation {name}"


BUILD_MUTATIONS = {
    # the doc says OBS but cls gives .law
    "cls_mismatch": ([("  | .obs_parallax => .obs", "  | .obs_parallax => .law")], "but cls gives"),
    # a LAW premise citing a block that does not exist
    "unknown_block": ([("  /-- MATH distance in parsecs", "  /-- LAW[K99] distance in parsecs"),
                       ("  | .math_distance => .math", "  | .math_distance => .law")], "knowledge block"),
    # NUM binding that does not match the Lean threshold
    "num_binding": ([("parallax_lower_mas >= 100]", "parallax_lower_mas >= 50]")], "does not match the Lean threshold"),
    # an OBS that is not a literal
    "obs_not_literal": ([("  /-- MATH distance in parsecs", "  /-- OBS distance in parsecs"),
                         ("  | .math_distance => .math", "  | .math_distance => .obs")], "must be a literal"),
    # the certainty verdict missing (renamed)
    "no_verdict": ([("theorem certain_sufficient :", "theorem certain_ok :")], "certain_sufficient / certain_insufficient"),
}


@pytest.mark.parametrize("name", sorted(BUILD_MUTATIONS))
def test_audit_rejects(name, tmp_path, lean, fw):
    pairs, reason = BUILD_MUTATIONS[name]
    mod = _mutated(tmp_path, pairs)
    problems = check_module(mod, None, {"status": "planned"}, None, fw)
    assert any(reason in p for p in problems), problems


def test_link_rejects_disagreement():
    facts = {"verdict": "certain_sufficient", "classes": {"O"}, "der": set(), "blocks": set()}
    entry = {"id": "z00.x", "kind": "frontier", "inputs": [{"class": "O"}, {"class": "E"}]}
    out = link_problems(entry, facts)
    assert any("Lean proves certain_sufficient" in p for p in out)
    assert any("premise classes" in p for p in out)


def test_path_problems_catch_missing_duplicate_and_orphan(tmp_path):
    d = tmp_path / "014-z11-sky"
    (d / "ledger").mkdir(parents=True)
    (d / "results").mkdir()
    (d / "ledger" / "Orphan.lean").write_text("-- no entry", encoding="utf-8")
    (d / "ledger" / "Shared.lean").write_text("-- shared", encoding="utf-8")
    entries = [{"id": "z11.a", "lean": "ledger/Missing.lean"},
               {"id": "z11.b", "lean": "ledger/Shared.lean"}, {"id": "z11.c", "lean": "ledger/Shared.lean"}]
    (d / "results" / "ledger.json").write_text(json.dumps({"entries": entries}), encoding="utf-8")
    out = "\n".join(path_problems(d))
    assert "Missing.lean, which does not exist" in out and "share ledger/Shared.lean" in out
    assert "Orphan.lean: no entry" in out


def test_der_premise_must_match_cited_conclusion(tmp_path, monkeypatch):
    """A DER premise that drops a branch of the cited conclusion is rejected (fake audits, no Lean)."""
    cited = tmp_path / "studies" / "014-z11-a" / "ledger" / "A.lean"
    citing = tmp_path / "studies" / "015-z12-b" / "ledger" / "B.lean"
    for p in (cited, citing):
        p.parent.mkdir(parents=True)
        p.write_text("-- fake", encoding="utf-8")
    monkeypatch.setattr(sys.modules[__name__], "STUDIES", tmp_path / "studies")
    _AUDITS[cited.resolve()] = "CONCLUSION | head=or | body=Or v.P (Not v.Q) | doc=P or not Q\nAUDIT_OK\n"
    premise = ("PREMISE der_a | prov=der | head=atom | literal=true | proj=true | num=none | forbidden=[] | "
               "body={} | doc=DER[z11.a] P\n")
    ledgers = {"014-z11-a": {"entries": [{"id": "z11.a", "lean": "ledger/A.lean"}]}}
    _AUDITS[citing.resolve()] = premise.format("v.P") + "AUDIT_OK\n"
    assert any("concludes" in p for p in der_problems(citing, ledgers))
    _AUDITS[citing.resolve()] = premise.format("Or v.P (Not v.Q)") + "AUDIT_OK\n"
    assert der_problems(citing, ledgers) == []
    for p in (cited, citing):
        _AUDITS.pop(p.resolve())
