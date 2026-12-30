"""Figures for the Z21 wiki page (study 018, the sphere of geometric distances).

Reads studies/018-z21-sphere-of-geometric-distances/results/*.json (run the study first) and writes z21/*.svg.
Every plotted number comes from the saved results; figure 1 is a schematic (angles exaggerated, as its caption says).
Design language: design/031 (figstyle.py).
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import figstyle as S  # noqa: E402

OUT = HERE / "z21"
RES = ROOT / "studies" / "018-z21-sphere-of-geometric-distances" / "results"


def load(name):
    return json.loads((RES / f"{name}.json").read_text(encoding="utf-8"))


def poly(pts, col, w=S.W_LINE, dash=None, extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{S.f(x)},{S.f(y)}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"{d}{extra}/>'


def sup(e: int) -> str:
    return str(e).replace("-", "⁻").translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))


# ---------------------------------------------------------------------------------------------------
def fig_geometry():
    """Sections 2-4: the parallax of a point, and why any population bounds the offset from above."""
    H = 470
    b = [S.bilabel(24, 30, "Parallax: a nearer point shifts more, and no point shifts backwards",
                   "视差：越近的点移动越多，没有点会反向移动")]
    # left: the observer's path and a star (angles exaggerated)
    sx, sy = 190, 300
    b.append(S.circle(sx, sy, 58, stroke=S.GUIDE_2, w=S.W_GUIDE, dash=S.DASH_GUIDE))
    b.append(S.sun(sx, sy, 9))
    e1, e2 = (sx - 58, sy), (sx + 58, sy)
    b.append(S.earth(*e1, 6) + S.earth(*e2, 6))
    star = (sx + 18, 96)
    b.append(S.star_icon(*star, 8))
    b.append(S.line(*e1, *star, S.EARTH, w=1.1) + S.line(*e2, *star, S.EARTH, w=1.1))
    b.append(S.line(sx, sy, *star, S.GUIDE, w=S.W_GUIDE, dash=S.DASH_GUIDE))
    b.append(S.text(star[0] + 12, star[1] + 4, "star · 恒星", "nt"))
    b.append(S.text(sx + 26, (sy + star[1]) / 2 + 20, "d", "lb"))
    b.append(S.line(sx, sy + 24, e2[0], sy + 24, S.INK_2, w=S.W_GUIDE, head="ink"))
    b.append(S.text((sx + e2[0]) / 2, sy + 40, "A", "lb", "middle"))
    b.append(S.text(star[0] - 2, star[1] + 40, "2p", "lb", "middle"))
    b.append(S.text(40, 404, "p = A / d (radians): never negative.", "nt"))
    b.append(S.text(40, 419, "In mas and pc: d = 1000 / p.", "nt"))
    b.append(S.text(40, 436, "p = A / d（弧度）：从不为负。以 mas 与 pc 计：d = 1000 / p。", "zh"))
    # right: a number line of measured parallaxes
    L, R, y0 = 400, 690, 270
    X = lambda v: L + (R - L) * (v + 0.06) / 0.18
    b.append(S.text(L, 92, "A population's mean measured parallax", "nt"))
    b.append(S.text(L, 108, "Z = c + P + error, with P ≥ 0, so c ≤ Z + 5s.", "nt"))
    b.append(S.text(L, 124, "族群的平均测量视差 Z = c + P + 误差，", "zh"))
    b.append(S.text(L, 140, "P ≥ 0，所以 c ≤ Z + 5s。", "zh"))
    b.append(S.line(L, y0, R, y0, S.GUIDE_2, w=1.0))
    for v in (-0.05, 0.0, 0.05, 0.1):
        b.append(S.line(X(v), y0 - 4, X(v), y0 + 4, S.GUIDE_2, w=S.W_GUIDE) + S.text(X(v), y0 + 20, f"{v:+.2f}" if v else "0", "nt tab", "middle"))
    b.append(S.text(R, y0 + 38, "mas", "nt", "end"))
    c, z = -0.02, 0.005
    b.append(S.line(X(c), y0 - 92, X(c), y0, S.ALT, w=1.2, dash=S.DASH_GUIDE))
    b.append(S.text(X(c), y0 - 112, "offset c", "nt", "middle") + S.text(X(c), y0 - 97, "偏移 c", "zh", "middle"))
    b.append(S.line(X(c), y0 - 62, X(z) - 6, y0 - 62, S.INK_2, w=S.W_GUIDE, head="ink"))
    b.append(S.text((X(c) + X(z)) / 2, y0 - 68, "P ≥ 0", "nt", "middle"))
    b.append(S.circle(X(z), y0 - 34, 4.5, fill=S.ACCENT))
    b.append(S.line(X(z) - 26, y0 - 34, X(z) + 26, y0 - 34, S.ACCENT, w=1.4))
    b.append(S.text(X(z) + 32, y0 - 30, "Z ± 5s", "nt tab"))
    b.append(S.text(L, 336, "Any population gives an upper bound on c.", "nt"))
    b.append(S.text(L, 352, "A lower bound needs an upper bound on P:", "nt"))
    b.append(S.text(L, 368, "c ≥ Z − 5s − q, only if P ≤ q.", "nt"))
    b.append(S.text(L, 386, "任何族群都给出 c 的上界；", "zh"))
    b.append(S.text(L, 402, "下界需要 P 的上界：只有 P ≤ q 时 c ≥ Z − 5s − q。", "zh"))
    b.append(S.text(24, H - 10, "Schematic: the angle is exaggerated about a million times; the number line is to scale.", "nt"))
    return S.doc(H, "\n".join(b), title="Parallax geometry and the offset bound",
                 desc="Left: two positions of the observer a distance A from the Sun see a star at distance d shifted by "
                      "the angle p = A/d. Right: a population's mean measured parallax Z is the offset c plus a non-negative "
                      "mean true parallax, so c is at most Z plus five standard errors.",
                 defs=S.SUN_DEFS)


def fig_offset():
    """Section 5: the offset per magnitude bin, quasars and the LMC, and the certain interval."""
    o = load("offset")
    C = load("summary")["C_uas"]
    rows = [("quasars, in_crf4", S.SUN, o["qso_bins_crf4"]),
            ("all gaia_crf4 rows", S.EARTH, o["qso_bins_all"]),
            ("LMC stars", S.ACCENT, o["lmc_bins"])]
    allv = [r[k] * 1e3 for _, _, rr in rows for r in rr for k in ("lo", "hi")] + C
    lo, hi = math.floor(min(allv) / 20) * 20 - 20, math.ceil(max(allv) / 20) * 20 + 20
    L, R, T, B = 80, 690, 92, 372
    g0, g1 = 15.0, 21.75
    X = lambda g: L + (R - L) * (g - g0) / (g1 - g0)
    Y = lambda v: T + (B - T) * (hi - v) / (hi - lo)
    H = B + 110
    b = [S.bilabel(24, 30, "What Gaia DR4's parallaxes keep after the bias correction",
                   "Gaia DR4 视差在偏差改正之后还留下什么")]
    b.append(f'<rect x="{L}" y="{S.f(Y(C[1]))}" width="{R - L}" height="{S.f(Y(C[0]) - Y(C[1]))}" fill="{S.ACCENT}" fill-opacity="0.10"/>')
    for v in range(int(lo), int(hi) + 1, 20):
        b.append(S.line(L, Y(v), R, Y(v), S.GUIDE if v else S.GUIDE_2, w=S.W_GUIDE) + S.text(L - 8, Y(v) + 4, f"{v:+d}" if v else "0", "nt tab", "end"))
    for g in range(15, 22):
        b.append(S.text(X(g), B + 18, str(g), "nt tab", "middle"))
    b.append(S.text((L + R) / 2, B + 36, "G magnitude bin · G 星等箱", "nt", "middle"))
    b.append(S.text(24, T - 18, "µas · 微角秒", "nt"))
    for j, (name, col, rr) in enumerate(rows):
        dx = (j - 1) * 0.12
        for r in rr:
            g = r["gbin"] / 2 + 0.25 + dx
            b.append(S.line(X(g), Y(max(r["lo"] * 1e3, lo)), X(g), Y(min(r["hi"] * 1e3, hi)), col, w=1.3))
            b.append(S.circle(X(g), Y(min(max(r["z"] * 1e3, lo), hi)), 2.6, fill=col))
    b.append(S.text(R - 4, Y(C[1]) - 6, f"C_hi = {C[1]:+.1f} µas (certain)", "nt tab", "end"))
    b.append(S.text(R - 4, Y(C[0]) + 16, f"C_lo = {C[0]:+.1f} µas (C_lo is 10 µas below the lowest bar: unless the quasars are nearer than 100 kpc)", "nt tab", "end"))
    for j, (name, col, rr) in enumerate(rows):
        b.append(S.circle(36 + 200 * j, H - 62, 3.5, fill=col) + S.text(46 + 200 * j, H - 58, f"{name} ({len(rr)} bins)", "nt"))
    b.append(S.text(24, H - 30, "Each bar: a bin's weighted mean of parallax − b at ± 5s (s inflated by the bin's unit-weight error).", "nt"))
    b.append(S.text(24, H - 12, "每条竖线：一个箱的 parallax − b 加权平均 ± 5s（s 按该箱的单位权误差放大）。", "zh"))
    return S.doc(H, "\n".join(b), title="Residual parallax offset per magnitude bin",
                 desc="Weighted mean bias-corrected parallax with five-sigma bars, per G magnitude bin, for Gaia-CRF4 "
                      "five- and six-parameter solutions and for the LMC, with the certain interval of the offset shaded.")


def fig_sphere():
    """Section 7: how far the certainty reaches, by magnitude."""
    smp = load("sample")["sphere_by_g"]
    prox, ple = load("proxima"), load("pleiades")
    L, R, T, B = 80, 690, 92, 392
    g0, g1 = 7, 21
    e0, e1 = 0, 4
    X = lambda g: L + (R - L) * (g - g0) / (g1 - g0)
    Y = lambda d: T + (B - T) * (e1 - math.log10(d)) / (e1 - e0)
    H = B + 140
    b = [S.bilabel(24, 30, "The sphere of certain distances: how far it reaches at each brightness",
                   "确定距离球：每个亮度下它能伸到多远")]
    for e in range(e0, e1 + 1):
        b.append(S.line(L, Y(10 ** e), R, Y(10 ** e), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(10 ** e) + 4, f"10{sup(e)}", "nt tab", "end"))
    for g in range(8, 21, 2):
        b.append(S.text(X(g), B + 18, str(g), "nt tab", "middle"))
    b.append(S.text((L + R) / 2, B + 36, "G magnitude · G 星等", "nt", "middle"))
    b.append(S.text(24, T - 18, "pc (log)", "nt"))
    lines = [("D_inf_pc", S.INK_2, "finite · 有限", S.DASH_GUIDE), ("D_2_pc", S.EARTH, "within ×2 · 2 倍以内", None),
             ("D_1.1_pc", S.ACCENT, "within 10 % · 10 % 以内", None)]
    for key, col, lab, dash in lines:
        pts = [(X(r["g"] + 0.5), Y(min(max(r[key], 1.0), 1e6))) for r in smp]
        b.append(poly(pts, col, w=1.6, dash=dash))
        for x, y in pts:
            b.append(S.circle(x, y, 2.4, fill=col))
    yl = H - 82
    for j, (key, col, lab, dash) in enumerate(lines):
        b.append(S.line(34 + 210 * j, yl - 4, 56 + 210 * j, yl - 4, col, w=1.6, dash=dash) + S.text(62 + 210 * j, yl, lab, "nt"))
    gp = prox["row"].get("g")
    if gp:
        b.append(S.star_icon(X(gp), Y(sum(prox["pc"]) / 2), 6, col=S.SUN))
        st = load("summary")["proxima_pc"]
        b.append(S.text(X(gp) + 10, Y(sum(prox["pc"]) / 2) + 4, f"Proxima {st[0]:.4f}–{st[1]:.4f} pc", "nt"))
    b.append(S.text(24, H - 46, "Each point: a source with the median interval width W of its magnitude bin, centred on its true parallax.", "nt"))
    b.append(S.text(24, H - 30, "Within a factor R out to 2(R − 1)/((R + 1)W) kpc, finite out to 2/W kpc (W in mas). c's interval and the floors cap it at 570 pc.", "nt"))
    b.append(S.text(24, H - 12, "每个点：区间宽度取该星等箱中位值 W 的源。R 倍以内可达 2(R − 1)/((R + 1)W) kpc，有限可达 2/W kpc（W 以 mas 计）。c 的区间与下限把 10 % 半径封顶在 570 pc。", "zh"))
    return S.doc(H, "\n".join(b), title="Radius of the certainty sphere against magnitude",
                 desc="Distance out to which a typical source of each G magnitude has a finite certain distance, a distance "
                      "certain within a factor two, and within ten percent, on a logarithmic scale.")


def fig_sky():
    """Section 7: the 10 % radius over the sky at G = 15-16, Galactic coordinates, Hammer projection."""
    sm = load("sample")["sky_map_g15"]
    from astropy import units as u
    from astropy_healpix import HEALPix
    hp = HEALPix(nside=4, order="nested")
    vals = [p["D_pc"] for p in sm if p["D_pc"]]
    vmin, vmax = min(vals), max(vals)
    cx, cy, rx, ry = 360, 260, 320, 160
    H = 520

    def ham(l, bb):
        l = (l + 180) % 360 - 180
        lr, br = math.radians(-l), math.radians(bb)
        k = math.sqrt(1 + math.cos(br) * math.cos(lr / 2))
        return cx + rx * math.cos(br) * math.sin(lr / 2) / k, cy - ry * math.sin(br) / k

    def colour(v):
        t = (math.log(v) - math.log(vmin)) / max(math.log(vmax) - math.log(vmin), 1e-9)
        a = (0x2B, 0x3A, 0x58)
        c = (0x2F, 0xD1, 0xA4)
        return "#%02X%02X%02X" % tuple(int(a[i] + (c[i] - a[i]) * t) for i in range(3))

    b = [S.bilabel(24, 30, "Where the sphere reaches farthest: the 10 % radius at G = 15–16 over the sky",
                   "球在哪里伸得最远：G = 15–16 时 10 % 半径在天空上的分布")]
    for p in sm:
        lon, lat = hp.boundaries_lonlat([p["pix"]], step=4)
        pts = [ham(a, c) for a, c in zip(lon.to(u.deg).value[0], lat.to(u.deg).value[0])]
        xs = [x for x, _ in pts]
        if max(xs) - min(xs) > rx:          # a cell cut by the projection's edge: draw it at its centre only
            pts = None
        fill = colour(p["D_pc"]) if p["D_pc"] else S.PLATE_EDGE
        if pts:
            b.append(f'<polygon points="{" ".join(f"{S.f(x)},{S.f(y)}" for x, y in pts)}" fill="{fill}" stroke="{S.PLATE}" stroke-width="0.6"/>')
        else:
            x, y = ham(p["l"], p["b"])
            b.append(S.circle(x, y, 6, fill=fill))
    b.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{S.GUIDE_2}" stroke-width="1"/>')
    b.append(S.text(cx, cy - ry - 8, "b = +90°", "nt", "middle") + S.text(cx, cy + ry + 18, "b = −90°", "nt", "middle"))
    b.append(S.text(cx, cy + 4, "l = 0", "nt", "middle"))
    x0, y0 = 220, H - 76
    for i in range(41):
        v = math.exp(math.log(vmin) + (math.log(vmax) - math.log(vmin)) * i / 40)
        b.append(f'<rect x="{S.f(x0 + 7 * i)}" y="{y0}" width="7.5" height="10" fill="{colour(v)}"/>')
    b.append(S.text(x0 - 8, y0 + 9, f"{vmin:.0f} pc", "nt tab", "end") + S.text(x0 + 295, y0 + 9, f"{vmax:.0f} pc", "nt tab"))
    b.append(S.text(24, H - 40, "Median over the sample sources in each HEALPix cell (nside 4); grey: fewer than 5 sources.", "nt"))
    b.append(S.text(24, H - 24, "Galactic coordinates, l increasing to the left. Gaia's scanning law makes some directions better measured.", "nt"))
    b.append(S.text(24, H - 8, "银道坐标，l 向左增大。每格取样本源的中位值；灰色：少于 5 个源。Gaia 的扫描规律让有些方向测得更好。", "zh"))
    return S.doc(H, "\n".join(b), title="Ten-percent radius over the sky",
                 desc="Hammer projection in Galactic coordinates of the radius out to which a G = 15-16 source has a distance "
                      "certain within ten percent, per HEALPix cell.")


def main():
    OUT.mkdir(exist_ok=True)
    figs = {"1-geometry.svg": fig_geometry(), "2-offset.svg": fig_offset(), "3-sphere.svg": fig_sphere(),
            "4-sky.svg": fig_sky()}
    for name, svg in figs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print("wrote", OUT / name, len(svg))


if __name__ == "__main__":
    main()
