"""M5 Milky Way thick disc: early formation from subgiant ages (README sections 1-4).

Pre-registration: README sections 1-4 (frozen 2026-11-15). Input: the Xiang & Rix 2022 catalogue
(VizieR J/other/Nat/603.599/table1), fetched once through ctx.http from the CfA VizieR mirror.
Run with:
    python -m astrolab run 010-m05-thick-disc-subgiant-ages
Explore with:
    python -m astrolab explore 010-m05-thick-disc-subgiant-ages --tag <topic> --set KEY=VALUE

R1  8 Gyr split: deconvolved age densities in [Fe/H] bins, valley depth, mock calibration (verdict).
R2  13 Gyr mean of Extended Data Fig. 1 (verdict) and sensitivities.
R3  5-6 Gyr span of the old-disc sequence (verdict); R4 its scatter (verdict); intrinsic scatter
    with a background component (verdict).
R7  total age spread of the high-alpha disc (descriptive); R5, R6 plots and percentiles.
R-SEL  re-test of R1, R3/R4 and the intrinsic scatter with the empirical selection term E and
    term N (README 2.5, T-031; PARAMS["parts"] = ["sel"], results r1_sel.json, r34_sel.json, sel.json;
    the original pipeline above is parts = ["orig"] and writes r1/r2/r34/r56/r7/summary.json).
R1-SEL-FIT  R1-SEL with data-independent starts added to every mock fit (README 2.6, T-049;
    PARAMS["parts"] = ["selfit"], results r1_selfit.json, records provenance_selfit/run_info_selfit).
R1-ERR  error-scale power test of R1-SEL-FIT: power mocks of the metal-poor bins drawn with true errors
    f x e_Age, fitted with f = 1 (README 2.7, T-054; PARAMS["parts"] = ["err"], results r1_err.json,
    records provenance_err/run_info_err).
R1-ERRCAL  calibration of R1 under enlarged age errors with the error scale in the fit: data, null and
    power mocks drawn with true errors f x e_Age and fitted with f (README 2.8, T-059;
    PARAMS["parts"] = ["errcal"], results r1_errcal.json, records provenance_errcal/run_info_errcal).
R1-ERRMM  checks of R1-ERRCAL at f = 2.81: null mocks drawn with true errors g x e_Age (g = 1.0, 1.5) and
    fitted with 2.81 (mismatched-f null), and a bootstrap of the data's valley depth (README 2.9, T-064;
    PARAMS["parts"] = ["errmm"], results r1_errmm.json, records provenance_errmm/run_info_errmm).
R1-FLOOR  refit of R1-ERRCAL's nine data fits at f = 2.81 with the components' width floor raised to 0.2 and
    0.3 Gyr (README 2.10, T-067 step 1; PARAMS["parts"] = ["floor"], results r1_floor.json, records
    provenance_floor/run_info_floor).
R1-FLOOR2 part A, a gap-free sharp-edge null (the valley region of the floor-0.3 refit filled, a cliff at the old
    ridge) drawn at g = 1.0, 1.5 and fitted at 2.81; part B, a parametric-bootstrap likelihood-ratio test of the
    width floor with three nested fit stages (README 2.11, T-067 step 2; PARAMS["parts"] = ["floor2"], results
    r1_floor2.json, records provenance_floor2/run_info_floor2).
R1-VFNULL  the deciding bin's d* calibrated with nulls of the data's complexity: K <= 6 mixtures constrained to have no
    valley (nodip) or no valley deeper than 0.25 (cap) in 5-11 Gyr, with a likelihood-ratio test, over-deconvolution
    mocks from g = 2.0 and a bootstrap of the data's d (README 2.14, T-093; PARAMS["parts"] = ["vfnull"], results
    r1_vfnull.json, records provenance_vfnull/run_info_vfnull).
R1-VFSCAN  injection-recovery scan across the almost-disjoint boundary: mocks from K = 5 latents of the data's
    complexity at dip ratios D0 = 0.10-0.50, refitted by R1-KFREE's rule at F = 2.4 and 2.81; the calibrated rule's
    power, a test of each D0 against the data's d, and the cap likelihood ratio with an extended constrained search
    (README 2.15, T-097; PARAMS["parts"] = ["vfscan"], results r1_vfscan.json, records provenance_vfscan/run_info_vfscan).
"""
from __future__ import annotations

import json
import os
import shutil
import time
from pathlib import Path

import numpy as np
import pandas as pd

import m0
import mocks
import selaux

HERE = Path(__file__).parent

# Tunable knobs (AGENTS.md section 2). Read inside main() and passed on as arguments.
PARAMS = {
    "url": ("https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/other/Nat/603.599/table1"
            "&-out=Id,Age,e_Age,[Fe/H],e_[Fe/H],[alpha/Fe],e_[alpha/Fe],JPHI,MKcomb&-out.max=300000"),
    "n_rows": 247104,
    "jphi_median_range": [1500.0, 2100.0],
    "cut": 0.15, "tmax": 20.0, "grid_step": 0.05, "grid_check_step": 0.02,
    "nclass": 20, "nclass_check": 40, "feh_step": 0.05, "nefe": 5,
    "nstart": 8, "nstart_r1_data": 40, "mock_extra_starts": 2, "seed": 0,
    # R1
    "r1_bins": [[-0.7, -0.5], [-0.5, -0.3], [-0.3, -0.1], [-0.1, 0.1], [0.1, 0.3]],
    "r1_check_bin": 2, "kmax": 4, "valley_lo": 5.0, "valley_hi": 11.0, "side_mass": 0.10,
    "prom": 0.10, "d_cap": 0.25, "mode_match": 0.5, "edge_q": 0.975,
    "power_old": [9.38, -3.8, 0.82], "power_young": [1.5, 7.0], "power_true_d_max": 0.1,
    "power_edge_step": 0.5, "power_min_wold": 0.10, "power_needed": 0.80,
    "edge_range": [6.5, 9.5], "min_bins": 3,
    "n_mock": 50, "n_mock_reduced": 30, "budget_h": 4.0, "budget_bg_h": 8.0,
    "mechs": ["rtau", "rA"],
    # R2
    "r2_feh": [-1.05, -0.95], "r2_jphi": 500.0, "r2_range": [12.5, 13.5], "r2_sigma_paper": 1.81,
    "r2_jphi_alt": [300.0, 700.0], "r2_cut_alt": [0.10, 0.20], "universe": 13.8,
    # R3/R4
    "seq_feh": [-1.2, 0.5], "seq_jphi": 500.0, "seq_start": [9.38, -3.8, 0.82],
    "sigma_paper": 0.82, "sigma_tol": 0.1, "span_dex": 1.5, "span_range": [4.5, 6.5],
    "span_trunc": [-0.2, 0.0], "rec_tol_sigma": 0.1, "rec_tol_a": 0.2, "n_boot": 50,
    "f_min": 0.8, "late_bins": [-0.5, 0.3, 0.1], "z_one_sided": 1.645,
    "bg_slices": [[-1.2, -0.6], [-0.6, 0.0], [0.0, 0.5]],
    # R7
    "r7_alpha": [0.10, 0.18], "r7_feh_cut": -0.2, "r7_window": 1.5, "miglio_95": [1.52, 0.54, 0.46],
    # R5/R6
    "r6_feh": [-1.0, -0.4], "n_boot_r6": 200,
    "hist_age": [0.0, 20.0, 0.25], "hist_feh": [-2.5, 0.6, 0.1],
    # age-scale envelope (literature magnitudes, not recomputed)
    "env_mist": 0.5, "env_alpha": [0.5, 1.0], "env_chen_frac": -0.129,
    # which pipeline runs: "orig" (README 2.0-2.4; r1/r2/r34/r56/r7/summary.json), "sel"
    # (README 2.5 R-SEL re-test, T-031; r1_sel/r34_sel/sel.json) or "selfit" alone (README 2.6
    # R1-SEL-FIT, T-049; r1_selfit.json) alone, or "err" alone (README 2.7 R1-ERR, T-054; r1_err.json),
    # or "errcal" alone (README 2.8 R1-ERRCAL, T-059; r1_errcal.json), or "errmm" alone (README 2.9 R1-ERRMM,
    # T-064; r1_errmm.json), or "floor" alone (README 2.10 R1-FLOOR, T-067; r1_floor.json), or "floor2" alone
    # (README 2.11 R1-FLOOR2, T-067 step 2; r1_floor2.json); no part overwrites another part's files
    "parts": ["vfscan"],
    # R-SEL (README 2.5): pass tables (SEL-0), power floor and edge loop (SEL-3), mocks and stop (SEL-8)
    "sel_slices": [[-1.2, -0.6], [-0.6, 0.0], [0.0, 0.5]], "sel_pass_width": 1.0,
    "sel_pass_width_alt": 0.5, "sel_n_min": 200,
    "sel_power_floor": 0.12, "sel_power_floor_sens": 0.20, "sel_floor_sens_bins": [2, 3, 4],
    "sel_edge_min": 2.0, "sel_n_mock": 50, "sel_q_rank": 3, "sel_seed_tag": 31, "sel_stop_h": 16.0,
    # R1-SEL-FIT (README 2.6, T-049): data-independent starts in every R1 mock fit; results r1_selfit.json
    "selfit_seed_tag": 45, "selfit_nstart": 8, "selfit_stop_h": 12.0,
    # R1-ERR (README 2.7, T-054): error-scale ladder, metal-poor bins, rule settings; results r1_err.json
    "err_f": [1.2, 1.5, 2.0, 2.81], "err_bins": [0, 1, 2], "err_n_mock": 50, "err_reach_frac": 0.05,
    "err_min_bins": 2, "err_seed_tag": 54, "err_seed_tag_indep": 154, "err_stop_h": 16.0,
    # R1-ERRCAL (README 2.8, T-059): error scales, metal-poor bins, mocks per set, stream tags, stop limit;
    # results r1_errcal.json
    "errcal_f": [2.0, 2.81], "errcal_bins": [0, 1, 2], "errcal_n_mock": 50, "errcal_seed_tag": 59,
    "errcal_seed_tag_indep": 159, "errcal_stop_h": 16.0,
    # R1-ERRMM (README 2.9, T-064): (g, F) pairs, metal-poor bins, mocks per set, stream tags, bootstrap
    # replicates, scale and stream tags, allowed failed replicates, stop limit; results r1_errmm.json
    "errmm_pairs": [[1.0, 2.81], [1.5, 2.81]], "errmm_bins": [0, 1, 2], "errmm_n_mock": 50,
    "errmm_seed_tag": 64, "errmm_seed_tag_indep": 164, "errmm_n_boot": 100, "errmm_boot_f": 2.81,
    "errmm_boot_tag": 65, "errmm_boot_tag_indep": 165, "errmm_boot_max_fail": 5, "errmm_stop_h": 16.0,
    # R1-FLOOR (README 2.10, T-067 step 1): raised width floors (Gyr), metal-poor bins, fit scale; results
    # r1_floor.json
    "floor_sigma": [0.2, 0.3], "floor_bins": [0, 1, 2], "floor_f": 2.81,
    # R1-FLOOR2 (README 2.11, T-067 step 2): part A (gap-free sharp-edge null) and part B (likelihood-ratio
    # test of the width floor); results r1_floor2.json
    "floor2_f": 2.81, "floor2_g": [1.0, 1.5], "floor2_bins_a": [0, 1, 2], "floor2_bins_b": [1, 2],
    "floor2_n_mock_a": 50, "floor2_n_mock_b": 50, "floor2_n_mock_reduced": 30, "floor2_budget_h": 10.0,
    "floor2_floor_wide": 0.3, "floor2_match_max": 10.0, "floor2_seed_tags": [67, 167, 68, 168, 69, 169],
    "floor2_alpha": 0.05, "floor2_max_fail": 5, "floor2_stop_h": 16.0,
    # R1-FLOOR3 (README 2.12, T-075, post hoc): run alone with "parts": ["floor3"]
    "floor3_g": [2.0, 2.4], "floor3_n_mock": 50, "floor3_variants": ["S15N", "Full"], "floor3_seed_tag": 75,
    "floor3_top_frac": 0.05, "floor3_top_share": 0.5, "floor3_pile": [9.85, 9.95], "floor3_pile_range": [9.35, 10.45],
    "floor3_pile_factor": 2.0, "floor3_frac_min": 0.05,
    # R1-KFREE (README 2.13, T-092, post hoc): run alone with "parts": ["kfree"]
    "kfree_f": [2.0, 2.4, 2.81], "kfree_bins": [1], "kfree_kmax": 6, "kfree_n_mock": 50, "kfree_seed_tag": 92,
    "kfree_seed_tag_indep": 192, "kfree_stop_h": 16.0,
    # R1-VFNULL (README 2.14, T-093, post hoc): run alone with "parts": ["vfnull"]; registered values in VFNULL_REGISTERED
    "vfnull_f": [2.4, 2.81], "vfnull_g": 2.0, "vfnull_variants": ["S15E", "S15N"], "vfnull_bin": 1, "vfnull_kmax": 6,
    "vfnull_k_lrt": [5, 6], "vfnull_nulls": [["nodip", 0.9], ["cap", 0.25]], "vfnull_margin": 0.005,
    "vfnull_lambdas": [1e3, 1e5, 1e7], "vfnull_n_mock": 50, "vfnull_n_boot": 100,
    "vfnull_seed_tags": [93, 193, 94, 194, 95, 195], "vfnull_alpha": 0.05, "vfnull_max_fail": 5, "vfnull_stable": 0.80,
    "vfnull_stop_h": 16.0,
    # R1-VFSCAN (README 2.15, T-097, post hoc): run alone with "parts": ["vfscan"]; registered values in VFSCAN_REGISTERED
    "vfscan_f": [2.4, 2.81], "vfscan_variants": ["S15E", "S15N"], "vfscan_bin": 1,
    "vfscan_levels": [0.10, 0.15, 0.20, 0.255, 0.35, 0.50], "vfscan_k_latent": 5, "vfscan_tol": 0.005,
    "vfscan_cap_level": 0.255, "vfscan_low_levels": [0.10, 0.15, 0.20], "vfscan_n_mock": 50, "vfscan_n_ext": 4,
    "vfscan_seed_tags": [96, 196, 97, 197, 98], "vfscan_alpha": 0.05, "vfscan_power": 0.80, "vfscan_max_fail": 5,
    "vfscan_stop_h": 16.0,
}


# =============================================================================================
# data
# =============================================================================================
def load(ctx, P):
    path = ctx.http(P["url"], label="XR22 subgiant catalogue (VizieR J/other/Nat/603.599/table1, CfA mirror)",
                    release="Xiang & Rix 2022", suffix=".tsv")
    lines = [l for l in open(path, encoding="utf-8").read().splitlines() if l and not l.startswith("#")]
    head = lines[0].split("\t")
    rows = [l.split("\t") for l in lines[3:]]           # header, units, dashes
    df = pd.DataFrame(rows, columns=head)
    out = pd.DataFrame({
        "id": pd.to_numeric(df["Id"], errors="coerce"),
        "age": pd.to_numeric(df["Age"], errors="coerce"),
        "eage": pd.to_numeric(df["e_Age"], errors="coerce"),
        "feh": pd.to_numeric(df["[Fe/H]"], errors="coerce"),
        "efeh": pd.to_numeric(df["e_[Fe/H]"], errors="coerce"),
        "afe": pd.to_numeric(df["[alpha/Fe]"].str.strip().replace("", np.nan), errors="coerce"),
        "eafe": pd.to_numeric(df["e_[alpha/Fe]"].str.strip().replace("", np.nan), errors="coerce"),
        "jphi": pd.to_numeric(df["JPHI"], errors="coerce"),
        "mk": pd.to_numeric(df["MKcomb"], errors="coerce"),
    })
    return out


def flags(df, P):
    afe, feh, jphi = df["afe"].to_numpy(), df["feh"].to_numpy(), df["jphi"].to_numpy()
    line = np.where(feh < -0.5, 0.16, -0.16 * feh + 0.08)
    has_a = np.isfinite(afe)
    above = has_a & (afe >= line)
    late = has_a & (jphi > 1500) & (afe < line)
    early = has_a & ~late
    valid = np.isfinite(df["age"].to_numpy()) & (df["eage"].to_numpy() > 0) & np.isfinite(feh)
    s15 = valid & (df["eage"].to_numpy() / df["age"].to_numpy() < P["cut"])
    return {"valid": valid, "s15": s15, "late": late, "early": early, "above": above, "has_a": has_a}


# =============================================================================================
# helpers
# =============================================================================================
class Ctx:
    """Shared fitting context (grid, settings, rng)."""

    def __init__(self, P, step=None):
        self.P = P
        self.grid = m0.Grid(step or P["grid_step"], P["tmax"])
        self.rng = np.random.default_rng(P["seed"])


def onedim(C, age, eage, s15, *, f=1.0, nclass=None, none=False, truncate=True, grid=None, sel="cut",
           ptab=None):
    cells = m0.compress(age, eage, s15=s15, step_a=C.P["grid_step"], nclass=nclass or C.P["nclass"],
                        cut=C.P["cut"], none=none)
    return m0.OneD(grid or C.grid, cells, f=f, truncate=truncate, sel=sel, ptab=ptab)


def fit_mixtures(C, model, ages, weights, kmax, starts_from=None, nstart=None, rng=None):
    """Fit K = 1..kmax; returns dict K -> (theta, nll). starts_from: dict K -> theta (mock fits)."""
    rng = rng or C.rng
    fits = {}
    for K in range(1, kmax + 1):
        if starts_from is not None and K in starts_from:
            starts = m0.perturb(starts_from[K], C.P["mock_extra_starts"], rng)
        else:
            starts = m0.mixture_starts(ages, weights, K, nstart or C.P["nstart"], rng)
        r = model.fit_mixture(K, starts)
        fits[K] = (r.x, float(r.fun))
        model.converged = {**getattr(model, "converged", {}), K: bool(r.success)}
    return fits


def choose_k(fits, n):
    bics = {K: m0.bic(nll, 3 * K - 1, n) for K, (th, nll) in fits.items()}
    return min(bics, key=lambda k: (bics[k], k)), bics


def shape_from_fits(C, model, fits, kbest, ages, weights, starts_from=None, rng=None, nstart=None):
    """Valley analysis with the K = 5 mode-matching rule."""
    P = C.P
    th = fits[kbest][0]
    p = m0.mix_cells(C.grid, th, kbest)
    keep = None
    k5 = None
    k5_conv = None
    if kbest == P["kmax"]:
        K5 = P["kmax"] + 1
        if starts_from is not None and K5 in starts_from:
            starts = m0.perturb(starts_from[K5], P["mock_extra_starts"], rng or C.rng)
        else:
            starts = m0.mixture_starts(ages, weights, K5, (nstart or P["nstart"]) if starts_from is None else 1 + P["mock_extra_starts"], rng or C.rng)
        r5 = model.fit_mixture(K5, starts)
        k5 = r5.x
        k5_conv = bool(r5.success)
        p5 = m0.mix_cells(C.grid, k5, K5)
        pk5 = [C.grid.mid[i] for i in m0.peaks(p5 / C.grid.step, P["prom"])]
        keep = lambda t: any(abs(t - u) <= P["mode_match"] for u in pk5)
    v = m0.valley(C.grid, p, lo=P["valley_lo"], hi=P["valley_hi"], side_mass=P["side_mass"],
                  prom=P["prom"], keep_peaks=keep)
    v["k"] = int(kbest)
    v["cap"] = bool(kbest == P["kmax"])
    v["k5_converged"] = k5_conv
    return v, p, k5


def gauss_ml(x):
    x = np.asarray(x, float)
    n = len(x)
    mu, sd = float(x.mean()), float(x.std())
    return {"n": int(n), "mu": mu, "mu_err": sd / np.sqrt(n), "sigma": sd, "sigma_err": sd / np.sqrt(2 * n)}


def timed(fn):
    t = time.time()
    out = fn()
    return out, time.time() - t


# =============================================================================================
# R1
# =============================================================================================
def r1_data(C, df, F, b, sample):
    P = C.P
    lo, hi = P["r1_bins"][b]
    feh = df["feh"].to_numpy()
    base = F["s15"] if sample == "S15" else F["valid"]
    m = base & (feh >= lo) & (feh < hi)
    age, eage = df["age"].to_numpy()[m], df["eage"].to_numpy()[m]
    model = onedim(C, age, eage, sample == "S15")
    w = model.cells.w
    # per-bin random stream: a bin's starts must not depend on how many draws earlier bins used
    rng = np.random.default_rng([P["seed"], 1000 + b, 0 if sample == "S15" else 1, int(round(C.grid.step * 1000))])
    # amendment 2026-11-15: 40 starts for the R1 data fits (README 2.0, "Fitting")
    fits = fit_mixtures(C, model, model.cells.A, w, P["kmax"], nstart=P["nstart_r1_data"], rng=rng)
    kbest, bics = choose_k(fits, model.cells.nstar)
    v, p, k5 = shape_from_fits(C, model, fits, kbest, model.cells.A, w, rng=rng, nstart=P["nstart_r1_data"])
    starts = {K: th for K, (th, _) in fits.items()}
    if k5 is not None:
        starts[P["kmax"] + 1] = k5
    # r pool from the bin's Full sample
    mf = F["valid"] & (feh >= lo) & (feh < hi)
    rpool = (df["eage"].to_numpy() / df["age"].to_numpy())[mf]
    # null fits
    a0 = model.cells.A
    mu0 = float(np.average(a0, weights=w))
    sd0 = float(np.sqrt(np.average((a0 - mu0) ** 2, weights=w)))
    # 8 starts per null model (README 2.0): 3 deterministic + 5 seeded perturbations of the first
    def null_starts(det):
        extra = m0.perturb(det[0], P["nstart"] - len(det), rng, 0.3)[1:]
        return det + extra
    sn = model.fit_param(m0.skewnorm_cells, null_starts([np.array([mu0, np.log(sd0), 0.0]), np.array([mu0 + sd0, np.log(sd0 * 1.3), -3.0]),
                                                         np.array([mu0 - sd0, np.log(sd0 * 1.3), 3.0])]),
                         [(-5, 25), (np.log(0.1), np.log(20)), (-30, 30)])
    sp = model.fit_param(m0.splitnorm_cells, null_starts([np.array([mu0, np.log(sd0), np.log(sd0)]),
                                                          np.array([mu0 + sd0, np.log(sd0 * 1.5), np.log(sd0 * 0.5)]),
                                                          np.array([mu0 - sd0, np.log(sd0 * 0.5), np.log(sd0 * 1.5)])]),
                         [(-5, 25), (np.log(0.05), np.log(20)), (np.log(0.05), np.log(20))])
    # power model
    t0, a, so = P["power_old"]
    fc = 0.5 * (lo + hi)
    pool_w = (F["early"] & (df["jphi"].to_numpy() > 500) & F["above"])[m].mean()
    wold = max(float(pool_w), P["power_min_wold"])
    edge = P["power_young"][1]
    for _ in range(20):
        q, _, _ = m0.tn_cells(C.grid, t0 + a * fc, so)
        young = ((C.grid.mid >= P["power_young"][0]) & (C.grid.mid < edge)).astype(float)
        pgen = wold * q[0] + (1 - wold) * young / young.sum()
        vtrue = m0.valley(C.grid, pgen, lo=P["valley_lo"], hi=P["valley_hi"], side_mass=P["side_mass"], prom=P["prom"])
        if vtrue["d"] <= P["power_true_d_max"]:
            break
        if edge - P["power_edge_step"] <= P["power_young"][0] + C.grid.step:
            break  # young window would be empty; keep the last non-empty edge (true_d recorded)
        edge -= P["power_edge_step"]
    return {
        "sample": sample, "bin": [lo, hi], "n": int(m.sum()), "ncells": int(len(w)),
        "bic": {str(k): float(v_) for k, v_ in bics.items()}, "shape": v,
        "fits": {str(K): [float(x) for x in th] for K, (th, _) in fits.items()},
        "skewnorm": [float(x) for x in sn.x], "splitnorm": [float(x) for x in sp.x],
        "null_converged": {"skewnorm": bool(sn.success), "splitnorm": bool(sp.success)},
        "mix_converged": {str(k): v_ for k, v_ in model.converged.items()},
        "power_model": {"mu_old": t0 + a * fc, "s_old": so, "w_old": wold, "w_old_raw": float(pool_w),
                        "young": [P["power_young"][0], edge], "true_d": vtrue["d"]},
        "_starts": starts, "_rpool": rpool, "_n": int(m.sum()), "_p": p,
    }


def r1_mock(C, D, kind, mech, rng):
    P = C.P
    s15 = D["sample"] == "S15"
    rp = D["_rpool"]
    if kind == "null_sn":
        loc, lsc, al = D["skewnorm"]
        lat = lambda k: mocks.latent_skewnorm(loc, np.exp(lsc), al, k, rng, P["tmax"])
    elif kind == "null_sp":
        mm, l1, l2 = D["splitnorm"]
        lat = lambda k: mocks.latent_split(mm, np.exp(l1), np.exp(l2), k, rng, P["tmax"])
    else:
        pm = D["power_model"]
        lat = lambda k: mocks.latent_power(pm["mu_old"], pm["s_old"], pm["w_old"], pm["young"][1], k, rng,
                                           lo=pm["young"][0], tmax=P["tmax"])
    draw = lambda k: {"tau": lat(k), "r": rng.choice(rp, size=k)}
    cat = mocks.catalogue(draw, D["_n"], mech, rng, s15=s15, cut=P["cut"], tmax=P["tmax"])
    model = onedim(C, cat["A"], cat["e"], s15)
    fits = fit_mixtures(C, model, model.cells.A, model.cells.w, P["kmax"], starts_from=D["_starts"], rng=rng)
    kbest, _ = choose_k(fits, model.cells.nstar)
    v, _, _ = shape_from_fits(C, model, fits, kbest, model.cells.A, model.cells.w, starts_from=D["_starts"], rng=rng)
    return {"d": v["d"], "valley": v["valley"], "k": v["k"]}


def r1_decide(P, D, res, nmock, qrank=None):
    """Threshold d* and per-bin result from the mock sets of one bin/sample. qrank: rank of q_s
    (default: the 2.1 rule, 3rd smallest of 50 or 2nd smallest of the reduced 30)."""
    if qrank is None:
        qrank = 3 if nmock >= 50 else 2
    q = {}
    fpr = {}
    for kind in ("null_sn", "null_sp"):
        for mech in P["mechs"]:
            ds = sorted(r["d"] for r in res[(kind, mech)] if r["valley"])
            q[f"{kind}_{mech}"] = float(ds[qrank - 1]) if len(ds) >= qrank else P["d_cap"]
    dstar = min([P["d_cap"]] + list(q.values()))
    passes = lambda r: r["valley"] and r["d"] < dstar
    for kind in ("null_sn", "null_sp"):
        for mech in P["mechs"]:
            rr = res[(kind, mech)]
            fpr[f"{kind}_{mech}"] = float(np.mean([passes(r) for r in rr]))
    power = {mech: float(np.mean([passes(r) for r in res[("power", mech)]])) for mech in P["mechs"]}
    resolvable = all(v >= P["power_needed"] for v in power.values())
    sh = D["shape"]
    disjoint = bool(sh["valley"] and sh["d"] < dstar)
    mc = lambda p_: float(np.sqrt(p_ * (1 - p_) / nmock))   # binomial Monte Carlo uncertainty
    return {"fpr_err": {k: mc(v) for k, v in fpr.items()}, "power_err": {k: mc(v) for k, v in power.items()},
            "q": q, "d_star": dstar, "applied": min(q, key=q.get) if dstar < P["d_cap"] else "cap",
            "fpr": fpr, "power": power, "resolvable": resolvable, "almost_disjoint": disjoint,
            "d": sh["d"], "edge": sh["edge"], "valley_t": sh["t"], "nmock": nmock}


def r1_verdict(P, bins):
    res = [b for b in bins if b["resolvable"]]
    disj = [b for b in res if b["almost_disjoint"]]
    if len(res) < P["min_bins"]:
        return "undetermined", None
    edges = [b["edge"] for b in disj if b["edge"] is not None]
    med = float(np.median(edges)) if edges else None
    ok = len(disj) >= P["min_bins"] and med is not None and P["edge_range"][0] <= med <= P["edge_range"][1]
    return ("reproduced" if ok else "not reproduced"), med


# =============================================================================================
# R3/R4 models
# =============================================================================================
def grouped(C, sub, s15, *, f=1.0, feh_err=False, nclass=None, none=False, truncate=True, grid=None,
            sel="cut", ptab=None, slices=None):
    """slices (term E only): [Fe/H] slice bounds; the slice index becomes a cell key (m0.compress)."""
    P = C.P
    sl = None if slices is None else slice_index(sub["feh"].to_numpy(), slices)
    cells = m0.compress(sub["age"].to_numpy(), sub["eage"].to_numpy(), s15=s15, step_a=P["grid_step"],
                        nclass=nclass or P["nclass"], feh=sub["feh"].to_numpy(),
                        efeh=sub["efeh"].to_numpy() if feh_err else None, feh_step=P["feh_step"],
                        nefe=P["nefe"], cut=P["cut"], none=none, sl=sl)
    return m0.Grouped(grid or C.grid, cells, f=f, truncate=truncate, feh_err=feh_err, sel=sel, ptab=ptab)


def slice_index(feh, slices):
    """[Fe/H] slice of each star (lo <= [Fe/H] < hi); a star outside every slice is an error."""
    feh = np.asarray(feh, float)
    out = np.full(len(feh), -1, np.int64)
    for s, (lo, hi) in enumerate(slices):
        out[(feh >= lo) & (feh < hi)] = s
    if (out < 0).any():
        raise ValueError(f"{int((out < 0).sum())} stars outside the [Fe/H] slices")
    return out


def seq_starts(C, th=None, rng=None):
    t0, a, s = C.P["seq_start"]
    base = np.array([t0, a, np.log(s)]) if th is None else np.asarray(th, float)
    return m0.perturb(base, C.P["nstart"] - 1 if th is None else C.P["mock_extra_starts"], rng or C.rng, 0.3)


def fit_seq(C, model, th=None, rng=None):
    r = model.fit_seq(seq_starts(C, th, rng))
    se, _ = m0.hessian_se(model.seq_negll, r.x)
    t0, a, ls = r.x
    s = float(np.exp(ls))
    return {"tau0": float(t0), "a": float(a), "sigma": s, "tau0_err": float(se[0]), "a_err": float(se[1]),
            "sigma_err": float(se[2] * s), "span": float(abs(a) * C.P["span_dex"]), "nll": float(r.fun),
            "n": int(model.c.nstar), "converged": bool(r.success), "_x": r.x}


def fit_degenerate(sub):
    from scipy.optimize import minimize
    A, e, fe = sub["age"].to_numpy(), sub["eage"].to_numpy(), sub["feh"].to_numpy()

    def nll(th):
        t0, a, ls = th
        v = np.exp(2 * ls) + e ** 2
        r = A - t0 - a * fe
        return 0.5 * np.sum(r * r / v + np.log(2 * np.pi * v))
    r = minimize(nll, [9.38, -3.8, np.log(0.8)], method="L-BFGS-B")
    return {"tau0": float(r.x[0]), "a": float(r.x[1]), "sigma": float(np.exp(r.x[2]))}


def mix_starts(C, seq, th=None, rng=None):
    """Mock fits: th plus 2 perturbations. Data fits: 8 starts around seq; with th also given
    (the f-sensitivity data fits), th is added as a ninth start."""
    rng = rng or C.rng
    if th is not None and seq is None:
        return m0.perturb(np.asarray(th, float), C.P["mock_extra_starts"], rng, 0.2)
    base = np.array([seq["tau0"], seq["a"], np.log(max(seq["sigma"], 0.3)), 5.0, 0.0, np.log(2.0), -1.0])
    starts = list(m0.perturb(base, C.P["nstart"] - 1, rng, 0.3))
    if th is not None:
        starts.append(np.asarray(th, float))
    return starts


def fit_mixB(C, model, seq=None, th=None, rng=None):
    r = model.fit_mix(mix_starts(C, seq, th, rng))
    se, _ = m0.hessian_se(model.mix_negll, r.x)
    t0, a, ls, b0, b1, lsb, eta = r.x
    s = float(np.exp(ls))
    return {"tau0": float(t0), "a": float(a), "sigma": s, "sigma_err": float(se[2] * s),
            "b0": float(b0), "b1": float(b1), "s_bg": float(np.exp(lsb)), "f_bg": float(1 / (1 + np.exp(-eta))),
            "nll": float(r.fun), "n": int(model.c.nstar), "converged": bool(r.success), "_x": r.x}


# =============================================================================================
# main
# =============================================================================================
def main(ctx):
    P = dict(PARAMS)
    parts = list(P["parts"])
    if not parts or any(x not in ("orig", "sel", "selfit", "err", "errcal", "errmm", "floor", "floor2", "floor3", "kfree",
                                  "vfnull", "vfscan") for x in parts):
        raise ValueError("PARAMS['parts'] must be a non-empty subset of ['orig', 'sel', 'selfit', 'err', 'errcal', "
                         f"'errmm', 'floor', 'floor2', 'floor3', 'kfree', 'vfnull', 'vfscan'], got {parts}")
    if "selfit" in parts and len(parts) > 1:
        raise ValueError("PARAMS['parts'] = ['selfit'] runs alone (it reads r1_sel.json and keeps its own records)")
    if "err" in parts and len(parts) > 1:
        raise ValueError("PARAMS['parts'] = ['err'] runs alone (it reads r1_sel.json and r1_selfit.json and keeps "
                         "its own records)")
    if "errcal" in parts and len(parts) > 1:
        raise ValueError("PARAMS['parts'] = ['errcal'] runs alone (it reads r1_sel.json, r1_selfit.json and r1_err.json "
                         "and keeps its own records)")
    if "errmm" in parts and len(parts) > 1:
        raise ValueError("PARAMS['parts'] = ['errmm'] runs alone (it reads r1_sel.json, r1_selfit.json, r1_err.json and "
                         "r1_errcal.json and keeps its own records)")
    if "floor" in parts and len(parts) > 1:
        raise ValueError("PARAMS['parts'] = ['floor'] runs alone (it reads r1_selfit.json, r1_err.json, r1_errcal.json "
                         "and r1_errmm.json and keeps its own records)")
    if "kfree" in parts and len(parts) > 1:
        raise ValueError('R1-KFREE runs alone: "parts": ["kfree"] (README 2.13)')
    if "vfnull" in parts and len(parts) > 1:
        raise ValueError('R1-VFNULL runs alone: "parts": ["vfnull"] (README 2.14)')
    if "vfscan" in parts and len(parts) > 1:
        raise ValueError('R1-VFSCAN runs alone: "parts": ["vfscan"] (README 2.15)')
    if "floor3" in parts and len(parts) > 1:
        raise ValueError('R1-FLOOR3 runs alone: "parts": ["floor3"] (README 2.12)')
    if "floor2" in parts and len(parts) > 1:
        raise ValueError("PARAMS['parts'] = ['floor2'] runs alone (it reads r1_errcal.json and r1_floor.json and keeps "
                         "its own records)")
    out = {}
    if "orig" in parts:
        out = main_orig(ctx, P)
    if "sel" in parts:
        sel = main_sel(ctx, P)
        out = sel if not out else {"orig": out, "sel": sel}
    if "selfit" in parts:
        out = main_selfit(ctx, P)
    if "err" in parts:
        out = main_err(ctx, P)
    if "errcal" in parts:
        out = main_errcal(ctx, P)
    if "errmm" in parts:
        out = main_errmm(ctx, P)
    if "floor" in parts:
        out = main_floor(ctx, P)
    if "floor2" in parts:
        out = main_floor2(ctx, P)
    if "floor3" in parts:
        out = main_floor3(ctx, P)
    if "kfree" in parts:
        out = main_kfree(ctx, P)
    if "vfnull" in parts:
        out = main_vfnull(ctx, P)
    if "vfscan" in parts:
        out = main_vfscan(ctx, P)
    return out


def main_orig(ctx, P):
    """The pre-registered pipeline of README 2.0-2.4 (unchanged)."""
    t_start = time.time()
    C = Ctx(P)
    df = load(ctx, P)
    F = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh, jphi, afe = df["feh"].to_numpy(), df["jphi"].to_numpy(), df["afe"].to_numpy()

    # ---------------- checks
    assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    assert df["id"].is_unique, "Id not unique"
    jmed = float(np.nanmedian(jphi))
    assert P["jphi_median_range"][0] <= jmed <= P["jphi_median_range"][1], f"median JPHI {jmed}"
    v = F["valid"]
    rel = E_all[v] / A_all[v]
    checks = {
        "n_rows": int(len(df)), "id_unique": True, "jphi_median": jmed,
        "n_valid": int(v.sum()), "n_s15": int(F["s15"].sum()), "n_blank_alpha": int((~F["has_a"]).sum()),
        "corr_relerr_age": float(np.corrcoef(rel, A_all[v])[0, 1]),
        "median_relerr": float(np.median(rel)),
        "frac_age_gt_13p8_all": float(np.mean(A_all[v] > P["universe"])),
    }
    ctx.log(f"checks: {checks}")

    # ---------------- R5/R6 and eq. 1 cross-fractions (cheap)
    s15 = F["s15"]
    cross = {"late_older_8": float(np.mean(A_all[s15 & F["late"]] > 8.0)),
             "early_younger_8": float(np.mean(A_all[s15 & F["early"]] < 8.0)),
             "n_late": int((s15 & F["late"]).sum()), "n_early": int((s15 & F["early"]).sum())}
    ha, hf = P["hist_age"], P["hist_feh"]
    aedges = np.arange(ha[0], ha[1] + 1e-9, ha[2])
    fedges = np.arange(hf[0], hf[1] + 1e-9, hf[2])
    hists = {}
    for name, m in {"all": s15, "late": s15 & F["late"], "early_hiJ": s15 & F["early"] & (jphi > 500),
                    "early_loJ": s15 & F["early"] & (jphi <= 500)}.items():
        H, _, _ = np.histogram2d(feh[m], A_all[m], bins=[fedges, aedges])
        hists[name] = H.astype(int).tolist()
    r6 = {}
    rng6 = np.random.default_rng(P["seed"] + 6)
    for name, m in {"loJ": s15 & F["early"] & (jphi < 500), "hiJ": s15 & F["early"] & (jphi > 500)}.items():
        mm = m & (feh > P["r6_feh"][0]) & (feh < P["r6_feh"][1])
        x = A_all[mm]
        boots = np.array([np.percentile(rng6.choice(x, len(x)), [5, 10]) for _ in range(P["n_boot_r6"])])
        r6[name] = {"n": int(len(x)), "p5": float(np.percentile(x, 5)), "p10": float(np.percentile(x, 10)),
                    "p5_err": float(boots[:, 0].std()), "p10_err": float(boots[:, 1].std())}
    mpk = s15 & F["early"] & (jphi > 500)
    hh, ee = np.histogram(A_all[mpk], bins=aedges)
    r6["peak_hiJ_observed"] = float(0.5 * (ee[hh.argmax()] + ee[hh.argmax() + 1]))
    ctx.save("r56", {"cross_fractions": cross, "r6": r6, "hist": {"age_edges": aedges.tolist(), "feh_edges": fedges.tolist(), **hists}})

    # ---------------- R2
    def r2_sel(base, early=True, jcut=P["r2_jphi"]):
        m = base & (jphi > jcut) & (feh > P["r2_feh"][0]) & (feh < P["r2_feh"][1])
        return m & F["early"] if early else m
    prim = r2_sel(s15)
    r2 = {"primary": gauss_ml(A_all[prim])}
    r2["primary"]["frac_gt_13p8"] = float(np.mean(A_all[prim] > P["universe"]))
    r2["primary"]["frac_gt_18"] = float(np.mean(A_all[prim] > 18.0))
    mu = r2["primary"]["mu"]
    r2["verdict"] = "reproduced" if P["r2_range"][0] <= mu <= P["r2_range"][1] else "not reproduced"
    sens = {"no_early_filter": gauss_ml(A_all[r2_sel(s15, early=False)]),
            "full": gauss_ml(A_all[r2_sel(F["valid"])])}
    for jc in P["r2_jphi_alt"]:
        sens[f"jphi_{int(jc)}"] = gauss_ml(A_all[r2_sel(s15, jcut=jc)])
    for cu in P["r2_cut_alt"]:
        base = F["valid"] & (E_all / np.where(A_all > 0, A_all, np.nan) < cu)
        sens[f"cut_{cu:.2f}"] = gauss_ml(A_all[r2_sel(base)])
    # deconvolved latent Gaussian (M0, K = 1) and checks
    def deconv(step=None, nclass=None, none=False, truncate=True, sample="S15"):
        CC = C if step is None else Ctx(P, step)
        base = s15 if sample == "S15" else F["valid"]
        m = r2_sel(base)
        mod = onedim(CC, A_all[m], E_all[m], sample == "S15", nclass=nclass, none=none, truncate=truncate, grid=CC.grid)
        fits = fit_mixtures(CC, mod, mod.cells.A, mod.cells.w, 1)
        th = fits[1][0]
        return {"mu": float(th[0]), "sigma": float(np.exp(th[1]))}
    sens["deconvolved"] = deconv()
    sens["deconvolved_full"] = deconv(sample="Full")
    r2_checks = {"grid_0p02": deconv(step=P["grid_check_step"]), "nclass_40": deconv(nclass=P["nclass_check"]),
                 "no_compression": deconv(none=True), "untruncated": deconv(truncate=False),
                 "full_nclass_40": deconv(nclass=P["nclass_check"], sample="Full"),
                 "full_no_compression": deconv(none=True, sample="Full")}
    r2["sensitivity"] = sens
    r2["checks"] = r2_checks
    env = {"mist": P["env_mist"], "alpha": P["env_alpha"],
           "quadrature": [float(np.hypot(P["env_mist"], a)) for a in P["env_alpha"]],
           "chen_shift_at_mu": float(P["env_chen_frac"] * mu), "margin_to_big_bang": float(P["universe"] - mu),
           "listed_without_shift": ["LAMOST [Fe/H]/Teff offsets", "Gaia EDR3 parallax zero point (-17 to -21 uas)"]}
    r2["envelope"] = env
    ctx.save("r2", r2)
    ctx.log(f"R2: mu = {mu:.2f} -> {r2['verdict']}")

    # ---------------- R3/R4 data fits
    win = (feh > P["seq_feh"][0]) & (feh < P["seq_feh"][1])
    selA_full = F["valid"] & F["above"] & (jphi > P["seq_jphi"]) & win
    selA = selA_full & s15
    selB_full = F["valid"] & F["early"] & (jphi > P["seq_jphi"]) & win
    selB = selB_full & s15
    sel2e = s15 & F["early"] & win
    subA, subAf, subB, subBf, sub2e = (df[m] for m in (selA, selA_full, selB, selB_full, sel2e))
    modA = grouped(C, subA, True)
    seqA = fit_seq(C, modA)
    r34 = {"sampleA": {k: v_ for k, v_ in seqA.items() if not k.startswith("_")}}
    r34["sampleA"]["degenerate"] = fit_degenerate(subA)
    # error-scale factor
    lb = P["late_bins"]
    ratios = []
    for lo in np.arange(lb[0], lb[1] - 1e-9, lb[2]):
        mm = F["valid"] & F["late"] & (feh >= lo) & (feh < lo + lb[2]) & (A_all - 2 * E_all > 0) & (A_all + 2 * E_all < P["tmax"])
        if mm.sum() > 50:
            ratios.append({"bin": [float(lo), float(lo + lb[2])], "ratio": float(A_all[mm].std() / np.sqrt(np.mean(E_all[mm] ** 2))), "n": int(mm.sum())})
    f_i = min(r["ratio"] for r in ratios)
    f_ii = float(np.sqrt(1 + seqA["sigma"] ** 2 / np.mean(subA["eage"].to_numpy() ** 2)))
    f_max = float(min(f_i, f_ii))
    r34["error_scale"] = {"late_ratios": ratios, "f_i": f_i, "f_ii": f_ii, "f_max": f_max, "f_min": P["f_min"]}
    ctx.log(f"R3/R4 sample A: {r34['sampleA']}; f_max = {f_max:.3f}")

    t_rob = time.time()
    sensA = {}
    sensA["full"] = fit_seq(C, grouped(C, subAf, False))
    sensA["feh_err"] = fit_seq(C, grouped(C, subA, True, feh_err=True))
    sensA["feh_err_full"] = fit_seq(C, grouped(C, subAf, False, feh_err=True))
    sensA["f_min"] = fit_seq(C, grouped(C, subA, True, f=P["f_min"]))
    sensA["f_max"] = fit_seq(C, grouped(C, subA, True, f=f_max))
    sensA["full_f_min"] = fit_seq(C, grouped(C, subAf, False, f=P["f_min"]))
    sensA["full_f_max"] = fit_seq(C, grouped(C, subAf, False, f=f_max))
    for tcut in P["span_trunc"]:
        sensA[f"feh_lt_{tcut}"] = fit_seq(C, grouped(C, subA[subA["feh"] < tcut], True))
    sensA["edge_drop"] = fit_seq(C, grouped(C, subA[subA["age"] + 2 * subA["eage"] < P["tmax"]], True))
    sensA["untruncated"] = fit_seq(C, grouped(C, subA, True, truncate=False))
    Cg = Ctx(P, P["grid_check_step"])
    sensA["grid_0p02"] = fit_seq(Cg, grouped(Cg, subA, True, grid=Cg.grid))
    sensA["nclass_40"] = fit_seq(C, grouped(C, subA, True, nclass=P["nclass_check"]))
    sensA["no_compression"] = fit_seq(C, grouped(C, subA, True, none=True))
    sensA["full_nclass_40"] = fit_seq(C, grouped(C, subAf, False, nclass=P["nclass_check"]))
    sensA["full_no_compression"] = fit_seq(C, grouped(C, subAf, False, none=True))
    r34["sampleA_sensitivity"] = {k: {kk: vv for kk, vv in v_.items() if not kk.startswith("_")} for k, v_ in sensA.items()}
    fig2e = fit_seq(C, grouped(C, sub2e, True))
    r34["fig2e"] = {k: v_ for k, v_ in fig2e.items() if not k.startswith("_")}
    r34["fig2e"]["degenerate"] = fit_degenerate(sub2e)
    # bootstrap of sigma_sel
    rngb = np.random.default_rng(P["seed"] + 34)
    boots = []
    for _ in range(P["n_boot"]):
        bs = subA.iloc[rngb.integers(0, len(subA), len(subA))]
        boots.append(fit_seq(C, grouped(C, bs, True), th=seqA["_x"])["sigma"])
    r34["sampleA"]["sigma_boot_sd"] = float(np.std(boots))
    # sample B mixture
    modB = grouped(C, subB, True)
    mixB = fit_mixB(C, modB, seq=seqA)
    # data fits: 8 starts (README 2.0) plus the f = 1 optimum
    mixB_f = {"f_min": fit_mixB(C, grouped(C, subB, True, f=P["f_min"]), seq=seqA, th=mixB["_x"]),
              "f_max": fit_mixB(C, grouped(C, subB, True, f=f_max), seq=seqA, th=mixB["_x"])}
    r34["robustness_refit_h"] = (time.time() - t_rob) / 3600
    ctx.save("r34_partial", {**r34, "sampleB": {k: v_ for k, v_ in mixB.items() if not k.startswith("_")}})
    ctx.log(f"sample B mixture: {mixB['sigma']:.3f} +- {mixB['sigma_err']:.3f}")

    # ---------------- R7
    r7 = []
    hiJ = s15 & F["early"] & (jphi > P["seq_jphi"])
    r7_samples = {"sampleA": selA}
    for al in P["r7_alpha"]:
        r7_samples[f"alpha_gt_{al:.2f}"] = hiJ & (afe > al)
    for name, m in r7_samples.items():
        for fc in (None, P["r7_feh_cut"]):
            mm = m & (feh < fc) if fc is not None else m
            for f in (P["f_min"], 1.0, f_max):
                mod = onedim(C, A_all[mm], E_all[mm], True, f=f)
                fits = fit_mixtures(C, mod, mod.cells.A, mod.cells.w, P["kmax"], nstart=P["nstart_r1_data"])
                kb, _ = choose_k(fits, mod.cells.nstar)
                p = m0.mix_cells(C.grid, fits[kb][0], kb)
                q = m0.quantile_cells(C.grid, p, [0.025, 0.5, 0.975])
                r7.append({"sample": name, "feh_lt": fc, "f": float(f), "n": int(mm.sum()), "k": int(kb),
                           "median": q[1], "width95": q[2] - q[0],
                           "max_frac_window": m0.max_window(C.grid, p, P["r7_window"])})
    ctx.save("r7", {"rows": r7, "miglio_95": P["miglio_95"]})
    ctx.log("R7 done")

    # ---------------- R1 data fits
    r1d = {}
    for sample in ("S15", "Full"):
        for b in range(len(P["r1_bins"])):
            r1d[(sample, b)] = r1_data(C, df, F, b, sample)
            ctx.log(f"R1 data {sample} bin {b}: K={r1d[(sample, b)]['shape']['k']} d={r1d[(sample, b)]['shape']['d']:.3f} "
                    f"power-model true d={r1d[(sample, b)]['power_model']['true_d']:.3f}")
    Cc = Ctx(P, P["grid_check_step"])
    r1_check = r1_data(Cc, df, F, P["r1_check_bin"], "S15")["shape"]

    # ---------------- mock sets
    sets = []
    for key, D in r1d.items():
        for kind in ("null_sn", "null_sp", "power"):
            for mech in P["mechs"]:
                sets.append(("R1", key, kind, mech))
    for mech in P["mechs"]:
        sets.append(("A_rec", None, "rec", mech))
        sets.append(("B_id", None, "id", mech))
        sets.append(("B_mis", None, "mis", mech))

    # background empirical fits for misspecification mocks
    bgsel = F["valid"] & F["early"] & (jphi > P["seq_jphi"]) & ~F["above"] & F["has_a"]
    bgfits = []
    for lo, hi in P["bg_slices"]:
        mm = bgsel & (feh >= lo) & (feh < hi)
        mod = onedim(C, A_all[mm], E_all[mm], False)
        fits = fit_mixtures(C, mod, mod.cells.A, mod.cells.w, P["kmax"], nstart=P["nstart_r1_data"])
        kb, _ = choose_k(fits, mod.cells.nstar)
        mu_, s_, w_ = m0.mix_unpack(fits[kb][0], kb)
        rp_slice = (E_all / A_all)[F["valid"] & F["early"] & (jphi > P["seq_jphi"]) & (feh >= lo) & (feh < hi)]
        bgfits.append({"slice": [lo, hi], "mu": mu_, "s": s_, "w": w_, "feh": feh[mm], "rpool": rp_slice})

    parA = subAf[["feh"]].assign(r=subAf["eage"] / subAf["age"]).to_numpy()
    parB = subBf[["feh"]].assign(r=subBf["eage"] / subBf["age"]).to_numpy()
    nA, nB = len(subA), len(subB)

    def run_one(s, rng):
        tag, key, kind, mech = s
        if tag == "R1":
            return r1_mock(C, r1d[key], kind, mech, rng)
        if tag == "A_rec":
            t0, a, ls = seqA["_x"]
            def draw(k):
                rows = parA[rng.integers(0, len(parA), k)]
                tau = _seq_latent(rows[:, 0], t0, a, np.exp(ls), rng, P["tmax"])
                return {"tau": tau, "r": rows[:, 1], "feh": rows[:, 0]}
            cat = mocks.catalogue(draw, nA, mech, rng, s15=True, cut=P["cut"], tmax=P["tmax"])
            sub = pd.DataFrame({"age": cat["A"], "eage": cat["e"], "feh": cat["feh"], "efeh": 0.0})
            fit = fit_seq(C, grouped(C, sub, True), th=seqA["_x"], rng=rng)
            return {"sigma": fit["sigma"], "a": fit["a"], "tau0": fit["tau0"]}
        # sample B mocks
        t0, a, ls, b0, b1, lsb, eta = mixB["_x"]
        fb = 1 / (1 + np.exp(-eta))
        def draw(k):
            bg = rng.random(k) < fb
            out_tau = np.empty(k)
            out_r = np.empty(k)
            out_f = np.empty(k)
            rows = parB[rng.integers(0, len(parB), k)]
            ko = ~bg
            out_f[ko] = rows[ko, 0]
            out_r[ko] = rows[ko, 1]
            out_tau[ko] = _seq_latent(rows[ko, 0], t0, a, np.exp(ls), rng, P["tmax"])
            nb = int(bg.sum())
            if kind == "id":
                out_f[bg] = rows[bg, 0]
                out_r[bg] = rows[bg, 1]
                out_tau[bg] = _seq_latent(rows[bg, 0], b0, b1, np.exp(lsb), rng, P["tmax"])
            else:
                allf = np.concatenate([g["feh"] for g in bgfits])
                fsel = rng.choice(allf, nb)
                tb = np.empty(nb)
                rb = np.empty(nb)
                for g in bgfits:
                    mm = (fsel >= g["slice"][0]) & (fsel < g["slice"][1])
                    kk = int(mm.sum())
                    if kk:
                        tb[mm] = mocks.latent_mixture(g["mu"], g["s"], g["w"], kk, rng, P["tmax"])
                        rb[mm] = rng.choice(g["rpool"], kk)
                out_f[bg], out_tau[bg], out_r[bg] = fsel, tb, rb
                # old-sequence stars take r from the Full stars of their slice
                for g in bgfits:
                    mm = ko & (out_f >= g["slice"][0]) & (out_f < g["slice"][1])
                    if mm.any():
                        out_r[mm] = rng.choice(g["rpool"], int(mm.sum()))
            return {"tau": out_tau, "r": out_r, "feh": out_f}
        cat = mocks.catalogue(draw, nB, mech, rng, s15=True, cut=P["cut"], tmax=P["tmax"])
        sub = pd.DataFrame({"age": cat["A"], "eage": cat["e"], "feh": cat["feh"], "efeh": 0.0})
        fit = fit_mixB(C, grouped(C, sub, True), th=mixB["_x"], rng=rng)
        return {"sigma": fit["sigma"]}

    # phase B: first mock of every set, timing, budget
    results = {s: [] for s in sets}
    rngs = {s: np.random.default_rng([P["seed"], i]) for i, s in enumerate(sets)}
    tfirst = {}
    for s in sets:
        out, dt = timed(lambda: run_one(s, rngs[s]))
        results[s].append(out)
        tfirst[s] = dt
    proj = sum(P["n_mock"] * tfirst[s] for s in sets) / 3600
    nmock = P["n_mock"]
    mode = "full"
    if proj > P["budget_h"]:
        nmock = P["n_mock_reduced"]
        proj2 = sum(nmock * tfirst[s] for s in sets) / 3600
        mode = "reduced" + (" (background, above budget)" if proj2 > P["budget_bg_h"] else "")
    ctx.log(f"mock projection {proj:.2f} h at {P['n_mock']} per set -> using {nmock} per set ({mode})")
    t_m = time.time()
    for s in sets:
        while len(results[s]) < nmock:
            results[s].append(run_one(s, rngs[s]))
    mock_info = {"projection_h_at_50": proj, "n_per_set": nmock, "mode": mode,
                 "elapsed_h": (time.time() - t_m) / 3600, "n_sets": len(sets)}

    # ---------------- R1 decisions
    r1 = {"bins": {}, "verdict": {}, "check_grid_0p02_bin": r1_check}
    for sample in ("S15", "Full"):
        bins = []
        for b in range(len(P["r1_bins"])):
            D = r1d[(sample, b)]
            res = {(kind, mech): results[("R1", (sample, b), kind, mech)] for kind in ("null_sn", "null_sp", "power") for mech in P["mechs"]}
            dec = r1_decide(P, D, res, nmock)
            dec.update({"bin": D["bin"], "n": D["n"], "k": D["shape"]["k"], "cap": D["shape"]["cap"],
                        "peaks": D["shape"]["peaks"], "power_model": D["power_model"], "bic": D["bic"]})
            bins.append(dec)
        verdict, med = r1_verdict(P, bins)
        r1["bins"][sample] = bins
        r1["verdict"][sample] = {"verdict": verdict, "median_edge": med}
    r1["robust"] = r1["verdict"]["S15"]["verdict"] == r1["verdict"]["Full"]["verdict"]
    r1["latent_density"] = {f"{s}_{b}": (r1d[(s, b)]["_p"] / C.grid.step).round(5).tolist() for (s, b) in r1d}
    r1["grid_mid"] = C.grid.mid.round(3).tolist()
    ctx.save("r1", r1)

    # ---------------- R3/R4 decisions
    def bias(vals, true):
        v_ = np.asarray(vals) - true
        return {"bias": float(v_.mean()), "mc_err": float(v_.std(ddof=1) / np.sqrt(len(v_)))}
    rec = {}
    for mech in P["mechs"]:
        rr = results[("A_rec", None, "rec", mech)]
        bs = bias([r["sigma"] for r in rr], seqA["sigma"])
        ba = bias([r["a"] for r in rr], seqA["a"])
        ok = abs(bs["bias"]) <= P["rec_tol_sigma"] and abs(ba["bias"]) <= P["rec_tol_a"]
        near = (abs(abs(bs["bias"]) - P["rec_tol_sigma"]) <= bs["mc_err"]) or (abs(abs(ba["bias"]) - P["rec_tol_a"]) <= ba["mc_err"])
        rec[mech] = {"sigma": bs, "a": ba, "pass": bool(ok), "near_tolerance": bool(near)}
    rtau_only_fail = bool(rec["rA"]["pass"] and not rec["rtau"]["pass"])
    if rec["rA"]["pass"]:
        primary, primary_name = seqA, "S15" + (" (flag: e = r*tau recovery failed)" if rtau_only_fail else "")
    elif rec["rtau"]["pass"]:
        primary, primary_name = sensA["full"], "Full (S15 not robust: rA recovery failed)"
    else:
        primary, primary_name = None, "cannot determine (recovery failed)"
    lo_s, hi_s = P["span_range"]
    span_ok = lambda fit: lo_s <= fit["span"] <= hi_s
    sig_ok = lambda fit: abs(fit["sigma"] - P["sigma_paper"]) <= P["sigma_tol"]
    if primary is None:
        R3 = R4 = "cannot determine"
        r3_rob = r4_rob = False
    else:
        R3 = "reproduced" if span_ok(primary) else "not reproduced"
        R4 = "reproduced" if sig_ok(primary) else "not reproduced"
        if primary is seqA:
            r3_set = [sensA["full"], sensA["feh_err"], sensA["f_min"], sensA["f_max"]]
            r4_set = [sensA["full"], sensA["feh_err"]]
        else:   # Full primary: its own variants (clarification 2026-11-15, README 2.3)
            r3_set = [sensA["feh_err_full"], sensA["full_f_min"], sensA["full_f_max"]]
            r4_set = [sensA["feh_err_full"]]
        r3_rob = all(span_ok(x) for x in r3_set)
        r4_rob = all(sig_ok(x) for x in r4_set)
    def label(v_, rob):
        return v_ + ("" if v_ != "reproduced" else (", robust" if rob else ", not robust"))
    # intrinsic scatter (sample B)
    bsets = {}
    for kind in ("id", "mis"):
        for mech in P["mechs"]:
            bb = bias([r["sigma"] for r in results[("B_" + kind, None, kind, mech)]], mixB["sigma"])
            bb["near_tolerance"] = bool(abs(abs(bb["bias"]) - P["rec_tol_sigma"]) <= bb["mc_err"])
            bsets[f"{kind}_{mech}"] = bb
    sd_id = float(np.std([r["sigma"] for mech in P["mechs"] for r in results[("B_id", None, "id", mech)]], ddof=1))
    def intrinsic(fit):
        se = max(fit["sigma_err"], sd_id)   # reported even when the bias rule decides
        if any(abs(b_["bias"]) > P["rec_tol_sigma"] for b_ in bsets.values()):
            return "cannot determine", se
        z = P["z_one_sided"]
        if fit["sigma"] + z * se < P["sigma_paper"]:
            return "confirmed", se
        if fit["sigma"] - z * se >= P["sigma_paper"]:
            return "not confirmed", se
        return "cannot determine", se
    vB, seB = intrinsic(mixB)
    vB_f = {k: intrinsic(v_)[0] for k, v_ in mixB_f.items()}
    r34.update({
        "sampleB": {k: v_ for k, v_ in mixB.items() if not k.startswith("_")},
        "sampleB_f": {k: {kk: vv for kk, vv in v_.items() if not kk.startswith("_")} for k, v_ in mixB_f.items()},
        "sampleB_mock_bias": bsets, "sampleB_sd_id": sd_id, "sampleB_se_used": seB,
        "recovery": rec, "primary": primary_name,
        "verdict": {"R3": label(R3, r3_rob), "R4": label(R4, r4_rob),
                    "intrinsic": vB, "intrinsic_f": vB_f,
                    "intrinsic_robust": bool(vB == vB_f["f_min"] == vB_f["f_max"])},
    })
    ctx.save("r34", r34)

    summary = {
        "R1": r1["verdict"], "R1_robust": r1["robust"],
        "R2": {"verdict": r2["verdict"], "mu": r2["primary"]["mu"], "sigma": r2["primary"]["sigma"], "n": r2["primary"]["n"]},
        "R3": r34["verdict"]["R3"], "R4": r34["verdict"]["R4"], "R34_primary": r34["primary"],
        "intrinsic": {"verdict": vB, "robust": r34["verdict"]["intrinsic_robust"], "sigma_int": mixB["sigma"], "se": seB},
        "sampleA": {k: r34["sampleA"][k] for k in ("tau0", "a", "sigma", "span", "n")},
        "f_max": f_max, "checks": checks, "mocks": mock_info,
        "runtime_h": (time.time() - t_start) / 3600, "params": P,
    }
    ctx.save("summary", summary)
    return summary


def _seq_latent(fe, t0, a, s, rng, tmax):
    """Truncated normal latent ages on (0, tmax) with star-specific means t0 + a fe (inverse CDF,
    so a mean far outside the interval cannot stall the sampler)."""
    from scipy.stats import truncnorm
    mu = t0 + a * np.asarray(fe, float)
    lo, hi = (0.0 - mu) / s, (tmax - mu) / s
    return truncnorm.rvs(lo, hi, loc=mu, scale=s, size=len(mu), random_state=rng)


# =============================================================================================
# R-SEL re-test (README 2.5, T-031)
# =============================================================================================
TERM_MODE = {"E": "emp", "N": "none"}
R1_SEL_MODE = {"S15E": "emp", "S15N": "none", "Full": "none"}


def r1_power_model_sel(C, fc, raw, floor):
    """SEL-3 power model: old weight max(raw, floor); young edge from the edge loop."""
    P = C.P
    t0, a, so = P["power_old"]
    wold = max(float(raw), float(floor))
    q, _, _ = m0.tn_cells(C.grid, t0 + a * fc, so)

    def gen(edge):
        young = ((C.grid.mid >= P["power_young"][0]) & (C.grid.mid < edge)).astype(float)
        return wold * q[0] + (1 - wold) * young / young.sum()

    def evaluate(edge):
        v = m0.valley(C.grid, gen(edge), lo=P["valley_lo"], hi=P["valley_hi"], side_mass=P["side_mass"],
                      prom=P["prom"])
        return v["valley"], v["d"]
    loop = selaux.edge_loop(evaluate, start=P["power_young"][1], step=P["power_edge_step"],
                            stop=P["sel_edge_min"], dmax=P["power_true_d_max"])
    return {"mu_old": t0 + a * fc, "s_old": so, "w_old": wold, "w_old_raw": float(raw), "floor": float(floor),
            "young": [P["power_young"][0], loop["edge"]], "true_d": loop["true_d"], "valid": loop["valid"],
            "invalid_reason": loop["reason"], "edge_trace": loop["trace"]}


def r1_data_sel(C, df, F, b, variant, coef):
    """R1-SEL data fit of one bin and variant (S15E, S15N, Full): the 2.1 fits (40 starts, K = 5
    rule, the two null families) with the variant's denominator, and the power models at the
    primary and the sensitivity floor (SEL-3). Random stream as 2.0 with sample codes
    0 = S15 term E, 1 = Full, 2 = S15 term N."""
    P = C.P
    lo, hi = P["r1_bins"][b]
    feh = df["feh"].to_numpy()
    s15 = variant != "Full"
    base = F["s15"] if s15 else F["valid"]
    m = base & (feh >= lo) & (feh < hi)
    age, eage = df["age"].to_numpy()[m], df["eage"].to_numpy()[m]
    model = onedim(C, age, eage, s15, sel=R1_SEL_MODE[variant], ptab=coef if variant == "S15E" else None)
    w = model.cells.w
    rng = np.random.default_rng([P["seed"], 1000 + b, selaux.R1_CODES[variant], int(round(C.grid.step * 1000))])
    fits = fit_mixtures(C, model, model.cells.A, w, P["kmax"], nstart=P["nstart_r1_data"], rng=rng)
    kbest, bics = choose_k(fits, model.cells.nstar)
    v, p, k5 = shape_from_fits(C, model, fits, kbest, model.cells.A, w, rng=rng, nstart=P["nstart_r1_data"])
    starts = {K: th for K, (th, _) in fits.items()}
    if k5 is not None:
        starts[P["kmax"] + 1] = k5
    sn, sp = r1_null_fits(P, model, rng)
    conv = {str(k): v_ for k, v_ in model.converged.items()}
    del model
    fc = 0.5 * (lo + hi)
    raw = float((F["early"] & (df["jphi"].to_numpy() > 500) & F["above"])[m].mean())
    pms = {"primary": r1_power_model_sel(C, fc, raw, P["sel_power_floor"]),
           "sens": r1_power_model_sel(C, fc, raw, P["sel_power_floor_sens"])}
    return {
        "variant": variant, "bin": [lo, hi], "n": int(m.sum()), "ncells": int(len(w)),
        "bic": {str(k): float(v_) for k, v_ in bics.items()}, "shape": v,
        "fits": {str(K): [float(x) for x in th] for K, (th, _) in fits.items()},
        "skewnorm": [float(x) for x in sn.x], "splitnorm": [float(x) for x in sp.x],
        "null_converged": {"skewnorm": bool(sn.success), "splitnorm": bool(sp.success)},
        "mix_converged": conv, "power_models": pms,
        "_starts": starts, "_n": int(m.sum()), "_p": p,
    }


def r1_null_fits(P, model, rng):
    """The two unimodal null families of the R1 data fit (README 2.0/2.1; R1-SEL 2.5): skew-normal and
    split-normal, 8 starts each (3 deterministic + 5 seeded perturbations of the first, drawn from rng),
    bounds as recorded, with the model's own selection term and error scale. Shared by r1_data_sel (f = 1)
    and r1_data_refit (README 2.8: the same fits with f)."""
    w = model.cells.w
    a0 = model.cells.A
    mu0 = float(np.average(a0, weights=w))
    sd0 = float(np.sqrt(np.average((a0 - mu0) ** 2, weights=w)))

    def null_starts(det):
        extra = m0.perturb(det[0], P["nstart"] - len(det), rng, 0.3)[1:]
        return det + extra
    sn = model.fit_param(m0.skewnorm_cells, null_starts([np.array([mu0, np.log(sd0), 0.0]), np.array([mu0 + sd0, np.log(sd0 * 1.3), -3.0]),
                                                         np.array([mu0 - sd0, np.log(sd0 * 1.3), 3.0])]),
                         [(-5, 25), (np.log(0.1), np.log(20)), (-30, 30)])
    sp = model.fit_param(m0.splitnorm_cells, null_starts([np.array([mu0, np.log(sd0), np.log(sd0)]),
                                                          np.array([mu0 + sd0, np.log(sd0 * 1.5), np.log(sd0 * 0.5)]),
                                                          np.array([mu0 - sd0, np.log(sd0 * 0.5), np.log(sd0 * 1.5)])]),
                         [(-5, 25), (np.log(0.05), np.log(20)), (np.log(0.05), np.log(20))])
    return sn, sp


def r1_mock_sel(C, D, kind, mech, floor, rng, pools):
    """One R1-SEL mock (SEL-2 generator; the S15 term-E mock builds its term E from its parent)."""
    P = C.P
    variant = D["variant"]
    s15 = variant != "Full"
    if kind == "null_sn":
        loc, lsc, al = D["skewnorm"]
        lat = lambda k: mocks.latent_skewnorm(loc, np.exp(lsc), al, k, rng, P["tmax"])
    elif kind == "null_sp":
        mm, l1, l2 = D["splitnorm"]
        lat = lambda k: mocks.latent_split(mm, np.exp(l1), np.exp(l2), k, rng, P["tmax"])
    else:
        pm = D["power_models"][floor]
        lat = lambda k: mocks.latent_power(pm["mu_old"], pm["s_old"], pm["w_old"], pm["young"][1], k, rng,
                                           lo=pm["young"][0], tmax=P["tmax"])
    edges, rpools = pools

    def draw(k):
        tau = lat(k)
        sl = np.zeros(k, np.int64)
        return {"tau": tau, "r": mocks.draw_r_keyed(tau, sl, edges, rpools, rng), "sl": sl}
    cat, par = mocks.catalogue_sel(draw, D["_n"], mech, rng, s15=s15, cut=P["cut"], tmax=P["tmax"])
    coef = None
    if variant == "S15E":
        coef = m0.pass_coefs(_pass_table(P, par["A"], par["e"] / par["A"], None, 1))
    model = onedim(C, cat["A"], cat["e"], s15, sel=R1_SEL_MODE[variant], ptab=coef)
    fits = fit_mixtures(C, model, model.cells.A, model.cells.w, P["kmax"], starts_from=D["_starts"], rng=rng)
    kbest, _ = choose_k(fits, model.cells.nstar)
    v, _, _ = shape_from_fits(C, model, fits, kbest, model.cells.A, model.cells.w, starts_from=D["_starts"], rng=rng)
    return {"d": float(v["d"]), "valley": bool(v["valley"]), "k": int(v["k"]),
            "pass_rate": (D["_n"] / len(par["A"])) if par is not None else None}


def r1_sel_bins(P, r1d, results, kof, nf, data_frac, v, floor, nbins, mechs, sens_bins, nmock):
    """R1-SEL per-bin decisions and verdict of one variant (2.1 rules, SEL-3); shared by R1-SEL-FIT (2.6)."""
    bins = []
    nfv = {}
    for b in range(nbins):
        D = r1d[(v, b)]
        res, mk = {}, {}
        for kind in selaux.R1_KINDS:
            for mech in mechs:
                fl = "sens" if (kind == "power" and floor == "sens" and b in sens_bins) else "primary"
                k = kof[("R1", v, b, None, kind, mech, fl)]
                res[(kind, mech)] = results[k]
                mk[f"{kind}_{mech}"] = {"k": k, "d": [r["d"] for r in results[k]], "valley": [r["valley"] for r in results[k]]}
                if nf[k]:
                    nfv[str(k)] = nf[k]
        dec = r1_decide(P, D, res, nmock, qrank=P["sel_q_rank"])
        pm = D["power_models"]["sens" if (floor == "sens" and b in sens_bins) else "primary"]
        if floor == "sens" and b not in sens_bins:
            dec["model_changed_without_set"] = bool(D["power_models"]["sens"]["w_old"] != D["power_models"]["primary"]["w_old"]
                                                    or D["power_models"]["sens"]["young"] != D["power_models"]["primary"]["young"])
        dec["resolvable_by_power"] = dec["resolvable"]
        dec["power_model_invalid"] = not pm["valid"]
        dec["resolvable"] = bool(dec["resolvable"] and pm["valid"])
        dec.update({"bin": D["bin"], "n": D["n"], "k": D["shape"]["k"], "cap": D["shape"]["cap"],
                    "valley": D["shape"]["valley"], "peaks": D["shape"]["peaks"], "power_model": pm,
                    "bic": D["bic"], "mocks": mk,
                    "pass_rate": {kk: (float(np.mean([r["pass_rate"] for r in res[(kn, me)]]))
                                       if v != "Full" else None)
                                  for kn in selaux.R1_KINDS for me in mechs for kk in [f"{kn}_{me}"]},
                    "data_pass_frac": data_frac[f"R1_{b}"] if v != "Full" else None})
        bins.append(dec)
    verdict, med = selaux.r1_verdict(bins, P["min_bins"], P["edge_range"])
    if nfv:                                          # any non-finite mock result of a set used here
        verdict, med = selaux.NONFINITE, None
    return {"bins": bins, "verdict": verdict, "median_edge": med, "nonfinite": nfv}


def _pass_table(P, age, rel, sl, nslice, width=None):
    return m0.pass_table(age, rel, sl, nslice=nslice, width=width or P["sel_pass_width"], tmax=P["tmax"],
                         n_min=P["sel_n_min"], cut=P["cut"])


def _pools(tab, rel):
    """(edges per slice, r pools per slice and pass bin) of a data pass table."""
    return [t["edges"] for t in tab], [[rel[ix] for ix in t["pools"]] for t in tab]


def _frac(tab):
    n = sum(sum(t["n"]) for t in tab)
    return sum(sum(t["n_pass"]) for t in tab) / n if n else None


def _clean(d):
    return {k: v for k, v in d.items() if not k.startswith("_")}


def _sel_key(P, df):
    """Checkpoint key (selaux.checkpoint_key): PARAMS values without selaux.NO_KEY_PARAMS ('parts' and the
    stop limits; they change no mock), the code of this study with run.py's PARAMS literal removed, and the catalogue."""
    src = {n: (HERE / n).read_text(encoding="utf-8") for n in ("run.py", "m0.py", "mocks.py", "selaux.py")}
    src["run.py"] = selaux.strip_params(src["run.py"])
    data = np.ascontiguousarray(pd.util.hash_pandas_object(df, index=True).to_numpy()).tobytes()
    return selaux.checkpoint_key(P, src, data)


ORIG_SEQ_INDEX = {"full": 1, "feh_err_full": 3, "full_f_min": 6}


def orig_seq_rng(P, index):
    """The 2.0 pipeline's shared stream C.rng = default_rng(seed), positioned as it was before that
    pipeline's index-th sequence fit (SEL-8: data fits keep the 2.0 streams). In main_orig, C.rng is
    first used by seven K = 1 mixture fits (R2 deconvolved S15 and Full, and the checks nclass_40,
    no_compression, untruncated, full_nclass_40, full_no_compression), whose start draws do not
    depend on the data; then each sequence fit draws its 8-start perturbations, in the order sample A
    (0), Full (1), a^2 e_[Fe/H]^2 (2), Full a^2 e_[Fe/H]^2 (3), f_min (4), f_max (5), Full f_min (6)."""
    rng = np.random.default_rng(P["seed"])
    dummy, w = np.array([1.0, 2.0]), np.ones(2)
    for _ in range(7):
        m0.mixture_starts(dummy, w, 1, P["nstart"], rng)
    Cx = Ctx(P)
    for _ in range(index):
        seq_starts(Cx, None, rng)
    return rng


def main_sel(ctx, P, store_root=None):
    """The R-SEL re-test (README 2.5). Writes r1_sel.json, r34_sel.json and sel.json."""

    t_start = time.time()
    C = Ctx(P)
    df = load(ctx, P)
    F = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh, jphi = df["feh"].to_numpy(), df["jphi"].to_numpy()
    assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    assert df["id"].is_unique, "Id not unique"
    jmed = float(np.nanmedian(jphi))
    assert P["jphi_median_range"][0] <= jmed <= P["jphi_median_range"][1], f"median JPHI {jmed}"
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_all = E_all / A_all
    # SEL-0: rows with Age <= 0 have no relative error and are not in any parent; they are dropped from
    # every S15 sample of the re-test (so S15 is a subset of the parent) and from every r pool.
    pos = A_all > 0
    n_le0 = {"valid": int((F["valid"] & ~pos).sum()), "s15": int((F["s15"] & ~pos).sum())}
    ctx.log(f"R-SEL: rows with Age <= 0 dropped from the S15 samples and pools: {n_le0}")
    s15 = F["s15"] & pos
    F = dict(F, s15=s15)
    nbins = len(P["r1_bins"])
    mechs = P["mechs"]
    sens_bins = list(P["sel_floor_sens_bins"])
    nmock = int(P["sel_n_mock"])
    slices = P["sel_slices"]
    sets = selaux.sel_sets(nbins, mechs, sens_bins)
    # keep the original run's provenance and run_info before astrolab rewrites them after this run
    res_dir = getattr(ctx, "results", None)
    if res_dir is not None and Path(res_dir).resolve() == (HERE / "results").resolve():
        for name in ("provenance", "run_info"):
            src, dst = Path(res_dir) / f"{name}.json", Path(res_dir) / f"orig_{name}.json"
            if src.exists() and not dst.exists():
                shutil.copy2(src, dst)
    root = _store_root(ctx, store_root, "s010_sel_mocks")
    store = selaux.MockStore(root, _sel_key(P, df))   # refuses a stopped run without consent
    ctx.log(f"R-SEL checkpoints: {store.dir} ({'resumed with consent' if store.resumed else 'new or continued'})")
    memory = {}

    def mark(stage):
        memory[stage] = selaux.peak_memory_mb()
        ctx.log(f"R-SEL stage '{stage}' done; peak memory {memory[stage]} MB; elapsed {(time.time() - t_start) / 3600:.2f} h")

    try:
        out = _sel_body(ctx, P, C, df, F, A_all, E_all, feh, jphi, rel_all, s15, nbins, mechs, sens_bins,
                        nmock, slices, sets, store, mark, t_start)
    except selaux.StopRun:
        raise
    except BaseException:
        store.release()                    # checkpoints are kept for a rerun
        raise
    out["sel"]["memory_peak_mb"] = memory
    out["sel"]["age_le0_dropped"] = n_le0
    ctx.save("r1_sel", out["r1"])
    ctx.save("r34_sel", out["r34"])
    ctx.save("sel", out["sel"])
    store.release()
    ctx.log(f"R-SEL checkpoints kept in {store.dir} (a rerun reuses them; removed by the 7-day cleanup of "
            "a later run with another key)")
    return out["summary"]


def _sel_body(ctx, P, C, df, F, A_all, E_all, feh, jphi, rel_all, s15, nbins, mechs, sens_bins, nmock,
              slices, sets, store, mark, t_start):
    cut, tmax = P["cut"], P["tmax"]
    pos = A_all > 0                                       # SEL-0 parents and pools: Age > 0

    # ---------------- parents and pass tables (SEL-0)
    win = (feh > P["seq_feh"][0]) & (feh < P["seq_feh"][1])
    selA_full = F["valid"] & F["above"] & (jphi > P["seq_jphi"]) & win
    selA = selA_full & s15
    selB_full = F["valid"] & F["early"] & (jphi > P["seq_jphi"]) & win
    selB = selB_full & s15
    sel2e_full = F["valid"] & F["early"] & win
    sel2e = sel2e_full & s15

    def r2_sel(base):
        return base & (jphi > P["r2_jphi"]) & (feh > P["r2_feh"][0]) & (feh < P["r2_feh"][1]) & F["early"]

    def table(mask, sliced, width=None):
        sl = slice_index(feh[mask], slices) if sliced else None
        return _pass_table(P, A_all[mask], rel_all[mask], sl, len(slices) if sliced else 1, width)

    tabs = {"sampleA": (selA_full, True), "sampleB": (selB_full, True), "fig2e": (sel2e_full, True),
            "R2": (r2_sel(F["valid"]), False)}
    for b, (lo, hi) in enumerate(P["r1_bins"]):
        tabs[f"R1_{b}"] = (F["valid"] & (feh >= lo) & (feh < hi), False)
    T = {name: table(mask, sliced) for name, (mask, sliced) in tabs.items()}
    T_alt = {"sampleA_w0p5": table(selA_full, True, P["sel_pass_width_alt"]),
             "sampleB_w0p5": table(selB_full, True, P["sel_pass_width_alt"]),
             "sampleA_1slice": table(selA_full, False), "sampleB_1slice": table(selB_full, False)}
    coefs = {k: m0.pass_coefs(v) for k, v in {**T, **T_alt}.items()}
    pools = {name: _pools(T[name], rel_all[mask]) for name, (mask, _) in tabs.items()}
    data_frac = {name: _frac(T[name]) for name in T}
    pass_tables = {k: m0.table_json(v) for k, v in {**T, **T_alt}.items()}
    mark("pass tables")

    # ---------------- R2 deconvolved latent Gaussian, terms E and N (SEL-6)
    r2s = {}
    m2 = r2_sel(s15)
    for term in ("E", "N"):
        mod = onedim(C, A_all[m2], E_all[m2], True, sel=TERM_MODE[term], ptab=coefs["R2"] if term == "E" else None)
        th = fit_mixtures(C, mod, mod.cells.A, mod.cells.w, 1)[1][0]
        r2s[term] = {"mu": float(th[0]), "sigma": float(np.exp(th[1])), "n": int(m2.sum())}
        del mod
    mark("R2 deconvolved")

    # ---------------- sample A (SEL-4)
    subA, subAf, subB, sub2e = (df[m] for m in (selA, selA_full, selB, sel2e))

    def gsel(sub, term, coef, **kw):
        if term == "E":
            return grouped(C, sub, True, sel="emp", ptab=coef,
                           slices=slices if coef["c"].shape[0] > 1 else None, **kw)
        return grouped(C, sub, True, sel="none", **kw)

    seq = {t: fit_seq(C, gsel(subA, t, coefs["sampleA"])) for t in ("E", "N")}
    lb = P["late_bins"]
    ratios = []
    for lo in np.arange(lb[0], lb[1] - 1e-9, lb[2]):
        mm = F["valid"] & F["late"] & (feh >= lo) & (feh < lo + lb[2]) & (A_all - 2 * E_all > 0) & (A_all + 2 * E_all < tmax)
        if mm.sum() > 50:
            ratios.append({"bin": [float(lo), float(lo + lb[2])], "ratio": float(A_all[mm].std() / np.sqrt(np.mean(E_all[mm] ** 2))), "n": int(mm.sum())})
    f_i = min(r["ratio"] for r in ratios)
    e2A = float(np.mean(subA["eage"].to_numpy() ** 2))
    fscale = {}
    for t in ("E", "N"):
        f_ii = float(np.sqrt(1 + seq[t]["sigma"] ** 2 / e2A))
        fscale[t] = {"f_i": f_i, "f_ii": f_ii, "f_max": float(min(f_i, f_ii)), "f_min": P["f_min"],
                     "e2_mean": e2A}
    # robustness fits (2.3 / SEL-4); Full fits have denominator 1 and are shared by both terms; they
    # use the 2.0 stream positions, so they reproduce the original run's Full fits (orig_seq_rng)
    shared = {"full": fit_seq(C, grouped(C, subAf, False), rng=orig_seq_rng(P, ORIG_SEQ_INDEX["full"])),
              "feh_err_full": fit_seq(C, grouped(C, subAf, False, feh_err=True),
                                      rng=orig_seq_rng(P, ORIG_SEQ_INDEX["feh_err_full"])),
              "full_f_min": fit_seq(C, grouped(C, subAf, False, f=P["f_min"]),
                                    rng=orig_seq_rng(P, ORIG_SEQ_INDEX["full_f_min"]))}
    orig_full = None
    try:                                     # the recorded 2.0 values, saved next to the re-fits
        o = json.loads((HERE / "results" / "r34.json").read_text(encoding="utf-8"))["sampleA_sensitivity"]
        orig_full = {k: {kk: o[k][kk] for kk in ("tau0", "a", "sigma", "span")} for k in ORIG_SEQ_INDEX if k in o}
    except (OSError, ValueError, KeyError):
        pass
    rob = {}
    for t in ("E", "N"):
        fm = fscale[t]["f_max"]
        rob[t] = {"feh_err": fit_seq(C, gsel(subA, t, coefs["sampleA"], feh_err=True)),
                  "f_min": fit_seq(C, gsel(subA, t, coefs["sampleA"], f=P["f_min"])),
                  "f_max": fit_seq(C, gsel(subA, t, coefs["sampleA"], f=fm)),
                  "full_f_max": fit_seq(C, grouped(C, subAf, False, f=fm))}
    mark("sample A fits")
    # term-E extra fits without verdict (SEL-4)
    extra = {}
    for tcut in P["span_trunc"]:
        extra[f"feh_lt_{tcut}"] = fit_seq(C, gsel(subA[subA["feh"] < tcut], "E", coefs["sampleA"]))
    extra["edge_drop"] = fit_seq(C, gsel(subA[subA["age"] + 2 * subA["eage"] < tmax], "E", coefs["sampleA"]))
    extra["untruncated"] = fit_seq(C, gsel(subA, "E", coefs["sampleA"], truncate=False))
    Cg = Ctx(P, P["grid_check_step"])
    extra["grid_0p02"] = fit_seq(Cg, grouped(Cg, subA, True, grid=Cg.grid, sel="emp", ptab=coefs["sampleA"], slices=slices))
    extra["nclass_40"] = fit_seq(C, gsel(subA, "E", coefs["sampleA"], nclass=P["nclass_check"]))
    extra["no_compression"] = fit_seq(C, gsel(subA, "E", coefs["sampleA"], none=True))
    fig2e = fit_seq(C, gsel(sub2e, "E", coefs["fig2e"]))
    rngb = np.random.default_rng(P["seed"] + 34)
    boots = []
    for _ in range(P["n_boot"]):
        bs = subA.iloc[rngb.integers(0, len(subA), len(subA))]
        boots.append(fit_seq(C, gsel(bs, "E", coefs["sampleA"]), th=seq["E"]["_x"])["sigma"])
    mark("sample A extra fits")

    # ---------------- sample B (SEL-5)
    mixB, mixB_f = {}, {}
    for t in ("E", "N"):
        mixB[t] = fit_mixB(C, gsel(subB, t, coefs["sampleB"]), seq=seq[t])
        mixB_f[t] = {"f_min": fit_mixB(C, gsel(subB, t, coefs["sampleB"], f=P["f_min"]), seq=seq[t], th=mixB[t]["_x"]),
                     "f_max": fit_mixB(C, gsel(subB, t, coefs["sampleB"], f=fscale[t]["f_max"]), seq=seq[t], th=mixB[t]["_x"])}
    mark("sample B fits")
    # SEL-7: term E with 0.5 Gyr pass bins and with one slice (data fits only)
    sel7 = {}
    for name, ca, cb in (("pass_bins_0p5", "sampleA_w0p5", "sampleB_w0p5"), ("one_slice", "sampleA_1slice", "sampleB_1slice")):
        fa = fit_seq(C, gsel(subA, "E", coefs[ca]))
        fb = fit_mixB(C, gsel(subB, "E", coefs[cb]), seq=fa, th=mixB["E"]["_x"])
        sel7[name] = {"sampleA": {"sigma_sel": fa["sigma"], "span": fa["span"], "tau0": fa["tau0"], "a": fa["a"]},
                      "sampleB": {"sigma_int": fb["sigma"], "sigma_err": fb["sigma_err"], "f_bg": fb["f_bg"]}}
    mark("SEL-7 fits")

    # ---------------- R1 data fits (SEL-3)
    r1d = {}
    for v in selaux.R1_VARIANTS:
        for b in range(nbins):
            D = r1_data_sel(C, df, F, b, v, coefs[f"R1_{b}"])
            r1d[(v, b)] = D
            pm, ps = D["power_models"]["primary"], D["power_models"]["sens"]
            ctx.log(f"R1-SEL data {v} bin {b}: K={D['shape']['k']} d={D['shape']['d']:.3f}; power model "
                    f"w_old={pm['w_old']:.3f} edge={pm['young'][1]} true d={pm['true_d']:.3f} valid={pm['valid']}; "
                    f"floor {P['sel_power_floor_sens']}: edge={ps['young'][1]} true d={ps['true_d']:.3f} valid={ps['valid']}")
    Cc = Ctx(P, P["grid_check_step"])
    r1_check = r1_data_sel(Cc, df, F, P["r1_check_bin"], "S15E", coefs[f"R1_{P['r1_check_bin']}"])["shape"]
    mark("R1 data fits")

    # ---------------- background fits for the misspecification mocks (2.3, 40 starts)
    bgsel = F["valid"] & F["early"] & (jphi > P["seq_jphi"]) & ~F["above"] & F["has_a"]
    bgfits = []
    for lo, hi in P["bg_slices"]:
        mm = bgsel & (feh >= lo) & (feh < hi)
        mod = onedim(C, A_all[mm], E_all[mm], False)
        fits = fit_mixtures(C, mod, mod.cells.A, mod.cells.w, P["kmax"], nstart=P["nstart_r1_data"])
        kb, _ = choose_k(fits, mod.cells.nstar)
        mu_, s_, w_ = m0.mix_unpack(fits[kb][0], kb)
        bgfits.append({"slice": [lo, hi], "mu": mu_, "s": s_, "w": w_, "feh": feh[mm], "k": int(kb)})
        del mod
    mark("background fits")

    # ---------------- mocks (SEL-2, SEL-8)
    nA, nB = len(subA), len(subB)
    parA_feh = feh[selA_full & (A_all > 0)]
    parB_feh = feh[selB_full & (A_all > 0)]
    subAf_pos = df[selA_full & pos]                                                  # Age > 0 (SEL-0)
    parA_rows = subAf_pos[["feh"]].assign(r=subAf_pos["eage"] / subAf_pos["age"]).to_numpy()   # SEL-2 diagnostic only
    allf_bg = np.concatenate([g["feh"] for g in bgfits])

    def seq_cat(term, mech, fe_draw, rng, keyed=True):
        t0, a, ls = seq[term]["_x"]

        def draw(k):
            if keyed:
                fe = fe_draw(k)
                tau = _seq_latent(fe, t0, a, np.exp(ls), rng, tmax)
                sl = slice_index(fe, slices)
                return {"tau": tau, "r": mocks.draw_r_keyed(tau, sl, *pools["sampleA"], rng), "feh": fe, "sl": sl}
            rows = parA_rows[rng.integers(0, len(parA_rows), k)]
            tau = _seq_latent(rows[:, 0], t0, a, np.exp(ls), rng, tmax)
            return {"tau": tau, "r": rows[:, 1], "feh": rows[:, 0], "sl": slice_index(rows[:, 0], slices)}
        return mocks.catalogue_sel(draw, nA, mech, rng, s15=True, cut=cut, tmax=tmax)

    def fit_mock_seq(term, cat, par, rng):
        sub = pd.DataFrame({"age": cat["A"], "eage": cat["e"], "feh": cat["feh"], "efeh": 0.0})
        coef = None
        if term == "E":
            coef = m0.pass_coefs(_pass_table(P, par["A"], par["e"] / par["A"], par["sl"], len(slices)))
        return fit_seq(C, gsel(sub, term, coef), th=seq[term]["_x"], rng=rng)

    def run_one(s, rng):
        if s["tag"] == "R1":
            D = r1d[(s["variant"], s["bin"])]
            return r1_mock_sel(C, D, s["kind"], s["mech"], s["floor"], rng, pools[f"R1_{s['bin']}"])
        if s["tag"] in ("A_rec", "diag"):
            keyed = s["tag"] == "A_rec"
            cat, par = seq_cat(s["term"], s["mech"], lambda k: parA_feh[rng.integers(0, len(parA_feh), k)], rng, keyed)
            fit = fit_mock_seq(s["term"], cat, par, rng)
            return {"sigma": fit["sigma"], "a": fit["a"], "tau0": fit["tau0"], "pass_rate": nA / len(par["A"])}
        # sample B: identifiability (id) and misspecification (mis) mocks
        term = s["term"]
        t0, a, ls, b0, b1, lsb, eta = mixB[term]["_x"]
        fb = 1 / (1 + np.exp(-eta))

        def draw(k):
            bg = rng.random(k) < fb
            fe = parB_feh[rng.integers(0, len(parB_feh), k)]
            tau = np.empty(k)
            ko = ~bg
            tau[ko] = _seq_latent(fe[ko], t0, a, np.exp(ls), rng, tmax)
            nb_ = int(bg.sum())
            if s["kind"] == "id":
                tau[bg] = _seq_latent(fe[bg], b0, b1, np.exp(lsb), rng, tmax)
            else:
                fsel = rng.choice(allf_bg, nb_)
                tb = np.empty(nb_)
                for g in bgfits:
                    mm = (fsel >= g["slice"][0]) & (fsel < g["slice"][1])
                    kk = int(mm.sum())
                    if kk:
                        tb[mm] = mocks.latent_mixture(g["mu"], g["s"], g["w"], kk, rng, tmax)
                fe[bg], tau[bg] = fsel, tb
            sl = slice_index(fe, slices)
            return {"tau": tau, "r": mocks.draw_r_keyed(tau, sl, *pools["sampleB"], rng), "feh": fe, "sl": sl}
        cat, par = mocks.catalogue_sel(draw, nB, s["mech"], rng, s15=True, cut=cut, tmax=tmax)
        sub = pd.DataFrame({"age": cat["A"], "eage": cat["e"], "feh": cat["feh"], "efeh": 0.0})
        coef = None
        if term == "E":
            coef = m0.pass_coefs(_pass_table(P, par["A"], par["e"] / par["A"], par["sl"], len(slices)))
        fit = fit_mixB(C, gsel(sub, term, coef), th=mixB[term]["_x"], rng=rng)
        return {"sigma": fit["sigma"], "pass_rate": nB / len(par["A"])}

    t_m = time.time()
    results, state, proj_log = selaux.run_mock_sets(
        sets, nmock, store, run_one, lambda k, j: selaux.mock_rng(P["seed"], P["sel_seed_tag"], k, j),
        P["sel_stop_h"], ctx.log)
    mark("mocks")
    mock_info = {"n_per_set": nmock, "n_sets": len(sets), "n_main_sets": sum(1 for s in sets if s.get("floor") != "sens"),
                 "elapsed_h_this_session": (time.time() - t_m) / 3600, "elapsed_h_total": store.elapsed_s() / 3600,
                 "projections": proj_log, "resumed": store.resumed, "resumes": store.resumes(),
                 "stop_limit_h": store.limit_h if store.limit_h is not None else P["sel_stop_h"],
                 "stop_limit_source": ("consent limit.json (takes precedence over PARAMS['sel_stop_h'] for this "
                                       "checkpoint folder)" if store.limit_h is not None else "PARAMS['sel_stop_h']"),
                 "nonfinite_per_set": {s["k"]: sum(selaux.nonfinite(r) for r in results[s["k"]]) for s in sets},
                 "mean_s_per_mock": {g: float(np.mean([t for st in state.values() if st["group"] == g for t in st["times"]]))
                                     for g in ("R1", "AB", "diag")}}
    nf = {s["k"]: sum(selaux.nonfinite(r) for r in results[s["k"]]) for s in sets}
    kof = {}
    for s in sets:
        kof[(s["tag"], s.get("variant"), s.get("bin"), s.get("term"), s["kind"], s["mech"], s.get("floor"))] = s["k"]

    # ---------------- R1-SEL decisions
    def r1_bins(v, floor):
        return r1_sel_bins(P, r1d, results, kof, nf, data_frac, v, floor, nbins, mechs, sens_bins, nmock)

    r1v = {v: r1_bins(v, "primary") for v in selaux.R1_VARIANTS}
    r1s = {v: r1_bins(v, "sens") for v in selaux.R1_VARIANTS}
    for v in r1s.values():                                 # the sensitivity copy: power-related fields only
        for b in v["bins"]:
            b["mocks"] = {k: x for k, x in b["mocks"].items() if k.startswith("power")}
    lab1 = selaux.r1_label(r1v["S15E"]["verdict"], r1v["S15N"]["verdict"], r1v["Full"]["verdict"])
    lab1s = selaux.r1_label(r1s["S15E"]["verdict"], r1s["S15N"]["verdict"], r1s["Full"]["verdict"])
    r1_out = {"variants": r1v, "floor_sensitivity": r1s, "label": lab1, "label_floor_sensitivity": lab1s,
              "floor": P["sel_power_floor"], "floor_sens": P["sel_power_floor_sens"], "q_rank": P["sel_q_rank"],
              "n_mock": nmock, "check_grid_0p02_bin": r1_check,
              "data_fits": {f"{v}_{b}": _clean({k: x for k, x in D.items() if k not in ("shape",)}) for (v, b), D in r1d.items()},
              "latent_density": {f"{v}_{b}": (D["_p"] / C.grid.step).round(5).tolist() for (v, b), D in r1d.items()},
              "grid_mid": C.grid.mid.round(3).tolist()}

    # ---------------- R3-SEL / R4-SEL decisions
    def bias(vals, true):
        v_ = np.asarray(vals, float) - true
        n_ = len(v_)
        return {"bias": float(v_.mean()), "mc_err": float(v_.std(ddof=1) / np.sqrt(n_)) if n_ > 1 else None}

    def near(b_, tol):
        return b_["mc_err"] is not None and abs(abs(b_["bias"]) - tol) <= b_["mc_err"]

    r34t = {}
    for t in ("E", "N"):
        rec = {}
        nft = {}
        for mech in mechs:
            kk_ = kof[("A_rec", None, None, t, "rec", mech, None)]
            if nf[kk_]:
                nft[str(kk_)] = nf[kk_]
            rr = results[kk_]
            bs = bias([r["sigma"] for r in rr], seq[t]["sigma"])
            ba = bias([r["a"] for r in rr], seq[t]["a"])
            rec[mech] = {"sigma": bs, "a": ba,
                         "pass": bool(selaux.recovery_pass(bs["bias"], ba["bias"], P["rec_tol_sigma"], P["rec_tol_a"])),
                         "near_tolerance": bool(near(bs, P["rec_tol_sigma"]) or near(ba, P["rec_tol_a"])),
                         "sigma_values": [r["sigma"] for r in rr], "a_values": [r["a"] for r in rr],
                         "pass_rate": float(np.mean([r["pass_rate"] for r in rr]))}
        prim, flag = selaux.primacy(rec["rA"]["pass"], rec["rtau"]["pass"])
        if nft:                                          # recovery biases undefined: no primacy, no verdict
            prim, flag = None, False
        pfit = seq[t] if prim == "S15" else shared["full"] if prim == "Full" else None
        R3, R4 = selaux.r34_bare(pfit, P["span_range"], P["sigma_paper"], P["sigma_tol"])
        if nft:
            R3 = R4 = selaux.NONFINITE
        if prim == "S15":
            r3_set = {"full": shared["full"], "feh_err": rob[t]["feh_err"], "f_min": rob[t]["f_min"], "f_max": rob[t]["f_max"]}
            r4_set = {"full": shared["full"], "feh_err": rob[t]["feh_err"]}
        elif prim == "Full":
            r3_set = {"feh_err_full": shared["feh_err_full"], "full_f_min": shared["full_f_min"], "full_f_max": rob[t]["full_f_max"]}
            r4_set = {"feh_err_full": shared["feh_err_full"]}
        else:
            r3_set, r4_set = {}, {}
        lo_s, hi_s = P["span_range"]
        r3_rob = bool(r3_set) and all(lo_s <= x["span"] <= hi_s for x in r3_set.values())
        r4_rob = bool(r4_set) and all(abs(x["sigma"] - P["sigma_paper"]) <= P["sigma_tol"] for x in r4_set.values())
        r34t[t] = {"sampleA": _clean(seq[t]), "error_scale": fscale[t], "recovery": rec, "nonfinite": nft,
                   "primary": prim, "flag_rtau_recovery_failed": bool(flag),
                   "R3": {"bare": R3, "robust": r3_rob, "label": selaux.with_robust(R3, r3_rob), "set": sorted(r3_set)},
                   "R4": {"bare": R4, "robust": r4_rob, "label": selaux.with_robust(R4, r4_rob), "set": sorted(r4_set)},
                   "robustness_fits": {**{k: _clean(x) for k, x in rob[t].items()}}}
    for name in ("R3", "R4"):
        q = selaux.selterm(r34t["E"][name]["bare"], r34t["N"][name]["bare"])
        r34t["E"][name]["selection_term"] = q
        r34t["E"][name]["label_full"] = f"{r34t['E'][name]['label']}; {q}"

    # ---------------- intrinsic-SEL decisions
    intr = {}
    for t in ("E", "N"):
        bsets = {}
        nfb = {}
        for kind in selaux.B_KINDS:
            for mech in mechs:
                kk_ = kof[("B", None, None, t, kind, mech, None)]
                if nf[kk_]:
                    nfb[str(kk_)] = nf[kk_]
                rr = results[kk_]
                bb = bias([r["sigma"] for r in rr], mixB[t]["sigma"])
                bb["near_tolerance"] = bool(near(bb, P["rec_tol_sigma"]))
                bb["sigma_values"] = [r["sigma"] for r in rr]
                bb["pass_rate"] = float(np.mean([r["pass_rate"] for r in rr]))
                bsets[f"{kind}_{mech}"] = bb
        ids = [r["sigma"] for mech in mechs for r in results[kof[("B", None, None, t, "id", mech, None)]]]
        sd_id = float(np.std(ids, ddof=1)) if len(ids) > 1 else 0.0
        biases = [b_["bias"] for b_ in bsets.values()]

        def lab(fit):
            if nfb:
                return selaux.NONFINITE, None
            if not (np.isfinite(fit["sigma_err"]) and np.isfinite(sd_id) and np.isfinite(fit["sigma"])):
                return "cannot determine (non-finite standard error)", None
            se = max(fit["sigma_err"], sd_id)
            return selaux.intrinsic_bare(fit["sigma"], se, biases, P["rec_tol_sigma"], P["z_one_sided"], P["sigma_paper"]), se
        v0, se0 = lab(mixB[t])
        vf = {k: lab(x)[0] for k, x in mixB_f[t].items()}
        robust = bool(selaux.same_category(v0, vf["f_min"], vf["f_max"]))
        intr[t] = {"sampleB": _clean(mixB[t]), "sampleB_f": {k: _clean(x) for k, x in mixB_f[t].items()},
                   "mock_bias": bsets, "sd_id": sd_id, "se_used": se0, "bare": v0, "f_labels": vf, "robust": robust,
                   "nonfinite": nfb,
                   "label": f"{v0}, {'robust' if robust else 'not robust'}"}
    q = selaux.selterm(intr["E"]["bare"], intr["N"]["bare"])
    intr["E"]["selection_term"] = q
    intr["E"]["label_full"] = f"{intr['E']['label']}; {q}"

    # ---------------- SEL-2 diagnostic
    diag = {}
    for t in ("E", "N"):
        for mech in mechs:
            kk_ = kof[("diag", None, None, t, "diag", mech, None)]
            rr = results[kk_]
            diag[f"{t}_{mech}"] = {"nonfinite": nf[kk_], "sigma": bias([r["sigma"] for r in rr], seq[t]["sigma"]),
                                   "a": bias([r["a"] for r in rr], seq[t]["a"]),
                                   "pass_rate": float(np.mean([r["pass_rate"] for r in rr]))}

    # ---------------- per-set pass rates against the data (SEL-6)
    rates = []
    for s in sets:
        pr = [r.get("pass_rate") for r in results[s["k"]]]
        pr = [x for x in pr if x is not None]
        if s["tag"] == "R1":
            df_ = data_frac[f"R1_{s['bin']}"] if s["variant"] != "Full" else None
        else:
            df_ = data_frac["sampleA" if s["tag"] in ("A_rec", "diag") else "sampleB"]
        rates.append({**{k: v for k, v in s.items() if k != "group"},
                      "mock_pass_rate": float(np.mean(pr)) if pr else None,
                      "mock_pass_rate_sd": float(np.std(pr)) if len(pr) > 1 else None, "data_pass_frac": df_})

    r34_out = {"terms": r34t, "shared_full_fits": {k: _clean(x) for k, x in shared.items()},
               "shared_full_fits_orig_recorded": orig_full,
               "sampleA_extra_E": {k: _clean(x) for k, x in extra.items()},
               "sampleA_sigma_boot_sd_E": float(np.std(boots)),
               "fig2e_E": _clean(fig2e), "intrinsic": intr, "n_mock": nmock,
               "labels": {"R3-SEL": r34t["E"]["R3"]["label_full"], "R4-SEL": r34t["E"]["R4"]["label_full"],
                          "intrinsic-SEL": intr["E"]["label_full"],
                          "term_N": {"R3": r34t["N"]["R3"]["label"], "R4": r34t["N"]["R4"]["label"],
                                     "intrinsic": intr["N"]["label"]}}}
    sel_out = {"pass_tables": pass_tables, "data_pass_frac": data_frac, "r2_deconvolved": r2s,
               "sel7": sel7, "diagnostic": diag, "mock_pass_rates": rates, "mocks": mock_info,
               "sets": [{k: v for k, v in s.items()} for s in sets],
               "background_fits": [{"slice": g["slice"], "k": g["k"], "mu": g["mu"], "s": g["s"], "w": g["w"],
                                    "n": int(len(g["feh"]))} for g in bgfits],
               "labels": {"R1-SEL": lab1["label"], "R1-SEL_floor_0.20": lab1s["label"],
                          "R3-SEL": r34_out["labels"]["R3-SEL"], "R4-SEL": r34_out["labels"]["R4-SEL"],
                          "intrinsic-SEL": r34_out["labels"]["intrinsic-SEL"]},
               "runtime_h": (time.time() - t_start) / 3600, "params": P}
    summary = {"labels": sel_out["labels"], "mocks": {k: mock_info[k] for k in ("n_per_set", "n_sets", "elapsed_h_total")},
               "runtime_h": sel_out["runtime_h"]}
    return {"r1": r1_out, "r34": r34_out, "sel": sel_out, "summary": summary}


# =============================================================================================
# R1-SEL-FIT (README 2.6, T-049): R1-SEL with data-independent starts in every mock fit
# =============================================================================================
def r1_mock_selfit(C, D, kind, mech, floor, rngs, pools, nstart, f=1.0):
    """One R1-SEL-FIT mock: the R1-SEL mock of r1_mock_sel (catalogue and fit (o) on the SEL-8 stream,
    unchanged), then fit (i) from nstart data-independent starts per K on its own stream, consumed in
    the order K = 1..kmax, then kmax + 1; per K the better fit (selaux.better_fit) is used (README 2.6).
    f scales the deviate of the generator (README 2.7; f = 1 is the R1-SEL-FIT generator)."""
    cat, par = selfit_catalogue(C, D, kind, mech, floor, rngs[0], pools, f=f)
    return selfit_fits(C, D, cat, par, rngs, nstart)


def selfit_catalogue(C, D, kind, mech, floor, rng, pools, f=1.0, stats=None):
    """The catalogue of an R1-SEL-FIT / R1-ERR mock (SEL-2 generator on the mock's first stream; f scales
    the deviate, README 2.7). Returns (sample, parent) of mocks.catalogue_sel."""
    P = C.P
    variant = D["variant"]
    s15 = variant != "Full"
    if kind == "null_sn":
        loc, lsc, al = D["skewnorm"]
        lat = lambda k: mocks.latent_skewnorm(loc, np.exp(lsc), al, k, rng, P["tmax"])
    elif kind == "null_sp":
        mm, l1, l2 = D["splitnorm"]
        lat = lambda k: mocks.latent_split(mm, np.exp(l1), np.exp(l2), k, rng, P["tmax"])
    else:
        pm = D["power_models"][floor]
        lat = lambda k: mocks.latent_power(pm["mu_old"], pm["s_old"], pm["w_old"], pm["young"][1], k, rng,
                                           lo=pm["young"][0], tmax=P["tmax"])
    edges, rpools = pools

    def draw(k):
        tau = lat(k)
        sl = np.zeros(k, np.int64)
        return {"tau": tau, "r": mocks.draw_r_keyed(tau, sl, edges, rpools, rng), "sl": sl}
    return mocks.catalogue_sel(draw, D["_n"], mech, rng, s15=s15, cut=P["cut"], tmax=P["tmax"], f=f, stats=stats)


def selfit_fits(C, D, cat, par, rngs, nstart, f=1.0, keep_fits=False):
    """Fits (o) and (i) of an R1-SEL-FIT / R1-ERR / R1-ERRCAL mock catalogue. The model is built with the
    error scale f: f = 1 for R1-SEL-FIT and R1-ERR (README 2.6, 2.7), the mock's own f for R1-ERRCAL
    (README 2.8). At f = 1 this is the R1-SEL-FIT fit path, unchanged. keep_fits (README 2.14, R1-VFNULL): the result
    also carries the private keys _fits (K -> (theta, nll), the better fit per K) and _model; nothing else changes."""
    P = C.P
    rng, rng2 = rngs
    variant = D["variant"]
    s15 = variant != "Full"
    coef = None
    if variant == "S15E":
        coef = m0.pass_coefs(_pass_table(P, par["A"], par["e"] / par["A"], None, 1))
    model = onedim(C, cat["A"], cat["e"], s15, f=f, sel=R1_SEL_MODE[variant], ptab=coef)
    A, w, n = model.cells.A, model.cells.w, model.cells.nstar
    kmax, K5 = P["kmax"], P["kmax"] + 1
    # (o): exactly r1_mock_sel's fits, on the SEL-8 stream
    fits_o = fit_mixtures(C, model, A, w, kmax, starts_from=D["_starts"], rng=rng)
    kb_o, _ = choose_k(fits_o, n)
    v_o, _, k5_o = shape_from_fits(C, model, fits_o, kb_o, A, w, starts_from=D["_starts"], rng=rng)
    nll_o = {K: float(x[1]) for K, x in fits_o.items()}
    # (i): data-independent starts on stream (i), K = 1..kmax in order
    fits_i = {}
    for K in range(1, kmax + 1):
        try:
            r = model.fit_mixture(K, m0.mixture_starts(A, w, K, nstart, rng2))
            fits_i[K] = (r.x, float(r.fun))
        except RuntimeError:                       # every start non-finite: (i) not available for this K
            fits_i[K] = (None, float("nan"))
    use = {K: selaux.better_fit(nll_o[K], fits_i[K][1]) for K in range(1, kmax + 1)}
    fits = {K: (fits_i[K] if use[K] == "i" else fits_o[K]) for K in range(1, kmax + 1)}
    kb, _ = choose_k(fits, n)
    th5, use5 = None, None
    if kb == kmax:
        nll5 = float("nan")
        try:
            r5 = model.fit_mixture(K5, m0.mixture_starts(A, w, K5, nstart, rng2))
            th5, nll5 = r5.x, float(r5.fun)
        except RuntimeError:
            pass
        use5 = "i"
        if k5_o is not None:
            nll5_o = float(model.mix_negll(k5_o, K5)[0])
            use5 = selaux.better_fit(nll5_o, nll5)
            if use5 == "o":
                th5 = k5_o
        if th5 is None:
            raise RuntimeError("K = 5 fit (i) failed and no (o) K = 5 fit exists")
    p = m0.mix_cells(C.grid, fits[kb][0], kb)
    keep = None
    if kb == kmax:
        p5 = m0.mix_cells(C.grid, th5, K5)
        pk5 = [C.grid.mid[i] for i in m0.peaks(p5 / C.grid.step, P["prom"])]
        keep = lambda t: any(abs(t - u) <= P["mode_match"] for u in pk5)
    v = m0.valley(C.grid, p, lo=P["valley_lo"], hi=P["valley_hi"], side_mass=P["side_mass"],
                  prom=P["prom"], keep_peaks=keep)
    nll = {K: float(fits[K][1]) for K in fits}
    private = {"_fits": fits, "_model": model} if keep_fits else {}
    return {**private, "d": float(v["d"]), "valley": bool(v["valley"]), "k": int(kb),
            "valley_t": (float(v["t"]) if v["t"] is not None else None),
            # README 2.9 (added fields; no other number changes): young-side edge, components at the bounds
            "edge": (float(v["edge"]) if v.get("edge") is not None else None), **mixture_bounds(fits[kb][0], kb),
            "o_d": float(v_o["d"]), "o_valley": bool(v_o["valley"]), "o_k": int(v_o["k"]),
            **{f"i_used_k{K}": use[K] == "i" for K in range(1, kmax + 1)},
            # the mode-matching fit (K = kmax + 1): -1 none (K = kmax not chosen); key i_used_k5 at kmax = 4 (as
            # recorded), i_used_kmm at kmax >= 5 (README 2.13), where i_used_k5 is the per-K flag of K = 5
            ("i_used_k5" if kmax == 4 else "i_used_kmm"): {None: -1, "o": 0, "i": 1}[use5],
            # NLL rising with K, over K = 1..kmax (T-045 also counted K = 5 for its better fits)
            "o_nonmonotone": len(selaux.nonmonotone_k(nll_o)), "nonmonotone": len(selaux.nonmonotone_k(nll)),
            "pass_rate": (D["_n"] / len(par["A"])) if par is not None else None}


def selfit_data_check(D, rf, rb, tag, tol=1e-9):
    """README 2.6 reproduction check of one R1 data fit against r1_sel.json (absolute tol); list of mismatches."""
    bad = []

    def cmp(name, a, b_):
        a, b_ = np.asarray(a, float), np.asarray(b_, float)
        if a.shape != b_.shape or not np.all(np.abs(a - b_) <= tol):
            bad.append(f"{tag}.{name}")
    if set(D["fits"]) != set(rf["fits"]):
        bad.append(f"{tag}.fits.keys")
    for K, th in rf["fits"].items():
        if K in D["fits"]:
            cmp(f"fits.{K}", D["fits"][K], th)
    cmp("skewnorm", D["skewnorm"], rf["skewnorm"])
    cmp("splitnorm", D["splitnorm"], rf["splitnorm"])
    for fl in ("primary", "sens"):
        for key, val in rf["power_models"][fl].items():     # every numeric field of the recorded power model
            if isinstance(val, bool) or val is None or isinstance(val, str):
                if D["power_models"][fl].get(key) != val:
                    bad.append(f"{tag}.power_models.{fl}.{key}")
            elif key != "edge_trace":
                cmp(f"power_models.{fl}.{key}", D["power_models"][fl][key], val)
        if "edge_trace" in rf["power_models"][fl]:          # rows (edge, has valley, true d), as floats
            cmp(f"power_models.{fl}.edge_trace", [[float(x) for x in row] for row in D["power_models"][fl]["edge_trace"]],
                [[float(x) for x in row] for row in rf["power_models"][fl]["edge_trace"]])
    cmp("d", D["shape"]["d"], rb["d"])
    cmp("k", D["shape"]["k"], rb["k"])
    return bad


def selfit_mock_check(results, sets, recorded):
    """README 2.6: fit (o) must reproduce every recorded R1-SEL mock (d within 1e-9, same valley flag).
    recorded: r1_sel.json. Returns the list of [k, j] that differ (a missing record counts)."""
    recmock = {}
    for src in ("variants", "floor_sensitivity"):
        for v in selaux.R1_VARIANTS:
            for B in recorded[src][v]["bins"]:
                for x in B["mocks"].values():
                    recmock[x["k"]] = x
    bad = []
    for s in sets:
        x = recmock.get(s["k"])
        for j, r in enumerate(results[s["k"]]):
            if (x is None or j >= len(x["d"]) or x["d"][j] is None or r["o_d"] is None
                    or abs(r["o_d"] - x["d"][j]) > 1e-9 or r["o_valley"] != x["valley"][j]):
                bad.append([s["k"], j])
    return bad, recmock


def main_selfit(ctx, P, store_root=None, recorded=None):
    """R1-SEL-FIT (README 2.6, T-049). Writes r1_selfit.json; r1_sel.json is read, never written."""

    t_start = time.time()
    if hasattr(ctx, "record_suffix"):
        ctx.record_suffix = "_selfit"            # provenance_selfit.json, run_info_selfit.json
    C = Ctx(P)
    df = load(ctx, P)
    F = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh = df["feh"].to_numpy()
    assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_all = E_all / A_all
    F = dict(F, s15=F["s15"] & (A_all > 0))       # SEL-0, as main_sel
    nbins, mechs = len(P["r1_bins"]), P["mechs"]
    sens_bins = list(P["sel_floor_sens_bins"])
    nmock = int(P["sel_n_mock"])
    rec = recorded if recorded is not None else json.loads((HERE / "results" / "r1_sel.json").read_text(encoding="utf-8"))
    # pass tables and pools of the R1 bins (as _sel_body: Full parent of the bin, all rows)
    pools, coefs, data_frac = {}, {}, {}
    for b, (lo, hi) in enumerate(P["r1_bins"]):
        mask = F["valid"] & (feh >= lo) & (feh < hi)
        tab = _pass_table(P, A_all[mask], rel_all[mask], None, 1)
        coefs[b] = m0.pass_coefs(tab)
        pools[b] = _pools(tab, rel_all[mask])
        data_frac[f"R1_{b}"] = _frac(tab)
    r1d, mism = {}, []
    for v in selaux.R1_VARIANTS:
        for b in range(nbins):
            D = r1_data_sel(C, df, F, b, v, coefs[b])
            r1d[(v, b)] = D
            mism += selfit_data_check(D, rec["data_fits"][f"{v}_{b}"], rec["variants"][v]["bins"][b], f"{v}_{b}")
            ctx.log(f"R1-SEL-FIT data {v} bin {b}: K={D['shape']['k']} d={D['shape']['d']:.3f}")
    out = {"status": None, "data_fit_mismatches": mism, "n_mock": nmock,
           "nstart_indep": int(P["selfit_nstart"]), "seed_tag_indep": int(P["selfit_seed_tag"])}
    if mism:
        out["status"] = "not evaluable (reproduction): data fits differ from r1_sel.json"
        out["label"] = {"label": out["status"]}
        out["params"] = P
        ctx.save("r1_selfit", out)
        return {"R1-SEL-FIT": out["status"]}
    sets = selaux.selfit_sets(nbins, mechs, sens_bins)
    root = _store_root(ctx, store_root, "s010_selfit_mocks")
    store = selaux.MockStore(root, _sel_key(P, df))
    ctx.log(f"R1-SEL-FIT checkpoints: {store.dir}")

    def run_one(s, rngs):
        D = r1d[(s["variant"], s["bin"])]
        return r1_mock_selfit(C, D, s["kind"], s["mech"], s["floor"], rngs, pools[s["bin"]], int(P["selfit_nstart"]))

    def make_rng(k, j):
        return (selaux.mock_rng(P["seed"], P["sel_seed_tag"], k, j),
                np.random.default_rng([int(P["seed"]), int(P["selfit_seed_tag"]), int(k), int(j)]))
    try:                                           # the lock is released on every path; checkpoints stay
        return _selfit_finish(ctx, P, store, sets, nmock, run_one, make_rng, r1d, data_frac, rec, out, t_start)
    finally:
        store.release()


USED_FIELDS = ("d", "valley", "k", "pass_rate")      # fields the R1 rules use (the non-finite rule looks at these)


def _selfit_finish(ctx, P, store, sets, nmock, run_one, make_rng, r1d, data_frac, rec, out, t_start):
    nbins, mechs, sens_bins = len(P["r1_bins"]), P["mechs"], list(P["sel_floor_sens_bins"])
    results, state, proj_log = selaux.run_mock_sets(sets, nmock, store, run_one, make_rng,
                                                    P["selfit_stop_h"], ctx.log)
    nf = {s["k"]: sum(selaux.nonfinite({f: r.get(f) for f in USED_FIELDS}) for r in results[s["k"]]) for s in sets}
    kof = {("R1", s["variant"], s["bin"], None, s["kind"], s["mech"], s["floor"]): s["k"] for s in sets}
    repro_bad, recmock = selfit_mock_check(results, sets, rec)
    out["mock_reproduction"] = {"n_mocks": sum(len(results[s["k"]]) for s in sets),
                                "n_mismatches": len(repro_bad), "mismatches": repro_bad[:50]}
    r1v = {v: r1_sel_bins(P, r1d, results, kof, nf, data_frac, v, "primary", nbins, mechs, sens_bins, nmock)
           for v in selaux.R1_VARIANTS}
    r1s = {v: r1_sel_bins(P, r1d, results, kof, nf, data_frac, v, "sens", nbins, mechs, sens_bins, nmock)
           for v in selaux.R1_VARIANTS}
    for vv in r1s.values():                       # the sensitivity copy: power-related fields only
        for B in vv["bins"]:
            B["mocks"] = {k: x for k, x in B["mocks"].items() if k.startswith("power")}
    lab = selaux.r1_label(r1v["S15E"]["verdict"], r1v["S15N"]["verdict"], r1v["Full"]["verdict"])
    labs = selaux.r1_label(r1s["S15E"]["verdict"], r1s["S15N"]["verdict"], r1s["Full"]["verdict"])
    if repro_bad:
        out["status"] = "not evaluable (reproduction): fit (o) differs from the recorded R1-SEL mocks"
        lab = {"label": out["status"], "computed_label_not_used": lab}
        labs = {"label": out["status"], "computed_label_not_used": labs}
    elif nmock != 50:                              # README 2.6: labels need 50 mocks in every set
        out["status"] = f"no label (exploration with {nmock} mocks per set; the label needs 50)"
        lab = {"label": out["status"], "computed_label_not_used": lab}
        labs = {"label": out["status"], "computed_label_not_used": labs}
    else:
        out["status"] = "evaluated"
    dstar_new, dstar_rec = {}, {}
    for v in selaux.R1_VARIANTS:
        for b in range(nbins):
            for fl, src_new, src_rec in (("primary", r1v, "variants"), ("sens", r1s, "floor_sensitivity")):
                dstar_new[(v, b, fl)] = src_new[v]["bins"][b]["d_star"]
                dstar_rec[(v, b, fl)] = rec[src_rec][v]["bins"][b]["d_star"]
    per_set = []                                   # reported, no verdict
    for s in sets:
        rr, x = results[s["k"]], recmock.get(s["k"])
        key = (s["variant"], s["bin"], s["floor"])
        dn, dr = dstar_new[key], dstar_rec[key]
        passes = lambda valley, d, ds: bool(valley and d is not None and d < ds)
        per_set.append({**{k: s[k] for k in ("k", "variant", "bin", "kind", "mech", "floor")},
                        "valley_new": int(sum(r["valley"] for r in rr)),
                        "valley_recorded": int(sum(x["valley"])) if x else None,
                        "valley_changed": int(sum(r["valley"] != r["o_valley"] for r in rr)),
                        "pass_changed": (int(sum(passes(r["valley"], r["d"], dn) != passes(x["valley"][j], x["d"][j], dr)
                                                 for j, r in enumerate(rr))) if x else None),
                        "i_used_by_k": {str(K): int(sum(r[f"i_used_k{K}"] for r in rr)) for K in range(1, P["kmax"] + 1)},
                        "i_used_k5": int(sum(r["i_used_k5"] == 1 for r in rr)),
                        "o_nonmonotone": int(sum(r["o_nonmonotone"] > 0 for r in rr)),
                        "new_nonmonotone": int(sum(r["nonmonotone"] > 0 for r in rr)),
                        "k_o": {str(K): int(sum(r["o_k"] == K for r in rr)) for K in range(1, P["kmax"] + 1)},
                        "k_new": {str(K): int(sum(r["k"] == K for r in rr)) for K in range(1, P["kmax"] + 1)},
                        "d_new_quantiles_5_50_80_95": [float(q) for q in np.percentile([r["d"] for r in rr], [5, 50, 80, 95])],
                        "mean_s_per_mock": float(np.mean(state[s["k"]]["times"]))})
    recv = rec["variants"]
    out.update({"label": lab, "label_floor_sensitivity": labs, "variants": r1v, "floor_sensitivity": r1s,
                "recorded_r1_sel": {"label": rec["label"]["label"],
                                    "verdicts": {v: recv[v]["verdict"] for v in selaux.R1_VARIANTS},
                                    **{key: {v: [B[key] for B in recv[v]["bins"]] for v in selaux.R1_VARIANTS}
                                       for key in ("power", "d_star", "q", "fpr", "resolvable")}},
                "per_set": per_set, "nonfinite": {str(k): x for k, x in nf.items() if x},
                "mocks": {"n_sets": len(sets), "projections": proj_log, "elapsed_h_total": store.elapsed_s() / 3600,
                          "resumed": store.resumed, "resumes": store.resumes(),
                          "stop_limit_h": store.limit_h if store.limit_h is not None else P["selfit_stop_h"]},
                "runtime_h": (time.time() - t_start) / 3600, "params": P})
    ctx.save("r1_selfit", out)
    return {"R1-SEL-FIT": lab["label"], "R1-SEL-FIT floor 0.20": labs["label"], "status": out["status"]}


# =============================================================================================
# R1-ERR (README 2.7, T-054): error-scale power test of R1-SEL-FIT
# =============================================================================================
ERR_PCT_D = [5, 50, 80, 95]
ERR_PCT_AGE = [5, 50, 95]


def r1_mock_err(C, D, mech, rngs, pools, nstart, f):
    """One R1-ERR power mock (README 2.7): the R1-SEL-FIT power mock (primary power model) with the
    deviate scaled by f, fitted with f = 1 exactly as in R1-SEL-FIT. A RuntimeError of the generator
    (mocks.catalogue_sel, the latent sampler or the r draw inside it) is a generator failure, returned
    as gen_fail = True (feasibility rule); an error of the fits is raised, as in R1-SEL-FIT."""
    return mock_scaled(C, D, "power", mech, rngs, pools, nstart, f, 1.0)


def mock_scaled(C, D, kind, mech, rngs, pools, nstart, f, fit_f):
    """An R1 mock drawn with true errors f x e (selfit_catalogue on rngs[0]; kind null_sn, null_sp or power
    with the primary power model) and fitted by the R1-SEL-FIT procedure with the error scale fit_f
    (R1-ERR: fit_f = 1; R1-ERRCAL: fit_f = f). A RuntimeError of the generator is returned as
    gen_fail = True; an error of the fits is raised."""
    stats = {}
    try:
        cat, par = selfit_catalogue(C, D, kind, mech, "primary", rngs[0], pools, f=f, stats=stats)
    except RuntimeError:
        return {"gen_fail": True, "d": None, "valley": None, "k": None, "pass_rate": None,
                "dropped": stats.get("dropped"), "drawn": stats.get("drawn")}
    res = selfit_fits(C, D, cat, par, rngs, nstart, f=fit_f)
    age = np.percentile(cat["A"], ERR_PCT_AGE)
    res.update({"gen_fail": False, "dropped": int(stats["dropped"]), "drawn": int(stats["drawn"]),
                **{f"age_p{q}": float(a) for q, a in zip(ERR_PCT_AGE, age)}})
    return res


def r1_data_refit(C, df, F, b, variant, coef, f, nulls=False, floor=None):
    """README 2.7 companion data refit: the R1 data fit of one metal-poor bin and variant with the error
    scale f in the likelihood (run.onedim with f); 40 starts on default_rng([seed, 1000 + b, code, 50,
    round(100 f)]); K = 1..kmax by BIC and the K = 5 rule. No power model.
    nulls=True (README 2.8, R1-ERRCAL): after the mixture fits, computed exactly as above (so d and K are
    R1-ERR's companion refits), the two null families are fitted with f on the same stream
    (r1_null_fits), and the result also carries what the R1-ERRCAL mocks need: the young-side edge and
    peaks, the fits per K, the null parameters, and (private) the mock fit starts per K (with K = 5 if
    fitted) and the latent density.
    floor (README 2.10, R1-FLOOR): the components' sigma lower bound in every K = 1-5 fit (m0.OneD.sigma_floor);
    with floor set (and nulls False) the result also carries the edge, peaks, cap, the fits and NLL per K, the
    K = 5 fit and the convergence flags. floor=0.1 is the default bound exactly."""
    P = C.P
    lo, hi = P["r1_bins"][b]
    feh = df["feh"].to_numpy()
    s15 = variant != "Full"
    m = (F["s15"] if s15 else F["valid"]) & (feh >= lo) & (feh < hi)
    model = onedim(C, df["age"].to_numpy()[m], df["eage"].to_numpy()[m], s15, f=f, sel=R1_SEL_MODE[variant],
                   ptab=coef if variant == "S15E" else None)
    if floor is not None:
        model.sigma_floor = float(floor)
    w = model.cells.w
    rng = np.random.default_rng([P["seed"], 1000 + b, selaux.R1_CODES[variant], 50, int(round(100 * f))])
    fits = fit_mixtures(C, model, model.cells.A, w, P["kmax"], nstart=P["nstart_r1_data"], rng=rng)
    kbest, bics = choose_k(fits, model.cells.nstar)
    v, p, k5 = shape_from_fits(C, model, fits, kbest, model.cells.A, w, rng=rng, nstart=P["nstart_r1_data"])
    out = {"f": float(f), "variant": variant, "bin": [lo, hi], "n": int(m.sum()), "d": float(v["d"]),
           "k": int(v["k"]), "valley": bool(v["valley"]), "d_lt_d_cap": bool(v["d"] < P["d_cap"]),
           "valley_t": v["t"], "bic": {str(k): float(x) for k, x in bics.items()}}
    if floor is not None and not nulls:
        out.update({"floor": float(floor), "edge": v["edge"], "peaks": v["peaks"], "cap": bool(v["cap"]),
                    "fits": {str(K): [float(x) for x in th] for K, (th, _) in fits.items()},
                    "nll": {str(K): float(nll) for K, (_, nll) in fits.items()},
                    "k5": None if k5 is None else [float(x) for x in k5],
                    "mix_converged": {str(k): bool(x) for k, x in model.converged.items()},
                    "k5_converged": v.get("k5_converged")})
    if nulls:
        starts = {K: th for K, (th, _) in fits.items()}
        if k5 is not None:
            starts[P["kmax"] + 1] = k5
        sn, sp = r1_null_fits(P, model, rng)
        out.update({"edge": v["edge"], "peaks": v["peaks"], "cap": bool(v["cap"]), "ncells": int(len(w)),
                    "fits": {str(K): [float(x) for x in th] for K, (th, _) in fits.items()},
                    "k5": None if k5 is None else [float(x) for x in k5],
                    "skewnorm": [float(x) for x in sn.x], "splitnorm": [float(x) for x in sp.x],
                    "null_nll": {"skewnorm": float(sn.fun), "splitnorm": float(sp.fun)},
                    "null_converged": {"skewnorm": bool(sn.success), "splitnorm": bool(sp.success)},
                    "mix_converged": {str(k): bool(x) for k, x in model.converged.items()},
                    "_starts": starts, "_p": p})
    return out


def bin_name(P, b):
    lo, hi = P["r1_bins"][b]
    return f"[{lo:g}, {hi:g})"


def err_generator_check(P, rfit, run_one_f1):
    """README 2.7 check (b): mock j = 0 of each primary power set of the R1-ERR bins, regenerated by the
    new code at f = 1 on R1-SEL-FIT's streams and set numbers, must give the recorded d (absolute 1e-9)
    and valley flag. run_one_f1(variant, bin, mech, k) returns the mock result."""
    nbins = len(P["r1_bins"])
    kfit = {(s["variant"], s["bin"], s["mech"]): s["k"]
            for s in selaux.selfit_sets(nbins, P["mechs"], list(P["sel_floor_sens_bins"]))
            if s["kind"] == "power" and s["floor"] == "primary"}
    rows, bad = [], []
    for v in selaux.R1_VARIANTS:
        for b in P["err_bins"]:
            for mech in P["mechs"]:
                k = kfit[(v, b, mech)]
                recm = rfit["variants"][v]["bins"][b]["mocks"][f"power_{mech}"]
                r = run_one_f1(v, b, mech, k)
                ok = (recm["k"] == k and not r.get("gen_fail") and r["d"] is not None
                      and abs(r["d"] - recm["d"][0]) <= 1e-9 and bool(r["valley"]) == bool(recm["valley"][0]))
                rows.append({"variant": v, "bin": b, "mech": mech, "k": k, "d": r["d"], "valley": r["valley"],
                             "d_recorded": recm["d"][0], "valley_recorded": recm["valley"][0], "ok": bool(ok)})
                if not ok:
                    bad.append([v, b, mech])
    return {"n": len(rows), "mismatches": bad, "rows": rows}


def _pct(xs, qs):
    xs = [x for x in xs if x is not None]
    return [float(q) for q in np.percentile(xs, qs)] if xs else None


def err_evaluate(P, sets, results, times, rfit, data_age_pct=None, data_frac=None):
    """README 2.7 decision rules and reported items from the mock results (k -> list of result dicts).
    rfit: r1_selfit.json (data d, the f = 1 row, the metal-rich bins of the R1 verdict at f). Pure: no
    fits, no files. Returns the r1_err.json body without the checks and run records."""
    nmock = int(P["err_n_mock"])
    bins, mechs = [int(b) for b in P["err_bins"]], list(P["mechs"])
    ladder = [float(x) for x in P["err_f"]]
    frac, frac_med = float(P["err_reach_frac"]), 0.5
    dcap = float(P["d_cap"])
    kmax = int(P["kmax"])
    data_d = {v: {b: float(rfit["variants"][v]["bins"][b]["d"]) for b in bins} for v in selaux.R1_VARIANTS}
    names = {b: bin_name(P, b) for b in bins}
    by = {(s["f"], s["variant"], s["bin"], s["mech"]): s for s in sets}
    # ---- per set (reported)
    per_set = []
    for s in sets:
        rr = results.get(s["k"], [])
        ok = [r for r in rr if not r.get("gen_fail")]
        ds, vs = [r["d"] for r in rr], [r["valley"] for r in rr]
        dd = data_d[s["variant"]][s["bin"]]
        n_reach, n_nov = selaux.err_counts(ds, vs, dd)
        row = {**{k: s[k] for k in ("k", "f", "variant", "bin", "mech")}, "bin_name": names[s["bin"]],
               "n_run": len(rr), "complete": len(rr) == nmock, "gen_fail": sum(1 for r in rr if r.get("gen_fail")),
               "d": ds, "valley": vs, "d_data": dd, "n_reach": n_reach,
               # 95% interval of n_reach / 50; for a set the feasibility rule left incomplete, of n_reach over
               # the mocks it ran (flagged; such a set enters no rule)
               "n_reach_cp95": (selaux.clopper_pearson(n_reach, nmock) if len(rr) >= nmock
                                else (selaux.clopper_pearson(n_reach, len(rr)) if rr else None)),
               "n_reach_cp95_over_completed": len(rr) < nmock, "n_novalley": n_nov,
               "n_d_ge_data_incl_novalley": n_reach + n_nov}
        if ok:
            has_age = all(f"age_p{q}" in r for r in ok for q in ERR_PCT_AGE)
            row.update({
                "frac_valley": sum(1 for r in ok if r["valley"]) / len(ok),
                "power_at_d_cap": sum(1 for r in ok if r["valley"] and r["d"] < dcap) / len(ok),
                "d_pct_5_50_80_95": _pct([r["d"] for r in ok], ERR_PCT_D),   # all mocks (d = 1 without a valley)
                "d_pct_5_50_80_95_valley_only": _pct([r["d"] for r in ok if r["valley"]], ERR_PCT_D),
                "k_chosen": {str(K): sum(1 for r in ok if r["k"] == K) for K in range(1, kmax + 1)},
                "i_used_by_k": {str(K): sum(1 for r in ok if r.get(f"i_used_k{K}")) for K in range(1, kmax + 1)},
                "i_used_k5": sum(1 for r in ok if r.get("i_used_k5") == 1),
                "nonmonotone": sum(1 for r in ok if (r.get("nonmonotone") or 0) > 0),
                "o_nonmonotone": sum(1 for r in ok if (r.get("o_nonmonotone") or 0) > 0),
                "mean_pass_rate": (float(np.mean([r["pass_rate"] for r in ok]))
                                   if s["variant"] != "Full" and all(r.get("pass_rate") is not None for r in ok)
                                   else None),
                "data_pass_frac": (data_frac or {}).get(f"R1_{s['bin']}") if s["variant"] != "Full" else None,
                "age_pct_5_50_95_median_over_mocks": ([float(np.median([r[f"age_p{q}"] for r in ok]))
                                                       for q in ERR_PCT_AGE] if has_age else None),
                "data_age_pct_5_50_95": (data_age_pct or {}).get(f"{s['variant']}_{s['bin']}"),
            })
        row["dropped_by_redraw_limit"] = sum(int(r.get("dropped") or 0) for r in rr)
        row["stars_drawn"] = sum(int(r.get("drawn") or 0) for r in rr)
        tt = times.get(s["k"], [])
        row["mean_s_per_mock"] = float(np.mean(tt)) if tt else None
        per_set.append(row)
    ps = {r["k"]: r for r in per_set}
    # ---- feasibility (the S15 term E sets decide; the ladder is cut at the first failing f)
    fails = [s["f"] for s in sets if s["variant"] == "S15E" and ps[s["k"]]["gen_fail"] > 0]
    cut_f = min(fails) if fails else None
    feasible = {f: (cut_f is None or f < cut_f) for f in ladder}
    for s in sets:                                  # every set of a feasible f has all its mocks
        if feasible[s["f"]] and not ps[s["k"]]["complete"]:
            raise RuntimeError(f"R1-ERR set k={s['k']} at feasible f={s['f']} has {ps[s['k']]['n_run']} "
                               f"of {nmock} mocks")
    # ---- per variant and f
    variants, f1 = {}, {}
    for v in selaux.R1_VARIANTS:
        rb = rfit["variants"][v]["bins"]
        row1 = []                                   # the f = 1 row from the R1-SEL-FIT per-mock d (reported)
        for b in bins:
            mk = rb[b]["mocks"]
            nr = {m: selaux.err_counts(mk[f"power_{m}"]["d"], mk[f"power_{m}"]["valley"], data_d[v][b])[0]
                  for m in mechs}
            row1.append({"bin": b, "bin_name": names[b], "n_reach": nr,
                         "explainable": selaux.err_explainable(nr, len(mk[f"power_{mechs[0]}"]["d"]), frac)})
        f1[v] = {"E": sum(x["explainable"] for x in row1), "bins": row1}
        per_f, E, Em, ex_names, exm_names, not_eval, nonfin = {}, {}, {}, {}, {}, [], False
        for f in ladder:
            ks = [by[(f, v, b, m)]["k"] for b in bins for m in mechs]
            nfail = sum(ps[k]["gen_fail"] for k in ks)
            if not feasible[f]:
                per_f[selaux.ffmt(f)] = {"status": "not feasible", "gen_fail": nfail}
                E[f] = Em[f] = None
                continue
            if nfail:                                # S15 term N / Full only (S15E failures cut the ladder)
                per_f[selaux.ffmt(f)] = {"status": "not evaluable at f", "gen_fail": nfail}
                E[f] = Em[f] = None
                not_eval.append(f)
                continue
            if any(selaux.nonfinite({fld: r.get(fld) for fld in USED_FIELDS}) for k in ks for r in results[k]):
                nonfin = True
            brows = []
            for b in bins:
                kk = {m: by[(f, v, b, m)]["k"] for m in mechs}
                nr = {m: ps[kk[m]]["n_reach"] for m in mechs}
                brows.append({"bin": b, "bin_name": names[b], "d_data": data_d[v][b], "n_reach": nr,
                              "n_novalley": {m: ps[kk[m]]["n_novalley"] for m in mechs},
                              "explainable": selaux.err_explainable(nr, nmock, frac),
                              "explainable_median_rule": selaux.err_explainable(nr, nmock, frac_med),
                              "power_at_d_cap": {m: ps[kk[m]]["power_at_d_cap"] for m in mechs}})
            E[f] = sum(x["explainable"] for x in brows)
            Em[f] = sum(x["explainable_median_rule"] for x in brows)
            ex_names[f] = [x["bin_name"] for x in brows if x["explainable"]]
            exm_names[f] = [x["bin_name"] for x in brows if x["explainable_median_rule"]]
            # the 2.1 verdict R1 would read at f: power at d* = 0.25 in the R1-ERR bins; data d, power-model
            # validity and the other bins (not run) as recorded in R1-SEL-FIT
            r1bins = []
            for b, B in enumerate(rb):
                B = dict(B)
                if b in bins:
                    pwb = next(x["power_at_d_cap"] for x in brows if x["bin"] == b)
                    B["resolvable"] = bool(all(p_ >= P["power_needed"] for p_ in pwb.values())
                                           and B["power_model"]["valid"])
                r1bins.append(B)
            verdict, _ = selaux.r1_verdict(r1bins, P["min_bins"], P["edge_range"])
            per_f[selaux.ffmt(f)] = {"status": "evaluated", "E": E[f], "E_median_rule": Em[f],
                                     "explainable_bins": ex_names[f], "explainable_bins_median_rule": exm_names[f],
                                     "bins": brows, "r1_verdict_at_f": verdict}
        ne = not_eval if v != "S15E" else ()
        variants[v] = {"per_f": per_f, "nonfinite": nonfin, "not_evaluable_at": not_eval,
                       "label": selaux.err_label(ladder, E, cut_f, ex_names, min_bins=int(P["err_min_bins"]),
                                                 n_bins=len(bins), nonfinite=nonfin, not_evaluable=ne),
                       "label_median_rule": selaux.err_label(ladder, Em, cut_f, exm_names,
                                                             min_bins=int(P["err_min_bins"]), n_bins=len(bins),
                                                             nonfinite=nonfin, not_evaluable=ne)}
    return {"ladder": ladder, "bins": bins, "bin_names": [names[b] for b in bins], "d_cap": dcap,
            "data_d": {v: [data_d[v][b] for b in bins] for v in selaux.R1_VARIANTS},
            "cut_f": cut_f, "feasible": {selaux.ffmt(f): x for f, x in feasible.items()},
            "f1_row": f1, "variants": variants, "per_set": per_set,
            "label": variants["S15E"]["label"], "label_median_rule": variants["S15E"]["label_median_rule"]}


def _is_formal(ctx):
    """True for `astrolab run` (writes results/), False for `astrolab explore` (explore/<date>-<tag>/)."""
    res = getattr(ctx, "results", None)
    return (getattr(ctx, "max_save_bytes", None) is None and res is not None
            and Path(res).resolve() == (HERE / "results").resolve())


def _store_root(ctx, store_root, name):
    """Checkpoint root of a mock block (R-SEL, R1-SEL-FIT, R1-ERR, R1-ERRCAL): an explicit store_root (tests) as given;
    the formal run's `<cache>/<name>`; an exploration's own `<cache>/<name>_explore/<date>-<tag>`, so that an
    exploration never writes into (or is pruned together with) the formal checkpoints (T-058)."""
    from astrolab import config
    if store_root:
        return Path(store_root)
    if _is_formal(ctx):
        return config.cache_dir() / name
    return config.cache_dir() / f"{name}_explore" / Path(ctx.results).name


def main_err(ctx, P, store_root=None, recorded=None, recorded_fit=None):
    """R1-ERR (README 2.7, T-054). Writes r1_err.json; r1_sel.json and r1_selfit.json are read, never written."""

    t_start = time.time()
    if hasattr(ctx, "record_suffix"):
        ctx.record_suffix = "_err"               # provenance_err.json, run_info_err.json
    C = Ctx(P)
    df = load(ctx, P)
    F = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh = df["feh"].to_numpy()
    assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_all = E_all / A_all
    F = dict(F, s15=F["s15"] & (A_all > 0))       # S15 samples without Age <= 0 (README 2.5 SEL-0, kept by 2.7)
    bins = [int(b) for b in P["err_bins"]]
    nmock = int(P["err_n_mock"])
    nstart = int(P["selfit_nstart"])
    seed = int(P["seed"])
    rec = recorded if recorded is not None else json.loads((HERE / "results" / "r1_sel.json").read_text(encoding="utf-8"))
    rfit = (recorded_fit if recorded_fit is not None
            else json.loads((HERE / "results" / "r1_selfit.json").read_text(encoding="utf-8")))
    # pass tables and pools of the R1-ERR bins (as main_selfit); the data bins' observed-age percentiles
    pools, coefs, data_frac, data_age = {}, {}, {}, {}
    for b in bins:
        lo, hi = P["r1_bins"][b]
        mask = F["valid"] & (feh >= lo) & (feh < hi)
        tab = _pass_table(P, A_all[mask], rel_all[mask], None, 1)
        coefs[b] = m0.pass_coefs(tab)
        pools[b] = _pools(tab, rel_all[mask])
        data_frac[f"R1_{b}"] = _frac(tab)
        for v in selaux.R1_VARIANTS:
            mv = (F["s15"] if v != "Full" else F["valid"]) & (feh >= lo) & (feh < hi)
            data_age[f"{v}_{b}"] = [float(x) for x in np.percentile(A_all[mv], ERR_PCT_AGE)]
    # check (a): the data fits equal r1_sel.json
    r1d, mism = {}, []
    for v in selaux.R1_VARIANTS:
        for b in bins:
            D = r1_data_sel(C, df, F, b, v, coefs[b])
            r1d[(v, b)] = D
            mism += selfit_data_check(D, rec["data_fits"][f"{v}_{b}"], rec["variants"][v]["bins"][b], f"{v}_{b}")
            ctx.log(f"R1-ERR data {v} bin {b}: K={D['shape']['k']} d={D['shape']['d']:.3f}")
    out = {"status": None, "n_mock": nmock, "seed_tags": [int(P["err_seed_tag"]), int(P["err_seed_tag_indep"])],
           "checks": {"data_fit_mismatches": mism},
           "threads": {**{k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")},
                       "cpu_count": os.cpu_count(),
                       "note": "environment variables of the last session (null: the libraries chose their own thread counts); every session of a run must use the same settings"}}

    def fail(status):
        out["status"] = status
        out["label"] = {"case": 1, "label": "not evaluable (reproduction)"}
        out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
        ctx.save("r1_err", out)
        return {"R1-ERR": out["label"]["label"], "status": status}
    if mism:
        return fail("not evaluable (reproduction): data fits differ from r1_sel.json")

    # check (b): the generator at f = 1 on R1-SEL-FIT's streams and set numbers
    def one_f1(v, b, mech, k):
        rngs = (selaux.mock_rng(seed, P["sel_seed_tag"], k, 0),
                np.random.default_rng([seed, int(P["selfit_seed_tag"]), int(k), 0]))
        return r1_mock_err(C, r1d[(v, b)], mech, rngs, pools[b], nstart, 1.0)
    gen = err_generator_check(P, rfit, one_f1)
    out["checks"]["generator_f1"] = gen
    ctx.log(f"R1-ERR check (b): {gen['n'] - len(gen['mismatches'])} of {gen['n']} mocks reproduced")
    if gen["mismatches"]:
        return fail("not evaluable (reproduction): the f = 1 generator differs from the recorded R1-SEL-FIT mocks")
    sets = selaux.err_sets(P["err_f"], bins, P["mechs"])
    root = _store_root(ctx, store_root, "s010_err_mocks")
    store = selaux.MockStore(root, _sel_key(P, df), name="R1-ERR", rule="README 2.7")   # refuses a stopped run without consent
    ctx.log(f"R1-ERR checkpoints: {store.dir} ({'resumed with consent' if store.resumed else 'new or continued'})")

    def run_one(s, rngs):
        return r1_mock_err(C, r1d[(s["variant"], s["bin"])], s["mech"], rngs, pools[s["bin"]], nstart, s["f"])

    def make_rng(k, j):
        return (selaux.mock_rng(seed, P["err_seed_tag"], k, j),
                np.random.default_rng([seed, int(P["err_seed_tag_indep"]), int(k), int(j)]))
    try:                                           # the lock is released on every path; checkpoints stay
        results, state, proj_log = selaux.run_mock_sets(sets, nmock, store, run_one, make_rng, P["err_stop_h"],
                                                        ctx.log, cut=err_cut, name="R1-ERR", rule="README 2.7")
        mock_info = {"n_sets": len(sets), "projections": proj_log, "elapsed_h_total": store.elapsed_s() / 3600,
                     "resumed": store.resumed, "resumes": store.resumes(),
                     "stop_limit_h": store.limit_h if store.limit_h is not None else P["err_stop_h"]}
    finally:
        store.release()
    ev = err_evaluate(P, sets, results, {k: st["times"] for k, st in state.items()}, rfit, data_age, data_frac)
    out.update(ev)
    if nmock != 50:                                # README 2.7: 50 mocks per set, no reduced fallback
        out["status"] = f"no label (exploration with {nmock} mocks per set; the label needs 50)"
        out["label"] = {"label": out["status"], "computed_label_not_used": ev["label"]}
        out["label_median_rule"] = {"label": out["status"], "computed_label_not_used": ev["label_median_rule"]}
    else:
        out["status"] = "evaluated"
    out["mocks"] = mock_info
    # companion data refits at each ladder f (reported; not decisive)
    comp = {v: {} for v in selaux.R1_VARIANTS}
    for f in [float(x) for x in P["err_f"]]:
        for v in selaux.R1_VARIANTS:
            comp[v][selaux.ffmt(f)] = []
            for b in bins:
                x = r1_data_refit(C, df, F, b, v, coefs[b], f)
                comp[v][selaux.ffmt(f)].append(x)
                ctx.log(f"R1-ERR companion refit f={f} {v} bin {b}: K={x['k']} d={x['d']:.3f}")
    out["companion_refits"] = comp
    out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
    ctx.save("r1_err", out)
    return {"R1-ERR": out["label"]["label"], "status": out["status"]}


def err_cut(s, res):
    """README 2.7 feasibility rule for selaux.run_mock_sets: a generator failure in an S15 term E set cuts
    the ladder at its f (no further mock of any set at that f or a larger one); a failure in a term N or
    Full set does not cut."""
    if s["variant"] == "S15E" and res.get("gen_fail"):
        f0 = s["f"]
        return lambda s2: s2["f"] >= f0
    return None


# =============================================================================================
# R1-ERRCAL (README 2.8, T-059): calibration of R1 with the error scale f in the data and mock fits
# =============================================================================================
def r1_mock_errcal(C, D, kind, mech, rngs, pools, nstart, f):
    """One R1-ERRCAL mock (README 2.8): drawn by R1-ERR's generator with true errors f x e (kind null_sn or
    null_sp from the null fits at f in D, or power from R1-SEL-FIT's primary power model) and fitted WITH f
    (the m0 kernels at f) by R1-SEL-FIT's procedure: fit (o) from the data fit at f (D["_starts"]) plus
    2 perturbations on rngs[0], fit (i) from data-independent starts on rngs[1]. A RuntimeError of the
    generator is returned as gen_fail = True; an error of the fits is raised."""
    return mock_scaled(C, D, kind, mech, rngs, pools, nstart, f, f)


def errcal_rngs(seed, P, k, j):
    """README 2.8 streams of mock j of set k: catalogue and fit (o) from default_rng([seed, 59, k, j]), fit (i)
    from default_rng([seed, 159, k, j])."""
    return (selaux.mock_rng(seed, P["errcal_seed_tag"], k, j),
            np.random.default_rng([int(seed), int(P["errcal_seed_tag_indep"]), int(k), int(j)]))


def errcal_cut(s, res):
    """README 2.8 generator-failure rule for selaux.run_mock_sets: after a generator failure no further
    mock of that f and variant is run (the other f and the other variants are unaffected)."""
    if res.get("gen_fail"):
        f0, v0 = s["f"], s["variant"]
        return lambda s2: s2["f"] == f0 and s2["variant"] == v0
    return None


def errcal_data_check(x, rerr, P, b, tol=1e-9):
    """README 2.8 check (a): d and K of a data fit at f equal R1-ERR's companion refit (r1_err.json
    companion_refits.<variant>.<f>, matched by bin; absolute tol). A missing record counts as a mismatch."""
    tag = f"{x['variant']}_{b}@f={selaux.ffmt(x['f'])}"
    recs = (rerr.get("companion_refits") or {}).get(x["variant"], {}).get(selaux.ffmt(x["f"]), [])
    rr = next((r for r in recs if list(r["bin"]) == list(P["r1_bins"][b])), None)
    if rr is None:
        return [f"{tag}.missing"]
    bad = []
    if not abs(float(x["d"]) - float(rr["d"])) <= tol:
        bad.append(f"{tag}.d")
    if int(x["k"]) != int(rr["k"]):
        bad.append(f"{tag}.k")
    return bad


def errcal_evaluate(P, sets, results, times, dfit, rfit, pmodels):
    """README 2.8 decision rules and reported items from the mock results (k -> list of result dicts).
    dfit: (f, variant, bin) -> data fit at f (r1_data_refit with nulls, public fields); rfit: r1_selfit.json
    (the two metal-rich bins of the five-bin verdict); pmodels: (variant, bin) -> the primary power model
    (its 'valid' flag enters resolvability, as in R1-SEL-FIT). Pure: no fits, no files. Returns the
    r1_errcal.json body without the checks and run records."""
    nmock = int(P["errcal_n_mock"])
    bins, mechs = [int(b) for b in P["errcal_bins"]], list(P["mechs"])
    fs = [float(x) for x in P["errcal_f"]]
    kmax, qrank, nbins = int(P["kmax"]), int(P["sel_q_rank"]), len(P["r1_bins"])
    names = {b: bin_name(P, b) for b in range(nbins)}
    # ---- per set (reported)
    per_set = []
    for s in sets:
        rr = results.get(s["k"], [])
        ok = [r for r in rr if not r.get("gen_fail")]
        row = {**{k: s[k] for k in ("k", "f", "variant", "bin", "kind", "mech")}, "bin_name": names[s["bin"]],
               "n_run": len(rr), "complete": len(rr) == nmock, "gen_fail": sum(1 for r in rr if r.get("gen_fail")),
               **({"fit_fail": sum(1 for r in rr if r.get("fit_fail"))} if any(r.get("fit_fail") for r in rr) else {}),
               "d": [r["d"] for r in rr], "valley": [r["valley"] for r in rr]}
        if ok:
            vt = [r["valley_t"] for r in ok if r["valley"] and r.get("valley_t") is not None]
            row.update({
                "frac_valley": sum(1 for r in ok if r["valley"]) / len(ok),
                "d_pct_5_50_80_95": _pct([r["d"] for r in ok], ERR_PCT_D),     # all mocks (d = 1 without a valley)
                "d_pct_5_50_80_95_valley_only": _pct([r["d"] for r in ok if r["valley"]], ERR_PCT_D),
                "k_chosen": {str(K): sum(1 for r in ok if r["k"] == K) for K in range(1, kmax + 1)},
                "i_used_by_k": {str(K): sum(1 for r in ok if r.get(f"i_used_k{K}")) for K in range(1, kmax + 1)},
                **({"i_used_k5": sum(1 for r in ok if r.get("i_used_k5") == 1)} if kmax == 4 else
                   {"i_used_kmm": sum(1 for r in ok if r.get("i_used_kmm") == 1)}),
                "nonmonotone": sum(1 for r in ok if (r.get("nonmonotone") or 0) > 0),
                "o_nonmonotone": sum(1 for r in ok if (r.get("o_nonmonotone") or 0) > 0),
                "median_valley_t_mocks": float(np.median(vt)) if vt else None,
                "mean_pass_rate": (float(np.mean([r["pass_rate"] for r in ok]))
                                   if s["variant"] != "Full" and all(r.get("pass_rate") is not None for r in ok)
                                   else None),
            })
        row["data_valley_t"] = dfit[(s["f"], s["variant"], s["bin"])].get("valley_t")
        row["dropped_by_redraw_limit"] = sum(int(r.get("dropped") or 0) for r in rr)
        tt = times.get(s["k"], [])
        row["mean_s_per_mock"] = float(np.mean(tt)) if tt else None
        per_set.append(row)
    ps = {r["k"]: r for r in per_set}
    by = {(s["f"], s["variant"], s["bin"], s["kind"], s["mech"]): s["k"] for s in sets}
    # ---- per variant and f
    variants = {}
    for v in selaux.R1_VARIANTS:
        rb = rfit["variants"][v]["bins"]
        per_f, verdicts = {}, {}
        for f in fs:
            ks = [by[(f, v, b, kind, m)] for b in bins for kind in selaux.R1_KINDS for m in mechs]
            nfail = sum(ps[k]["gen_fail"] for k in ks)
            if nfail:                                  # README 2.8: the generator failed in this f and variant
                per_f[selaux.ffmt(f)] = {"status": selaux.ERRCAL_GENERATOR, "gen_fail": nfail,
                                         "verdict": selaux.ERRCAL_GENERATOR}
                verdicts[f] = selaux.ERRCAL_GENERATOR
                continue
            for k in ks:                               # without a failure every set has all its mocks
                if not ps[k]["complete"]:
                    raise RuntimeError(f"R1-ERRCAL set k={k} (f={f}, {v}) has {ps[k]['n_run']} of {nmock} mocks")
            if any(selaux.nonfinite({fld: r.get(fld) for fld in USED_FIELDS}) for k in ks for r in results[k]):
                per_f[selaux.ffmt(f)] = {"status": selaux.ERRCAL_NONFINITE, "gen_fail": 0,
                                         "verdict": selaux.ERRCAL_NONFINITE}
                verdicts[f] = selaux.ERRCAL_NONFINITE
                continue
            brows, r1bins = [], []
            for b in range(nbins):
                if b not in bins:                      # metal-rich bins: R1-SEL-FIT's record, never almost disjoint
                    B = rb[b]
                    r1bins.append({"bin": list(P["r1_bins"][b]), "bin_name": names[b], "source": "r1_selfit.json",
                                   "resolvable": bool(B["resolvable"]), "almost_disjoint": False,
                                   "edge": B.get("edge"), "d": B.get("d")})
                    continue
                D_ = dfit[(f, v, b)]
                shape = {"d": D_["d"], "valley": D_["valley"], "edge": D_.get("edge"), "t": D_.get("valley_t")}
                res = {(kind, m): results[by[(f, v, b, kind, m)]] for kind in selaux.R1_KINDS for m in mechs}
                dec = r1_decide(P, {"shape": shape}, res, nmock, qrank=qrank)
                pm = pmodels[(v, b)]
                dec["resolvable_by_power"] = dec["resolvable"]
                dec["power_model_invalid"] = not pm["valid"]
                dec["resolvable"] = bool(dec["resolvable"] and pm["valid"])
                dec.update({"bin": D_["bin"], "bin_name": names[b], "source": "R1-ERRCAL", "k": D_["k"],
                            "valley": D_["valley"], "n": D_["n"],
                            "sets": {f"{kind}_{m}": by[(f, v, b, kind, m)] for kind in selaux.R1_KINDS for m in mechs}})
                for kind in selaux.R1_KINDS:           # q_s and the pass fraction at d* in the per-set rows
                    for m in mechs:
                        row = ps[by[(f, v, b, kind, m)]]
                        row["d_star"] = dec["d_star"]
                        if kind == "power":
                            row["power_at_d_star"] = dec["power"][m]
                        else:
                            row["q_s"] = dec["q"][f"{kind}_{m}"]
                            row["fpr_at_d_star"] = dec["fpr"][f"{kind}_{m}"]
                brows.append(dec)
                r1bins.append(dec)
            verdict, med = selaux.r1_verdict(r1bins, P["min_bins"], P["edge_range"])
            verdicts[f] = verdict
            per_f[selaux.ffmt(f)] = {
                "status": "evaluated", "verdict": verdict, "median_edge": med,
                "n_resolvable": sum(1 for x in r1bins if x["resolvable"]),
                "n_almost_disjoint": sum(1 for x in r1bins if x["resolvable"] and x["almost_disjoint"]),
                "bins": brows, "metal_rich_from_r1_selfit": [x for x in r1bins if x.get("source") == "r1_selfit.json"]}
        variants[v] = {"per_f": per_f, "verdicts": {selaux.ffmt(f): verdicts[f] for f in fs},
                       "label": selaux.errcal_label(fs, verdicts)}
    return {"f": fs, "bins": bins, "bin_names": [names[b] for b in bins], "d_cap": float(P["d_cap"]),
            "variants": variants, "per_set": per_set, "label": variants["S15E"]["label"],
            "labels": {v: variants[v]["label"] for v in selaux.R1_VARIANTS}}


ERRCAL_SPEC = {"name": "R1-ERRCAL", "out": "r1_errcal", "suffix": "_errcal", "store": "s010_errcal_mocks",
               "check_src": "r1_err", "rule": "README 2.8"}


def main_errcal(ctx, P, store_root=None, recorded=None, recorded_fit=None, recorded_err=None, spec=None):
    """R1-ERRCAL (README 2.8, T-059). Writes r1_errcal.json; r1_sel.json, r1_selfit.json and r1_err.json are
    read, never written. spec (README 2.13, R1-KFREE): the same calibration under another name, output, store,
    check (a) and evaluation; recorded_err is then the record that check (a) compares against."""
    spec = spec or ERRCAL_SPEC
    name = spec["name"]
    t_start = time.time()
    if hasattr(ctx, "record_suffix"):
        ctx.record_suffix = spec["suffix"]       # provenance_errcal.json, run_info_errcal.json (R1-ERRCAL)
    C = Ctx(P)
    df = load(ctx, P)
    F = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh = df["feh"].to_numpy()
    assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_all = E_all / A_all
    F = dict(F, s15=F["s15"] & (A_all > 0))       # S15 samples without Age <= 0 (README 2.5 SEL-0, as R1-ERR)
    bins = [int(b) for b in P["errcal_bins"]]
    fs = [float(x) for x in P["errcal_f"]]
    nmock = int(P["errcal_n_mock"])
    nstart = int(P["selfit_nstart"])
    seed = int(P["seed"])

    def load_res(name):
        return json.loads((HERE / "results" / f"{name}.json").read_text(encoding="utf-8"))
    rec = recorded if recorded is not None else load_res("r1_sel")
    rfit = recorded_fit if recorded_fit is not None else load_res("r1_selfit")
    rerr = recorded_err if recorded_err is not None else load_res(spec["check_src"])
    check_a = spec.get("check", errcal_data_check)
    # pass tables and pools of the R1-ERRCAL bins (as main_err)
    pools, coefs = {}, {}
    for b in bins:
        lo, hi = P["r1_bins"][b]
        mask = F["valid"] & (feh >= lo) & (feh < hi)
        tab = _pass_table(P, A_all[mask], rel_all[mask], None, 1)
        coefs[b] = m0.pass_coefs(tab)
        pools[b] = _pools(tab, rel_all[mask])
    # data fits at f (mixtures as R1-ERR's companion refits, then the null fits with f); check (a)
    r1d, dfit, pmodels, mism = {}, {}, {}, []
    for f in fs:
        for v in selaux.R1_VARIANTS:
            for b in bins:
                recd = rec["data_fits"][f"{v}_{b}"]
                x = r1_data_refit(C, df, F, b, v, coefs[b], f, nulls=True)
                if x["n"] != recd["n"]:
                    raise RuntimeError(f"{name} data bin {v} {b}: n = {x['n']} differs from r1_sel.json ({recd['n']})")
                pm = recd["power_models"]["primary"]          # R1-SEL-FIT's primary power model, floor 0.12
                pmodels[(v, b)] = pm
                r1d[(f, v, b)] = {"variant": v, "_n": x["n"], "_starts": x["_starts"], "skewnorm": x["skewnorm"],
                                  "splitnorm": x["splitnorm"], "power_models": {"primary": pm}}
                dfit[(f, v, b)] = _clean(x)
                mism += check_a(x, rerr, P, b)
                ctx.log(f"{name} data f={f} {v} bin {b}: K={x['k']} d={x['d']:.3f} "
                        f"skewnorm={x['skewnorm']} splitnorm={x['splitnorm']}")
    out = {"status": None, "n_mock": nmock,
           "seed_tags": [int(P["errcal_seed_tag"]), int(P["errcal_seed_tag_indep"])],
           "checks": {"data_fit_mismatches": mism},
           "threads": {**{k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")},
                       "cpu_count": os.cpu_count(),
                       "note": "environment variables of the last session (null: the libraries chose their own "
                               "thread counts); every session of a run must use the same settings"},
           "data_fits": {selaux.ffmt(f): {v: [dfit[(f, v, b)] for b in bins] for v in selaux.R1_VARIANTS} for f in fs},
           "power_models": {v: [pmodels[(v, b)] for b in bins] for v in selaux.R1_VARIANTS}}
    if mism:
        out["status"] = (f"not evaluable (reproduction): data fits at f differ from {spec['check_src']}.json "
                         + ("companion_refits" if spec["check_src"] == "r1_err" else "data_fits"))
        out["label"] = selaux.errcal_label(fs, {}, reproduction_ok=False)
        out["labels"] = {v: out["label"] for v in selaux.R1_VARIANTS}
        out.update({"runtime_h": (time.time() - t_start) / 3600, **spec.get("params", {"params": P})})
        ctx.save(spec["out"], out)
        return {name: out["label"], "status": out["status"]}
    sets = selaux.errcal_sets(fs, bins, P["mechs"])
    root = _store_root(ctx, store_root, spec["store"])
    store = selaux.MockStore(root, _sel_key(P, df), name=name, rule=spec["rule"])
    ctx.log(f"{name} checkpoints: {store.dir} ({'resumed with consent' if store.resumed else 'new or continued'})")
    # README 2.8 amendment 11 (gate 1): the mock inputs (the 18 data and null fits at f) are fixed by the first
    # session; a later session must reproduce them exactly, else it stops before any mock
    side = Path(store.dir) / "errcal_data_fits.json"
    cur = json.dumps(out["data_fits"], sort_keys=True)
    if side.exists():
        if side.read_text(encoding="utf-8") != cur:
            store.release()
            raise RuntimeError(f"{name} refused: the data and null fits at f differ from the first session's "
                               "(the same thread settings are required in every session, README 2.8 amendment 11)")
    else:
        side.write_text(cur, encoding="utf-8")

    def run_one(s, rngs):
        if not spec.get("catch_fit"):
            return r1_mock_errcal(C, r1d[(s["f"], s["variant"], s["bin"])], s["kind"], s["mech"], rngs,
                                  pools[s["bin"]], nstart, s["f"])
        try:                                       # README 2.13: a fit error cuts its (f, variant) like the generator
            return r1_mock_errcal(C, r1d[(s["f"], s["variant"], s["bin"])], s["kind"], s["mech"], rngs,
                                  pools[s["bin"]], nstart, s["f"])
        except RuntimeError as exc:
            ctx.log(f"{name} fit error in set {s['k']} ({s['variant']}, f={s['f']}): {exc}")
            return {"gen_fail": True, "fit_fail": True, "fit_error": str(exc)[:200], "d": None, "valley": None,
                    "k": None, "pass_rate": None}

    def make_rng(k, j):
        return errcal_rngs(seed, P, k, j)
    try:                                           # the lock is released on every path; checkpoints stay
        results, state, proj_log = selaux.run_mock_sets(sets, nmock, store, run_one, make_rng, P["errcal_stop_h"],
                                                        ctx.log, cut=errcal_cut, name=name, rule=spec["rule"])
        mock_info = {"n_sets": len(sets), "projections": proj_log, "elapsed_h_total": store.elapsed_s() / 3600,
                     "resumed": store.resumed, "resumes": store.resumes(),
                     "stop_limit_h": store.limit_h if store.limit_h is not None else P["errcal_stop_h"]}
    finally:
        store.release()
    ev = errcal_evaluate(P, sets, results, {k: st["times"] for k, st in state.items()}, dfit, rfit, pmodels)
    if "post" in spec:                             # README 2.13: R1-KFREE's readings replace the 2.8 verdicts
        ev = spec["post"](P, ev, rerr)
    out.update(ev)
    if nmock != 50:                                # as 2.6 and 2.7: labels need 50 mocks in every set
        out["status"] = f"no label (exploration with {nmock} mocks per set; the label needs 50)"
        out["computed_labels_not_used"] = ev["labels"]
        out["label"] = out["status"]
        out["labels"] = {v: out["status"] for v in selaux.R1_VARIANTS}
    else:
        out["status"] = "evaluated"
    out["mocks"] = mock_info
    out.update({"runtime_h": (time.time() - t_start) / 3600, **spec.get("params", {"params": P})})
    ctx.save(spec["out"], out)
    return {name: out["label"], "S15N": out["labels"]["S15N"], "Full": out["labels"]["Full"],
            "status": out["status"]}


# =============================================================================================
# R1-KFREE (README 2.13, T-092): R1-ERRCAL's calibration of the deciding bin with K = 1-6
# =============================================================================================
KFREE_CANNOT = "cannot resolve"
KFREE_DISJOINT = "almost disjoint"
KFREE_NOT = "not almost disjoint"
KFREE_FIT = "not evaluable (fit error)"


def kfree_params(P):
    """README 2.13: the copy of PARAMS R1-ERRCAL's code runs on: kmax = kfree_kmax and the errcal_* settings
    replaced by the kfree_* ones."""
    return dict(P, kmax=int(P["kfree_kmax"]), errcal_f=[float(x) for x in P["kfree_f"]],
                errcal_bins=[int(b) for b in P["kfree_bins"]], errcal_n_mock=int(P["kfree_n_mock"]),
                errcal_seed_tag=int(P["kfree_seed_tag"]), errcal_seed_tag_indep=int(P["kfree_seed_tag_indep"]),
                errcal_stop_h=float(P["kfree_stop_h"]))


def kfree_data_check(x, rcal, P, b, tol=1e-9):
    """README 2.13 check (a): at an f that R1-ERRCAL ran, the K = 1-4 data fits equal r1_errcal.json's data_fits
    (every parameter within tol), and where R1-ERRCAL fitted K = 5 (its k5), the K = 5 fit equals it. At an f
    R1-ERRCAL did not run (not in r1_errcal.json "f", i.e. 2.4) there is nothing to compare; at an f it ran, a
    missing record is a mismatch. Returns the list of mismatches."""
    fk = selaux.ffmt(x["f"])
    tag = f"{x['variant']}_{b}@f={fk}"
    if float(x["f"]) not in [float(v) for v in rcal.get("f", [])]:
        return []                                   # an f R1-ERRCAL did not run (2.4): nothing to compare
    recs = (rcal.get("data_fits") or {}).get(fk)
    if recs is None:
        return [f"{tag}.missing"]
    try:
        rec = recs[x["variant"]][list(rcal["bins"]).index(int(b))]
    except (KeyError, ValueError, IndexError):
        return [f"{tag}.missing"]
    bad = []

    def cmp(nm, a, c):
        a, c = np.asarray(a, float), np.asarray(c, float)
        if a.shape != c.shape or not np.all(np.abs(a - c) <= tol):
            bad.append(f"{tag}.{nm}")
    for K in ("1", "2", "3", "4"):
        if K not in rec.get("fits", {}) or K not in x["fits"]:
            bad.append(f"{tag}.fits.{K}.missing")
        else:
            cmp(f"fits.{K}", x["fits"][K], rec["fits"][K])
    if rec.get("k5") is not None:
        if "5" not in x["fits"]:
            bad.append(f"{tag}.fits.5.missing")
        else:
            cmp("fits.5", x["fits"]["5"], rec["k5"])
    return bad


def kfree_reading(dec):
    """README 2.13 reading 1 of one evaluated bin decision (r1_decide plus the power-model flag)."""
    if not dec["resolvable"]:
        return KFREE_CANNOT
    return KFREE_DISJOINT if dec["almost_disjoint"] else KFREE_NOT


def kfree_post(P, ev, rcal):
    """README 2.13 readings from errcal_evaluate's output (P: the kfree_params copy; rcal: r1_errcal.json).
    Per variant and f: the bin reading (or the 2.8 not-evaluable status), and at the f R1-ERRCAL ran the
    conditional 2.1 verdict with this bin from R1-KFREE and the other four as R1-ERRCAL recorded them. The 2.8
    five-bin verdicts of errcal_evaluate (other bins from R1-SEL-FIT) are removed: they do not apply here."""
    fs = [float(x) for x in P["errcal_f"]]
    (b,) = [int(x) for x in P["errcal_bins"]]
    lohi = list(P["r1_bins"][b])
    variants = {}
    for v in selaux.R1_VARIANTS:
        per_f = ev["variants"][v]["per_f"]
        readings, cond = {}, {}
        for f in fs:
            fk = selaux.ffmt(f)
            e = per_f[fk]
            for key in ("verdict", "median_edge", "n_resolvable", "n_almost_disjoint", "metal_rich_from_r1_selfit"):
                e.pop(key, None)
            if e["status"] != "evaluated":
                fit_fail = sum(r.get("fit_fail", 0) for r in ev["per_set"] if r["variant"] == v and float(r["f"]) == f)
                readings[fk] = KFREE_FIT if fit_fail else e["status"]
                e["status"] = readings[fk]
                continue
            (dec,) = e["bins"]
            readings[fk] = kfree_reading(dec)
            if int(dec["k"]) == int(P["kmax"]):            # README 2.13: the data fit sits at the new cap
                readings[fk] += f" (at the K = {int(P['kmax'])} cap)"
            e["reading"] = readings[fk]
            rc = ((rcal.get("variants") or {}).get(v, {}).get("per_f") or {}).get(fk)
            if rc is None or rc.get("status") != "evaluated":
                continue
            others = [x for x in rc["bins"] if list(x["bin"]) != lohi] + list(rc["metal_rich_from_r1_selfit"])
            if len(others) != len(P["r1_bins"]) - 1:
                raise RuntimeError(f"R1-KFREE: r1_errcal.json {v} f={fk} does not hold the other four bins")
            verdict, med = selaux.r1_verdict(others + [dec], P["min_bins"], P["edge_range"])
            cond[fk] = {"verdict": verdict, "median_edge": med,
                        "r1_errcal_verdict": rc.get("verdict"),
                        "n_resolvable": sum(1 for x in others + [dec] if x["resolvable"]),
                        "n_almost_disjoint": sum(1 for x in others + [dec] if x["resolvable"] and x["almost_disjoint"]),
                        "note": "mixed K rules: this bin K = 1-6 (R1-KFREE), the other metal-poor bins K = 1-4 "
                                "(R1-ERRCAL), the metal-rich bins R1-SEL-FIT"}
        variants[v] = {"per_f": per_f, "readings": readings, "conditional_verdicts": cond,
                       "label": "; ".join(f"at f = {fk}: {r}" for fk, r in readings.items())}
    out = dict(ev, variants=variants)
    # reported only (README 2.13): R1-ERRCAL's null fits of this bin, next to this run's (data_fits, with null_nll);
    # 2.13 expected them to differ, but the formal run found them identical (README 5.9, correction)
    cmp = {}
    for fk, recs in (rcal.get("data_fits") or {}).items():
        if fk in [selaux.ffmt(f) for f in fs] and b in list(rcal.get("bins", [])):
            i = list(rcal["bins"]).index(b)
            cmp[fk] = {v: {n: recs[v][i].get(n) for n in ("skewnorm", "splitnorm")} for v in recs}
    out["null_fits_r1_errcal"] = cmp
    out["label"] = variants["S15E"]["label"]
    out["labels"] = {v: variants[v]["label"] for v in selaux.R1_VARIANTS}
    return out


def main_kfree(ctx, P, store_root=None, recorded=None, recorded_fit=None, recorded_cal=None):
    """R1-KFREE (README 2.13, T-092): R1-ERRCAL's code on kfree_params(P). Writes r1_kfree.json; r1_sel.json,
    r1_selfit.json and r1_errcal.json are read, never written."""
    P2 = kfree_params(P)
    spec = {"name": "R1-KFREE", "out": "r1_kfree", "suffix": "_kfree", "store": "s010_kfree_mocks",
            "check_src": "r1_errcal", "check": kfree_data_check, "post": kfree_post, "rule": "README 2.13", "catch_fit": True,
            "params": {"params": P, "params_effective": P2}}
    return main_errcal(ctx, P2, store_root=store_root, recorded=recorded, recorded_fit=recorded_fit,
                       recorded_err=recorded_cal, spec=spec)


# =============================================================================================
# R1-ERRMM (README 2.9, T-064): mismatched-f null (part A) and bootstrap of the data's d (part B)
# =============================================================================================
ERRMM_READ = ("r1_sel", "r1_selfit", "r1_err", "r1_errcal")


def mixture_bounds(th, K, tol=1e-6, floor=0.1):
    """README 2.9: components of a K-component mixture theta (means, log widths, logits; m0.fit_mixture) at
    each bound: log sigma within tol of ln floor (0.1 Gyr unless README 2.10 raises it) or ln 10, mu within tol
    of -5 or 25 Gyr."""
    th = np.asarray(th, float)
    mu, ls = th[:K], th[K:2 * K]
    return {"n_sig_lo": int(np.sum(np.abs(ls - np.log(floor)) <= tol)),
            "n_sig_hi": int(np.sum(np.abs(ls - np.log(10.0)) <= tol)),
            "n_mu_lo": int(np.sum(np.abs(mu + 5.0) <= tol)), "n_mu_hi": int(np.sum(np.abs(mu - 25.0) <= tol))}


def errmm_rngs(seed, P, k, j):
    """README 2.9 streams of part-A mock j of set k: catalogue and fit (o) from default_rng([seed, 64, k, j]),
    fit (i) from default_rng([seed, 164, k, j])."""
    return (selaux.mock_rng(seed, P["errmm_seed_tag"], k, j),
            np.random.default_rng([int(seed), int(P["errmm_seed_tag_indep"]), int(k), int(j)]))


def errmm_boot_rngs(seed, P, b, j, variant):
    """README 2.9 streams of bootstrap replicate j of bin b: the resample from default_rng([seed, 65, b, j])
    (shared by the three variants); the variant's fit (o) from default_rng([seed, 65, b, j, 1 + code_v]) and
    fit (i) from default_rng([seed, 165, b, j, 1 + code_v])."""
    c = 1 + selaux.R1_CODES[variant]
    t, ti = int(P["errmm_boot_tag"]), int(P["errmm_boot_tag_indep"])
    return (np.random.default_rng([int(seed), t, int(b), int(j)]),
            np.random.default_rng([int(seed), t, int(b), int(j), c]),
            np.random.default_rng([int(seed), ti, int(b), int(j), c]))


def errmm_cut(s, res):
    """README 2.9 (as 2.8): after a generator failure no further mock of that pair and variant is run."""
    if res.get("gen_fail"):
        g0, F0, v0 = s["g"], s["F"], s["variant"]
        return lambda s2: s2["g"] == g0 and s2["F"] == F0 and s2["variant"] == v0
    return None


def errmm_mock(C, D, kind, mech, rngs, pools, nstart, g, F):
    """One part-A mock (README 2.9): a null of D (the null parameters at g) drawn with true errors g x e by
    R1-ERR's generator and fitted with F by R1-ERRCAL's procedure (fit (o) from D["_starts"], the data fit at
    F). With g = F and D of R1-ERRCAL this is run.r1_mock_errcal."""
    return mock_scaled(C, D, kind, mech, rngs, pools, nstart, g, F)


def errmm_resample(n_parent, j, nboot, rng):
    """README 2.9 part B: the rows of replicate j (catalogue row order of the bin's parent). j < nboot draws
    rng.integers(0, n_parent, n_parent); j = nboot is the unresampled data (all rows in order, no draw)."""
    if j == nboot:
        return np.arange(n_parent)
    return rng.integers(0, n_parent, n_parent)


def errmm_boot_fit(C, D, Ap, Ep, variant, rngs_fit, nstart, f, keep_fits=False):
    """Fit one bootstrap replicate (README 2.9 part B): Ap, Ep the replicate's parent (bin stars with finite
    Age, e_Age > 0, finite [Fe/H]); the S15 sample is e/A < cut with A > 0; term E's pass table comes from the
    replicate's parent (selfit_fits); fitted with f by the mock procedure. The pass rate is the S15 size over
    the parent size (None for Full). A RuntimeError of the fits is returned as fit_fail = True."""
    P = C.P
    if variant == "Full":
        cat, par = {"A": Ap, "e": Ep}, None
        n_used = len(Ap)
    else:
        with np.errstate(divide="ignore", invalid="ignore"):
            m = (Ep / Ap < P["cut"]) & (Ap > 0)
        cat, par = {"A": Ap[m], "e": Ep[m]}, {"A": Ap, "e": Ep}
        n_used = int(m.sum())
    D2 = dict(D, _n=n_used)
    try:
        with np.errstate(divide="ignore", invalid="ignore"):          # e/A of Age <= 0 rows in term E's table
            res = selfit_fits(C, D2, cat, par, rngs_fit, nstart, f=f, **({"keep_fits": True} if keep_fits else {}))
    except RuntimeError:
        return {"fit_fail": True, "d": None, "valley": None, "k": None, "pass_rate": None, "n": n_used}
    res["pass_rate"] = (n_used / len(Ap)) if variant != "Full" else None
    res.update({"fit_fail": False, "n": n_used})
    return res


# =============================================================================================
# R1-FLOOR (README 2.10, T-067 step 1)
# =============================================================================================
FLOOR_READ = ("r1_selfit", "r1_err", "r1_errcal", "r1_errmm")
FLOOR_DNLL_TOL = 1e-6


def floor_fit_failed(x):
    """README 2.10 failure rule: a RuntimeError (x is None), a non-finite d or K, or, when the refit has a
    valley, a non-finite valley age or edge. A refit without a valley (d = 1, no age, no edge) is valid."""
    if x is None:
        return True

    def fin(v):
        return (isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_))
                and bool(np.isfinite(v)))
    if not fin(x.get("d")) or not fin(x.get("k")):
        return True
    if x.get("valley"):
        return not (fin(x.get("valley_t")) and fin(x.get("edge")))
    return False


def floor_check_a(x, rec, tol_d=1e-9, tol_th=1e-6):
    """README 2.10 check (a) for one (variant, bin): the refit at the default floor against R1-ERRCAL's data fit
    at 2.81 (r1_errcal.json data_fits["2.81"][variant][bin]): d (absolute 1e-9), K, valley age and edge exactly,
    the chosen K's parameters (absolute 1e-6) and the star count. Returns the mismatching fields."""
    bad = []
    if int(x["n"]) != int(rec["n"]):
        bad.append("n")
    if not abs(float(x["d"]) - float(rec["d"])) <= tol_d:
        bad.append("d")
    if int(x["k"]) != int(rec["k"]):
        bad.append("k")
    if x.get("valley_t") != rec.get("valley_t"):
        bad.append("valley_t")
    if x.get("edge") != rec.get("edge"):
        bad.append("edge")
    k = str(int(rec["k"]))
    a, r = x.get("fits", {}).get(k), rec.get("fits", {}).get(k)
    if a is None or r is None or len(a) != len(r) or not np.all(np.abs(np.asarray(a) - np.asarray(r)) <= tol_th):
        bad.append("theta")
    return bad


def floor_components(th, K):
    """(mu, sigma, weight) of each component, by the likelihood's own convention (m0.mix_unpack: the first
    component carries the reference logit 0)."""
    mu, sig, w = m0.mix_unpack(np.asarray(th, float), K)
    return [{"mu": float(m), "sigma": float(s), "weight": float(x)} for m, s, x in zip(mu, sig, w)]


def floor_boot_note(d_s, d_base, boot_bin, cap):
    """README 2.10 reporting only: a crossing of the cap relative to the fit at 0.1 with |d_s - cap| <
    (p84 - p16)/2 (R1-ERRMM bootstrap of that bin and variant at the 0.1 floor); if p84 = 1, that is stated."""
    crosses = (d_s < cap) != (d_base < cap)
    if not crosses:
        return {"crosses_cap": False, "within_boot_halfwidth": None, "note": None}
    if boot_bin is None:
        return {"crosses_cap": True, "within_boot_halfwidth": None, "note": "no bootstrap record for this bin"}
    p16, _, p84 = boot_bin["d_pct_16_50_84"]
    if p84 >= 1.0:
        return {"crosses_cap": True, "within_boot_halfwidth": None,
                "note": "bootstrap p84 = 1 (replicates without a valley): no range"}
    half = (p84 - p16) / 2.0
    return {"crosses_cap": True, "within_boot_halfwidth": bool(abs(d_s - cap) < half), "half_range": float(half),
            "note": None}


def floor_evaluate(P, base, refits, times, rcal, rfit, rmm):
    """README 2.10 decision rule, labels and readings (pure: no fits, no files).
    base: (variant, bin) -> refit at the default floor (check (a) passed); refits: (s, variant, bin) -> refit
    dict or None (RuntimeError); times: same keys -> wall time (s)."""
    floors = [float(s) for s in P["floor_sigma"]]
    bins = [int(b) for b in P["floor_bins"]]
    Ff = selaux.ffmt(P["floor_f"])
    cap = float(P["d_cap"])
    names = {b: bin_name(P, b) for b in range(len(P["r1_bins"]))}
    variants = {}
    for v in selaux.R1_VARIANTS:
        rb = rfit["variants"][v]["bins"]
        cal = {x["bin_name"]: x for x in rcal["variants"][v]["per_f"][Ff]["bins"]}
        cal_v = rcal["variants"][v]["verdicts"][Ff]
        boot = {x["bin_name"]: x for x in (rmm.get("bootstrap", {}).get(v, {}).get("bins") or [])}
        per_floor, verdicts = {}, {}
        for s in floors:
            rows, mp = [], {}
            failed = any(floor_fit_failed(refits.get((s, v, b))) for b in bins)
            for b in bins:
                x, x0 = refits.get((s, v, b)), base[(v, b)]
                row = {"bin": list(P["r1_bins"][b]), "bin_name": names[b], "wall_s": times.get((s, v, b)),
                       "fit_fail": floor_fit_failed(x)}
                if x is not None and not row["fit_fail"]:      # a failed refit keeps only its failure row
                    K = int(x["k"])
                    th = x["fits"][str(K)]
                    nll_s = float(x["nll"][str(K)])
                    nll_0 = float(x0["nll"][str(K)])
                    nll_b = float(x0["nll"][str(int(x0["k"]))])
                    dnll = nll_s - nll_0
                    row.update({
                        "d": x["d"], "delta_d": float(x["d"] - x0["d"]), "valley": bool(x["valley"]),
                        "valley_t": x["valley_t"], "edge": x.get("edge"), "peaks": x.get("peaks"), "k": K,
                        "bic": x["bic"], "components": floor_components(th, K),
                        "bounds": mixture_bounds(th, K, floor=s), "mix_converged": x["mix_converged"],
                        "k5_converged": x.get("k5_converged"), "cap": bool(x["cap"]),
                        "k5_fit": x.get("k5"),                 # K = 5 parameters (audit; README 2.10 K = 5 rule)
                        "nll": nll_s, "nll_same_k_at_0p1": nll_0, "dnll_same_k": float(dnll),
                        "local_optimum_flag": bool(dnll < -FLOOR_DNLL_TOL),
                        "k_at_0p1": int(x0["k"]), "dnll_vs_0p1_fit": float(nll_s - nll_b),
                        "k_changed": K != int(x0["k"]), "cap_changed": bool(x["cap"]) != bool(x0["cap"]),
                        "almost_disjoint_at_0p1": bool(x0["valley"] and x0["d"] < cap),
                        **floor_boot_note(float(x["d"]), float(x0["d"]), boot.get(names[b]), cap)})
                    row["almost_disjoint"] = bool(x["valley"] and x["d"] < cap) if not row["fit_fail"] else None
                rows.append(row)
                if not failed:
                    mp[b] = {"bin": list(P["r1_bins"][b]), "bin_name": names[b],
                             "resolvable": bool(cal[names[b]]["resolvable"]),
                             "almost_disjoint": bool(x["valley"] and x["d"] < cap),
                             "edge": x.get("edge") if x["valley"] else None, "d": x["d"]}
            key = selaux.ffmt(s)
            if failed:
                verdicts[s] = None
                per_floor[key] = {"status": selaux.FLOOR_FIT_FAIL, "verdict": None,
                                  "label": selaux.FLOOR_FIT_FAIL, "bins": rows}
                continue
            vb = _verdict_bins(P, rb, names, mp)
            verdict, med = selaux.r1_verdict(vb, P["min_bins"], P["edge_range"])
            verdicts[s] = verdict
            lost = [r["bin_name"] for r in rows if r["almost_disjoint_at_0p1"] and not r["almost_disjoint"]]
            per_floor[key] = {"status": "evaluated", "verdict": verdict, "median_edge": med,
                              "label": selaux.floor_label(cal_v, verdict),
                              "almost_disjoint_bins": [names[b] for b in bins if mp[b]["almost_disjoint"]],
                              "bins_no_longer_almost_disjoint": lost,
                              "bins_k_or_cap_changed": [r["bin_name"] for r in rows
                                                        if r.get("k_changed") or r.get("cap_changed")],
                              "n_resolvable": sum(1 for x in vb if x["resolvable"]), "bins": rows}
        label = selaux.floor_variant_label(floors, {s: per_floor[selaux.ffmt(s)]["label"] for s in floors})
        reading = selaux.floor_reading(cal_v, [(s, verdicts[s]) for s in floors])
        # README 2.10: the bins the reading names (almost disjoint at 0.1 but not at s; K or K = 5 cap changed)
        reading_bins = {selaux.ffmt(s): {"lost": per_floor[selaux.ffmt(s)].get("bins_no_longer_almost_disjoint", []),
                                         "k_or_cap_changed": per_floor[selaux.ffmt(s)].get("bins_k_or_cap_changed", [])}
                        for s in floors if verdicts[s] is not None}
        variants[v] = {"errcal_verdict": cal_v, "per_floor": per_floor, "label": label, "reading": reading,
                       "reading_bins": reading_bins}
    return variants


def main_floor(ctx, P, recorded=None, refit=None):
    """R1-FLOOR (README 2.10, T-067 step 1). Writes r1_floor.json; r1_selfit.json, r1_err.json, r1_errcal.json
    and r1_errmm.json are read, never written. recorded (tests): name -> dict in place of results/<name>.json;
    refit (tests): function (variant, bin, floor) -> refit dict, in place of the data fit."""
    t_start = time.time()
    if hasattr(ctx, "record_suffix"):
        ctx.record_suffix = "_floor"             # provenance_floor.json, run_info_floor.json
    floors = [float(s) for s in P["floor_sigma"]]
    bins = [int(b) for b in P["floor_bins"]]
    Ff = float(P["floor_f"])
    if recorded is not None:
        R = recorded
        hashes = {n: None for n in FLOOR_READ}
    else:
        R = {n: json.loads((HERE / "results" / f"{n}.json").read_text(encoding="utf-8")) for n in FLOOR_READ}
        hashes = {n: _sha256(HERE / "results" / f"{n}.json") for n in FLOOR_READ}
    rfit, rerr, rcal, rmm = R["r1_selfit"], R["r1_err"], R["r1_errcal"], R["r1_errmm"]
    if refit is None:
        C = Ctx(P)
        df = load(ctx, P)
        Fl = flags(df, P)
        A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
        feh = df["feh"].to_numpy()
        assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
        with np.errstate(divide="ignore", invalid="ignore"):
            rel_all = E_all / A_all
        Fl = dict(Fl, s15=Fl["s15"] & (A_all > 0))   # as R1-ERR, R1-ERRCAL and R1-ERRMM
        coefs = {}
        for b in bins:
            lo, hi = P["r1_bins"][b]
            mask = Fl["valid"] & (feh >= lo) & (feh < hi)
            coefs[b] = m0.pass_coefs(_pass_table(P, A_all[mask], rel_all[mask], None, 1))

        def refit(v, b, s):
            return r1_data_refit(C, df, Fl, b, v, coefs[b], Ff, floor=s)
    out = {"status": None, "floors": floors, "bins": bins, "f": Ff, "d_cap": float(P["d_cap"]),
           "inputs_sha256": hashes,
           "threads": {**{k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")},
                       "cpu_count": os.cpu_count(),
                       "note": "environment variables of the run (null: the libraries chose their own thread "
                               "counts); README 2.10 check (a) needs the settings recorded in r1_errcal.json"}}
    # ---- check (a): inputs, thread settings, then the nine fits at the default floor
    bad = []
    if rcal.get("status") != "evaluated":
        bad.append(f"r1_errcal.status={rcal.get('status')!r}")
    if not floor_params_ok(P, rcal.get("params", {})):
        bad.append("r1_errcal.params")
    tcal = {k: (rcal.get("threads") or {}).get(k) for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")}
    if tcal != {k: out["threads"][k] for k in tcal}:
        bad.append("threads")
    Fk = selaux.ffmt(Ff)
    if Fk not in rcal.get("data_fits", {}):
        bad.append(f"r1_errcal.data_fits.{Fk}")
    missing = [b for b in bins if b not in rcal.get("bins", [])]
    if missing:
        raise ValueError(f"R1-FLOOR: floor_bins {missing} are not among r1_errcal.json's bins {rcal.get('bins')}")
    if not bad:
        names0 = {b: bin_name(P, b) for b in range(len(P["r1_bins"]))}
        for v in selaux.R1_VARIANTS:     # 2.10: R1-ERRCAL's d*(2.81) is the cap in all nine cases
            cal = {x["bin_name"]: x for x in rcal["variants"][v]["per_f"][Fk]["bins"]}
            for b in bins:
                if not abs(float(cal[names0[b]]["d_star"]) - float(P["d_cap"])) <= 1e-12:
                    bad.append(f"{v}_{b}.d_star")
    base, check_rows = {}, []
    if not bad:
        for v in selaux.R1_VARIANTS:
            for i, b in enumerate(rcal["bins"]):
                if b not in bins:
                    continue
                rec = rcal["data_fits"][Fk][v][i]
                t0 = time.time()
                try:
                    x = refit(v, b, 0.1)
                except RuntimeError as e:          # a failed default-floor refit is a reproduction failure
                    wall = time.time() - t0
                    ctx.log(f"R1-FLOOR check (a) {v} bin {b}: refit error ({e})")
                    check_rows.append({"variant": v, "bin": list(P["r1_bins"][b]), "mismatches": ["refit_error"],
                                       "wall_s": wall})
                    bad.append(f"{v}_{b}.refit_error")
                    continue
                wall = time.time() - t0
                mism = floor_check_a(x, rec)
                mism += [m.split(".")[-1] for m in errcal_data_check(x, rerr, P, b)]
                base[(v, b)] = x
                check_rows.append({"variant": v, "bin": list(P["r1_bins"][b]), "mismatches": sorted(set(mism)),
                                   "wall_s": wall})
                bad += [f"{v}_{b}.{m}" for m in sorted(set(mism))]
                ctx.log(f"R1-FLOOR check (a) {v} bin {b}: K={x['k']} d={x['d']:.6f} ({wall:.0f} s)"
                        f"{' MISMATCH ' + str(mism) if mism else ''}")
        if not bad:
            names = {b: bin_name(P, b) for b in range(len(P["r1_bins"]))}
            for v in selaux.R1_VARIANTS:
                rb = rfit["variants"][v]["bins"]
                cal = {x["bin_name"]: x for x in rcal["variants"][v]["per_f"][Fk]["bins"]}
                mp = {b: {"bin": list(P["r1_bins"][b]), "bin_name": names[b],
                          "resolvable": bool(cal[names[b]]["resolvable"]),
                          "almost_disjoint": bool(base[(v, b)]["valley"] and base[(v, b)]["d"] < float(P["d_cap"])),
                          "edge": base[(v, b)].get("edge"), "d": base[(v, b)]["d"]} for b in bins}
                ver = selaux.r1_verdict(_verdict_bins(P, rb, names, mp), P["min_bins"], P["edge_range"])[0]
                if ver != rcal["variants"][v]["verdicts"][Fk]:
                    bad.append(f"{v}.verdict")
    out["checks"] = {"input_and_fit_mismatches": bad, "check_a_fits": check_rows}
    if bad:
        out["status"] = "not evaluable (reproduction): inputs or fits at the default floor differ from the recorded results"
        out["label"] = selaux.ERRCAL_REPRODUCTION
        out["labels"] = {v: selaux.ERRCAL_REPRODUCTION for v in selaux.R1_VARIANTS}
        out["readings"] = {v: None for v in selaux.R1_VARIANTS}
        out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
        ctx.save("r1_floor", out)
        return {"R1-FLOOR": out["label"], "status": out["status"]}
    # ---- the refits at the raised floors
    refits, times = {}, {}
    for s in floors:
        for v in selaux.R1_VARIANTS:
            for b in bins:
                t0 = time.time()
                try:
                    x = refit(v, b, s)
                except RuntimeError as e:
                    ctx.log(f"R1-FLOOR floor {s} {v} bin {b}: fit failure ({e})")
                    x = None
                times[(s, v, b)] = time.time() - t0
                refits[(s, v, b)] = x
                if x is not None:
                    ctx.log(f"R1-FLOOR floor {s} {v} bin {b}: K={x['k']} d={x['d']:.4f} valley={x['valley']} "
                            f"edge={x.get('edge')} ({times[(s, v, b)]:.0f} s)")
    variants = floor_evaluate(P, base, refits, times, rcal, rfit, rmm)
    out["base_fits"] = {v: [{k: base[(v, b)][k] for k in ("d", "k", "valley", "valley_t", "edge", "cap", "nll")}
                            for b in bins] for v in selaux.R1_VARIANTS}
    out["variants"] = variants
    out["labels"] = {v: variants[v]["label"] for v in selaux.R1_VARIANTS}
    out["readings"] = {v: variants[v]["reading"] for v in selaux.R1_VARIANTS}
    out["label"] = out["labels"]["S15E"]
    out["status"] = "evaluated"
    out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
    ctx.save("r1_floor", out)
    ctx.log(f"R1-FLOOR: " + "; ".join(f"{v}: {out['labels'][v]} -> {out['readings'][v]}" for v in selaux.R1_VARIANTS))
    return {"R1-FLOOR": out["label"], "labels": out["labels"], "readings": out["readings"], "status": out["status"]}


# =============================================================================================
# R1-FLOOR2 (README 2.11, T-067 step 2)
# =============================================================================================
FLOOR2_READ = ("r1_selfit", "r1_err", "r1_errcal", "r1_errmm", "r1_floor")
FLOOR2_NEG_TOL = 1e-6
FLOOR2_NLL_TOL = 1e-6


def floor2_theta_from_components(comps):
    """Inverse of m0.mix_unpack for recorded components (mu, sigma, weight; first component the reference)."""
    mu = [float(c["mu"]) for c in comps]
    ls = [float(np.log(c["sigma"])) for c in comps]
    w = np.array([float(c["weight"]) for c in comps])
    return np.array(mu + ls + list(np.log(w[1:] / w[0])), float)


def floor2_sharp_latent(grid, theta, K, t_v):
    """README 2.11 part A: the gap-free sharp-edge latent from a mixture (the floor-0.3 refit). t_l, t_r: the
    raw cell maxima (p[j-1] <= p[j] > p[j+1]) nearest below and above t_v; p^s = p below t_l, the running
    maximum on [t_l, t_r], 0 above t_r (the cliff), normalised. Returns (p^s, info)."""
    p = np.asarray(m0.mix_cells(grid, np.asarray(theta, float), K), float)
    mid = grid.mid
    mx = [j for j in range(1, len(p) - 1) if p[j - 1] <= p[j] > p[j + 1]]
    below = [j for j in mx if mid[j] < t_v]
    above = [j for j in mx if mid[j] > t_v]
    if not below or not above:
        raise RuntimeError(f"no flanking peaks around t_v = {t_v}")
    jl, jr = max(below), min(above)
    ps = p.copy()
    ps[jl:jr + 1] = np.maximum.accumulate(p[jl:jr + 1])
    fill = float(ps[jl:jr + 1].sum() - p[jl:jr + 1].sum())
    cliff = float(p[jr + 1:].sum())
    ps[jr + 1:] = 0.0
    ps = ps / ps.sum()
    return ps, {"t_v": float(t_v), "t_l": float(mid[jl]), "t_r": float(mid[jr]), "fill_mass": fill,
                "cliff_mass": cliff, "j_l": int(jl), "j_r": int(jr)}


def floor2_latent_ok(ps, info, tol=1e-12):
    """Check (a): non-decreasing on [t_l, t_r], zero beyond t_r, normalised."""
    jl, jr = info["j_l"], info["j_r"]
    seg = ps[jl:jr + 1]
    return bool(np.all(np.diff(seg) >= -tol) and np.all(ps[jr + 1:] == 0.0) and abs(ps.sum() - 1.0) <= tol)


def floor2_cell_sampler(grid, ps, rng):
    """Latent ages from cell masses: a cell with probability p^s_j, then uniform within the cell."""
    def draw(k):
        idx = rng.choice(len(ps), size=k, p=ps)
        return grid.lo[idx] + rng.random(k) * (grid.hi[idx] - grid.lo[idx])
    return draw


def floor2_mixture_sampler(theta, K, rng, tmax):
    mu, s, w = m0.mix_unpack(np.asarray(theta, float), K)
    return lambda k: mocks.latent_mixture(mu, s, w, k, rng, tmax)


def floor2_catalogue(C, n, variant, sampler, mech, rng, pools, f):
    """R1-ERR's generator (as selfit_catalogue) with the latent from sampler; true errors f x e."""
    P = C.P
    edges, rpools = pools

    def draw(k):
        tau = sampler(k)
        sl = np.zeros(k, np.int64)
        return {"tau": tau, "r": mocks.draw_r_keyed(tau, sl, edges, rpools, rng), "sl": sl}
    return mocks.catalogue_sel(draw, n, mech, rng, s15=variant != "Full", cut=P["cut"], tmax=P["tmax"], f=f)


def floor2_model(C, cat, par, variant, f):
    P = C.P
    coef = None
    if variant == "S15E":
        coef = m0.pass_coefs(_pass_table(P, par["A"], par["e"] / par["A"], None, 1))
    return onedim(C, cat["A"], cat["e"], variant != "Full", f=f, sel=R1_SEL_MODE[variant], ptab=coef)


def floor2_split_bounds(th0, K, t_v, wide):
    """README 2.11 stage 2: per-component bounds from the start's own means. old (mean > t_v): mu in [t_v, 25],
    log sigma >= ln wide; young: mu in [-5, t_v], log sigma >= ln 0.1."""
    old = np.asarray(th0, float)[:K] > t_v
    mub = [(float(t_v), 25.0) if o else (-5.0, float(t_v)) for o in old]
    sb = [(float(np.log(wide)) if o else float(np.log(0.1)), float(np.log(10.0))) for o in old]
    return mub + sb + [(-12.0, 12.0)] * (K - 1)


def floor2_embed5(th4, mu5):
    """The best K = 4 solution with a fifth component (mu5, sigma 1 Gyr, logit -12)."""
    th4 = np.asarray(th4, float)
    return np.concatenate([th4[:4], [mu5], th4[4:8], [0.0], th4[8:11], [-12.0]])


def floor2_stages(C, model, ostarts, t_v, rngs, nstart, wide):
    """README 2.11 part B: the three nested stages (1: floor `wide` on all components; 2: `wide` on the old side
    only, split by the start means against t_v and built into the bounds; 3: floor 0.1), K = 1-5 each. Starts per
    stage and K: the recorded fit (o) start plus perturbations, the previous stage's best (warm start), the
    data-independent starts, and for K = 5 the stage's best K = 4 embedded. The NLL of a K is the minimum over all
    starts. rngs: stage -> (rng_o, rng_i). Returns stage -> {K: (theta, nll)}. RuntimeError on failure, also when
    stage 2 has no old-assigned start for K = 4 or 5."""
    P = C.P
    A, w = model.cells.A, model.cells.w
    order = np.argsort(A)
    cw = np.cumsum(w[order]) / w.sum()
    mu5 = float(A[order][np.searchsorted(cw, 0.5)])
    out, prev = {}, None
    try:
        for m in (1, 2, 3):
            rng_o, rng_i = rngs[m]
            model.sigma_floor = float(wide) if m == 1 else 0.1
            fits = {}
            for K in range(1, 6):
                starts = []
                th = ostarts[m].get(K)
                if th is not None:
                    starts += [np.asarray(x, float) for x in m0.perturb(np.asarray(th, float), P["mock_extra_starts"], rng_o)]
                if prev is not None:
                    starts.append(np.asarray(prev[K][0], float))
                starts += m0.mixture_starts(A, w, K, nstart, rng_i)
                if K == 5:
                    starts.append(floor2_embed5(fits[4][0], mu5))
                bf = None
                if m == 2:
                    if K >= 4 and not any(np.any(np.asarray(x, float)[:K] > t_v) for x in starts):
                        raise RuntimeError(f"stage 2: no old-assigned start for K = {K}")
                    bf = (lambda th0, K=K: floor2_split_bounds(th0, K, t_v, wide))
                r = model.fit_mixture_min(K, starts, bf)
                fits[K] = (np.asarray(r.x, float), float(r.fun))
            out[m] = fits
            prev = fits
    finally:
        model.sigma_floor = 0.1
    return out


def floor2_stats(fits):
    """T5_old, T5_all (min over K in {4, 5} per stage) and T4_all."""
    nstar = {m: min(fits[m][4][1], fits[m][5][1]) for m in (1, 2, 3)}
    return {"T5_old": nstar[2] - nstar[3], "T5_all": nstar[1] - nstar[3], "T4_all": fits[1][4][1] - fits[3][4][1]}


def floor2_best45(fits_m, n):
    """The better by BIC of K = 4 and K = 5 of one stage: (K, theta)."""
    b4 = m0.bic(fits_m[4][1], 3 * 4 - 1, n)
    b5 = m0.bic(fits_m[5][1], 3 * 5 - 1, n)
    return (4, fits_m[4][0]) if b4 <= b5 else (5, fits_m[5][0])


def floor2_shape(C, fits_m, n, floor=0.1):
    """d of one stage: K = 1-4 by BIC, the K = 5 rule for mode matching (as 2.1); bound counts at `floor`."""
    P = C.P
    assert int(P["kmax"]) == 4, "R1-FLOOR2 assumes kmax = 4 (K = 5 is the mode-matching fit)"
    sub = {K: fits_m[K] for K in range(1, P["kmax"] + 1)}
    kb, _ = choose_k(sub, n)
    p = m0.mix_cells(C.grid, sub[kb][0], kb)
    keep = None
    if kb == P["kmax"]:
        p5 = m0.mix_cells(C.grid, fits_m[P["kmax"] + 1][0], P["kmax"] + 1)
        pk5 = [C.grid.mid[i] for i in m0.peaks(p5 / C.grid.step, P["prom"])]
        keep = lambda t: any(abs(t - u) <= P["mode_match"] for u in pk5)
    v = m0.valley(C.grid, p, lo=P["valley_lo"], hi=P["valley_hi"], side_mass=P["side_mass"], prom=P["prom"],
                  keep_peaks=keep)
    return {"k": int(kb), "d": float(v["d"]), "valley": bool(v["valley"]),
            "valley_t": float(v["t"]) if v["t"] is not None else None, **mixture_bounds(sub[kb][0], kb, floor=floor)}


def floor2_pinned(fits2, n, t_v, wide, tol=1e-6):
    """README 2.11: the stage-2 best fit (the better by BIC of K = 4 and 5, the fit used as the wide truth) has a
    young component within tol of mu = t_v with sigma < wide."""
    K, th = floor2_best45(fits2, n)
    mu, s, _ = m0.mix_unpack(np.asarray(th, float), K)
    return bool(np.any((np.abs(mu - t_v) <= tol) & (s < wide)))


def floor2_summary(C, fits, n, t_v, wide):
    """What one part-B fit (data or mock) records."""
    st = floor2_stats(fits)
    sh = {m: floor2_shape(C, fits[m], n, floor=(wide if m in (1, 2) else 0.1)) for m in (1, 2, 3)}
    collapse = bool(sh[3]["n_sig_lo"] >= 1 and sh[3]["valley"] and sh[3]["d"] < C.P["d_cap"])
    out = {**st, "pinned": floor2_pinned(fits[2], n, t_v, wide), "collapse": collapse, "stage_fail": False,
           "n_sig_lo01_2": floor2_shape(C, fits[2], n, floor=0.1)["n_sig_lo"]}     # stage 2 at the 0.1 floor (young side)
    for m in (1, 2, 3):                       # flat scalars (checkpoint records hold scalars only)
        out.update({f"k_{m}": sh[m]["k"], f"d_{m}": sh[m]["d"], f"valley_{m}": sh[m]["valley"],
                    **{f"{x}_{m}": sh[m][x] for x in ("n_sig_lo", "n_sig_hi", "n_mu_lo", "n_mu_hi")}})
    return out


def floor2_part_a_summary(rows, data_d, data_vt, n):
    """Per-set report of part A (and the control); incomplete: fewer than n mocks ran."""
    ok = [r for r in rows if not r.get("gen_fail")]
    nn = float(len(ok)) or float("nan")
    vd = [r["d"] for r in ok if r["valley"]]
    count = sum(1 for r in ok if r["valley"] and r["d"] <= data_d)
    return {"n_run": len(rows), "incomplete": len(rows) < int(n), "gen_fail": sum(1 for r in rows if r.get("gen_fail")),
            "nonfinite": any(selaux.nonfinite({f: r.get(f) for f in ("d", "k", "pass_rate")}) for r in ok),
            "frac_floor": sum(1 for r in ok if r.get("n_sig_lo", 0) >= 1) / nn,
            "frac_valley_d_lt_cap": sum(1 for r in ok if r["valley"] and r["d"] < 0.25) / nn,
            "n_valley_d_le_data": count, "frac_valley_d_le_data": count / nn,
            "n_valley_age_near_data": sum(1 for r in ok if r["valley"] and r.get("valley_t") is not None
                                          and abs(r["valley_t"] - data_vt) <= 0.5),
            "q_s": selaux.floor2_q_s(vd), "data_d": data_d, "data_valley_t": data_vt,
            "d": [r["d"] for r in rows], "valley": [r["valley"] for r in rows],
            "mean_s_per_mock": None}


def floor2_evaluate(P, sets, results, times, latents, data_b, n_a, n_b, data_d, data_vt):
    """README 2.11 labels and readings (pure). sets: the run's sets; results: k -> list of mock results;
    latents: (v, b) -> part A latent info (with 'matched'); data_b: (v, b) -> data part-B summary or
    {'stage_fail': True}; data_d / data_vt: (v, b) -> R1-ERRCAL's d and valley age at 2.81."""
    alpha, pneed, maxf = float(P["floor2_alpha"]), float(P["power_needed"]), int(P["floor2_max_fail"])
    gs = [float(g) for g in P["floor2_g"]]
    out_a, ctrl, out_b = [], [], {}
    for s in sets:
        rows = results.get(s["k"], [])
        if s["part"] in ("A", "control"):
            row = {**{k: s[k] for k in ("k", "part", "g", "variant", "bin", "mech")},
                   **floor2_part_a_summary(rows, data_d[(s["variant"], s["bin"])], data_vt[(s["variant"], s["bin"])], n_a)}
            tt = times.get(s["k"], [])
            row["mean_s_per_mock"] = float(np.mean(tt)) if tt else None
            (out_a if s["part"] == "A" else ctrl).append(row)
    labels_a = {}
    for row in out_a:
        if row["mech"] != "rtau":
            continue
        lab = selaux.floor2_label_a(n_a, row["gen_fail"] > 0, row["nonfinite"], row["n_valley_d_le_data"],
                                    incomplete=row["incomplete"])
        labels_a[(row["g"], row["variant"], row["bin"])] = lab
        row["label"] = lab
    readings_a = {}
    for v in selaux.R1_VARIANTS:
        for b in sorted({s["bin"] for s in sets if s["part"] == "A"}):
            lat = latents.get((v, b), {})
            if v != "S15E" and b == 1:
                readings_a[f"{v}_{b}"] = selaux.floor2_reading_a(bool(lat.get("matched")),
                                                                  [(g, labels_a.get((g, v, b))) for g in gs])
    for v in selaux.R1_VARIANTS:
        for b in sorted({s["bin"] for s in sets if s["part"] == "B"} | {b for (vv, b) in data_b if vv == v}):
            dat = data_b.get((v, b))
            sb = {t: next((s for s in sets if s["part"] == "B" and s["truth"] == t and s["variant"] == v
                           and s["bin"] == b), None) for t in ("wide", "narrow")}
            rec = {"data": dat}
            stats3 = ("T5_old", "T5_all", "T4_all")

            def failed(r):                        # a failed stage or a non-finite statistic: a failed mock
                return bool(r.get("stage_fail")) or not all(floor2_finite(r.get(x)) for x in stats3)
            ok = {t: [r for r in results.get(sb[t]["k"], []) if not r.get("gen_fail") and not failed(r)]
                  if sb[t] else [] for t in sb}
            gen = any(r.get("gen_fail") for t in sb if sb[t] for r in results.get(sb[t]["k"], []))
            nfail = max([sum(1 for r in results.get(sb[t]["k"], []) if not r.get("gen_fail") and failed(r))
                         for t in sb if sb[t]] or [0])
            data_fail = (dat is None or bool(dat.get("stage_fail"))
                         or not all(floor2_finite(dat.get(x)) for x in stats3)
                         or any(dat[x] < -FLOOR2_NEG_TOL for x in stats3))
            for stat in ("T5_old", "T5_all", "T4_all"):
                tw = [r[stat] for r in ok["wide"]]
                tn = [r[stat] for r in ok["narrow"]]
                p = selaux.floor2_p(dat[stat], tw) if (not data_fail and tw) else None
                pw = selaux.floor2_power(tn, tw, alpha) if tw else None
                rec[stat] = {"p": p, "power": pw, "wide": tw, "narrow": tn,
                             "wide_q": [float(np.percentile(tw, q)) for q in (5, 50, 95)] if tw else None,
                             "n_negative": sum(1 for x in tw + tn if x < -FLOOR2_NEG_TOL)}
            pm = rec["T5_old"]["p"]
            lab = selaux.floor2_label_b(n_b, bool(data_fail), gen, nfail, maxf,
                                        pm if pm is not None else 1.0, rec["T5_old"]["power"], alpha, pneed)
            rec.update({"label": lab, "n_wide_ok": len(ok["wide"]), "n_narrow_ok": len(ok["narrow"]), "n_fail_max": nfail,
                        "collapse_rate": {t: (sum(1 for r in ok[t] if r["collapse"]) / len(ok[t]) if ok[t] else None)
                                          for t in ok},
                        "pinned_rate": {t: (sum(1 for r in ok[t] if r["pinned"]) / len(ok[t]) if ok[t] else None)
                                        for t in ok},
                        "reading": (selaux.floor2_reading_b(lab, bool(dat and dat.get("pinned")))
                                    if (v != "S15E" and b == 1) else None)})
            out_b[f"{v}_{b}"] = rec
    return {"part_a": out_a, "control": ctrl, "labels_a": {f"{selaux.ffmt(g)}|{v}|{b}": lab
                                                           for (g, v, b), lab in labels_a.items()},
            "readings_a": readings_a, "part_b": out_b,
            "summary": {"part_a": floor2_mixed(readings_a),
                        "part_b": floor2_mixed({k: x.get("reading") for k, x in out_b.items()})}}


def floor2_rngs(seed, P, s, j):
    """README 2.11 streams of mock j of set s. Part A and the control: catalogue then fit (o) from
    default_rng([seed, 67, k, j]), fit (i) from default_rng([seed, 167, k, j]). Part B: the catalogue from
    default_rng([seed, 68, kb, j]); stage m's fit (o) from [seed, 68, kb, j, m] and fit (i) from [seed, 168, kb, j, m]."""
    t67, t167, t68, t168 = [int(x) for x in P["floor2_seed_tags"][:4]]
    if s["part"] in ("A", "control"):
        return (selaux.mock_rng(seed, t67, s["k"], j), np.random.default_rng([int(seed), t167, int(s["k"]), int(j)]))
    kb = int(s["kb"])
    return (np.random.default_rng([int(seed), t68, kb, int(j)]),
            {m: (np.random.default_rng([int(seed), t68, kb, int(j), m]), np.random.default_rng([int(seed), t168, kb, int(j), m]))
             for m in (1, 2, 3)})


def floor2_mock_a(C, D, grid, ps, mech, rngs, pools, nstart, g, F):
    """One part-A (or control) mock: latent ages from the cell masses ps, R1-ERR's generator with true errors g x e,
    fitted at F by R1-ERRMM's procedure (selfit_fits, the fit path of run.r1_mock_errcal)."""
    try:
        cat, par = floor2_catalogue(C, D["_n"], D["variant"], floor2_cell_sampler(grid, ps, rngs[0]), mech, rngs[0],
                                    pools, g)
    except RuntimeError:
        return {"gen_fail": True, "d": None, "valley": None, "k": None, "pass_rate": None}
    res = selfit_fits(C, D, cat, par, rngs, nstart, f=F)
    res["gen_fail"] = False
    return res


def floor2_nll_ok(model, theta, K, recorded_nll, tol=None):
    """Check (a): the likelihood re-evaluated at a rebuilt fit reproduces the recorded NLL."""
    tol = FLOOR2_NLL_TOL if tol is None else tol
    return abs(float(model.mix_negll(np.asarray(theta, float), K)[0]) - float(recorded_nll)) <= tol


def floor2_finite(x):
    """A finite real number (None, NaN and inf are not)."""
    return isinstance(x, (int, float, np.integer, np.floating)) and not isinstance(x, (bool, np.bool_))         and bool(np.isfinite(x))


def floor2_mixed(readings):
    """README 2.11: term N and Full read differently -> mixed (both are reported)."""
    vals = [readings.get(k) for k in ("S15N_1", "Full_1")]
    if any(v is None for v in vals):
        return None
    return {"S15N_1": vals[0], "Full_1": vals[1], "mixed": vals[0] != vals[1]}


def floor2_sets(P, bins_a, bins_b, data_ok):
    """README 2.11 set numbering: part A (g > variant > bin > mechanism), the control (variant > bin), part B
    (truth > variant > bin); k is global (checkpoints), kb the part-B index of the streams."""
    sets, k = [], 0
    for g in P["floor2_g"]:
        for v in selaux.R1_VARIANTS:
            for b in bins_a:
                for mech in P["mechs"]:
                    sets.append({"k": k, "part": "A", "g": float(g), "variant": v, "bin": b, "mech": mech,
                                 "group": f"A@{v}"})
                    k += 1
    for v in selaux.R1_VARIANTS:
        for b in bins_a:
            sets.append({"k": k, "part": "control", "g": float(P["floor2_f"]), "variant": v, "bin": b, "mech": "rtau",
                         "group": f"A@{v}"})
            k += 1
    kb = 0
    for t in ("wide", "narrow"):
        for v in selaux.R1_VARIANTS:
            for b in bins_b:
                if data_ok.get((v, b), False):
                    sets.append({"k": k, "kb": kb, "part": "B", "truth": t, "variant": v, "bin": b, "mech": "rtau",
                                 "g": float(P["floor2_f"]), "group": f"B@{v}"})
                k += 1
                kb += 1
    return sets


def floor2_cut(s, res):
    """Generator failure: no further mock of that set (each mechanism's set separately, so an r*A failure never
    shortens the r*tau set that label A uses)."""
    if res.get("gen_fail"):
        k0 = s["k"]
        return lambda s2: s2["k"] == k0
    return None


def floor2_reduce(P, sets, first_s, elapsed_s, n_a, n_b):
    """README 2.11 reduction: project elapsed + sum over sets of (n - 1) x first-mock time; above the budget drop
    part A's and the control's bin 0, project again, and only if still above set every n to the reduced count."""
    budget = float(P["floor2_budget_h"])

    def proj(ss, na, nb):
        return (elapsed_s + sum(((na if s["part"] != "B" else nb) - 1) * first_s.get(s["k"], 0.0) for s in ss)) / 3600
    steps = []
    p0 = proj(sets, n_a, n_b)
    steps.append({"projection_h": p0, "after": "first mock of every set"})
    keep, na, nb = sets, n_a, n_b
    if p0 > budget:
        keep = [s for s in sets if not (s["part"] in ("A", "control") and s["bin"] == 0)]
        p1 = proj(keep, na, nb)
        steps.append({"projection_h": p1, "after": "drop part A bin 0"})
        if p1 > budget:
            na = nb = int(P["floor2_n_mock_reduced"])
            steps.append({"projection_h": proj(keep, na, nb), "after": f"reduce to {na} mocks per set"})
    return {"keep_k": [s["k"] for s in keep], "n_a": na, "n_b": nb, "steps": steps,
            "reduced": keep is not sets or na != n_a or nb != n_b}


def main_floor2(ctx, P, store_root=None, recorded=None, data=None):
    """R1-FLOOR2 (README 2.11, T-067 step 2). Writes r1_floor2.json; the R1 results it uses are read, never written.
    recorded (tests): name -> dict in place of results/<name>.json; data (tests): (df) in place of the catalogue."""
    import hashlib
    t_start = time.time()
    if hasattr(ctx, "record_suffix"):
        ctx.record_suffix = "_floor2"            # provenance_floor2.json, run_info_floor2.json
    C = Ctx(P)
    df = data if data is not None else load(ctx, P)
    Fl = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh = df["feh"].to_numpy()
    if data is None:
        assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_all = E_all / A_all
    Fl = dict(Fl, s15=Fl["s15"] & (A_all > 0))
    if recorded is not None:
        R = recorded
        hashes = {n: None for n in FLOOR2_READ}
    else:
        R = {n: json.loads((HERE / "results" / f"{n}.json").read_text(encoding="utf-8")) for n in FLOOR2_READ}
        hashes = {n: _sha256(HERE / "results" / f"{n}.json") for n in FLOOR2_READ}
    rcal, rfl = R["r1_errcal"], R["r1_floor"]
    F = float(P["floor2_f"])
    Fk = selaux.ffmt(F)
    wide = float(P["floor2_floor_wide"])
    bins_a = [int(b) for b in P["floor2_bins_a"]]
    bins_b = [int(b) for b in P["floor2_bins_b"]]
    n_a, n_b = int(P["floor2_n_mock_a"]), int(P["floor2_n_mock_b"])
    nstart, seed = int(P["selfit_nstart"]), int(P["seed"])
    t67, t167, t68, t168, t69, t169 = [int(x) for x in P["floor2_seed_tags"]]
    out = {"status": None, "inputs_sha256": hashes, "f": F,
           "threads": {**{k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")},
                       "cpu_count": os.cpu_count()}}
    # ---- check (a)
    bad = []
    for name, rr, pref in (("r1_errcal", rcal, ("errmm_", "floor_", "floor2_")), ("r1_floor", rfl, ("errmm_", "floor2_"))):
        if rr.get("status") != "evaluated":
            bad.append(f"{name}.status={rr.get('status')!r}")
        if not params_ok_except(P, rr.get("params", {}), pref):
            bad.append(f"{name}.params")
    pools, coefs, models, latents, ostarts, t_v, data_d, data_vt = {}, {}, {}, {}, {}, {}, {}, {}
    names = {b: bin_name(P, b) for b in range(len(P["r1_bins"]))}
    if not bad:
        for b in sorted(set(bins_a) | set(bins_b)):
            lo, hi = P["r1_bins"][b]
            mask = Fl["valid"] & (feh >= lo) & (feh < hi)
            tab = _pass_table(P, A_all[mask], rel_all[mask], None, 1)
            coefs[b] = m0.pass_coefs(tab)
            pools[b] = _pools(tab, rel_all[mask])
        for v in selaux.R1_VARIANTS:
            for i, b in enumerate(rcal["bins"]):
                if b not in set(bins_a) | set(bins_b):
                    continue
                lo, hi = P["r1_bins"][b]
                m = (Fl["s15"] if v != "Full" else Fl["valid"]) & (feh >= lo) & (feh < hi)
                model = onedim(C, A_all[m], E_all[m], v != "Full", f=F, sel=R1_SEL_MODE[v],
                               ptab=coefs[b] if v == "S15E" else None)
                models[(v, b)] = model
                xc = rcal["data_fits"][Fk][v][i]
                row3 = rfl["variants"][v]["per_floor"][selaux.ffmt(wide)]["bins"][i]
                th_w = floor2_theta_from_components(row3["components"])
                th_n = np.asarray(xc["fits"]["4"], float)
                t_v[(v, b)] = float(xc["valley_t"])
                data_d[(v, b)], data_vt[(v, b)] = float(xc["d"]), float(xc["valley_t"])
                if not floor2_nll_ok(model, th_w, 4, row3["nll"]):
                    bad.append(f"{v}_{b}.nll_wide")
                if not floor2_nll_ok(model, th_n, 4, rfl["base_fits"][v][i]["nll"]["4"]):
                    bad.append(f"{v}_{b}.nll_narrow")
                if b in bins_a and row3.get("valley_t") is None:
                    bad.append(f"{v}_{b}.latent")
                elif b in bins_a:
                    try:
                        ps, info = floor2_sharp_latent(C.grid, th_w, 4, float(row3["valley_t"]))
                    except RuntimeError:
                        bad.append(f"{v}_{b}.latent")
                        continue
                    if not floor2_latent_ok(ps, info):
                        bad.append(f"{v}_{b}.latent")
                    nll_s = -float(model.ll_p(ps))
                    nll_f = -float(model.ll_p(m0.mix_cells(C.grid, th_w, 4)))
                    info.update({"dnll_match": nll_s - nll_f, "matched": bool(nll_s - nll_f <= float(P["floor2_match_max"])),
                                 "_ps": ps})
                    latents[(v, b)] = info
                k5w = row3.get("k5_fit")
                rc = {int(K): np.asarray(t, float) for K, t in xc["fits"].items()}
                rec_st = {1: {**{K: rc[K] for K in (1, 2, 3)}, 4: th_w, 5: k5w},
                          2: {**{K: rc[K] for K in (1, 2, 3)}, 4: th_w, 5: k5w},
                          3: {**rc, 5: xc.get("k5")}}
                ostarts[(v, b)] = {mm: {K: (np.asarray(t, float) if t is not None else None) for K, t in d.items()}
                                   for mm, d in rec_st.items()}
    out["checks"] = {"input_and_fit_mismatches": bad}
    if bad:
        out["status"] = "not evaluable (reproduction)"
        out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
        ctx.save("r1_floor2", out)
        return {"R1-FLOOR2": out["status"], "status": out["status"]}
    out["latents"] = {f"{v}_{b}": {k: x for k, x in info.items() if not k.startswith("_")} for (v, b), info in latents.items()}
    # ---- checkpoints; the data's part-B stages before any mock, persisted
    key = hashlib.sha256((_sel_key(P, df) + json.dumps(hashes, sort_keys=True)).encode()).hexdigest()[:24]
    store = selaux.MockStore(_store_root(ctx, store_root, "s010_floor2_mocks"), key, name="R1-FLOOR2", rule="README 2.11")
    try:
        data_b, truths, data_ok = {}, {}, {}
        for v in selaux.R1_VARIANTS:
            for b in bins_b:
                model = models[(v, b)]
                rngs = {mm: (np.random.default_rng([seed, t69, b, selaux.R1_CODES[v], mm]),
                             np.random.default_rng([seed, t169, b, selaux.R1_CODES[v], mm])) for mm in (1, 2, 3)}
                try:
                    fits = floor2_stages(C, model, ostarts[(v, b)], t_v[(v, b)], rngs, nstart, wide)
                    summ = floor2_summary(C, fits, model.cells.nstar, t_v[(v, b)], wide)
                    i = rcal["bins"].index(b)
                    row3 = rfl["variants"][v]["per_floor"][selaux.ffmt(wide)]["bins"][i]
                    rec_n5w = float(model.mix_negll(np.asarray(row3["k5_fit"], float), 5)[0]) if row3.get("k5_fit") else None
                    rec_n5n = (float(model.mix_negll(np.asarray(rcal["data_fits"][Fk][v][i]["k5"], float), 5)[0])
                               if rcal["data_fits"][Fk][v][i].get("k5") else None)
                    n4w, n4n = float(row3["nll"]), float(rfl["base_fits"][v][i]["nll"]["4"])
                    summ["recorded"] = {"T4": float(row3["dnll_same_k"]),
                                        "T5": (min(n4w, rec_n5w) - min(n4n, rec_n5n)) if rec_n5w is not None and rec_n5n is not None else None}
                    data_b[(v, b)] = summ
                    neg = any((not floor2_finite(summ[x])) or summ[x] < -FLOOR2_NEG_TOL
                              for x in ("T5_old", "T5_all", "T4_all"))
                    data_ok[(v, b)] = not neg
                    nst = model.cells.nstar
                    truths[(v, b)] = {"wide": floor2_best45(fits[2], nst), "narrow": floor2_best45(fits[3], nst)}
                except RuntimeError as e:
                    data_b[(v, b)] = {"stage_fail": True, "error": str(e)}
                    data_ok[(v, b)] = False
                ctx.log(f"R1-FLOOR2 data {v} bin {b}: {data_b[(v, b)].get('T5_old')}")
        side = Path(store.dir) / "floor2_data.json"
        cur = json.dumps({f"{v}_{b}": {t: [K, [float(x) for x in th]] for t, (K, th) in tr.items()}
                          for (v, b), tr in truths.items()}, sort_keys=True)
        if side.exists():
            if side.read_text(encoding="utf-8") != cur:
                raise RuntimeError("R1-FLOOR2 refused: the data's stage fits differ from the first session's (README 2.11)")
        else:
            side.write_text(cur, encoding="utf-8")
        sets = floor2_sets(P, bins_a, bins_b, data_ok)
        D_a = {(v, b): {"variant": v, "_n": int(models[(v, b)].cells.nstar),
                        "_starts": errmm_starts(rcal["data_fits"][Fk][v][rcal["bins"].index(b)], int(P["kmax"]))}
               for v in selaux.R1_VARIANTS for b in bins_a}
        n_sel = {(v, b): int(models[(v, b)].cells.nstar) for v in selaux.R1_VARIANTS for b in set(bins_a) | set(bins_b)}

        def run_one(s, rngs):
            v, b = s["variant"], s["bin"]
            if s["part"] in ("A", "control"):
                return floor2_mock_a(C, D_a[(v, b)], C.grid, latents[(v, b)]["_ps"], s["mech"], rngs, pools[b], nstart,
                                     s["g"], F)
            K, th = truths[(v, b)][s["truth"]]
            rng_c = rngs[0]
            try:
                cat, par = floor2_catalogue(C, n_sel[(v, b)], v, floor2_mixture_sampler(th, K, rng_c, P["tmax"]),
                                            "rtau", rng_c, pools[b], F)
            except RuntimeError:
                return {"gen_fail": True}
            model = floor2_model(C, cat, par, v, F)
            try:
                fits = floor2_stages(C, model, ostarts[(v, b)], t_v[(v, b)], rngs[1], nstart, wide)
            except RuntimeError:
                return {"gen_fail": False, "stage_fail": True}
            r = floor2_summary(C, fits, model.cells.nstar, t_v[(v, b)], wide)
            r["gen_fail"] = False
            if not all(np.isfinite(r[x]) for x in ("T5_old", "T5_all", "T4_all")):
                return {"gen_fail": False, "stage_fail": True}
            return r

        def make_rng(k, j):
            return floor2_rngs(seed, P, by_k[k], j)
        by_k = {s["k"]: s for s in sets}
        # ---- reduction (README 2.11), decided once after the first mock of every set and persisted
        redf = Path(store.dir) / "floor2_reduction.json"
        if redf.exists():
            red = json.loads(redf.read_text(encoding="utf-8"))
        else:
            first = {}
            limit_h = store.limit_h if store.limit_h is not None else float(P["floor2_stop_h"])
            for s in sets:
                if store.elapsed_s() / 3600 > limit_h:
                    store.stop({"elapsed_h": store.elapsed_s() / 3600, "after": "first mocks", "limit_h": limit_h,
                                "stopped_at": time.time()})
                    raise selaux.StopRun(f"R1-FLOOR2 elapsed time exceeds {limit_h} h during the first mocks "
                                         f"(README 2.11); checkpoints in {store.dir}")
                rec0 = store.get(s["k"], 0)
                if rec0 is None:
                    t = time.time()
                    res0 = selaux._jsonable_result(run_one(s, make_rng(s["k"], 0)))
                    dt = time.time() - t
                    store.put(s["k"], 0, res0, dt)
                    rec0 = {"seconds": dt}
                first[s["k"]] = float(rec0["seconds"])
            red = floor2_reduce(P, sets, first, store.elapsed_s(), n_a, n_b)
            redf.write_text(json.dumps(red), encoding="utf-8")
        ctx.log(f"R1-FLOOR2 reduction: {red}")
        keep = set(red["keep_k"])
        n_a2, n_b2 = int(red["n_a"]), int(red["n_b"])
        sets_ac = [s for s in sets if s["part"] != "B" and s["k"] in keep]
        sets_b = [s for s in sets if s["part"] == "B" and s["k"] in keep]
        results, times, proj = {}, {}, []
        ck_b = store.checkpointed_seconds(sets_b, n_b2) if sets_b else {}
        t0_b = {s["k"]: ck_b.get((s["k"], 0), 0.0) for s in sets_b}

        def b_left_s(known):                      # README 2.11: part B's remaining work under the same stop clock
            return sum((n_b2 - sum(1 for j in range(n_b2) if (s["k"], j) in ck_b)) * t0_b[s["k"]] for s in sets_b)
        for ss, nn, extra in ((sets_ac, n_a2, b_left_s), (sets_b, n_b2, None)):
            if not ss:
                continue
            r_, st_, pl_ = selaux.run_mock_sets(ss, nn, store, run_one, make_rng, P["floor2_stop_h"], ctx.log,
                                                cut=floor2_cut, name="R1-FLOOR2", rule="README 2.11", extra_s=extra)
            results.update(r_)
            times.update({k: v["times"] for k, v in st_.items()})
            proj += pl_
        memory = selaux.peak_memory_mb()
        mock_info = {"n_sets": len(sets_ac) + len(sets_b), "projections": proj, "elapsed_h_total": store.elapsed_s() / 3600,
                     "resumed": store.resumed, "resumes": store.resumes(), "reduction": red}
    finally:
        store.release()
    ev = floor2_evaluate(P, sets_ac + sets_b, results, times, latents, data_b, n_a2, n_b2, data_d, data_vt)
    out.update(ev)
    out["data_b"] = {f"{v}_{b}": x for (v, b), x in data_b.items()}
    out["truths"] = {f"{v}_{b}": {t: {"K": K, "theta": [float(x) for x in th]} for t, (K, th) in tr.items()}
                     for (v, b), tr in truths.items()}
    supported = n_a2 in selaux.FLOOR2_N_SUPPORTED and n_b2 in selaux.FLOOR2_N_SUPPORTED
    out["status"] = ("evaluated" + (" (reduced)" if red["reduced"] else "")) if supported else \
        f"exploration ({n_a2} / {n_b2} mocks per set, no label)"
    out["mocks"] = mock_info
    out["memory_peak_mb"] = memory
    out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
    ctx.save("r1_floor2", out)
    return {"R1-FLOOR2": {"labels_a": out["labels_a"], "part_b": {k: x["label"] for k, x in out["part_b"].items()}},
            "status": out["status"]}


def _sha256(path):
    import hashlib
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def errmm_boot_left_s(b_left, a_times, b_times):
    """README 2.9 projection of part B's remaining fits: b_left (variant -> fits without a checkpoint) times the
    mean time of the part-B fits known so far, or, before any, times the variant's mean part-A mock time."""
    if b_times:
        return sum(b_left.values()) * float(np.mean(b_times))
    alltimes = [t for ts in a_times.values() for t in ts]
    mean_all = float(np.mean(alltimes)) if alltimes else 0.0      # a variant without times (all sets cut)
    return sum(n * (float(np.mean(a_times[v])) if a_times.get(v) else mean_all) for v, n in b_left.items() if n)


def params_ok_except(P, rec_params, prefixes):
    """The recorded params equal the current PARAMS except parts and the keys starting with one of prefixes
    (keys added by later parts, which the recorded run could not have)."""
    later = tuple(prefixes) + ("floor3_", "kfree_", "vfnull_", "vfscan_")  # added by README 2.12-2.15 (T-075, T-092,
    # T-093, T-097)
    keep = lambda d: {k: v for k, v in d.items() if k != "parts" and not k.startswith(later)}
    return json.dumps(keep(json.loads(json.dumps(P, default=float))), sort_keys=True) == \
        json.dumps(keep(rec_params), sort_keys=True)


def errmm_params_ok(P, rec_params):
    """README 2.9 check (a): r1_errcal.json's params equal the current PARAMS except parts and errmm_* keys
    (and the floor_* and floor2_* keys, added by README 2.10 and 2.11 after R1-ERRCAL ran)."""
    return params_ok_except(P, rec_params, ("errmm_", "floor_", "floor2_"))


def floor_params_ok(P, rec_params):
    """README 2.10 check (a): r1_errcal.json's params equal the current PARAMS except parts, errmm_*, floor_* and
    floor2_* (added by README 2.11 after R1-FLOOR ran)."""
    return params_ok_except(P, rec_params, ("errmm_", "floor_", "floor2_"))


def errmm_starts(x, kmax):
    """Fit (o) starts from a recorded R1-ERRCAL data fit (r1_errcal.json data_fits["2.81"][variant][bin]):
    'fits' keys "1".."4" as K = 1..4 and 'k5' as K = 5."""
    st = {int(K): np.asarray(th, float) for K, th in x["fits"].items()}
    if x.get("k5") is not None:
        st[kmax + 1] = np.asarray(x["k5"], float)
    return st


def _verdict_bins(P, rb, names, metal_poor):
    """Five-bin input of the 2.1 verdict: metal_poor: bin -> dict(resolvable, almost_disjoint, edge, d, ...);
    the metal-rich bins from R1-SEL-FIT's record (never almost disjoint), as in 2.8."""
    out = []
    for b in range(len(P["r1_bins"])):
        if b in metal_poor:
            out.append(metal_poor[b])
        else:
            B = rb[b]
            out.append({"bin": list(P["r1_bins"][b]), "bin_name": names[b], "source": "r1_selfit.json",
                        "resolvable": bool(B["resolvable"]), "almost_disjoint": False, "edge": B.get("edge"),
                        "d": B.get("d")})
    return out


def errmm_evaluate_a(P, sets, results, times, rcal, rfit, pmodels, data_d):
    """README 2.9 decision rule A, reading A and the per-set reports. rcal: r1_errcal.json; rfit: r1_selfit.json;
    pmodels: (variant, bin) -> primary power model; data_d: (variant, bin) -> data d at F (for the report).
    Pure: no fits, no files."""
    nmock = int(P["errmm_n_mock"])
    bins, mechs = [int(b) for b in P["errmm_bins"]], list(P["mechs"])
    pairs = [(float(g), float(F)) for g, F in P["errmm_pairs"]]
    kmax, qrank, nbins = int(P["kmax"]), int(P["sel_q_rank"]), len(P["r1_bins"])
    names = {b: bin_name(P, b) for b in range(nbins)}
    pw = {(r["variant"], r["bin"], r["mech"], float(r["f"])): r for r in rcal["per_set"] if r["kind"] == "power"}
    per_set = []
    for s in sets:
        rr = results.get(s["k"], [])
        ok = [r for r in rr if not r.get("gen_fail")]
        dd = data_d[(s["variant"], s["bin"])]
        row = {**{k: s[k] for k in ("k", "g", "F", "variant", "bin", "kind", "mech")}, "bin_name": names[s["bin"]],
               "n_run": len(rr), "complete": len(rr) == nmock, "gen_fail": sum(1 for r in rr if r.get("gen_fail")),
               "d": [r["d"] for r in rr], "valley": [r["valley"] for r in rr], "data_d": dd,
               # README 2.9 per-mock records (the checkpoints keep every field)
               **{f"mock_{f_}": [r.get(f_) for r in rr] for f_ in ("k", "valley_t", "edge", "n_sig_lo", "n_sig_hi",
                                                                  "n_mu_lo", "n_mu_hi")}}
        if ok:
            n = float(len(ok))
            vt = [r["valley_t"] for r in ok if r["valley"] and r.get("valley_t") is not None]
            row.update({
                "frac_valley": sum(1 for r in ok if r["valley"]) / n,
                "frac_valley_d_lt_cap": sum(1 for r in ok if r["valley"] and r["d"] < P["d_cap"]) / n,
                "frac_valley_d_lt_data": sum(1 for r in ok if r["valley"] and r["d"] < dd) / n,
                "d_pct_5_50_80_95": _pct([r["d"] for r in ok], ERR_PCT_D),
                "d_pct_5_50_80_95_valley_only": _pct([r["d"] for r in ok if r["valley"]], ERR_PCT_D),
                "k_chosen": {str(K): sum(1 for r in ok if r["k"] == K) for K in range(1, kmax + 1)},
                "i_used_by_k": {str(K): sum(1 for r in ok if r.get(f"i_used_k{K}")) for K in range(1, kmax + 1)},
                "i_used_k5": sum(1 for r in ok if r.get("i_used_k5") == 1),
                "nonmonotone": sum(1 for r in ok if (r.get("nonmonotone") or 0) > 0),
                "o_nonmonotone": sum(1 for r in ok if (r.get("o_nonmonotone") or 0) > 0),
                "median_valley_t_mocks": float(np.median(vt)) if vt else None,
                "mean_pass_rate": (float(np.mean([r["pass_rate"] for r in ok]))
                                   if s["variant"] != "Full" and all(r.get("pass_rate") is not None for r in ok)
                                   else None),
                **{f"frac_{b_}": sum(1 for r in ok if (r.get(b_) or 0) > 0) / n
                   for b_ in ("n_sig_lo", "n_sig_hi", "n_mu_lo", "n_mu_hi")},
            })
        row["dropped_by_redraw_limit"] = sum(int(r.get("dropped") or 0) for r in rr)
        tt = times.get(s["k"], [])
        row["mean_s_per_mock"] = float(np.mean(tt)) if tt else None
        per_set.append(row)
    ps = {r["k"]: r for r in per_set}
    by = {(s["g"], s["F"], s["variant"], s["bin"], s["kind"], s["mech"]): s["k"] for s in sets}
    variants = {}
    for v in selaux.R1_VARIANTS:
        rb = rfit["variants"][v]["bins"]
        per_pair, verdicts, readings = {}, {}, {}
        for g, F in pairs:
            key = selaux.ffmt(g)
            cal_v = rcal["variants"][v]["verdicts"][selaux.ffmt(F)]
            ks = [by[(g, F, v, b, kind, m)] for b in bins for kind in selaux.ERRMM_KINDS for m in mechs]
            if sum(ps[k]["gen_fail"] for k in ks):
                verdicts[g] = selaux.ERRCAL_GENERATOR
                per_pair[key] = {"status": selaux.ERRCAL_GENERATOR, "verdict": selaux.ERRCAL_GENERATOR,
                                 "gen_fail": sum(ps[k]["gen_fail"] for k in ks)}
                readings[key] = None
                continue
            for k in ks:
                if not ps[k]["complete"]:
                    raise RuntimeError(f"R1-ERRMM set k={k} (g={g}, {v}) has {ps[k]['n_run']} of {nmock} mocks")
            if any(selaux.nonfinite({fld: r.get(fld) for fld in USED_FIELDS}) for k in ks for r in results[k]):
                verdicts[g] = selaux.ERRCAL_NONFINITE
                per_pair[key] = {"status": selaux.ERRCAL_NONFINITE, "verdict": selaux.ERRCAL_NONFINITE, "gen_fail": 0}
                readings[key] = None
                continue
            dfits = {b: rcal["data_fits"][selaux.ffmt(F)][v][i] for i, b in enumerate(rcal["bins"])}
            mp, brows = {}, []
            for b in bins:
                D_ = dfits[b]
                shape = {"d": D_["d"], "valley": D_["valley"], "edge": D_.get("edge"), "t": D_.get("valley_t")}
                res = {(kind, m): results[by[(g, F, v, b, kind, m)]] for kind in selaux.ERRMM_KINDS for m in mechs}
                for m in mechs:
                    pr = pw[(v, b, m, F)]
                    res[("power", m)] = [{"d": d, "valley": vv} for d, vv in zip(pr["d"], pr["valley"])]
                dec = r1_decide(P, {"shape": shape}, res, nmock, qrank=qrank)
                pm = pmodels[(v, b)]
                dec["resolvable_by_power"] = dec["resolvable"]
                dec["power_model_invalid"] = not pm["valid"]
                dec["resolvable"] = bool(dec["resolvable"] and pm["valid"])
                dec.update({"bin": D_["bin"], "bin_name": names[b], "source": "R1-ERRMM", "k": D_["k"],
                            "valley": D_["valley"], "d_star_mm": dec["d_star"],
                            "d_star_mm_le_data_d": bool(dec["d_star"] <= D_["d"]),
                            "sets": {f"{kind}_{m}": by[(g, F, v, b, kind, m)]
                                     for kind in selaux.ERRMM_KINDS for m in mechs}})
                for kind in selaux.ERRMM_KINDS:
                    for m in mechs:
                        row = ps[by[(g, F, v, b, kind, m)]]
                        row["d_star_mm"] = dec["d_star"]
                        row["q_s"] = dec["q"][f"{kind}_{m}"]
                        row["fpr_at_d_star_mm"] = dec["fpr"][f"{kind}_{m}"]
                mp[b] = dec
                brows.append(dec)
            verdict, med = selaux.r1_verdict(_verdict_bins(P, rb, names, mp), P["min_bins"], P["edge_range"])
            verdicts[g] = verdict
            reading = selaux.errmm_reading_a(cal_v, verdict)
            readings[key] = reading
            per_pair[key] = {
                "status": "evaluated", "g": g, "F": F, "verdict": verdict, "median_edge": med,
                "errcal_verdict": cal_v, "reading": reading,
                "n_resolvable": sum(1 for x in _verdict_bins(P, rb, names, mp) if x["resolvable"]),
                "n_almost_disjoint": sum(1 for x in mp.values() if x["resolvable"] and x["almost_disjoint"]),
                "bins_d_star_mm_le_data_d": [x["bin_name"] for x in brows if x["d_star_mm_le_data_d"]],
                "bins_unresolvable": [x["bin_name"] for x in brows if not x["resolvable"]],
                "bins": brows}
        variants[v] = {"per_pair": per_pair, "verdicts": {selaux.ffmt(g): verdicts[g] for g, _ in pairs},
                       "readings": readings, "label": selaux.errmm_label(pairs, verdicts)}
    return {"pairs": [[g, F] for g, F in pairs], "bins": bins, "bin_names": [names[b] for b in bins],
            "d_cap": float(P["d_cap"]), "variants": variants, "per_set": per_set,
            "label": variants["S15E"]["label"], "labels": {v: variants[v]["label"] for v in selaux.R1_VARIANTS}}


def errmm_evaluate_b(P, boot, rcal, rfit):
    """README 2.9 reading B and the bootstrap reports. boot: (variant, bin, j) -> replicate result, j = 0..nboot
    (j = nboot the unresampled data). Pure."""
    nboot = int(P["errmm_n_boot"])
    bins = [int(b) for b in P["errmm_bins"]]
    Fb = selaux.ffmt(P["errmm_boot_f"])
    names = {b: bin_name(P, b) for b in range(len(P["r1_bins"]))}
    used = lambda r: not r.get("fit_fail") and not selaux.nonfinite({f: r.get(f) for f in USED_FIELDS})
    out = {}
    for v in selaux.R1_VARIANTS:
        rb = rfit["variants"][v]["bins"]
        cal = {x["bin_name"]: x for x in rcal["variants"][v]["per_f"][Fb]["bins"]}
        cal_v = rcal["variants"][v]["verdicts"][Fb]

        def verdict(j):
            rs = {b: boot[(v, b, j)] for b in bins}
            if not all(used(r) for r in rs.values()):
                return None
            mp = {}
            for b in bins:
                c, r = cal[names[b]], rs[b]
                mp[b] = {"bin": list(P["r1_bins"][b]), "bin_name": names[b], "resolvable": bool(c["resolvable"]),
                         "almost_disjoint": bool(r["valley"] and r["d"] < c["d_star"]), "edge": r.get("edge"),
                         "d": r["d"]}
            return selaux.r1_verdict(_verdict_bins(P, rb, names, mp), P["min_bins"], P["edge_range"])[0]
        vj = [verdict(j) for j in range(nboot)]
        failed = [x is None for x in vj]
        frac, reading = selaux.errmm_reading_b(vj, failed, cal_v, nboot, int(P["errmm_boot_max_fail"]))
        v100 = verdict(nboot)
        frac100 = None
        if v100 is not None and v100 != cal_v and reading != selaux.ERRMM_FITS:
            frac100, _ = selaux.errmm_reading_b(vj, failed, v100, nboot, int(P["errmm_boot_max_fail"]))
        per_bin = []
        for b in bins:
            rr = [boot[(v, b, j)] for j in range(nboot)]
            ok = [boot[(v, b, j)] for j in range(nboot) if vj[j] is not None]   # non-failed replicates (2.9)
            ds = [r["d"] for r in ok]
            per_bin.append({
                "bin": list(P["r1_bins"][b]), "bin_name": names[b], "n_used": len(ok),
                "n_fit_fail": sum(1 for r in rr if r.get("fit_fail")),
                "d_pct_16_50_84": _pct(ds, [16, 50, 84]), "d_sd": float(np.std(ds, ddof=1)) if len(ds) > 1 else None,
                "frac_valley_d_lt_cap": (sum(1 for r in ok if r["valley"] and r["d"] < P["d_cap"]) / len(ok)) if ok else None,
                "i_used_any": sum(1 for r in ok if any(r.get(f"i_used_k{K}") for K in range(1, int(P["kmax"]) + 1))),
                **{f"frac_{b_}": (sum(1 for r in ok if (r.get(b_) or 0) > 0) / len(ok)) if ok else None
                   for b_ in ("n_sig_lo", "n_sig_hi", "n_mu_lo", "n_mu_hi")},
                "replicates": {k_: [r.get(k_) for r in rr] for k_ in (
                    "d", "valley", "valley_t", "edge", "k", "pass_rate", "fit_fail", "n_sig_lo", "n_sig_hi", "n_mu_lo",
                    "n_mu_hi", "i_used_k1", "i_used_k2", "i_used_k3", "i_used_k4", "i_used_k5")},
                "unresampled": {k_: boot[(v, b, nboot)].get(k_) for k_ in ("d", "valley", "valley_t", "edge", "k",
                                                                          "fit_fail", "n")},
                "errcal_data_d": cal[names[b]]["d"]})
        out[v] = {"errcal_verdict": cal_v, "replicate_verdicts": vj, "n_failed": sum(failed),
                  "frac_equal": frac, "reading": reading, "unresampled_verdict": v100,
                  "unresampled_failed": v100 is None,
                  "unresampled_differs": (v100 is not None and v100 != cal_v),
                  "frac_equal_unresampled": frac100, "bins": per_bin}
    return out


def main_errmm(ctx, P, store_root=None, recorded=None):
    """R1-ERRMM (README 2.9, T-064). Writes r1_errmm.json; r1_sel.json, r1_selfit.json, r1_err.json and
    r1_errcal.json are read, never written. recorded (tests): name -> dict in place of results/<name>.json."""
    t_start = time.time()
    if hasattr(ctx, "record_suffix"):
        ctx.record_suffix = "_errmm"             # provenance_errmm.json, run_info_errmm.json
    C = Ctx(P)
    df = load(ctx, P)
    Fl = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh = df["feh"].to_numpy()
    assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_all = E_all / A_all
    Fl = dict(Fl, s15=Fl["s15"] & (A_all > 0))   # as R1-ERR and R1-ERRCAL
    bins = [int(b) for b in P["errmm_bins"]]
    pairs = [(float(g), float(F)) for g, F in P["errmm_pairs"]]
    nmock, nboot = int(P["errmm_n_mock"]), int(P["errmm_n_boot"])
    nstart, seed, kmax = int(P["selfit_nstart"]), int(P["seed"]), int(P["kmax"])
    Fb = float(P["errmm_boot_f"])
    if recorded is not None:
        R = recorded
        hashes = {n: None for n in ERRMM_READ}
    else:
        R = {n: json.loads((HERE / "results" / f"{n}.json").read_text(encoding="utf-8")) for n in ERRMM_READ}
        hashes = {n: _sha256(HERE / "results" / f"{n}.json") for n in ERRMM_READ}
    rec, rfit, rerr, rcal = R["r1_sel"], R["r1_selfit"], R["r1_err"], R["r1_errcal"]
    pools, coefs, parent = {}, {}, {}
    for b in bins:
        lo, hi = P["r1_bins"][b]
        mask = Fl["valid"] & (feh >= lo) & (feh < hi)
        tab = _pass_table(P, A_all[mask], rel_all[mask], None, 1)
        coefs[b] = m0.pass_coefs(tab)
        pools[b] = _pools(tab, rel_all[mask])
        parent[b] = (A_all[mask], E_all[mask])
    out = {"status": None, "n_mock": nmock, "n_boot": nboot,
           "seed_tags": [int(P["errmm_seed_tag"]), int(P["errmm_seed_tag_indep"]), int(P["errmm_boot_tag"]),
                         int(P["errmm_boot_tag_indep"])],
           "inputs_sha256": hashes,
           "threads": {**{k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")},
                       "cpu_count": os.cpu_count(),
                       "note": "environment variables of the last session (null: the libraries chose their own "
                               "thread counts); every session of a run must use the same settings"}}
    # ---- check (a): the inputs, then the K = 1-4 fits at g != 1 against R1-ERR's companion refits
    bad = []
    if rcal.get("status") != "evaluated":
        bad.append(f"r1_errcal.status={rcal.get('status')!r}")
    if not errmm_params_ok(P, rcal.get("params", {})):
        bad.append("r1_errcal.params")
    if selaux.ffmt(Fb) not in rcal.get("data_fits", {}):
        bad.append(f"r1_errcal.data_fits.{selaux.ffmt(Fb)}")
    pmodels, nulls, fits_g, data_d, starts = {}, {}, {}, {}, {}
    if not bad:
        for v in selaux.R1_VARIANTS:
            for i, b in enumerate(rcal["bins"]):
                if b in bins:
                    x = rcal["data_fits"][selaux.ffmt(Fb)][v][i]
                    starts[(v, b)] = errmm_starts(x, kmax)
                    data_d[(v, b)] = float(x["d"])
        for g in sorted({g for g, _ in pairs}):
            for v in selaux.R1_VARIANTS:
                for b in bins:
                    recd = rec["data_fits"][f"{v}_{b}"]
                    pmodels[(v, b)] = recd["power_models"]["primary"]
                    if g == 1.0:
                        nulls[(g, v, b)] = {"skewnorm": list(recd["skewnorm"]), "splitnorm": list(recd["splitnorm"]),
                                            "n": int(recd["n"])}
                        continue
                    x = r1_data_refit(C, df, Fl, b, v, coefs[b], g, nulls=True)
                    if x["n"] != recd["n"]:
                        bad.append(f"{v}_{b}@f={selaux.ffmt(g)}.n")
                    bad += errcal_data_check(x, rerr, P, b)
                    nulls[(g, v, b)] = {"skewnorm": x["skewnorm"], "splitnorm": x["splitnorm"], "n": int(x["n"])}
                    fits_g[(g, v, b)] = _clean(x)
                    ctx.log(f"R1-ERRMM fit f={g} {v} bin {b}: K={x['k']} d={x['d']:.3f} "
                            f"skewnorm={x['skewnorm']} splitnorm={x['splitnorm']}")
    out["checks"] = {"input_and_fit_mismatches": bad}
    out["null_params"] = {selaux.ffmt(g): {v: [nulls.get((g, v, b)) for b in bins] for v in selaux.R1_VARIANTS}
                          for g in sorted({g for g, _ in pairs})} if not bad else {}
    out["fits_at_g"] = {selaux.ffmt(g): {v: [fits_g[(g, v, b)] for b in bins] for v in selaux.R1_VARIANTS}
                        for g in sorted({g for g, _ in pairs}) if g != 1.0} if not bad else {}
    if bad:
        out["status"] = "not evaluable (reproduction): inputs or fits at g differ from the recorded results"
        out["label"] = selaux.errmm_label(pairs, {}, reproduction_ok=False)
        out["bootstrap"] = {v: {"reading": selaux.ERRCAL_REPRODUCTION} for v in selaux.R1_VARIANTS}
        out["labels"] = {v: out["label"] for v in selaux.R1_VARIANTS}
        out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
        ctx.save("r1_errmm", out)
        return {"R1-ERRMM": out["label"], "status": out["status"]}
    sets = selaux.errmm_sets(pairs, bins, P["mechs"])
    import hashlib
    base = _sel_key(P, df)
    key = hashlib.sha256((base + json.dumps(hashes, sort_keys=True)).encode()).hexdigest()[:24]
    root = _store_root(ctx, store_root, "s010_errmm_mocks")
    store = selaux.MockStore(root, key, name="R1-ERRMM", rule="README 2.9")
    ctx.log(f"R1-ERRMM checkpoints: {store.dir} ({'resumed with consent' if store.resumed else 'new or continued'})")
    side = Path(store.dir) / "errmm_fits_at_g.json"           # README 2.9 (as 2.8 amendment 11)
    cur = json.dumps({"null_params": out["null_params"], "fits_at_g": out["fits_at_g"]}, sort_keys=True, default=float)
    if side.exists():
        if side.read_text(encoding="utf-8") != cur:
            store.release()
            raise RuntimeError("R1-ERRMM refused: the fits at g differ from the first session's (the same thread "
                               "settings are required in every session, README 2.9)")
    else:
        side.write_text(cur, encoding="utf-8")
    D = {(g, v, b): {"variant": v, "_n": nulls[(g, v, b)]["n"], "_starts": starts[(v, b)],
                     "skewnorm": nulls[(g, v, b)]["skewnorm"], "splitnorm": nulls[(g, v, b)]["splitnorm"]}
         for g, _ in pairs for v in selaux.R1_VARIANTS for b in bins}
    memory = {}

    def run_one(s, rngs):
        return errmm_mock(C, D[(s["g"], s["variant"], s["bin"])], s["kind"], s["mech"], rngs, pools[s["bin"]],
                          nstart, s["g"], s["F"])

    def make_rng(k, j):
        return errmm_rngs(seed, P, k, j)
    kb0 = len(sets)                                   # part B checkpoints: k = kb0 + 3 * bin index + variant index
    order = [nboot] + list(range(nboot))
    bkeys = [(ib, b, j, iv, v) for ib, b in enumerate(bins) for j in order for iv, v in enumerate(selaux.R1_VARIANTS)]
    bckpt = {}                                        # part-B checkpoints at the start (T-046: never counted as left)
    for ib, b, j, iv, v in bkeys:
        rec0 = store.get(kb0 + 3 * ib + iv, j)
        if rec0 is not None:
            bckpt[(ib, j, iv)] = float(rec0["seconds"])
    b_left0 = {v: sum(1 for ib, b, j, iv, v2 in bkeys if v2 == v and (ib, j, iv) not in bckpt)
               for v in selaux.R1_VARIANTS}

    def a_extra(known):                               # README 2.9: one stop clock for parts A and B
        a_times = {v: [t for st in known.values() if st["group"].startswith(v + "@") for t in st["times"]]
                   for v in selaux.R1_VARIANTS}
        return errmm_boot_left_s(b_left0, a_times, list(bckpt.values()))
    try:
        results, state, proj_log = selaux.run_mock_sets(sets, nmock, store, run_one, make_rng, P["errmm_stop_h"],
                                                        ctx.log, cut=errmm_cut, name="R1-ERRMM", rule="README 2.9",
                                                        extra_s=a_extra)
        memory["part_a"] = selaux.peak_memory_mb()
        ctx.log(f"R1-ERRMM part A done; peak memory {memory['part_a']} MB")
        # ---- part B: per bin, per replicate j = nboot, 0, ..., nboot - 1, per variant; one stop clock
        a_times = {v: [t for s in sets if s["variant"] == v for t in state[s["k"]]["times"]] for v in selaux.R1_VARIANTS}
        boot = {}
        btimes = list(bckpt.values())                 # checkpointed fits count with their recorded times
        b_left = dict(b_left0)
        limit = lambda: store.limit_h if store.limit_h is not None else float(P["errmm_stop_h"])
        for ib, b in enumerate(bins):
            Ab, Eb = parent[b]
            for j in order:
                idx = None
                for iv, v in enumerate(selaux.R1_VARIANTS):
                    k = kb0 + 3 * ib + iv
                    recb = store.get(k, j)
                    if recb is None:
                        rs, ro, ri = errmm_boot_rngs(seed, P, b, j, v)
                        if idx is None:
                            idx = errmm_resample(len(Ab), j, nboot, rs)
                        t = time.time()
                        res = selaux._jsonable_result(errmm_boot_fit(C, {"variant": v, "_starts": starts[(v, b)]},
                                                                     Ab[idx], Eb[idx], v, (ro, ri), nstart, Fb))
                        dt = time.time() - t
                        store.put(k, j, res, dt)
                        recb = {"result": res, "seconds": dt}
                        btimes.append(dt)
                        if (ib, j, iv) not in bckpt:
                            b_left[v] -= 1
                    boot[(v, b, j)] = recb["result"]
                if j % 10 == 9 or j == nboot - 1:
                    el = store.elapsed_s()
                    left = sum(b_left.values())
                    proj = (el + errmm_boot_left_s(b_left, a_times, btimes)) / 3600
                    proj_log.append({"after": f"bootstrap bin {b} j={j}", "elapsed_h": el / 3600,
                                     "projection_h": proj, "replicates_left": left, "limit_h": limit()})
                    ctx.log(f"R1-ERRMM bootstrap bin {b} j={j}: projection {proj:.2f} h (elapsed {el / 3600:.2f} h, "
                            f"{left} replicate fits left; limit {limit()} h)")
                    if left > 0 and proj > limit():
                        store.stop({"projection_h": proj, "elapsed_h": el / 3600, "replicates_left": left,
                                    "after": f"bootstrap bin {b} j={j}", "limit_h": limit(),
                                    "stopped_at": time.time()})
                        raise selaux.StopRun(
                            f"R1-ERRMM runtime projection {proj:.2f} h exceeds {limit()} h (README 2.9): stopped "
                            f"with {left} bootstrap fits left; checkpoints in {store.dir}. Resuming needs the user's "
                            f"explicit consent, recorded in log.md; then create {store.dir / 'resume_consent.txt'} "
                            f"and rerun.")
        memory["part_b"] = selaux.peak_memory_mb()
        mock_info = {"n_sets": len(sets), "projections": proj_log, "elapsed_h_total": store.elapsed_s() / 3600,
                     "resumed": store.resumed, "resumes": store.resumes(),
                     "stop_limit_h": store.limit_h if store.limit_h is not None else P["errmm_stop_h"],
                     "boot_mean_s": float(np.mean(btimes)) if btimes else None}
    finally:
        store.release()
    ev = errmm_evaluate_a(P, sets, results, {k: st["times"] for k, st in state.items()}, rcal, rfit, pmodels, data_d)
    out.update(ev)
    out["bootstrap"] = errmm_evaluate_b(P, boot, rcal, rfit)
    if nmock != 50:                                # as 2.8: the label needs 50 mocks in every set
        out["computed_labels_not_used"] = ev["labels"]
        out["label"] = f"no label (exploration with {nmock} mocks per set; the label needs 50)"
        out["labels"] = {v: out["label"] for v in selaux.R1_VARIANTS}
        out["computed_readings_not_used"] = {v: out["variants"][v]["readings"] for v in selaux.R1_VARIANTS}
        for v in selaux.R1_VARIANTS:
            out["variants"][v]["readings"] = {g: None for g in out["variants"][v]["readings"]}
            for pp in out["variants"][v]["per_pair"].values():
                if "reading" in pp:
                    pp["reading"] = None
    if nboot != 100:                               # README 2.9: reading B needs 100 replicates
        for v in selaux.R1_VARIANTS:
            out["bootstrap"][v]["computed_reading_not_used"] = out["bootstrap"][v]["reading"]
            out["bootstrap"][v]["reading"] = f"no reading (exploration with {nboot} replicates; the reading needs 100)"
    out["status"] = ("evaluated" if nmock == 50 else f"exploration (part A: {nmock} mocks per set, no label)") + \
        ("" if nboot == 100 else f"; exploration (part B: {nboot} replicates, no reading)")
    out["mocks"] = mock_info
    out["memory_peak_mb"] = memory
    out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
    ctx.save("r1_errmm", out)
    return {"R1-ERRMM": out["label"], "S15N": out["labels"]["S15N"], "Full": out["labels"]["Full"],
            "bootstrap": {v: out["bootstrap"][v]["reading"] for v in selaux.R1_VARIANTS}, "status": out["status"]}


# =============================================================================================
# R1-FLOOR3 (README 2.12, T-075, post hoc)

def floor3_cell_terms(model, p):
    """Per-cell weighted log-likelihood terms w_i [log num_i - log den_i] as m0.floored_terms (their sum is ll_p)."""
    p = np.maximum(p, 0.0)
    num = model.K @ p
    numc = np.maximum(num, m0.TINY)
    if model.P is None:
        return model.w * np.log(numc)
    den = model.P @ p
    ok = den > m0.TINY
    terms = np.where(ok, np.log(numc) - np.log(np.maximum(den, m0.TINY)), np.log(m0.TINY))
    return model.w * terms


def floor3_best_nll(fits_m):
    """The fit defining a stage's term of T5_old: the smaller NLL of K = 4 and 5."""
    return (4, fits_m[4][0]) if fits_m[4][1] <= fits_m[5][1] else (5, fits_m[5][0])


def floor3_decompose(C, model, fits, P):
    K2, th2 = floor3_best_nll(fits[2])
    K3, th3 = floor3_best_nll(fits[3])
    c = floor3_cell_terms(model, m0.mix_cells(C.grid, th3, K3)) - floor3_cell_terms(model, m0.mix_cells(C.grid, th2, K2))
    tot = float(c.sum())
    order = np.argsort(-c)
    n = len(c)
    frac = float(P["floor3_top_frac"])
    share = {f"top_{q:g}": float(c[order[:max(1, int(np.ceil(q * n)))]].sum() / tot) if tot > 0 else None
             for q in sorted({0.01, 0.05, 0.10, frac})}
    A, e, w = model.cells.A, model.cells.e, model.cells.w
    edges = np.arange(np.floor(A.min() * 2) / 2, np.ceil(A.max() * 2) / 2 + 0.5, 0.5)
    by_age = {f"{lo:.1f}-{lo + 0.5:.1f}": float(c[(A >= lo) & (A < lo + 0.5)].sum()) for lo in edges[:-1]
              if np.any((A >= lo) & (A < lo + 0.5))}
    top = [{"age": float(A[i]), "err": float(e[i]), "weight": float(w[i]), "contribution": float(c[i])}
           for i in order[:10]]
    label = "a few cells" if (tot > 0 and share[f"top_{frac:g}"] >= float(P["floor3_top_share"])) else \
        "spread over many cells"
    return {"sum": tot, "sum_minus_T5_old": tot - (fits[2][K2][1] - fits[3][K3][1]), "K_stage2": K2, "K_stage3": K3, "share": share, "by_age_0.5": by_age, "top10": top,
            "n_cells": int(n), "label": label}


def floor3_pileup(age, P):
    """Weighted (star) fraction in the pile-up window against the mean of the neighbouring 0.1 Gyr bins."""
    a0, a1 = [float(x) for x in P["floor3_pile"]]
    r0, r1 = [float(x) for x in P["floor3_pile_range"]]
    n = len(age)
    edges = np.round(np.arange(r0, r1 + 1e-9, 0.1), 2)
    counts = np.histogram(age, bins=edges)[0]
    centre = int(np.sum(((age >= a0) & (age < a1))))
    nb = [int(c) for lo, c in zip(edges[:-1], counts) if not (abs(lo - a0) < 1e-6)]
    imax = int(np.argmax(counts))
    mean_nb = float(np.mean(nb)) if nb else float("nan")
    label = ("an age pile-up near 9.9 Gyr" if mean_nb > 0 and centre > float(P["floor3_pile_factor"]) * mean_nb
             else "no pile-up")
    return {"n_stars": int(n), "in_window": centre, "neighbour_mean": mean_nb, "neighbours": nb,
            "largest_bin": [float(edges[imax]), int(counts[imax])], "label": label}


def main_floor3(ctx, P):
    """R1-FLOOR3 (README 2.12, T-075). Writes r1_floor3.json only."""
    t_start = time.time()
    if hasattr(ctx, "record_suffix"):
        ctx.record_suffix = "_floor3"
    C = Ctx(P)
    df = load(ctx, P)
    Fl = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh = df["feh"].to_numpy()
    assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_all = E_all / A_all
    Fl = dict(Fl, s15=Fl["s15"] & (A_all > 0))
    R = {n: json.loads((HERE / "results" / f"{n}.json").read_text(encoding="utf-8"))
         for n in FLOOR2_READ + ("r1_floor2",)}
    rcal, rfl, rf2 = R["r1_errcal"], R["r1_floor"], R["r1_floor2"]
    F = float(P["floor2_f"])
    Fk = selaux.ffmt(F)
    wide = float(P["floor2_floor_wide"])
    nstart, seed = int(P["selfit_nstart"]), int(P["seed"])
    t69, t169 = int(P["floor2_seed_tags"][4]), int(P["floor2_seed_tags"][5])
    out = {"status": None, "post_hoc": True, "f": F}
    pools, coefs, models, ostarts, t_v, ages = {}, {}, {}, {}, {}, {}
    for b in (1, 2):
        lo, hi = P["r1_bins"][b]
        mask = Fl["valid"] & (feh >= lo) & (feh < hi)
        tab = _pass_table(P, A_all[mask], rel_all[mask], None, 1)
        coefs[b] = m0.pass_coefs(tab)
        pools[b] = _pools(tab, rel_all[mask])
    for v in selaux.R1_VARIANTS:
        for b in (1, 2):
            i = rcal["bins"].index(b)
            lo, hi = P["r1_bins"][b]
            m = (Fl["s15"] if v != "Full" else Fl["valid"]) & (feh >= lo) & (feh < hi)
            ages[(v, b)] = A_all[m]
            models[(v, b)] = onedim(C, A_all[m], E_all[m], v != "Full", f=F, sel=R1_SEL_MODE[v],
                                    ptab=coefs[b] if v == "S15E" else None)
            xc = rcal["data_fits"][Fk][v][i]
            row3 = rfl["variants"][v]["per_floor"][selaux.ffmt(wide)]["bins"][i]
            th_w = floor2_theta_from_components(row3["components"])
            t_v[(v, b)] = float(xc["valley_t"])
            k5w = row3.get("k5_fit")
            rc = {int(K): np.asarray(t, float) for K, t in xc["fits"].items()}
            rec_st = {1: {**{K: rc[K] for K in (1, 2, 3)}, 4: th_w, 5: k5w},
                      2: {**{K: rc[K] for K in (1, 2, 3)}, 4: th_w, 5: k5w},
                      3: {**rc, 5: xc.get("k5")}}
            ostarts[(v, b)] = {mm: {K: (np.asarray(t, float) if t is not None else None) for K, t in d_.items()}
                               for mm, d_ in rec_st.items()}
    # ---- data stages (the check) and the K = 4 cost
    data, fits_d, bad = {}, {}, []
    for v in selaux.R1_VARIANTS:
        for b in (1, 2):
            model = models[(v, b)]
            rngs = {mm: (np.random.default_rng([seed, t69, b, selaux.R1_CODES[v], mm]),
                         np.random.default_rng([seed, t169, b, selaux.R1_CODES[v], mm])) for mm in (1, 2, 3)}
            fits = floor2_stages(C, model, ostarts[(v, b)], t_v[(v, b)], rngs, nstart, wide)
            st = floor2_stats(fits)
            rec = rf2["data_b"][f"{v}_{b}"]
            for x in ("T5_old", "T5_all", "T4_all"):
                if abs(st[x] - float(rec[x])) > 1e-6:
                    bad.append(f"{v}_{b}.{x}: {st[x]} vs {rec[x]}")
            fits_d[(v, b)] = fits
            data[f"{v}_{b}"] = {**st, "T4_old": float(fits[2][4][1] - fits[3][4][1])}
            if b == 2:                                   # the truths of R1-FLOOR2 (recorded theta) reproduce
                Kw, thw = floor2_best45(fits[2], model.cells.nstar)
                recw = rf2["truths"][f"{v}_{b}"]["wide"]
                if int(recw["K"]) != int(Kw) or np.max(np.abs(np.asarray(recw["theta"], float) - thw)) > 1e-6:
                    bad.append(f"{v}_{b}.wide_truth")
    out["checks"] = {"data_stage_mismatches": bad}
    if bad:
        out.update({"status": "not evaluable (reproduction)", "runtime_h": (time.time() - t_start) / 3600, "params": P})
        ctx.save("r1_floor3", out)
        return {"R1-FLOOR3": out["status"], "status": out["status"]}
    out["data"] = data
    out["T4_old_deciding_bin"] = {v: data[f"{v}_1"]["T4_old"] for v in selaux.R1_VARIANTS}
    # ---- (1) decomposition and pile-up, bin [-0.3, -0.1)
    out["decomposition"] = {v: floor3_decompose(C, models[(v, 2)], fits_d[(v, 2)], P) for v in selaux.R1_VARIANTS}
    for v, dcmp in out["decomposition"].items():        # README 2.12: the contributions must sum to T5_old
        if abs(dcmp["sum_minus_T5_old"]) > 1e-6:
            dcmp["label"] = "not evaluable (sum check)"
    out["pileup"] = {v: floor3_pileup(ages[(v, 2)], P) for v in selaux.R1_VARIANTS}
    ctx.log(f"R1-FLOOR3 decomposition S15N: {out['decomposition']['S15N']['label']}; "
            f"pile-up: {out['pileup']['S15N']['label']}")
    # ---- (2) over-deconvolution mocks
    od = {}
    n_mock = int(P["floor3_n_mock"])
    truth_info = {}
    for v in P["floor3_variants"]:
        b = 2
        n_sel = int(models[(v, b)].cells.nstar)
        tdata = float(data[f"{v}_{b}"]["T5_old"])
        lo_b, hi_b = P["r1_bins"][b]
        msk = (Fl["s15"] if v != "Full" else Fl["valid"]) & (feh >= lo_b) & (feh < hi_b)
        for gi, g in enumerate(P["floor3_g"]):
            # README 2.12 (revised at gate 1): a data-consistent wide truth, the data's stage-2 best fit with the
            # model built at f = g (the error scale the mocks are drawn with)
            model_g = onedim(C, A_all[msk], E_all[msk], v != "Full", f=float(g), sel=R1_SEL_MODE[v],
                             ptab=coefs[b] if v == "S15E" else None)
            rngs_g = {mm: (np.random.default_rng([seed, int(P["floor3_seed_tag"]), selaux.R1_CODES[v], gi, 900, mm]),
                           np.random.default_rng([seed, int(P["floor3_seed_tag"]), selaux.R1_CODES[v], gi, 901, mm]))
                      for mm in (1, 2, 3)}
            try:
                fits_g = floor2_stages(C, model_g, ostarts[(v, b)], t_v[(v, b)], rngs_g, nstart, wide)
            except RuntimeError as e:                    # README 2.12: that (variant, g) is not evaluable
                truth_info[f"{v}_g{g:g}"] = {"status": "not evaluable (truth fit)", "error": str(e)}
                od[f"{v}_g{g:g}"] = {"n": 0, "fails": n_mock, "data_T5_old": tdata, "frac_ge_data": float("nan"),
                                    "status": "not evaluable (truth fit)"}
                continue
            K, th = floor2_best45(fits_g[2], model_g.cells.nstar)
            mu_t, s_t, w_t = m0.mix_unpack(np.asarray(th, float), K)
            truth_info[f"{v}_g{g:g}"] = {"K": int(K), "mu": [float(x) for x in mu_t], "sigma": [float(x) for x in s_t],
                                         "weight": [float(x) for x in w_t], "T5_old_at_g": float(floor2_stats(fits_g)["T5_old"])}
            vals, fails, t0 = [], 0, time.time()
            for j in range(n_mock):
                ss = [seed, int(P["floor3_seed_tag"]), selaux.R1_CODES[v], gi, j]
                rng_c = np.random.default_rng(ss)
                rngs = {mm: (np.random.default_rng(ss + [mm]), np.random.default_rng(ss + [100 + mm])) for mm in (1, 2, 3)}
                try:
                    cat, par = floor2_catalogue(C, n_sel, v, floor2_mixture_sampler(th, K, rng_c, P["tmax"]), "rtau",
                                                rng_c, pools[b], float(g))
                    model = floor2_model(C, cat, par, v, F)
                    fits = floor2_stages(C, model, ostarts[(v, b)], t_v[(v, b)], rngs, nstart, wide)
                    t5 = float(floor2_stats(fits)["T5_old"])
                    if not np.isfinite(t5):
                        raise RuntimeError("non-finite")
                    vals.append(t5)
                except RuntimeError:
                    fails += 1
            arr = np.array(vals)
            frac = float(np.mean(arr >= tdata)) if len(arr) else float("nan")
            od[f"{v}_g{g:g}"] = {"n": len(arr), "fails": fails, "data_T5_old": tdata, "frac_ge_data": frac,
                                "q05_50_95": [float(x) for x in np.percentile(arr, [5, 50, 95])] if len(arr) else None,
                                "max": float(arr.max()) if len(arr) else None, "seconds": round(time.time() - t0, 1)}
            ctx.log(f"R1-FLOOR3 over-deconvolution {v} g={g:g}: frac >= data {frac:.3f} (n {len(arr)}, fails {fails})")
    out["over_deconvolution"] = od
    out["over_deconvolution_truths"] = truth_info
    fmin = float(P["floor3_frac_min"])
    per_v = {}
    maxf = int(P["floor2_max_fail"])
    for v in P["floor3_variants"]:
        sets_v = [od[f"{v}_g{g:g}"] for g in P["floor3_g"]]
        fr = [x["frac_ge_data"] for x in sets_v]
        if any(x["fails"] > maxf for x in sets_v):          # README 2.12: too many failed mocks
            per_v[v] = "not evaluable (failed mocks)"
        else:
            per_v[v] = ("over-deconvolution can produce the data's preference"
                        if any(np.isfinite(x) and x >= fmin for x in fr)
                        else "over-deconvolution at g = 2.0-2.4 does not produce it")
    vals = list(per_v.values())
    out["readings"] = {"decomposition_S15N": out["decomposition"]["S15N"]["label"],
                       "pileup_S15N": out["pileup"]["S15N"]["label"],
                       "over_deconvolution": ("not evaluable" if any(x.startswith("not evaluable") for x in vals)
                                              else vals[0] if all(x == vals[0] for x in vals) else "mixed"),
                       "over_deconvolution_by_variant": per_v}
    out.update({"status": "evaluated", "runtime_h": (time.time() - t_start) / 3600, "params": P})
    ctx.save("r1_floor3", out)
    return {"R1-FLOOR3": out["readings"], "status": "evaluated"}


# =============================================================================================
# R1-VFNULL (README 2.14, T-093, post hoc): nulls of the data's complexity for the deciding bin
# =============================================================================================
VFNULL_REGISTERED = {
    "vfnull_f": [2.4, 2.81], "vfnull_g": 2.0, "vfnull_variants": ["S15E", "S15N"], "vfnull_bin": 1, "vfnull_kmax": 6,
    "vfnull_k_lrt": [5, 6], "vfnull_nulls": [["nodip", 0.9], ["cap", 0.25]], "vfnull_margin": 0.005,
    "vfnull_lambdas": [1e3, 1e5, 1e7], "vfnull_n_mock": 50, "vfnull_n_boot": 100,
    "vfnull_seed_tags": [93, 193, 94, 194, 95, 195], "vfnull_alpha": 0.05, "vfnull_max_fail": 5, "vfnull_stable": 0.80,
}
VF_CFIT = "not evaluable (constrained fits)"
VF_NO_DSTAR = "not evaluable (no d*)"
VF_EXPLORATION = "no reading (exploration: vfnull_* differ from the registered values)"
VF_READ_DIP = ("the data require a dip", "a valley-free latent is consistent with the data")
VF_READ_CAP = ("the data require D < 0.255", "D ≥ 0.255 is consistent with the data")  # the fitted null (gate 2)
VF_OD = ("over-deconvolution from g = 2.0 produces the data's dip",
         "over-deconvolution from g = 2.0 does not produce the data's dip")
VF_OD_P = ("the data's preference is within over-deconvolution", "the data's preference is beyond over-deconvolution")
VF_CAL_DISJOINT = "almost disjoint (calibrated)"
VF_CAL_NOT = "not almost disjoint (calibrated)"
VF_MIXED = "mixed"
VF_MIXED_BOOT = "mixed (bootstrap unstable)"


def vfnull_registered(P):
    """README 2.14: True if every vfnull_* value (except the stop limit) equals the registered one."""
    return all(json.dumps(P.get(k), default=float) == json.dumps(v, default=float) for k, v in VFNULL_REGISTERED.items())


def vfnull_params_ok(P, rec_params):
    """README 2.14 check (a): r1_kfree.json's params equal the current PARAMS except parts and the vfnull_* keys (and,
    README 2.15, the vfscan_* keys added later)."""
    keep = lambda d: {k: v for k, v in d.items() if k != "parts" and not k.startswith(("vfnull_", "vfscan_"))}
    return json.dumps(keep(json.loads(json.dumps(P, default=float))), sort_keys=True) == \
        json.dumps(keep(rec_params), sort_keys=True)


def vf_window(grid, P):
    """Indices of the cells whose centres lie in 2.1's valley window [valley_lo, valley_hi]."""
    return np.flatnonzero((grid.mid >= P["valley_lo"]) & (grid.mid <= P["valley_hi"]))


VF_M_FLOOR = 1e-12        # README 2.14: floor of M_j (cell mass) in the dip ratio, against division by zero


def _vf_running(p):
    """Running maxima of the cell masses p from the left (L, its argmax aL) and from the right (R, aR)."""
    n = len(p)
    idx = np.arange(n)
    L = np.maximum.accumulate(p)
    aL = np.maximum.accumulate(np.where(p >= L, idx, 0))
    pr = p[::-1]
    Rr = np.maximum.accumulate(pr)
    aRr = np.maximum.accumulate(np.where(pr >= Rr, idx, 0))
    return L, aL, Rr[::-1], (n - 1 - aRr)[::-1]


def vf_dip(grid, p, W):
    """README 2.14 dip ratio D = min over the window cells j of p_j / min(max_{i<=j} p_i, max_{i>=j} p_i), and the age
    of the cell where it is attained."""
    p = np.asarray(p, float)
    L, _, R, _ = _vf_running(p)
    M = np.maximum(np.minimum(L, R), VF_M_FLOOR)
    rat = p[W] / M[W]
    i = int(np.argmin(rat))
    return float(rat[i]), float(grid.mid[W[i]])


def vf_penalty(p, W, target):
    """README 2.14 penalty sum_j max(0, target - p_j / M_j)^2 over the window cells W, and its gradient in p."""
    p = np.asarray(p, float)
    L, aL, R, aR = _vf_running(p)
    useL = L <= R
    Mraw = np.where(useL, L, R)
    M = np.maximum(Mraw, VF_M_FLOOR)
    aM = np.where(useL, aL, aR)
    rat = p[W] / M[W]
    r = target - rat
    act = r > 0
    grad = np.zeros_like(p)
    if not np.any(act):
        return 0.0, grad
    Wa, ra, Ma, rta = W[act], r[act], M[W][act], rat[act]
    np.add.at(grad, Wa, -2.0 * ra / Ma)
    live = Mraw[Wa] > VF_M_FLOOR                 # the floored M does not depend on p
    np.add.at(grad, aM[Wa][live], (2.0 * ra * rta / Ma)[live])
    return float(np.sum(ra ** 2)), grad


def vf_objective(theta, model, K, W, target, lam):
    """Penalised NLL of a K-component mixture and its analytic gradient (README 2.14)."""
    p, J = m0.mix_cells(model.grid, theta, K, grad=True)
    ll, g = model.ll_p(p, grad=True)
    pen, gp = vf_penalty(p, W, target)
    return -ll + lam * pen, -(J @ g) + lam * (J @ gp)


def vf_embed(th, K, mu_new):
    """A K-component theta with a (K + 1)-th component (mu_new, sigma 1 Gyr, logit -12), as README 2.11's embedding."""
    th = np.asarray(th, float)
    return np.concatenate([th[:K], [mu_new], th[K:2 * K], [0.0], th[2 * K:3 * K - 1], [-12.0]])


def vf_median_age(model):
    """The weighted median observed age of a model's cells (README 2.11's embedding mean)."""
    A, w = model.cells.A, model.cells.w
    order = np.argsort(A)
    cw = np.cumsum(w[order]) / w.sum()
    return float(A[order][np.searchsorted(cw, 0.5)])


def vf_fit(C, model, K, starts, c):
    """README 2.14 constrained fit at K: per start, the penalty stages lambda = vfnull_lambdas in turn (L-BFGS-B, each
    from the previous stage's solution); a start is accepted if D >= c and 2.1's rule gives d >= c; among the accepted
    starts the lowest unpenalised NLL wins, ties within 0.01 to the earlier start. Returns a dict, or None."""
    from scipy.optimize import minimize
    P = C.P
    W = vf_window(C.grid, P)
    bounds = m0.mixture_param_bounds(K, model.sigma_floor)
    lo, hi = np.array([b_[0] for b_ in bounds]), np.array([b_[1] for b_ in bounds])
    target = float(c) + float(P["vfnull_margin"])
    best, n_acc = None, 0
    for i, th0 in enumerate(starts):
        th = np.clip(np.asarray(th0, float), lo, hi)
        ok = True
        for lam in P["vfnull_lambdas"]:
            r = minimize(vf_objective, th, args=(model, K, W, target, float(lam)), jac=True, method="L-BFGS-B",
                         bounds=bounds)
            if not np.isfinite(r.fun):
                ok = False
                break
            th = np.asarray(r.x, float)
        if not ok:
            continue
        p = m0.mix_cells(C.grid, th, K)
        D, tD = vf_dip(C.grid, p, W)
        v = m0.valley(C.grid, p, lo=P["valley_lo"], hi=P["valley_hi"], side_mass=P["side_mass"], prom=P["prom"])
        if not (D >= c and v["d"] >= c):
            continue
        nll = float(model.mix_negll(th, K)[0])
        if not np.isfinite(nll):
            continue
        n_acc += 1
        if best is None or nll < best["nll"] - 0.01:
            best = {"K": int(K), "theta": th, "nll": nll, "D": D, "t_min_ratio": tD, "d_rule": float(v["d"]),
                    "valley_rule": bool(v["valley"]), "peaks": [float(t) for t in v["peaks"]], "start": int(i)}
    if best is not None:
        best.update({"n_accepted": n_acc, "n_starts": len(starts)})
    return best


def vf_data_fits(C, model, rec_fits, c, rng):
    """README 2.14 data constrained fits at one (f, variant, null): K = 1..vfnull_kmax with the starts R1-KFREE's data fit
    at K, the best constrained K - 1 fit embedded (K >= 2), then nstart_r1_data data-independent starts drawn from rng
    (K in order). Returns K -> fit dict or None."""
    P = C.P
    A, w = model.cells.A, model.cells.w
    med = vf_median_age(model)
    out = {}
    for K in range(1, int(P["vfnull_kmax"]) + 1):
        starts = [np.asarray(rec_fits[K], float)]
        if K >= 2 and out.get(K - 1) is not None:
            starts.append(vf_embed(out[K - 1]["theta"], K - 1, med))
        starts += m0.mixture_starts(A, w, K, int(P["nstart_r1_data"]), rng)
        out[K] = vf_fit(C, model, K, starts, c)
    return out


def vf_null_choice(fits, nstar):
    """The null latent: the accepted constrained fit with the lowest BIC (ties to the lower K). Returns (K, bics) or
    None if no K is accepted."""
    acc = {K: x for K, x in fits.items() if x is not None}
    if not acc:
        return None
    bics = {int(K): float(m0.bic(x["nll"], 3 * K - 1, nstar)) for K, x in acc.items()}
    return min(bics, key=lambda k: (bics[k], k)), bics


def vf_mock_constrained(C, model, fits_u, cstart, c, rng, keep=False):
    """README 2.14 constrained fits of a mock (or of the data by the mock procedure) at K in vfnull_k_lrt, with starts
    the data's constrained fit at K plus 2 perturbations (on rng), the mock's own unconstrained fit at K and, for a later
    K, the best constrained fit of the previous K embedded. T = min_K NLL_c - min(NLL_u*, that) (None if no K is
    accepted: c_fail). keep (README 2.15): also return the private key _theta_c (K -> accepted theta or None); nothing
    else changes."""
    P = C.P
    med = vf_median_age(model)
    ks = [int(k) for k in P["vfnull_k_lrt"]]
    res, prev = {}, None
    for K in ks:
        starts = []
        if cstart.get(K) is not None:
            starts += [np.asarray(x, float) for x in m0.perturb(np.asarray(cstart[K], float), P["mock_extra_starts"], rng)]
        starts.append(np.asarray(fits_u[K][0], float))
        if prev is not None and res.get(prev) is not None:
            starts.append(vf_embed(res[prev]["theta"], prev, med))
        res[K] = vf_fit(C, model, K, starts, c)
        prev = K
    nll_rule = float(min(x[1] for x in fits_u.values()))
    # README 2.14 (revised at gate 1): an unpenalised fit from each accepted constrained solution joins NLL_u*
    pol = [vf_polish(model, K, res[K]["theta"]) for K in ks if res[K] is not None]
    pol = [x for x in pol if np.isfinite(x)]
    nll_u = float(min([nll_rule] + pol))
    acc = [x for x in res.values() if x is not None]
    out = {"nll_u": nll_u, "nll_u_rule": nll_rule, "polish_improved": bool(nll_u < nll_rule - 0.01),
           **{f"nll_c{K}": (res[K]["nll"] if res[K] is not None else None) for K in ks}}
    if keep:
        out["_theta_c"] = {K: (np.asarray(res[K]["theta"], float) if res[K] is not None else None) for K in ks}
    if not acc:
        out.update({"T": None, "c_fail": True, "D_c": None, "T_raw": None})
        return out
    b = min(acc, key=lambda x: x["nll"])
    out.update({"T": float(b["nll"] - min(nll_u, b["nll"])), "c_fail": False, "D_c": float(b["D"]),
                "T_raw": float(b["nll"] - nll_u)})
    return out


def vf_polish(model, K, theta):
    """README 2.14 (revised at gate 1): the unpenalised NLL of an L-BFGS-B fit (the mixture bounds) started from a
    constrained solution; a candidate for NLL_u*, so that T compares like with like (data and mocks alike)."""
    try:
        return float(model.fit_mixture_min(K, [np.asarray(theta, float)]).fun)
    except RuntimeError:
        return float("nan")


def vf_rule_d(C, th_kb, kb, th_mm):
    """2.1's valley rule on a fit chosen at K = kb, with the mode matching of the K = kmax + 1 fit th_mm when kb = kmax
    (as selfit_fits)."""
    P = C.P
    p = m0.mix_cells(C.grid, np.asarray(th_kb, float), kb)
    keep = None
    if kb == P["kmax"]:
        p5 = m0.mix_cells(C.grid, np.asarray(th_mm, float), kb + 1)
        pk5 = [C.grid.mid[i] for i in m0.peaks(p5 / C.grid.step, P["prom"])]
        keep = lambda t: any(abs(t - u) <= P["mode_match"] for u in pk5)
    return m0.valley(C.grid, p, lo=P["valley_lo"], hi=P["valley_hi"], side_mass=P["side_mass"], prom=P["prom"],
                     keep_peaks=keep)


def vfnull_sets(P):
    """README 2.14 sets, numbered k in the loop nest part (A, B, bootstrap) > F > variant > null > mechanism. Part B
    uses e = r*tau only; the bootstrap has vfnull_n_boot / vfnull_n_mock sets of replicates per (F, variant)."""
    Fs = [float(x) for x in P["vfnull_f"]]
    vs = list(P["vfnull_variants"])
    nulls = [(str(n), float(c)) for n, c in P["vfnull_nulls"]]
    nmock, nboot = int(P["vfnull_n_mock"]), int(P["vfnull_n_boot"])
    if nboot % nmock:
        raise ValueError("README 2.14: vfnull_n_boot must be a multiple of vfnull_n_mock")
    sets = []
    for F in Fs:
        for v in vs:
            for ic, (nm, c) in enumerate(nulls):
                for mech in P["mechs"]:
                    sets.append({"k": len(sets), "part": "A", "F": F, "draw": F, "variant": v, "null": nm, "c": c,
                                 "i_c": ic + 1, "mech": mech, "group": f"A:{v}@F={F}"})
    for F in Fs:
        for v in vs:
            for ic, (nm, c) in enumerate(nulls):
                sets.append({"k": len(sets), "part": "B", "F": F, "draw": float(P["vfnull_g"]), "variant": v, "null": nm,
                             "c": c, "i_c": ic + 1, "mech": "rtau", "group": f"B:{v}@F={F}"})
    for iF, F in enumerate(Fs):
        for v in vs:
            for h in range(nboot // nmock):
                sets.append({"k": len(sets), "part": "boot", "F": F, "i_F": iF, "variant": v, "half": h,
                             "group": f"C:{v}@F={F}"})
    return sets


def vfnull_rngs(seed, P, s, j):
    """README 2.14 streams. Parts A, B: default_rng([seed, 93, k, j]) (catalogue, fit (o) perturbations, then the
    constrained perturbations) and default_rng([seed, 193, k, j]) (fit (i)). Bootstrap replicate r = half * n_mock + j:
    the resample default_rng([seed, 94, b, r]), fit (o) [seed, 94, b, r, 1 + 10 i_F + code_v], fit (i)
    [seed, 194, b, r, 1 + 10 i_F + code_v]; r is returned last."""
    t93, t193, t94, t194 = [int(x) for x in P["vfnull_seed_tags"][:4]]
    if s["part"] in ("A", "B"):
        return (selaux.mock_rng(seed, t93, s["k"], j), np.random.default_rng([int(seed), t193, int(s["k"]), int(j)]))
    b = int(P["vfnull_bin"])
    r = int(s["half"]) * int(P["vfnull_n_mock"]) + int(j)
    c = 1 + 10 * int(s["i_F"]) + selaux.R1_CODES[s["variant"]]
    return (np.random.default_rng([int(seed), t94, b, r]), np.random.default_rng([int(seed), t94, b, r, c]),
            np.random.default_rng([int(seed), t194, b, r, c]), r)


def vfnull_data_rngs(seed, P, f, variant, i_c, mock_procedure=False):
    """README 2.14 data streams: the constrained data fits from default_rng([seed, 95, b, code_v, round(100 f), i_c]);
    the data's T by the mock procedure from [seed, 95, ..., 10 + i_c] (fit (o), then the constrained perturbations) and
    [seed, 195, ..., 10 + i_c] (fit (i))."""
    t95, t195 = int(P["vfnull_seed_tags"][4]), int(P["vfnull_seed_tags"][5])
    base = [int(P["vfnull_bin"]), selaux.R1_CODES[variant], int(round(100 * float(f)))]
    if not mock_procedure:
        return np.random.default_rng([int(seed), t95] + base + [int(i_c)])
    return (np.random.default_rng([int(seed), t95] + base + [10 + int(i_c)]),
            np.random.default_rng([int(seed), t195] + base + [10 + int(i_c)]))


def vfnull_cut(s, res):
    """README 2.14 failure rule: a generator failure or fit error in a part-A set stops that (F, variant)'s part-A sets;
    in a part-B set, that set. Bootstrap fit errors are failed replicates, not cuts."""
    if not res.get("gen_fail"):
        return None
    if s["part"] == "A":
        F0, v0 = s["F"], s["variant"]
        return lambda s2: s2["part"] == "A" and s2["F"] == F0 and s2["variant"] == v0
    if s["part"] == "B":
        k0 = s["k"]
        return lambda s2: s2["k"] == k0
    return None


def vfnull_skipped(sets, nullat, nulls, g):
    """README 2.14 (revised at gate 1): sets skipped up front. All part-A sets of an (F, variant) if one of its null
    latents at F is missing; a part-B set if its null latent at g is missing. nullat: (f, variant, null) -> latent."""
    out = set()
    for s in sets:
        if s["part"] == "A" and not all((s["F"], s["variant"], nm) in nullat for nm, _ in nulls):
            out.add(s["k"])
        if s["part"] == "B" and (float(g), s["variant"], s["null"]) not in nullat:
            out.add(s["k"])
    return out


def vf_q(ds_valley, rank=3, cap=0.25):
    """2.1's q_s: the rank-th smallest d among mocks with a valley (ties counted), cap if fewer."""
    ds = sorted(ds_valley)
    return float(ds[rank - 1]) if len(ds) >= rank else float(cap)


def vf_p(t_data, ts):
    """One-sided parametric-bootstrap p = (1 + #{T >= T_data}) / (n + 1) over the mocks with a T."""
    ts = [t for t in ts if t is not None]
    return (1 + sum(1 for t in ts if t >= t_data)) / (len(ts) + 1.0)


def vf_status(groups, nmock):
    """Not-evaluable status of a group of sets (lists of mock results; README 2.13 order: a fit error, then a generator
    failure, anywhere in the group; then the non-finite rule), or None. A set with fewer than nmock mocks and no
    failure in the group is a code error."""
    rows = [r for rr in groups for r in rr]
    if any(r.get("fit_fail") for r in rows):
        return KFREE_FIT
    if any(r.get("gen_fail") for r in rows):
        return selaux.ERRCAL_GENERATOR
    if any(len(rr) < nmock for rr in groups):
        raise RuntimeError(f"R1-VFNULL: a set has fewer than {nmock} mocks without a failure")
    if any(selaux.nonfinite({fld: r.get(fld) for fld in USED_FIELDS}) for r in rows):
        return selaux.ERRCAL_NONFINITE
    return None


def vf_summary(r1, cap_reading, boot_reading, nodip_reading):
    """README 2.14 reading 5 (revised at gate 1): the summary of one (F, variant). A resolvable reading 1 with a
    calibration component not evaluable gives "<reading 1> (calibration incomplete: ... not evaluable)"; an unstable
    bootstrap gives "mixed (bootstrap unstable)"; both calibrated labels need a stable bootstrap; "mixed" otherwise."""
    if r1 not in (KFREE_DISJOINT, KFREE_NOT):
        return r1
    comps = [("cap likelihood ratio", cap_reading), ("nodip likelihood ratio", nodip_reading),
             ("bootstrap", boot_reading)]
    ne = [nm for nm, x in comps if x is None or str(x).startswith("not evaluable")]
    if ne:
        return f"{r1} (calibration incomplete: {', '.join(ne)} not evaluable)"
    if boot_reading != "stable under resampling":
        return VF_MIXED_BOOT
    if r1 == KFREE_DISJOINT and cap_reading == VF_READ_CAP[0]:
        return VF_CAL_DISJOINT
    if r1 == KFREE_NOT and cap_reading == VF_READ_CAP[1]:
        return VF_CAL_NOT
    return VF_MIXED


def _vf_set_row(P, s, rr, times):
    row = {k: s.get(k) for k in ("k", "part", "F", "draw", "variant", "null", "mech", "half")}
    row.update({"n_run": len(rr), "d": [r.get("d") for r in rr], "valley": [r.get("valley") for r in rr],
                "k_list": [r.get("k") for r in rr]})
    ok = [r for r in rr if not r.get("gen_fail") and not r.get("fit_fail")]
    if s["part"] in ("A", "B"):
        row["T"] = [r.get("T") for r in rr]
        row["c_fail"] = sum(1 for r in ok if r.get("c_fail"))
        row["polish_improved"] = sum(1 for r in ok if r.get("polish_improved"))
        ts = [r["T"] for r in ok if r.get("T") is not None]
        row["T_pct_5_50_95"] = _pct(ts, [5, 50, 95]) if ts else None
    else:
        row["d_k5"] = [r.get("d_k5") for r in rr]
        row["valley_k5"] = [r.get("valley_k5") for r in rr]
        row["fit_fail"] = sum(1 for r in rr if r.get("fit_fail"))
    if ok:
        vt = [r["valley_t"] for r in ok if r.get("valley") and r.get("valley_t") is not None]
        kmax = int(P["vfnull_kmax"])
        row.update({
            "frac_valley": sum(1 for r in ok if r["valley"]) / len(ok),
            "d_pct_5_50_80_95": _pct([r["d"] for r in ok], ERR_PCT_D),
            "d_pct_5_50_80_95_valley_only": _pct([r["d"] for r in ok if r["valley"]], ERR_PCT_D),
            "k_chosen": {str(K): sum(1 for r in ok if r.get("k") == K) for K in range(1, kmax + 1)},
            "i_used_by_k": {str(K): sum(1 for r in ok if r.get(f"i_used_k{K}")) for K in range(1, kmax + 1)},
            "i_used_kmm": sum(1 for r in ok if r.get("i_used_kmm") == 1),
            "nonmonotone": sum(1 for r in ok if (r.get("nonmonotone") or 0) > 0),
            "median_valley_t_mocks": float(np.median(vt)) if vt else None,
            "mean_pass_rate": (float(np.mean([r["pass_rate"] for r in ok]))
                               if all(r.get("pass_rate") is not None for r in ok) else None)})
    tt = times.get(s["k"], [])
    row["mean_s_per_mock"] = float(np.mean(tt)) if tt else None
    return row


def vfnull_evaluate(P, sets, results, times, data):
    """README 2.14 readings and reported items (pure). data[(F, variant)]: d and valley (R1-KFREE's data fit at F),
    power {mech: (d list, valley list)} (R1-KFREE's power sets), power_model_invalid, T_data {null: T or None},
    null_ok {null: bool}; data["null_ok_g"][(variant, null)]: the part-B latents at g exist."""
    nmock, nboot = int(P["vfnull_n_mock"]), int(P["vfnull_n_boot"])
    alpha, maxf, cap = float(P["vfnull_alpha"]), int(P["vfnull_max_fail"]), float(P["d_cap"])
    mechs = list(P["mechs"])
    per_set = [_vf_set_row(P, s, results.get(s["k"], []), times) for s in sets]
    skipped = set(data.get("skipped", []))
    for row in per_set:
        row["skipped"] = row["k"] in skipped
    ps = {r["k"]: r for r in per_set}
    nulls = [str(n) for n, _ in P["vfnull_nulls"]]
    cells = {}
    for F in [float(x) for x in P["vfnull_f"]]:
        for v in P["vfnull_variants"]:
            dd = data[(F, v)]
            sA = [s for s in sets if s["part"] == "A" and s["F"] == F and s["variant"] == v]
            sB = [s for s in sets if s["part"] == "B" and s["F"] == F and s["variant"] == v]
            sC = [s for s in sets if s["part"] == "boot" and s["F"] == F and s["variant"] == v]
            cell = {"data_d": dd["d"], "data_valley": dd["valley"], "T_data": dd["T_data"]}
            # ---- reading 1: d* and the bin reading (all part-A sets of the (F, variant) together)
            all_ok = all(dd["null_ok"].get(n) for n in nulls)
            stA = VF_CFIT if not all_ok else vf_status([results.get(s["k"], []) for s in sA], nmock)
            dstar = None
            if stA is not None:
                r1 = stA
            else:
                q = {f"{s['null']}_{s['mech']}": vf_q([r["d"] for r in results[s["k"]] if r["valley"]], 3, cap)
                     for s in sA}
                dstar = min([cap] + list(q.values()))
                fpr = {f"{s['null']}_{s['mech']}": float(np.mean([bool(r["valley"] and r["d"] < dstar)
                                                                  for r in results[s["k"]]])) for s in sA}
                power = {m: float(np.mean([bool(vl) and d_ < dstar for d_, vl in zip(*dd["power"][m])])) for m in mechs}
                resolvable = bool(all(x >= float(P["power_needed"]) for x in power.values())
                                  and not dd["power_model_invalid"])
                disjoint = bool(dd["valley"] and dd["d"] < dstar)
                r1 = KFREE_CANNOT if not resolvable else (KFREE_DISJOINT if disjoint else KFREE_NOT)
                cell.update({"q": q, "d_star": dstar, "applied": (min(q, key=q.get) if dstar < cap else "cap"),
                             "fpr_at_d_star": fpr, "power_at_d_star": power, "resolvable": resolvable,
                             "almost_disjoint": disjoint})
                for s in sA:
                    ps[s["k"]]["q_s"] = q[f"{s['null']}_{s['mech']}"]
            cell["reading_bin"] = r1
            # ---- reading 2: likelihood ratio per null (part A)
            lrt = {}
            for n in nulls:
                strs = VF_READ_DIP if n == "nodip" else VF_READ_CAP
                ss = [s for s in sA if s["null"] == n]
                if not all_ok or dd["T_data"].get(n) is None:
                    lrt[n] = {"reading": VF_CFIT}
                elif stA is not None:
                    lrt[n] = {"reading": stA}
                elif any(ps[s["k"]]["c_fail"] > maxf for s in ss):
                    lrt[n] = {"reading": VF_CFIT, "c_fail": {s["mech"]: ps[s["k"]]["c_fail"] for s in ss}}
                else:
                    pm = {s["mech"]: vf_p(dd["T_data"][n], [r.get("T") for r in results[s["k"]]]) for s in ss}
                    p = max(pm.values())
                    lrt[n] = {"p_by_mech": pm, "p": p, "reading": strs[0] if p < alpha else strs[1]}
            cell["lrt"] = lrt
            # ---- reading 3: over-deconvolution per null (part B)
            od = {}
            for s in sB:
                n = s["null"]
                rows = results.get(s["k"], [])
                if not data["null_ok_g"].get((v, n)):     # README 2.14: part B needs only the null at g
                    od[n] = {"reading": VF_CFIT, "reading_p": VF_CFIT}
                    continue
                st = vf_status([rows], nmock)
                if st is not None:
                    od[n] = {"reading": st, "reading_p": st}
                    continue
                nreach = sum(1 for r in rows if r["valley"] and r["d"] <= dd["d"])
                e = {"n_reach": nreach, "reading": VF_OD[0] if nreach >= 3 else VF_OD[1]}
                if ps[s["k"]]["c_fail"] > maxf or dd["T_data"].get(n) is None:
                    e.update({"p_OD": None, "reading_p": VF_CFIT})
                else:
                    pod = vf_p(dd["T_data"][n], [r.get("T") for r in rows])
                    e.update({"p_OD": pod, "reading_p": VF_OD_P[0] if pod >= alpha else VF_OD_P[1]})
                od[n] = e
            cell["over_deconvolution"] = od
            # ---- reading 4: bootstrap
            reps = [r for s in sC for r in results.get(s["k"], [])]
            if len(reps) < nboot:
                raise RuntimeError(f"R1-VFNULL bootstrap {v} F={F} has {len(reps)} of {nboot} replicates")
            failed = [bool(r.get("fit_fail")) or selaux.nonfinite({fld: r.get(fld) for fld in USED_FIELDS}) for r in reps]
            data_st = lambda thr: bool(dd["valley"] and dd["d"] < thr)
            rep_st = lambda r, thr: bool(r.get("valley") and r.get("d") is not None and r["d"] < thr)
            boot = {"n": len(reps), "n_failed": int(sum(failed))}
            okr = [r for r, f_ in zip(reps, failed) if not f_]
            if okr:
                d5 = [r for r in okr if r.get("d_k5") is not None]
                boot.update({"d_pct_16_50_84": _pct([r["d"] for r in okr], [16, 50, 84]),
                             "d_k5_pct_16_50_84": _pct([r["d_k5"] for r in d5], [16, 50, 84]) if d5 else None,
                             "frac_valley_d_lt_cap": float(np.mean([rep_st(r, cap) for r in okr])),
                             "frac_valley_d_k5_lt_cap": (float(np.mean([bool(r.get("valley_k5")) and r["d_k5"] < cap
                                                                        for r in d5])) if d5 else None),
                             "k_chosen": {str(K): sum(1 for r in okr if r.get("k") == K)
                                          for K in range(1, int(P["vfnull_kmax"]) + 1)}})
            boot["agree_at_cap"], boot["reading_at_cap"] = selaux.errmm_reading_b(
                [rep_st(r, cap) for r in reps], failed, data_st(cap), nboot, maxf, float(P["vfnull_stable"]))
            if dstar is None:
                boot["reading"] = VF_NO_DSTAR
            else:
                boot["agree_at_d_star"], boot["reading"] = selaux.errmm_reading_b(
                    [rep_st(r, dstar) for r in reps], failed, data_st(dstar), nboot, maxf, float(P["vfnull_stable"]))
            cell["bootstrap"] = boot
            cell["summary"] = vf_summary(r1, lrt["cap"]["reading"], boot["reading"], lrt["nodip"]["reading"])
            cells[(F, v)] = cell
    variants = {}
    for v in P["vfnull_variants"]:
        per_f = {selaux.ffmt(F): cells[(F, v)] for F in [float(x) for x in P["vfnull_f"]]}
        variants[v] = {"per_f": per_f, "label": "; ".join(f"at f = {fk}: {c['summary']}" for fk, c in per_f.items())}
    out = {"variants": variants, "per_set": per_set, "labels": {v: variants[v]["label"] for v in variants}}
    out["label"] = variants[P["vfnull_variants"][0]]["label"]
    if not vfnull_registered(P):                    # README 2.14: an exploration gives no reading
        out["computed_labels_not_used"] = out["labels"]
        out["label"] = VF_EXPLORATION
        out["labels"] = {v: VF_EXPLORATION for v in variants}
        for v in variants:
            for c in variants[v]["per_f"].values():
                c["computed_summary_not_used"] = c.pop("summary")
                c["summary"] = VF_EXPLORATION
            variants[v]["label"] = VF_EXPLORATION
    return out


def _vf_public(fit):
    """A constrained fit for the record (theta as a list, with its components)."""
    if fit is None:
        return None
    x = dict(fit)
    x["theta"] = [float(t) for t in fit["theta"]]
    mu, s, w = m0.mix_unpack(np.asarray(fit["theta"], float), fit["K"])
    x["components"] = [{"mu": float(a), "sigma": float(b_), "weight": float(c)} for a, b_, c in zip(mu, s, w)]
    return x


def vfnull_check_a(C, P, rk, models, b):
    """README 2.14 check (a) on R1-KFREE's record: status, params, the K = 1-6 data fits re-evaluated on the models at
    each f (BIC within 1e-6, K, d by 2.1's rule within 1e-9), the power sets at each F (50 mocks per mechanism).
    models: (f, variant) -> (model, star count). Returns (mismatches, nll per (f, variant) and K, power sets)."""
    bad, nll_u, power = [], {}, {}
    if rk.get("status") != "evaluated":
        bad.append(f"r1_kfree.status={rk.get('status')!r}")
    if not vfnull_params_ok(P, rk.get("params", {})):
        bad.append("r1_kfree.params")
    if bad:
        return bad, nll_u, power
    bins = list(rk.get("bins", []))
    ib = bins.index(b) if b in bins else None
    kmax = int(P["vfnull_kmax"])
    for (f, v), (model, nsel) in models.items():
        tag = f"{v}@f={selaux.ffmt(f)}"
        try:
            x = rk["data_fits"][selaux.ffmt(f)][v][ib]
        except (KeyError, TypeError, IndexError):
            bad.append(f"{tag}.missing")
            continue
        if int(x["n"]) != int(nsel):
            bad.append(f"{tag}.n")
        th = {int(K): np.asarray(t, float) for K, t in x["fits"].items()}
        if sorted(th) != list(range(1, kmax + 1)):
            bad.append(f"{tag}.fits.keys")
            continue
        nl = {K: float(model.mix_negll(t, K)[0]) for K, t in th.items()}
        nll_u[(f, v)] = nl
        bics = {K: float(m0.bic(nl[K], 3 * K - 1, model.cells.nstar)) for K in nl}
        if any(abs(bics[K] - float(x["bic"].get(str(K), np.nan))) > 1e-6 or not np.isfinite(bics[K]) for K in bics):
            bad.append(f"{tag}.bic")
        kb = min(bics, key=lambda k: (bics[k], k))
        if kb != int(x["k"]):
            bad.append(f"{tag}.k")
            continue
        if kb == kmax and x.get("k5") is None:
            bad.append(f"{tag}.k7.missing")
            continue
        vv = vf_rule_d(C, th[kb], kb, x.get("k5"))
        if not abs(float(vv["d"]) - float(x["d"])) <= 1e-9:
            bad.append(f"{tag}.d")
    for F in [float(z) for z in P["vfnull_f"]]:
        for v in P["vfnull_variants"]:
            for mech in P["mechs"]:
                rows = [r for r in rk.get("per_set", []) if r.get("kind") == "power" and float(r.get("f", -1)) == F
                        and r.get("variant") == v and r.get("mech") == mech and int(r.get("bin", -1)) == b]
                if len(rows) != 1 or len(rows[0]["d"]) != 50 or any(d_ is None for d_ in rows[0]["d"]):
                    bad.append(f"power.{v}@f={selaux.ffmt(F)}.{mech}")
                    continue
                power.setdefault((F, v), {})[mech] = (list(rows[0]["d"]), list(rows[0]["valley"]))
            dec = ((((rk.get("variants") or {}).get(v, {}).get("per_f") or {}).get(selaux.ffmt(F)) or {}).get("bins")
                   or [{}])
            pmi = dec[0].get("power_model_invalid")
            if not isinstance(pmi, bool):                # README 2.14 (gate 1): no silent default
                bad.append(f"power_model_invalid.{v}@f={selaux.ffmt(F)}")
            else:
                power.setdefault((F, v), {})["_invalid"] = pmi
    return bad, nll_u, power


def main_vfnull(ctx, P, store_root=None, recorded=None, data=None):
    """R1-VFNULL (README 2.14, T-093). Writes r1_vfnull.json; r1_kfree.json is read, never written. recorded (tests):
    {"r1_kfree": dict} in place of the file; data (tests): the catalogue frame in place of the download."""
    import hashlib
    t_start = time.time()
    if hasattr(ctx, "record_suffix"):
        ctx.record_suffix = "_vfnull"            # provenance_vfnull.json, run_info_vfnull.json
    P2 = dict(P, kmax=int(P["vfnull_kmax"]))    # README 2.13's K rule (K = 1-6, K = 7 mode matching)
    C = Ctx(P2)
    df = data if data is not None else load(ctx, P)
    Fl = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh = df["feh"].to_numpy()
    if data is None:
        assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_all = E_all / A_all
    Fl = dict(Fl, s15=Fl["s15"] & (A_all > 0))   # as R1-ERRCAL and R1-KFREE
    if recorded is not None:
        rk, h_in = recorded["r1_kfree"], None
    else:
        rk = json.loads((HERE / "results" / "r1_kfree.json").read_text(encoding="utf-8"))
        h_in = _sha256(HERE / "results" / "r1_kfree.json")
    b = int(P["vfnull_bin"])
    Fs = [float(x) for x in P["vfnull_f"]]
    g = float(P["vfnull_g"])
    fs_all = sorted(set(Fs) | {g})
    vs = list(P["vfnull_variants"])
    nulls = [(str(n), float(c)) for n, c in P["vfnull_nulls"]]
    nmock = int(P["vfnull_n_mock"])
    nstart, seed = int(P["selfit_nstart"]), int(P["seed"])
    out = {"status": None, "post_hoc": True, "registered": vfnull_registered(P), "inputs_sha256": {"r1_kfree": h_in},
           "threads": {**{k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")},
                       "cpu_count": os.cpu_count()}}
    lo, hi = P["r1_bins"][b]
    mask = Fl["valid"] & (feh >= lo) & (feh < hi)
    tab = _pass_table(P, A_all[mask], rel_all[mask], None, 1)
    coef = m0.pass_coefs(tab)
    pools = _pools(tab, rel_all[mask])
    parent = (A_all[mask], E_all[mask])
    models = {}
    for f in fs_all:
        for v in vs:
            m = (Fl["s15"] if v != "Full" else Fl["valid"]) & (feh >= lo) & (feh < hi)
            models[(f, v)] = (onedim(C, A_all[m], E_all[m], v != "Full", f=f, sel=R1_SEL_MODE[v],
                                     ptab=coef if v == "S15E" else None), int(m.sum()))
    # ---- check (a), before any constrained fit
    bad, nll_u, power = vfnull_check_a(C, P, rk, models, b)
    out["checks"] = {"reproduction_mismatches": bad}
    if bad:
        out["status"] = "not evaluable (reproduction)"
        out["label"] = out["status"]
        out["labels"] = {v: out["status"] for v in vs}
        out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
        ctx.save("r1_vfnull", out)
        return {"R1-VFNULL": out["label"], "status": out["status"]}
    ib = list(rk["bins"]).index(b)
    recfit = {(f, v): rk["data_fits"][selaux.ffmt(f)][v][ib] for f in fs_all for v in vs}
    # ---- the data's constrained fits (null latents) at g and at each F
    cfits, nullat, dfits_out = {}, {}, {}
    for f in fs_all:
        for v in vs:
            x = recfit[(f, v)]
            model = models[(f, v)][0]
            th_rec = {int(K): np.asarray(t, float) for K, t in x["fits"].items()}
            peaks_data = [float(t) for t in (x.get("peaks") or [])]
            nu = min(nll_u[(f, v)].values())
            for ic, (nm, c) in enumerate(nulls):
                t0 = time.time()
                fits = vf_data_fits(C, model, th_rec, c, vfnull_data_rngs(seed, P, f, v, ic + 1))
                cfits[(f, v, nm)] = fits
                ch = vf_null_choice(fits, model.cells.nstar)
                ok = any(fits.get(int(K)) is not None for K in P["vfnull_k_lrt"])
                rec = {"f": f, "variant": v, "null": nm, "c": c, "seconds": round(time.time() - t0, 1),
                       "fits": {str(K): _vf_public(fx) for K, fx in fits.items()},
                       "null_ok": bool(ok and ch is not None), "nll_u_kfree": nu}
                if rec["null_ok"]:
                    Kn, bics = ch
                    fx = fits[Kn]
                    nullat[(f, v, nm)] = (Kn, np.asarray(fx["theta"], float))
                    keepf = {}
                    for ref, nmf in ((2.7, "young_2p7"), (10.5, "old_10p5")):
                        if peaks_data:
                            t_ref = min(peaks_data, key=lambda t: abs(t - ref))
                            keepf[nmf] = {"data_peak": t_ref,
                                          "kept": bool(any(abs(t - t_ref) <= P["mode_match"] for t in fx["peaks"]))}
                    ncs = [fits[int(K)]["nll"] for K in P["vfnull_k_lrt"] if fits.get(int(K)) is not None]
                    # README 2.14 (gate 2): T40's unconstrained side also polished from the K = 5, 6 constrained fits
                    pol = [vf_polish(model, int(K), fits[int(K)]["theta"]) for K in P["vfnull_k_lrt"]
                           if fits.get(int(K)) is not None]
                    nu_p = float(min([nu] + [z for z in pol if np.isfinite(z)]))
                    rec["nll_u_polished"] = nu_p
                    kk = int(x["k"])          # README 2.14 (gate 1): the null latent against R1-KFREE's data fit at f
                    same = bool(Kn == kk)
                    rec["vs_kfree"] = {"kfree_K": kk, "same_K": same, "dnll": float(fx["nll"] - nll_u[(f, v)][kk]),
                                       "max_abs_dtheta": (float(np.max(np.abs(np.asarray(fx["theta"], float)
                                                                              - th_rec[kk]))) if same else None)}
                    rec.update({"binding_t": fx["t_min_ratio"], "d_rule_minus_D": float(fx["d_rule"] - fx["D"])})
                    rec.update({"null_K": int(Kn), "null_at_cap": bool(Kn == int(P["vfnull_kmax"])),
                                "bic": {str(K): x_ for K, x_ in bics.items()}, "null": _vf_public(fx),
                                "features": keepf, "T40": float(min(ncs) - min(nu_p, min(ncs)))})
                dfits_out[f"{selaux.ffmt(f)}_{v}_{nm}"] = rec
                ctx.log(f"R1-VFNULL data constrained fits f={f} {v} {nm}: null_ok={rec['null_ok']} ({rec['seconds']} s)")
    null_ok_g = {(v, nm): (g, v, nm) in nullat for v in vs for nm, _ in nulls}
    starts_kf = {(f, v): errmm_starts(recfit[(f, v)], int(P["vfnull_kmax"])) for f in fs_all for v in vs}
    cstart = {key: {int(K): (fx["theta"] if fx is not None else None) for K, fx in fits.items()}
              for key, fits in cfits.items()}
    # ---- the data's T by the mock procedure, per (F, variant, null)
    tdata, tdata_rec = {}, {}
    for F in Fs:
        for v in vs:
            for ic, (nm, c) in enumerate(nulls):
                tk = f"{selaux.ffmt(F)}_{v}_{nm}"
                if (F, v, nm) not in nullat:
                    tdata[(F, v, nm)] = None
                    tdata_rec[tk] = {"T": None, "status": VF_CFIT}
                    continue
                ro, ri = vfnull_data_rngs(seed, P, F, v, ic + 1, mock_procedure=True)
                res = errmm_boot_fit(C, {"variant": v, "_starts": starts_kf[(F, v)]}, parent[0], parent[1], v, (ro, ri),
                                     nstart, F, keep_fits=True)
                if res.get("fit_fail"):
                    tdata[(F, v, nm)] = None
                    tdata_rec[tk] = {"T": None, "status": "fit error"}
                    continue
                fits_u, model = res.pop("_fits"), res.pop("_model")
                cr = vf_mock_constrained(C, model, fits_u, cstart[(F, v, nm)], c, ro)
                tdata[(F, v, nm)] = cr["T"]
                tdata_rec[tk] = {**{k: res.get(k) for k in ("d", "valley", "k", "valley_t", "n")}, **cr}
                t40 = dfits_out[f"{selaux.ffmt(F)}_{v}_{nm}"].get("T40")
                tdata_rec[tk]["T_minus_T40"] = (float(cr["T"] - t40) if cr["T"] is not None and t40 is not None
                                                else None)       # README 2.14 (gate 1): an optimisation diagnostic
                ctx.log(f"R1-VFNULL data T at F={F} {v} {nm}: computed")
    out["data_fits"] = dfits_out
    out["data_T"] = tdata_rec
    # ---- parts A, B and the bootstrap, checkpointed per mock
    sets = vfnull_sets(P)
    base = _sel_key(P, df)
    key = hashlib.sha256((base + json.dumps({"r1_kfree": h_in}, sort_keys=True)).encode()).hexdigest()[:24]
    root = _store_root(ctx, store_root, "s010_vfnull_mocks")
    store = selaux.MockStore(root, key, name="R1-VFNULL", rule="README 2.14")
    ctx.log(f"R1-VFNULL checkpoints: {store.dir} ({'resumed with consent' if store.resumed else 'new or continued'})")
    side = Path(store.dir) / "vfnull_data_fits.json"     # README 2.14 (as 2.8 amendment 11)
    fixed = {"data_fits": {k: {kk: vv for kk, vv in r.items() if kk != "seconds"} for k, r in dfits_out.items()},
             "data_T": tdata_rec}
    cur = json.dumps(fixed, sort_keys=True, default=float)
    if side.exists():
        if side.read_text(encoding="utf-8") != cur:
            store.release()
            raise RuntimeError("R1-VFNULL refused: the data fits differ from the first session's (the same thread "
                               "settings are required in every session, README 2.14)")
    else:
        side.write_text(cur, encoding="utf-8")
    nsel = {v: models[(Fs[0], v)][1] for v in vs}

    def run_one(s, rngs):
        v, F = s["variant"], s["F"]
        D = {"variant": v, "_n": nsel[v], "_starts": starts_kf[(F, v)]}
        if s["part"] == "boot":
            rs, ro, ri, r = rngs
            idx = errmm_resample(len(parent[0]), r, int(P["vfnull_n_boot"]), rs)
            res = errmm_boot_fit(C, D, parent[0][idx], parent[1][idx], v, (ro, ri), nstart, F, keep_fits=True)
            if res.get("fit_fail"):
                return dict(res, r=r)
            fits_u = res.pop("_fits")
            res.pop("_model")
            v5 = m0.valley(C.grid, m0.mix_cells(C.grid, np.asarray(fits_u[5][0], float), 5), lo=P["valley_lo"],
                           hi=P["valley_hi"], side_mass=P["side_mass"], prom=P["prom"])
            res.update({"r": r, "d_k5": float(v5["d"]), "valley_k5": bool(v5["valley"]),
                        "valley_t_k5": (float(v5["t"]) if v5["t"] is not None else None)})
            return res
        rng0, rng1 = rngs
        lat = nullat.get((s["draw"], v, s["null"]))
        if lat is None:                           # such sets are skipped up front (README 2.14, gate 1)
            raise RuntimeError(f"R1-VFNULL set k={s['k']} has no null latent but was not skipped")
        Kn, thn = lat
        try:
            cat, par = floor2_catalogue(C, nsel[v], v, floor2_mixture_sampler(thn, Kn, rng0, P["tmax"]), s["mech"],
                                        rng0, pools, s["draw"])
        except RuntimeError:
            return {"gen_fail": True, "d": None, "valley": None, "k": None, "pass_rate": None}
        try:
            res = selfit_fits(C, D, cat, par, (rng0, rng1), nstart, f=F, keep_fits=True)
        except RuntimeError as exc:               # README 2.13 / 2.14: a fit error cuts like a generator failure
            return {"gen_fail": True, "fit_fail": True, "fit_error": str(exc)[:200], "d": None, "valley": None,
                    "k": None, "pass_rate": None}
        fits_u, model = res.pop("_fits"), res.pop("_model")
        cr = vf_mock_constrained(C, model, fits_u, cstart[(F, v, s["null"])], s["c"], rng0)
        res.update({"gen_fail": False, **cr})
        return res

    bysk = {s["k"]: s for s in sets}

    def make_rng(k, j):
        return vfnull_rngs(seed, P, bysk[k], j)
    skipped = vfnull_skipped(sets, nullat, nulls, g)
    run_sets = [s for s in sets if s["k"] not in skipped]
    if skipped:
        ctx.log(f"R1-VFNULL sets skipped (no constrained null latent): {sorted(skipped)}")
    try:
        results, state, proj_log = selaux.run_mock_sets(run_sets, nmock, store, run_one, make_rng, P["vfnull_stop_h"],
                                                        ctx.log, cut=vfnull_cut, name="R1-VFNULL", rule="README 2.14")
        mock_info = {"n_sets": len(sets), "projections": proj_log, "elapsed_h_total": store.elapsed_s() / 3600,
                     "resumed": store.resumed, "resumes": store.resumes(),
                     "stop_limit_h": store.limit_h if store.limit_h is not None else P["vfnull_stop_h"],
                     "memory_peak_mb": selaux.peak_memory_mb()}
    finally:
        store.release()
    edata = {"null_ok_g": null_ok_g, "skipped": sorted(skipped)}
    for F in Fs:
        for v in vs:
            x = recfit[(F, v)]
            pw = dict(power[(F, v)])
            pmi = pw.pop("_invalid")
            edata[(F, v)] = {"d": float(x["d"]), "valley": bool(x["valley"]), "power": pw,
                             "power_model_invalid": pmi,
                             "T_data": {nm: tdata.get((F, v, nm)) for nm, _ in nulls},
                             "null_ok": {nm: (F, v, nm) in nullat for nm, _ in nulls}}
    ev = vfnull_evaluate(P2, sets, results, {k: st["times"] for k, st in state.items()}, edata)
    out.update(ev)
    out["status"] = "evaluated" if vfnull_registered(P) else "exploration (no reading)"
    out["mocks"] = mock_info
    out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
    ctx.save("r1_vfnull", out)
    return {"R1-VFNULL": out["label"], "labels": out["labels"], "status": out["status"]}


# =============================================================================================
# R1-VFSCAN (README 2.15, T-097, post hoc): injection-recovery scan across the almost-disjoint boundary
# =============================================================================================
VFSCAN_REGISTERED = {
    "vfscan_f": [2.4, 2.81], "vfscan_variants": ["S15E", "S15N"], "vfscan_bin": 1,
    "vfscan_levels": [0.10, 0.15, 0.20, 0.255, 0.35, 0.50], "vfscan_k_latent": 5, "vfscan_tol": 0.005,
    "vfscan_cap_level": 0.255, "vfscan_low_levels": [0.10, 0.15, 0.20], "vfscan_n_mock": 50, "vfscan_n_ext": 4,
    "vfscan_seed_tags": [96, 196, 97, 197, 98], "vfscan_alpha": 0.05, "vfscan_power": 0.80, "vfscan_max_fail": 5}
VS_EXPLORATION = "no reading (exploration: vfscan_* differ from the registered values)"
VS_LATENT = "not evaluable (latent)"
VS_EXCLUDED = "D ≤ 0.20 excluded"
VS_NOT_EXCLUDED = "D ≤ 0.20 not excluded"
VS_SHALLOW = "excluded (the data's dip is too shallow)"
VS_DEEP = "excluded (the data's dip is too deep)"
VS_CONSISTENT = "consistent"
VS_LACKS = "the calibrated rule lacks power at D = 0.10"


def vfscan_registered(P):
    """README 2.15: True if every vfscan_* value (except the stop limit) equals the registered one."""
    return all(json.dumps(P.get(k), default=float) == json.dumps(v, default=float) for k, v in VFSCAN_REGISTERED.items())


def vfscan_params_ok(P, rec_params):
    """README 2.15 check (a): r1_vfnull.json's params equal the current PARAMS except parts and the vfscan_* keys."""
    keep = lambda d: {k: v for k, v in d.items() if k != "parts" and not k.startswith("vfscan_")}
    return json.dumps(keep(json.loads(json.dumps(P, default=float))), sort_keys=True) == \
        json.dumps(keep(rec_params), sort_keys=True)


def vs_upper_penalty(p, W, target):
    """README 2.15 upper penalty max(0, D - target)^2 on the dip ratio D = min over the window cells of p_j / M_j, and its
    gradient in p (through the minimising cell j and the argmax that sets M_j)."""
    p = np.asarray(p, float)
    L, aL, R, aR = _vf_running(p)
    useL = L <= R
    Mraw = np.where(useL, L, R)
    M = np.maximum(Mraw, VF_M_FLOOR)
    aM = np.where(useL, aL, aR)
    rat = p[W] / M[W]
    i = int(np.argmin(rat))
    D = float(rat[i])
    grad = np.zeros_like(p)
    if D <= target:
        return 0.0, grad
    j = int(W[i])
    r = D - target
    grad[j] += 2.0 * r / M[j]
    if Mraw[j] > VF_M_FLOOR:
        grad[int(aM[j])] -= 2.0 * r * D / M[j]
    return float(r * r), grad


def vs_objective(theta, model, K, W, D0, lam):
    """README 2.15 two-sided penalised NLL (2.14's lower penalty with target D0 plus the upper penalty) and gradient."""
    p, J = m0.mix_cells(model.grid, theta, K, grad=True)
    ll, g = model.ll_p(p, grad=True)
    pl, gl = vf_penalty(p, W, D0)
    pu, gu = vs_upper_penalty(p, W, D0)
    return -ll + lam * (pl + pu), -(J @ g) + lam * (J @ (gl + gu))


def vs_level_fit(C, model, K, starts, D0):
    """README 2.15 level fit at K: per start the penalty stages vfnull_lambdas in turn (L-BFGS-B, each from the previous
    stage's solution); accepted if |D - D0| <= vfscan_tol; the lowest unpenalised NLL wins, ties within 0.01 to the
    earlier start. Returns a dict, or None."""
    from scipy.optimize import minimize
    P = C.P
    W = vf_window(C.grid, P)
    bounds = m0.mixture_param_bounds(K, model.sigma_floor)
    lo, hi = np.array([b_[0] for b_ in bounds]), np.array([b_[1] for b_ in bounds])
    tol = float(P["vfscan_tol"])
    best, n_acc = None, 0
    for i, th0 in enumerate(starts):
        th = np.clip(np.asarray(th0, float), lo, hi)
        ok = True
        for lam in P["vfnull_lambdas"]:
            r = minimize(vs_objective, th, args=(model, K, W, float(D0), float(lam)), jac=True, method="L-BFGS-B",
                         bounds=bounds)
            if not np.isfinite(r.fun):
                ok = False
                break
            th = np.asarray(r.x, float)
        if not ok:
            continue
        p = m0.mix_cells(C.grid, th, K)
        D, tD = vf_dip(C.grid, p, W)
        if not abs(D - float(D0)) <= tol:
            continue
        nll = float(model.mix_negll(th, K)[0])
        if not np.isfinite(nll):
            continue
        n_acc += 1
        if best is None or nll < best["nll"] - 0.01:
            v = m0.valley(C.grid, p, lo=P["valley_lo"], hi=P["valley_hi"], side_mass=P["side_mass"], prom=P["prom"])
            best = {"K": int(K), "D0": float(D0), "theta": th, "nll": nll, "D": D, "t_min_ratio": tD,
                    "d_rule": float(v["d"]), "valley_rule": bool(v["valley"]), "peaks": [float(t) for t in v["peaks"]],
                    "start": int(i)}
    if best is not None:
        best.update({"n_accepted": n_acc, "n_starts": len(starts)})
    return best


def vs_extended(C, model, fits_u, std, c, rng):
    """README 2.15 extended round, identical for the data and the mocks. std: vf_mock_constrained(..., keep=True). For
    K in vfnull_k_lrt, constrained fits from the round-1 solution at K (or the catalogue's own unconstrained fit at K)
    and vfscan_n_ext perturbations; NLL_c(K) the lower of the two rounds; the polish of each accepted solution of this
    round joins NLL_u*. T_ext = min_K NLL_c - min(NLL_u*, that) (None: no K accepted in either round)."""
    P = C.P
    ks = [int(k) for k in P["vfnull_k_lrt"]]
    nllc, pol = {}, []
    for K in ks:
        base = std["_theta_c"].get(K)
        base = np.asarray(base if base is not None else fits_u[K][0], float)
        r = vf_fit(C, model, K, m0.perturb(base, int(P["vfscan_n_ext"]), rng), c)
        cand = [x for x in (std.get(f"nll_c{K}"), r["nll"] if r is not None else None) if x is not None]
        nllc[K] = min(cand) if cand else None
        if r is not None:
            z = vf_polish(model, K, r["theta"])
            if np.isfinite(z):
                pol.append(z)
    nll_u = float(min([std["nll_u"]] + pol))
    acc = [x for x in nllc.values() if x is not None]
    out = {"nll_u_ext": nll_u, **{f"nll_c{K}_ext": nllc[K] for K in ks}}
    if not acc:
        out.update({"T_ext": None, "c_fail_ext": True})
        return out
    b = min(acc)
    out.update({"T_ext": float(b - min(nll_u, b)), "c_fail_ext": False})
    return out


def vfscan_sets(P):
    """README 2.15 sets, numbered k in the loop nest F > variant > level > mechanism."""
    sets = []
    for F in [float(x) for x in P["vfscan_f"]]:
        for v in P["vfscan_variants"]:
            for il, lev in enumerate(P["vfscan_levels"]):
                for mech in P["mechs"]:
                    sets.append({"k": len(sets), "F": F, "variant": v, "level": float(lev), "i_lev": il + 1,
                                 "mech": mech, "group": f"{v}@F={F}"})
    return sets


def vfscan_rngs(seed, P, s, j):
    """README 2.15 streams of mock j of set k: default_rng([seed, 97, k, j]) (catalogue, fit (o) perturbations, then the
    constrained perturbations), [seed, 197, k, j] (fit (i)), [seed, 96, k, j] (the extended round)."""
    t96, _, t97, t197, _ = [int(x) for x in P["vfscan_seed_tags"]]
    k = int(s["k"])
    return (selaux.mock_rng(seed, t97, k, j), np.random.default_rng([int(seed), t197, k, int(j)]),
            np.random.default_rng([int(seed), t96, k, int(j)]))


def vfscan_latent_rng(seed, P, F, variant, i_lev):
    """README 2.15: the level fit's data-independent starts, default_rng([seed, 98, b, code_v, round(100 F), i_lev])."""
    t98 = int(P["vfscan_seed_tags"][4])
    return np.random.default_rng([int(seed), t98, int(P["vfscan_bin"]), selaux.R1_CODES[variant],
                                  int(round(100 * float(F))), int(i_lev)])


def vfscan_data_ext_rng(seed, P, F, variant):
    """README 2.15: the data's extended round, default_rng([seed, 196, b, code_v, round(100 F)])."""
    t196 = int(P["vfscan_seed_tags"][1])
    return np.random.default_rng([int(seed), t196, int(P["vfscan_bin"]), selaux.R1_CODES[variant],
                                  int(round(100 * float(F)))])


def vfscan_cut(s, res):
    """README 2.15: a generator failure or fit error stops that set only."""
    if not res.get("gen_fail"):
        return None
    k0 = s["k"]
    return lambda s2: s2["k"] == k0


def vs_p_level(d_data, rows):
    """README 2.15 reading 2 for one mechanism: (p_shallow, p_deep) over the set's mocks."""
    n = len(rows)
    sh = sum(1 for r in rows if not r["valley"] or r["d"] >= d_data)
    dp = sum(1 for r in rows if r["valley"] and r["d"] <= d_data)
    return (1 + sh) / (n + 1.0), (1 + dp) / (n + 1.0)


def _vs_set_row(P, s, rr, times):
    row = {k: s.get(k) for k in ("k", "F", "variant", "level", "mech")}
    row.update({"n_run": len(rr), "d": [r.get("d") for r in rr], "valley": [r.get("valley") for r in rr],
                "k_list": [r.get("k") for r in rr]})
    ok = [r for r in rr if not r.get("gen_fail") and not r.get("fit_fail")]
    if s["level"] == float(P["vfscan_cap_level"]):
        row.update({"T_std": [r.get("T") for r in rr], "T_ext": [r.get("T_ext") for r in rr],
                    "c_fail": sum(1 for r in ok if r.get("c_fail")),
                    "c_fail_ext": sum(1 for r in ok if r.get("c_fail_ext")),
                    "polish_improved": sum(1 for r in ok if r.get("polish_improved"))})
        dt = [r["T"] - r["T_ext"] for r in ok if r.get("T") is not None and r.get("T_ext") is not None]
        row["T_std_minus_ext"] = ({"median": float(np.median(dt)), "max": float(np.max(dt)),
                                   "n_gt_0p5": int(sum(1 for x in dt if x > 0.5))} if dt else None)
    if ok:
        vt = [r["valley_t"] for r in ok if r.get("valley") and r.get("valley_t") is not None]
        kmax = int(P["vfnull_kmax"])
        row.update({
            "frac_valley": sum(1 for r in ok if r["valley"]) / len(ok),
            "d_pct_5_16_50_84_95": _pct([r["d"] for r in ok], [5, 16, 50, 84, 95]),
            "d_pct_5_16_50_84_95_valley_only": _pct([r["d"] for r in ok if r["valley"]], [5, 16, 50, 84, 95]),
            "k_chosen": {str(K): sum(1 for r in ok if r.get("k") == K) for K in range(1, kmax + 1)},
            "median_valley_t_mocks": float(np.median(vt)) if vt else None})
    tt = times.get(s["k"], [])
    row["mean_s_per_mock"] = float(np.mean(tt)) if tt else None
    return row


def vfscan_evaluate(P, sets, results, times, data):
    """README 2.15 readings 1-4 (pure). data[(F, variant)]: d and valley (R1-KFREE's data fit at F), d_star (R1-VFNULL's
    d* at (F, variant)), T_std and T_ext (the data's cap T), latent_ok {level: bool}; data["skipped"]: skipped set ks."""
    nmock = int(P["vfscan_n_mock"])
    alpha, maxf = float(P["vfscan_alpha"]), int(P["vfscan_max_fail"])
    mechs = list(P["mechs"])
    lows = [float(x) for x in P["vfscan_low_levels"]]
    capl = float(P["vfscan_cap_level"])
    per_set = [_vs_set_row(P, s, results.get(s["k"], []), times) for s in sets]
    skipped = set(data.get("skipped", []))
    for row in per_set:
        row["skipped"] = row["k"] in skipped
    ps = {r["k"]: r for r in per_set}
    cells = {}
    for F in [float(x) for x in P["vfscan_f"]]:
        for v in P["vfscan_variants"]:
            dd = data[(F, v)]
            cell = {"data_d": dd["d"], "data_valley": dd["valley"], "d_star_vfnull": dd["d_star"],
                    "data_own_D_k5": dd.get("own_D"), "levels": {}}
            st_lev = {}
            for lev in [float(x) for x in P["vfscan_levels"]]:
                ss = [s for s in sets if s["F"] == F and s["variant"] == v and s["level"] == lev]
                if not dd["latent_ok"].get(lev):
                    st_lev[lev] = VS_LATENT
                else:
                    st_lev[lev] = vf_status([results.get(s["k"], []) for s in ss], nmock)
                e = {"status": st_lev[lev], "dnll_vs_kfree_k5": (dd.get("dnll") or {}).get(lev)}
                if st_lev[lev] is None:
                    rows = {s["mech"]: results[s["k"]] for s in ss}
                    pp = {m: vs_p_level(dd["d"], rows[m]) for m in mechs}
                    psh, pdp = max(x[0] for x in pp.values()), max(x[1] for x in pp.values())
                    e.update({"p_shallow_by_mech": {m: pp[m][0] for m in mechs},
                              "p_deep_by_mech": {m: pp[m][1] for m in mechs}, "p_shallow": psh, "p_deep": pdp,
                              "reading": (VS_SHALLOW if psh < alpha / 2 else             # README 2.15 (Codex gate):
                                          (VS_DEEP if pdp < alpha / 2 else VS_CONSISTENT)),  # alpha / 2 per tail
                              "d_median_by_mech": {m: float(np.median([r["d"] for r in rows[m]])) for m in mechs},
                              "d_pct_16_50_84_by_mech": {m: _pct([r["d"] for r in rows[m]], [16, 50, 84])
                                                         for m in mechs}})
                    if lev in lows:
                        pw = {m: float(np.mean([bool(r["valley"]) and r["d"] < dd["d_star"] for r in rows[m]]))
                              for m in mechs}
                        e.update({"power_by_mech": pw, "power": min(pw.values())})
                cell["levels"][f"{lev:g}"] = e
            le = lambda lev: cell["levels"][f"{lev:g}"]
            # ---- reading 1: power of the calibrated rule
            bad = [st_lev[lev] for lev in lows if st_lev[lev] is not None]
            if bad:
                r1 = bad[0]
            else:
                L = None
                for lev in lows:
                    if le(lev)["power"] >= float(P["vfscan_power"]):
                        L = lev
                    else:
                        break
                r1 = VS_LACKS if L is None else f"the calibrated rule detects D ≤ {L:.2f}"
            cell["reading_power"] = r1
            # ---- reading 2: the level test and its summary (the label component)
            cell["consistent_levels"] = [lev for lev in [float(x) for x in P["vfscan_levels"]]
                                         if st_lev[lev] is None and le(lev)["reading"] == VS_CONSISTENT]
            evl = [lev for lev in lows if st_lev[lev] is None]
            if any(le(lev)["reading"] != VS_SHALLOW for lev in evl):
                summ = VS_NOT_EXCLUDED
            elif len(evl) == len(lows):
                summ = VS_EXCLUDED
            else:
                summ = [st_lev[lev] for lev in lows if st_lev[lev] is not None][0]
            cell["summary"] = summ
            # ---- reading 3: the cap likelihood ratio with the extended round
            sc = [s for s in sets if s["F"] == F and s["variant"] == v and s["level"] == capl]
            if st_lev[capl] is not None:
                lr = {"reading": st_lev[capl]}
            elif dd.get("T_ext") is None or any(ps[s["k"]]["c_fail_ext"] > maxf for s in sc):
                lr = {"reading": VF_CFIT, "c_fail_ext": {s["mech"]: ps[s["k"]]["c_fail_ext"] for s in sc}}
            else:
                pm = {s["mech"]: vf_p(dd["T_ext"], [r.get("T_ext") for r in results[s["k"]]]) for s in sc}
                p = max(pm.values())
                lr = {"p_by_mech": pm, "p": p, "reading": VF_READ_CAP[0] if p < alpha else VF_READ_CAP[1]}
                if dd.get("T_std") is not None:
                    pms = {s["mech"]: vf_p(dd["T_std"], [r.get("T") for r in results[s["k"]]]) for s in sc}
                    lr.update({"p_std_by_mech": pms, "p_std": max(pms.values())})
            lr.update({"T_ext_data": dd.get("T_ext"), "T_std_data": dd.get("T_std"),
                       "T_std_minus_ext_data": (float(dd["T_std"] - dd["T_ext"]) if dd.get("T_std") is not None
                                                and dd.get("T_ext") is not None else None)})
            cell["cap_lrt_ext"] = lr
            cells[(F, v)] = cell
    variants = {}
    for v in P["vfscan_variants"]:
        per_f = {selaux.ffmt(F): cells[(F, v)] for F in [float(x) for x in P["vfscan_f"]]}
        variants[v] = {"per_f": per_f, "label": "; ".join(f"at f = {fk}: {c['summary']}" for fk, c in per_f.items())}
    out = {"variants": variants, "per_set": per_set, "labels": {v: variants[v]["label"] for v in variants}}
    out["label"] = variants[P["vfscan_variants"][0]]["label"]
    if not vfscan_registered(P):                    # README 2.15: an exploration gives no reading
        out["computed_labels_not_used"] = out["labels"]
        out["label"] = VS_EXPLORATION
        out["labels"] = {v: VS_EXPLORATION for v in variants}
        for v in variants:
            for c in variants[v]["per_f"].values():
                c["computed_summary_not_used"] = c.pop("summary")
                c["summary"] = VS_EXPLORATION
                c["computed_reading_power_not_used"] = c.pop("reading_power")
                c["reading_power"] = VS_EXPLORATION
                c["computed_consistent_levels_not_used"] = c.pop("consistent_levels")
                for e in c["levels"].values():
                    if "reading" in e:
                        e["computed_reading_not_used"] = e.pop("reading")
                        e["reading"] = VS_EXPLORATION
                if "reading" in c["cap_lrt_ext"]:
                    c["cap_lrt_ext"]["computed_reading_not_used"] = c["cap_lrt_ext"].pop("reading")
                    c["cap_lrt_ext"]["reading"] = VS_EXPLORATION
            variants[v]["label"] = VS_EXPLORATION
    return out


def vfscan_check_vfnull(P, rv):
    """README 2.15 check (a) on r1_vfnull.json's record (status, registered, params); returns mismatches."""
    bad = []
    if rv.get("status") != "evaluated":
        bad.append(f"r1_vfnull.status={rv.get('status')!r}")
    if rv.get("registered") is not True:
        bad.append("r1_vfnull.registered")
    if not vfscan_params_ok(P, rv.get("params", {})):
        bad.append("r1_vfnull.params")
    return bad


def main_vfscan(ctx, P, store_root=None, recorded=None, data=None):
    """R1-VFSCAN (README 2.15, T-097). Writes r1_vfscan.json; r1_vfnull.json and r1_kfree.json are read, never written.
    recorded (tests): {"r1_kfree": dict, "r1_vfnull": dict} in place of the files; data (tests): the catalogue frame."""
    import hashlib
    t_start = time.time()
    if hasattr(ctx, "record_suffix"):
        ctx.record_suffix = "_vfscan"            # provenance_vfscan.json, run_info_vfscan.json
    P2 = dict(P, kmax=int(P["vfnull_kmax"]))    # README 2.13's K rule (K = 1-6, K = 7 mode matching)
    C = Ctx(P2)
    df = data if data is not None else load(ctx, P)
    Fl = flags(df, P)
    A_all, E_all = df["age"].to_numpy(), df["eage"].to_numpy()
    feh = df["feh"].to_numpy()
    if data is None:
        assert len(df) == P["n_rows"], f"row count {len(df)} != {P['n_rows']}"
    with np.errstate(divide="ignore", invalid="ignore"):
        rel_all = E_all / A_all
    Fl = dict(Fl, s15=Fl["s15"] & (A_all > 0))   # as R1-ERRCAL, R1-KFREE and R1-VFNULL
    if recorded is not None:
        rk, rv, h_k, h_v = recorded["r1_kfree"], recorded["r1_vfnull"], None, None
    else:
        rk = json.loads((HERE / "results" / "r1_kfree.json").read_text(encoding="utf-8"))
        rv = json.loads((HERE / "results" / "r1_vfnull.json").read_text(encoding="utf-8"))
        h_k, h_v = _sha256(HERE / "results" / "r1_kfree.json"), _sha256(HERE / "results" / "r1_vfnull.json")
    b = int(P["vfscan_bin"])
    if b != int(P["vfnull_bin"]):
        raise ValueError("README 2.15: vfscan_bin must equal vfnull_bin")
    Fs = [float(x) for x in P["vfscan_f"]]
    vs = list(P["vfscan_variants"])
    levels = [float(x) for x in P["vfscan_levels"]]
    Kl = int(P["vfscan_k_latent"])
    nmock = int(P["vfscan_n_mock"])
    nstart, seed = int(P["selfit_nstart"]), int(P["seed"])
    capc = dict((str(n), float(c)) for n, c in P["vfnull_nulls"])["cap"]
    i_cap = [str(n) for n, _ in P["vfnull_nulls"]].index("cap") + 1
    out = {"status": None, "post_hoc": True, "registered": vfscan_registered(P),
           "inputs_sha256": {"r1_kfree": h_k, "r1_vfnull": h_v},
           "threads": {**{k: os.environ.get(k) for k in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")},
                       "cpu_count": os.cpu_count()}}

    def stop(bad):
        out["checks"] = {"reproduction_mismatches": bad}
        out["status"] = "not evaluable (reproduction)"
        out["label"] = out["status"]
        out["labels"] = {v: out["status"] for v in vs}
        out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
        ctx.save("r1_vfscan", out)
        return {"R1-VFSCAN": out["label"], "status": out["status"]}
    lo, hi = P["r1_bins"][b]
    mask = Fl["valid"] & (feh >= lo) & (feh < hi)
    tab = _pass_table(P, A_all[mask], rel_all[mask], None, 1)
    coef = m0.pass_coefs(tab)
    pools = _pools(tab, rel_all[mask])
    parent = (A_all[mask], E_all[mask])
    models = {}
    for F in Fs:
        for v in vs:
            m = (Fl["s15"] if v != "Full" else Fl["valid"]) & (feh >= lo) & (feh < hi)
            models[(F, v)] = (onedim(C, A_all[m], E_all[m], v != "Full", f=F, sel=R1_SEL_MODE[v],
                                     ptab=coef if v == "S15E" else None), int(m.sum()))
    # ---- check (a), before any level fit: r1_vfnull's record, R1-VFNULL's check (a), the data's cap T
    bad = vfscan_check_vfnull(P, rv)
    if not bad:
        bad += vfnull_check_a(C, P, rk, models, b)[0]
    if bad:
        return stop(bad)
    ib = list(rk["bins"]).index(b)
    recfit = {(F, v): rk["data_fits"][selaux.ffmt(F)][v][ib] for F in Fs for v in vs}
    starts_kf = {(F, v): errmm_starts(recfit[(F, v)], int(P["vfnull_kmax"])) for F in Fs for v in vs}
    cstart, tdata = {}, {}
    for F in Fs:
        for v in vs:
            key = f"{selaux.ffmt(F)}_{v}_cap"
            try:
                fx = rv["data_fits"][key]["fits"]
                cstart[(F, v)] = {int(K): (np.asarray(x["theta"], float) if x is not None else None)
                                  for K, x in fx.items()}
                t_rec = float(rv["data_T"][key]["T"])
                d_star = float(rv["variants"][v]["per_f"][selaux.ffmt(F)]["d_star"])
            except (KeyError, TypeError, ValueError):
                bad.append(f"r1_vfnull.{key}.missing")
                continue
            ro, ri = vfnull_data_rngs(seed, P, F, v, i_cap, mock_procedure=True)
            res = errmm_boot_fit(C, {"variant": v, "_starts": starts_kf[(F, v)]}, parent[0], parent[1], v, (ro, ri),
                                 nstart, F, keep_fits=True)
            if res.get("fit_fail"):
                bad.append(f"{key}.data_T.fit_fail")
                continue
            fits_u, model = res.pop("_fits"), res.pop("_model")
            std = vf_mock_constrained(C, model, fits_u, cstart[(F, v)], capc, ro, keep=True)
            if std["T"] is None or not abs(std["T"] - t_rec) <= 1e-6:
                bad.append(f"{key}.data_T")
                continue
            tdata[(F, v)] = {"fits_u": fits_u, "model": model, "std": std, "d_star": d_star}
            ctx.log(f"R1-VFSCAN check (a): data cap T at F={F} {v} reproduced ({std['T']:.6g})")
    if bad:
        return stop(bad)
    out["checks"] = {"reproduction_mismatches": []}
    # ---- the data's extended round
    tdata_rec = {}
    for F in Fs:
        for v in vs:
            x = tdata[(F, v)]
            ext = vs_extended(C, x["model"], x["fits_u"], x["std"], capc, vfscan_data_ext_rng(seed, P, F, v))
            x["ext"] = ext
            tdata_rec[f"{selaux.ffmt(F)}_{v}"] = {"T_std": float(x["std"]["T"]), **ext,
                                                  "nll_u_std": x["std"]["nll_u"]}
    # ---- the level latents
    latents, lat_rec, own_D = {}, {}, {}
    for F in Fs:
        for v in vs:
            model = models[(F, v)][0]
            th_rec = {int(K): np.asarray(t, float) for K, t in recfit[(F, v)]["fits"].items()}
            nll_k = float(model.mix_negll(th_rec[Kl], Kl)[0])
            own_D[(F, v)] = vf_dip(C.grid, m0.mix_cells(C.grid, th_rec[Kl], Kl), vf_window(C.grid, P))[0]
            for il, lev in enumerate(levels):
                t0 = time.time()
                starts = [th_rec[Kl]]
                if cstart[(F, v)].get(Kl) is not None:
                    starts.append(cstart[(F, v)][Kl])
                starts += m0.mixture_starts(model.cells.A, model.cells.w, Kl, int(P["nstart_r1_data"]),
                                            vfscan_latent_rng(seed, P, F, v, il + 1))
                fx = vs_level_fit(C, model, Kl, starts, lev)
                rec = {"F": F, "variant": v, "D0": lev, "seconds": round(time.time() - t0, 1), "ok": fx is not None}
                if fx is not None:
                    latents[(F, v, lev)] = (Kl, np.asarray(fx["theta"], float))
                    rec.update({"fit": _vf_public(fx), "dnll_vs_kfree_k5": float(fx["nll"] - nll_k)})
                lat_rec[f"{selaux.ffmt(F)}_{v}_{lev}"] = rec
                ctx.log(f"R1-VFSCAN level latent F={F} {v} D0={lev}: ok={rec['ok']} ({rec['seconds']} s)")
    out["data_T"] = tdata_rec
    out["latents"] = lat_rec
    # ---- mocks, checkpointed per mock
    sets = vfscan_sets(P)
    base = _sel_key(P, df)
    key = hashlib.sha256((base + json.dumps({"r1_kfree": h_k, "r1_vfnull": h_v}, sort_keys=True)).encode()).hexdigest()[:24]
    root = _store_root(ctx, store_root, "s010_vfscan_mocks")
    store = selaux.MockStore(root, key, name="R1-VFSCAN", rule="README 2.15")
    ctx.log(f"R1-VFSCAN checkpoints: {store.dir} ({'resumed with consent' if store.resumed else 'new or continued'})")
    side = Path(store.dir) / "vfscan_fixed.json"         # README 2.15: fixed by the first session
    fixed = {"latents": {k: {kk: vv for kk, vv in r.items() if kk != "seconds"} for k, r in lat_rec.items()},
             "data_T": tdata_rec}
    cur = json.dumps(fixed, sort_keys=True, default=float)
    if side.exists():
        if side.read_text(encoding="utf-8") != cur:
            store.release()
            raise RuntimeError("R1-VFSCAN refused: the level latents or the data's T differ from the first session's "
                               "(the same thread settings are required in every session, README 2.15)")
    else:
        side.write_text(cur, encoding="utf-8")
    nsel = {v: models[(Fs[0], v)][1] for v in vs}
    capl = float(P["vfscan_cap_level"])

    def run_one(s, rngs):
        v, F = s["variant"], s["F"]
        rng0, rng1, rng2 = rngs
        lat = latents.get((F, v, s["level"]))
        if lat is None:                           # such sets are skipped up front (README 2.15)
            raise RuntimeError(f"R1-VFSCAN set k={s['k']} has no latent but was not skipped")
        Kn, thn = lat
        D = {"variant": v, "_n": nsel[v], "_starts": starts_kf[(F, v)]}
        try:
            cat, par = floor2_catalogue(C, nsel[v], v, floor2_mixture_sampler(thn, Kn, rng0, P["tmax"]), s["mech"],
                                        rng0, pools, F)
        except RuntimeError:
            return {"gen_fail": True, "d": None, "valley": None, "k": None, "pass_rate": None}
        try:
            res = selfit_fits(C, D, cat, par, (rng0, rng1), nstart, f=F, keep_fits=True)
        except RuntimeError as exc:
            return {"gen_fail": True, "fit_fail": True, "fit_error": str(exc)[:200], "d": None, "valley": None,
                    "k": None, "pass_rate": None}
        fits_u, model = res.pop("_fits"), res.pop("_model")
        res["gen_fail"] = False
        if s["level"] == capl:
            std = vf_mock_constrained(C, model, fits_u, cstart[(F, v)], capc, rng0, keep=True)
            ext = vs_extended(C, model, fits_u, std, capc, rng2)
            std.pop("_theta_c")
            res.update({**std, **ext})
        return res

    bysk = {s["k"]: s for s in sets}

    def make_rng(k, j):
        return vfscan_rngs(seed, P, bysk[k], j)
    skipped = {s["k"] for s in sets if (s["F"], s["variant"], s["level"]) not in latents}
    run_sets = [s for s in sets if s["k"] not in skipped]
    if skipped:
        ctx.log(f"R1-VFSCAN sets skipped (no level latent): {sorted(skipped)}")
    try:
        results, state, proj_log = selaux.run_mock_sets(run_sets, nmock, store, run_one, make_rng, P["vfscan_stop_h"],
                                                        ctx.log, cut=vfscan_cut, name="R1-VFSCAN", rule="README 2.15")
        mock_info = {"n_sets": len(sets), "projections": proj_log, "elapsed_h_total": store.elapsed_s() / 3600,
                     "resumed": store.resumed, "resumes": store.resumes(),
                     "stop_limit_h": store.limit_h if store.limit_h is not None else P["vfscan_stop_h"],
                     "memory_peak_mb": selaux.peak_memory_mb()}
    finally:
        store.release()
    edata = {"skipped": sorted(skipped)}
    for F in Fs:
        for v in vs:
            x = recfit[(F, v)]
            t = tdata[(F, v)]
            edata[(F, v)] = {"d": float(x["d"]), "valley": bool(x["valley"]), "d_star": t["d_star"],
                             "T_std": float(t["std"]["T"]), "T_ext": t["ext"]["T_ext"],
                             "latent_ok": {lev: (F, v, lev) in latents for lev in levels}, "own_D": own_D[(F, v)],
                             "dnll": {lev: lat_rec[f"{selaux.ffmt(F)}_{v}_{lev}"].get("dnll_vs_kfree_k5")
                                      for lev in levels}}
    ev = vfscan_evaluate(P2, sets, results, {k: st["times"] for k, st in state.items()}, edata)
    out.update(ev)
    out["status"] = "evaluated" if vfscan_registered(P) else "exploration (no reading)"
    out["mocks"] = mock_info
    out.update({"runtime_h": (time.time() - t_start) / 3600, "params": P})
    ctx.save("r1_vfscan", out)
    return {"R1-VFSCAN": out["label"], "labels": out["labels"], "status": out["status"]}
