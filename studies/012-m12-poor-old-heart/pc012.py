"""T2-PC (README 4.19, T-095): pure functions for the footprint-matched power-law closure.

The stage update with clipping, the closure test, the best-stage choice, the budget decision, the stage summary
and the readings (strings fixed in README 4.19). The mock generation and fitting live in run.py (main_t2pc), which
uses the formal T2 machinery. Every tunable arrives as an argument; this module never imports run.
"""
import math

import numpy as np

import t2cal012 as T

CLOSURE_REACHED = "reached at stage {k}"
CLOSURE_NOT = "not reached (best stage {k})"
READ_REPRO = "reproduces the data's σ̂ (|b| ≥ 5°)"
READ_BELOW = "σ̂ below the data"
READ_ABOVE = "σ̂ above the data"
OVERALL_1 = ("a closure-matched power law reproduces the data's σ̂ and observables at |b| ≥ 5°: T2-CAL's σ beyond "
             "its grid reflects the Gaussian model family")
OVERALL_2 = "a closure-matched power law reproduces σ̂ but not the observables"
OVERALL_3 = "a closure-matched power law does not reproduce the data's σ̂ (|b| ≥ 5°)"
OVERALL_4 = "undetermined (closure not reached)"
PPC_OK = ("realism established", "marginal")
PARAM_NAMES = ("rc", "alpha", "q")


# ---------------------------------------------------------------------------------------------
# stages (README 4.19 (1))

def finite_theta(theta):
    return theta is not None and len(theta) == 3 and all(x is not None and math.isfinite(float(x)) for x in theta)


def stage_medians(thetas):
    """Component-wise median of the finite power-law fits of one stage (failed fits excluded) and the number
    of failed fits (a fit is failed when its θ̂ is missing or not finite)."""
    ok = [list(map(float, t)) for t in thetas if finite_theta(t)]
    n_fail = len(thetas) - len(ok)
    if not ok:
        return None, n_fail
    return [float(v) for v in np.median(np.asarray(ok, float), axis=0)], n_fail


def closure_ok(median, target, tol):
    """Closure (README 4.19): every |median θ̂ − θ_D| within its tolerance (ends inclusive)."""
    return bool(all(abs(float(m) - float(t)) <= float(e) for m, t, e in zip(median, target, tol)))


def closure_distance(median, target, tol):
    """Σ |median θ̂ − θ_D| / tolerance, the quantity that picks the best stage."""
    return float(sum(abs(float(m) - float(t)) / float(e) for m, t, e in zip(median, target, tol)))


def next_input(theta_in, median, target, bounds):
    """θ_{k+1} = θ_k + (θ_D − median θ̂_k), each component clipped to its generator bound. Returns the input and
    the unclipped value (recorded, so a clipped step is visible)."""
    raw = [float(a) + (float(t) - float(m)) for a, m, t in zip(theta_in, median, target)]
    clipped = [min(max(v, float(lo)), float(hi)) for v, (lo, hi) in zip(raw, bounds)]
    return clipped, raw


def best_stage(stages):
    """Index of the stage with the smallest closure distance (the first on a tie); stages without a median are
    skipped. None if no stage has one."""
    best, dmin = None, None
    for s in stages:
        d = s.get("distance")
        if d is None or not math.isfinite(d):
            continue
        if dmin is None or d < dmin:
            best, dmin = s["k"], d
    return best


def stage_record(k, theta_in, mocks, target, tol):
    """One stage's record: input θ, per-mock σ̂(ii) and θ̂, the medians, the failures, the closure test and the
    distance, the timings."""
    thetas = [m.get("theta") for m in mocks]
    med, n_fail = stage_medians(thetas)
    sig = T.set_summary([m.get("sigma_ii") for m in mocks])
    rec = {"k": int(k), "theta_in": [float(x) for x in theta_in], "n_mocks": len(mocks), "n_failed": int(n_fail),
           "median_theta": med, "sigma_ii": sig,
           "closure": closure_ok(med, target, tol) if med is not None else False,
           "distance": closure_distance(med, target, tol) if med is not None else None,
           "diff": ([float(m) - float(t) for m, t in zip(med, target)] if med is not None else None),
           "per_mock": [{"i": int(m["i"]), "sigma_ii": _r(m.get("sigma_ii")),
                         "theta": ([_r(x) for x in m["theta"]] if m.get("theta") is not None else None),
                         "lnl_pow": _r(m.get("lnl_pow"), 4), "secs": _r(m.get("secs"), 2),
                         "secs_sigma": _r(m.get("secs_sigma"), 2)} for m in mocks],
           "compute_s": float(sum(float(m.get("secs") or 0.0) for m in mocks))}
    return rec


def _r(x, nd=6):
    if x is None:
        return None
    x = float(x)
    return round(x, nd) if math.isfinite(x) else None


# ---------------------------------------------------------------------------------------------
# budget rule (README 4.19 'Cost and run')

def budget_decision(stage0_secs, stage0_sigma_secs, n_stage, max_stages, n_final, n_reduced, budget_h):
    """Decided from stage 0's timings only (never its medians): stage 0's mean time per mock × (n_stage ×
    max_stages, i.e. 80 closure mocks) plus the final set (n_final σ̂-only mocks at stage 0's mean time to generate
    a mock and fit σ̂(ii)). Above budget_h the later closure stages use n_reduced mocks each."""
    per = float(np.mean(stage0_secs))
    per_sig = float(np.mean(stage0_sigma_secs))
    proj = (per * n_stage * max_stages + per_sig * n_final) / 3600.0
    reduced = bool(proj > float(budget_h))
    return {"mean_closure_mock_s": per, "mean_sigma_only_mock_s": per_sig, "projected_h": proj,
            "budget_h": float(budget_h), "reduced": reduced,
            "n_later_stages": int(n_reduced if reduced else n_stage)}


# ---------------------------------------------------------------------------------------------
# readings (README 4.19 'Readings')

def closure_reading(reached_k, best_k):
    return CLOSURE_REACHED.format(k=reached_k) if reached_k is not None else CLOSURE_NOT.format(k=best_k)


def sigma_reading(summary, sigma_data):
    """'reproduces …' if sigma_data lies within the final set's 2.5–97.5% range (ends inclusive); otherwise
    'σ̂ below the data' (the whole range below it) or 'σ̂ above the data'."""
    if not summary or summary.get("n", 0) == 0:
        return "not evaluable (empty set)"
    if sigma_data > summary["p97_5"]:
        return READ_BELOW
    if sigma_data < summary["p2_5"]:
        return READ_ABOVE
    return READ_REPRO


def overall_reading(closure_reached, sigma_read, ppc_class):
    """The first of README 4.19's readings 1–4 that applies."""
    if not closure_reached:
        return OVERALL_4
    if sigma_read == READ_REPRO:
        return OVERALL_1 if ppc_class in PPC_OK else OVERALL_2
    if str(sigma_read).startswith("not evaluable"):
        return f"not evaluable ({sigma_read})"
    return OVERALL_3
