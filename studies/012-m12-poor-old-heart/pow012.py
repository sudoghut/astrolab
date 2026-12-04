"""T2-POW (README 4.18, T-076): pure functions for the model family behind T2-CAL.

The per-arm readings and the overall reading (strings fixed in README 4.18), the σ_q rule of 4.18 (4) from
T2-CAL's recorded Part A, the per-arm summary and the extraction of the T2-CAL record. The mock generation and
fitting live in run.py (main_t2pow), which uses the formal T2 machinery. This module never imports run.
"""
import math

import numpy as np

import t2cal012 as T

READ_REPRO = "reproduces the data's σ̂"
READ_ABOVE = "σ̂ above the data"
READ_BELOW = "σ̂ below the data"
OVERALL_1 = ("a power law like T2b's reproduces the data's σ̂ and observables: T2-CAL's σ > 3.6 kpc reflects the "
             "Gaussian model family")
OVERALL_2 = "a power law reproduces σ̂ but not the observables (mock realism not established)"
OVERALL_3 = "a power law like T2b's does not reproduce the data's σ̂"
POWER_ARMS = ("P1", "P2")
ARMS = ("P1", "P2", "G2")
PPC_OK = ("realism established", "marginal")


# ---------------------------------------------------------------------------------------------
# readings (README 4.18 'Readings')

def arm_reading(summary, sigma_data):
    """'reproduces the data's σ̂' if sigma_data lies within the arm's 2.5-97.5% range (ends inclusive),
    otherwise 'σ̂ above the data' (the whole range above it) or 'σ̂ below the data'."""
    if not summary or summary.get("n", 0) == 0:
        return "not evaluable (empty set)"
    if sigma_data < summary["p2_5"]:
        return READ_ABOVE
    if sigma_data > summary["p97_5"]:
        return READ_BELOW
    return READ_REPRO


def overall_reading(arm_readings, ppc_classes):
    """The first of README 4.18's readings 1-3 that applies. Beyond 4.18: if no power-law arm reproduces σ̂
    and one of them is not evaluable, the reading is 'not evaluable' instead of 3."""
    rep = [a for a in POWER_ARMS if arm_readings.get(a) == READ_REPRO]
    if any(ppc_classes.get(a) in PPC_OK for a in rep):
        return OVERALL_1
    if rep:
        return OVERALL_2
    bad = [a for a in POWER_ARMS if str(arm_readings.get(a, "not evaluable")).startswith("not evaluable")]
    if bad:
        return f"not evaluable (arm {', '.join(bad)} not evaluable)"
    return OVERALL_3


# ---------------------------------------------------------------------------------------------
# the σ_q rule (README 4.18 (4))

def rho_at(s, grid, rho):
    """ρ(σ) linear in σ between the grid points, extrapolated linearly from the last two points beyond the
    grid (and, for completeness, from the first two below it)."""
    g = np.asarray(grid, float)
    r = np.asarray(rho, float)
    if s > g[-1]:
        return float(r[-1] + (r[-1] - r[-2]) / (g[-1] - g[-2]) * (s - g[-1]))
    if s < g[0]:
        return float(r[0] + (r[1] - r[0]) / (g[1] - g[0]) * (s - g[0]))
    return float(np.interp(s, g, r))


def sigma_q_rule(grid, medians, target, search=(0.5, 20.0), n_scan=19501, tol=1e-10):
    """σ_q solving σ ρ(σ) = target with ρ(σ) = median σ̂(ii)/σ from Part A. The smallest root in `search` is
    found on a scan and refined by bisection. Returns the value (None if σ ρ(σ) never reaches the target in
    `search`), whether it lies beyond the grid, the number of roots and the maximum of σ ρ(σ) on the scan."""
    g = np.asarray(grid, float)
    med = np.asarray(medians, float)
    order = np.argsort(g)
    g, med = g[order], med[order]
    if g.size < 2 or np.unique(g).size != g.size or not np.all(np.isfinite(med)):
        raise ValueError("the σ_q rule needs at least two distinct grid points with finite medians")
    rho = med / g

    def f(s):
        return s * rho_at(s, g, rho) - target

    ss = np.linspace(float(search[0]), float(search[1]), int(n_scan))
    fs = np.array([f(s) for s in ss])
    imax = int(np.argmax(fs))
    out = {"target": float(target), "grid": g.tolist(), "medians": med.tolist(), "rho": rho.tolist(),
           "search": [float(search[0]), float(search[1])], "max_sigma_rho": float(fs[imax] + target),
           "sigma_at_max": float(ss[imax])}
    roots = []
    for i in range(ss.size - 1):
        a, b = fs[i], fs[i + 1]
        if a == 0.0:
            roots.append(float(ss[i]))
        elif a * b < 0.0:
            lo, hi = ss[i], ss[i + 1]
            flo = a
            while hi - lo > tol:
                mid = 0.5 * (lo + hi)
                fm = f(mid)
                if fm == 0.0:
                    lo = hi = mid
                    break
                if (fm < 0.0) == (flo < 0.0):
                    lo, flo = mid, fm
                else:
                    hi = mid
            roots.append(float(0.5 * (lo + hi)))
    if fs[-1] == 0.0:
        roots.append(float(ss[-1]))
    out["n_roots"] = len(roots)
    if not roots:
        out.update(value=None, extrapolated=None,
                   reason=f"σ ρ(σ) never reaches {target:.4f} kpc for σ in [{search[0]:g}, {search[1]:g}] kpc "
                          f"(its maximum there is {out['max_sigma_rho']:.4f} kpc at σ = {out['sigma_at_max']:.3f})")
        return out
    v = roots[0]
    out.update(value=v, extrapolated=bool(v > g[-1] or v < g[0]), roots=roots, reason=None)
    return out


# ---------------------------------------------------------------------------------------------
# summaries

def arm_summary(sigma_ii, bounds, tol=0.05):
    """T2-CAL's set summary of σ̂ (ii) plus the number at a fit bound (model012.at_bound's rule)."""
    lo, hi = float(bounds[0]), float(bounds[1])
    s = T.set_summary(sigma_ii)
    s["n_at_bound"] = int(sum(1 for x in sigma_ii if x is not None and math.isfinite(x)
                              and (x - lo < tol or hi - x < tol)))
    return s


def t2cal_inputs(t2cal):
    """What T2-POW reads from results/t2cal.json: Part A's grid and σ̂ (ii) medians (σ_q rule), the 2.7 set's
    median and the spherical PPC (the LF comparison). Raises KeyError/TypeError/ValueError on a malformed record."""
    if t2cal.get("status") != "evaluated":
        raise ValueError(f"t2cal.json status is {t2cal.get('status')!r}, not 'evaluated'")
    sets = t2cal["part_a"]["sets"]
    grid = sorted(float(k) for k in sets)
    med = [float(sets[f"{g:g}"]["ii"]["median"]) for g in grid]
    sph = t2cal["ppc"]["spherical"]
    return {"grid": grid, "medians_ii": med,
            "median_2_7": float(sets["2.7"]["ii"]["median"]) if "2.7" in sets else None,
            "mad_2_7": float(sets["2.7"]["ii"]["mad"]) if "2.7" in sets else None,
            "n_2_7": int(sets["2.7"]["ii"]["n"]) if "2.7" in sets else None,
            "records": t2cal.get("records"),
            "ppc_spherical": {"sigma": float(sph["sigma"]), "d_pooled": dict(sph["d_pooled"]), "class": sph["class"]},
            "compute_hours_recorded": t2cal.get("compute_hours")}


def lf_effect(g2_summary, g2_ppc, cal):
    """README 4.18: G2's median σ̂ and D(BP - RP) against T2-CAL's 2.7 set and spherical PPC (reported only)."""
    m27 = cal.get("median_2_7")
    d_cal = cal["ppc_spherical"]["d_pooled"].get("bp_rp")
    d_g2 = g2_ppc["d_pooled"].get("bp_rp") if g2_ppc else None
    return {"g2_median_ii": g2_summary.get("median"), "t2cal_2_7_median_ii": m27,
            "median_shift_kpc": (g2_summary["median"] - m27) if (m27 is not None and g2_summary.get("n")) else None,
            # Monte Carlo standard error of the shift: 1.2533 x 1.4826 x MAD / sqrt(n) per set, in quadrature
            "median_shift_se_kpc": (math.hypot(1.2533 * 1.4826 * g2_summary["mad"] / math.sqrt(g2_summary["n"]),
                                               1.2533 * 1.4826 * cal["mad_2_7"] / math.sqrt(cal["n_2_7"]))
                                    if (cal.get("mad_2_7") is not None and cal.get("n_2_7") and g2_summary.get("n")
                                        and g2_summary.get("mad") is not None) else None),
            "g2_d_bp_rp": d_g2, "t2cal_spherical_d_bp_rp": d_cal,
            "t2cal_spherical_ppc_sigma": cal["ppc_spherical"]["sigma"],
            "d_bp_rp_shift": (d_g2 - d_cal) if (d_g2 is not None and d_cal is not None) else None,
            "note": "T2-CAL's spherical PPC was drawn at its σ point value, not at 2.7 kpc (README 4.15)"}


def refit_record(kind, value, sigma, at_bound, f5, sigma_data, secs):
    return {"kind": kind, "value": float(value), "sigma_ii": float(sigma), "at_bound": bool(at_bound),
            "f5_sph": float(f5), "shift_kpc": float(sigma - sigma_data), "secs": float(secs),
            "note": "f5 at the refitted σ̂, not calibrated (README 4.18 (2))"}
