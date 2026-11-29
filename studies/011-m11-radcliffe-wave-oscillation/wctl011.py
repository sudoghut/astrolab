"""README 4.12 (T-065, post hoc): R-WCTL, a weight control for R-DIAG's sample S.

Pure functions (no I/O): record checks, the medians' standard errors, the pooled seed variance, the two legs f_F
and f_S with their uncertainties, the labels with their flags, and the half-width / prior-sigma table. The chains,
models and checks against the data live in run.py (wctl_run).
"""
import math

import numpy as np

T1_KEYS = ("A", "p", "delta", "s0", "gamma", "phi")
LEG_KEYS = ("delta", "phi")
# Prior sigma in the prior's own coordinate (README 4.12; wave011.PRIOR_GAUSS): ln delta and ln gamma for delta, gamma
PRIOR_COORD = {"A": ("A", False), "p": ("p", False), "delta": ("ln_delta", True), "s0": ("s0", False),
               "gamma": ("ln_gamma", True), "phi": ("phi", False)}
MEDIAN_SE = 1.2533              # standard error of a median = 1.2533 x sigma / sqrt(N) for a Gaussian


def half_width(par):
    """README 4.12: h = mean of (median - p16) and (p84 - median), in physical units."""
    return 0.5 * ((par["median"] - par["p16"]) + (par["p84"] - par["median"]))


def log_half_width(par):
    """The same half-width in ln (for delta and gamma, whose priors are on ln)."""
    lm = math.log(par["median"])
    return 0.5 * ((lm - math.log(par["p16"])) + (math.log(par["p84"]) - lm))


def n_eff(chain):
    """walkers x post-burn steps / tau_max; NaN unless tau_max is finite and positive."""
    tau = chain.get("tau_max")
    if not (_finite(tau) and tau > 0):
        return float("nan")
    return chain["n_walkers"] * (chain["n_steps"] - chain["n_burn"]) / tau


def median_se(par, chain):
    """e_X = 1.2533 h_X / sqrt(N_eff,X); NaN when N_eff is not defined."""
    n = n_eff(chain)
    if not (math.isfinite(n) and n > 0):
        return float("nan")
    return MEDIAN_SE * half_width(par) / math.sqrt(n)


def _finite(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def check_record(rec, what, free=None, n_points=None):
    """README 4.12 check (b): the fields a record must have. Returns a list of problems (empty if fine)."""
    probs = []
    if not isinstance(rec, dict):
        return [f"{what}: missing"]
    if n_points is not None and rec.get("n_points") != n_points:
        probs.append(f"{what}: n_points {rec.get('n_points')} != {n_points}")
    ssd = rec.get("sigma_scaled_differences")
    if not isinstance(ssd, dict) or any(k not in ssd for k in T1_KEYS):
        probs.append(f"{what}: sigma_scaled_differences missing")
    elif not all(_finite(ssd[k]) for k in ssd):
        probs.append(f"{what}: sigma_scaled_differences not finite")
    par = rec.get("parameters")
    if not isinstance(par, dict):
        probs.append(f"{what}: parameters missing")
    else:
        for k in T1_KEYS:
            p = par.get(k)
            if not isinstance(p, dict) or not all(_finite(p.get(q)) for q in ("median", "p16", "p84")):
                probs.append(f"{what}: parameters.{k} (median, p16, p84) missing or not finite")
    ch = rec.get("chain")
    if not isinstance(ch, dict):
        probs.append(f"{what}: chain missing")
    else:
        tau, ns, nb, nw = (ch.get(k) for k in ("tau_max", "n_steps", "n_burn", "n_walkers"))
        if not (_finite(tau) and tau > 0):
            probs.append(f"{what}: chain.tau_max not finite and > 0")
        if not (_finite(ns) and _finite(nb) and ns > nb > 0):
            probs.append(f"{what}: chain n_steps > n_burn > 0 fails")
        if not (_finite(nw) and nw > 0):
            probs.append(f"{what}: chain.n_walkers not > 0")
        if free is not None and list(ch.get("free") or []) != list(free):
            probs.append(f"{what}: chain.free differs from the reweighted models' free list")
    return probs


def pair_variance(e1, e2, m1, m2):
    """sigma^2 of the mean of a pair: max[(e1^2 + e2^2)/4, (m1 - m2)^2/4]."""
    return max((e1 ** 2 + e2 ** 2) / 4.0, (m1 - m2) ** 2 / 4.0)


def pooled_seed_variance(h_x, w1, w2, s1, s2):
    """README 4.12: s_X^2 = mean{(m_W1 - m_W2)^2/2 (h_X/h_W)^2, (m_S79a - m_S79b)^2/2 (h_X/h_S79)^2}; each pair given
    as (median, h). h_W and h_S79 are the pairs' mean half-widths."""
    hw = 0.5 * (w1[1] + w2[1])
    hs = 0.5 * (s1[1] + s2[1])
    a = (w1[0] - w2[0]) ** 2 / 2.0 * (h_x / hw) ** 2
    b = (s1[0] - s2[0]) ** 2 / 2.0 * (h_x / hs) ** 2
    return 0.5 * (a + b)


def legs(m_f, m_s, m_w, m_s79, var_f, var_s, var_w, var_s79):
    """f_F = (m_W - m_F)/(m_S - m_F), f_S = (m_S - m_S79)/(m_S - m_F) and their first-order sigmas (README 4.12)."""
    den = m_s - m_f
    f_f = (m_w - m_f) / den
    f_s = (m_s - m_s79) / den
    s_ff = math.sqrt(var_w + (1 - f_f) ** 2 * var_f + f_f ** 2 * var_s) / abs(den)
    s_fs = math.sqrt(var_s79 + (1 - f_s) ** 2 * var_s + f_s ** 2 * var_f) / abs(den)
    return {"f_F": f_f, "f_S": f_s, "sigma_fF": s_ff, "sigma_fS": s_fs}


def label(f_f, f_s, s_ff, s_fs, shift, h_k24, *, lo=1 / 3, hi=2 / 3, over=4 / 3, shift_min=0.5, sigma_max=0.33):
    """README 4.12 labels and flags, for one parameter. `shift` = m_S - m_F (physical); h_k24 = the mean of K24's
    two column-(3) half-widths. Returns (label, reason)."""
    if not abs(shift) >= shift_min * h_k24:          # also catches NaN
        return "undetermined", "floor"
    if not (s_ff <= sigma_max and s_fs <= sigma_max):   # NaN sigma_f counts as too large
        return "undetermined", "sigma_f"
    if f_f >= hi and f_s >= hi:
        base = "weight explains the shift"
    elif f_f <= lo and f_s <= lo:
        base = "sample explains the shift"
    else:
        base = "weight and sample both contribute"
        if (min(f_f, f_s) <= lo < max(f_f, f_s)) or (max(f_f, f_s) >= hi > min(f_f, f_s)):
            base += " (path-dependent)"
    for leg, f in (("F", f_f), ("S", f_s)):
        if f > over:
            base += f" (overshoot: {leg})"
    for leg, f in (("F", f_f), ("S", f_s)):
        if f < 0:
            base += f" (opposite direction: {leg})"
    return base, "rule"


def prior_ratio(par, prior_gauss):
    """Posterior half-width / prior sigma per counted parameter, in the prior's own coordinate."""
    out = {}
    for k in T1_KEYS:
        name, is_log = PRIOR_COORD[k]
        h = log_half_width(par[k]) if is_log else half_width(par[k])
        out[k] = h / prior_gauss[name][1]
    return out


def reading(labels):
    return f"{labels['delta']}; φ: {labels['phi']}"


def rel_equal(a, b, tol):
    """Relative equality; both -inf (or both +inf) count as equal."""
    if not (math.isfinite(a) and math.isfinite(b)):
        return a == b
    return abs(a - b) <= tol * max(abs(a), abs(b), 1e-300)


def evaluate_legs(records, k24_table, P):
    """records: {'F', 'S', 'W1', 'W2', 'S79a', 'S79b'} -> each with 'parameters' and 'chain'. Returns per-parameter
    medians, standard errors, variances, legs, labels and the reading."""
    out = {}
    labels = {}
    for q in LEG_KEYS:
        m = {k: float(r["parameters"][q]["median"]) for k, r in records.items()}
        h = {k: half_width(r["parameters"][q]) for k, r in records.items()}
        e = {k: median_se(r["parameters"][q], r["chain"]) for k, r in records.items()}
        var_w = pair_variance(e["W1"], e["W2"], m["W1"], m["W2"])
        var_s79 = pair_variance(e["S79a"], e["S79b"], m["S79a"], m["S79b"])
        pairs = ((m["W1"], h["W1"]), (m["W2"], h["W2"]), (m["S79a"], h["S79a"]), (m["S79b"], h["S79b"]))
        seed = {x: pooled_seed_variance(h[x], *pairs) for x in ("F", "S")}
        var = {x: (float("nan") if (math.isnan(seed[x]) or math.isnan(e[x])) else max(e[x] ** 2, seed[x]))
               for x in ("F", "S")}                     # max() would silently drop a NaN
        m_w = 0.5 * (m["W1"] + m["W2"])
        m_s79 = 0.5 * (m["S79a"] + m["S79b"])
        hk = 0.5 * (k24_table[q][1] + k24_table[q][2])
        shift = m["S"] - m["F"]
        if shift == 0 or not abs(shift) >= P["rwctl_shift_min"] * hk:   # the floor first: never divide by ~0
            nan = float("nan")
            lg = {"f_F": nan, "f_S": nan, "sigma_fF": nan, "sigma_fS": nan}
            lab, why = "undetermined", "floor"
        else:
            lg = legs(m["F"], m["S"], m_w, m_s79, var["F"], var["S"], var_w, var_s79)
            lab, why = label(lg["f_F"], lg["f_S"], lg["sigma_fF"], lg["sigma_fS"], shift, hk,
                             lo=P["rwctl_f_lo"], hi=P["rwctl_f_hi"], over=P["rwctl_f_over"],
                             shift_min=P["rwctl_shift_min"], sigma_max=P["rwctl_sigma_f_max"])
        labels[q] = lab
        out[q] = {"medians": m, "half_widths": h, "median_se": e, "seed_variance": seed, "variance": var,
                  "var_W": var_w, "var_S79": var_s79, "m_W": m_w, "m_S79": m_s79, "h_K24": hk,
                  "shift_S_minus_F": shift, "label": lab, "label_reason": why} | lg
    return {"per_parameter": out, "labels": labels, "reading": reading(labels)}
