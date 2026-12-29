"""Figures for the Z14 wiki page (study 017, the Sun).

Reads studies/017-z14-the-sun/results/*.json (run the study first) and writes z14/*.svg. Every plotted number comes
from the saved results; figure 5 repeats the study's X1 procedure (81-day running median, sin B0 saved by run.py).
Design language: design/031 (figstyle.py).
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import figstyle as S  # noqa: E402

OUT = HERE / "z14"
RES = ROOT / "studies" / "017-z14-the-sun" / "results"
SIGMA = 5.670374419e-8
YEAR = 365.25 * 86400


def load(name):
    return json.loads((RES / f"{name}.json").read_text(encoding="utf-8"))


def jd_year(jd):
    return 2000.0 + (jd - 2451545.0) / 365.25


def poly(pts, col, w=S.W_LINE, dash=None, extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{S.f(x)},{S.f(y)}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"{d}{extra}/>'


def sup(e: int) -> str:
    return str(e).replace("-", "⁻").translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))


def sci(x, n=3):
    m, e = f"{x:.{n - 1}e}".split("e")
    return f"{m} × 10{sup(int(e))}"


# ---------------------------------------------------------------------------------------------------
def fig_series():
    """Sections 4-5: the daily irradiance of the two radiometers and the certain interval."""
    d, s = load("tsi_daily"), load("sun")
    L, R, T, B = 74, 696, 92, 372
    y0, y1, lo, hi = 2003.0, 2027.0, 1348.0, 1372.0
    X = lambda y: L + (R - L) * (y - y0) / (y1 - y0)
    Y = lambda v: T + (B - T) * (hi - v) / (hi - lo)
    H = B + 120
    b = [S.bilabel(24, 30, "23.8 years of the Sun's irradiance at the Earth's mean distance",
                   "地球平均距离处 23.8 年的太阳辐照度")]
    flo, fhi = s["F"]
    b.append(f'<rect x="{L}" y="{S.f(Y(fhi))}" width="{R - L}" height="{S.f(Y(flo) - Y(fhi))}" fill="{S.ACCENT}" '
             f'fill-opacity="0.12"/>')
    b.append(S.line(L, Y(flo), R, Y(flo), S.ACCENT, w=1.2, dash=S.DASH_GUIDE) + S.line(L, Y(fhi), R, Y(fhi), S.ACCENT, w=1.2, dash=S.DASH_GUIDE))
    for v in range(1350, 1371, 5):
        b.append(S.line(L, Y(v), R, Y(v), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(v) + 4, str(v), "nt tab", "end"))
    for y in range(2004, 2027, 4):
        b.append(S.line(X(y), B, X(y), B + 5, S.GUIDE_2, w=S.W_GUIDE) + S.text(X(y), B + 20, str(y), "nt tab", "middle"))
    b.append(S.text(24, T - 20, "W m⁻² at 1 au · 1 au 处，W m⁻²", "nt"))
    for inst, col in (("SORCE", S.EARTH), ("TSIS-1", S.SUN)):
        rows = sorted(r for r in d["rows"] if r[1] == inst)
        seg, prev = [], None
        for jd, _, f, *_ in rows:
            if prev is not None and jd - prev > 6 and len(seg) > 1:
                b.append(poly(seg, col, w=0.9, extra=' stroke-opacity="0.9"'))
                seg = []
            seg.append((round(X(jd_year(jd)), 1), round(Y(f), 1)))
            prev = jd
        if len(seg) > 1:
            b.append(poly(seg, col, w=0.9, extra=' stroke-opacity="0.9"'))
    # the lowest day
    low = min((r for r in d["rows"]), key=lambda r: r[2] - 5 * r[3])
    xl, yl = X(jd_year(low[0])), Y(low[2])
    b.append(S.line(xl + 70, Y(1352.5), xl + 4, yl + 6, S.INK_2, w=S.W_GUIDE, head="ink"))
    b.append(S.text(xl + 74, Y(1352.5) + 4, f"2003-10-29: {low[2]:.1f} (sunspots of late October 2003)", "nt"))
    b.append(S.text(xl + 74, Y(1352.5) + 19, "2003 年 10 月下旬的大黑子群", "zh"))
    st = load("summary")["F"]
    b.append(S.text(R - 4, Y(fhi) - 6, f"certain: {st[0]}–{st[1]} (z14.tsi) · 确定区间", "nt tab", "end"))
    yl2 = H - 64
    b.append(S.circle(32, yl2 - 4, 3.5, fill=S.EARTH) + S.inline(42, yl2, f"SORCE TIM ({s['n_sorce']} days)", "SORCE TIM", cls="nt"))
    b.append(S.circle(292, yl2 - 4, 3.5, fill=S.SUN) + S.inline(302, yl2, f"TSIS-1 TIM ({s['n_tsis']} days)", "TSIS-1 TIM", cls="nt"))
    b.append(S.text(24, H - 38, "Band: every day's value ± (5σ + 5.0 W m⁻²), widened by 3.5 × 10⁻⁴ for the 1 au reduction, lies inside it.", "nt"))
    b.append(S.text(24, H - 23, "The Sun varies by about 0.1 %; the floor for the radiometers' absolute scale makes most of the width.", "nt"))
    b.append(S.text(24, H - 8, "阴影带：每天的值 ± (5σ + 5.0 W m⁻²)，再按 1 au 归算核查加宽 3.5 × 10⁻⁴，都在其中。太阳本身只变化约 0.1 %。", "zh"))
    return S.doc(H, "\n".join(b), title="Daily total solar irradiance, 2003 to 2026",
                 desc="Daily total solar irradiance at one astronomical unit from SORCE and TSIS-1, about 1361 watts "
                      "per square metre, inside the certain band from 1349.3 to 1371.0.")


# ---------------------------------------------------------------------------------------------------
def fig_disc():
    """Section 6: the disc integral and the comparison with the laboratory's hottest tested emitter."""
    s = load("sun")
    H = 470
    b = [S.bilabel(24, 30, "How bright is the disc? No distance needed", "日面有多亮？不需要距离")]
    # left: geometry
    ox, oy = 70, 250
    cx, cy, r = 300, 250, 78
    b.append(S.line(ox, oy, cx, cy - r, S.GUIDE_2, w=S.W_GUIDE) + S.line(ox, oy, cx, cy + r, S.GUIDE_2, w=S.W_GUIDE))
    b.append(S.line(ox, oy, cx, cy, S.GUIDE, w=S.W_GUIDE, dash=S.DASH_GUIDE))
    for k in (1.0, 0.72, 0.42):
        b.append(S.circle(cx, cy, r * k, stroke=S.SUN if k == 1.0 else S.GUIDE_2, w=1.2 if k == 1.0 else S.W_GUIDE,
                          fill=S.SUN if k == 1.0 else "none", extra=' fill-opacity="0.85"' if k == 1.0 else ""))
    b.append(f'<path d="M {ox + 46} {oy} A 46 46 0 0 0 {S.f(ox + 46 * math.cos(math.atan2(r, cx - ox)))} '
             f'{S.f(oy - 46 * math.sin(math.atan2(r, cx - ox)))}" fill="none" stroke="{S.INK}" stroke-width="1.2"/>')
    b.append(S.text(ox + 52, oy - 12, "α", "lb"))
    b.append(f'<rect x="{ox - 10}" y="{oy - 14}" width="10" height="28" fill="{S.EARTH}"/>')
    b.append(S.text(ox - 4, oy + 34, "detector", "nt", "middle") + S.text(ox - 4, oy + 48, "探测器", "zh", "middle"))
    b.append(S.text(cx, cy + r + 26, "F ≤ I_max · π sin²α", "lb", "middle"))
    b.append(S.text(cx, cy + r + 42, "∫₀^α 2π sin θ cos θ dθ = π sin²α", "nt", "middle"))
    # right: log ladder of intensities
    L, R, T, B = 440, 690, 92, 380
    e0, e1 = 4.0, 8.0
    Y = lambda v: T + (B - T) * (e1 - math.log10(v)) / (e1 - e0)
    for e in range(4, 9):
        b.append(S.line(L, Y(10 ** e), R, Y(10 ** e), S.GUIDE, w=S.W_GUIDE) + S.text(L - 6, Y(10 ** e) + 4, f"10{sup(e)}", "nt tab", "end"))
    b.append(S.text(L - 40, T - 20, "W m⁻² sr⁻¹ (log)", "nt"))
    i_lo, i_lab = s["intensity_lo"], s["intensity_lab"]
    t_lab = s["params"]["t_lab"]
    i_cu = SIGMA * 1357.77 ** 4 / math.pi
    i_wc = SIGMA * 3021 ** 4 / math.pi
    rows = [(i_lab, S.ALT, f"{t_lab} K, aluminium point", "铝点，气体测温"),
            (i_cu, S.GUIDE_2, "1357.77 K, copper point", "铜点，辐射测温"),
            (i_wc, S.GUIDE_2, "3021 K, WC–C point", "碳化钨–碳点，辐射测温"),
            (i_lo, S.SUN, "the Sun's disc, at least", "日面，至少")]
    for v, col, en, zh in rows:
        b.append(S.line(L + 10, Y(v), L + 70, Y(v), col, w=4))
        b.append(S.text(L + 78, Y(v) - 8, f"{sci(v)}", "nt tab") + S.text(L + 78, Y(v) + 7, en, "nt")
                 + S.text(L + 78, Y(v) + 21, zh, "zh"))
    b.append(S.line(L + 40, Y(i_lab) - 6, L + 40, Y(i_lo) + 8, S.ACCENT, w=1.4, head="accent"))
    b.append(S.text(L + 34, (Y(i_lab) + Y(i_lo)) / 2 + 30, f"× {math.floor(i_lo / i_lab)}", "lb tab", "end"))
    b.append(S.text(24, H - 38, f"The most a thermal emitter at T sends per steradian is σT⁴/π (K05, tested up to {t_lab} K). The disc", "nt"))
    b.append(S.text(24, H - 23, f"outshines it {math.floor(i_lo / i_lab)} times: part of the Sun is hotter than {t_lab} K, or not all its light is thermal.", "nt"))
    b.append(S.text(24, H - 8, f"热发射体每球面度至多发出 σT⁴/π。日面比 {t_lab} K 的它亮 {math.floor(i_lo / i_lab)} 倍：太阳有一部分更热，或者光并不都是热辐射。", "zh"))
    return S.doc(H, "\n".join(b), title="The disc integral and the laboratory comparison",
                 desc="Left, a detector sees the Sun's disc within angular radius alpha; the flux is at most the peak "
                      "intensity times pi sine squared alpha. Right, on a log scale, the disc's mean intensity is over "
                      "1400 times what a thermal emitter at 933.473 kelvin can send.", defs=S.SUN_DEFS)


# ---------------------------------------------------------------------------------------------------
def fig_size():
    """Sections 7-8: R = a sin(alpha), and the widths of R and L_iso by input."""
    s = load("sun")
    H = 380
    b = [S.bilabel(24, 30, "Size and power need the distance, and the distance makes most of their width",
                   "大小与功率需要距离，而它们的宽度大多来自距离")]
    a_lo, a_hi = s["au_m"]
    al_lo, al_hi = (v / 3600 * math.pi / 180 for v in s["alpha_arcsec"])
    R_lo, R_hi = s["R_m"]
    a_mid = (a_lo + a_hi) / 2
    rows = [
        ("distance a (Z12)", "距离 a（Z12）", a_lo, a_hi),
        ("angular radius α", "角半径 α", al_lo, al_hi),
        ("irradiance F", "辐照度 F", s["F"][0], s["F"][1]),
        ("radius R = a sin α", "半径 R = a sin α", R_lo, R_hi),
        ("power L_iso = 4π a² F", "功率 L_iso = 4π a² F", s["L_iso"][0], s["L_iso"][1]),
    ]
    L, R = 280, 630
    T = 84
    X = lambda p: L + (R - L) * (p + 0.15) / 0.30
    b.append(S.line(X(0), T - 6, X(0), T + 5 * 46 - 10, S.GUIDE_2, w=S.W_GUIDE))
    for p in (-0.15, -0.1, -0.05, 0.05, 0.1, 0.15):
        b.append(S.text(X(p), T + 5 * 46 + 6, f"{p * 100:+.0f} %", "nt tab", "middle"))
    for i, (en, zh, lo, hi) in enumerate(rows):
        y = T + 46 * i + 16
        mid = (lo + hi) / 2
        col = S.ACCENT if i < 3 else S.SUN
        b.append(S.text(24, y, en, "nt") + S.text(24, y + 15, zh, "zh"))
        b.append(f'<rect x="{S.f(X(lo / mid - 1))}" y="{S.f(y - 10)}" width="{S.f(max(X(hi / mid - 1) - X(lo / mid - 1), 1.5))}" '
                 f'height="14" rx="3" fill="{col}" fill-opacity="0.75"/>')
        b.append(S.text(R + 12, y + 2, f"±{(hi - lo) / (hi + lo) * 100:.2g} %", "nt tab"))
    b.append(S.text(24, H - 38, "Each bar is the certain interval relative to its middle. The distance's ±7 % (Z12) passes into R and,", "nt"))
    b.append(S.text(24, H - 23, "squared, into L_iso; α and F add almost nothing.", "nt"))
    b.append(S.text(24, H - 8, "每条是确定区间相对其中点的宽度。距离的 ±7 % 传到 R，平方后传到 L_iso；α 与 F 几乎不增加宽度。", "zh"))
    return S.doc(H, "\n".join(b), title="Relative widths of the Sun's size and power",
                 desc="Bars of relative width: the distance plus or minus seven percent, the angular radius and the "
                      "irradiance under one percent, the radius about seven percent and the power about fourteen percent.")


# ---------------------------------------------------------------------------------------------------
def fig_energy():
    """Sections 9-12: joules per kilogram from each candidate, against what the Sun has needed (frontier)."""
    s = load("sun")
    rows = [
        ("C1 chemistry, H₂ bond", "化学，H₂ 的键", s["h2_chem_per_kg"], S.GUIDE_2),
        ("C1 chemistry, K06 ceiling", "化学，K06 上限", s["params"]["eps_chem"], S.GUIDE_2),
        ("C2 contraction, polytrope n = 3 (H)", "收缩，多方指数 3（H）", s["grav_per_kg"], S.GUIDE_2),
        ("C3 infall, per kg fallen", "下落，每落下一千克", s["gm"][1] / s["R_m"][0], S.GUIDE_2),
        ("C4 fusion, H → He", "聚变，氢 → 氦", s["fusion_per_kg"], S.SUN),
    ]
    need = s["e_spec"]
    H = 446
    b = [S.bilabel(24, 30, "Joules per kilogram: what each source can give, and what the Sun has needed",
                   "每千克焦耳：每种来源能给多少，太阳需要了多少")]
    L, R, T = 280, 640, 112
    e0, e1 = 8.0, 16.0
    X = lambda v: L + (R - L) * (math.log10(v) - e0) / (e1 - e0)
    for e in range(8, 17):
        b.append(S.line(X(10 ** e), T - 8, X(10 ** e), T + 5 * 44, S.GUIDE, w=S.W_GUIDE)
                 + S.text(X(10 ** e), T + 5 * 44 + 16, f"10{sup(e)}", "nt tab", "middle"))
    for i, (en, zh, v, col) in enumerate(rows):
        y = T + 44 * i + 12
        b.append(S.text(24, y + 2, en, "nt") + S.text(24, y + 17, zh, "zh"))
        b.append(f'<rect x="{L}" y="{S.f(y - 8)}" width="{S.f(X(v) - L)}" height="16" rx="3" fill="{col}" fill-opacity="0.9"/>')
        b.append(S.text(X(v) + 6, y + 5, sci(v, 2), "nt tab"))
    xn = X(need)
    b.append(S.line(xn, T - 14, xn, T + 5 * 44, S.ACCENT, w=1.6, dash="6 4"))
    b.append(S.text(xn - 6, T - 30, f"needed since the oldest solids ≥ {sci(need, 2)} (frontier)", "nt tab", "end"))
    b.append(S.text(xn - 6, T - 16, "自最老的固体以来所需（边界之外）", "zh", "end"))
    b.append(S.text(24, H - 54, "Only fusion reaches the dashed line. The line is not certain: it needs the Sun's mass (laboratory G, E),", "nt"))
    b.append(S.text(24, H - 39, "its age (Z13's solids, E) and isotropy (H). So elimination v1 excludes nothing yet, and the target stays open.", "nt"))
    b.append(S.text(24, H - 24, "只有聚变能到达虚线。虚线不是确定的：它需要太阳的质量（实验室的 G，E）、年龄（Z13，E）", "zh"))
    b.append(S.text(24, H - 8, "与各向同性（H）。所以排除法 v1 还排除不了任何一格，目标仍然开放。", "zh"))
    return S.doc(H, "\n".join(b), title="The energy account per kilogram",
                 desc="Horizontal log bars: chemistry about 10 to the 9 joules per kilogram, contraction and infall about "
                      "10 to the 11, fusion 6.4 times 10 to the 14; the energy needed since the oldest solids, 2 times 10 "
                      "to the 13, is reached only by fusion.")


# ---------------------------------------------------------------------------------------------------
def fig_isotropy():
    """Section 13 (X1): residual irradiance against sin B0, binned, with the fitted slope."""
    d, x = load("tsi_daily"), load("exploration")["x1_isotropy"]
    H = 452
    b = [S.bilabel(24, 30, "Is the Sun as bright seen from its north as from its south? (X1)",
                   "从太阳的北边看和从南边看一样亮吗？（X1）")]
    L, R, T, B = 84, 690, 92, 300
    X = lambda v: L + (R - L) * (v + 0.13) / 0.26
    lo, hi = -0.15, 0.12
    Y = lambda v: T + (B - T) * (hi - v) / (hi - lo)
    for v in (-0.15, -0.1, -0.05, 0, 0.05, 0.1):
        b.append(S.line(L, Y(v), R, Y(v), S.GUIDE_2 if v == 0 else S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(v) + 4, f"{v:+.2f}" if v else "0", "nt tab", "end"))
    for v in (-0.1, -0.05, 0, 0.05, 0.1):
        b.append(S.text(X(v), B + 18, f"{v:+.2f}" if v else "0", "nt tab", "middle"))
    b.append(S.text((L + R) / 2, B + 36, "sin B₀ (B₀: the Earth's heliographic latitude) · sin B₀（地球的日面纬度）", "nt", "middle"))
    b.append(S.text(24, T - 20, "irradiance minus its 81-day running median, W m⁻² · 辐照度减去 81 天滑动中位数", "nt"))
    by = {"SORCE": [], "TSIS-1": []}
    for jd, inst, f, u, ft, sb in d["rows"]:
        by[inst].append((jd, f, sb))
    for k, (inst, col) in enumerate((("SORCE", S.EARTH), ("TSIS-1", S.SUN))):
        rows = sorted(by[inst])
        jd = np.array([r[0] for r in rows]); f = np.array([r[1] for r in rows]); sb = np.array([r[2] for r in rows])
        med = np.array([np.median(f[(jd >= j - 40.5) & (jd <= j + 40.5)]) for j in jd])
        res = f - med
        edges = np.linspace(-0.13, 0.13, 11)
        for i in range(10):
            m = (sb >= edges[i]) & (sb < edges[i + 1])
            if m.sum() < 20:
                continue
            xm, ym = sb[m].mean(), res[m].mean()
            se = res[m].std() / math.sqrt(m.sum() / x[inst]["corr_days"])
            xx = X(xm) + (k - 0.5) * 6
            b.append(S.line(xx, Y(max(min(ym + 2 * se, hi), lo)), xx, Y(max(min(ym - 2 * se, hi), lo)), col, w=1.1))
            b.append(S.circle(xx, Y(max(min(ym, hi), lo)), 3.2, fill=col))
        A = np.vstack([np.ones_like(sb), sb, sb ** 2]).T
        c0, c1, c2 = np.linalg.lstsq(A, res, rcond=None)[0]
        assert abs(c1 - x[inst]["b1"]) < 1e-6, (c1, x[inst]["b1"])  # the study's fit, repeated
        curve = [(X(v), Y(c0 + c1 * v + c2 * v * v)) for v in np.linspace(-0.13, 0.13, 27)]
        b.append(poly(curve, col, w=1.2, dash=S.DASH_GUIDE))
    b.append(S.circle(32, H - 80, 3.5, fill=S.EARTH) + S.inline(42, H - 76, f"SORCE: b₁ = {x['SORCE']['b1']:+.2f} ± {x['SORCE']['s_b1']:.2f}", "W m⁻²", cls="nt"))
    b.append(S.circle(372, H - 80, 3.5, fill=S.SUN) + S.inline(382, H - 76, f"TSIS-1: b₁ = {x['TSIS-1']['b1']:+.2f} ± {x['TSIS-1']['s_b1']:.2f}", "W m⁻²", cls="nt"))
    b.append(S.text(24, H - 44, "Bins of sin B₀ with 2σ bars; dashed: the fitted slope b₁. At 5σ the north–south difference is at most", "nt"))
    b.append(S.text(24, H - 28, f"{x['SORCE']['ns_diff_5s_wm2']:.2f} (SORCE) and {x['TSIS-1']['ns_diff_5s_wm2']:.2f} (TSIS-1) W m⁻², about 10⁻⁴ of the irradiance.", "nt"))
    b.append(S.text(24, H - 10, "按 sin B₀ 分箱，2σ 误差棒；虚线为拟合斜率。5σ 下南北差约 10⁻⁴。只覆盖黄道附近 ±7.25° 的方向。", "zh"))
    return S.doc(H, "\n".join(b), title="Irradiance against the Earth's heliographic latitude",
                 desc="Binned residual irradiance against sine of B0 for SORCE and TSIS-1; both slopes are consistent with "
                      "zero, limiting a north-south brightness difference to about one part in ten thousand.")


def main():
    OUT.mkdir(exist_ok=True)
    figs = {"1-tsi-series.svg": fig_series(), "2-disc.svg": fig_disc(), "3-size-power.svg": fig_size(),
            "4-energy.svg": fig_energy(), "5-isotropy.svg": fig_isotropy()}
    for name, svg in figs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print("wrote", OUT / name, len(svg))


if __name__ == "__main__":
    main()
