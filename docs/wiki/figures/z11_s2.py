"""Figures for Z11 section 3.2 (amendment 5, S2): the Sun among the stars from our own LASCO C3 frames.

Reads studies/014-z11-sky-geometry-and-time/results/sun_motion.json (run the study first) and writes
z11/3-2a-lasco-four-days.svg, z11/3-2b-sun-speed-2020.svg and z11/3-2c-year-and-great-circle.svg.
Design language: design/031 (figstyle.py). Every plotted number comes from the saved results.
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
RES = Path(os.environ.get("Z11_S2_RESULTS", STUDY / "results" / "sun_motion.json"))


def s2_module():
    spec = importlib.util.spec_from_file_location("z11_s2_fig", STUDY / "s2_sun.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def fig_four_days(r) -> str:
    """Two frames four days apart: the matched stars slide, the occulter (and the Sun behind it) stays."""
    fp = r["figure_pair"]
    A, B = np.array(fp["stars_a"]), np.array(fp["stars_b"])
    ia, ib = fp["matched_a"], fp["matched_b"]
    occ = fp["occ_a"]
    fa, fb = r["frames"][fp["a"]], r["frames"][fp["b"]]
    H = 520
    x0, y0, sc = 30, 52, 440 / 1024

    def P(x, y):
        return x0 + x * sc, y0 + y * sc

    b, css = [], []
    b.append(f'<rect x="{S.f(x0)}" y="{S.f(y0)}" width="440" height="440" fill="#070C17" stroke="{S.GUIDE}" stroke-width="1"/>')
    # unmatched sources of the first frame, faint
    matched = set(ia)
    for i, (x, y, pk) in enumerate(A):
        if i not in matched:
            X, Y = P(x, y)
            b.append(S.circle(X, Y, 1.1, fill=S.INK_2, extra=' opacity="0.35"'))
    # the occulter's shadow and the Sun behind it
    ox, oy = P(occ[0], occ[1])
    b.append(S.circle(ox, oy, occ[2] * sc, fill="#000000", stroke=S.GUIDE_2, w=1.0))
    b.append(S.circle(ox, oy, 5.5, stroke=S.SUN, w=1.5))
    b.append(S.circle(ox, oy, 1.6, fill=S.SUN))
    # matched stars: slide from frame a to frame b (4 s), hold 2 s
    period, hold = 4.0, 2.0
    span = period / (period + hold)
    for k, (i, j) in enumerate(zip(ia, ib)):
        Xa, Ya = P(*A[i, :2])
        Xb, Yb = P(*B[j, :2])
        name = f"m{k}"
        css.append(f"@keyframes {name} {{ 0% {{ transform: translate({S.f(Xa)}px, {S.f(Ya)}px); }} "
                   f"{S.pct(span)} {{ transform: translate({S.f(Xb)}px, {S.f(Yb)}px); }} "
                   f"100% {{ transform: translate({S.f(Xb)}px, {S.f(Yb)}px); }} }}\n"
                   f".{name} {{ animation: {name} {period + hold:g}s linear infinite; }}\n")
        b.append(S.line(Xa, Ya, Xb, Yb, S.ACCENT, w=0.8, extra=' opacity="0.35"'))
        b.append(S.circle(Xa, Ya, 1.8, stroke=S.ACCENT, w=0.9, extra=' opacity="0.6"'))
        b.append(f'<g class="anim {name}" style="transform: translate({S.f(Xa)}px, {S.f(Ya)}px)">'
                 f'{S.circle(0, 0, 2.4, fill=S.ACCENT)}</g>')
    # the Sun's motion among the stars: opposite to the stars' slide
    pr = next(p for p in r["pairs"] if p["a"] == fp["a"] and p["b"] == fp["b"])
    st = pr["step_px"]
    ang = math.degrees(math.atan2(-st[1], st[0]))
    b.append(S.arrow_static(ox - 12, oy + 58, ang, 70, S.SUN))
    b.append(S.text(ox - 12 - 70, oy + 84, "the Sun, among the stars · 太阳相对恒星", "nt", "middle"))
    # right column
    X0 = 500
    b.append(S.bilabel(X0, 66, "SOHO / LASCO C3", "SOHO 上的 LASCO C3 日冕仪"))
    b.append(S.bilabel(X0, 106, f"{fa['date']} → {fb['date']}", "相隔 4 天的两帧"))
    b.append(S.circle(X0 + 4, 150, 2.4, fill=S.ACCENT) + S.text(X0 + 14, 154, f"{len(ia)} stars found in both", "nt"))
    b.append(S.text(X0 + 14, 170, f"两帧都找到的 {len(ia)} 颗星", "zh"))
    b.append(S.circle(X0 + 4, 196, 1.2, fill=S.INK_2, extra=' opacity="0.5"') + S.text(X0 + 14, 200, "other sources", "nt"))
    b.append(S.text(X0 + 14, 216, "其他光点", "zh"))
    b.append(S.circle(X0 + 4, 244, 5, stroke=S.SUN, w=1.5) + S.text(X0 + 14, 248, "occulter centre (the Sun)", "nt"))
    b.append(S.text(X0 + 14, 264, "遮光板中心（太阳）", "zh"))
    dpx = math.hypot(*st)
    deg = dpx * r["scale_arcsec_per_px"] / 3600
    b.append(S.text(X0, 312, f"stars slide {dpx:.0f} px = {deg:.2f}°", "nt"))
    b.append(S.text(X0, 328, f"恒星滑过 {dpx:.0f} 像素 = {deg:.2f}°", "zh"))
    b.append(S.text(X0, 354, f"one shift and turn fits them", "nt"))
    b.append(S.text(X0, 370, f"to {pr['rms_px']:.2f} px rms", "nt"))
    b.append(S.text(X0, 386, f"一个平移加转动，偏差 {pr['rms_px']:.2f} 像素", "zh"))
    b.append(S.text(X0, 422, "degrees: from the year itself", "nt"))
    b.append(S.text(X0, 438, "度数由一年的闭合定出（图 3.2c）", "zh"))
    b.append(S.text(24, H - 18, "Pixels as Helioviewer stores them (1024 × 1024, solar north up); the slide is sped up to 4 s.", "nt"))
    return S.doc(H, "\n".join(b), title="Four days of LASCO C3: the stars slide past the occulted Sun",
                 desc="Star positions in two LASCO C3 frames four days apart. The stars found in both slide by about "
                      "four degrees while the occulter, which hides the Sun, stays at the centre.", css="".join(css))


def fig_speed(r) -> str:
    """The Sun's motion per day over the year, from consecutive frames, with the fit and its first harmonic."""
    mod = s2_module()
    fr = r["frames"]
    t = np.array([f["t_d"] for f in fr])
    lam = np.array([f["lambda_deg"] for f in fr])
    mid = (t[1:] + t[:-1]) / 2
    v = np.diff(lam) / np.diff(t)
    p = r["lambda_fit"]["p"]
    tt = np.linspace(0, t[-1], 400)
    dt_ = 0.01

    def speed(pp, x):
        return np.degrees((mod.lambda_model(pp, x + dt_) - mod.lambda_model(pp, x - dt_)) / (2 * dt_))
    full = speed(p, tt)
    p1 = list(p); p1[4] = 0.0
    first = speed(p1, tt)
    H = 500
    L, R, T0, B0 = 84, 690, 70, 400
    xmax, ylo, yhi = 400.0, 0.94, 1.03
    X = lambda d: L + (R - L) * d / xmax
    Y = lambda y: B0 - (B0 - T0) * (y - ylo) / (yhi - ylo)
    b = [S.bilabel(L, 30, "How far the Sun moves among the stars each day, 2020",
                   "2020 年太阳每天在恒星之间移动多远")]
    for y in (0.95, 0.97, 0.99, 1.01, 1.03):
        b.append(S.line(L, Y(y), R, Y(y), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(y) + 4, f"{y:.2f}°", "nt", "end"))
    months = ["Jan", "Apr", "Jul", "Oct", "Jan"]
    for i, d in enumerate((0, 91, 182, 274, 366)):
        b.append(S.line(X(d), B0, X(d), B0 + 4, S.GUIDE_2, w=1.0) + S.text(X(d), B0 + 18, months[i], "nt", "middle"))
    b.append(S.text((L + R) / 2, B0 + 38, "days after 2020-01-01 12 UTC · 2020-01-01 12 UTC 之后的天数", "nt", "middle"))
    pts = " ".join(f"{S.f(X(a))},{S.f(Y(c))}" for a, c in zip(tt, first))
    b.append(f'<polyline points="{pts}" fill="none" stroke="{S.INK_2}" stroke-width="{S.W_LINE}" stroke-dasharray="{S.DASH_ALT}"/>')
    pts = " ".join(f"{S.f(X(a))},{S.f(Y(c))}" for a, c in zip(tt, full))
    b.append(f'<polyline points="{pts}" fill="none" stroke="{S.ACCENT}" stroke-width="{S.W_EMPH}"/>')
    for a, c in zip(mid, v):
        b.append(S.circle(X(a), Y(c), 3.2, fill=S.INK))
    rh = r["rho"]
    vmax, vmin = first.max(), first.min()
    b.append(S.bilabel(X(8), Y(0.958), "dots: our frames, 4 days apart", "点：我们的帧，相隔 4 天", cls="nt"))
    b.append(S.line(X(112), Y(1.026), X(139), Y(1.026), S.ACCENT, w=S.W_EMPH)
             + S.text(X(145), Y(1.026) + 4, "fit: year term + half-year term", "nt"))
    b.append(S.text(X(145), Y(1.026) + 20, "拟合：一年项 + 半年项", "zh"))
    b.append(S.line(X(112), Y(1.0125), X(139), Y(1.0125), S.INK_2, w=S.W_LINE, dash=S.DASH_ALT)
             + S.text(X(145), Y(1.0125) + 4, "year term alone: gives ρ", "nt"))
    b.append(S.text(X(145), Y(1.0125) + 20, "只取一年项：给出 ρ", "zh"))
    b.append(S.text(R, Y(0.947), f"ρ₁ = {vmax:.4f} / {vmin:.4f} = {rh['rho1']:.4f} ± {rh['srho']:.4f}", "lb", "end"))
    b.append(S.text(24, H - 18, f"Degrees from the year's own closure ({r['scale_arcsec_per_px']:.2f}″ per pixel); "
                                f"bound used: ρ < {r['statement']['rho_hi'] if 'statement' in r else round(rh['rho_hi'], 3)}.", "nt"))
    return S.doc(H, "\n".join(b), title="The Sun's daily motion among the stars through 2020, from LASCO C3",
                 desc="Daily motion of the Sun along its path, from 99 pairs of consecutive LASCO C3 frames, with the "
                      "fitted law: a yearly term, fastest in early January and slowest in early July, plus a half-year "
                      "term. The ratio of fastest to slowest of the yearly term is rho.")


def fig_year(r) -> str:
    """Top: the Sun's offset from its place among the first frames' stars a year later -> P.
    Bottom: its distance from the fitted great circle, with the half-year wave."""
    mod = s2_module()
    sc = r["scale_arcsec_per_px"] / 3600
    clo = r["closure"]["pairings"]
    t = np.array([f["t_d"] for f in r["frames"]])
    beta = np.array([f["beta_arcsec"] for f in r["frames"]])
    iv = r["interval"]
    st = r.get("statement", {"P_lo_d": round(iv["P_lo_d"], 2), "P_hi_d": round(iv["P_hi_d"], 2)})
    H = 720
    L, R = 84, 690
    # top panel
    T0, B0 = 76, 300
    xlo, xhi, ylo, yhi = 358.0, 374.0, -8.0, 8.0
    X = lambda d: L + (R - L) * (d - xlo) / (xhi - xlo)
    Y = lambda y: B0 - (B0 - T0) * (y - ylo) / (yhi - ylo)
    b = [S.bilabel(L, 30, "A year later, the Sun is back among the same stars",
                   "一年之后，太阳回到同一批恒星之间")]
    b.append(f'<rect x="{S.f(X(st["P_lo_d"]))}" y="{T0}" width="{S.f(X(st["P_hi_d"]) - X(st["P_lo_d"]))}" '
             f'height="{B0 - T0}" fill="{S.ACCENT}" opacity="0.12"/>')
    for y in (-8, -4, 0, 4, 8):
        b.append(S.line(L, Y(y), R, Y(y), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(y) + 4, f"{y:+d}°" if y else "0", "nt", "end"))
    for d in range(358, 375, 2):
        b.append(S.line(X(d), B0, X(d), B0 + 4, S.GUIDE_2, w=1.0) + S.text(X(d), B0 + 18, str(d), "nt", "middle"))
    b.append(S.text((L + R) / 2, B0 + 36, "days between the two frames · 两帧相隔的天数", "nt", "middle"))
    xs = np.array([t[c["L"]] - t[c["E"]] for c in clo])
    us = np.array([c["u_px"] * sc for c in clo])
    k, c0 = np.polyfit(xs, us, 1)
    P = r["closure"]["P_d"]
    b.append(S.line(X(xlo), Y(k * xlo + c0), X(xhi), Y(k * xhi + c0), S.ACCENT, w=S.W_LINE))
    for x_, u_ in zip(xs, us):
        b.append(S.circle(X(x_), Y(u_), 4, fill=S.ACCENT))
    b.append(S.line(X(P), Y(0) - 26, X(P), Y(0) + 26, S.INK, w=1.2))
    b.append(S.text(X(P) + 8, Y(0) + 40, f"P = {P:.3f} d", "lb"))
    b.append(S.text(X(st["P_lo_d"]) + 4, T0 + 16, f"interval {st['P_lo_d']}–{st['P_hi_d']} d · 区间", "nt"))
    b.append(S.bilabel(X(359), Y(6.4), "the Sun's offset along its path from its", "太阳沿路径方向相对首批帧中位置的偏移", cls="nt"))
    b.append(S.text(X(359), Y(6.4) + 32, "place in the first frames of 2020", "nt"))
    # bottom panel
    T1, B1 = 400, 620
    Yb = lambda y: (T1 + B1) / 2 - (B1 - T1) / 2 * y / 450.0
    Xb = lambda d: L + (R - L) * d / 400.0
    b.append(S.bilabel(L, T1 - 28, "Its distance from one great circle, in arcseconds", "它离同一个大圆的距离（角秒）"))
    for y in (-400, -200, 0, 200, 400):
        b.append(S.line(L, Yb(y), R, Yb(y), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Yb(y) + 4, f"{y:+d}″" if y else "0", "nt", "end"))
    for yv in (-360, 360):
        b.append(S.line(L, Yb(yv), R, Yb(yv), S.ALT, w=1.0, dash=S.DASH_ALT))
    b.append(S.text(R, Yb(360) - 6, "0.1° (pass condition) · 0.1°（通过条件）", "nt", "end"))
    months = ["Jan", "Apr", "Jul", "Oct", "Jan"]
    for i, d in enumerate((0, 91, 182, 274, 366)):
        b.append(S.line(Xb(d), B1, Xb(d), B1 + 4, S.GUIDE_2, w=1.0) + S.text(Xb(d), B1 + 18, months[i], "nt", "middle"))
    n_gc = mod.GC_LAST + 1
    hy = mod.half_year_fit(t[:n_gc], beta[:n_gc])
    tt = np.linspace(0, t[n_gc - 1], 300)
    wave = beta[:n_gc] - hy["resid"]                    # the fitted wave at the frames
    P_sa = hy["P_sa_d"]
    Asin, Acos = np.linalg.lstsq(np.c_[np.ones(n_gc), np.sin(2 * math.pi * t[:n_gc] / P_sa), np.cos(2 * math.pi * t[:n_gc] / P_sa)],
                                 wave, rcond=None)[0][1:]
    c00 = np.mean(wave - Asin * np.sin(2 * math.pi * t[:n_gc] / P_sa) - Acos * np.cos(2 * math.pi * t[:n_gc] / P_sa))
    curve = c00 + Asin * np.sin(2 * math.pi * tt / P_sa) + Acos * np.cos(2 * math.pi * tt / P_sa)
    pts = " ".join(f"{S.f(Xb(a))},{S.f(Yb(c))}" for a, c in zip(tt, curve))
    b.append(f'<polyline points="{pts}" fill="none" stroke="{S.ACCENT}" stroke-width="{S.W_EMPH}"/>')
    for a, c in zip(t[:n_gc], beta[:n_gc]):
        b.append(S.circle(Xb(a), Yb(c), 3.0, fill=S.INK))
    gc = r["great_circle"]
    b.append(S.text(R, B1 - 10, f"half-year wave {gc['half_year']['A_arcsec']:.0f}″, period {gc['half_year']['P_sa_d']:.0f} d; "
                                f"left over ≤ {gc['b_max_after_half_year_deg']:.3f}°", "nt", "end"))
    b.append(S.text(24, H - 34, f"Bottom: one great circle alone leaves {gc['b_max_literal_deg']:.3f}°, just over the pre-set 0.1°; "
                                "the half-year wave is then removed, as for λ.", "nt"))
    b.append(S.text(24, H - 16, f"下图：只用一个大圆时最大距离 {gc['b_max_literal_deg']:.3f}°，略超事先定的 0.1°；"
                                "再像对 λ 一样去掉半年波。", "zh"))
    return S.doc(H, "\n".join(b), title="The year from the stars, and the great circle",
                 desc="Top: for frames a year apart, the Sun's offset along its path from its place among the same "
                      "stars, against the days between them; it is zero after the sidereal year P. Bottom: the Sun's "
                      "distance from one fitted great circle over 2020, with a half-year wave of about 250 arcseconds.")


def main():
    r = json.loads(RES.read_text(encoding="utf-8"))
    for name, svg in (("3-2a-lasco-four-days.svg", fig_four_days(r)), ("3-2b-sun-speed-2020.svg", fig_speed(r)),
                      ("3-2c-year-and-great-circle.svg", fig_year(r))):
        (OUT / name).write_text(svg, encoding="utf-8")
        print(name, len(svg.encode()), "bytes")


if __name__ == "__main__":
    main()
