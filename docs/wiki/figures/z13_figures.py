"""Figures for the Z13 wiki page (study 016, the scale of time).

Reads studies/016-z13-scale-of-time/results/*.json (run the study first) and writes z13/*.svg. Every plotted
number comes from the saved results or from the study's own clock functions (z13_clocks.py) with the half-lives
of run.py. Design language: design/031 (figstyle.py).
"""
from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import figstyle as S  # noqa: E402

OUT = HERE / "z13"
STUDY = ROOT / "studies" / "016-z13-scale-of-time"
RES = STUDY / "results"


def load(name):
    return json.loads((RES / f"{name}.json").read_text(encoding="utf-8"))


def clocks():
    spec = importlib.util.spec_from_file_location("z13_clocks_fig", STUDY / "z13_clocks.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def poly(pts, col, w=S.W_LINE, dash=None, extra=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    p = " ".join(f"{S.f(x)},{S.f(y)}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"{d}{extra}/>'


# ---------------------------------------------------------------------------------------------------
def fig_two_clocks():
    """Section 6: the two uranium clocks of every zircon residue, their difference with its 5-sigma bar."""
    z = load("zircon")["primary"]
    rows = sorted(z["rows"], key=lambda r: r["t238"])
    best = z["best"]
    L, R, T, B = 92, 696, 92, 392
    X = lambda t: L + (R - L) * (t - 3200.0) / (4200.0 - 3200.0)
    lo, hi = -25.0, 85.0
    Y = lambda v: T + (B - T) * (hi - v) / (hi - lo)
    H = B + 112
    b = [S.bilabel(24, 30, "Two clocks in each zircon residue: t₂₃₅ − t₂₃₈ with its 5σ bar",
                   "每份锆石残留物里的两只钟：t₂₃₅ − t₂₃₈ 及其 5σ 误差棒")]
    for v in (-20, 0, 20, 40, 60, 80):
        b.append(S.line(L, Y(v), R, Y(v), S.GUIDE_2 if v == 0 else S.GUIDE, w=S.W_GUIDE)
                 + S.text(L - 8, Y(v) + 4, f"{v:+d}" if v else "0", "nt tab", "end"))
    for t in range(3200, 4201, 200):
        b.append(S.line(X(t), B, X(t), B + 5, S.GUIDE_2, w=S.W_GUIDE) + S.text(X(t), B + 20, str(t), "nt tab", "middle"))
    b.append(S.text((L + R) / 2, B + 40, "t₂₃₈, the ²⁰⁶Pb*/²³⁸U clock (Myr ago) · ²⁰⁶Pb*/²³⁸U 钟的读数（百万年前）", "nt", "middle"))
    b.append(S.text(24, T - 22, "t₂₃₅ − t₂₃₈ (Myr) · 两钟之差（百万年）", "nt"))
    for r in rows:
        x, d, e = X(r["t238"]), r["delta"], 5 * r["sigma_delta"]
        col = S.ACCENT if r["concordant"] else S.ALT
        top, bot = min(d + e, hi), max(d - e, lo)
        b.append(S.line(x, Y(top), x, Y(bot), col, w=1.2, extra=' stroke-opacity="0.8"'))
        if r["concordant"]:
            b.append(S.circle(x, Y(min(d, hi)), 3.6, fill=col))
        else:
            b.append(S.circle(x, Y(min(d, hi)), 3.4, fill=S.PLATE, stroke=col, w=1.4))
    xb = X(best["t238"])
    b.append(S.line(R - 14, Y(70) + 8, xb + 2, Y(best["delta"]) - 8, S.INK_2, w=S.W_GUIDE, head="ink"))
    b.append(S.text(R, Y(78), f"RSES58 {best['label']}: the oldest concordant", "nt", "end"))
    b.append(S.text(R, Y(78) + 15, f"t₂₃₈ {best['t238']:.1f}, t₂₃₅ {best['t235']:.1f}, t₇₆ {best['t76']:.1f}", "nt tab", "end"))
    yl = H - 50
    b.append(S.circle(32, yl - 4, 3.6, fill=S.ACCENT) + S.inline(44, yl, f"concordant ({z['n_concordant']}): the bar reaches 0",
                                                                    "谐和：误差棒碰到 0", cls="nt"))
    b.append(S.circle(452, yl - 4, 3.4, fill=S.PLATE, stroke=S.ALT, w=1.4)
             + S.inline(464, yl, f"discordant ({z['n'] - z['n_concordant']})", "不谐和", cls="nt"))
    b.append(S.text(24, H - 24, "36 residues of Keller et al. 2019. The bars include both decay constants at 5σ; every point sits above 0.", "nt"))
    b.append(S.text(24, H - 8, "Keller 等 2019 的 36 份残留物。误差棒含两个衰变常数的 5σ；所有点都在 0 以上。", "zh"))
    return S.doc(H, "\n".join(b), title="Two uranium clocks in the Jack Hills zircon residues",
                 desc="For each of 36 zircon residues, the age from 207Pb/235U minus the age from 206Pb/238U, against "
                      "the latter, with five-sigma bars; twelve residues agree within the bars.")


# ---------------------------------------------------------------------------------------------------
def fig_isochron():
    """Section 7: Erg Chech 002 fractions in the plane 204Pb/206Pb, 207Pb/206Pb, and the residues' line."""
    e = load("ec002")
    fr = e["fractions"]
    p = e["primary"]
    a, b_ = p["a"], p["b"]
    H = 560
    out = [S.bilabel(24, 30, "Erg Chech 002: lead from each acid step, and the line through the residues",
                     "Erg Chech 002：每一步酸溶的铅，以及过残留物的直线")]
    # left panel: everything
    L, R, T, B = 74, 330, 96, 440
    X = lambda x: L + (R - L) * x / 0.036
    Y = lambda y: T + (B - T) * (0.78 - y) / (0.78 - 0.60)
    for v in (0.60, 0.65, 0.70, 0.75):
        out.append(S.line(L, Y(v), R, Y(v), S.GUIDE, w=S.W_GUIDE) + S.text(L - 6, Y(v) + 4, f"{v:.2f}", "nt tab", "end"))
    for v in (0.0, 0.01, 0.02, 0.03):
        out.append(S.line(X(v), B, X(v), B + 5, S.GUIDE_2, w=S.W_GUIDE) + S.text(X(v), B + 19, f"{v:g}", "nt tab", "middle"))
    out.append(S.line(X(0), Y(a), X(0.036), Y(a + b_ * 0.036), S.ACCENT, w=S.W_LINE, dash=S.DASH_GUIDE))
    for q in fr:
        if q["residue"]:
            out.append(S.circle(X(q["x"]), Y(q["y"]), 3.4, fill=S.ACCENT))
        elif q["final_leachate"]:
            out.append(S.circle(X(q["x"]), Y(q["y"]), 3.2, fill=S.PLATE, stroke=S.SUN, w=1.3))
        else:
            out.append(S.circle(X(q["x"]), Y(q["y"]), 3.0, fill=S.PLATE, stroke=S.INK_2, w=1.1))
    out.append(S.text(L, T - 18, "all 55 fractions · 全部 55 份", "nt"))
    out.append(S.text((L + R) / 2, B + 38, "²⁰⁴Pb/²⁰⁶Pb", "nt", "middle"))
    out.append(S.text(24, T + 6, "²⁰⁷Pb", "nt") + S.text(24, T + 20, "/²⁰⁶Pb", "nt"))
    # zoom box on the left panel
    out.append(f'<rect x="{S.f(X(0))}" y="{S.f(Y(0.630))}" width="{S.f(X(0.0012) - X(0))}" '
               f'height="{S.f(Y(0.6235) - Y(0.630))}" fill="none" stroke="{S.INK_2}" stroke-width="1"/>')
    # right panel: residues, zoomed
    L2, R2, T2, B2 = 418, 696, 96, 440
    x_hi, y_lo, y_hi = 0.0011, 0.6240, 0.6292
    X2 = lambda x: L2 + (R2 - L2) * x / x_hi
    Y2 = lambda y: T2 + (B2 - T2) * (y_hi - y) / (y_hi - y_lo)
    for v in (0.624, 0.625, 0.626, 0.627, 0.628, 0.629):
        out.append(S.line(L2, Y2(v), R2, Y2(v), S.GUIDE, w=S.W_GUIDE) + S.text(L2 - 6, Y2(v) + 4, f"{v:.3f}", "nt tab", "end"))
    for v in (0.0, 0.0005, 0.001):
        out.append(S.line(X2(v), B2, X2(v), B2 + 5, S.GUIDE_2, w=S.W_GUIDE) + S.text(X2(v), B2 + 19, f"{v:g}", "nt tab", "middle"))
    out.append(S.text(L2, T2 - 18, "22 residues, 2σ bars · 22 份残留物，2σ", "nt"))
    out.append(poly([(X2(0), Y2(a)), (X2(x_hi), Y2(a + b_ * x_hi))], S.ACCENT))
    for q in fr:
        if not q["residue"]:
            continue
        sx = q["x"] * q["sx_pct2"] / 100
        sy = q["y"] * q["sy_pct2"] / 100
        cx, cy = X2(q["x"]), Y2(q["y"])
        out.append(S.line(cx, Y2(min(q["y"] + sy, y_hi)), cx, Y2(max(q["y"] - sy, y_lo)), S.ACCENT, w=1,
                          extra=' stroke-opacity="0.7"'))
        out.append(S.line(X2(max(q["x"] - sx, 0)), cy, X2(min(q["x"] + sx, x_hi)), cy, S.ACCENT, w=1,
                          extra=' stroke-opacity="0.7"'))
        out.append(S.circle(cx, cy, 3.0, fill=S.ACCENT))
    # intercept interval at x = 0
    out.append(S.line(L2, Y2(p["r_hi"]), L2, Y2(p["r_lo"]), S.SUN, w=S.W_EMPH + 2))
    out.append(S.line(X2(0.00034) - 4, Y2(0.62452), L2 + 8, Y2(a), S.INK_2, w=S.W_GUIDE, head="ink"))
    out.append(S.text(X2(0.00034), Y2(0.62452), f"intercept {p['r_lo']:.6f}–{p['r_hi']:.6f} (5σ)", "nt tab"))
    out.append(S.text(X2(0.00034), Y2(0.62452) + 15, "截距（x = 0 处，5σ）", "zh"))
    out.append(S.text((L2 + R2) / 2, B2 + 38, "²⁰⁴Pb/²⁰⁶Pb", "nt", "middle"))
    yl = H - 46
    out.append(S.circle(32, yl - 4, 3.4, fill=S.ACCENT) + S.inline(42, yl, "residues", "残留物", cls="nt"))
    out.append(S.circle(182, yl - 4, 3.2, fill=S.PLATE, stroke=S.SUN, w=1.3) + S.inline(192, yl, "final leachates (V1)", "最终淋滤液", cls="nt"))
    out.append(S.circle(420, yl - 4, 3.0, fill=S.PLATE, stroke=S.INK_2, w=1.1) + S.inline(430, yl, "earlier leachates", "较早的淋滤液", cls="nt"))
    out.append(S.text(24, H - 16, f"York line through the residues: MSWD {p['mswd']:.2f}, gate {p['gate']:.2f}. Lead with no ²⁰⁴Pb sits at x = 0.", "nt"))
    return S.doc(H, "\n".join(out), title="Lead isotope ratios of Erg Chech 002 and the residues' line",
                 desc="Left: all 55 fractions of Erg Chech 002 in the plane 204Pb/206Pb against 207Pb/206Pb, with the "
                      "line through the residues extended. Right: the 22 residues enlarged with two-sigma bars, and the "
                      "five-sigma interval of the line's intercept at zero 204Pb.")


# ---------------------------------------------------------------------------------------------------
def fig_production(C):
    """Section 8 and 9: the production ratio p(s) and the closed-system clock, read at the intercept."""
    e = load("ec002")
    hl = e["half_lives"]
    l5, l8 = C.lam(hl["t235"]), C.lam(hl["t238"])
    u = e["primary"]["u"]
    r = e["primary"]["a"]
    L, R, T, B = 86, 696, 84, 420
    smax = 5000.0
    X = lambda s: L + (R - L) * s / smax
    lo, hi = math.log10(0.04), math.log10(2.0)
    Y = lambda v: T + (B - T) * (hi - math.log10(v)) / (hi - lo)
    H = B + 126
    b = [S.bilabel(24, 30, "Reading time from one number, the intercept r = 0.62461",
                   "由一个数——截距 r = 0.62461——读出时间")]
    for v in (0.05, 0.1, 0.2, 0.5, 1.0, 2.0):
        b.append(S.line(L, Y(v), R, Y(v), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(v) + 4, f"{v:g}", "nt tab", "end"))
    for s in range(0, 5001, 1000):
        b.append(S.line(X(s), B, X(s), B + 5, S.GUIDE_2, w=S.W_GUIDE) + S.text(X(s), B + 20, str(s), "nt tab", "middle"))
    b.append(S.text((L + R) / 2, B + 40, "how long ago, s or t (Myr) · 多久以前（百万年）", "nt", "middle"))
    b.append(S.text(24, T - 22, "²⁰⁷Pb/²⁰⁶Pb (log scale) · 对数刻度", "nt"))
    ss = np.linspace(0, smax, 240)
    b.append(poly([(X(s), Y(C.production_ratio(s, l5, l8, u))) for s in ss if C.production_ratio(s, l5, l8, u) < 2.0],
                  S.SUN, w=S.W_EMPH))
    b.append(poly([(X(t), Y(C.radiogenic_ratio(t, l5, l8, u))) for t in ss[1:]], S.ACCENT, w=S.W_EMPH))
    b.append(S.line(L, Y(r), R, Y(r), S.INK_2, w=S.W_GUIDE, dash=S.DASH_GUIDE))
    s_star = C.s_star(r, l5, l8, u)
    t_age = C.t_from_ratio(r, l5, l8, u)
    for x, col in ((s_star, S.SUN), (t_age, S.ACCENT)):
        b.append(S.line(X(x), Y(r), X(x), B, col, w=S.W_GUIDE, dash=S.DASH_GUIDE) + S.circle(X(x), Y(r), 5, fill=col))
    b.append(S.text(X(s_star) - 8, B - 10, f"s* = {s_star:.0f}", "nt tab", "end"))
    b.append(S.text(X(t_age) - 8, B - 10, f"t = {t_age:.0f}", "nt tab", "end"))
    b.append(S.text(R - 4, Y(r) - 8, "r", "lb", "end"))
    b.append(S.line(X(150), Y(1.25) - 4, X(150) + 22, Y(1.25) - 4, S.SUN, w=S.W_EMPH))
    b.append(S.line(X(150), Y(0.5) - 4, X(150) + 22, Y(0.5) - 4, S.ACCENT, w=S.W_EMPH))
    b.append(S.bilabel(X(150) + 30, Y(1.25), "production ratio p(s): lead being made s ago",
                       "产生比 p(s)：s 以前正在产生的铅", cls="nt"))
    b.append(S.bilabel(X(150) + 30, Y(0.5), "closed since t: all lead made from t ago to now",
                       "自 t 起封闭：从 t 以前到现在产生的全部铅", cls="nt"))
    b.append(S.text(24, H - 40, "Any lead made by uranium is no richer in ²⁰⁷Pb than p at its oldest moment: so r forces s ≥ s*, whatever happened.", "nt"))
    b.append(S.text(24, H - 24, "铀产生的任何铅，其 ²⁰⁷Pb 都不比它最早时刻的 p 更富：所以无论发生过什么，r 都迫使 s ≥ s*。", "zh"))
    b.append(S.text(24, H - 8, "Nominal values (central r, U = 137.8288, central half-lives); the bounds of sections 8–9 use the low ends.", "nt"))
    return S.doc(H, "\n".join(b), title="Production ratio and closed-system clock",
                 desc="The 207Pb/206Pb of lead being made s years ago, and of all lead made since t years ago in a "
                      "closed system, against time on a log scale; the horizontal line at Erg Chech 002's intercept "
                      "meets them at s star (about 3140 Myr) and t (about 4566 Myr).")


# ---------------------------------------------------------------------------------------------------
def fig_widths(C):
    """Section 11: from the nominal age to the stated bound, step by step."""
    e = load("ec002")
    p = e["primary"]
    hl = e["half_lives"]
    k, fl = e["params"]["k"], e["params"]["floor_rel"]
    u, su = p["u"], p["su"]
    l5, l8 = C.lam(hl["t235"]), C.lam(hl["t238"])
    steps = [("central value", "中心值", C.t_from_ratio(p["a"], l5, l8, u))]
    steps.append(("intercept at −5σ", "截距取 −5σ", C.t_from_ratio(p["r_lo"], l5, l8, u)))
    steps.append(("U at −5σ", "U 取 −5σ", C.t_from_ratio(p["r_lo"], l5, l8, u - k * su)))
    steps.append(("floor 0.69 %", "下限 0.69 %", p["solid_lower_nominal"]))
    steps.append(("half-lives, worst corner", "半衰期最坏的角", p["solid_lower"]))
    steps.append(("largest variant (V2, A170)", "最大的变体（V2，A170）", e["T_solid"]))
    L, R, T, RH = 250, 640, 92, 46
    lo, hi = 4510.0, 4570.0
    X = lambda v: L + (R - L) * (v - lo) / (hi - lo)
    H = T + RH * len(steps) + 92
    b = [S.bilabel(24, 30, "From the central age to the stated bound T_solid",
                   "从中心年龄到陈述的下限 T_solid")]
    for v in range(4510, 4571, 10):
        b.append(S.line(X(v), T - 8, X(v), T + RH * len(steps), S.GUIDE, w=S.W_GUIDE)
                 + S.text(X(v), T + RH * len(steps) + 18, str(v), "nt tab", "middle"))
    b.append(S.text((L + R) / 2, T + RH * len(steps) + 38, "Myr ago · 百万年前", "nt", "middle"))
    prev = None
    for i, (en, zh, v) in enumerate(steps):
        y = T + RH * i + RH / 2
        b.append(S.text(24, y, en, "nt") + S.text(24, y + 15, zh, "zh"))
        if prev is None:
            b.append(S.circle(X(v), y, 5, fill=S.ACCENT))
        else:
            col = S.SUN if i == len(steps) - 1 else S.ACCENT
            b.append(f'<rect x="{S.f(X(v))}" y="{S.f(y - 7)}" width="{S.f(X(prev) - X(v))}" height="14" rx="3" '
                     f'fill="{col}" fill-opacity="0.75"/>')
            b.append(S.text(X(v) - 6, y + 4, f"−{prev - v:.1f}", "nt tab", "end"))
        b.append(S.text(R + 50, y + 4, f"{v:.1f}", "nt tab", "end"))
        prev = v
    b.append(S.text(24, H - 24, "Each bar is what one step costs: the half-lives most, then the floor and one session, A170.", "nt"))
    b.append(S.text(24, H - 8, "每条是一步的代价：半衰期最多，其次是下限和 A170 这一个测量时段。", "zh"))
    return S.doc(H, "\n".join(b), title="Where the width of the solid age comes from",
                 desc="Waterfall from the central Pb-Pb age of Erg Chech 002 to the stated lower bound: the intercept "
                      "at minus five sigma, the uranium ratio at minus five sigma, the systematic floor, the worst corner "
                      "of the two half-lives, and the largest variant shift.")


def main():
    C = clocks()
    OUT.mkdir(exist_ok=True)
    figs = {"1-two-clocks.svg": fig_two_clocks(), "2-isochron.svg": fig_isochron(),
            "3-production-ratio.svg": fig_production(C), "4-widths.svg": fig_widths(C)}
    for name, svg in figs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print("wrote", OUT / name, len(svg))


if __name__ == "__main__":
    main()
