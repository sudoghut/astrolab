"""Studies: one folder per research question under ``studies/``.

Layout of a study folder::

    NNN-slug/
      study.yaml      machine-readable metadata (title, level, status, claims)
      README.md       question, hypothesis, criteria, method (written BEFORE running)
      log.md          research log: what was done, found, and abandoned
      run.py          defines main(ctx); deterministic, re-runnable
      test_*.py       assertions that the study's conclusions still hold
      results/        small JSON outputs + provenance.json (committed)
      web/index.html  visualization page reading ../results/*.json
      argument/       paper studies: the paper's argument in Lean 4 (design/007)
      explore/        chat explorations: scripts (committed), <date>-<tag>/ outputs (not committed)
"""
from __future__ import annotations

import copy
import dataclasses
import datetime as _dt
import importlib.util
import json
import math
import re
import shutil
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from . import config, fetch
from .provenance import ProvenanceLog, now_iso
from .results import summarize, to_jsonable, write_json

STATUSES = ("planned", "active", "reproduced", "concluded", "paused", "abandoned")
LEVELS = ("L0", "L1", "L2", "L3", "L4", "X")


@dataclass
class Study:
    path: Path

    @property
    def id(self) -> str:
        return self.path.name

    @property
    def number(self) -> int | None:
        m = re.match(r"(\d+)-", self.id)
        return int(m.group(1)) if m else None

    @property
    def meta(self) -> dict[str, Any]:
        f = self.path / "study.yaml"
        if not f.exists():
            return {}
        return yaml.safe_load(f.read_text(encoding="utf-8")) or {}

    @property
    def results_dir(self) -> Path:
        return self.path / "results"


def discover() -> list[Study]:
    if not config.STUDIES.exists():
        return []
    dirs = [p for p in config.STUDIES.iterdir() if p.is_dir() and not p.name.startswith(("_", "."))]
    return sorted((Study(p) for p in dirs), key=lambda s: (s.number is None, s.number or 0, s.id))


def resolve(name: str) -> Study:
    """Accept a path, a folder name, a number ('3' / '003') or a unique substring."""
    p = Path(name)
    if p.is_dir() and (p / "run.py").exists():
        return Study(p.resolve())
    studies = discover()
    if name.isdigit():
        hits = [s for s in studies if s.number == int(name)]
    else:
        hits = [s for s in studies if s.id == name] or [s for s in studies if name in s.id]
    if len(hits) != 1:
        raise SystemExit(f"Study {name!r} matched {len(hits)} studies: {[s.id for s in hits]}")
    return hits[0]


SERIES_SLUG_RE = re.compile(r"^zd?\d\d-")


def next_number() -> int:
    nums = [s.number for s in discover() if s.number is not None]
    return max(nums, default=-1) + 1


def new(slug: str, title: str, level: str = "L0") -> Study:
    slug = re.sub(r"[^a-z0-9]+", "-", slug.lower()).strip("-")
    if level not in LEVELS:
        raise SystemExit(f"level must be one of {LEVELS}")
    dest = config.STUDIES / f"{next_number():03d}-{slug}"
    ignore = [".lake", "__pycache__"]
    if SERIES_SLUG_RE.match(slug):
        # zero-assumption series (plan 030): one interleaved bilingual README, a ledger/ instead of argument/
        ignore += ["README.zh.md", "argument"]
    shutil.copytree(config.TEMPLATE, dest, ignore=shutil.ignore_patterns(*ignore))
    for f in dest.rglob("*"):
        if f.is_file() and f.suffix in {".md", ".yaml", ".py", ".html"}:
            text = f.read_text(encoding="utf-8")
            text = (text.replace("{{TITLE}}", title).replace("{{ID}}", dest.name)
                        .replace("{{LEVEL}}", level).replace("{{DATE}}", now_iso()[:10]))
            f.write_text(text, encoding="utf-8")
    return Study(dest)


class Context:
    """Handed to a study's ``main(ctx)``. Fetches are cached and provenance-logged."""

    def __init__(self, study: Study, refresh: bool = False) -> None:
        self.study = study
        self.path = study.path
        self.results = study.results_dir
        self.refresh = refresh
        self.provenance = ProvenanceLog()
        self.saved: list[str] = []
        self._record_suffix = ""  # run(): provenance{suffix}.json, run_info{suffix}.json
        self.bytes_in = 0
        # fetches the user consented to keep out of the budget (http(budget_consent=...)); written
        # into run_info so every exemption is auditable
        self.budget_exempt: list[dict[str, Any]] = []
        self.max_save_bytes: int | None = None  # set by explore(): outputs must stay small

    @property
    def record_suffix(self) -> str:
        return self._record_suffix

    @record_suffix.setter
    def record_suffix(self, value: str) -> None:
        """A run mode that must not overwrite another mode's records (e.g. "_r5"); validated here."""
        if not isinstance(value, str) or not re.fullmatch(r"(_[a-z0-9]+)?", value):
            raise ValueError(f"record_suffix {value!r} must be empty or '_' plus lowercase letters/digits")
        self._record_suffix = value

    def _charge(self, nbytes: int | None, what: str) -> None:
        """Enforce the per-run input budget (AGENTS.md section 1)."""
        self.bytes_in += nbytes or 0
        if self.bytes_in > config.STUDY_BUDGET_BYTES:
            raise fetch.TooLarge(
                f"Study input budget exceeded after {what}: {self.bytes_in / 1024**2:.1f} MB > "
                f"{config.STUDY_BUDGET_BYTES / 1024**2:.0f} MB. Narrow or aggregate server-side; "
                "ask the user before raising the budget."
            )

    def count(self, from_where: str, service: str = "gaia") -> int:
        n = fetch.tap_count(from_where, service, refresh=self.refresh)
        self.log(f"count:{service} -> {n:,} rows")
        return n

    def tap(self, adql: str, service: str = "gaia", *, label: str | None = None, **kw):
        res = fetch.tap(adql, service, refresh=self.refresh, **kw)
        self.provenance.add(res.provenance, label)
        self._charge(res.provenance.bytes, f"tap {label or ''}")
        self.log(f"tap:{service} {label or ''} -> {res.provenance.rows} rows{' (cache)' if res.from_cache else ''}")
        return res.data

    def http(self, url: str, *, label: str | None = None, budget_consent: str | None = None,
             allow_download: bool = False, **kw) -> Path:
        """Fetch ``url`` through ``fetch.http`` (cached, capped, provenance-logged) and charge its
        bytes to the run's study budget (``config.STUDY_BUDGET_BYTES``).

        Other keywords (``max_bytes``, ``cap_consent``, ``release``, ``suffix``, ``note``) pass
        through to ``fetch.http``; raising the per-download cap still needs ``cap_consent``.

        ``budget_consent``: for one named file the user agreed may exceed the study budget
        (AGENTS.md section 1.6), a string of at least 20 characters naming where that consent is
        recorded (e.g. "user consent 2026-11-21, TODO.md T-021 and log.md"). That file's bytes are
        not charged to the budget; the fetch is listed in ``self.budget_exempt`` (url, bytes,
        consent), written to the run's ``run_info``, and the consent is appended to the fetch's
        provenance note. The exemption is per call: the same URL fetched without a consent is
        charged. The budget itself is unchanged and still applies to every other fetch. Exempt
        bytes are bounded only by the per-download cap (or the cap raised with ``cap_consent``).

        Download once: with ``budget_consent`` the file is read from the cache only, and a missing
        or invalid cache entry raises ValueError before any request. ``allow_download=True`` permits
        the one download the user agreed to; pass it only for that recorded download and remove it
        from run.py afterwards. A download after cache eviction needs the user's fresh consent. A
        refresh run (``--refresh``) reaching such a call without ``allow_download`` raises.
        """
        if budget_consent is not None or allow_download:
            if not isinstance(budget_consent, str) or len(budget_consent.strip()) < 20:
                raise ValueError("budget_consent must name where the user's consent for this file is "
                                 "recorded (at least 20 characters; AGENTS.md 1.6)"
                                 + ("; allow_download needs it too" if allow_download else ""))
            if self.refresh and not allow_download:
                raise ValueError(f"refresh would re-download {url}, a file exempted from the study budget; "
                                 "a new download needs the user's fresh consent: pass a budget_consent "
                                 "naming it and allow_download=True, or run without --refresh")
        cache_only = budget_consent is not None and not allow_download
        try:
            res = fetch.http(url, refresh=self.refresh, cache_only=cache_only, **kw)
        except ValueError as e:
            if cache_only and "not in the cache" in str(e):
                raise ValueError(f"{e}. It is exempted from the study budget and downloaded only "
                                 "once: a (re-)download needs the user's consent, then "
                                 "allow_download=True for that one run (AGENTS.md 1.6)") from None
            raise
        prov = res.provenance
        if budget_consent is not None:
            exception = f"budget exception: {budget_consent.strip()}"
            prov = dataclasses.replace(prov, note=f"{prov.note}; {exception}" if prov.note else exception)
            self.provenance.add(prov, label)
            self.budget_exempt.append({"url": url, "label": label, "bytes": prov.bytes or 0,
                                       "sha256": prov.sha256, "consent": budget_consent.strip(),
                                       "from_cache": res.from_cache})
            how = "not charged to the study budget"
        else:
            self.provenance.add(prov, label)
            self._charge(prov.bytes, f"http {label or url}")
            how = "charged"
        self.log(f"http {label or url} -> {prov.bytes} bytes{' (cache)' if res.from_cache else ''}, {how}")
        return res.data

    def budget_record(self) -> dict[str, Any]:
        """Charged and exempted input bytes of this run, for run_info."""
        return {"bytes_charged": self.bytes_in, "budget_bytes": config.STUDY_BUDGET_BYTES,
                "bytes_exempt": sum(e["bytes"] for e in self.budget_exempt),
                "budget_exempt": copy.deepcopy(self.budget_exempt)}

    def save(self, name: str, obj: Any) -> Path:
        if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", name) or ".." in name:
            raise ValueError(f"result name {name!r} must be a plain file name (no paths)")
        if self.max_save_bytes is not None and name in ("provenance", "run_info"):
            raise ValueError(f"{name!r} is reserved for the exploration's own records")
        if self.max_save_bytes is not None:
            size = len(json.dumps(to_jsonable(obj), indent=1, ensure_ascii=False,
                                  default=str).encode("utf-8"))
            if size > self.max_save_bytes:
                raise ValueError(f"{name}.json would be {size / 1024**2:.1f} MB; exploration outputs must "
                                 f"stay under {self.max_save_bytes / 1024**2:.0f} MB (summarise first)")
        path = write_json(self.results / f"{name}.json", obj)
        self.saved.append(path.name)
        return path

    def log(self, msg: str) -> None:
        print(f"[{self.study.id}] {msg}")


def run(study: Study, refresh: bool = False) -> dict[str, Any]:
    import sys

    # Let run.py import helper modules that live next to it (e.g. screen.py).
    sys.path.insert(0, str(study.path))
    spec = importlib.util.spec_from_file_location(f"study_{study.number}", study.path / "run.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    ctx = Context(study, refresh=refresh)
    t0 = time.time()
    summary = module.main(ctx) or {}
    elapsed = round(time.time() - t0, 2)
    # a run mode that must not overwrite another mode's records sets ctx.record_suffix (e.g. "_r5")
    suffix = ctx.record_suffix                     # validated by the Context setter
    # a log still above 1 MB after templating keeps its full copy in the cache directory and a
    # digested form in results/ (provenance.digest, T-071)
    ctx.provenance.write(study.results_dir / f"provenance{suffix}.json",
                         archive=(config.cache_dir(), f"provenance_full/{study.id}"))
    write_json(study.results_dir / f"run_info{suffix}.json",
               {"study": study.id, "finished_at": now_iso(), "seconds": elapsed, "outputs": ctx.saved,
                **ctx.budget_record()})
    print(f"[{study.id}] done in {elapsed}s; outputs: {', '.join(ctx.saved) or '-'}")
    if summary:
        print(summarize(summary))
    return summary


# ---------------------------------------------------------------------------------------------
# Chat explorations (AGENTS.md section 2, design/007 section 2.3): rerun run.py with in-memory
# PARAMS overrides, or run an explore/ script, writing only to explore/<date>-<tag>/.

EXPLORE_MAX_BYTES = 1024**2
_TAG_RE = re.compile(r"[a-z0-9-]{1,40}")


def _load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def parse_overrides(pairs: list[str], defaults: dict[str, Any]) -> dict[str, Any]:
    """``KEY=VALUE`` strings -> values; JSON-parsed and type-checked against ``defaults``."""
    out: dict[str, Any] = {}
    for pair in pairs:
        if "=" not in pair:
            raise SystemExit(f"--set expects KEY=VALUE, got {pair!r}")
        key, raw = pair.split("=", 1)
        if key not in defaults:
            raise SystemExit(f"unknown parameter {key!r}; PARAMS has: {', '.join(sorted(defaults))}")
        default = defaults[key]
        try:
            value = json.loads(raw)
        except (json.JSONDecodeError, ValueError):
            value = raw
        if isinstance(default, str) and not isinstance(value, str):
            value = raw  # a string parameter takes the text as typed
        int_for_float = isinstance(default, float) and type(value) is int
        if not (type(value) is type(default) or int_for_float or default is None):
            raise SystemExit(f"parameter {key}: expected {type(default).__name__} like the default "
                             f"{default!r}, got {value!r}")
        if int_for_float:
            try:
                value = float(value)
            except OverflowError:
                raise SystemExit(f"parameter {key}: {raw} is too large") from None
        if isinstance(value, float) and not math.isfinite(value):
            raise SystemExit(f"parameter {key}: {raw} is not a finite number")
        out[key] = value
    return out


def explore(study: Study, tag: str, sets: list[str] | None = None, script: str | None = None,
            refresh: bool = False) -> dict[str, Any]:
    """Run an exploration without touching ``results/`` or the committed ``PARAMS``."""
    import sys

    if not _TAG_RE.fullmatch(tag or ""):
        raise SystemExit("--tag must match [a-z0-9-]{1,40}")
    explore_root = (study.path / "explore").resolve()
    if explore_root != study.path.resolve() / "explore":
        raise SystemExit("explore/ must be a real folder inside the study (not a link elsewhere)")
    out = (explore_root / f"{_dt.date.today().isoformat()}-{tag}").resolve()
    if out.parent != explore_root:
        raise SystemExit("output directory must stay inside explore/")
    if script:
        path = (study.path / script).resolve()
        if path.suffix != ".py" or path.parent != explore_root or not path.is_file():
            raise SystemExit("--script must be an existing .py file directly in the study's explore/ folder")
        if sets:
            raise SystemExit("--set applies to run.py's PARAMS; put a script's options inside the script")
    old_path = list(sys.path)
    sys.path.insert(0, str(study.path))
    try:
        params: dict[str, Any] = {}
        if script:
            module = _load_module(path, f"explore_{study.number}_{path.stem}")
            overrides: dict[str, Any] = {}
        else:
            module = _load_module(study.path / "run.py", f"study_{study.number}_explore")
            params = getattr(module, "PARAMS", None)
            if not isinstance(params, dict):
                raise SystemExit("run.py has no PARAMS dict; add one (AGENTS.md section 2) or use --script")
            overrides = parse_overrides(sets or [], params)
            params.update(overrides)  # in memory only: the module was freshly loaded
        if not hasattr(module, "main"):
            raise SystemExit("the exploration module has no main(ctx)")
        if out.exists():
            shutil.rmtree(out)  # same date and tag: overwrite
        out.mkdir(parents=True)
        ctx = Context(study, refresh=refresh)
        ctx.results = out
        ctx.max_save_bytes = EXPLORE_MAX_BYTES
        t0 = time.time()
        summary = module.main(ctx) or {}
    finally:
        sys.path[:] = old_path
    ctx.provenance.write(out / "provenance.json")
    write_json(out / "run_info.json", {
        "study": study.id, "finished_at": now_iso(), "seconds": round(time.time() - t0, 2),
        "script": script or "run.py", "overrides": overrides, "params": dict(params),
        "outputs": ctx.saved, **ctx.budget_record()})
    print(f"[{study.id}] exploration written to {out.relative_to(study.path.resolve())}")
    if summary:
        print(summarize(summary))
    return summary
