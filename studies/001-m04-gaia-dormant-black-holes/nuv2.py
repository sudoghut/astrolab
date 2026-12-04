"""T-096 (post hoc; README section 2, "Post-hoc NUV re-derivation and activity check"): one re-derivation of T-094's
readings (a) and (b) for 5296919570584886016 with a GALEX field-centre coverage rule and its known-answer check, a
monotonic Mamajek mass sequence, an explicit (b) summary rule, central and conservative predictions with and without
the DR4 parallax-bias correction, and the source's Gaia DR3 ESP-CS chromospheric activity index.

T-094's frozen results/nuv_record.json is read (its source inputs), never written. The T-096 queries are sent once;
their reduced content is frozen in results/nuv2_record.json and every later run recomputes the readings from that file
(t096_readings, a pure function of the record). Parameters come from run.PARAMS["post_hoc"]["t096"] (passed in).
"""
import json
import time
from pathlib import Path
from urllib.parse import urlencode

import numpy as np
import pandas as pd

import nuv
from nuv import NE, ReplyError, _clean, _num, _q, sep_arcsec

NUV2_RECORD = "nuv2_record"
GALEX_FIELD_COLS = ("RAfdeg", "DEfdeg", "tile", "img")   # field centre, tile and image (VizieR II/335, read 2026-12-04)
ACT_COLS = ("activityindex_espcs", "activityindex_espcs_uncertainty", "activityindex_espcs_input")
KEEP_STAR = ["source_id", "ra", "dec", "phot_g_mean_mag", "bp_rp", "parallax", "mg_obs", "mh_gspphot", "covered",
             "covered_t094", "matched", "shared", "nuv", "e_nuv", "nafl", "nexf", "sep_match", "n_cover", "d_field"]

# Pre-registered values (README section 2, T-096); run.py's PARAMS["post_hoc"]["t096"] carries a copy. T-094's values
# (windows, match radius, quantile, k_err, ...) are inherited unchanged.
# Gate round 1: robust R_cut (S: M1), fov check 0.02 deg (M2), the known-answer box BP-RP < 0.8, G < 14.5 chosen after
# seeing T-094's matched NUV of the old box (S1), T-094's box kept as a descriptive sample, a log g window for the
# activity reference (M3).
DEFAULTS = {**nuv.DEFAULTS, "edge_margin_deg": 0.02, "field_round_deg": 1e-4, "fov_check_deg": 0.02,
            "fov_check_frac": 0.99, "r_cut_q": 99.9, "r_cut_snap": [0.50, 0.55], "r_cut_snap_tol": 0.005,
            "ka_bp_rp_max": 0.8, "ka_g_max": 14.5, "ka_min_n": 20, "ka_max_frac": 0.05, "ka_min_allowed": 1,
            "ka_t094_bp_rp_max": 1.0, "ka_t094_g_max": 15.0,
            "central_q": 50.0, "act_dteff": 250.0, "act_dlogg": 0.5, "act_g": [10.5, 12.5], "act_bin_nm": 0.005,
            "act_min_n": 100, "act_max_bins": 2000, "act_q_hi": 97.7, "act_q_lo": 84.0, "act_k": 2.0}

PREDICTIONS = ("central_corrected", "central_raw", "conservative_corrected", "conservative_raw")
READ_KA = ("passed", "failed", "not evaluable (fewer than 20 stars)")
READ_SUMMARY = ("excluded at every M2 key", "excluded at every evaluable M2 key", "not excluded at some evaluable M2 key",
                "not evaluable (no evaluable M2 key)")
READ_BIAS = ("same with and without the DR4 parallax-bias correction", "depends on the DR4 parallax-bias correction")
READ_ACT = ("active (Ca II IRT index above the 97.7th percentile of similar stars)",
            "inactive (Ca II IRT index at or below the 84th percentile of similar stars)", "intermediate",
            "not evaluable (no ESP-CS index for the source)", "not evaluable (fewer than 100 reference stars)",
            "not evaluable (reference too large)")
READ_COMB = ("the NUV excess has a chromospheric explanation (Ca II IRT active); it does not require an inner pair",
             "the NUV excess is not accompanied by Ca II IRT activity; an inner pair and metallicity remain",
             "the cause of the NUV excess is not determined by this test", "no NUV excess to explain")
NE_COVERAGE = "not evaluable (coverage)"


# ---------------------------------------------------------------------------------------------
# Monotonic mass sequence (README T-096, (b) Members; 6q item 4)

def monotonic_rows(tab, prm):
    """Mamajek rows with Teff in range and finite Msun, M_G, Bp-Rp, sorted by Teff ascending; a row is kept only if
    its Msun is at least the largest Msun of the cooler rows kept before it. Returns (kept rows sorted by Msun, then
    Teff; dropped rows)."""
    t = tab.dropna(subset=["Teff", "Bp-Rp", "M_G", "Msun"])
    t = t[(t.Teff >= prm["teff_range"][0]) & (t.Teff <= prm["teff_range"][1])]
    t = t.sort_values("Teff", kind="mergesort").reset_index(drop=True)
    keep, top = [], -np.inf
    for m in t.Msun.to_numpy(float):
        keep.append(m >= top)
        top = max(top, m) if m >= top else top
    keep = np.array(keep, bool)
    kept = t[keep].sort_values(["Msun", "Teff"], kind="mergesort").reset_index(drop=True)
    return kept, t[~keep].reset_index(drop=True)


# ---------------------------------------------------------------------------------------------
# Queries (once; then frozen)

def galex_url(ra, dec, prm, fields=True):
    cols = nuv.GALEX_REQUIRED + nuv.GALEX_OPTIONAL + (GALEX_FIELD_COLS if fields else ())
    return nuv.CFA_VIZIER_ASU + "?" + urlencode({"-source": nuv.GALEX_TABLE, "-c": f"{ra:.7f} {dec:+.7f}",
                                                 "-c.rd": f"{prm['radius_deg']:g}", "-sort": "_r",
                                                 "-out.max": str(int(prm["out_max"])), "-out": ",".join(cols)})


def query_galex(ctx, ra, dec, prm):
    """GUVcat_AIS cone with the field columns; once more without them (T-094's URL) if VizieR answers with an error."""
    text, fields = None, True
    for fields in (True, False):
        p = Path(ctx.http(galex_url(ra, dec, prm, fields), label="T-096 GALEX cone with field centres (CfA VizieR)",
                          max_bytes=int(prm["galex_max_bytes"]), note="T-096 GUVcat_AIS cone"))
        text = p.read_text(encoding="utf-8", errors="replace")
        if not any(ln.startswith("#INFO") and "Error=" in ln for ln in text.splitlines()) or not fields:
            break
    names, rows = nuv.parse_asu_tsv(text)
    if "#Table" not in text and "#Name" not in text:
        raise ReplyError("no table in the ASU reply: " + text[-300:].replace("\n", " "))
    need = nuv.GALEX_REQUIRED + ("r.fov",)
    missing = [c for c in need if c not in names]
    if missing:
        raise ReplyError(f"ASU reply without the columns {missing}")
    cols = [c for c in nuv.GALEX_REQUIRED + nuv.GALEX_OPTIONAL + GALEX_FIELD_COLS if c in names]
    df = pd.DataFrame([{c: _num(r.get(c)) for c in cols} for r in rows], columns=cols)
    df = df[df.RAJ2000.notna() & df.DEJ2000.notna()].reset_index(drop=True)
    df["sep_deg"] = (sep_arcsec(ra, dec, df.RAJ2000.to_numpy(float), df.DEJ2000.to_numpy(float)) / 3600.0
                     if len(df) else np.array([]))
    truncated = len(rows) >= int(prm["out_max"])
    has_fields = all(c in names for c in ("RAfdeg", "DEfdeg"))
    meta = {"n_rows": len(rows), "columns": names, "field_columns": has_fields, "truncated": truncated,
            "reply_info": [ln[:200] for ln in text.splitlines() if ln.startswith(("#Table", "#Name"))][:4]}
    if truncated:
        s = df.sep_deg.to_numpy()
        if len(s) > 1 and np.any(np.diff(s) < -1e-6):
            raise ReplyError("truncated ASU reply not sorted by distance")
        meta["analysis_radius_deg"] = float(s.max()) if len(s) else 0.0
    else:
        meta["analysis_radius_deg"] = float(prm["radius_deg"])
    return {"meta": meta, "df": df}


def act_reference_where(teff, logg, prm):
    lo, hi = teff - prm["act_dteff"], teff + prm["act_dteff"]
    glo, ghi = logg - prm["act_dlogg"], logg + prm["act_dlogg"]
    return (f"gaiadr3.astrophysical_parameters AS ap JOIN gaiadr3.gaia_source AS gs ON gs.source_id = ap.source_id "
            f"WHERE ap.activityindex_espcs IS NOT NULL AND ap.teff_gspphot BETWEEN {lo:.1f} AND {hi:.1f} "
            f"AND ap.logg_gspphot BETWEEN {glo:.3f} AND {ghi:.3f} "
            f"AND gs.phot_g_mean_mag BETWEEN {prm['act_g'][0]:g} AND {prm['act_g'][1]:g}")


def histogram_adql(fw, prm):
    w = prm["act_bin_nm"]
    return (f"SELECT b, COUNT(*) AS n FROM (SELECT FLOOR(ap.activityindex_espcs / {w:g}) AS b FROM {fw}) "
            f"AS t GROUP BY b ORDER BY b")


def _guard(q, key, fn):
    try:
        q[key] = fn()
    except Exception as e:   # noqa: BLE001 (recorded, never fatal except download limits)
        if nuv._fatal(e):
            raise
        q[key] = nuv._err(e, failed=not isinstance(e, ReplyError))


def query_all(ctx, src, prm):
    """Every T-096 query once (README section 2, T-096, Data). Failures are recorded; download-limit errors stop."""
    ra, dec, sid = src["ra"], src["dec"], int(src["source_id"])
    q = {}
    _guard(q, "galex", lambda: query_galex(ctx, ra, dec, prm))

    def gaia():
        where = nuv.gaia_window_where(ra, dec, src["plx_s"], prm)          # T-094's count and query, unchanged
        n = ctx.count(f"gaiadr3.gaia_source WHERE {where}")
        if n > int(prm["gaia_max_rows"]):
            return {"status": NE, "count": int(n), "error": f"window count {n} above {prm['gaia_max_rows']}"}
        df = ctx.tap(f"SELECT {', '.join(nuv.GAIA_COLS)} FROM gaiadr3.gaia_source WHERE ({where}) "
                     f"OR source_id = {sid}", label="T-096 Gaia DR3 window (T-094's query)", release="Gaia DR3",
                     max_rows=int(n) + 10, mode="async")
        return {"count": int(n), "df": df}
    _guard(q, "gaia", gaia)

    def mamajek():
        p = Path(ctx.http(nuv.MAMAJEK_URL, label="T-096 Mamajek dwarf table (T-094's URL)", max_bytes=1_000_000,
                          note="T-096 mass-M_G relation"))
        version, tab = nuv.parse_mamajek(p.read_text(encoding="utf-8", errors="replace"))
        return {"version": version, "df": tab}
    _guard(q, "mamajek", mamajek)

    def activity():
        a = ctx.tap(f"SELECT {', '.join(ACT_COLS)} FROM gaiadr3.astrophysical_parameters WHERE source_id = {sid}",
                    label="T-096 ESP-CS activity index", release="Gaia DR3", max_rows=2)
        if not len(a):
            return {"n_rows": 0}
        r = a.iloc[0]
        return {"index": _num(r.activityindex_espcs), "uncertainty": _num(r.activityindex_espcs_uncertainty),
                "input": None if pd.isna(r.activityindex_espcs_input) else str(r.activityindex_espcs_input)}
    _guard(q, "activity", activity)

    act, ga = q["activity"], q["gaia"]
    if act.get("index") is not None and ga.get("df") is not None:              # item 5 only if the source has an index
        def reference():
            srow = ga["df"][ga["df"].source_id.astype("int64") == sid]
            teff = _num(srow.teff_gspphot.iloc[0]) if len(srow) else None
            logg = _num(srow.logg_gspphot.iloc[0]) if len(srow) else None
            if teff is None or logg is None:
                return {"status": NE, "error": "no GSP-Phot Teff or log g for the source"}
            fw = act_reference_where(teff, logg, prm)
            n = ctx.count(fw)
            out = {"count": int(n), "teff": teff, "logg": logg}
            if n < int(prm["act_min_n"]):
                return out
            try:
                h = ctx.tap(histogram_adql(fw, prm), label="T-096 ESP-CS reference histogram", release="Gaia DR3",
                            max_rows=int(prm["act_max_bins"]))
            except Exception as e:   # noqa: BLE001 (gate 1, M3: a histogram over the row cap is an outcome)
                if "TooLarge" in type(e).__name__:
                    return {**out, "status": NE, "error": "reference too large"}
                raise
            out["bins"] = [[int(b), int(c)] for b, c in zip(h.b, h.n)]
            return out
        _guard(q, "act_reference", reference)
    return q


# ---------------------------------------------------------------------------------------------
# Coverage (no network)

def fields_of(gx, prm):
    """Distinct field centres (RAfdeg, DEfdeg rounded to field_round_deg) and the r.fov consistency check."""
    if not {"RAfdeg", "DEfdeg"} <= set(gx.columns):
        return None, {"status": "no field columns (fallback rule)"}
    ok = gx.RAfdeg.notna() & gx.DEfdeg.notna()
    r = prm["field_round_deg"]
    cen = np.unique(np.round(gx.loc[ok, ["RAfdeg", "DEfdeg"]].to_numpy(float) / r) * r, axis=0)
    fin = ok & gx["r.fov"].notna()
    d = sep_arcsec(gx.RAJ2000[fin].to_numpy(float), gx.DEJ2000[fin].to_numpy(float),
                   gx.RAfdeg[fin].to_numpy(float), gx.DEfdeg[fin].to_numpy(float)) / 3600.0
    ad = np.abs(d - gx["r.fov"][fin].to_numpy(float))
    frac = float(np.mean(ad <= prm["fov_check_deg"])) if fin.any() else 0.0
    return cen, {"n_fields": int(len(cen)), "n_checked": int(fin.sum()), "frac_consistent": frac,
                 "abs_delta_median_deg": float(np.median(ad)) if fin.any() else None,
                 "abs_delta_q99_deg": float(np.percentile(ad, 99)) if fin.any() else None,
                 "passed": bool(fin.any() and frac >= prm["fov_check_frac"])}


def robust_r_cut(rfov, prm):
    """Gate 1 (M1): R_cut = the smallest of r_cut_snap (0.50, 0.55 deg) that is at least the r_cut_q (99.9th)
    percentile of r.fov minus r_cut_snap_tol; above every snap value, the percentile itself. With the summary."""
    fin = np.asarray(rfov, float)
    fin = fin[np.isfinite(fin)]
    if not len(fin):
        return None, {"n": 0}
    q = float(np.percentile(fin, prm["r_cut_q"]))
    r_cut = next((float(v) for v in sorted(prm["r_cut_snap"]) if q <= v + prm["r_cut_snap_tol"]), q)
    return r_cut, {"n": int(len(fin)), "median": float(np.median(fin)), "q99": float(np.percentile(fin, 99)),
                   "q99_9": q, "max": float(fin.max()), "n_above_r_cut": int((fin > r_cut).sum())}


def coverage(stars, gx, centre, analysis_radius_deg, prm):
    """T-094's matching (nuv.match_and_cover: match, one-to-one flag, T-094's coverage as covered_t094) plus the
    T-096 coverage: within R_cut - max(edge_margin, measured q99 |delta|) of a field centre (fallback without field columns: some GUVcat row j
    within cover_arcmin with r.fov_j + sep_j <= R_cut - edge_margin), and cover_arcmin inside the analysis radius."""
    out = nuv.match_and_cover(stars, gx, centre, analysis_radius_deg, prm)
    out = out.rename(columns={"covered": "covered_t094"})
    rfov = gx["r.fov"].to_numpy(float) if "r.fov" in gx else np.array([])
    r_cut, rsum = robust_r_cut(rfov, prm)
    info = {"r_cut_deg": r_cut, "r_edge_deg": None, "rfov": rsum}
    out["d_field"] = np.nan
    if r_cut is None or not len(out):
        out["covered"] = False
        info["rule"] = "none (no r.fov)"
        return out, info
    cen, chk = fields_of(gx, prm)
    info["fields"] = chk
    # gate 2: the edge margin is at least the measured 99th percentile of |r.fov - separation from the field centre|
    margin = max(float(prm["edge_margin_deg"]), float(chk.get("abs_delta_q99_deg") or 0.0))
    r_edge = r_cut - margin
    info["edge_margin_deg"], info["r_edge_deg"] = margin, r_edge
    xs = nuv._unit(out.ra, out.dec)
    from scipy.spatial import cKDTree
    if cen is not None:
        info["rule"] = "field centres"
        info["field_centres"] = [[round(float(a), 4), round(float(b), 4)] for a, b in cen]
        d, _ = cKDTree(nuv._unit(cen[:, 0], cen[:, 1])).query(xs, k=1)
        d_deg = np.degrees(2 * np.arcsin(np.minimum(1.0, d / 2)))
        out["d_field"] = d_deg
        inside = d_deg <= r_edge
    else:
        info["rule"] = "fallback: r.fov + separation of rows within cover_arcmin"
        g = gx[np.isfinite(rfov)].reset_index(drop=True)
        tree = cKDTree(nuv._unit(g.RAJ2000, g.DEJ2000))
        best = np.full(len(out), np.inf)
        for i, js in enumerate(tree.query_ball_point(xs, nuv._chord(prm["cover_arcmin"] * 60.0))):
            if js:
                s = sep_arcsec(out.ra.iloc[i], out.dec.iloc[i], g.RAJ2000.to_numpy(float)[js],
                               g.DEJ2000.to_numpy(float)[js]) / 3600.0
                best[i] = float(np.min(g["r.fov"].to_numpy(float)[js] + s))
        out["d_field"] = np.where(np.isfinite(best), best, np.nan)
        inside = best <= r_edge
    r_c = sep_arcsec(centre[0], centre[1], out.ra.to_numpy(float), out.dec.to_numpy(float)) / 3600.0
    out["covered"] = inside & (r_c <= analysis_radius_deg - prm["cover_arcmin"] / 60.0)
    return out, info


# ---------------------------------------------------------------------------------------------
# Windows, members and the record

def members(rows, keys_m2, prm):
    out = {}
    for key, m2 in keys_m2.items():
        try:
            out[key] = {"m2": m2, **nuv.member_props(rows, m2 / 2.0, prm["dmsun"])}
        except (ValueError, TypeError, KeyError) as e:
            out[key] = {"m2": m2, **nuv._err(e)}
    return out


def windows(stars, fr):
    """Masks: the giant window, every (kind, key) template window at the window extinction, the known-answer sample."""
    prm, src = fr["params"], fr["source_inputs"]
    mg_obs, col = stars.mg_obs.to_numpy(float), stars.bp_rp.to_numpy(float)
    g = stars.phot_g_mean_mag.to_numpy(float)
    m = {"giant": (np.abs(col - src["bp_rp"]) <= prm["giant_dcolour"]) & (np.abs(mg_obs - src["mg_obs"]) <= prm["giant_dmg"]),
         "ka": (col < prm["ka_bp_rp_max"]) & (g < prm["ka_g_max"]),
         "ka_t094": (col < prm["ka_t094_bp_rp_max"]) & (g < prm["ka_t094_g_max"])}
    ext = fr["extinction"]
    if ext.get("a_g") is not None and ext.get("e_bp_rp") is not None:
        for key, mem in fr["members"].items():
            if "mg" not in mem:
                continue
            for kind in nuv.TEMPLATE_KINDS:
                c0, mg_w, _ = nuv.template_centre(mem, kind, prm)
                m[f"{kind}:{key}"] = ((np.abs(col - (c0 + ext["e_bp_rp"])) <= prm["tmpl_dcolour"])
                                      & (np.abs(mg_obs - (mg_w + ext["a_g"])) <= prm["tmpl_dmg"]))
    return m


def build_record(q, src, prm, today=None):
    """The frozen T-096 record from the query results (README section 2, T-096, 'Freeze')."""
    sid = int(src["source_id"])
    failed = [k for k in ("galex", "gaia", "mamajek", "activity", "act_reference") if q.get(k, {}).get("failed")]
    fr = {"status": f"not frozen (query failed: {', '.join(failed)})" if failed else "frozen",
          "frozen_on": today or time.strftime("%Y-%m-%d"), "rule": "README section 2, T-096",
          "note": "read by every later run instead of querying; changing it needs a new to-do item; "
                  "T-094's nuv_record.json is not changed",
          "endpoints": {"galex": f"{nuv.CFA_VIZIER_ASU} -source={nuv.GALEX_TABLE}", "gaia": "Gaia archive TAP (gaiadr3)",
                        "mamajek": nuv.MAMAJEK_URL},
          "params": dict(prm), "source_inputs": dict(src), "queries": {}, "extinction": {}, "members": {},
          "m2_keys": list(src["m2"])}
    g = q.get("galex", {})
    fr["queries"]["galex"] = g.get("meta", {k: v for k, v in g.items() if k != "df"})
    gx = g.get("df")
    if gx is not None:
        s = sep_arcsec(src["ra"], src["dec"], gx.RAJ2000.to_numpy(float), gx.DEJ2000.to_numpy(float)) \
            if len(gx) else np.array([])
        j = int(np.argmin(s)) if len(s) else None
        fr["source_galex"] = ({**{c: _num(gx.iloc[j][c]) for c in gx.columns if c != "sep_deg"}, "sep_arcsec": float(s[j])}
                              if j is not None and s[j] <= prm["match_arcsec"]
                              else {"status": "no GUVcat row within the match radius"})
    else:
        fr["source_galex"] = {"status": NE}
    ga = q.get("gaia", {})
    fr["queries"]["gaia"] = {k: v for k, v in ga.items() if k != "df"}
    gdf = ga.get("df")
    win = None
    if gdf is not None:
        gdf = gdf.copy()
        gdf["source_id"] = gdf.source_id.astype("int64")
        srow = gdf[gdf.source_id == sid]
        fr["queries"]["gaia"]["n_rows"] = int(len(gdf))
        fr["source_gaia"] = ({c: _num(srow.iloc[0][c]) for c in nuv.GAIA_COLS if c != "source_id"} if len(srow)
                             else {"status": "the source is not in the reply"})
        win = gdf[gdf.source_id != sid].reset_index(drop=True)
        ag = pd.to_numeric(win.ag_gspphot, errors="coerce").to_numpy(float)
        eb = pd.to_numeric(win.ebpminrp_gspphot, errors="coerce").to_numpy(float)
        fr["extinction"] = {"a_g": _num(np.median(ag[np.isfinite(ag)])) if np.isfinite(ag).any() else None,
                            "e_bp_rp": _num(np.median(eb[np.isfinite(eb)])) if np.isfinite(eb).any() else None,
                            "n": int((np.isfinite(ag) & np.isfinite(eb)).sum()), "variant": "window"}
    else:
        fr["source_gaia"] = {"status": NE}
        fr["extinction"] = {"a_g": None, "e_bp_rp": None, "n": 0, "variant": "window"}
    mj = q.get("mamajek", {})
    fr["queries"]["mamajek"] = {"version": mj.get("version"), "version_read": nuv.MAMAJEK_VERSION_READ,
                                **({"status": mj["status"], "error": mj.get("error")} if "status" in mj else {})}
    if mj.get("df") is not None:
        kept, dropped = monotonic_rows(mj["df"], prm)
        fr["mamajek_rows"] = kept.to_dict(orient="records")
        fr["mamajek_dropped"] = dropped.to_dict(orient="records")
        fr["members"] = members(fr["mamajek_rows"], src["m2"], prm)
    else:
        fr["mamajek_rows"], fr["mamajek_dropped"] = [], []
    fr["activity"] = q.get("activity", {"status": NE})
    fr["act_reference"] = q.get("act_reference", {"status": "not queried (no index for the source)"})
    if win is not None and gx is not None:
        win = win[pd.to_numeric(win.parallax, errors="coerce") > 0].reset_index(drop=True)
        win["mg_obs"] = win.phot_g_mean_mag + 5 * np.log10(win.parallax) - 10
        mk = windows(win, fr)
        use = np.zeros(len(win), bool)
        for v in mk.values():
            use |= v
        allm, info = coverage(win, gx, (src["ra"], src["dec"]), fr["queries"]["galex"]["analysis_radius_deg"], prm)
        fr["coverage"] = info
        fr["queries"]["gaia"]["n_shared_matches_window"] = int(np.asarray(allm.shared, bool).sum())
        sel = allm[use].reset_index(drop=True)
        st = sel[KEEP_STAR].copy()
        st["source_id"] = st.source_id.astype(str)
        for c in ("ra", "dec", "d_field"):
            st[c] = st[c].astype(float).round(6)
        for c in ("phot_g_mean_mag", "bp_rp", "parallax", "mg_obs", "mh_gspphot", "nuv", "e_nuv", "sep_match"):
            st[c] = pd.to_numeric(st[c], errors="coerce").astype(float).round(4)
        st = st.astype(object).where(pd.notna(st), None)
        fr["stars"] = {c: st[c].tolist() for c in KEEP_STAR}
        for c in ("covered", "covered_t094", "matched", "shared"):
            fr["stars"][c] = [bool(x) for x in sel[c]]
        fr["stars"]["n_cover"] = [int(x) for x in sel.n_cover]
    else:
        fr["stars"], fr["coverage"] = None, {"rule": "none (no Gaia window or GALEX cone)"}
    return fr


# ---------------------------------------------------------------------------------------------
# Readings (pure function of the frozen record)

def _ranked(stars, flagged=False):
    """NUV - G of covered, non-shared stars (+inf for a non-detection); flagged detections dropped unless flagged."""
    v = []
    for nuv_, g, cov, mat, shr, nafl, nexf in zip(stars.nuv, stars.phot_g_mean_mag, stars.covered, stars.matched,
                                                 stars.shared, stars.nafl, stars.nexf):
        if not cov or shr:
            v.append(None)
        elif not mat:
            v.append(np.inf)
        elif nuv_ is not None and np.isfinite(nuv_) and (flagged or _clean(nafl, nexf)):
            v.append(float(nuv_) - float(g))
        else:
            v.append(None)
    return v


def known_answer(stars, mask, prm, cov_col="covered"):
    """Counts of the known-answer sample (covered under `cov_col`, not shared) and its reading."""
    n = k = 0
    for ok, cov, shr, mat in zip(mask, stars[cov_col], stars.shared, stars.matched):
        if ok and cov and not shr:
            n += 1
            k += int(not mat)
    if n < prm["ka_min_n"]:
        return {"n": n, "n_unmatched": k, "reading": READ_KA[2]}
    lim = max(int(prm["ka_min_allowed"]), int(np.floor(prm["ka_max_frac"] * n)))
    return {"n": n, "n_unmatched": k, "max_unmatched": lim,
            "reading": READ_KA[0] if k <= lim else f"{READ_KA[1]} ({k} of {n} unmatched)"}


def _pct(vals, q):
    a = np.asarray([x for x in vals if x is not None and np.isfinite(x)], float)
    return float(np.percentile(a, q)) if len(a) else None


def distances(src, prm):
    """DM per prediction: central from the parallax, conservative from the parallax minus n_plx_sig sigma."""
    sig = src["sigma_plx"]
    plx = {"central_corrected": src["plx_s"], "central_raw": src["parallax_dr4"],
           "conservative_corrected": src["plx_s"] - prm["n_plx_sig"] * sig,
           "conservative_raw": src["parallax_dr4"] - prm["n_plx_sig"] * sig}
    return {k: (5 * np.log10(100.0 / p) if p > 0 else None) for k, p in plx.items()}


def kind_cell(vals, mask, mem, kind, ext, prm, dms, nuv_obs, e_obs):
    """One template kind for one M2 key: the four predictions (README T-096, (b))."""
    _, mg_w, mg_pair = nuv.template_centre(mem, kind, prm)
    tv = [v for v, ok in zip(vals, mask) if ok and v is not None]
    cell = {"n_templates": len(tv), "n_non_detected": int(sum(not np.isfinite(v) for v in tv)),
            "n_in_window": int(np.sum(mask)), "mg_window": mg_w, "mg_pair": mg_pair, "predictions": {}}
    thr = nuv_obs - prm["k_err"] * e_obs
    for p in PREDICTIONS:
        central = p.startswith("central")
        q = prm["central_q"] if central else prm["tmpl_q"]
        qv = _q(tv, q) if tv else None
        d = {"quantile": q, "template_q": qv, "dm": dms[p], "threshold": thr}
        if len(tv) < prm["min_n"] or qv is None or dms[p] is None:
            d["reading"] = NE
            d["why"] = (f"fewer than {prm['min_n']} templates" if len(tv) < prm["min_n"] else
                        "parallax too uncertain" if dms[p] is None else "the template quantile is a non-detection")
        else:
            g_pair = (mg_w if central else mg_pair) + ext["a_g"] + dms[p] - 2.5 * np.log10(2)
            d.update(g_pair=g_pair, nuv_pair=g_pair + qv, nuv_obs_minus_pair=nuv_obs - (g_pair + qv))
            d["reading"] = nuv.READ_B[0] if g_pair + qv < thr else nuv.READ_B[1]
        cell["predictions"][p] = d
    return cell


def combine_kinds(readings):
    """T-094's rule: excluded if both kinds exclude; not excluded if either evaluable kind does not; else NE."""
    return nuv.READ_B[1] if nuv.READ_B[1] in readings else NE if NE in readings else nuv.READ_B[0]


def summarise(key_readings):
    """README T-096, (b) Summary: over the M2 keys of one prediction ({key: reading})."""
    ev = {k: r for k, r in key_readings.items() if r != NE}
    ne = [k for k in key_readings if k not in ev]
    if not ev:
        return READ_SUMMARY[3]
    notx = [k for k, r in ev.items() if r == nuv.READ_B[1]]
    if notx:
        return f"{READ_SUMMARY[2]} ({', '.join(notx)})"
    if not ne:
        return READ_SUMMARY[0]
    return f"{READ_SUMMARY[1]} ({len(ev)} of {len(key_readings)}; not evaluable: {', '.join(ne)})"


def summary_category(s):
    """0-3 for the four summaries (longest prefix first), None otherwise (coverage, no NUV error)."""
    for i in (1, 0, 2, 3):
        if s.startswith(READ_SUMMARY[i]):
            return i
    return None


def bias_dependence(s_corr, s_raw):
    a, b = summary_category(s_corr), summary_category(s_raw)
    if a is None or b is None:
        return NE
    return READ_BIAS[0] if a == b else READ_BIAS[1]


def hist_percentile(bins, w, q):
    """q-th percentile of a histogram [[bin index, count], ...] with bins [b w, (b + 1) w), linear inside a bin."""
    bins = sorted((int(b), int(c)) for b, c in bins)
    n = sum(c for _, c in bins)
    if not n:
        return None
    target, cum = q / 100.0 * n, 0
    for b, c in bins:
        if c and cum + c >= target:
            return (b + (target - cum) / c) * w
        cum += c
    return (bins[-1][0] + 1) * w


def activity_reading(act, ref, prm):
    if not isinstance(act, dict) or act.get("status") == NE:
        return {"reading": f"{NE} ({(act or {}).get('error', 'activity query')})"[:250]}
    a = act.get("index")
    if a is None:
        return {"reading": READ_ACT[3], **{k: act.get(k) for k in ("uncertainty", "input", "n_rows") if k in act}}
    s = act.get("uncertainty") or 0.0
    out = {"index": a, "uncertainty": act.get("uncertainty"), "input": act.get("input")}
    if isinstance(ref, dict) and ref.get("error") == "reference too large":
        return {**out, "reference_n": ref.get("count"), "reading": READ_ACT[5]}
    if not isinstance(ref, dict) or ref.get("status") == NE:
        return {**out, "reading": f"{NE} ({(ref or {}).get('error', 'reference')})"[:250]}
    if ref.get("count", 0) < prm["act_min_n"] or not ref.get("bins"):
        return {**out, "reference_n": ref.get("count"), "reading": READ_ACT[4]}
    w = prm["act_bin_nm"]
    qs = {k: hist_percentile(ref["bins"], w, v) for k, v in (("q50", 50.0), ("q84", prm["act_q_lo"]),
                                                            ("q97_7", prm["act_q_hi"]))}
    out.update(reference_n=ref["count"], reference_teff=ref.get("teff"), reference_logg=ref.get("logg"), **qs)
    k = prm["act_k"]
    out["reading"] = (READ_ACT[0] if a - k * s > qs["q97_7"] else READ_ACT[1] if a + k * s <= qs["q84"]
                      else READ_ACT[2])
    return out


def combined_reading(a_reading, act_reading):
    if a_reading.startswith(NE):
        return NE
    if a_reading != nuv.READ_A[1]:
        return READ_COMB[3]
    if act_reading == READ_ACT[0]:
        return READ_COMB[0]
    if act_reading == READ_ACT[1]:
        return READ_COMB[1]
    return READ_COMB[2]


def t096_readings(fr):
    """README section 2, T-096: the known-answer check, (a), (b) with four predictions, activity, combined."""
    prm, src = fr["params"], fr["source_inputs"]
    out = {"frozen_on": fr.get("frozen_on"), "mamajek_version": fr.get("queries", {}).get("mamajek", {}).get("version"),
           "mamajek_dropped": [r.get("SpT") for r in fr.get("mamajek_dropped", [])],
           "coverage": {k: v for k, v in (fr.get("coverage") or {}).items() if k != "field_centres"},
           "extinction": fr.get("extinction"),
           "extinction_note": "window variant only; the source variant is dropped (6q item 3); the source's A_G "
                              "(T-094) is larger than the window median, which works toward 'not excluded'"}
    act = activity_reading(fr.get("activity"), fr.get("act_reference"), prm)
    out["activity"] = act
    sg = fr.get("source_galex", {})
    nuv_obs, e_obs = _num(sg.get("NUVmag")), _num(sg.get("e_NUVmag"))
    out["nuv_obs"], out["e_nuv_obs"] = nuv_obs, e_obs
    st = fr.get("stars")
    mj = fr.get("queries", {}).get("mamajek", {})
    if nuv_obs is None or st is None:
        qs = fr.get("queries", {})
        why = next((qs[k]["error"] for k in ("galex", "gaia", "mamajek") if qs.get(k, {}).get("error")),
                   "no source GALEX row" if nuv_obs is None else "no Gaia window or GALEX cone")
        why = str(why)[:200]
        out.update(known_answer={"reading": f"{NE} ({why})"}, a_reading=f"{NE} ({why})", a={}, b={},
                   b_summary={p: f"{NE} ({why})" for p in PREDICTIONS}, bias_dependence={"central": NE, "conservative": NE})
        out["combined"] = combined_reading(out["a_reading"], act["reading"])
        return out
    stars = pd.DataFrame(st)
    for c in ("mg_obs", "bp_rp", "phot_g_mean_mag"):
        stars[c] = stars[c].astype(float)
    mk = windows(stars, fr)
    cov = fr.get("coverage", {})
    ka = known_answer(stars, mk["ka"], prm)
    ka["t094_rule"] = known_answer(stars, mk["ka"], prm, cov_col="covered_t094")
    ka["t094_sample"] = {"t096_coverage": known_answer(stars, mk["ka_t094"], prm),            # descriptive (S1)
                         "t094_coverage": known_answer(stars, mk["ka_t094"], prm, cov_col="covered_t094")}
    fchk = cov.get("fields") or {}
    if fchk.get("passed") is False:
        ka["reading"] = "not evaluable (field centres inconsistent with r.fov)"
    out["known_answer"] = ka
    ok_cov = ka["reading"] == READ_KA[0]
    vals = _ranked(stars)
    # (a) giant alone, with the new coverage
    src_c = nuv_obs - src["g"]
    gv = [v for v, ok in zip(vals, mk["giant"]) if ok and v is not None]
    det = [v for v in gv if np.isfinite(v)]
    a = {"source_nuv_minus_g": src_c, "n": len(gv), "n_non_detected": len(gv) - len(det),
         "n_in_window": int(mk["giant"].sum())}
    used = [ok and v is not None for v, ok in zip(vals, mk["giant"])]
    mh = [m for m, u in zip(stars.mh_gspphot, used) if u and m is not None]
    a["comparison_mh_gspphot"] = {"n": len(mh), "median": _pct(mh, 50), "q16": _pct(mh, 16), "q84": _pct(mh, 84),
                                  "source_gspphot": fr.get("source_gaia", {}).get("mh_gspphot"),
                                  "source_gspspec": src.get("mh_gspspec")}
    fl = [v for v, ok in zip(_ranked(stars, flagged=True), mk["giant"]) if ok and v is not None]
    a["p_with_flagged_detections"] = float(np.mean([v < src_c for v in fl])) if fl else None
    if not ok_cov:
        out["a_reading"] = NE_COVERAGE
    elif len(gv) < prm["min_n"] or not det:
        out["a_reading"] = NE
    else:
        p_red = float(np.mean([v < src_c for v in gv]))
        p_det = float(np.mean([v < src_c for v in det]))
        a.update(p=p_red, p_detections_only=p_det, median=_q(gv, 50), q16=_q(gv, 16), q84=_q(gv, 84))
        out["a_reading"] = (nuv.READ_A[1] if max(p_red, p_det) < prm["p_excess"] else
                            nuv.READ_A[2] if min(p_red, p_det) > prm["p_deficit"] else nuv.READ_A[0])
    out["a"] = a
    # (b) inner pair: per M2 key and template kind, four predictions
    dms = distances(src, prm)
    out["dm"] = dms
    ext = fr.get("extinction", {})
    b, per_pred = {}, {p: {} for p in PREDICTIONS}
    version_ok = mj.get("version") == nuv.MAMAJEK_VERSION_READ
    for key in fr.get("m2_keys") or list(fr["members"]):
        mem = fr["members"].get(key, {})
        cell = {"m2": mem.get("m2"), "m": mem.get("m"), "a_g": ext.get("a_g"), "e_bp_rp": ext.get("e_bp_rp")}
        why = ("no NUV error" if e_obs is None else "Mamajek version changed" if not version_ok
               else "no member properties" if "mg" not in mem
               else "no extinction" if ext.get("a_g") is None or ext.get("e_bp_rp") is None else None)
        if why:
            cell["why"] = why
            for p in PREDICTIONS:
                per_pred[p][key] = NE
            b[key] = cell
            continue
        kinds = {kind: kind_cell(vals, mk[f"{kind}:{key}"], mem, kind, ext, prm, dms, nuv_obs, e_obs)
                 for kind in nuv.TEMPLATE_KINDS}
        cell["templates"] = kinds
        cell["readings"] = {}
        for p in PREDICTIONS:
            r = combine_kinds([kinds[k]["predictions"][p]["reading"] for k in nuv.TEMPLATE_KINDS])
            cell["readings"][p] = per_pred[p][key] = r
        b[key] = cell
    out["b"] = b
    if e_obs is None:                        # registered order (gate 1, M6): no e_NUV first, then coverage
        out["b_summary"] = {p: NE + " (no NUV error)" for p in PREDICTIONS}
    elif not ok_cov:
        out["b_summary"] = {p: NE_COVERAGE for p in PREDICTIONS}
    else:
        out["b_summary"] = {p: summarise(per_pred[p]) for p in PREDICTIONS}
    s = out["b_summary"]
    out["bias_dependence"] = {"central": bias_dependence(s["central_corrected"], s["central_raw"]),
                              "conservative": bias_dependence(s["conservative_corrected"], s["conservative_raw"])}
    out["combined"] = combined_reading(out["a_reading"], act["reading"])
    return out


# ---------------------------------------------------------------------------------------------
# Freeze

def t094_inputs(t094_fr):
    """The source inputs from T-094's frozen record (not recomputed), with GSP-Spec [M/H] for the description;
    None if T-094's record is not frozen."""
    if not isinstance(t094_fr, dict) or t094_fr.get("status") != "frozen" \
            or not isinstance(t094_fr.get("source_inputs"), dict):
        return None
    src = dict(t094_fr["source_inputs"])
    need = ("source_id", "ra", "dec", "g", "bp_rp", "parallax_dr4", "plx_s", "sigma_plx", "mg_obs", "m2")
    if any(src.get(k) is None for k in need):
        return None
    src["mh_gspspec"] = (t094_fr.get("gspspec") or {}).get("mh")
    return src


def nuv2_record(ctx, t094_fr, prm, results_dir):
    """The frozen file if it exists (no query); otherwise every T-096 query once. Returns (readings, record or None).
    A record with a failed query has the status 'not frozen (...)' and the next run queries again. A frozen file that
    cannot be read stops the run (nothing written). Without a frozen T-094 record nothing is queried."""
    f = Path(results_dir) / f"{NUV2_RECORD}.json"
    if f.exists():
        try:
            fr = json.loads(f.read_text(encoding="utf-8"))
            ok = fr.get("status") == "frozen" and isinstance(fr.get("params"), dict) \
                and isinstance(fr.get("source_inputs"), dict)
        except (OSError, ValueError, AttributeError) as e:
            raise SystemExit(f"results/{NUV2_RECORD}.json cannot be read ({e}); nothing written") from None
        if str(fr.get("status", "")).startswith("not frozen"):
            ok = None
        elif not ok:
            raise SystemExit(f"results/{NUV2_RECORD}.json is not a frozen record (restore it from git or from "
                             f"results/dr4/{NUV2_RECORD}.json); nothing written")
        if ok:
            return t096_readings(fr), fr
    src = t094_inputs(t094_fr)
    if src is None:
        return {"status": "not evaluable (no frozen T-094 record)"}, None
    fr = json.loads(json.dumps(build_record(query_all(ctx, src, prm), src, prm), default=nuv._json_default))
    return t096_readings(fr), fr
