"""S7: the yearly swing of the pulse arrival times of J1730-2304 (README 2.7, 3.2, 4.8).

Time is TT in seconds from T_REF unless said otherwise. The pulse numbering is found once with the
published timing solution and JPL's Earth positions (search start only, 4.8 step 4); everything after
that uses only the arrival times and the model of 4.8 steps 2-3.
"""
import math

import numpy as np

C_MS = 299792458.0
DAY = 86400.0
BASE = "https://gitlab.com/IPTA/DR2/-/raw/master/release/VersionA/J1730-2304/"
TIM_FILES = ["EFF.EBPP.1360", "EFF.EBPP.1410", "EFF.EBPP.2639", "J1730-2304_dr1dr2", "J1730-2304_ppta_legacy",
             "JBO.DFB.1400", "JBO.DFB.1520", "NRT.BON.1400", "NRT.BON.1600", "NRT.BON.2000"]
PAR_URL = BASE + "J1730-2304.IPTADR2.TDB.par"
OBS_URL = "https://bitbucket.org/psrsoft/tempo2/raw/master/T2runtime/observatory/observatories.dat"
ALIAS_URL = "https://bitbucket.org/psrsoft/tempo2/raw/master/T2runtime/observatory/aliases"
LEAP_URL = "https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat"
HORIZONS_EARTH = ("https://ssd.jpl.nasa.gov/api/horizons.api?format=text&COMMAND=%27399%27&OBJ_DATA=%27NO%27"
                  "&MAKE_EPHEM=%27YES%27&EPHEM_TYPE=%27VECTORS%27&CENTER=%27500@0%27&START_TIME=%27{start}%27"
                  "&STOP_TIME=%27{stop}%27&STEP_SIZE=%271%20d%27&VEC_TABLE=%271%27&REF_PLANE=%27FRAME%27"
                  "&OUT_UNITS=%27KM-S%27&CSV_FORMAT=%27YES%27&TIME_TYPE=%27TDB%27")
MJD_REF = 54000                    # T_REF: MJD 54000.0 TT
K_DM = 1.0 / 2.41e-4               # s MHz^2 per (pc cm^-3); only for the search start (the fit has its own D)

# pre-registered (README 4.8)
SUN_GAP_D = 15.0                   # step 1: TOAs within this many days of the Sun's passage are dropped
N_HARM, N_HARM_B = 6, 8            # step 3 and floor (b)
LEG_DEG, LEG_DEG_B = 10, 14
N_MONTH = 2
GAP_D, GAP_DCHI2 = 30.0, 100.0     # step 5 (ii)
MAX_RESID_TURN = 0.25              # step 5 (i)
SEARCH_P_D = (20.0, 4 * 365.25)    # step 6
SEARCH_GUARD = 0.02
SEARCH_MAX, SEARCH_NSIG = 20, 5.0
CLIP_NSIG, CLIP_MAX = 5.0, 0.02
N_DRAWS, GRID_D = 2000, 0.01
D_T_KM, D_S_KM = 20000.0, 2000.0   # S7b sizes
CLOCK_PP_S = 0.004                 # twice the 2 ms clock disjunct
BETA_MAX_DEG = 2.0
EPOCH_DRHO = 0.1


# ---------------------------------------------------------------- reading
def parse_tim(text, fname):
    """TOAs of a tempo2 FORMAT 1 file. Lines whose first word is C or CC, or starts with #, are comments; TIME offsets add up as tempo2 does;
    -padd (turns) is kept. Returns dicts with mjd_int, frac (day fraction), freq (MHz), err_us, site,
    sys, padd."""
    out, time_off = [], 0.0
    for line in text.splitlines():
        w = line.split()
        if not w or w[0] in ("FORMAT", "MODE", "C", "CC") or w[0].startswith("#"):
            continue
        if w[0] == "TIME":
            time_off += float(w[1])
            continue
        if w[0] in ("JUMP", "EFAC", "EQUAD", "SKIP", "NOSKIP", "INCLUDE", "END"):
            raise ValueError(f"{fname}: command {w[0]} not handled")
        if len(w) < 5:
            continue
        mjd = w[2]
        i, f = (mjd.split(".") + ["0"])[:2]
        flags = {w[k][1:]: w[k + 1] for k in range(5, len(w) - 1) if w[k].startswith("-")}
        out.append({"file": fname, "mjd_int": int(i), "frac": float("0." + f) + time_off / DAY,
                    "freq": float(w[1]), "err_us": float(w[3]), "site": w[4],
                    "sys": flags.get("group") or flags.get("sys") or flags.get("f") or fname,
                    "padd": float(flags.get("padd", 0.0))})
    return out


def parse_sites(obs_text, alias_text):
    """ITRF positions (m) by every code in observatories.dat and its aliases."""
    pos = {}
    for line in obs_text.splitlines():
        w = line.split()
        if len(w) >= 5 and not line.lstrip().startswith("#"):
            try:
                pos[w[4].lower()] = np.array([float(w[0]), float(w[1]), float(w[2])])
            except ValueError:
                pass
    for line in alias_text.splitlines():
        w = line.split("#")[0].split()
        if len(w) >= 2 and w[0].lower() in pos:
            for a in w[1:]:
                pos.setdefault(a.lower(), pos[w[0].lower()])
    return pos


def parse_leap(text):
    """(MJD, TAI-UTC) rows of IERS Leap_Second.dat."""
    rows = []
    for line in text.splitlines():
        w = line.split()
        if len(w) >= 5 and not line.startswith("#"):
            rows.append((float(w[0]), float(w[4])))
    return sorted(rows)


def parse_par(text):
    par = {}
    for line in text.splitlines():
        w = line.split()
        if len(w) >= 2 and not w[0].startswith(("_", "#", "C")):
            par[w[0]] = w[1]

    def hms(s, deg_per=15.0):
        sign = -1 if s.strip().startswith("-") else 1
        a = [abs(float(x)) for x in s.split(":")]
        return sign * (a[0] + a[1] / 60 + a[2] / 3600) * deg_per
    return {"ra": math.radians(hms(par["RAJ"])), "dec": math.radians(hms(par["DECJ"], 1.0)),
            "f0": float(par["F0"]), "f1": float(par["F1"]), "pepoch": float(par["PEPOCH"]),
            "posepoch": float(par.get("POSEPOCH", par["PEPOCH"])), "dm": float(par["DM"]),
            "pmra": float(par.get("PMRA", 0.0)), "pmdec": float(par.get("PMDEC", 0.0)),
            "units": par.get("UNITS", "TDB")}


def parse_horizons_vectors(text):
    """(JD_TDB, x, y, z km) rows between $$SOE and $$EOE."""
    body = text.split("$$SOE")[1].split("$$EOE")[0]
    rows = []
    for line in body.strip().splitlines():
        w = [x.strip() for x in line.split(",")]
        rows.append((float(w[0]), float(w[2]), float(w[3]), float(w[4])))
    return np.array(rows)


# ---------------------------------------------------------------- times and geometry
def tt_seconds(toas, leap):
    """TT in seconds from MJD_REF, from the site UTC: + (TAI - UTC) + 32.184 s."""
    mj = np.array([r[0] for r in leap]); off = np.array([r[1] for r in leap])
    t = np.empty(len(toas)); utc_mjd = np.empty(len(toas))
    for k, x in enumerate(toas):
        m = x["mjd_int"] + x["frac"]
        j = np.searchsorted(mj, m, side="right") - 1
        t[k] = (x["mjd_int"] - MJD_REF) * DAY + x["frac"] * DAY + off[j] + 32.184
        utc_mjd[k] = m
    return t, utc_mjd


def unit(ra, dec):
    return np.array([math.cos(dec) * math.cos(ra), math.cos(dec) * math.sin(ra), math.sin(dec)])


def site_vectors(toas, utc_mjd, sites):
    """Site positions (m) rotated by the Earth rotation angle with UT1 = UTC (README 4.8 step 3)."""
    era = 2 * math.pi * (0.7790572732640 + 1.00273781191135448 * (utc_mjd + 2400000.5 - 2451545.0))
    out = np.empty((len(toas), 3))
    for k, x in enumerate(toas):
        p = sites[x["site"].lower()]
        c, s = math.cos(era[k]), math.sin(era[k])
        out[k] = (c * p[0] - s * p[1], s * p[0] + c * p[1], p[2])
    return out


def legendre_cols(t, lo, hi, deg_from, deg_to):
    x = 2 * (t - lo) / (hi - lo) - 1
    return np.column_stack([np.polynomial.legendre.Legendre.basis(d)(x) for d in range(deg_from, deg_to + 1)])


# ---------------------------------------------------------------- step 4: search start
def search_numbering(t, utc_mjd, toas, rsite, par, earth):
    """Pulse numbers from the published solution and JPL's Earth (search start only). Returns N (float
    integers), the wrapped residuals in turns and their per-system circular offsets."""
    from scipy.interpolate import CubicSpline
    jd_tt = (t / DAY + MJD_REF) + 2400000.5
    g = math.radians(357.53) + math.radians(0.98560028) * (jd_tt - 2451545.0)
    tdb_tt = 0.001657 * np.sin(g) + 0.000022 * np.sin(2 * g)
    spl = [CubicSpline(earth[:, 0], earth[:, k] * 1000.0) for k in (1, 2, 3)]
    rE = np.column_stack([s(jd_tt) for s in spl])
    # pulsar direction with proper motion (mas/yr) from POSEPOCH
    yrs = (t / DAY + MJD_REF - par["posepoch"]) / 365.25
    mas = math.pi / 180 / 3.6e6
    ra = par["ra"] + par["pmra"] * mas * yrs / math.cos(par["dec"])
    dec = par["dec"] + par["pmdec"] * mas * yrs
    n = np.column_stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)])
    freq = np.array([x["freq"] for x in toas])
    tb = t + tdb_tt + np.einsum("ij,ij->i", rE + rsite, n) / C_MS - K_DM * par["dm"] / freq ** 2
    dt = tb - (par["pepoch"] - MJD_REF) * DAY
    phase = par["f0"] * dt + 0.5 * par["f1"] * dt ** 2 + np.array([x["padd"] for x in toas])
    sysn = np.array([x["sys"] for x in toas])
    off = {}
    for s in sorted(set(sysn)):
        m = sysn == s
        ang = 2 * math.pi * (phase[m] % 1.0)
        off[s] = math.atan2(np.sin(ang).mean(), np.cos(ang).mean()) / (2 * math.pi)
    o = np.array([off[s] for s in sysn])
    N = np.round(phase - o)
    wrapped = phase - o - N
    return N, wrapped, off


# ---------------------------------------------------------------- steps 2-3, 5: our own model
class Model:
    """Linear model of y = t - tau_n(N) (seconds), README 4.8 steps 2-3, for fixed frequencies."""

    def __init__(self, t, N, f0, f1, toas, rsite, n0, n_harm=N_HARM, leg_deg=LEG_DEG, n_month=N_MONTH,
                 fit_daily=True, month_mod=0, year_mod=1):
        self.t, self.N, self.f0, self.f1 = t, N, f0, f1
        self.lo, self.hi = t.min(), t.max()
        self.tmid = 0.5 * (self.lo + self.hi)
        self.freq = np.array([x["freq"] for x in toas])
        self.sysn = np.array([x["sys"] for x in toas])
        self.systems = sorted(set(self.sysn), key=lambda s: (-np.sum(self.sysn == s), s))
        self.padd = np.array([x["padd"] for x in toas])
        self.rsite, self.n0 = rsite, n0
        self.n_harm, self.leg_deg, self.n_month = n_harm, leg_deg, n_month
        self.fit_daily, self.month_mod, self.year_mod = fit_daily, month_mod, year_mod
        # tau_n: emission time for pulse N under the nominal spin (solved by two Newton steps)
        Nn = N - self.padd
        tau = Nn / f0
        for _ in range(3):
            tau = tau - (f0 * tau + 0.5 * f1 * tau ** 2 - Nn) / (f0 + f1 * tau)
        self.tau = tau
        # the daily term with the nominal direction is known; its corrections are fitted
        self.daily0 = -(rsite @ n0) / C_MS
        self.y = t - tau - self.daily0

    def columns(self, nu_y, nu_m, extra, n_harm=None, leg_deg=None, n_month=None, sl=slice(None)):
        n_harm = self.n_harm if n_harm is None else n_harm
        leg_deg = self.leg_deg if leg_deg is None else leg_deg
        n_month = self.n_month if n_month is None else n_month
        t = self.t[sl]; tau = self.tau[sl]; dtm = (t - self.tmid) / (self.hi - self.lo)
        lo, hi = t.min(), t.max()
        cols, names = [], []

        def add(c, nm):
            cols.append(c); names.append(nm)
        sc = (hi - lo) / 2
        add(np.ones_like(t) / self.f0, "phi0")
        x = (tau - 0.5 * (self.tau[sl].min() + self.tau[sl].max())) / sc
        add(x, "F0"); add(x ** 2, "F1")
        L = legendre_cols(t, lo, hi, 3, leg_deg)
        for d in range(L.shape[1]):
            add(L[:, d], f"leg{d + 3}")
        ph = 2 * math.pi * nu_y * (t - self.tmid)
        for k in range(1, n_harm + 1):
            add(np.cos(k * ph), f"yc{k}"); add(np.sin(k * ph), f"ys{k}")
            if self.year_mod >= 1:
                add(dtm * np.cos(k * ph), f"ycd{k}"); add(dtm * np.sin(k * ph), f"ysd{k}")
            for d in range(2, self.year_mod + 1):   # slow modulation, zero at t_mid for even... evaluated by name
                Ld = np.polynomial.legendre.Legendre.basis(d)(2 * dtm)
                add(Ld * np.cos(k * ph), f"ycm{d}_{k}"); add(Ld * np.sin(k * ph), f"ysm{d}_{k}")
        pm = 2 * math.pi * nu_m * (t - self.tmid)
        for k in range(1, n_month + 1):
            add(np.cos(k * pm), f"mc{k}"); add(np.sin(k * pm), f"ms{k}")
            for d in range(1, self.month_mod + 1):
                Ld = np.polynomial.legendre.Legendre.basis(d)(2 * dtm)
                add(Ld * np.cos(k * pm), f"mcm{d}_{k}"); add(Ld * np.sin(k * pm), f"msm{d}_{k}")
        for j, nu in enumerate(extra):
            pe = 2 * math.pi * nu * (t - self.tmid)
            add(np.cos(pe), f"xc{j}"); add(np.sin(pe), f"xs{j}")
        # daily-term corrections: d n = da * e_a + dd * e_d, each with a slope
        n0 = self.n0
        e_a = np.cross([0, 0, 1.0], n0); e_a /= np.linalg.norm(e_a)
        e_d = np.cross(n0, e_a)
        r = self.rsite[sl]
        for e, nm in (((e_a, "da"), (e_d, "dd")) if self.fit_daily else ()):
            c = -(r @ e) / C_MS
            add(c, nm); add(c * dtm, nm + "_dot")
        add(1.0 / self.freq[sl] ** 2, "D")
        for s in self.systems[1:]:
            m = (self.sysn[sl] == s).astype(float)
            if m.any():
                add(m, "jump:" + s)
        return np.column_stack(cols), names

    def solve(self, nu_y, nu_m, extra, sigma, mask=None, chi2_only=False, **kw):
        sl = np.ones(len(self.t), bool) if mask is None else mask
        X, names = self.columns(nu_y, nu_m, extra, sl=sl, **kw)
        w = 1.0 / sigma[sl]
        A = X * w[:, None]; b = self.y[sl] * w
        cn = np.linalg.norm(A, axis=0); cn[cn == 0] = 1.0
        sol, *_ = np.linalg.lstsq(A / cn, b, rcond=None)
        sol = sol / cn
        res = self.y[sl] - X @ sol
        chi2 = float(np.sum((res * w) ** 2))
        if chi2_only:
            return {"chi2": chi2}
        rank = np.linalg.matrix_rank(A)
        cov = np.linalg.pinv(A.T @ A)
        return {"p": sol, "names": names, "res": res, "chi2": chi2, "dof": int(sl.sum() - rank),
                "cov": cov, "X": X, "mask": sl}

    def yearly_curve(self, fit, nu_y, n_harm=None, p=None, t0=None):
        """The yearly part at t0 (default t_mid; slopes zero there), over one period on a 0.01 d grid."""
        n_harm = self.n_harm if n_harm is None else n_harm
        p = fit["p"] if p is None else p
        idx = {nm: i for i, nm in enumerate(fit["names"])}
        P = 1.0 / nu_y
        g = np.arange(0.0, P, GRID_D * DAY)
        ph = 2 * math.pi * nu_y * g
        A = np.zeros_like(g)
        for k in range(1, n_harm + 1):
            A += p[idx[f"yc{k}"]] * np.cos(k * ph) + p[idx[f"ys{k}"]] * np.sin(k * ph)
            if t0 is not None:
                f = (t0 - self.tmid) / (self.hi - self.lo)
                A += f * (p[idx[f"ycd{k}"]] * np.cos(k * ph) + p[idx[f"ysd{k}"]] * np.sin(k * ph))
        return g, A


def profile_freqs(model, sigma, nu_y0, nu_m0, extra, mask=None, free=None, **kw):
    """Refine the frequencies by minimising chi2 with the linear parameters solved at each step.
    free: indices into [nu_y, nu_m, *extra] that move (default: all)."""
    from scipy.optimize import minimize
    x0 = np.array([nu_y0, nu_m0] + list(extra))
    free = list(range(len(x0))) if free is None else list(free)
    span = model.hi - model.lo

    def f(z):
        x = x0.copy(); x[free] = x0[free] + z / span   # z in cycles over the span
        return model.solve(x[0], x[1], list(x[2:]), sigma, mask=mask, chi2_only=True, **kw)["chi2"]
    r = minimize(f, np.zeros(len(free)), method="Nelder-Mead",
                 options={"xatol": 1e-5, "fatol": 1e-3, "maxiter": 400 * len(free),
                          "initial_simplex": np.vstack([np.zeros(len(free)), 0.05 * np.eye(len(free))])})
    x = x0.copy(); x[free] = x0[free] + r.x / span
    return x[0], x[1], list(x[2:])


def periodogram_peak(t, res, sigma, nu_y, exclude_harm=N_HARM + 2, n_month=N_MONTH, nu_m=None):
    """Strongest sinusoid of the residuals between the periods of 4.8 step 6, away from the yearly
    harmonics (and the monthly ones). Returns (nu, amplitude, amplitude/sigma)."""
    lo, hi = 1.0 / (SEARCH_P_D[1] * DAY), 1.0 / (SEARCH_P_D[0] * DAY)
    span = t.max() - t.min()
    nus = np.arange(lo, hi, 0.1 / span)
    keep = np.ones_like(nus, bool)
    for k in range(1, exclude_harm + 1):
        keep &= np.abs(nus / (k * nu_y) - 1) > SEARCH_GUARD
    if nu_m is not None:
        for k in range(1, n_month + 1):
            keep &= np.abs(nus / (k * nu_m) - 1) > SEARCH_GUARD
    nus = nus[keep]
    w = 1.0 / sigma ** 2
    best = (None, 0.0, 0.0)
    for chunk in np.array_split(nus, max(1, len(nus) // 2000)):
        ph = 2 * math.pi * np.outer(chunk, t - t.mean())
        c, s = np.cos(ph), np.sin(ph)
        cc = (c * c) @ w; ss = (s * s) @ w; cs = (c * s) @ w
        yc = c @ (w * res); ys = s @ (w * res)
        det = cc * ss - cs ** 2
        a = (ss * yc - cs * ys) / det; b = (cc * ys - cs * yc) / det
        amp = np.hypot(a, b)
        sig_amp = np.sqrt(0.5 * (ss + cc) / det)
        z = amp / sig_amp
        j = int(np.argmax(z))
        if z[j] > best[2]:
            best = (float(chunk[j]), float(amp[j]), float(z[j]))
    return best


# ---------------------------------------------------------------- the whole of 4.8
def _scaled_sigma(model, fit, sigma):
    """Scale each system's errors once so that its chi2/dof = 1 (dof shared in proportion)."""
    out = sigma.copy()
    m = fit["mask"]
    res = np.full(len(sigma), np.nan); res[m] = fit["res"]
    frac = fit["dof"] / m.sum()
    efac = {}
    for s in model.systems:
        k = m & (model.sysn == s)
        if k.sum() == 0:
            continue
        chi = np.sum((res[k] / sigma[k]) ** 2)
        efac[s] = float(math.sqrt(chi / max(1.0, frac * k.sum())))
        out[model.sysn == s] = sigma[model.sysn == s] * efac[s]
    return out, efac


def _pp(model, fit, nu_y, n_harm=None):
    g, A = model.yearly_curve(fit, nu_y, n_harm=n_harm)
    return float(A.max() - A.min()), g, A


def _pp_sigma(model, fit, nu_y, rng, n_harm=None):
    n_harm = model.n_harm if n_harm is None else n_harm
    idx = [i for i, nm in enumerate(fit["names"]) if nm[:2] in ("yc", "ys") and nm[2:].isdigit()]
    p0 = fit["p"]; cov = fit["cov"][np.ix_(idx, idx)]
    draws = rng.multivariate_normal(p0[idx], cov, size=N_DRAWS)
    vals = []
    for d in draws:
        p = p0.copy(); p[idx] = d
        g, A = model.yearly_curve(fit, nu_y, n_harm=n_harm, p=p)
        vals.append(A.max() - A.min())
    return float(np.std(vals, ddof=1))


def own_fit(model, sigma, nu_y0, nu_m0, mask=None, search=True, extra0=(), **kw):
    """Steps 5-6: frequencies refined, other periods searched, errors scaled, one clip."""
    nu_y, nu_m, extra = profile_freqs(model, sigma, nu_y0, nu_m0, list(extra0), mask=mask, free=[0, 1], **kw)
    found = []
    if search:
        for _ in range(SEARCH_MAX):
            fit = model.solve(nu_y, nu_m, extra, sigma, mask=mask, **kw)
            sc = math.sqrt(fit["chi2"] / max(1, fit["dof"]))
            m = fit["mask"]
            nu, amp, z = periodogram_peak(model.t[m], fit["res"], sigma[m] * sc, nu_y, nu_m=nu_m)
            if nu is None or z < SEARCH_NSIG:
                break
            extra = extra + [nu]
            nu_y, nu_m, extra = profile_freqs(model, sigma, nu_y, nu_m, extra, mask=mask,
                                              free=[0, 1, 1 + len(extra)], **kw)
            found.append({"period_d": 1 / extra[-1] / DAY, "amp_ms": amp * 1e3, "z": z})
    fit = model.solve(nu_y, nu_m, extra, sigma, mask=mask, **kw)
    return nu_y, nu_m, extra, fit, found


def run_s7(fetch, s2_statement, s2_P_d=None, leg_deg=LEG_DEG, leg_deg_b=LEG_DEG_B):
    """fetch(url, label, max_bytes) -> text. Returns the results dict of README 4.8."""
    rng = np.random.default_rng(20261224)
    toas = []
    for name in TIM_FILES:
        toas += parse_tim(fetch(BASE + f"tims/{name}.tim", f"IPTA DR2 J1730-2304 {name}.tim", 300_000), name)
    sites = parse_sites(fetch(OBS_URL, "tempo2 observatories.dat", 100_000),
                        fetch(ALIAS_URL, "tempo2 observatory aliases", 50_000))
    leap = parse_leap(fetch(LEAP_URL, "IERS Leap_Second.dat", 20_000))
    par = parse_par(fetch(PAR_URL, "IPTA DR2 J1730-2304 TDB par (search start only)", 100_000))
    if par["units"] != "TDB":
        raise ValueError("the search start needs a TDB par file")
    t, utc_mjd = tt_seconds(toas, leap)
    order = np.argsort(t)
    toas = [toas[i] for i in order]; t = t[order]; utc_mjd = utc_mjd[order]
    mjd_lo, mjd_hi = utc_mjd.min(), utc_mjd.max()
    import datetime
    d0 = datetime.date(1858, 11, 17)
    start = (d0 + datetime.timedelta(days=int(mjd_lo) - 2)).isoformat()
    stop = (d0 + datetime.timedelta(days=int(mjd_hi) + 3)).isoformat()
    earth = parse_horizons_vectors(fetch(HORIZONS_EARTH.format(start=start, stop=stop),
                                         "JPL Horizons: Earth from the solar-system barycentre (search start only)",
                                         2_000_000))
    rsite = site_vectors(toas, utc_mjd, sites)
    n0 = unit(par["ra"], par["dec"])
    sigma0 = np.array([x["err_us"] for x in toas]) * 1e-6

    # step 4: search start
    N, wrapped, offsets = search_numbering(t, utc_mjd, toas, rsite, par, earth)
    search = {"n_toas": len(toas), "wrapped_rms_turn": float(np.sqrt(np.mean(wrapped ** 2))),
              "wrapped_max_turn": float(np.abs(wrapped).max()), "systems": len(offsets)}

    # step 2-3, 5-6, all TOAs, to find the Sun's passage (step 1)
    model = Model(t, N, par["f0"], par["f1"], toas, rsite, n0, leg_deg=leg_deg)
    nu_y0 = 1.0 / ((s2_P_d or 365.25) * DAY)
    nu_m0 = _month_start(model, sigma0, nu_y0)
    nu_y, nu_m, extra, fit_all, _ = own_fit(model, sigma0, nu_y0, nu_m0, search=False)
    g, A = model.yearly_curve(fit_all, nu_y)
    t_far = model.tmid + g[int(np.argmax(A))]           # Earth farthest from the pulsar (pulses latest)
    P = 1.0 / nu_y
    dphase = ((t - t_far) / P + 0.5) % 1.0 - 0.5
    keep = np.abs(dphase * P) > SUN_GAP_D * DAY
    passage = {"day_of_year_tt": float(((t_far / DAY + MJD_REF - 51544.5) % 365.25)), "dropped": int((~keep).sum())}

    # steps 5-6 on the kept TOAs; scale once; clip once; refit
    nu_y, nu_m, extra, fit, found = own_fit(model, sigma0, nu_y, nu_m, mask=keep)
    sigma, efac = _scaled_sigma(model, fit, sigma0)
    nu_y, nu_m, extra, fit, found2 = own_fit(model, sigma, nu_y, nu_m, mask=keep, extra0=extra)
    found += found2
    r = np.full(len(t), np.nan); r[keep] = fit["res"] / sigma[keep]
    mad = 1.4826 * np.nanmedian(np.abs(r[keep] - np.nanmedian(r[keep])))
    clip = keep & (np.abs(r) > CLIP_NSIG * mad)
    clipped_fraction = float(clip.sum() / keep.sum())
    g0, A0 = model.yearly_curve(fit, nu_y)
    period = 1.0 / par["f0"]
    before_clip = {"n": int(keep.sum()), "rms_ms": float(np.sqrt(np.mean(fit["res"] ** 2)) * 1e3),
                   "max_abs_ms": float(np.abs(fit["res"]).max() * 1e3),
                   "max_abs_turn": float(np.abs(fit["res"]).max() / period),
                   "frac_beyond_quarter_turn": float(np.mean(np.abs(fit["res"]) > MAX_RESID_TURN * period)),
                   "PP_s": float(A0.max() - A0.min()), "P_Y_d": 1 / nu_y / DAY, "P_M_d": 1 / nu_m / DAY,
                   "other_periods": found, "efac": efac,
                   "residuals": {"mjd": (t[keep] / DAY + MJD_REF).tolist(), "ms": (fit["res"] * 1e3).tolist()}}
    if clipped_fraction > CLIP_MAX:
        return {"stopped": True, "why": f"clipped fraction {clipped_fraction:.4f} > {CLIP_MAX} (README 4.7 common rule)",
                "clipped_fraction": clipped_fraction, "search": search, "passage": passage,
                "before_clip": before_clip, "span_mjd": [float(mjd_lo), float(mjd_hi)], "period_s": period,
                "diagnostics": diagnostics(t, N, par, toas, rsite, n0, sigma0, keep, nu_y, nu_m)}
    use = keep & ~clip
    nu_y, nu_m, extra = profile_freqs(model, sigma, nu_y, nu_m, extra, mask=use, free=[0, 1])
    fit = model.solve(nu_y, nu_m, extra, sigma, mask=use)

    # step 5: uniqueness
    period = 1.0 / par["f0"]
    resid_turn_max = float(np.abs(fit["res"]).max() / period)
    tt = t[use]
    gaps = np.where(np.diff(tt) > GAP_D * DAY)[0]
    worst = math.inf
    yorig = model.y.copy()
    for gi in gaps:
        cut = tt[gi + 1]
        for sgn in (+1, -1):
            model.y = yorig - sgn * period * (t >= cut)
            d = model.solve(nu_y, nu_m, extra, sigma, mask=use)["chi2"] - fit["chi2"]
            worst = min(worst, d)
    model.y = yorig
    unique = {"max_resid_turn": resid_turn_max, "pass_i": resid_turn_max < MAX_RESID_TURN,
              "n_gaps": int(len(gaps)), "min_dchi2": float(worst), "pass_ii": bool(worst > GAP_DCHI2)}

    # step 7: the swing
    PP, g, A = _pp(model, fit, nu_y)
    sPP = _pp_sigma(model, fit, nu_y, rng)
    idx = {nm: i for i, nm in enumerate(fit["names"])}
    month_amp_s = sum(math.hypot(fit["p"][idx[f"mc{k}"]], fit["p"][idx[f"ms{k}"]]) for k in range(1, N_MONTH + 1))
    kep = kepler_test(model, fit, sigma, nu_y, nu_m, extra, use, g, A)

    # step 8: floors and simulation
    halves = []
    for half in (use & (t < model.tmid), use & (t >= model.tmid)):
        sub = Model(t, N, par["f0"], par["f1"], toas, rsite, n0, leg_deg=leg_deg)
        fh = sub.solve(nu_y, nu_m, extra, sigma, mask=half)
        # each half's yearly part at its own middle
        th = 0.5 * (t[half].min() + t[half].max())
        gh, Ah = sub.yearly_curve(fh, nu_y, t0=th)
        halves.append({"PP_s": float(Ah.max() - Ah.min()), "n": int(half.sum()),
                       "mjd_mid": float(th / DAY + MJD_REF)})
    floor_a = abs(halves[0]["PP_s"] - halves[1]["PP_s"])
    alt = []
    for kw in ({"n_harm": N_HARM_B}, {"leg_deg": leg_deg_b}, {"n_harm": N_HARM_B, "leg_deg": leg_deg_b}):
        fb = model.solve(nu_y, nu_m, extra, sigma, mask=use, **kw)
        alt.append(_pp(model, fb, nu_y, n_harm=kw.get("n_harm"))[0] - PP)
    floor_b = float(max(abs(x) for x in alt))
    half_w = 5 * sPP + floor_a + floor_b
    yfit = model.y.copy()
    model.y = yorig.copy()
    model.y[use] = (fit["X"] @ fit["p"]) + rng.normal(0.0, sigma[use])
    fs = model.solve(nu_y, nu_m, extra, sigma, mask=use)
    PP_sim = _pp(model, fs, nu_y)[0]
    model.y = yfit
    simulation = {"PP_s": PP_sim, "within_5sigma": abs(PP_sim - PP) < 5 * sPP}

    # step 10: reported with it
    da, dd = fit["p"][idx["da"]], fit["p"][idx["dd"]]
    lam, bet = _ecliptic(par["ra"], par["dec"])
    reported = {"P_Y_d": 1 / nu_y / DAY, "P_M_d": 1 / nu_m / DAY, "other_periods": found,
                "extra_periods_d": [1 / x / DAY for x in extra],
                "direction_from_daily_term_arcsec": {"d_alpha_cosdelta": da * 206264.806, "d_delta": dd * 206264.806},
                "catalogue_ecliptic_latitude_deg": math.degrees(bet), "catalogue_ecliptic_longitude_deg": math.degrees(lam),
                "efac": efac, "month_amp_ms": month_amp_s * 1e3, "kepler": kep,
                "s2_P_d": s2_P_d}
    certain7a = unique["pass_i"] and unique["pass_ii"] and clipped_fraction <= CLIP_MAX and simulation["within_5sigma"]
    st_a = {"PP_lo_s": math.floor((PP - half_w) * 1000) / 1000, "PP_hi_s": math.ceil((PP + half_w) * 1000) / 1000}
    dist = roemer_distance(st_a, s2_statement, month_amp_s)
    return {"stopped": False, "search": search, "passage": passage, "n_used": int(use.sum()),
            "clipped_fraction": clipped_fraction, "unique": unique, "PP_s": PP, "sigma_PP_s": sPP,
            "floor": {"a_halves_s": floor_a, "b_model_s": floor_b, "b_variants_s": alt}, "halves": halves,
            "simulation": simulation, "half_width_s": half_w, "statement_a": st_a, "certain_a": bool(certain7a),
            "chi2": fit["chi2"], "dof": fit["dof"], "rms_us": float(np.sqrt(np.mean(fit["res"] ** 2)) * 1e6),
            "yearly_curve": {"day": (g / DAY).tolist()[::100], "delay_s": A.tolist()[::100]},
            "residuals": {"mjd": (t[use] / DAY + MJD_REF).tolist(), "us": (fit["res"] * 1e6).tolist(),
                          "err_us": (sigma[use] * 1e6).tolist()},
            "reported": reported, "distance": dist, "span_mjd": [float(mjd_lo), float(mjd_hi)]}


DIAG_CONFIGS = [  # reported after the pre-registered fit stopped; not pre-registered, not ledger inputs
    {"leg_deg": 10}, {"leg_deg": 14}, {"leg_deg": 20}, {"leg_deg": 26},
    {"leg_deg": 20, "fit_daily": False}, {"leg_deg": 20, "fit_daily": False, "month_mod": 4},
    {"leg_deg": 20, "fit_daily": False, "month_mod": 4, "year_mod": 4}]


def diagnostics(t, N, par, toas, rsite, n0, sigma0, keep, nu_y, nu_m):
    """How the swing and the residuals depend on the model (post hoc, README 5.6)."""
    period = 1.0 / par["f0"]
    out = []
    for cfg in DIAG_CONFIGS:
        m = Model(t, N, par["f0"], par["f1"], toas, rsite, n0, **cfg)
        ny, nm, ex, fit, _ = own_fit(m, sigma0, nu_y, nu_m, mask=keep)
        sg, _ = _scaled_sigma(m, fit, sigma0)
        ny, nm, ex, fit, _ = own_fit(m, sg, ny, nm, mask=keep, extra0=ex)
        g, A = m.yearly_curve(fit, ny)
        r = fit["res"] / sg[keep]
        mad = 1.4826 * np.median(np.abs(r - np.median(r)))
        out.append({"config": cfg, "n_other_periods": len(ex), "rms_ms": float(np.sqrt(np.mean(fit["res"] ** 2)) * 1e3),
                    "max_abs_ms": float(np.abs(fit["res"]).max() * 1e3),
                    "max_abs_turn": float(np.abs(fit["res"]).max() / period),
                    "clipped_fraction": float(np.mean(np.abs(r) > CLIP_NSIG * mad)),
                    "PP_s": float(A.max() - A.min()), "P_Y_d": 1 / ny / DAY})
    pps = [x["PP_s"] for x in out]
    return {"configs": out, "PP_min_s": min(pps), "PP_max_s": max(pps), "period_ms": period * 1e3}


def _month_start(model, sigma, nu_y0):
    """Start value of the monthly period: the strongest residual peak between 25 and 30 d after a fit
    without the monthly term (data only)."""
    fit = model.solve(nu_y0, 1.0 / (27.0 * DAY), [], sigma, n_month=0)
    t = model.t
    nus = np.arange(1 / (30 * DAY), 1 / (25 * DAY), 0.05 / (t.max() - t.min()))
    best, bz = None, -1
    w = 1 / sigma ** 2
    for nu in nus:
        ph = 2 * math.pi * nu * (t - t.mean())
        X = np.column_stack([np.cos(ph), np.sin(ph)])
        A = X * np.sqrt(w)[:, None]
        sol, *_ = np.linalg.lstsq(A, fit["res"] * np.sqrt(w), rcond=None)
        z = float(np.hypot(*sol))
        if z > bz:
            best, bz = nu, z
    return best


def _ecliptic(ra, dec, eps_deg=23.439281):
    """Catalogue ecliptic coordinates (quoted obliquity, for the report only)."""
    e = math.radians(eps_deg)
    n = unit(ra, dec)
    y = n[1] * math.cos(e) + n[2] * math.sin(e)
    z = -n[1] * math.sin(e) + n[2] * math.cos(e)
    return math.atan2(y, n[0]) % (2 * math.pi), math.asin(z)


def kepler_test(model, fit, sigma, nu_y, nu_m, extra, use, g, A):
    """Step 7: the harmonics replaced by an ellipse swept at equal areas in equal times."""
    from scipy.optimize import least_squares
    idx = {nm: i for i, nm in enumerate(fit["names"])}
    keep_cols = [i for i, nm in enumerate(fit["names"]) if not (nm[:2] in ("yc", "ys"))]
    X = fit["X"][:, keep_cols]
    tt = model.t[use]; y = model.y[use]; w = 1 / sigma[use]
    span = model.hi - model.lo

    def yearly(q, t):
        amp, e, gg, gdot, M0 = q
        M = M0 + 2 * math.pi * nu_y * (t - model.tmid)
        E = M.copy()
        for _ in range(8):
            E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        gt = gg + gdot * (t - model.tmid) / span
        return -amp * ((np.cos(E) - e) * np.cos(gt) - math.sqrt(1 - e * e) * np.sin(E) * np.sin(gt))

    def resid(q):
        yr = yearly(q, tt)
        sol, *_ = np.linalg.lstsq(X * w[:, None], (y - yr) * w, rcond=None)
        return (y - yr - X @ sol) * w
    # start: amplitude half the swing, phase from the harmonic curve's minimum
    amp0 = 0.5 * (A.max() - A.min())
    best = None
    for e0 in (0.01, 0.03):
        for g0 in np.linspace(0, 2 * math.pi, 8, endpoint=False):
            for M00 in np.linspace(0, 2 * math.pi, 8, endpoint=False):
                q0 = [amp0, e0, g0, 0.0, M00]
                c = float(np.sum(resid(q0) ** 2))
                if best is None or c < best[0]:
                    best = (c, q0)
    r = least_squares(resid, best[1], bounds=([0, 0, -10, -1, -10], [2000, 0.5, 20, 1, 20]), x_scale="jac")
    q = r.x
    gk = model.tmid + g
    diff = yearly(q, gk) - np.interp(gk, model.tmid + g, A)
    diff -= diff.mean()
    J = r.jac
    try:
        cov = np.linalg.inv(J.T @ J) * (2 * r.cost / max(1, len(tt) - len(q)))
        se = np.sqrt(np.diag(cov))
    except np.linalg.LinAlgError:
        se = np.full(len(q), np.nan)
    return {"amp_s": float(q[0]), "e": float(q[1]), "sigma_e": float(se[1]), "g_rad": float(q[2]),
            "chi2": float(2 * r.cost), "chi2_harmonic": fit["chi2"],
            "max_diff_from_harmonic_km": float(np.abs(diff).max() * C_MS / 1000)}


def roemer_distance(st_a, s2_statement, month_amp_s):
    """Step 9, Mkm, from the rounded S7a thresholds and S2's rho_hi."""
    rho_hi = s2_statement["rho_hi"] + EPOCH_DRHO
    e_max = (math.sqrt(rho_hi) - 1) / (math.sqrt(rho_hi) + 1)
    cb = math.cos(math.radians(BETA_MAX_DEG))
    c_km = C_MS / 1000
    d_m = c_km * month_amp_s / cb
    margin = 2 * D_T_KM + D_S_KM + d_m
    lo = math.sqrt(1 - e_max ** 2) * c_km * (st_a["PP_lo_s"] - CLOCK_PP_S) / 2 - margin
    hi = c_km * (st_a["PP_hi_s"] + CLOCK_PP_S) / (2 * cb) + margin
    return {"rho_hi": rho_hi, "e_max": e_max, "cos_beta_min": cb, "d_M_km": d_m, "margin_km": margin,
            "lo_km": lo, "hi_km": hi,
            "statement": {"R_lo_mkm": math.floor(lo / 1e4) / 100, "R_hi_mkm": math.ceil(hi / 1e4) / 100},
            "width_contributions_km": {"e_max": (1 - math.sqrt(1 - e_max ** 2)) * c_km * st_a["PP_lo_s"] / 2,
                                       "beta": c_km * st_a["PP_hi_s"] / 2 * (1 / cb - 1),
                                       "template_2dT": 2 * D_T_KM, "sun_dS": D_S_KM, "month_dM": d_m,
                                       "clock": c_km * CLOCK_PP_S / 2,
                                       "PP_interval": c_km * (st_a["PP_hi_s"] - st_a["PP_lo_s"]) / 2}}
