"""R6-SHUF-KA3-KNN2 (README section 2.12, T-068): the referee's test (e) before any flow test on the edge surrogate.

Project-environment side only (numpy/scipy; no TensorFlow, no flows). Five samples, each with the variants D6, DS
and D5 (README 2.8), N = r6_n rows per seed, and the study's kNN estimator (flowshift.knn_nsigma_multi) at
k in {20, 50, 100, 200}:
  data  the data's rows, built exactly as R6-SHUF's kNN job (flowshift.run_job "knn"): flowshift.variant_difference
        on the cached chains' columns (R6's order) and weights, with R6-SHUF's offsets and prior, at seeds 0-19;
        D5 = the "none" rows with the Sigma m_nu column deleted. Check (a): seeds 0-4 at k = 20 and 100 reproduce
        results/r6_shuf.json's knn.per_seed (keys "none", "S", "5d") within 1e-9;
  P, E  R6-SHUF-KA3-KNN's plain and edge surrogates (r6ka3.edge_rows, same streams), seeds 30-49;
  Pd, Ed  discreteness-matched: per side a finite pool of the chain's size drawn from the surrogate (Pd:
        flowshift.sur_sample; Ed: r6ka3.truncated_draws with the side's cut), DES pool from default_rng(o_D + k),
        CMB pool from default_rng(o_C + k); the pools get the chain's own weight vectors, permuted with ONE
        generator default_rng(o_W + k) (DES weights first, then CMB weights); the rows are then drawn from the pools
        by the same function as the data's rows (flowshift.variant_difference at seed k with R6-SHUF's offsets and
        prior; the same DS permutation and D5 column drop). (o_D, o_C, o_W) = r6_ka3_knn2_offsets.

Units. The surrogate lives in standardised units z = (x - center) / scale. The pools of Pd and Ed are converted to
the chains' physical units, x = center + scale * z (columns in R6's order, which is the surrogate's column order;
checked), before the resampling, so Pd and Ed go through exactly the code path of the data. Their difference rows
are then scale * (z_D - z_C) up to rounding (the centre cancels), the same units as P and E (r6ka3.edge_rows
multiplies by the scale). The kNN n_sigma is invariant under this linear map anyway (it whitens with the sample
covariance), so the choice only matters at the rounding level.

Readings 1-3 (README 2.12) are descriptive; the decision on T-068's flow part is reading 3. It does not import
run.py; run.py passes PARAMS in. results/r6_shuf.json is read, never written.
"""
import json
import math
import time
from pathlib import Path

import numpy as np

import r6ka3

MNU = r6ka3.MNU                         # Sigma m_nu column in R6's order (2)
MNU_NAME = "mnu"
VARIANTS = (("D6", "none"), ("DS", "S"), ("D5", "5d"))    # (name, data key; flowshift variant, "5d" = none minus mnu)
SUR_VARIANT = {"D6": "6", "DS": "S", "D5": "5"}           # r6ka3.edge_rows variant names
SAMPLES = ("data", "P", "E", "Pd", "Ed")
CHECK_SEEDS = [0, 1, 2, 3, 4]
CHECK_K = [20, 100]
CHECK_TOL = 1e-9
K_PRIMARY = 100
K_SLOPE = (20, 200)                     # slope s = n(k = 20) - n(k = 200)

NE = "not evaluable"
NE_DATA = "not evaluable (data reproduction)"
EXPLAINS = "discreteness explains the data's k-dependence"
NOT_EXPLAINS = "discreteness does not explain it"
UNDETERMINED = "undetermined"
NO_GAP = "no gap at matched discreteness"
GAP = "gap"
RUN = "run the flow test on E"
NOT_RUN = "flow part not run: T-068 closes with this test (the flow part is not worth running)"
NOT_DECIDED = "not decided (not evaluable)"
REASON_NO_GAP = ("no gap at matched discreteness in D6 and DS: the gap of section 2.11 was discreteness, and a flow "
                 "test on E would test nothing the data need")


def _finite(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def seed_list(rng_pair):
    """PARAMS seeds are written as an inclusive range [first, last]."""
    a, b = (int(x) for x in rng_pair)
    if b - a < 1:
        raise ValueError(f"at least two seeds are needed (got {list(rng_pair)})")
    return list(range(a, b + 1))


# ------------------------------------------------------------------ inputs ----
def check_record(path, n):
    """results/r6_shuf.json's knn record for check (a): k [20, 100], seeds 0-4 with the keys "none", "S", "5d" as
    finite pairs, settings r6_n equal to N. Also returns the recorded parameter order. Never writes."""
    path = Path(path)
    if not path.exists():
        return {"ok": False, "reason": "results/r6_shuf.json missing"}
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        return {"ok": False, "reason": f"results/r6_shuf.json unreadable ({type(exc).__name__})"}
    knn = d.get("knn")
    if not isinstance(knn, dict) or not isinstance(knn.get("per_seed"), dict):
        return {"ok": False, "reason": "results/r6_shuf.json has no knn record"}
    if list(knn.get("k") or []) != CHECK_K:
        return {"ok": False, "reason": f"knn k {knn.get('k')} is not {CHECK_K}"}
    settings = d.get("settings") if isinstance(d.get("settings"), dict) else {}
    if settings.get("r6_n") != n:
        return {"ok": False, "reason": f"r6_shuf settings r6_n {settings.get('r6_n')} differs from N = {n}"}
    per = {}
    for s in CHECK_SEEDS:
        row = knn["per_seed"].get(str(s))
        if not isinstance(row, dict):
            return {"ok": False, "reason": f"knn seed {s} missing"}
        for _, key in VARIANTS:
            v = row.get(key)
            if not isinstance(v, list) or len(v) != len(CHECK_K) or not all(_finite(x) for x in v):
                return {"ok": False, "reason": f"knn seed {s} variant {key!r} missing or not finite"}
        per[str(s)] = {key: [float(x) for x in row[key]] for _, key in VARIANTS}
    return {"ok": True, "per_seed": per, "parameters": d.get("parameters"),
            "offsets": settings.get("r6_shuf_seed_offsets"), "prior": settings.get("r6_shuf_prior")}


def data_chains(arrays, short):
    """The chains exactly as R6-SHUF's kNN job reads them (flowshift._shuf_arrays): the columns in R6's order
    (short names), stacked from r6flow.columns' 'des_<c>' / 'cmb_<c>' arrays, with 'des_w' / 'cmb_w'."""
    if MNU_NAME not in short:
        return {"ok": False, "reason": "no Sigma m_nu column in the full-space parameter set"}
    xa = np.column_stack([arrays["des_" + c] for c in short])
    xb = np.column_stack([arrays["cmb_" + c] for c in short])
    return {"ok": True, "xa": xa, "wa": arrays["des_w"], "xb": xb, "wb": arrays["cmb_w"],
            "col": short.index(MNU_NAME), "columns": list(short)}


# ------------------------------------------------------------------ rows ----
def rows(ch, n, seed, key, offsets, prior, flowshift):
    """One variant's rows from a chain pair (the data, or Pd/Ed's pools), exactly as flowshift.run_job("knn"):
    "none" and "S" through variant_difference; "5d" the "none" rows with the Sigma m_nu column deleted."""
    if key == "5d":
        d = flowshift.variant_difference(ch["xa"], ch["wa"], ch["xb"], ch["wb"], n, seed, "none", ch["col"],
                                         offsets, prior)
        return np.delete(d, ch["col"], axis=1)
    if key not in ("none", "S"):
        raise ValueError(f"unknown variant {key!r}")
    return flowshift.variant_difference(ch["xa"], ch["wa"], ch["xb"], ch["wb"], n, seed, key, ch["col"],
                                        offsets, prior)


def matched_pools(sur, chains, seed, offsets, edge, des_cut, cmb_cut, flowshift):
    """README 2.12 Pd (edge False) or Ed (edge True) pools at a seed, in the chains' physical units, with the
    chains' own weights permuted. DES pool: default_rng(offsets[0] + seed); CMB pool: default_rng(offsets[1] + seed);
    weights: one default_rng(offsets[2] + seed), DES permutation first. Pool sizes equal the chain sizes."""
    mx = sur["mixtures"]
    na, nb = len(chains["wa"]), len(chains["wb"])
    ga = np.random.default_rng(offsets[0] + seed)
    gb = np.random.default_rng(offsets[1] + seed)
    acc = None
    if edge:
        za, acc_a = r6ka3.truncated_draws(mx["des_3x2pt"], na, ga, *des_cut, flowshift)
        zb, acc_b = r6ka3.truncated_draws(mx["cmb"], nb, gb, *cmb_cut, flowshift)
        acc = {"des": acc_a, "cmb": acc_b}
    else:
        za = flowshift.sur_sample(mx["des_3x2pt"], na, ga)
        zb = flowshift.sur_sample(mx["cmb"], nb, gb)
    c, s = np.asarray(sur["center"], dtype=float), np.asarray(sur["scale"], dtype=float)
    gw = np.random.default_rng(offsets[2] + seed)
    wa = np.asarray(chains["wa"], dtype=float)[gw.permutation(na)]
    wb = np.asarray(chains["wb"], dtype=float)[gw.permutation(nb)]
    return {"xa": c + s * za, "wa": wa, "xb": c + s * zb, "wb": wb, "col": chains["col"]}, acc


def repeated_fraction(x):
    """Fraction of rows equal to an earlier row (N minus the number of distinct rows, over N)."""
    return float(1.0 - len(np.unique(x, axis=0)) / len(x))


# ------------------------------------------------------------------ check (a) ----
def check_a(computed, record, tol=CHECK_TOL):
    """computed[seed][key] = [n(k=20), n(k=100)] at seeds 0-4; passes if every value is within tol of the record."""
    worst, bad = 0.0, []
    for s in CHECK_SEEDS:
        for _, key in VARIANTS:
            got = computed.get(str(s), {}).get(key)
            exp = record["per_seed"][str(s)][key]
            if got is None or len(got) != len(exp):
                bad.append(f"seed {s} {key}: missing")
                continue
            for kk, a, b in zip(CHECK_K, got, exp):
                d = abs(a - b) if _finite(a) else math.inf
                worst = max(worst, d)
                if not d <= tol:
                    bad.append(f"seed {s} {key} k={kk}: {a!r} vs {b!r}")
    return {"ok": not bad, "max_abs_diff": worst, "tol": tol, "mismatches": bad[:20]}


# ------------------------------------------------------------------ readouts ----
def _stats(v):
    v = np.asarray(v, dtype=float)
    sd = float(v.std(ddof=1)) if len(v) > 1 else math.nan
    return {"mean": float(v.mean()), "sd": sd, "se": sd / math.sqrt(len(v)), "n": int(len(v))}


def slopes(values):
    """Per-seed slope n(k=20) - n(k=200) from values[str(k)] lists."""
    a, b = (np.asarray(values[str(k)], dtype=float) for k in K_SLOPE)
    return (a - b).tolist()


def paired(x, y):
    """Delta = y - x by seed index, its mean and paired standard error s(Delta)/sqrt(n)."""
    d = np.asarray(y, dtype=float) - np.asarray(x, dtype=float)
    st = _stats(d)
    return {"delta": d.tolist(), "mean": st["mean"], "sigma": st["se"]}


def reading1(s_data, s_pd, s_p):
    """README 2.12 reading 1 (D6): the data's mean slope against Pd's and P's, each with the combined standard
    error sqrt(se_data^2 + se_X^2). 'Within 2' is |difference| <= 2 combined SE; 'more than 2' is > 2."""
    d, pd, p = _stats(s_data), _stats(s_pd), _stats(s_p)
    out = {"data": d, "Pd": pd, "P": p}
    for name, x in (("Pd", pd), ("P", p)):
        cse = math.sqrt(d["se"] ** 2 + x["se"] ** 2)
        out[f"diff_{name}"] = d["mean"] - x["mean"]
        out[f"cse_{name}"] = cse
        out[f"z_{name}"] = abs(d["mean"] - x["mean"]) / cse if cse > 0 else math.inf
    near_pd = abs(out["diff_Pd"]) <= 2 * out["cse_Pd"]
    far_pd = abs(out["diff_Pd"]) > 2 * out["cse_Pd"]
    far_p = abs(out["diff_P"]) > 2 * out["cse_P"]
    out["reading"] = EXPLAINS if (near_pd and far_p) else NOT_EXPLAINS if (far_pd and far_p) else UNDETERMINED
    return out


def reading2(data, pd, ed):
    """README 2.12 reading 2 for one variant at k = 100: G = m(data) - m(Pd) with the combined (unpaired) standard
    error sqrt(s_data^2/n_data + s_Pd^2/n_Pd); M = sign(G) (m(Ed) - m(Pd)) with the paired sigma = s(Ed - Pd)/sqrt(n);
    c = M / |G| only if |G| > 2 combined SE, otherwise 'no gap at matched discreteness'."""
    sd, sp, se_ = _stats(data), _stats(pd), _stats(ed)
    G = sd["mean"] - sp["mean"]
    cse = math.sqrt(sd["se"] ** 2 + sp["se"] ** 2)
    pr = paired(pd, ed)
    sgn = 1.0 if G > 0 else -1.0 if G < 0 else 0.0
    M = sgn * (se_["mean"] - sp["mean"])
    out = {"data_mean": sd["mean"], "data_sd": sd["sd"], "Pd_mean": sp["mean"], "Pd_sd": sp["sd"],
           "Ed_mean": se_["mean"], "Ed_sd": se_["sd"], "G": G, "cse": cse, "M": M, "sigma": pr["sigma"],
           "delta": pr["delta"]}
    if abs(G) > 2 * cse:
        out.update(outcome=GAP, c=M / abs(G))
    else:
        out.update(outcome=NO_GAP, c=None)
    return out


def decision(r2, c_min):
    """README 2.12 reading 3: the flow test on E is run only if, at k = 100, M > 2 sigma and c >= c_min for D6 and
    for DS. Otherwise not run; 'no gap at matched discreteness' in D6 and DS has its own reason."""
    why, ok = {}, True
    for v in ("D6", "DS"):
        o = r2[v]
        if o["outcome"] == NO_GAP:
            why[v], ok = NO_GAP, False
            continue
        parts = []
        if not o["M"] > 2 * o["sigma"]:
            parts.append(f"M = {o['M']:.3f} <= 2 sigma = {2 * o['sigma']:.3f}")
        if not o["c"] >= c_min:
            parts.append(f"c = {o['c']:.3f} < {c_min}")
        why[v] = "; ".join(parts) if parts else f"M = {o['M']:.3f} > 2 sigma, c = {o['c']:.3f} >= {c_min}"
        ok = ok and not parts
    if ok:
        return {"run_flow_part": True, "decision": RUN,
                "reason": "the edge closes at least half of the gap at the data's discreteness in D6 and DS "
                          f"(D6: {why['D6']}; DS: {why['DS']})", "per_variant": why}
    if why["D6"] == NO_GAP and why["DS"] == NO_GAP:
        reason = REASON_NO_GAP
    else:
        reason = ("the edge does not close at least half of the gap at the data's discreteness in both D6 and DS "
                  f"(not in both; per variant: D6: {why['D6']}; DS: {why['DS']})")
    return {"run_flow_part": False, "decision": NOT_RUN, "reason": reason, "per_variant": why}


# ------------------------------------------------------------------ run ----
def run(sur, chains, record, n, seeds_data, seeds_sur, ks, ka2_offsets, offsets, shuf_offsets, prior, des_range,
        cmb_min, c_min, flowshift, log=print):
    """All of README 2.12 given the inputs. Order: k values, the surrogate's hash, the data record, the chains; the
    data at seeds 0-4 and check (a) before anything else is computed; then the remaining data seeds, P, E, Pd, Ed;
    then the readouts and readings 1-3. sur: r6ka3.load (with centre); chains: data_chains; record: check_record."""
    ks = [int(k) for k in ks]

    def fail(status, reason, **extra):
        out = {"status": status, "reason": reason, **extra}
        out["summary"] = {"status": status, "reason": reason, "decision": NOT_DECIDED, "run_flow_part": None}
        return out

    for k in (K_PRIMARY, *K_SLOPE, *CHECK_K):
        if k not in ks:
            return fail(NE, f"k = {k} not among r6_ka3_knn2_k")
    if not all(s in seeds_data for s in CHECK_SEEDS):
        return fail(NE, "data seeds do not include 0-4 (check (a))")
    if not sur["ok"]:
        return fail(NE, sur["reason"])
    if not record["ok"]:
        return fail(NE, record["reason"])
    if not chains["ok"]:
        return fail(NE, chains["reason"])
    if list(chains["columns"]) != list(sur["columns"]):
        return fail(NE, f"chain columns {chains['columns']} differ from the surrogate's {sur['columns']}")
    if record.get("parameters") is not None and list(record["parameters"]) != list(chains["columns"]):
        return fail(NE, f"chain columns {chains['columns']} differ from R6-SHUF's {record['parameters']}")
    i100 = [ks.index(k) for k in CHECK_K]
    values = {s: {v: {str(k): [] for k in ks} for v, _ in VARIANTS} for s in SAMPLES}
    repeated = {s: {v: [] for v, _ in VARIANTS} for s in SAMPLES}
    acceptance = {"E": [], "Ed": []}
    kish = lambda w: float(np.sum(w) ** 2 / np.sum(np.asarray(w, float) ** 2))
    record_out = {"values": values, "repeated_fraction": repeated, "acceptance": acceptance,
                  "chains": {"des": {"n": int(len(chains["wa"])), "kish_ess": kish(chains["wa"])},
                             "cmb": {"n": int(len(chains["wb"])), "kish_ess": kish(chains["wb"])}}}
    t0 = time.time()

    def add(sample, v, x):
        if not np.all(np.isfinite(x)):
            raise FloatingPointError(f"non-finite rows ({sample}, {v})")
        try:
            vals = flowshift.knn_nsigma_multi(x, ks)
        except (ValueError, np.linalg.LinAlgError) as e:      # a numerical failure is "not evaluable", as non-finite
            raise FloatingPointError(f"kNN failed ({sample}, {v}): {e}") from None
        if not all(_finite(float(a)) for a in vals):
            raise FloatingPointError(f"non-finite kNN value ({sample}, {v})")
        for k, a in zip(ks, vals):
            values[sample][v][str(k)].append(float(a))
        repeated[sample][v].append(repeated_fraction(x))
        return vals

    try:
        # the data, seeds 0-4 first: check (a)
        computed = {}
        order = CHECK_SEEDS + [s for s in seeds_data if s not in CHECK_SEEDS]
        for i, k in enumerate(order):
            computed[str(k)] = {}
            for v, key in VARIANTS:
                vals = add("data", v, rows(chains, n, k, key, shuf_offsets, prior, flowshift))
                computed[str(k)][key] = [float(vals[j]) for j in i100]
            log(f"R6-SHUF-KA3-KNN2: data seed {k} done ({time.time() - t0:.0f} s)")
            if i == len(CHECK_SEEDS) - 1:
                ca = check_a(computed, record)
                record_out["check_a"] = ca
                log(f"R6-SHUF-KA3-KNN2: check (a) {'passed' if ca['ok'] else 'failed'} "
                    f"(max |diff| {ca['max_abs_diff']:.3g})")
                if not ca["ok"]:
                    return fail(NE_DATA, "check (a): the data's kNN values at seeds 0-4 do not reproduce "
                                         "results/r6_shuf.json within 1e-9", **record_out)
        # reorder the data's values to seed order (seeds_data order)
        pos = {k: i for i, k in enumerate(order)}
        for v, _ in VARIANTS:
            for k in ks:
                lst = values["data"][v][str(k)]
                values["data"][v][str(k)] = [lst[pos[s]] for s in seeds_data]
            lst = repeated["data"][v]
            repeated["data"][v] = [lst[pos[s]] for s in seeds_data]
        des_cut = r6ka3.mnu_bounds_z(sur, des_range[0], des_range[1])
        cmb_cut = r6ka3.mnu_bounds_z(sur, cmb_min, None)
        inf = (-math.inf, math.inf)
        for k in seeds_sur:
            for v, _ in VARIANTS:
                x, _acc = r6ka3.edge_rows(sur, n, k, ka2_offsets, SUR_VARIANT[v], inf, inf, flowshift)
                add("P", v, x)
                x, acc = r6ka3.edge_rows(sur, n, k, ka2_offsets, SUR_VARIANT[v], des_cut, cmb_cut, flowshift)
                if v == "D6":
                    acceptance["E"].append({"seed": k, "des": acc["des"]["fraction"], "cmb": acc["cmb"]["fraction"]})
                add("E", v, x)
            for sample, edge in (("Pd", False), ("Ed", True)):
                pools, acc = matched_pools(sur, chains, k, offsets, edge, des_cut, cmb_cut, flowshift)
                if edge:
                    acceptance["Ed"].append({"seed": k, "des": acc["des"]["fraction"],
                                             "cmb": acc["cmb"]["fraction"]})
                for v, key in VARIANTS:
                    add(sample, v, rows(pools, n, k, key, shuf_offsets, prior, flowshift))
            log(f"R6-SHUF-KA3-KNN2: surrogate seed {k} done ({time.time() - t0:.0f} s)")
    except FloatingPointError as exc:
        return fail(NE, str(exc), **record_out)
    record_out["seconds"] = round(time.time() - t0, 1)

    # readouts
    kp = str(K_PRIMARY)
    stats = {s: {v: {str(k): _stats(values[s][v][str(k)]) for k in ks} for v, _ in VARIANTS} for s in SAMPLES}
    slope = {s: {v: slopes(values[s][v]) for v, _ in VARIANTS} for s in SAMPLES}
    slope_stats = {s: {v: _stats(slope[s][v]) for v, _ in VARIANTS} for s in SAMPLES}
    rep_mean = {s: {v: float(np.mean(repeated[s][v])) for v, _ in VARIANTS} for s in SAMPLES}
    pairs = {f"{b}-{a}": {v: {str(k): paired(values[a][v][str(k)], values[b][v][str(k)]) for k in ks}
                          for v, _ in VARIANTS} for a, b in (("Pd", "Ed"), ("P", "E"))}
    r1 = reading1(slope["data"]["D6"], slope["Pd"]["D6"], slope["P"]["D6"])
    r2 = {v: reading2(values["data"][v][kp], values["Pd"][v][kp], values["Ed"][v][kp]) for v, _ in VARIANTS}
    dec = decision(r2, c_min)
    out = {"status": "evaluated", "reason": None, **record_out, "stats": stats, "slopes": slope,
           "slope_stats": slope_stats, "repeated_fraction_mean": rep_mean, "paired": pairs,
           "reading1": r1, "reading2": r2, "reading3": dec,
           "note": "descriptive; the kNN estimator is not calibrated (README 2.8); seeds: data "
                   f"{seeds_data[0]}-{seeds_data[-1]}, surrogates {seeds_sur[0]}-{seeds_sur[-1]}"}
    out["summary"] = {"status": "evaluated", "check_a": record_out["check_a"]["ok"],
                      "reading1": r1["reading"],
                      "reading2": {v: {"outcome": r2[v]["outcome"], "G": r2[v]["G"], "M": r2[v]["M"],
                                       "sigma": r2[v]["sigma"], "c": r2[v]["c"]} for v in r2},
                      "decision": dec["decision"], "run_flow_part": dec["run_flow_part"], "reason": dec["reason"]}
    return out
