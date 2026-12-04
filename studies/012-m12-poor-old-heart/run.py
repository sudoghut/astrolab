"""M12 Poor old heart: Gaia XP metallicities of the oldest Milky Way stars

Implements the pre-registration of README sections 1-4 (load checks L1-L7, T1-T6, overall readings),
with the amendments of README 4.12.

Run with:      python -m astrolab run 012-m12-poor-old-heart
Explore with:  python -m astrolab explore 012-m12-poor-old-heart --tag <topic> --set KEY=VALUE

Data: R22's two Zenodo files (213.8 MB), fetched once under the user's exception of 2026-11-21
(TODO.md T-021, log.md): the per-file cap is lifted with cap_consent and the files are kept out of
the study budget with budget_consent. Without PARAMS["first_download"] the files are read from the
cache only (astrolab.study.Context.http); the formal first run sets it once, then it is reset to False.

The formal run takes about a day on one core (README 4.10). It writes checkpoints outside the project
folder (astrolab cache dir / PARAMS["checkpoint_subdir"] / <key>), so an interrupted or paused run
(PARAMS["stop_after_hours"]) continues where it stopped when started again with the same PARAMS, code
and data. Results are written only when every requested part has finished.
"""
import re
import zlib
from pathlib import Path

import numpy as np
import pandas as pd

import chk012 as X
import fwd012 as FW
import data012 as D
import kin012 as K
import model012 as M
import pc012 as PC
import pow012 as PW
import stats012 as S
import store012 as C
import t2cal012 as T

HERE = Path(__file__).resolve().parent
FILES = {
    "mh": {"url": "https://zenodo.org/records/7035810/files/xp_gc_mh.csv?download=1",
           "md5": "7257c98622573a4a625571fc973859c5", "max_bytes": 110_000_000,
           "label": "R22 metallicity file xp_gc_mh.csv (Zenodo 7035810, CC BY 4.0)"},
    "kin": {"url": "https://zenodo.org/records/7035810/files/xp_gc_kinematics.csv?download=1",
            "md5": "b220c27aacff1f2f03d5a1f2b5fca147", "max_bytes": 125_000_000,
            "label": "R22 kinematics file xp_gc_kinematics.csv (Zenodo 7035810, CC BY 4.0)"},
}
BUDGET_CONSENT = ("user consent 2026-11-21 (TODO.md T-021, studies/012 log.md 2026-11-21): R22's two Zenodo "
                  "files are kept out of the study budget, downloaded once")
CAP_CONSENT = ("user consent 2026-11-21 (TODO.md T-021, studies/012 log.md 2026-11-21): the per-file "
               "50 MB cap is lifted for R22's two Zenodo files (98.5 and 115.3 MB)")

# Tunable knobs (AGENTS.md section 2). Read them inside main() at call time, never into
# module-level constants, and pass values to helper modules as arguments (a helper that does
# `import run` gets a fresh copy without the override): `astrolab explore --set` overrides
# this dict in memory. The defaults are the pre-registered values (README sections 2-4 and 4.12);
# changing one in the committed file is a change to the pre-registration.
PARAMS = {
    "first_download": False,          # True only for the one consented download (README section 8)
    "t2_missing_ok": False,           # True only after the user declines the TAP addition (README 3)
    "gaia_addition": True,            # the optional Gaia DR3 TAP addition, user consent 2026-11-23 (README 4.13)
    "seed": 20261121,
    "subsample_seed": 12012,
    # frame (README 4.1)
    "R0_kpc": 8.2,
    "plx_zp_mas": 0.02,
    # T2 sample and likelihood (README 4.3)
    "t2_mh_range": [-99.0, -1.5],     # lo <= [M/H] < hi; the pre-registered sample is [M/H] < -1.5
    "grid_nodes": 300,
    "grid_dmin_kpc": 0.2,
    "grid_dmax_kpc": 30.0,
    "grid_d1_i_kpc": 1.0,
    "grid_check_tol_kpc": 0.01,
    "grid_max_nodes": 1200,           # memory bound of the grid check (README 4.12 item 4)
    "sigma_bounds_kpc": [0.5, 10.0],
    "bound_tol_kpc": 0.05,
    "sigma_true_kpc": 2.7,
    "t2a_boot": 200,
    "t2a_mocks": 100,
    "t2a_bias_max_kpc": 0.1,
    "ref_bins": [[-1.5, -1.0], [-1.0, -0.5]],
    "ref_max_stars": 50000,
    # mocks: luminosity function and extinction (README 4.3)
    "lf_snr_min": 10.0,
    "lf_mh_max": -1.0,
    "lf_min_stars": 500,
    "ext_a_grid": [0.0, 5.0, 0.05],
    "ext_bd_grid_deg": [1.0, 20.0, 0.5],
    # T2b (README 4.4)
    "t2b_bmin_deg": 5.0,
    "t2b_bmin_variants_deg": [3.0, 8.0],
    "t2b_boot": 200,
    "t2b_mocks": 100,
    "t2b_starts": 5,
    "t2b_q_power": 0.5,
    "t2b_pass_of_100": 80,
    "t2b_second_fp_kpc": 0.2,
    "control_mh": [-1.0, -0.5],
    # T3 (README 4.5)
    "t3_rapo_kpc": [3.0, 7.0],
    "t3_boot": 1000,
    "t3_w0_mocks": 100,
    "t3_w0_blur_dex": [0.1, 0.15, 0.2],
    "t3_delta": 0.05,
    "t3_bin_centers": [-2.0, -1.8, -1.6, -1.4, -1.2, -1.0, -0.8, -0.6],
    "t3_bin_width": 0.2,
    "t3_R0_variants_kpc": [8.0, 8.4],
    # T4 (README 4.6)
    "t4_shift_dex": 0.1,
    "t4_noise_dex": [0.1, 0.2],
    "t4_realisations": 10,
    "t4_trim_pct": [[1.0, 99.0], [5.0, 95.0]],
    "t4_bin_dex": 0.25,
    "t4_boot": 1000,
    # T5 (README 4.7)
    "t5_boot": 1000,
    "t5_variants": [[-1.9, -1.2], [-99.0, -1.2]],
    # T6 (README 4.8)
    "t6_m_giant": [800.0, 1000.0, 2000.0],
    "t6_f": [1.0, 2.5],
    "t6_snr_min": 5.0,
    "t6_mg_max": 0.5,
    "t6_target_msun": 5.0e7,
    # R22-CHK (README 4.14, T-070): used only by parts == ["chk"]
    "chk_extra_bin": [-1.6, -1.4],
    "chk_tol": 0.05,
    "chk_rapo_pixels": [3.0, 7.0, 0.5],
    "chk_pixel_min": 20,
    "chk_rgc_kpc": 4.0,
    "chk_boot": 200,
    "chk_frame_tol_deg": 1.0,
    "chk_frame_r0_grid": [7.5, 9.0, 0.05],
    # T2-CAL (README 4.15, T-069): used only by parts == ["t2cal"]
    "t2cal_sigma_grid": [2.7, 3.0, 3.3, 3.6],
    "t2cal_n_sigma": 100,
    "t2cal_q_grid": [0.4, 0.5, 0.7, 1.0],
    "t2cal_n_q": 100,
    "t2cal_n_close": 100,
    "t2cal_n_comp": 100,
    "t2cal_comp_q": [1.0, 0.7],
    "t2cal_n_ppc": 5,
    "t2cal_ks_good": 0.05,
    "t2cal_ks_bad": 0.10,
    "t2cal_rep_tol_kpc": 0.005,
    "t2cal_close_tol": [0.005, 0.005],
    "t2cal_sigq_tol": 0.03,
    "t2cal_reduce_h": 15,
    "t2cal_n_reduced": 50,
    "t2cal_ext": [3.6, 2.5],
    # R22-FWD (README 4.16, T-072): forward-modelled counts within R_GC < 4 kpc
    "fwd_R0_kpc": 8.122,
    "fwd_rgc_kpc": 4.0,
    "fwd_zp_mas": [0.0, 0.02, 0.04],
    "fwd_densities": {"sph": ["sph", [2.7128]], "sph_wide": ["sph", [3.6]], "flat": ["flat", [3.7355, 0.3967]],
                      "pow": ["pow", [1.3909, 4.5585, 0.2285]]},
    "fwd_R0_density_kpc": 8.2,
    "fwd_window": [17100, 18900],
    # R22-FWD-SC (README 4.17, T-090): self-consistent priors per zero point
    "fwdsc_n_random_starts": 4,
    "fwdsc_pit_dmax": 0.05,
    # T2-POW (README 4.18, T-076): used only by parts == ["t2pow"]
    "t2pow_n": 100,
    "t2pow_n_ppc": 5,
    "t2pow_pow": [1.391, 4.559, 0.2285],
    "t2pow_mmax_kpc": 170,
    "t2pow_lf_mh_max": -1.5,
    "t2pow_g2_sigma": 2.7,
    "t2pow_err_scale": [1.1, 1.2, 1.3],
    "t2pow_zp": [0.0, 0.04],
    # T2-PC (README 4.19, T-095): used only by parts == ["t2pc"]
    "t2pc_bmin_deg": 5,
    "t2pc_n_stage": 20,
    "t2pc_n_stage_reduced": 10,
    "t2pc_max_stages": 4,
    "t2pc_tol": [0.15, 0.15, 0.02],
    "t2pc_in_bounds": [[0.05, 5.0], [1.5, 8.0], [0.1, 1.5]],
    "t2pc_n_final": 100,
    "t2pc_n_ppc": 5,
    "t2pc_max_fail": 2,
    "t2pc_budget_h": 10,
    # running
    "parts": ["t1", "t2", "t3", "t4", "t5", "t6"],
    "timing_evals": 5,
    "stop_after_hours": 10.0,          # pause (checkpointed) after this long; 0 = no limit
    "checkpoint_subdir": "s012_checkpoints",
}
# Floors of README 4.10: a formal run may not go below them.
FLOORS = {"t2a_boot": 200, "t2a_mocks": 100, "t2b_boot": 200, "t2b_mocks": 100, "t3_boot": 1000,
          "t3_w0_mocks": 100, "t4_boot": 1000, "t4_realisations": 10, "t5_boot": 1000}
# README section 2: the run stops if the metallicity file is not R22's sample (fewer than 1.0 million rows
# after L3). A module constant (not a PARAMS knob) so no exploration can lower it; tests patch it.
MIN_MH_ROWS = 1_000_000
# README 3 (optional TAP row) and 4.13: the Gaia DR3 addition for the stars with [M/H] < -0.5, queried on
# sorted source_id lists of 2,000. Module constants (not PARAMS knobs); tests patch ADDITION_CHUNK.
ADDITION_MH_MAX = -0.5
ADDITION_CHUNK = 2000
# README 4.13 item 8: the ESA archive went into its announced downtime early (2026-11-23), so the addition is
# served by NOIRLab Astro Data Lab's mirror of the same Gaia DR3 table.
ADDITION_SERVICE = "datalab"
ADDITION_TABLE = "gaia_dr3.gaia_source"
ADDITION_COLS = {"parallax": "parallax", "parallax_error": "parallax_error", "g": "phot_g_mean_mag",
                 "bp_rp": "bp_rp", "bp": "phot_bp_mean_mag"}
ALL_PARTS = ["t1", "t2", "t3", "t4", "t5", "t6"]
# a formal run uses these pre-registered sizes (README 4.3, 4.10)
FORMAL_FIXED = {"parts": ALL_PARTS, "grid_nodes": 300, "ext_a_grid": [0.0, 5.0, 0.05],
                "ext_bd_grid_deg": [1.0, 20.0, 0.5], "t2_mh_range": [-99.0, -1.5]}
_RUN_ONLY = ("stop_after_hours", "timing_evals", "parts", "checkpoint_subdir", "first_download")
# README 4.14: a formal R22-CHK run is parts == ["chk"] with these registered values (chk_boot: any integer
# >= CHK_BOOT_FLOOR).
CHK_PARTS = ["chk"]
CHK_REGISTERED = {"chk_extra_bin": [-1.6, -1.4], "chk_tol": 0.05, "chk_rapo_pixels": [3.0, 7.0, 0.5],
                  "chk_pixel_min": 20, "chk_rgc_kpc": 4.0, "chk_frame_tol_deg": 1.0,
                  "chk_frame_r0_grid": [7.5, 9.0, 0.05]}
CHK_BOOT_FLOOR = 200
# README 4.16: a formal R22-FWD run is parts == ["fwd"] with these registered values.
FWD_PARTS = ["fwd"]
FWDSC_PARTS = ["fwdsc"]
FWDSC_REGISTERED = {"fwdsc_n_random_starts": 4, "fwdsc_pit_dmax": 0.05, "fwd_zp_mas": [0.0, 0.02, 0.04],
                    "fwd_R0_kpc": 8.122, "fwd_rgc_kpc": 4.0, "fwd_window": [17100, 18900], "grid_nodes": 300,
                    "R0_kpc": 8.2, "t2b_bmin_deg": 5.0, "t2_mh_range": [-99.0, -1.5]}
FWD_REGISTERED = {"fwd_R0_kpc": 8.122, "fwd_rgc_kpc": 4.0, "fwd_zp_mas": [0.0, 0.02, 0.04],
                  "fwd_densities": {"sph": ["sph", [2.7128]], "sph_wide": ["sph", [3.6]],
                                    "flat": ["flat", [3.7355, 0.3967]], "pow": ["pow", [1.3909, 4.5585, 0.2285]]},
                  "fwd_R0_density_kpc": 8.2,
                  "fwd_window": [17100, 18900], "grid_nodes": 300}
# README 4.15: a formal T2-CAL run is parts == ["t2cal"] with these registered values and every FORMAL_FIXED
# value except parts.
T2CAL_PARTS = ["t2cal"]
T2CAL_REGISTERED = {"t2cal_sigma_grid": [2.7, 3.0, 3.3, 3.6], "t2cal_n_sigma": 100,
                    "t2cal_q_grid": [0.4, 0.5, 0.7, 1.0], "t2cal_n_q": 100, "t2cal_n_close": 100,
                    "t2cal_n_comp": 100, "t2cal_comp_q": [1.0, 0.7], "t2cal_n_ppc": 5, "t2cal_ks_good": 0.05,
                    "t2cal_ks_bad": 0.10, "t2cal_rep_tol_kpc": 0.005, "t2cal_close_tol": [0.005, 0.005],
                    "t2cal_sigq_tol": 0.03, "t2cal_reduce_h": 15, "t2cal_n_reduced": 50,
                    "t2cal_ext": [3.6, 2.5]}

# README 4.18: a formal T2-POW run is parts == ["t2pow"] with these registered values, T2-CAL's PPC thresholds
# and extinction, and every FORMAL_FIXED value except parts.
T2POW_PARTS = ["t2pow"]
T2POW_REGISTERED = {"t2pow_n": 100, "t2pow_n_ppc": 5, "t2pow_pow": [1.391, 4.559, 0.2285], "t2pow_mmax_kpc": 170,
                    "t2pow_lf_mh_max": -1.5, "t2pow_g2_sigma": 2.7, "t2pow_err_scale": [1.1, 1.2, 1.3],
                    "t2pow_zp": [0.0, 0.04], "t2cal_ks_good": 0.05, "t2cal_ks_bad": 0.10, "t2cal_ext": [3.6, 2.5]}
# README 4.19: a formal T2-PC run is parts == ["t2pc"] with these registered values, the restricted LF and m bound
# of T2-POW (4.18), T2-CAL's PPC thresholds and extinction, T2b's five starts, and every FORMAL_FIXED value except
# parts.
T2PC_PARTS = ["t2pc"]
T2PC_REGISTERED = {"t2pc_bmin_deg": 5, "t2pc_n_stage": 20, "t2pc_n_stage_reduced": 10, "t2pc_max_stages": 4,
                   "t2pc_tol": [0.15, 0.15, 0.02], "t2pc_in_bounds": [[0.05, 5.0], [1.5, 8.0], [0.1, 1.5]],
                   "t2pc_n_final": 100, "t2pc_n_ppc": 5, "t2pc_max_fail": 2, "t2pc_budget_h": 10,
                   "t2pow_lf_mh_max": -1.5, "t2pow_mmax_kpc": 170, "t2cal_ks_good": 0.05, "t2cal_ks_bad": 0.10,
                   "t2cal_ext": [3.6, 2.5], "t2b_starts": 5}
# PARAMS keys added after the formal T2 run (results/t2.json): not compared with its recorded params
LATER_PREFIXES = ("t2cal_", "chk_", "fwd_", "fwdsc_", "t2pow_", "t2pc_")
# T2-POW baseline refit (sigma_plx x 1.0, the formal zero point) must reproduce t2.json's sigma-hat (ii) within this
# (kpc) before any mock is drawn; a module constant, not a PARAMS knob.
T2POW_BASELINE_TOL = 1e-3


def rng_for(seed, name):
    return np.random.default_rng([int(seed) % (2 ** 32), zlib.crc32(name.encode())])


def frange(spec):
    a, b, step = spec
    n = int(round((b - a) / step)) + 1
    return [round(a + i * step, 10) for i in range(n)]


def _cache_dir():
    from astrolab import config
    return config.cache_dir()


# =============================================================================================
# Data

def fetch_files(ctx, P):
    paths = {}
    for key, f in FILES.items():
        paths[key] = ctx.http(f["url"], label=f["label"], max_bytes=f["max_bytes"], suffix=".csv",
                              cap_consent=CAP_CONSENT, budget_consent=BUDGET_CONSENT,
                              allow_download=bool(P["first_download"]))
    return paths


def load_and_check(paths, P, ctx):
    """README 3, L1-L7. Raises D.StopRun(message, record) on a stopping failure; returns
    (mh, kin, joined, load record)."""
    rec = {}
    try:
        return _load_and_check(paths, P, ctx, rec)
    except D.StopRun as e:
        raise D.StopRun(e.args[0], rec) from None


def _load_and_check(paths, P, ctx, rec):
    rec["L1"] = D.check_md5(paths, {k: f["md5"] for k, f in FILES.items()})
    if not rec["L1"]["passed"]:
        raise D.StopRun("L1: MD5 mismatch")
    cols_mh = list(pd.read_csv(paths["mh"], nrows=0).columns)
    cols_kin = list(pd.read_csv(paths["kin"], nrows=0).columns)
    try:
        map_mh = D.map_columns(cols_mh, D.MH_CANDIDATES, D.MH_REQUIRED, "metallicity file")
        map_kin = D.map_columns(cols_kin, D.KIN_CANDIDATES, D.KIN_REQUIRED, "kinematics file")
    except D.StopRun:
        rec["L2"] = {"columns_mh": cols_mh, "columns_kin": cols_kin}
        raise
    t2_need = ("parallax", "parallax_error", "g", "bp_rp", "bp")
    have_lb = (map_mh["l"] and map_mh["b"]) or (map_mh["ra"] and map_mh["dec"])
    rec["L2"] = {"columns_mh": cols_mh, "columns_kin": cols_kin, "mapping_mh": map_mh, "mapping_kin": map_kin,
                 "present_mh": D.presence(map_mh, ("l", "b", "ra", "dec", "parallax", "parallax_error", "g",
                                                   "bp_rp", "bp", "mh_err", "teff", "logg")),
                 "t2_columns_missing": [q for q in t2_need if not map_mh[q]] + ([] if have_lb else ["l, b"]),
                 "kin_missing_t3": [q for q in ("jr", "jphi", "jz", "rapo") if not map_kin[q]],
                 "kin_missing_t5": [q for q in ("ecc", "rapo") if not map_kin[q]]}
    add_q = [q for q in t2_need if not map_mh[q]] if (P["gaia_addition"] and have_lb) else []
    if rec["L2"]["t2_columns_missing"] and not P["t2_missing_ok"] and not add_q:
        raise D.StopRun(
            f"L2: the metallicity file lacks {rec['L2']['t2_columns_missing']}. README 3: T2 and the "
            "parallax-based part of T6 then need the optional Gaia TAP addition (PARAMS gaia_addition, "
            "README 4.13; it needs l, b or ra, dec in the file and the user's agreement). Ask the user; if they decline, rerun with t2_missing_ok=true (T2 and f_bright "
            "'undetermined (data not in the files)').")
    mh = D.read_mapped(paths["mh"], map_mh)
    kin = D.read_mapped(paths["kin"], map_kin)
    mh, rec["L3_mh"] = D.drop_duplicates(mh, "metallicity file")
    if len(mh) < MIN_MH_ROWS:
        raise D.StopRun(f"L3: the metallicity file has {len(mh):,} rows after duplicates, fewer than "
                        f"{MIN_MH_ROWS:,}: not R22's sample; stop (README section 2), the reading is fixed by "
                        "a dated amendment")
    kin, rec["L3_kin"] = D.drop_duplicates(kin, "kinematics file")
    if add_q:
        mh, rec["L2"]["addition"] = gaia_addition(ctx, mh, add_q)
        rec["L2"]["t2_columns_missing_in_file"] = rec["L2"]["t2_columns_missing"]
        rec["L2"]["t2_columns_missing"] = []
    mh = D.add_galactic(mh)
    mh["mh_row"] = np.arange(len(mh))
    joined, rec["L4"] = D.join(kin.drop(columns=[c for c in ("mh",) if c in kin]), mh, cols=("mh", "mh_row"))
    rec["L5"] = D.check_units(joined)
    if rec["L5"]["jphi_flipped"]:
        joined["jphi"] = -joined["jphi"]
    rec["L6"] = D.l6_checks(mh)
    rec["L7"] = D.l7_range(mh["mh"].to_numpy(float))
    rec["rows"] = {"mh": len(mh), "kin": len(kin), "joined": len(joined)}
    ctx.log(f"load: {len(mh):,} metallicity rows, {len(kin):,} kinematics rows, join {rec['L4']['fraction']:.4f}")
    return mh, kin, joined, rec


def gaia_addition(ctx, mh, quantities):
    """README 3 (optional TAP row) and 4.13: fetch the missing T2 columns from Gaia DR3 (ADDITION_TABLE on ADDITION_SERVICE) for the
    stars with [M/H] < ADDITION_MH_MAX, on sorted source_id lists of ADDITION_CHUNK (each query returns at
    most one row per listed id, so max_rows is the list length). Stars above the limit get NaN. A returned
    id that was not asked for, or a duplicated one, stops the run. Returns (mh with the columns, record)."""
    ids = np.sort(mh.loc[mh["mh"] < ADDITION_MH_MAX, "source_id"].to_numpy(np.int64))
    cols = ["source_id"] + [ADDITION_COLS[q] for q in quantities]
    n_q = -(-ids.size // ADDITION_CHUNK)
    ctx.log(f"Gaia DR3 addition: {ids.size:,} stars with [M/H] < {ADDITION_MH_MAX}, {n_q} queries of "
            f"<= {ADDITION_CHUNK:,} source_ids, columns {cols[1:]}")
    frames = []
    for i in range(n_q):
        chunk = ids[i * ADDITION_CHUNK:(i + 1) * ADDITION_CHUNK]
        adql = (f"SELECT {', '.join(cols)} FROM {ADDITION_TABLE} "
                f"WHERE source_id IN ({', '.join(str(int(x)) for x in chunk)})")
        frames.append(ctx.tap(adql, ADDITION_SERVICE, label=f"Gaia DR3 addition {i + 1}/{n_q}",
                              max_rows=int(chunk.size), release="Gaia DR3 (Data Lab mirror)"))
    got = (pd.concat(frames, ignore_index=True) if frames
           else pd.DataFrame({c: pd.Series(dtype=float) for c in cols}))
    got = got[cols].rename(columns={ADDITION_COLS[q]: q for q in quantities})
    got["source_id"] = got["source_id"].astype("int64")
    if got["source_id"].duplicated().any() or not got["source_id"].isin(ids).all():
        raise D.StopRun("L2 Gaia addition: the archive returned a duplicated source_id or one not asked for")
    for q in quantities:
        got[q] = pd.to_numeric(got[q], errors="coerce").astype(float)
    out = mh.merge(got, on="source_id", how="left", validate="one_to_one")
    rec = {"consent": "user consent 2026-11-23 (studies/012 log.md 2026-11-23; README 4.13)",
           "service": ADDITION_SERVICE, "table": ADDITION_TABLE, "mh_max": ADDITION_MH_MAX, "chunk": ADDITION_CHUNK,
           "quantities": list(quantities), "columns": cols[1:], "n_ids": int(ids.size), "n_queries": n_q,
           "n_rows": int(len(got)), "n_unmatched": int(ids.size - len(got)),
           "n_finite": {q: int(np.isfinite(out[q].to_numpy(float)).sum()) for q in quantities}}
    ctx.log(f"Gaia DR3 addition: {len(got):,} rows for {ids.size:,} ids")
    return out, rec


def t2_arrays(df, lo, hi):
    """Stars with lo <= [M/H] < hi and finite T2 quantities (README 4.12 item 4)."""
    m = (df["mh"] >= lo) & (df["mh"] < hi)
    sub = df.loc[m]
    need = ["l", "b", "parallax", "parallax_error", "g", "bp_rp"]
    ok = np.isfinite(sub[need].to_numpy(float)).all(axis=1) & (sub["parallax_error"].to_numpy(float) > 0)
    s = sub.loc[ok]
    return {k: s[k].to_numpy(float) for k in need} | {"n_dropped_nonfinite": int((~ok).sum())}


def subsample(arr, n_max, seed):
    n = arr["l"].size
    if n <= n_max:
        return arr, False
    idx = np.sort(np.random.default_rng(seed).choice(n, n_max, replace=False))
    return {k: (v[idx] if isinstance(v, np.ndarray) else v) for k, v in arr.items()}, True


def lik_from(arr, version, P, k, mask=None):
    a = arr if mask is None else {kk: v[mask] for kk, v in arr.items() if isinstance(v, np.ndarray)}
    return M.Lik(a["l"], a["b"], a["parallax"], a["parallax_error"], a["g"], a["bp_rp"], version=version, k=k,
                 R0=P["R0_kpc"], zp=P["plx_zp_mas"], dmin=P["grid_dmin_kpc"], dmax=P["grid_dmax_kpc"],
                 d1_i=P["grid_d1_i_kpc"])


def lik_from_sim(sim, version, P, k):
    return M.Lik(sim["l"], sim["b"], sim["plx"], sim["err"], sim["g"], sim["bp_rp"], version=version, k=k,
                 R0=P["R0_kpc"], zp=P["plx_zp_mas"], dmin=P["grid_dmin_kpc"], dmax=P["grid_dmax_kpc"],
                 d1_i=P["grid_d1_i_kpc"])


def mock_inputs(mh, P):
    """LF sample and parallax-error sampler (README 4.3; README 4.12 items 5 and 8)."""
    need = ["g", "bp_rp", "bp", "parallax", "parallax_error", "b", "mh"]
    df = mh[need].dropna()
    df = df[df["parallax_error"] > 0]
    snr = df["parallax"] / df["parallax_error"]
    lf = df[(snr > P["lf_snr_min"]) & (df["mh"] < P["lf_mh_max"])]
    lf_rule = f"plx/err > {P['lf_snr_min']} and [M/H] < {P['lf_mh_max']}"
    if len(lf) < P["lf_min_stars"]:
        lf = df[snr > P["lf_snr_min"]]
        lf_rule = f"plx/err > {P['lf_snr_min']} (all metallicities: fewer than {P['lf_min_stars']} metal-poor)"
    lfs = M.LFSample(lf["g"], lf["bp_rp"], lf["bp"], lf["parallax"], lf["b"], zp=P["plx_zp_mas"])
    # README 4.12 item 8 needs only G and sigma_plx (4.13 item 7): stars without BP or BP - RP stay in
    e = mh[["g", "parallax_error"]].dropna()
    e = e[e["parallax_error"] > 0]
    errs = M.ErrSampler(e["g"].to_numpy(float), e["parallax_error"].to_numpy(float))
    return lfs, errs, {"lf_rule": lf_rule, "lf_stars": int(len(lf)), "err_stars": int(len(e))}


def sim_cuts(load):
    """L6-declared cuts with a value (README 3 L6 and 4.3)."""
    return {q: [c for c in cuts if c.get("c") is not None] for q, cuts in load["L6"]["declared"].items()}


# =============================================================================================
# Timing (README 4.10: measured before the formal run)

def timing_estimate(P, n_stars, ctx):
    """Per-evaluation times on synthetic stars of the real size, and the projected hours with README
    4.10's evaluation counts and with the counts measured on a synthetic mock (model012.MEASURED_EVALS)."""
    n = max(int(n_stars), 100)
    t = M.time_evaluations(n, k=P["grid_nodes"], n_eval=max(int(P["timing_evals"]), 1))
    kw = dict(n_boot=P["t2b_boot"], n_mocks=P["t2b_mocks"], n_starts=P["t2b_starts"], n_stars=n,
              n_ref=P["ref_max_stars"])
    proj = {}
    for name, ev in (("prereg_counts", M.PREREG_EVALS), ("measured_counts", M.MEASURED_EVALS)):
        lo = M.project_hours(t, step2=False, **ev, **kw)["total"]
        mid = M.project_hours(t, **ev, **kw)
        hi = M.project_hours(t, second_fp=True, **ev, **kw)["total"]
        proj[name] = {"hours": {k: round(v, 2) for k, v in mid.items()}, "without_step2": round(lo, 2),
                      "with_step2_and_second_fp": round(hi, 2)}
    out = {"per_evaluation_s": {k: round(v, 4) for k, v in t.items() if k.endswith("_s")},
           "n_stars": t["n_stars"], "nodes": t["nodes"], "projected": proj,
           "note": "likelihood work only (T3, T5, T6 and the T3 parts of T4 add minutes); synthetic stars "
                   "of the real size"}
    ctx.log(f"timing: {out['per_evaluation_s']} s per evaluation; projected "
            f"{proj['measured_counts']['without_step2']}-{proj['measured_counts']['with_step2_and_second_fp']} h "
            f"(measured counts), {proj['prereg_counts']['without_step2']}-"
            f"{proj['prereg_counts']['with_step2_and_second_fp']} h (README 4.10 counts)")
    return out


# =============================================================================================
# T2

def t2_mock(P, store, name, k, gen, fit):
    """A mock is regenerated from its seed (deterministic) and its fit stored under the grid size."""
    return store.cached(f"{name}_K{k}", lambda: fit(gen()))


def t2a_fit_mock(P, k):
    def fit(sim):
        out = {}
        for v in ("i", "ii"):
            f = M.fit_sigma(lik_from_sim(sim, v, P, k), bounds=tuple(P["sigma_bounds_kpc"]))
            out[v] = f["sigma"]
        return out
    return fit


def t2b_fit_mock_step1(P, k, rng):
    def fit(sim):
        s1 = M.step1(lik_from_sim(sim, "ii", P, k), rng, n_starts=P["t2b_starts"])
        return {"label": s1["label"], "two_dlnl": s1["two_dlnl"], "q": s1["flat"]["theta"][1],
                "interval": s1["profile"]["interval"], "sigma_sph": s1["sph"]["sigma"]}
    return fit


def t2b_fit_mock_step2(P, k, rng):
    def fit(sim):
        lik = lik_from_sim(sim, "ii", P, k)
        sph = M.fit_sigma(lik)
        s1 = M.step1(lik, rng, sph=sph, n_starts=P["t2b_starts"], profile=False)
        pw = M.fit_pow(lik, rng, s1["flat"]["theta"], n_starts=P["t2b_starts"])
        dbic = M.delta_bic(pw["lnl"], s1["flat"]["lnl"], sim["l"].size)
        return {"label": M.step2_label(dbic), "dbic": dbic}
    return fit


def gen_sim(P, mi, name, i, n_target, sigma, q, bmin=0.0, completeness=False):
    def gen():
        return M.simulate(rng_for(P["seed"], f"{name}_{i}"), n_target, sigma=sigma, q=q, lf=mi["lf"],
                          ext=mi["ext"], errs=mi["errs"], R0=P["R0_kpc"], zp=P["plx_zp_mas"],
                          declared=mi["declared"], bmin=bmin, completeness=completeness)
    return gen


def grid_check(P, arr, ctx):
    """README 4.3: doubling the nodes must change sigma-hat by less than P["grid_check_tol_kpc"] (pre-registered 0.01 kpc; both versions)."""
    k = int(P["grid_nodes"])
    kmax = int(P["grid_max_nodes"])
    hist = []
    conv = {"i": False, "ii": False}
    diff = float("nan")
    # 300 vs 600, then 600 vs 1,200, then stop: no grid above grid_max_nodes is ever built (README 4.12 item 4)
    while 2 * k <= kmax:
        a = {v: M.fit_sigma(lik_from(arr, v, P, k), bounds=tuple(P["sigma_bounds_kpc"]))["sigma"] for v in ("i", "ii")}
        b = {v: M.fit_sigma(lik_from(arr, v, P, 2 * k), bounds=tuple(P["sigma_bounds_kpc"]))["sigma"] for v in ("i", "ii")}
        diff = max(abs(a[v] - b[v]) for v in a)
        hist.append({"nodes": k, "sigma": a, "sigma_doubled": b, "max_change": diff})
        conv = {v: bool(abs(a[v] - b[v]) < P["grid_check_tol_kpc"]) for v in a}
        if all(conv.values()) or 4 * k > kmax:
            break
        k *= 2
    ctx.log(f"grid check: {k} nodes (max change {diff:.4f} kpc; converged {conv})")
    return {"nodes": k, "passed": all(conv.values()), "converged": conv, "history": hist}


def run_t2(P, store, ctx, mh, load, before_data=None):
    lo, hi = P["t2_mh_range"]
    arr = t2_arrays(mh, lo, hi)
    n = arr["l"].size
    bmin = P["t2b_bmin_deg"]
    nb5 = int(np.sum(np.abs(arr["b"]) >= bmin))
    out = {"sample": {"mh_range": [lo, hi], "n": n, "n_b_ge_5": nb5, "n_dropped_nonfinite": arr["n_dropped_nonfinite"]}}
    l6 = load["L6"]
    unmodelled = bool(l6["parallax_dependent_cut"])

    # --- mock ingredients and the extinction grid (README 4.3), before any fit to the data's parallaxes
    lf, errs, mrec = mock_inputs(mh, P)
    declared = sim_cuts(load)
    mrec["declared_cuts_in_mocks"] = declared
    ext = M.extinction_grid(
        arr["b"], arr["bp_rp"], n_target=n, lf=lf, errs=errs, a_values=frange(P["ext_a_grid"]),
        bd_values=frange(P["ext_bd_grid_deg"]), seed=int(rng_for(P["seed"], "extgrid").integers(2 ** 31)),
        sigma=P["sigma_true_kpc"], R0=P["R0_kpc"], zp=P["plx_zp_mas"], declared=declared,
        row_cache=store.cached)
    ctx.log(f"extinction grid: a = {ext['a']} mag, b_d = {ext['b_d']} deg")
    mi = {"lf": lf, "errs": errs, "ext": (ext["a"], ext["b_d"]), "declared": declared}
    out["mocks"] = mrec | {"extinction": ext, "extinction_coefficients": {"A_G/A_V": M.EXT_G, "A_BP/A_V": M.EXT_BP,
                                                                         "A_RP/A_V": M.EXT_RP}}
    k0 = int(P["grid_nodes"])
    st = P["sigma_true_kpc"]
    nm = P["t2a_mocks"]
    nbm = P["t2b_mocks"]

    def t2a_mocks(k):
        return [t2_mock(P, store, f"t2a_mock_{i}", k, gen_sim(P, mi, "t2a_mock", i, n, st, 1.0),
                        t2a_fit_mock(P, k)) for i in range(nm)]

    def t2b_mocks(k, kind, sigma, q, completeness):
        return [t2_mock(P, store, f"t2b_{kind}_{i}", k,
                        gen_sim(P, mi, f"t2b_{kind}", i, nb5, sigma, q, bmin, completeness),
                        t2b_fit_mock_step1(P, k, rng_for(P["seed"], f"t2b_{kind}_{i}_starts")))
                for i in range(nbm)]

    t2a_mocks(k0)
    t2b_mocks(k0, "fp", st, 1.0, True)
    t2b_mocks(k0, "power", st, P["t2b_q_power"], False)
    if before_data:          # README 4.10 order: the T3 w0 mocks and T1 come before the T2a data fit
        before_data()

    # --- T2a on the data
    gc = store.cached("grid_check", lambda: grid_check(P, arr, ctx))
    grid_i, grid_ok = bool(gc["converged"]["i"]), bool(gc["converged"]["ii"])   # per version (README 4.12 item 4)
    k = gc["nodes"]
    out["grid_check"] = gc
    bnd = tuple(P["sigma_bounds_kpc"])
    fits = {v: store.cached(f"t2a_fit_{v}_K{k}", lambda v=v: M.fit_sigma(lik_from(arr, v, P, k), bounds=bnd))
            for v in ("i", "ii")}
    for f in fits.values():
        f["at_bound"] = M.at_bound(f["sigma"], *bnd, tol=P["bound_tol_kpc"])
    boot = {"i": [], "ii": []}
    chunk = 20
    for c0 in range(0, P["t2a_boot"], chunk):
        def go(c0=c0):
            liks = {v: lik_from(arr, v, P, k) for v in ("i", "ii")}
            res = {"i": [], "ii": []}
            for j in range(c0, min(c0 + chunk, P["t2a_boot"])):
                w = np.bincount(rng_for(P["seed"], f"t2a_boot_{j}").integers(0, n, n), minlength=n).astype(float)
                for v in ("i", "ii"):
                    res[v].append(M.fit_sigma(liks[v], w, bounds=bnd)["sigma"])
            return res
        r = store.cached(f"t2a_boot_{c0}_K{k}", go)
        for v in ("i", "ii"):
            boot[v] += r[v]
    mocks = t2a_mocks(k)
    brng = rng_for(P["seed"], "t2a_bias_se")
    bias = {}
    for v in ("i", "ii"):
        med, se = S.median_with_se([m[v] for m in mocks], brng)
        bias[v] = {"median_sigma": med, "bias": med - st, "bias_se": se,
                   "p16_p84": [float(np.percentile([m[v] for m in mocks], q)) for q in (16, 84)]}
    iv = {v: S.pct_interval(boot[v]) for v in ("i", "ii")}
    missing = False
    t2a = {"fits": fits, "intervals": iv, "boot_sigma_quantiles": {v: np.percentile(boot[v], [2.5, 16, 50, 84, 97.5]).tolist() for v in boot},
           "mock_bias": bias, "ii_minus_i": fits["ii"]["sigma"] - fits["i"]["sigma"],
           "unmodelled_selection": unmodelled,
           "reproduction_label": S.t2a_reproduction(missing, fits["i"]["sigma"], fits["i"]["at_bound"],
                                                     grid_ok=grid_i),
           "population_label": S.t2a_population(missing, fits["ii"]["at_bound"], bias["ii"]["bias"], unmodelled,
                                                iv["ii"], bias_max=P["t2a_bias_max_kpc"], grid_ok=grid_ok),
           "grid_converged": {"i": grid_i, "ii": grid_ok}}
    # reference fits (README 4.3)
    refs = {}
    for lo_r, hi_r in P["ref_bins"]:
        ra, sub = subsample(t2_arrays(mh, lo_r, hi_r), P["ref_max_stars"], P["subsample_seed"])
        key = f"{lo_r}_{hi_r}"
        refs[key] = store.cached(f"t2a_ref_{key}_K{k}", lambda ra=ra, sub=sub: {
            "n": int(ra["l"].size), "subsampled": sub,
            **{v: M.fit_sigma(lik_from(ra, v, P, k), bounds=bnd) for v in ("i", "ii")}})
    t2a["reference_fits"] = refs | {"subsample_seed": P["subsample_seed"]}
    out["t2a"] = t2a
    ctx.log(f"T2a: sigma (i) {fits['i']['sigma']:.3f}, (ii) {fits['ii']['sigma']:.3f} kpc -> "
            f"{t2a['reproduction_label']} / {t2a['population_label']}")

    # --- T2b
    mask5 = np.abs(arr["b"]) >= bmin
    fp_sets = {"fp": t2b_mocks(k, "fp", st, 1.0, True)}
    sig_ii = fits["ii"]["sigma"]
    if abs(sig_ii - st) > P["t2b_second_fp_kpc"]:
        fp_sets["fp2"] = t2b_mocks(k, "fp2", sig_ii, 1.0, True)
    power = t2b_mocks(k, "power", st, P["t2b_q_power"], False)
    need = P["t2b_pass_of_100"]
    checks = {name: S.check_pass(sum(m["label"] == "spherical adequate" for m in ms), len(ms), need)
              for name, ms in fp_sets.items()}
    checks["power"] = S.check_pass(sum(m["label"] == "flattened preferred" for m in power), len(power), need)
    fp_pass = all(checks[nm_]["pass"] for nm_ in fp_sets)
    pw_pass = checks["power"]["pass"]

    def data_step(bm, tag):
        msk = np.abs(arr["b"]) >= bm
        lik = lik_from(arr, "ii", P, k, mask=msk)
        rng = rng_for(P["seed"], f"t2b_data_{tag}")
        s1 = M.step1(lik, rng, n_starts=P["t2b_starts"])
        pw = M.fit_pow(lik, rng, s1["flat"]["theta"], n_starts=P["t2b_starts"])
        nn = int(msk.sum())
        return {"n": nn, "sph": s1["sph"], "flat": s1["flat"], "pow": pw, "two_dlnl": s1["two_dlnl"],
                "profile": s1["profile"], "step1_label": s1["label"],
                "dbic_pow_vs_flat": M.delta_bic(pw["lnl"], s1["flat"]["lnl"], nn),
                "f5": {"sph": M.f5_sph(s1["sph"]["sigma"]), "flat": M.f5_of("flat", s1["flat"]["theta"]),
                       "pow": M.f5_of("pow", pw["theta"])}}

    d5 = store.cached(f"t2b_data_b{bmin}_K{k}", lambda: data_step(bmin, f"b{bmin}"))
    t2b = {"checks": checks, "fp_pass": fp_pass, "power_pass": pw_pass, "data": d5,
           "mock_step1_summary": {nm_: {"labels": _count([m["label"] for m in ms]),
                                        "q_median": float(np.median([m["q"] for m in ms]))}
                                  for nm_, ms in {**fp_sets, "power": power}.items()}}
    step2_pass = step2 = None
    if fp_pass and pw_pass and d5["step1_label"] == "flattened preferred":
        sf, qf = d5["flat"]["theta"]
        s2m = [t2_mock(P, store, f"t2b_step2_{i}", k, gen_sim(P, mi, "t2b_step2", i, nb5, sf, qf, bmin, False),
                       t2b_fit_mock_step2(P, k, rng_for(P["seed"], f"t2b_step2_{i}_starts"))) for i in range(nbm)]
        checks["step2"] = S.check_pass(sum(m["label"] == "flattened Gaussian adequate" for m in s2m), len(s2m), need)
        step2_pass = checks["step2"]["pass"]
        step2 = M.step2_label(d5["dbic_pow_vs_flat"])
        t2b["step2"] = {"reached": True, "label": step2, "dbic": d5["dbic_pow_vs_flat"],
                        "mock_labels": _count([m["label"] for m in s2m])}
    else:
        t2b["step2"] = {"reached": False, "mocks": "not run" if not (fp_pass and pw_pass) else "not reached"}
    shape, f5_model = S.t2b_shape(False, fp_pass, pw_pass, d5["step1_label"], step2_pass, step2)
    if not grid_ok:          # README 4.12 item 4: undetermined until a dated amendment
        shape = S.GRID
    # bootstrap (README 4.4): all three models refitted, 5 starts each
    bres = []
    for j in range(P["t2b_boot"]):
        def go(j=j):
            lik = lik_from(arr, "ii", P, k, mask=mask5)
            w = np.bincount(rng_for(P["seed"], f"t2b_boot_{j}").integers(0, nb5, nb5), minlength=nb5).astype(float)
            rng = rng_for(P["seed"], f"t2b_boot_{j}_starts")
            s1 = M.step1(lik, rng, weights=w, n_starts=P["t2b_starts"], profile=False)
            pw = M.fit_pow(lik, rng, s1["flat"]["theta"], weights=w, n_starts=P["t2b_starts"])
            return {"q": s1["flat"]["theta"][1], "f5": {"sph": M.f5_sph(s1["sph"]["sigma"]),
                                                        "flat": M.f5_of("flat", s1["flat"]["theta"]),
                                                        "pow": M.f5_of("pow", pw["theta"])}}
        bres.append(store.cached(f"t2b_boot_{j}_K{k}", go))
    f5_iv = S.pct_interval([b["f5"][f5_model] for b in bres])
    t2b |= {"shape_label": shape, "f5_model": f5_model, "f5": d5["f5"][f5_model], "f5_interval": f5_iv,
            "f5_label": S.t2b_f5(t2a["population_label"], f5_iv),
            "boot_q_interval": S.pct_interval([b["q"] for b in bres]),
            "boot_f5_intervals": {m: S.pct_interval([b["f5"][m] for b in bres]) for m in M.MODELS}}
    # reported only: latitude variants and the control population (point fits)
    t2b["latitude_variants"] = {str(bm): _brief(store.cached(f"t2b_data_b{bm}_K{k}", lambda bm=bm: data_step(bm, f"b{bm}")))
                                for bm in P["t2b_bmin_variants_deg"]}
    lo_c, hi_c = P["control_mh"]
    ca = t2_arrays(mh, lo_c, hi_c)
    ca = {kk: v[np.abs(ca["b"]) >= bmin] for kk, v in ca.items() if isinstance(v, np.ndarray)}
    ca, csub = subsample(ca, P["ref_max_stars"], P["subsample_seed"])

    def control():
        lik = lik_from(ca, "ii", P, k)
        rng = rng_for(P["seed"], "t2b_control")
        s1 = M.step1(lik, rng, n_starts=P["t2b_starts"])
        pw = M.fit_pow(lik, rng, s1["flat"]["theta"], n_starts=P["t2b_starts"])
        return {"n": int(ca["l"].size), "subsampled": csub, "sph": s1["sph"], "flat": s1["flat"], "pow": pw,
                "two_dlnl": s1["two_dlnl"], "q_interval": s1["profile"]["interval"], "step1_label": s1["label"],
                "dbic_pow_vs_flat": M.delta_bic(pw["lnl"], s1["flat"]["lnl"], int(ca["l"].size))}
    t2b["control"] = store.cached(f"t2b_control_K{k}", control)
    out["t2b"] = t2b
    ctx.log(f"T2b: {shape}; f5 {t2b['f5']:.3f} {f5_iv} -> {t2b['f5_label']}")
    return out


def _count(labels):
    out = {}
    for x in labels:
        out[x] = out.get(x, 0) + 1
    return out


def _brief(d):
    return {"n": d["n"], "sigma_sph": d["sph"]["sigma"], "flat": d["flat"]["theta"], "pow": d["pow"]["theta"],
            "two_dlnl": d["two_dlnl"], "q_interval": d["profile"]["interval"], "step1_label": d["step1_label"],
            "dbic_pow_vs_flat": d["dbic_pow_vs_flat"], "f5": d["f5"]}


def t2_missing_record(lab=S.MISSING):
    return {"t2a": {"reproduction_label": lab, "population_label": lab},
            "t2b": {"shape_label": lab, "f5_label": lab}}


# =============================================================================================
# T3

def t3_samples(joined, P, mh_values=None):
    mhv = joined["mh"].to_numpy(float) if mh_values is None else mh_values
    f = K.ratio(joined["jr"], joined["jphi"], joined["jz"])
    rapo = joined["rapo"].to_numpy(float)
    lo, hi = P["t3_rapo_kpc"]
    prim = (rapo > lo) & (rapo < hi)
    cs, w = P["t3_bin_centers"], P["t3_bin_width"]
    return (K.T3Sample(mhv[prim], f[prim], cs, w), K.T3Sample(mhv, f, cs, w), prim, f)


def t3_w0(P, store, joined, mh, load):
    """README 4.5 known-answer widths (run before the T2a data fit, README 4.10)."""
    if load["L2"]["kin_missing_t3"]:
        return None
    _, _, prim, f = t3_samples(joined, P)
    cs, w = P["t3_bin_centers"], P["t3_bin_width"]
    mhv = joined["mh"].to_numpy(float)
    have_err = "mh_err" in mh.columns
    w0 = {}
    models = ([("errors", mh["mh_err"].to_numpy(float)[joined["mh_row"].to_numpy()][prim])] if have_err else [])
    models += [(f"{b:g} dex", b) for b in P["t3_w0_blur_dex"]]
    for name, err in models:
        w0[name] = store.cached(f"t3_w0_{name}", lambda err=err, name=name: K.w0_mocks(
            mhv[prim], f[prim], rng_for(P["seed"], f"t3_w0_{name}"), n_mocks=P["t3_w0_mocks"], err=err,
            centers=cs, width=w, n_boot=P["t3_boot"]))
    primary_w0 = "errors" if have_err else f"{P['t3_w0_blur_dex'][0]:g} dex"
    return {"w0": w0, "primary": primary_w0}


def run_t3(P, store, ctx, joined, load, w0res):
    if load["L2"]["kin_missing_t3"]:
        return {"missing": load["L2"]["kin_missing_t3"], "a_label": S.MISSING, "b_label": S.MISSING,
                "c_label": S.MISSING}
    prim_s, all_s, prim, f = t3_samples(joined, P)
    mhv = joined["mh"].to_numpy(float)
    w0, primary_w0 = w0res["w0"], w0res["primary"]
    w0v = w0[primary_w0]["w0"]
    prim_res = store.cached("t3_primary", lambda: K.t3_full(prim_s, rng_for(P["seed"], "t3_primary"),
                                                             P["t3_boot"], P["t3_boot"], w0v, P["t3_delta"]))
    all_res = store.cached("t3_all", lambda: K.t3_full(all_s, rng_for(P["seed"], "t3_all"),
                                                        P["t3_boot"], P["t3_boot"], w0v, P["t3_delta"]))
    out = {"primary": prim_res, "all_rapo": all_res, "w0": w0, "primary_w0": primary_w0,
           "a_label": prim_res["a_label"], "b_label": prim_res["b_label"], "c_label": prim_res["c_label"],
           "jphi_sign_flipped": load["L5"]["jphi_flipped"]}
    # v_phi (reported only)
    rich = mhv > -0.5
    vf = K.signed_like_disc(K.vphi_from_file(joined), rich)
    sel_a = prim & (mhv < -2.0)
    sel_b = prim & (mhv > -1.1) & (mhv < -0.9)
    vrep = {}
    if vf is not None:
        vrep["file"] = {"a_mean": _nanmean(vf[sel_a]), "b_mean": _nanmean(vf[sel_b])}
    for r0 in P["t3_R0_variants_kpc"]:
        sub = joined.loc[sel_a | sel_b]
        v = K.vphi_heliocentric(sub, r0, zp=P["plx_zp_mas"])
        if v is None:
            vrep[f"R0_{r0}"] = "not computed (no heliocentric observables in the kinematics file)"
            continue
        ma = (sub["mh"].to_numpy(float) < -2.0)
        vrep[f"R0_{r0}"] = {"a_mean": _nanmean(v[ma]), "b_mean": _nanmean(v[~ma])}
    out["vphi"] = vrep or "not computed (no velocities in the kinematics file)"
    ctx.log(f"T3: (a) {out['a_label']}, (b) {out['b_label']}, (c) {out['c_label']} (w0 {w0v:.3f})")
    return out


def _nanmean(x):
    x = np.asarray(x, float)
    return float(np.nanmean(x)) if np.isfinite(x).any() else None


# =============================================================================================
# T5, T6

def run_t5(P, joined, load):
    if load["L2"]["kin_missing_t5"]:
        return {"missing": load["L2"]["kin_missing_t5"], "g_label": S.MISSING, "a5_label": S.MISSING}
    mhv = joined["mh"].to_numpy(float)
    ecc, rapo = joined["ecc"].to_numpy(float), joined["rapo"].to_numpy(float)
    res = {}
    for name, (lo, hi) in {"primary": (-99.0, -1.5), **{f"{a}_{b}": (a, b) for a, b in P["t5_variants"]}}.items():
        m = (mhv > lo) & (mhv < hi)
        res[name] = K.t5_fractions(ecc[m], rapo[m], rng_for(P["seed"], f"t5_{name}"), P["t5_boot"])
        res[name]["mh_range"] = [lo, hi]
    return {"samples": res, "g_label": res["primary"]["g_label"], "a5_label": res["primary"]["a5_label"],
            "g": res["primary"].get("g"), "note": "R22's RVS, plx/err >= 5 and dv_RVS < 5 km/s selection favours "
            "the near side of the Centre and biases R_apo (README 4.7)"}


def f_bright(mh, P):
    need = ("parallax", "parallax_error", "g", "bp_rp")
    if not all(c in mh.columns for c in need):
        return None
    s = mh[mh["mh"] < -1.5]
    pc = s["parallax"].to_numpy(float) + P["plx_zp_mas"]
    snr = pc / s["parallax_error"].to_numpy(float)
    g, c = s["g"].to_numpy(float), s["bp_rp"].to_numpy(float)
    ok = np.isfinite(snr) & (snr > P["t6_snr_min"])
    m = ok & np.isfinite(g) & np.isfinite(c)          # README 4.13 item 7: no G or BP - RP, left out
    mg = g[m] - 1.5 * (c[m] - 1.0) + 5.0 * np.log10(pc[m] / 100.0)
    return {"f_bright": float(np.mean(mg < P["t6_mg_max"])) if m.any() else None, "n_used": int(m.sum()),
            "n_no_photometry": int((ok & ~m).sum()),
            "note": "the plx/err > 5 cut favours nearer stars (README 4.8)"}


R22_M_GIANT, R22_F = 800.0, 2.5      # R22's own choices (README 4.8), not knobs


def mass_r22(n, P=None):
    return n * R22_M_GIANT * 1.0 * R22_F


def run_t6(P, counts, t5, fb):
    n = counts["lt_m1p5"]
    g = t5.get("g")
    ns = {"N(<-1.5)": n}
    if g is not None:
        ns["N(<-1.5) x (1 - g)"] = n * (1.0 - g)
    fbs = {"1 (R22)": 1.0}
    if fb and fb["f_bright"] is not None:
        fbs["computed"] = fb["f_bright"]
    rows = []
    for nk, nv in ns.items():
        for m in P["t6_m_giant"]:
            for fk, fv in fbs.items():
                for f in P["t6_f"]:
                    rows.append({"N": nk, "N_value": nv, "m_giant": m, "f_bright": fk, "f_bright_value": fv,
                                 "f": f, "mass_msun": nv * m * fv * f})
    mr = mass_r22(n, P)
    return {"table": rows, "f_bright": fb or "not computed", "r22_choices_mass": mr,
            "r22_choices_at_least_5e7": bool(mr >= P["t6_target_msun"])}


# =============================================================================================
# T4

def t4_variants(P, mh):
    """Variant [M/H] arrays over the metallicity file (with a keep mask). README 4.6."""
    base = mh["mh"].to_numpy(float)
    keep_all = np.ones(base.size, bool)
    out = [("shift +0.1", base + P["t4_shift_dex"], keep_all, None),
           ("shift -0.1", base - P["t4_shift_dex"], keep_all, None)]
    for s in P["t4_noise_dex"]:
        for r in range(P["t4_realisations"]):
            rng = rng_for(P["seed"], f"t4_noise_{s}_{r}")
            out.append((f"noise {s:g}", base + rng.normal(0.0, s, base.size), keep_all, r))
    if "teff" in mh.columns and "logg" in mh.columns:
        te, lg = mh["teff"].to_numpy(float), mh["logg"].to_numpy(float)
        jb = np.floor(base / P["t4_bin_dex"]).astype(int)
        for lo, hi in P["t4_trim_pct"]:
            keep = np.zeros(base.size, bool)
            for j in np.unique(jb[np.isfinite(base)]):
                m = jb == j
                ok = m.copy()
                for x in (te, lg):
                    a, b = np.nanpercentile(x[m], [lo, hi])
                    ok &= (x >= a) & (x <= b)
                keep |= ok
            out.append((f"trim {lo:g}-{hi:g}", base, keep, None))
    return out


def t4_elasticity(base, shifted_plus, shifted_minus, cuts=(-2.0, -1.5, -1.0), step=0.1):
    rows = {}
    for c in cuts:
        n0 = np.sum(base < c)
        npl, nmi = np.sum(shifted_plus < c), np.sum(shifted_minus < c)
        slope = (np.log10(max(np.sum(base < c + 0.2), 1)) - np.log10(max(np.sum(base < c - 0.2), 1))) / 0.4
        rows[str(c)] = {"n": int(n0), "dlnN_plus": float(np.log(npl / n0)) if n0 and npl else None,
                        "dlnN_minus": float(np.log(nmi / n0)) if n0 and nmi else None,
                        "predicted_plus": float(-step * np.log(10) * slope),
                        "predicted_minus": float(step * np.log(10) * slope), "slope_log10N_per_dex": float(slope)}
    return rows


def run_t4(P, store, ctx, mh, joined, base, t2_ok, k, grid_ok=True):
    runs = []
    rows = joined["mh_row"].to_numpy()
    for name, mhv, keep, r in t4_variants(P, mh):
        def go(name=name, mhv=mhv, keep=keep, r=r):
            rec = {"variant": name, "realisation": r}
            m_keep = mhv[keep]
            rec["counts"] = D.t1_counts(m_keep)
            rec["mass"] = mass_r22(rec["counts"]["lt_m1p5"], P)
            if t2_ok:
                df = mh.loc[keep].copy()
                df["mh"] = m_keep
                lo, hi = P["t2_mh_range"]
                arr = t2_arrays(df, lo, hi)
                for v in ("i", "ii"):
                    rec[f"sigma_{v}"] = M.fit_sigma(lik_from(arr, v, P, k), bounds=tuple(P["sigma_bounds_kpc"]))["sigma"]
            if base.get("t3_ok"):
                jk = keep[rows]
                jm = mhv[rows]
                sub = joined.loc[jk]
                prim_s = t3_samples(sub, P, jm[jk])[0]
                rec |= K.t3_ab(prim_s, rng_for(P["seed"], f"t4_t3_{name}_{r}"), P["t4_boot"], P["t3_delta"])
            return rec
        runs.append(store.cached(f"t4_{name}_{r}_K{k}".replace(" ", "_"), go))
    # aggregate per variant (README 4.6: medians and the 6-of-10 rule for the noise variants)
    variants = {}
    for name in dict.fromkeys(r_["variant"] for r_ in runs):
        rr = [x for x in runs if x["variant"] == name]
        v = {"n_realisations": len(rr), "mass": float(np.median([x["mass"] for x in rr])),
             "counts_median": {kk: float(np.median([x["counts"][kk] for x in rr])) for kk in rr[0]["counts"]}}
        if t2_ok:
            for s in ("i", "ii"):
                v[f"sigma_{s}"] = float(np.median([x[f"sigma_{s}"] for x in rr]))
        if base.get("t3_ok"):
            for kk in ("a", "b"):
                labs = [x[f"{kk}_label"] for x in rr]
                v[f"{kk}_labels"] = _count(labs)
                if len(rr) > 1:
                    v[f"{kk}_changed"] = sum(lab != base[f"{kk}_label"] for lab in labs) >= 6 * len(rr) / 10
                else:
                    v[f"{kk}_label"] = labs[0]
        variants[name] = v
    sigma_skipped = not t2_ok
    bl = {"sigma_ii": base.get("sigma_ii"), "a_label": base.get("a_label"), "b_label": base.get("b_label"),
          "mass": base["mass"]}
    check_vars = {}
    for nm_, v in variants.items():
        cv = dict(v)
        if not base.get("t3_ok"):
            cv["a_changed"] = cv["b_changed"] = False
        check_vars[nm_] = cv
    label, broken = S.t4_label(bl, check_vars, sigma_skipped, grid_ok=grid_ok)
    plus = next(x for x in runs if x["variant"] == "shift +0.1")
    flags = {}
    n0 = base["counts"]
    for s in P["t4_noise_dex"][:1]:
        med = variants[f"noise {s:g}"]["counts_median"]
        flags = {kk: bool(n0[kk] > 0 and (med[kk] / n0[kk] > 2 or med[kk] / n0[kk] < 0.5))
                 for kk in ("lt_m2", "lt_m1p5", "m2p7_to_m1p5", "lt_m1")}
    base_mh = mh["mh"].to_numpy(float)
    el = t4_elasticity(base_mh, base_mh + P["t4_shift_dex"], base_mh - P["t4_shift_dex"])
    ctx.log(f"T4: {label} {broken}")
    return {"label": label, "broken": [list(b) for b in broken], "variants": variants,
            "sigma_condition_skipped": sigma_skipped,
            "sigma_condition": "skipped (T2 data not in the files)" if sigma_skipped else (
                "evaluated" if grid_ok else S.GRID), "elasticity": el,
            "dominated_by_scatter_from_above": flags, "baseline": bl,
            "trim_computed": any(x["variant"].startswith("trim") for x in runs),
            "plus_counts": plus["counts"]}


# =============================================================================================
# main

def main(ctx):
    P = dict(PARAMS)
    if list(P["parts"]) == CHK_PARTS:
        return main_chk(ctx, P)
    if "chk" in P["parts"]:
        raise ValueError('R22-CHK runs alone: parts = ["chk"] (README 4.14)')
    if list(P["parts"]) == T2CAL_PARTS:
        return main_t2cal(ctx, P)
    if list(P["parts"]) == T2POW_PARTS:
        return main_t2pow(ctx, P)
    if "t2pow" in P["parts"]:
        raise ValueError('T2-POW runs alone: parts = ["t2pow"] (README 4.18)')
    if list(P["parts"]) == T2PC_PARTS:
        return main_t2pc(ctx, P)
    if "t2pc" in P["parts"]:
        raise ValueError('T2-PC runs alone: parts = ["t2pc"] (README 4.19)')
    if list(P["parts"]) == FWD_PARTS:
        return main_fwd(ctx, P)
    if list(P["parts"]) == FWDSC_PARTS:
        return main_fwdsc(ctx, P)
    if "fwdsc" in P["parts"]:
        raise ValueError('R22-FWD-SC runs alone: parts = ["fwdsc"] (README 4.17)')
    if "fwd" in P["parts"]:
        raise ValueError('R22-FWD runs alone: parts = ["fwd"] (README 4.16)')
    if "t2cal" in P["parts"]:
        raise ValueError('T2-CAL runs alone: parts = ["t2cal"] (README 4.15)')
    parts = set(P["parts"])
    formal = is_formal_run(ctx)
    if formal:
        low = {k: P[k] for k, v in FLOORS.items() if P[k] < v}
        if low:
            raise ValueError(f"formal run below the floors of README 4.10: {low}")
        off = {k: P[k] for k, v in FORMAL_FIXED.items() if P[k] != v}
        if off:
            raise ValueError(f"a formal run needs all parts and the pre-registered sizes: {off}")
    paths = fetch_files(ctx, P)
    try:
        mh, kin, joined, load = load_and_check(paths, P, ctx)
    except D.StopRun as e:
        rec = e.args[1] if len(e.args) > 1 else {}
        summary = {"status": f"stopped at load: {e.args[0]}", "params": P}
        ctx.save("load", rec | {"stopped": e.args[0], "params": P})
        ctx.save("summary", summary)
        ctx.log(f"STOPPED: {e.args[0]}")
        return summary
    t2_ok = not load["L2"]["t2_columns_missing"]
    lo, hi = P["t2_mh_range"]
    n_t2 = int(((mh["mh"] >= lo) & (mh["mh"] < hi)).sum())
    timing = timing_estimate(P, n_t2, ctx)
    key = run_key(P, [load["L1"][k]["md5"] for k in FILES])
    stop = float(P["stop_after_hours"]) * 3600 if P["stop_after_hours"] else None
    store = C.Store(checkpoint_root(_cache_dir(), P, ctx), key, stop)
    ctx.log(f"checkpoints ({'formal run' if formal else 'exploration'}): {store.dir}")
    try:
        files = pipeline(ctx, P, parts, store, mh, joined, load, t2_ok)
    except C.Paused as e:
        ctx.log(f"PAUSED: {e}")
        if formal:
            ctx.record_suffix = "_paused"
        return {"status": "paused", "reason": str(e), "checkpoints": checkpoint_label(store.dir), "timing": timing}
    files["summary"] |= {"timing": timing, "checkpoints": checkpoint_label(store.dir)}
    ctx.save("load", load | {"params": P})
    for name, obj in files.items():
        ctx.save(name, obj | {"params": P})
    if formal:
        finish_checkpoints(store, ctx)
        remove_paused_records(ctx)
    else:
        ctx.log(f"exploration checkpoints kept in {store.dir} (delete them when done)")
    return files["summary"]


# =============================================================================================
# R22-CHK (README 4.14, T-070): its own branch, taken before timing, the checkpoint store and any
# checkpoint handling; it writes only results/r22_chk.json (records with the suffix _chk) and never
# load.json, summary.json or t1-t6, also when a load check stops.

def main_fwdsc(ctx, P):
    """R22-FWD-SC (README 4.17, T-090): writes only results/r_fwd_sc.json (records with the suffix _fwdsc)."""
    if is_formal_run(ctx):
        off = {k: P[k] for k, v in FWDSC_REGISTERED.items() if P[k] != v}
        if P["first_download"] is not False:
            off["first_download"] = P["first_download"]
        if off:
            raise ValueError(f"a formal R22-FWD-SC run needs the registered values of README 4.17: {off}")
    ctx.record_suffix = "_fwdsc"
    try:
        paths = fetch_files(ctx, dict(P, first_download=False))      # cache only (README 4.17)
        mh, kin, joined, load = load_and_check(paths, P, ctx)
    except D.StopRun as e:
        out = {"status": "not evaluable", "reason": f"stopped at load: {e.args[0]}", "params": P}
        ctx.save("r_fwd_sc", out)
        return {"status": out["status"], "reason": out["reason"]}
    res = run_fwdsc(P, mh)
    ctx.save("r_fwd_sc", res | {"params": P})
    return {"status": res["status"], "label_all": res["label_all"], "label_calibrated": res["label_calibrated"]}


def run_fwdsc(P, mh):
    lo, hi = P["t2_mh_range"]
    arr = t2_arrays(mh, lo, hi)
    mask5 = np.abs(arr["b"]) >= P["t2b_bmin_deg"]
    k = int(P["grid_nodes"])
    rng = rng_for(P["seed"], "fwdsc")
    mhv = mh["mh"].to_numpy(float)
    keep = mhv < max(FW.THRESHOLDS)
    l, b = mh["l"].to_numpy(float)[keep], mh["b"].to_numpy(float)[keep]
    plx, err = mh["parallax"].to_numpy(float)[keep], mh["parallax_error"].to_numpy(float)[keep]
    fits, pits, tables = {}, {}, {}
    for zp in P["fwd_zp_mas"]:
        Pz = dict(P, plx_zp_mas=float(zp))
        z = f"{zp:g}"
        lik_a = lik_from(arr, "ii", Pz, k)
        sph = M.fit_sigma(lik_a)
        del lik_a
        lik_b = lik_from(arr, "ii", Pz, k, mask5)
        flat = M.fit_nm(lik_b, "flat", [M.first_start("flat", sph["sigma"])]
                        + M.random_starts(rng, "flat", int(P["fwdsc_n_random_starts"])))
        pw = M.fit_nm(lik_b, "pow", [M.first_start("pow", sph["sigma"], flat["theta"])]
                      + M.random_starts(rng, "pow", int(P["fwdsc_n_random_starts"])))
        del lik_b
        flat["at_bound"] = any(M.at_bound(v, lo_, hi_) for v, (lo_, hi_) in zip(flat["theta"], M.BOUNDS["flat"]))
        pw["at_bound"] = any(M.at_bound(v, lo_, hi_) for v, (lo_, hi_) in zip(pw["theta"], M.BOUNDS["pow"]))
        dens = {"sph": ("sph", [sph["sigma"]], None), "flat": ("flat", flat["theta"], mask5),
                "pow": ("pow", pw["theta"], mask5)}
        fits[z] = {"sph": sph, "flat": flat, "pow": pw}
        for name, (model, theta, msk) in dens.items():
            a = arr if msk is None else {kk: v[msk] for kk, v in arr.items() if isinstance(v, np.ndarray)}
            pit = FW.pit_values(a["l"], a["b"], a["parallax"], a["parallax_error"], a["g"], a["bp_rp"], model, theta,
                                float(zp), float(P["R0_kpc"]), k=k, dmin=P["grid_dmin_kpc"], dmax=P["grid_dmax_kpc"])
            pits[f"{name}_zp{z}"] = FW.pit_summary(pit, float(P["fwdsc_pit_dmax"]))
            p3, pc = FW.inside_probabilities(l, b, plx, err, model, theta, float(zp), float(P["fwd_R0_kpc"]),
                                             float(P["fwd_rgc_kpc"]), k=k, R0_density=float(P["R0_kpc"]),
                                             dmin=P["grid_dmin_kpc"], dmax=P["grid_dmax_kpc"])
            tables[f"{name}_zp{z}"] = {"r3d": FW.expected_counts(mhv[keep], p3),
                                       "rcyl": FW.expected_counts(mhv[keep], pc)}
    lo_w, hi_w = P["fwd_window"]
    zs = [f"{zp:g}" for zp in P["fwd_zp_mas"]]

    def flagged(n, z):                      # README 4.17: at a bound or not converged
        f = fits[z][n]
        return bool(f.get("at_bound")) or (n != "sph" and not f.get("converged", True))

    def gate(names):
        if not names:
            return "no calibrated prior", {}
        per = {n: FW.window_label([tables[f"{n}_zp{z}"]["rcyl"]["-1.5"]["expected"] for z in zs], lo_w, hi_w)
               for n in names}
        by_zp = {z: [tables[f"{n}_zp{z}"]["rcyl"]["-1.5"]["expected"] for n in names] for z in zs}
        label = FW.density_gate(per, by_zp, lo_w, hi_w)
        any_flagged = any(flagged(n, z) for n in names for z in zs)     # conservative (README 4.17)
        if any_flagged and not label.startswith("undetermined"):
            label += " (rests on an at-bound or unconverged fit)"
        return label, per

    names = ["sph", "flat", "pow"]
    label_all, per_all = gate(names)
    cal = [n for n in names if all(pits[f"{n}_zp{z}"]["calibrated"] for z in zs)]
    label_cal, per_cal = gate(cal)
    return {"status": "evaluated", "label_all": label_all, "label_calibrated": label_cal, "calibrated_densities": cal,
            "per_density_all": per_all, "per_density_calibrated": per_cal,
            "flagged_fits": {z: [n for n in names if flagged(n, z)] for z in zs},
            "fits": fits, "pit": pits, "tables": tables, "n_t2a": int(arr["l"].size), "n_t2b": int(mask5.sum())}


def main_fwd(ctx, P):
    """R22-FWD (README 4.16, T-072): writes only results/r_fwd.json (records with the suffix _fwd)."""
    if is_formal_run(ctx):
        off = {k: P[k] for k, v in FWD_REGISTERED.items() if P[k] != v}
        if P["first_download"] is not False:
            off["first_download"] = P["first_download"]
        if off:
            raise ValueError(f"a formal R22-FWD run needs the registered fwd_* values of README 4.16: {off}")
    ctx.record_suffix = "_fwd"
    try:
        paths = fetch_files(ctx, dict(P, first_download=False))      # cache only (README 4.16)
        mh, kin, joined, load = load_and_check(paths, P, ctx)
    except D.StopRun as e:
        out = {"status": "not evaluable", "reason": f"stopped at load: {e.args[0]}", "params": P}
        ctx.save("r_fwd", out)
        return {"status": out["status"], "reason": out["reason"]}
    res = run_fwd(P, mh)
    ctx.save("r_fwd", res | {"params": P})
    return {"status": res["status"], "label": res["label"]}


def run_fwd(P, mh):
    mhv = mh["mh"].to_numpy(float)
    l, b = mh["l"].to_numpy(float), mh["b"].to_numpy(float)
    if "parallax" not in mh.columns or "parallax_error" not in mh.columns:
        return {"status": "not evaluable", "label": "not evaluable", "reason": "no parallaxes in the files"}
    plx, err = mh["parallax"].to_numpy(float), mh["parallax_error"].to_numpy(float)
    keep = mhv < max(FW.THRESHOLDS)
    tables = {}
    for name, (model, theta) in P["fwd_densities"].items():
        for zp in P["fwd_zp_mas"]:
            p3, pc = FW.inside_probabilities(l[keep], b[keep], plx[keep], err[keep], model, theta, float(zp),
                                             float(P["fwd_R0_kpc"]), float(P["fwd_rgc_kpc"]), k=int(P["grid_nodes"]),
                                             R0_density=float(P["fwd_R0_density_kpc"]))
            tables[f"{name}_zp{zp:g}"] = {"r3d": FW.expected_counts(mhv[keep], p3),
                                          "rcyl": FW.expected_counts(mhv[keep], pc)}
    lo, hi = P["fwd_window"]
    per_density = {}
    for name in P["fwd_densities"]:
        vals = [tables[f"{name}_zp{zp:g}"]["rcyl"]["-1.5"]["expected"] for zp in P["fwd_zp_mas"]]
        per_density[name] = {"expected_below_m1.5_rcyl": vals, "label": FW.window_label(vals, lo, hi)}
    by_zp = {f"{zp:g}": [tables[f"{name}_zp{zp:g}"]["rcyl"]["-1.5"]["expected"] for name in P["fwd_densities"]]
             for zp in P["fwd_zp_mas"]}
    label = FW.density_gate({k: v["label"] for k, v in per_density.items()}, by_zp, lo, hi)
    spread = {zp: {"min": min(v), "max": max(v)} for zp, v in by_zp.items()}
    return {"status": "evaluated", "label": label, "per_density": per_density, "spread_over_densities": spread,
            "tables": tables, "n_stars_counted": int(keep.sum())}


def check_chk_params(P):
    off = {k: P[k] for k, v in CHK_REGISTERED.items() if P[k] != v}
    if P["first_download"] is not False:
        off["first_download"] = P["first_download"]
    b = P["chk_boot"]
    if not (isinstance(b, int) and not isinstance(b, bool) and b >= CHK_BOOT_FLOOR):
        off["chk_boot"] = b
    if off:
        raise ValueError(f"a formal R22-CHK run needs the registered chk_* values of README 4.14: {off}")


def main_chk(ctx, P):
    if is_formal_run(ctx):
        check_chk_params(P)
    ctx.record_suffix = "_chk"
    try:
        paths = fetch_files(ctx, dict(P, first_download=False))      # cache only (README 4.14)
        mh, kin, joined, load = load_and_check(paths, P, ctx)
        if load["L2"]["kin_missing_t3"]:
            raise D.StopRun(f"L2: the kinematics file lacks {load['L2']['kin_missing_t3']}")
    except D.StopRun as e:
        out = {"status": "not evaluable", "reason": f"stopped at load: {e.args[0]}", "params": P}
        ctx.save("r22_chk", out)
        ctx.log(f"R22-CHK not evaluable: {e.args[0]}")
        return {"status": out["status"], "reason": out["reason"]}
    res = run_chk(P, ctx, mh, joined, load)
    ctx.save("r22_chk", res | {"params": P})
    return {"status": res["status"], "curve_label": res["curve"]["label"]["label"],
            "subset_label": res["counts"]["subset"]["label"], "frame": res["frame"]["label"]}


def run_chk(P, ctx, mh, joined, load):
    mhv_all = mh["mh"].to_numpy(float)
    l_all, b_all = mh["l"].to_numpy(float), mh["b"].to_numpy(float)
    rows = joined["mh_row"].to_numpy()
    mhv = joined["mh"].to_numpy(float)
    f = K.ratio(joined["jr"], joined["jphi"], joined["jz"])
    rapo = joined["rapo"].to_numpy(float)
    have_pos = all(c in joined.columns for c in ("x", "y", "z"))
    # frame test (README 4.14)
    if have_pos:
        fr = X.frame_test(joined["x"].to_numpy(float), joined["y"].to_numpy(float), joined["z"].to_numpy(float),
                          l_all[rows], b_all[rows], float(P["R0_kpc"]), frange(P["chk_frame_r0_grid"]),
                          float(P["chk_frame_tol_deg"]))
    else:
        fr = {"label": "unclear", "accepted": None, "chosen_form": None, "reason": "no x, y, z in the file"}
    form = fr["chosen_form"]
    if form is not None:
        r3, rc = X.galcen_radii(joined["x"], joined["y"], joined["z"], form)
    rgc = float(P["chk_rgc_kpc"])
    # Part A
    lo, hi = P["t3_rapo_kpc"]
    prim = (rapo > lo) & (rapo < hi)
    allr = np.ones_like(prim)
    plx = mh["parallax"].to_numpy(float)[rows] if "parallax" in mh.columns else np.full(len(joined), np.nan)
    err = mh["parallax_error"].to_numpy(float)[rows] if "parallax_error" in mh.columns else np.full(len(joined), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        snr_ok = (plx / err) >= 5.0
    spec = {"V0": (prim, "mean"), "V1": (prim, "median"), "V2": (prim, "pixel"), "V3": (allr, "mean"),
            "V4": (rapo < 5.0, "mean"), "V7": (prim & snr_ok, "mean"), "V8": (allr, "median")}
    if form is not None:
        spec |= {"V5": (r3 < rgc, "mean"), "V6": (rc < rgc, "mean"), "V9": (r3 < rgc, "median")}
    bl = X.bins(P["t3_bin_centers"], P["t3_bin_width"], P["chk_extra_bin"])
    edges = frange(P["chk_rapo_pixels"])
    tables, points = {}, {}
    ok_f = np.isfinite(f) & np.isfinite(mhv)
    for v in X.VARIANTS:
        if v not in spec:
            tables[v] = "not computable (frame unclear)"
            points[v] = None
            continue
        sample, kind = spec[v]
        sample = sample & ok_f
        tables[v] = X.variant_values(mhv, f, rapo, sample, kind, bl, edges, int(P["chk_pixel_min"]),
                                     rng_for(P["seed"], f"chk_{v}"), int(P["chk_boot"]),
                                     P["t3_bin_centers"], P["t3_bin_width"])
        tables[v] = {"sample_n": int(sample.sum()), "statistic": kind, "bins": tables[v]}
        points[v] = X.point_values(tables[v]["bins"])
    clabel = X.curve_label(points, float(P["chk_tol"]))
    # Part B
    c = {"S0": X.counts(mhv_all), "S1": X.counts(mhv)}
    if form is not None:
        c["S2"] = X.counts(mhv[r3 < rgc])
        c["S3"] = X.counts(mhv[rc < rgc])
        c["S4"] = X.scaled_counts(c["S0"], c["S2"], c["S1"])
        c["S5"] = X.scaled_counts(c["S0"], c["S3"], c["S1"])
    else:
        c.update({k: None for k in X.FRAME_SAMPLES})
    plx_all = mh["parallax"].to_numpy(float) if "parallax" in mh.columns else np.full(len(mh), np.nan)
    err_all = mh["parallax_error"].to_numpy(float) if "parallax_error" in mh.columns else np.full(len(mh), np.nan)
    with np.errstate(invalid="ignore", divide="ignore"):
        c["S6"] = X.counts(mhv_all[(plx_all / err_all) >= 5.0])
    m3, mc, no_plx, le0 = X.s7_masks(l_all, b_all, plx_all, float(P["plx_zp_mas"]), float(P["R0_kpc"]), rgc)
    c["S7r"] = X.counts(mhv_all[m3])
    c["S7R"] = X.counts(mhv_all[mc])
    s7_excluded = {"no_parallax": X.counts(mhv_all[no_plx]), "plx_corr_le_0": X.counts(mhv_all[le0])}
    labels = X.statement_labels(c)
    subset = X.subset_label(labels)
    out = {"status": "evaluated",
           "not_testable": {"other_mh_column": "not testable (not in the files): only mh_xgboost_rgb",
                            "dv_rvs_cut": "not testable (not in the files): no RVS-error column"},
           "columns": {"mh": load["L2"]["columns_mh"], "kin": load["L2"]["columns_kin"]},
           "frame": fr,
           "curve": {"r22_points": {"A": {"bin": list(P["chk_extra_bin"]), "r22": X.POINT_A[1]},
                                    "B": {"bin_centre": X.POINT_B[0], "r22": X.POINT_B[1]}},
                     "figure_readings_approx": {"-1.0": 0.68, "-0.6": 0.95, "-1.3 (Fig. 6 caption, paraphrase)": 0.3},
                     "variants": tables, "points": points, "label": clabel},
           "counts": {"samples": c, "s7_excluded": s7_excluded, "statements": labels, "subset": subset},
           "diagnostics": {"s7_n_no_parallax_lt_m1": int((no_plx & (mhv_all < -1.0)).sum()),
                           "s7_n_plx_corr_le0_lt_m1": int((le0 & (mhv_all < -1.0)).sum())}}
    ctx.log(f"R22-CHK: frame {fr['label']}; curve {clabel['label']} {clabel['variants']}; subset {subset['label']}")
    return out


def pipeline(ctx, P, parts, store, mh, joined, load, t2_ok):
    files = {}
    need_t3 = "t3" in parts or "t4" in parts
    early = {}

    def before_data():
        # README 4.10 order: ... T2a/T2b mocks, T3 w0 mocks -> T1 -> T2a data fit
        if need_t3:
            early["w0"] = t3_w0(P, store, joined, mh, load)
        counts = D.t1_counts(mh["mh"].to_numpy(float))
        early["counts"] = counts
        early["t1"] = D.t1_labels(counts) | {"counts": counts}
        ctx.log(f"T1: {counts} -> {early['t1']['summary']}")

    if t2_ok and ("t2" in parts or "t4" in parts):
        t2 = run_t2(P, store, ctx, mh, load, before_data)
        files["t2"] = t2
    else:
        before_data()
        if t2_ok:
            t2 = t2_missing_record("not run (parts)")
        else:
            t2 = t2_missing_record()
            files["t2"] = t2
    counts, t1 = early["counts"], early["t1"]
    files["t1"] = t1
    t3 = run_t3(P, store, ctx, joined, load, early.get("w0")) if need_t3 else None
    if t3 is not None:
        files["t3"] = t3
    t5 = run_t5(P, joined, load)
    files["t5"] = t5
    fb = f_bright(mh, P) if t2_ok else None
    files["t6"] = run_t6(P, counts, t5, fb)
    conv = t2["grid_check"]["converged"] if (t2_ok and "grid_check" in t2) else {"i": True, "ii": True}
    grid_ok = bool(conv["ii"])        # version (ii) drives T2a's population label, T2b and T4's sigma
    t4 = None
    if "t4" in parts:
        base = {"counts": counts, "mass": mass_r22(counts["lt_m1p5"], P),
                "sigma_ii": t2["t2a"]["fits"]["ii"]["sigma"] if t2_ok else None,
                "t3_ok": t3 is not None and "missing" not in t3,
                "a_label": t3["a_label"] if t3 else None, "b_label": t3["b_label"] if t3 else None}
        k = t2["grid_check"]["nodes"] if t2_ok else int(P["grid_nodes"])
        t4 = run_t4(P, store, ctx, mh, joined, base, t2_ok, k, grid_ok=grid_ok)
        files["t4"] = t4
    # reason codes (README 4.12 item 4); the web page maps them to English and Chinese text
    pending = [f"grid_not_converged_{v}" for v in ("i", "ii") if not conv[v]]
    rep = S.reading_reproduction(t1["summary"], t2["t2a"]["reproduction_label"],
                                 t3["a_label"] if t3 else "undetermined", t3["b_label"] if t3 else "undetermined")
    rob = S.reading_robustness(t2["t2a"]["population_label"], t2["t2b"]["f5_label"],
                               t4["label"] if t4 else "undetermined", t5["g_label"], t5["a5_label"])
    files["summary"] = {
        "status": "complete", "parts": sorted(parts),
        "labels": {"T1": t1["summary"], "T1_abstract_fraction": t1["abstract_fraction_label"],
                   "T2a_reproduction": t2["t2a"]["reproduction_label"], "T2a_population": t2["t2a"]["population_label"],
                   "T2b_shape": t2["t2b"]["shape_label"], "T2b_f5": t2["t2b"]["f5_label"],
                   "T3a": t3["a_label"] if t3 else None, "T3b": t3["b_label"] if t3 else None,
                   "T3c": t3["c_label"] if t3 else None, "T4": t4["label"] if t4 else None,
                   "T5_g": t5["g_label"], "T5_a5": t5["a5_label"],
                   "T6_r22_at_least_5e7": files["t6"]["r22_choices_at_least_5e7"]},
        "reading_reproduction": {"label": rep[0], "tests": rep[1], "pending_amendment": bool(pending)},
        "reading_robustness": {"label": rob[0], "tests": rob[1], "pending_amendment": bool(pending)},
        "pending_amendment": pending,
    }
    return files


def run_key(P, data_ids):
    """Checkpoint key: the effective PARAMS minus run-only keys, the helper modules and run.py without
    its PARAMS literal, and the data checksums (README section 8: resetting first_download keeps it)."""
    return C.checkpoint_key({k: v for k, v in P.items() if k not in _RUN_ONLY},
                            [HERE / f for f in ("data012.py", "model012.py", "kin012.py", "stats012.py",
                                                "store012.py")], data_ids, params_source=HERE / "run.py")


def is_formal_run(ctx):
    """True for `astrolab run` (writes results/), False for `astrolab explore` (explore/<date>-<tag>/)."""
    return (getattr(ctx, "max_save_bytes", None) is None
            and Path(ctx.results).resolve() == (HERE / "results").resolve())


def checkpoint_label(path):
    """The checkpoint folder relative to the astrolab cache directory, as recorded in results/:
    an absolute path would put the local user name into committed files (tests/test_site.py)."""
    try:
        return Path(path).relative_to(Path(_cache_dir())).as_posix()
    except ValueError:
        return Path(path).name


def checkpoint_root(cache_dir, P, ctx):
    """Formal runs: <cache>/<subdir>; explorations: <cache>/<subdir>/explore/<date>-<tag>, so an
    exploration never reads or deletes the formal run's checkpoints."""
    root = Path(cache_dir) / P["checkpoint_subdir"]
    if not is_formal_run(ctx):
        root = root / "explore" / Path(ctx.results).name
    return root


def finish_checkpoints(store, ctx):
    """Once every result is written, the run's checkpoint folder is deleted, and so are stale key
    folders directly under the formal root; explore/ is left alone."""
    import shutil
    size = store.size_bytes()
    ok = store.remove_all()
    ctx.log(f"checkpoints {'removed' if ok else 'could NOT be removed'}: {store.dir} ({size / 1024 ** 2:.1f} MB)")
    root = store.dir.parent
    if root.is_dir():
        for d in sorted(root.iterdir()):
            if d.is_dir() and d.name != "explore" and re.fullmatch(r"[0-9a-f]{20}", d.name):
                shutil.rmtree(d, ignore_errors=True)
    return ok


def remove_paused_records(ctx):
    """A completed formal run supersedes the records of an earlier paused attempt."""
    removed = []
    for name in ("provenance_paused.json", "run_info_paused.json"):
        p = Path(ctx.results) / name
        if p.exists():
            p.unlink()
            removed.append(name)
    return removed


# =============================================================================================
# T2-CAL (README 4.15, T-069): its own branch, dispatched at the top of main(). It writes only
# results/t2cal.json (records with the suffix _t2cal) and never load.json, summary.json, t1-t6 or
# r22_chk.json. StopRun and check failures are saved as "not evaluable"; unexpected exceptions propagate.

class T2calStop(Exception):
    """A T2-CAL record check failed (saved as not evaluable)."""


def check_t2cal_params(P):
    off = {k: P[k] for k, v in T2CAL_REGISTERED.items() if P[k] != v}
    off |= {k: P[k] for k, v in FORMAL_FIXED.items() if k != "parts" and P[k] != v}
    if P["first_download"] is not False:
        off["first_download"] = P["first_download"]
    if off:
        raise ValueError(f"a formal T2-CAL run needs the registered t2cal_* and FORMAL_FIXED values of README 4.15: {off}")


def t2cal_root(P, ctx):
    """Formal: <cache>/<subdir>/t2cal; explorations: <cache>/<subdir>/explore/<name>/t2cal."""
    return checkpoint_root(_cache_dir(), P, ctx) / "t2cal"


def t2cal_key(P, data_ids):
    return C.checkpoint_key({k: v for k, v in P.items() if k not in _RUN_ONLY},
                            [HERE / f for f in ("data012.py", "model012.py", "kin012.py", "stats012.py",
                                                "store012.py", "t2cal012.py")], data_ids,
                            params_source=HERE / "run.py")


def main_t2cal(ctx, P):
    if is_formal_run(ctx):
        check_t2cal_params(P)           # raises before anything is read: nothing is written
    ctx.record_suffix = "_t2cal"
    try:
        paths = fetch_files(ctx, dict(P, first_download=False))      # cache only (README 4.15)
        mh, kin, joined, load = load_and_check(paths, P, ctx)
        if load["L2"]["t2_columns_missing"]:
            raise D.StopRun(f"L2: T2 columns missing: {load['L2']['t2_columns_missing']}")
        rec = t2cal_records(ctx, P)
    except (D.StopRun, T2calStop) as e:
        out = {"status": "not evaluable", "reason": f"stopped: {e.args[0]}", "params": P}
        ctx.save("t2cal", out)
        ctx.log(f"T2-CAL not evaluable: {e.args[0]}")
        return {"status": out["status"], "reason": out["reason"]}
    store = C.Store(t2cal_root(P, ctx), t2cal_key(P, [load["L1"][k]["md5"] for k in FILES]),
                    float(P["stop_after_hours"]) * 3600 if P["stop_after_hours"] else None)
    ctx.log(f"T2-CAL checkpoints: {checkpoint_label(store.dir)}")
    try:
        res = run_t2cal(P, ctx, store, mh, load, rec)
    except C.Paused as e:
        out = {"status": "paused", "reason": str(e), "checkpoints": checkpoint_label(store.dir),
               "progress": {"computed_this_session": store.computed}, "params": P}
        ctx.save("t2cal", out)
        ctx.log(f"T2-CAL PAUSED: {e}")
        return {"status": "paused", "reason": str(e)}
    except T2calStop as e:       # a record check inside the run (e.g. an empty mock set)
        out = {"status": "not evaluable", "reason": f"stopped: {e.args[0]}", "params": P}
        ctx.save("t2cal", out)
        ctx.log(f"T2-CAL not evaluable: {e.args[0]}")
        return {"status": out["status"], "reason": out["reason"]}
    res["checkpoints"] = checkpoint_label(store.dir)
    ctx.save("t2cal", res | {"params": P})
    size = store.size_bytes()
    ok = store.remove_all()        # README 4.15: the t2cal key folder is deleted after a complete run
    ctx.log(f"T2-CAL checkpoints {'removed' if ok else 'could NOT be removed'} ({size / 1024 ** 2:.1f} MB)")
    return {"status": res["status"], "labels": res["labels"]}


def t2_record_path():
    """The committed formal T2 record (results/t2.json); tests patch this."""
    return HERE / "results" / "t2.json"


def t2cal_records(ctx, P):
    """The formal T2 record the calibration refers to (README 4.15 'Seen before' and 'Common settings')."""
    import json
    p = Path(t2_record_path())
    if not p.exists():
        raise T2calStop("records: results/t2.json missing")
    t2 = json.loads(p.read_text(encoding="utf-8"))
    try:
        ext = [t2["mocks"]["extinction"]["a"], t2["mocks"]["extinction"]["b_d"]]
        rec = {"ext": ext, "sigma_hat_ii": float(t2["t2a"]["fits"]["ii"]["sigma"]),
               "formal_median_ii": float(t2["t2a"]["mock_bias"]["ii"]["median_sigma"]),
               "flat_sigma": float(t2["t2b"]["data"]["flat"]["theta"][0]),
               "q_hat": float(t2["t2b"]["data"]["flat"]["theta"][1])}
    except (KeyError, TypeError, IndexError) as e:
        raise T2calStop(f"records: t2.json lacks {e}") from None
    if [float(x) for x in ext] != [float(x) for x in P["t2cal_ext"]]:
        raise T2calStop(f"records: t2.json extinction {ext} differs from t2cal_ext {P['t2cal_ext']}")
    # every PARAMS entry that the formal T2 depended on must equal the formal run's (not run-only keys, and not
    # the keys added after it: LATER_PREFIXES)
    tp = t2.get("params")
    if not isinstance(tp, dict):
        raise T2calStop("records: t2.json has no params")
    diff = {k: (P[k], tp.get(k, "<missing>")) for k in P
            if k not in _RUN_ONLY and not k.startswith(LATER_PREFIXES) and tp.get(k, "<missing>") != P[k]}
    if diff:
        raise T2calStop(f"records: PARAMS differ from the formal run's t2.json params: {diff}")
    return rec


def _timed(fn):
    import time
    t0 = time.perf_counter()
    out = fn()
    out["secs"] = time.perf_counter() - t0
    return out


def t2cal_fit_a(P, k, gen):
    def run():
        sim = gen()
        out = {v: M.fit_sigma(lik_from_sim(sim, v, P, k), bounds=tuple(P["sigma_bounds_kpc"]))["sigma"]
               for v in ("i", "ii")}
        out["colour"] = M.colour_stats(sim["b"], sim["bp_rp"]).tolist()
        return out
    return lambda: _timed(run)


def t2cal_fit_b(P, k, gen, rng):
    def run():
        sim = gen()
        s1 = M.step1(lik_from_sim(sim, "ii", P, k), rng, n_starts=P["t2b_starts"], profile=False)
        return {"q": float(s1["flat"]["theta"][1]), "sigma_flat": float(s1["flat"]["theta"][0]),
                "sigma_sph": float(s1["sph"]["sigma"])}
    return lambda: _timed(run)


def _set(store, P, mi, k, kind, tag_, n, n_target, sigma, q, bmin=0.0, completeness=False):
    """One mock set, each mock checkpointed by name (deterministic stream per mock)."""
    out = []
    for i in range(n):
        name = f"t2cal_{tag_}"
        gen = gen_sim(P, mi, name, i, n_target, sigma, q, bmin, completeness)
        if kind == "a":
            fit = t2cal_fit_a(P, k, gen)
        else:
            fit = t2cal_fit_b(P, k, gen, rng_for(P["seed"], f"{name}_{i}_starts"))
        out.append(store.cached(f"{name}_{i}_K{k}", fit))
    return out


def _ppc_mocks(P, mi, tag_, n, n_target, sigma, q, bmin):
    cols = []
    for i in range(n):
        sim = gen_sim(P, mi, f"t2cal_{tag_}", i, n_target, sigma, q, bmin)()
        cols.append(T.ppc_columns(sim["l"], sim["b"], sim["plx"], sim["g"], sim["bp_rp"]))
    return cols


def _summ(store_list, key, what=""):
    s_ = T.set_summary([m[key] for m in store_list])
    if s_["n"] == 0:
        raise T2calStop(f"set {what or key} empty")
    return s_


def run_t2cal(P, ctx, store, mh, load, rec):
    lo, hi = P["t2_mh_range"]
    arr = t2_arrays(mh, lo, hi)
    n = int(arr["l"].size)
    bmin = float(P["t2b_bmin_deg"])
    m5 = np.abs(arr["b"]) >= bmin
    nb5 = int(m5.sum())
    lf, errs, mrec = mock_inputs(mh, P)
    mi = {"lf": lf, "errs": errs, "ext": tuple(float(x) for x in P["t2cal_ext"]), "declared": sim_cuts(load)}
    k = int(P["grid_nodes"])
    good, bad = float(P["t2cal_ks_good"]), float(P["t2cal_ks_bad"])
    data_stats = M.colour_stats(arr["b"], arr["bp_rp"])
    out = {"status": "evaluated", "sample": {"n": n, "n_b_ge_5": nb5}, "records": rec, "mock_inputs": mrec}
    spent = 0.0

    # --- Part A: the sigma grid
    sg = [float(x) for x in P["t2cal_sigma_grid"]]
    A = {}
    for sv in sg:
        A[sv] = _set(store, P, mi, k, "a", f"sigma_{sv:g}", int(P["t2cal_n_sigma"]), n, sv, 1.0)
        spent += sum(m["secs"] for m in A[sv])
    a_sets = {}
    for sv in sg:
        col = np.nanmedian(np.array([m["colour"] for m in A[sv]], float), axis=0)
        a_sets[f"{sv:g}"] = {"ii": _summ(A[sv], "ii", f"sigma {sv:g} (ii)"), "i": _summ(A[sv], "i", f"sigma {sv:g} (i)"),
                             "n_at_bound_ii": int(sum(M.at_bound(m["ii"], *P["sigma_bounds_kpc"]) for m in A[sv])),
                             "colour_ssd_vs_data": M.colour_ssd(col, data_stats)}
    beltA = T.belt(sg, [a_sets[f"{sv:g}"]["ii"] for sv in sg], rec["sigma_hat_ii"], "pct")
    beltA_n = T.belt(sg, [a_sets[f"{sv:g}"]["ii"] for sv in sg], rec["sigma_hat_ii"], "normal")
    rep_med = a_sets[f"{sg[0]:g}"]["ii"]["median"] if sg[0] == 2.7 else None
    check_b = rep_med is not None and abs(rep_med - rec["formal_median_ii"]) <= float(P["t2cal_rep_tol_kpc"])
    checks_a = None if beltA["monotone"] else "non-monotone calibration"
    global_b = None if check_b else "replication"
    out["part_a"] = {"sets": a_sets, "belt_pct": beltA, "belt_normal": beltA_n,
                     "check_a": beltA["monotone"], "check_b": {"passed": bool(check_b), "median_2_7": rep_med,
                                                               "formal_median": rec["formal_median_ii"]}}
    sig_pt = beltA.get("point")
    closeA = None
    if global_b is None and checks_a is None and sig_pt is not None:
        cs = _set(store, P, mi, k, "a", "sclose", int(P["t2cal_n_close"]), n, sig_pt, 1.0)
        spent += sum(m["secs"] for m in cs)
        med = _summ(cs, "ii", "Part A closure")
        closeA = abs(med["median"] - rec["sigma_hat_ii"]) <= float(P["t2cal_close_tol"][0])
        out["part_a"]["closure"] = {"sigma": sig_pt, "summary": med, "passed": bool(closeA)}

    if global_b is not None:
        labs = {lab: f"not evaluable ({global_b})" for lab in ("sigma_true", "f5", "q_true")}
        out["labels"] = labs
        out["status"] = "not evaluable (replication)"
        return out

    # --- Part B: the q grid
    kappa = (sig_pt / rec["sigma_hat_ii"]) if sig_pt is not None else (2.7 / rec["formal_median_ii"])
    sig_q = rec["flat_sigma"] * kappa
    qg = [float(x) for x in P["t2cal_q_grid"]]
    n_full = int(P["t2cal_n_q"])
    first = _set(store, P, mi, k, "b", f"q_{qg[0]:g}", min(10, n_full), nb5, sig_q, qg[0], bmin)
    if store.has("t2cal_reduction"):
        dec = store.get("t2cal_reduction")
    else:
        per_b = float(np.mean([m["secs"] for m in first]))
        dec = T.reduction_decision(spent + sum(m["secs"] for m in first), per_b, len(qg), n_full,
                                   int(P["t2cal_n_close"]), int(P["t2cal_n_comp"]), int(P["t2cal_n_reduced"]),
                                   len(P["t2cal_comp_q"]), float(P["t2cal_reduce_h"]), done_b=len(first))
        dec["per_b_mock_s"] = per_b
        store.put("t2cal_reduction", dec)
    nb = int(dec["n_b"])
    n_close_b = int(dec["n_close_b"])
    n_comp = int(dec["n_comp"])
    band_b = "normal" if dec["reduced"] else "pct"
    B = {qv: _set(store, P, mi, k, "b", f"q_{qv:g}", nb, nb5, sig_q, qv, bmin) for qv in qg}
    spent += sum(m["secs"] for qv in qg for m in B[qv])
    b_sets = {f"{qv:g}": {"q": _summ(B[qv], "q", f"q {qv:g}"), "sigma_flat": _summ(B[qv], "sigma_flat", f"q {qv:g}")}
              for qv in qg}
    beltB = T.belt(qg, [b_sets[f"{qv:g}"]["q"] for qv in qg], rec["q_hat"], "pct")
    beltB_n = T.belt(qg, [b_sets[f"{qv:g}"]["q"] for qv in qg], rec["q_hat"], "normal")
    beltB_use = beltB_n if dec["reduced"] else beltB
    q_pt = beltB_use.get("point")
    checks_b = None if beltB_use["monotone"] else "non-monotone calibration"
    out["part_b"] = {"sigma_q": sig_q, "kappa": kappa, "reduction": dec, "n_per_set": nb, "band_for_labels": band_b,
                     "sets": b_sets, "belt_pct": beltB, "belt_normal": beltB_n, "check_a": beltB_use["monotone"]}
    closeB = None
    check_c = None
    if checks_b is None and q_pt is not None:
        cq = _set(store, P, mi, k, "b", "qclose", n_close_b, nb5, sig_q, q_pt, bmin)
        spent += sum(m["secs"] for m in cq)
        sq = _summ(cq, "q", "Part B closure")
        sf = _summ(cq, "sigma_flat", "Part B closure")
        closeB = abs(sq["median"] - rec["q_hat"]) <= float(P["t2cal_close_tol"][1])
        check_c = abs(sf["median"] / rec["flat_sigma"] - 1.0) <= float(P["t2cal_sigq_tol"])
        ratio = float(np.nanmedian([sig_q / m["sigma_flat"] for m in cq]))
        out["part_b"]["closure"] = {"q": q_pt, "q_summary": sq, "sigma_flat_summary": sf, "passed": bool(closeB),
                                    "check_c": {"passed": bool(check_c), "median_sigma_flat": sf["median"]}}
        out["f5_flat_reported"] = {"sigma_fl": rec["flat_sigma"] * ratio, "q": q_pt,
                                   "f5": M.f5_flat(rec["flat_sigma"] * ratio, q_pt)}
    elif checks_b is None:
        near = min((qg[0], qg[-1]), key=lambda qv: abs(qv - rec["q_hat"]))      # the grid end nearest q-hat
        sf = b_sets[f"{near:g}"]["sigma_flat"]
        out["part_b"]["check_c_no_point"] = {"grid_end": near, "median_sigma_flat": sf["median"],
                                             "within_tol": abs(sf["median"] / rec["flat_sigma"] - 1.0)
                                             <= float(P["t2cal_sigq_tol"])}

    # --- the completeness arm
    comp_qs = [float(x) for x in P["t2cal_comp_q"]]
    if dec["comp_q"] != "all":
        comp_qs = comp_qs[:1]
    comp = {}
    for qv in comp_qs:
        cs = _set(store, P, mi, k, "b", f"qc{qv:.1f}", n_comp, nb5, sig_q, qv, bmin, completeness=True)
        spent += sum(m["secs"] for m in cs)
        sm = _summ(cs, "q", f"completeness q {qv:.1f}")
        lb = (sm["median"] - T.Z95 * T.MAD_TO_SIGMA * sm["mad"]) if dec["reduced"] else sm["p2_5"]
        comp[f"{qv:g}"] = {"summary": sm, "lower_bound": lb}
    comp_ok = rec["q_hat"] < comp[f"{comp_qs[0]:g}"]["lower_bound"]
    out["completeness_arm"] = {"sets": comp, "data_below_q1_lower_bound": bool(comp_ok)}

    # --- f5 (calibrated, spherical)
    if beltA["monotone"]:
        f_lo, f_hi = T.f5_interval(M.f5_sph, beltA["lower"], beltA["upper"])
        out["f5"] = {"point": (M.f5_sph(sig_pt) if sig_pt is not None else None), "lower": f_lo, "upper": f_hi}
    # --- PPCs (their generation time counts in compute_hours, README 4.18 (3))
    import time
    t_ppc = time.perf_counter()
    data_all = T.ppc_columns(arr["l"], arr["b"], arr["parallax"], arr["g"], arr["bp_rp"])
    data_5 = {kk: v[m5] for kk, v in data_all.items()}
    npp = int(P["t2cal_n_ppc"])
    s_ppc = sig_pt if sig_pt is not None else 2.7 * rec["sigma_hat_ii"] / rec["formal_median_ii"]
    sph = T.ppc(data_all, _ppc_mocks(P, mi, "ppcs", npp, n, s_ppc, 1.0, 0.0), T.PPC_JUDGED_SPH,
                T.PPC_B_BINS_SPH, good, bad, per_bin_plx=True) | {"sigma": s_ppc}
    flat = None
    if q_pt is not None:
        flat = T.ppc(data_5, _ppc_mocks(P, mi, "ppcf", npp, nb5, sig_q, q_pt, bmin), T.PPC_JUDGED_FLAT,
                     T.PPC_B_BINS_FLAT, good, bad) | {"sigma": sig_q, "q": q_pt}
    # the yardstick pools every mock of the 3.0 and 3.3 sets, regenerated from their streams (no fits)
    na = int(P["t2cal_n_sigma"])
    y30 = [m["plx"] for m in _ppc_mocks(P, mi, "sigma_3", na, n, 3.0, 1.0, 0.0)] if 3.0 in sg else None
    y33 = [m["plx"] for m in _ppc_mocks(P, mi, "sigma_3.3", na, n, 3.3, 1.0, 0.0)] if 3.3 in sg else None
    yard = (T.ks_d(np.concatenate(y30), np.concatenate(y33))
            if y30 and y33 else None)
    out["ppc"] = {"spherical": sph, "flattened": flat, "yardstick_d_plx_3_0_vs_3_3": yard}
    spent += time.perf_counter() - t_ppc

    # --- labels and tags
    lab_s = T.sigma_label(checks_a, closeA if sig_pt is not None else None, beltA.get("lower"), beltA.get("upper")) \
        if checks_a is None else f"not evaluable ({checks_a})"
    lab_f = T.f5_label(lab_s, closeA if sig_pt is not None else None, out["f5"]["lower"], out["f5"]["upper"]) \
        if checks_a is None else lab_s
    lab_q = (T.q_label(checks_b, q_pt is not None, check_c, closeB, beltB_use.get("lower"), beltB_use.get("upper"),
                       comp_ok) if checks_b is None else f"not evaluable ({checks_b})")
    if dec["reduced"] and not lab_q.startswith("not evaluable"):
        lab_q = f"{lab_q} ({int(P['t2cal_n_reduced'])} mocks per set)"
    out["labels"] = {"sigma_true": T.tag(lab_s, sph["class"]), "f5": T.tag(lab_f, sph["class"]),
                     "q_true": T.tag(lab_q, flat["class"] if flat else None), "ppc_spherical": sph["class"],
                     "ppc_flattened": flat["class"] if flat else "not run (no q point value)"}
    # README 4.18 (3): every mock set (Part A, its closure, Part B, its closure, the completeness sets, the PPCs)
    out["compute_hours"] = round(spent / 3600.0, 3)
    ctx.log(f"T2-CAL: {out['labels']}")
    return out


# =============================================================================================
# T2-POW (README 4.18, T-076): its own branch, dispatched at the top of main(). It reads results/t2.json and
# results/t2cal.json and writes only results/t2pow.json (records with the suffix _t2pow), never load.json,
# summary.json, t1-t6, r22_chk.json or t2cal.json. No checkpoints (README 4.18 'Run'). StopRun and record
# failures are saved as "not evaluable"; unexpected exceptions propagate and write nothing.

def check_t2pow_params(P):
    off = {k: P[k] for k, v in T2POW_REGISTERED.items() if P[k] != v}
    off |= {k: P[k] for k, v in FORMAL_FIXED.items() if k != "parts" and P[k] != v}
    if P["first_download"] is not False:
        off["first_download"] = P["first_download"]
    if off:
        raise ValueError(f"a formal T2-POW run needs the registered t2pow_* and FORMAL_FIXED values of README 4.18: {off}")


T2POW_ALLOW_LF_FALLBACK = False      # tests only (tiny synthetic samples); a formal run never falls back


def t2cal_record_path():
    """The committed T2-CAL record (results/t2cal.json); tests patch this."""
    return HERE / "results" / "t2cal.json"


def t2pow_cal_record():
    import json
    p = Path(t2cal_record_path())
    if not p.exists():
        raise T2calStop("records: results/t2cal.json missing")
    try:
        return PW.t2cal_inputs(json.loads(p.read_text(encoding="utf-8")))
    except (KeyError, TypeError, ValueError) as e:
        raise T2calStop(f"records: t2cal.json unusable: {e}") from None


def _t2pow_not_evaluable(ctx, P, e):
    out = {"status": "not evaluable", "reason": f"stopped: {e.args[0]}", "params": P}
    ctx.save("t2pow", out)
    ctx.log(f"T2-POW not evaluable: {e.args[0]}")
    return {"status": out["status"], "reason": out["reason"]}


def main_t2pow(ctx, P):
    if is_formal_run(ctx):
        check_t2pow_params(P)           # raises before anything is read: nothing is written
    ctx.record_suffix = "_t2pow"
    try:
        paths = fetch_files(ctx, dict(P, first_download=False))      # cache only (README 4.18)
        mh, kin, joined, load = load_and_check(paths, P, ctx)
        if load["L2"]["t2_columns_missing"]:
            raise D.StopRun(f"L2: T2 columns missing: {load['L2']['t2_columns_missing']}")
        rec = t2cal_records(ctx, P)      # t2.json: extinction (= t2cal_ext), sigma-hat (ii), flattened sigma-hat
        cal = t2pow_cal_record()
        crec = cal.get("records") or {}
        if (list(map(float, crec.get("ext", []))) != list(map(float, rec["ext"]))
                or abs(float(crec.get("sigma_hat_ii", float("nan"))) - float(rec["sigma_hat_ii"])) > 1e-9):
            raise T2calStop("records: t2cal.json's records do not match t2.json")
    except (D.StopRun, T2calStop) as e:
        return _t2pow_not_evaluable(ctx, P, e)
    try:
        res = run_t2pow(P, ctx, mh, load, rec, cal)
    except T2calStop as e:
        return _t2pow_not_evaluable(ctx, P, e)
    ctx.save("t2pow", res | {"params": P})
    return {"status": res["status"], "reading": res["reading"]}


def t2pow_gen(P, mi, arm, i, n_target):
    """One T2-POW mock (README 4.18 (1)): stream rng_for(seed, "t2pow_<arm>_<i>"), full footprint."""
    a = mi["arms"][arm]

    def gen():
        return M.simulate(rng_for(P["seed"], f"t2pow_{arm}_{i}"), n_target, sigma=a["sigma"], q=a["q"], lf=a["lf"],
                          ext=mi["ext"], errs=mi["errs"], R0=P["R0_kpc"], zp=P["plx_zp_mas"],
                          declared=mi["declared"], pos=a["pos"])
    return gen


def t2pow_fit(P, k, sim):
    """Version (ii) spherical sigma-hat (the quantity T2-CAL's Part A maps) and the colour statistics."""
    s = M.fit_sigma(lik_from_sim(sim, "ii", P, k), bounds=tuple(P["sigma_bounds_kpc"]))["sigma"]
    return {"ii": float(s), "colour": M.colour_stats(sim["b"], sim["bp_rp"]).tolist()}


def t2pow_arms(P, lf, lf_r):
    """README 4.18 (1): P1 (power law, formal LF), P2 (power law, restricted LF), G2 (Gaussian, restricted LF)."""
    rc, alpha, qp = (float(x) for x in P["t2pow_pow"])
    R0, mmax = float(P["R0_kpc"]), float(P["t2pow_mmax_kpc"])

    def pos(rng, n):
        return M.draw_positions_pow(rng, n, rc, alpha, qp, R0, mmax)
    return {"P1": {"lf": lf, "pos": pos, "sigma": None, "q": None},
            "P2": {"lf": lf_r, "pos": pos, "sigma": None, "q": None},
            "G2": {"lf": lf_r, "pos": None, "sigma": float(P["t2pow_g2_sigma"]), "q": 1.0}}


def t2pow_refit_variants(P, arr):
    """README 4.18 (2): (kind, value, star arrays, PARAMS) for sigma_plx scaled and the zero point changed, one
    at a time."""
    return ([("err_scale", float(s), dict(arr, parallax_error=arr["parallax_error"] * float(s)), P)
             for s in P["t2pow_err_scale"]]
            + [("zp_mas", float(z), arr, dict(P, plx_zp_mas=float(z))) for z in P["t2pow_zp"]])


def t2pow_baseline_variant(P, arr):
    """The baseline refit: sigma_plx x 1.0 and the formal zero point, built as the five refits."""
    return [("baseline", 1.0, dict(arr, parallax_error=arr["parallax_error"] * 1.0), P)]


def t2pow_refits(P, arr, k, sigma_data, variants=None):
    """The data's version (ii) sigma-hat for each variant, built as the formal T2a version (ii) fit
    (lik_from at the formal nodes, fit_sigma within sigma_bounds_kpc)."""
    import time
    bnd = tuple(P["sigma_bounds_kpc"])
    out = []
    for kind, val, a, PP in (t2pow_refit_variants(P, arr) if variants is None else variants):
        t0 = time.perf_counter()
        f = M.fit_sigma(lik_from(a, "ii", PP, k), bounds=bnd)
        out.append(PW.refit_record(kind, val, f["sigma"], M.at_bound(f["sigma"], *bnd, tol=P["bound_tol_kpc"]),
                                   M.f5_sph(f["sigma"]), sigma_data, time.perf_counter() - t0))
    return out


def run_t2pow(P, ctx, mh, load, rec, cal):
    import time
    lo, hi = P["t2_mh_range"]
    arr = t2_arrays(mh, lo, hi)
    n = int(arr["l"].size)
    k = int(P["grid_nodes"])
    good, bad = float(P["t2cal_ks_good"]), float(P["t2cal_ks_bad"])
    lf, errs, mrec = mock_inputs(mh, P)
    lf_r, _, mrec_r = mock_inputs(mh, dict(P, lf_mh_max=float(P["t2pow_lf_mh_max"])))

    mi = {"errs": errs, "ext": tuple(float(x) for x in rec["ext"]), "declared": sim_cuts(load),
          "arms": t2pow_arms(P, lf, lf_r)}
    sigma_data = float(rec["sigma_hat_ii"])
    data_stats = M.colour_stats(arr["b"], arr["bp_rp"])
    data_cols = T.ppc_columns(arr["l"], arr["b"], arr["parallax"], arr["g"], arr["bp_rp"])
    nm, npp = int(P["t2pow_n"]), int(P["t2pow_n_ppc"])
    out = {"status": "evaluated", "sample": {"n": n}, "records": rec,
           "mock_inputs": {"formal_lf": mrec, "restricted_lf": mrec_r}, "sigma_data_ii": sigma_data}
    spent = 0.0
    # baseline refit before any mock: it must reproduce the formal sigma-hat (ii)
    t0 = time.perf_counter()
    base = t2pow_refits(P, arr, k, sigma_data, t2pow_baseline_variant(P, arr))[0]
    spent += time.perf_counter() - t0
    base["tol_kpc"] = T2POW_BASELINE_TOL
    base["passed"] = bool(abs(base["shift_kpc"]) <= T2POW_BASELINE_TOL)
    out["data_refits"] = [base]
    if not base["passed"]:
        out["status"] = "not evaluable (baseline refit)"
        out["reading"] = "not evaluable (baseline refit)"
        out["compute_seconds"] = round(spent, 1)
        out["compute_hours"] = round(spent / 3600.0, 3)
        ctx.log(f"T2-POW not evaluable: baseline refit {base['sigma_ii']:.6f} vs {sigma_data:.6f} kpc")
        return out
    if "all metallicities" in mrec_r["lf_rule"] and not T2POW_ALLOW_LF_FALLBACK:   # README 4.18: no silent fallback
        raise T2calStop(f"restricted LF fell back to all metallicities ({mrec_r['lf_stars']} stars)")
    arms, readings, classes = {}, {}, {}
    for arm in PW.ARMS:
        fits, cols, secs = [], [], 0.0
        for i in range(nm):
            t0 = time.perf_counter()
            sim = t2pow_gen(P, mi, arm, i, n)()
            if i < npp:          # the PPC pools the arm's first n_ppc mocks
                cols.append(T.ppc_columns(sim["l"], sim["b"], sim["plx"], sim["g"], sim["bp_rp"]))
            fits.append(t2pow_fit(P, k, sim))
            secs += time.perf_counter() - t0
        spent += secs
        vals = [f["ii"] for f in fits]
        summ = PW.arm_summary(vals, P["sigma_bounds_kpc"], tol=0.05)
        if summ["n"] == 0:
            raise T2calStop(f"arm {arm}: no finite sigma-hat")
        col = np.nanmedian(np.array([f["colour"] for f in fits], float), axis=0)
        judged = T.PPC_JUDGED_FLAT if arm in ("P1", "P2") else T.PPC_JUDGED_SPH   # |b| judged for the flattened arms
        ppc = (T.ppc(data_cols, cols, judged, T.PPC_B_BINS_SPH, good, bad, per_bin_plx=True)
               if cols else None)
        readings[arm] = PW.arm_reading(summ, sigma_data)
        classes[arm] = ppc["class"] if ppc else None
        arms[arm] = {"sigma_ii": summ, "reading": readings[arm], "colour_ssd_vs_data": M.colour_ssd(col, data_stats),
                     "colour_stats_median": col.tolist(), "ppc": ppc, "n_mocks": nm, "n_ppc": len(cols),
                     "compute_s": round(secs, 1), "sigma_ii_values": [round(v, 5) for v in vals]}
        ctx.log(f"T2-POW {arm}: median {summ['median']:.4f} kpc, {readings[arm]}, PPC {classes[arm]} ({secs:.0f} s)")
    out["arms"] = arms
    out["data_colour_stats"] = data_stats.tolist()
    out["reading"] = PW.overall_reading(readings, classes)
    out["lf_effect"] = PW.lf_effect(arms["G2"]["sigma_ii"], arms["G2"]["ppc"], cal)
    t0 = time.perf_counter()
    out["data_refits"] += t2pow_refits(P, arr, k, sigma_data)
    spent += time.perf_counter() - t0
    out["sigma_q_rule"] = PW.sigma_q_rule(cal["grid"], cal["medians_ii"], float(rec["flat_sigma"]))
    out["t2cal_record"] = cal
    out["compute_seconds"] = round(spent, 1)
    out["compute_hours"] = round(spent / 3600.0, 3)
    ctx.log(f"T2-POW: {out['reading']}; sigma_q rule {out['sigma_q_rule']['value']}")
    return out


# =============================================================================================
# T2-PC (README 4.19, T-095): its own branch, dispatched at the top of main(). It reads results/t2.json and writes
# only results/t2pc.json (records with the suffix _t2pc), never load.json, summary.json, t1-t6, r22_chk.json,
# t2cal.json or t2pow.json. Per-mock checkpoints in the system cache (T2PC_SUBDIR), keyed by PARAMS and code. StopRun
# and record failures are saved as "not evaluable"; unexpected exceptions propagate and write nothing.

T2PC_SUBDIR = "s012_t2pc_mocks"
# baseline check before any mock (README 4.19 'Baseline check'): module constants, not PARAMS knobs
T2PC_BASELINE_TOL_KPC = 1e-3
T2PC_BASELINE_LNL_REL = 1e-6
# T2-POW P2's median sigma-hat (ii) on the full footprint (README 4.18 results), the stage-0 footprint control
T2PC_P2_MEDIAN = 2.057
T2PC_ALLOW_LF_FALLBACK = False       # tests only (tiny synthetic samples); a formal run never falls back


def check_t2pc_params(P):
    off = {k: P[k] for k, v in T2PC_REGISTERED.items() if P[k] != v}
    off |= {k: P[k] for k, v in FORMAL_FIXED.items() if k != "parts" and P[k] != v}
    if P["first_download"] is not False:
        off["first_download"] = P["first_download"]
    if off:
        raise ValueError(f"a formal T2-PC run needs the registered t2pc_* and FORMAL_FIXED values of README 4.19: {off}")


def t2pc_root(P, ctx):
    """Formal: <cache>/s012_t2pc_mocks; explorations: <cache>/s012_t2pc_mocks/explore/<name>, so an exploration
    never reads or deletes the formal run's checkpoints."""
    root = Path(_cache_dir()) / T2PC_SUBDIR
    if not is_formal_run(ctx):
        root = root / "explore" / Path(ctx.results).name
    return root


def t2pc_key(P, data_ids):
    return C.checkpoint_key({k: v for k, v in P.items() if k not in _RUN_ONLY},
                            [HERE / f for f in ("data012.py", "model012.py", "kin012.py", "stats012.py",
                                                "store012.py", "t2cal012.py", "pc012.py")], data_ids,
                            params_source=HERE / "run.py")


def t2pc_records(ctx, P):
    """t2.json's checks (t2cal_records: extinction = t2cal_ext, PARAMS as the formal T2 run) and its T2b record on
    |b| >= t2b_bmin_deg: n, spherical sigma-hat (ii), power-law theta and lnL."""
    import json
    rec = t2cal_records(ctx, P)
    t2 = json.loads(Path(t2_record_path()).read_text(encoding="utf-8"))
    try:
        d = t2["t2b"]["data"]
        rec |= {"t2b_n": int(d["n"]), "t2b_sigma_sph": float(d["sph"]["sigma"]),
                "t2b_pow_theta": [float(x) for x in d["pow"]["theta"]], "t2b_pow_lnl": float(d["pow"]["lnl"])}
    except (KeyError, TypeError, IndexError, ValueError) as e:
        raise T2calStop(f"records: t2.json lacks the T2b data record ({e})") from None
    if len(rec["t2b_pow_theta"]) != 3:
        raise T2calStop("records: t2.json's T2b power-law theta does not have three entries")
    if float(P["t2pc_bmin_deg"]) != float(P["t2b_bmin_deg"]):
        raise T2calStop(f"records: t2pc_bmin_deg {P['t2pc_bmin_deg']} differs from T2b's {P['t2b_bmin_deg']}")
    return rec


def _t2pc_not_evaluable(ctx, P, e):
    out = {"status": "not evaluable", "reason": f"stopped: {e.args[0]}", "params": P}
    ctx.save("t2pc", out)
    ctx.log(f"T2-PC not evaluable: {e.args[0]}")
    return {"status": out["status"], "reason": out["reason"]}


def main_t2pc(ctx, P):
    if is_formal_run(ctx):
        check_t2pc_params(P)            # raises before anything is read: nothing is written
    ctx.record_suffix = "_t2pc"
    try:
        paths = fetch_files(ctx, dict(P, first_download=False))      # cache only (README 4.19)
        mh, kin, joined, load = load_and_check(paths, P, ctx)
        if load["L2"]["t2_columns_missing"]:
            raise D.StopRun(f"L2: T2 columns missing: {load['L2']['t2_columns_missing']}")
        rec = t2pc_records(ctx, P)
    except (D.StopRun, T2calStop) as e:
        return _t2pc_not_evaluable(ctx, P, e)
    store = C.Store(t2pc_root(P, ctx), t2pc_key(P, [load["L1"][k]["md5"] for k in FILES]),
                    float(P["stop_after_hours"]) * 3600 if P["stop_after_hours"] else None)
    ctx.log(f"T2-PC checkpoints: {checkpoint_label(store.dir)}")
    try:
        res = run_t2pc(P, ctx, store, mh, load, rec)
    except C.Paused as e:
        out = {"status": "paused", "reason": str(e), "checkpoints": checkpoint_label(store.dir),
               "progress": {"computed_this_session": store.computed}, "params": P}
        ctx.save("t2pc", out)
        ctx.log(f"T2-PC PAUSED: {e}")
        return {"status": "paused", "reason": str(e)}
    except T2calStop as e:
        return _t2pc_not_evaluable(ctx, P, e)
    res["checkpoints"] = checkpoint_label(store.dir)
    ctx.save("t2pc", res | {"params": P})
    size = store.size_bytes()
    ok = store.remove_all()          # as T2-CAL: the key folder is deleted once the record is written
    ctx.log(f"T2-PC checkpoints {'removed' if ok else 'could NOT be removed'} ({size / 1024 ** 2:.1f} MB)")
    return {"status": res["status"], "reading": res["reading"]}


def t2pc_gen(P, mi, name, n_target, theta):
    """One T2-PC mock (README 4.19): the cored power law of 4.18 at theta = (r_c, alpha, q), drawn to m <=
    t2pow_mmax_kpc, the restricted LF, only stars at |b| >= t2pc_bmin_deg; stream rng_for(seed, name)."""
    rc, alpha, q = (float(x) for x in theta)
    R0, mmax = float(P["R0_kpc"]), float(P["t2pow_mmax_kpc"])

    def pos(rng, n):
        return M.draw_positions_pow(rng, n, rc, alpha, q, R0, mmax)

    def gen():
        return M.simulate(rng_for(P["seed"], name), n_target, sigma=None, q=None, lf=mi["lf"], ext=mi["ext"],
                          errs=mi["errs"], R0=P["R0_kpc"], zp=P["plx_zp_mas"], declared=mi["declared"],
                          bmin=float(P["t2pc_bmin_deg"]), pos=pos)
    return gen


def t2pc_fit(P, k, sim, rng=None):
    """T2b's fits on one mock: spherical sigma-hat (ii) (M.fit_sigma); with rng, also the power law (M.step1 without
    the q profile for the flattened start, then M.fit_pow, t2b_starts starts each). A power-law fit with a
    non-finite theta or lnL is failed (theta None, README 4.19)."""
    import time
    t0 = time.perf_counter()
    lik = lik_from_sim(sim, "ii", P, k)
    sph = M.fit_sigma(lik, bounds=tuple(P["sigma_bounds_kpc"]))
    out = {"sigma_ii": float(sph["sigma"]), "n_stars": int(sim["l"].size),
           "min_abs_b": float(np.min(np.abs(sim["b"]))) if sim["l"].size else None,
           "secs_sigma_fit": time.perf_counter() - t0}
    if rng is None:
        return out
    t1 = time.perf_counter()
    s1 = M.step1(lik, rng, sph=sph, n_starts=int(P["t2b_starts"]), profile=False)
    pw = M.fit_pow(lik, rng, s1["flat"]["theta"], n_starts=int(P["t2b_starts"]))
    th = [float(x) for x in pw["theta"]]
    ok = bool(PC.finite_theta(th) and np.isfinite(pw["lnl"]))
    out |= {"theta": th if ok else None, "theta_raw": th, "lnl_pow": float(pw["lnl"]), "failed": not ok,
            "converged": bool(pw["converged"]), "nfev_pow": int(pw["nfev"]), "nfev_flat": int(s1["flat"]["nfev"]),
            "flat_theta": [float(x) for x in s1["flat"]["theta"]], "secs_pow": time.perf_counter() - t1}
    return out


def _theta_tag(theta):
    return "_".join(f"{float(x):.6f}" for x in theta)


def t2pc_mock(P, mi, k, name, n_target, theta, pow_fit):
    """A checkpointable unit: generate the mock of stream `name` at theta and fit it (the power law too if pow_fit,
    its starts from the stream name + '_starts'). Times: secs_sigma is the generation plus sigma-hat (what a
    sigma-only mock costs), secs the whole unit. Returns a function for Store.cached."""
    import time

    def run():
        t0 = time.perf_counter()
        try:
            sim = t2pc_gen(P, mi, name, n_target, theta)()
        except RuntimeError as e:      # README 4.19 (gate 1): a failed generation counts as a failed mock
            if "mock acceptance too low" not in str(e):
                raise
            dt = time.perf_counter() - t0
            return {"generation_failed": True, "failed": True, "sigma_ii": None, "theta": None, "secs": dt,
                    "secs_sigma": dt, "secs_gen": dt, "theta_in": [float(x) for x in theta], "error": str(e)}
        t_gen = time.perf_counter() - t0
        out = t2pc_fit(P, k, sim, rng_for(P["seed"], f"{name}_starts") if pow_fit else None)
        out["secs_gen"] = t_gen
        out["generation_failed"] = False
        out["secs_sigma"] = t_gen + out["secs_sigma_fit"]
        out["secs"] = time.perf_counter() - t0
        out["theta_in"] = [float(x) for x in theta]
        return out
    return run


def t2pc_baseline(P, arr, mask, k, rec):
    """README 4.19 'Baseline check': the data's |b| >= t2pc_bmin_deg sample refitted (sigma-hat (ii) within
    T2PC_BASELINE_TOL_KPC of t2.json's T2b value; lnL at the recorded power-law theta within T2PC_BASELINE_LNL_REL
    relative of t2.json's). The sample size must also equal T2b's recorded n (the mocks use it)."""
    import time
    t0 = time.perf_counter()
    lik = lik_from(arr, "ii", P, k, mask=mask)
    f = M.fit_sigma(lik, bounds=tuple(P["sigma_bounds_kpc"]))
    lnl = lik.lnl("pow", rec["t2b_pow_theta"])
    n = int(mask.sum())
    ds = float(f["sigma"] - rec["t2b_sigma_sph"])
    rel = float(abs(lnl - rec["t2b_pow_lnl"]) / abs(rec["t2b_pow_lnl"]))
    out = {"n": n, "n_recorded": rec["t2b_n"], "sigma_ii": float(f["sigma"]), "sigma_recorded": rec["t2b_sigma_sph"],
           "sigma_shift_kpc": ds, "sigma_tol_kpc": T2PC_BASELINE_TOL_KPC, "lnl_pow": float(lnl),
           "lnl_recorded": rec["t2b_pow_lnl"], "lnl_rel_diff": rel, "lnl_rel_tol": T2PC_BASELINE_LNL_REL,
           "secs": time.perf_counter() - t0}
    out["passed"] = bool(n == rec["t2b_n"] and abs(ds) <= T2PC_BASELINE_TOL_KPC and rel <= T2PC_BASELINE_LNL_REL)
    return out


def run_t2pc(P, ctx, store, mh, load, rec):
    import time
    lo, hi = P["t2_mh_range"]
    arr = t2_arrays(mh, lo, hi)
    k = int(P["grid_nodes"])
    bmin = float(P["t2pc_bmin_deg"])
    m5 = np.abs(arr["b"]) >= bmin
    nb5 = int(m5.sum())
    good, bad = float(P["t2cal_ks_good"]), float(P["t2cal_ks_bad"])
    target = [float(x) for x in rec["t2b_pow_theta"]]                  # theta_D, the data's T2b power-law fit
    tol = [float(x) for x in P["t2pc_tol"]]
    bounds = [[float(a), float(b)] for a, b in P["t2pc_in_bounds"]]
    sigma_data = float(rec["t2b_sigma_sph"])
    out = {"status": "evaluated", "sample": {"n": int(arr["l"].size), "n_b_ge_bmin": nb5, "bmin_deg": bmin},
           "records": rec, "theta_data": target, "sigma_data_ii": sigma_data, "tol": tol, "in_bounds": bounds}
    spent = 0.0

    def finish(status):
        out["status"] = status
        out["reading"] = status
        out["compute_seconds"] = round(spent, 1)
        out["compute_hours"] = round(spent / 3600.0, 3)
        ctx.log(f"T2-PC {status}")
        return out

    # --- baseline check, before any mock
    base = t2pc_baseline(P, arr, m5, k, rec)
    spent += base["secs"]
    out["baseline"] = base
    if not base["passed"]:
        return finish("not evaluable (baseline)")
    lf_r, errs, mrec_r = mock_inputs(mh, dict(P, lf_mh_max=float(P["t2pow_lf_mh_max"])))
    if "all metallicities" in mrec_r["lf_rule"] and not T2PC_ALLOW_LF_FALLBACK:     # as T2-POW: no silent fallback
        raise T2calStop(f"restricted LF fell back to all metallicities ({mrec_r['lf_stars']} stars)")
    out["mock_inputs"] = mrec_r
    mi = {"lf": lf_r, "errs": errs, "ext": tuple(float(x) for x in rec["ext"]), "declared": sim_cuts(load)}

    # --- closure stages
    n_stage, n_max = int(P["t2pc_n_stage"]), int(P["t2pc_max_stages"])
    max_fail = int(P["t2pc_max_fail"])
    fit_bounds = [list(b) for b in M.BOUNDS["pow"]]
    stages, theta, reached, dec, prev_step = [], list(target), None, None, None
    for kk in range(n_max):
        n_k = n_stage if kk == 0 else int(dec["n_later_stages"])
        mocks = []
        for i in range(n_k):
            name = f"t2pc_{kk}_{i}"
            m = store.cached(f"{name}_K{k}_{_theta_tag(theta)}", t2pc_mock(P, mi, k, name, nb5, theta, True))
            mocks.append(m | {"i": i})
        if kk == 0:          # the budget rule: stage 0's timings only, decided before its medians are computed
            if store.has("t2pc_budget"):
                dec = store.get("t2pc_budget")
            else:
                dec = PC.budget_decision([m["secs"] for m in mocks], [m["secs_sigma"] for m in mocks], n_stage, n_max,
                                         int(P["t2pc_n_final"]), int(P["t2pc_n_stage_reduced"]),
                                         float(P["t2pc_budget_h"]))
                store.put("t2pc_budget", dec)
            out["budget"] = dec
        srec = PC.stage_record(kk, theta, mocks, target, tol, fit_bounds)
        spent += srec["compute_s"]
        stages.append(srec)
        ctx.log(f"T2-PC stage {kk}: input {srec['theta_in']}, median theta-hat {srec['median_theta']}, "
                f"sigma-hat {srec['sigma_ii'].get('median')}, failed {srec['n_failed']}, closure {srec['closure']}")
        if srec["n_failed"] > max_fail or srec["median_theta"] is None:
            out["stages"] = stages
            return finish("not evaluable (fits)")
        if srec["closure"]:
            reached = kk
            break
        if kk < n_max - 1:
            theta, raw, prev_step = PC.next_input(theta, srec["median_theta"], target, bounds, srec["pinned"], prev_step)
            srec["next_input"], srec["next_input_unclipped"], srec["step"] = theta, raw, prev_step
    out["stages"] = stages
    best = reached if reached is not None else PC.best_stage(stages)
    out["closure"] = {"reached": reached is not None, "stage": reached, "best_stage": best,
                      "reading": PC.closure_reading(reached, best),
                      "distance_uses": "the registered t2pc_tol (the closure test uses the effective tolerance)",
                      # reported with the closure reading (gate 1): fits at a bound and non-converged fits per stage
                      "per_stage": [{"k": s_["k"], "pinned": s_["pinned"], "n_at_bound": s_["n_at_bound"],
                                     "n_not_converged": s_["n_not_converged"], "n_failed": s_["n_failed"],
                                     "n_generation_failed": s_["n_generation_failed"],
                                     "eff_tol": s_["noise"]["eff_tol"]} for s_ in stages],
                      "closure_stage_frac_any_at_bound": (stages[reached]["frac_any_at_bound"]
                                                          if reached is not None else None)}
    # the per-stage table (gate 1, M4): how sigma-hat moves with the input theta
    out["stage_table"] = [{"k": s_["k"], "theta_in": s_["theta_in"], "median_sigma_ii": s_["sigma_ii"].get("median"),
                           "median_theta": s_["median_theta"]} for s_ in stages]
    s0 = stages[0]["sigma_ii"]
    out["footprint_control"] = {"stage0_median_sigma_ii": s0.get("median"), "t2pow_p2_median_sigma_ii": T2PC_P2_MEDIAN,
                                "shift_kpc": (s0["median"] - T2PC_P2_MEDIAN) if s0.get("n") else None,
                                "note": "reported, no reading (README 4.19 (1))"}

    # --- final set at the closure (or best) input: sigma-hat (ii) only
    theta_f = stages[best]["theta_in"]
    nf, npp = int(P["t2pc_n_final"]), int(P["t2pc_n_ppc"])
    final = [store.cached(f"t2pc_final_{i}_K{k}_{_theta_tag(theta_f)}",
                          t2pc_mock(P, mi, k, f"t2pc_final_{i}", nb5, theta_f, False)) for i in range(nf)]
    spent += sum(float(m["secs"]) for m in final)
    n_gen_fail = sum(1 for m in final if m.get("generation_failed"))
    out["final_generation_failed"] = n_gen_fail
    if n_gen_fail > max_fail:              # README 4.19 (gate 1): the final set's limit is t2pc_max_fail too
        return finish("not evaluable (generation)")
    vals = [m["sigma_ii"] for m in final if not m.get("generation_failed")]
    fsum = T.set_summary(vals)
    if fsum["n"] == 0:
        raise T2calStop("final set: no finite sigma-hat")
    fsum["n_at_bound"] = int(sum(M.at_bound(v, *P["sigma_bounds_kpc"]) for v in vals if np.isfinite(v)))
    # PPC: the first n_ppc final mocks, regenerated from their streams, pooled against the data's |b| >= bmin stars
    t0 = time.perf_counter()
    data5 = {q: v[m5] for q, v in T.ppc_columns(arr["l"], arr["b"], arr["parallax"], arr["g"], arr["bp_rp"]).items()}
    cols = []
    for i in [j for j, m in enumerate(final) if not m.get("generation_failed")][:npp]:   # the first npp generated
        sim = t2pc_gen(P, mi, f"t2pc_final_{i}", nb5, theta_f)()
        cols.append(T.ppc_columns(sim["l"], sim["b"], sim["plx"], sim["g"], sim["bp_rp"]))
    ppc = T.ppc(data5, cols, T.PPC_JUDGED_FLAT, T.PPC_B_BINS_FLAT, good, bad) if cols else None
    spent += time.perf_counter() - t0
    out["final"] = {"stage": best, "theta_in": theta_f, "n_mocks": nf, "sigma_ii": fsum,
                    "sigma_ii_values": [round(float(v), 5) for v in vals], "n_generation_failed": n_gen_fail,
                    "secs": [round(float(m["secs"]), 2) for m in final],
                    "compute_s": round(sum(float(m["secs"]) for m in final), 1), "ppc": ppc, "n_ppc": len(cols)}
    # --- readings (README 4.19 'Readings')
    sread = PC.sigma_reading(fsum, sigma_data)
    pcls = ppc["class"] if ppc else None
    out["readings"] = {"closure": out["closure"]["reading"], "sigma": sread, "ppc": pcls,
                       "best_stage_sigma_ii": stages[best]["sigma_ii"]}
    out["reading"] = PC.overall_reading(reached is not None, sread, pcls)
    out["compute_seconds"] = round(spent, 1)
    out["compute_hours"] = round(spent / 3600.0, 3)
    ctx.log(f"T2-PC: {out['closure']['reading']}; final sigma-hat median {fsum['median']:.4f} kpc, {sread}; "
            f"PPC {pcls}; {out['reading']}")
    return out
