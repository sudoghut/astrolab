"""R2-RE-SN-J (README section 2, addendum 2026-12-03, T-080): a joint test of one offset host against diffuse
calibrator scatter, with the host choice built into the statistic.

Reported and non-decisive. For a sample u in R2-RE-SN's stacked system (unscaled): D(u) and M(u) = min over the hosts
of D with that host's calibrator rows removed; the data's region R = {D >= D_data - tie, M <= M_data + tie}. Three
injections (diffuse (P), heavy-tailed diffuse (PT), one untuned offset host (OR)) with 500 mocks each; the frequency
of R per injection and r = f_OR / max(f_P, f_PT). Secondary: a data-weighted scan of R2-RE-SN-SC's rescaling grid
(records only). This module does not import run (AGENTS.md section 2).
"""
import hashlib
import json
import time
from pathlib import Path

import numpy as np
from scipy import linalg

import csn
import csnsc
import nu

PREREGISTERED = {
    "csj_n_mocks": 500, "csj_nu": 4, "csj_delta_range": [0.2, 0.5], "csj_seeds": {"t": 1350000, "o": 1360000},
    "csj_r_cuts": [3, 10], "csj_k_min": 10, "csj_tie": 1e-6,
}
RUN_SWITCHES = ("csj_check", "csj_only", "csj_rerun_reason")
INJECTIONS = ("P", "PT", "OR")
J1_ATOL = 1e-6
J2_ATOL = 2e-6
N_J2 = 200                       # R2-RE-SN's recorded (P) mocks
CLOCK = time.perf_counter

READ_RARE = "the data's joint pattern is rare under every injection"
READ_FAV = "the joint pattern favours one offset host over diffuse calibrator scatter"
READ_MILD = "the joint pattern mildly favours one offset host"
READ_NONE = "the joint pattern does not separate one offset host from diffuse scatter"
READ_DIFF = "the joint pattern favours diffuse calibrator scatter"


def preregistered_problems(P):
    return [k for k, v in PREREGISTERED.items() if csn.json_like(P.get(k)) != csn.json_like(v)] \
        + csn.preregistered_problems(P)


def settings_of(P):
    return {**{k: P[k] for k in PREREGISTERED}, **csn.settings_of(P)}


# ---------------------------------------------------------------- injections
def inj_pt(KW, ns, Zs, Zh, draws, P, s):
    """(PT): per calibrator SN group a Student-t offset (nu) with the variance of (P)'s tau_ref."""
    eps, bc, bh, _ = draws
    nu_ = float(P["csj_nu"])
    g = np.random.default_rng(int(P["csj_seeds"]["t"]) + s).chisquare(nu_, size=len(bc))
    scale = float(P["csn_tau_ref"]) * np.sqrt((nu_ - 2.0) / nu_)
    u = KW @ eps
    u[:ns] += scale * (Zs @ (bc / np.sqrt(g / nu_)))
    u[ns:] += float(P["csn_tau_hf_ref"]) * (Zh @ bh)
    return u


def or_draw(P, s, n_host):
    """(OR)'s host index, |delta| and sign, in that order, from default_rng(seeds.o + s)."""
    rng = np.random.default_rng(int(P["csj_seeds"]["o"]) + s)
    j = int(rng.integers(n_host))
    lo, hi = P["csj_delta_range"]
    mag = float(rng.uniform(lo, hi))
    sign = 1.0 if rng.random() < 0.5 else -1.0
    return j, mag, sign


def inj_or(KW, ns, Zs, Zh, draws, P, ind, delta):
    """(OR): delta on one host's calibrator rows plus R2-RE-SN's Hubble-flow scale on Z_s and Z_h."""
    return csnsc.mock_o(KW, ns, Zs, Zh, ind, draws, delta, float(P["csn_tau_hf_ref"]))


# ---------------------------------------------------------------- statistic and readouts
def stat_of(st, st_loo, u, ns, keeps, names, tmax, step):
    """D, every D_(-h), M = min and h* (first in the host order on ties)."""
    d = csnsc.d_of(st, u, tmax, step)
    loo = [csnsc.d_of(st_loo[i], csnsc.drop_rows(u, ns, keeps[i]), tmax, step) for i in range(len(names))]
    Ds = [x["D"] for x in loo]
    i = int(np.argmin(Ds))
    return {"D": d["D"], "M": float(Ds[i]), "h": names[i], "bound": bool(d["bound"] or loo[i]["bound"]),
            "loo": loo}


def in_region(D, M, D_data, M_data, tie):
    return bool(D >= D_data - tie and M <= M_data + tie)


def jeffreys(k, n):
    return (k + 0.5) / (n + 1.0)


def reading(k, r, P):
    lo, hi = P["csj_r_cuts"]
    if all(k[x] < P["csj_k_min"] for x in INJECTIONS):
        return READ_RARE
    if r >= hi:
        return READ_FAV
    if r >= lo:
        return READ_MILD
    if r > 1.0 / lo:
        return READ_NONE
    return READ_DIFF


def table_of(res, data, P):
    tie = float(P["csj_tie"])
    tab, k, f = {}, {}, {}
    for inj in INJECTIONS:
        incl = [m for m in res[inj] if not m["bound"]]
        Dv, Mv = [m["D"] for m in incl], [m["M"] for m in incl]
        k[inj] = sum(in_region(m["D"], m["M"], data["D"], data["M"], tie) for m in incl)
        f[inj] = jeffreys(k[inj], len(incl))
        row = {"n_included": len(incl), "n_excluded_bound": len(res[inj]) - len(incl), "k": k[inj], "f": f[inj],
               "D_q": csnsc.quantiles(Dv), "M_q": csnsc.quantiles(Mv), "zero_mass_M": csnsc.zero_mass(Mv, tie),
               "pct_D": csnsc.percentile(Dv, data["D"], tie), "pct_M": csnsc.percentile(Mv, data["M"], tie)}
        if inj == "OR":
            row["first_minimiser_is_offset_host"] = (float(np.mean([m["h"] == m["host"] for m in incl]))
                                                     if incl else None)
            row["offset_host_attains_M"] = (float(np.mean([m["D_off"] <= m["M"] + tie for m in incl]))
                                            if incl and all("D_off" in m for m in incl) else None)
            bands = {"[0.2,0.3)": (0.2, 0.3), "[0.3,0.4)": (0.3, 0.4), "[0.4,0.5]": (0.4, 0.5 + 1e-12)}
            row["k_by_band"] = {b: sum(in_region(m["D"], m["M"], data["D"], data["M"], tie) for m in incl
                                       if lo <= m["mag"] < hi) for b, (lo, hi) in bands.items()}
            row["n_by_band"] = {b: sum(1 for m in incl if lo <= m["mag"] < hi) for b, (lo, hi) in bands.items()}
            row["k_by_sign"] = {sg: sum(in_region(m["D"], m["M"], data["D"], data["M"], tie) for m in incl
                                        if (m["sign"] > 0) == (sg == "+")) for sg in ("+", "-")}
        tab[inj] = row
    r = f["OR"] / max(f["P"], f["PT"])
    fb = max(f["P"], f["PT"])                       # reported only: r per |delta| band of (OR)
    tab["OR"]["r_by_band"] = {b: jeffreys(tab["OR"]["k_by_band"][b], tab["OR"]["n_by_band"][b]) / fb
                              for b in tab["OR"]["k_by_band"]}
    return tab, k, r


def weighted_scan(points, chi2_c, n_c):
    """Secondary: weights exp(-0.5 (dm2l + dQ(a))) over R2-RE-SN-SC's grid points; Q(a) = chi2_c / a + n_c ln a."""
    def summ(logw):
        w = np.exp(logw - np.max(logw))
        w = w / w.sum()
        D = np.array([p["D"] for p in points])
        i = int(np.argmax(w))
        return {"weighted_mean_D": float(w @ D), "weight_D_ge_4": float(w[D >= 4.0].sum()),
                "weight_D_lt_1": float(w[D < 1.0].sum()),
                "top": {"a": points[i]["a"], "b": points[i]["b"], "c": points[i]["c"], "D": points[i]["D"],
                        "weight": float(w[i])}}
    m2l = np.array([p["m2l_two"] for p in points], float)
    Q = np.array([chi2_c / p["a"] + n_c * np.log(p["a"]) for p in points], float)
    return {"with_cepheid_term": summ(-0.5 * (m2l + Q)), "stack_only": summ(-0.5 * m2l),
            "chi2_c": float(chi2_c), "n_c": int(n_c)}


# ---------------------------------------------------------------- checkpoints
class Checkpoint:
    """One JSON line per finished mock index s (all three injections) in the system cache, keyed by the settings and
    this module's code. An interrupted run resumes; the record says how many mocks were read back."""

    def __init__(self, root, key):
        self.path = Path(root) / f"{key}.jsonl"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.done = {}
        self.dropped = 0
        if self.path.exists():
            good = []
            for line in self.path.read_text(encoding="utf-8").splitlines():
                if not line.strip():
                    continue
                try:                                # a line cut by an interrupted write is dropped and rewritten
                    x = json.loads(line)
                    self.done[int(x["s"])] = x
                    good.append(line)
                except (ValueError, KeyError, TypeError):
                    self.dropped += 1
            if self.dropped:
                self.path.write_text("".join(g + "\n" for g in good), encoding="utf-8")
        self.read_back = len(self.done)

    def add(self, s, x):
        line = json.dumps({"s": int(s), **x}) + "\n"
        with open(self.path, "a", encoding="utf-8") as fh:
            fh.write(line)                          # one call per finished mock
            fh.flush()
        self.done[int(s)] = {"s": int(s), **x}


CODE_MODULES = ("csnj.py", "csnsc.py", "csn.py", "nu.py", "shape.py")


def code_text():
    """The source of every module the mocks' numbers depend on (the checkpoint key)."""
    here = Path(__file__).parent
    return "".join((here / m).read_text(encoding="utf-8") for m in CODE_MODULES)


def checkpoint_key(P, code):
    h = hashlib.sha256(json.dumps(csn.json_like(settings_of(P)), sort_keys=True).encode())
    h.update(code.encode())
    return h.hexdigest()[:24]


# ---------------------------------------------------------------- the block
def run(L, y, C, rows_a, cls, nz, col_host, table6_mb, P, log, rec_sn, rec_sc, rec_r1, consts, store_root):
    t0 = CLOCK()
    out = {"stage": "full", "settings": csn.json_like(settings_of(P)), "checks": {}}
    try:
        return _run(L, y, C, rows_a, cls, nz, col_host, table6_mb, P, log, rec_sn, rec_sc, rec_r1, consts,
                    store_root, out, t0)
    except csn.Unevaluable as e:
        log(f"R2-RE-SN-J: not evaluable ({e})")
        return csnsc._not_evaluable(out, str(e), t0)


def _run(L, y, C, rows_a, cls, nz, col_host, table6_mb, P, log, rec_sn, rec_sc, rec_r1, consts, store_root, out, t0):
    NH, C_MB, C_H0 = consts["NH"], consts["C_MB"], consts["C_H0"]
    tmax, step, tie = P["csn_grid_max"], P["csn_grid_step"], float(P["csj_tie"])
    b, probs = csn.build(L, y, C, rows_a, cls, nz, NH, C_MB, C_H0)
    if b is None:
        return csnsc._not_evaluable(out, probs[0], t0)
    host_rows = [np.flatnonzero(cls["calib"] & nz[:, j]) for j in range(NH)]
    groups, _, gprob = csn.table6_groups(host_rows, col_host, table6_mb, y, C, P["csn_m0b_tol"], P["csn_m0b_margin"])
    hf_groups = nu.hf_groups(C, b["h"], csn.HF_GROUP_CORR)
    if gprob is None and len(groups) != csn.N_SN_EXPECTED:
        gprob = f"grouping: {len(groups)} calibrator SN groups, expected {csn.N_SN_EXPECTED}"
    if gprob is None and len(hf_groups) != csn.N_HF_GROUPS_EXPECTED:
        gprob = f"grouping: {len(hf_groups)} Hubble-flow groups, expected {csn.N_HF_GROUPS_EXPECTED}"
    out["checks"]["grouping"] = {"n_groups": len(groups), "n_hf_groups": len(hf_groups), "problem": gprob}
    if gprob:
        return csnsc._not_evaluable(out, gprob, t0)
    pos_s = {int(r): k for k, r in enumerate(b["s"])}
    pos_h = {int(r): k for k, r in enumerate(b["h"])}
    Zs = csn.design(len(b["s"]), [[pos_s[int(r)] for r in g] for g in groups])
    Zh = csn.design(len(b["h"]), [[pos_h[int(r)] for r in g] for g in hf_groups])
    ZH = csn.design(len(b["s"]), [[pos_s[int(r)] for r in hr] for hr in host_rows])
    names = list(col_host)
    host_pos = [np.array([pos_s[int(r)] for r in host_rows[j]], int) for j in range(len(names))]
    ns = len(b["s"])
    pt = csnsc.parts(b, Zs, Zh)
    keeps = [np.setdiff1d(np.arange(ns), p_) for p_ in host_pos]
    st = csnsc.scaled_stack(pt)
    st_loo = [csnsc.scaled_stack(pt, keep=k_) for k_ in keeps]
    u = np.concatenate([b["r"], b["y_h"]])

    # data and J1
    ds = stat_of(st, st_loo, u, ns, keeps, names, tmax, step)
    rec_loo = rec_sc["loo"]["hosts"]
    dev = abs(ds["D"] - float(rec_sc["data"]["D"]))
    missing = [n for n in names if n not in rec_loo]
    for n, x in zip(names, ds["loo"]):
        if n in rec_loo:
            dev = max(dev, abs(x["D"] - float(rec_loo[n]["D"])))
    out["checks"]["J1"] = {"max_dev": dev, "missing": missing, "ok": bool(dev <= J1_ATOL and not missing)}
    data = {"D": ds["D"], "M": ds["M"], "h_star": ds["h"], "loo_D": {n: x["D"] for n, x in zip(names, ds["loo"])}}
    out["data"] = data
    log(f"R2-RE-SN-J data: D {ds['D']:.4f}, M {ds['M']:.4f} ({ds['h']}); J1 dev {dev:.1e} ({CLOCK() - t0:.0f} s)")
    if not out["checks"]["J1"]["ok"]:
        return csnsc._not_evaluable(out, "J1: the data's D and removals do not reproduce R2-RE-SN-SC", t0)
    if ds["bound"]:
        return csnsc._not_evaluable(out, "bound", t0)

    # mocks (no y read), checkpointed per s
    KW = csn.pd("W (mocks)", linalg.cholesky, st.W, lower=True)
    key = checkpoint_key(P, code_text())
    ck = Checkpoint(store_root, key)
    out["checkpoint"] = {"store": Path(store_root).name, "key": key, "read_back": ck.read_back,
                         "dropped_lines": ck.dropped}
    rec_p = rec_sn["mocks"]["P"]
    n = int(P["csj_n_mocks"])
    n_j2 = min(N_J2, n)
    if n < 1 or len(rec_p) < n_j2:
        return csnsc._not_evaluable(out, f"J2: {len(rec_p)} recorded (P) mocks, {n_j2} needed", t0)
    j2 = 0.0
    for s_ in range(n_j2):                          # J2 on the read-back mocks first (fails early)
        if s_ in ck.done:
            j2 = max(j2, abs(ck.done[s_]["P"]["D"] - float(rec_p[s_]["D"])))
    if j2 > J2_ATOL:
        out["checks"]["J2"] = {"max_dev": j2, "ok": False, "at": "read back"}
        return csnsc._not_evaluable(out, "J2: the (P) mocks do not reproduce R2-RE-SN's recorded D", t0)
    for s_ in range(n):
        if s_ in ck.done:
            continue
        draws = csn.mock_draws(P["csn_mock_seeds"], s_, st.ns + st.nh, Zs.shape[1], Zh.shape[1], ZH.shape[1])
        row = {}
        for inj in INJECTIONS:
            extra = {}
            if inj == "P":
                us = csn.mock_u("P", KW, ns, Zs, Zh, ZH, draws, P)
            elif inj == "PT":
                us = inj_pt(KW, ns, Zs, Zh, draws, P, s_)
            else:
                j, mag, sign = or_draw(P, s_, len(names))
                ind = np.zeros(ns)
                ind[host_pos[j]] = 1.0
                us = inj_or(KW, ns, Zs, Zh, draws, P, ind, sign * mag)
                extra = {"host": names[j], "mag": mag, "sign": sign}
            m = stat_of(st, st_loo, us, ns, keeps, names, tmax, step)
            if inj == "OR":                         # the offset host's own removal (for the h* readout)
                extra["D_off"] = round(m["loo"][names.index(extra["host"])]["D"], 7)
            row[inj] = {"D": round(m["D"], 7), "M": round(m["M"], 7), "h": m["h"], "bound": m["bound"], **extra}
        if s_ < n_j2:                               # J2 as each mock finishes: stop at the first deviation
            j2 = max(j2, abs(row["P"]["D"] - float(rec_p[s_]["D"])))
            if j2 > J2_ATOL:
                out["checks"]["J2"] = {"max_dev": j2, "ok": False, "at": s_}
                return csnsc._not_evaluable(out, "J2: the (P) mocks do not reproduce R2-RE-SN's recorded D", t0)
        ck.add(s_, row)
        if s_ % 10 == 9:
            log(f"R2-RE-SN-J mocks: {s_ + 1}/{n} ({CLOCK() - t0:.0f} s)")
    res = {inj: [ck.done[s_][inj] for s_ in range(n)] for inj in INJECTIONS}
    out["checks"]["J2"] = {"max_dev": j2, "ok": bool(j2 <= J2_ATOL), "n": n_j2}
    if not out["checks"]["J2"]["ok"]:
        return csnsc._not_evaluable(out, "J2: the (P) mocks do not reproduce R2-RE-SN's recorded D", t0)
    tab, k, r = table_of(res, data, P)
    excl = {inj: tab[inj]["n_excluded_bound"] / n for inj in INJECTIONS}
    out["checks"]["exclusions"] = {"fraction": excl, "max": float(P["csn_mock_excl_max"])}
    if any(v > float(P["csn_mock_excl_max"]) for v in excl.values()):
        out.update({"table": tab, "k": k, "r": r, "mocks": res})
        return csnsc._not_evaluable(out, "bound exclusions", t0)
    scan = weighted_scan(rec_sc["grid"]["points"], float(rec_r1["chi2"]), int(rec_r1["dof"]))
    out.update({"status": "evaluated", "checks": {**out["checks"], "problem": None}, "table": tab,
                "k": k, "r": r, "reading": reading(k, r, P), "weighted_scan": scan,
                "mocks": res, "seconds": CLOCK() - t0})
    log(f"R2-RE-SN-J: k {k}, r {r:.2f}: {out['reading']} ({CLOCK() - t0:.0f} s)")
    return out


def summary(out):
    s = {k_: out.get(k_) for k_ in ("status", "reading", "r", "k")}
    if "data" in out:
        s.update({"D": out["data"].get("D"), "M": out["data"].get("M"), "h_star": out["data"].get("h_star")})
    if "weighted_scan" in out:
        s["weighted_mean_D"] = out["weighted_scan"]["with_cepheid_term"]["weighted_mean_D"]
    return s
