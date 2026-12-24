"""S1 of amendment 5 (README 2.6, 3.1, 4.7): the stellar day from MASN01 all-sky camera frames.

Functions for the fit, and run_s1(ctx), which fetches the frames through ctx.http and runs the pre-registered
steps with amendment 5a.
Only raw pixels and the DATE-OBS / EXPTIME keywords are used; CRVAL1/CRVAL2 are never read.
"""
import datetime as dt
import math
import re
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy import ndimage, optimize
from scipy.spatial.transform import Rotation

ARCHIVE = "https://mdallsky.astro.umd.edu/masn01-archive/"


# ---------------------------------------------------------------- archive

def folder_url(day):
    """Archive folder of the night that ends on the UTC date `day` (YYYY-MM-DD)."""
    y, m, _ = day.split("-")
    return f"{ARCHIVE}{y}/{y}-{m}/{day}/"


def frame_names(index_html):
    return sorted(set(re.findall(r'href="(MASN01-[^"]+\.fits)"', index_html)))


def frame_time(name):
    s = name[len("MASN01-"):-len(".fits")]           # 2024-01-11T05-00-10-827Z
    t = dt.datetime.strptime(s[:19], "%Y-%m-%dT%H-%M-%S")
    return t + dt.timedelta(milliseconds=int(s[20:23]))


def nearest_frame(names, target):
    return min(names, key=lambda n: abs((frame_time(n) - target).total_seconds()))


def jd(t):
    return (t - dt.datetime(2000, 1, 1, 12)).total_seconds() / 86400.0 + 2451545.0


# ---------------------------------------------------------------- stars in a frame

def find_stars(img, nsig=8.0, box=15, edge=20, max_sources=400):
    """Point sources >= nsig x local MAD-sigma above a local median background; Gaussian-centred.

    Returns array (N, 3): x, y, peak height above background. Saturated sources are dropped.
    """
    img = img.astype(float)
    sat = img.max() * 0.98
    bkg = ndimage.median_filter(img, size=box)
    res = img - bkg
    mad = ndimage.median_filter(np.abs(res), size=box) * 1.4826 + 1.0
    snr = res / mad
    peak = (snr >= nsig) & (res == ndimage.maximum_filter(res, size=5))
    ys, xs = np.nonzero(peak)
    keep = (xs > edge) & (xs < img.shape[1] - edge) & (ys > edge) & (ys < img.shape[0] - edge)
    ys, xs = ys[keep], xs[keep]
    out = []
    for x, y in zip(xs, ys):
        cut = img[y - 3:y + 4, x - 3:x + 4]
        if cut.max() >= sat:
            continue
        c = res[y - 3:y + 4, x - 3:x + 4]
        c = np.clip(c, 0, None)
        s = c.sum()
        if s <= 0:
            continue
        gy, gx = np.mgrid[-3:4, -3:4]
        cx, cy = (c * gx).sum() / s, (c * gy).sum() / s
        # refine with a symmetric 2-D Gaussian
        def model(p):
            a, x0, y0, w = p
            return a * np.exp(-((gx - x0) ** 2 + (gy - y0) ** 2) / (2 * w * w)) - c
        try:
            p = optimize.least_squares(model, [c.max(), cx, cy, 1.2], bounds=([0, -3, -3, 0.4], [np.inf, 3, 3, 4])).x
            cx, cy = p[1], p[2]
        except Exception:
            pass
        out.append((x + cx, y + cy, res[y, x]))
    out = np.array(out) if out else np.zeros((0, 3))
    if len(out) > max_sources:
        out = out[np.argsort(-out[:, 2])[:max_sources]]
    return out


# ---------------------------------------------------------------- camera model

def pix_to_vec(xy, cam):
    """Pixel -> unit vector in the camera frame (z = optical axis, near the zenith)."""
    x0, y0, f, k2 = cam["x0"], cam["y0"], cam["f"], cam.get("k2", 0.0)
    dx, dy = xy[:, 0] - x0, xy[:, 1] - y0
    r = np.hypot(dx, dy)
    th = r / f
    for _ in range(3):                                  # invert r = f th (1 + k2 th^2)
        th = r / (f * (1 + k2 * th * th))
    az = np.arctan2(dy, dx)
    return np.stack([np.sin(th) * np.cos(az), np.sin(th) * np.sin(az), np.cos(th)], axis=1)


def vec_to_pix(v, cam):
    x0, y0, f, k2 = cam["x0"], cam["y0"], cam["f"], cam.get("k2", 0.0)
    th = np.arccos(np.clip(v[:, 2], -1, 1))
    az = np.arctan2(v[:, 1], v[:, 0])
    r = f * th * (1 + k2 * th * th)
    return np.stack([x0 + r * np.cos(az), y0 + r * np.sin(az)], axis=1)


def axis_vec(tilt, azim):
    return np.array([math.sin(tilt) * math.cos(azim), math.sin(tilt) * math.sin(azim), math.cos(tilt)])


def rotate(v, a, phi):
    """Rotate vectors v about unit axis a by angle phi (Rodrigues)."""
    c, s = math.cos(phi), math.sin(phi)
    return v * c + np.cross(a, v) * s + np.outer(v @ a, a) * (1 - c)


def sky_mask(xy, cam, max_zenith_deg):
    v = pix_to_vec(xy, cam)
    return np.degrees(np.arccos(np.clip(v[:, 2], -1, 1))) <= max_zenith_deg


def count_matches(xy_a, xy_b, cam, a, phi, tol_px=3.0):
    """Stars of frame A rotated by phi about axis a, matched to frame B within tol_px."""
    from scipy.spatial import cKDTree
    if len(xy_a) == 0 or len(xy_b) == 0:
        return 0, np.zeros(0, int), np.zeros(0, int)
    pred = vec_to_pix(rotate(pix_to_vec(xy_a, cam), a, phi), cam)
    d, j = cKDTree(xy_b).query(pred, distance_upper_bound=tol_px)
    ok = np.isfinite(d)
    # one-to-one: keep the nearest A for each B
    ia, ib = np.nonzero(ok)[0], j[ok]
    order = np.argsort(d[ok])
    seen, ka, kb = set(), [], []
    for o in order:
        if ib[o] in seen:
            continue
        seen.add(ib[o]); ka.append(ia[o]); kb.append(ib[o])
    return len(ka), np.array(ka, int), np.array(kb, int)


# ---------------------------------------------------------------- night-1 bundle fit

def _vec_from_angles(lat, lon):
    return np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], axis=-1)


def _cam_from(p):
    return {"x0": p[0], "y0": p[1], "f": p[2], "k2": p[3], "k4": p[4]}


def pix_to_vec4(xy, p):
    """Inverse of vec_to_pix4 (Newton on r = f th (1 + k2 th^2 + k4 th^4))."""
    dx, dy = xy[:, 0] - p[0], xy[:, 1] - p[1]
    r = np.hypot(dx, dy)
    th = r / p[2]
    for _ in range(20):
        g = p[2] * th * (1 + p[3] * th ** 2 + p[4] * th ** 4) - r
        dg = p[2] * (1 + 3 * p[3] * th ** 2 + 5 * p[4] * th ** 4)
        th = th - g / dg
    az = np.arctan2(dy, dx)
    return np.stack([np.sin(th) * np.cos(az), np.sin(th) * np.sin(az), np.cos(th)], axis=1)


def vec_to_pix4(v, p):
    """Camera model with k2, k4: r = f th (1 + k2 th^2 + k4 th^4)."""
    th = np.arccos(np.clip(v[:, 2], -1, 1))
    az = np.arctan2(v[:, 1], v[:, 0])
    r = p[2] * th * (1 + p[3] * th ** 2 + p[4] * th ** 4)
    return np.stack([p[0] + r * np.cos(az), p[1] + r * np.sin(az)], axis=1)


def link_tracks(frames_xy, cam, ax, phis, tol_px=4.0):
    """Link detections across frames into tracks using a rough model.

    frames_xy: list of (N_j, 2) arrays; phis: rough rotation angle of each frame relative to frame 0.
    Returns list of dicts {frame_index: detection_index}.
    """
    from scipy.spatial import cKDTree
    tracks = []
    # seed every detection of every frame; predict into the others; merge identical sets
    vecs = [rotate(pix_to_vec(xy, cam), ax, -phis[j]) for j, xy in enumerate(frames_xy)]  # back to frame 0
    allv = np.concatenate(vecs)
    owner = np.concatenate([[j] * len(v) for j, v in enumerate(vecs)])
    idx = np.concatenate([np.arange(len(v)) for v in vecs])
    tree = cKDTree(allv)
    tol = tol_px / cam["f"]
    used = set()
    for i in range(len(allv)):
        if (owner[i], idx[i]) in used:
            continue
        near = tree.query_ball_point(allv[i], tol)
        tr = {}
        for n in sorted(near, key=lambda n: np.linalg.norm(allv[n] - allv[i])):
            if owner[n] not in tr:
                tr[owner[n]] = idx[n]
        if len(tr) >= 2:
            for j, k in tr.items():
                used.add((j, k))
            tracks.append(tr)
    return tracks


def bundle_fit(frames_xy, tracks, cam0, ax0, phis0, fix_frame=0):
    """Least squares: camera (x0, y0, f, k2, k4), axis (2 angles), per-frame angles, per-star sky positions.

    Returns dict with parameters, residuals (deg) per observation, and covariance of the frame angles.
    """
    nF = len(frames_xy)
    obs = [(s, j, frames_xy[j][k]) for s, tr in enumerate(tracks) for j, k in tr.items()]
    sj = np.array([o[0] for o in obs]); fj = np.array([o[1] for o in obs])
    pxy = np.array([o[2] for o in obs])
    # initial star positions: back-rotate first observation
    v0 = []
    for tr in tracks:
        j, k = next(iter(tr.items()))
        v = rotate(pix_to_vec(frames_xy[j][k:k + 1], cam0), ax0, -phis0[j])[0]
        v0.append(v)
    v0 = np.array(v0)
    lat0, lon0 = np.arcsin(np.clip(v0[:, 2], -1, 1)), np.arctan2(v0[:, 1], v0[:, 0])
    tilt0 = math.acos(ax0[2]); az0 = math.atan2(ax0[1], ax0[0])
    free_f = [j for j in range(nF) if j != fix_frame]
    p0 = np.concatenate([[cam0["x0"], cam0["y0"], cam0["f"], cam0.get("k2", 0.0), 0.0, tilt0, az0],
                         [phis0[j] for j in free_f], lat0, lon0])
    nS = len(tracks)

    def unpack(p):
        cam = p[:5]; ax = axis_vec(p[5], p[6])
        ph = np.zeros(nF); ph[free_f] = p[7:7 + len(free_f)]; ph[fix_frame] = phis0[fix_frame]
        lat = p[7 + len(free_f):7 + len(free_f) + nS]; lon = p[7 + len(free_f) + nS:]
        return cam, ax, ph, lat, lon

    def resid(p):
        cam, ax, ph, lat, lon = unpack(p)
        v = _vec_from_angles(lat[sj], lon[sj])
        out = np.empty_like(pxy)
        for j in range(nF):
            m = fj == j
            if m.any():
                out[m] = vec_to_pix4(rotate(v[m], ax, ph[j]), cam)
        return (out - pxy).ravel()

    sol = optimize.least_squares(resid, p0, method="trf", x_scale="jac")
    cam, ax, ph, lat, lon = unpack(sol.x)
    r = sol.fun.reshape(-1, 2)
    r_px = np.hypot(r[:, 0], r[:, 1])
    J = sol.jac
    dof = max(1, J.shape[0] - J.shape[1])
    s2 = (sol.fun ** 2).sum() / dof
    try:
        cov = np.linalg.pinv(J.T @ J) * s2
    except Exception:
        cov = np.full((J.shape[1], J.shape[1]), np.nan)
    sig = np.sqrt(np.diag(cov))
    return {"cam": cam.tolist(), "axis": ax.tolist(), "tilt_deg": math.degrees(sol.x[5]),
            "azim_deg": math.degrees(sol.x[6]) % 360, "phis": ph.tolist(),
            "phi_sigma": [0.0 if j == fix_frame else float(sig[7 + free_f.index(j)]) for j in range(nF)],
            "resid_px": r_px, "resid_xy": r, "obs_frame": fj, "obs_star": sj, "rms_px": float(np.sqrt(s2)),
            "lat": lat, "lon": lon, "x": sol.x}


# ---------------------------------------------------------------- later frames

def star_vectors(fit):
    return _vec_from_angles(np.asarray(fit["lat"]), np.asarray(fit["lon"]))


def search_angle(xy, fit, step_deg=0.05, tol_px=3.0, around=None, half_width_deg=180.0):
    """Rotation angle of a frame relative to night-1 frame 0 maximising matched night-1 stars."""
    from scipy.spatial import cKDTree
    cam = np.asarray(fit["cam"]); ax = np.asarray(fit["axis"]); v = star_vectors(fit)
    tree = cKDTree(xy)
    c = 0.0 if around is None else around
    grid = np.radians(np.arange(-half_width_deg, half_width_deg, step_deg)) + c
    best = (0, None)
    for phi in grid:
        pred = vec_to_pix4(rotate(v, ax, phi), cam)
        d, _ = tree.query(pred, distance_upper_bound=tol_px)
        n = int(np.isfinite(d).sum())
        if n > best[0]:
            best = (n, phi)
    return best


def refine_angle(xy, fit, phi0, tol_px=3.0, clip_sigma=5.0):
    """Least-squares rotation angle (and a pixel shift of the camera) with night-1 star positions fixed.

    Returns phi, sigma(phi), matched count, rms px, shift.
    """
    from scipy.spatial import cKDTree
    cam = np.asarray(fit["cam"], float); ax = np.asarray(fit["axis"]); v = star_vectors(fit)
    pred = vec_to_pix4(rotate(v, ax, phi0), cam)
    d, j = cKDTree(xy).query(pred, distance_upper_bound=tol_px)
    ok = np.isfinite(d)
    vs, obs = v[ok], xy[j[ok]]

    def resid(p):
        c = cam.copy(); c[0] += p[1]; c[1] += p[2]
        return (vec_to_pix4(rotate(vs, ax, p[0]), c) - obs).ravel()

    keep = np.ones(len(vs), bool)
    for _ in range(2):
        def rk(p):
            return resid(p).reshape(-1, 2)[keep].ravel()
        sol = optimize.least_squares(rk, [phi0, 0.0, 0.0])
        r = resid(sol.x).reshape(-1, 2)
        s = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep], axis=0)), axis=0)
        keep = ~(np.abs(r) > clip_sigma * s).any(axis=1)
    sol = optimize.least_squares(lambda p: resid(p).reshape(-1, 2)[keep].ravel(), sol.x)
    J = sol.jac; dof = max(1, J.shape[0] - 3); s2 = (sol.fun ** 2).sum() / dof
    cov = np.linalg.pinv(J.T @ J) * s2
    return {"phi": float(sol.x[0]), "sigma": float(math.sqrt(cov[0, 0])), "n": int(keep.sum()),
            "n_clipped": int((~keep).sum()), "rms_px": float(math.sqrt(s2)), "shift_px": sol.x[1:].tolist()}


# ---------------------------------------------------------------- camera attitude between nights

def small_rot(rx, ry):
    """Rotation by small angles about the camera x and y axes (radians)."""
    Rx = np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
    Ry = np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
    return Ry @ Rx


def _project(v, fit, phi, rx, ry, dx=0.0, dy=0.0):
    cam = np.asarray(fit["cam"], float).copy(); cam[0] += dx; cam[1] += dy
    w = rotate(v, np.asarray(fit["axis"]), phi) @ small_rot(rx, ry).T
    return vec_to_pix4(w, cam)


def search_attitude(xy, fit, phi_c, phi_half_deg=3.0, phi_step_deg=0.05, tilt_half_deg=1.5,
                    tilt_step_deg=0.1, tol_px=3.0):
    """Grid search of (phi, camera tilts) near a predicted phi; returns best (count, phi, rx, ry)."""
    from scipy.spatial import cKDTree
    v = star_vectors(fit); tree = cKDTree(xy)
    best = (0, phi_c, 0.0, 0.0)
    tilts = np.radians(np.arange(-tilt_half_deg, tilt_half_deg + 1e-9, tilt_step_deg))
    phis = phi_c + np.radians(np.arange(-phi_half_deg, phi_half_deg + 1e-9, phi_step_deg))
    for rx in tilts:
        for ry in tilts:
            R = small_rot(rx, ry)
            for phi in phis:
                w = rotate(v, np.asarray(fit["axis"]), phi) @ R.T
                d, _ = tree.query(vec_to_pix4(w, np.asarray(fit["cam"])), distance_upper_bound=tol_px)
                n = int(np.isfinite(d).sum())
                if n > best[0]:
                    best = (n, phi, rx, ry)
    return best


def refine_attitude(xy, fit, phi0, rx0, ry0, tol_px=3.0, clip_sigma=5.0):
    """Least squares for (phi, rx, ry) with night-1 stars and camera intrinsics fixed.

    phi then contains any turning of the camera about the pole axis; the horizon measures that part.
    """
    from scipy.spatial import cKDTree
    v = star_vectors(fit)
    pred = _project(v, fit, phi0, rx0, ry0)
    d, j = cKDTree(xy).query(pred, distance_upper_bound=tol_px)
    ok = np.isfinite(d); vs, obs = v[ok], xy[j[ok]]
    keep = np.ones(len(vs), bool); x = np.array([phi0, rx0, ry0])
    for _ in range(3):
        sol = optimize.least_squares(lambda p: (_project(vs[keep], fit, *p) - obs[keep]).ravel(), x)
        x = sol.x
        r = _project(vs, fit, *x) - obs
        s = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep], axis=0)), axis=0)
        keep = ~(np.abs(r) > clip_sigma * s).any(axis=1)
    sol = optimize.least_squares(lambda p: (_project(vs[keep], fit, *p) - obs[keep]).ravel(), x)
    J = sol.jac; dof = max(1, J.shape[0] - 3); s2 = (sol.fun ** 2).sum() / dof
    cov = np.linalg.pinv(J.T @ J) * s2
    return {"phi": float(sol.x[0]), "rx": float(sol.x[1]), "ry": float(sol.x[2]),
            "sigma": float(math.sqrt(cov[0, 0])), "n": int(keep.sum()), "n_clipped": int((~keep).sum()),
            "n_matched": int(ok.sum()), "rms_px": float(math.sqrt(s2))}


# ---------------------------------------------------------------- horizon: the camera's attitude relative to the ground

def rotvec_matrix(w):
    """Rotation matrix for a rotation vector w (radians)."""
    th = float(np.linalg.norm(w))
    if th < 1e-15:
        return np.eye(3)
    k = w / th
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(th) * K + (1 - math.cos(th)) * K @ K


def edge_map(img):
    lg = np.log(np.clip(img.astype(float), 1, None))
    lg = ndimage.gaussian_filter(lg, 1.0)
    g = np.hypot(ndimage.sobel(lg, 0), ndimage.sobel(lg, 1))
    return g / (np.median(g) + 1e-9)


def horizon_samples(ref_img, fit, zen_lo_deg=78.0, zen_hi_deg=92.0, n_max=60000, seed=1):
    """Directions (camera frame of the reference frame) of strong edges in the horizon band."""
    cam = np.asarray(fit["cam"], float)
    E = edge_map(ref_img)
    ys, xs = np.mgrid[0:ref_img.shape[0], 0:ref_img.shape[1]]
    xy = np.stack([xs.ravel(), ys.ravel()], axis=1).astype(float)
    v = pix_to_vec4(xy, cam)
    zen = np.degrees(np.arccos(np.clip(v[:, 2], -1, 1)))
    e = E.ravel()
    m = (zen >= zen_lo_deg) & (zen <= zen_hi_deg) & (e > np.percentile(e[(zen >= zen_lo_deg) & (zen <= zen_hi_deg)], 80))
    idx = np.nonzero(m)[0]
    rng = np.random.default_rng(seed)
    if len(idx) > n_max:
        idx = rng.choice(idx, n_max, replace=False)
    return v[idx], e[idx]


def horizon_rotation(img, v_ref, e_ref, fit, w0=(0.0, 0.0, 0.0)):
    """Rotation vector w (camera frame, radians) such that directions v_ref of the reference frame's
    horizon edges appear at R(w) v_ref in this frame; maximises edge correlation."""
    from scipy.ndimage import map_coordinates
    cam = np.asarray(fit["cam"], float)
    E = ndimage.gaussian_filter(edge_map(img), 1.5)
    er = (e_ref - e_ref.mean()) / e_ref.std()

    def neg_corr(w):
        p = vec_to_pix4(v_ref @ rotvec_matrix(np.asarray(w)).T, cam)
        s = map_coordinates(E, [p[:, 1], p[:, 0]], order=1, mode="nearest")
        s = (s - s.mean()) / (s.std() + 1e-9)
        return -float(np.mean(er * s))

    best = optimize.minimize(neg_corr, np.asarray(w0, float), method="Nelder-Mead",
                             options={"xatol": 1e-6, "fatol": 1e-7, "maxiter": 4000,
                                      "initial_simplex": np.asarray(w0) + np.vstack([np.zeros(3), np.eye(3) * 2e-3])})
    return best.x, -best.fun


# ---------------------------------------------------------------- the S1 run (README 2.6, 4.7 S1; amendment 5a)

# Night 1 (README 4.7 S1): folder 2024-01-11, frames nearest these UTC times.
NIGHT1_DAY = "2024-01-11"
NIGHT1_HOURS = [1, 3, 5, 7, 9]
# Later frames: (slot, candidate folders in order). Target 05:00 UTC. A missing folder or a frame with
# fewer than 30 matched stars moves to the next candidate (README 4.7: up to 3 tries).
LATER_SLOTS = [("2024-01-12", ["2024-01-12"]), ("2024-01-14", ["2024-01-14"]),
               ("2024-02-10", ["2024-02-10", "2024-02-11", "2024-02-12"]),
               ("2024-04-10", ["2024-04-10", "2024-04-11", "2024-04-12"]),
               ("2024-07-10", ["2024-07-10", "2024-07-11", "2024-07-12"]),
               ("2024-10-10", ["2024-10-10"]), ("2025-01-10", ["2025-01-10"])]
# Amendment 5a (log.md 2026-12-24, written before these frames were fetched): one frame per month, the
# first day from the 10th to the 20th whose frame nearest 05:00 UTC is followed by the next frame >= 30 s
# later (long automatic exposure: dark sky). No replacement.
EXTRA_MONTHS = ["2024-03", "2024-05", "2024-06", "2024-08", "2024-09", "2024-11"]
EXTRA_MIN_GAP_S = 30.0
MIN_MATCHED = 30
CLOCK_SEED_S = 86400.0       # the clock's own day: the only rate used to start the bootstrap
CLOCK_DISJUNCT_S = 2.0       # README 2.6 S1
FRAME_MAX_BYTES = 4_000_000
INDEX_MAX_BYTES = 2_000_000
# Rough start of the night-1 bundle fit, found by rough_start() from the frame geometry alone: the zenith
# pixel near the image centre, f from a 180-degree field across the short side, the pole anywhere.
ROUGH_PAIR = (2, 3)                       # night-1 frames used by the grid search (05:00 and 07:00 UTC)
ROUGH_F_FACTORS = (0.91, 0.95, 1.0)       # times (short side / 2) / (pi / 2)
ROUGH_CENTRE_OFFSETS_PX = (-20.0, 0.0, 20.0)
ABERRATION_DEG = 40.0 / 3600.0            # README 4.7 S1 step 5: star positions held from January move by up to 40"
TURN_ACCEPT = 0.2                         # README 4.7 S1 step 4: prediction's 5 sigma below 0.2 turns


def _hdr_time(h):
    return dt.datetime.fromisoformat(h["DATE-OBS"]), float(h["EXPTIME"])


def _frame(ctx, day, target, label):
    """Nearest frame to target in the folder of `day`; (path, name, names) or None if the folder is missing."""
    try:
        idx = ctx.http(folder_url(day), label=f"MASN01 index {day}", suffix=".html", max_bytes=INDEX_MAX_BYTES)
    except Exception as e:                                   # 404: folder missing
        if "404" in str(e):
            return None
        raise
    names = sorted(frame_names(Path(idx).read_text()), key=frame_time)
    if not names:
        return None
    n = nearest_frame(names, target)
    if abs((frame_time(n) - target).total_seconds()) > 1800:
        return ("far", n, names)
    return (None, n, names)


def _fetch(ctx, day, name, label):
    return ctx.http(folder_url(day) + name, label=label, suffix=".fits", max_bytes=FRAME_MAX_BYTES,
                    note="MASN01 raw FITS; user consent 2026-12-24 (log.md), at most 20 frames")


def rough_start(raw_a, raw_b, dt_s, shape):
    """Grid search for the camera centre, scale and the pole from two frames, seeded only by the clock's day.
    Returns (count, cam dict, (tilt deg, azimuth deg), sign). The pole is searched over the whole upper sky."""
    h, w = shape
    f0 = (min(h, w) / 2) / (math.pi / 2)
    dphi = 2 * math.pi * (dt_s % CLOCK_SEED_S) / CLOCK_SEED_S
    best = (0, None, None, None)
    for fk in ROUGH_F_FACTORS:
        for dx in ROUGH_CENTRE_OFFSETS_PX:
            for dy in ROUGH_CENTRE_OFFSETS_PX:
                cam = {"x0": w / 2 + dx, "y0": h / 2 + dy, "f": round(f0 * fk)}
                a_ = raw_a[sky_mask(raw_a, cam, 70)]; b_ = raw_b[sky_mask(raw_b, cam, 72)]
                for tilt in range(10, 80, 2):
                    for az in range(0, 360, 2):
                        ax = axis_vec(math.radians(tilt), math.radians(az))
                        for sg in (1, -1):
                            n, _, _ = count_matches(a_, b_, cam, ax, sg * dphi, 4.0)
                            if n > best[0]:
                                best = (n, cam, (float(tilt), float(az)), sg)
    return best


def night1_fit(frames_xy, times, cam0, axis_deg):
    cam = dict(cam0); ax = axis_vec(*np.radians(axis_deg))
    phis = [-2 * math.pi * (t - times[0]).total_seconds() / CLOCK_SEED_S for t in times]
    tr = link_tracks(frames_xy, cam, ax, phis, 5.0)
    fit = bundle_fit(frames_xy, tr, cam, ax, phis)
    for _ in range(2):
        c2 = {"x0": fit["cam"][0], "y0": fit["cam"][1], "f": fit["cam"][2], "k2": fit["cam"][3]}
        tr = link_tracks(frames_xy, c2, np.array(fit["axis"]), fit["phis"], 3.0)
        fit = bundle_fit(frames_xy, tr, c2, np.array(fit["axis"]), fit["phis"])
    fit["n_tracks"] = len(tr)
    return fit


def rigidity(fit):
    """README 4.7 S1 step 2 as pre-registered (component clipping at 5 x robust scatter, 2 % limit, every
    residual < 0.1 deg), and amendment 5a's per-star test (each star's mean residual over >= 3 frames < 0.1 deg).
    Pixels to degrees with the zenith scale 1/f (the scale falls toward the rim, so this overstates)."""
    deg = math.degrees(1.0 / fit["cam"][2])
    r = np.asarray(fit["resid_xy"]); s = 1.4826 * np.median(np.abs(r - np.median(r, axis=0)), axis=0)
    clip = (np.abs(r - np.median(r, axis=0)) > 5 * s).any(axis=1)
    rr = np.hypot(r[:, 0], r[:, 1]) * deg
    stars = np.asarray(fit["obs_star"])
    means = []
    for k in np.unique(stars):
        m = (stars == k) & ~clip
        if m.sum() >= 3:
            means.append(float(np.hypot(*r[m].mean(axis=0)) * deg))
    return {"deg_per_px_zenith": deg, "n_obs": int(len(r)), "n_clipped": int(clip.sum()),
            "clipped_fraction": float(clip.mean()), "robust_sigma_px": s.tolist(),
            "max_kept_residual_deg": float(rr[~clip].max()), "rms_residual_deg": float(np.sqrt((rr ** 2).mean())),
            "n_stars_3plus": len(means), "max_star_mean_residual_deg": float(max(means)),
            "preregistered_pass": bool(clip.mean() <= 0.02 and rr[~clip].max() < 0.1),
            "amendment_5a_pass": bool(max(means) < 0.1)}


def _solve_T(rows, E1, sm, T0):
    """phi_obs = -2 pi (dt + alpha (E - E1)) / T + 2 pi n + m. Unknowns T, alpha; n nearest integer;
    sm (rad) is the per-frame camera-turning error added to frames not on night 1."""
    x = np.array([T0, 0.0])
    for _ in range(60):
        A, b, ns = [], [], []
        for r in rows:
            sig = math.hypot(r["sigma"], 0.0 if r["night1"] else sm)
            tt = r["dt"] + x[1] * (r["exptime"] - E1)
            n = round((r["phi"] - r["m"] + 2 * math.pi * tt / x[0]) / (2 * math.pi))
            pred = -2 * math.pi * tt / x[0] + 2 * math.pi * n + r["m"]
            A.append(np.array([2 * math.pi * tt / x[0] ** 2, -2 * math.pi * (r["exptime"] - E1) / x[0]]) / sig)
            b.append((r["phi"] - pred) / sig); ns.append(n)
        A = np.array(A); b = np.array(b)
        dx, *_ = np.linalg.lstsq(A, b, rcond=None); x = x + dx
        if np.abs(dx).max() < 1e-10:
            break
    cov = np.linalg.inv(A.T @ A)
    return {"T": float(x[0]), "alpha": float(x[1]), "sT": float(math.sqrt(cov[0, 0])),
            "salpha": float(math.sqrt(cov[1, 1])), "chi2": float(b @ b), "dof": len(rows) - 2,
            "norm_resid": b.tolist(), "turns": ns}


def _register(ctx, path, fit, camd, v_ref, e_ref, phic, half_deg):
    img = fits.getdata(path); h = fits.getheader(path)
    xy = find_stars(img)[:, :2]; xy = xy[sky_mask(xy, camd, 70)]
    step = 0.05 if half_deg < 10 else 0.1
    b = search_attitude(xy, fit, phic, phi_half_deg=half_deg, phi_step_deg=step, tilt_half_deg=3.5, tilt_step_deg=0.25)
    r = refine_attitude(xy, fit, b[1], b[2], b[3])
    w, c = horizon_rotation(img, v_ref, e_ref, fit)
    ax = np.asarray(fit["axis"])
    rv = (Rotation.from_rotvec(w).inv() * Rotation.from_matrix(small_rot(r["rx"], r["ry"]))).as_rotvec()
    along = float(rv @ ax); perp = float(np.linalg.norm(rv - along * ax))
    t, E = _hdr_time(h)
    return {"date_obs": h["DATE-OBS"], "exptime": E, "t": t, "n_det": int(len(xy)), "n": r["n"],
            "n_clipped": r["n_clipped"], "rms_px": r["rms_px"], "phi": r["phi"], "sigma": r["sigma"],
            "tilt_deg": [math.degrees(r["rx"]), math.degrees(r["ry"])], "horizon_w_deg": np.degrees(w).tolist(),
            "horizon_corr": float(c), "horizon_along_deg": math.degrees(along), "horizon_perp_deg": math.degrees(perp),
            "m": -along}


def run_s1(ctx):
    """S1 `z11.sky_rotation`: the stellar day from MASN01 frames. Returns the result dict."""
    # night 1
    paths, times, exps, n1names = [], [], [], []
    for hr in NIGHT1_HOURS:
        tgt = dt.datetime.fromisoformat(NIGHT1_DAY) + dt.timedelta(hours=hr)
        _, name, _ = _frame(ctx, NIGHT1_DAY, tgt, "night 1")
        p = _fetch(ctx, NIGHT1_DAY, name, f"MASN01 night 1 {name}")
        t, E = _hdr_time(fits.getheader(p)); paths.append(p); times.append(t); exps.append(E); n1names.append(name)
    raw = [find_stars(fits.getdata(p))[:, :2] for p in paths]
    ia, ib = ROUGH_PAIR
    rs = rough_start(raw[ia], raw[ib], (times[ib] - times[ia]).total_seconds(), fits.getdata(paths[ia]).shape)
    ctx.log(f"S1 rough start: {rs[0]} matches, cam {rs[1]}, pole tilt/azimuth {rs[2]} deg")
    xy = [s[sky_mask(s, rs[1], 70)] for s in raw]
    fit = night1_fit(xy, times, rs[1], rs[2])
    rig = rigidity(fit)
    camd = {"x0": fit["cam"][0], "y0": fit["cam"][1], "f": fit["cam"][2], "k2": fit["cam"][3]}
    ctx.log(f"S1 night 1: {fit['n_tracks']} stars, rms {fit['rms_px']:.3f} px, pole "
            f"{fit['tilt_deg']:.3f} deg from the optical axis azimuth-in-image {fit['azim_deg']:.2f} deg; rigidity {rig}")
    v_ref, e_ref = horizon_samples(fits.getdata(paths[0]), fit)
    t1, E1 = times[0], exps[0]
    rows = [{"label": f"night1-{j}", "night1": True, "dt": (times[j] - t1).total_seconds(), "exptime": exps[j],
             "phi": fit["phis"][j], "sigma": fit["phi_sigma"][j] if j else 1e-9, "m": 0.0, "name": n1names[j]}
            for j in range(len(paths))]
    sol = _solve_T(rows, E1, 0.0, CLOCK_SEED_S)
    ctx.log(f"S1 night 1 alone: T {sol['T']:.1f} +- {sol['sT']:.1f} s")

    # the candidate frames, in time order: pre-registered slots then the amendment-5a months
    slots = [(s, c, "pre-registered") for s, c in LATER_SLOTS]
    for mon in EXTRA_MONTHS:
        slots.append((mon + "-10", [f"{mon}-{d:02d}" for d in range(10, 21)], "amendment 5a"))
    slots.sort(key=lambda s: s[0])
    tried, used = [], []
    for slot, cands, why in slots:
        for day in cands:
            tgt = dt.datetime.fromisoformat(day + "T05:00:00")
            got = _frame(ctx, day, tgt, slot)
            if got is None:
                tried.append({"slot": slot, "day": day, "outcome": "archive folder missing"}); continue
            far, name, names = got
            if far:
                tried.append({"slot": slot, "day": day, "outcome": "no frame within 30 min of 05:00"}); continue
            if why == "amendment 5a":
                i = names.index(name)
                gap = (frame_time(names[i + 1]) - frame_time(name)).total_seconds() if i + 1 < len(names) else 0.0
                if gap < EXTRA_MIN_GAP_S:
                    tried.append({"slot": slot, "day": day, "outcome": f"gap {gap:.1f} s < {EXTRA_MIN_GAP_S} s (not fetched)"})
                    continue
            p = _fetch(ctx, day, name, f"MASN01 {slot} {name}")
            t, E = _hdr_time(fits.getheader(p)); dts = (t - t1).total_seconds()
            tt = dts + sol["alpha"] * (E - E1)
            phic = -2 * math.pi * tt / sol["T"]
            sig = math.hypot(2 * math.pi * tt / sol["T"] ** 2 * sol["sT"], 2 * math.pi * (E - E1) / sol["T"] * sol["salpha"])
            half = min(180.0, math.degrees(5 * sig) + 3.0)
            reg = _register(ctx, p, fit, camd, v_ref, e_ref, phic, half)
            reg.update({"slot": slot, "day": day, "name": name, "why": why, "window_deg": half,
                        "pred_5sigma_turns": 5 * sig / (2 * math.pi)})
            if reg["pred_5sigma_turns"] >= TURN_ACCEPT:
                tried.append({"slot": slot, "day": day, "name": name,
                              "outcome": f"turn count not certain (5 sigma = {reg['pred_5sigma_turns']:.3f} turns)"})
                continue
            if reg["n"] < MIN_MATCHED:
                tried.append({"slot": slot, "day": day, "name": name, "outcome": f"{reg['n']} matched stars < {MIN_MATCHED}",
                              "n_det": reg["n_det"], "exptime": E})
                if why == "amendment 5a":
                    break                                    # one fetch per month, no replacement
                continue
            row = {"label": day, "night1": False, "dt": dts, "exptime": E, "phi": reg["phi"], "sigma": reg["sigma"],
                   "m": reg["m"], "perp_deg": reg["horizon_perp_deg"], "name": name}
            rows.append(row)
            sol = _solve_T(rows, E1, 0.0, sol["T"])         # bootstrap: predict the next frame from all so far
            reg["T_after"] = sol["T"]; reg["sT_after"] = sol["sT"]
            used.append(reg); tried.append({"slot": slot, "day": day, "name": name, "outcome": "used"})
            ctx.log(f"S1 {day}: {reg['n']} stars, window +-{half:.1f} deg, horizon perp {reg['horizon_perp_deg']:.3f} deg"
                    f" -> T {sol['T']:.3f} +- {sol['sT']:.3f} s")
            break

    # amendment 5a: horizon check, camera-turning error from the data, interval
    perp = np.array([r["perp_deg"] for r in rows if not r["night1"]])
    lim = 5 * float(np.median(perp))
    rejected = [r["label"] for r in rows if not r["night1"] and r["perp_deg"] > lim]
    keep = [r for r in rows if r["night1"] or r["perp_deg"] <= lim]
    pk = np.array([r["perp_deg"] for r in keep if not r["night1"]])
    sm_a = math.radians(float(np.sqrt(np.mean(pk ** 2))) / math.sqrt(2))
    s0 = _solve_T(keep, E1, sm_a, sol["T"])
    f = lambda sm: _solve_T(keep, E1, sm, s0["T"])["chi2"] / s0["dof"] - 1
    sm_b = optimize.brentq(f, 1e-7, math.radians(5)) if f(1e-7) > 0 else 0.0
    sm = max(sm_a, sm_b)
    fin = _solve_T(keep, E1, sm, s0["T"])
    turns = max(r["dt"] for r in keep) / fin["T"]
    # Amendment 5b (independent review, 2026-12-24): T is (to first order) a linear function of each frame's
    # angle and time, T = T0 + sum g_j d(phi_j) + sum h_j d(t_j). The statistical sigma uses only the measured
    # angle errors; the floor is the worst case of the named bounds, frame by frame: every later frame's horizon
    # error at 5 sigma_m, every frame's clock at 2 s, and every later frame's star positions off by 40".
    def T_of(rr):
        return _solve_T(rr, E1, sm, fin["T"])["T"]
    g, hdt = [], []
    eps_phi, eps_t = 1e-6, 0.01
    for j, r in enumerate(keep):
        rr = [dict(x) for x in keep]; rr[j]["phi"] += eps_phi
        g.append((T_of(rr) - fin["T"]) / eps_phi)
        rr = [dict(x) for x in keep]
        if j == 0:
            for x in rr[1:]:
                x["dt"] -= eps_t
        else:
            rr[j]["dt"] += eps_t
        hdt.append((T_of(rr) - fin["T"]) / eps_t)
    sig_stat = math.sqrt(sum((gj * r["sigma"]) ** 2 for gj, r in zip(g, keep)))
    later = [abs(gj) for gj, r in zip(g, keep) if not r["night1"]]
    floor_horizon = 5 * sm * sum(later)
    floor_aberr = math.radians(ABERRATION_DEG) * sum(later)
    floor_clock = CLOCK_DISJUNCT_S * sum(abs(x) for x in hdt)
    floor = floor_horizon + floor_aberr + floor_clock
    lo, hi = fin["T"] - 5 * sig_stat - floor, fin["T"] + 5 * sig_stat + floor
    loo = []
    for i, r in enumerate(keep):
        if not r["night1"]:
            s_ = _solve_T(keep[:i] + keep[i + 1:], E1, sm, fin["T"])
            loo.append({"without": r["label"], "T": s_["T"], "sT": s_["sT"]})
    ctx.log(f"S1: sigma_m {math.degrees(sm_a):.3f} (perp) / {math.degrees(sm_b):.3f} (chi2) deg; "
            f"T = {fin['T']:.3f} +- {fin['sT']:.3f} s, alpha {fin['alpha']:.3f} +- {fin['salpha']:.3f}; [{lo:.3f}, {hi:.3f}]")
    clean = lambda d: {k: (v.isoformat() if isinstance(v, dt.datetime) else v) for k, v in d.items()}
    return {
        "night1": {"day": NIGHT1_DAY, "frames": n1names, "exptime_s": exps, "n_stars": fit["n_tracks"],
                   "rms_px": fit["rms_px"], "camera": fit["cam"], "pole_angle_from_optical_axis_deg": fit["tilt_deg"],
                   "pole_azimuth_in_image_deg": fit["azim_deg"], "phi_deg": np.degrees(fit["phis"]).tolist(),
                   "phi_sigma_deg": np.degrees(fit["phi_sigma"]).tolist(), "rigidity": rig,
                   "axis": list(fit["axis"]), "times_utc": [t.isoformat() for t in times],
                   "star_lat_deg": np.round(np.degrees(fit["lat"]), 4).tolist(),
                   "star_lon_deg": np.round(np.degrees(fit["lon"]), 4).tolist(),
                   "detections_px": [np.round(x, 2).tolist() for x in xy]},
        "frames_used": [clean(u) for u in used], "frames_tried": tried,
        "horizon": {"reject_above_deg": lim, "rejected": rejected,
                    "sigma_m_perp_deg": math.degrees(sm_a), "sigma_m_chi2_deg": math.degrees(sm_b),
                    "sigma_m_used_deg": math.degrees(sm)},
        "fit": {"T_s": fin["T"], "sigma_T_s": fin["sT"], "alpha": fin["alpha"], "sigma_alpha": fin["salpha"],
                "chi2": fin["chi2"], "dof": fin["dof"], "turns_span": turns,
                "n_later": sum(1 for r in keep if not r["night1"]), "turns": fin["turns"],
                "labels": [r["label"] for r in keep], "norm_resid": fin["norm_resid"], "leave_one_out": loo,
                "rows": [{k: r[k] for k in ("label", "dt", "exptime", "phi", "sigma", "m")} for r in rows]},
        "interval": {"T_lo_s": lo, "T_hi_s": hi, "k": 5, "sigma_stat_s": sig_stat, "floor_s": floor,
                     "floor_horizon_s": floor_horizon, "floor_aberration_s": floor_aberr, "floor_clock_s": floor_clock,
                     "dT_dphi_s_per_rad": g, "dT_dt": hdt, "clock_disjunct_s": CLOCK_DISJUNCT_S,
                     "aberration_deg": ABERRATION_DEG},
        "rough_start": {"matches": rs[0], "cam": rs[1], "pole_tilt_azimuth_deg": list(rs[2]), "sign": rs[3],
                        "pair": list(ROUGH_PAIR)},
        "n_frames_fetched": len(paths) + sum(1 for x in tried if "name" in x),
    }
