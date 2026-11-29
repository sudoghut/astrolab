"""Provenance: every number must be traceable to a query, a data release and a time."""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


@dataclass
class Provenance:
    source: str                     # e.g. "tap:gaia", "http"
    request: str                    # ADQL text or URL
    release: str | None = None      # e.g. "Gaia DR3"
    retrieved_at: str = field(default_factory=now_iso)
    sha256: str | None = None
    rows: int | None = None
    bytes: int | None = None
    cache_key: str | None = None
    note: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return {k: v for k, v in asdict(self).items() if v is not None}


class ProvenanceLog:
    """Collects provenance records during a study run and writes them to results/."""

    def __init__(self) -> None:
        self.records: list[dict[str, Any]] = []

    def add(self, prov: Provenance | dict[str, Any], label: str | None = None) -> None:
        rec = prov.to_dict() if isinstance(prov, Provenance) else dict(prov)
        if label:
            rec["label"] = label
        self.records.append(rec)

    def write(self, path: Path, archive: tuple[Path, str] | None = None) -> None:
        """Write the log. Small logs keep the plain format ({"generated_at", "inputs"}); a log whose
        plain form would exceed COMPACT_ABOVE_BYTES (a query-heavy study) is written in the
        lossless templated format, which `expand` turns back into the plain form.

        archive = (root, subdir): if the templated form still exceeds SIZE_WARN_BYTES, the full
        templated file is written to root/subdir (outside the project, e.g. the cache directory)
        and `path` gets the digested form (see `digest`), which records the full copy's location
        relative to root, its sha256 and size. Without archive, or if the archive cannot be written,
        the full form is written to path (with the size warning). root/subdir lies outside the
        cache's LRU accounting (cache info, prune and clear only see fetch entries), so old archives
        are kept until removed by hand."""
        path.parent.mkdir(parents=True, exist_ok=True)
        doc = {"generated_at": now_iso(), "inputs": self.records}
        text = json.dumps(doc, indent=2)
        if len(text.encode("utf-8")) > COMPACT_ABOVE_BYTES and compactable(self.records):
            text = _dump_compact(compact(doc))
            if archive is not None and len(text.encode("utf-8")) > SIZE_WARN_BYTES:
                try:
                    text = archive_and_digest(text, path.name, *archive)
                except OSError as e:
                    print(f"WARNING: could not archive the full provenance ({e}); writing it in full")
        path.write_text(text, encoding="utf-8")
        size = len(text.encode("utf-8"))
        if size > SIZE_WARN_BYTES:
            print(f"WARNING: {path.name} is {size / 1024**2:.1f} MB (result files should stay under "
                  f"{SIZE_WARN_BYTES / 1024**2:.0f} MB; AGENTS.md section 1.1)")


# ---------------------------------------------------------------------------------------------
# Templated format for query-heavy studies (T-033). A study that issues thousands of similar ADQL
# queries (e.g. one per sky region) would otherwise write megabytes of near-identical text.
# Each request is split into literal text and numeric tokens; within a group of requests that share
# the same literal text, tokens that are identical in every request are put back into the template,
# and only the varying tokens are stored per record. Fields equal in every record are hoisted into
# "defaults". The transformation is exact: expand(compact(doc)) == doc.

COMPACT_ABOVE_BYTES = 256 * 1024
SIZE_WARN_BYTES = 1024**2
COMPACT_FORMAT = "templated-v1"
_NUM = re.compile(r"(?<![A-Za-z_\d.])-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?")
_SLOT = re.compile(r"\{\{|\}\}|\{\}")
_HOIST = ("source", "release")
_RESERVED = ("request_template", "request_params", "request_params_digest")
HOW_TO_READ = (
    "astrolab.provenance.expand(json) restores the plain records. By hand: a record's request is "
    "templates[request_template] (0-based) with each {} slot filled, in order, by request_params; "
    "{{ and }} are literal braces; the fields in defaults belong to every record.")


def _split(request: str) -> tuple[str, list[str]]:
    """(skeleton with every numeric token as {} and literal braces doubled, the tokens)."""
    escaped = request.replace("{", "{{").replace("}", "}}")
    return _NUM.sub("{}", escaped), _NUM.findall(escaped)


def _fill(template: str, params: list[str]) -> str:
    it = iter(params)

    def repl(m: re.Match) -> str:
        tok = m.group(0)
        return "{" if tok == "{{" else "}" if tok == "}}" else next(it)

    out = _SLOT.sub(repl, template)
    if next(it, None) is not None:
        raise ValueError("more parameters than template slots")
    return out


def compactable(records: list[dict[str, Any]]) -> bool:
    """Every record has a string request and no field that the templated format reserves."""
    return all(isinstance(r.get("request"), str) and not any(k in r for k in _RESERVED)
               for r in records)


def compact(doc: dict[str, Any]) -> dict[str, Any]:
    records = doc["inputs"]
    if not compactable(records):
        raise ValueError("records need a string 'request' and none of the reserved fields "
                         + "/".join(_RESERVED))
    groups: dict[str, list[list[str]]] = {}
    for r in records:
        skel, toks = _split(r["request"])
        groups.setdefault(skel, []).append(toks)
    varying = {skel: [i for i in range(len(toks[0])) if len({t[i] for t in toks}) > 1]
               for skel, toks in groups.items()}

    templates: dict[str, int] = {}
    # a field is hoisted only if every record has it with the same value (missing is not None)
    defaults = {k: records[0][k] for k in _HOIST
                if records and all(k in r and r[k] == records[0][k] for r in records)}
    out = []
    for r in records:
        skel, toks = _split(r["request"])
        var = set(varying[skel])
        k = iter(range(len(toks)))
        template = _SLOT.sub(lambda m: m.group(0) if m.group(0) != "{}" or (i := next(k)) in var
                             else toks[i].replace("{", "{{").replace("}", "}}"), skel)
        rec = {key: v for key, v in r.items() if key != "request" and key not in defaults}
        rec["request_template"] = templates.setdefault(template, len(templates))
        rec["request_params"] = [toks[i] for i in sorted(var)]
        out.append(rec)
    return {"generated_at": doc["generated_at"], "format": COMPACT_FORMAT,
            "how_to_read": HOW_TO_READ,
            "defaults": defaults, "templates": list(templates), "inputs": out}


def expand(doc: dict[str, Any], full: str | None = None) -> dict[str, Any]:
    """The plain form {"generated_at", "inputs": [records with "request"]} of any format. The
    records are equal to the originals as dicts (the key order may differ). A digested doc needs
    the text of its full copy as full (checked against the digests first)."""
    if doc.get("format") == DIGEST_FORMAT:
        if full is None:
            raise ValueError("digested provenance: pass the full copy, "
                             f"<astrolab cache>/{doc['digested_from']['location']}, as full=")
        if not matches_digest(doc, full):
            raise ValueError("the full copy does not match the digested provenance")
        return expand(json.loads(full))
    if doc.get("format") != COMPACT_FORMAT:
        return doc
    templates, defaults = doc["templates"], doc.get("defaults", {})
    inputs = []
    for rec in doc["inputs"]:
        r = dict(defaults)
        r.update({k: v for k, v in rec.items() if k not in ("request_template", "request_params")})
        r["request"] = _fill(templates[rec["request_template"]], rec["request_params"])
        inputs.append(r)
    return {"generated_at": doc["generated_at"], "inputs": inputs}


# ---------------------------------------------------------------------------------------------
# Digested form (T-071). A templated log can still be megabytes when single requests carry long
# varying lists (e.g. 469,041 Gaia source_ids in 235 IN (...) queries, study 012). The digested form
# replaces each request_params list with at least DIGEST_MIN_PARAMS entries by a fingerprint
# {"count", "sha256", "first", "last"}; every other field is kept. The full templated file is kept
# outside the project, and the digested file records where (relative to the cache directory, so no
# local user path enters results/), its sha256 and size. The digested form alone cannot restore
# those requests: `expand(digested, full=...)` checks the full copy against the digests and
# expands it.

DIGEST_MIN_PARAMS = 100
DIGEST_FORMAT = "templated-v1-digested"
HOW_TO_READ_DIGESTED = (
    HOW_TO_READ + " Records with request_params_digest instead of request_params are fingerprints: "
    "count, sha256 of the parameters joined by newlines, first and last parameter. The full file "
    "(digested_from: location relative to the astrolab cache directory, sha256, bytes) restores "
    "them: astrolab.provenance.expand(json, full=full_json).")


def params_fingerprint(params: list[str]) -> dict[str, Any]:
    return {"count": len(params), "sha256": hashlib.sha256("\n".join(params).encode("utf-8")).hexdigest(),
            "first": params[0], "last": params[-1]}


def digest(doc: dict[str, Any], full_location: str, full_text: str) -> dict[str, Any]:
    """The digested form of a templated doc whose full text (as written) is full_text."""
    if doc.get("format") != COMPACT_FORMAT:
        raise ValueError("digest needs the templated format")
    out = []
    for rec in doc["inputs"]:
        params = rec["request_params"]
        if len(params) >= DIGEST_MIN_PARAMS:
            rec = {k: v for k, v in rec.items() if k != "request_params"}
            rec["request_params_digest"] = params_fingerprint(params)
        out.append(rec)
    data = full_text.encode("utf-8")
    return {"generated_at": doc["generated_at"], "format": DIGEST_FORMAT,
            "how_to_read": HOW_TO_READ_DIGESTED,
            "digested_from": {"location": full_location, "sha256": hashlib.sha256(data).hexdigest(),
                              "bytes": len(data), "min_params": DIGEST_MIN_PARAMS},
            "defaults": doc["defaults"], "templates": doc["templates"], "inputs": out}


def archive_and_digest(full_text: str, name: str, root: Path, subdir: str) -> str:
    """Write full_text to root/subdir/<stem>-<generated_at>[-n].json and return the digested text.
    An existing archive with other content is never overwritten: a suffix -1, -2, ... is added."""
    doc = json.loads(full_text)
    data = full_text.encode("utf-8")               # bytes as hashed (no newline translation)
    stamp = re.sub(r"[^0-9T]", "", doc["generated_at"][:19]) + "Z"   # generated_at is UTC
    base = f"{subdir.strip('/')}/{Path(name).stem}-{stamp}"
    rel, n = f"{base}.json", 0
    while (Path(root) / rel).exists() and (Path(root) / rel).read_bytes() != data:
        n += 1
        rel = f"{base}-{n}.json"
    target = Path(root) / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(data)
    return _dump_compact(digest(doc, rel, full_text))


def matches_digest(digested: dict[str, Any], full_text: str) -> bool:
    """True if full_text is the full copy the digested doc was made from: every record of the
    digested doc is compared with the full copy (fingerprints for digested parameter lists, equality
    for everything else). The content is compared rather than the recorded sha256, so a copy whose
    line endings were rewritten still matches, and an edit to any record, template or defaults of
    the digested doc never does. The digested_from fields (location, sha256, bytes) are not checked
    here; they are for finding and hand-checking the copy. Malformed input gives False."""
    try:
        return _matches(digested, json.loads(full_text))
    except (KeyError, TypeError, ValueError, IndexError, AttributeError):
        return False


def _matches(digested: dict[str, Any], full: dict[str, Any]) -> bool:
    if digested.get("format") != DIGEST_FORMAT:
        return False
    if full.get("format") != COMPACT_FORMAT or full["generated_at"] != digested["generated_at"]:
        return False
    if full["templates"] != digested["templates"] or full["defaults"] != digested["defaults"]:
        return False
    if len(full["inputs"]) != len(digested["inputs"]):
        return False
    for f, d in zip(full["inputs"], digested["inputs"]):
        if "request_params_digest" in d:
            if params_fingerprint(f["request_params"]) != d["request_params_digest"]:
                return False
            if {k: v for k, v in f.items() if k != "request_params"} != \
                    {k: v for k, v in d.items() if k != "request_params_digest"}:
                return False
        elif f != d:
            return False
    return True


def _dump_compact(doc: dict[str, Any]) -> str:
    """One record per line: compact, but still diffable."""
    head = {k: v for k, v in doc.items() if k != "inputs"}
    body = ",\n".join("    " + json.dumps(r, separators=(",", ":")) for r in doc["inputs"])
    return json.dumps(head, indent=2)[:-2] + ',\n  "inputs": [\n' + body + "\n  ]\n}\n"
