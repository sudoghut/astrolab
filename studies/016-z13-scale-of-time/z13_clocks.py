"""Clocks of the U-Pb system (README 4.2-4.4): pure functions, no I/O.

Times are in Myr; decay constants in 1/Myr; half-lives in Myr.
"""
import math
from itertools import product

import numpy as np

LN2 = math.log(2.0)


def lam(half_life_myr):
    return LN2 / half_life_myr


# ------------------------------------------------------------------------------------------------ the clocks
def t_from_pb_u(ratio, lam_):
    """Pb*/U = e^(lam t) - 1  ->  t (README 4.2)."""
    return math.log1p(ratio) / lam_


def radiogenic_ratio(t, l5, l8, u):
    """R(t) = 207Pb*/206Pb* of lead made in a closed system since t: (e^(l5 t) - 1) / (U (e^(l8 t) - 1))."""
    return math.expm1(l5 * t) / (u * math.expm1(l8 * t))


def t_from_ratio(r, l5, l8, u, lo=1e-9, hi=20000.0, tol=1e-6):
    """Invert R(t) = r by bisection (R grows with t because l5 > l8; spine ratio_mono)."""
    r0 = l5 / (l8 * u)            # the limit of R as t -> 0
    if r <= r0:
        return 0.0
    if radiogenic_ratio(hi, l5, l8, u) < r:
        return float("inf")
    while hi - lo > tol:
        mid = 0.5 * (lo + hi)
        if radiogenic_ratio(mid, l5, l8, u) < r:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def production_ratio(s, l5, l8, u):
    """p(s): the ratio at which uranium of today's ratio U was making 207Pb and 206Pb a time s ago."""
    return (l5 / l8) * math.exp((l5 - l8) * s) / u


def interval_ratio(s1, s2, l5, l8, u):
    """207Pb/206Pb of lead made between s1 and s2 ago (s1 < s2)."""
    return (math.exp(l5 * s2) - math.exp(l5 * s1)) / (u * (math.exp(l8 * s2) - math.exp(l8 * s1)))


def s_star(r, l5, l8, u):
    """README 4.2: lead with no 204Pb and 207Pb/206Pb = r was partly made at least s* ago."""
    x = r * u * l8 / l5
    return math.log(x) / (l5 - l8) if x > 1 else 0.0


# ------------------------------------------------------------------------------------------------ bounds
def corners(t8, s8, t5, s5, k):
    """The four (lambda238, lambda235) corners with each half-life at its +-k sigma end."""
    return [(lam(t8 + a * k * s8), lam(t5 + b * k * s5)) for a, b in product((-1, 1), repeat=2)]


def age_lower(r_lo, u_lo, hl, k, floor_rel):
    """Lower end of the closed-system age: ratio and U already at their low ends; R lowered by the floor;
    the worst of the four decay-constant corners (README 2.1, 4.5)."""
    r = r_lo * (1 - floor_rel)
    ts = [t_from_ratio(r, l5, l8, u_lo) for l8, l5 in corners(hl["t238"], hl["s238"], hl["t235"], hl["s235"], k)]
    return min(ts)


def free_lower(r_lo, u_lo, hl, k, floor_rel):
    """Lower end of s* (README 4.2), same conventions as age_lower."""
    r = r_lo * (1 - floor_rel)
    return min(s_star(r, l5, l8, u_lo) for l8, l5 in corners(hl["t238"], hl["s238"], hl["t235"], hl["s235"], k))


def age_lower_nominal(r_lo, u_lo, hl, floor_rel):
    """As age_lower with the laboratory decay constants at their nominal values (the ledger splits the bound into this
    and the decay-constant shift, as Z00's X1 does)."""
    return t_from_ratio(r_lo * (1 - floor_rel), lam(hl["t235"]), lam(hl["t238"]), u_lo)


def free_lower_nominal(r_lo, u_lo, hl, floor_rel):
    return s_star(r_lo * (1 - floor_rel), lam(hl["t235"]), lam(hl["t238"]), u_lo)


def age_nominal(r, u, hl):
    return t_from_ratio(r, lam(hl["t235"]), lam(hl["t238"]), u)


# ------------------------------------------------------------------------------------------------ York
def york(x, sx, y, sy, rho, tol=1e-15, max_iter=500):
    """Straight-line fit with errors in both coordinates and their correlation (York et al. 2004, AJP 72, 367).
    Returns intercept a, slope b, their sigmas and covariance, chi2, MSWD, n."""
    x, sx, y, sy, rho = (np.asarray(v, float) for v in (x, sx, y, sy, rho))
    wx, wy = 1 / sx ** 2, 1 / sy ** 2
    al = np.sqrt(wx * wy)
    b = np.polyfit(x, y, 1)[0]
    for _ in range(max_iter):
        W = wx * wy / (wx + b * b * wy - 2 * b * rho * al)
        X, Y = np.sum(W * x) / W.sum(), np.sum(W * y) / W.sum()
        U, V = x - X, y - Y
        beta = W * (U / wy + b * V / wx - (b * U + V) * rho / al)
        b_new = np.sum(W * beta * V) / np.sum(W * beta * U)
        if abs(b_new - b) <= tol * max(1.0, abs(b)):
            b = b_new
            break
        b = b_new
    W = wx * wy / (wx + b * b * wy - 2 * b * rho * al)
    X, Y = np.sum(W * x) / W.sum(), np.sum(W * y) / W.sum()
    U, V = x - X, y - Y
    beta = W * (U / wy + b * V / wx - (b * U + V) * rho / al)
    a = Y - b * X
    xa = X + beta
    xbar = np.sum(W * xa) / W.sum()
    u = xa - xbar
    sb = math.sqrt(1 / np.sum(W * u * u))
    sa = math.sqrt(1 / W.sum() + xbar * xbar * sb * sb)
    chi2 = float(np.sum(W * (y - b * x - a) ** 2))
    n = len(x)
    return dict(a=float(a), b=float(b), sa=sa, sb=sb, cov_ab=float(-xbar * sb * sb), chi2=chi2, n=n,
                mswd=chi2 / (n - 2) if n > 2 else float("nan"))


def mswd_gate(n):
    """README 4.4: accept the line if MSWD <= 1 + 4 sqrt(2/nu)."""
    nu = n - 2
    return 1 + 4 * math.sqrt(2 / nu)


# ------------------------------------------------------------------------------------------------ zircon
def concordance(x, sx, y, sy, rho, u, su, hl):
    """Two clock readings of one residue and the sigma of their difference (README 4.3).
    x = 207Pb*/235U, y = 206Pb*/238U, sx, sy 1-sigma absolute, rho their correlation; u, su the assumed
    238U/235U and its 1 sigma; hl half-lives and their 1 sigma."""
    l8, l5 = lam(hl["t238"]), lam(hl["t235"])
    t8, t5 = t_from_pb_u(y, l8), t_from_pb_u(x, l5)
    d8, d5 = 1 / (l8 * (1 + y)), 1 / (l5 * (1 + x))
    var = (d5 * sx) ** 2 + (d8 * sy) ** 2 - 2 * rho * d5 * d8 * sx * sy
    var += (d5 * x * su / u) ** 2                          # x scales with the assumed U (235U = 238U / U)
    var += (t8 * hl["s238"] / hl["t238"]) ** 2 + (t5 * hl["s235"] / hl["t235"]) ** 2
    return dict(t238=t8, t235=t5, delta=t5 - t8, sigma_delta=math.sqrt(var))
