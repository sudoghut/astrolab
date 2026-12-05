"""Bookkeeping of the R-SEL re-test (README 2.5), reused by R1-SEL-FIT (2.6) and R1-ERR (2.7): the
mock-set list and seed numbering (SEL-8),
the R1 power-model edge loop (SEL-3), the runtime projection with the 16 h stop, per-mock
checkpoints in the system cache, and the label rules. Pure helpers: nothing here reads PARAMS or
imports run.py; every setting is an argument.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
import shutil
import time
from pathlib import Path

import numpy as np

R1_VARIANTS = ("S15E", "S15N", "Full")          # SEL-8 order; R1 data-fit sample codes below
R1_CODES = {"S15E": 0, "Full": 1, "S15N": 2}
R1_KINDS = ("null_sn", "null_sp", "power")
TERMS = ("E", "N")
B_KINDS = ("id", "mis")


# --------------------------------------------------------------------------------------------
# mock sets and seeds (SEL-8)
# --------------------------------------------------------------------------------------------
def sel_sets(nbins, mechs, sens_bins):
    """All re-test mock sets in the SEL-8 loop nest, numbered k = 0, 1, ...; 'group' is the
    projection kind (R1, AB = samples A/B, diag = SEL-2 diagnostic)."""
    sets = []

    def add(**kw):
        sets.append({"k": len(sets), **kw})
    for v in R1_VARIANTS:
        for b in range(nbins):
            for kind in R1_KINDS:
                for mech in mechs:
                    add(tag="R1", variant=v, bin=b, kind=kind, mech=mech, floor="primary", group="R1")
    for term in TERMS:
        for mech in mechs:
            add(tag="A_rec", term=term, kind="rec", mech=mech, group="AB")
    for term in TERMS:
        for kind in B_KINDS:
            for mech in mechs:
                add(tag="B", term=term, kind=kind, mech=mech, group="AB")
    for term in TERMS:
        for mech in mechs:
            add(tag="diag", term=term, kind="diag", mech=mech, group="diag")
    for v in R1_VARIANTS:
        for b in sens_bins:
            for mech in mechs:
                add(tag="R1", variant=v, bin=b, kind="power", mech=mech, floor="sens", group="R1")
    return sets


def selfit_sets(nbins, mechs, sens_bins):
    """The R1 sets of sel_sets with their SEL-8 numbers (README 2.6: 90 main + 18 floor-sensitivity sets)."""
    return [s for s in sel_sets(nbins, mechs, sens_bins) if s["tag"] == "R1"]


def err_sets(fs, bins, mechs):
    """README 2.7 (R1-ERR): the power sets, numbered k = 0, 1, ... in the loop nest f (ladder order) >
    variant (S15E, S15N, Full) > bin > mechanism. The projection group is the (variant, f) pair."""
    sets = []
    for f in fs:
        for v in R1_VARIANTS:
            for b in bins:
                for mech in mechs:
                    sets.append({"k": len(sets), "tag": "ERR", "f": float(f), "variant": v, "bin": int(b),
                                 "kind": "power", "mech": mech, "floor": "primary", "group": f"{v}@f={float(f)}"})
    return sets


def errcal_sets(fs, bins, mechs):
    """README 2.8 (R1-ERRCAL): the null and power sets, numbered k = 0, 1, ... in the loop nest f (in the
    given order) > variant (S15E, S15N, Full) > bin > set (null skew-normal r*tau, r*A, split-normal
    r*tau, r*A, power r*tau, r*A). The projection group is the (variant, f) pair."""
    sets = []
    for f in fs:
        for v in R1_VARIANTS:
            for b in bins:
                for kind in R1_KINDS:
                    for mech in mechs:
                        sets.append({"k": len(sets), "tag": "ERRCAL", "f": float(f), "variant": v, "bin": int(b),
                                     "kind": kind, "mech": mech, "floor": "primary", "group": f"{v}@f={float(f)}"})
    return sets


ERRMM_KINDS = ("null_sn", "null_sp")


def errmm_sets(pairs, bins, mechs):
    """README 2.9 (R1-ERRMM part A): the mismatched null sets, numbered k = 0, 1, ... in the loop nest pair
    (g, F) (in the given order) > variant (S15E, S15N, Full) > bin > set (skew-normal r*tau, r*A,
    split-normal r*tau, r*A). The projection group is the (variant, g, F) triple."""
    sets = []
    for g, F in pairs:
        for v in R1_VARIANTS:
            for b in bins:
                for kind in ERRMM_KINDS:
                    for mech in mechs:
                        sets.append({"k": len(sets), "tag": "ERRMM", "g": float(g), "F": float(F), "variant": v,
                                     "bin": int(b), "kind": kind, "mech": mech,
                                     "group": f"{v}@g={float(g)},F={float(F)}"})
    return sets


def better_fit(nll_o, nll_i, tol=0.01):
    """README 2.6: the data-independent fit (i) replaces the original (o) only if its NLL is finite and
    lower by more than tol (the 2.0 start-selection tie rule); returns "i" or "o"."""
    if nll_i is None or not math.isfinite(nll_i):
        return "o"
    return "i" if nll_i < nll_o - tol else "o"


def nonmonotone_k(nll, tol=0.01):
    """Ks whose NLL is higher than that of K - 1 by more than tol (impossible for global optima of nested models)."""
    ks = sorted(nll)
    return [k for a, k in zip(ks, ks[1:]) if nll[k] > nll[a] + tol]


def mock_rng(seed, tag, k, j):
    """Per-mock stream default_rng([seed, 31, k, j]) (SEL-8)."""
    return np.random.default_rng([int(seed), int(tag), int(k), int(j)])


# --------------------------------------------------------------------------------------------
# R1 power model: young-edge loop (SEL-3)
# --------------------------------------------------------------------------------------------
def candidate_edges(start, step, stop):
    out = []
    x = float(start)
    while x >= stop - 1e-9:
        out.append(round(x, 9))
        x -= step
    return out


def edge_loop(evaluate, *, start=7.0, step=0.5, stop=2.0, dmax=0.1):
    """evaluate(edge) -> (has_valley, d). The edge is lowered only while the generating model has
    a valley with d > dmax; the first edge with a valley and d <= dmax is the power model. No
    valley at the start edge: edge kept, invalid. Valley lost at a lower edge: the last edge with
    a valley is kept, invalid. Lowest candidate reached without d <= dmax: invalid."""
    cands = candidate_edges(start, step, stop)
    trace = []
    v, d = evaluate(cands[0])
    trace.append([cands[0], bool(v), float(d)])
    if not v:
        return {"edge": cands[0], "true_d": float(d), "valid": False,
                "reason": "no valley at the start edge", "trace": trace}
    if d <= dmax:
        return {"edge": cands[0], "true_d": float(d), "valid": True, "reason": None, "trace": trace}
    last = (cands[0], float(d))
    for edge in cands[1:]:
        v, d = evaluate(edge)
        trace.append([edge, bool(v), float(d)])
        if not v:
            return {"edge": last[0], "true_d": last[1], "valid": False,
                    "reason": "valley lost at a lower edge (last edge with a valley kept)", "trace": trace}
        last = (edge, float(d))
        if d <= dmax:
            return {"edge": edge, "true_d": float(d), "valid": True, "reason": None, "trace": trace}
    return {"edge": last[0], "true_d": last[1], "valid": False,
            "reason": "lowest candidate edge reached with d > dmax", "trace": trace}


# --------------------------------------------------------------------------------------------
# runtime projection (SEL-8)
# --------------------------------------------------------------------------------------------
def projection_h(elapsed_s, state, n_mock):
    """elapsed + sum over unfinished sets of (remaining mocks x the mean time per mock of finished
    sets of the same group; a group without a finished set uses each set's first-mock time).
    state: k -> {'group', 'times': [seconds per finished mock, in mock order]}."""
    fin = {}
    for st in state.values():
        if len(st["times"]) >= n_mock:
            fin.setdefault(st["group"], []).extend(st["times"][:n_mock])
    rem = 0.0
    for st in state.values():
        left = n_mock - len(st["times"])
        if left <= 0:
            continue
        if st["group"] in fin:
            rem += left * float(np.mean(fin[st["group"]]))
        elif st["times"]:
            rem += left * float(st["times"][0])
    return (elapsed_s + rem) / 3600.0


def peak_memory_mb():
    """Peak working set (Windows) or peak resident size of this process, if psutil is available."""
    try:
        import psutil
    except ImportError:
        return None
    mi = psutil.Process().memory_info()
    peak = getattr(mi, "peak_wset", None)
    if peak is None:
        try:
            import resource
            peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
        except Exception:
            peak = mi.rss
    return round(peak / 1024 ** 2, 1)


# --------------------------------------------------------------------------------------------
# per-mock checkpoints in the system cache (SEL-8)
# --------------------------------------------------------------------------------------------
class StopRun(RuntimeError):
    """Raised when the runtime projection exceeds the stop limit (SEL-8)."""


NO_KEY_PARAMS = ("parts", "sel_stop_h", "selfit_stop_h", "err_stop_h", "errcal_stop_h", "errmm_stop_h",
                 "floor2_stop_h", "kfree_stop_h", "vfnull_stop_h", "vfscan_stop_h")   # change no mock: not in the checkpoint key
_PARAMS_RE = re.compile(r"^PARAMS = \{\n.*?^\}\n", re.S | re.M)


def strip_params(source):
    """run.py source without its PARAMS dict literal (the values enter the key separately, without
    NO_KEY_PARAMS), so editing the stop limit there does not change the checkpoint key."""
    out, n = _PARAMS_RE.subn("PARAMS = <values hashed separately>\n", source.replace("\r\n", "\n"), count=1)
    if n != 1:
        raise ValueError("PARAMS literal not found in run.py")
    return out


def checkpoint_key(P, sources, data_bytes):
    """Key of the checkpoint folder: PARAMS values without NO_KEY_PARAMS, the code (run.py already
    passed through strip_params; newlines normalised) and the catalogue."""
    h = hashlib.sha256()
    h.update(json.dumps({k: v for k, v in P.items() if k not in NO_KEY_PARAMS}, sort_keys=True,
                        default=str).encode())
    for name in sorted(sources):
        h.update(name.encode())
        h.update(sources[name].replace("\r\n", "\n").encode("utf-8"))
    h.update(data_bytes)
    return h.hexdigest()[:24]


def nonfinite(result):
    """True if any numeric value of a mock result is not finite (None, e.g. a Full mock's pass rate,
    is not a number and does not count)."""
    return any(isinstance(v, float) and not math.isfinite(v) for v in result.values())


class MockStore:
    """One folder per key (PARAMS, code, catalogue) under root. Each finished mock is a JSON file
    written atomically; a session ledger accumulates elapsed time across sessions. A folder left by
    a 16 h stop (stopped.json) is resumed only when resume_consent.txt exists (the user's consent,
    recorded in log.md); the consent is used once. A line "limit_h = <hours>" in the consent file
    sets a new stop limit for the rest of the run (kept in limit.json, recorded in resumes.json); it
    takes precedence over PARAMS["sel_stop_h"] for this checkpoint folder."""

    def __init__(self, root, key, *, stale_days=7.0, name="R-SEL", rule="README 2.5 SEL-8"):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        for old in self.root.iterdir():        # abandoned folders of older keys
            try:
                if (old.is_dir() and old.name != key and not (old / "lock").exists()
                        and not (old / "stopped.json").exists()
                        and time.time() - old.stat().st_mtime > stale_days * 86400):
                    shutil.rmtree(old, ignore_errors=True)
            except OSError:
                pass
        self.dir = self.root / key
        self.dir.mkdir(parents=True, exist_ok=True)
        self.lock = self.dir / "lock"
        try:
            fd = os.open(self.lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.close(fd)
        except FileExistsError:
            raise RuntimeError(f"another run is using the {name} checkpoint folder {self.dir}; if no other "
                               "run is active, delete its lock file and rerun") from None
        stopped, consent = self.dir / "stopped.json", self.dir / "resume_consent.txt"
        self.resumed = False
        if stopped.exists():
            if not consent.exists():
                self.release()
                raise StopRun(f"the {name} run was stopped by the runtime rule ({stopped}). Resuming needs "
                              f"the user's explicit consent ({rule}): record it in log.md, then "
                              f"create {consent} and rerun.")
            text = consent.read_text(encoding="utf-8")
            m = re.search(r"^\s*limit_h\s*=\s*([0-9]+(?:\.[0-9]*)?)\s*$", text, re.M)
            new_limit = float(m.group(1)) if m else None
            info = {"stopped": json.loads(stopped.read_text(encoding="utf-8")),
                    "consent": text.strip(), "limit_h": new_limit, "resumed_at": time.time()}
            if new_limit is not None:
                self._write(self.dir / "limit.json", {"limit_h": new_limit})
            hist = self.dir / "resumes.json"
            prev = json.loads(hist.read_text(encoding="utf-8")) if hist.exists() else []
            self._write(hist, prev + [info])
            stopped.unlink()
            consent.unlink()
            self.resumed = True
        self.sessions = self.dir / "sessions"
        self.sessions.mkdir(exist_ok=True)
        # T-075 (README 2.12): a session that finds earlier sessions and finished mocks without a stop file is a manual
        # pause and resume (or a crash): record it in resumes.json as "continued"
        prior = list(self.sessions.glob("*.json"))
        done = list(self.dir.glob("k*_j*.json"))
        self.continued = bool(prior and done and not self.resumed)
        if self.continued:
            hist = self.dir / "resumes.json"
            prev = json.loads(hist.read_text(encoding="utf-8")) if hist.exists() else []
            self._write(hist, prev + [{"kind": "continued", "resumed_at": time.time(), "prior_sessions": len(prior),
                                       "mocks_done": len(done)}])
        self.session = self.sessions / f"{time.time_ns()}_{os.getpid()}.json"
        self.t0 = time.time()
        self.tick()

    @property
    def limit_h(self):
        """Stop limit set by a consent file (limit.json), or None. When set, it takes precedence over
        PARAMS["sel_stop_h"] for every later session of this checkpoint folder."""
        p = self.dir / "limit.json"
        if not p.exists():
            return None
        return float(json.loads(p.read_text(encoding="utf-8"))["limit_h"])

    def resumes(self):
        p = self.dir / "resumes.json"
        return json.loads(p.read_text(encoding="utf-8")) if p.exists() else []

    REPLACE_TRIES = 40                     # about 25 s in all (T-046)

    @staticmethod
    def _write(path, obj, *, tries=None, pause=0.25):
        """Atomic write: a temporary file, then os.replace. On Windows the replace is sometimes refused
        (PermissionError, WinError 5) while another process briefly holds the target open (an indexer,
        antivirus or Dropbox); the replace is retried with a short pause, and only a refusal that
        persists is raised (T-046)."""
        tries = max(1, MockStore.REPLACE_TRIES if tries is None else int(tries))
        tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
        try:
            tmp.write_text(json.dumps(obj), encoding="utf-8")
            for attempt in range(tries):
                try:
                    os.replace(tmp, path)
                    return
                except PermissionError:
                    if attempt == tries - 1:
                        raise
                    time.sleep(pause * (1 + attempt % 4))
        except BaseException:
            try:
                tmp.unlink(missing_ok=True)
            except OSError:
                pass
            raise

    def _path(self, k, j):
        return self.dir / f"k{int(k):03d}_j{int(j):02d}.json"

    def checkpointed_seconds(self, sets, nmock):
        """(k, j) -> recorded seconds of every valid checkpoint of these sets (read once at the start
        of a run, so each checkpoint is read twice in a resumed run: here and when it is replayed;
        damaged files are removed by get and computed again)."""
        out = {}
        for s in sets:
            for j in range(nmock):
                if self._path(s["k"], j).exists():
                    rec = self.get(s["k"], j)
                    if rec is not None:
                        out[(s["k"], j)] = float(rec["seconds"])
        return out

    def get(self, k, j):
        p = self._path(k, j)
        if not p.exists():
            return None
        try:
            rec = json.loads(p.read_text(encoding="utf-8"))
            if (isinstance(rec, dict) and isinstance(rec.get("result"), dict)
                    and isinstance(rec.get("seconds"), (int, float))):
                return rec
        except ValueError:
            pass
        p.unlink(missing_ok=True)              # damaged: computed again
        return None

    def put(self, k, j, result, seconds):
        self._write(self._path(k, j), {"result": result, "seconds": float(seconds)})
        self.tick()

    def tick(self):
        self._write(self.session, {"seconds": time.time() - self.t0})

    def elapsed_s(self):
        """Total elapsed time over all sessions of this folder."""
        self.tick()
        tot = 0.0
        for p in self.sessions.glob("*.json"):
            try:
                tot += float(json.loads(p.read_text(encoding="utf-8"))["seconds"])
            except (ValueError, KeyError, OSError):
                pass
        return tot

    def stop(self, info):
        self._write(self.dir / "stopped.json", info)
        self.release()

    def release(self):
        try:
            self.lock.unlink(missing_ok=True)
        except OSError:
            pass

    def finish(self):
        self.release()
        shutil.rmtree(self.dir, ignore_errors=True)


def _jsonable_result(res):
    out = {}
    for k, v in res.items():
        if v is None:
            out[k] = None
        elif isinstance(v, (bool, np.bool_)):
            out[k] = bool(v)
        elif isinstance(v, (int, np.integer)):
            out[k] = int(v)
        else:
            out[k] = float(v)
    return out


def run_mock_sets(sets, nmock, store, run_one, make_rng, stop_h, log=print, cut=None, name="R-SEL",
                  rule="README 2.5 SEL-8", extra_s=None):
    """SEL-8 mock loop: the first mock of every set (timing), then each set in k order. Finished mocks
    come from the checkpoints; new ones are computed with make_rng(k, j) and checkpointed. After the
    first-mock pass and after every set, the projection is checked against the stop limit (a limit
    from a consent file replaces stop_h); above it, with mocks left, the run stops (StopRun).
    Mocks already checkpointed when the run starts count as finished in the projection, with their
    recorded times, even before they are replayed: their time is already in the elapsed total, so
    counting them as remaining would count it twice (T-046). Only mocks without a checkpoint are left.
    cut (README 2.7 feasibility rule; None for the other parts): a callable (set, result) -> None or a
    predicate on sets. When it returns a predicate, no further mock of a set for which the predicate is
    true is run (the set's results stay incomplete), and those sets leave the projection. A replayed
    checkpoint cuts in the same way, so a resumed run makes the same cuts; on a resume, the cuts recorded
    in the checkpoints are also applied to the projection from the start (before their mocks are replayed),
    so sets cut in an earlier session are never projected as remaining work.
    extra_s (README 2.9; None for the other parts): a callable known_state -> seconds of work that follows
    these sets under the same stop clock (R1-ERRMM's part B), added to every projection.
    Returns results (k -> list of dicts in mock order), state (times) and the projection log."""
    results = {s["k"]: [] for s in sets}
    cuts = []

    def is_cut(s):
        return any(pred(s) for pred in cuts)
    state = {s["k"]: {"group": s["group"], "times": []} for s in sets}
    proj_log = []
    ckpt = store.checkpointed_seconds(sets, nmock)
    replayed = {s["k"]: set() for s in sets}
    pre_cuts = []                              # cuts recorded in checkpoints of an earlier session (projection only)
    if cut is not None:
        for s in sets:
            for j in range(nmock):
                if (s["k"], j) in ckpt:
                    rec = store.get(s["k"], j)
                    pred = cut(s, rec["result"]) if rec is not None else None
                    if pred is not None:
                        pre_cuts.append(pred)

    def do(s, j):
        rec = store.get(s["k"], j)
        if rec is None:
            t = time.time()
            res = _jsonable_result(run_one(s, make_rng(s["k"], j)))
            dt = time.time() - t
            store.put(s["k"], j, res, dt)
            rec = {"result": res, "seconds": dt}
        results[s["k"]].append(rec["result"])
        state[s["k"]]["times"].append(float(rec["seconds"]))
        replayed[s["k"]].add(j)
        if cut is not None:
            pred = cut(s, rec["result"])
            if pred is not None:
                cuts.append(pred)

    def known_state():
        # replayed mocks in mock order, then the checkpointed ones not yet replayed (j = 0 is always
        # replayed first, so times[0] stays each set's first-mock time)
        out = {}
        for s in sets:
            if is_cut(s) or any(pred(s) for pred in pre_cuts):   # no more mocks of this set will run
                continue
            k = s["k"]
            extra = [ckpt[(k, j)] for j in range(nmock) if j not in replayed[k] and (k, j) in ckpt]
            out[k] = {"group": s["group"], "times": state[k]["times"] + extra}
        return out

    def check(where):
        limit = store.limit_h if store.limit_h is not None else float(stop_h)
        el = store.elapsed_s()
        known = known_state()
        extra = float(extra_s(known)) / 3600.0 if extra_s is not None else 0.0
        proj = projection_h(el, known, nmock) + extra
        done = sum(len(v) for v in results.values())
        finished = (sum(len(v["times"]) for v in known.values())
                    + sum(len(results[s["k"]]) for s in sets if s["k"] not in known))   # cut sets: what ran
        left = sum(max(0, nmock - len(v["times"])) for v in known.values())             # cut sets: none left
        proj_log.append({"after": where, "elapsed_h": el / 3600, "projection_h": proj, "mocks_done": done,
                         "mocks_checkpointed_not_replayed": finished - done, "mocks_left": left,
                         **({"extra_h": extra} if extra_s is not None else {}),
                         "limit_h": limit})
        log(f"{name} projection after {where}: {proj:.2f} h total (elapsed {el / 3600:.2f} h, {done} mocks done, "
            f"{finished - done} more checkpointed, {left} left; limit {limit} h)")
        if left > 0 and proj > limit:
            store.stop({"projection_h": proj, "elapsed_h": el / 3600, "mocks_done": done,
                        "mocks_checkpointed": finished, "mocks_left": left, "after": where,
                        "limit_h": limit, "stopped_at": time.time()})
            raise StopRun(
                f"{name} runtime projection {proj:.2f} h exceeds {limit} h ({rule}): stopped before the "
                f"remaining {left} mocks; {finished} finished mocks are checkpointed in {store.dir}. Ask the user; mock "
                f"counts are never reduced. Resuming needs the user's explicit consent, recorded in log.md; then "
                f"create {store.dir / 'resume_consent.txt'} (optionally with a line limit_h = <hours> for a new "
                f"limit) and rerun.")

    for s in sets:
        if not is_cut(s):
            do(s, 0)
    check("first mock of every set")
    for s in sets:
        if is_cut(s):
            continue
        for j in range(1, nmock):
            if is_cut(s):
                break
            do(s, j)
        check(f"set k={s['k']}")
    return results, state, proj_log


# --------------------------------------------------------------------------------------------
# labels (README 2.1, 2.3, 2.5)
# --------------------------------------------------------------------------------------------
NONFINITE = "cannot determine (non-finite mock results)"


def r1_verdict(bins, min_bins=3, edge_range=(6.5, 9.5)):
    """2.1 verdict from per-bin dicts with resolvable, almost_disjoint, edge."""
    res = [b for b in bins if b["resolvable"]]
    disj = [b for b in res if b["almost_disjoint"]]
    if len(res) < min_bins:
        return "undetermined", None
    edges = [b["edge"] for b in disj if b["edge"] is not None]
    med = float(np.median(edges)) if edges else None
    ok = len(disj) >= min_bins and med is not None and edge_range[0] <= med <= edge_range[1]
    return ("reproduced" if ok else "not reproduced"), med


def category(label):
    """The bare category of a label for comparisons: any trailing parenthetical (e.g. "(non-finite
    standard error)") is dropped, so "cannot determine" and "cannot determine (...)" agree. The full
    label is kept for display."""
    s = str(label).strip()
    i = s.find(" (")
    return s[:i] if i >= 0 and s.endswith(")") else s


def same_category(*labels):
    return len({category(x) for x in labels}) == 1


def selterm(bare_e, bare_n):
    return "selection-term robust" if same_category(bare_e, bare_n) else "selection-term sensitive"


def r1_label(v_e, v_n, v_full):
    """R1-SEL: the S15 term-E verdict; robust if Full gives the same verdict; selection-term
    qualifier from S15 term N."""
    rob = same_category(v_e, v_full)
    return {"bare": v_e, "robust": bool(rob), "selection_term": selterm(v_e, v_n),
            "label": f"{v_e} ({'robust' if rob else 'not robust'}; {selterm(v_e, v_n)})"}


def recovery_pass(bias_sigma, bias_a, tol_sigma, tol_a):
    return abs(bias_sigma) <= tol_sigma and abs(bias_a) <= tol_a


def primacy(pass_ra, pass_rtau):
    """2.3 / SEL-4: 'S15' (flag if only rtau fails), 'Full', or None (cannot determine)."""
    if pass_ra:
        return "S15", (not pass_rtau)
    if pass_rtau:
        return "Full", False
    return None, False


def r34_bare(primary_fit, span_range, sigma_paper, sigma_tol):
    if primary_fit is None:
        return "cannot determine", "cannot determine"
    r3 = "reproduced" if span_range[0] <= primary_fit["span"] <= span_range[1] else "not reproduced"
    r4 = "reproduced" if abs(primary_fit["sigma"] - sigma_paper) <= sigma_tol else "not reproduced"
    return r3, r4


def with_robust(v, rob):
    """2.3 labelling: only a 'reproduced' verdict carries ', robust' / ', not robust'."""
    return v + ("" if v != "reproduced" else (", robust" if rob else ", not robust"))


def intrinsic_bare(sigma, se, biases, tol, z, sigma_paper):
    if any(abs(b) > tol for b in biases):
        return "cannot determine"
    if sigma + z * se < sigma_paper:
        return "confirmed"
    if sigma - z * se >= sigma_paper:
        return "not confirmed"
    return "cannot determine"


# --------------------------------------------------------------------------------------------
# R1-ERR (README 2.7, T-054): error-scale power test of R1-SEL-FIT
# --------------------------------------------------------------------------------------------
def clopper_pearson(x, n, alpha=0.05):
    """Two-sided (1 - alpha) Clopper-Pearson interval of a binomial fraction x / n."""
    from scipy.stats import beta
    x, n = int(x), int(n)
    lo = 0.0 if x == 0 else float(beta.ppf(alpha / 2, x, n - x + 1))
    hi = 1.0 if x == n else float(beta.ppf(1 - alpha / 2, x + 1, n - x))
    return [lo, hi]


def err_counts(ds, valleys, d_data):
    """n_reach: mocks with a valley and d >= the data d; n_novalley: mocks without a valley (d = 1 is a
    sentinel, not a dip). Mocks without a result (generator failure, d None) are in neither."""
    n_reach = sum(1 for d, v in zip(ds, valleys) if v and d is not None and d >= d_data)
    n_novalley = sum(1 for d, v in zip(ds, valleys) if d is not None and not v)
    return n_reach, n_novalley


def err_explainable(n_reach_by_mech, nmock, frac):
    """README 2.7: explainable at f if n_reach / nmock >= frac under at least one mechanism (frac 0.05:
    at least 3 of 50; the valley-aware median rule uses frac 0.5: at least 25 of 50)."""
    return any(n >= frac * nmock - 1e-9 for n in n_reach_by_mech.values())


def ffmt(f):
    """f as written in labels: str(float(f)), e.g. 1.0, 1.2, 2.0, 2.81."""
    return str(float(f))


def err_label(ladder, E, cut_f, bins_by_f, *, min_bins=2, n_bins=3, reproduction_ok=True,
              nonfinite=False, not_evaluable=()):
    """The R1-ERR label (README 2.7, cases 1-5 in order). ladder: f values in ladder order; E: f -> number
    of explainable bins (None where the f is not feasible or not evaluable); cut_f: the f where the
    feasibility rule cut the ladder (None if not cut); bins_by_f: f -> names of the explainable bins;
    not_evaluable: f values at which a variant's sets had a generator failure (the reported labels of
    S15 term N and Full only; named as a qualifier). X stops below the first f that is not feasible or not
    evaluable (amendment 2026-11-21); Y, Z and W3 are taken over all feasible, evaluable f."""
    ladder = [float(f) for f in ladder]
    feas = [f for f in ladder if (cut_f is None or f < cut_f) and E.get(f) is not None]
    w3 = next((f for f in feas if E[f] >= n_bins), None)
    out = {"case": None, "label": None, "Y": None, "X": None, "Z": None, "Z_bins": [], "F_end": None,
           "W3": w3, "feasible": feas, "not_evaluable": [float(f) for f in not_evaluable],
           "all_bins_explainable_from": (f"all three bins explainable from f = {ffmt(w3)}" if w3 is not None else None)}
    if not reproduction_ok:
        out.update(case=1, label="not evaluable (reproduction)")
        return out
    if nonfinite:
        out.update(case=2, label="not evaluable (non-finite)")
        return out
    if cut_f is not None and cut_f <= ladder[0]:
        out.update(case=3, label="not evaluable (infeasible)")
        return out
    quals = []
    ys = [f for f in feas if E[f] >= min_bins]
    if ys:
        out.update(case=4, Y=ys[0], label=f"sensitive at f = {ffmt(ys[0])}")
    else:
        x = 1.0                            # a variant's not-evaluable f ends X, as a cut would
        for f in ladder:
            if f not in feas or E[f] != 0:
                break
            x = f
        ones = [f for f in feas if E[f] == 1]
        if ones:
            names = []
            for f in ones:
                for nme in bins_by_f.get(f, []):
                    if nme not in names:
                        names.append(nme)
            out.update(Z=ones[0], Z_bins=names)
            quals.append(f"one bin explainable from f = {ffmt(ones[0])}: {', '.join(names)}")
        if cut_f is not None and feas:
            out["F_end"] = feas[-1]
            quals.append(f"ladder ends at f = {ffmt(feas[-1])}")
        out.update(case=5, X=x, label=f"robust up to f = {ffmt(x)}")
    if out["not_evaluable"]:
        quals.append("not evaluable at f = " + ", ".join(ffmt(f) for f in out["not_evaluable"]))
    if quals:
        out["label"] += f" ({'; '.join(quals)})"
    return out


# --------------------------------------------------------------------------------------------
# R1-ERRCAL (README 2.8, T-059): calibration of R1 with the error scale f in the fit
# --------------------------------------------------------------------------------------------
ERRCAL_GENERATOR = "not evaluable (generator)"
ERRCAL_NONFINITE = "not evaluable (non-finite)"
ERRCAL_REPRODUCTION = "not evaluable (reproduction)"


def errcal_label(fs, verdicts, reproduction_ok=True):
    """README 2.8 label of one variant: "at f = 2.0: <verdict>; at f = 2.81: <verdict>" (f in the given
    order; verdicts: f -> the 2.1 verdict at f or a "not evaluable (...)" replacement). The whole label is
    "not evaluable (reproduction)" if check (a) failed."""
    if not reproduction_ok:
        return ERRCAL_REPRODUCTION
    return "; ".join(f"at f = {ffmt(f)}: {verdicts[float(f)]}" for f in fs)


ERRMM_FITS = "not evaluable (fits)"


def errmm_label(pairs, verdicts, reproduction_ok=True):
    """README 2.9 label of one variant: "nulls drawn at f = 1.0: <verdict at F>; nulls drawn at f = 1.5:
    <verdict at F>" (pairs in the given order; verdicts: g -> the verdict or a "not evaluable (...)"
    replacement). The whole label is "not evaluable (reproduction)" if check (a) failed."""
    if not reproduction_ok:
        return ERRCAL_REPRODUCTION
    return "; ".join(f"nulls drawn at f = {ffmt(g)}: {verdicts[float(g)]}" for g, _F in pairs)


def errmm_reading_a(errcal_verdict, errmm_verdict):
    """README 2.9 reading A (table): from R1-ERRCAL's verdict at F and R1-ERRMM's verdict at g."""
    if errmm_verdict not in ("reproduced", "not reproduced", "undetermined"):
        return None                                  # "not evaluable (...)": no reading at that g
    if errcal_verdict == "reproduced":
        return "robust to an f mismatch" if errmm_verdict == "reproduced" else "f-mismatch sensitive"
    if errcal_verdict == "not reproduced":
        if errmm_verdict == "not reproduced":
            return "unchanged"
        if errmm_verdict == "undetermined":
            return "power lost under the null at g"
    return f"case not in the README 2.9 table ({errcal_verdict}, {errmm_verdict})"   # cannot occur (2.9)


def errmm_reading_b(verdicts, failed, ref, nboot, max_fail, threshold=0.80):
    """README 2.9 reading B of one variant: verdicts and failed flags of replicates 0..nboot-1 (a failed
    replicate counts as not equal), ref the verdict compared with. Returns (fraction equal, reading)."""
    nfail = sum(1 for x in failed if x)
    if nfail > max_fail:
        return None, ERRMM_FITS
    frac = sum(1 for v, x in zip(verdicts, failed) if not x and v == ref) / float(nboot)
    return frac, ("stable under resampling" if frac >= threshold - 1e-12 else "unstable")


# ---------------------------------------------------------------------------------------------
# R1-FLOOR (README 2.10, T-067 step 1): labels and readings (pure)
# ---------------------------------------------------------------------------------------------
FLOOR_FIT_FAIL = "not evaluable (fit failure)"
FLOOR_LABELS = {
    ("reproduced", "reproduced"):
        "verdict at 2.81 unchanged (reproduced; uncalibrated: d* and power at this floor not computed)",
    ("not reproduced", "not reproduced"):
        "verdict at 2.81 unchanged (not reproduced, or undetermined: power at this floor not computed)",
    ("reproduced", "not reproduced"):
        "no longer reproduced (not reproduced, or undetermined: power at this floor not computed)",
    ("not reproduced", "reproduced"):
        "changes to reproduced (uncalibrated: d* and power at this floor not computed)",
}


def floor_label(errcal_verdict, verdict):
    """<L> of one floor, relative to R1-ERRCAL's verdict at 2.81 (not to the other floor); verdict None means
    the floor is not evaluable (fit failure)."""
    if verdict is None:
        return FLOOR_FIT_FAIL
    key = (errcal_verdict, verdict)
    if key not in FLOOR_LABELS:
        raise ValueError(f"R1-FLOOR: no label for R1-ERRCAL {errcal_verdict!r} and floor verdict {verdict!r}")
    return FLOOR_LABELS[key]


def floor_variant_label(floors, labels):
    """'floor 0.2 Gyr: <L>; floor 0.3 Gyr: <L>'."""
    return "; ".join(f"floor {ffmt(s)} Gyr: {labels[s]}" for s in floors)


def floor_reading(errcal_verdict, verdicts):
    """README 2.10 reading from R1-ERRCAL's verdict at 2.81 and [(floor, verdict or None)] in floor order
    (None: not evaluable). Returns None if no floor is evaluable."""
    ev = [(s, v) for s, v in verdicts if v is not None]
    if not ev:
        return None
    if len(ev) > 2:
        raise ValueError("R1-FLOOR readings are defined for at most two floors (the formal run has 0.2 and 0.3)")
    if errcal_verdict == "not reproduced":
        rep = [s for s, v in ev if v == "reproduced"]
        if rep:
            return ("uncalibrated change: the dips get deeper at a wider floor (reproduced at floor "
                    + ", ".join(f"{ffmt(s)} Gyr" for s in rep) + "); not a verdict without nulls at that floor")
        return "unchanged"
    if errcal_verdict != "reproduced":
        raise ValueError(f"R1-FLOOR: unexpected R1-ERRCAL verdict {errcal_verdict!r}")
    if len(ev) == 1:
        s, v = ev[0]
        if v == "reproduced":
            return f"not floor-driven up to {ffmt(s)} Gyr (uncalibrated)"
        return f"rests on the floor up to {ffmt(s)} Gyr"
    (s1, v1), (s2, v2) = ev[0], ev[-1]
    if v1 == "reproduced" and v2 == "reproduced":
        return (f"not floor-driven up to {ffmt(s2)} Gyr (a necessary condition only: d* and power at these floors "
                "are not calibrated)")
    if v1 != "reproduced" and v2 != "reproduced":
        return ("rests on the width floor (the loss of 'reproduced' is decided by the data alone; 'not reproduced' "
                "vs 'undetermined' is not)")
    if v1 == "reproduced":
        return f"rests on the floor between {ffmt(s1)} and {ffmt(s2)} Gyr"
    return "floor-sensitive, non-monotone"


# ---------------------------------------------------------------------------------------------
# R1-FLOOR2 (README 2.11, T-067 step 2): labels, p and power (pure)
# ---------------------------------------------------------------------------------------------
FLOOR2_N_SUPPORTED = (50, 30)
FLOOR2_A_REPRO = "the gap-free sharp-edge null reproduces the data's dip"
FLOOR2_A_NOT = "the gap-free sharp-edge null does not reproduce the data's dip"
FLOOR2_B_NARROW = "the data prefer a narrow component beyond floor collapse"
FLOOR2_B_POWER = "undetermined (power)"
FLOOR2_B_COLLAPSE = "consistent with floor collapse"
FLOOR2_NE_DATA = "not evaluable (data fits)"
FLOOR2_NE_GEN = "not evaluable (generator)"
FLOOR2_NE_FITS = "not evaluable (fits)"
FLOOR2_NE_NONFINITE = "not evaluable (non-finite)"
FLOOR2_NE_INCOMPLETE = "not evaluable (incomplete)"


def floor2_m(n):
    """README 2.11 label A: the count needed out of n mocks (3 of 50, 2 of 30); None for other n."""
    return {50: 3, 30: 2}.get(int(n))


def floor2_q_s(ds_valley, rank=3):
    """The rank-th smallest d among mocks with a valley (2.1); None if fewer than rank have a valley."""
    x = sorted(float(d) for d in ds_valley)
    return x[rank - 1] if len(x) >= rank else None


def floor2_label_a(n, gen_fail, nonfinite, count, incomplete=False):
    """README 2.11 label A of one (g, variant, bin) from its e = r*tau set: unsupported n -> None (takes
    precedence); then generator failure, an incomplete set without a generator failure, non-finite results; then
    the count rule (at least m mocks with a valley and d <= the data's d)."""
    m = floor2_m(n)
    if m is None:
        return None
    if gen_fail:
        return FLOOR2_NE_GEN
    if incomplete:
        return FLOOR2_NE_INCOMPLETE
    if nonfinite:
        return FLOOR2_NE_NONFINITE
    return FLOOR2_A_REPRO if count >= m else FLOOR2_A_NOT


def floor2_reading_a(matched, labels_by_g):
    """README 2.11 reading A for the deciding bin of one variant. matched: the null's match flag; labels_by_g:
    [(g, label A or None)] in g order. Returns None (no reading) or the reading."""
    if not matched:
        return None
    ev = [(g, lab) for g, lab in labels_by_g if lab in (FLOOR2_A_REPRO, FLOOR2_A_NOT)]
    if not ev:
        return None
    note = "" if len(ev) == len(labels_by_g) else " (read with g = " + ", ".join(ffmt(g) for g, _ in ev) + " only)"
    rep = [g for g, lab in ev if lab == FLOOR2_A_REPRO]
    if rep:
        return ("the deciding dip is what over-deconvolving this gap-free sharp-edge latent gives at g = "
                + ", ".join(ffmt(g) for g in rep) + "; the variant's 'reproduced at 2.81' is not evidence for a gap" + note)
    return ("this gap-free sharp-edge latent does not produce the dip (no dip between the flanking peaks is needed "
            "to explain it)" + note)


def floor2_p(t_data, t_wide):
    """One-sided p = (1 + #{wide-truth T >= t_data}) / (n_w + 1)."""
    t = [float(x) for x in t_wide]
    return (1 + sum(1 for x in t if x >= float(t_data))) / (len(t) + 1)


def floor2_power(t_narrow, t_wide, alpha=0.05):
    """Fraction of narrow-truth mocks whose own p (against the wide-truth null) is below alpha."""
    tn = [float(x) for x in t_narrow]
    if not tn:
        return None
    return sum(1 for x in tn if floor2_p(x, t_wide) < alpha) / len(tn)


def floor2_label_b(n, data_fail, gen_fail, n_fail_max, max_fail, p, power, alpha=0.05, power_needed=0.80):
    """README 2.11 label B, in order: unsupported n -> None; data fits; generator; fits (more than max_fail
    failed mocks in a set); p < alpha; power < power_needed; otherwise consistent with floor collapse."""
    if floor2_m(n) is None:
        return None
    if data_fail:
        return FLOOR2_NE_DATA
    if gen_fail:
        return FLOOR2_NE_GEN
    if n_fail_max > max_fail:
        return FLOOR2_NE_FITS
    if p < alpha:
        return FLOOR2_B_NARROW
    if power is None or power < power_needed:
        return FLOOR2_B_POWER
    return FLOOR2_B_COLLAPSE


def floor2_reading_b(label, pinned):
    """README 2.11 reading B (deciding bin of term N and Full)."""
    if label not in (FLOOR2_B_NARROW, FLOOR2_B_COLLAPSE, FLOOR2_B_POWER):
        return None
    r = {FLOOR2_B_NARROW: "the dip is not explained by floor collapse alone; R1-FLOOR's 'rests on the width floor' "
                          "describes the K = 4 rule rather than the data",
         FLOOR2_B_COLLAPSE: "a wide old component explains the data as well as a narrow one, so the 2.81 'reproduced' "
                            "rests on the old-side floor",
         FLOOR2_B_POWER: "the test cannot tell the two truths apart at this sample size"}[label]
    if pinned:
        r += ("; the data's stage-2 fit is pinned (part of the old population sits at the split as a narrow young "
              "component), so T5_old understates the cost of widening it")
    return r
