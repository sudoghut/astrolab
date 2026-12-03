"""R22-FWD (README 4.16, T-072): forward-modelled counts of stars with Galactocentric radius below 4 kpc.

For each star, the posterior over its true parallax is the T2 line-of-sight prior n(plx) ~ plx^-4 rho(r, z)
times the Gaussian likelihood of its observed parallax (plus a zero point); the probability that the true
radius (3D or cylindrical) is below rgc is summed over the stars below each [M/H] threshold. The posterior
conditions on the parallax alone: selection that depends only on the parallax cancels, but the magnitude and
luminosity cuts carry distance information through the luminosity function, which is not modelled (as in T2a)."""
import numpy as np

from model012 import dist_grid

THRESHOLDS = (-2.0, -1.5, -1.0)


def log_density(model, theta, r2, z2):
    """log rho of README 4.3/4.4 (up to a constant): sph exp(-r^2/2s^2); flat exp(-rq^2/2s^2);
    pow (rq^2 + rc^2)^(-alpha/2), with rq^2 = r^2 + z^2 (1/q^2 - 1)."""
    if model == "sph":
        return r2 * (-0.5 / theta[0] ** 2)
    q = theta[-1]
    rq = r2 + z2 * (1.0 / (q * q) - 1.0)
    if model == "flat":
        return rq * (-0.5 / theta[0] ** 2)
    if model == "pow":
        return np.log(rq + theta[0] ** 2) * (-0.5 * theta[1])
    raise ValueError(f"unknown model {model}")


def inside_probabilities(l_deg, b_deg, plx_raw, plx_err, model, theta, zp, R0, rgc=4.0, k=300, dmin=0.2,
                         dmax=30.0, chunk=4096, R0_density=None):
    """Per-star posterior probabilities P(r < rgc) (3D) and P(R < rgc) (cylindrical) about a Centre at R0; the
    density is evaluated about R0_density (the R0 it was fitted with; default R0). NaN where the parallax or its
    error is missing or the error is not positive."""
    R0d = R0 if R0_density is None else R0_density
    d, plx, w = dist_grid(dmin, dmax, k)
    l = np.radians(np.asarray(l_deg, float))
    b = np.radians(np.asarray(b_deg, float))
    pc = np.asarray(plx_raw, float) + zp
    s = np.asarray(plx_err, float)
    n = len(pc)
    p3 = np.full(n, np.nan)
    pc_ = np.full(n, np.nan)
    ok = np.isfinite(pc) & np.isfinite(s) & (s > 0) & np.isfinite(l) & np.isfinite(b)
    idx = np.flatnonzero(ok)
    base = np.log(w) - 4.0 * np.log(plx)
    for i0 in range(0, len(idx), chunk):
        ii = idx[i0:i0 + chunk]
        cb, sb, cl = np.cos(b[ii])[:, None], np.sin(b[ii])[:, None], np.cos(l[ii])[:, None]
        dd = d[None, :]
        r2 = dd * dd - 2.0 * dd * R0 * cb * cl + R0 * R0
        z2 = (dd * sb) ** 2
        r2d = dd * dd - 2.0 * dd * R0d * cb * cl + R0d * R0d
        logp = (base[None, :] + log_density(model, theta, r2d, z2)
                - 0.5 * ((pc[ii][:, None] - plx[None, :]) / s[ii][:, None]) ** 2)
        logp -= logp.max(axis=1, keepdims=True)
        wt = np.exp(logp)
        tot = wt.sum(axis=1)
        p3[ii] = (wt * (r2 < rgc * rgc)).sum(axis=1) / tot
        pc_[ii] = (wt * ((r2 - z2) < rgc * rgc)).sum(axis=1) / tot
    return p3, pc_


def expected_counts(mh, p, thresholds=THRESHOLDS):
    """Expected number below each threshold (sum of p) and its Poisson-binomial SD; stars with NaN p excluded."""
    mh = np.asarray(mh, float)
    out = {}
    for t in thresholds:
        m = (mh < t) & np.isfinite(p)
        out[str(t)] = {"expected": float(p[m].sum()), "sd": float(np.sqrt((p[m] * (1 - p[m])).sum())),
                       "n_stars": int(m.sum()), "n_without_parallax": int(((mh < t) & ~np.isfinite(p)).sum())}
    return out


def window_label(values, lo=17100.0, hi=18900.0):
    """README 4.16 reading over the zero points: every / some / no expected count in [lo, hi]; counts on both sides
    of the window (straddling the continuum of zero points) count as "some"."""
    inside = [lo <= v <= hi for v in values]
    if all(inside):
        return "consistent at every zero point"
    if any(inside) or (min(values) < lo and max(values) > hi):
        return "consistent only at some zero points"
    return "not consistent at any zero point"


def density_gate(labels, counts_by_zp=None, lo=17100.0, hi=18900.0):
    """README 4.16: "undetermined (density)" if, at some zero point, the densities' counts straddle the window, or if
    the densities' labels differ; otherwise their common label."""
    for vals in (counts_by_zp or {}).values():
        if min(vals) < lo and max(vals) > hi:
            return "undetermined (density)"
    vals = list(labels.values())
    return vals[0] if vals and all(v == vals[0] for v in vals) else "undetermined (density)"


def pit_values(l_deg, b_deg, plx_raw, plx_err, g, bp_rp, model, theta, zp, R0, k=300, dmin=0.2, dmax=30.0,
               chunk=4096):
    """README 4.17: PIT of each star's raw parallax under the prior n(plx) ~ plx^-4 rho, its error and the version
    (ii) selection cut (raw parallax < cut): int n Phi((plx_raw - plx + zp)/s) / int n Phi((cut - plx + zp)/s)."""
    from scipy.special import ndtr
    from model012 import cut_ii
    d, plx, w = dist_grid(dmin, dmax, k)
    l = np.radians(np.asarray(l_deg, float))
    b = np.radians(np.asarray(b_deg, float))
    pr = np.asarray(plx_raw, float)
    s = np.asarray(plx_err, float)
    cut = cut_ii(np.asarray(g, float), np.asarray(bp_rp, float))
    out = np.full(len(pr), np.nan)
    base = np.log(w) - 4.0 * np.log(plx)
    for i0 in range(0, len(pr), chunk):
        sl = slice(i0, i0 + chunk)
        cb, sb, cl = np.cos(b[sl])[:, None], np.sin(b[sl])[:, None], np.cos(l[sl])[:, None]
        dd = d[None, :]
        r2 = dd * dd - 2.0 * dd * R0 * cb * cl + R0 * R0
        z2 = (dd * sb) ** 2
        lw = base[None, :] + log_density(model, theta, r2, z2)
        lw -= lw.max(axis=1, keepdims=True)
        wt = np.exp(lw)
        num = (wt * ndtr((pr[sl][:, None] - plx[None, :] + zp) / s[sl][:, None])).sum(axis=1)
        den = (wt * ndtr((cut[sl][:, None] - plx[None, :] + zp) / s[sl][:, None])).sum(axis=1)
        out[sl] = num / den
    return out


def pit_summary(pit, d_max=0.05):
    """KS distance of the PITs from uniform, decile counts, and the README 4.17 'calibrated' flag."""
    p = np.sort(pit[np.isfinite(pit)])
    n = len(p)
    if not n:
        return {"n": 0, "D": float("nan"), "calibrated": False}
    i = np.arange(1, n + 1)
    dks = float(max(np.max(i / n - p), np.max(p - (i - 1) / n)))
    dec = np.histogram(p, bins=np.linspace(0, 1, 11))[0]
    return {"n": int(n), "D": dks, "deciles": [int(x) for x in dec], "calibrated": bool(dks <= d_max)}

