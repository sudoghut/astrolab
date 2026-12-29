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


# ---------------------------------------------------------------------------------------------------
def fig_concordia(C):
    """Section 6: the zircon residues in the plane of the two U-Pb ratios, with the curve of equal clocks."""
    z = load("zircon")
    hl = z["half_lives"]
    l5, l8 = C.lam(hl["t235"]), C.lam(hl["t238"])
    rows = z["primary"]["rows"]
    best = z["primary"]["best"]
    L, R, T, B = 92, 696, 92, 432
    x0, x1, y0, y1 = 20.0, 62.0, 0.62, 0.93
    X = lambda v: L + (R - L) * (v - x0) / (x1 - x0)
    Y = lambda v: T + (B - T) * (y1 - v) / (y1 - y0)
    H = B + 118
    b = [S.bilabel(24, 30, "The zircon residues against the curve where both uranium clocks agree",
                   "锆石残留物与“两只铀钟一致”的曲线")]
    for v in (0.65, 0.70, 0.75, 0.80, 0.85, 0.90):
        b.append(S.line(L, Y(v), R, Y(v), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(v) + 4, f"{v:.2f}", "nt tab", "end"))
    for v in range(20, 61, 10):
        b.append(S.line(X(v), B, X(v), B + 5, S.GUIDE_2, w=S.W_GUIDE) + S.text(X(v), B + 20, str(v), "nt tab", "middle"))
    b.append(S.text((L + R) / 2, B + 40, "²⁰⁷Pb*/²³⁵U", "nt", "middle"))
    b.append(S.text(24, T - 22, "²⁰⁶Pb*/²³⁸U", "nt"))
    ts = np.linspace(3000, 4300, 200)
    pts = [(X(math.exp(l5 * t) - 1), Y(math.exp(l8 * t) - 1)) for t in ts
           if x0 <= math.exp(l5 * t) - 1 <= x1 and y0 <= math.exp(l8 * t) - 1 <= y1]
    b.append(poly(pts, S.GUIDE_2, w=S.W_EMPH))
    for t in range(3200, 4201, 200):
        xx, yy = math.exp(l5 * t) - 1, math.exp(l8 * t) - 1
        if x0 <= xx <= x1 and y0 <= yy <= y1:
            b.append(S.circle(X(xx), Y(yy), 3, fill=S.INK_2) + S.text(X(xx) - 8, Y(yy) - 6, str(t), "nt tab", "end"))
    for r in rows:
        cx, cy = X(r["pb207_u235"]), Y(r["pb206_u238"])
        if r["concordant"]:
            b.append(S.circle(cx, cy, 3.6, fill=S.ACCENT))
        else:
            b.append(S.circle(cx, cy, 3.4, fill=S.PLATE, stroke=S.ALT, w=1.4))
    br = [r for r in rows if r["label"] == best["label"]][0]
    bx, by = X(br["pb207_u235"]), Y(br["pb206_u238"])
    ax, ay = X(54), Y(0.76)
    b.append(S.line(ax, ay - 14, bx + 2, by + 8, S.INK_2, w=S.W_GUIDE, head="ink"))
    b.append(S.text(ax, ay, f"{best['label']}: on the curve at {br['t238']:.0f} Myr", "nt", "middle"))
    b.append(S.text(ax, ay + 15, "最老的谐和残留物", "zh", "middle"))
    yl = H - 52
    b.append(S.circle(32, yl - 4, 3.6, fill=S.ACCENT) + S.inline(44, yl, "concordant", "谐和", cls="nt"))
    b.append(S.circle(232, yl - 4, 3.4, fill=S.PLATE, stroke=S.ALT, w=1.4) + S.inline(244, yl, "discordant", "不谐和", cls="nt"))
    b.append(S.line(432, yl - 4, 456, yl - 4, S.GUIDE_2, w=S.W_EMPH) + S.inline(464, yl, "equal clocks", "两钟相等", cls="nt"))
    b.append(S.text(24, H - 24, "Recent lead loss pulls a point straight toward the origin, below and left of the curve; 2σ errors are smaller than the dots.", "nt"))
    b.append(S.text(24, H - 8, "最近的丢铅把点沿直线拉向原点，落到曲线的左下方；2σ 误差比圆点还小。", "zh"))
    return S.doc(H, "\n".join(b), title="Jack Hills zircon residues on the concordia diagram",
                 desc="The 36 zircon residues in the plane 207Pb/235U against 206Pb/238U, with the curve on which the "
                      "two uranium clocks read the same age, marked every 200 Myr; twelve residues lie on it.")


def fig_sessions():
    """Sections 7 and 11: the line of each laboratory session and of all residues, near zero 204Pb."""
    e = load("ec002")
    fr = [q for q in e["fractions"] if q["residue"]]
    v = e["variants"]
    lines = [("A167", "V2_A167", S.EARTH), ("A170", "V2_A170", S.SUN), ("UCD", "V2_UCD", S.STAR)]
    p = e["primary"]
    L, R, T, B = 104, 540, 92, 432
    x_hi, y_lo, y_hi = 0.00105, 0.6225, 0.6292

    def seg(a_, b_):
        xe = min(x_hi, (y_hi - a_) / b_) if b_ > 0 else x_hi
        return [(X(0), Y(a_)), (X(xe), Y(a_ + b_ * xe))]
    X = lambda x: L + (R - L) * x / x_hi
    Y = lambda y: T + (B - T) * (y_hi - y) / (y_hi - y_lo)
    H = B + 110
    b = [S.bilabel(24, 30, "One line per laboratory session, and the line of all 22 residues",
                   "每个测量时段一条直线，以及 22 份残留物的直线")]
    for yv in (0.623, 0.624, 0.625, 0.626, 0.627, 0.628, 0.629):
        b.append(S.line(L, Y(yv), R, Y(yv), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(yv) + 4, f"{yv:.3f}", "nt tab", "end"))
    for xv in (0.0, 0.0005, 0.001):
        b.append(S.line(X(xv), B, X(xv), B + 5, S.GUIDE_2, w=S.W_GUIDE) + S.text(X(xv), B + 20, f"{xv:g}", "nt tab", "middle"))
    b.append(S.text((L + R) / 2, B + 40, "²⁰⁴Pb/²⁰⁶Pb", "nt", "middle"))
    b.append(S.text(24, T - 22, "²⁰⁷Pb/²⁰⁶Pb", "nt"))
    b.append(poly(seg(p["a"], p["b"]), S.ACCENT, w=S.W_EMPH))
    for i, (sess, key, col) in enumerate(lines):
        f = v[key]
        b.append(poly(seg(f["a"], f["b"]), col, w=S.W_LINE, dash=S.DASH_GUIDE))
        for q in fr:
            if q["session"] == sess:
                b.append(S.circle(X(q["x"]), Y(q["y"]), 3.2, fill=col))
    # intercepts with 5 sigma, to the right of the plot, as columns
    cx0 = 584
    rows = [("all", p, S.ACCENT)] + [(s, v[k], c) for s, k, c in lines]
    for i, (nm, f, col) in enumerate(rows):
        xx = cx0 + 36 * i
        lo, hi = max(f["a"] - 5 * f["sa"], y_lo), min(f["a"] + 5 * f["sa"], y_hi)
        b.append(S.line(xx, Y(hi), xx, Y(lo), col, w=S.W_EMPH + 1) + S.circle(xx, Y(f["a"]), 3.6, fill=col))
        b.append(S.text(xx, B + 20, nm, "nt", "middle"))
        if f["a"] - 5 * f["sa"] < y_lo:
            b.append(S.text(xx, B + 36, f"↓{f['a'] - 5 * f['sa']:.4f}", "nt tab", "middle"))
    b.append(S.text(cx0 + 54, T - 22, "intercept ±5σ", "nt", "middle"))
    b.append(S.text(cx0 + 54, T - 8, "截距 ±5σ", "zh", "middle"))
    b.append(S.text(24, H - 40, f"Slopes: all {p['b']:.2f}; A167 {v['V2_A167']['b']:.2f}, A170 {v['V2_A170']['b']:.2f}, UCD {v['V2_UCD']['b']:.2f}. "
                    "A170's steeper line reaches x = 0 lowest and widest.", "nt"))
    b.append(S.text(24, H - 24, "A170 的直线更陡，在 x = 0 处最低、最宽；它决定了变体移动。", "zh"))
    b.append(S.text(24, H - 8, "Dots: residues by session (A167 blue, A170 gold, UCD white); green: all 22 together.", "nt"))
    return S.doc(H, "\n".join(b), title="Erg Chech 002 lines by laboratory session",
                 desc="The 22 residues of Erg Chech 002 coloured by laboratory session, with each session's York line and "
                      "the line of all residues, and each intercept with its five-sigma interval.")


def fig_corners(C):
    """Section 11: the four corners of the two half-lives at 5 sigma, read at Erg Chech 002's low end."""
    e = load("ec002")
    p = e["primary"]
    hl = e["half_lives"]
    k, fl = e["params"]["k"], e["params"]["floor_rel"]
    r = p["r_lo"] * (1 - fl)
    u = p["u"] - k * p["su"]
    t8, s8, t5, s5 = hl["t238"], hl["s238"], hl["t235"], hl["s235"]
    def age(T8, T5):
        return C.t_from_ratio(r, C.lam(T5), C.lam(T8), u)
    base = age(t8, t5)
    cells = {(i, j): age(t8 + i * k * s8, t5 + j * k * s5) for i in (-1, 0, 1) for j in (-1, 0, 1)}
    L, T, CW, CH = 250, 110, 140, 70
    H = T + 3 * CH + 120
    b = [S.bilabel(24, 30, "Moving each half-life to its 5σ ends: the age read from one ratio",
                   "把每个半衰期移到 5σ 两端：由同一个比值读出的年龄")]
    for jj, j in enumerate((1, 0, -1)):
        b.append(S.text(L - 12, T + CH * jj + CH / 2 + 4, f"²³⁵U {t5 + j * k * s5:.2f}", "nt tab", "end"))
    for ii, i in enumerate((-1, 0, 1)):
        b.append(S.text(L + CW * ii + CW / 2, T - 12, f"²³⁸U {t8 + i * k * s8:.1f}", "nt tab", "middle"))
    worst = min(cells.values())
    for ii, i in enumerate((-1, 0, 1)):
        for jj, j in enumerate((1, 0, -1)):
            v = cells[(i, j)]
            x, y = L + CW * ii, T + CH * jj
            col = S.SUN if v == worst else (S.ACCENT if (i, j) == (0, 0) else S.GUIDE)
            op = "0.55" if col != S.GUIDE else "0.35"
            b.append(f'<rect x="{x + 3}" y="{y + 3}" width="{CW - 6}" height="{CH - 6}" rx="6" fill="{col}" fill-opacity="{op}"/>')
            b.append(S.text(x + CW / 2, y + CH / 2, f"{v:.1f}", "lb tab", "middle"))
            b.append(S.text(x + CW / 2, y + CH / 2 + 17, f"{v - base:+.1f}", "nt tab", "middle"))
    b.append(S.text(24, T + CH / 2, "half-life", "nt") + S.text(24, T + CH / 2 + 15, "半衰期（Myr）", "zh"))
    b.append(S.text(24, H - 56, f"Ratio fixed at r = {r:.6f}, U = {u:.4f} (low ends with the floor). Centre: central half-lives.", "nt"))
    b.append(S.text(24, H - 40, f"²³⁸U alone moves the age by {cells[(1, 0)] - base:+.1f} Myr, ²³⁵U alone by {cells[(0, -1)] - base:+.1f}: the shorter half-life dominates.", "nt"))
    b.append(S.text(24, H - 24, "比值固定在低端（含下限）。单是 ²³⁸U 使年龄移动约 5 Myr，单是 ²³⁵U 约 22 Myr：短的那个半衰期起主导。", "zh"))
    b.append(S.text(24, H - 8, f"Gold: the worst corner, {worst:.1f} Myr, used for the bound.", "nt"))
    return S.doc(H, "\n".join(b), title="The half-life corners for Erg Chech 002",
                 desc="A three by three grid of the age read from Erg Chech 002's low-end lead ratio with each half-life "
                      "at its central value or five-sigma ends; the worst corner sets the bound.")


def main():
    C = clocks()
    OUT.mkdir(exist_ok=True)
    figs = {"1-two-clocks.svg": fig_two_clocks(), "2-isochron.svg": fig_isochron(),
            "3-production-ratio.svg": fig_production(C), "4-widths.svg": fig_widths(C),
            "5-concordia.svg": fig_concordia(C), "6-sessions.svg": fig_sessions(), "7-corners.svg": fig_corners(C)}
    for name, svg in figs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print("wrote", OUT / name, len(svg))


if __name__ == "__main__":
    main()
