"""M4: Gaia dormant black holes - DR3 reproduction and DR4 screen.

Run with:  python -m astrolab run 001          (formal run: results/)
Explore:   python -m astrolab explore 001 --tag <topic> --set release=dr4
Pre-registered hypotheses and criteria: README.md sections 1-4 (with the DR4 addendum).
Release parameterisation: design/008-plan_m04-release-parameterisation-and-dr4-pre-registration.md.
"""
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from astrolab import orbits
from astrolab.results import to_jsonable
from screen import (AP_TABLES, ASTROMETRIC_TYPES, FLAME_COLS, ORBIT_ERR_PARAMS, ORBIT_RAW_COLUMNS, SCHEMAS,
                    mass_function_subquery, orbit_from, screen_adql, screen_from_where)
import selection as sel
import nuv
import nuv2
from nuv import _num, parse_asu_tsv, sep_arcsec   # shared with T-094 (nuv.py)

# Knobs (AGENTS.md section 2). Read inside main(); saved with the results.
PARAMS = {
    "release": "dr4",         # 2026-12-03 (T-002, run-book step 3): DR3 results archived in results/dr3/
    "fm_min": 0.25,           # server-side pre-selection on the mass function [Msun]
    "plx_snr_min": 5.0,       # parallax S/N cut
    "m2_bh_min": 3.0,         # companion mass above which a source is a BH candidate [Msun]
    "rv_ratio_min": 0.5,      # RV veto: rv_amplitude_robust < this x predicted min-to-max RV
    # Type veto. DR3: ["OrbitalAlternative", "OrbitalTargetedSearch"] (Holl et al. 2023; kept in
    # results/dr3/summary.json). DR4 (2026-12-03, from the DR4 documentation only, log.md):
    # OrbitalPoorlyConstrained ("bonus" solutions, significance < 5, a significant portion may be noise)
    # and OrbitalAlternative ("mainly for low S/N systems"; DR3's non-validated type). DR4 has no
    # OrbitalTargetedSearch type.
    "unvalidated_types": ["OrbitalAlternative", "OrbitalPoorlyConstrained"],
    # Post-hoc DR4 decomposition (T-078, 2026-12-03; README section 2): readouts only, no verdict changes.
    # A partial --set post_hoc={...} is merged with these defaults (post_hoc_params).
    "post_hoc": {"plx_shift_mas": 0.03, "giant_m1": [1.0, 1.5], "rv_grvs_max": 12.0,
                 "exclude_types": ["VIMO", "AstroSpectroSB2"],
                 # T-083 (2026-12-03): injection calibration of the T-082 rule (mocks per configuration)
                 "t083_n_mocks": 200,
                 # T-084 (2026-12-03): survey-wide luminous null (mocks per survivor, model and sigma_sys)
                 # T-085 (2026-12-03): measured error model (reference sample) and survey rerun
                 "t085_mod": 11, "t085_f_max": 0.02, "t085_n_mocks": 200,
                 # T-086 (2026-12-03): matched error model; per-source zero-point term (mas, assumed)
                 "t086_ps_sd_mas": 0.015, "t086_match_pct": 16,
                 # T-087 (2026-12-03): parallax-window offset and selection mock
                 "t087_k_cut": 18.6, "t087_a0_cut": 40.7, "t087_window": [0.3, 0.5], "t087_min_n": 30, "t087_n_real": 20,
                 "t084_n_mocks": 200, "t084_sigma_sys_mas": [0.0, 0.02], "t084_lum_dex": 0.1,
                 # light factor c at the zero-age and terminal-age main sequence; c = lo + (hi - lo) (m/M1)^exponent
                 "t084_tams_factor": [1.0, 2.0], "t084_age_exponent": 2.5,
                 # T-081 (2026-12-03): DR4 parallax bias (gaia_source.tentative_parallax_bias, subtracted) and the
                 # 7 micro-arcsec floor of the DR4 dormant-black-hole paper (arXiv:2612.04279, Sect. 2.1)
                 "plx_floor_mas": 0.007,
                 # T-094 (2026-12-04): empirical NUV test of the inner-pair alternative (README section 2); the
                 # pre-registered values are nuv.DEFAULTS; a partial dict here is merged with them in main()
                 "t094": dict(nuv.DEFAULTS),
                 # T-096 (2026-12-04): NUV re-derivation and activity check (README section 2); pre-registered values
                 # are nuv2.DEFAULTS (T-094's plus the coverage, known-answer and activity keys)
                 "t096": dict(nuv2.DEFAULTS)},
}

# Per-release constants. Part of the pre-registration (README DR4 addendum): changes are recorded.
RELEASES = {
    "dr3": {"label": "Gaia DR3", "rv_veto": None, "covariance_trusted": True, "epoch_gap_yr": 0.0,
            "rv_amplitude_column": "rv_amplitude_robust"},
    # Set on release day from metadata/documentation only, before any source-level DR4 data are
    # fetched (information barrier): covariance_trusted (corr_vec order), epoch_gap_yr (DR4
    # reference epoch - 2016.0).
    # neighbourhood: the DR3-DR4 cross-match table, assumed by analogy with DR3's dr2_neighbourhood
    # (angular_distance in mas). Release day, under the barrier: confirm or correct it from TAP_SCHEMA,
    # or set None if DR4 publishes no such table (then resolution is direct-id only). A configured
    # table that TAP_SCHEMA does not list, or lists without these columns, stops the run before any
    # source-level data are fetched.
    "dr4": {"label": "Gaia DR4", "rv_veto": {"max_period_d": 1000.0, "max_ecc": 0.8},
            # 2026-12-03: DR4 reference epoch 2017.5 (gaia_source.ref_epoch) -> 1.5. covariance_trusted stays
            # False: DR4 correlations are over Campbell elements (bit_index order), and astrolab.orbits
            # propagates Thiele-Innes covariances (a core-library change with its own review).
            "covariance_trusted": False, "epoch_gap_yr": 1.5,
            # The column must exist in TAP_SCHEMA, or the run stops. On release day (logged before the
            # vetting query): keep it, replace it by a documented successor with the same definition, or
            # set None when the release has neither (then the RV veto is not applicable).
            # 2026-12-03 (information barrier, log.md): DR4 moved rv_amplitude_robust (same definition) from
            # gaia_source to all_source_rvs; rv_nb_transits stays in gaia_source.
            "rv_amplitude_column": "rv_amplitude_robust", "rv_amplitude_table": "all_source_rvs",
            # 2026-12-03: TAP_SCHEMA lists dr3_neighbourhood with the DR4 id in source_id.
            "neighbourhood": {"table": "dr3_neighbourhood", "old": "dr3_source_id", "new": "source_id",
                              "distance": "angular_distance", "distance_to_arcsec": 0.001}},
}

# Published values (verified against arXiv full text: plan 003; BH3 plan 008)
TARGETS = {
    "Gaia BH1": {"gaia_dr3": 4373465352415301632, "m1": 0.93, "m1_err": 0.05, "m2_paper": 9.62, "m2_paper_err": 0.18,
                 "p_paper": 185.59, "ref": "El-Badry et al. 2023a, arXiv:2209.06833"},
    "Gaia BH2": {"gaia_dr3": 5870569352746779008, "m1": 1.07, "m1_err": 0.19, "m2_paper": 8.9, "m2_paper_err": 0.3,
                 "p_paper": 1276.7, "ref": "El-Badry et al. 2023b, arXiv:2302.07880"},
    "Gaia BH3": {"gaia_dr3": 4318465066420528000, "m1": 0.76, "m1_err": 0.05, "m2_paper": 32.70, "m2_paper_err": 0.82,
                 "p_paper": 4253.1, "ref": "Gaia Collaboration, Panuzzo et al. 2024, arXiv:2404.10486 (Tables 2, 3)"},
}

ERR_PARAMS = ["ra", "dec", "parallax", "pmra", "pmdec", "a_thiele_innes", "b_thiele_innes", "f_thiele_innes",
              "g_thiele_innes", "c_thiele_innes", "h_thiele_innes", "center_of_mass_velocity",
              "eccentricity", "period", "t_periastron"]

# Optional per-row columns: if a release lacks one, it is fetched as missing (README DR4 addendum:
# no RV column -> RV veto not applicable; no FLAME mass -> counts as absent).
OPTIONAL_COLUMNS = {"gaia_source": ["rv_amplitude_robust", "rv_nb_transits"],
                    "astrophysical_parameters": list(FLAME_COLS)}
# Columns the queries need; if TAP_SCHEMA does not list one, stop before any source-level data
# (a renamed column is a release-day decision under the information barrier, not a query error).
CORE_COLUMNS = {
    "gaia_source": ["source_id", "ra", "dec", "l", "b", "pmra", "pmdec", "parallax", "phot_g_mean_mag",
                    "bp_rp", "ruwe"],
    "astrophysical_parameters": ["source_id"],
    "nss_two_body_orbit": ["source_id", "nss_solution_type", "significance", "goodness_of_fit", "flags",
                           "bit_index", "corr_vec", "parallax_error", "period_error"]
                          + [c for p in ["ra", "dec", "parallax", "pmra", "pmdec", "a_thiele_innes", "b_thiele_innes",
                                         "f_thiele_innes", "g_thiele_innes", "c_thiele_innes", "h_thiele_innes",
                                         "center_of_mass_velocity", "eccentricity", "period", "t_periastron"]
                             for c in (p, f"{p}_error")],
}


def _release_of_schema(schema):
    rel = next((k for k, v in SCHEMAS.items() if v == schema), None)
    if rel is None:
        raise SystemExit(f"schema {schema!r} is not in screen.SCHEMAS {SCHEMAS}")
    return rel


def core_columns(release):
    """CORE_COLUMNS under the release's physical table and column names (TAP_SCHEMA check)."""
    out = {"gaia_source": CORE_COLUMNS["gaia_source"],
           AP_TABLES[release]: CORE_COLUMNS["astrophysical_parameters"],
           "nss_two_body_orbit": ORBIT_RAW_COLUMNS.get(release) or CORE_COLUMNS["nss_two_body_orbit"]}
    rv_table = RELEASES[release].get("rv_amplitude_table", "gaia_source")
    if rv_table != "gaia_source":
        out[rv_table] = ["source_id", "grvs_mag"]   # join key; grvs_mag for the post-hoc RV readout (T-078)
    return out


# Orbit columns identifying one solution (a LEFT JOIN that doubles a row repeats these exactly).
SOLUTION_KEY = ["source_id", "nss_solution_type", "period", "a_thiele_innes", "b_thiele_innes",
                "f_thiele_innes", "g_thiele_innes"]

# Every result file this study writes; a run writes all of them (placeholders where not applicable),
# so results/ never mixes files of two releases.
OUTPUTS = ["targets", "reproduction", "vetting_controls", "bh_candidates", "screen_points", "ns_recall",
           "dr4_screen_query", "reference_ids", "survivors_dr4", "new_candidates_dr4", "new_candidate_ids_dr4_a",
           "new_candidate_ids_dr4_b", "summary", "release", "catalogue_record", "nuv_record", "nuv2_record"]
IDS_PER_FILE = 25000   # S3 ids in full over two files: < 50,000 screen rows -> each file < 1 MB

RESULT_MAX_BYTES = 1024**2       # AGENTS.md section 1: each results file < 1 MB
SCREEN_ROWS_MAX = 50000          # pre-registered S1 (and S1-DR4, S3-DR4 stop rule) bound
CANDIDATE_ROWS_MAX = 2000        # bh_candidates / new_candidates_dr4 cap (~0.8 MB)
CHUNK = 500                      # ids per IN (...) list
DATA = Path(__file__).parent / "data"


def _ids(values):
    return ", ".join(str(int(v)) for v in values)


def _chunks(ids, n=CHUNK):
    ids = sorted({int(i) for i in ids})
    return [ids[k:k + n] for k in range(0, len(ids), n)]


def _rows(obj):
    """results JSON (column dict or list of records) -> DataFrame."""
    return pd.DataFrame(obj) if isinstance(obj, dict) else pd.DataFrame.from_records(obj)


def _capped_list(items, cap=200):
    """Diagnostic lists in summary.json: the count plus at most `cap` entries (keeps the file < 1 MB)."""
    return {"n": len(items), "first": items[:cap], "truncated": len(items) > cap}


def _placeholder(release, why):
    return {"release": release, "status": why}


# ---------------------------------------------------------------------------------------------
# Results directory: release marker, guard, DR3 reference

def _release_of(d: Path):
    for name in ("release.json", "summary.json"):
        f = d / name
        if f.exists():
            return json.loads(f.read_text(encoding="utf-8")).get("release")
    return None


def _finished_at(d: Path):
    f = d / "run_info.json"
    return json.loads(f.read_text(encoding="utf-8")).get("finished_at") if f.exists() else None


def guard_results(ctx, release):
    """A formal run never overwrites another release's results unless an up-to-date archive exists."""
    if ctx.results != ctx.study.results_dir:
        return  # exploration: writes to explore/<date>-<tag>/
    res = ctx.study.results_dir
    old = _release_of(res)
    if not old or old == release:
        return
    arch = res / old
    hint = (f"python .claude/skills/gaia-dr4-release-day/dr4_query.py archive {old} "
            f"(remove a stale results/{old}/ first; it is in git)")
    if _release_of(arch) != old:
        raise SystemExit(f"results/ holds the {old} run, not archived in results/{old}/. Archive it: {hint}")
    if _finished_at(arch) != _finished_at(res):
        raise SystemExit(f"results/{old}/ is older than the {old} run in results/ (run_info.json differs). "
                         f"Re-archive: {hint}")


def dr3_reference_dir(ctx) -> Path:
    """Archived DR3 results (results/dr3/), or results/ itself while it still holds the DR3 run."""
    for d in (ctx.study.results_dir / "dr3", ctx.study.results_dir):
        if _release_of(d) == "dr3":
            return d
    raise SystemExit("no DR3 results to compare with (results/dr3/ or results/ with release dr3)")


# ---------------------------------------------------------------------------------------------
# Queries

def release_constants(release):
    """RELEASES[release] plus the release's astrometric types (screen.ASTROMETRIC_TYPES)."""
    return dict(RELEASES[release], astrometric_types=tuple(ASTROMETRIC_TYPES[release]))


def check_neighbourhood(ctx, schema, label, nbs):
    """Validate the configured cross-match table against TAP_SCHEMA (metadata only, before any
    source-level data). Returns the spec to use, or None if the release declares none."""
    if not nbs:
        return None
    tables = ctx.tap(f"SELECT table_name FROM tap_schema.tables WHERE schema_name = '{schema}'",
                     label="tables (TAP_SCHEMA)", release=label, max_rows=5000)
    stored = {str(t).split(".")[-1].lower(): str(t) for t in tables.table_name}   # name as TAP_SCHEMA stores it
    listed = set(stored)
    if not listed:
        raise SystemExit(f"TAP_SCHEMA lists no tables for {schema}: metadata unavailable; nothing written")
    if nbs["table"].lower() not in listed:
        raise SystemExit(f"cross-match table {schema}.{nbs['table']} is not in TAP_SCHEMA: correct "
                         f"RELEASES[...]['neighbourhood'] to the published table, or set it to None if the release "
                         f"publishes none (logged, information barrier); nothing written")
    full = stored[nbs["table"].lower()]
    full = full if "." in full else f"{schema}.{full}"
    meta = ctx.tap(f"SELECT column_name FROM tap_schema.columns WHERE table_name = '{full}'",
                   label="neighbourhood columns (TAP_SCHEMA)", release=label, max_rows=200)
    cols = {str(c).split(".")[-1].lower() for c in meta.column_name}
    missing = sorted({nbs["old"], nbs["new"], nbs["distance"]} - cols)
    if missing:
        raise SystemExit(f"{schema}.{nbs['table']} lacks {missing}: correct RELEASES[...]['neighbourhood'] "
                         f"from TAP_SCHEMA (logged) before running; nothing written")
    return nbs


def available_columns(ctx, schema, label, rv_col="rv_amplitude_robust"):
    """Which optional per-row columns this release has (TAP_SCHEMA: metadata, barrier-safe).

    rv_col: the release's RV-amplitude column; reported under the canonical name rv_amplitude_robust.
    """
    release = _release_of_schema(schema)
    core = core_columns(release)
    ap_table = AP_TABLES[release]
    rv_table = RELEASES[release].get("rv_amplitude_table", "gaia_source")
    names = ", ".join(f"'{schema}.{t}'" for t in sorted(set(core) | {rv_table}))
    meta = ctx.tap(f"SELECT table_name, column_name FROM tap_schema.columns WHERE table_name IN ({names})",
                   label="columns (TAP_SCHEMA)", release=label, max_rows=5000)
    have = {(str(t).split(".")[-1].lower(), str(c).split(".")[-1].lower())
            for t, c in zip(meta.table_name, meta.column_name)}
    missing_core = [f"{t}.{c}" for t, cols in core.items() for c in cols if (t, c) not in have]
    if missing_core:
        raise SystemExit(f"TAP_SCHEMA lists no {missing_core} for schema {schema}: the metadata lookup failed "
                         f"(table renamed or table_name format differs). Fix before running; nothing written.")
    if rv_col is not None and (rv_table, rv_col.lower()) not in have:
        raise SystemExit(f"RV amplitude column {schema}.{rv_table}.{rv_col} is not in TAP_SCHEMA: set "
                         f"RELEASES[...]['rv_amplitude_column'] to its documented successor, or to None if the "
                         f"release has none (logged, information barrier); nothing written")

    def present(t, c):
        if c == "rv_amplitude_robust":
            return rv_col is not None
        return ((ap_table if t == "astrophysical_parameters" else t), c) in have
    return {c for t, cols in OPTIONAL_COLUMNS.items() for c in cols if present(t, c)}


def fetch_solutions(ctx, schema, label, ids, what, optional=None, rv_col="rv_amplitude_robust"):
    """All NSS solutions of `ids`, with photometry, RV amplitude and FLAME mass; chunked IN lists.

    optional: available optional columns (None = all, the DR3 query text); missing ones are NaN.
    """
    optional = set(OPTIONAL_COLUMNS["gaia_source"] + OPTIONAL_COLUMNS["astrophysical_parameters"]) \
        if optional is None else set(optional)
    release = _release_of_schema(schema)
    err_params = ORBIT_ERR_PARAMS[release]
    rv_table = RELEASES[release].get("rv_amplitude_table", "gaia_source")
    rv_sep = "rv_amplitude_robust" in optional and rv_col is not None and rv_table != "gaia_source"
    o_cols = ", ".join(f"o.{p}, o.{p}_error" for p in err_params)
    g_opt = "".join(("" if c == "rv_amplitude_robust" and rv_sep
                     else f", g.{rv_col} AS rv_amplitude_robust" if c == "rv_amplitude_robust" and rv_col not in (c, None)
                     else f", g.{c}") for c in OPTIONAL_COLUMNS["gaia_source"] if c in optional)
    rv_sel = f", rv.{rv_col} AS rv_amplitude_robust, rv.grvs_mag AS grvs_mag" if rv_sep else ""
    rv_join = f"LEFT OUTER JOIN {schema}.{rv_table} AS rv ON rv.source_id = o.source_id " if rv_sep else ""
    ap_opt = [c for c in OPTIONAL_COLUMNS["astrophysical_parameters"] if c in optional]
    ap_sel = "".join(f", ap.{c}" for c in ap_opt)
    ap_join = (f"LEFT OUTER JOIN {schema}.{AP_TABLES[release]} AS ap ON ap.source_id = o.source_id "
               if ap_opt else "")
    frames = []
    for chunk in _chunks(ids):
        frames.append(ctx.tap(
            f"SELECT o.source_id, o.nss_solution_type, {o_cols}, o.bit_index, o.corr_vec, o.significance, "
            f"o.goodness_of_fit, o.flags, g.phot_g_mean_mag, g.bp_rp, g.ruwe{g_opt}{rv_sel}{ap_sel} "
            f"FROM {orbit_from(release)} AS o JOIN {schema}.gaia_source AS g ON g.source_id = o.source_id "
            f"{ap_join}{rv_join}WHERE o.source_id IN ({_ids(chunk)})",
            label=f"{what} solutions", release=label, max_rows=SCREEN_ROWS_MAX))
    df = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
    if df.empty:   # typed empty frame: a later concat must not turn 19-digit ids into float64
        df = pd.DataFrame({c: pd.Series(dtype="int64" if c == "source_id" else "object" if c == "nss_solution_type"
                                        else "float64") for c in SOLUTION_KEY + ["significance", "goodness_of_fit",
                                                                                 "parallax", "parallax_error",
                                                                                 "period_error", "eccentricity"]})
    absent = [f"{p}{e}" for p in ERR_PARAMS if p not in err_params for e in ("", "_error")] + ["grvs_mag"]
    for c in OPTIONAL_COLUMNS["gaia_source"] + OPTIONAL_COLUMNS["astrophysical_parameters"] + absent:
        if c not in df:
            df[c] = np.nan
    df["source_id"] = df.source_id.astype("int64")
    # A doubled LEFT JOIN row (several FLAME rows per source) repeats the solution: keep one, and treat
    # its FLAME values as absent (ambiguous). Distinct solutions, even of the same type, all stay:
    # R-sel chooses between them, never the server's row order (README DR4 addendum).
    dup = df.duplicated(SOLUTION_KEY, keep=False)
    n_amb, n_amb_rv = int(df.source_id[dup].nunique()), 0
    if dup.any():
        flame_cols = OPTIONAL_COLUMNS["astrophysical_parameters"]
        if rv_sep:
            # DR4: two LEFT JOINs (FLAME, RV table) can double a row; blank only the side that differs
            # within the doubled group, and count FLAME and RV ambiguity separately.
            g = df[dup].groupby(SOLUTION_KEY, dropna=False)
            def differs(cols):
                return g[cols].nunique(dropna=False).gt(1).any(axis=1)
            fl, rv, gr = differs(flame_cols), differs(["rv_amplitude_robust"]), differs(["grvs_mag"])
            key = pd.MultiIndex.from_frame(df[SOLUTION_KEY])
            fl_rows = dup & key.isin(fl[fl].index)
            rv_rows = dup & key.isin(rv[rv].index)
            df.loc[dup & key.isin(gr[gr].index), "grvs_mag"] = np.nan   # post-hoc column only (T-078)
            df.loc[fl_rows, flame_cols] = np.nan
            df.loc[rv_rows, "rv_amplitude_robust"] = np.nan
            n_amb, n_amb_rv = int(df.source_id[fl_rows].nunique()), int(df.source_id[rv_rows].nunique())
        else:
            for c in flame_cols:
                df.loc[dup, c] = np.nan
        df = df.drop_duplicates(SOLUTION_KEY).reset_index(drop=True)
    df.attrs["ambiguous_flame_sources"] = n_amb
    df.attrs["ambiguous_rv_sources"] = n_amb_rv
    if len(df):
        _, a0, fm = sel.solution_m2(df, 1.0)
        df["a0_mas"], df["f_m"] = a0, fm
    else:
        df["a0_mas"], df["f_m"] = pd.Series(dtype=float), pd.Series(dtype=float)
    return df


def count_solutions(ctx, schema, ids):
    return sum(ctx.count(f"{schema}.nss_two_body_orbit WHERE source_id IN ({_ids(c)})") for c in _chunks(ids))


def target_positions(ctx, schema, label, id_map):
    """Positions of the targets in this release (resolved ids; DR3: the DR3 ids, same query text)."""
    ids = [id_map[n] for n in TARGETS if id_map.get(n) is not None]
    if not ids:
        return pd.DataFrame({"source_id": pd.Series(dtype="int64")})
    return ctx.tap(f"SELECT source_id, ra, dec, l, b, parallax, phot_g_mean_mag, bp_rp FROM {schema}.gaia_source "
                   f"WHERE source_id IN ({', '.join(str(int(i)) for i in ids)})",
                   label="BH positions", release=label, max_rows=10)


def run_screen(ctx, params, schema, label, release, flame=True):
    n = ctx.count(screen_from_where(release, params["fm_min"], params["plx_snr_min"]))
    if n >= SCREEN_ROWS_MAX:
        ctx.log(f"screen count {n:,} >= {SCREEN_ROWS_MAX:,}: S1 fails; screen not fetched")
        return None, n
    df = ctx.tap(screen_adql(release, params["fm_min"], params["plx_snr_min"], flame=flame),
                 label=f"screen f_M>{params['fm_min']}", release=label, max_rows=SCREEN_ROWS_MAX, mode="async")
    for c in FLAME_COLS:
        if c not in df:
            df[c] = np.nan
    # A doubled LEFT JOIN (several FLAME rows per source) repeats screen rows: keep one, FLAME absent.
    key = ["source_id", "nss_solution_type", "period", "a0_mas"]
    dup = df.duplicated(key, keep=False)
    df.attrs["ambiguous_flame_sources"] = int(df.source_id[dup].nunique())
    if dup.any():
        df.loc[dup, list(FLAME_COLS)] = np.nan
        df = df.drop_duplicates(key).reset_index(drop=True)
    if len(df) != n:   # explicit check (not assert): it must also hold under python -O
        raise SystemExit(f"screen returned {len(df)} distinct rows, server count {n}; nothing written")
    df["m1_used"] = df.mass_flame.where(np.isfinite(df.mass_flame), 1.0)
    df["m2"] = orbits.companion_mass(df.f_m.to_numpy(), df.m1_used.to_numpy())
    df["abs_g"] = df.phot_g_mean_mag + 5 * np.log10(df.parallax / 100.0)
    df["qc"] = [",".join(flag_row(r)) for r in df.itertuples()]
    return df, n


def flag_row(r):
    flags = []
    if not np.isfinite(r.mass_flame):
        flags.append("no-FLAME-mass")
    abs_g = r.phot_g_mean_mag + 5 * np.log10(r.parallax / 100.0)
    if (np.isfinite(r.radius_flame) and r.radius_flame > 3) or (abs_g < 3.0 and r.bp_rp > 0.9):
        flags.append("giant")
    if r.significance < 20:
        flags.append("low-significance")
    if r.parallax / r.parallax_error < 20:
        flags.append("plx-snr<20")
    if r.eccentricity > 0.8:
        flags.append("e>0.8")
    return flags


def ns_table():
    tab = json.loads((DATA / "ns_candidates_elbadry2024.json").read_text(encoding="utf-8"))
    ns = pd.DataFrame(tab["rows"], columns=tab["columns"])
    ns["gaia_dr3"] = ns.gaia_dr3.astype("int64")
    return ns, tab["source"]


def ns_recall(ctx, release, label, screen_df):
    ns, src = ns_table()
    direct = ctx.tap(f"SELECT q.source_id, q.nss_solution_type, q.f_m, q.parallax, q.parallax_error, q.period "
                     f"FROM ({mass_function_subquery(release, 0.0)}) AS q WHERE q.source_id IN ({_ids(ns.gaia_dr3)})",
                     label="NS candidates f_M", release=label, max_rows=500)
    ns = ns.merge(direct, how="left", left_on="gaia_dr3", right_on="source_id")
    ns["in_screen"] = ns.gaia_dr3.isin(screen_df.source_id)
    return ns, src


# ---------------------------------------------------------------------------------------------
# Targets (R1-R3)

def reproduce_targets(ctx, params, rel, id_map, sol, positions, post_hoc_dr4=False, plx_bias=None):
    """id_map: name -> source_id in this release (None: unresolved). sol: vetted solutions.

    post_hoc_dr4: also the post-hoc DR4-covariance Monte Carlo (T-077; README section 2, "Post-hoc R1-R3 with the
    DR4 covariance"), stored under rec["post_hoc_dr4_covariance"]; it never sets the pre-registered verdict."""
    label = rel["label"]
    prim = sel.primary_solutions(sol, params["unvalidated_types"], rel["astrometric_types"]) if not sol.empty else sol
    out, targets = [], []
    for name, t in TARGETS.items():
        p = positions[positions.source_id == id_map.get(name)] if id_map.get(name) is not None else positions.iloc[:0]
        if len(p):
            r = p.iloc[0]
            targets.append({"name": name, "source_id": str(t["gaia_dr3"]), "ra": r.ra, "dec": r.dec, "l": r.l,
                            "b": r.b, "dist_pc": 1000 / r.parallax, "G": r.phot_g_mean_mag})
        rec = {"name": name, "source_id": str(t["gaia_dr3"]), "ref": t["ref"], "m2_paper": t["m2_paper"],
               "m2_paper_err": t["m2_paper_err"], "p_paper_d": t["p_paper"], "m1": t["m1"], "m1_err": t["m1_err"]}
        sid = id_map.get(name)
        if sid is None:
            rec.update(status="unresolved", evaluable=False)
            out.append(rec)
            continue
        rows = prim[prim.source_id == sid] if not prim.empty else prim
        if rows.empty:
            rec.update(status=f"no {label} orbital solution", evaluable=False)
            out.append(rec)
            continue
        row = rows.iloc[0]
        rec["solutions"] = sorted(sol[sol.source_id == sid].nss_solution_type.tolist())
        rec.update(status="computed", solution_type=row.nss_solution_type, period_d=row.period,
                   period_err_d=row.period_error, parallax_mas=row.parallax)
        c = sel.central_mass(row, t["m1"])
        mc = None
        if rel["covariance_trusted"]:
            try:
                mc = orbits.sample_companion_mass(row, t["m1"], t["m1_err"], n=20000, seed=42)
            except (ValueError, KeyError, np.linalg.LinAlgError) as e:
                # corr_vec length, unfitted G, unknown type, missing field, non-PSD covariance
                rec["covariance_error"] = f"{type(e).__name__}: {e}"
                ctx.log(f"{name}: covariance Monte Carlo failed ({rec['covariance_error']})")
        if mc is not None:
            q = lambda a: np.percentile(a, [16, 50, 84])
            m2_lo, m2, m2_hi = q(mc["m2"])
            sig_ours = 0.5 * (m2_hi - m2_lo)
            sig_comb = float(np.hypot(sig_ours, t["m2_paper_err"]))
            dev = (m2 - t["m2_paper"]) / sig_comb
            hist, edges = np.histogram(mc["m2"], bins=60, range=(max(0, m2 - 5 * sig_ours), m2 + 5 * sig_ours))
            rec.update(a0_mas=float(np.median(mc["a0_mas"])), f_m=[float(x) for x in q(mc["f_m"])],
                       m2=[m2_lo, m2, m2_hi], deviation_sigma=float(dev), pass_2sigma=bool(abs(dev) < 2),
                       evaluable=True, m2_hist={"counts": hist, "edges": edges})
            ctx.log(f"{name}: M2 = {m2:.2f} (+{m2_hi - m2:.2f}/-{m2 - m2_lo:.2f}) vs paper {t['m2_paper']} "
                    f"-> {dev:+.2f} sigma")
        else:
            why = rec.get("covariance_error") or "covariance not trusted for this release"
            rec.update(a0_mas=c["a0_mas"], f_m=[None, c["f_m"], None], m2=[None, c["m2"], None],
                       deviation_sigma=None, pass_2sigma=None, evaluable=False,
                       note=f"{why}: central values only (README DR4 addendum)")
            ctx.log(f"{name}: central M2 = {c['m2']:.2f} ({why}; not evaluable)")
        if post_hoc_dr4:
            rec["post_hoc_dr4_covariance"] = post_hoc_dr4_mass(ctx, name, row, t)
            if plx_bias is not None:            # T-081
                rec["post_hoc_dr4_bias_corrected"] = post_hoc_dr4_mass(
                    ctx, name, row, t, parallax_bias=plx_bias.get(int(sid), np.nan),
                    parallax_floor=post_hoc_params(params)["plx_floor_mas"])
                if row.nss_solution_type == "AstroSpectroSB1":          # T-079: parallax-free a1 check
                    b_ = plx_bias.get(int(sid), np.nan)
                    e_ = row.get("eccentricity", np.nan)
                    rho = lambda plx: sel.a1_ratio(c["a0_mas"], plx, row.get("semi_amplitude_primary", np.nan),
                                                   row.period, e_ if np.isfinite(e_) else 0.0,
                                                   row.get("inclination", np.nan))
                    rec["a1_ratio_raw"] = rho(float(row.parallax))
                    if np.isfinite(b_):                                  # T-082 known answer (post hoc)
                        try:
                            mc = sel.rho_mc(row, b_, post_hoc_params(params)["plx_floor_mas"], {"paper": t["m1"]})
                            m2pf = mc["m2_parallax_free"]["paper"]
                            dev = (m2pf - t["m2_paper"]) / t["m2_paper_err"]
                            rec["t082_known_answer"] = {**mc, "rho_consistent_with_1":
                                                        bool(mc["rho_q"][0] <= 1 <= mc["rho_q"][4]),
                                                        "m2_dev_paper_sigma": float(dev),
                                                        "passes": bool(mc["rho_q"][0] <= 1 <= mc["rho_q"][4]
                                                                       and abs(dev) < 2)}
                        except (ValueError, KeyError, TypeError, np.linalg.LinAlgError) as e:
                            rec["t082_known_answer"] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"}
                    rec["a1_ratio_bias_corrected"] = rho(float(row.parallax) - b_ if np.isfinite(b_) else np.nan)
        out.append(rec)
    return out, targets


POST_HOC_DEFAULTS = {"plx_shift_mas": 0.03, "giant_m1": [1.0, 1.5], "rv_grvs_max": 12.0,
                     "exclude_types": ["VIMO", "AstroSpectroSB2"], "plx_floor_mas": 0.007, "t083_n_mocks": 200,
                     "t085_mod": 11, "t085_f_max": 0.02, "t085_n_mocks": 200,
                     "t086_ps_sd_mas": 0.015, "t086_match_pct": 16,
                     "t087_k_cut": 18.6, "t087_a0_cut": 40.7, "t087_window": [0.3, 0.5], "t087_min_n": 30, "t087_n_real": 20,
                     "t084_n_mocks": 200, "t084_sigma_sys_mas": [0.0, 0.02], "t084_lum_dex": 0.1,
                     "t084_tams_factor": [1.0, 2.0], "t084_age_exponent": 2.5, "t094": dict(nuv.DEFAULTS),
                     "t096": dict(nuv2.DEFAULTS)}

# DR4 dormant-black-hole paper, Gaia Collaboration, Mazeh et al., arXiv:2612.04279, Table 1 (read 2026-12-03; [V]):
# companion masses from improved orbits with bias-corrected parallaxes. Descriptive comparison only (T-081).
DR4_PAPER_M2 = {"Gaia BH1": (8.69, 0.20, 0.20), "Gaia BH2": (8.89, 0.15, 0.15), "Gaia BH3": (31.11, 0.60, 0.62)}


def fetch_flame_extra(ctx, schema, label, ids):
    """T-079: FLAME quality and range from ap_xp, and FLAME with GSP-Spec inputs from ap_rvs, for `ids` (DR4).
    Returns {source_id: dict}; a source absent from a table gets NaN/None for that table's fields."""
    ids = sorted({int(i) for i in ids})
    out = {i: {"flags_flame": None, "evolstage_flame": np.nan, "lum_flame": np.nan, "mass_flame_spec": np.nan,
               "mass_flame_spec_lower": np.nan, "mass_flame_spec_upper": np.nan, "flags_flame_spec": None}
           for i in ids}
    for c in _chunks(ids):
        xp = ctx.tap(f"SELECT source_id, flags_flame, evolstage_flame, lum_flame FROM {schema}.ap_xp WHERE source_id IN "
                     f"({_ids(c)})", label="FLAME flags (T-079)", release=label, max_rows=len(c) + 10)
        for r in xp.itertuples():
            out[int(r.source_id)].update(flags_flame=None if pd.isna(r.flags_flame) else str(r.flags_flame),
                                         evolstage_flame=float(r.evolstage_flame) if pd.notna(r.evolstage_flame)
                                         else np.nan,
                                         lum_flame=float(getattr(r, "lum_flame", np.nan))
                                         if pd.notna(getattr(r, "lum_flame", np.nan)) else np.nan)
        rv = ctx.tap(f"SELECT source_id, mass_flame_spec, mass_flame_spec_lower, mass_flame_spec_upper, flags_flame_spec "
                     f"FROM {schema}.ap_rvs WHERE source_id IN ({_ids(c)})", label="FLAME-spec (T-079)",
                     release=label, max_rows=len(c) + 10)
        for r in rv.itertuples():
            out[int(r.source_id)].update(
                mass_flame_spec=float(r.mass_flame_spec) if pd.notna(r.mass_flame_spec) else np.nan,
                mass_flame_spec_lower=float(r.mass_flame_spec_lower) if pd.notna(r.mass_flame_spec_lower) else np.nan,
                mass_flame_spec_upper=float(r.mass_flame_spec_upper) if pd.notna(r.mass_flame_spec_upper) else np.nan,
                flags_flame_spec=None if pd.isna(r.flags_flame_spec) else str(r.flags_flame_spec))
    return out


T085_PARAMS = ["ra", "dec", "parallax", "pmra", "pmdec", "semi_major_axis", "arg_periastron", "pos_ascending_node",
               "inclination", "semi_amplitude_primary", "center_of_mass_velocity", "eccentricity", "period",
               "t_periastron"]
T085_SID = 5296919570584886016


def t085_sample_adql(schema, mod, f_max):
    """T-085 reference sample (README section 2): AstroSpectroSB1 giants with a small spectroscopic mass function."""
    cols = ", ".join(f"o.{p}, o.{p}_error" for p in T085_PARAMS)
    f = ("1.0361e-7 * POWER(1 - o.eccentricity * o.eccentricity, 1.5) * POWER(ABS(o.semi_amplitude_primary), 3) "
         "* o.period / POWER(ABS(SIN(RADIANS(o.inclination))), 3)")
    return (f"SELECT o.source_id, o.solution_type AS nss_solution_type, {cols}, o.bit_index, "
            f"o.correlations AS corr_vec, g.tentative_parallax_bias, g.phot_g_mean_mag, g.bp_rp "
            f"FROM {schema}.nss_two_body_orbit AS o JOIN {schema}.gaia_source AS g ON g.source_id = o.source_id "
            f"WHERE o.solution_type = 'AstroSpectroSB1' AND o.parallax > 0 AND o.parallax / o.parallax_error > 10 "
            f"AND {f} < {f_max} AND g.bp_rp > 0.9 "
            f"AND g.phot_g_mean_mag + 5 * LOG10((o.parallax - g.tentative_parallax_bias) / 100) < 2 "
            f"AND MOD(o.source_id, {int(mod)}) = 0")


def t085(f_rows, sample, params, ok_rows):
    """T-085 (post hoc): error model from the reference sample, the T-082 rule re-applied to the data with it, and the
    T-084 survey null with it (common-mode delta, paired models)."""
    ph = post_hoc_params(params)
    rows = sample.to_dict("records") if hasattr(sample, "to_dict") else list(sample)
    em = sel.error_model(rows, ph["plx_floor_mas"])
    res85 = {"reference_sample": {"n_rows": len(rows), "mod": ph["t085_mod"], "f_max": ph["t085_f_max"]},
           "error_model": em, "error_reading": sel.t085_error_reading(em)}
    if em.get("status") == "not evaluable":
        res85["data_reading"] = res85["survey_reading"] = "not evaluable"
        return res85
    errm = dict(noise_scale=em["s_z"], delta_mean=em["delta_mas"], delta_sd=em["delta_sd_boot"], rho_scale=em["s"])
    cand = [r for r in f_rows if "_t085_args" in r]
    fac = lambda p, bias, v: 1.0 if v == "cat" else (float(p["parallax"]) / (float(p["parallax"]) - bias)) ** 2
    errs = (ValueError, KeyError, TypeError, ArithmeticError, np.linalg.LinAlgError)
    data = {}
    for v in ("cat", "corr"):
        ids, n_ev, failed = [], 0, []
        for r in cand:
            p, bias, m1, lum, m1s = r["_t085_args"]
            try:
                mc = sel.rho_mc(p, bias, ph["plx_floor_mas"], m1s, lum_giant=lum * fac(p, bias, v), **errm)
                n_ev += 1
                if sel.dark_consistency(mc, m1s)["dark_consistent"]:
                    ids.append(int(r["source_id"]))
            except errs:
                failed.append(int(r["source_id"]))
        data[v] = {"n_evaluated": n_ev, "n_dark_consistent": len(ids), "dark_consistent": ids, "failed": failed}
    res85["data"] = data
    evaluated = [int(r["source_id"]) for r in cand]
    res85["data_reading"] = ("not evaluable" if T085_SID not in evaluated or not data["cat"]["n_evaluated"]
                             else f"{T085_SID} stays dark-consistent under the measured error model"
                             if T085_SID in data["cat"]["dark_consistent"]
                             else f"{T085_SID} does not stay dark-consistent under the measured error model")
    n = ph["t085_n_mocks"]
    common = np.random.default_rng(85085).normal(em["delta_mas"], em["delta_sd_boot"], n)
    n_obs = sum(r["t082"]["dark_consistent"] for r in ok_rows)
    survey = {}
    for v in ("cat", "corr"):
        for model in ("luminous_equal", "luminous_max", "dark"):
            per = {}
            for r in cand:
                p, bias, m1, lum, m1s = r["_t085_args"]
                try:
                    per[r["source_id"]] = sel.null_mocks(
                        p, bias, ph["plx_floor_mas"], m1s, m1, lum, model, n_mocks=n, lum_dex=ph["t084_lum_dex"],
                        tams_factor=tuple(ph["t084_tams_factor"]), age_exponent=ph["t084_age_exponent"],
                        err=errm, common_delta=common,
                        lum_factor=fac(p, bias, v), seed=85000 + 1000 * (int(p["source_id"]) % 100003))
                except errs as e:
                    per[r["source_id"]] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"}
            outs = {k: x.pop("_outcomes") for k, x in per.items() if "_outcomes" in x}
            summ = sel.t084_summary(per, n_obs)
            summ["n_observed_t085_data"] = data[v]["n_dark_consistent"]
            summ.update(sel.survey_common(outs))
            summ["p_at_least_one_zero_upper"] = sel.p_zero_upper(per)
            survey[f"{model}_{v}"] = summ
    res85["survey"] = survey
    pc = survey["luminous_equal_cat"]["p_at_least_one_common"]
    res85["survey_reading"] = ("not evaluable" if not np.isfinite(pc) or not survey["luminous_equal_cat"]["n_sources"]
                             else sel.T084_EXPECTED if pc >= 0.05 else sel.T084_UNLIKELY)
    return res85


def t086(f_rows, sample, params, ok_rows):
    """T-086 (post hoc): the error model on reference rows matched to the survivors' K and a0 S/N, with and without
    the catalogue correlations; readings 2 and 3 with the matched (s, delta), s_z = 1 and a per-source zero-point
    term."""
    ph = post_hoc_params(params)
    rows = sample.to_dict("records") if hasattr(sample, "to_dict") else list(sample)
    cand = [r for r in f_rows if "_t085_args" in r]
    k_sv = [sel.snr(r["_t085_args"][0], "semi_amplitude_primary", "semi_amplitude_primary_error") for r in cand]
    a_sv = [sel.snr(r["_t085_args"][0], "semi_major_axis", "semi_major_axis_error") for r in cand]
    pct_used, matched, k_cut, a_cut = None, [], float("nan"), float("nan")
    for pct in [ph["t086_match_pct"]] + [x for x in (10, 5, 0) if x < ph["t086_match_pct"]]:
        if not cand:
            break
        k_cut = float(np.nanpercentile(k_sv, pct))
        a_cut = float(np.nanpercentile(a_sv, pct))
        matched = [r for r in rows if sel.snr(r, "semi_amplitude_primary", "semi_amplitude_primary_error") >= k_cut
                   and sel.snr(r, "semi_major_axis", "semi_major_axis_error") >= a_cut]
        pct_used = pct
        if len(matched) >= 100:
            break
    em = (sel.error_model(matched, ph["plx_floor_mas"]) if len(matched) >= 100
          else {"status": "not evaluable", "n_ok": len(matched)})
    res86 = {"match": {"pct_used": pct_used, "k_snr_cut": k_cut, "a0_snr_cut": a_cut, "n_matched": len(matched),
                       "n_reference": len(rows)},
             "error_model_matched": em,
             "error_model_matched_no_corr": sel.error_model(sel.zero_correlations(matched), ph["plx_floor_mas"]),
             "error_model_all_no_corr": sel.error_model(sel.zero_correlations(rows), ph["plx_floor_mas"]),
             "error_reading": sel.t085_error_reading(em)}
    if em.get("status") == "not evaluable":       # README: fall back to T-085's all-row (s, delta)
        em = sel.error_model(rows, ph["plx_floor_mas"])
        res86["fallback_all_rows"] = True
        if em.get("status") == "not evaluable":
            res86["data_reading"] = res86["survey_reading"] = "not evaluable"
            return res86
    else:
        res86["ci_widths"] = {"s": em["s_ci95"][1] - em["s_ci95"][0], "delta": em["delta_ci95"][1] - em["delta_ci95"][0]}
    errs = (ValueError, KeyError, TypeError, ArithmeticError, np.linalg.LinAlgError)
    common = np.random.default_rng(86086).normal(em["delta_mas"], em["delta_sd_boot"], ph["t085_n_mocks"])
    n_obs = sum(r["t082"]["dark_consistent"] for r in ok_rows)
    variants = {"ps": ph["t086_ps_sd_mas"], "ps0": 0.0}
    data, survey = {}, {}
    for vname, ps in variants.items():
        errm = dict(noise_scale=1.0, rho_scale=em["s"], delta_mean=em["delta_mas"],
                    delta_sd=float(np.hypot(em["delta_sd_boot"], ps)))
        ids, n_ev, failed = [], 0, []
        for r in cand:
            p, bias, m1, lum, m1s = r["_t085_args"]
            try:
                mc = sel.rho_mc(p, bias, ph["plx_floor_mas"], m1s, lum_giant=lum, **errm)
                n_ev += 1
                if sel.dark_consistency(mc, m1s)["dark_consistent"]:
                    ids.append(int(r["source_id"]))
            except errs:
                failed.append(int(r["source_id"]))
        data[vname] = {"n_evaluated": n_ev, "n_dark_consistent": len(ids), "dark_consistent": ids, "failed": failed}
        for model in ("luminous_equal", "luminous_max", "dark"):
            per = {}
            for r in cand:
                p, bias, m1, lum, m1s = r["_t085_args"]
                try:
                    per[r["source_id"]] = sel.null_mocks(
                        p, bias, ph["plx_floor_mas"], m1s, m1, lum, model, n_mocks=ph["t085_n_mocks"],
                        lum_dex=ph["t084_lum_dex"], tams_factor=tuple(ph["t084_tams_factor"]),
                        age_exponent=ph["t084_age_exponent"], err={**errm, "per_source_sd": ps},
                        common_delta=common, seed=86000 + 1000 * (int(p["source_id"]) % 100003))
                except errs as e:
                    per[r["source_id"]] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"}
            outs = {k: x.pop("_outcomes") for k, x in per.items() if "_outcomes" in x}
            summ = sel.t084_summary(per, n_obs)
            summ["n_observed_t086_data"] = data[vname]["n_dark_consistent"]
            summ.update(sel.survey_common(outs))
            summ["p_at_least_one_zero_upper"] = sel.p_zero_upper(per)
            survey[f"{model}_{vname}"] = summ
    res86["data"], res86["survey"] = data, survey
    evaluated = [int(r["source_id"]) for r in cand]
    res86["data_reading"] = ("not evaluable" if T085_SID not in evaluated or not data["ps"]["n_evaluated"]
                             or T085_SID in data["ps"]["failed"]
                             else f"{T085_SID} stays dark-consistent under the matched error model"
                             if T085_SID in data["ps"]["dark_consistent"]
                             else f"{T085_SID} does not stay dark-consistent under the matched error model")
    pc = survey["luminous_equal_ps"]["p_at_least_one_common"]
    res86["survey_reading"] = ("not evaluable" if not np.isfinite(pc) or not survey["luminous_equal_ps"]["n_sources"]
                               else sel.T084_EXPECTED if pc >= 0.05 else sel.T084_UNLIKELY)
    return res86


def t087(f_rows, sample, params, match=None):
    """T-087 (post hoc): rule offset in each survivor's parallax window; data re-evaluation; selection mock."""
    ph = post_hoc_params(params)
    rows = sample.to_dict("records") if hasattr(sample, "to_dict") else list(sample)
    stats = sel.rho_stats(rows, ph["plx_floor_mas"])
    cand = [r for r in f_rows if "_t085_args" in r]
    match = match or {}
    k_cut = float(match.get("k_snr_cut", ph["t087_k_cut"]))       # T-086's computed cuts (README)
    a0_cut = float(match.get("a0_snr_cut", ph["t087_a0_cut"]))
    errs = (ValueError, KeyError, TypeError, ArithmeticError, np.linalg.LinAlgError)
    windows, data = {}, {"o": [], "o_minus_se": [], "o_plus_se": []}
    failed = []
    for r in cand:
        p, bias, m1, lum, m1s = r["_t085_args"]
        sid = int(r["source_id"])
        w = sel.window_offset(stats, float(p["parallax"]) - bias, k_cut, tuple(ph["t087_window"]), ph["t087_min_n"])
        windows[str(sid)] = {k: (round(v, 6) if isinstance(v, float) else v) for k, v in w.items()}
        if "offset" not in w:
            continue
        for key, o in (("o", w["offset"]), ("o_minus_se", w["offset"] - w["se"]), ("o_plus_se", w["offset"] + w["se"])):
            try:
                mc = sel.rho_mc(p, bias, ph["plx_floor_mas"], m1s, lum_giant=lum, rho_scale=o)
                if sel.dark_consistency(mc, m1s)["dark_consistent"]:
                    data[key].append(sid)
            except errs:
                failed.append(f"{sid}:{key}")
    offs = [v["offset"] for v in windows.values() if "offset" in v]
    res87 = {"n_reference_rows_with_rho": int(len(stats)), "windows": windows,
             "offset_median": float(np.median(offs)) if offs else float("nan"),
             "offset_range": [float(min(offs)), float(max(offs))] if offs else None,
             "n_windows_evaluable": len(offs), "n_survivors_evaluated": len(cand),
             "cuts": {"k_snr": k_cut, "a0_snr": a0_cut},
             "data": {k: {"n_dark_consistent": len(v), "dark_consistent": v} for k, v in data.items()},
             "data_failed": failed}
    w0 = windows.get(str(T085_SID), {})
    res87["data_reading"] = ("not evaluable" if "offset" not in w0 or f"{T085_SID}:o" in failed
                             else f"{T085_SID} stays dark-consistent with its parallax-window offset"
                             if T085_SID in data["o"]
                             else f"{T085_SID} does not stay dark-consistent with its parallax-window offset")
    mocks = {}
    for name, a0c in (("with_a0_cut", a0_cut), ("without_a0_cut", None)):
        reals = []
        for k in range(ph["t087_n_real"]):
            ms = sel.selection_mock(rows, ph["plx_floor_mas"], ph["t085_f_max"], k_cut, a0_cut=a0c, seed=87000 + k)
            em = sel.error_model(ms, ph["plx_floor_mas"], n_boot=20, seed=87500 + k)
            ok_ = em.get("status") != "not evaluable"
            reals.append({"n_selected": len(ms), "s": em["s"] if ok_ else float("nan"),
                          "delta_mas": em["delta_mas"] if ok_ else float("nan"),
                          "s_z": em["s_z"] if ok_ else float("nan")})
        d = np.array([x["delta_mas"] for x in reals])
        s_ = np.array([x["s"] for x in reals])
        mocks[name] = {"realisations": reals, "delta_median": float(np.nanmedian(d)),
                       "n_delta_positive": int(np.sum(d > 0)), "s_median": float(np.nanmedian(s_)),
                       "rho_excess_at_0.414_median": float(np.nanmedian(s_ + d / 0.414))}
    res87["selection_mock"] = mocks
    res87["selection_reading"] = sel.t087_selection_reading(
        [x["delta_mas"] for x in mocks["with_a0_cut"]["realisations"]])
    return res87


def t088_margins(f_rows, params, t087_res):
    """T-088 (post hoc): inner-pair fractions and flip thresholds of the T-082 rule for T085_SID."""
    ph = post_hoc_params(params)
    row = next((r for r in f_rows if "_t085_args" in r and int(r["source_id"]) == T085_SID), None)
    if row is None:
        return {"status": "not evaluable"}
    try:
        return _t088_margins(row, ph, t087_res)
    except (ValueError, KeyError, TypeError, ArithmeticError, np.linalg.LinAlgError) as e:
        return {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"}


def _t088_margins(row, ph, t087_res):
    p, bias, m1, lum, m1s = row["_t085_args"]
    floor = ph["plx_floor_mas"]
    fr = lambda **kw: {k: v["frac_beta_below_pair"] for k, v in sel.rho_mc(p, bias, floor, m1s, **kw)["inner_pair"].items()}
    res88 = {"fractions": {"t082": fr(lum_giant=lum)}}
    w = (t087_res or {}).get("windows", {}).get(str(T085_SID), {})   # T-087 offsets (stored to 6 decimals)
    if "offset" in w:
        for key, o in (("o", w["offset"]), ("o_minus_se", w["offset"] - w["se"]), ("o_plus_se", w["offset"] + w["se"])):
            res88["fractions"][key] = fr(lum_giant=lum, rho_scale=o)
    dc = lambda **kw: sel.dark_consistency(sel.rho_mc(p, bias, floor, m1s, **kw), m1s)["dark_consistent"]
    if not dc(lum_giant=lum):
        res88["status"] = "the source is not dark-consistent as run"
        return res88
    brackets = {"rho_offset": (0.0, 0.1, lambda v: dc(lum_giant=lum, rho_scale=v)),
                "parallax_shift_mas": (0.0, 0.05, lambda v: dc(lum_giant=lum, delta_mean=v)),
                "parallax_scatter_mas": (0.0, 0.05, lambda v: dc(lum_giant=lum, delta_sd=v)),
                "luminosity_factor": (1.0, 3.0, lambda v: dc(lum_giant=lum * v))}
    thr = {k: sel.flip_threshold(f, lo, hi) for k, (lo, hi, f) in brackets.items()}
    res88["flip_thresholds"] = thr
    plx_err = float(np.hypot(float(p["parallax_error"]), floor))
    units = {"rho_offset": ("T-087 standard errors", w.get("se")),
             "parallax_shift_mas": ("parallax errors (with floor)", plx_err),
             "parallax_scatter_mas": ("parallax errors (with floor)", plx_err)}
    res88["in_uncertainty_units"] = {k: (None if thr[k] is None or not u else {"value": thr[k] / u, "unit": name})
                                     for k, (name, u) in units.items()}
    lf = thr["luminosity_factor"]
    res88["in_uncertainty_units"]["luminosity_factor"] = (None if lf is None else
                                                          {"value": float(np.log10(lf)), "unit": f"dex (T-084 assumed {ph['t084_lum_dex']})"})
    res88["reading"] = "; ".join(f"{k} {('none in range' if v is None else f'{v:.4g}')}" for k, v in thr.items())
    return res88


def t088_record(ctx, label):
    """T-088 (post hoc): DR3 position, GALEX GR6+7 within 5 arcsec, SIMBAD entry of T085_SID (descriptive)."""
    rec = {}
    try:
        pos = ctx.tap(f"SELECT ra, dec, phot_g_mean_mag, bp_rp FROM gaiadr3.gaia_source WHERE source_id = {T085_SID}",
                      label="T-088 position", release=label, max_rows=2)
        ra, dec = float(pos.ra.iloc[0]), float(pos.dec.iloc[0])
        rec["position"] = {"ra": ra, "dec": dec, "g": float(pos.phot_g_mean_mag.iloc[0]), "bp_rp": float(pos.bp_rp.iloc[0])}
    except Exception as e:   # noqa: BLE001 (any query failure is recorded, never fatal)
        if "TooLarge" in type(e).__name__ or "Budget" in type(e).__name__:
            raise
        rec["position"] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"}
        rec["uv_reading"] = rec["simbad_reading"] = "not evaluable"
        return rec
    try:
        gx = ctx.tap(f"SELECT RAJ2000, DEJ2000, NUVmag, e_NUVmag, FUVmag, e_FUVmag, "
                     f"DISTANCE(POINT('ICRS', RAJ2000, DEJ2000), POINT('ICRS', {ra}, {dec})) * 3600 AS sep_arcsec "
                     f"FROM \"II/335/gr6x7\" "
                     f"WHERE 1 = CONTAINS(POINT('ICRS', RAJ2000, DEJ2000), CIRCLE('ICRS', {ra}, {dec}, {5 / 3600}))",
                     "vizier", label="T-088 GALEX", max_rows=20)
        low = {c.lower(): c for c in gx.columns}
        rows = [{k: (None if pd.isna(r[c]) else float(r[c])) for k, c in low.items()} for _, r in gx.iterrows()]
        rec["galex"] = {"n_rows": len(rows), "rows": rows}
        if rows and "nuvmag" not in low:
            rec["uv_reading"] = "not evaluable"
        else:
            nuv = [r["nuvmag"] for r in rows if r.get("nuvmag") is not None]
            rec["uv_reading"] = ("GALEX has an NUV detection within 5 arcsec (separation recorded)" if nuv
                                 else "no GALEX row within 5 arcsec (not observed or not detected; the catalogue "
                                      "lists detections only)" if not rows
                                 else "GALEX rows within 5 arcsec without an NUV magnitude")
    except Exception as e:   # noqa: BLE001
        if "TooLarge" in type(e).__name__ or "Budget" in type(e).__name__:
            raise
        rec["galex"] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"}
        rec["uv_reading"] = "not evaluable"
    try:
        sb = ctx.tap(f"SELECT b.main_id, b.otype, b.sp_type, b.nbref FROM basic AS b JOIN ident AS i ON i.oidref = b.oid "
                     f"WHERE i.id = 'Gaia DR3 {T085_SID}'", "simbad", label="T-088 SIMBAD", max_rows=5)
        if not len(sb):                                   # fallback: a 5 arcsec cone on SIMBAD positions
            sb = ctx.tap(f"SELECT main_id, otype, sp_type, nbref, "
                         f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra}, {dec})) * 3600 AS sep_arcsec FROM basic "
                         f"WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {5 / 3600})) "
                         f"ORDER BY sep_arcsec", "simbad", label="T-088 SIMBAD cone", max_rows=5)
            rec["simbad_by"] = "cone (nearest of the rows within 5 arcsec)"
            if len(sb):
                rec["simbad_cone_rows"] = [{"main_id": str(x.main_id), "sep_arcsec": float(x.sep_arcsec)}
                                           for x in sb.itertuples()]
        if len(sb):
            r = sb.iloc[0]
            sp = None if pd.isna(r.sp_type) or not str(r.sp_type).strip() else str(r.sp_type)
            rec["simbad"] = {"main_id": str(r.main_id), "otype": str(r.otype), "sp_type": sp,
                             "nbref": None if pd.isna(r.nbref) else int(r.nbref)}
            rec["simbad_reading"] = ("SIMBAD lists a spectral type" if sp
                                     else "SIMBAD lists the source without a spectral type")
        else:
            rec["simbad"] = {"n_rows": 0}
            rec["simbad_reading"] = "SIMBAD does not list the source"
    except Exception as e:   # noqa: BLE001
        if "TooLarge" in type(e).__name__ or "Budget" in type(e).__name__:
            raise
        rec["simbad"] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"}
        rec["simbad_reading"] = "not evaluable"
    return rec


# T-089 (post hoc): one retry of T-088's catalogue record through the CfA mirrors, then frozen in
# results/catalogue_record.json (README section 2, T-089)
CATALOGUE_RECORD = "catalogue_record"
CFA_SIMBAD_TAP = "https://simbad.cfa.harvard.edu/simbad/sim-tap/sync"
CFA_VIZIER_ASU = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
GALEX_TABLE = "II/335/galex_ais"          # GUVcat_AIS GR6+7 (T-088's "II/335/gr6x7" does not exist)
GALEX_COLS = ("RAJ2000", "DEJ2000", "NUVmag", "e_NUVmag", "FUVmag", "e_FUVmag")


def uv_reading(rows, has_nuv_column):
    if rows and not has_nuv_column:
        return "not evaluable"
    nuv = [r for r in rows if r.get("nuvmag") is not None]
    return ("GALEX has an NUV detection within 5 arcsec (separation recorded)" if nuv
            else "no GALEX row within 5 arcsec (not observed or not detected; the catalogue lists detections only)"
            if not rows else "GALEX rows within 5 arcsec without an NUV magnitude")


def simbad_reading(row):
    if row is None:
        return "SIMBAD does not list the source"
    return "SIMBAD lists a spectral type" if row.get("sp_type") else "SIMBAD lists the source without a spectral type"


def t089_record(ctx, position):
    """T-089 (post hoc): GALEX GUVcat_AIS (VizieR ASU at CfA) and SIMBAD (sim-tap at CfA) for T085_SID at the DR3
    position of T-088's record; T-088's readings 2 and 3. Query failures are recorded, never fatal."""
    from urllib.parse import quote, urlencode
    rec = {"endpoints": {"galex": f"{CFA_VIZIER_ASU} -source={GALEX_TABLE}", "simbad": CFA_SIMBAD_TAP}}
    ra = _num(position.get("ra")) if isinstance(position, dict) else None
    dec = _num(position.get("dec")) if isinstance(position, dict) else None
    if ra is None or dec is None:
        rec["uv_reading"] = rec["simbad_reading"] = "not evaluable"
        rec["status"] = "not evaluable (no DR3 position in T-088's record)"
        return rec
    try:
        url = CFA_VIZIER_ASU + "?" + urlencode({"-source": GALEX_TABLE, "-c": f"{ra:.7f} {dec:+.7f}", "-c.rs": "5",
                                                 "-out.max": "50", "-out": ",".join(GALEX_COLS)})
        text = Path(ctx.http(url, label="T-089 GALEX (CfA VizieR)", max_bytes=200_000)).read_text(
            encoding="utf-8", errors="replace")
        if "#Table" not in text and "#Name" not in text:
            raise RuntimeError("no table in the ASU reply: " + text[-300:].replace("\n", " "))
        names, rows_s = parse_asu_tsv(text)
        missing = [c for c in ("RAJ2000", "DEJ2000", "NUVmag") if c not in names]
        if missing:
            raise RuntimeError(f"ASU reply without the columns {missing}")
        rows = []
        for r in rows_s:
            x = {c.lower(): _num(r.get(c)) for c in GALEX_COLS if c in r}
            if x.get("raj2000") is not None and x.get("dej2000") is not None:
                x["sep_arcsec"] = sep_arcsec(ra, dec, x["raj2000"], x["dej2000"])
            rows.append(x)
        rec["galex"] = {"n_rows": len(rows), "rows": rows, "columns": names,
                        "reply_info": [ln[:200] for ln in text.splitlines() if ln.startswith(("#Table", "#Name"))][:4]}
        rec["uv_reading"] = uv_reading(rows, "NUVmag" in names)
    except Exception as e:   # noqa: BLE001 (any query failure is recorded, never fatal)
        if "TooLarge" in type(e).__name__ or "Budget" in type(e).__name__:
            raise
        rec["galex"] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"[:500]}
        rec["uv_reading"] = "not evaluable"

    def simbad(adql, label):
        url = CFA_SIMBAD_TAP + "?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY=" + quote(adql)
        p = Path(ctx.http(url, label=label, max_bytes=200_000))
        head = p.read_text(encoding="utf-8-sig", errors="replace").lstrip()[:200]
        if "main_id" not in [c.strip() for c in head.split("\n", 1)[0].replace('"', "").split(",")]:   # not the CSV
            raise RuntimeError("SIMBAD reply is not the expected CSV: " + head[:120].replace("\n", " "))
        return pd.read_csv(p, dtype=str, keep_default_na=False, encoding="utf-8-sig")
    try:
        sb = simbad(f"SELECT b.main_id, b.otype, b.sp_type, b.nbref FROM basic AS b JOIN ident AS i ON i.oidref = b.oid "
                    f"WHERE i.id = 'Gaia DR3 {T085_SID}'", "T-089 SIMBAD (CfA)")
        rec["simbad_by"] = "identifier"
        if not len(sb):
            sb = simbad(f"SELECT main_id, otype, sp_type, nbref, "
                        f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra}, {dec})) * 3600 AS sep_arcsec FROM basic "
                        f"WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra}, {dec}, {5 / 3600})) "
                        f"ORDER BY sep_arcsec", "T-089 SIMBAD cone (CfA)")
            rec["simbad_by"] = "cone (nearest of the rows within 5 arcsec)"
            if len(sb):
                rec["simbad_cone_rows"] = [{"main_id": r["main_id"], "sep_arcsec": _num(r["sep_arcsec"])}
                                           for _, r in sb.iterrows()]
        if len(sb) and "main_id" not in sb.columns:
            raise RuntimeError("SIMBAD reply without a main_id column: " + ",".join(sb.columns)[:200])
        row = None
        if len(sb):
            r = sb.iloc[0]
            sp = str(r.get("sp_type", "")).strip() or None
            nb = _num(r.get("nbref"))
            row = {"main_id": str(r["main_id"]), "otype": str(r.get("otype", "")), "sp_type": sp,
                   "nbref": None if nb is None else int(nb)}
        rec["simbad"] = row if row is not None else {"n_rows": 0}
        rec["simbad_reading"] = simbad_reading(row)
    except Exception as e:   # noqa: BLE001
        if "TooLarge" in type(e).__name__ or "Budget" in type(e).__name__:
            raise
        rec["simbad"] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"[:500]}
        rec["simbad_reading"] = "not evaluable"
    return rec


def catalogue_records(ctx, label, results_dir=None):
    """README section 2, T-089: the frozen file if it exists (no query); otherwise T-088's record as committed in
    summary.json (not re-queried; queried only if no committed record exists) and one T-089 retry. Returns
    (t088 record, t089 record, the frozen file's content)."""
    rd_ = Path(results_dir) if results_dir is not None else Path(__file__).parent / "results"
    f = rd_ / f"{CATALOGUE_RECORD}.json"
    if f.exists():               # a frozen file that cannot be read stops the run (nothing written, no query)
        try:
            fr = json.loads(f.read_text(encoding="utf-8"))
            ok = fr.get("status") == "frozen" and isinstance(fr.get("t088"), dict) and isinstance(fr.get("t089"), dict)
        except (OSError, ValueError, AttributeError) as e:
            raise SystemExit(f"results/{CATALOGUE_RECORD}.json cannot be read ({e}); nothing written") from None
        if not ok:              # e.g. a DR3 run's placeholder: restore the frozen file from results/dr4/
            raise SystemExit(f"results/{CATALOGUE_RECORD}.json is not a frozen record (restore it from git or from "
                             f"results/dr4/{CATALOGUE_RECORD}.json); nothing written")
        return fr["t088"], fr["t089"], fr
    t088 = None
    sp = rd_ / "summary.json"
    if sp.exists():
        t088 = (json.loads(sp.read_text(encoding="utf-8")).get("post_hoc_dr4", {}).get("t088", {}).get("record"))
    if not isinstance(t088, dict):           # never re-queried (README section 2, T-089)
        t088 = {"status": "not available (no committed T-088 record)"}
    t089 = t089_record(ctx, t088.get("position"))
    fr = {"status": "frozen", "frozen_on": time.strftime("%Y-%m-%d"), "rule": "README section 2, T-089",
          "note": "read by every later run instead of querying; changing it needs a new to-do item",
          "t088": t088, "t089": t089}
    return t088, t089, fr


def t094_source_inputs(f_rows, ph):
    """T-094: the source's DR4 parallax, its error and bias, the parallax floor and T-082's parallax-free M2 medians
    (from the rows of this run; no network)."""
    row = next((r for r in f_rows if "_t085_args" in r and int(r["source_id"]) == T085_SID), None)
    if row is None or "m2_parallax_free" not in row.get("t082", {}):
        return None
    p, bias = row["_t085_args"][0], row["_t085_args"][1]
    return {"source_id": T085_SID, "parallax_dr4": float(p["parallax"]), "parallax_error_dr4": float(p["parallax_error"]),
            "parallax_bias": float(bias), "plx_floor_mas": float(ph["plx_floor_mas"]),
            "m2": {k: float(v) for k, v in row["t082"]["m2_parallax_free"].items()}}


def t094_record(ctx, src, params, t088_rec, results_dir=None):
    """README section 2, T-094: (readings, frozen content or None). The DR3 position, G and BP-RP are T-088's
    (frozen in catalogue_record.json); without them nothing is queried."""
    prm = {**nuv.DEFAULTS, **(post_hoc_params(params).get("t094") or {})}
    pos = (t088_rec or {}).get("position") or {}
    vals = {k: _num(pos.get(k)) for k in ("ra", "dec", "g", "bp_rp")}
    rd_ = Path(results_dir) if results_dir is not None else Path(__file__).parent / "results"
    f = rd_ / f"{nuv.NUV_RECORD}.json"
    frozen = False
    if f.exists():               # a frozen file needs no position; an unreadable one is refused by nuv_record
        try:
            frozen = json.loads(f.read_text(encoding="utf-8")).get("status") == "frozen"
        except (OSError, ValueError, AttributeError):
            frozen = True
    if not frozen:               # absent or "not frozen": the queries would be sent (gate 2: guard before any retry)
        if None in vals.values():
            return {"status": "not evaluable (no position)"}, None
        if not np.isfinite(src["parallax_bias"]):
            return {"status": "not evaluable (no parallax bias)"}, None
    return nuv.nuv_record(ctx, {**src, **vals}, prm, rd_)


def t096_record(ctx, t094_fr, params, results_dir=None):
    """README section 2, T-096: (readings, frozen content or None). The source inputs are T-094's frozen ones (the
    content of nuv_record.json, never written here); without a frozen T-094 record nothing is queried."""
    prm = {**nuv2.DEFAULTS, **(post_hoc_params(params).get("t096") or {})}
    rd_ = Path(results_dir) if results_dir is not None else Path(__file__).parent / "results"
    return nuv2.nuv2_record(ctx, t094_fr, prm, rd_)


def fetch_parallax_bias(ctx, schema, label, ids):
    """T-081: gaia_source.tentative_parallax_bias [mas] of `ids` (DR4); missing or NULL -> NaN."""
    ids = sorted({int(i) for i in ids})
    if not ids:
        return {}
    frames = [ctx.tap(f"SELECT source_id, tentative_parallax_bias FROM {schema}.gaia_source "
                      f"WHERE source_id IN ({_ids(c)})", label="parallax bias (T-081)", release=label,
                      max_rows=len(c) + 10) for c in _chunks(ids)]
    df = pd.concat(frames, ignore_index=True)
    out = {int(r.source_id): float(r.tentative_parallax_bias) if pd.notna(r.tentative_parallax_bias) else np.nan
           for r in df.itertuples()}
    return {i: out.get(i, np.nan) for i in ids}


def post_hoc_params(params):
    return {**POST_HOC_DEFAULTS, **(params.get("post_hoc") or {})}


def post_hoc_dr4_mass(ctx, name, row, t, n=20000, seed=42, parallax_bias=0.0, parallax_floor=0.0):
    """T-077, post hoc: R1-R3's rule with the DR4 covariance over Campbell elements (astrolab.orbits); T-081: with the
    parallax bias subtracted and a floor added in quadrature."""
    try:
        if not np.isfinite(parallax_bias):
            raise ValueError("no tentative_parallax_bias for this source")
        mc = orbits.sample_companion_mass_dr4(row, t["m1"], t["m1_err"], n=n, seed=seed,
                                              parallax_bias=parallax_bias, parallax_floor=parallax_floor)
    except (ValueError, KeyError, TypeError, np.linalg.LinAlgError) as e:
        ctx.log(f"{name}: post-hoc DR4 covariance failed ({type(e).__name__}: {e})")
        return {"status": "not evaluable", "label": f"not evaluable ({type(e).__name__}: {e})",
                "error": f"{type(e).__name__}: {e}"}
    q = lambda a: [float(x) for x in np.percentile(a, [16, 50, 84])]
    m2 = q(mc["m2"])
    sig = 0.5 * (m2[2] - m2[0])
    comb = float(np.hypot(sig, t["m2_paper_err"]))
    dev = (m2[1] - t["m2_paper"]) / comb
    ctx.log(f"{name}: post-hoc DR4 covariance M2 = {m2[1]:.2f} (+{m2[2] - m2[1]:.2f}/-{m2[1] - m2[0]:.2f}) vs paper "
            f"{t['m2_paper']} -> {dev:+.2f} sigma")
    rec = {"status": "computed", "m2": m2, "f_m": q(mc["f_m"]), "a0_mas": q(mc["a0_mas"]),
            "parallax": q(mc["parallax"]), "deviation_sigma": float(dev), "sigma_combined": comb,
            "pass_2sigma": bool(abs(dev) < 2), "label": "post-hoc pass" if abs(dev) < 2 else "post-hoc fail",
            "n": n, "seed": seed,
            "note": "post hoc (T-077): not the pre-registered R1-R3, which stay not evaluable"}
    if parallax_bias or parallax_floor:
        rec.update(parallax_bias=float(parallax_bias), parallax_floor=float(parallax_floor),
                   note="post hoc (T-081: bias-corrected parallax, floor): not the pre-registered R1-R3")
        ref = DR4_PAPER_M2.get(name)
        if ref is not None:
            sig_ref = ref[2] if m2[1] > ref[0] else ref[1]          # (m2, lower, upper): the side towards ours
            rec["vs_dr4_paper"] = {"m2": ref[0], "deviation_sigma": float((m2[1] - ref[0]) / np.hypot(sig, sig_ref))}
    return rec


def post_hoc_targets(repro, ref_dir, shift):
    """T-078 (b): central M2 of the targets with the DR4 parallax shifted by +/-shift and, where DR3 has an
    orbit, with the DR3 parallax (the DR4 a0, P and M1 kept). Uses the central f_M of reproduce_targets; if
    the DR4 covariance becomes trusted (T-077) rec["f_m"][1] is a Monte Carlo median and the shifted values
    are then medians of f_M, not of M2."""
    dr3 = {r["name"]: r for r in _rows_list(json.loads((ref_dir / "reproduction.json").read_text(encoding="utf-8")))}
    out = {}
    for rec in repro:
        if rec.get("status") != "computed":
            continue
        fm, plx, m1 = rec["f_m"][1], rec["parallax_mas"], rec["m1"]
        o = {"m2_central": rec["m2"][1], "parallax_dr4": plx}
        for d in (+shift, -shift):
            o[f"m2_plx{d:+.3f}"] = float(orbits.companion_mass(sel.shifted_fm(fm, plx, d), m1))
        plx3 = dr3.get(rec["name"], {}).get("parallax_mas")
        if plx3 is not None:
            o["parallax_dr3"] = plx3
            o["m2_with_dr3_parallax"] = float(orbits.companion_mass(sel.shifted_fm(fm, plx, plx3 - plx), m1))
        out[rec["name"]] = o
    return out


def _rows_list(obj):
    return obj["rows"] if isinstance(obj, dict) and "rows" in obj else obj


# ---------------------------------------------------------------------------------------------
# DR4-only criteria (README DR4 addendum to section 2)

def resolve_dr3_ids(ctx, schema, label, rel, ref_dir, nbs=None):
    """Direct id + identity check; then the validated cross-match table (check_neighbourhood) for
    the ids that failed. nbs=None: direct-id resolution only (declared for this release)."""
    ref = _rows(json.loads((ref_dir / "reference_ids.json").read_text(encoding="utf-8")))
    ref["source_id"] = ref.source_id.astype("int64")
    frames = [ctx.tap(f"SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag FROM {schema}.gaia_source "
                      f"WHERE source_id IN ({_ids(c)})", label="DR3 id resolution", release=label,
                      max_rows=len(c) + 10) for c in _chunks(ref.source_id)]
    found = pd.concat(frames, ignore_index=True)
    res = sel.resolve_ids(ref, found, rel["epoch_gap_yr"])
    res.attrs["neighbourhood"] = "none declared for this release: direct-id resolution only" if not nbs else "not needed"
    failed = [int(i) for i in res.dr3_id[res.dr4_id.isna()]]
    if not nbs or not failed:
        return res
    nb = pd.concat([ctx.tap(f"SELECT {nbs['old']} AS old_id, {nbs['new']} AS new_id, {nbs['distance']} AS dist "
                            f"FROM {schema}.{nbs['table']} WHERE {nbs['old']} IN ({_ids(c)})",
                            label="DR3-DR4 neighbourhood", release=label, max_rows=50 * len(c))
                    for c in _chunks(failed)], ignore_index=True)
    nb["dist_arcsec"] = nb.dist.astype(float) * nbs["distance_to_arcsec"]
    new_ids = sorted(set(nb.new_id.astype("int64")))
    if new_ids:
        found_new = pd.concat([ctx.tap(f"SELECT source_id, ra, dec, pmra, pmdec, phot_g_mean_mag FROM "
                                       f"{schema}.gaia_source WHERE source_id IN ({_ids(c)})",
                                       label="neighbourhood ids", release=label, max_rows=len(c) + 10)
                               for c in _chunks(new_ids)], ignore_index=True)
    else:
        found_new = found.iloc[:0]
    res = sel.apply_neighbourhood(res, ref, nb, found_new, rel["epoch_gap_yr"])
    res.attrs["neighbourhood"] = f"{schema}.{nbs['table']}: {int((res.reason == 'neighbourhood').sum())} matched"
    return res


def dr4_criteria(params, rel, res, sol_all, target_recs, screen_df, screen_n, ref_dir, s3_sol, s3_count,
                 plx_bias=None, flame_extra=None, t085_sample=None):
    """All DR4 criteria from data already fetched (no network here). Returns (summary, survivors, new_cands).

    s3_sol: vetted solutions of the screen sources with M2 > m2_bh_min, or None if the stop rule fired.
    """
    unval, m2_min = params["unvalidated_types"], params["m2_bh_min"]
    dmap = {int(r.dr3_id): (None if pd.isna(r.dr4_id) else int(r.dr4_id)) for r in res.itertuples()}
    prim = sel.primary_solutions(sol_all, unval, rel["astrometric_types"])
    prim_by = {int(r.source_id): r._asdict() for r in prim.itertuples(index=False)} if not prim.empty else {}

    def primary_of(dr3_id):
        d4 = dmap.get(int(dr3_id))
        return (d4 is not None), (dict(prim_by[d4]) if d4 in prim_by else None)

    # R1-R3
    r = {}
    for rec in target_recs:
        ok = rec.get("evaluable", False)
        r[rec["name"]] = {"status": rec["status"], "evaluable": ok, "m2": rec.get("m2"),
                          "deviation_sigma": rec.get("deviation_sigma"), "note": rec.get("note"),
                          "verdict": ("pass" if rec.get("pass_2sigma") else "fail") if ok else "not evaluable"}

    # S1-DR4
    s1_m2 = {}
    for name, t in TARGETS.items():
        _, p = primary_of(t["gaia_dr3"])
        s1_m2[name] = sel.central_mass(p, t["m1"])["m2"] if p is not None else None
    s1 = sel.s1_targets(s1_m2, m2_min)
    s1["screen_rows"] = screen_n
    s1["screen_rows_ok"] = screen_n < SCREEN_ROWS_MAX
    if not s1["screen_rows_ok"]:
        s1["verdict"] = "fail"

    # S2-DR4 (independent of the screen)
    ns, _ = ns_table()
    passes, ns_rows = [], []
    for sid in ns.gaia_dr3:
        resolved, p = primary_of(sid)
        ok = sel.in_screen_cuts(p, rel["astrometric_types"], params["plx_snr_min"], params["fm_min"]) if p else None
        if p is not None:
            passes.append(ok)
        ns_rows.append({"gaia_dr3": str(sid), "resolved": resolved, "has_solution": p is not None, "passes_cuts": ok})
    s2 = sel.s2_dr4(len(ns), passes)
    s2["catalogue_recall"] = f"{sum(x['has_solution'] for x in ns_rows)}/{len(ns)}"
    s2["rows"] = ns_rows

    # V-DR4 (controls judged on their primary solution)
    ctrl_ids = [t["gaia_dr3"] for t in TARGETS.values()] + list(ns.gaia_dr3)
    ctrl_prims = [prim_by[dmap[i]] for i in ctrl_ids if dmap.get(i) in prim_by]
    v = sel.v_dr4(pd.DataFrame(ctrl_prims), len(ctrl_ids))
    ph = post_hoc_params(params)
    post_ctrl = sel.rv_informative(ctrl_prims, ph["rv_grvs_max"])   # T-078, not a criterion
    v["without_solution_or_unresolved"] = [str(i) for i in ctrl_ids if dmap.get(i) not in prim_by]

    # F-DR4 (the 51 DR3 survivors)
    cand3 = _rows(json.loads((ref_dir / "bh_candidates.json").read_text(encoding="utf-8")))
    cand3["source_id"] = cand3.source_id.astype("int64")
    surv = cand3[~cand3.known.astype(bool) & ~cand3.vetoed.astype(bool) & (cand3.literature != "refuted")]
    # One DR3 reference row per survivor (on DR3 each has exactly one); if several, the R-sel order on the
    # archived columns decides, never the file order, and the number of such sources is reported.
    n_multi = int(surv.source_id.duplicated().sum())
    surv = surv.assign(_v=surv.nss_solution_type.isin(list(unval)).astype(int),
                       _t=surv.nss_solution_type.map(lambda t: sel.TYPE_RANK.get(t, 2)),
                       _s=-surv.significance.astype(float).fillna(-np.inf),
                       _n=surv.nss_solution_type.astype(str), _p=surv.period.astype(float).fillna(np.inf))
    surv = (surv.sort_values(["source_id", "_v", "_t", "_s", "_n", "_p"], kind="mergesort")
                .drop_duplicates("source_id").drop(columns=["_v", "_t", "_s", "_n", "_p"]))
    f_rows = []
    for ref in surv.to_dict("records"):
        resolved, p = primary_of(ref["source_id"])
        if p is not None:
            p["m2"] = float(sel.central_mass(p, sel.m1_for(p, ref["m1_used"]))["m2"])
        lab = sel.label_survivor(resolved, p, ref, unval, params["plx_snr_min"], m2_min)
        row = {"source_id": str(ref["source_id"]), "label": lab, "period_dr3": ref["period"],
               "period_err_dr3": ref.get("period_error"), "resolution": None if resolved else
               res.set_index("dr3_id").reason.get(int(ref["source_id"]))}
        if p is not None:
            pr = p["period"] / ref["period"]
            row.update(type_dr4=p["nss_solution_type"], period_dr4=p["period"], m2_dr4=p["m2"],
                       rv_veto_applicable=bool(p["rv_veto_applicable"]), period_ratio=pr,
                       a0_ratio=p["a0_mas"] / ref["a0_mas"], possible_alias=sel.possible_alias(pr))
            # post-hoc columns (T-078; README section 2, "Post-hoc DR4 decomposition"): no label uses them
            m1_4 = sel.m1_for(p, ref["m1_used"])
            c4 = sel.central_mass(p, m1_4)
            row.update(has_dr4=True, m1_dr3=float(ref["m1_used"]), m1_dr4=m1_4,
                       f_m_dr3=float(ref.get("f_m", np.nan)), f_m_dr4=c4["f_m"], parallax_dr4=float(p["parallax"]),
                       a0_dr4=c4["a0_mas"],
                       m2_dr4_with_dr3_m1=float(orbits.companion_mass(c4["f_m"], float(ref["m1_used"]))),
                       grvs_mag=p.get("grvs_mag"), giant="giant" in flag_row(pd.Series(p)), veto_rv=bool(p["veto_rv"]),
                       flame_dr4_finite=bool(np.isfinite(p.get("mass_flame", np.nan))))
            if plx_bias is not None:            # T-081: bias-corrected parallax (no label uses it)
                bias = plx_bias.get(int(p["source_id"]), np.nan)
                fm_c = float(sel.shifted_fm(c4["f_m"], float(p["parallax"]), -bias)) if np.isfinite(bias) else np.nan
                if flame_extra is not None:     # T-079 (post hoc): other M1, a1 check
                    fx = flame_extra.get(int(p["source_id"]), {})
                    m2_at = lambda m1: (float(orbits.companion_mass(fm_c, m1)) if np.isfinite(fm_c) and m1 is not None
                                        and np.isfinite(m1) else np.nan)
                    lo, hi = p.get("mass_flame_lower", np.nan), p.get("mass_flame_upper", np.nan)
                    spec = fx.get("mass_flame_spec", np.nan)
                    plx_c = float(p["parallax"]) - bias if np.isfinite(bias) else np.nan
                    e_ = p.get("eccentricity")
                    e_ = np.nan if e_ is None else float(e_)
                    e0 = not np.isfinite(e_)            # pseudo-circular: Gaia fixes e = 0 (recorded per row)
                    sb1 = p["nss_solution_type"] == "AstroSpectroSB1"
                    rho = lambda plx: (sel.a1_ratio(c4["a0_mas"], plx, p.get("semi_amplitude_primary", np.nan),
                                                    p["period"], 0.0 if e0 else e_, p.get("inclination", np.nan))
                                       if sb1 else np.nan)
                    row.update(m1_flame_lower=float(lo) if lo is not None else np.nan,
                               m1_flame_upper=float(hi) if hi is not None else np.nan, m1_flame_spec=spec,
                               m2_m1_lower=m2_at(lo), m2_m1_upper=m2_at(hi), m2_m1_flame_spec=m2_at(spec),
                               flags_flame=fx.get("flags_flame"), evolstage_flame=fx.get("evolstage_flame", np.nan),
                               flame_fallback=not np.isfinite(float(p["mass_flame"]) if p.get("mass_flame") is not None
                                                              else np.nan),
                               ecc_assumed_zero=bool(sb1 and e0),
                               a1_ratio_raw=rho(float(p["parallax"])), a1_ratio=rho(plx_c))
                    if sb1 and np.isfinite(bias):    # T-082 (post hoc): full-covariance Monte Carlo
                        fb = row["flame_fallback"]        # M1 falls back to the DR3 value: label it so
                        base_key = "dr3_m1" if fb else "flame"
                        m1s = {base_key: float(m1_4), "flame_spec": spec,
                               f"{base_key}_x0.7": 0.7 * float(m1_4), f"{base_key}_x1.3": 1.3 * float(m1_4)}
                        lum = fx.get("lum_flame", np.nan)
                        try:
                            mc = sel.rho_mc(p, bias, post_hoc_params(params)["plx_floor_mas"], m1s,
                                            lum_giant=lum if lum is not None else np.nan)
                            row["t082"] = {**mc, **sel.dark_consistency(mc, m1s), "lum_flame": lum,
                                           "flame_fallback": fb}
                        except (ValueError, KeyError, TypeError, np.linalg.LinAlgError) as e:
                            row["t082"] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"}
                        if row["t082"].get("dark_consistent"):       # T-083: calibrate the rule on this source
                            try:
                                m2r = row["t082"]["m2_parallax_free"][base_key]
                                ms = lambda m, k=1.0: (m, k * m ** 4)    # main-sequence star, L ~ M^4 (as the rule)
                                cfg = {"dark": [(m2r, 0.0)], "ms_pair": [ms(m2r / 2)] * 2,
                                       "pair_light_x0.5": [ms(m2r / 2, 0.5)] * 2,
                                       "pair_light_x1.5": [ms(m2r / 2, 1.5)] * 2,
                                       "pair_light_x2": [ms(m2r / 2, 2.0)] * 2,
                                       "ms_triple": [ms(m2r / 3)] * 3}
                                if m2r > 1.5:                         # otherwise not applicable (README)
                                    cfg["ns_plus_ms"] = [(1.4, 0.0), ms(m2r - 1.4)]
                                row["t083"] = sel.injection_mocks(
                                    p, bias, post_hoc_params(params)["plx_floor_mas"], m1s, float(m1_4), lum, cfg,
                                    n_mocks=post_hoc_params(params)["t083_n_mocks"])
                            except (ValueError, KeyError, TypeError, np.linalg.LinAlgError) as e:
                                row["t083"] = {"status": "not evaluable", "error": f"{type(e).__name__}: {e}"}
                        if "rho_q" in row["t082"] and lum is not None and np.isfinite(lum):   # T-084: survey null
                            ph = post_hoc_params(params)
                            row["_t084"] = {}
                            for mi, model in enumerate(("luminous_max", "luminous_equal", "dark")):
                                for si, sig in enumerate(ph["t084_sigma_sys_mas"]):
                                    key = f"{model}_sys{sig:g}"
                                    try:
                                        row["_t084"][key] = sel.null_mocks(
                                            p, bias, ph["plx_floor_mas"], m1s, float(m1_4), float(lum), model,
                                            n_mocks=ph["t084_n_mocks"], sigma_sys=float(sig),
                                            lum_dex=ph["t084_lum_dex"], tams_factor=tuple(ph["t084_tams_factor"]),
                                            age_exponent=ph["t084_age_exponent"],
                                            seed=84000 + 10 * mi + si + 1000 * (int(p["source_id"]) % 100003))
                                    except (ValueError, KeyError, TypeError, ArithmeticError,
                                            np.linalg.LinAlgError) as e:
                                        row["_t084"][key] = {"status": "not evaluable",
                                                             "error": f"{type(e).__name__}: {e}"}
                            row["_t085_args"] = (p, bias, float(m1_4), float(lum), m1s)   # T-085, run after the loop
                row.update(parallax_bias=bias, f_m_dr4_corrected=fm_c,
                           m2_dr4_corrected=float(orbits.companion_mass(fm_c, m1_4)) if np.isfinite(fm_c) else np.nan,
                           m2_dr4_corrected_dr3_m1=float(orbits.companion_mass(fm_c, float(ref["m1_used"])))
                           if np.isfinite(fm_c) else np.nan)
        else:
            row["has_dr4"] = False
        f_rows.append(row)
    labels = pd.Series([x["label"] for x in f_rows], dtype=object)
    f = {"n": len(f_rows), "counts": {k: int((labels == k).sum()) for k in sel.LABELS},
         "n_rv_applicable": int(sum(x.get("rv_veto_applicable", False) for x in f_rows)),
         "n_period_dr3_gt_1000d": int((surv.period > 1000).sum()),
         "dr3_sources_with_several_survivor_rows": n_multi}

    # S3-DR4 (new candidates; primary among all solutions)
    new_rows = pd.DataFrame()
    if screen_df is None:
        s3 = {"verdict": "not evaluable", "reason": "screen not fetched (S1-DR4 row bound)"}
    elif s3_sol is None:
        s3 = {"verdict": "not evaluable", "reason": f"all-solutions count {s3_count} > {SCREEN_ROWS_MAX}"}
    else:
        dr3_87 = {dmap.get(int(i)) for i in cand3.source_id}
        hi = screen_df[screen_df.m2 > m2_min]
        new_ids = sorted(set(hi.source_id.astype("int64")) - dr3_87)
        p3 = sel.primary_solutions(s3_sol[s3_sol.source_id.isin(new_ids)], unval, rel["astrometric_types"])
        if len(p3):
            p3 = p3.copy()
            p3["m1_used"] = p3.mass_flame.where(np.isfinite(p3.mass_flame), 1.0)
            p3["m2"] = sel.solution_m2(p3, p3.m1_used.to_numpy())[0]
            p3["qc"] = [",".join(flag_row(x)) for x in p3.itertuples()]
            p3["known_target"] = p3.source_id.isin([dmap.get(t["gaia_dr3"]) for t in TARGETS.values()])
            new_rows = p3
        s3 = {"verdict": "reported", "n_new": len(new_ids),
              "n_primary_m2_gt_min": int((new_rows.m2 > m2_min).sum()) if len(new_rows) else 0,
              "n_vetoed": int(new_rows.vetoed.sum()) if len(new_rows) else 0,
              "known_targets_among_new": [str(i) for i in new_rows.source_id[new_rows.known_target]]
              if len(new_rows) else [],
              "ids_files": ["new_candidate_ids_dr4_a", "new_candidate_ids_dr4_b"],
              "n_candidate_solutions_counted": s3_count}
        s3["_ids"] = [str(i) for i in new_ids]   # moved out of the summary by main()

    post = sel.post_hoc_survivors(f_rows, ph, m2_min)
    post["d_controls"] = post_ctrl
    if plx_bias is not None:                    # T-081
        post["f_bias_corrected"] = sel.bias_corrected_counts(f_rows, m2_min)
    if flame_extra is not None:                 # T-079
        post["t079"] = sel.t079_readouts(f_rows, m2_min)
        t82 = [r for r in f_rows if "t082" in r]   # T-082
        ok = [r for r in t82 if "rho_q" in r["t082"]]
        per = [r for r in ok if r["label"] == "persists"]
        post["t083"] = {r["source_id"]: {**r["t083"], "reading": sel.t083_reading(r["t083"])}
                        for r in f_rows if "t083" in r}   # T-083
        t84 = [r for r in f_rows if "_t084" in r]       # T-084 (kept out of survivors_dr4.json)
        if t84:
            keys = list(t84[0]["_t084"].keys())
            n_obs = sum(r["t082"]["dark_consistent"] for r in ok)
            post["t084"] = {k: sel.t084_summary({r["source_id"]: {a: b for a, b in r["_t084"][k].items()
                                                                  if a != "_outcomes"} for r in t84}, n_obs)
                            for k in keys}
            prim = "luminous_equal_sys0.02"
            post["t084"]["reading"] = sel.t084_reading(post["t084"][prim]) if prim in post["t084"] else "not evaluable"
            for row84 in t84:                       # not 'r': r holds the R verdicts returned below
                del row84["_t084"]
        if t085_sample is not None:                    # T-085 (post hoc)
            post["t085"] = t085(f_rows, t085_sample, params, ok)
            post["t086"] = t086(f_rows, t085_sample, params, ok)   # T-086 (post hoc)
            post["t087"] = t087(f_rows, t085_sample, params, post["t086"].get("match"))   # T-087 (post hoc)
            post["t088"] = {"margins": t088_margins(f_rows, params, post["t087"])}    # T-088 (post hoc)
            src94 = t094_source_inputs(f_rows, ph)                                     # T-094 (post hoc)
            if src94 is not None:
                post["_t094_src"] = src94
        for row85 in f_rows:
            row85.pop("_t085_args", None)
        post["t082"] = {"n": len(t82), "n_evaluated": len(ok),
                        "n_rho_consistent_with_1": sum(r["t082"]["rho_consistent_with_1"] for r in ok),
                        "n_dark_consistent": sum(r["t082"]["dark_consistent"] for r in ok),
                        "persists": [{"source_id": r["source_id"], **{k: r["t082"][k] for k in (
                            "rho_q", "n_ok", "m2_parallax_free", "inner_pair", "rho_consistent_with_1",
                            "m2_gt_m1_all", "excludes_inner_pair", "dark_consistent", "lum_flame")}} for r in per]}
    return {"R": r, "S1": s1, "S2": s2, "V": v, "F": f, "S3": s3, "_post_hoc": post,
            "resolution": {"n": len(res), "unresolved": int(res.dr4_id.isna().sum()),
                           "neighbourhood": res.attrs.get("neighbourhood", "not used"),
                           "reasons": res[res.dr4_id.isna()].reason.value_counts().to_dict()}}, f_rows, new_rows


# ---------------------------------------------------------------------------------------------

def main(ctx):
    params = dict(PARAMS)
    release = params["release"]
    if release not in RELEASES or release not in SCHEMAS:
        raise SystemExit(f"release must be one of {sorted(RELEASES)}, not {release!r}")
    rel, schema = release_constants(release), SCHEMAS[release]
    label = rel["label"]
    unval = params["unvalidated_types"]
    guard_results(ctx, release)
    out = {name: _placeholder(release, "not applicable to this release") for name in OUTPUTS}

    ns, ns_src = ns_table()
    lit_tab = json.loads((DATA / "literature_vetting.json").read_text(encoding="utf-8"))
    lit = {int(r[0]): r[1] for r in lit_tab["rows"]}
    controls = {name: t["gaia_dr3"] for name, t in TARGETS.items()}
    ctrl_dr3 = list(controls.values()) + list(ns.gaia_dr3)

    # DR3 ids -> ids in this release (DR3: identity; DR4: identity-checked resolution)
    if release == "dr3":
        res, ref_dir, optional = None, None, None
        dmap = {int(i): int(i) for i in ctrl_dr3}
    else:
        ref_dir = dr3_reference_dir(ctx)
        optional = available_columns(ctx, schema, label, rel.get("rv_amplitude_column", "rv_amplitude_robust"))
        nbs = check_neighbourhood(ctx, schema, label, rel.get("neighbourhood"))   # metadata only
        res = resolve_dr3_ids(ctx, schema, label, rel, ref_dir, nbs)
        dmap = {int(r.dr3_id): (None if pd.isna(r.dr4_id) else int(r.dr4_id)) for r in res.itertuples()}
    id_map = {name: dmap.get(int(sid)) for name, sid in controls.items()}
    flame = True if optional is None else [c for c in FLAME_COLS if c in optional]

    sc, screen_n = run_screen(ctx, params, schema, label, release, flame=flame)
    ambiguous_screen = sc.attrs.get("ambiguous_flame_sources", 0) if sc is not None else 0
    cand = sc[sc.m2 > params["m2_bh_min"]].sort_values("m2", ascending=False) if sc is not None else None

    # Solutions, vetted per row. DR3: controls + candidates (as before). DR4: controls and resolved
    # DR3 ids first; the screen candidates' solutions only after a server-side count (S3 stop rule).
    want = {dmap.get(int(i)) for i in ctrl_dr3} - {None}
    if release == "dr3" and cand is not None:
        want |= set(cand.source_id.astype("int64"))
    if res is not None:
        want |= {int(i) for i in res.dr4_id.dropna()}
    rv_col = rel.get("rv_amplitude_column", "rv_amplitude_robust")
    sol = fetch_solutions(ctx, schema, label, want, "vetting", optional, rv_col)
    ambiguous_flame = sol.attrs.get("ambiguous_flame_sources", 0)
    ambiguous_rv = sol.attrs.get("ambiguous_rv_sources", 0)
    s3_sol, s3_count = None, 0
    if release != "dr3" and cand is not None:
        extra = set(cand.source_id.astype("int64")) - set(sol.source_id if not sol.empty else [])
        s3_count = count_solutions(ctx, schema, extra) if extra else 0
        if s3_count <= SCREEN_ROWS_MAX:
            more = fetch_solutions(ctx, schema, label, extra, "screen candidates", optional, rv_col) if extra else sol.iloc[:0]
            ambiguous_flame += more.attrs.get("ambiguous_flame_sources", 0)
            ambiguous_rv += more.attrs.get("ambiguous_rv_sources", 0)
            sol = pd.concat([sol, more], ignore_index=True) if len(more) else sol   # extra excludes ids in sol
            s3_sol = True
    sol = sel.apply_vetoes(sol, unval, params["rv_ratio_min"], rel["rv_veto"])
    if s3_sol is True:
        s3_sol = sol

    plx_bias = fetch_parallax_bias(ctx, schema, label, sol.source_id) if release == "dr4" else None   # T-081
    repro, targets = reproduce_targets(ctx, params, rel, id_map, sol, target_positions(ctx, schema, label, id_map),
                                       post_hoc_dr4=(release == "dr4"), plx_bias=plx_bias)
    out["targets"], out["reproduction"] = targets, repro

    # Controls: vetoed if the primary solution is vetoed (README s5 note 2026-11-14). Ids in this release.
    prim = sel.primary_solutions(sol, unval, rel["astrometric_types"])
    ctrl_ids = {dmap.get(int(i)): int(i) for i in ctrl_dr3}
    ctrl_prim = prim[prim.source_id.isin([i for i in ctrl_ids if i is not None])].set_index("source_id")
    controls_vetoed = [f"{i} ({r.nss_solution_type})" for i, r in ctrl_prim.iterrows() if r.vetoed]
    controls_without = [str(i) for i in ctrl_dr3 if dmap.get(int(i)) not in ctrl_prim.index]
    multi = sol.groupby("source_id").size() if not sol.empty else pd.Series(dtype=int)
    out["vetting_controls"] = {
        "release": release,
        "note": "Vetoes validated on positive controls (post-hoc 2026-11-11; per primary solution from 2026-11-14).",
        "rules": {"veto_type": sorted(unval),
                  "veto_rv": f"rv_amplitude_robust < {params['rv_ratio_min']} x predicted min-to-max RV",
                  "rv_veto_applicable": rel["rv_veto"] or "always"},
        "rows": [{"source_id": str(i), "dr3_id": str(ctrl_ids[i]),
                  "role": next((k for k, x in controls.items() if x == ctrl_ids[i]), "NS candidate"),
                  "type": r.nss_solution_type, "rv_amplitude_robust": r.rv_amplitude_robust,
                  "rv_range_pred": r.rv_range_pred, "rv_ratio": r.rv_ratio, "vetoed": bool(r.vetoed)}
                 for i, r in ctrl_prim.iterrows()],
    }

    summary = {"release": release, "params": params, "astrometric_types": list(rel["astrometric_types"]),
               "release_constants": rel, "optional_columns": sorted(optional) if optional is not None else "all",
               "ambiguous_flame_sources": {"screen": int(ambiguous_screen), "solutions": int(ambiguous_flame)},
               "ambiguous_rv_sources": int(ambiguous_rv),
               "sources_with_same_type_solutions": _capped_list(
                   [{"source_id": str(i), "type": t} for (i, t), n in
                    sol.groupby(["source_id", "nss_solution_type"]).size().items() if n > 1] if len(sol) else [])}
    screen_desc = {}
    if sc is None:
        why = f"screen not fetched: {screen_n} rows >= {SCREEN_ROWS_MAX} (S1 fails)"
        for name in ("bh_candidates", "screen_points", "ns_recall"):
            out[name] = _placeholder(release, why)
    else:
        bh_ids = {dmap.get(int(i)) for i in controls.values()} - {None}
        cand = cand.assign(known=cand.source_id.isin(bh_ids))
        cand["literature"] = cand.source_id.map(lambda i: lit.get(int(i), ""))
        vcols = ["source_id", "nss_solution_type", "rv_amplitude_robust", "rv_range_pred", "rv_ratio", "veto_type",
                 "veto_rv", "vetoed"]
        # one screen row = one solution: match on the solution, not only its type
        sol_key = sol[vcols + ["period", "a0_mas"]].copy()
        cand = cand.merge(sol_key, how="left", on=["source_id", "nss_solution_type", "period", "a0_mas"],
                          suffixes=("", "_sol"))
        cand["vetted"] = cand.vetoed.notna()                # False only if the S3 stop rule fired
        cand["vetoed"] = cand.vetoed.fillna(False).astype(bool)
        cand = cand.sort_values("m2", ascending=False)
        keep = ["source_id", "nss_solution_type", "period", "period_error", "eccentricity", "parallax",
                "parallax_error", "significance", "a0_mas", "f_m", "m1_used", "m2", "ra", "dec", "phot_g_mean_mag",
                "bp_rp", "abs_g", "ruwe", "qc", "known", "literature", "rv_amplitude_robust", "rv_range_pred",
                "rv_ratio", "veto_type", "veto_rv", "vetoed"] + ([] if release == "dr3" else ["vetted"])
        cout = cand[keep].copy()
        cout["source_id"] = cout.source_id.astype(str)
        survivors = cout[~cout.known & ~cout.vetoed & (cout.literature != "refuted")]
        unexplained = cout[~cout.known & (cout.qc == "")]
        if release == "dr3" and len(cout) > CANDIDATE_ROWS_MAX:
            # the DR3 candidate table is the complete reference set of the DR4 criteria (F-DR4 survivors,
            # S3 exclusion): it is never truncated
            raise SystemExit(f"{len(cout)} DR3 candidates exceed {CANDIDATE_ROWS_MAX}; the DR3 reference must be "
                             f"complete: nothing written")
        cout_capped, cap_info = sel.cap_rows(cout, CANDIDATE_ROWS_MAX)
        out["bh_candidates"] = cout_capped.round(4)
        plot = sc[["f_m", "period", "m2", "m1_used", "abs_g", "bp_rp", "nss_solution_type"]].copy()
        plot["source_id"] = sc.source_id.astype(str)
        plot, thin_info = sel.thin_screen_points(plot)
        out["screen_points"] = plot.round(4)
        ns_r, _ = ns_recall(ctx, release, label, sc)
        ns_out = ns_r[["name", "gaia_dr3", "m2", "m2_err", "period_d", "nss_solution_type", "f_m", "parallax",
                       "in_screen"]].copy()
        ns_out["gaia_dr3"] = ns_out.gaia_dr3.astype(str)
        out["ns_recall"] = {"release": release, "source": ns_src, "rows": ns_out.round(4)}
        n_recall = int(ns_r.in_screen.sum())
        screen_desc = {
            "S1_rows": len(sc), "S1_rows_ok": len(sc) < SCREEN_ROWS_MAX,
            "S2_ns_recall": f"{n_recall}/{len(ns_r)}", "S2_pass": n_recall >= 19,
            "S2_weakest_ns_f_m": float(ns_r.f_m.min()),
            "S3_candidates_m2_gt_3": len(cout), "S3_known": int(cout.known.sum()),
            "S3_unflagged_unknown_preregistered_labels": len(unexplained),
            "S3_flag_counts": cout.qc.str.split(",").explode().replace("", "none").value_counts().to_dict(),
            "S3_labels_on_known_bh": dict(zip(cout[cout.known].source_id, cout[cout.known].qc)),
            "bh_candidates_rows": cap_info, "screen_points_rows": thin_info,
        }

    o_from = orbit_from(release) + ("" if release == "dr3" else " AS o")
    summary["astrometric_solutions_total"] = ctx.count(f"{o_from} WHERE a_thiele_innes IS NOT NULL")
    summary["rows_dropped_null_a0"] = ctx.count(f"({mass_function_subquery(release, params['plx_snr_min'])}) AS q "
                                                f"WHERE q.a0_mas IS NULL")
    post_hoc = {"note": "Added 2026-11-11 after referee review; not pre-registered. Controls judged on their "
                        "primary solution from 2026-11-14 (no DR3 verdict or count changes).",
                "controls_vetoed": controls_vetoed, "controls_checked": len(ctrl_prim),
                "controls_without_solution": controls_without,
                "sources_with_multiple_solutions_among_vetted": _capped_list([str(i) for i in multi[multi > 1].index])}

    if release == "dr3":
        rec = {r["name"]: r for r in repro}
        summary.update(screen_desc)   # the DR3 pre-registered keys, top level as before
        s1 = {}
        for name in ("Gaia BH1", "Gaia BH2"):
            t = TARGETS[name]
            row = sc[sc.source_id == t["gaia_dr3"]]
            m2 = float(orbits.companion_mass(row.f_m.iloc[0], t["m1"])) if len(row) else None
            s1[name] = {"m2_published_m1": m2, "pass": bool(m2 is not None and m2 > params["m2_bh_min"])}
        b1 = rec["Gaia BH1"]
        ref1 = lit_tab["dr3_only_reference"]["Gaia BH1"]
        summary.update({
            "R1_BH1": {k: b1.get(k) for k in ("m2", "deviation_sigma", "pass_2sigma", "period_d")},
            "R2_BH2": {k: rec["Gaia BH2"].get(k) for k in ("m2", "deviation_sigma", "pass_2sigma", "period_d")},
            "S1_published_m1": s1, "S1_pass": len(sc) < SCREEN_ROWS_MAX and all(x["pass"] for x in s1.values()),
            "D1_dr4_query_ok": f"FROM {SCHEMAS['dr4']}.nss_two_body_orbit" in screen_adql("dr4", params["fm_min"],
                                                                                         params["plx_snr_min"]),
        })
        post_hoc.update({
            "R1b_bh1_vs_dr3_only_paper": {
                "a0_ours": b1["a0_mas"], "a0_paper": ref1["a0_mas"],
                "a0_dev_sigma": (b1["a0_mas"] - ref1["a0_mas"][0]) / ref1["a0_mas"][1],
                "m2_ours": b1["m2"][1], "m2_paper": ref1["m2"],
                "m2_dev_sigma": (b1["m2"][1] - ref1["m2"][0]) / ref1["m2"][1]},
            "candidates_vetoed_type": int(cout.veto_type.fillna(False).astype(bool).sum()),
            "candidates_vetoed_rv": int(cout.veto_rv.fillna(False).astype(bool).sum()),
            "literature_refuted_in_list": int((cout.literature == "refuted").sum()),
            "survivors_not_known_not_vetoed_not_refuted": len(survivors),
            "survivors_by_label": survivors.qc.replace("", "none").value_counts().to_dict(),
        })
        out["dr4_screen_query"] = {"release": "dr4", "fm_min": params["fm_min"], "plx_snr_min": params["plx_snr_min"],
                                   "adql": screen_adql("dr4", params["fm_min"], params["plx_snr_min"])}
        # DR3 position and G of every DR3 id the study uses, for the DR4 identity check
        ref_ids = sorted(set(cand.source_id.astype("int64")) | set(int(i) for i in ns.gaia_dr3) | set(lit)
                         | set(controls.values()))
        refs = pd.concat([ctx.tap(f"SELECT source_id, ra, dec, phot_g_mean_mag FROM {schema}.gaia_source "
                                  f"WHERE source_id IN ({_ids(c)})", label="DR3 reference ids", release=label,
                                  max_rows=len(c) + 10) for c in _chunks(ref_ids)], ignore_index=True)
        refs["source_id"] = refs.source_id.astype(str)
        out["reference_ids"] = refs
        summary["reference_ids"] = len(refs)
    else:
        summary["screen_descriptive"] = dict(screen_desc, note=(
            "Descriptive only: DR3-style counts on this release's screen (raw DR3 ids for the NS recall). "
            "The pre-registered DR4 verdicts are in summary.dr4."))
        flame_extra = fetch_flame_extra(ctx, schema, label, sol.source_id)          # T-079
        ph = post_hoc_params(params)                                                  # T-085 reference sample
        t085_sample = ctx.tap(t085_sample_adql(schema, ph["t085_mod"], ph["t085_f_max"]),
                              label="T-085 reference sample", release=label, max_rows=5000, mode="async")
        dr4, f_rows, new_rows = dr4_criteria(params, rel, res, sol, repro, sc, screen_n, ref_dir, s3_sol, s3_count,
                                             plx_bias=plx_bias, flame_extra=flame_extra, t085_sample=t085_sample)
        t088_rec = None                                 # T-094 reads its position (gate 1, M8)
        if "t088" in dr4.get("_post_hoc", {}):          # T-088 record and T-089 retry, frozen (README 2, T-089)
            t088_rec, t089_rec, frozen = catalogue_records(ctx, label)
            dr4["_post_hoc"]["t088"]["record"] = t088_rec
            dr4["_post_hoc"]["t089"] = t089_rec
            out[CATALOGUE_RECORD] = frozen
        src94 = dr4.get("_post_hoc", {}).pop("_t094_src", None)   # T-094 NUV test, frozen (README 2, T-094)
        if src94 is not None:
            dr4["_post_hoc"]["t094"], nuv_frozen = t094_record(ctx, src94, params, t088_rec)
            if nuv_frozen is not None:
                out[nuv.NUV_RECORD] = nuv_frozen
            dr4["_post_hoc"]["t096"], nuv2_frozen = t096_record(ctx, nuv_frozen, params)   # T-096 (README 2, T-096)
            if nuv2_frozen is not None:
                out[nuv2.NUV2_RECORD] = nuv2_frozen
        ids = dr4["S3"].pop("_ids", None)
        if ids is not None:
            out["new_candidate_ids_dr4_a"] = {"release": release, "part": 1, "ids": ids[:IDS_PER_FILE]}
            out["new_candidate_ids_dr4_b"] = {"release": release, "part": 2, "ids": ids[IDS_PER_FILE:2 * IDS_PER_FILE]}
            if len(ids) > 2 * IDS_PER_FILE:   # cannot happen below the 50,000-row screen bound
                raise SystemExit(f"{len(ids)} S3 ids exceed the two id files; nothing written")
        post = dr4.pop("_post_hoc")
        ph = post_hoc_params(params)
        post["b_targets"] = post_hoc_targets(repro, ref_dir, ph["plx_shift_mas"])
        post["r_dr4_covariance"] = {r["name"]: r.get("post_hoc_dr4_covariance") for r in repro}   # T-077
        post["r_dr4_bias_corrected"] = {r["name"]: r.get("post_hoc_dr4_bias_corrected") for r in repro}   # T-081
        if "t082" in post:
            ka = {r["name"]: r.get("t082_known_answer") for r in repro if "t082_known_answer" in r}
            post["t082"]["known_answer"] = ka
            bh3 = ka.get("Gaia BH3")
            post["t082"]["reading"] = ("known answer not evaluable" if not bh3 or "passes" not in bh3
                                       else "ok" if bh3["passes"] else "known answer failed")
        if "t079" in post:
            post["t079"]["a1_ratio_targets"] = {r["name"]: {"raw": r.get("a1_ratio_raw"),
                                                            "corrected": r.get("a1_ratio_bias_corrected"),
                                                            "reading": sel.a1_readout([r.get("a1_ratio_raw", np.nan)],
                                                                                      [r.get("a1_ratio_bias_corrected",
                                                                                             np.nan)])["reading"]}
                                                for r in repro if "a1_ratio_raw" in r}
        keep_types = [t for t in rel["astrometric_types"] if t not in ph["exclude_types"]]
        post["e_screen_rows_without"] = {"excluded": ph["exclude_types"], "rows": ctx.count(
            screen_from_where(release, params["fm_min"], params["plx_snr_min"], types=keep_types))}
        post["note"] = ("Post-hoc (T-078, README section 2 'Post-hoc DR4 decomposition'; T-077, 'Post-hoc R1-R3 "
                        "with the DR4 covariance', key r_dr4_covariance); readouts only, no DR4 verdict or label "
                        "changes. DR4 known-issue lists: not checked (not published as an archive table).")
        summary["dr4"] = dr4
        summary["post_hoc_dr4"] = post
        out["survivors_dr4"] = {"release": release, "rows": f_rows}
        if len(new_rows):
            s3_out = new_rows[["source_id", "nss_solution_type", "period", "parallax", "a0_mas", "f_m", "m1_used",
                               "m2", "qc", "known_target", "veto_type", "veto_rv", "vetoed"]].copy()
            s3_out["source_id"] = s3_out.source_id.astype(str)
            s3_out, info = sel.cap_rows(s3_out, CANDIDATE_ROWS_MAX)
            out["new_candidates_dr4"] = s3_out.round(4)
            summary["dr4"]["S3"]["rows_saved"] = info
        else:
            out["new_candidates_dr4"] = _placeholder(release, dr4["S3"].get("reason", "no new candidates"))
    summary["post_hoc"] = post_hoc
    out["summary"] = summary
    out["release"] = {"release": release}

    # size check for every file before anything is written (no half-written results/); no default=str,
    # so an unserialisable value fails here, not in the middle of the save loop
    too_big = {}
    for name, obj in out.items():
        size = len(json.dumps(to_jsonable(obj), indent=1, ensure_ascii=False).encode("utf-8"))
        if size > RESULT_MAX_BYTES:
            too_big[name] = size
    if too_big:
        raise SystemExit(f"result files over {RESULT_MAX_BYTES} bytes: {too_big}; nothing written")
    for name in OUTPUTS:
        ctx.save(name, out[name])
    return summary
