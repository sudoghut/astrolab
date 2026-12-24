"""S2 of amendment 5 (README 2.6, 3.1, 4.7): the Sun's motion among the stars from SOHO/LASCO C3 frames.

Only star pixel positions, the occulter's shadow and the observation time are used. The JPEG2000 header's
WCS (CRPIX, CROTA: the Sun centre and roll from SOHO's attitude and ephemeris) and CDELT are never used in
the analysis; they are read only for the audit of what the image processing did (README 3.1).
"""
import datetime as dt
import math
import re
from pathlib import Path

import numpy as np

JP2_BASE = "https://api.helioviewer.org/jp2/LASCO-C3/"
FIRST_DATE = dt.date(2020, 1, 1)
STEP_DAYS = 4
N_DATES = 100
TARGET_UTC_H = 12
FRAME_MAX_BYTES = 2_000_000
INDEX_MAX_BYTES = 500_000


def dates():
    return [FIRST_DATE + dt.timedelta(days=STEP_DAYS * k) for k in range(N_DATES)]


def folder_url(day):
    return f"{JP2_BASE}{day:%Y/%m/%d}/white-light/"


def frame_names(index_html):
    return sorted(set(re.findall(r'href="(\d{4}_\d\d_\d\d__\d\d_\d\d_\d\d_\d{3}__SOHO_LASCO_C3_white-light\.jp2)"', index_html)))


def frame_time(name):
    y, mo, d, _, h, mi, s, ms = re.match(r"(\d{4})_(\d\d)_(\d\d)_(_)(\d\d)_(\d\d)_(\d\d)_(\d{3})", name).groups()
    return dt.datetime(int(y), int(mo), int(d), int(h), int(mi), int(s), int(ms) * 1000)


def header(path):
    b = Path(path).read_bytes()
    m = re.search(rb"<fits>.*?</fits>", b, re.S)
    xml = m.group(0).decode(errors="replace") if m else ""
    out = {}
    for k in ("DATE_OBS", "TIME_OBS", "EXPTIME", "FILTER", "POLAR", "CDELT1", "CROTA", "CRPIX1", "CRPIX2", "NAXIS1"):
        mm = re.search(rf"<{k}[^>]*>([^<]*)</", xml)
        if mm:
            out[k] = mm.group(1).strip()
    return out


def load(path):
    from PIL import Image
    return np.asarray(Image.open(path)).astype(float)


# ---------------------------------------------------------------- the occulter and the stars

def occulter(img, guess=(512.0, 512.0), r_max=140.0):
    """Centre and radius of the occulter's shadow (the dark disc around the image centre), by a circle fit to
    its edge. Pixels of the pylon are excluded by the fit's own outlier cut. Returns (x, y, r, rms, n)."""
    from scipy import ndimage, optimize
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    dark = img <= 0.5
    lab, _ = ndimage.label(dark & (np.hypot(xx - guess[0], yy - guess[1]) < r_max))
    core = lab[int(guess[1]), int(guess[0])]
    disc = lab == core if core else dark & (np.hypot(xx - guess[0], yy - guess[1]) < r_max)
    edge = disc & ~ndimage.binary_erosion(disc)
    ey, ex = np.nonzero(edge)
    p = np.array([guess[0], guess[1], 70.0])
    keep = np.ones(len(ex), bool)
    for _ in range(4):
        sol = optimize.least_squares(lambda q: np.hypot(ex[keep] - q[0], ey[keep] - q[1]) - q[2], p)
        p = sol.x
        r = np.hypot(ex - p[0], ey - p[1]) - p[2]
        keep = np.abs(r) < 2.0
    rms = float(np.sqrt(np.mean(r[keep] ** 2)))
    return float(p[0]), float(p[1]), float(p[2]), rms, int(keep.sum())


def find_stars(img, occ, nsig=8.0, box=15, edge=12, occ_factor=1.25, max_sources=300):
    """Point sources >= nsig above the local background (MAD in a box), Gaussian-centred; away from the
    zero-valued mask (pylon, field edge) by `edge` px, outside occ_factor x the occulter radius, and away from
    bright coronal structure (pixels > 3 sigma above the radial median profile, README 4.7 S2 step 1).
    Saturated (255) sources are dropped. Returns (N, 3): x, y, peak above background."""
    from scipy import ndimage, optimize
    med = ndimage.median_filter(img, size=box)
    res = img - med
    mad = ndimage.median_filter(np.abs(res), size=box) * 1.4826 + 1e-6
    valid = ndimage.binary_erosion(img > 0.5, iterations=edge)
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    rr = np.hypot(xx - occ[0], yy - occ[1])
    valid &= rr > occ_factor * occ[2]
    # radial median profile of the background (corona); mask its bright structures
    rb = rr.astype(int)
    prof = ndimage.median(med, labels=rb, index=np.arange(rb.max() + 1))
    pmad = ndimage.median(np.abs(med - np.asarray(prof)[rb]), labels=rb, index=np.arange(rb.max() + 1))
    valid &= (med - np.asarray(prof)[rb]) <= 3 * 1.4826 * np.asarray(pmad)[rb] + 1e-6
    peak = (res == ndimage.maximum_filter(res, size=5)) & (res > nsig * mad) & valid & (img < 254.5)
    ys, xs = np.nonzero(peak)
    order = np.argsort(-res[ys, xs])[:max_sources]
    out = []
    for y, x in zip(ys[order], xs[order]):
        if y < 3 or x < 3 or y > img.shape[0] - 4 or x > img.shape[1] - 4:
            continue
        cut = res[y - 3:y + 4, x - 3:x + 4]
        if (img[y - 3:y + 4, x - 3:x + 4] >= 254.5).any():
            continue
        gy, gx = np.mgrid[-3:4, -3:4]
        def model(p):
            return (p[0] * np.exp(-((gx - p[1]) ** 2 + (gy - p[2]) ** 2) / (2 * p[3] ** 2)) + p[4] - cut).ravel()
        try:
            s = optimize.least_squares(model, [cut.max(), 0, 0, 1.0, 0], bounds=([0, -2, -2, 0.4, -np.inf], [np.inf, 2, 2, 3, np.inf]))
        except Exception:
            continue
        if s.success and s.x[3] < 2.5:
            out.append((x + s.x[1], y + s.x[2], s.x[0]))
    return np.array(out) if out else np.zeros((0, 3))


# ---------------------------------------------------------------- matching two frames

def undistort(xy, c, k1):
    """Radial correction about the centre c: q -> q (1 + k1 |q|^2 / 512^2), one k1 for all frames."""
    q = xy[:, :2] - np.asarray(c)
    return np.asarray(c) + q * (1 + k1 * (q ** 2).sum(axis=1) / 512.0 ** 2)[:, None]


def sim_apply(p, a):
    """Similarity a = (s cos th, s sin th, tx, ty): x' = [[a0, -a1], [a1, a0]] x + t."""
    return np.stack([a[0] * p[:, 0] - a[1] * p[:, 1] + a[2], a[1] * p[:, 0] + a[0] * p[:, 1] + a[3]], axis=1)


def sim_inverse(a):
    s2 = a[0] ** 2 + a[1] ** 2
    b0, b1 = a[0] / s2, -a[1] / s2
    return np.array([b0, b1, -(b0 * a[2] - b1 * a[3]), -(b1 * a[2] + b0 * a[3])])


def sim_fit(p, q, w=None):
    """Least-squares similarity mapping p -> q (linear in a)."""
    n = len(p)
    A = np.zeros((2 * n, 4)); b = np.zeros(2 * n)
    A[0::2] = np.stack([p[:, 0], -p[:, 1], np.ones(n), np.zeros(n)], axis=1)
    A[1::2] = np.stack([p[:, 1], p[:, 0], np.zeros(n), np.ones(n)], axis=1)
    b[0::2], b[1::2] = q[:, 0], q[:, 1]
    a, *_ = np.linalg.lstsq(A, b, rcond=None)
    r = (A @ a - b).reshape(-1, 2)
    dof = max(1, 2 * n - 4)
    s2 = float((r ** 2).sum() / dof)
    cov = np.linalg.inv(A.T @ A) * s2
    return a, r, cov


def match_pair(A, B, rot_range_deg=3.0, rot_step_deg=0.25, bin_px=8.0, tol_px=2.0, clip=5.0, centre=(512.0, 512.0), seed=None):
    """Match star lists A -> B (x, y, peak). The two frames differ by a small rotation (or a small rotation
    plus a half turn when the camera has flipped) and a shift: vote over rotation about the image centre and
    shift on all star pairs, then refine a similarity on the nearest neighbours with shrinking tolerance and
    one 5-sigma clip. Returns dict or None. Triangle matching (README 4.7) is replaced by this vote; see log."""
    from scipy.spatial import cKDTree
    c0 = np.array(centre)
    if seed is not None:
        return _refine(A, B, np.asarray(seed, float), -1, bin_px, tol_px, clip)
    best = (0, 0.0, None)
    ths = np.concatenate([np.arange(-rot_range_deg, rot_range_deg + 1e-9, rot_step_deg),
                          180 + np.arange(-rot_range_deg, rot_range_deg + 1e-9, rot_step_deg)])
    a0 = A[:, :2] - c0
    for th_deg in ths:
        th = math.radians(th_deg)
        c, s = math.cos(th), math.sin(th)
        ra = np.stack([c * a0[:, 0] - s * a0[:, 1], s * a0[:, 0] + c * a0[:, 1]], axis=1) + c0
        d = (B[None, :, :2] - ra[:, None, :]).reshape(-1, 2)
        for off in (0.0, bin_px / 2):
            key = np.floor((d + off) / bin_px).astype(int)
            u, cnt = np.unique(key, axis=0, return_counts=True)
            i = int(np.argmax(cnt))
            if cnt[i] > best[0]:
                best = (int(cnt[i]), th, u[i] * bin_px - off + bin_px / 2)
    if best[0] < 8:
        return None
    _, th, t = best
    c, s = math.cos(th), math.sin(th)
    tt = c0 + t - np.array([c * c0[0] - s * c0[1], s * c0[0] + c * c0[1]])
    sim = np.array([c, s, tt[0], tt[1]])
    return _refine(A, B, sim, best[0], bin_px, tol_px, clip)


def _refine(A, B, sim, votes, bin_px, tol_px, clip):
    from scipy.spatial import cKDTree
    tree = cKDTree(B[:, :2])
    for tol in (bin_px, 3 * tol_px, tol_px):
        d, j = tree.query(sim_apply(A[:, :2], sim), distance_upper_bound=tol)
        ok = np.isfinite(d)
        if ok.sum() < 8:
            return None
        sim, r, _ = sim_fit(A[ok, :2], B[j[ok], :2])
    ia, ib = np.nonzero(ok)[0], j[ok]
    med = np.median(r, axis=0)
    sd = 1.4826 * np.median(np.abs(r - med), axis=0) + 1e-9
    keep = ~(np.abs(r - med) > clip * sd).any(axis=1)
    sim, r, cov = sim_fit(A[ia[keep], :2], B[ib[keep], :2])
    return {"sim": sim, "cov": cov, "n": int(keep.sum()), "n_clipped": int((~keep).sum()), "votes": votes,
            "rms_px": float(np.sqrt((r ** 2).sum(axis=1).mean())), "rot_deg": math.degrees(math.atan2(sim[1], sim[0])),
            "scale": float(math.hypot(sim[0], sim[1])), "ia": ia[keep], "ib": ib[keep]}


def roll_state(img, occ, r_lo=1.3, r_hi=400.0, nbins=72):
    """Direction (deg, image angle from +x towards +y) of the occulter pylon, the zero-valued arm that holds the
    occulter and turns with the spacecraft: the peak of the angular histogram of zero pixels in an annulus around
    the occulter. Measured from the image; the header's CROTA is not used."""
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    r = np.hypot(xx - occ[0], yy - occ[1])
    m = (img <= 2) & (r > r_lo * occ[2]) & (r < r_hi)
    ang = np.degrees(np.arctan2(yy[m] - occ[1], xx[m] - occ[0]))
    h, e = np.histogram(ang, bins=nbins, range=(-180, 180))
    i = int(np.argmax(h))
    sel = (ang >= e[i] - 10) & (ang < e[i + 1] + 10)
    return float(np.degrees(np.angle(np.exp(1j * np.radians(ang[sel])).mean())))


# ---------------------------------------------------------------- distortion, chain and bundle

def distortion_fit(raw, matches, c0, iters=3):
    """One radial term and its centre common to all frames, fitted to the consecutive-pair star matches through
    per-pair similarities (README 4.7 S2 step 2). matches: {(a, b): sim}. Returns (c, k1, rms_px, n_stars)."""
    from scipy.optimize import least_squares
    from scipy.spatial import cKDTree
    c, k1, sims = np.asarray(c0, float), 0.0, dict(matches)
    for _ in range(iters):
        M = {}
        for (a, b), sim in sims.items():
            A, B = undistort(raw[a], c, k1), undistort(raw[b], c, k1)
            tree = cKDTree(B)
            ok = None
            for tol in (8.0, 6.0, 5.0, 4.0, 3.0):
                d, j = tree.query(sim_apply(A, sim), distance_upper_bound=tol)
                ok = np.isfinite(d)
                if ok.sum() < 8:
                    break
                sim, _, _ = sim_fit(A[ok], B[j[ok]])
            if ok is not None and ok.sum() >= 8:
                M[(a, b)] = (np.nonzero(ok)[0], j[ok], sim)

        def res(x):
            out = []
            for (a, b), (ia, ib, _) in M.items():
                out.append(sim_fit(undistort(raw[a][ia], x[:2], x[2]), undistort(raw[b][ib], x[:2], x[2]))[1].ravel())
            return np.concatenate(out)
        sol = least_squares(res, np.r_[c, k1])
        c, k1 = sol.x[:2], float(sol.x[2])
        sims = {key: v[2] for key, v in M.items()}
        r = sol.fun.reshape(-1, 2)
    return c, k1, float(np.sqrt((r ** 2).sum(axis=1).mean())), len(r)


def sun_step(sim_ab, occ_a, occ_b):
    """The Sun's displacement among the stars from frame a to frame b, in frame a's (undistorted) pixels."""
    return sim_apply(np.asarray(occ_b)[None], sim_inverse(sim_ab))[0] - np.asarray(occ_a)


def chain_attitudes(steps, rots, sig):
    """Initial camera attitudes by parallel transport along the Sun's steps (only a starting point for the
    bundle). Columns of R_k: image +x, image +y, the direction of the occulter centre."""
    n = np.array([1.0, 0, 0]); e1 = np.array([0, 1.0, 0]); e2 = np.array([0, 0, 1.0])
    R = [np.c_[e1, e2, n]]
    for s, th in zip(steps, rots):
        v = s[0] * e1 + s[1] * e2
        a = np.linalg.norm(v) * sig
        u = v / np.linalg.norm(v)
        n2 = math.cos(a) * n + math.sin(a) * u
        w = -math.sin(a) * n + math.cos(a) * u
        f1, f2 = e1 + (e1 @ u) * (w - u), e2 + (e2 @ u) * (w - u)
        c, sn = math.cos(th), math.sin(th)
        e1, e2, n = c * f1 + sn * f2, -sn * f1 + c * f2, n2
        R.append(np.c_[e1, e2, n])
    return np.array(R)


def unproject(p, c, k1, sig):
    q = undistort(p, c, k1) - np.asarray(c)
    return np.c_[sig * q, np.ones(len(q))]


def bundle(R0, pairs, c0, k1_0, sig0, clip=5.0, groups=None, x_start=None):
    """All frames' attitudes, the common distortion (centre, k1) and the pixel scale from every matched star
    pair at once: the direction of a star seen in frame a, turned by R_b^T R_a, must fall on the same star in
    frame b (gnomonic tangent plane). Frame 0 fixes the gauge. The scale is fixed by the loop closing on itself
    (the pairs a year apart). pairs: list of (a, b, xy_a, xy_b) in raw pixels. One 5-sigma clip.
    groups (optional, one integer per frame, 0 = reference): each other group gets its own relative scale
    change ds_g and distortion change dk_g, for the image-geometry disjunct (amendment 5c, after review)."""
    from scipy.optimize import least_squares
    from scipy.sparse import lil_matrix
    from scipy.spatial.transform import Rotation
    N = len(R0)
    g = np.zeros(N, int) if groups is None else np.asarray(groups, int)
    G = int(g.max()) + 1
    NG = 4 + 2 * (G - 1)
    A = np.concatenate([p[2] for p in pairs]); B = np.concatenate([p[3] for p in pairs])
    ia = np.concatenate([[p[0]] * len(p[2]) for p in pairs]); ib = np.concatenate([[p[1]] * len(p[2]) for p in pairs])

    def att(x):
        om = np.r_[np.zeros(3), x[NG:]].reshape(N, 3)
        return np.einsum("kij,kjl->kil", R0, Rotation.from_rotvec(om).as_matrix())

    def frame_geom(x):
        ds = np.r_[0.0, x[4:4 + G - 1]][g]
        dk = np.r_[0.0, x[4 + G - 1:NG]][g]
        return math.exp(x[3]) * (1 + ds), x[2] + dk

    def unp(P, c, k1, sig):
        q = P - c
        q = q * (1 + k1 * (q ** 2).sum(axis=1) / 512.0 ** 2)[:, None]
        return np.c_[sig[:, None] * q, np.ones(len(q))]

    def resid(x, A, B, ia, ib):
        sigf, kf = frame_geom(x); R = att(x)
        da, db = unp(A, x[:2], kf[ia], sigf[ia]), unp(B, x[:2], kf[ib], sigf[ib])
        w = np.einsum("nji,njk,nk->ni", R[ib], R[ia], da)
        return ((w[:, :2] / w[:, 2:3] - db[:, :2]) / sigf[ib][:, None]).ravel()

    def sparsity(ia, ib):
        J = lil_matrix((2 * len(ia), NG + 3 * (N - 1)), dtype=int)
        for i in range(len(ia)):
            for r in (2 * i, 2 * i + 1):
                J[r, :NG] = 1
                for k in (ia[i], ib[i]):
                    if k > 0:
                        J[r, NG + 3 * (k - 1):NG + 3 * k] = 1
        return J
    if x_start is not None:
        x0 = np.r_[x_start[:4], np.zeros(NG - 4), x_start[4:]]
    else:
        x0 = np.r_[c0, k1_0, math.log(sig0), np.zeros(NG - 4), np.zeros(3 * (N - 1))]
    sol = least_squares(resid, x0, args=(A, B, ia, ib), jac_sparsity=sparsity(ia, ib), x_scale="jac")
    r = np.hypot(*sol.fun.reshape(-1, 2).T)
    med = np.median(r); keep = r <= med + clip * 1.4826 * np.median(np.abs(r - med))
    A, B, ia, ib = A[keep], B[keep], ia[keep], ib[keep]
    sol = least_squares(resid, sol.x, args=(A, B, ia, ib), jac_sparsity=sparsity(ia, ib), x_scale="jac")
    r2 = sol.fun.reshape(-1, 2)
    dof = max(1, r2.size - len(sol.x))
    s2 = float((r2 ** 2).sum() / dof)
    JTJ = (sol.jac.T @ sol.jac).toarray() if hasattr(sol.jac, "toarray") else sol.jac.T @ sol.jac
    cov = np.linalg.pinv(JTJ) * s2
    x = sol.x
    sd = np.sqrt(np.diag(cov))
    out = {"R": att(x), "c": x[:2], "k1": float(x[2]), "sig": math.exp(x[3]), "rms_px": float(np.sqrt((r2 ** 2).sum(axis=1).mean())),
           "n_stars": int(keep.sum()), "n_clipped": int((~keep).sum()), "frac_clipped": float((~keep).mean()),
           "sig_rel_err": float(sd[3]), "k1_err": float(sd[2]), "x": x[:4].tolist() + x[NG:].tolist()}
    if G > 1:
        out["ds"] = [float(v) for v in x[4:4 + G - 1]]; out["s_ds"] = [float(v) for v in sd[4:4 + G - 1]]
        out["dk"] = [float(v) for v in x[4 + G - 1:NG]]; out["s_dk"] = [float(v) for v in sd[4 + G - 1:NG]]
    return out


def sun_dirs(R, occ, c, k1, sig):
    d = unproject(np.asarray(occ), c, k1, sig)
    d /= np.linalg.norm(d, axis=1)[:, None]
    return np.einsum("kij,kj->ki", R, d)


# ---------------------------------------------------------------- closure, great circle and the year's fit

def closure(td, occ_u, U, step_info, first, later, match=None):
    """P from frames a year apart matched directly (README 4.7 S2 step 3). For each (E, L): the Sun of L mapped
    into E's stars, its offset u along the path (unit vector of the step E -> E+1) and c across; the Sun was at
    E's place u / v days before t_L, v the speed of the step E -> E+1. Returns list of dicts."""
    match = match or match_pair
    out = []
    for E in first:
        for L in later:
            if not (330 < td[L] - td[E] < 400):
                continue
            m = match(U[E], U[L], bin_px=6, tol_px=1.5)
            if m is None or m["n"] < 10:
                continue
            off = sun_step(m["sim"], occ_u[E], occ_u[L])
            s, dtt = step_info[E]
            v = math.hypot(*s) / dtt
            uh = s / math.hypot(*s)
            u = float(off @ uh); cr = float(off @ np.array([-uh[1], uh[0]]))
            if abs(u) / v > 8.0:
                continue
            out.append({"E": E, "L": L, "n": m["n"], "rms_px": m["rms_px"], "u_px": u, "cross_px": cr,
                        "P_d": float(td[L] - u / v - td[E])})
    return out


def great_circle(n, idx):
    """Pole of the best plane through the origin for the Sun directions n[idx], by least squares on the
    latitudes (two angles). Returns pole, beta (arcsec) for all frames."""
    from scipy.optimize import least_squares
    _, _, vt = np.linalg.svd(n[idx])

    def pole(a):
        v = vt[2] + a[0] * vt[0] + a[1] * vt[1]
        return v / np.linalg.norm(v)
    sol = least_squares(lambda a: np.arcsin(n[idx] @ pole(a)), np.zeros(2))
    p = pole(sol.x)
    return p, np.degrees(np.arcsin(n @ p)) * 3600


def half_year_fit(t, y, psa_lo=150.0, psa_hi=200.0, fixed_period=None, extra=None):
    """y(t) = y0 + A sin(2 pi t / P_sa) + B cos(2 pi t / P_sa) [+ D extra] with P_sa free in [psa_lo, psa_hi]
    (arcsec), or fixed at fixed_period. extra (optional) is one more regressor (a roll-state offset)."""
    from scipy.optimize import least_squares
    ex = np.zeros_like(t) if extra is None else np.asarray(extra, float)

    def model(p, P):
        return p[0] + p[1] * np.sin(2 * math.pi * t / P) + p[2] * np.cos(2 * math.pi * t / P) + p[3] * ex
    best, bestP = None, None
    starts = [fixed_period] if fixed_period else np.arange(psa_lo, psa_hi + 1e-9, 5.0)
    for P0 in starts:
        if fixed_period:
            s = least_squares(lambda p: model(p, fixed_period) - y, [0, 100, 0, 0])
            P = fixed_period
        else:
            s = least_squares(lambda p: model(p[:4], p[4]) - y, [0, 100, 0, 0, P0],
                              bounds=([-1e5] * 4 + [psa_lo], [1e5] * 4 + [psa_hi]))
            P = s.x[4]
        if best is None or s.cost < best.cost:
            best, bestP = s, P
    p = best.x
    return {"A_arcsec": float(math.hypot(p[1], p[2])), "P_sa_d": float(bestP), "y0": float(p[0]),
            "sin": float(p[1]), "cos": float(p[2]), "extra": float(p[3]), "resid": best.fun}


def lambda_model(p, t, extra=None):
    l0, P, a1, b1, A, ph, Psa = p[:7]
    w = 2 * math.pi / P
    y = l0 + w * t + a1 * np.cos(w * t) + b1 * np.sin(w * t) + A * np.sin(2 * math.pi * t / Psa + ph)
    return y if extra is None else y + p[7] * extra


def lambda_fit(t, lam, P0, psa_lo=150.0, psa_hi=200.0, extra=None):
    """README 4.7 S2 step 4: lambda(t) with the first harmonic and a half-year term of free period. `extra`
    (optional) adds one more regressor, used only for the roll-state sensitivity check."""
    from scipy.optimize import least_squares
    best = None
    lo = [-1, 300, -1, -1, 0, -10, psa_lo] + ([-1] if extra is not None else [])
    hi = [1, 400, 1, 1, 0.1, 10, psa_hi] + ([1] if extra is not None else [])
    for Psa in np.arange(psa_lo, psa_hi + 1e-9, 5.0):
        for ph in (0.0, 2.0, 4.0):
            x0 = [lam[0], P0, 0.0, 0.0, 0.004, ph, Psa] + ([0.0] if extra is not None else [])
            s = least_squares(lambda p: (lambda_model(p, t, extra) - lam) * 206264.806, x0, bounds=(lo, hi))
            if best is None or s.cost < best.cost:
                best = s
    p, r = best.x, best.fun
    dof = len(t) - len(p)
    C = np.linalg.inv(best.jac.T @ best.jac) * float((r ** 2).sum() / dof)
    sd = np.sqrt(np.diag(C))
    q = math.hypot(p[2], p[3])
    g = np.zeros(len(p)); g[2], g[3] = p[2] / q, p[3] / q
    sq = math.sqrt(g @ C @ g)
    return {"p": [float(v) for v in p], "sd": [float(v) for v in sd], "rms_arcsec": float(np.sqrt((r ** 2).mean())),
            "q": q, "sq": sq, "P_fit_d": float(p[1]), "sP_fit_d": float(sd[1]), "A_sa_rad": float(p[4]),
            "sA_sa_rad": float(sd[4]), "P_sa_d": float(p[6]), "sP_sa_d": float(sd[6]), "resid_arcsec": [float(v) for v in r]}


# ---------------------------------------------------------------- the whole of S2

FETCH_EXTRA_DAYS = 3          # a date with no frame within 12 h of noon moves to the next day, up to 3 days
CLOSURE_FIRST = range(0, 8)   # frames of 2020-01-01 .. 2020-01-29
GC_LAST = 91                  # great circle and scale use frames 0..91 (one turn); all frames go into the fit
B_MAX_PASS_DEG = 0.1
DELTA_P_FLOOR_D = 0.02
RHO_FLOOR = 0.03
GEOM_LIMIT = 1e-3
GEOM_QUARTER_D = 91.5     # image-geometry groups: quarters of 2020 (the last 8 frames of 2021 a fifth group)


def _get_frames(ctx):
    out = []
    for d in dates():
        got = None
        for extra in range(FETCH_EXTRA_DAYS + 1):
            day = d + dt.timedelta(days=extra)
            try:
                idx = ctx.http(folder_url(day), label=f"LASCO C3 index {day}", suffix=".html", max_bytes=INDEX_MAX_BYTES)
            except Exception as e:
                if "404" in str(e):
                    continue
                raise
            names = frame_names(Path(idx).read_text())
            tgt = dt.datetime(day.year, day.month, day.day, TARGET_UTC_H)
            if not names:
                continue
            n = min(names, key=lambda s: abs((frame_time(s) - tgt).total_seconds()))
            if abs((frame_time(n) - tgt).total_seconds()) > 12 * 3600:
                continue
            got = (day, n)
            break
        if got is None:
            out.append({"date": str(d), "missing": True})
            continue
        p = ctx.http(folder_url(got[0]) + got[1], label=f"LASCO C3 {got[1]}", suffix=".jp2", max_bytes=FRAME_MAX_BYTES,
                     note="S2 LASCO C3 frame (Helioviewer JPEG2000); user consent 2026-12-24 (log.md)")
        out.append({"date": str(d), "day": str(got[0]), "name": got[1], "path": str(p)})
    return out


def run_s2(ctx):
    """S2 `z11.sun_motion`: the Sun among the stars, the sidereal year P and rho from LASCO C3 (README 4.7 S2)."""
    frames = [f for f in _get_frames(ctx) if not f.get("missing")]
    N = len(frames)
    T = [frame_time(f["name"]) for f in frames]
    td = np.array([(t - T[0]).total_seconds() / 86400 for t in T])
    occs, stars, pylon, hdr = [], [], [], []
    for f in frames:
        img = load(f["path"])
        o = occulter(img)
        occs.append(o); stars.append(find_stars(img, o)); pylon.append(roll_state(img, o))
        h = header(f["path"]); hdr.append({"CROTA": float(h.get("CROTA", "nan")), "FILTER": h.get("FILTER", "")})
    ctx.log(f"S2: {N} frames, {min(len(s) for s in stars)}-{max(len(s) for s in stars)} stars each")
    occ = np.array([o[:2] for o in occs])
    ref = pylon[0]
    flipped = np.array([abs(((p - ref + 180) % 360) - 180) > 90 for p in pylon])
    raw = [s[:, :2] for s in stars]

    # step 2: consecutive pairs (vote), the common distortion, then all pairs again
    sims = {}
    for k in range(N - 1):
        m = match_pair(stars[k], stars[k + 1])
        if m is not None:
            sims[(k, k + 1)] = m["sim"]
    c, k1, rms_sim, n_sim = distortion_fit(raw, sims, occ.mean(axis=0))
    ctx.log(f"S2 distortion: centre {c.round(2)}, k1 {k1:.5f}, similarity-level rms {rms_sim:.3f} px over {n_sim} star pairs")
    U = [np.c_[undistort(s[:, :2], c, k1), s[:, 2]] for s in stars]
    occ_u = undistort(occ, c, k1)
    pair, matched = {}, {}
    for k in range(N - 1):
        m = match_pair(U[k], U[k + 1], bin_px=6, tol_px=1.5, seed=sims.get((k, k + 1)))
        if m is None or m["n"] < 10:
            m = match_pair(U[k], U[k + 1], bin_px=6, tol_px=1.5)
        if m is not None and m["n"] >= 10:
            pair[(k, k + 1)] = m
    missing = [k for k in range(N - 1) if (k, k + 1) not in pair]
    if missing:
        raise RuntimeError(f"S2: consecutive pairs without a match: {missing}")
    for k in range(N - 2):
        a, b = pair[(k, k + 1)]["sim"], pair[(k + 1, k + 2)]["sim"]
        seed = np.array([b[0] * a[0] - b[1] * a[1], b[0] * a[1] + b[1] * a[0],
                         b[0] * a[2] - b[1] * a[3] + b[2], b[1] * a[2] + b[0] * a[3] + b[3]])
        m = match_pair(U[k], U[k + 2], bin_px=6, tol_px=1.5, seed=seed)
        if m is not None and m["n"] >= 10:
            pair[(k, k + 2)] = m
    step_info = {k: (sun_step(pair[(k, k + 1)]["sim"], occ_u[k], occ_u[k + 1]), td[k + 1] - td[k]) for k in range(N - 1)}
    pair_scale = np.array([pair[(k, k + 1)]["scale"] for k in range(N - 1)])

    # step 3: closure
    later = [k for k in range(N) if 330 < td[k] < 400 and not flipped[k]]
    clo = closure(td, occ_u, U, step_info, [k for k in CLOSURE_FIRST if not flipped[k]], later)
    for cl in clo:
        pair[(cl["E"], cl["L"])] = match_pair(U[cl["E"]], U[cl["L"]], bin_px=6, tol_px=1.5)
    Pc = np.array([cl["P_d"] for cl in clo])
    nE = len({cl["E"] for cl in clo})
    P_closure = float(Pc.mean())
    sP = float(Pc.std(ddof=1) / math.sqrt(nE))
    ctx.log(f"S2 closure: P {P_closure:.4f} d from {len(clo)} pairings over {nE} first frames, sigma {sP:.4f} d")

    # the bundle: attitudes, distortion and the scale from all matched stars at once
    steps = np.array([step_info[k][0] for k in range(N - 1)])
    rots = np.array([math.atan2(pair[(k, k + 1)]["sim"][1], pair[(k, k + 1)]["sim"][0]) for k in range(N - 1)])
    gc0 = [clo_ for clo_ in clo if clo_["E"] == 0]
    span_px = np.hypot(*steps[:gc0[0]["L"]].T).sum() - gc0[0]["u_px"] if gc0 else np.hypot(*steps[:GC_LAST].T).sum()
    sig0 = 2 * math.pi / span_px
    R0 = chain_attitudes(steps, rots, sig0)
    bpairs = [(a, b, raw[a][m["ia"]], raw[b][m["ib"]]) for (a, b), m in pair.items() if m is not None]
    bd = bundle(R0, bpairs, occ.mean(axis=0), k1, sig0)
    ctx.log(f"S2 bundle: {bd['n_stars']} star pairs ({bd['n_clipped']} clipped), rms {bd['rms_px']:.3f} px, "
            f"scale {math.degrees(bd['sig']) * 3600:.3f} arcsec/px")
    n = sun_dirs(bd["R"], occ, bd["c"], bd["k1"], bd["sig"])

    # step 6: great circle (literal), then with the half-year term (amendment 5c)
    idx = np.arange(min(GC_LAST + 1, N))
    pole, beta = great_circle(n, idx)
    b_max_lit = float(np.abs(beta[idx]).max()) / 3600
    hy = half_year_fit(td[idx], beta[idx])
    b_max_hy = float(np.abs(hy["resid"]).max()) / 3600

    # step 4: lambda(t)
    e1 = n[0] - (n[0] @ pole) * pole; e1 /= np.linalg.norm(e1); e2 = np.cross(pole, e1)
    lam = np.unwrap(np.arctan2(n @ e2, n @ e1))
    sense = 1.0 if lam[10] > lam[0] else -1.0
    lam = sense * lam
    lf = lambda_fit(td, lam, P_closure)
    lf_roll = lambda_fit(td, lam, P_closure, extra=flipped.astype(float))
    # beta variants reported with amendment 5c (after review): lambda's half-year period; a roll-state offset
    hy_fixed = half_year_fit(td[idx], beta[idx], fixed_period=lf["P_sa_d"])
    hy_roll = half_year_fit(td[idx], beta[idx], extra=flipped[idx].astype(float))
    # the scatter of the Sun proxy (the occulter centre) about the smooth path, and an audit against a fixed pixel
    res_l = np.array(lf["resid_arcsec"])
    occ_sd_state = float(np.sqrt(np.mean([occ[flipped == s_].std(axis=0).mean() ** 2 for s_ in (False, True)])))
    n_fix = sun_dirs(bd["R"], np.tile(occ.mean(axis=0), (N, 1)), bd["c"], bd["k1"], bd["sig"])
    lam_fix = sense * np.unwrap(np.arctan2(n_fix @ e2, n_fix @ e1))
    lf_fix = lambda_fit(td, lam_fix, P_closure)
    q, sq = lf["q"], lf["sq"]
    rho1 = (1 + q) / (1 - q)
    srho = 2 / (1 - q) ** 2 * sq
    A_hi = lf["A_sa_rad"] + 5 * lf["sA_sa_rad"]
    wP = 2 * math.pi / P_closure
    d_sa = 2 * (2 * math.pi / 150.0) * A_hi / wP
    rho_hi = rho1 + 5 * srho + RHO_FLOOR + d_sa
    dP = DELTA_P_FLOOR_D + 2 * A_hi / wP
    P_lo, P_hi = P_closure - (5 * sP + dP), P_closure + (5 * sP + dP)

    # step 7: image geometry over the year. The bundle again, with a scale change ds and a distortion change dk
    # for each later quarter relative to the first (amendment 5c, after review). The change of the mapping
    # pixel -> direction at radius r is ds + dk (r / 512 px)^2; its largest value over r <= 512 px, plus 5 sigma.
    groups = np.minimum((td // GEOM_QUARTER_D).astype(int), 4)
    bg = bundle(R0, bpairs, occ.mean(axis=0), k1, sig0, groups=groups, x_start=np.array(bd["x"]))
    geo = []
    for g_, (ds, sds, dk, sdk) in enumerate(zip(bg["ds"], bg["s_ds"], bg["dk"], bg["s_dk"]), start=1):
        worst = max(abs(ds), abs(ds + dk))
        geo.append({"group": g_, "n_frames": int((groups == g_).sum()), "ds": ds, "s_ds": sds, "dk": dk, "s_dk": sdk,
                    "max_change": worst, "max_change_5sigma": worst + 5 * math.hypot(sds, sdk)})
    geo_dev = max(x_["max_change_5sigma"] for x_ in geo)

    # the occulter between roll states (audit) and within (the pointing disjunct, reported)
    occ_state = {s: occ[flipped == s].mean(axis=0).tolist() for s in (False, True)}
    occ_sd = {s: occ[flipped == s].std(axis=0).tolist() for s in (False, True)}
    return {
        "frames": [{"date": f["date"], "day": f["day"], "name": f["name"], "t_d": float(td[i]),
                    "occulter": [float(v) for v in occs[i][:3]], "occ_fit_rms_px": occs[i][3], "n_stars": int(len(stars[i])),
                    "pylon_deg": pylon[i], "flipped": bool(flipped[i]), "crota_audit": hdr[i]["CROTA"],
                    "filter": hdr[i]["FILTER"], "beta_arcsec": float(beta[i]), "lambda_deg": float(np.degrees(lam[i]))}
                   for i, f in enumerate(frames)],
        "t0_utc": T[0].isoformat(),
        "distortion_similarity": {"c": c.tolist(), "k1": k1, "rms_px": rms_sim, "n": n_sim},
        "pairs": [{"a": a, "b": b, "n": m["n"], "rms_px": m["rms_px"], "rot_deg": m["rot_deg"], "scale": m["scale"],
                   "n_clipped": m["n_clipped"], "step_px": (step_info[a][0].tolist() if b == a + 1 else None), "dt_d": float(td[b] - td[a])}
                  for (a, b), m in sorted(pair.items()) if m is not None],
        "closure": {"pairings": clo, "P_d": P_closure, "sigma_d": sP, "n_first_frames": nE},
        "bundle": {k_: (v if not isinstance(v, np.ndarray) else v.tolist()) for k_, v in bd.items() if k_ != "R"},
        "scale_arcsec_per_px": math.degrees(bd["sig"]) * 3600,
        "great_circle": {"pole": pole.tolist(), "b_max_literal_deg": b_max_lit, "pass_literal": b_max_lit < B_MAX_PASS_DEG,
                         "half_year": {"A_arcsec": hy["A_arcsec"], "P_sa_d": hy["P_sa_d"], "y0": hy["y0"],
                                       "sin": hy["sin"], "cos": hy["cos"]},
                         "b_max_after_half_year_deg": b_max_hy, "pass_after_half_year": b_max_hy < B_MAX_PASS_DEG},
        "lambda_fit": {k_: v for k_, v in lf.items()},
        "roll_sensitivity": {"lambda_offset_flipped_arcsec": lf_roll["p"][7] * 206264.806,
                             "s_offset_arcsec": lf_roll["sd"][7] * 206264.806,
                             "rho1_with_offset": (1 + lf_roll["q"]) / (1 - lf_roll["q"]),
                             "d_rho1": (1 + lf_roll["q"]) / (1 - lf_roll["q"]) - (1 + q) / (1 - q),
                             "P_fit_with_offset_d": lf_roll["P_fit_d"]},
        "rho": {"q": q, "sq": sq, "rho1": rho1, "srho": srho, "A_sa_hi_rad": A_hi, "delta_sa": d_sa, "rho_hi": rho_hi},
        "interval": {"P_d": P_closure, "sigma_d": sP, "delta_P_d": dP, "P_lo_d": P_lo, "P_hi_d": P_hi},
        "geometry": {"quarters": geo, "group_of_frame": groups.tolist(), "rms_px": bg["rms_px"],
                     "max_change_5sigma": geo_dev, "limit": GEOM_LIMIT, "pass": geo_dev < GEOM_LIMIT},
        "great_circle_variants": {"b_max_lambda_period_deg": float(np.abs(hy_fixed["resid"]).max()) / 3600,
                                  "lambda_period_d": lf["P_sa_d"], "A_lambda_period_arcsec": hy_fixed["A_arcsec"],
                                  "beta_roll_offset_arcsec": hy_roll["extra"],
                                  "b_max_with_roll_offset_deg": float(np.abs(hy_roll["resid"]).max()) / 3600,
                                  "b_max_all_frames_deg": float(np.abs(half_year_fit(td, beta)["resid"]).max()) / 3600},
        "sun_proxy_scatter": {"lambda_resid_rms_arcsec": float(np.sqrt((res_l ** 2).mean())),
                              "lambda_resid_max_arcsec": float(np.abs(res_l).max()),
                              "lambda_resid_lag1": float(np.corrcoef(res_l[:-1], res_l[1:])[0, 1]),
                              "beta_resid_rms_arcsec": float(np.sqrt((hy["resid"] ** 2).mean())),
                              "occulter_sd_within_state_px": occ_sd_state,
                              "occulter_sd_within_state_arcsec": occ_sd_state * math.degrees(bd["sig"]) * 3600,
                              "corr_lambda_resid_occ_x": float(np.corrcoef(res_l, occ[:, 0])[0, 1]),
                              "audit_fixed_pixel": {"note": "the Sun taken at one fixed image pixel (the mean occulter "
                                                            "centre) instead of each frame's occulter centre; audit of "
                                                            "the processed images' centring, not used",
                                                    "lambda_resid_rms_arcsec": lf_fix["rms_arcsec"],
                                                    "rho1": (1 + lf_fix["q"]) / (1 - lf_fix["q"])}},
        "occulter_states": {"mean_px": {str(k_): v for k_, v in occ_state.items()}, "sd_px": {str(k_): v for k_, v in occ_sd.items()}},
        "figure_pair": {"a": 0, "b": 1, "stars_a": [[round(float(v), 2) for v in row] for row in stars[0]],
                        "stars_b": [[round(float(v), 2) for v in row] for row in stars[1]],
                        "occ_a": [float(v) for v in occs[0][:3]], "occ_b": [float(v) for v in occs[1][:3]],
                        "matched_a": [int(i) for i in pair[(0, 1)]["ia"]], "matched_b": [int(i) for i in pair[(0, 1)]["ib"]]},
        "direction_sense": "stars drift towards +x of the image (the Sun towards -x)" if np.mean(steps[:, 0]) < 0 else "stars drift towards -x",
    }
