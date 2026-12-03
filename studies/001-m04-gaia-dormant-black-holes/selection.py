"""Pre-registered selection and labelling rules of M4 (README section 2 and its DR4 addendum).

Pure functions on pandas frames: no network, no reading of run.py. run.py passes PARAMS values
and the RELEASES entry in as arguments (AGENTS.md section 2), so explorations that override
PARAMS take effect here too.
"""
from __future__ import annotations

import math

import numpy as np
import pandas as pd

from astrolab import orbits

KMS_PER_AU_PER_YR = 4.740470

# R-sel type preference among validated solutions (lower is preferred); other types rank last.
TYPE_RANK = {"AstroSpectroSB1": 0, "Orbital": 1}

LABELS = ("unresolved", "solution-gone", "type-vetoed", "insufficient", "rv-vetoed", "mass-below",
          "period-changed", "persists")


# ---------------------------------------------------------------------------------------------
# Primary solution (R-sel)

def primary_solutions(sol: pd.DataFrame, unvalidated_types, astrometric_types) -> pd.DataFrame:
    """One row per source_id, chosen by R-sel; never depends on row order.

    Order: validated before non-validated; AstroSpectroSB1, Orbital, others; highest significance;
    smallest |goodness_of_fit|; lexicographically smallest type; smallest period; then the Thiele-Innes
    constants A, B, F, G ascending (rows equal on all of these are the same solution and are collapsed
    upstream); missing values last.
    Only solutions of astrometric type are eligible.
    """
    if sol.empty:
        return sol.copy()
    s = sol[sol.nss_solution_type.isin(list(astrometric_types))].copy()
    if s.empty:
        return s
    big = np.inf
    s["_k1"] = s.nss_solution_type.isin(list(unvalidated_types)).astype(int)
    s["_k2"] = s.nss_solution_type.map(lambda t: TYPE_RANK.get(t, 2))
    s["_k3"] = -s.significance.astype(float).fillna(-big) if "significance" in s else 0.0
    s["_k4"] = s.goodness_of_fit.astype(float).abs().fillna(big) if "goodness_of_fit" in s else 0.0
    s["_k5"] = s.nss_solution_type.astype(str)
    s["_k6"] = s.period.astype(float).fillna(big)
    ti = []
    for i, c in enumerate(("a_thiele_innes", "b_thiele_innes", "f_thiele_innes", "g_thiele_innes")):
        if c not in s:   # without them a full tie would fall back on row order
            raise ValueError(f"R-sel needs column {c}")
        s[f"_k7{i}"] = s[c].astype(float).fillna(big)
        ti.append(f"_k7{i}")
    s = s.sort_values(["source_id", "_k1", "_k2", "_k3", "_k4", "_k5", "_k6"] + ti, kind="mergesort")
    out = s.drop_duplicates("source_id", keep="first")
    return out.drop(columns=[c for c in out if c.startswith("_k")]).reset_index(drop=True)


# ---------------------------------------------------------------------------------------------
# Vetoes

def predicted_rv_range(A, B, F, G, ecc, period_d, parallax):
    """Min-to-max RV of the luminous star implied by the astrometric orbit [km/s] (= 2K).

    cos i = (AG - BF) / a0^2 from the Thiele-Innes constants.
    """
    A, B, F, G, ecc, period_d, parallax = (np.asarray(x, float) for x in (A, B, F, G, ecc, period_d, parallax))
    G = np.where(np.isfinite(G), G, -A * F / B)
    a0 = orbits.a0_mas(A, B, F, G)
    cos_i = np.clip((A * G - B * F) / a0**2, -1, 1)
    a1_au = a0 / parallax
    p_yr = period_d / orbits.DAYS_PER_YEAR
    K = 2 * np.pi * a1_au * np.sqrt(1 - cos_i**2) / (p_yr * np.sqrt(1 - ecc**2)) * KMS_PER_AU_PER_YR
    return 2 * K, np.degrees(np.arccos(cos_i))


def rv_veto_applicable(period_d, ecc, rule) -> np.ndarray:
    """RELEASES[...]["rv_veto"]: None = always applicable (DR3 rule); else {"max_period_d", "max_ecc"}."""
    period_d = np.asarray(period_d, float)
    if rule is None:
        return np.ones(period_d.shape, bool)
    ecc = np.nan_to_num(np.asarray(ecc, float), nan=0.0)
    return (period_d < rule["max_period_d"]) & (ecc < rule["max_ecc"])


def apply_vetoes(sol: pd.DataFrame, unvalidated_types, rv_ratio_min, rv_rule) -> pd.DataFrame:
    """Add rv_range_pred, inclination_deg, rv_ratio, rv_veto_applicable, veto_type, veto_rv, vetoed."""
    df = sol.copy()
    if df.empty:
        for c in ("rv_range_pred", "inclination_deg", "rv_ratio"):
            df[c] = pd.Series(dtype=float)
        for c in ("rv_veto_applicable", "veto_type", "veto_rv", "vetoed"):
            df[c] = pd.Series(dtype=bool)
        return df
    rng, inc = predicted_rv_range(df.a_thiele_innes, df.b_thiele_innes, df.f_thiele_innes, df.g_thiele_innes,
                                  df.eccentricity.fillna(0), df.period, df.parallax)
    df["rv_range_pred"], df["inclination_deg"] = rng, inc
    amp = df["rv_amplitude_robust"] if "rv_amplitude_robust" in df else pd.Series(np.nan, index=df.index)
    df["rv_ratio"] = amp / df.rv_range_pred
    df["rv_veto_applicable"] = rv_veto_applicable(df.period, df.eccentricity, rv_rule) & amp.notna().to_numpy()
    df["veto_type"] = df.nss_solution_type.isin(list(unvalidated_types))
    df["veto_rv"] = df.rv_veto_applicable & (df.rv_ratio < rv_ratio_min)   # NaN ratio -> False
    df["vetoed"] = df.veto_type | df.veto_rv
    return df


# ---------------------------------------------------------------------------------------------
# Mass

def central_mass(row, m1) -> dict:
    """Central-value a0, f_M, M2 of one solution (used when the covariance is not trusted)."""
    G = row["g_thiele_innes"]
    if not np.isfinite(G):
        G = -row["a_thiele_innes"] * row["f_thiele_innes"] / row["b_thiele_innes"]
    a0 = float(orbits.a0_mas(row["a_thiele_innes"], row["b_thiele_innes"], row["f_thiele_innes"], G))
    fm = float(orbits.mass_function(a0, row["parallax"], row["period"]))
    return {"a0_mas": a0, "f_m": fm, "m2": float(orbits.companion_mass(fm, m1))}


def solution_m2(sol: pd.DataFrame, m1) -> np.ndarray:
    G = np.where(np.isfinite(sol.g_thiele_innes), sol.g_thiele_innes, -sol.a_thiele_innes * sol.f_thiele_innes / sol.b_thiele_innes)
    a0 = orbits.a0_mas(sol.a_thiele_innes, sol.b_thiele_innes, sol.f_thiele_innes, G)
    fm = orbits.mass_function(a0, sol.parallax, sol.period)
    return orbits.companion_mass(fm, m1), a0, fm


def in_screen_cuts(row, astrometric_types, plx_snr_min, fm_min) -> bool:
    """The screen's cuts evaluated on one fetched solution (S2: same meaning as in_screen on DR3)."""
    if row["nss_solution_type"] not in set(astrometric_types):
        return False
    plx, plx_err = row["parallax"], row["parallax_error"]
    if not (np.isfinite(plx) and np.isfinite(plx_err) and plx > 0 and plx_err > 0 and plx / plx_err > plx_snr_min):
        return False
    _, _, fm = solution_m2(pd.DataFrame([row]), 1.0)
    return bool(np.isfinite(fm[0]) and fm[0] > fm_min)


# ---------------------------------------------------------------------------------------------
# Resolution of DR3 ids in DR4

def identity_check(ref: dict, new: dict, epoch_gap_yr: float, max_offset_arcsec=2.0, max_dg=0.3):
    """(ok, reason). ref: DR3 ra, dec, phot_g_mean_mag; new: DR4 ra, dec, pmra, pmdec, phot_g_mean_mag.

    The DR3 position is moved to the DR4 epoch with the DR4 proper motion (none if DR4 has none).
    """
    pmra, pmdec = new.get("pmra"), new.get("pmdec")
    dra_pm = (pmra if pmra is not None and np.isfinite(pmra) else 0.0) * epoch_gap_yr / 1000.0   # arcsec
    ddec_pm = (pmdec if pmdec is not None and np.isfinite(pmdec) else 0.0) * epoch_gap_yr / 1000.0
    dra_deg = (new["ra"] - ref["ra"] + 180.0) % 360.0 - 180.0          # wrap at 0/360
    dra = dra_deg * math.cos(math.radians(ref["dec"])) * 3600 - dra_pm
    ddec = (new["dec"] - ref["dec"]) * 3600 - ddec_pm
    if not math.hypot(dra, ddec) < max_offset_arcsec:
        return False, "offset"
    g_new, g_ref = new.get("phot_g_mean_mag"), ref.get("phot_g_mean_mag")
    if g_new is None or g_ref is None or not np.isfinite(g_new) or not np.isfinite(g_ref) or not abs(g_new - g_ref) < max_dg:
        return False, "magnitude"
    return True, ""


def resolve_ids(reference: pd.DataFrame, found: pd.DataFrame, epoch_gap_yr: float) -> pd.DataFrame:
    """Direct-id resolution with the identity check. Columns: dr3_id, dr4_id (or <NA>), reason."""
    ids = found.source_id.astype("int64")
    dup = set(ids[ids.duplicated(keep=False)].tolist())
    by_id = {int(r.source_id): r._asdict() for r in found.itertuples(index=False)}
    rows = []
    for r in reference.itertuples(index=False):
        sid = int(r.source_id)
        if sid in dup:   # several rows for one id: ambiguous, never chosen by row order
            rows.append((sid, None, "ambiguous"))
            continue
        new = by_id.get(sid)
        if new is None:
            rows.append((sid, None, "not-found"))
            continue
        ok, why = identity_check(r._asdict(), new, epoch_gap_yr)
        rows.append((sid, sid if ok else None, why))
    # Build the id columns as exact integers: a None among 19-digit ids would otherwise make pandas
    # go through float64 and silently corrupt every id (> 2**53).
    return pd.DataFrame({
        "dr3_id": pd.array([r[0] for r in rows], dtype="int64"),
        "dr4_id": pd.array([r[1] for r in rows], dtype="Int64"),
        "reason": [r[2] for r in rows],
    })


def apply_neighbourhood(res: pd.DataFrame, reference: pd.DataFrame, nb: pd.DataFrame, found_new: pd.DataFrame,
                        epoch_gap_yr: float, tie_arcsec=0.1) -> pd.DataFrame:
    """Cross-match fallback for ids the direct lookup did not resolve (README DR4 addendum, Resolution).

    nb: columns old_id, new_id, dist_arcsec (the release's DR3-DR4 neighbourhood table, converted).
    found_new: DR4 gaia_source rows (source_id, ra, dec, pmra, pmdec, phot_g_mean_mag) of the new ids.
    Nearest neighbour; two within tie_arcsec of the same distance, or a failed identity check: no match.
    """
    out = res.copy()
    ref_by = {int(r.source_id): r._asdict() for r in reference.itertuples(index=False)}
    new_by = {int(r.source_id): r._asdict() for r in found_new.itertuples(index=False)}
    nb = nb.assign(old_id=nb.old_id.astype("int64"), new_id=nb.new_id.astype("int64"))
    dr4 = list(out.dr4_id)
    reason = list(out.reason)
    for k, r in enumerate(out.itertuples(index=False)):
        if not pd.isna(r.dr4_id):
            continue
        cand = nb[nb.old_id == int(r.dr3_id)].sort_values(["dist_arcsec", "new_id"], kind="mergesort")
        if cand.empty:
            continue
        if len(cand) > 1 and cand.dist_arcsec.iloc[1] - cand.dist_arcsec.iloc[0] <= tie_arcsec:
            reason[k] = "neighbourhood-ambiguous"
            continue
        new_id = int(cand.new_id.iloc[0])
        new = new_by.get(new_id)
        if new is None:
            reason[k] = "neighbourhood-not-found"
            continue
        ok, why = identity_check(ref_by[int(r.dr3_id)], new, epoch_gap_yr)
        if ok:
            dr4[k], reason[k] = new_id, "neighbourhood"
        else:
            reason[k] = f"neighbourhood-{why}"
    # Two DR3 ids mapped to one DR4 source: neither is resolved (never two records on one solution).
    taken = pd.Series([None if pd.isna(x) else int(x) for x in dr4], dtype="object")
    counts = taken.dropna().value_counts()
    for k, x in enumerate(taken):
        if x is not None and counts.get(x, 0) > 1 and reason[k] == "neighbourhood":
            dr4[k], reason[k] = None, "neighbourhood-collision"
    out["dr4_id"] = pd.array([None if pd.isna(x) else int(x) for x in dr4], dtype="Int64")
    out["reason"] = reason
    return out


# ---------------------------------------------------------------------------------------------
# DR4 criteria

def s2_dr4(n_candidates: int, primaries_pass: list[bool], n_min=15, frac=0.9) -> dict:
    """primaries_pass: one bool per NS candidate that resolves and has a DR4 astrometric solution."""
    n_eval, n_pass = len(primaries_pass), int(sum(primaries_pass))
    need = math.ceil(frac * n_eval)
    verdict = "not evaluable" if n_eval < n_min else ("pass" if n_pass >= need else "fail")
    return {"n_candidates": n_candidates, "n_eval": n_eval, "passed": n_pass, "needed": need, "verdict": verdict}


def v_dr4(control_primaries: pd.DataFrame, n_controls: int, n_min=15, rv_weak_below=5) -> dict:
    """control_primaries: vetted primary solutions of the controls that resolve and have one."""
    n = len(control_primaries)
    vetoed = control_primaries[control_primaries.vetoed.astype(bool)] if n else control_primaries
    n_rv = int(control_primaries.rv_veto_applicable.sum()) if n else 0
    verdict = "not evaluable" if n < n_min else ("pass" if len(vetoed) == 0 else "fail")
    return {"n_controls": n_controls, "n_counted": n, "n_vetoed": int(len(vetoed)),
            "vetoed": [str(int(i)) for i in vetoed.source_id] if n else [],
            "n_rv_applicable": n_rv, "rv_half_weak": n_rv < rv_weak_below, "verdict": verdict}


def s1_targets(target_m2: dict, m2_min: float, n_min=2) -> dict:
    """target_m2: name -> M2, or None when the target is missing (unresolved / no solution).

    A target that has a solution but a non-finite M2 (e.g. parallax <= 0) is evaluable and fails:
    only a missing target is "not evaluable" (README S1-DR4).
    """
    ev = {k: v for k, v in target_m2.items() if v is not None}
    ok = all(np.isfinite(v) and v > m2_min for v in ev.values())
    verdict = "not evaluable" if len(ev) < n_min else ("pass" if ok else "fail")
    return {"m2": target_m2, "n_evaluable": len(ev), "verdict": verdict}


def label_survivor(resolved: bool, primary, ref: dict, unvalidated_types, plx_snr_min, m2_min) -> str:
    """F-DR4 label of one DR3 survivor (first that applies; README DR4 addendum to section 2).

    primary: the vetted primary DR4 solution (dict-like) or None; ref: archived DR3 row with
    period, period_error, m1_used. primary must carry m2 (computed with the pre-registered M1).
    """
    if not resolved:
        return "unresolved"
    if primary is None:
        return "solution-gone"
    if primary["nss_solution_type"] in set(unvalidated_types):
        return "type-vetoed"

    def bad(x):
        return x is None or not np.isfinite(x)

    plx, plx_err = primary["parallax"], primary["parallax_error"]
    if (bad(plx) or bad(plx_err) or plx <= 0 or plx_err <= 0 or plx / plx_err <= plx_snr_min
            or bad(primary["period"]) or bad(primary["period_error"]) or bad(primary["a0_mas"])
            or bad(ref.get("period")) or bad(ref.get("period_error"))):
        return "insufficient"
    if bool(primary["veto_rv"]):
        return "rv-vetoed"
    if not primary["m2"] > m2_min:
        return "mass-below"
    sig = math.hypot(ref["period_error"], primary["period_error"])
    if not abs(primary["period"] - ref["period"]) < 3 * sig:
        return "period-changed"
    return "persists"


def possible_alias(period_ratio, rel_tol=0.1) -> bool:
    """P_DR4/P_DR3 within 10 per cent of 1/2 or 2 (reported only; not used for labels)."""
    r = float(period_ratio)
    return bool(np.isfinite(r) and (abs(r / 0.5 - 1) < rel_tol or abs(r / 2.0 - 1) < rel_tol))


def m1_for(primary, fallback: float) -> float:
    """DR4 FLAME mass if it is a finite number, else the fallback (README F-DR4 label 6)."""
    v = primary.get("mass_flame") if hasattr(primary, "get") else None
    return float(v) if v is not None and np.isfinite(v) else float(fallback)


# ---------------------------------------------------------------------------------------------
# Result-file size caps (AGENTS.md section 1; design plan 008 section 2.4)

def thin_screen_points(df: pd.DataFrame, cap=5000, keep_m2=3.0, keep_cap=2000, seed=0):
    """At most `cap` rows: all M2 > keep_m2 (top keep_cap by M2), the rest a seeded sample."""
    n = len(df)
    if n <= cap:
        return df, {"rows_total": n, "rows_kept": n, "sampled": False}
    hi = df[df.m2 > keep_m2].sort_values("m2", ascending=False).head(keep_cap)
    rest = df.drop(index=hi.index)
    k = min(cap - len(hi), len(rest))
    sample = rest.sample(n=k, random_state=seed) if k > 0 else rest.iloc[:0]
    out = pd.concat([hi, sample]).sort_index()
    return out, {"rows_total": n, "rows_kept": len(out), "sampled": True}


def cap_rows(df: pd.DataFrame, cap: int, by="m2"):
    n = len(df)
    if n <= cap:
        return df, {"rows_total": n, "rows_kept": n, "truncated": False}
    out = df.sort_values(by, ascending=False).head(cap)
    return out, {"rows_total": n, "rows_kept": cap, "truncated": True}


# ---------------------------------------------------------------------------------------------
# Post-hoc DR4 decomposition (T-078; README section 2, "Post-hoc DR4 decomposition"). Not a criterion.

def shifted_fm(f_m, parallax, shift):
    """f_M with the parallax shifted by `shift` mas (f_M scales as parallax^-3); NaN if it turns <= 0."""
    plx, f_m = np.asarray(parallax, float), np.asarray(f_m, float)
    new = plx + shift
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where((plx > 0) & (new > 0), f_m * (plx / new) ** 3, np.nan)


def post_hoc_survivors(rows: list, ph: dict, m2_min: float) -> dict:
    """Readouts (a)-(d) over the F-DR4 rows extended with the post-hoc fields (matched: has_dr4)."""
    df = pd.DataFrame([r for r in rows if r.get("has_dr4")])
    out = {"n_survivors": len(rows), "n_matched": len(df)}
    if df.empty:
        return out
    m2 = lambda fm, m1: orbits.companion_mass(np.asarray(fm, float), np.asarray(m1, float))
    cells = {"dr3_orbit_dr3_m1": m2(df.f_m_dr3, df.m1_dr3), "dr3_orbit_dr4_m1": m2(df.f_m_dr3, df.m1_dr4),
             "dr4_orbit_dr3_m1": m2(df.f_m_dr4, df.m1_dr3), "dr4_orbit_dr4_m1": m2(df.f_m_dr4, df.m1_dr4)}
    out["a_n_m2_gt_min"] = {k: int(np.sum(v > m2_min)) for k, v in cells.items()}
    below = (df.label == "mass-below").to_numpy()
    m1_driven = below & (cells["dr4_orbit_dr3_m1"] > m2_min)
    out["a_mass_below"] = {"n": int(below.sum()), "m1_driven": int(m1_driven.sum()),
                           "orbit_driven": int((below & ~m1_driven).sum())}
    # Added after the T-078 referee (post hoc): the split above depends on the order of the two changes;
    # the four-way table does not. by_m1: DR3 orbit with DR4 M1 is <= m2_min; by_orbit: DR4 orbit with DR3 M1.
    by_m1 = cells["dr3_orbit_dr4_m1"] <= m2_min
    by_orbit = cells["dr4_orbit_dr3_m1"] <= m2_min
    out["a_mass_below_four_way"] = {"m1_only": int(np.sum(below & by_m1 & ~by_orbit)),
                                    "orbit_only": int(np.sum(below & ~by_m1 & by_orbit)),
                                    "either": int(np.sum(below & by_m1 & by_orbit)),
                                    "both_needed": int(np.sum(below & ~by_m1 & ~by_orbit))}
    fin = df["flame_dr4_finite"] if "flame_dr4_finite" in df else pd.Series(True, index=df.index)
    out["a_m1_dr4_fallback_to_dr3"] = int((~fin.astype(bool)).sum())   # DR4 M1 = DR3 M1 by construction
    persists = (df.label == "persists").to_numpy()
    b = {}
    for sgn in (+1, -1):
        d = sgn * ph["plx_shift_mas"]
        v = m2(shifted_fm(df.f_m_dr4, df.parallax_dr4, d), df.m1_dr4)
        b[f"{d:+.3f}"] = {"matched_m2_gt_min": int(np.sum(v > m2_min)), "persists_m2_gt_min": int(np.sum(v[persists] > m2_min))}
    out["b_parallax_shift"] = b
    giant = df.giant.astype(bool).to_numpy()
    c = {}
    for m1g in ph["giant_m1"]:
        m1 = np.where(giant, m1g, df.m1_dr4)
        v = m2(df.f_m_dr4, m1)
        c[f"{m1g:g}"] = {"persists_m2_gt_min": int(np.sum(v[persists] > m2_min))}
    out["c_giant_m1"] = c
    out["c_n_giants_matched"] = int(giant.sum())
    out["c_persists_m2_gt_m1"] = int(np.sum((df.m2_dr4 > df.m1_dr4).to_numpy() & persists))
    out["d_survivors"] = rv_informative(df.to_dict("records"), ph["rv_grvs_max"])
    return out


def rv_informative(rows: list, grvs_max: float, weak_below=5) -> dict:
    """RV-informative = RV veto applicable and grvs_mag <= grvs_max (rows: dicts with rv_veto_applicable,
    grvs_mag and veto_rv). Counts RV vetoes only (the type veto is not about RV information)."""
    app = [r for r in rows if bool(r.get("rv_veto_applicable"))]
    inf = [r for r in app if r.get("grvs_mag") is not None and np.isfinite(r["grvs_mag"]) and r["grvs_mag"] <= grvs_max]
    missing = [r for r in app if r.get("grvs_mag") is None or not np.isfinite(r["grvs_mag"])]
    return {"n_rv_applicable": len(app), "n_rv_informative": len(inf), "n_applicable_grvs_missing": len(missing),
            "n_informative_rv_vetoed": int(sum(bool(r.get("veto_rv")) for r in inf)),
            "rv_half_weak": len(inf) < weak_below}


def bias_corrected_counts(rows: list, m2_min: float) -> dict:
    """T-081: survivors with M2 > m2_min when the DR4 parallax is bias-corrected (rows with has_dr4)."""
    df = pd.DataFrame([r for r in rows if r.get("has_dr4") and "m2_dr4_corrected" in r])
    if df.empty:
        return {"n_matched": 0}
    fin = np.isfinite(df.m2_dr4_corrected.astype(float))
    per = df.label == "persists"
    below = df.label == "mass-below"
    return {"n_matched": int(len(df)), "n_without_bias": int((~fin).sum()),
            "median_bias_mas": float(np.nanmedian(df.parallax_bias.astype(float))),
            "n_m2_gt_min": int((df.m2_dr4_corrected > m2_min).sum()),
            "persists_m2_gt_min": int((per & (df.m2_dr4_corrected > m2_min)).sum()), "n_persists": int(per.sum()),
            "mass_below_m2_gt_min": int((below & (df.m2_dr4_corrected > m2_min)).sum()),
            "n_m2_gt_min_with_dr3_m1": int((df.m2_dr4_corrected_dr3_m1 > m2_min).sum())}


# ---------------------------------------------------------------- T-079 (post hoc; not a criterion)
AU_KM = 1.495978707e8
DAY_S = 86400.0


def a1_ratio(a0_mas, parallax_mas, k_kms, period_d, ecc, incl_deg):
    """a1 from the astrometry (a0 / parallax, AU) over a1 from the RV orbit (K P sqrt(1-e^2) / (2 pi sin i), AU).
    1 for a dark companion whose photocentre is the primary and a consistent parallax; NaN if an input is missing."""
    vals = [a0_mas, parallax_mas, k_kms, period_d, ecc, incl_deg]
    if any(v is None or not np.isfinite(float(v)) for v in vals) or parallax_mas <= 0:
        return np.nan
    s = abs(np.sin(np.radians(float(incl_deg))))
    if s <= 0:
        return np.nan
    a1_spec = float(k_kms) * float(period_d) * DAY_S * np.sqrt(max(1.0 - float(ecc) ** 2, 0.0)) / (2 * np.pi) / AU_KM / s
    if not a1_spec > 0:
        return np.nan
    return float((float(a0_mas) / float(parallax_mas)) / a1_spec)


def t079_readouts(rows: list, m2_min: float, tie_tol=1e-3, close=0.05) -> dict:
    """Readouts over the F-DR4 rows with the T-079 fields (has_dr4)."""
    df = pd.DataFrame([r for r in rows if r.get("has_dr4") and "m2_m1_lower" in r])
    if df.empty:
        return {"n_matched": 0}
    per = df[df.label == "persists"]
    def n_gt(col, sub_):
        v = sub_[col].astype(float)
        return int((v > m2_min).sum())
    out = {"persists": {
        "n": int(len(per)),
        "m2_gt_min": {"m1_flame": n_gt("m2_dr4_corrected", per), "m1_flame_lower": n_gt("m2_m1_lower", per),
                      "m1_flame_upper": n_gt("m2_m1_upper", per)},
        "n_flame_bounds_finite": int((np.isfinite(per.m1_flame_lower.astype(float))
                                      & np.isfinite(per.m1_flame_upper.astype(float))).sum()),
        "n_flame_fallback": int(per.flame_fallback.astype(bool).sum()),
        "with_flame_spec": int(np.isfinite(per.m1_flame_spec.astype(float)).sum()),
        "m2_gt_min_flame_spec": n_gt("m2_m1_flame_spec", per),
        "m2_gt_m1_flame": int((per.m2_dr4_corrected.astype(float) > per.m1_dr4.astype(float)).sum()),
        "m2_gt_m1_flame_spec": int((per.m2_m1_flame_spec.astype(float) > per.m1_flame_spec.astype(float)).sum()),
        "rows": [{k: r[k] for k in ("source_id", "m1_dr4", "m1_flame_lower", "m1_flame_upper", "m1_flame_spec",
                                    "m2_dr4_corrected", "m2_m1_lower", "m2_m1_upper", "m2_m1_flame_spec",
                                    "flags_flame", "evolstage_flame", "flame_fallback", "a1_ratio_raw",
                                    "a1_ratio")} for r in per.to_dict("records")]}}
    sb1 = df[df.type_dr4 == "AstroSpectroSB1"]
    out["a1_ratio_astrospectrosb1"] = a1_readout(sb1.a1_ratio_raw.astype(float), sb1.a1_ratio.astype(float),
                                                 int(sb1.ecc_assumed_zero.astype(bool).sum()), tie_tol, close)
    return out


A1_NONE = "no finite rho"
A1_TIED = ("tied: rho with the archive parallax is 1 (a0 and K are constrained together in the fit), so it is not an "
           "independent check, and rho with the corrected parallax equals parallax / (parallax - bias) identically "
           "and carries no information")
A1_FREE = "not tied: rho with the corrected parallax is reported as a check of the parallax"


def a1_readout(raw, corr, n_e0=0, tie_tol=1e-3, close=0.05) -> dict:
    """The tie test on rho with the archive parallax. The corrected rho's statistics are always returned; when the
    reading is A1_TIED they carry no information (README section 2, T-079)."""
    raw = np.asarray(raw, float)
    corr = np.asarray(corr, float)
    fr = raw[np.isfinite(raw)]
    fc = corr[np.isfinite(corr)]
    st = lambda v: ({"median": float(np.median(v)), "min": float(v.min()), "max": float(v.max()),
                     "n_within_5pct": int((np.abs(v - 1) <= close).sum())} if len(v) else None)
    if not len(fr):
        reading = A1_NONE
    elif bool(np.all(np.abs(fr - 1) <= tie_tol)):
        reading = A1_TIED
    else:
        reading = A1_FREE
    return {"n": int(len(raw)), "n_finite": int(len(fr)), "n_tied": int((np.abs(fr - 1) <= tie_tol).sum()),
            "n_ecc_assumed_zero": int(n_e0), "raw": st(fr), "corrected": st(fc), "reading": reading}


# ---------------------------------------------------------------- T-082 (post hoc; not a criterion)
FSPEC = 1.0361e-7      # Msun per (km/s)^3 day: f = FSPEC * (1 - e^2)^1.5 * K^3 * P  (spectroscopic mass function)
RHO_NEED = ["parallax", "semi_major_axis", "inclination", "semi_amplitude_primary", "eccentricity", "period"]


def rho_mc(row, parallax_bias, parallax_floor, m1_list, n=4000, seed=42, lum_giant=np.nan, excl_frac=0.97725,
           noise_scale=1.0, delta_mean=0.0, delta_sd=0.0, rho_scale=0.0):
    """Draws of rho = (a0 / corrected parallax) / a1_spec and of the parallax-free M2 (spectroscopic f with the
    astrometric inclination) from the joint DR4 covariance of RHO_NEED (orbits.dr4_covariance). A fixed
    eccentricity (pseudo-circular) is taken as 0 with no spread. Per draw and per M1, the luminous fraction
    beta = B (1 - rho) (B = M2 / (M1 + M2)) is compared with beta_pair = L_pair / (L_pair + lum_giant),
    L_pair = 2 (M2/2)^4 Lsun; the inner pair is excluded for that M1 if beta < beta_pair in at least `excl_frac` of
    the draws. Raises ValueError (no valid draw, a parameter not fitted) or LinAlgError.
    T-085 error model (defaults leave T-082 unchanged): the block is scaled by noise_scale**2, the corrected parallax
    is shifted by delta_mean (delta = parallax_true - parallax_c) with delta_sd**2 added to its variance, and rho is
    divided by 1 + rho_scale."""
    names, cov = orbits.dr4_covariance(row)
    need = [p for p in RHO_NEED if p in names]
    if any(p not in names for p in ("parallax", "semi_major_axis", "inclination", "semi_amplitude_primary", "period")):
        raise ValueError("an AstroSpectroSB1 parameter needed for rho is not fitted")
    idx = [names.index(p) for p in need]
    mean = np.array([float(row[p]) for p in need])
    if not np.all(np.isfinite(mean)):
        raise ValueError("a parameter needed for rho has no finite value")
    block = cov[np.ix_(idx, idx)].copy()
    j = need.index("parallax")
    mean[j] += -float(parallax_bias) + float(delta_mean)
    block[j, j] += float(parallax_floor) ** 2
    block *= float(noise_scale) ** 2                    # the floor is part of the measured scatter (T-085)
    block[j, j] += float(delta_sd) ** 2
    np.linalg.cholesky(block)
    d = dict(zip(need, np.random.default_rng(seed).multivariate_normal(mean, block, size=n).T))
    e = np.clip(d["eccentricity"], 0.0, 0.999) if "eccentricity" in d else np.zeros(n)
    s = np.abs(np.sin(np.radians(d["inclination"])))
    k = np.abs(d["semi_amplitude_primary"])
    a1_spec = k * d["period"] * DAY_S * np.sqrt(1 - e ** 2) / (2 * np.pi) / AU_KM / s
    with np.errstate(divide="ignore", invalid="ignore"):
        rho = (d["semi_major_axis"] / d["parallax"]) / a1_spec / (1.0 + float(rho_scale))
        f_true = FSPEC * (1 - e ** 2) ** 1.5 * k ** 3 * d["period"] / s ** 3
    ok = np.isfinite(rho) & np.isfinite(f_true) & (d["parallax"] > 0)
    if not ok.any():
        raise ValueError("no valid Monte Carlo draw (non-finite rho or parallax <= 0)")
    rho, f_true = rho[ok], f_true[ok]
    q = lambda v, p: [float(x) for x in np.percentile(v, p)]
    m2, excl = {}, {}
    for key, m1 in m1_list.items():
        if m1 is None or not np.isfinite(m1):
            continue
        m2_d = orbits.companion_mass(f_true, m1)
        m2[key] = float(np.median(m2_d))
        beta = (m2_d / (m1 + m2_d)) * (1.0 - rho)
        lp = 2 * (m2_d / 2) ** 4
        beta_pair = lp / (lp + lum_giant) if np.isfinite(lum_giant) else np.full_like(lp, np.nan)
        # over all n draws: a dropped draw (non-finite rho, parallax <= 0) counts as not excluded
        frac = float(np.sum(beta < beta_pair) / n) if np.isfinite(lum_giant) else np.nan
        excl[key] = {"frac_beta_below_pair": frac, "beta_q97.7": float(np.percentile(beta, 97.725)),
                     "beta_pair_q2.3": float(np.percentile(beta_pair, 2.275)) if np.isfinite(lum_giant) else np.nan,
                     "excluded": bool(np.isfinite(frac) and frac >= excl_frac)}
    return {"n_ok": int(ok.sum()), "n": int(n), "rho_q": q(rho, [2.275, 15.865, 50, 84.135, 97.725]),
            "f_spec_true_median": float(np.median(f_true)), "m2_parallax_free": m2, "inner_pair": excl}


def dark_consistency(mc, m1_list):
    """T-082 rule: (i) rho's 2.3-97.7% interval contains 1; (ii) the parallax-free median M2 > M1 for every M1
    available; (iii) for every M1 available the inner pair is excluded per draw (rho_mc: beta < beta_pair in at
    least 97.725% of the draws)."""
    lo, hi = mc["rho_q"][0], mc["rho_q"][4]
    rho_ok = bool(lo <= 1.0 <= hi)
    m2 = mc["m2_parallax_free"]
    gt = bool(m2) and all(m2[k] > m1_list[k] for k in m2)
    ip = mc.get("inner_pair", {})
    excl = bool(ip) and all(v["excluded"] for v in ip.values())
    return {"rho_consistent_with_1": rho_ok, "m2_gt_m1_all": gt, "excludes_inner_pair": excl,
            "dark_consistent": bool(rho_ok and gt and excl)}


# ---------------------------------------------------------------- T-083 (post hoc; not a criterion)
def injected_truth(m1, comps, lum_giant, parallax_mas, period_d, ecc, incl_deg):
    """True (semi_major_axis a0 [mas], semi_amplitude_primary K [km/s]) for a giant of mass m1 and luminosity
    lum_giant [Lsun] with companions `comps` = [(mass, luminosity), ...] orbiting as one body: relative orbit from
    Kepler's law, primary orbit a1 = a B, photocentre a0 = a (B - beta) (B = Mc / (m1 + Mc), beta = Lc / (Lc + Lg))."""
    mc = float(sum(m for m, _ in comps))
    lc = float(sum(l for _, l in comps))
    a_au = ((period_d / 365.25) ** 2 * (m1 + mc)) ** (1.0 / 3.0)
    B = mc / (m1 + mc)
    beta = lc / (lc + lum_giant)
    a1_au = a_au * B
    k = a1_au * AU_KM * 2 * np.pi * np.sin(np.radians(incl_deg)) / (period_d * DAY_S * np.sqrt(1 - ecc ** 2))
    return {"semi_major_axis": a_au * (B - beta) * parallax_mas, "semi_amplitude_primary": float(k),
            "B": float(B), "beta": float(beta), "a1_au": float(a1_au)}


def injection_mocks(row, parallax_bias, parallax_floor, m1_list, m1_true, lum_giant, configs, n_mocks=200,
                    n_draws=4000, seed=83000):
    """For each configuration (name -> list of (mass, luminosity)), n_mocks mock rows: the true a0 and K of
    injected_truth with the source's corrected parallax, period, eccentricity and inclination, plus one draw of noise
    from the source's covariance block (RHO_NEED); each mock goes through rho_mc and dark_consistency as the data do.
    Returns the fraction called dark-consistent and the fraction passing each condition."""
    names, cov = orbits.dr4_covariance(row)
    need = [p for p in RHO_NEED if p in names]
    idx = [names.index(p) for p in need]
    block = cov[np.ix_(idx, idx)].copy()
    block[need.index("parallax"), need.index("parallax")] += float(parallax_floor) ** 2   # as rho_mc assumes
    plx_true = float(row["parallax"]) - float(parallax_bias)
    ss = np.random.SeedSequence(seed).spawn(len(configs))
    e = float(row["eccentricity"]) if "eccentricity" in need else 0.0
    out = {}
    for ci, (cname, comps) in enumerate(configs.items()):
        tr = injected_truth(m1_true, comps, lum_giant, plx_true, float(row["period"]), e, float(row["inclination"]))
        truth = {p: float(row[p]) for p in need}
        truth.update(parallax=plx_true + float(parallax_bias), semi_major_axis=tr["semi_major_axis"],
                     semi_amplitude_primary=tr["semi_amplitude_primary"])
        mean = np.array([truth[p] for p in need])
        sub_ss = ss[ci].spawn(n_mocks + 1)
        rng = np.random.default_rng(sub_ss[0])
        cnt = {"dark_consistent": 0, "rho_consistent_with_1": 0, "m2_gt_m1_all": 0, "excludes_inner_pair": 0,
               "not_evaluable": 0}
        for k in range(n_mocks):
            obs = rng.multivariate_normal(mean, block)
            mock = dict(row)
            mock.update(dict(zip(need, obs)))
            try:
                mc = rho_mc(mock, parallax_bias, parallax_floor, m1_list, n=n_draws,
                            seed=int(sub_ss[k + 1].generate_state(1)[0]), lum_giant=lum_giant)
                dc = dark_consistency(mc, m1_list)
                for key in ("dark_consistent", "rho_consistent_with_1", "m2_gt_m1_all", "excludes_inner_pair"):
                    cnt[key] += int(dc[key])
            except (ValueError, np.linalg.LinAlgError):
                cnt["not_evaluable"] += 1
        out[cname] = {"truth": {k: round(v, 6) for k, v in tr.items()}, "n_mocks": n_mocks,
                      **{f"frac_{k}": v / n_mocks for k, v in cnt.items()}}
    return out


T083_POWER = "the rule has power for a dark companion on this source"
T083_NO_POWER = "the rule lacks power on this source"
T083_HALF_PASSES = "a pair half as bright as L = M^4 would be called dark-consistent"
T083_HALF_EXCLUDED = "a pair half as bright as L = M^4 would mostly not be called dark-consistent"


def t083_reading(out, dark_min=0.5, half_min=0.5):
    """README T-083 readings (pairs at or above the boundary pass nominally at most ~2.3%, so they carry no
    threshold): power from the dark fraction; light-model sensitivity from the x0.5 pair's fraction."""
    power = ("not evaluable" if "dark" not in out else
             T083_POWER if out["dark"]["frac_dark_consistent"] >= dark_min else T083_NO_POWER)
    half = ("not evaluable" if "pair_light_x0.5" not in out else
            "not informative" if power != T083_POWER else
            T083_HALF_PASSES if out["pair_light_x0.5"]["frac_dark_consistent"] >= half_min else T083_HALF_EXCLUDED)
    return {"power": power, "light_model_sensitivity": half}


# ---------------------------------------------------------------- T-084 (post hoc; not a criterion)
def null_mocks(row, parallax_bias, parallax_floor, m1_list, m1_true, lum_giant, model, n_mocks=200, n_draws=4000,
               seed=84000, sigma_sys=0.0, lum_dex=0.1, tams_factor=(1.0, 2.0), age_exponent=2.5,
               err=None, common_delta=None, lum_factor=1.0):
    """Survey null for one source: per mock a truth drawn from the source's posterior (corrected parallax, K, P, e, i
    from the covariance block with the floor), the true M2 from the spectroscopic mass function with m1_true, the true
    giant luminosity lum_giant * 10^N(0, lum_dex), and a companion that is either dark (model "dark") or
    main-sequence stars with L = c m^4, c = lo + (hi - lo) (m / m1_true)^age_exponent (coeval with the giant;
    (lo, hi) = tams_factor): n = max(2, ceil(M2 / m1_true)) stars of M2 / n (model
    "luminous_equal"), or floor(M2 / m1_true) stars of m1_true plus the remainder (model "luminous_max", the brightest
    split allowed). Observed = truth + one noise draw (block with floor) + a parallax systematic N(0, sigma_sys); each
    mock goes through rho_mc (catalogue lum_giant) and dark_consistency. Returns the fractions.
    T-085: err = {"noise_scale", "rho_scale", "delta_mean", "delta_sd"} scales the mock noise (with the floor) and
    the observed a0 (x (1 + rho_scale)), and the same error model is passed to rho_mc for the analysis of each mock;
    common_delta[k] (mas, parallax_true - parallax_c, shared by all sources in mock k) replaces sigma_sys;
    lum_factor rescales the giant luminosity in both the truth and the rule; the per-mock outcomes are returned."""
    if model not in ("dark", "luminous_equal", "luminous_max"):
        raise ValueError(f"unknown model {model}")
    names, cov = orbits.dr4_covariance(row)
    need = [p for p in RHO_NEED if p in names]
    if any(p not in need for p in ("parallax", "semi_major_axis", "inclination", "semi_amplitude_primary", "period")):
        raise ValueError("an AstroSpectroSB1 parameter needed for rho is not fitted")
    idx = [names.index(p) for p in need]
    block = cov[np.ix_(idx, idx)].copy()
    j = need.index("parallax")
    block[j, j] += float(parallax_floor) ** 2
    err = err or {}
    noise_scale, rho_scale = float(err.get("noise_scale", 1.0)), float(err.get("rho_scale", 0.0))
    ps_sd = float(err.get("per_source_sd", 0.0))        # T-086: per-source zero-point term (generation only)
    rng_ps = np.random.default_rng(np.random.SeedSequence([seed, 86])) if ps_sd > 0 else None
    analysis = ({k: float(err[k]) for k in ("noise_scale", "rho_scale", "delta_mean", "delta_sd") if k in err}
                if err else {})                      # T-084 (err None): the plain T-082 rule
    lum_giant = float(lum_giant) * float(lum_factor)
    post_mean = np.array([float(row[p]) for p in need])
    post_mean[j] += -float(parallax_bias) + float(err.get("delta_mean", 0.0))   # T-085: truth at parallax_c + delta
    ss = np.random.SeedSequence(seed).spawn(n_mocks + 1)
    rng = np.random.default_rng(ss[0])
    cnt = {"dark_consistent": 0, "rho_consistent_with_1": 0, "m2_gt_m1_all": 0, "excludes_inner_pair": 0,
           "not_evaluable": 0}
    n_members = []
    outcomes = np.zeros(n_mocks, dtype=np.int8)     # 1 dark-consistent, 0 not, -1 not evaluable
    for k in range(n_mocks):
        t = dict(zip(need, rng.multivariate_normal(post_mean, block)))
        e = float(np.clip(t["eccentricity"], 0.0, 0.999)) if "eccentricity" in t else 0.0
        lg = float(lum_giant) * 10 ** rng.normal(0.0, lum_dex)
        delta = rng.normal(0.0, sigma_sys) if sigma_sys > 0 else 0.0
        noise = rng.multivariate_normal(np.zeros(len(need)), block) * noise_scale
        if common_delta is not None:
            delta = -float(common_delta[k])      # observed parallax_c = parallax_true - delta_k
        if rng_ps is not None:
            delta -= rng_ps.normal(0.0, ps_sd)
        s_i = abs(np.sin(np.radians(t["inclination"])))
        kk = abs(t["semi_amplitude_primary"])
        if t["parallax"] <= 0 or s_i == 0 or t["period"] <= 0:
            cnt["not_evaluable"] += 1
            outcomes[k] = -1
            continue
        f = FSPEC * (1 - e ** 2) ** 1.5 * kk ** 3 * t["period"] / s_i ** 3
        m2 = float(orbits.companion_mass(f, m1_true))
        if not np.isfinite(m2) or m2 <= 0:
            cnt["not_evaluable"] += 1
            outcomes[k] = -1
            continue
        if model == "dark":
            comps = [(m2, 0.0)]
        elif model == "luminous_equal":
            n = max(2, int(np.ceil(m2 / m1_true)))
            masses = [m2 / n] * n
        else:                                   # luminous_max: members at M1 plus the remainder (brightest split)
            k_full = int(np.floor(m2 / m1_true))
            rem = m2 - k_full * m1_true
            masses = [m1_true] * k_full + ([rem] if rem > 1e-9 else [])
        if model != "dark":
            lo, hi = tams_factor
            comps = [(m, (lo + (hi - lo) * min(m / m1_true, 1.0) ** age_exponent) * m ** 4) for m in masses]
            n_members.append(len(comps))
        tr = injected_truth(m1_true, comps, lg, t["parallax"], t["period"], e, abs(t["inclination"]))
        truth = dict(t)
        truth.update(semi_major_axis=tr["semi_major_axis"] * (1.0 + rho_scale),
                     semi_amplitude_primary=float(np.sign(t["semi_amplitude_primary"]) or 1.0) * tr["semi_amplitude_primary"],
                     parallax=t["parallax"] + float(parallax_bias) + delta)
        obs = np.array([truth[p] for p in need]) + noise
        mock = dict(row)
        mock.update(dict(zip(need, obs)))
        try:
            mc = rho_mc(mock, parallax_bias, parallax_floor, m1_list, n=n_draws,
                        seed=int(ss[k + 1].generate_state(1)[0]), lum_giant=lum_giant, **analysis)
            dc = dark_consistency(mc, m1_list)
            for key in ("dark_consistent", "rho_consistent_with_1", "m2_gt_m1_all", "excludes_inner_pair"):
                cnt[key] += int(dc[key])
            outcomes[k] = int(dc["dark_consistent"])
        except (ValueError, np.linalg.LinAlgError):
            cnt["not_evaluable"] += 1
            outcomes[k] = -1
    n_eval = n_mocks - cnt["not_evaluable"]   # fractions over the evaluable mocks; the rest are counted
    out = {"n_mocks": n_mocks, "n_not_evaluable": cnt["not_evaluable"],
           **{f"frac_{k}": (v / n_eval if n_eval else float("nan")) for k, v in cnt.items() if k != "not_evaluable"}}
    if n_members:
        out["members_median"] = float(np.median(n_members))
    out["_outcomes"] = outcomes            # dropped before results are written
    return out


T084_EXPECTED = "the rule cannot exclude a coeval equal-split luminous companion across the survivors"
T084_UNLIKELY = "even a coeval equal-split luminous companion is unlikely to produce the dark-consistent source (P < 0.05)"


def t084_summary(per_source, n_observed):
    """per_source: {source_id: null_mocks output}. Expected count lambda = sum p_s and P(N >= 1) = 1 - prod(1 - p_s)."""
    p = {sid: v["frac_dark_consistent"] for sid, v in per_source.items()
         if "frac_dark_consistent" in v and np.isfinite(v["frac_dark_consistent"])}
    arr = np.array(list(p.values()), dtype=float)
    n_ev = np.array([per_source[s]["n_mocks"] - per_source[s].get("n_not_evaluable", 0) for s in p], dtype=float)
    se = np.sqrt(arr * (1 - arr) / np.maximum(n_ev, 1)) if len(arr) else arr
    p_lo, p_hi = np.clip(arr - se, 0, 1), np.clip(arr + se, 0, 1)
    return {"n_sources": len(p), "n_not_evaluable_sources": len(per_source) - len(p),
            "lambda": float(arr.sum()), "p_at_least_one": float(1 - np.prod(1 - arr)) if len(arr) else 0.0,
            "p_at_least_one_binomial_lo": float(1 - np.prod(1 - p_lo)) if len(arr) else 0.0,
            "p_at_least_one_binomial_hi": float(1 - np.prod(1 - p_hi)) if len(arr) else 0.0,
            "n_observed": int(n_observed), "per_source": {k: round(v, 4) for k, v in p.items()},
            "n_mocks_not_evaluable": int(sum(v.get("n_not_evaluable", 0) for v in per_source.values()))}


def t084_reading(summ, p_min=0.05):
    """README T-084 reading on luminous_equal with sigma_sys = 0.02 mas."""
    if not summ.get("n_sources"):
        return "not evaluable"
    return T084_EXPECTED if summ["p_at_least_one"] >= p_min else T084_UNLIKELY


# ---------------------------------------------------------------- T-085 (post hoc; not a criterion)
def error_model(rows, parallax_floor, n_draws=1000, n_boot=200, seed=85000, z_clip=5.0):
    """Rule error model from a reference sample whose rho should be 1. Per row (with `tentative_parallax_bias`):
    rho_mc gives the median rho and sigma_rho (half the 16-84% width), z = (rho - 1) / sigma_rho. Weighted least squares
    of rho - 1 = s + delta / parallax_c (weights 1 / sigma_rho^2) on rows with |z - median z| <= z_clip; s_z = 1.4826
    MAD of the residual z; 95% intervals from n_boot bootstrap resamples of the rows."""
    recs = []
    for k, row in enumerate(rows):
        try:
            b = float(row["tentative_parallax_bias"])
            mc = rho_mc(row, b, parallax_floor, {"x": 1.5}, n=n_draws, seed=seed + k)
        except (ValueError, KeyError, TypeError, ArithmeticError, np.linalg.LinAlgError):
            continue
        q = mc["rho_q"]
        sig = 0.5 * (q[3] - q[1])
        plx_c = float(row["parallax"]) - b
        if np.isfinite(q[2]) and sig > 0 and plx_c > 0:
            snr = float(row["semi_major_axis"]) / float(row["semi_major_axis_error"])
            recs.append((q[2], sig, 1.0 / plx_c, snr))
    if len(recs) < 10:
        return {"status": "not evaluable", "n_ok": len(recs)}
    a = np.array(recs)
    rho, sig, inv, snr = a[:, 0], a[:, 1], a[:, 2], a[:, 3]
    z = (rho - 1) / sig
    keep = np.abs(z - np.median(z)) <= z_clip

    def fit(ix):
        w = 1.0 / sig[ix] ** 2
        X = np.column_stack([np.ones(ix.sum()), inv[ix]])
        beta = np.linalg.solve(X.T @ (X * w[:, None]), X.T @ (w * (rho[ix] - 1)))
        res = (rho[ix] - 1 - X @ beta) / sig[ix]
        return beta[0], beta[1], 1.4826 * np.median(np.abs(res - np.median(res)))

    s, delta, sz = fit(keep)
    rng = np.random.default_rng(seed)
    boots = []
    idx_all = np.arange(len(rho))
    for _ in range(n_boot):
        pick = rng.choice(idx_all, len(idx_all))
        cnt = np.bincount(pick, minlength=len(rho))
        # weights by multiplicity: repeat rows
        ix = np.repeat(idx_all, cnt)
        kk = keep[ix]
        r_, s_, i_ = rho[ix][kk], sig[ix][kk], inv[ix][kk]
        w = 1.0 / s_ ** 2
        X = np.column_stack([np.ones(len(r_)), i_])
        bb = np.linalg.solve(X.T @ (X * w[:, None]), X.T @ (w * (r_ - 1)))
        res = (r_ - 1 - X @ bb) / s_
        boots.append((bb[0], bb[1], 1.4826 * np.median(np.abs(res - np.median(res)))))
    edges = np.nanpercentile(snr, [0, 100 / 3, 200 / 3, 100])
    tert = [float(np.median((rho - 1)[(snr >= lo) & (snr <= hi)])) for lo, hi in zip(edges[:-1], edges[1:])]
    B = np.array(boots)
    ci = lambda c: [float(np.percentile(B[:, c], 2.5)), float(np.percentile(B[:, c], 97.5))]
    return {"n": len(rows), "n_ok": int(len(rho)), "frac_clipped": float(1 - keep.mean()),
            "median_rho_minus_1": float(np.median(rho - 1)), "median_z": float(np.median(z)),
            "s": float(s), "s_ci95": ci(0), "delta_mas": float(delta), "delta_ci95": ci(1),
            "delta_sd_boot": float(np.std(B[:, 1])), "s_z": float(sz), "s_z_ci95": ci(2),
            "a0_snr_tertile_edges": [float(x) for x in edges], "median_rho_minus_1_by_a0_snr_tertile": tert}


T085_ADEQUATE = "the rule's error model is adequate"
T085_INADEQUATE = "the rule's error model is not adequate"


def t085_error_reading(em, sz_max=1.2, s_tol=0.01, delta_tol=0.005):
    """README T-085 reading 1: s and delta pass if their 95% interval contains 0 or |value| <= tolerance."""
    if em.get("status") == "not evaluable":
        return "not evaluable"
    fail = []
    if not (em["s_ci95"][0] <= 0 <= em["s_ci95"][1] or abs(em["s"]) <= s_tol):
        fail.append("scale offset s")
    if not (em["delta_ci95"][0] <= 0 <= em["delta_ci95"][1] or abs(em["delta_mas"]) <= delta_tol):
        fail.append("common parallax error delta")
    if em["s_z"] > sz_max:
        fail.append("excess scatter s_z")
    return T085_ADEQUATE if not fail else f"{T085_INADEQUATE} ({', '.join(fail)})"


def survey_common(outcomes_by_source):
    """P(N >= 1) over mock realisations k (outcomes[s][k] = 1/0/-1 not evaluable, counted as 0), with a common-mode
    error shared across sources in each k; also the mean count."""
    arr = np.array([np.where(np.asarray(o) == 1, 1, 0) for o in outcomes_by_source.values()])
    if arr.size == 0:
        return {"p_at_least_one_common": float("nan"), "mean_count": float("nan")}
    n_k = arr.sum(axis=0)
    return {"p_at_least_one_common": float(np.mean(n_k >= 1)), "mean_count": float(n_k.mean())}


def p_zero_upper(per_source_out):
    """P(N >= 1) with every p_s = 0 replaced by its 95% upper limit 1 - 0.05^(1/n_eval)."""
    ps = []
    for v in per_source_out.values():
        if "frac_dark_consistent" not in v or not np.isfinite(v["frac_dark_consistent"]):
            continue
        n_ev = v["n_mocks"] - v.get("n_not_evaluable", 0)
        p = v["frac_dark_consistent"]
        ps.append(1 - 0.05 ** (1 / max(n_ev, 1)) if p == 0 else p)
    return float(1 - np.prod(1 - np.array(ps))) if ps else float("nan")


# ---------------------------------------------------------------- T-086 (post hoc; not a criterion)
def zero_correlations(rows):
    """Copies of `rows` with the catalogue correlations set to zero (fitted pairs stay finite, fixed ones NaN)."""
    out = []
    for r in rows:
        c = np.ma.filled(np.ma.asarray(r["corr_vec"], dtype=float), np.nan)
        z = dict(r)
        z["corr_vec"] = np.where(np.isfinite(c), 0.0, np.nan)
        out.append(z)
    return out


def snr(row, value, error):
    try:
        v, e = abs(float(row[value])), float(row[error])
    except (KeyError, TypeError, ValueError):
        return float("nan")
    return v / e if e > 0 else float("nan")


# ---------------------------------------------------------------- T-087 (post hoc; not a criterion)
def rho_stats(rows, parallax_floor, n_draws=1000, seed=85000):
    """Per reference row (with `tentative_parallax_bias`): median rho, sigma_rho (half the 16-84% width), corrected
    parallax and K S/N, as in error_model (same seeds). Rows that fail are skipped."""
    out = []
    for k, row in enumerate(rows):
        try:
            b = float(row["tentative_parallax_bias"])
            mc = rho_mc(row, b, parallax_floor, {"x": 1.5}, n=n_draws, seed=seed + k)
        except (ValueError, KeyError, TypeError, ArithmeticError, np.linalg.LinAlgError):
            continue
        q = mc["rho_q"]
        sig = 0.5 * (q[3] - q[1])
        plx_c = float(row["parallax"]) - b
        if np.isfinite(q[2]) and sig > 0 and plx_c > 0:
            out.append((q[2], sig, plx_c, snr(row, "semi_amplitude_primary", "semi_amplitude_primary_error")))
    return np.array(out) if out else np.zeros((0, 4))


def window_offset(stats, plx_target, k_cut, fracs=(0.3, 0.5), min_n=30, z_clip=5.0):
    """Weighted mean of rho - 1 over reference rows with corrected parallax within +-frac of plx_target and K S/N
    >= k_cut (the first frac with at least min_n rows), rows with |z - median z| > z_clip clipped; the standard error
    is inflated by the Birge ratio sqrt(chi^2 / dof) when that exceeds 1."""
    for frac in fracs:
        if not len(stats):
            break
        m = (np.abs(stats[:, 2] / plx_target - 1) <= frac) & (stats[:, 3] >= k_cut)
        if m.sum() >= min_n:
            r, s_ = stats[m, 0] - 1, stats[m, 1]
            z = r / s_
            keep = np.abs(z - np.median(z)) <= z_clip
            r, s_ = r[keep], s_[keep]
            w = 1.0 / s_ ** 2
            o = float(np.sum(w * r) / np.sum(w))
            chi2 = float(np.sum(w * (r - o) ** 2))
            birge = float(np.sqrt(chi2 / max(len(r) - 1, 1)))
            se = float(np.sqrt(1.0 / np.sum(w)) * max(1.0, birge))
            return {"offset": o, "se": se, "birge": birge, "n": int(m.sum()), "n_clipped": int((~keep).sum()),
                    "median": float(np.median(r)), "frac": frac}
    return {"status": "not evaluable"}


def selection_mock(rows, parallax_floor, f_max, k_cut, a0_cut=None, seed=87000):
    """Reference rows as rho = 1 truths (a0 = a1_spec x corrected parallax), one noise draw each from the RHO_NEED
    block with the floor, re-selected on the noisy f / sin^3 i < f_max, K S/N >= k_cut and (if given) a0 S/N >= a0_cut.
    Returns the selected mock rows."""
    rng = np.random.default_rng(seed)
    sel_rows = []
    for row in rows:
        try:
            names, cov = orbits.dr4_covariance(row)
            need = [p for p in RHO_NEED if p in names]
            idx = [names.index(p) for p in need]
            block = cov[np.ix_(idx, idx)].copy()
            j = need.index("parallax")
            block[j, j] += float(parallax_floor) ** 2
            b = float(row["tentative_parallax_bias"])
            e = float(np.clip(row["eccentricity"], 0, 0.999)) if "eccentricity" in need else 0.0
            si = abs(np.sin(np.radians(float(row["inclination"]))))
            k = abs(float(row["semi_amplitude_primary"]))
            a1 = k * float(row["period"]) * DAY_S * np.sqrt(1 - e ** 2) / (2 * np.pi) / AU_KM / si
            truth = {p: float(row[p]) for p in need}
            truth["semi_major_axis"] = a1 * (float(row["parallax"]) - b)
            obs = rng.multivariate_normal(np.array([truth[p] for p in need]), block)
        except (ValueError, KeyError, TypeError, ArithmeticError, np.linalg.LinAlgError):
            continue
        mock = dict(row)
        mock.update(dict(zip(need, obs)))
        en = float(np.clip(mock.get("eccentricity", 0.0), 0, 0.999)) if "eccentricity" in need else 0.0
        sn = abs(np.sin(np.radians(float(mock["inclination"]))))
        if sn == 0:
            continue
        f = FSPEC * (1 - en ** 2) ** 1.5 * abs(float(mock["semi_amplitude_primary"])) ** 3 * float(mock["period"]) / sn ** 3
        if not (f < f_max and snr(mock, "semi_amplitude_primary", "semi_amplitude_primary_error") >= k_cut):
            continue
        if a0_cut is not None and not snr(mock, "semi_major_axis", "semi_major_axis_error") >= a0_cut:
            continue
        sel_rows.append(mock)
    return sel_rows


T087_REPRODUCED = "T-086's matched delta is reproduced by the reference selection"
T087_NOT_REPRODUCED = "T-086's matched delta is not reproduced by the reference selection"


def t087_selection_reading(deltas, delta_min=0.009, min_positive=19):
    """README T-087 reading 2 over the mock realisations' fitted deltas (NaN = not evaluable)."""
    d = np.asarray([x for x in deltas if np.isfinite(x)], dtype=float)
    if len(d) < len(deltas) or not len(d):
        return "not evaluable"
    return (T087_REPRODUCED if np.median(d) >= delta_min and int((d > 0).sum()) >= min_positive
            else T087_NOT_REPRODUCED)


# ---------------------------------------------------------------- T-088 (post hoc; not a criterion)
def flip_threshold(passes, lo, hi, tol_frac=0.01, n_grid=21):
    """The first failing point of an n_grid grid over [lo, hi], refined by bisection against the last passing grid
    point (resolution (hi - lo) / (n_grid - 1): a failing stretch narrower than that, or a non-monotone stretch between
    two grid points, can be missed); None if every grid point passes; lo if passes(lo) is False."""
    grid = np.linspace(lo, hi, n_grid)
    first = next((k for k, v in enumerate(grid) if not passes(float(v))), None)
    if first is None:
        return None
    if first == 0:
        return float(lo)
    a, b = float(grid[first - 1]), float(grid[first])
    while b - a > tol_frac * (hi - lo):
        m = 0.5 * (a + b)
        if passes(m):
            a = m
        else:
            b = m
    return float(b)

