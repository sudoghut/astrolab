"""Z12 S1-S3: transit-circle places of the Sun and planets, and the N-body fit with a free power-law index
(README sections 4.2-4.6). Pure functions of the data and a configuration dict; run.py supplies PARAMS.

Units: lengths in U (fixed by MU_SUN, README 4.2), time in days of TT from T0, angles in radians unless named.
"""
from __future__ import annotations

import math
import time

import numpy as np

ARCSEC = math.pi / 648000.0
T0_JD = 2446800.5                                   # 1987 January 23, TT (README 4.2)
MU_SUN = (2 * math.pi / 365.25) ** 2                # unit convention, README 4.2 (defines U; not a measurement)
EPS_START = math.radians(23.4392911)                # only to rotate the START elements into the equatorial frame

PLANETS = ["Mercury", "Venus", "EMB", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
OUTER = {"Jupiter", "Saturn", "Uranus", "Neptune"}                              # amendment 2 (X3)
DISK_BODIES = ["Sun", "Mercury", "Venus", "Mars", "Jupiter", "Saturn"]          # per-group offsets (README 4.2)
PHASE_BODIES = ["Mercury", "Venus", "Mars", "Jupiter", "Saturn"]               # variant V3
SINGLE_LIMB = set("PFNSR")                                                      # variant V5
# Search START only (README section 3): approximate J2000 mean ecliptic elements of the major planets
# (Standish, JPL SSD "Keplerian elements for approximate positions of the major planets", table 1):
# a [U], e, i, mean longitude L, longitude of perihelion varpi, node Omega [deg].
START_ELEM = {
    "Mercury": (0.38709927, 0.20563593, 7.00497902, 252.25032350, 77.45779628, 48.33076593),
    "Venus": (0.72333566, 0.00677672, 3.39467605, 181.97909950, 131.60246718, 76.67984255),
    "EMB": (1.00000261, 0.01671123, 0.00001531, 100.46457166, 102.93768193, 0.0),
    "Mars": (1.52371034, 0.09339410, 1.84969142, -4.55343205, -23.94362959, 49.55953891),
    "Jupiter": (5.20288700, 0.04838624, 1.30439695, 34.39644051, 14.72847983, 100.47390909),
    "Saturn": (9.53667594, 0.05386179, 2.48599187, 49.95424423, 92.59887831, 113.66242448),
    "Uranus": (19.18916464, 0.04725744, 0.77263783, 313.23810451, 170.95427630, 74.01692503),
    "Neptune": (30.06992276, 0.00859048, 1.77004347, -55.12002969, 44.96476227, 131.78422574),
}
TC_FILES = {"W1": "w1j00sol.dat", "W2": "w2j00sol.dat"}


# ------------------------------------------------------------------------------------------------ parsing
def _sexa(s):
    p = s.split()
    if len(p) < 3:
        return None
    return float(p[0]), float(p[1]), float(p[2])


def parse_transit(text, catalog):
    """CDS I/334 solar-system files (byte layout of the ReadMe). Returns a list of dicts; a missing coordinate
    is NaN (the catalogue leaves its seconds blank)."""
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        if catalog == "W1":
            obj, ra, de, ep = line[0:7], line[8:20], line[28:40], line[47:60]
            rl, dl, tel = line[66:67], line[68:69], "W1"
        else:
            obj, ra, de, ep = line[0:10], line[11:23], line[24:36], line[37:50]
            rl, dl = line[57:58], line[59:60]
            tel = "W6" if line[61:63].startswith("6") else "B7"
        rows.append(_row(obj, ra, de, float(ep), tel, rl, dl, "UT1"))
    return rows


def _row(obj, ra, de, jd, tel, rl, dl, scale):
    r = _sexa(ra)
    d = de.strip()
    dd = _sexa(d.replace("+", " ").replace("-", " ")) if d else None
    a = math.radians(15 * (r[0] + r[1] / 60 + r[2] / 3600)) if r else float("nan")
    if dd:
        dec = (-1.0 if d.startswith("-") else 1.0) * math.radians(dd[0] + dd[1] / 60 + dd[2] / 3600)
    else:
        dec = float("nan")
    return dict(obj=obj.strip(), ra=a, dec=dec, jd=jd, tel=tel, rl=rl, dl=dl, scale=scale)


def parse_cmc(text, names):
    """CDS I/256 planet.dat (Carlsberg Meridian Catalogues 1-11); times are TT."""
    rows = []
    for line in text.splitlines():
        name = line[18:30].strip()
        if name not in names:
            continue
        ra = line[50:62]
        de = line[64:76]
        rows.append(_row(name, ra, de, float(line[32:46]), "CMC", " ", " ", "TT"))
    return rows


def parse_c04(text):
    """IERS EOP 20 C04: (MJD, UT1-UTC) arrays."""
    mjd, d = [], []
    for line in text.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        p = line.split()
        mjd.append(float(p[4]))
        d.append(float(p[7]))
    return np.array(mjd), np.array(d)


def parse_leap(text):
    """IERS Leap_Second.dat: (MJD, TAI-UTC) rows."""
    out = []
    for line in text.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        p = line.split()
        out.append((float(p[0]), float(p[4])))
    return out


def tt_minus_ut1(jd_ut1, c04, leap):
    """TT - UT1 in seconds = (TAI - UT1) + 32.184 s, with TAI - UT1 = (TAI - UTC) - (UT1 - UTC) interpolated
    linearly (it is smooth across leap seconds, unlike UT1 - UTC)."""
    mjd, dut = c04
    lm = np.array([r[0] for r in leap])
    lo = np.array([r[1] for r in leap])
    tai_utc = lo[np.searchsorted(lm, mjd, side="right") - 1]
    tai_ut1 = tai_utc - dut
    q = np.asarray(jd_ut1) - 2400000.5
    return np.interp(q, mjd, tai_ut1) + 32.184


def undo_of_date(ra, dec, jd_tt, model="80"):
    """Directions in the frame of the reference stars: R^T u, with R the IAU 1976/1980 (model '80') or
    IAU 2006/2000A ('06') rotation from the mean equator and equinox of J2000 to the true ones of date. The
    reductions applied R to the reference stars; undoing it returns the catalogue frame (README section 3 (i))."""
    import erfa
    ok = np.isfinite(ra)
    a = np.where(ok, ra, 0.0)
    d = np.where(np.isfinite(dec), dec, 0.0)
    u = np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], axis=-1)
    mjd = np.asarray(jd_tt) - 2400000.5
    R = erfa.pnm80(2400000.5, mjd) if model == "80" else erfa.pnm06a(2400000.5, mjd)
    v = np.einsum("nji,nj->ni", R, u)
    ra2 = np.arctan2(v[:, 1], v[:, 0]) % (2 * math.pi)
    de2 = np.arcsin(np.clip(v[:, 2], -1, 1))
    # a one-coordinate observation: the missing coordinate is filled from the model later; keep NaN flags
    return np.where(ok, ra2, np.nan), np.where(np.isfinite(dec), de2, np.nan), ra2, de2


# ------------------------------------------------------------------------------------------------ dynamics
def kepler_state(elem, mu, dt):
    """Start state (equatorial frame) from ecliptic elements; dt days from the elements' epoch."""
    a, e, inc, L, varpi, Om = elem
    inc, L, varpi, Om = map(math.radians, (inc, L, varpi, Om))
    n = math.sqrt(mu / a ** 3)
    M = (L - varpi + n * dt) % (2 * math.pi)
    w = varpi - Om
    E = M
    for _ in range(60):
        E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    xp, yp = a * (math.cos(E) - e), a * math.sqrt(1 - e * e) * math.sin(E)
    rdot = n * a / (1 - e * math.cos(E))
    vxp, vyp = -rdot * math.sin(E), rdot * math.sqrt(1 - e * e) * math.cos(E)
    cw, sw, cO, sO, ci, si = math.cos(w), math.sin(w), math.cos(Om), math.sin(Om), math.cos(inc), math.sin(inc)
    ce, se = math.cos(EPS_START), math.sin(EPS_START)

    def rot(x, y):
        X = (cO * cw - sO * sw * ci) * x + (-cO * sw - sO * cw * ci) * y
        Y = (sO * cw + cO * sw * ci) * x + (-sO * sw + cO * cw * ci) * y
        Z = (sw * si) * x + (cw * si) * y
        return [X, ce * Y - se * Z, se * Y + ce * Z]
    return np.array(rot(xp, yp) + rot(vxp, vyp))


def accel(r, mu_s, mu, q, nm, dq=None, outer=None):
    """r (B,N,3) heliocentric; the first nm bodies have constants mu (B,nm); the rest are massless.
    Acceleration of pairwise power-law attractions mu_j d^-q in the heliocentric frame (README 4.2).
    Amendment 2 (exploration X3): with dq (B,) and outer (N,) bool, a body in the outer group feels every pull with
    the power q + dq; the Sun's own reflex keeps q."""
    p = -(q + 1.0)
    d = np.sqrt(np.einsum("bnk,bnk->bn", r, r))
    dp = d ** p[:, None]
    mu_all = np.zeros(d.shape)
    mu_all[:, :nm] = mu
    if dq is None:              # the expressions of the official run, unchanged, so its fits reproduce bit for bit
        a = -((mu_s[:, None] + mu_all) * dp)[..., None] * r
    else:
        pb = p[:, None] - dq[:, None] * outer[None, :].astype(float)
        a = -(mu_s[:, None] * d ** pb + mu_all * dp)[..., None] * r
    rm = r[:, :nm, :]
    rij = rm[:, None, :, :] - r[:, :, None, :]                    # [b, i, j] = r_j - r_i, j massive
    dij = np.sqrt(np.einsum("bijk,bijk->bij", rij, rij))
    idx = np.arange(nm)
    dij[:, idx, idx] = 1.0
    f = mu[:, None, :] * (dij ** p[:, None, None] if dq is None else dij ** pb[:, :, None])
    f[:, idx, idx] = 0.0
    a += np.einsum("bij,bijk->bik", f, rij)
    a -= np.einsum("bj,bjk->bk", mu * dp[:, :nm], rm)[:, None, :]  # the Sun's acceleration toward the bodies
    # a body's own pull on the Sun is already in its (mu_s + mu_i) term: take it out of the indirect sum
    a[:, :nm, :] += (mu * dp[:, :nm])[..., None] * rm
    return a


def integrate(y0, mu_s, mu, q, nm, t_lo, t_hi, h, dq=None, outer=None):
    """Fixed-step 8th-order Runge-Kutta with the Dormand-Prince 8(5,3) coefficients, forward and backward from
    t = 0. y0 (B,N,6). Returns (t, pos, vel, acc) on the grid."""
    from scipy.integrate._ivp import dop853_coefficients as DC
    A, Bw = DC.A[:12, :12], DC.B

    def run(direction, t_end):
        nsteps = int(math.ceil(abs(t_end) / h)) + 2
        hh = direction * h
        r, v = y0[..., :3].copy(), y0[..., 3:].copy()
        a0 = accel(r, mu_s, mu, q, nm, dq, outer)
        ts, R, V, Ac = [0.0], [r], [v], [a0]
        KR = np.empty((12,) + r.shape)
        KV = np.empty((12,) + r.shape)
        for _ in range(nsteps):
            KR[0], KV[0] = v, Ac[-1]
            for s in range(1, 12):
                rs = r + hh * np.tensordot(A[s, :s], KR[:s], axes=1)
                KR[s] = v + hh * np.tensordot(A[s, :s], KV[:s], axes=1)
                KV[s] = accel(rs, mu_s, mu, q, nm, dq, outer)
            r = r + hh * np.tensordot(Bw, KR, axes=1)
            v = v + hh * np.tensordot(Bw, KV, axes=1)
            ts.append(ts[-1] + hh)
            R.append(r)
            V.append(v)
            Ac.append(accel(r, mu_s, mu, q, nm, dq, outer))
        return ts, R, V, Ac
    tf, Rf, Vf, Af = run(+1, t_hi)
    tb, Rb, Vb, Ab = run(-1, t_lo)
    t = np.array(tb[::-1][:-1] + tf)
    return (t, np.stack(Rb[::-1][:-1] + Rf, axis=1), np.stack(Vb[::-1][:-1] + Vf, axis=1),
            np.stack(Ab[::-1][:-1] + Af, axis=1))


def interp(grid, tq, body):
    """Quintic Hermite interpolation. grid pos (B,K,N,3); tq (B,M); body (M,) -> pos, vel (B,M,3)."""
    t, pos, vel, acc = grid
    h = t[1] - t[0]
    x = (tq - t[0]) / h
    k = np.clip(np.floor(x).astype(int), 0, len(t) - 2)
    s = (x - k)[..., None]
    s2, s3, s4, s5 = s * s, s ** 3, s ** 4, s ** 5
    H = (1 - 10 * s3 + 15 * s4 - 6 * s5, s - 6 * s3 + 8 * s4 - 3 * s5, 0.5 * s2 - 1.5 * s3 + 1.5 * s4 - 0.5 * s5,
         0.5 * s3 - s4 + 0.5 * s5, -4 * s3 + 7 * s4 - 3 * s5, 10 * s3 - 15 * s4 + 6 * s5)
    D = (-30 * s2 + 60 * s3 - 30 * s4, 1 - 18 * s2 + 32 * s3 - 15 * s4, s - 4.5 * s2 + 6 * s3 - 2.5 * s4,
         1.5 * s2 - 4 * s3 + 2.5 * s4, -12 * s2 + 28 * s3 - 15 * s4, 30 * s2 - 60 * s3 + 30 * s4)
    bi = np.arange(pos.shape[0])[:, None]
    P0, P1 = pos[bi, k, body], pos[bi, k + 1, body]
    V0, V1 = vel[bi, k, body] * h, vel[bi, k + 1, body] * h
    A0, A1 = acc[bi, k, body] * h * h, acc[bi, k + 1, body] * h * h
    terms = (P0, V0, A0, A1, V1, P1)
    p = sum(c * x for c, x in zip(H, terms))
    v = sum(c * x for c, x in zip(D, terms)) / h
    return p, v


# ------------------------------------------------------------------------------------------------ model
class Model:
    """Observation model of README 4.2 for one configuration.

    obs: dict of arrays t (days TT from T0), body (index into bodies; -1 = Sun), ra, dec (catalogue frame;
    NaN = not observed), R (M,3,3) the rotation to the true equator and equinox of date, set_ra/set_de (index of the
    group-body-coordinate set), off_ra/off_de (index of the offset parameter or -1), phase (bool per obs).
    """

    def __init__(self, bodies, nm, offset_sets, cfg):
        self.bodies, self.nm, self.cfg = list(bodies), nm, cfg
        names = []
        for b in self.bodies:
            names += [f"{b}.{c}" for c in ("x", "y", "z", "vx", "vy", "vz")]
        names += ["q"] + [f"mu.{b}" for b in self.bodies[:nm]] + ["tau", "tau_ab", "rot.x", "rot.y", "rot.z"]
        if cfg.get("q_split"):                                # amendment 2: outer planets' power q + dq_out (X3)
            names += ["dq_out"]
        names += ["moon.w_s", "moon.w_d", "moon.w_a"]
        for f in ("s", "d", "p", "m"):
            names += [f"moon.{f}.{k}" for k in ("cx", "cy", "cz", "sx", "sy", "sz")]
        for s in offset_sets:
            names += [f"off.{s}.ra", f"off.{s}.de"]
        for g in cfg.get("epoch_offsets", ()):                # amendment 1: one epoch offset per group (days)
            names += [f"dt.{g}"]
        if cfg.get("phase_terms"):
            names += [f"phase.{b}" for b in PHASE_BODIES] + ["defl"]
        self.names = names
        self.ix = {n: i for i, n in enumerate(names)}
        self.n = len(names)
        self.offset_sets = list(offset_sets)
        sc = np.empty(self.n)
        for i, n in enumerate(names):
            if n.endswith((".x", ".y", ".z")) and not n.startswith(("moon", "rot")):
                sc[i] = 1e-7
            elif n.endswith((".vx", ".vy", ".vz")):
                sc[i] = 1e-9
            elif n in ("q", "dq_out"):
                sc[i] = 1e-7
            elif n.startswith("mu."):
                sc[i] = 1e-10
            elif n.startswith("tau"):
                sc[i] = 1e-6
            elif n.startswith("rot."):
                sc[i] = 1e-12
            elif n.startswith("moon.w"):
                sc[i] = 1e-6
            elif n.startswith("moon."):
                sc[i] = 1e-7
            elif n.startswith(("phase", "defl")):
                sc[i] = 1e-3
            elif n.startswith("dt."):
                sc[i] = 1e-6
            else:
                sc[i] = 1e-2
        self.scale = sc
        self.active_moon = {"s": True, "d": True, "p": True, "m": True}

    # -- pieces
    def moon(self, th, t):
        """Geocentre minus EMB; t (M,) or (B, M) days from T0."""
        t2 = np.broadcast_to(t, (th.shape[0], np.shape(t)[-1]))
        pos = np.zeros((th.shape[0], t2.shape[1], 3))
        vel = np.zeros_like(pos)
        ws, wd, wa = (th[:, self.ix[k]] for k in ("moon.w_s", "moon.w_d", "moon.w_a"))
        for f, w in (("s", ws), ("d", wd), ("p", ws + wa), ("m", ws - wa)):
            if not self.active_moon[f]:
                continue
            i0 = self.ix[f"moon.{f}.cx"]
            C, S = th[:, None, i0:i0 + 3], th[:, None, i0 + 3:i0 + 6]
            ph = w[:, None, None] * t2[:, :, None]
            c, s = np.cos(ph), np.sin(ph)
            pos += C * c + S * s
            vel += w[:, None, None] * (S * c - C * s)
        return pos, vel

    def grid(self, th, obs):
        B, nb = th.shape[0], len(self.bodies)
        y0 = th[:, :6 * nb].reshape(B, nb, 6)
        q = th[:, self.ix["q"]]
        i0 = self.ix[f"mu.{self.bodies[0]}"]
        mu = th[:, i0:i0 + self.nm] * MU_SUN
        dq = outer = None
        if "dq_out" in self.ix:
            dq = th[:, self.ix["dq_out"]]
            outer = np.array([b in OUTER for b in self.bodies])
        return integrate(y0, np.full(B, MU_SUN), mu, q, self.nm, obs["t"].min() - 5, obs["t"].max() + 5,
                         self.cfg.get("step_d", 1.0), dq, outer)

    def geometry(self, th, obs, grid=None):
        """Apparent directions (B,M,3) in the star frame, plus geometry for the phase terms."""
        g = self.grid(th, obs) if grid is None else grid
        t = obs["t"]
        B = th.shape[0]
        emb = self.bodies.index("EMB")
        tb = np.broadcast_to(t, (B, t.size))
        if self.cfg.get("epoch_offsets") and "dt_ix" in obs:
            # amendment 1: the time a place belongs to is its catalogue epoch plus its group's offset
            di = obs["dt_ix"]
            add = np.zeros((B, t.size))
            for gi, g_ in enumerate(self.cfg["epoch_offsets"]):
                add[:, di == gi] = th[:, self.ix[f"dt.{g_}"]][:, None]
            tb = tb + add
        E, Ev = interp(g, tb, np.full(t.size, emb))
        dm, dmv = self.moon(th, tb)
        G, Gv = E + dm, Ev + dmv
        body = obs["body"]
        bi = np.where(body < 0, 0, body)
        sun = (body < 0)[None, :, None]
        tau = th[:, self.ix["tau"]][:, None]
        tr = tb.copy()
        for _ in range(3):
            P, _ = interp(g, tr, bi)
            P = np.where(sun, 0.0, P)
            rho = np.linalg.norm(P - G, axis=-1)
            tr = tb - tau * rho
        u = (P - G) / rho[..., None]
        k = th[:, self.ix["tau_ab"]][:, None, None]
        uv = np.einsum("bmk,bmk->bm", u, Gv)[..., None]
        ua = u + k * (Gv - uv * u)
        if self.cfg.get("phase_terms"):
            ua = ua + self._phase(th, obs, u, P, G, rho)
        ua /= np.linalg.norm(ua, axis=-1, keepdims=True)
        w = th[:, None, self.ix["rot.x"]:self.ix["rot.x"] + 3] * tb[:, :, None]
        ua = ua + np.cross(w, ua)
        ua /= np.linalg.norm(ua, axis=-1, keepdims=True)
        return ua, dict(P=P, G=G, rho=rho, u=u, grid=g)

    def _phase(self, th, obs, u, P, G, rho):
        """Variant V3: displacement toward the Sun's direction on the sky, c_b (1 - cos i)/Delta per disk planet,
        and a common term along the direction away from the Sun proportional to cot(E/2)."""
        sun_dir = -G / np.linalg.norm(G, axis=-1, keepdims=True)
        sperp = sun_dir - np.einsum("bmk,bmk->bm", sun_dir, u)[..., None] * u
        nrm = np.linalg.norm(sperp, axis=-1, keepdims=True)
        sperp = sperp / np.where(nrm > 0, nrm, 1.0)
        cosE = np.clip(np.einsum("bmk,bmk->bm", sun_dir, u), -1, 1)
        E = np.arccos(cosE)
        rp = np.linalg.norm(P, axis=-1)
        cosi = np.clip(np.einsum("bmk,bmk->bm", -P / np.where(rp > 0, rp, 1)[..., None], -u), -1, 1)
        out = np.zeros_like(u)
        for j, b in enumerate(PHASE_BODIES):
            if b not in self.bodies:
                continue
            m = obs["body"] == self.bodies.index(b)
            c = th[:, self.ix[f"phase.{b}"]][:, None]
            out += (m[None, :] * c * (1 - cosi) / rho * ARCSEC)[..., None] * sperp
        cd = th[:, self.ix["defl"]][:, None]
        sunobs = (obs["body"] < 0)[None, :]
        cot = np.where(sunobs, 0.0, 1.0 / np.tan(np.maximum(E, 1e-3) / 2))
        out += (-cd * cot * ARCSEC)[..., None] * sperp
        return out

    def residuals(self, th, obs, grid=None):
        """(B, 2M) residuals in arcsec; NaN where the coordinate was not observed or is excluded. The model
        direction (star frame) is turned to the true equator and equinox of date by the same rotation the
        reductions applied to the reference stars (obs['R']), and compared with the catalogue's places there;
        this is the same as undoing the rotation on the places (README section 3 (i)) and needs no filling of a
        coordinate that was not observed."""
        ua, _ = self.geometry(th, obs, grid)
        ua = np.einsum("mij,bmj->bmi", obs["R"], ua)
        am = np.arctan2(ua[..., 1], ua[..., 0])
        dm = np.arcsin(np.clip(ua[..., 2], -1, 1))
        da = (obs["ra"][None] - am + math.pi) % (2 * math.pi) - math.pi
        rr = da * np.cos(dm) / ARCSEC
        rd = (obs["dec"][None] - dm) / ARCSEC
        oi = obs["off_ra"]
        has = oi >= 0
        rr[:, has] -= th[:, oi[has]]
        rd[:, has] -= th[:, oi[has] + 1]
        return np.concatenate([rr, rd], axis=1)


# ------------------------------------------------------------------------------------------------ fitting
def jacobian(model, th, obs, free):
    B = 1 + len(free)
    T = np.repeat(th[None], B, axis=0)
    T[np.arange(1, B), free] += model.scale[free]
    R = model.residuals(T, obs)
    return R[0], ((R[1:] - R[0][None]) / model.scale[free][:, None]).T


def lm(model, th, obs, free, w, iters=40, tol=1e-4, log=None):
    """Levenberg-Marquardt on w * r (README 4.3 step 1). w (2M,) weights, 0 = excluded."""
    th = th.copy()
    free = np.asarray(free)
    lam = 1e-3
    converged = False
    it = 0
    for it in range(iters):
        t1 = time.time()
        r0, J = jacobian(model, th, obs, free)
        m = np.isfinite(r0) & (w > 0)
        A, b = J[m] * w[m, None], r0[m] * w[m]
        chi2 = float(b @ b)
        D = np.sqrt((A * A).sum(0))
        D[D == 0] = 1.0
        An = A / D
        N, g = An.T @ An, An.T @ b
        chi2t = chi2
        while lam < 1e10:
            step = -np.linalg.solve(N + lam * np.diag(np.diag(N)) + 1e-10 * np.eye(len(g)), g) / D
            trial = th.copy()
            trial[free] += step
            rt = model.residuals(trial[None], obs)[0]
            chi2t = float(np.sum(np.where(m, rt * w, 0.0) ** 2))
            if np.isfinite(chi2t) and chi2t <= chi2:
                th, lam = trial, max(lam / 5, 1e-9)
                break
            lam *= 10
        if log:
            log(f"    lm {it}: chi2 {chi2:.2f} -> {chi2t:.2f} (lam {lam:.0e}, {time.time() - t1:.0f} s)")
        if lam >= 1e10 or abs(chi2 - chi2t) < tol * max(chi2, 1e-30):
            # no step lowers chi2 any more (lam exhausted) also means the minimum is reached
            converged = True
            break
    r0, J = jacobian(model, th, obs, free)
    m = np.isfinite(r0) & (w > 0)
    A = J[m] * w[m, None]
    D = np.sqrt((A * A).sum(0))
    D[D == 0] = 1.0
    cov = np.linalg.pinv((A / D).T @ (A / D)) / np.outer(D, D)
    return th, cov, r0, dict(converged=converged, iterations=it + 1, chi2=float(np.sum((r0[m] * w[m]) ** 2)))


def set_sigmas(res, sets, active):
    """sigma_g = 1.4826 x median |residual| per set (README 4.4), over the coordinates still active."""
    sig = {}
    for g in np.unique(sets[sets >= 0]):
        m = (sets == g) & active & np.isfinite(res)
        if m.sum() >= 3:
            sig[int(g)] = 1.4826 * float(np.median(np.abs(res[m])))
    return sig


def weighted_fit(model, th, obs, free, clip_k=5.0, rounds=5, log=None):
    """Weights, clipping and refits until the clipped set is stable (README 4.4)."""
    sets = np.concatenate([obs["set_ra"], obs["set_de"]])
    r0 = model.residuals(th[None], obs)[0]
    finite = np.isfinite(r0) & (sets >= 0)
    active = finite.copy()
    info = None
    for rnd in range(rounds):
        sig = set_sigmas(r0, sets, active)
        w = np.array([1.0 / sig[int(g)] if (a and int(g) in sig and sig[int(g)] > 0) else 0.0
                      for g, a in zip(sets, active)])
        th, cov, r0, info = lm(model, th, obs, free, w, log=log)
        sig = set_sigmas(r0, sets, active)
        new_active = finite & np.array([abs(r) <= clip_k * sig.get(int(g), np.inf) if np.isfinite(r) else False
                                        for r, g in zip(r0, sets)])
        if log:
            log(f"  round {rnd}: chi2 {info['chi2']:.1f}, clipped {int(finite.sum() - new_active.sum())}")
        if np.array_equal(new_active, active):
            break
        active = new_active
    sig = set_sigmas(r0, sets, active)
    w = np.array([1.0 / sig[int(g)] if (a and int(g) in sig and sig[int(g)] > 0) else 0.0
                  for g, a in zip(sets, active)])
    return dict(theta=th, cov=cov, res=r0, w=w, active=active, finite=finite, sigma=sig, rounds=rnd + 1, **info)


def inflation(res, sets, active, t2, sig, bin_d=10.0, min_bins=10):
    """README 4.5: F = max over sets with >= min_bins bins of sqrt(max(1, chi2_bin))."""
    F, per = 1.0, {}
    for g, s in sig.items():
        m = (sets == g) & active
        if m.sum() < 2:
            continue
        b = np.floor(t2[m] / bin_d)
        ub, inv = np.unique(b, return_inverse=True)
        if len(ub) < min_bins:
            continue
        n = np.bincount(inv)
        mean = np.bincount(inv, weights=res[m]) / n
        c = float(np.sum(n * mean ** 2) / (s * s * len(ub)))
        per[int(g)] = c
        F = max(F, math.sqrt(max(1.0, c)))
    return F, per


# ------------------------------------------------------------------------------------------------ data
def prepare(rows, cfg, c04=None, leap=None, bodies=None):
    """Observation arrays for the bodies (README 4.2). cfg keys: pn ('80'/'06'), use_dt (bool),
    offsets ('disk'/'sun'), drop_single_limb (bool)."""
    import erfa
    bodies = bodies or PLANETS
    rows = [r for r in rows if r["obj"] == "Sun" or r["obj"] in bodies]
    jd = np.array([r["jd"] for r in rows])
    ut1 = np.array([r["scale"] == "UT1" for r in rows])
    jd_tt = jd.copy()
    if cfg.get("use_dt", True):
        jd_tt[ut1] = jd[ut1] + tt_minus_ut1(jd[ut1], c04, leap) / 86400.0
    mjd = jd_tt - 2400000.5
    R = erfa.pnm80(2400000.5, mjd) if cfg.get("pn", "80") == "80" else erfa.pnm06a(2400000.5, mjd)
    ra = np.array([r["ra"] for r in rows])
    dec = np.array([r["dec"] for r in rows])
    if cfg.get("drop_single_limb"):
        ra = np.where([r["rl"] in SINGLE_LIMB for r in rows], np.nan, ra)
        dec = np.where([r["dl"] in SINGLE_LIMB for r in rows], np.nan, dec)
    body = np.array([-1 if r["obj"] == "Sun" else bodies.index(r["obj"]) for r in rows])
    keys = sorted({(r["tel"], r["obj"]) for r in rows})
    set_of = {}
    for k in keys:
        set_of[k + ("ra",)] = len(set_of)
        set_of[k + ("de",)] = len(set_of)
    disk = DISK_BODIES if cfg.get("offsets", "disk") == "disk" else ["Sun"]
    off_keys = [k for k in keys if k[1] in disk]
    off_ix = {k: i for i, k in enumerate(off_keys)}
    eo = list(cfg.get("epoch_offsets", ()))
    dt_ix = np.array([eo.index(r["tel"]) if r["tel"] in eo else -1 for r in rows])
    return dict(t=jd_tt - T0_JD, jd_tt=jd_tt, body=body, ra=ra, dec=dec, R=R, dt_ix=dt_ix,
                set_ra=np.array([set_of[(r["tel"], r["obj"], "ra")] for r in rows]),
                set_de=np.array([set_of[(r["tel"], r["obj"], "de")] for r in rows]),
                set_names=[f"{k[0]}.{k[1]}.{k[2]}" for k in set_of], off_keys=[f"{k[1]}.{k[0]}" for k in off_keys],
                off_slot=np.array([off_ix.get((r["tel"], r["obj"]), -1) for r in rows]),
                obj=[r["obj"] for r in rows], tel=[r["tel"] for r in rows], bodies=list(bodies))


def bind_offsets(model, obs):
    """Index of each observation's RA offset parameter in the model (-1 if none)."""
    obs["off_ra"] = np.array([model.ix[f"off.{obs['off_keys'][s]}.ra"] if s >= 0 else -1 for s in obs["off_slot"]])
    return obs


def start_theta(model, bodies_start=None):
    th = np.zeros(model.n)
    for i, b in enumerate(model.bodies):
        if bodies_start and b in bodies_start:
            th[6 * i:6 * i + 6] = bodies_start[b]
        else:
            th[6 * i:6 * i + 6] = kepler_state(START_ELEM[b], MU_SUN, T0_JD - 2451545.0)
    th[model.ix["q"]] = 2.0
    return th


def free_list(model, fixed=()):
    out = []
    for i, n in enumerate(model.names):
        if n in fixed:
            continue
        if n.startswith("moon."):
            f = n.split(".")[1]
            if f in ("w_s", "w_d", "w_a"):
                need = {"w_s": ("s",), "w_d": ("d",), "w_a": ("p", "m")}[f]
                if not any(model.active_moon[x] for x in need):
                    continue
            elif not model.active_moon[f]:
                continue
        out.append(i)
    return out


# ------------------------------------------------------------------------------------------------ the Moon
def displacement_jacobian(model, th, obs):
    """d(residual)/d(geocentre displacement), (2M, 3): du = -(I - u u^T) delta / rho, turned to the date frame
    and projected on the directions of increasing RA and Dec."""
    ua, geo = model.geometry(th[None], obs)
    u, rho = geo["u"][0], geo["rho"][0]
    R = obs["R"]
    ud = np.einsum("mij,mj->mi", R, ua[0])
    ra = np.arctan2(ud[:, 1], ud[:, 0])
    de = np.arcsin(np.clip(ud[:, 2], -1, 1))
    ea = np.stack([-np.sin(ra), np.cos(ra), np.zeros_like(ra)], -1)
    ed = np.stack([-np.sin(de) * np.cos(ra), -np.sin(de) * np.sin(ra), np.cos(de)], -1)
    P = np.eye(3)[None] - u[:, :, None] * u[:, None, :]
    J = -np.einsum("mij,mjk->mik", R, P) / rho[:, None, None]          # d(u_date)/d(delta)
    Ja = np.einsum("mi,mik->mk", ea, J) / ARCSEC
    Jd = np.einsum("mi,mik->mk", ed, J) / ARCSEC
    return np.concatenate([Ja, Jd], axis=0)


def frequency_scan(res, w, t2, D, omegas, pair=None, chunk=400):
    """chi2 after a weighted linear fit of 3-vector cosine/sine amplitudes at each frequency (README 4.3 step 3).
    D (2M,3) displacement Jacobian. pair: None for one frequency per grid point; (ws, sign_list) to fit terms at
    ws + s*omega for each s in sign_list together."""
    m = (w > 0) & np.isfinite(res)
    r, ww, tt, DD = res[m] * w[m], w[m], t2[m], D[m] * w[m, None]
    base = float(r @ r)
    out = np.empty(len(omegas))
    for c0 in range(0, len(omegas), chunk):
        om = omegas[c0:c0 + chunk]
        cols = []
        freqs = [om] if pair is None else [pair[0] + s * om for s in pair[1]]
        for f in freqs:
            ph = f[:, None] * tt[None, :]
            c, s = np.cos(ph), np.sin(ph)
            for trig in (c, s):
                for k in range(3):
                    cols.append(trig * DD[None, :, k])
        X = np.stack(cols, axis=-1)                       # (F, M, p)
        N = np.einsum("fmi,fmj->fij", X, X)
        b = np.einsum("fmi,m->fi", X, r)
        sol = np.linalg.solve(N + 1e-12 * np.eye(N.shape[-1])[None], b[..., None])[..., 0]
        out[c0:c0 + chunk] = base - np.einsum("fi,fi->f", b, sol)
    return out


def unique_minimum(chi2, gap):
    """Index of the lowest point and whether the next-lowest local minimum (at least 2 grid steps away) is
    higher by >= gap."""
    i = int(np.argmin(chi2))
    loc = [j for j in range(1, len(chi2) - 1) if chi2[j] <= chi2[j - 1] and chi2[j] <= chi2[j + 1] and abs(j - i) > 2]
    second = min((chi2[j] for j in loc), default=np.inf)
    return i, float(second - chi2[i]), bool(second - chi2[i] >= gap)


def moon_search(model, th, obs, w, cfg, log=None):
    """README 4.3 step 3: omega_s over periods 5-60 d, then omega_d and omega_a in 0.9-1.1 x the month."""
    span = obs["t"].max() - obs["t"].min()
    df = 0.1 / span
    gap = cfg.get("moon_gap", 100.0)
    t2 = np.concatenate([obs["t"], obs["t"]])
    out = {}

    def grid(p_lo, p_hi):
        f = np.arange(1.0 / p_hi, 1.0 / p_lo, df)
        return 2 * math.pi * f

    def residual_now():
        return model.residuals(th[None], obs)[0]
    D = displacement_jacobian(model, th, obs)
    om = grid(*cfg.get("moon_window_d", (5.0, 60.0)))
    c2 = frequency_scan(residual_now(), w, t2, D, om)
    i, g, ok = unique_minimum(c2, gap)
    out["s"] = dict(period_d=2 * math.pi / om[i], gap=g, unique=ok, n_grid=len(om))
    if log:
        log(f"  Moon omega_s: period {2 * math.pi / om[i]:.4f} d, gap {g:.0f}, unique {ok}")
    if not ok:
        return th, out, False
    th = th.copy()
    th[model.ix["moon.w_s"]] = om[i]
    model.active_moon["s"] = True
    th, _, _, _ = lm(model, th, obs, free_list(model), w)
    ps = 2 * math.pi / th[model.ix["moon.w_s"]]
    for term, pair in (("d", None), ("a", "pm")):
        D = displacement_jacobian(model, th, obs)
        om = grid(0.9 * ps, 1.1 * ps)
        if pair is None:
            c2 = frequency_scan(residual_now(), w, t2, D, om)
        else:
            c2 = frequency_scan(residual_now(), w, t2, D, om, pair=(th[model.ix["moon.w_s"]], (1, -1)))
        i, g, ok = unique_minimum(c2, gap)
        out[term] = dict(period_d=2 * math.pi / om[i], gap=g, unique=ok, n_grid=len(om))
        if log:
            log(f"  Moon omega_{term}: period {2 * math.pi / om[i]:.4f} d, gap {g:.0f}, unique {ok}")
        if ok:
            th[model.ix[f"moon.w_{term}"]] = om[i]
            for f in (("d",) if term == "d" else ("p", "m")):
                model.active_moon[f] = True
            th, _, _, _ = lm(model, th, obs, free_list(model), w)
    return th, out, True


# ------------------------------------------------------------------------------------------------ pipeline
def build(rows, cfg, c04, leap, bodies=None, nm=None):
    bodies = bodies or PLANETS
    obs = prepare(rows, cfg, c04, leap, bodies)
    model = Model(bodies, nm if nm is not None else len(bodies), obs["off_keys"], cfg)
    bind_offsets(model, obs)
    return model, obs


def perturbed_start(model, seed, q0):
    th = start_theta(model)
    rng = np.random.default_rng(seed)
    nb = len(model.bodies)
    th[:6 * nb] *= 1 + 3e-4 * rng.standard_normal(6 * nb)
    th[model.ix["q"]] = q0
    return th


def fit_from_start(model, obs, th, cfg, log=None):
    """README 4.3 steps 1-3 and 4.4: fit without the Moon, find the Moon, weights and clipping."""
    for f in model.active_moon:
        model.active_moon[f] = False
    sets = np.concatenate([obs["set_ra"], obs["set_de"]])
    r0 = model.residuals(th[None], obs)[0]
    # first pass: unit weights per set (rough), no clipping, until the orbits are close
    w = np.where(np.isfinite(r0) & (sets >= 0), 1.0, 0.0)
    th, _, r0, info = lm(model, th, obs, free_list(model), w, log=log)
    sig = set_sigmas(r0, sets, np.isfinite(r0))
    w = np.array([1.0 / sig[int(g)] if int(g) in sig else 0.0 for g in sets]) * np.isfinite(r0)
    th, _, r0, info = lm(model, th, obs, free_list(model), w, log=log)
    sig = set_sigmas(r0, sets, np.isfinite(r0))
    w = np.array([1.0 / sig[int(g)] if int(g) in sig else 0.0 for g in sets]) * np.isfinite(r0)
    # clip grossly wrong points before the Moon search (5 sigma), as the weighted fit will
    keep = np.isfinite(r0) & (np.abs(np.nan_to_num(r0)) * w <= cfg.get("clip_k", 5.0))
    w = np.where(keep, w, 0.0)
    th, moon_info, moon_ok = moon_search(model, th, obs, w, cfg, log=log)
    if not moon_ok:
        return dict(theta=th, moon=moon_info, stopped=True, why="the Moon's month is not unique (README 4.3 step 3)")
    fit = weighted_fit(model, th, obs, free_list(model), clip_k=cfg.get("clip_k", 5.0), log=log)
    fit["moon"] = moon_info
    fit["stopped"] = False
    return fit


def refit(model, obs, th, cfg, log=None):
    """A variant: complete weighted refit from a given solution (README 4.5)."""
    return weighted_fit(model, th, obs, free_list(model), clip_k=cfg.get("clip_k", 5.0), log=log)


def gates(fit, obs, cfg):
    """README 4.4 stop rules (a) and (b); (c) is fit['converged']."""
    sets = np.concatenate([obs["set_ra"], obs["set_de"]])
    fin, act = fit["finite"], fit["active"]
    frac = 1 - act.sum() / fin.sum()
    per = {}
    bad = []
    for g in np.unique(sets[fin]):
        m = fin & (sets == g)
        n = int(m.sum())
        cf = 1 - act[m].sum() / n
        s = fit["sigma"].get(int(g), float("nan"))
        per[obs["set_names"][int(g)]] = dict(n=n, clipped_fraction=float(cf), sigma_arcsec=float(s))
        if n >= 20 and (cf > cfg.get("max_clip_set", 0.05) or s > cfg.get("max_sigma", 1.5)):
            bad.append(obs["set_names"][int(g)])
    ok = frac <= cfg.get("max_clip", 0.02) and not bad and fit.get("converged", False)
    return dict(clipped_fraction=float(frac), sets=per, failing_sets=bad, pass_=bool(ok))


# ------------------------------------------------------------------------------------------------ minor planets
# W1J00/W2J00 minor planets (README 2.5 X1; V6 uses the first three) with their numbers for the start values
MINOR = {"Ceres": 1, "Pallas": 2, "Vesta": 4, "Juno": 3, "Hebe": 6, "Iris": 7, "Flora": 8, "Metis": 9,
         "Hygiea": 10, "Eunomia": 15, "Melpomene": 18, "Amphitrite": 29, "Nemausa": 51}
HEAVY = ["Ceres", "Pallas", "Vesta"]
HORIZONS_VEC = ("https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND=%27{num}%3B%27&OBJ_DATA=%27NO%27"
                "&MAKE_EPHEM=%27YES%27&EPHEM_TYPE=%27VECTORS%27&CENTER=%27500@10%27&REF_PLANE=%27FRAME%27"
                "&TLIST=%27{jd}%27&VEC_TABLE=%272%27&OUT_UNITS=%27AU-D%27&CSV_FORMAT=%27YES%27")


def parse_horizons_vector(text):
    """One heliocentric state (x, y, z, vx, vy, vz) from a Horizons VECTORS reply (search start only)."""
    body = text.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()[0]
    f = [x.strip() for x in body.split(",")]
    return np.array([float(x) for x in f[2:8]])


# ------------------------------------------------------------------------------------------------ variants
VARIANTS = {
    "V0": dict(step_d=0.5),
    "V1": dict(pn="06"),
    "V2": dict(use_dt=False),
    "V3": dict(phase_terms=True),
    "V4": dict(offsets="sun"),
    "V5": dict(drop_single_limb=True),
    "V6": dict(heavy=True),
    "V7": dict(clip_k=4.0),
}


def map_theta(src, th_src, dst, starts=None):
    """Carry a solution to another model by parameter name; new bodies from `starts` (search start only)."""
    th = np.zeros(dst.n)
    for i, b in enumerate(dst.bodies):
        if b in START_ELEM:
            th[6 * i:6 * i + 6] = kepler_state(START_ELEM[b], MU_SUN, T0_JD - 2451545.0)
        elif starts and b in starts:
            th[6 * i:6 * i + 6] = starts[b]
    th[dst.ix["q"]] = 2.0
    for n, i in dst.ix.items():
        if n in src.ix:
            th[i] = th_src[src.ix[n]]
    dst.active_moon.update(src.active_moon)
    return th


def fit_new_bodies(model, obs, th, new, log=None):
    """Bring bodies that enter from a search start onto their own places, all else held, before a full refit."""
    free = [model.ix[f"{b}.{c}"] for b in new for c in ("x", "y", "z", "vx", "vy", "vz")]
    mask = np.isin(obs["body"], [model.bodies.index(b) for b in new])
    w = np.concatenate([mask, mask]).astype(float)
    th, _, _, _ = lm(model, th, obs, free, w, log=log)
    return th


def run_variant(name, rows, c04, leap, cfg0, primary_model, th_primary, starts, log=None):
    """README 4.5: one complete weighted refit from the primary solution."""
    cfg = dict(cfg0)
    cfg.update(VARIANTS[name])
    bodies = PLANETS + (HEAVY if cfg.get("heavy") else [])
    model, obs = build(rows, cfg, c04, leap, bodies=bodies, nm=len(bodies))
    th = map_theta(primary_model, th_primary, model, starts)
    if cfg.get("heavy"):
        th = fit_new_bodies(model, obs, th, HEAVY, log=log)
    fit = weighted_fit(model, th, obs, free_list(model), clip_k=cfg.get("clip_k", 5.0), log=log)
    fit["gates"] = gates(fit, obs, cfg)
    return model, obs, fit


# ------------------------------------------------------------------------------------------------ uncertainties
def param_sigma(model, fit, obs):
    """Standard errors of all parameters (zero for those held), times the inflation factor F (README 4.5)."""
    sets = np.concatenate([obs["set_ra"], obs["set_de"]])
    t2 = np.concatenate([obs["t"], obs["t"]])
    F, per = inflation(fit["res"], sets, fit["active"], t2, fit["sigma"])
    free = free_list(model)
    sd = np.zeros(model.n)
    sd[free] = np.sqrt(np.abs(np.diag(fit["cov"])))
    cov = np.zeros((model.n, model.n))
    cov[np.ix_(free, free)] = fit["cov"]
    return sd * F, cov * F * F, F, per


# ------------------------------------------------------------------------------------------------ S3: Earth's orbit
def emb_path(model, TH, t_lo, t_hi):
    """Daily EMB states (B, K, 3) from a batch of parameter vectors."""
    t = np.arange(math.ceil(t_lo), math.floor(t_hi) + 1.0)
    obs = {"t": t}
    g = model.grid(TH, obs)
    tb = np.broadcast_to(t, (TH.shape[0], t.size))
    p, v = interp(g, tb, np.full(t.size, model.bodies.index("EMB")))
    return t, p, v


def ellipse_fit(r):
    """The ellipse with the Sun at a focus that best fits the path r (K,3): the plane through the Sun by least
    squares, then r(theta) = p / (1 + e cos(theta - varpi)) by least squares in the radius. Returns the
    elements and the largest distance of the path from the ellipse (radial in the plane and normal to it; the
    radial distance is never smaller than the true distance to the curve, so D_max is an upper bound)."""
    from scipy.optimize import least_squares
    _, _, vt = np.linalg.svd(r - 0.0, full_matrices=False)
    nrm = vt[2]
    e1 = r[0] - (r[0] @ nrm) * nrm
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(nrm, e1)
    x, y, z = r @ e1, r @ e2, r @ nrm
    th = np.arctan2(y, x)
    rr = np.hypot(x, y)
    A = np.stack([np.ones_like(th), np.cos(th), np.sin(th)], 1)
    c = np.linalg.lstsq(A, 1 / rr, rcond=None)[0]
    p0, e0, w0 = 1 / c[0], math.hypot(c[1], c[2]) / c[0], math.atan2(c[2], c[1])

    def res(P):
        return rr - P[0] / (1 + P[1] * np.cos(th - P[2]))
    s = least_squares(res, [p0, e0, w0], xtol=1e-15, ftol=1e-15, gtol=1e-15)
    p, e, w = s.x
    dev = np.sqrt(res(s.x) ** 2 + z ** 2)
    return dict(p=p, e=e, varpi=w, a=p / (1 - e * e), D_max=float(dev.max()), normal=nrm)


def earth_orbit(t, r, v):
    """README 4.6 S3 on one path: D_max (U), eps_area, a_E, e_E."""
    el = ellipse_fit(r)
    h = np.linalg.norm(np.cross(r, v), axis=1)
    d = np.linalg.norm(r, axis=1)
    yr = np.floor((t - t[0]) / 365.25)
    rmax, rmin = [], []
    for y in np.unique(yr):
        m = yr == y
        if m.sum() >= 360:
            rmax.append(d[m].max())
            rmin.append(d[m].min())
    rmax, rmin = float(np.mean(rmax)), float(np.mean(rmin))
    return dict(D_max_U=el["D_max"], eps_area=float((h.max() - h.min()) / h.mean()), a_E=(rmax + rmin) / 2,
                e_E=(rmax - rmin) / (rmax + rmin), ratio=rmax / rmin, ell_a=el["a"], ell_e=el["e"],
                n_years=len(np.unique(yr)))


def earth_orbit_sigma(model, th, cov, t_lo, t_hi, keys=("D_max_U", "eps_area", "a_E", "e_E", "ratio")):
    """sigma of the S3 quantities by finite differences over the parameters (README 4.6 S3)."""
    nz = np.where(np.diag(cov) > 0)[0]
    TH = np.repeat(th[None], 1 + len(nz), axis=0)
    TH[np.arange(1, len(nz) + 1), nz] += model.scale[nz]
    t, p, v = emb_path(model, TH, t_lo, t_hi)
    vals = [earth_orbit(t, p[b], v[b]) for b in range(TH.shape[0])]
    out = {}
    for k in keys:
        J = np.array([(vals[b + 1][k] - vals[0][k]) / model.scale[nz[b]] for b in range(len(nz))])
        out[k] = float(math.sqrt(max(J @ cov[np.ix_(nz, nz)] @ J, 0.0)))
    return vals[0], out


# ------------------------------------------------------------------------------------------------ S6 (b): moons
MOONS = {"Callisto": "Jupiter", "Ganymede": "Jupiter", "Titan": "Saturn", "Iapetus": "Saturn", "Oberon": "Uranus"}


def planet_apparent(model, th, t_tt):
    """Geocentric vector to the planet at the retarded time and the retarded time itself, for every body."""
    obs = {"t": t_tt}
    return model.grid(th[None], obs)


def moon_obs(rows, moon, t_lo, t_hi):
    m = [r for r in rows if r["obj"] == moon and t_lo <= r["jd"] - T0_JD <= t_hi]
    jd = np.array([r["jd"] for r in m])
    import erfa
    R = erfa.pnm80(2400000.5, jd - 2400000.5)
    return dict(t=jd - T0_JD, ra=np.array([r["ra"] for r in m]), dec=np.array([r["dec"] for r in m]), R=R)


def _moon_geometry(model, th, planet, mo):
    """Geocentre G, its velocity, planet position at the retarded time, retarded time, for the moon's times."""
    th = np.asarray(th)
    g = model.grid(th[None], {"t": np.concatenate([mo["t"], [mo["t"].min() - 2, mo["t"].max() + 2]])})
    t = mo["t"]
    tb = t[None]
    E, Ev = interp(g, tb, np.full(t.size, model.bodies.index("EMB")))
    dm, dmv = model.moon(th[None], t)
    G, Gv = (E + dm)[0], (Ev + dmv)[0]
    bi = np.full(t.size, model.bodies.index(planet))
    tr = tb.copy()
    tau = th[model.ix["tau"]]
    for _ in range(3):
        P, _ = interp(g, tr, bi)
        rho = np.linalg.norm(P[0] - G, axis=-1)
        tr = t[None] - tau * rho
    return G, Gv, P[0], tr[0]


def moon_state(el, t, q):
    """Planetocentric position of a moon on a precessing Kepler ellipse. el = (mu_p, a, e, i, Om, w, M0,
    dOm, dw) in the star frame's equatorial axes; t days from T0. n from n^2 a^(q+1) = mu_p (README 4.6)."""
    mu, a, e, inc, Om, w, M0, dOm, dw = el
    n = math.sqrt(abs(mu) / a ** (q + 1))
    M = M0 + n * t
    E = M.copy()
    for _ in range(30):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    xp, yp = a * (np.cos(E) - e), a * math.sqrt(max(1 - e * e, 0)) * np.sin(E)
    O, W = Om + dOm * t, w + dw * t
    cO, sO, cw, sw, ci, si = np.cos(O), np.sin(O), np.cos(W), np.sin(W), math.cos(inc), math.sin(inc)
    X = (cO * cw - sO * sw * ci) * xp + (-cO * sw - sO * cw * ci) * yp
    Y = (sO * cw + cO * sw * ci) * xp + (-sO * sw + cO * cw * ci) * yp
    Z = (sw * si) * xp + (cw * si) * yp
    return np.stack([X, Y, Z], -1)


A_SCALE, D_SCALE = 1e-3, 1e-3     # fit units of the moon's semi-major axis (U) and of the two drifts (rad/d)


def moon_elements(P, q):
    """Fit vector P = (n, a/A_SCALE, e, i, Om, w, M0, dOm/D_SCALE, dw/D_SCALE, off_ra, off_de) -> moon_state's
    elements; the mean motion n is fitted, mu_p = n^2 a^(q+1) follows."""
    n, a = P[0], P[1] * A_SCALE
    return (n * n * a ** (q + 1), a, P[2], P[3], P[4], P[5], P[6], P[7] * D_SCALE, P[8] * D_SCALE)


def moon_residuals(P, model, th, geo, mo):
    """Residuals (arcsec) of the moon's places: model = planet (S2 solution, held) + moon's ellipse, with the
    S2 aberration term and frame rotation, turned to the date frame like the planets (README 4.6 S6 (b))."""
    G, Gv, Pp, tr = geo
    q = th[model.ix["q"]]
    s = moon_state(moon_elements(P, q), tr, q)
    d = Pp + s - G
    u = d / np.linalg.norm(d, axis=-1, keepdims=True)
    k = th[model.ix["tau_ab"]]
    u = u + k * (Gv - np.sum(u * Gv, -1)[:, None] * u)
    u /= np.linalg.norm(u, axis=-1, keepdims=True)
    w = th[model.ix["rot.x"]:model.ix["rot.x"] + 3][None] * mo["t"][:, None]
    u = u + np.cross(w, u)
    u = np.einsum("mij,mj->mi", mo["R"], u)
    am, dm = np.arctan2(u[:, 1], u[:, 0]), np.arcsin(np.clip(u[:, 2], -1, 1))
    rr = ((mo["ra"] - am + math.pi) % (2 * math.pi) - math.pi) * np.cos(dm) / ARCSEC - P[9]
    rd = (mo["dec"] - dm) / ARCSEC - P[10]
    return np.concatenate([rr, rd])


def moon_start(model, th, geo, mo, p_lo=2.0, p_hi=120.0):
    """A start for the moon's orbit from the data: the planet-relative offsets on the sky scanned for one period
    (circular orbit, linear least squares per trial period, both coordinates), then the orbit plane's two
    reflections tried as starts (README 4.6 S6 (b); data-driven start)."""
    G, Gv, Pp, tr = geo
    d = Pp - G
    rho = np.linalg.norm(d, axis=1)
    u = d / rho[:, None]
    # observed directions in the star frame (undo the date rotation), planet-relative offset vector in U
    obs_u = np.stack([np.cos(mo["dec"]) * np.cos(mo["ra"]), np.cos(mo["dec"]) * np.sin(mo["ra"]), np.sin(mo["dec"])], 1)
    obs_u = np.einsum("mji,mj->mi", mo["R"], obs_u)
    ok = np.all(np.isfinite(obs_u), 1)
    off = (obs_u - u) * rho[:, None]          # ~ sky-plane offset of the moon from the planet, U
    off = off - np.sum(off * u, 1)[:, None] * u
    t = tr[ok]
    Pr = np.eye(3)[None] - u[ok][:, :, None] * u[ok][:, None, :]          # projection on each sky plane
    y = off[ok].reshape(-1)
    span = t.max() - t.min()

    def scan(freqs):
        out = None
        for f in freqs:
            wt = 2 * math.pi * f * t
            B = np.concatenate([Pr * np.cos(wt)[:, None, None], Pr * np.sin(wt)[:, None, None], Pr], axis=2)
            B = B.reshape(-1, 9)
            c, *_ = np.linalg.lstsq(B, y, rcond=None)
            r2 = float(np.sum((y - B @ c) ** 2))
            if out is None or r2 < out[0]:
                out = (r2, f, c.reshape(3, 3))
        return out
    best = scan(np.arange(1 / p_hi, 1 / p_lo, 0.1 / span))
    best = scan(np.arange(best[1] - 0.1 / span, best[1] + 0.1 / span, 0.002 / span))
    _, f, c = best
    n = 2 * math.pi * f
    Cv, Sv = c[0], c[1]                       # 3D vectors of a circular orbit (the line-of-sight part is weak)
    u0 = u.mean(0)
    u0 /= np.linalg.norm(u0)
    starts = []
    # the sky plane turns over the years, so C and S are 3D; the line-of-sight parts are weakly determined, so
    # the reflection through the mean sky plane is tried as a second start
    for sgn in (1, -1):
        C3 = Cv - (1 - sgn) * (Cv @ u0) * u0
        S3 = Sv - (1 - sgn) * (Sv @ u0) * u0
        a = 0.5 * (np.linalg.norm(C3) + np.linalg.norm(S3))
        hvec = np.cross(C3, S3)
        hvec /= np.linalg.norm(hvec)
        inc = math.acos(np.clip(hvec[2], -1, 1))
        Om = math.atan2(hvec[0], -hvec[1])
        node = np.array([math.cos(Om), math.sin(Om), 0.0])
        e1 = C3 / np.linalg.norm(C3)
        lat0 = math.atan2(e1 @ np.cross(hvec, node), e1 @ node)
        starts.append(np.array([n, a / A_SCALE, 0.01, inc, Om, lat0, 0.0, 0.0, 0.0, 0.0, 0.0]))
    return starts, dict(period_d=1 / f)


def fit_moon(model, th, moon, rows, t_lo, t_hi, clip_k=5.0, log=None):
    """README 4.6 S6 (b) for one moon: start from the data, LM with all 11 parameters, sigma, clipping,
    stop rules of 4.4 per moon."""
    from scipy.optimize import least_squares
    mo = moon_obs(rows, moon, t_lo, t_hi)
    geo = _moon_geometry(model, th, MOONS[moon], mo)
    starts, info = moon_start(model, th, geo, mo)
    fin = np.isfinite(np.concatenate([mo["ra"], mo["dec"]]))
    best, alts = None, []
    for P0 in starts:
        act = fin.copy()
        P = P0.copy()
        sig = 1.0
        for rnd in range(6):
            used = sig

            def f(P):
                r = moon_residuals(P, model, th, geo, mo)
                return np.where(act, r, 0.0) / used
            s = least_squares(f, P, diff_step=1e-7, xtol=1e-14, ftol=1e-14, gtol=1e-14, max_nfev=4000)
            P = s.x
            r = moon_residuals(P, model, th, geo, mo)
            sig = 1.4826 * float(np.median(np.abs(r[act])))
            new = fin & (np.abs(np.nan_to_num(r, nan=np.inf)) <= clip_k * sig)
            if np.array_equal(new, act):
                break
            act = new
        # the two reflections are compared by their residual scale (their chi2 are each in their own sigma)
        if best is not None and sig >= best["sigma"]:
            alts.append(sig)
            continue
        if best is not None:
            alts.append(best["sigma"])
        Jr = s.jac * used                                  # d(residual in arcsec)/dP
        try:
            cov = np.linalg.inv(Jr.T @ Jr) * sig * sig
        except np.linalg.LinAlgError:
            cov = np.full((len(P), len(P)), np.inf)
        best = dict(P=P, chi2=float(np.sum((r[act] / sig) ** 2)), sigma=sig, active=act, finite=fin, cov=cov,
                    n=int(fin.sum()), clipped_fraction=float(1 - act.sum() / fin.sum()), converged=bool(s.success))
    best["sigma_other_start"] = alts
    best["start"] = info
    # README 4.5: inflate sigma for time-correlated errors, one set per coordinate (referee finding 1)
    rb = moon_residuals(best["P"], model, th, geo, mo)
    M = len(mo["t"])
    sets_m = np.concatenate([np.zeros(M, int), np.ones(M, int)])
    t2 = np.concatenate([mo["t"], mo["t"]])
    act2 = best["active"] & np.isfinite(rb)
    Fm, _ = inflation(np.nan_to_num(rb), sets_m, act2, t2, {0: best["sigma"], 1: best["sigma"]})
    best["F"] = float(Fm)
    q = th[model.ix["q"]]
    n, a = best["P"][0], best["P"][1] * A_SCALE
    grad = np.zeros(len(best["P"]))
    grad[0] = 2 * n * a ** (q + 1)
    grad[1] = (q + 1) * n * n * a ** q * A_SCALE
    best["mu_ratio"] = float(n * n * a ** (q + 1) / MU_SUN)
    best["mu_ratio_sd_raw"] = float(math.sqrt(abs(grad @ best["cov"] @ grad)) / MU_SUN)
    best["mu_ratio_sd"] = best["mu_ratio_sd_raw"] * best["F"]
    best["period_d"] = float(2 * math.pi / n)
    best["a_U"] = float(a)
    best["e"] = float(best["P"][2])
    best["stop"] = (best["clipped_fraction"] > 0.05 or best["sigma"] > 1.5 or not best["converged"])
    if log:
        log(f"  {moon}: n {best['n']}, period {best['period_d']:.4f} d, a {best['a_U']:.6f} U, e {best['e']:.4f}, "
            f"mu/mu_sun {best['mu_ratio']:.6e} +- {best['mu_ratio_sd']:.2e}, sigma {best['sigma']:.3f}\", "
            f"clipped {best['clipped_fraction']:.3f}")
    return best


# ------------------------------------------------------------------------------------------------ X1: minor planets
def fit_minor(model, th_s2, rows, c04, leap, cfg, starts, log=None):
    """README 2.5 X1: the minor planets as massless bodies in the S2 field, S2 parameters held; each fitted for its
    own state only; residual rms (sigma_g per set) compared with the planets'."""
    bodies = PLANETS + list(MINOR)
    m2, obs = build(rows, cfg, c04, leap, bodies=bodies, nm=len(PLANETS))
    th = map_theta(model, th_s2, m2, starts)
    keep = np.isin(obs["body"], [m2.bodies.index(b) for b in MINOR])
    for k in ("t", "jd_tt", "body", "ra", "dec", "R", "set_ra", "set_de", "off_slot", "off_ra", "dt_ix"):
        obs[k] = obs[k][keep]
    free = [m2.ix[f"{b}.{c}"] for b in MINOR for c in ("x", "y", "z", "vx", "vy", "vz")]
    w = np.ones(2 * keep.sum())
    th, _, r, _ = lm(m2, th, obs, free, w, log=log)
    sets = np.concatenate([obs["set_ra"], obs["set_de"]])
    act = np.isfinite(r)
    for _ in range(5):
        sig = set_sigmas(r, sets, act)
        w = np.array([1.0 / sig[int(g)] if (a and int(g) in sig) else 0.0 for g, a in zip(sets, act)])
        th, _, r, _ = lm(m2, th, obs, free, w, log=log)
        sig = set_sigmas(r, sets, act)
        new = np.isfinite(r) & np.array([abs(x) <= 5 * sig.get(int(g), np.inf) if np.isfinite(x) else False
                                         for x, g in zip(r, sets)])
        if np.array_equal(new, act):
            break
        act = new
    out = {}
    for g, s in sig.items():
        nm = obs["set_names"][g]
        out[nm] = dict(sigma_arcsec=float(s), n=int(((sets == g) & np.isfinite(r)).sum()),
                       clipped_fraction=float(1 - ((sets == g) & act).sum() / max(((sets == g) & np.isfinite(r)).sum(), 1)))
    return out


# ------------------------------------------------------------------------------------------------ known answer
def simulate(model, th, obs, sigma_coord, seed):
    """Places from the parameters th with Gaussian noise sigma_coord (arcsec, per coordinate) (README 4.8)."""
    rng = np.random.default_rng(seed)
    r = model.residuals(th[None], obs)[0]
    M = len(obs["t"])
    ua, _ = model.geometry(th[None], obs)
    ua = np.einsum("mij,bmj->bmi", obs["R"], ua)[0]
    dm = np.arcsin(np.clip(ua[:, 2], -1, 1))
    noise = rng.standard_normal(2 * M) * sigma_coord
    sim = dict(obs)
    sim["ra"] = obs["ra"] - (r[:M] - noise[:M]) * ARCSEC / np.cos(dm)
    sim["dec"] = obs["dec"] - (r[M:] - noise[M:]) * ARCSEC
    return sim


def known_answer(model, obs, fit, seed=11, log=None):
    """README 4.8: the fitted parameters as the truth, the fitted sigma_g as noise, a perturbed start
    (positions and velocities x (1 + 1e-4 g), masses x 1.05, light time x 1.03); pulls of q, tau, masses."""
    th_true = fit["theta"]
    sets = np.concatenate([obs["set_ra"], obs["set_de"]])
    sc = np.array([fit["sigma"].get(int(g), 1.0) for g in sets])
    sim = simulate(model, th_true, obs, sc, seed)
    rng = np.random.default_rng(seed + 1)
    th = th_true.copy()
    nb = len(model.bodies)
    th[:6 * nb] *= 1 + 1e-4 * rng.standard_normal(6 * nb)
    i0 = model.ix[f"mu.{model.bodies[0]}"]
    th[i0:i0 + model.nm] *= 1.05
    th[model.ix["tau"]] *= 1.03
    w = np.where(fit["active"], 1.0 / sc, 0.0)
    free = free_list(model)
    thf, cov, r, info = lm(model, th, sim, free, w, log=log)
    sd = np.zeros(model.n)
    sd[free] = np.sqrt(np.abs(np.diag(cov)))
    keys = ["q", "tau"] + [f"mu.{b}" for b in model.bodies[:model.nm]]
    pulls = {k: float((thf[model.ix[k]] - th_true[model.ix[k]]) / sd[model.ix[k]]) for k in keys}
    return dict(pulls=pulls, max_abs_pull=float(max(abs(v) for v in pulls.values())), converged=info["converged"],
                flag=bool(max(abs(v) for v in pulls.values()) > 5))


# ------------------------------------------------------------------------------------------------ parallel jobs
_DATA = {}   # set by run.py before the worker processes are forked


def _pack(model, fit):
    keep = ("theta", "cov", "res", "w", "active", "finite", "sigma", "converged", "chi2", "rounds", "gates",
            "moon", "stopped", "why")
    out = {k: fit[k] for k in keep if k in fit}
    out.update(names=model.names, bodies=model.bodies, nm=model.nm, active_moon=dict(model.active_moon))
    return out


def job(kind, arg):
    """One job of README 4.3 step 4, 4.5 or 4.8, run in a forked worker; returns plain data."""
    import time as _t
    D = _DATA
    t1 = _t.time()
    lines = []
    log = lines.append
    cfg = D.get("cfg")
    try:
        if kind == "primary":
            c = D["cfgs"][arg]
            model, obs = build(D["rows"], c, D["c04"], D["leap"])
            fit = fit_from_start(model, obs, start_theta(model), c, log=log)
            if not fit.get("stopped"):
                fit["gates"] = gates(fit, obs, c)
            out = _pack(model, fit)
        elif kind == "start":
            seed, q0 = arg
            model, obs = build(D["rows"], cfg, D["c04"], D["leap"])
            th = perturbed_start(model, seed, q0)
            fit = fit_from_start(model, obs, th, cfg, log=log)
            if not fit.get("stopped"):
                fit["gates"] = gates(fit, obs, cfg)
            out = _pack(model, fit)
        elif kind == "variant":
            model, obs, fit = run_variant(arg, D["rows"], D["c04"], D["leap"], cfg, D["model"], D["theta"],
                                          D["starts"], log=log)
            out = _pack(model, fit)
            out["sigma_param"] = param_sigma(model, fit, obs)[0]
        elif kind == "qsplit":                    # amendment 2, exploration X3: one power inside, one outside
            c = dict(cfg)
            c["q_split"] = True
            model, obs = build(D["rows"], c, D["c04"], D["leap"])
            th = map_theta(D["model"], D["theta"], model)
            fit = weighted_fit(model, th, obs, free_list(model), clip_k=c.get("clip_k", 5.0), log=log)
            fit["gates"] = gates(fit, obs, c)
            out = _pack(model, fit)
            out["sigma_param"] = param_sigma(model, fit, obs)[0]
        elif kind == "known":
            out = known_answer(D["model"], D["obs"], D["fit"], log=log)
        elif kind == "minor":
            out = fit_minor(D["model"], D["theta"], D["rows"], D["c04"], D["leap"], cfg, D["starts"], log=log)
        else:
            raise ValueError(kind)
        out_ok = True
    except Exception as e:                      # reported, never hidden: a failed job makes its result unbounded
        import traceback
        out, out_ok = dict(error=f"{type(e).__name__}: {e}", trace=traceback.format_exc()), False
    return dict(kind=kind, arg=arg, ok=out_ok, seconds=round(_t.time() - t1, 1), log=lines[-60:], result=out)
