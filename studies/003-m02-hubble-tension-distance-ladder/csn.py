"""R2-RE-SN (README section 2, addendum 2026-11-29, T-066): is the calibrator SNe's scatter about their Cepheid-only
distances the same per-SN scatter as the Hubble-flow (HF) SNe's? Reported and non-decisive.

On the NGC 4258-only system rows_a, with row sets s (77 calibrator SN rows), h (277 HF rows) and c (the rest, the
Cepheid side): mu_hat = G y_c (GLS on the c rows without the M0_B and 5 log H0 columns), r = y_s - A mu_hat,
Sigma = C_ss + A G C_cc G^T A^T (C_sc = 0, C_ch = 0, asserted). The stacked system u = (r, y_h) has the covariance
W = [[Sigma, C_sh], [C_hs, C_hh]] and two free intercepts. J(tau_s, tau_h) is -2 l_R of u under
W + diag(tau_s^2 Z_s Z_s^T, tau_h^2 Z_h Z_h^T) (Z_s: the 42 calibrator SN groups from the Table 6 identities; Z_h:
R2-RE-NU's HF groups). D = min_tau J(tau, tau) - min J(tau_s, tau_h) (the two-scale minimum includes the common one,
so D >= 0). Labels: not evaluable; not determinable (calibration | power, from mocks); D >= c "differ"; D < c
"consistent with a common SN-side scatter". Qualifier B: within-host (tau_W) against per-host (tau_H) scatter on the
calibrator rows conditioned on the HF contrasts.

Reproduction checks: R0 (the propagated covariance, deterministic), R1 (R2-RE's REML grid from the conditional
host-grouped REML), R2 (R2-RE-NU's Stage-1 grid from J(0, tau_h)), R3 (the residual code against M K_C eps).

The mocks are computed before the data's J and read no y. run.py passes its own functions in (`fns`); this module
does not import run (AGENTS.md section 2).
"""
import itertools
import math
import time

import numpy as np
from scipy import linalg, optimize

import nu
import shape

PREREGISTERED = {
    "csn_tau_ref": 0.0766988, "csn_tau_hf_ref": 0.0142024,
    "csn_d_crit": 4.0, "csn_fp_switch": 0.10, "csn_mock_excl_max": 0.05, "csn_grid_max": 0.30,
    "csn_grid_step": 0.01, "csn_m0b_tol": 0.005, "csn_m0b_margin": 0.005,
    "csn_n_mocks": 200, "csn_null_taus": [0.03, 0.05], "csn_null_max_frac": 0.25, "csn_power_min_frac": 0.5,
    "csn_b_calib_max_frac": 0.25,
    "csn_mock_seeds": {"eps": 1_300_000, "cal": 1_310_000, "hf": 1_320_000, "host": 1_330_000, "full": 1_340_000},
}
RUN_SWITCHES = ("csn_check", "csn_only", "csn_rerun_reason")     # not part of the fixed-value comparison
N_CAL_EXPECTED, N_HF_EXPECTED, N_ROWS_A_EXPECTED, N_SN_EXPECTED = 77, 277, 3489, 42
N_HF_GROUPS_EXPECTED = 242           # R2-RE-NU's main grouping (recorded)
HF_GROUP_CORR = 0.3                 # R2-RE-NU's main grouping
R0_RTOL = 1e-10
R3_ATOL = 1e-10
REPRO_GRID = (0.50, 0.01)           # R1/R2: the recorded grids (51 values, tau = 0, ..., 0.50)
BOUND_TOL = 1e-3
INJECTIONS = ("N3", "N5", "P", "H")
CLOCK = time.perf_counter

LBL_NOT_EVAL = "not evaluable ({})"
LBL_METHOD = "not determinable by this method ({})"
LBL_DIFFER = "calibrator and Hubble-flow SN scatter differ"
LBL_COMMON = "consistent with a common SN-side scatter"
B1 = "within-host SN excess"
B2 = "no within-host SN excess of R2-RE's size"
B3 = "not identifiable"
B_CALIB = "not identifiable (calibration)"
B_CALIB_EXCL = "not identifiable (calibration: mock exclusions)"


def json_like(o):
    return nu.json_like(o)


def preregistered_problems(P):
    """The csn_* PARAMS (other than the run-control switches) that differ from the fixed values."""
    return [k for k, v in PREREGISTERED.items() if json_like(P.get(k)) != json_like(v)]


def settings_of(P):
    return {k: P[k] for k in PREREGISTERED}


# ---------------------------------------------------------------- grouping by the Table 6 identities (S2)
def set_partitions(items, k):
    """Every partition of the list `items` into exactly k non-empty blocks (blocks keep the items' order)."""
    items = list(items)
    if k == 1:
        yield [items]
        return
    if len(items) == k:
        yield [[x] for x in items]
        return
    if len(items) < k:
        return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest, k - 1):            # `first` alone
        yield [[first]] + p
    for p in set_partitions(rest, k):                # `first` joins one block of a k-partition of the rest
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]


def match_cost(means, mbs):
    """The smallest maximum |mean - m0_B| over one-to-one assignments of the group means to the Table 6 values."""
    means, mbs = list(means), list(mbs)
    return min(max(abs(m - mbs[j]) for m, j in zip(means, perm)) for perm in itertools.permutations(range(len(mbs))))


def corr_sum(blocks, C):
    """Sum over the within-group pairs of the correlation in C (a cross-check only)."""
    tot = 0.0
    for b in blocks:
        for i, j in itertools.combinations(b, 2):
            tot += C[i, j] / math.sqrt(C[i, i] * C[j, j])
    return float(tot)


def table6_groups(host_rows, host_names, table6_mb, y, C, tol, margin):
    """The calibrator SN groups: a single-SN host is one group with all its rows; a host with k > 1 SNe is split into
    the partition of its rows into exactly k groups whose group means of y best match Table 6 (smallest maximum
    difference after the optimal assignment), required <= tol, with the next-best partition worse than `margin`
    (a host with only one possible partition needs only the tol match). Returns (groups, per_host, problem)."""
    groups, per_host, problems = [], [], []
    for rows, name in zip(host_rows, host_names):
        rows = [int(r) for r in rows]
        mbs = list(table6_mb[name])
        k = len(mbs)
        rec = {"host": name, "n_rows": len(rows), "n_sn_table6": k}
        if len(rows) < k:
            problems.append(f"{name}: {len(rows)} rows cannot form {k} groups")
            per_host.append(rec)
            continue
        if k == 1:
            groups.append(np.array(rows))
            rec.update({"n_groups": 1, "match": abs(float(np.mean(y[rows])) - mbs[0])})
            per_host.append(rec)
            continue
        cands = []
        for blocks in set_partitions(rows, k):
            means = [float(np.mean(y[b])) for b in blocks]
            cands.append((match_cost(means, mbs), blocks))
        if not cands:
            problems.append(f"{name}: {len(rows)} rows cannot form {k} groups")
            per_host.append(rec)
            continue
        cands.sort(key=lambda t: t[0])
        best, blocks = cands[0]
        nxt = cands[1][0] if len(cands) > 1 else None
        rec.update({"n_groups": k, "n_partitions": len(cands), "match": best, "next_best": nxt,
                    "blocks": [[int(r) for r in b] for b in blocks], "corr_sum": corr_sum(blocks, C)})
        if best > tol:
            problems.append(f"{name}: best Table 6 match {best:.4f} > {tol}")
        elif nxt is not None and not nxt > margin:
            problems.append(f"{name}: next-best partition {nxt:.4f} not worse than {margin}")
        per_host.append(rec)
        groups.extend(np.array(sorted(b)) for b in blocks)
    groups.sort(key=lambda g: int(g[0]))
    n = len(groups)
    if not problems and n != sum(len(table6_mb[h]) for h in host_names):
        problems.append(f"{n} groups against {sum(len(table6_mb[h]) for h in host_names)} Table 6 SNe")
    return groups, per_host, ("grouping: " + "; ".join(problems)) if problems else None


# ---------------------------------------------------------------- REML on a small dense system
def reml_dense(u, X, V):
    """-2 l_R (up to a constant) of u ~ N(X b, V) with b free."""
    cf = linalg.cho_factor(V, lower=True)
    logdet_v = 2.0 * float(np.sum(np.log(np.diag(cf[0]))))
    vix = linalg.cho_solve(cf, X)
    viu = linalg.cho_solve(cf, u)
    F = X.T @ vix
    F = 0.5 * (F + F.T)
    cfF = linalg.cho_factor(F, lower=True)
    logdet_f = 2.0 * float(np.sum(np.log(np.diag(cfF[0]))))
    b = linalg.cho_solve(cfF, X.T @ viu)
    r = u - X @ b
    return logdet_v + logdet_f + float(r @ linalg.cho_solve(cf, r))


def design(n, groups_pos):
    Z = np.zeros((n, len(groups_pos)))
    for g, p in enumerate(groups_pos):
        Z[np.asarray(p), g] = 1.0
    return Z


class Stack:
    """The stacked system (r, y_h): W, the designs and J(tau_s, tau_h)."""

    def __init__(self, Sigma, C_sh, C_hh, Zs, Zh):
        self.ns, self.nh = Sigma.shape[0], C_hh.shape[0]
        self.W = np.block([[Sigma, C_sh], [C_sh.T, C_hh]])
        self.W = 0.5 * (self.W + self.W.T)
        self.ZZs = Zs @ Zs.T
        self.ZZh = Zh @ Zh.T
        X = np.zeros((self.ns + self.nh, 2))
        X[:self.ns, 0] = 1.0
        X[self.ns:, 1] = 1.0
        self.X = X

    def V(self, ts, th, W=None):
        V = (self.W if W is None else W).copy()
        if ts > 0:
            V[:self.ns, :self.ns] += ts * ts * self.ZZs
        if th > 0:
            V[self.ns:, self.ns:] += th * th * self.ZZh
        return V

    def J(self, u, ts, th, W=None):
        return reml_dense(u, self.X, self.V(ts, th, W))


def grid_of(tmax, step):
    return np.round(np.arange(0.0, tmax + step / 2, step), 10)


def minimise_d(f2, tmax, step):
    """D = min_tau f2(tau, tau) - min_{ts, th} f2(ts, th): grid, then bounded refinement from the grid minimum
    (refined value used if better; the grid minimum otherwise, also on a refinement failure). The two-scale minimum
    is the smallest of the 2D refined value, the 2D grid value and the common minimum, so D >= 0."""
    g = grid_of(tmax, step)
    vals2 = np.array([[f2(a, b) for b in g] for a in g])
    i, j = np.unravel_index(int(np.argmin(vals2)), vals2.shape)
    best2 = (float(vals2[i, j]), float(g[i]), float(g[j]))
    refined2, err2 = False, None
    try:
        r = optimize.minimize(lambda x: f2(float(x[0]), float(x[1])), x0=[g[i], g[j]], method="L-BFGS-B",
                              bounds=[(0.0, tmax), (0.0, tmax)])
        if r.success and r.fun < best2[0]:
            best2, refined2 = (float(r.fun), float(r.x[0]), float(r.x[1])), True
        elif not r.success:
            err2 = f"not converged: {r.message}"
    except np.linalg.LinAlgError as e:
        err2 = f"{type(e).__name__}: {e}"
    vals1 = np.array([vals2[k, k] for k in range(len(g))])
    k = int(np.argmin(vals1))
    best1 = (float(vals1[k]), float(g[k]))
    refined1, err1 = False, None
    lo, hi = g[max(k - 1, 0)], g[min(k + 1, len(g) - 1)]
    try:
        r = optimize.minimize_scalar(lambda t: f2(t, t), bounds=(lo, hi), method="bounded",
                                     options={"xatol": 1e-5})
        if r.success and r.fun < best1[0]:
            best1, refined1 = (float(r.fun), float(r.x)), True
        elif not r.success:
            err1 = f"not converged: {r.message}"
    except np.linalg.LinAlgError as e:
        err1 = f"{type(e).__name__}: {e}"
    # best2 holds the better of the 2D refined and the 2D grid value; the common minimum is a two-scale point too
    if best1[0] < best2[0]:
        two, two_at = best1[0], (best1[1], best1[1])
    else:
        two, two_at = best2[0], (best2[1], best2[2])
    D = max(best1[0] - two, 0.0)
    at = [two_at[0], two_at[1], best1[1]]
    return {"D": D, "tau_s": two_at[0], "tau_h": two_at[1], "tau_common": best1[1],
            "m2l_two": two, "m2l_common": best1[0], "refined_2d": refined2, "refine_error_2d": err2,
            "refined_1d": refined1, "refine_error_1d": err1,
            "bound": bool(any(t >= tmax - BOUND_TOL for t in at)),
            "profile_s": [float(v) for v in vals2.min(axis=1)], "profile_h": [float(v) for v in vals2.min(axis=0)],
            "grid": [float(t) for t in g]}


# ---------------------------------------------------------------- conditioning on the HF contrasts
def contrast_basis(n):
    """K (n x n-1): an orthonormal basis of the vectors orthogonal to 1."""
    Q, _ = np.linalg.qr(np.column_stack([np.ones(n), np.eye(n)[:, :n - 1]]))
    return Q[:, 1:]


def conditional(r, y_h, Sigma, C_sh, C_hh_eff, K):
    """r~ = r - C_sh K (K^T C_hh K)^-1 K^T y_h and Sigma_cond = Sigma - C_sh K (K^T C_hh K)^-1 K^T C_hs."""
    T = K.T @ C_hh_eff @ K
    cf = linalg.cho_factor(0.5 * (T + T.T), lower=True)
    B = C_sh @ K
    Sc = Sigma - B @ linalg.cho_solve(cf, B.T)
    rt = None if r is None else r - B @ linalg.cho_solve(cf, K.T @ y_h)
    return rt, 0.5 * (Sc + Sc.T)


def b_maps(Sigma, C_sh, C_hh_eff, K):
    """The linear map (77 x 354) taking the stacked u = (r, y_h) to r~ (mocks), and Sigma_cond."""
    T = K.T @ C_hh_eff @ K
    cf = linalg.cho_factor(0.5 * (T + T.T), lower=True)
    B = C_sh @ K
    Sc = Sigma - B @ linalg.cho_solve(cf, B.T)
    Rh = -B @ linalg.cho_solve(cf, K.T)
    return np.hstack([np.eye(Sigma.shape[0]), Rh]), 0.5 * (Sc + Sc.T)


# ---------------------------------------------------------------- qualifier B
def b_profile(rt, Sc, ZH, Zs, tmax, step, tau_ref):
    """The (tau_H, tau_W) REML grid on the conditioned calibrator rows, the profile of tau_W and its value."""
    g = grid_of(tmax, step)
    X = np.ones((len(rt), 1))
    HH, SS = ZH @ ZH.T, Zs @ Zs.T
    vals = np.array([[reml_dense(rt, X, Sc + a * a * HH + b * b * SS) for b in g] for a in g])
    p = vals.min(axis=0)                       # over tau_H, for each tau_W
    k = int(np.argmin(p))
    pmin = float(p[k])

    def cross(direction):
        idx = range(k - 1, -1, -1) if direction < 0 else range(k + 1, len(g))
        prev = k
        for i in idx:
            if p[i] - pmin >= 1.0:
                a, b = p[prev] - pmin - 1.0, p[i] - pmin - 1.0
                return float(g[prev] + (g[i] - g[prev]) * (0 - a) / (b - a))
            prev = i
        return 0.0 if direction < 0 else "> %.2f" % tmax

    lo = 0.0 if p[0] - pmin <= 1.0 else cross(-1)
    hi = cross(+1)
    ia, ib = np.unravel_index(int(np.argmin(vals)), vals.shape)
    if isinstance(lo, float) and lo > 0:
        val = B1
    elif lo == 0.0 and isinstance(hi, float) and hi < tau_ref:
        val = B2
    else:
        val = B3
    return {"value": val, "tau_W_hat": float(g[k]), "interval_68": [lo, hi], "tau_H_at_min": float(g[ia]),
            "tau_W_at_min": float(g[ib]), "at_grid_edge": bool(g[k] >= tmax - 1e-9 or g[ia] >= tmax - 1e-9),
            "profile_W": [float(v) for v in p]}


# ---------------------------------------------------------------- the mocks and the rules
def mock_draws(seeds, s, n_u, n_cal_g, n_hf_g, n_host):
    eps = np.random.default_rng(seeds["eps"] + s).standard_normal(n_u)
    bc = np.random.default_rng(seeds["cal"] + s).standard_normal(n_cal_g)
    bh = np.random.default_rng(seeds["hf"] + s).standard_normal(n_hf_g)
    bo = np.random.default_rng(seeds["host"] + s).standard_normal(n_host)
    return eps, bc, bh, bo


def mock_u(inj, KW, ns, Zs, Zh, ZH, draws, P):
    eps, bc, bh, bo = draws
    u = KW @ eps
    a, b = P["csn_null_taus"]
    if inj == "N3":
        u[:ns] += a * (Zs @ bc)
        u[ns:] += a * (Zh @ bh)
    elif inj == "N5":
        u[:ns] += b * (Zs @ bc)
        u[ns:] += b * (Zh @ bh)
    elif inj == "P":
        u[:ns] += P["csn_tau_ref"] * (Zs @ bc)
        u[ns:] += P["csn_tau_hf_ref"] * (Zh @ bh)
    elif inj == "H":
        u[:ns] += P["csn_tau_ref"] * (ZH @ bo)
        u[ns:] += P["csn_tau_hf_ref"] * (Zh @ bh)
    else:
        raise ValueError(inj)
    return u


def critical_value(D_by_inj, P):
    """c = 4 unless the larger false-positive fraction (D >= 4 under N3 and N5) exceeds csn_fp_switch (but not
    csn_null_max_frac): then the larger mock 95th percentile of D (numpy.quantile, default linear method)."""
    d0 = P["csn_d_crit"]
    fr = [float(np.mean(np.asarray(D_by_inj[k]) >= d0)) if len(D_by_inj[k]) else 0.0 for k in ("N3", "N5")]
    if P["csn_fp_switch"] < max(fr) <= P["csn_null_max_frac"]:
        c = max(float(np.quantile(np.asarray(D_by_inj[k]), 0.95)) for k in ("N3", "N5"))
        return c, "mock 95th percentile", fr
    return float(d0), "4", fr


def known_answer(mres, P):
    """The pass rule on the mock results {inj: [{"D", "bound", "B"}, ...]}. Returns (outcome or None, c, report)."""
    n = P["csn_n_mocks"]
    rep, incl = {}, {}
    for inj in INJECTIONS:
        rows = mres.get(inj, [])
        exc = sum(1 for m in rows if m["bound"])
        incl[inj] = [m for m in rows if not m["bound"]]
        rep[inj] = {"n": len(rows), "excluded": exc, "excluded_frac": exc / n if n else 0.0}
    D = {k: [m["D"] for m in v] for k, v in incl.items()}
    c, c_rule, fr4 = critical_value(D, P)
    for inj in INJECTIONS:
        d = np.asarray(D[inj])
        rep[inj].update({"frac_D_ge_4": float(np.mean(d >= P["csn_d_crit"])) if d.size else None,
                         "frac_D_ge_c": float(np.mean(d >= c)) if d.size else None,
                         "D_quantiles_5_50_95": [float(v) for v in np.quantile(d, [0.05, 0.5, 0.95])] if d.size else None})
        for key in ("tau_s", "tau_h", "tau_common"):
            t = np.asarray([m[key] for m in incl[inj]])
            rep[inj][f"{key}_quantiles_5_50_95"] = [float(v) for v in np.quantile(t, [0.05, 0.5, 0.95])] if t.size else None
    fp = max(float(np.mean(np.asarray(D[k]) >= c)) if len(D[k]) else 0.0 for k in ("N3", "N5"))
    outcome = None
    if max(rep["N3"]["excluded_frac"], rep["N5"]["excluded_frac"]) > P["csn_mock_excl_max"]:
        outcome = LBL_METHOD.format("calibration: mock exclusions")
    elif max(fr4) > P["csn_null_max_frac"]:
        outcome = LBL_METHOD.format("calibration")
    elif rep["P"]["excluded_frac"] > P["csn_mock_excl_max"]:
        outcome = LBL_METHOD.format("power: mock exclusions")
    elif not (rep["P"]["frac_D_ge_c"] is not None and rep["P"]["frac_D_ge_c"] >= P["csn_power_min_frac"]):
        outcome = LBL_METHOD.format("power")
    b_override = None
    if rep["H"]["excluded_frac"] > P["csn_mock_excl_max"]:
        b_override = B_CALIB_EXCL
    else:
        hb = [m["B"] for m in incl["H"] if m.get("B") is not None]
        frac_b1 = float(np.mean([b == B1 for b in hb])) if hb else 0.0
        rep["H"]["frac_B1"] = frac_b1
        if frac_b1 > P["csn_b_calib_max_frac"]:
            b_override = B_CALIB
    for inj in ("P", "H"):
        bs = [m["B"] for m in incl[inj] if m.get("B") is not None]
        rep[inj]["B_counts"] = {v: sum(1 for b in bs if b == v) for v in (B1, B2, B3)}
    return outcome, {"c": c, "c_rule": c_rule, "false_positive_rate": fp, "frac_D_ge_4_null": fr4,
                     "b_override": b_override, "injections": rep}


def label_of(problem, bound, outcome, D, c):
    if problem:
        return LBL_NOT_EVAL.format(problem)
    if bound:
        return LBL_NOT_EVAL.format("bound")
    if outcome:
        return outcome
    return LBL_DIFFER if D >= c else LBL_COMMON


# ---------------------------------------------------------------- the block
class Unevaluable(Exception):
    """A label-1 reason found after the structural checks (positive definiteness, rank)."""


def pd(where, fn, *args, **kw):
    """Call fn; a LinAlgError (a failed Cholesky factorisation) becomes the label-1 reason
    "positive definiteness: <where>"."""
    try:
        return fn(*args, **kw)
    except np.linalg.LinAlgError as e:
        raise Unevaluable(f"positive definiteness: {where}") from e


def build(L, y, C, rows_a, cls, nz, NH, C_MB, C_H0):
    """Row sets, the Cepheid-only GLS, r, Sigma and the structural checks. Returns (b, problems); b is None when a
    structure or rank check fails (nothing is factorised then). Raises Unevaluable on a failed factorisation."""
    rows_a = np.asarray(rows_a)
    in_a = np.zeros(len(y), bool)
    in_a[rows_a] = True
    s = np.flatnonzero(cls["calib"] & in_a)
    h = np.flatnonzero(cls["hflow"] & in_a)
    c = np.flatnonzero(in_a & ~cls["calib"] & ~cls["hflow"])
    probs = []
    if (len(s), len(h), len(rows_a)) != (N_CAL_EXPECTED, N_HF_EXPECTED, N_ROWS_A_EXPECTED):
        probs.append(f"row classes: {len(s)} calibrator, {len(h)} Hubble-flow, {len(rows_a)} rows_a")
    if np.any(C[np.ix_(s, c)] != 0.0) or np.any(C[np.ix_(c, h)] != 0.0):
        probs.append("structure: C_sc or C_ch is not zero")
    if np.any(nz[np.ix_(h, np.setdiff1d(np.arange(L.shape[1]), [C_MB, C_H0]))]):
        probs.append("structure: a Hubble-flow row has a column other than M0_B and 5 log H0")
    cols = [k for k in range(L.shape[1]) if k not in (C_MB, C_H0) and np.any(nz[c, k])]
    if np.any(nz[np.ix_(c, [C_MB, C_H0])]):
        probs.append("structure: a Cepheid-side row has M0_B or 5 log H0")
    ceph = cls["ceph"]
    if any(not np.any(nz[:, j] & ceph & in_a) for j in range(NH)):          # coverage by Cepheid rows only
        probs.append("rank: a host has no Cepheid row")
    s_other = np.setdiff1d(np.arange(L.shape[1]), list(range(NH)) + [C_MB])
    if np.any(nz[np.ix_(s, s_other)]):
        probs.append("structure: a calibrator row has a column other than M0_B and its host")
    if probs:
        return None, probs
    Xc = L[np.ix_(c, cols)]
    Ccc = C[np.ix_(c, c)]
    Kc = pd("C on the Cepheid side", linalg.cholesky, Ccc, lower=True)
    Wc = linalg.solve_triangular(Kc, Xc, lower=True)
    sv = np.linalg.svd(Wc, compute_uv=False)
    if not sv.min() > 1e-8 * sv.max():
        return None, [f"rank: the Cepheid-side design is rank deficient (singular value ratio {sv.min() / sv.max():.1e})"]
    F = Wc.T @ Wc
    cfF = pd("the Cepheid-side normal matrix", linalg.cho_factor, 0.5 * (F + F.T), lower=True)
    CiXc = linalg.cho_solve((Kc, True), Xc)
    G = linalg.cho_solve(cfF, CiXc.T)                    # p x n_c
    A = L[np.ix_(s, cols)]
    mu = G @ y[c]
    r = y[s] - A @ mu
    Css = C[np.ix_(s, s)]
    Sigma = Css + A @ G @ Ccc @ G.T @ A.T
    Sigma = 0.5 * (Sigma + Sigma.T)
    b = {"s": s, "h": h, "c": c, "cols": cols, "G": G, "A": A, "mu": mu, "r": r, "Sigma": Sigma, "Css": Css,
         "C_sh": C[np.ix_(s, h)], "C_hh": C[np.ix_(h, h)], "y_h": y[h], "sv_ratio": float(sv.min() / sv.max())}
    return b, []


def r0_check(b, C, rows_a):
    """||M C_aa M^T - Sigma|| <= 1e-10 ||Sigma|| with M = S_s - A G S_c on rows_a (Frobenius)."""
    rows_a = np.asarray(rows_a)
    pos = {int(r): k for k, r in enumerate(rows_a)}
    M = np.zeros((len(b["s"]), len(rows_a)))
    for i, r in enumerate(b["s"]):
        M[i, pos[int(r)]] = 1.0
    M[:, [pos[int(r)] for r in b["c"]]] -= b["A"] @ b["G"]
    Caa = C[np.ix_(rows_a, rows_a)]
    diff = float(np.linalg.norm(M @ Caa @ M.T - b["Sigma"]))
    ref = float(np.linalg.norm(b["Sigma"]))
    return {"rel_diff": diff / ref, "ok": bool(diff <= R0_RTOL * ref)}, M, Caa


def r3_check(b, M, Caa, seed, y_template, rows_a, residual_fn):
    """Three full-system null mocks y = K_C eps through the residual code against M K_C eps (code consistency)."""
    K = pd("C on rows_a (R3)", linalg.cholesky, Caa, lower=True)
    out = []
    for i in range(3):
        eps = np.random.default_rng(seed + i).standard_normal(len(rows_a))
        ya = K @ eps
        yy = np.array(y_template, float)
        yy[np.asarray(rows_a)] = ya
        r = residual_fn(yy)
        out.append(float(np.max(np.abs(r - M @ ya))))
    return {"max_abs_diff": max(out), "ok": bool(max(out) <= R3_ATOL)}


def grid_repro(f, recorded, tau_ref_recorded, fns, recorded_taus=None):
    """f on the recorded grid (0, ..., 0.50): f(tau_i) - f(0) against recorded_i - recorded_0, and tau_hat. The
    recorded grid must have 51 values (and, when given, its tau values must equal grid_of(0.5, 0.01))."""
    g = grid_of(*REPRO_GRID)
    rec = np.asarray(recorded, float)
    if rec.shape != g.shape or (recorded_taus is not None and not np.allclose(recorded_taus, g, atol=1e-12, rtol=0)):
        return {"ok": False, "max_grid_dev": None, "problem": "recorded grid is not tau = 0, 0.01, ..., 0.50"}
    vals = np.array([f(t) for t in g])
    dev = float(np.max(np.abs((vals - vals[0]) - (rec - rec[0]))))
    est = fns["reml_tau"](f, REPRO_GRID[0], REPRO_GRID[1], interval=False)
    ok = bool(dev <= shape.GRID_ATOL and abs(est["tau_hat"] - tau_ref_recorded) <= shape.TAU_OBS_ATOL)
    return {"max_grid_dev": dev, "tau_hat": est["tau_hat"], "tau_recorded": tau_ref_recorded, "ok": ok}


def _not_evaluable(out, problem, t0):
    out["checks"]["problem"] = problem
    out.update({"label": label_of(problem, False, None, 0.0, 4.0), "status": "not evaluable",
                "seconds": CLOCK() - t0})
    return out


def run(L, y, C, rows_a, cls, nz, col_host, table6_mb, P, fns, log, rec_r2re, rec_nu, consts):
    """The R2-RE-SN block (one stage). rec_r2re: R2-RE's recorded REML record ({"grid", "grid_m2l"}); rec_nu:
    R2-RE-NU's Stage-1 record (grid_m2l, tau_hat); consts: NH, C_MB, C_H0. fns: reml_tau, fit, and optionally
    save_partial (called with the record once the mocks are done, before the data's J)."""
    t0 = CLOCK()
    out = {"stage": "full", "settings": json_like(settings_of(P)), "checks": {}}
    try:
        return _run(L, y, C, rows_a, cls, nz, col_host, table6_mb, P, fns, log, rec_r2re, rec_nu, consts, out, t0)
    except Unevaluable as e:
        log(f"R2-RE-SN: not evaluable ({e})")
        return _not_evaluable(out, str(e), t0)


def _run(L, y, C, rows_a, cls, nz, col_host, table6_mb, P, fns, log, rec_r2re, rec_nu, consts, out, t0):
    NH, C_MB, C_H0 = consts["NH"], consts["C_MB"], consts["C_H0"]
    tmax, step = P["csn_grid_max"], P["csn_grid_step"]
    b, probs = build(L, y, C, rows_a, cls, nz, NH, C_MB, C_H0)
    out["checks"]["structure"] = {"problems": list(probs), "sv_ratio": None if b is None else b["sv_ratio"]}
    if b is None:
        log(f"R2-RE-SN: not evaluable ({probs[0]})")
        return _not_evaluable(out, probs[0], t0)
    out["checks"]["structure"].update({"n_cal": len(b["s"]), "n_hf": len(b["h"]), "n_ceph_side": len(b["c"])})
    problem = None
    # grouping (Table 6 identities) and the HF groups
    host_rows = [np.flatnonzero(cls["calib"] & nz[:, j]) for j in range(NH)]
    groups, per_host, gprob = table6_groups(host_rows, col_host, table6_mb, y, C, P["csn_m0b_tol"],
                                            P["csn_m0b_margin"])
    hf_groups = nu.hf_groups(C, b["h"], HF_GROUP_CORR)
    if gprob is None and len(groups) != N_SN_EXPECTED:
        gprob = f"grouping: {len(groups)} calibrator SN groups, expected {N_SN_EXPECTED}"
    if gprob is None and len(hf_groups) != N_HF_GROUPS_EXPECTED:
        gprob = f"grouping: {len(hf_groups)} Hubble-flow groups, expected {N_HF_GROUPS_EXPECTED} (R2-RE-NU)"
    out["checks"]["grouping"] = {"n_groups": len(groups), "n_hf_groups": len(hf_groups),
                                 "multi_sn_hosts": [h for h in per_host if h["n_sn_table6"] > 1], "problem": gprob}
    problem = problem or gprob
    pos_s = {int(r): k for k, r in enumerate(b["s"])}
    pos_h = {int(r): k for k, r in enumerate(b["h"])}
    Zs = design(len(b["s"]), [[pos_s[int(r)] for r in g] for g in groups])
    ZH = design(len(b["s"]), [[pos_s[int(r)] for r in hr] for hr in host_rows])
    Zh = design(len(b["h"]), [[pos_h[int(r)] for r in g] for g in hf_groups])
    # R0
    r0, M, Caa = r0_check(b, C, rows_a)
    out["checks"]["R0"] = r0
    if not r0["ok"]:
        problem = problem or "reproduction: R0 propagated covariance"
    # R3 (code consistency)
    def residual_fn(yy):
        return yy[b["s"]] - b["A"] @ (b["G"] @ yy[b["c"]])
    r3 = r3_check(b, M, Caa, P["csn_mock_seeds"]["full"], y, rows_a, residual_fn)
    out["checks"]["R3"] = r3
    if not r3["ok"]:
        problem = problem or "reproduction: R3 residual code"
    K = contrast_basis(len(b["h"]))
    # R1: R2-RE from the conditional host-grouped REML (tau_h = 0)
    rt0, Sc0 = pd("K^T C_hh K (R1)", conditional, b["r"], b["y_h"], b["Sigma"], b["C_sh"], b["C_hh"], K)
    one = np.ones((len(b["s"]), 1))
    HH = ZH @ ZH.T
    r1 = pd("the conditional calibrator covariance (R1)", grid_repro,
            lambda t: reml_dense(rt0, one, Sc0 + t * t * HH), rec_r2re["grid_m2l"], shape.RECORDED_TAU_OBS, fns,
            recorded_taus=rec_r2re.get("grid"))
    out["checks"]["R1"] = r1
    if not r1["ok"]:
        problem = problem or "reproduction: R1 (R2-RE)"
    st = Stack(b["Sigma"], b["C_sh"], b["C_hh"], Zs, Zh)
    u = np.concatenate([b["r"], b["y_h"]])
    # R2-RE-NU's Stage-1 record holds no tau grid; its grid is nu.TAU_MAX / nu.TAU_STEP (0.5, 0.01), checked here,
    # and the recorded grid's length (51) is checked in grid_repro
    if (nu.TAU_MAX, nu.TAU_STEP) != REPRO_GRID:
        raise RuntimeError(f"R2-RE-NU's tau grid {(nu.TAU_MAX, nu.TAU_STEP)} differs from {REPRO_GRID}")
    r2 = pd("W (R2)", grid_repro, lambda t: st.J(u, 0.0, t), rec_nu["grid_m2l"], float(rec_nu["tau_hat"]), fns,
            recorded_taus=list(grid_of(nu.TAU_MAX, nu.TAU_STEP)))
    out["checks"]["R2"] = r2
    if not r2["ok"]:
        problem = problem or "reproduction: R2 (R2-RE-NU)"
    out["checks"]["problem"] = problem
    fmt = lambda v: "n/a" if v is None else f"{v:.1e}"
    log(f"R2-RE-SN checks: {problem or 'all passed'} (R0 {r0['rel_diff']:.1e}, R1 dev {fmt(r1['max_grid_dev'])}, "
        f"R2 dev {fmt(r2['max_grid_dev'])}, groups {len(groups)}, HF groups {len(hf_groups)})")
    if problem:
        return _not_evaluable(out, problem, t0)
    # known-answer mocks (no y read), written to the record before the data's J
    KW = pd("W (mocks)", linalg.cholesky, st.W, lower=True)
    Bmap, Scb = pd("K^T C_hh K at tau_h ref", b_maps, b["Sigma"], b["C_sh"],
                   b["C_hh"] + P["csn_tau_hf_ref"] ** 2 * (Zh @ Zh.T), K)
    mres = {k: [] for k in INJECTIONS}
    for s_ in range(P["csn_n_mocks"]):
        draws = mock_draws(P["csn_mock_seeds"], s_, st.ns + st.nh, Zs.shape[1], Zh.shape[1], ZH.shape[1])
        for inj in INJECTIONS:
            us = mock_u(inj, KW, st.ns, Zs, Zh, ZH, draws, P)
            d = pd("V (mock)", minimise_d, lambda a, c_: st.J(us, a, c_), tmax, step)
            m = {"D": d["D"], "bound": d["bound"], "tau_s": d["tau_s"], "tau_h": d["tau_h"],
                 "tau_common": d["tau_common"], "B": None}
            if inj in ("P", "H") and not d["bound"]:
                m["B"] = pd("V (mock, B)", b_profile, Bmap @ us, Scb, ZH, Zs, tmax, step, P["csn_tau_ref"])["value"]
            mres[inj].append(m)
        if s_ % 20 == 19:
            log(f"R2-RE-SN mocks: {s_ + 1}/{P['csn_n_mocks']} ({CLOCK() - t0:.0f} s)")
    outcome, ka = known_answer(mres, P)
    out["known_answer"] = ka
    out["mocks"] = {k: [{kk: (round(v, 6) if isinstance(v, float) else v) for kk, v in m.items()} for m in mres[k]]
                    for k in INJECTIONS}
    log(f"R2-RE-SN known answer: {outcome or 'passed'}; c = {ka['c']:.3f} ({ka['c_rule']}); "
        f"false-positive rate {ka['false_positive_rate']:.3f}; P power {ka['injections']['P']['frac_D_ge_c']}")
    if fns.get("save_partial"):
        fns["save_partial"](dict(out, stage="mocks done", status="mocks done", seconds=CLOCK() - t0))
    # the data
    dd = pd("V (data)", minimise_d, lambda a, c_: st.J(u, a, c_), tmax, step)
    rt, Sc = pd("K^T C_hh K (data, B)", conditional, b["r"], b["y_h"], b["Sigma"], b["C_sh"],
                b["C_hh"] + P["csn_tau_hf_ref"] ** 2 * (Zh @ Zh.T), K)
    bq = pd("V (data, B)", b_profile, rt, Sc, ZH, Zs, tmax, step, P["csn_tau_ref"])
    if ka["b_override"]:
        bq["value_as_computed"] = bq["value"]
        bq["value"] = ka["b_override"]
    label = label_of(None, dd["bound"], outcome, dd["D"], ka["c"])
    # reported only: a failure in one variant is recorded for that variant and does not affect the label
    strip = lambda d: {k: v for k, v in d.items() if k not in ("profile_s", "profile_h", "grid")}

    def variant(name, fn):
        try:
            return strip(fn())
        except (np.linalg.LinAlgError, Unevaluable) as e:
            log(f"R2-RE-SN reported variant {name} failed: {e}")
            return {"error": f"{type(e).__name__}: {e}"}

    def nocoup():
        Wbd = st.W.copy()
        Wbd[:st.ns, st.ns:] = 0.0
        Wbd[st.ns:, :st.ns] = 0.0
        return minimise_d(lambda a, c_: st.J(u, a, c_, W=Wbd), tmax, step)

    def host():
        stH = Stack(b["Sigma"], b["C_sh"], b["C_hh"], ZH, Zh)
        return minimise_d(lambda a, c_: stH.J(u, a, c_), tmax, step)

    st_ign = Stack(b["Css"], b["C_sh"], b["C_hh"], Zs, Zh)

    def ignored():
        return minimise_d(lambda a, c_: st_ign.J(u, a, c_), tmax, step)

    def full_dist():
        q = fns["fit"](L, y, C, rows_a)["q"]              # R2-RE's baseline GLS (C, tau = 0) on rows_a
        # every host distance is fitted there: each host has Cepheid rows in rows_a (checked in build)
        if np.any(np.isnan(q[:NH])):
            raise RuntimeError("R2-RE's baseline GLS left a host distance unfitted: a bug (build checks coverage)")
        r_full = y[b["s"]] - L[np.ix_(b["s"], np.arange(NH))] @ q[:NH]
        u_full = np.concatenate([r_full, b["y_h"]])
        return minimise_d(lambda a, c_: st_ign.J(u_full, a, c_), tmax, step)
    out.update({
        "status": "evaluated", "label": label, "D": dd["D"], "c": ka["c"], "c_rule": ka["c_rule"],
        "false_positive_rate": ka["false_positive_rate"], "fit": strip(dd),
        "profiles": {"grid": dd["grid"], "tau_s": dd["profile_s"], "tau_h": dd["profile_h"]},
        "qualifier_B": bq,
        "reported": {"D_without_coupling": variant("D_without_coupling", nocoup),
                     "D_host_groups": variant("D_host_groups", host),
                     "D_sigma_ignored": variant("D_sigma_ignored", ignored),
                     "D_full_system_distances": variant("D_full_system_distances", full_dist)},
        "seconds": CLOCK() - t0,
    })
    log(f"R2-RE-SN: {label}; D = {dd['D']:.3f} (c = {ka['c']:.3f}); tau_s {dd['tau_s']:.4f}, tau_h "
        f"{dd['tau_h']:.4f}, common {dd['tau_common']:.4f}; B: {bq['value']}")
    return out


def summary(out):
    keys = ("status", "label", "D", "c", "c_rule", "false_positive_rate")
    s = {k: out.get(k) for k in keys}
    if "fit" in out:
        s.update({k: out["fit"][k] for k in ("tau_s", "tau_h", "tau_common")})
    if "qualifier_B" in out:
        s["qualifier_B"] = out["qualifier_B"]["value"]
    return s
