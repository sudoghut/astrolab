"""Figures for Z11 section 3.3 (amendment 5, S3): the aberration loop from Bradley's own readings.

Reads studies/014-z11-sky-geometry-and-time/results/aberration_loop.json and bradley_table.json (run the
study first) and writes z11/3-3a-kew-fold.svg, z11/3-3b-one-law.svg and z11/3-3c-kappa-per-star.svg.
The common fit is recomputed from the saved table with the study's own code and must agree with the
saved kappa. Design language: design/031 (figstyle.py). Every plotted number comes from the saved results.
"""
from __future__ import annotations

import importlib.util
import json
import math
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import figstyle as S  # noqa: E402

OUT = HERE / "z11"
STUDY = ROOT / "studies" / "014-z11-sky-geometry-and-time"
RES_DIR = Path(os.environ.get("Z11_S3_RESULTS", STUDY / "results"))


def s3_module():
    spec = importlib.util.spec_from_file_location("z11_s3_fig", STUDY / "s3_bradley.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load():
    r = json.loads((RES_DIR / "aberration_loop.json").read_text(encoding="utf-8"))
    t = json.loads((RES_DIR / "bradley_table.json").read_text(encoding="utf-8"))
    rows = [dict(zip(t["columns"], v)) for v in t["rows"]]
    return r, rows


def refit(r, rows):
    """The common fit from the saved table, by the study's code; returns the module, data and fit."""
    mod = s3_module()
    names = {mod.star_name(s): s for s in range(mod.KEW_STAR + 1)}
    rr = [{"star": names[d["star"]], "site": d["site"], "date": d["date"], "y_south": d["y_south_arcsec"],
           "t_obs": d["t_obs_d_from_1737"], "pair": (d["division"], d["seconds"])} for d in rows]
    D = mod.Data(rr, r["star_ids"], phi=r["phi_deg"])
    sm = json.loads((RES_DIR / "sun_motion.json").read_text(encoding="utf-8"))
    res = mod.fit_procedure(D, sm["interval"]["P_d"], r["with_I"])
    assert abs(res["kappa"] - r["kappa"]) < 1e-3, (res["kappa"], r["kappa"])
    return mod, D, res


def fig_kew_fold(rows) -> str:
    """Kew, gamma Draconis, 1726-27: the reading as printed (unsigned) and the offset with its side restored."""
    kew = [d for d in rows if d["star"] == "Kew gamma Dra" and d["y_south_arcsec"] is not None]
    t = np.array([d["t_obs_d_from_1737"] for d in kew])
    printed = np.array([float(d["division"]) * 0.992226 for d in kew])
    signed = np.array([d["y_south_arcsec"] for d in kew])
    t0 = t.min()
    H = 470
    L, R, T, B = 84, 690, 92, 370
    xlo, xhi = 0.0, 640.0
    ylo, yhi = -25.0, 25.0
    X = lambda d: L + (R - L) * (d - xlo) / (xhi - xlo)
    Y = lambda y: B - (B - T) * (y - ylo) / (yhi - ylo)
    b = [S.bilabel(L, 30, "Kew, gamma Draconis, 1726-1727: the reading folds where the star crosses its dot",
                   "Kew，γ Draconis，1726–1727：星越过它的点时，读数折回")]
    for y in (-20, -10, 0, 10, 20):
        b.append(S.line(L, Y(y), R, Y(y), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(y) + 4, f"{y:+d}″" if y else "0", "nt", "end"))
    import datetime as dt
    base = dt.date(1737, 1, 1)
    ticks = [("1726 Jan", dt.date(1726, 1, 1)), ("Apr", dt.date(1726, 4, 1)), ("Jul", dt.date(1726, 7, 1)),
             ("Oct", dt.date(1726, 10, 1)), ("1727 Jan", dt.date(1727, 1, 1)), ("Apr", dt.date(1727, 4, 1)),
             ("Jul", dt.date(1727, 7, 1)), ("Oct", dt.date(1727, 10, 1))]
    for lab, d in ticks:
        x = (d - base).days - t0
        b.append(S.line(X(x), B, X(x), B + 4, S.GUIDE_2, w=1.0) + S.text(X(x), B + 18, lab, "nt", "middle"))
    for a, p in zip(t - t0, printed):
        b.append(S.circle(X(a), Y(p), 2.6, fill=S.INK_2, extra=' opacity="0.7"'))
    for a, s in zip(t - t0, signed):
        b.append(S.circle(X(a), Y(s), 3.0, fill=S.ACCENT))
    b.append(S.circle(L + 8, 66 + 16, 2.6, fill=S.INK_2) + S.text(L + 18, 70 + 16, "as printed (the distance from the dot, no sign)", "nt"))
    b.append(S.circle(L + 340, 66 + 16, 3.0, fill=S.ACCENT) + S.text(L + 350, 70 + 16, "with the side restored, south +", "nt"))
    b.append(S.text(24, H - 52, "The side is read from the signs of Busch's last two columns; his model's values never enter the offsets.", "nt"))
    b.append(S.text(24, H - 34, "星在点的哪一侧，由 Busch 最后两列的符号读出；他的模型的数值不进入偏移量。", "zh"))
    b.append(S.text(24, H - 16, "Molyneux's instrument, 1 division = 0.992226″; Busch 1838, Table V, pp. 88-89.", "nt"))
    return S.doc(H, "\n".join(b), title="Kew readings of gamma Draconis, as printed and with their side restored",
                 desc="Bradley's readings of gamma Draconis at Kew in 1726 and 1727. As printed, the reading is the "
                      "unsigned distance from the instrument's dot and folds back at zero in June 1726; with the side "
                      "restored it is one smooth yearly swing of about 40 arcseconds.")


def fig_one_law(r, mod, D, res) -> str:
    """Seven small panels: each star's yearly displacement through the year, and the one common law."""
    f = res["fit"]
    q, beta, nm = f["q"], f["beta"], f["names"]
    X_, _ = mod.design(D, q[0], q[1], q[2], q[3], r["with_I"])
    loop = X_[:, nm["A"]] * beta[nm["A"]] + X_[:, nm["B"]] * beta[nm["B"]]
    data = D.y - (X_ @ beta - loop)
    # northward displacement, as the law is written (the reading grows southward)
    data, loop = -data, -loop
    P = q[2]
    ph = np.mod(D.t, P)
    H = 640
    cols, rows_ = 4, 2
    pw, phh = 140, 180
    gx, gy = 26, 84
    x00, y00 = 52, 112
    b = [S.bilabel(24, 30, "One law for every star: the yearly displacement of each star through the year",
                   "每颗星同一条规律：一年中每颗星的周年位移")]
    order = sorted(range(D.ns), key=lambda k: mod.dms(*mod.STARS_P6[D.stars[k]][1]))
    for i, k in enumerate(order):
        cx = x00 + (i % cols) * (pw + gx)
        cy = y00 + (i // cols) * (phh + gy)
        Xp = lambda d: cx + pw * d / P
        Yp = lambda y: cy + phh / 2 - (phh / 2) * y / 24.0
        b.append(f'<rect x="{S.f(cx)}" y="{S.f(cy)}" width="{pw}" height="{phh}" fill="none" stroke="{S.GUIDE}" stroke-width="1"/>')
        b.append(S.line(cx, Yp(0), cx + pw, Yp(0), S.GUIDE, w=S.W_GUIDE))
        for yv in (-20, 20):
            b.append(S.line(cx, Yp(yv), cx + pw, Yp(yv), S.GUIDE, w=S.W_GUIDE, dash=S.DASH_GUIDE))
        m = D.s == k
        for a, y in zip(ph[m], data[m]):
            b.append(S.circle(Xp(a), Yp(y), 1.6, fill=S.INK, extra=' opacity="0.75"'))
        tt = np.linspace(0, P, 120)
        e = D.e[k]
        n = mod.pole_vec(q[0], q[1])
        a_, b_ = mod.plane_basis(n)
        th = 2 * np.pi * tt / P
        A, B = beta[nm["A"]], beta[nm["B"]]
        curve = A * (np.cos(th) * (e @ a_) + np.sin(th) * (e @ b_)) + B * (np.cos(th) * (e @ b_) - np.sin(th) * (e @ a_))
        pts = " ".join(f"{S.f(Xp(a))},{S.f(Yp(c))}" for a, c in zip(tt, curve))
        b.append(f'<polyline points="{pts}" fill="none" stroke="{S.ACCENT}" stroke-width="{S.W_EMPH}"/>')
        name = mod.star_name(D.stars[k])
        ra = mod.dms(*mod.STARS_P6[D.stars[k]][1])
        b.append(S.text(cx, cy - 24, name, "lb"))
        b.append(S.text(cx, cy - 8, f"R.A. {ra:.0f}°, {int(m.sum())} readings", "nt"))
        if i % cols == 0:
            for yv in (-20, 0, 20):
                b.append(S.text(cx - 6, Yp(yv) + 4, f"{yv:+d}″" if yv else "0", "nt", "end"))
        b.append(S.text(cx, cy + phh + 16, "Jan", "nt") + S.text(cx + pw, cy + phh + 16, "Dec", "nt", "end"))
    # legend in the eighth cell
    cx = x00 + 3 * (pw + gx)
    cy = y00 + (pw + gy)
    lx, ly = cx + 4, y00 + phh + gy + 4
    b.append(S.circle(lx + 4, ly, 2, fill=S.INK) + S.text(lx + 14, ly + 4, "Bradley's readings,", "nt"))
    b.append(S.text(lx + 14, ly + 20, "slow terms removed", "nt"))
    b.append(S.text(lx + 14, ly + 36, "布拉德雷的读数，", "zh"))
    b.append(S.text(lx + 14, ly + 52, "去掉缓慢项", "zh"))
    b.append(S.line(lx, ly + 78, lx + 10, ly + 78, S.ACCENT, w=S.W_EMPH) + S.text(lx + 14, ly + 82, "κ ê·u(t), one κ,", "nt"))
    b.append(S.text(lx + 14, ly + 98, "one plane, one year", "nt"))
    b.append(S.text(lx + 14, ly + 114, "同一个 κ、平面与年", "zh"))
    b.append(S.text(lx, ly + 146, f"κ = {r['kappa']:.2f}″ ± {r['sigma_kappa']:.2f}″", "lb"))
    b.append(S.text(lx, ly + 164, f"year {r['P_Y']:.2f} ± {r['sigma_P_Y']:.2f} d", "nt"))
    b.append(S.text(24, H - 34, f"Northward displacement; Wanstead 1727-1747, {r['n']} readings, rms {math.sqrt(1 / np.mean(res['w'])):.2f}″. "
                                "Stars ordered by right ascension.", "nt"))
    b.append(S.text(24, H - 16, f"向北的位移；Wanstead 1727–1747 年，{r['n']} 个读数。星按赤经排列。", "zh"))
    return S.doc(H, "\n".join(b), title="One yearly law fits every star in Bradley's Wanstead readings",
                 desc="Seven panels, one per star within 3 degrees of the zenith, ordered by right ascension. Each shows "
                      "the star's northward displacement through the year after its slow terms are removed, and the "
                      "single common law kappa e.u(t), whose amplitude and phase change from star to star only through "
                      "the star's direction.")


def fig_kappas(r) -> str:
    """kappa per star with 5 sigma, the common kappa, the interval, Kew, and comparisons."""
    ks = r["per_star"]
    H = 460
    L, R = 170, 690
    lo, hi = 14.0, 26.0
    X = lambda v: L + (R - L) * (v - lo) / (hi - lo)
    T = 78
    dy = 30
    b = [S.bilabel(24, 30, "Each star's own kappa, 5 sigma each side, against the stated interval",
                   "每颗星自己的 κ（两侧各 5σ），与陈述的区间对照")]
    n = len(ks) + 1
    B = T + dy * n + 10
    st = r["statement"]
    b.append(f'<rect x="{S.f(X(st["kappa_lo"]))}" y="{T - 14}" width="{S.f(X(st["kappa_hi"]) - X(st["kappa_lo"]))}" '
             f'height="{B - T + 10}" fill="{S.ACCENT}" opacity="0.10"/>')
    for v in range(14, 27, 2):
        b.append(S.line(X(v), T - 14, X(v), B, S.GUIDE, w=S.W_GUIDE) + S.text(X(v), B + 18, f"{v}″", "nt", "middle"))
    b.append(S.line(X(r["kappa"]), T - 14, X(r["kappa"]), B, S.ACCENT, w=S.W_LINE))
    for i, x in enumerate(ks):
        y = T + dy * i
        b.append(S.text(L - 12, y + 4, f"{x['name']} ({x['n']})", "nt", "end"))
        b.append(S.line(X(x["kappa"] - 5 * x["sigma"]), y, X(x["kappa"] + 5 * x["sigma"]), y, S.INK, w=S.W_LINE))
        b.append(S.circle(X(x["kappa"]), y, 3.4, fill=S.INK))
    k = r["kew"]
    y = T + dy * len(ks)
    b.append(S.text(L - 12, y + 4, f"Kew gamma Dra ({k['n']})", "nt", "end"))
    b.append(S.line(X(k["kappa"] - 5 * k["sigma"]), y, X(k["kappa"] + 5 * k["sigma"]), y, S.INK_2, w=S.W_LINE, dash=S.DASH_ALT))
    b.append(S.circle(X(k["kappa"]), y, 3.4, stroke=S.INK, w=1.4))
    c = r["comparison"]
    yc = B + 46
    b.append(S.text(24, yc, "comparisons, not inputs · 对照，不是输入", "nt"))
    for v, lab, anc, dx in ((c["busch_combined"], f"Busch 1838, {c['busch_combined']}″", "end", -4),
                            (c["iau_1976_kappa"], f"IAU 1976, {c['iau_1976_kappa']}″", "start", 4)):
        b.append(S.line(X(v), yc - 12, X(v), yc + 4, S.INK_2, w=1.2) + S.text(X(v) + dx, yc + 20, lab, "nt", anc))
    b.append(S.text(X(r["kappa"]) + 6, T - 20, f"κ = {r['kappa']:.3f}″", "nt"))
    b.append(S.text(X(st["kappa_hi"]) - 4, T - 20, f"{st['kappa_lo']}-{st['kappa_hi']}″", "nt", "end"))
    f = r["floor"]
    b.append(S.text(24, H - 52, f"Interval = κ ± (5σ + floor) with floor {f['delta']:.2f}″: the halves 1727-37 and 1738-47 differ by "
                                f"{f['a_halves']:.2f}″ (the later half is weak).", "nt"))
    b.append(S.text(24, H - 34, f"区间 = κ ±（5σ + 下限），下限 {f['delta']:.2f}″：前后两半相差 {f['a_halves']:.2f}″（后一半很弱）。", "zh"))
    b.append(S.text(24, H - 16, "Kew: Molyneux's instrument, reported only (dashed).", "nt"))
    return S.doc(H, "\n".join(b), title="Bradley's kappa star by star, and the stated interval",
                 desc="For each Wanstead star the kappa it gives alone with a bar of five standard errors each side, "
                      "the common kappa, the stated interval as a band, Kew's gamma Draconis, and Busch's and the IAU "
                      "values marked as comparisons.")


def main():
    r, rows = load()
    mod, D, res = refit(r, rows)
    OUT.mkdir(exist_ok=True)
    for name, svg in (("3-3a-kew-fold.svg", fig_kew_fold(rows)), ("3-3b-one-law.svg", fig_one_law(r, mod, D, res)),
                      ("3-3c-kappa-per-star.svg", fig_kappas(r))):
        (OUT / name).write_text(svg, encoding="utf-8")
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()
