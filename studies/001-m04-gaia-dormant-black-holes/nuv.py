"""T-094 (post hoc; README section 2, "Post-hoc NUV test of the inner-pair alternative"): an empirical NUV test of
the main-sequence inner-pair alternative for 5296919570584886016.

The queries (GUVcat_AIS cone at the CfA VizieR mirror, a Gaia DR3 parallax-window cone, the source's Gaia neighbours
and GSP-Spec row, Mamajek's dwarf table) are sent once; their reduced content is frozen in results/nuv_record.json and
every later run recomputes the readings from that file without querying. The readings are a pure function of the
frozen record (t094_readings). Parameters come from run.PARAMS["post_hoc"]["t094"] (passed in, never read here).
"""
import json
import time
from pathlib import Path
from urllib.parse import urlencode

import numpy as np
import pandas as pd

NUV_RECORD = "nuv_record"
CFA_VIZIER_ASU = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
GALEX_TABLE = "II/335/galex_ais"                     # GUVcat_AIS GR6+7 (Bianchi, Shiao & Thilker 2017)
GALEX_REQUIRED = ("RAJ2000", "DEJ2000", "NUVmag", "e_NUVmag", "FUVmag", "e_FUVmag", "Nafl", "Nexf", "Fafl",
                  "NUVexp", "FUVexp")
GALEX_OPTIONAL = ("r.fov", "E(B-V)")                 # descriptive; dropped once if VizieR answers with an error
MAMAJEK_URL = "https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt"
MAMAJEK_VERSION_READ = "Version 2022.04.16"          # read 2026-12-04 (README section 2, T-094)
TEMPLATE_KINDS = ("dwarf", "evolved")                # gate 1 (M1): mean dwarf and near-terminal-age templates
GAIA_COLS = ("source_id", "ra", "dec", "phot_g_mean_mag", "bp_rp", "parallax", "parallax_error", "ruwe",
             "ag_gspphot", "ebpminrp_gspphot", "teff_gspphot", "logg_gspphot", "mh_gspphot")

# Pre-registered values (README section 2, T-094); run.py's PARAMS["post_hoc"]["t094"] carries a copy.
DEFAULTS = {"radius_deg": 1.5, "out_max": 100000, "galex_max_bytes": 20_000_000, "g_max": 17.0,
            "plx_snr_min": 5.0, "ruwe_max": 1.4, "plx_window": [0.75, 1.25], "gaia_max_rows": 50000,
            "match_arcsec": 3.0, "cover_arcmin": 3.0, "cover_min": 5, "neigh_arcsec": 6.0,
            "giant_dcolour": 0.15, "giant_dmg": 1.0, "min_n": 10, "p_excess": 0.05, "p_deficit": 0.95,
            "teff_range": [5000.0, 10000.0], "dmsun": 0.1, "tmpl_dcolour": 0.10, "tmpl_dmg": 0.5,
            "tmpl_q": 97.7, "k_err": 2.0, "n_plx_sig": 2.0, "blend_g": 20.5, "blend_bp_rp": 1.0,
            "evolved_dcolour": 0.15, "evolved_dmg": 0.75}

READ_A = ("consistent with the single-giant locus", "NUV excess relative to the single-giant locus",
          "NUV deficit relative to the single-giant locus")
READ_B = ("excluded at the registered threshold", "not excluded")
READ_B_SUMMARY = ("excluded at every M2 value under every evaluable extinction variant",
                  "not excluded at some M2 value or extinction variant")
READ_C = ("no other Gaia DR3 source within 6 arcsec",
          "Gaia DR3 neighbours within 6 arcsec, none with G < 20.5 that is blue (BP − RP < 1.0) or lacks a colour",
          "a Gaia DR3 neighbour within 6 arcsec with G < 20.5 that is blue (BP − RP < 1.0) or lacks a colour: "
          "the NUV may be blended")
READ_D = ("the source's GALEX row is clean (Nafl = 0, Nexf 0 or 1)", "the source's GALEX row is flagged (values recorded)")
NE = "not evaluable"
SENTINEL = 99.0                                      # NUV - G of a non-detection in quantiles (fainter than all)


# ---------------------------------------------------------------------------------------------
# Parsing (shared with T-089's record in run.py)

class ReplyError(RuntimeError):
    """The reply arrived but its content is not usable (a VizieR error line, no table, missing columns, an unsorted
    truncated reply, a dwarf table without its header): an outcome that is frozen, not a failed query (gate 2)."""

def parse_asu_tsv(text):
    """Rows of a VizieR ASU TSV reply as dicts of strings: '#' lines skipped, then the header line, the unit
    line and the dashes line; the data rows follow the dashes line (none: an empty list). An empty result has
    only the '#Column' lines (no header): their names are returned with no rows. A '#INFO Error=' line raises."""
    for ln in text.splitlines():
        if ln.startswith("#INFO") and "Error=" in ln:
            raise ReplyError("VizieR error: " + ln.split("Error=", 1)[1].strip()[:200])
    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
    if not lines:
        cols = [ln.split("\t")[1].strip() for ln in text.splitlines()
                if ln.startswith("#Column") and len(ln.split("\t")) > 1]
        return cols, []
    names = lines[0].split("\t")
    dash = next((i for i, ln in enumerate(lines) if all(c.strip() and set(c.strip()) <= {"-"} for c in ln.split("\t"))),
                None)
    if dash is None:
        return names, []
    return names, [dict(zip(names, ln.split("\t"))) for ln in lines[dash + 1:]]


def sep_arcsec(ra1, dec1, ra2, dec2):
    """Haversine separation [arcsec] (accurate at arcsec scales); scalars or arrays."""
    r1, d1, r2, d2 = map(np.radians, (ra1, dec1, ra2, dec2))
    h = np.sin((d2 - d1) / 2) ** 2 + np.cos(d1) * np.cos(d2) * np.sin((r2 - r1) / 2) ** 2
    s = np.degrees(2 * np.arcsin(np.sqrt(np.minimum(1.0, h)))) * 3600.0
    return float(s) if np.ndim(s) == 0 else s


def _num(x):
    try:
        v = float(str(x).strip())
    except (ValueError, TypeError):
        return None
    return None if not np.isfinite(v) else v


def parse_mamajek(text):
    """Mamajek's dwarf table -> (version line, DataFrame with SpT, Teff, Bp-Rp, M_G, Msun). The header is the
    first '#SpT' line naming Msun; data rows follow until the next '#SpT' line after them; '...' (and any non-number) is NaN,
    a trailing ':' (uncertain) is dropped."""
    lines = text.splitlines()
    version = next((ln.strip().lstrip("#").strip() for ln in lines if "Version" in ln), None)
    h = next((i for i, ln in enumerate(lines) if ln.startswith("#SpT") and "Msun" in ln.split()), None)
    if h is None:
        raise ReplyError("no '#SpT ... Msun' header in the dwarf table")
    names = lines[h].lstrip("#").split()
    need = ("SpT", "Teff", "Bp-Rp", "M_G", "Msun")
    if any(c not in names for c in need):
        raise ReplyError(f"dwarf table without the columns {[c for c in need if c not in names]}")
    rows = []
    for ln in lines[h + 1:]:
        if ln.startswith("#SpT"):
            if rows:                                   # the repeated header after the rows ends the table
                break
            continue
        if not ln.strip() or ln.startswith("#"):
            continue
        parts = ln.split()
        if len(parts) < len(need):
            continue
        rec = dict(zip(names, parts))
        rows.append({"SpT": rec.get("SpT"), **{c: _num(str(rec.get(c, "")).rstrip(":")) for c in need[1:]}})
    return version, pd.DataFrame(rows, columns=list(need))


# ---------------------------------------------------------------------------------------------
# Queries (once; then frozen)

def _fatal(e):
    return "TooLarge" in type(e).__name__ or "Budget" in type(e).__name__


def _err(e, failed=False):
    """A recorded error; failed=True marks a query failure (network, HTTP, timeout: README T-094, 'Freeze': such a
    record is not frozen); a ReplyError (the content of a reply) is an outcome and is frozen."""
    return {"status": NE, "error": f"{type(e).__name__}: {e}"[:500], **({"failed": True} if failed else {})}


def galex_url(ra, dec, prm, optional=True):
    cols = GALEX_REQUIRED + (GALEX_OPTIONAL if optional else ())
    return CFA_VIZIER_ASU + "?" + urlencode({"-source": GALEX_TABLE, "-c": f"{ra:.7f} {dec:+.7f}",
                                            "-c.rd": f"{prm['radius_deg']:g}", "-sort": "_r",
                                            "-out.max": str(int(prm["out_max"])), "-out": ",".join(cols)})


def gaia_window_where(ra, dec, plx_s, prm):
    lo, hi = (f * plx_s for f in prm["plx_window"])
    return (f"1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.7f}, {dec:.7f}, {prm['radius_deg']:g})) "
            f"AND phot_g_mean_mag < {prm['g_max']:g} AND parallax_over_error > {prm['plx_snr_min']:g} "
            f"AND ruwe < {prm['ruwe_max']:g} AND parallax BETWEEN {lo:.6f} AND {hi:.6f}")


def query_galex(ctx, ra, dec, prm):
    """GUVcat_AIS cone (README T-094, data 1) -> dict with a DataFrame under 'df' (not frozen as is)."""
    text, optional = None, True
    for optional in (True, False):
        p = Path(ctx.http(galex_url(ra, dec, prm, optional), label="T-094 GALEX cone (CfA VizieR)",
                          max_bytes=int(prm["galex_max_bytes"]), note="T-094 GUVcat_AIS cone"))
        text = p.read_text(encoding="utf-8", errors="replace")
        if not any(ln.startswith("#INFO") and "Error=" in ln for ln in text.splitlines()) or not optional:
            break
    names, rows = parse_asu_tsv(text)              # a VizieR error line raises first
    if "#Table" not in text and "#Name" not in text:
        raise ReplyError("no table in the ASU reply: " + text[-300:].replace("\n", " "))
    missing = [c for c in GALEX_REQUIRED if c not in names]
    if missing:
        raise ReplyError(f"ASU reply without the columns {missing}")
    cols = [c for c in GALEX_REQUIRED + GALEX_OPTIONAL if c in names]
    df = pd.DataFrame([{c: _num(r.get(c)) for c in cols} for r in rows], columns=cols)
    df = df[df.RAJ2000.notna() & df.DEJ2000.notna()].reset_index(drop=True)
    df["sep_deg"] = sep_arcsec(ra, dec, df.RAJ2000.to_numpy(float), df.DEJ2000.to_numpy(float)) / 3600.0 \
        if len(df) else np.array([])
    truncated = len(rows) >= int(prm["out_max"])
    meta = {"n_rows": len(rows), "columns": names, "optional_columns": optional, "truncated": truncated,
            "reply_info": [ln[:200] for ln in text.splitlines() if ln.startswith(("#Table", "#Name"))][:4]}
    if truncated:
        s = df.sep_deg.to_numpy()
        if len(s) > 1 and np.any(np.diff(s) < -1e-6):
            raise ReplyError("truncated ASU reply not sorted by distance")
        meta["analysis_radius_deg"] = float(s.max()) if len(s) else 0.0
    else:
        meta["analysis_radius_deg"] = float(prm["radius_deg"])
    return {"meta": meta, "df": df}


def query_all(ctx, src, prm):
    """Every T-094 query once (README section 2, T-094). Failures are recorded; download-limit errors stop."""
    ra, dec, sid = src["ra"], src["dec"], int(src["source_id"])
    plx_s = src["parallax_dr4"] - src["parallax_bias"]
    q = {}
    try:
        q["galex"] = query_galex(ctx, ra, dec, prm)
    except Exception as e:   # noqa: BLE001 (recorded, never fatal except download limits)
        if _fatal(e):
            raise
        q["galex"] = _err(e, failed=not isinstance(e, ReplyError))
    try:
        where = gaia_window_where(ra, dec, plx_s, prm)
        n = ctx.count(f"gaiadr3.gaia_source WHERE {where}")
        if n > int(prm["gaia_max_rows"]):
            q["gaia"] = {"status": NE, "count": int(n), "error": f"window count {n} above {prm['gaia_max_rows']}"}
        else:
            df = ctx.tap(f"SELECT {', '.join(GAIA_COLS)} FROM gaiadr3.gaia_source WHERE ({where}) "
                         f"OR source_id = {sid}", label="T-094 Gaia DR3 window", release="Gaia DR3",
                         max_rows=int(n) + 10, mode="async")
            q["gaia"] = {"count": int(n), "df": df}
    except Exception as e:   # noqa: BLE001
        if _fatal(e):
            raise
        q["gaia"] = _err(e, failed=not isinstance(e, ReplyError))
    try:
        r = prm["neigh_arcsec"] / 3600.0
        nb = ctx.tap(f"SELECT source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, "
                     f"DISTANCE(POINT('ICRS', ra, dec), POINT('ICRS', {ra:.7f}, {dec:.7f})) * 3600 AS sep_arcsec "
                     f"FROM gaiadr3.gaia_source "
                     f"WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.7f}, {dec:.7f}, {r:.8f}))",
                     label="T-094 Gaia DR3 neighbours", release="Gaia DR3", max_rows=50)
        q["neighbours"] = {"rows": [{"source_id": str(int(x.source_id)), "g": _num(x.phot_g_mean_mag),
                                     "bp_rp": _num(x.bp_rp), "parallax": _num(x.parallax),
                                     "sep_arcsec": _num(x.sep_arcsec)} for x in nb.itertuples()]}
    except Exception as e:   # noqa: BLE001
        if _fatal(e):
            raise
        q["neighbours"] = _err(e, failed=not isinstance(e, ReplyError))
    try:
        sp = ctx.tap(f"SELECT teff_gspspec, logg_gspspec, mh_gspspec, flags_gspspec "
                     f"FROM gaiadr3.astrophysical_parameters WHERE source_id = {sid}",
                     label="T-094 GSP-Spec", release="Gaia DR3", max_rows=2)
        q["gspspec"] = ({"teff": _num(sp.teff_gspspec.iloc[0]), "logg": _num(sp.logg_gspspec.iloc[0]),
                         "mh": _num(sp.mh_gspspec.iloc[0]), "flags": None if pd.isna(sp.flags_gspspec.iloc[0])
                         else str(sp.flags_gspspec.iloc[0])} if len(sp) else {"n_rows": 0})
    except Exception as e:   # noqa: BLE001
        if _fatal(e):
            raise
        q["gspspec"] = _err(e, failed=not isinstance(e, ReplyError))
    try:
        p = Path(ctx.http(MAMAJEK_URL, label="T-094 Mamajek dwarf table", max_bytes=1_000_000,
                          note="T-094 mass-M_G relation"))
        version, tab = parse_mamajek(p.read_text(encoding="utf-8", errors="replace"))
        q["mamajek"] = {"version": version, "df": tab}
    except Exception as e:   # noqa: BLE001
        if _fatal(e):
            raise
        q["mamajek"] = _err(e, failed=not isinstance(e, ReplyError))
    return q


# ---------------------------------------------------------------------------------------------
# Building the frozen record (no network)

def _unit(ra, dec):
    r, d = np.radians(np.asarray(ra, float)), np.radians(np.asarray(dec, float))
    return np.column_stack([np.cos(d) * np.cos(r), np.cos(d) * np.sin(r), np.sin(d)])


def _chord(arcsec):
    return 2 * np.sin(np.radians(arcsec / 3600.0) / 2)


def match_and_cover(stars, galex, centre, analysis_radius_deg, prm):
    """Per Gaia star: nearest GUVcat row within match_arcsec, the number of GUVcat rows within cover_arcmin, and
    whether it is covered (>= cover_min rows and at least cover_arcmin inside the analysis radius)."""
    from scipy.spatial import cKDTree
    out = stars.copy()
    n = len(out)
    out["nuv"] = np.nan
    out["e_nuv"] = np.nan
    out["nafl"] = np.nan
    out["nexf"] = np.nan
    out["sep_match"] = np.nan
    out["n_cover"] = 0
    out["shared"] = False
    if n == 0:
        out["matched"] = np.zeros(0, bool)
        out["shared"] = np.zeros(0, bool)
        out["covered"] = np.zeros(0, bool)
        return out
    xs = _unit(out.ra, out.dec)
    if len(galex):
        tree = cKDTree(_unit(galex.RAJ2000, galex.DEJ2000))
        d, i = tree.query(xs, k=1, distance_upper_bound=_chord(prm["match_arcsec"]))
        hit = np.isfinite(d)
        gi = np.where(hit, i, 0)
        for col, gcol in (("nuv", "NUVmag"), ("e_nuv", "e_NUVmag"), ("nafl", "Nafl"), ("nexf", "Nexf")):
            out[col] = np.where(hit, galex[gcol].to_numpy(float)[gi], np.nan)
        out["sep_match"] = np.where(hit, sep_arcsec(out.ra.to_numpy(float), out.dec.to_numpy(float),
                                                    galex.RAJ2000.to_numpy(float)[gi],
                                                    galex.DEJ2000.to_numpy(float)[gi]), np.nan)
        out["matched"] = hit
        ids, cnt = np.unique(i[hit], return_counts=True)        # gate 1 (M4): a GUVcat row matched twice
        out["shared"] = hit & np.isin(i, ids[cnt > 1])
        out["n_cover"] = tree.query_ball_point(xs, _chord(prm["cover_arcmin"] * 60.0), return_length=True)
    else:
        out["matched"] = False
    r_c = sep_arcsec(centre[0], centre[1], out.ra.to_numpy(float), out.dec.to_numpy(float)) / 3600.0
    out["covered"] = (out.n_cover >= prm["cover_min"]) & (r_c <= analysis_radius_deg - prm["cover_arcmin"] / 60.0)
    return out


def _clean(nafl, nexf):
    return nafl is not None and nexf is not None and np.isfinite(nafl) and np.isfinite(nexf) \
        and nafl == 0 and nexf in (0, 1)


def mamajek_relation(tab, prm):
    """Rows used (Teff in range, finite Msun, M_G, Bp-Rp), sorted by Msun with equal masses averaged."""
    t = tab.dropna(subset=["Teff", "Bp-Rp", "M_G", "Msun"])
    t = t[(t.Teff >= prm["teff_range"][0]) & (t.Teff <= prm["teff_range"][1])]
    return t.sort_values(["Msun", "Teff"], kind="mergesort").reset_index(drop=True)


def member_props(rows, m, dmsun):
    """M_G(m), (BP-RP)_0(m) by linear interpolation in Msun; M_G,faint = max M_G of rows within dmsun."""
    g = pd.DataFrame(rows).groupby("Msun", as_index=False)[["M_G", "Bp-Rp"]].mean().sort_values("Msun")
    ms = g.Msun.to_numpy(float)
    if not (ms.min() <= m <= ms.max()):
        raise ValueError(f"member mass {m:.3f} outside the table's {ms.min()}-{ms.max()} Msun")
    mg = float(np.interp(m, ms, g.M_G.to_numpy(float)))
    col = float(np.interp(m, ms, g["Bp-Rp"].to_numpy(float)))
    near = [r["M_G"] for r in rows if abs(r["Msun"] - m) <= dmsun]
    return {"m": m, "mg": mg, "bp_rp0": col, "mg_faint": float(max(near)) if near else mg, "n_rows_near": len(near)}


def windows(stars, fr):
    """Boolean masks of the giant window and of every template window (variant, key) on `stars` (window stars,
    the source excluded), from the frozen record's parameters, source inputs, extinction and members."""
    prm, src = fr["params"], fr["source_inputs"]
    mg_obs = stars.mg_obs.to_numpy(float)
    col = stars.bp_rp.to_numpy(float)
    m = {"giant": (np.abs(col - src["bp_rp"]) <= prm["giant_dcolour"])
         & (np.abs(mg_obs - src["mg_obs"]) <= prm["giant_dmg"])}
    for var, ext in fr["extinction"].items():
        if ext.get("a_g") is None or ext.get("e_bp_rp") is None:
            continue
        for key, mem in fr["members"].items():
            if "mg" not in mem:
                continue
            for kind in TEMPLATE_KINDS:
                c0, mg_w, _ = template_centre(mem, kind, prm)
                m[f"{var}:{kind}:{key}"] = ((np.abs(col - (c0 + ext["e_bp_rp"])) <= prm["tmpl_dcolour"])
                                            & (np.abs(mg_obs - (mg_w + ext["a_g"])) <= prm["tmpl_dmg"]))
    return m


def template_centre(mem, kind, prm):
    """(intrinsic colour, template-window M_G, the pair member's M_G) of a template kind: 'dwarf' = Mamajek's mean
    dwarf (window at M_G(m), pair at M_G,faint); 'evolved' = redder by evolved_dcolour and at M_G,faint -
    evolved_dmg, near the end of the main sequence (window and pair at that M_G). Gate 1 (M1)."""
    if kind == "dwarf":
        return mem["bp_rp0"], mem["mg"], mem["mg_faint"]
    mg_ev = mem["mg_faint"] - prm["evolved_dmg"]
    return mem["bp_rp0"] + prm["evolved_dcolour"], mg_ev, mg_ev


def build_record(q, src, prm, today=None):
    """The frozen record from the query results (README section 2, T-094, 'Freeze')."""
    sid = int(src["source_id"])
    plx_s = src["parallax_dr4"] - src["parallax_bias"]
    src_in = {**src, "plx_s": plx_s, "plx_far_base": min(src["parallax_dr4"], plx_s), "mg_obs": src["g"] + 5 * np.log10(plx_s) - 10,
              "sigma_plx": float(np.hypot(src["parallax_error_dr4"], src["plx_floor_mas"]))}
    failed = [k for k in ("galex", "gaia", "neighbours", "gspspec", "mamajek") if q.get(k, {}).get("failed")]
    fr = {"status": f"not frozen (query failed: {', '.join(failed)})" if failed else "frozen", "frozen_on": today or time.strftime("%Y-%m-%d"), "rule": "README section 2, T-094",
          "note": "read by every later run instead of querying; changing it needs a new to-do item",
          "endpoints": {"galex": f"{CFA_VIZIER_ASU} -source={GALEX_TABLE}", "gaia": "Gaia archive TAP (gaiadr3)",
                        "mamajek": MAMAJEK_URL},
          "params": dict(prm), "source_inputs": src_in, "queries": {}, "extinction": {}, "members": {},
          "m2_keys": list(src["m2"])}
    g = q.get("galex", {})
    fr["queries"]["galex"] = g.get("meta", {k: v for k, v in g.items() if k != "df"})
    gx = g.get("df")
    # the source's GALEX row (nearest within match_arcsec of the DR3 position)
    if gx is not None:
        s = sep_arcsec(src["ra"], src["dec"], gx.RAJ2000.to_numpy(float), gx.DEJ2000.to_numpy(float)) \
            if len(gx) else np.array([])
        j = int(np.argmin(s)) if len(s) else None
        if j is not None and s[j] <= prm["match_arcsec"]:
            row = {c: _num(gx.iloc[j][c]) for c in gx.columns if c != "sep_deg"}
            fr["source_galex"] = {**row, "sep_arcsec": float(s[j])}
        else:
            fr["source_galex"] = {"status": "no GUVcat row within the match radius"}
    else:
        fr["source_galex"] = {"status": NE}
    # Gaia window
    ga = q.get("gaia", {})
    fr["queries"]["gaia"] = {k: v for k, v in ga.items() if k != "df"}
    gdf = ga.get("df")
    if gdf is not None:
        gdf = gdf.copy()
        gdf["source_id"] = gdf.source_id.astype("int64")
        srow = gdf[gdf.source_id == sid]
        fr["queries"]["gaia"]["n_rows"] = int(len(gdf))
        fr["source_gaia"] = ({c: _num(srow.iloc[0][c]) for c in GAIA_COLS if c != "source_id"} if len(srow)
                             else {"status": "the source is not in the reply"})
        win = gdf[gdf.source_id != sid].reset_index(drop=True)
        ag = pd.to_numeric(win.ag_gspphot, errors="coerce").to_numpy(float)
        eb = pd.to_numeric(win.ebpminrp_gspphot, errors="coerce").to_numpy(float)
        fr["extinction"]["window"] = {"a_g": _num(np.median(ag[np.isfinite(ag)])) if np.isfinite(ag).any() else None,
                                      "e_bp_rp": _num(np.median(eb[np.isfinite(eb)])) if np.isfinite(eb).any()
                                      else None, "n": int((np.isfinite(ag) & np.isfinite(eb)).sum())}
        sg = fr["source_gaia"]
        fr["extinction"]["source"] = {"a_g": sg.get("ag_gspphot"), "e_bp_rp": sg.get("ebpminrp_gspphot")}
    else:
        win = None
        fr["source_gaia"] = {"status": NE}
        fr["extinction"] = {"window": {"a_g": None, "e_bp_rp": None, "n": 0}, "source": {"a_g": None, "e_bp_rp": None}}
    # Mamajek members
    mj = q.get("mamajek", {})
    fr["queries"]["mamajek"] = {"version": mj.get("version"), "version_read": MAMAJEK_VERSION_READ,
                                **({"status": mj["status"], "error": mj.get("error")} if "status" in mj else {})}
    if mj.get("df") is not None:
        rel = mamajek_relation(mj["df"], prm)
        fr["mamajek_rows"] = rel.to_dict(orient="records")
        for key in src["m2"]:                     # gate 1 (M5): flame* or dr3_m1* keys, as T-082 stored them
            m2 = src["m2"].get(key)
            try:
                fr["members"][key] = {"m2": m2, **member_props(fr["mamajek_rows"], m2 / 2.0, prm["dmsun"])}
            except (ValueError, TypeError, KeyError) as e:
                fr["members"][key] = {"m2": m2, **_err(e)}
    else:
        fr["mamajek_rows"] = []
    fr["neighbours"] = q.get("neighbours", {"status": NE})
    if isinstance(fr["neighbours"].get("rows"), list):
        fr["neighbours"]["rows"] = [r for r in fr["neighbours"]["rows"] if r["source_id"] != str(sid)]
    fr["gspspec"] = q.get("gspspec", {"status": NE})
    # per-star rows the readings use
    if win is not None and gx is not None:
        win = win[pd.to_numeric(win.parallax, errors="coerce") > 0].reset_index(drop=True)
        win["mg_obs"] = win.phot_g_mean_mag + 5 * np.log10(win.parallax) - 10
        mk = windows(win, fr)
        use = np.zeros(len(win), bool)
        for v in mk.values():
            use |= v
        allm = match_and_cover(win, gx, (src["ra"], src["dec"]),     # all window stars: one-to-one check (M4)
                               fr["queries"]["galex"]["analysis_radius_deg"], prm)
        sel = allm[use].reset_index(drop=True)
        fr["queries"]["gaia"]["n_shared_matches_window"] = int(np.asarray(allm.shared, bool).sum())
        keep = ["source_id", "ra", "dec", "phot_g_mean_mag", "bp_rp", "parallax", "mg_obs", "covered", "matched",
                "shared", "nuv", "e_nuv", "nafl", "nexf", "sep_match", "n_cover"]
        s = sel[keep].copy()
        s["source_id"] = s.source_id.astype(str)
        for c in ("ra", "dec"):
            s[c] = s[c].round(6)
        for c in ("phot_g_mean_mag", "bp_rp", "parallax", "mg_obs", "nuv", "e_nuv", "sep_match"):
            s[c] = s[c].astype(float).round(4)
        s = s.astype(object).where(pd.notna(s), None)
        fr["stars"] = {c: s[c].tolist() for c in keep}
        fr["stars"]["covered"] = [bool(x) for x in sel.covered]
        fr["stars"]["matched"] = [bool(x) for x in sel.matched]
        fr["stars"]["shared"] = [bool(x) for x in sel.shared]
        fr["stars"]["n_cover"] = [int(x) for x in sel.n_cover]
    else:
        fr["stars"] = None
    return fr


# ---------------------------------------------------------------------------------------------
# Readings (pure function of the frozen record)

def _ranked(stars):
    """NUV - G per star for covered stars that are clean or non-detected (the others dropped): +inf for a
    non-detection."""
    v = []
    for nuv, g, cov, mat, shr, nafl, nexf in zip(stars.nuv, stars.phot_g_mean_mag, stars.covered, stars.matched,
                                                stars.shared, stars.nafl, stars.nexf):
        if not cov or shr:                      # not covered, or its GUVcat row also matched another star (M4)
            v.append(None)
        elif not mat:
            v.append(np.inf)
        elif nuv is not None and np.isfinite(nuv) and _clean(nafl, nexf):
            v.append(float(nuv) - float(g))
        else:
            v.append(None)       # flagged match (or a match without NUV): dropped
    return v


def _q(vals, q):
    """Percentile (linear interpolation) with non-detections as +inf (a sentinel fainter than every detection);
    None if the interpolation touches a non-detection."""
    a = np.array([SENTINEL if not np.isfinite(x) else x for x in vals], float)
    finite = a[a < SENTINEL]
    r = float(np.percentile(a, q))
    return None if not len(finite) or r > finite.max() else r


def t094_readings(fr):
    """README section 2, T-094: readings (a)-(e) from the frozen record."""
    prm, src = fr["params"], fr["source_inputs"]
    out = {"frozen_on": fr.get("frozen_on"), "mamajek_version": fr.get("queries", {}).get("mamajek", {}).get("version")}
    sg = fr.get("source_galex", {})
    nuv_obs, e_obs = _num(sg.get("NUVmag")), _num(sg.get("e_NUVmag"))
    # (d) the source's GALEX row
    if nuv_obs is None:
        out["d_reading"] = NE
    else:
        out["d_reading"] = READ_D[0] if _clean(_num(sg.get("Nafl")), _num(sg.get("Nexf"))) else READ_D[1]
    out["d_row"] = {k: sg.get(k) for k in ("NUVmag", "e_NUVmag", "FUVmag", "Nafl", "Nexf", "Fafl", "NUVexp", "FUVexp",
                                           "r.fov", "E(B-V)", "sep_arcsec", "status") if k in sg}
    # (c) blending
    nb = fr.get("neighbours", {})
    if not isinstance(nb.get("rows"), list):
        out["c_reading"] = NE
    else:
        rows = nb["rows"]
        blue = [r for r in rows if r.get("g") is not None and r["g"] < prm["blend_g"]
                and (r.get("bp_rp") is None or r["bp_rp"] < prm["blend_bp_rp"])]
        out["c_reading"] = READ_C[0] if not rows else READ_C[2] if blue else READ_C[1]
        out["c_neighbours"] = rows
    # (e) parameters
    out["e_parameters"] = {"gspspec": fr.get("gspspec"),
                           "gspphot": {k: fr.get("source_gaia", {}).get(k) for k in
                                       ("teff_gspphot", "logg_gspphot", "mh_gspphot", "ag_gspphot",
                                        "ebpminrp_gspphot")}}
    out["extinction"] = fr.get("extinction")
    st = fr.get("stars")
    if nuv_obs is None or st is None:
        qs = fr.get("queries", {})
        why = next((qs[k]["error"] for k in ("galex", "gaia", "mamajek") if qs.get(k, {}).get("error")),
                   "no source GALEX row" if nuv_obs is None else "no Gaia window or GALEX cone")
        why = str(why)[:200]
        out.update(a_reading=f"{NE} ({why})", b_summary=f"{NE} ({why})", b={}, why=why)
        if nuv_obs is None:
            out["d_reading"] = f"{NE} ({why})"
        return out
    stars = pd.DataFrame(st)
    stars["mg_obs"] = stars.mg_obs.astype(float)
    stars["bp_rp"] = stars.bp_rp.astype(float)
    vals = _ranked(stars)
    mk = windows(stars, fr)
    # (a) giant alone
    src_c = nuv_obs - src["g"]
    gv = [v for v, ok in zip(vals, mk["giant"]) if ok and v is not None]
    det = [v for v in gv if np.isfinite(v)]
    a = {"source_nuv_minus_g": src_c, "n": len(gv), "n_non_detected": len(gv) - len(det),
         "n_in_window": int(mk["giant"].sum()), "n_shared_dropped": _n_shared(stars, mk["giant"])}
    if len(gv) < prm["min_n"] or not det:
        out["a_reading"] = NE
    else:
        p_red = float(np.mean([v < src_c for v in gv]))     # non-detections ranked redder than every detection
        p_det = float(np.mean([v < src_c for v in det]))    # non-detections excluded (gate 1, M3)
        a.update(p=p_red, p_detections_only=p_det, median=_q(gv, 50), q16=_q(gv, 16), q84=_q(gv, 84))
        out["a_reading"] = (READ_A[1] if max(p_red, p_det) < prm["p_excess"] else
                            READ_A[2] if min(p_red, p_det) > prm["p_deficit"] else READ_A[0])
    out["a"] = a
    # (b) inner pair, per extinction variant and M2 key; each cell from the dwarf and the evolved templates
    dm = 5 * np.log10(100.0 / src["plx_s"])
    plx_far = src.get("plx_far_base", src["plx_s"]) - prm["n_plx_sig"] * src["sigma_plx"]   # gate 1 (M2)
    dm_far = 5 * np.log10(100.0 / plx_far) if plx_far > 0 else None
    b = {}
    for var in ("window", "source"):
        ext = fr["extinction"].get(var, {})
        for key in fr.get("m2_keys") or list(fr["members"]):
            mem = fr["members"].get(key, {})
            name = f"{var}:{key}"
            cell = {"m2": mem.get("m2"), "m": mem.get("m"), "a_g": ext.get("a_g"), "e_bp_rp": ext.get("e_bp_rp")}
            if e_obs is None or dm_far is None or ext.get("a_g") is None or ext.get("e_bp_rp") is None \
                    or "mg" not in mem:
                cell["reading"] = NE
                cell["why"] = ("no NUV error" if e_obs is None else "parallax too uncertain" if dm_far is None
                               else "no member properties" if "mg" not in mem else "no extinction for this variant")
                b[name] = cell
                continue
            kinds = {kind: _pair_cell(vals, stars, mk[f"{var}:{kind}:{key}"], mem, kind, ext, prm, dm, dm_far,
                                      nuv_obs, e_obs) for kind in TEMPLATE_KINDS}
            cell["templates"] = kinds
            rk = [c["reading"] for c in kinds.values()]
            cell["reading"] = READ_B[1] if READ_B[1] in rk else NE if NE in rk else READ_B[0]
            b[name] = cell
    out["b"] = b
    win_cells = [c for k, c in b.items() if k.startswith("window:")]
    evaluable = [c for c in b.values() if c["reading"] != NE]
    if e_obs is None:
        out["b_summary"] = NE + " (no NUV error)"
    elif not win_cells or any(c["reading"] == NE for c in win_cells):
        out["b_summary"] = NE
    else:
        out["b_summary"] = READ_B_SUMMARY[0] if all(c["reading"] == READ_B[0] for c in evaluable) else READ_B_SUMMARY[1]
    out["nuv_obs"], out["e_nuv_obs"], out["dm"], out["dm_far"] = nuv_obs, e_obs, float(dm), dm_far
    return out


def _n_shared(stars, mask):
    return int(sum(bool(s) and bool(c) for s, c, k in zip(stars.shared, stars.covered, mask) if k))


def _pair_cell(vals, stars, mask, mem, kind, ext, prm, dm, dm_far, nuv_obs, e_obs):
    """One template kind for one (extinction variant, M2) cell: exclusion if the pair, conservative in distance
    (DM_far), in the dwarf member's M_G and in the template percentile, would still outshine the observed NUV."""
    c0, mg_w, mg_pair = template_centre(mem, kind, prm)
    tv = [v for v, ok in zip(vals, mask) if ok and v is not None]
    cell = {"n_templates": len(tv), "n_non_detected": int(sum(not np.isfinite(v) for v in tv)),
            "n_in_window": int(mask.sum()), "n_shared_dropped": _n_shared(stars, mask),
            "bp_rp0": c0, "mg_window": mg_w, "mg_pair": mg_pair, "mg": mem["mg"]}
    qhi = _q(tv, prm["tmpl_q"]) if tv else None
    if len(tv) < prm["min_n"] or qhi is None:
        cell["reading"] = NE
        cell["why"] = (f"fewer than {prm['min_n']} templates" if len(tv) < prm["min_n"]
                       else "the template percentile is a non-detection")
        return cell
    g_faint = mg_pair + ext["a_g"] + dm_far - 2.5 * np.log10(2)
    nuv_faint = g_faint + qhi
    med = _q(tv, 50)
    g_c = mg_w + ext["a_g"] + dm - 2.5 * np.log10(2)
    cell.update(template_q=qhi, template_median=med, g_pair_faint=g_faint, nuv_pair_faint=nuv_faint,
                g_pair=g_c, nuv_pair=None if med is None else g_c + med,
                nuv_obs_minus_pair=None if med is None else nuv_obs - (g_c + med),
                threshold=nuv_obs - prm["k_err"] * e_obs)
    cell["reading"] = READ_B[0] if nuv_faint < nuv_obs - prm["k_err"] * e_obs else READ_B[1]
    return cell


# ---------------------------------------------------------------------------------------------
# Freeze

def nuv_record(ctx, src, prm, results_dir):
    """The frozen file if it exists (no query); otherwise every T-094 query once and the record built from them.
    Returns (readings, record). A record with a failed query has the status 'not frozen (query failed: ...)' and
    the next run queries again (gate 1, S1). A frozen file that cannot be read stops the run (nothing written)."""
    f = Path(results_dir) / f"{NUV_RECORD}.json"
    if f.exists():
        try:
            fr = json.loads(f.read_text(encoding="utf-8"))
            ok = fr.get("status") == "frozen" and isinstance(fr.get("params"), dict) \
                and isinstance(fr.get("source_inputs"), dict)
        except (OSError, ValueError, AttributeError) as e:
            raise SystemExit(f"results/{NUV_RECORD}.json cannot be read ({e}); nothing written") from None
        if str(fr.get("status", "")).startswith("not frozen"):
            ok = None                            # a failed query was recorded: query again (gate 1, S1)
        elif not ok:
            raise SystemExit(f"results/{NUV_RECORD}.json is not a frozen record (restore it from git or from "
                             f"results/dr4/{NUV_RECORD}.json); nothing written")
        if ok:
            return t094_readings(fr), fr
    fr = json.loads(json.dumps(build_record(query_all(ctx, src, prm), src, prm), default=_json_default))
    return t094_readings(fr), fr


def _json_default(x):
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating,)):
        return None if not np.isfinite(x) else float(x)
    if isinstance(x, np.bool_):
        return bool(x)
    raise TypeError(type(x).__name__)
