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
# stages (README 4.19 (1), revised at gate 1: pinned components, noise-tied tolerance, generation failures)

PIN_TOL = 1e-3            # a median within this of a power-law fit bound is "pinned"; also the at-bound count's tol
SE_MEDIAN = 1.2533 * 1.4826   # SE of a median = 1.2533 x 1.4826 x MAD / sqrt(n)


def finite_theta(theta):
    return theta is not None and len(theta) == 3 and all(x is not None and math.isfinite(float(x)) for x in theta)


def stage_medians(thetas):
    """Component-wise median of the valid power-law fits of one stage (failed fits and failed generations excluded)
    and the number of failed mocks (a mock is failed when its θ̂ is missing or not finite)."""
    ok = [list(map(float, t)) for t in thetas if finite_theta(t)]
    n_fail = len(thetas) - len(ok)
    if not ok:
        return None, n_fail
    return [float(v) for v in np.median(np.asarray(ok, float), axis=0)], n_fail


def median_noise(thetas, tol):
    """Per component: MAD of the valid θ̂, SE of the median 1.2533 × 1.4826 × MAD / √n_valid, and the effective
    closure tolerance max(tol_j, 2 × SE_j) (README 4.19, gate 1)."""
    ok = np.asarray([list(map(float, t)) for t in thetas if finite_theta(t)], float)
    if ok.size == 0:
        return None
    med = np.median(ok, axis=0)
    mad = np.median(np.abs(ok - med), axis=0)
    se = SE_MEDIAN * mad / math.sqrt(ok.shape[0])
    eff = [max(float(t), 2.0 * float(s)) for t, s in zip(tol, se)]
    return {"mad": [float(x) for x in mad], "se_median": [float(x) for x in se], "eff_tol": eff,
            "n_valid": int(ok.shape[0])}


def pinned(median, fit_bounds, tol=PIN_TOL):
    """Per component: the stage median within tol of a power-law fit bound (model012.BOUNDS['pow'])."""
    return [bool(float(m) - float(lo) <= tol or float(hi) - float(m) <= tol) for m, (lo, hi) in zip(median, fit_bounds)]


def at_bound_counts(thetas, fit_bounds, tol=PIN_TOL):
    """Per component: the number of valid fits at a fit bound (model012.at_bound's rule, tol 1e-3)."""
    ok = [t for t in thetas if finite_theta(t)]
    return [int(sum(1 for t in ok if float(t[j]) - lo < tol or hi - float(t[j]) < tol))
            for j, (lo, hi) in enumerate(fit_bounds)]


def frac_any_at_bound(thetas, fit_bounds, tol=PIN_TOL):
    ok = [t for t in thetas if finite_theta(t)]
    if not ok:
        return None
    hit = sum(1 for t in ok if any(float(x) - lo < tol or hi - float(x) < tol for x, (lo, hi) in zip(t, fit_bounds)))
    return hit / len(ok)


def closure_ok(median, target, tol, pins=None):
    """Closure (README 4.19): every |median θ̂ − θ_D| within its (effective) tolerance, ends inclusive; a pinned
    median never counts as within tolerance (gate 1)."""
    pins = pins or [False] * len(median)
    return bool(all((not p) and abs(float(m) - float(t)) <= float(e)
                    for m, t, e, p in zip(median, target, tol, pins)))


def closure_distance(median, target, tol):
    """Σ |median θ̂ − θ_D| / registered tolerance (t2pc_tol, not the effective one), which picks the best stage."""
    return float(sum(abs(float(m) - float(t)) / float(e) for m, t, e in zip(median, target, tol)))


def next_input(theta_in, median, target, bounds, pins=None, prev_step=None):
    """θ_{k+1} = θ_k + step, each component clipped to its generator bound. The step is θ_D − median θ̂_k; for a
    pinned component it is max(|θ_D − median|, 2 × |previous step|) in the direction of θ_D − median (gate 1: it
    doubles while the component stays pinned). Returns (clipped input, unclipped input, step); the step (unclipped)
    is what the next stage doubles."""
    pins = pins or [False] * len(theta_in)
    prev = prev_step or [0.0] * len(theta_in)
    step = []
    for m, t, p, s in zip(median, target, pins, prev):
        d = float(t) - float(m)
        if p:
            d = math.copysign(max(abs(d), 2.0 * abs(float(s))), d) if d != 0.0 else 0.0
        step.append(d)
    raw = [float(a) + d for a, d in zip(theta_in, step)]
    clipped = [min(max(v, float(lo)), float(hi)) for v, (lo, hi) in zip(raw, bounds)]
    return clipped, raw, step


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


def stage_record(k, theta_in, mocks, target, tol, fit_bounds):
    """One stage's record: input θ, per-mock σ̂(ii) and θ̂, the medians of the valid fits, failures (fits and
    generation), MAD, SE and effective tolerance, pinned components, fits at a bound, non-converged fits, the
    closure test and the distance, the timings."""
    thetas = [m.get("theta") for m in mocks]
    med, n_fail = stage_medians(thetas)
    noise = median_noise(thetas, tol)
    pins = pinned(med, fit_bounds) if med is not None else None
    sig = T.set_summary([m.get("sigma_ii") for m in mocks])
    rec = {"k": int(k), "theta_in": [float(x) for x in theta_in], "n_mocks": len(mocks), "n_failed": int(n_fail),
           "n_generation_failed": int(sum(1 for m in mocks if m.get("generation_failed"))),
           "n_not_converged": int(sum(1 for m in mocks if finite_theta(m.get("theta")) and m.get("converged") is False)),
           "median_theta": med, "sigma_ii": sig, "noise": noise, "pinned": pins,
           "n_at_bound": at_bound_counts(thetas, fit_bounds), "frac_any_at_bound": frac_any_at_bound(thetas, fit_bounds),
           "closure": closure_ok(med, target, noise["eff_tol"], pins) if med is not None else False,
           "distance": closure_distance(med, target, tol) if med is not None else None,
           "diff": ([float(m) - float(t) for m, t in zip(med, target)] if med is not None else None),
           "per_mock": [{"i": int(m["i"]), "sigma_ii": _r(m.get("sigma_ii")),
                         "theta": ([_r(x) for x in m["theta"]] if m.get("theta") is not None else None),
                         "lnl_pow": _r(m.get("lnl_pow"), 4), "converged": m.get("converged"),
                         "generation_failed": bool(m.get("generation_failed", False)),
                         "secs": _r(m.get("secs"), 2), "secs_sigma": _r(m.get("secs_sigma"), 2)} for m in mocks],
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
