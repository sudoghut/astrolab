"""R6-SHUF-KA3-KNN (README section 2.11, T-068 kNN part): a kNN pre-check of an edge-preserving surrogate.

Project-environment side only (numpy/scipy; no TensorFlow, no flows). The committed surrogate (surrogate_t063.json,
README 2.10) is truncated by rejection in Sigma m_nu: the DES side to [0.06, 0.6] eV, the CMB side to >= 0.06 eV (E),
or the DES side only (E_D). The study's kNN estimator (flowshift.knn_nsigma_multi, README 2.8) is applied to the
plain surrogate P (exactly R6-SHUF-KA2's training rows), E and E_D at five seeds; the movement of E relative to P
toward the recorded data kNN mean (results/r6_shuf.json, read, never written) gives a descriptive label. It does not
import run.py; run.py passes PARAMS in.
"""
import json
import math
import time
from pathlib import Path

import numpy as np
from scipy.special import ndtr

import r6ka2

MNU = 2                                  # Sigma m_nu column in R6's order (flowshift.SUR_MNU)
VARIANTS = (("D6", "6", "none"), ("DS", "S", "S"), ("D5", "5", "5d"))   # (name, surrogate variant, data key)
DATA_SEEDS = ["0", "1", "2", "3", "4"]
DATA_K = [20, 100]
K_PRIMARY = 100
PHI_EPS = 1e-3

NE = "not evaluable"
TOWARD = "the edge moves kNN n_σ toward the data"
NOMOVE = "no movement"
MIXED = "mixed"
P_IN_SCATTER = "none (P within the data's scatter)"

# The R6-SHUF-KA2 referee's kNN values on the plain surrogate's training rows (seeds 25 and 26; k = 20, 100),
# computed outside the run (README 2.11 "Seen before"); reported next to ours, not used by any rule.
REFEREE_PLAIN = {"source": "R6-SHUF-KA2 referee (2026-11-24), outside the run",
                 "25": {"D6": [1.36, 1.32], "DS": [0.77, 0.72], "D5": [0.18, 0.36]},
                 "26": {"D6": [1.38, 1.31], "DS": [0.84, 0.78], "D5": [0.40, 0.32]}}


# ------------------------------------------------------------------ inputs ----
def load(path, sha256):
    """The committed surrogate (hash checked by r6ka2.load_surrogate) with its centre, needed for physical Sigma m_nu."""
    sur = r6ka2.load_surrogate(path, sha256)
    if sur["ok"]:
        sur["center"] = json.loads(Path(path).read_text(encoding="utf-8"))["center"]
    return sur


def check_data_knn(path, n):
    """README 2.11 rule 1 on results/r6_shuf.json's kNN record: k [20, 100], seeds 0-4, the three variants with
    finite values for every seed and k, and settings r6_n equal to N. Returns the per-variant values at k = 100."""
    path = Path(path)
    if not path.exists():
        return {"ok": False, "reason": "results/r6_shuf.json missing"}
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        return {"ok": False, "reason": f"results/r6_shuf.json unreadable ({exc})"}
    knn = d.get("knn")
    if not isinstance(knn, dict) or not isinstance(knn.get("per_seed"), dict):
        return {"ok": False, "reason": "results/r6_shuf.json has no knn record"}
    if list(knn.get("k") or []) != DATA_K:
        return {"ok": False, "reason": f"knn k {knn.get('k')} is not {DATA_K}"}
    if sorted(knn["per_seed"]) != DATA_SEEDS:
        return {"ok": False, "reason": f"knn seeds {sorted(knn['per_seed'])} are not 0-4"}
    settings = d.get("settings") if isinstance(d.get("settings"), dict) else {}
    if settings.get("r6_n") != n:
        return {"ok": False, "reason": f"r6_shuf settings r6_n {settings.get('r6_n')} differs from N = {n}"}
    vals = {}
    for name, _, key in VARIANTS:
        rows = []
        for s in DATA_SEEDS:
            v = knn["per_seed"][s].get(key)
            if not isinstance(v, list) or len(v) != len(DATA_K) or not all(_finite(x) for x in v):
                return {"ok": False, "reason": f"knn seed {s} variant {key!r} missing or not finite"}
            rows.append(float(v[DATA_K.index(K_PRIMARY)]))
        vals[name] = rows
    return {"ok": True, "values": vals}


def _finite(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


# ------------------------------------------------------------- the sampler ----
def mnu_bounds_z(sur, lo, hi):
    """Physical Sigma m_nu bounds -> the surrogate's standardised units (z = (m - centre) / scale)."""
    c, s = float(sur["center"][MNU]), float(sur["scale"][MNU])
    return (-math.inf if lo is None else (lo - c) / s), (math.inf if hi is None else (hi - c) / s)


def expected_acceptance(m, lo_z, hi_z):
    """Closed-form fraction of a mixture's Sigma m_nu marginal inside [lo_z, hi_z] (full precision)."""
    w = np.asarray(m["w"], dtype=float)
    mu = np.asarray(m["mu"], dtype=float)[:, MNU]
    sd = np.sqrt(np.sum(np.asarray(m["L"], dtype=float)[:, MNU, :] ** 2, axis=1))
    return float(np.sum(w * (ndtr((hi_z - mu) / sd) - ndtr((lo_z - mu) / sd))))


def truncated_draws(m, n, rng, lo_z, hi_z, flowshift):
    """README 2.11 sampler for one side: blocks of n rows from sur_sample(m, n, rng), the rows inside the cut kept in
    draw order until at least n are kept; the first n are returned. Acceptance = kept / drawn over all blocks."""
    kept, n_kept, n_drawn = [], 0, 0
    while n_kept < n:
        x = flowshift.sur_sample(m, n, rng)
        n_drawn += n
        ok = (x[:, MNU] >= lo_z) & (x[:, MNU] <= hi_z)
        kept.append(x[ok])
        n_kept += int(ok.sum())
    acc_total = sum(len(b) for b in kept)
    return np.concatenate(kept)[:n], {"accepted": acc_total, "drawn": n_drawn, "fraction": acc_total / n_drawn}


def edge_rows(sur, n, k, offsets, variant, cut_des, cut_cmb, flowshift):
    """The variant's rows at seed k in R6's units (as flowshift.sur_train_rows): DES blocks then CMB blocks from
    default_rng(offsets[0] + k), the (S) permutation of the accepted DES Sigma m_nu column from
    default_rng(offsets[1] + k). cut_* = (lo_z, hi_z); (-inf, inf) on both sides reproduces sur_train_rows."""
    if variant not in ("6", "S", "5"):
        raise ValueError(f"unknown variant {variant!r}")
    mx = sur["mixtures"]
    rng = np.random.default_rng(offsets[0] + k)
    a, acc_d = truncated_draws(mx["des_3x2pt"], n, rng, *cut_des, flowshift)
    c, acc_c = truncated_draws(mx["cmb"], n, rng, *cut_cmb, flowshift)
    if variant == "S":
        a[:, MNU] = a[np.random.default_rng(offsets[1] + k).permutation(n), MNU]
    d = a - c
    scale = np.asarray(sur["scale"], dtype=float)
    if variant == "5":
        d, scale = np.delete(d, MNU, axis=1), np.delete(scale, MNU)
    return d * scale, {"des": acc_d, "cmb": acc_c}


# ------------------------------------------------------------- evaluation ----
def outcome(p, e, data):
    """Per-variant outcome (README 2.11 rule 2) from the five-seed P and E values and the data's recorded values
    (k = 100). Paired sigma from Delta's own scatter; linear movement M; the direction is defined only when P is
    clearly separated from the data's mean."""
    p, e, data = (np.asarray(x, dtype=float) for x in (p, e, data))
    m, s_data = float(data.mean()), float(data.std(ddof=1))
    se_data = s_data / math.sqrt(len(data))
    pbar, ebar = float(p.mean()), float(e.mean())
    delta = e - p
    sigma = float(delta.std(ddof=1)) / math.sqrt(len(delta))
    sigma_unpaired = math.sqrt(p.std(ddof=1) ** 2 / len(p) + e.std(ddof=1) ** 2 / len(e))
    gap = m - pbar
    out = {"data_mean": m, "data_sd": s_data, "data_se": se_data, "P_mean": pbar, "P_sd": float(p.std(ddof=1)),
           "E_mean": ebar, "E_sd": float(e.std(ddof=1)), "delta": delta.tolist(), "sigma_paired": sigma,
           "sigma_unpaired": sigma_unpaired, "gap": gap, "d_P": abs(gap), "d_E": abs(m - ebar)}
    if abs(gap) <= 2 * se_data:
        out.update(M=None, overshoot=None, outcome=P_IN_SCATTER)
        return out
    sgn = 1.0 if gap > 0 else -1.0
    M = sgn * (ebar - pbar)
    out["M"] = M
    out["overshoot"] = bool(sgn * (ebar - m) > 0)
    out["outcome"] = "toward" if M > 2 * sigma else "away" if M < -2 * sigma else "none"
    return out


def label(outcomes):
    """README 2.11 rule 3 from the three per-variant outcomes (both kinds of 'none' count as 'none')."""
    o = {v: outcomes[v]["outcome"] for v, _, _ in VARIANTS}
    if all(x == "toward" for x in o.values()):
        return TOWARD
    if all(x in ("none", P_IN_SCATTER) for x in o.values()):
        return NOMOVE
    return f"{MIXED} (D6: {o['D6']}, DS: {o['DS']}, D5: {o['D5']})"


def phi_knn(n6, ns, n5):
    """phi_kNN = (n6 - nS)/(n6 - n5), omitted (with the reason) if |n6 - n5| < 1e-3 or a value is non-finite."""
    if not all(_finite(x) for x in (n6, ns, n5)):
        return {"value": None, "reason": "a value is non-finite"}
    if abs(n6 - n5) < PHI_EPS:
        return {"value": None, "reason": "|n6 - n5| < 1e-3"}
    return {"value": (n6 - ns) / (n6 - n5), "reason": None}


def reading(lab, outcomes):
    """README 2.11: the reading for T-068's flow part."""
    if lab == NE:
        return "none (not evaluable)"
    if lab == TOWARD:
        return "a flow known-answer test on E is worth running"
    if lab == NOMOVE:
        return "the Sigma m_nu edge is not what shortens the surrogate's difference; a flow test on E would mostly repeat R6-SHUF-KA2"
    toward = [v for v, _, _ in VARIANTS if outcomes[v]["outcome"] == "toward"]
    if toward:
        return f"a flow test on E is worth running, read only for {', '.join(toward)}"
    return "no flow test on E"


# ------------------------------------------------------------------- run ----
def run(sur, data, n, seeds, ks, offsets, des_range, cmb_min, accept_tol, flowshift, log=print):
    """All of README 2.11 given the inputs. Rule 1 in the README's order: the surrogate's hash (sur), E's sampler with
    infinite cuts against sur_train_rows, the data kNN record (data); then, draw by draw, the acceptance fraction
    (checked before that draw's kNN call) and the kNN values' finiteness. Then the outcomes and the label."""
    def fail(reason, **extra):
        out = {"label": NE, "reason": reason, "referee_plain": REFEREE_PLAIN, **extra}
        out["summary"] = {"label": NE, "reason": reason}
        return out

    if K_PRIMARY not in list(ks):
        return fail(f"k = {K_PRIMARY} not among r6_ka3_knn_k")
    if not sur["ok"]:
        return fail(sur["reason"])
    inf = (-math.inf, math.inf)
    ka2 = {"mixtures": sur["mixtures"], "scale": sur["scale"], "offsets": list(offsets)}
    k0 = seeds[0]
    for v in ("6", "S", "5"):
        mine, _ = edge_rows(sur, n, k0, offsets, v, inf, inf, flowshift)
        ref = flowshift.sur_train_rows(ka2, n, v, k0)
        if mine.shape != ref.shape or not np.array_equal(mine, ref):
            return fail(f"E's sampler with infinite cuts at seed {k0} differs from sur_train_rows ({v})")
    if not data["ok"]:
        return fail(data["reason"])
    des_cut = mnu_bounds_z(sur, des_range[0], des_range[1])
    cmb_cut = mnu_bounds_z(sur, cmb_min, None)
    expect = {"des": expected_acceptance(sur["mixtures"]["des_3x2pt"], *des_cut),
              "cmb": expected_acceptance(sur["mixtures"]["cmb"], *cmb_cut)}
    surrogates = {"P": (inf, inf), "E": (des_cut, cmb_cut), "E_D": (des_cut, inf)}
    expect_of = {"E": expect, "E_D": {"des": expect["des"], "cmb": 1.0}}
    values = {s: {name: {str(kk): [] for kk in ks} for name, _, _ in VARIANTS} for s in surrogates}
    acceptance = {s: [] for s in ("E", "E_D")}
    record = {"expected_acceptance": expect_of, "acceptance": acceptance, "values": values,
              "data_values_k100": data["values"]}
    t0 = time.time()
    for s, (cd, cc) in surrogates.items():
        for k in seeds:
            for name, v, _ in VARIANTS:
                rows, acc = edge_rows(sur, n, k, offsets, v, cd, cc, flowshift)
                if s != "P" and v == "6":
                    a = {"seed": k, **{side: acc[side]["fraction"] for side in ("des", "cmb")}}
                    acceptance[s].append(a)
                    for side in ("des", "cmb"):
                        if abs(a[side] - expect_of[s][side]) > accept_tol:
                            return fail(f"{s} {side} acceptance {a[side]:.5f} at seed {k} differs from "
                                        f"{expect_of[s][side]:.5f} by more than {accept_tol}", **record)
                vals = flowshift.knn_nsigma_multi(rows, list(ks))
                if not all(_finite(float(x)) for x in vals):
                    return fail(f"non-finite kNN value ({s}, {name}, seed {k})", **record)
                for kk, x in zip(ks, vals):
                    values[s][name][str(kk)].append(float(x))
            log(f"R6-SHUF-KA3-KNN: {s} seed {k} done ({time.time() - t0:.0f} s)")
    record["seconds"] = round(time.time() - t0, 1)
    kp = str(K_PRIMARY)
    outcomes = {name: outcome(values["P"][name][kp], values["E"][name][kp], data["values"][name])
                for name, _, _ in VARIANTS}
    outcomes_ed = {name: outcome(values["P"][name][kp], values["E_D"][name][kp], data["values"][name])
                   for name, _, _ in VARIANTS}
    lab = label(outcomes)
    means = {s: {name: float(np.mean(values[s][name][kp])) for name, _, _ in VARIANTS} for s in values}
    means["data"] = {name: float(np.mean(data["values"][name])) for name, _, _ in VARIANTS}
    phi = {s: phi_knn(means[s]["D6"], means[s]["DS"], means[s]["D5"]) for s in means}
    out = {"label": lab, "reason": None, **record, "outcomes": outcomes, "outcomes_E_D": outcomes_ed,
           "means_k100": means, "phi_knn": phi, "reading": reading(lab, outcomes), "referee_plain": REFEREE_PLAIN,
           "note": "descriptive; the kNN estimator is not calibrated (README 2.8); relative to the recorded data mean"}
    out["summary"] = {"label": lab, "per_variant": {v: outcomes[v]["outcome"] for v in outcomes},
                      "M": {v: outcomes[v]["M"] for v in outcomes},
                      "sigma": {v: outcomes[v]["sigma_paired"] for v in outcomes},
                      "reading": out["reading"]}
    return out
