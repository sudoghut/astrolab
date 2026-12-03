"""README 4.13 (T-074, post hoc): R-PFREE, the location of the likelihood without K24's priors on delta, gamma and
phi, and a weight scan on R-DIAG's sample S."""
import math

import numpy as np

import fit011 as F
import wave011 as W

FREED = ("ln_delta", "ln_gamma", "phi")


def objective_without(model: W.Model, freed=FREED):
    """log posterior minus the Gaussian prior terms of `freed` (README 4.13): a flat prior on those parameters."""
    idx = [(i, W.PRIOR_GAUSS[n]) for i, n in enumerate(model.setup.free) if n in freed]

    def f(theta):
        lp = model.logpost(theta)
        if not np.isfinite(lp):
            return lp
        return lp + sum(0.5 * ((theta[i] - m) / s) ** 2 for i, (m, s) in idx)
    return f


def best_fit(model: W.Model, starts, objective, nm_maxfev, lbfgs_maxfun):
    """Best of several starts of fit011.optimise for `objective` ("post" or a callable); all start values kept."""
    best, vals = None, []
    for st in starts:
        r = F.optimise(model, st, nm_maxfev=nm_maxfev, lbfgs_maxfun=lbfgs_maxfun, objective=objective)
        vals.append(r["value"])
        if best is None or r["value"] > best["value"]:
            best = r
    th = best["theta"]
    named = dict(zip(model.setup.free, (float(x) for x in th)))
    out = {"value": float(best["value"]), "start_values": [float(v) for v in vals], "theta": named}
    if "ln_delta" in named:
        out["delta"] = math.exp(named["ln_delta"])
    if "ln_gamma" in named:
        out["gamma"] = math.exp(named["ln_gamma"])
    if "phi" in named:
        out["phi"] = named["phi"]
    # a second-best start within 1 of the best but far away flags a flat or multimodal objective
    out["n_starts_within_1"] = int(sum(v >= best["value"] - 1.0 for v in vals))
    return out


def location_label(value, median, up, lo, k=2.0):
    """README 4.13: 'above' / 'below' K24's median by more than k times its upper / lower error, else 'near'."""
    if value > median + k * up:
        return "above K24"
    if value < median - k * lo:
        return "below K24"
    return "near K24"


def overshoot_label(scan, median, up):
    """README 4.13 reading 2: more weight (x2 or x4) puts the full-prior MAP delta above K24's median + 1 sigma."""
    hi = [scan[k]["delta"] for k in ("2", "4") if k in scan and "delta" in scan[k]]
    if len(hi) < 2:
        return "not evaluable"
    return ("more weight overshoots K24's delta" if max(hi) > median + up
            else "more weight does not overshoot K24's delta")
