"""R22-CHK (README 4.14, T-070): descriptive checks of the J_phi/J_tot curve and of the count definition.

Nothing here feeds a T1-T6 label or a reading; run.main_chk writes the outcome to results/r22_chk.json only.
All quantities and rules follow README 4.14; function names say which part they implement.
"""
import numpy as np

import data012 as D
import kin012 as K

# README 4.14, frame test: z_sun values tried for the Galactocentric conventions (kpc), the tie margin (deg),
# and the convention order used to break ties.
ZSUN_KPC = (0.0, 0.0208)
TIE_DEG = 0.01
CONVENTIONS = ("H", "G-", "G+")
# README 4.14, Part A: the two quoted points (bin, R22 value) and the variants.
POINT_A = ("extra", 0.25)          # [-1.6, -1.4), R22 Section IV: 0.25 at -1.5
POINT_B = (-0.8, 0.9)              # T3 bin centred on -0.8, R22 Section IV: "~0.9" at -0.8
VARIANTS = ("V0", "V1", "V2", "V3", "V4", "V5", "V6", "V7", "V8", "V9")
LABEL_CANDIDATES = ("V1", "V2", "V3", "V4", "V5", "V6", "V8", "V9")   # V0 is the baseline; V7 reported only
FRAME_VARIANTS = ("V5", "V6", "V9")
# README 4.14, Part B
SUBSET_STATEMENTS = ("abstract", "s3_lt_m1p5")          # the two ~18,000 statements that can support
CONSISTENCY_STATEMENTS = ("s3_lt_m2", "s3_lt_m1")       # ">4,000" and "almost 100,000"
WHOLE_SAMPLE_STATEMENTS = ("f4_lt_m2", "f4_lt_m1p5", "f4_lt_m1", "s4_lt_m1p5", "s4_lt_m1")
FRAME_SAMPLES = ("S2", "S3", "S4", "S5")


# ---------------------------------------------------------------------------------------------
# geometry

def unit_lb(l_deg, b_deg):
    l, b = np.radians(np.asarray(l_deg, float)), np.radians(np.asarray(b_deg, float))
    return np.column_stack([np.cos(b) * np.cos(l), np.cos(b) * np.sin(l), np.sin(b)])


def unit(v):
    v = np.asarray(v, float)
    n = np.linalg.norm(v, axis=1, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        return v / n


def angle_deg(u, v):
    """Angle between unit vectors: arccos of the dot product clipped to [-1, 1] (README 4.14)."""
    return np.degrees(np.arccos(np.clip(np.sum(u * v, axis=1), -1.0, 1.0)))


def tilt(v, R0, z_sun):
    """The rotation about y that maps the Sun-Centre vector (R0, 0, -z_sun) onto (sqrt(R0^2 + z_sun^2), 0, 0):
    v_h = R_y(-theta) v with tan(theta) = z_sun / R0; the identity for z_sun = 0."""
    if z_sun == 0:
        return v
    th = np.arctan2(z_sun, R0)
    c, s = np.cos(-th), np.sin(-th)
    x, y, z = v[:, 0], v[:, 1], v[:, 2]
    return np.column_stack([c * x + s * z, y, -s * x + c * z])


def helio_vectors(x, y, z, form):
    """Heliocentric Galactic vectors (+x towards l = 0, +y towards l = 90 deg, +z towards b = 90 deg) of the
    file positions under one form (README 4.14)."""
    x, y, z = (np.asarray(a, float) for a in (x, y, z))
    conv, R0, zs = form["conv"], form["R0"], form["z_sun"]
    if conv == "H":
        s = form["s"]
        v = np.column_stack([s * x, s * y, z])
    elif conv == "G-":
        v = tilt(np.column_stack([x + R0, y, z - zs]), R0, zs)
    elif conv == "G+":
        v = tilt(np.column_stack([R0 - x, -y, z - zs]), R0, zs)
    else:
        raise ValueError(conv)
    if form["mirror"]:
        v = v * np.array([1.0, -1.0, 1.0])
    return v


def galcen_radii(x, y, z, form):
    """(3D r, cylindrical R) about the Centre in the chosen form: the file's own radius for G-/G+, and
    (x - s R0, y, z) for H (README 4.14)."""
    x, y, z = (np.asarray(a, float) for a in (x, y, z))
    if form["conv"] == "H":
        x = x - form["s"] * form["R0"]
    return np.sqrt(x * x + y * y + z * z), np.sqrt(x * x + y * y)


def _forms(R0_fixed, r0_grid):
    forms = []
    for s in (1, -1):
        for m in (False, True):
            forms.append({"conv": "H", "s": s, "mirror": m, "R0": R0_fixed, "z_sun": 0.0, "r0_free": False})
    for conv in ("G-", "G+"):
        for zs in ZSUN_KPC:
            for m in (False, True):
                forms.append({"conv": conv, "mirror": m, "R0": R0_fixed, "z_sun": zs, "r0_free": False})
                forms.append({"conv": conv, "mirror": m, "R0": None, "z_sun": zs, "r0_free": True,
                              "r0_grid": list(r0_grid)})
    return forms


def _tie_key(f):
    """README 4.14 tie order: fixed R0, z_sun = 0, smaller free R0, H/G-/G+, unmirrored, and (clarified
    2026-11-29) H's sign s = +1 before -1."""
    return (f["r0_free"], f["z_sun"] != 0.0, f["R0"] if f["r0_free"] else 0.0,
            CONVENTIONS.index(f["conv"]), f["mirror"], 0 if f.get("s", 1) == 1 else 1)


def frame_test(x, y, z, l_deg, b_deg, R0_fixed, r0_grid, tol_deg):
    """README 4.14 frame test. Returns a record with every form's median angle, the per-convention medians
    (minimum over forms), the accepted convention (or None) and the chosen form."""
    u = unit_lb(l_deg, b_deg)
    ok = np.all(np.isfinite(u), axis=1) & np.isfinite(x) & np.isfinite(y) & np.isfinite(z)
    x, y, z, u = np.asarray(x, float)[ok], np.asarray(y, float)[ok], np.asarray(z, float)[ok], u[ok]
    if not ok.any():
        return {"n_stars": 0, "forms": [], "convention_median_deg": {c: None for c in CONVENTIONS},
                "accepted": None, "label": "unclear", "chosen_form": None,
                "reason": "no joined star with finite positions and direction"}
    out = []
    for f in _forms(R0_fixed, r0_grid):
        if f["r0_free"]:
            best = None
            for r0 in r0_grid:
                g = dict(f, R0=float(r0))
                med = float(np.median(angle_deg(unit(helio_vectors(x, y, z, g)), u)))
                if best is None or med < best[0] - 1e-12:
                    best = (med, float(r0))
            f = dict(f, R0=best[1], median_deg=best[0])
        else:
            f = dict(f, median_deg=float(np.median(angle_deg(unit(helio_vectors(x, y, z, f)), u))))
        f.pop("r0_grid", None)
        out.append(f)
    conv_med = {c: min(f["median_deg"] for f in out if f["conv"] == c) for c in CONVENTIONS}
    below = [c for c in CONVENTIONS if conv_med[c] < tol_deg]
    accepted = below[0] if len(below) == 1 else None
    chosen = None
    if accepted is not None:
        cand = [f for f in out if f["conv"] == accepted]
        best = min(f["median_deg"] for f in cand)
        chosen = sorted([f for f in cand if f["median_deg"] <= best + TIE_DEG], key=_tie_key)[0]
    return {"n_stars": int(ok.sum()), "forms": out, "convention_median_deg": conv_med,
            "accepted": accepted, "label": accepted if accepted else "unclear", "chosen_form": chosen}


# ---------------------------------------------------------------------------------------------
# Part A: the curve

def bins(centers, width, extra):
    """[(key, lo, hi, j)]: T3's bins (key = centre, j = T3's bin index, membership by K.bin_index so the
    edges are T3's) and the extra bin (key 'extra', j = None, lo <= [M/H] < hi)."""
    out = [(float(c), float(c) - width / 2, float(c) + width / 2, i) for i, c in enumerate(centers)]
    return out + [("extra", float(extra[0]), float(extra[1]), None)]


def in_bin(mh, lo, hi):
    """The registered half-open bin lo <= [M/H] < hi."""
    return (mh >= lo) & (mh < hi)


def pixel_average(f, rapo, edges, n_min):
    """README 4.14 V2: mean in each R_apo pixel, unweighted average over pixels with >= n_min stars;
    None if no pixel qualifies."""
    means = []
    for a, b in zip(edges[:-1], edges[1:]):
        m = (rapo >= a) & (rapo < b)
        if int(m.sum()) >= n_min:
            means.append(float(np.mean(f[m])))
    return float(np.mean(means)) if means else None


def _stat(kind, f, rapo, edges, n_min):
    if f.size == 0:
        return None
    if kind == "mean":
        return float(np.mean(f))
    if kind == "median":
        return float(np.median(f))
    if kind == "pixel":
        return pixel_average(f, rapo, edges, n_min)
    raise ValueError(kind)


def variant_values(mh, f, rapo, sample, kind, bin_list, edges, n_min, rng, n_boot, centers, width):
    """Per bin: value, n and a bootstrap SE over resamples of the sample's stars (README 4.14)."""
    mh_s, f_s, r_s = mh[sample], f[sample], rapo[sample]
    n_total = int(sample.sum())
    jt3 = K.bin_index(mh_s, centers, width)
    res = {}
    for key, lo, hi, j in bin_list:
        m = (jt3 == j) if j is not None else in_bin(mh_s, lo, hi)
        fb, rb = f_s[m], r_s[m]
        val = _stat(kind, fb, rb, edges, n_min)
        boots = []
        for _ in range(n_boot):
            idx = K.boot_subset(rng, n_total, fb.size)
            v = _stat(kind, fb[idx], rb[idx], edges, n_min) if idx.size else None
            if v is not None:
                boots.append(v)
        se = float(np.std(boots, ddof=1)) if len(boots) > 1 else None
        res[str(key)] = {"value": val, "n": int(fb.size), "se": se, "lo": lo, "hi": hi}
    return res


def _finite(v):
    return v is not None and np.isfinite(v)


def point_values(table):
    """(value at point A, value at point B) of one variant's table."""
    return table[str(POINT_A[0])]["value"], table[str(float(POINT_B[0]))]["value"]


def curve_label(values, tol):
    """README 4.14 Part A labels. values: {variant: (value at A, value at B) or None if not computable}."""
    targets = (POINT_A[1], POINT_B[1])

    def match(v, t):
        return _finite(v) and abs(v - t) <= tol

    def pts(name):
        v = values.get(name)
        return (None, None) if v is None else v

    v0 = pts("V0")
    m0 = [match(v0[i], targets[i]) for i in (0, 1)]
    dist = {}
    for name in values:
        v = pts(name)
        dist[name] = [abs(v[i] - targets[i]) if _finite(v[i]) else None for i in (0, 1)]
    if all(m0):
        return {"label": "no gap at the quoted points", "variants": [], "distances": dist}
    full = [n for n in LABEL_CANDIDATES if all(match(pts(n)[i], targets[i]) for i in (0, 1))]
    if full:
        return {"label": "matched by", "variants": full, "distances": dist}
    s0 = sum(dist["V0"]) if all(d is not None for d in dist["V0"]) else None
    partly = []
    for n in LABEL_CANDIDATES:
        v = pts(n)
        route_i = any(match(v[i], targets[i]) and not m0[i] for i in (0, 1))
        route_ii = False
        if s0 is not None and s0 > 0 and all(d is not None for d in dist[n]):
            route_ii = sum(dist[n]) <= 0.5 * s0
        if route_i or route_ii:
            partly.append(n)
    if partly:
        return {"label": "partly matched by", "variants": partly, "distances": dist}
    return {"label": "not matched", "variants": [], "distances": dist}


# ---------------------------------------------------------------------------------------------
# Part B: the counts

def counts(mh):
    c = D.t1_counts(mh)
    return {k: c[k] for k in ("lt_m2", "lt_m1p5", "m2p7_to_m1p5", "lt_m1")}


def scaled_counts(c0, c_sub, c_all):
    """The referee's estimator N_S0 x N_sub / N_S1 per threshold (None where N_S1 = 0)."""
    return {k: (c0[k] * c_sub[k] / c_all[k] if c_all[k] else None) for k in c0}


def agrees_secondary(x, kind, value):
    if kind == "approx":
        return 0.90 * value <= x <= 1.10 * value
    return D.agrees(x, kind, value)


def statement_labels(sample_counts):
    """{statement id: {sample: {"n", "primary", "secondary"}}} for every R22 statement (README 4.14)."""
    out = {}
    for sid, src, key, kind, value, _ in D.R22_STATEMENTS:
        row = {"source": src, "kind": kind, "r22": value, "count_key": key, "samples": {}}
        for name, c in sample_counts.items():
            if c is None or c.get(key) is None:
                row["samples"][name] = {"n": None, "primary": "not computable", "secondary": "not computable"}
                continue
            n = c[key]
            row["samples"][name] = {"n": n,
                                    "primary": "agrees" if D.agrees(n, kind, value) else "disagrees",
                                    "secondary": "agrees" if agrees_secondary(n, kind, value) else "disagrees"}
            if name == "S0" and sid in CONSISTENCY_STATEMENTS:
                row["samples"][name]["predetermined"] = True
        out[sid] = row
    return out


def subset_label(labels):
    """README 4.14 subset label from primary labels of S0 and S7 (S7r, S7R) only."""
    def ag(sid, s):
        return labels[sid]["samples"].get(s, {}).get("primary") == "agrees"

    support = {sid: [f for f in ("S7r", "S7R") if ag(sid, f) and not ag(sid, "S0")] for sid in SUBSET_STATEMENTS}
    full = [f for f in ("S7r", "S7R")
            if all(f in support[sid] for sid in SUBSET_STATEMENTS) and ag("s3_lt_m2", f)]
    if full:
        lab = "R_GC < 4 kpc subset supported"
    elif any(support[sid] for sid in SUBSET_STATEMENTS):
        lab = "partly supported"
    else:
        lab = "not supported"
    whole = {sid: [s for s in ("S0", "S7r", "S7R") if ag(sid, s)] for sid in WHOLE_SAMPLE_STATEMENTS}
    return {"label": lab, "supporting": support, "supported_forms": full, "whole_sample_agreeing": whole}


def s7_masks(l_deg, b_deg, plx, plx_zp, R0, rgc):
    """README 4.14 S7: parallax-based R_GC < rgc (3D, cylindrical); d = 1/(plx + zp), the Sun at (-R0, 0, 0)
    in the plane, no tilt. Stars with plx + zp <= 0 or no parallax count as outside."""
    plx = np.asarray(plx, float)
    pc = plx + plx_zp
    has = np.isfinite(pc)
    pos = has & (pc > 0)
    d = np.where(pos, 1.0 / np.where(pos, pc, 1.0), np.nan)
    u = unit_lb(l_deg, b_deg)
    xg = d * u[:, 0] - R0
    yg, zg = d * u[:, 1], d * u[:, 2]
    r3 = np.sqrt(xg * xg + yg * yg + zg * zg)
    rc = np.sqrt(xg * xg + yg * yg)
    return (pos & (r3 < rgc)), (pos & (rc < rgc)), ~has, has & ~pos
