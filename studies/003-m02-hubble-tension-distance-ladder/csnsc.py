"""R2-RE-SN-SC (README section 2, addendum 2026-12-03, T-073): R2-RE-SN's D under a covariance rescaling grid,
leave one host out, and under one offset host (N5584) against R2-RE-SN's diffuse power injection.

Reported and non-decisive. Everything is R2-RE-SN's stacked system u = (r, y_h), its groups, J and D
(csn.minimise_d). The rescaled covariance is Sigma' = b C_ss + a Prop (Prop = Sigma - C_ss, the propagated Cepheid
term), C_sh' = sqrt(b c) C_sh, C_hh' = c C_hh; it stays positive definite (diag(sqrt b, sqrt c) W0 diag(sqrt b,
sqrt c) + a Prop, W0 the (s, h) block of C). This module does not import run (AGENTS.md section 2).
"""
import time

import numpy as np
from scipy import linalg

import csn
import nu

PREREGISTERED = {
    "csc_a": [0.5, 1, 1.5, 2, 3], "csc_b": [0.8, 1, 1.2], "csc_c": [0.9, 1, 1.1],
    "csc_delta": 0.33634, "csc_tau_n": 0.0313714, "csc_inside": [0.05, 0.95],
}
RUN_SWITCHES = ("csc_check", "csc_only", "csc_rerun_reason")
OFFSET_HOST = "N5584"
INJECTIONS = ("P", "O14", "O31")
S1_ATOL = 1e-6
S2_ATOL = 2e-6
CLOCK = time.perf_counter

READ_1 = ("the data's D and its N5584-out value match one offset host plus a common SN scatter, and not the diffuse "
          "calibrator scatter of R2-RE's size")
READ_2 = "D and its N5584-out value do not separate one offset host from a diffuse calibrator scatter"
READ_3 = "match the diffuse calibrator scatter, not one offset host"
READ_4 = "match none of the injections"
READ_A_DEP = "R2-RE-SN's D depends on C's relative normalisation within the scanned range"
READ_A_ONE = "D stays on one side of 4 over the scanned range"


def preregistered_problems(P):
    return [k for k, v in PREREGISTERED.items() if csn.json_like(P.get(k)) != csn.json_like(v)] \
        + csn.preregistered_problems(P)


def settings_of(P):
    return {**{k: P[k] for k in PREREGISTERED}, **csn.settings_of(P)}


# ---------------------------------------------------------------- stacks
def parts(b, Zs, Zh):
    return {"Css": b["Css"], "Prop": b["Sigma"] - b["Css"], "C_sh": b["C_sh"], "C_hh": b["C_hh"], "Zs": Zs, "Zh": Zh}


def scaled_stack(pt, a=1.0, bb=1.0, c=1.0, keep=None):
    """R2-RE-SN's Stack with the covariance rescaled by (a, b, c); keep: calibrator rows to keep (None = all).
    Groups that become empty are dropped."""
    Sig = bb * pt["Css"] + a * pt["Prop"]
    Csh = np.sqrt(bb * c) * pt["C_sh"]
    Chh = c * pt["C_hh"]
    Zs = pt["Zs"]
    if keep is not None:
        keep = np.asarray(keep)
        Sig, Csh, Zs = Sig[np.ix_(keep, keep)], Csh[keep], Zs[keep]
        Zs = Zs[:, Zs.sum(axis=0) > 0]
    return csn.Stack(Sig, Csh, Chh, Zs, pt["Zh"])


def d_of(st, u, tmax, step):
    d = csn.pd("V (R2-RE-SN-SC)", csn.minimise_d, lambda x, z: st.J(u, x, z), tmax, step)
    return {k: v for k, v in d.items() if k not in ("profile_s", "profile_h", "grid")}


def drop_rows(u, ns, keep):
    return np.concatenate([u[:ns][keep], u[ns:]])


# ---------------------------------------------------------------- mocks
def mock_o(KW, ns, Zs, Zh, ind, draws, delta, tau):
    eps, bc, bh, _ = draws
    u = KW @ eps
    u[:ns] += tau * (Zs @ bc) + delta * ind
    u[ns:] += tau * (Zh @ bh)
    return u


TIE_TOL = 1e-6


def percentile(values, x, tol=TIE_TOL):
    """Mid-rank percentile: the fraction below x plus half the fraction tied with x (|v - x| <= tol)."""
    v = np.asarray(values, float)
    if not len(v):
        return None
    tie = np.abs(v - x) <= tol
    return float(np.mean((v < x) & ~tie) + 0.5 * np.mean(tie))


def zero_mass(values, tol=TIE_TOL):
    v = np.asarray(values, float)
    return float(np.mean(v <= tol)) if len(v) else None


def quantiles(values):
    v = np.asarray(values, float)
    return [float(q) for q in np.quantile(v, [0.05, 0.5, 0.95])] if len(v) else None


def inside(p1, p2, band):
    lo, hi = band
    return bool(p1 is not None and p2 is not None and lo <= p1 <= hi and lo <= p2 <= hi)


def reading_c(ins):
    o = ins["O14"] or ins["O31"]
    if o and not ins["P"]:
        return READ_1
    if o and ins["P"]:
        return READ_2
    if ins["P"]:
        return READ_3
    return READ_4


def reading_a(D_values):
    hi = [d >= 4.0 for d in D_values]
    return READ_A_DEP if (any(hi) and not all(hi)) else READ_A_ONE


# ---------------------------------------------------------------- the block
def run(L, y, C, rows_a, cls, nz, col_host, table6_mb, P, log, rec_sn, consts):
    """rec_sn: R2-RE-SN's record (D, mocks.P). Returns the r2_re_sn_sc record."""
    t0 = CLOCK()
    out = {"stage": "full", "settings": csn.json_like(settings_of(P)), "checks": {}}
    try:
        return _run(L, y, C, rows_a, cls, nz, col_host, table6_mb, P, log, rec_sn, consts, out, t0)
    except csn.Unevaluable as e:
        log(f"R2-RE-SN-SC: not evaluable ({e})")
        return _not_evaluable(out, str(e), t0)


def _not_evaluable(out, problem, t0):
    out["checks"]["problem"] = problem
    out.update({"status": "not evaluable", "reading": f"not evaluable ({problem})", "seconds": CLOCK() - t0})
    return out


def _run(L, y, C, rows_a, cls, nz, col_host, table6_mb, P, log, rec_sn, consts, out, t0):
    NH, C_MB, C_H0 = consts["NH"], consts["C_MB"], consts["C_H0"]
    tmax, step = P["csn_grid_max"], P["csn_grid_step"]
    b, probs = csn.build(L, y, C, rows_a, cls, nz, NH, C_MB, C_H0)
    if b is None:
        return _not_evaluable(out, probs[0], t0)
    host_rows = [np.flatnonzero(cls["calib"] & nz[:, j]) for j in range(NH)]
    groups, _, gprob = csn.table6_groups(host_rows, col_host, table6_mb, y, C, P["csn_m0b_tol"], P["csn_m0b_margin"])
    hf_groups = nu.hf_groups(C, b["h"], csn.HF_GROUP_CORR)
    if gprob is None and len(groups) != csn.N_SN_EXPECTED:
        gprob = f"grouping: {len(groups)} calibrator SN groups, expected {csn.N_SN_EXPECTED}"
    if gprob is None and len(hf_groups) != csn.N_HF_GROUPS_EXPECTED:
        gprob = f"grouping: {len(hf_groups)} Hubble-flow groups, expected {csn.N_HF_GROUPS_EXPECTED}"
    out["checks"]["grouping"] = {"n_groups": len(groups), "n_hf_groups": len(hf_groups), "problem": gprob}
    if gprob:
        return _not_evaluable(out, gprob, t0)
    pos_s = {int(r): k for k, r in enumerate(b["s"])}
    pos_h = {int(r): k for k, r in enumerate(b["h"])}
    Zs = csn.design(len(b["s"]), [[pos_s[int(r)] for r in g] for g in groups])
    Zh = csn.design(len(b["h"]), [[pos_h[int(r)] for r in g] for g in hf_groups])
    ZH = csn.design(len(b["s"]), [[pos_s[int(r)] for r in hr] for hr in host_rows])
    host_pos = {name: np.array([pos_s[int(r)] for r in host_rows[j]], int) for j, name in enumerate(col_host)}
    ns = len(b["s"])
    off = host_pos.get(OFFSET_HOST, np.array([], int))
    out["checks"]["S3"] = {"n_offset_host_rows": int(len(off)), "ok": bool(len(off) > 0)}
    if not len(off):
        return _not_evaluable(out, f"S3: {OFFSET_HOST} has no calibrator rows", t0)
    keep_no = np.setdiff1d(np.arange(ns), off)
    pt = parts(b, Zs, Zh)
    u = np.concatenate([b["r"], b["y_h"]])

    # (a) the rescaling grid (S1 at a = b = c = 1)
    if not all(1 in P[k] for k in ("csc_a", "csc_b", "csc_c")):
        raise ValueError("csc_a, csc_b and csc_c must each contain 1 (the unscaled point, check S1)")
    grid = []
    for a in P["csc_a"]:
        for bb in P["csc_b"]:
            for c in P["csc_c"]:
                d = d_of(scaled_stack(pt, a, bb, c), u, tmax, step)
                grid.append({"a": a, "b": bb, "c": c, **d})
    base = next(g for g in grid if (g["a"], g["b"], g["c"]) == (1, 1, 1))
    s1 = {"D": base["D"], "recorded": float(rec_sn["D"]), "dev": abs(base["D"] - float(rec_sn["D"]))}
    s1["ok"] = bool(s1["dev"] <= S1_ATOL)
    out["checks"]["S1"] = s1
    log(f"R2-RE-SN-SC (a): {len(grid)} points ({CLOCK() - t0:.0f} s); S1 dev {s1['dev']:.1e}")
    if not s1["ok"]:
        return _not_evaluable(out, "S1: D at a = b = c = 1 does not reproduce R2-RE-SN", t0)
    Dg = [g["D"] for g in grid]
    axis = lambda key, vals: {str(v): next(g["D"] for g in grid if g[key] == v and
                                           all(g[k] == 1 for k in "abc" if k != key)) for v in vals}
    out["grid"] = {"points": grid, "n_ge_4": int(sum(d >= 4.0 for d in Dg)), "D_min": float(min(Dg)),
                   "D_max": float(max(Dg)), "axes": {"a": axis("a", P["csc_a"]), "b": axis("b", P["csc_b"]),
                                                    "c": axis("c", P["csc_c"])}, "reading": reading_a(Dg)}

    # (b) leave one host out (data)
    loo = {}
    for name, p_ in host_pos.items():
        keep = np.setdiff1d(np.arange(ns), p_)
        loo[name] = d_of(scaled_stack(pt, keep=keep), drop_rows(u, ns, keep), tmax, step)
    others = [v["D"] for k, v in loo.items() if k != OFFSET_HOST]
    out["loo"] = {"hosts": loo, "D_without_offset_host": loo[OFFSET_HOST]["D"],
                  "others_min": float(min(others)), "others_max": float(max(others))}
    log(f"R2-RE-SN-SC (b): D without {OFFSET_HOST} {loo[OFFSET_HOST]['D']:.3f}, others "
        f"{min(others):.2f}-{max(others):.2f} ({CLOCK() - t0:.0f} s)")

    if base["bound"] or loo[OFFSET_HOST]["bound"]:
        return _not_evaluable(out, "bound", t0)

    # (c) mocks (no y read)
    st = scaled_stack(pt)
    st_no = scaled_stack(pt, keep=keep_no)
    KW = csn.pd("W (mocks)", linalg.cholesky, st.W, lower=True)
    ind = np.zeros(ns)
    ind[off] = 1.0
    rec_p = rec_sn["mocks"]["P"]
    res = {k: [] for k in INJECTIONS}
    s2_dev = 0.0
    for s_ in range(P["csn_n_mocks"]):
        draws = csn.mock_draws(P["csn_mock_seeds"], s_, st.ns + st.nh, Zs.shape[1], Zh.shape[1], ZH.shape[1])
        for inj in INJECTIONS:
            if inj == "P":
                us = csn.mock_u("P", KW, ns, Zs, Zh, ZH, draws, P)
            else:
                tau = P["csn_tau_hf_ref"] if inj == "O14" else P["csc_tau_n"]
                us = mock_o(KW, ns, Zs, Zh, ind, draws, P["csc_delta"], tau)
            d = d_of(st, us, tmax, step)
            dn = d_of(st_no, drop_rows(us, ns, keep_no), tmax, step)
            if inj == "P":
                s2_dev = max(s2_dev, abs(d["D"] - float(rec_p[s_]["D"])))
            res[inj].append({"D": d["D"], "D_no": dn["D"], "bound": bool(d["bound"] or dn["bound"])})
        if s_ % 20 == 19:
            log(f"R2-RE-SN-SC mocks: {s_ + 1}/{P['csn_n_mocks']} ({CLOCK() - t0:.0f} s)")
    out["checks"]["S2"] = {"max_dev": s2_dev, "ok": bool(s2_dev <= S2_ATOL)}
    if not out["checks"]["S2"]["ok"]:
        return _not_evaluable(out, "S2: the (P) mocks do not reproduce R2-RE-SN's recorded D", t0)
    D_data, Dno_data = base["D"], loo[OFFSET_HOST]["D"]
    table, ins = {}, {}
    for inj in INJECTIONS:
        incl = [m for m in res[inj] if not m["bound"]]
        D_ = [m["D"] for m in incl]
        Dn = [m["D_no"] for m in incl]
        p1, p2 = percentile(D_, D_data), percentile(Dn, Dno_data)
        ins[inj] = inside(p1, p2, P["csc_inside"])
        table[inj] = {"n_included": len(incl), "n_excluded_bound": len(res[inj]) - len(incl),
                      "D_q": quantiles(D_), "D_no_q": quantiles(Dn),
                      "zero_mass_D": zero_mass(D_), "zero_mass_D_no": zero_mass(Dn),
                      "diff_q": quantiles(np.asarray(D_) - np.asarray(Dn)),
                      "pct_D": p1, "pct_D_no": p2, "inside": ins[inj]}
    out["mocks"] = {k: [{kk: (round(v, 6) if isinstance(v, float) else v) for kk, v in m.items()} for m in res[k]]
                    for k in INJECTIONS}
    out.update({"status": "evaluated", "checks": {**out["checks"], "problem": None}, "table": table,
                "data": {"D": D_data, "D_without_offset_host": Dno_data},
                "reading": reading_c(ins), "reading_a": out["grid"]["reading"], "seconds": CLOCK() - t0})
    log(f"R2-RE-SN-SC: {out['reading']}; (a) {out['reading_a']} ({CLOCK() - t0:.0f} s)")
    return out


def summary(out):
    s = {k: out.get(k) for k in ("status", "reading", "reading_a")}
    if "grid" in out:
        s.update({"grid_n_ge_4": out["grid"]["n_ge_4"], "grid_D_min": out["grid"]["D_min"],
                  "grid_D_max": out["grid"]["D_max"]})
    if "loo" in out:
        s.update({"D_without_N5584": out["loo"]["D_without_offset_host"], "loo_others_min": out["loo"]["others_min"],
                  "loo_others_max": out["loo"]["others_max"]})
    if "table" in out:
        s["inside"] = {k: v["inside"] for k, v in out["table"].items()}
    return s
