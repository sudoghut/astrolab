"""T2-CAL (README 4.15, T-069): pure functions for the sigma- and q-calibrated known-answer grid.

Neyman-belt mapping with open ends, the normal-approximation band, three-valued interval comparisons,
the labels and their tags, the posterior-predictive check (PPC) distances, and the reduction rule.
The mock generation and fitting live in run.py (main_t2cal), which uses the formal T2 machinery.
"""
import math

import numpy as np
from scipy.stats import ks_2samp

Z95 = 1.96
MAD_TO_SIGMA = 1.4826

PPC_B_BINS_SPH = ((0.0, 5.0), (5.0, 10.0), (10.0, 20.0), (20.0, 30.0))
PPC_B_BINS_FLAT = ((5.0, 10.0), (10.0, 20.0), (20.0, 30.0))
PPC_QUANTITIES = ("plx", "g", "bp_rp", "abs_b")
PPC_JUDGED_SPH = ("plx", "g", "bp_rp")
PPC_JUDGED_FLAT = ("plx", "g", "bp_rp", "abs_b")


# ---------------------------------------------------------------------------------------------
# summaries of one mock set

def set_summary(values):
    """Median, 2.5/16/84/97.5th percentiles and MAD of the finite values of one mock set."""
    v = np.asarray([x for x in values if x is not None and np.isfinite(x)], float)
    if v.size == 0:
        return {"n": 0}
    med = float(np.nanmedian(v))
    p = np.percentile(v, [2.5, 16, 84, 97.5])
    return {"n": int(v.size), "median": med, "p2_5": float(p[0]), "p16": float(p[1]), "p84": float(p[2]),
            "p97_5": float(p[3]), "mad": float(np.median(np.abs(v - med)))}


def band_curves(summaries, band="pct"):
    """(low, mid, high) curves over the grid: the 2.5/50/97.5th percentiles ("pct") or
    median -/+ 1.96 x 1.4826 x MAD ("normal")."""
    lo, mid, hi = [], [], []
    for s in summaries:
        mid.append(s["median"])
        if band == "pct":
            lo.append(s["p2_5"])
            hi.append(s["p97_5"])
        elif band == "normal":
            w = Z95 * MAD_TO_SIGMA * s["mad"]
            lo.append(s["median"] - w)
            hi.append(s["median"] + w)
        else:
            raise ValueError(band)
    return np.array(lo), np.array(mid), np.array(hi)


def strictly_increasing(y):
    y = np.asarray(y, float)
    return bool(np.all(np.isfinite(y)) and np.all(np.diff(y) > 0))


def _invert(grid, curve, y):
    """True value t where the increasing piecewise-linear curve(t) equals y, or None outside it."""
    grid = np.asarray(grid, float)
    curve = np.asarray(curve, float)
    if y < curve[0] or y > curve[-1]:
        return None
    return float(np.interp(y, curve, grid))


def end(value, open_=None):
    """An interval end: the true end equals value (open_ None), is below it ("below") or above it ("above")."""
    return {"value": float(value), "open": open_}


def belt(grid, summaries, estimate, band="pct"):
    """README 4.15 'Mapping to true values': check (a), the point value and the 95% interval."""
    lo_c, mid_c, hi_c = band_curves(summaries, band)
    g = [float(x) for x in grid]
    mono = all(strictly_increasing(c) for c in (lo_c, mid_c, hi_c))
    out = {"band": band, "grid": g, "curves": {"low": lo_c.tolist(), "mid": mid_c.tolist(), "high": hi_c.tolist()},
           "monotone": mono, "estimate": float(estimate)}
    if not mono:
        out.update(point=None, lower=None, upper=None)
        return out
    out["point"] = _invert(g, mid_c, estimate)
    # lower end: where the high curve equals the estimate
    if estimate < hi_c[0]:          # equality at a grid end is closed (README 4.15)
        lower = end(g[0], "below")
    elif estimate > hi_c[-1]:
        lower = end(g[-1], "above")
    else:
        lower = end(_invert(g, hi_c, estimate))
    # upper end: where the low curve equals the estimate
    if estimate > lo_c[-1]:
        upper = end(g[-1], "above")
    elif estimate < lo_c[0]:
        upper = end(g[0], "below")
    else:
        upper = end(_invert(g, lo_c, estimate))
    out["lower"], out["upper"] = lower, upper
    return out


# ---------------------------------------------------------------------------------------------
# three-valued comparisons of an interval end with a threshold

def end_gt(e, t):
    """Is the true end > t? True / False / None (undecidable because of an open end)."""
    v, o = e["value"], e["open"]
    if o is None:
        return v > t
    if o == "above":          # true > v
        return True if v >= t else None
    if o == "below":          # true < v
        return False if v <= t else None
    raise ValueError(o)


def end_lt(e, t):
    v, o = e["value"], e["open"]
    if o is None:
        return v < t
    if o == "below":
        return True if v <= t else None
    if o == "above":
        return False if v >= t else None
    raise ValueError(o)


def end_ge(e, t):
    r = end_lt(e, t)
    return None if r is None else (not r)


def end_le(e, t):
    r = end_gt(e, t)
    return None if r is None else (not r)


def _and(a, b):
    if a is False or b is False:
        return False
    if a is None or b is None:
        return None
    return True


def _or(a, b):
    if a is True or b is True:
        return True
    if a is None or b is None:
        return None
    return False


def any_open(*ends):
    return any(e is not None and e["open"] is not None for e in ends)


# ---------------------------------------------------------------------------------------------
# labels (README 4.15 'Labels'; each in the order written)

def sigma_label(checks, closure_ok, lower, upper, band=(2.4, 3.0)):
    """checks: None if checks (a) and (b) pass, else the reason; closure_ok: True / False / None (skipped:
    no point value, the label rests on the open interval)."""
    if checks:
        return f"not evaluable ({checks})"
    if closure_ok is False:
        return "undetermined (interpolation)"
    a, b = band
    within = _and(end_ge(lower, a), end_le(upper, b))
    outside = _or(end_lt(upper, a), end_gt(lower, b))
    if within is None or outside is None:
        if within is True:
            return "consistent with 2.7 kpc"
        if outside is True:
            return "different from 2.7 kpc"
        return "undetermined (beyond the grid)"
    if within:
        return "consistent with 2.7 kpc"
    if outside:
        return "different from 2.7 kpc"
    return "undetermined"


def f5_interval(f5_fn, lower, upper):
    """f5 decreases with sigma: its lower end comes from sigma's upper end and vice versa; open ends flip."""
    flip = {None: None, "above": "below", "below": "above"}
    return end(f5_fn(upper["value"]), flip[upper["open"]]), end(f5_fn(lower["value"]), flip[lower["open"]])


def f5_label(sigma_lab, closure_ok, f_lower, f_upper, thr=0.5):
    if sigma_lab.startswith("not evaluable"):
        return sigma_lab
    if closure_ok is False:
        return "undetermined (interpolation)"
    above = end_gt(f_lower, thr)
    below = end_lt(f_upper, thr)
    if above is True:
        return "most within 5 kpc (calibrated; statistical interval only)"
    if below is True:
        return "not most within 5 kpc (calibrated; statistical interval only)"
    if above is None or below is None:
        return "undetermined (beyond the grid)"
    return "undetermined"


def q_label(checks, has_point, check_c_ok, closure_ok, lower, upper, completeness_ok, thr=0.8):
    """checks: None if Part B's check (a) and the global check (b) pass; completeness_ok: is the data's q-hat
    below the q = 1.0 completeness set's lower bound."""
    if checks:
        return f"not evaluable ({checks})"
    if not has_point:
        return "undetermined (no q point value)"
    if check_c_ok is False:
        return "undetermined (σ_q mismatch)"
    if closure_ok is False:
        return "undetermined (interpolation)"
    below = end_lt(upper, thr)
    if below is None:
        return "undetermined (beyond the grid)"
    if not completeness_ok:
        return "undetermined (completeness)"
    if below:
        return "flattened (calibrated; formal completeness model rejected as the cause)"
    return "undetermined"


def tag(label, ppc_class):
    """README 4.15 'Tags': a label is followed by its own PPC's outcome when that is not 'established'.
    'not evaluable' labels are not tagged."""
    if label.startswith("not evaluable"):
        return label
    if ppc_class is None:
        return f"{label} (conditional: mock realism not checked)"
    if ppc_class == "realism established":
        return label
    what = "marginal" if ppc_class == "marginal" else "not established"
    return f"{label} (conditional: mock realism {what})"


# ---------------------------------------------------------------------------------------------
# posterior-predictive check

def ppc_columns(l, b, plx, g, bp_rp):
    return {"plx": np.asarray(plx, float), "g": np.asarray(g, float), "bp_rp": np.asarray(bp_rp, float),
            "abs_b": np.abs(np.asarray(b, float))}


def ks_d(a, b):
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    a, b = a[np.isfinite(a)], b[np.isfinite(b)]
    if a.size == 0 or b.size == 0:
        return None
    return float(ks_2samp(a, b).statistic)


def bin_medians(cols, bins):
    ab = cols["abs_b"]
    out = {}
    for lo, hi in bins:
        m = (ab >= lo) & (ab < hi)
        out[f"{lo:g}-{hi:g}"] = {q: (float(np.median(cols[q][m])) if m.any() else None) for q in PPC_QUANTITIES}
    return out


def ppc_classify(ds, judged, good, bad):
    vals = [ds[q] for q in judged]
    if any(v is None for v in vals):
        return "realism not established"
    if all(v <= good for v in vals):
        return "realism established"
    if any(v > bad for v in vals):
        return "realism not established"
    return "marginal"


def ppc(data_cols, mock_cols_list, judged, bins, good, bad, per_bin_plx=False):
    """Pooled D per quantity (the classification uses these), each mock's own D, and |b|-bin medians."""
    pooled = {q: np.concatenate([m[q] for m in mock_cols_list]) for q in PPC_QUANTITIES}
    d_pooled = {q: ks_d(pooled[q], data_cols[q]) for q in PPC_QUANTITIES}
    d_each = [{q: ks_d(m[q], data_cols[q]) for q in PPC_QUANTITIES} for m in mock_cols_list]
    out = {"judged": list(judged), "d_pooled": d_pooled, "d_per_mock": d_each,
           "class": ppc_classify(d_pooled, judged, good, bad),
           "bin_medians_data": bin_medians(data_cols, bins), "bin_medians_mocks": bin_medians(pooled, bins)}
    if per_bin_plx:   # README 4.15: D(parallax) within each |b| bin, a note only
        note = {}
        for lo, hi in bins:
            md = (data_cols["abs_b"] >= lo) & (data_cols["abs_b"] < hi)
            mm = (pooled["abs_b"] >= lo) & (pooled["abs_b"] < hi)
            note[f"{lo:g}-{hi:g}"] = ks_d(pooled["plx"][mm], data_cols["plx"][md])
        out["d_plx_per_b_bin_note"] = note
    return out


# ---------------------------------------------------------------------------------------------
# reduction rule (README 4.15 'Reduction rule')

def reduction_decision(spent_s, per_b_mock_s, n_q_grid, n_full, n_close, n_comp, n_reduced, n_comp_sets, limit_h,
                       done_b):
    """Projected total compute time (seconds summed over mocks, not wall time) and the resulting counts.
    spent_s includes the done_b Part B mocks already computed; the remaining Part B work is the grid
    (n per q), the closure set and the completeness sets, minus those done_b mocks."""
    def total(n_grid, n_cl, n_cp, comp_sets):
        b_left = n_grid * n_q_grid + n_cl + n_cp * comp_sets - done_b
        return (spent_s + per_b_mock_s * max(b_left, 0)) / 3600.0
    full = total(n_full, n_close, n_comp, n_comp_sets)
    base = {"n_b": n_full, "n_close_b": n_close, "n_comp": n_comp, "done_b_at_decision": done_b}
    if full <= limit_h:
        return base | {"projected_h": full, "comp_q": "all", "reduced": False}
    one = total(n_full, n_close, n_comp, 1)
    if one <= limit_h:
        return base | {"projected_h": one, "comp_q": "q = 1.0 only", "reduced": False, "projected_full_h": full}
    n_cl_r, n_cp_r = min(n_close, n_reduced), min(n_comp, n_reduced)
    red = total(n_reduced, n_cl_r, n_cp_r, 1)
    return {"n_b": n_reduced, "n_close_b": n_cl_r, "n_comp": n_cp_r, "done_b_at_decision": done_b,
            "projected_h": red, "comp_q": "q = 1.0 only", "reduced": True, "projected_full_h": full,
            "projected_without_q07_h": one}
