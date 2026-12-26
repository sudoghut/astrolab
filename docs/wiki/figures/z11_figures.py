"""Figures for Study 014 (z11) wiki sections 1, 2, 4, 5, 6, 7 and 10 (section 3: z11_section3.py).

Run from the repository root:  python docs/wiki/figures/z11_figures.py
Writes docs/wiki/figures/z11/*.svg. Numbers come from the study's committed results
(studies/014-z11-sky-geometry-and-time/results/*.json) and, for the year-long animations, from the
same 1900 Horizons longitudes as figure 3.2 (guarded fetch, cached).
Design rules: design/031-plan_wiki-figure-design-language-and-animated-svg-figures.md.
"""
from __future__ import annotations

import json
import math
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import figstyle as S  # noqa: E402
from z11_section3 import MONTHS_EN, MONTHS_ZH, sun_longitudes  # noqa: E402

OUT = HERE / "z11"
RES = ROOT / "studies" / "014-z11-sky-geometry-and-time" / "results"
BOX = "#111A2C"  # box fill on the plate (one step lighter than PLATE)


def load(name):
    return json.loads((RES / name).read_text(encoding="utf-8"))


def box(x, y, w, h, stroke=S.GUIDE_2, sw=S.W_LINE):
    return (f'<rect x="{S.f(x)}" y="{S.f(y)}" width="{S.f(w)}" height="{S.f(h)}" rx="10" fill="{BOX}" '
            f'stroke="{stroke}" stroke-width="{sw}"/>')


# ---------------------------------------------------------------------------------------------- 1
def fig_route(dist) -> str:
    """1: the chapter's chain of reasoning, from three kinds of input to the distance."""
    W, H = 206, 86
    cols = (24, 262, 492)

    def node(x, y, tag, en, zh, val, stroke=S.GUIDE_2, sw=S.W_LINE):
        return (box(x, y, W, H, stroke, sw) + S.text(x + 14, y + 20, tag, "nt")
                + S.inline(x + 14, y + 42, en, zh, cls="lb") + S.text(x + 14, y + 66, val, "nt tab"))

    lo, hi = dist["statement_lo_mkm"], dist["statement_hi_mkm"]
    body = [
        node(cols[0], 28, "OBSERVATION · 观测 · §3.3, §4.4", "Star loops", "恒星小圈", "κ ≈ 20.05″ (telescope 望远镜)"),
        node(cols[0], 140, "LAB LAW · 实验室定律 · §2", "Speed of light", "光速", "c = 299 792 km/s"),
        node(cols[0], 252, "OBSERVATION · 观测 · §3.2", "The year", "恒星年", "P = 365.335 d; ρ = 1.069"),
        node(cols[1], 84, "MATHEMATICS · 数学 · §4, §5", "Earth's velocity", "地球速度", "K = κ · c ≈ 29 km/s"),
        node(cols[2], 168, "RESULT · 结果 · §6", "Earth–Sun distance", "日地距离",
             f"{lo:.1f}–{hi:.1f} million km 百万千米", stroke=S.ACCENT, sw=S.W_EMPH),
    ]
    # connectors: from the right edge of a box to the left edge of the next
    for (x1, y1), (x2, y2) in (((cols[0] + W, 71), (cols[1], 117)), ((cols[0] + W, 183), (cols[1], 137)),
                               ((cols[1] + W, 127), (cols[2], 199)), ((cols[0] + W, 295), (cols[2], 221))):
        mx = (x1 + x2) / 2
        body.append(f'<path d="M{x1} {y1} C{mx} {y1} {mx} {y2} {x2 - 2} {y2}" fill="none" stroke="{S.INK_2}" '
                    f'stroke-width="{S.W_LINE}" marker-end="url(#ah-ink)"/>')
    body.append(S.text(cols[2], 290, "r̄ = (P / 2π) · K (1 − s²)", "lb tab"))
    body.append(S.text(cols[2], 310, "for a circle: r = v P / 2π", "nt tab"))
    body.append(S.text(cols[2], 326, "圆轨道时：r = v P / 2π", "nt"))
    return S.doc(352, "\n".join(body),
                 title="The chapter's route from clocks, angles and the speed of light to the Sun's distance",
                 desc=("Flow diagram: the size of every star's yearly loop (observed) and the laboratory speed of "
                       "light give the Earth's speed of about 30 km/s; that speed and the length of the year give "
                       f"the Earth-Sun distance, {lo:.1f} to {hi:.1f} million km."))


# ---------------------------------------------------------------------------------------------- 2
def fig_angles() -> str:
    """2: an angle in radians is arc length over distance; the units used in the chapter."""
    ox, oy, d, th = 56.0, 236.0, 300.0, 24.0
    ex, ey = S.polar(ox, oy, d, th)
    body = [S.line(ox, oy, ox + d + 20, oy, S.GUIDE_2, w=S.W_LINE),
            S.line(ox, oy, ex, ey, S.GUIDE_2, w=S.W_LINE)]
    # the arc s at distance d
    body.append(f'<path d="M{S.f(ox + d)} {S.f(oy)} A{d} {d} 0 0 0 {S.f(ex)} {S.f(ey)}" fill="none" '
                f'stroke="{S.ACCENT}" stroke-width="{S.W_EMPH}"/>')
    ax, ay = S.polar(ox, oy, 54, th / 2)
    body.append(f'<path d="M{S.f(ox + 44)} {S.f(oy)} A44 44 0 0 0 {S.f(S.polar(ox, oy, 44, th)[0])} '
                f'{S.f(S.polar(ox, oy, 44, th)[1])}" fill="none" stroke="{S.INK}" stroke-width="{S.W_LINE}"/>')
    body.append(S.text(ax + 6, ay + 5, "θ", "lb"))
    body.append(S.circle(ox, oy, 3, fill=S.INK))
    body.append(S.inline(ox + d / 2, oy + 24, "d: distance", "距离", anchor="middle", cls="nt"))
    sx, sy = S.polar(ox, oy, d + 14, th / 2)
    body.append(S.inline(sx, sy + 4, "s: arc", "弧长", cls="nt"))
    body.append(S.text(ox, 54, "θ (radians) = s / d", "num"))
    body.append(S.text(ox, 76, "角度（弧度）= 弧长 ÷ 距离；对小角度也是短弦 ÷ 距离", "nt"))
    rx = 452
    rows = [("full turn · 一整圈", "360° = 2π rad"), ("1 degree · 1 度", "1° = 60′ = 3600″"),
            ("1 radian · 1 弧度", "1 rad = 206 265″"), ("the loop of §3.3 · 小圈", "κ = 20.05″ = 9.72 × 10⁻⁵ rad")]
    body.append(S.line(rx - 16, 96, rx - 16, 290, S.GUIDE, w=S.W_GUIDE))
    for i, (lab, val) in enumerate(rows):
        y = 112 + i * 48
        body.append(S.text(rx, y, lab, "nt"))
        body.append(S.text(rx, y + 20, val, "lb tab"))
    return S.doc(316, "\n".join(body),
                 title="An angle in radians is arc length divided by distance",
                 desc=("Diagram of an angle theta at a point, a distance d and the arc s it spans: theta in radians "
                       "is s over d. A table gives 360 degrees as 2 pi radians, 1 degree as 3600 arcseconds, "
                       "1 radian as 206 265 arcseconds and 20.5 arcseconds as 9.94e-5 radians."))


# --------------------------------------------------------------------------------------------- 4.1
def _person(x, y, running=False) -> str:
    """Minimal figure: head, body, arms, legs; y is the feet."""
    k = S.INK_2
    if not running:
        return (S.circle(x, y - 64, 7, stroke=k, w=S.W_EMPH) + S.line(x, y - 56, x, y - 24, k, w=S.W_EMPH)
                + S.line(x, y - 24, x - 8, y, k, w=S.W_EMPH) + S.line(x, y - 24, x + 8, y, k, w=S.W_EMPH)
                + S.line(x, y - 48, x + 10, y - 66, k, w=S.W_EMPH))
    return (S.circle(x + 8, y - 62, 7, stroke=k, w=S.W_EMPH) + S.line(x + 6, y - 54, x - 4, y - 24, k, w=S.W_EMPH)
            + S.line(x - 4, y - 24, x - 22, y - 6, k, w=S.W_EMPH) + S.line(x - 4, y - 24, x + 12, y, k, w=S.W_EMPH)
            + S.line(x + 3, y - 46, x + 22, y - 60, k, w=S.W_EMPH) + S.line(x + 3, y - 46, x - 14, y - 36, k, w=S.W_EMPH))


def _umbrella(x, y, tilt_deg) -> str:
    """Canopy centred at (x, y), tilted forward (to the right) by tilt_deg."""
    return (f'<g transform="translate({S.f(x)} {S.f(y)}) rotate({S.f(tilt_deg)})">'
            f'<path d="M-30 0 A30 22 0 0 1 30 0 Z" fill="{S.GUIDE_2}" stroke="{S.INK_2}" stroke-width="{S.W_LINE}"/>'
            f'{S.line(0, 0, 0, 24, S.INK_2, w=S.W_LINE)}</g>')


def fig_rain() -> str:
    """4.1: rain falling straight down; for a runner it arrives slanting from ahead."""
    H, slope, T = 60.0, 0.5, 0.9          # rain tile height, runner speed / rain speed, s per tile
    tilt = math.degrees(math.atan(slope))
    css, body = "", []
    panels = ((24, "Standing still", "站着不动", 0.0), (372, "Running →", "向右奔跑", slope))
    for i, (x0, en, zh, sl) in enumerate(panels):
        w, top, bot = 324.0, 70.0, 300.0
        px = x0 + w / 2 + (10 if sl else 0)
        # sheltered region under the umbrella (rain arrives along (-sl, 1) direction reversed)
        ux, uy = px + (14 if sl else 0), 196.0
        shadow = (f"M{S.f(ux - 30)} {S.f(uy)} L{S.f(ux + 30)} {S.f(uy)} "
                  f"L{S.f(ux + 30 - sl * (bot - uy))} {S.f(bot)} L{S.f(ux - 30 - sl * (bot - uy))} {S.f(bot)} Z")
        body.append(f'<clipPath id="pn{i}"><rect x="{x0}" y="{top}" width="{w}" height="{bot - top}"/></clipPath>'
                    f'<mask id="sh{i}"><rect x="{x0}" y="{top}" width="{w}" height="{bot - top}" fill="#fff"/>'
                    f'<path d="{shadow}" fill="#000"/><circle cx="{S.f(ux)}" cy="{S.f(uy)}" r="30" fill="#000"/></mask>')
        streaks = []
        for col in range(int((w + 160) / 15)):
            cx = x0 - 80 + col * 15
            for row in range(-1, int((bot - top) / H) + 2):
                cy = top + row * H + ((col % 2) * 31 + (col * 7) % 3 * 9)
                streaks.append(S.line(cx, cy, cx - sl * 12, cy + 12, S.INK_2, w=S.W_GUIDE))
        dx = -sl * H
        css += (f"@keyframes rain{i} {{ from {{ transform: translate(0px, 0px); }} to {{ transform: translate({S.f(dx)}px, {H:g}px); }} }}\n"
                f".rain{i} {{ animation: rain{i} {T:g}s linear infinite; }}\n")
        body.append(f'<g clip-path="url(#pn{i})"><g mask="url(#sh{i})"><g class="anim rain{i}">{"".join(streaks)}</g></g></g>')
        body.append(S.line(x0, bot, x0 + w, bot, S.GUIDE_2, w=S.W_LINE))
        body.append(_person(px, bot, running=bool(sl)))
        body.append(_umbrella(ux, uy, tilt if sl else 0))
        body.append(S.bilabel(x0, 34, en, zh, cls="lb", gap=18))
    # the runner's own velocity, under the running panel
    rx0 = 372 + 324 / 2 + 10
    body.append(S.arrow_static(rx0 - 26, 318, 0, 52, S.EARTH, w=S.W_EMPH))
    body.append(S.text(rx0 + 34, 322, "your velocity 你的速度", "nt"))
    # every arrow is a velocity: the rain's, yours reversed, and the rain's relative to you
    vx, vy, ur = 590.0, 346.0, 64.0
    vr = ur * slope
    body.append(S.arrow_static(vx, vy, -90, ur, S.INK_2))
    body.append(S.arrow_static(vx, vy + ur, 180, vr, S.EARTH))
    ex, ey = vx - vr, vy + ur
    L = math.hypot(vr, ur)
    body.append(S.line(vx, vy, ex + 3 * vr / L, ey - 3 * ur / L, S.ACCENT, w=S.W_EMPH, head="accent"))
    body.append(S.text(vx + 10, vy + 26, "rain's velocity", "nt"))
    body.append(S.text(vx + 10, vy + 42, "雨的速度", "nt"))
    body.append(S.text(vx - vr / 2, vy + ur + 20, "− your velocity 减去你的速度", "nt", "middle"))
    body.append(S.text(vx - vr / 2 - 14, vy + 22, "rain relative to you", "nt", "end"))
    body.append(S.text(vx - vr / 2 - 14, vy + 38, "雨相对于你的速度", "nt", "end"))
    body.append(S.text(24, 342, "Nothing about the rain changed; your motion changed", "nt"))
    body.append(S.text(24, 358, "the direction it comes from, relative to you.", "nt"))
    body.append(S.text(24, 378, "雨本身没变；是你的运动改变了它相对你而来的方向。", "nt"))
    body.append(S.text(24, 400, "Arrows are velocities: they point the way things move.", "nt"))
    body.append(S.text(24, 416, "箭头都是速度：指向东西运动的方向。", "nt"))
    body.append(S.text(24, 442, "Starlight does the same (§4.2).  星光也一样（§4.2）。", "lb"))
    return S.doc(462, "\n".join(body), css=css,
                 title="Rain seen by someone standing still and by someone running",
                 desc=("Animation in two panels: rain falls straight down on a person standing still with an upright "
                       "umbrella; for a person running to the right the same rain arrives slanting from ahead and the "
                       "umbrella is tilted forward. An arrow under the runner shows the runner's velocity. A small "
                       "vector diagram, in which every arrow is a velocity, shows the rain's velocity plus the runner's "
                       "velocity reversed, giving the rain's velocity relative to the runner."))


# --------------------------------------------------------------------------------------------- 4.2
def _right_angle(x, y, ux, uy, wx, wy, k=8):
    """Small square at (x, y) between screen unit directions u and w."""
    return (f'<path d="M{S.f(x + ux * k)} {S.f(y + uy * k)} L{S.f(x + ux * k + wx * k)} {S.f(y + uy * k + wy * k)} '
            f'L{S.f(x + wx * k)} {S.f(y + wy * k)}" fill="none" stroke="{S.INK_2}" stroke-width="{S.W_GUIDE}"/>')


def _arc(cx, cy, r, a0, a1, col):
    p0, p1 = S.polar(cx, cy, r, a0), S.polar(cx, cy, r, a1)
    return (f'<path d="M{S.f(p0[0])} {S.f(p0[1])} A{r} {r} 0 0 0 {S.f(p1[0])} {S.f(p1[1])}" fill="none" '
            f'stroke="{col}" stroke-width="{S.W_LINE}"/>')


def fig_vectors() -> str:
    """4.2a: every arrow a velocity. A -> P: the light's velocity -c n; P -> O: the observer's velocity reversed, -v;
    A -> O: the light relative to the observer, entering the eye at O. The star is seen back along OA."""
    c, v, th = 210.0, 94.0, 62.0
    ox, oy = 70.0, 340.0                        # O: the observer's eye
    px, py = ox + v, oy                         # P = O + v
    ax, ay = S.polar(px, py, c, th)             # A = P + c n
    fx, fy = S.polar(px, py, -v * math.cos(math.radians(th)), th)   # F = P - v cos(theta) n
    app = math.degrees(math.atan2(oy - ay, ax - ox))
    body = []
    # where the star is, and where it is seen
    tx_, ty_ = S.polar(ox, oy, 320, th)
    gx, gy = S.polar(ox, oy, 330, app)
    body.append(S.line(ox, oy, tx_, ty_, S.INK_2, w=S.W_GUIDE, dash=S.DASH_GUIDE))
    body.append(S.line(ax, ay, gx, gy, S.ACCENT, w=S.W_GUIDE, dash=S.DASH_GUIDE))
    body.append(S.star_icon(tx_, ty_, 9))
    body.append(S.text(tx_ + 14, ty_ + 5, "the star 恒星", "nt"))
    body.append(S.star_icon(gx, gy, 9, col=S.ACCENT))
    body.append(S.text(gx + 14, gy + 1, "seen here", "nt"))
    body.append(S.text(gx + 14, gy + 17, "看到的位置", "nt"))
    # the three velocity arrows, head to tail
    body.append(S.line(ax, ay, px, py, S.INK, w=S.W_LINE, head="white"))
    body.append(S.line(px, py, ox + 3, oy, S.EARTH, w=S.W_LINE, head="earth"))
    body.append(S.line(ax, ay, ox, oy, S.ACCENT, w=S.W_EMPH, head="accent"))
    body.append(S.circle(ox, oy, 4, fill=S.INK))
    lx, ly = S.polar(px, py, c * 0.5, th)
    body.append(S.text(lx + 12, ly + 4, "−c n", "lb"))
    body.append(S.text((ox + px) / 2, oy - 10, "−v", "lb", "middle"))
    mx, my = S.polar(ox, oy, 130, app)
    body.append(S.text(mx - 8, my + 2, "−c n − v", "lb", "end"))
    body.append(S.text(ax + 8, ay - 6, "A", "lb"))
    body.append(S.text(px + 12, py + 16, "P", "lb"))
    body.append(S.text(ox - 10, oy - 6, "O", "lb", "end"))
    body.append(S.text(ox - 10, oy + 20, "eye 眼睛", "nt", "end"))
    # F and the right angle; theta at P between n and v (v points along +x)
    body.append(S.line(px, py, fx, fy, S.INK_2, w=S.W_GUIDE, dash=S.DASH_GUIDE))
    body.append(S.line(fx, fy, ox, oy, S.INK_2, w=S.W_GUIDE, dash="3 3"))
    nl = (math.cos(math.radians(th)), -math.sin(math.radians(th)))
    wl = math.hypot(ox - fx, oy - fy)
    body.append(_right_angle(fx, fy, nl[0], nl[1], (ox - fx) / wl, (oy - fy) / wl))
    body.append(S.text(fx + 4, fy + 18, "F", "lb", "middle"))
    body.append(S.text((fx + ox) / 2 + 4, (fy + oy) / 2 + 20, "v sin θ", "nt tab"))
    body.append(S.line(px, py, px + 44, py, S.INK_2, w=S.W_GUIDE, dash="3 3"))
    body.append(_arc(px, py, 28, 0, th, S.INK_2))
    qx, qy = S.polar(px, py, 40, th / 2)
    body.append(S.text(qx, qy + 5, "θ", "lb", "middle"))
    body.append(_arc(ox, oy, 70, app, th, S.ACCENT))
    qx, qy = S.polar(ox, oy, 82, (app + th) / 2)
    body.append(S.text(qx, qy + 5, "δ", "lb", "middle"))
    # the observer's own velocity, drawn apart
    body.append(S.arrow_static(ox, oy + 72, 0, v, S.EARTH, w=S.W_EMPH))
    body.append(S.text(ox + v + 10, oy + 76, "v: the observer's velocity 观测者的速度", "nt"))
    rx = 440
    body.append(S.text(rx, 46, "tan δ = v sin θ / (c + v cos θ)", "num"))
    en = ["Every arrow is a velocity: it points the", "way something moves; its length is the speed.",
          "AP = −c n: the light from the star.", "PO = −v: the observer's velocity, reversed.",
          "AO = −c n − v: the light relative to the", "observer, entering the eye at O. The star",
          "is seen back along OA, tilted by δ toward v.", "AF = c + v cos θ, FO = v sin θ; right angle F."]
    zh = ["每支箭头都是速度：指向运动的方向，", "长度是速率。AP = −c n：从恒星射来的光。", "PO = −v：观测者的速度，反过来。",
          "AO = −c n − v：光相对于观测者的速度，", "在 O 射入眼睛。恒星沿 OA 往回看到，", "向 v 偏转了 δ。",
          "AF = c + v cos θ，FO = v sin θ；F 处是直角。"]
    y = 76
    for t in en:
        body.append(S.text(rx, y, t, "nt"))
        y += 16
    y += 6
    for t in zh:
        body.append(S.text(rx, y, t, "nt"))
        y += 16
    y += 10
    body.append(S.text(rx, y, "Not to scale: v is drawn ≈ 0.45 c; the", "nt"))
    body.append(S.text(rx, y + 16, "data allow at most 1.2 × 10⁻⁴ c (text).", "nt"))
    body.append(S.text(rx, y + 32, "不按比例：v 画成约 0.45 c；数据只允许", "nt"))
    body.append(S.text(rx, y + 48, "它至多 1.2 × 10⁻⁴ c（见正文）。", "nt"))
    return S.doc(440, "\n".join(body),
                 title="The apparent direction of a star seen by a moving observer",
                 desc=("Velocity diagram in which every arrow is a velocity. From A, the light's velocity minus c n runs to P; "
                       "from P, the observer's velocity reversed, minus v, runs to O, the eye; their sum, from A to O, is the "
                       "light's velocity relative to the observer. The star is seen back along OA, tilted by delta from its "
                       "true direction toward v. F is the foot of the perpendicular from O onto line AP, so AFO is a right "
                       "triangle with AF = c + v cos theta and FO = v sin theta. Not to scale: v/c is drawn at least 3600 "
                       "times too large."))


def fig_largest_tilt() -> str:
    """4.2b: A -> P is the light (fixed); P -> O is -v, so O runs on a circle of radius v about P; the tilt at A is
    largest when AO touches the circle."""
    ax, ay, c, v = 50.0, 230.0, 300.0, 135.0
    px, py = ax + c, ay
    dmax = math.degrees(math.asin(v / c))
    L = math.sqrt(c * c - v * v)
    ox, oy = S.polar(ax, ay, L, dmax)
    body = [S.circle(px, py, v, stroke=S.GUIDE_2, w=S.W_LINE, dash=S.DASH_GUIDE)]
    body.append(S.text(px, py + v + 22, "O can be anywhere on this circle (radius v)", "nt", "middle"))
    body.append(S.text(px, py + v + 38, "O 可以在这个圆上任何位置（半径 v）", "nt", "middle"))
    for phi in (200.0, 150.0, 90.0, 35.0):
        qx, qy = S.polar(px, py, v, phi)
        body.append(S.line(ax, ay, qx, qy, S.INK_2, w=S.W_GUIDE, dash="3 4"))
        body.append(S.circle(qx, qy, 3, fill=S.INK_2))
    body.append(S.line(ax, ay, px, py, S.INK, w=S.W_LINE, head="white"))
    body.append(S.line(px, py, ox, oy, S.EARTH, w=S.W_LINE, head="earth"))
    body.append(S.line(ax, ay, ox, oy, S.ACCENT, w=S.W_EMPH, head="accent"))
    body.append(S.text(ax - 8, ay + 18, "A", "lb", "end"))
    body.append(S.text(px + 6, py + 20, "P", "lb"))
    body.append(S.text(ox - 4, oy - 12, "O", "lb", "middle"))
    body.append(S.text((ax + px) / 2, ay + 20, "−c n, length c", "nt", "middle"))
    body.append(S.text(px + 14, py - 30, "−v, length v", "nt"))
    mx, my = S.polar(ax, ay, L * 0.55, dmax)
    body.append(S.text(mx - 6, my - 10, "√(c² − v²)", "nt", "end"))
    ux, uy = (ax - ox) / L, (ay - oy) / L
    wx, wy = (px - ox) / v, (py - oy) / v
    body.append(_right_angle(ox, oy, ux, uy, wx, wy, k=10))
    body.append(_arc(ax, ay, 70, 0, dmax, S.ACCENT))
    qx, qy = S.polar(ax, ay, 90, dmax / 2)
    body.append(S.text(qx, qy + 5, "δ_max", "lb", "middle"))
    rx = 500
    body.append(S.text(rx, 52, "sin δ_max = v / c", "num"))
    en = ["The light's arrow AP is fixed;", "the observer's velocity turns,", "so O runs round the circle.",
          "The tilt is largest when AO", "just touches the circle: right", "angle at O, hypotenuse AP = c,",
          "and PO = v opposite δ_max."]
    zh = ["光的箭头 AP 不变；观测者的", "速度在转，所以 O 沿圆周移动。", "AO 恰好与圆相切时偏转最大：", "O 处是直角，斜边 AP = c，",
          "PO = v 是 δ_max 的对边。"]
    y = 86
    for t in en:
        body.append(S.text(rx, y, t, "nt"))
        y += 16
    y += 8
    for t in zh:
        body.append(S.text(rx, y, t, "nt"))
        y += 16
    body.append(S.text(rx, y + 14, "Not to scale (v ≈ 0.45 c).", "nt"))
    body.append(S.text(rx, y + 30, "不按比例（v 约画成 0.45 c）。", "nt"))
    return S.doc(420, "\n".join(body),
                 title="The largest tilt: the light's relative velocity touches the circle of possible velocities",
                 desc=("Every arrow is a velocity. The light's velocity runs from A to P with length c; the observer's "
                       "velocity reversed runs from P to O with length v, so as the observer's velocity turns, O runs on a "
                       "dashed circle of radius v about P. Faint lines from A show smaller tilts. The tilt at A is largest "
                       "when AO touches the circle; there the angle at O is a right angle, AP = c is the hypotenuse and "
                       "PO = v is opposite the angle, so sin of the largest tilt is v / c. Not to scale."))


# --------------------------------------------------------------------------------------------- 5.3
PROGRAMMES = [  # (key in results, label en, label zh)
    ("Spencer Jones, Cookson floating zenith telescope 1911-36", "Spencer Jones, zenith tel. 1911–36", "浮动天顶仪"),
    ("Spencer Jones, radial velocities 1906-08", "Spencer Jones, radial velocities 1906–08", "视向速度"),
    ("Morgan, USNO transit 1908-25", "Morgan, USNO 1908–25", "子午环"),
    ("Guinot, Paris astrolabe 1956-61", "Guinot, Paris astrolabe 1956–61", "等高仪"),
    ("Sevarlic, Belgrade zenith telescope 1949-57", "Ševarlić, Belgrade 1949–57", "天顶仪"),
    ("Kulikov, Pulkovo zenith telescope 1915-29", "Kulikov, Pulkovo 1915–29", "普尔科沃"),
    ("Romanskaja, Pulkovo zenith telescope 1929-41", "Romanskaja, Pulkovo 1929–41", "普尔科沃"),
    ("Struve 1840-42, re-reduced by Vashchilina", "Struve 1840–42, re-reduced", "重新归算"),
    ("Chandler 1903, mean of 43 determinations", "Chandler 1903, mean of 43", "43 个平均"),
]


def fig_kappa(dist) -> str:
    """5.3: the ten determinations of kappa, the safe interval and why the floor is needed."""
    k = dist["kappa"]
    x0, x1, lo, hi = 330.0, 690.0, 20.43, 20.62

    def X(v):
        return x0 + (v - lo) / (hi - lo) * (x1 - x0)

    rows = [("Doolittle 1889–1911 (main value)", "主值", k["primary_arcsec"], True)]
    rows += sorted(((en, zh, k["floor_set"][key], False) for key, en, zh in PROGRAMMES), key=lambda r: -r[2])
    y0, dy = 92.0, 27.0
    ybot = y0 + dy * (len(rows) - 1) + 18
    body = [f'<rect x="{S.f(X(k["lo_arcsec"]))}" y="{y0 - 22}" width="{S.f(X(k["hi_arcsec"]) - X(k["lo_arcsec"]))}" '
            f'height="{S.f(ybot - y0 + 22)}" fill="{S.ACCENT}" fill-opacity="0.10" stroke="{S.ACCENT}" '
            f'stroke-width="{S.W_GUIDE}"/>']
    body.append(S.text(X(k["lo_arcsec"]) + 6, y0 - 30, f"safe interval 稳妥区间 {k['lo_arcsec']:.3f}–{k['hi_arcsec']:.3f}″",
                       "lb tab"))
    for v in (20.45, 20.50, 20.55, 20.60):
        body.append(S.line(X(v), ybot, X(v), ybot + 5, S.INK_2, w=S.W_GUIDE))
        body.append(S.text(X(v), ybot + 20, f"{v:.2f}″", "nt tab", "middle"))
    body.append(S.line(x0, ybot, x1, ybot, S.GUIDE_2, w=S.W_GUIDE))
    sigma = k["sigma_arcsec"]
    for i, (en, zh, val, main) in enumerate(rows):
        y = y0 + i * dy
        body.append(S.line(x0, y, x1, y, S.GUIDE, w=S.W_GUIDE, extra=' stroke-opacity="0.5"'))
        body.append(S.inline(24, y + 4, en, zh, cls="lb" if main else "nt"))
        if main:
            body.append(S.line(X(val - 5 * sigma), y, X(val + 5 * sigma), y, S.ACCENT, w=4))
            body.append(S.circle(X(val), y, 5.5, fill=S.ACCENT))
        else:
            body.append(S.circle(X(val), y, 4, fill=S.INK))
        if en.startswith("Kulikov"):
            kul = 5 * 1.4826 * 0.0021
            body.append(S.line(X(val - kul), y, X(val + kul), y, S.ALT, w=S.W_LINE, dash=S.DASH_ALT))
            body.append(S.line(X(val - kul), y - 5, X(val - kul), y + 5, S.ALT, w=S.W_LINE))
            body.append(S.line(X(val + kul), y - 5, X(val + kul), y + 5, S.ALT, w=S.W_LINE))
    today = 20.4955
    body.append(S.line(X(today), y0 - 14, X(today), ybot, S.INK_2, w=S.W_LINE, dash="4 3"))
    body.append(S.text(X(today) - 6, ybot + 44, "today's value 20.4955″ (comparison only · 仅作对照)", "nt tab", "end"))
    body.append(S.line(X(today), ybot + 26, X(today), ybot + 32, S.INK_2, w=S.W_GUIDE))
    # floor: the largest difference from Doolittle
    fy = ybot + 64
    body.append(S.line(X(k["primary_arcsec"] - k["floor_arcsec"]), fy, X(k["primary_arcsec"]), fy, S.INK, w=S.W_LINE))
    for v in (k["primary_arcsec"] - k["floor_arcsec"], k["primary_arcsec"]):
        body.append(S.line(X(v), fy - 5, X(v), fy + 5, S.INK, w=S.W_LINE))
    body.append(S.text(X(k["primary_arcsec"]) + 10, fy + 5, f"floor 下限 {k['floor_arcsec']:.3f}″", "lb tab"))
    body.append(S.line(24, fy - 6, 46, fy - 6, S.ACCENT, w=4))
    body.append(S.inline(54, fy - 2, "Doolittle ± 5σ", "5 倍标准差", cls="nt"))
    body.append(S.line(24, fy + 16, 46, fy + 16, S.ALT, w=S.W_LINE, dash=S.DASH_ALT))
    body.append(S.inline(54, fy + 20, "Kulikov ± 5 × own error: misses today's value", "只用自报误差：漏掉今天的值", cls="nt"))
    return S.doc(int(fy + 44), "\n".join(body),
                 title="Ten determinations of the constant of aberration and the safe interval",
                 desc=(f"Dot chart of kappa from ten programmes between 20.475 and 20.528 arcseconds. Doolittle's "
                       f"main value 20.525 with five standard deviations, plus a floor of 0.050 for the largest "
                       f"disagreement, gives the safe interval {k['lo_arcsec']:.3f} to {k['hi_arcsec']:.3f}. "
                       f"Kulikov's value with five times its own error misses today's 20.4955."))


# --------------------------------------------------------------------------------------------- 6.2
def _year_frames(lons, step=3):
    """[(fraction, Earth's heliocentric longitude deg)] from the 1900 daily Sun longitudes."""
    n = len(lons) - 1
    return [(i / n, lons[i] + 180.0) for i in list(range(0, n, step)) + [n]], n


def _month_readout(T, n, x, y, cls_prefix, hold_s=0.0):
    css, out = "", []
    d0 = date(1900, 1, 1)
    firsts = [(date(1900, m, 1) - d0).days for m in range(1, 13)]
    for m in range(12):
        a = firsts[m] / n
        b = (firsts[m + 1] / n) if m < 11 else 1.0
        css += S.steps_visible(f"{cls_prefix}{m}", T, a, b, m == 0)
        out.append(f'<text x="{x}" y="{y}" class="lb {cls_prefix}{m}">1900 · {MONTHS_EN[m]} {MONTHS_ZH[m]}</text>')
    return css, out


def fig_hodograph(lons, dist) -> str:
    """6.2: velocity arrows on the orbit and the same arrows drawn from one point (the hodograph)."""
    T = 16.0
    frames, n = _year_frames(lons)
    cx, cy, R = 170.0, 206.0, 104.0
    hx, hy, K = 470.0, 206.0, 96.0
    band = 10.0  # +-w drawn at this half-width; true w/K = 0.0034, i.e. 0.33 px
    css = ""
    body = [S.bilabel(24, 34, "Velocity on the orbit", "轨道上的速度", cls="lb", gap=18),
            S.bilabel(hx - 150, 34, "The same arrows, from one point", "同样的箭头，画在同一起点", cls="lb", gap=18),
            S.circle(cx, cy, R, stroke=S.GUIDE_2, w=S.W_GUIDE, dash=S.DASH_GUIDE), S.sun(cx, cy, 10)]
    # the band and the pattern circle
    body.append(f'<circle cx="{hx}" cy="{hy}" r="{K}" fill="none" stroke="{S.GUIDE}" stroke-width="{2 * band}" '
                f'stroke-opacity="0.7"/>')
    body.append(S.circle(hx, hy, K, stroke=S.ACCENT, w=S.W_LINE))
    body.append(S.circle(hx, hy, 3.5, fill=S.INK))
    # moving parts
    ep = [(p, S.polar(cx, cy, R, lam)[0] - cx, S.polar(cx, cy, R, lam)[1] - cy) for p, lam in frames]
    css += S.path_keyframes("earthpos", T, ep)
    body.append(f'<g transform="translate({cx} {cy})"><g class="anim earthpos">{S.earth(0, 0, 7)}</g></g>')
    va = [(p, S.polar(cx, cy, R, lam)[0], S.polar(cx, cy, R, lam)[1], lam + 90, 62.0) for p, lam in frames]
    c1, s1 = S.moving_arrow("vel", T, va, S.ACCENT, w=S.W_EMPH)
    ha = [(p, hx, hy, lam + 90, K) for p, lam in frames]
    c2, s2 = S.moving_arrow("hod", T, ha, S.ACCENT, w=S.W_EMPH)
    css += c1 + c2
    body += [s1, s2]
    c3, mo = _month_readout(T, n, 24, 360, "hm")
    css += c3
    body += mo
    # labels
    body.append(S.text(hx + K + 16, hy - 40, "pattern: a circle", "nt"))
    body.append(S.text(hx + K + 16, hy - 24, "of radius K", "nt"))
    body.append(S.text(hx + K + 16, hy - 8, "样式：半径 K 的圆", "nt"))
    body.append(S.text(hx + K + 16, hy + 28, "band: ± w", "nt"))
    body.append(S.text(hx + K + 16, hy + 44, "容差带 ± w", "nt"))
    K_lo, K_hi = dist["distance"]["K_lo_kms"], dist["distance"]["K_hi_kms"]
    body.append(S.text(hx - 150, 340, f"K = {K_lo:.2f}–{K_hi:.2f} km/s; w = 0.1 km/s", "nt tab"))
    body.append(S.text(hx - 150, 356, "band width exaggerated ×30 · 带宽放大 30 倍", "nt"))
    body.append(S.text(hx - 150, 380, "Exactly on the circle would mean Kepler's first two laws;", "nt"))
    body.append(S.text(hx - 150, 396, "we only ask the tip to stay inside the band.", "nt"))
    body.append(S.text(hx - 150, 412, "正好落在圆上就等于开普勒前两定律；", "nt"))
    body.append(S.text(hx - 150, 428, "我们只要求箭头尖留在带内。", "nt"))
    body.append(S.text(24, 380, "driven by the Sun's 1900 longitudes", "nt"))
    body.append(S.text(24, 396, "由 1900 年太阳黄经驱动 · 16 s = 1 year", "nt"))
    return S.doc(446, "\n".join(body), css=css, defs=S.SUN_DEFS,
                 title="The Earth's velocity on its orbit and the hodograph",
                 desc=("Animation: the Earth goes round the Sun with its velocity arrow; on the right the same arrow is "
                       "drawn from one fixed point, so its tip traces a circle of radius K, the classical pattern, "
                       "inside a band of plus or minus w that the chapter allows."))


# --------------------------------------------------------------------------------------------- 7.2
def fig_components() -> str:
    """7.2: the Earth's velocity split along the Sun line and toward the apex, on an exaggerated path."""
    T, e, a = 16.0, 0.42, 112.0
    sx, sy = 262.0, 218.0                 # the Sun, at a focus
    N = 120
    pts = []
    for i in range(N + 1):
        M = 2 * math.pi * i / N
        E = M
        for _ in range(30):
            E = M + e * math.sin(E)
        nu = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2))
        r = a * (1 - e * math.cos(E))
        pts.append((i / N, r, nu))
    css, body = "", []
    # the path (static)
    path = " ".join(f"{S.f(sx + r * math.cos(nu))},{S.f(sy - r * math.sin(nu))}" for _, r, nu in pts)
    body.append(f'<polygon points="{path}" fill="none" stroke="{S.GUIDE_2}" stroke-width="{S.W_GUIDE}" stroke-dasharray="{S.DASH_GUIDE}"/>')
    body.append(S.sun(sx, sy, 11))
    sc = 0.85  # px of arrow per px/step of motion
    sunline, vtot, vrad, vapx, epos = [], [], [], [], []
    for i, (p, r, nu) in enumerate(pts):
        j0, j1 = max(i - 1, 0), min(i + 1, N)
        (_, r0, n0), (_, r1, n1) = pts[j0], pts[j1]
        dt = (j1 - j0)
        x, y = sx + r * math.cos(nu), sy - r * math.sin(nu)
        dn = (n1 - n0 + math.pi) % (2 * math.pi) - math.pi
        rdot, tang = (r1 - r0) / dt, r * dn / dt   # per step
        rad_ang = math.degrees(nu)                  # outward from the Sun
        vr, vt = rdot * sc * 12, tang * sc * 12
        tot_ang = rad_ang + math.degrees(math.atan2(vt, vr))
        epos.append((p, x - sx, y - sy))
        sunline.append((p, sx, sy, rad_ang, r - 8))
        vtot.append((p, x, y, tot_ang, math.hypot(vr, vt)))
        vrad.append((p, x, y, rad_ang if vr >= 0 else rad_ang + 180, max(abs(vr), 0.5)))
        vapx.append((p, x, y, rad_ang + 90, vt))
    c0, s0 = S.moving_arrow("sl", T, sunline, S.INK_2, w=S.W_GUIDE, head=False, dash="3 4")
    c1, s1 = S.moving_arrow("vr", T, vrad, S.INK_2, w=S.W_LINE)
    c2, s2 = S.moving_arrow("va", T, vapx, S.ACCENT, w=S.W_EMPH)
    c3, s3 = S.moving_arrow("vt", T, vtot, S.INK, w=S.W_LINE)
    css += c0 + c1 + c2 + c3 + S.path_keyframes("ep", T, epos)
    body += [s0, s1, s2, s3, f'<g transform="translate({sx} {sy})"><g class="anim ep">{S.earth(0, 0, 7)}</g></g>']
    rx = 452
    body.append(S.bilabel(24, 34, "Any path in a plane (here an exaggerated example)", "平面内任意路径（这里是夸张的例子）",
                          cls="lb", gap=18))
    items = [(S.INK, None, "v: the Earth's velocity", "地球的速度"),
             (S.INK_2, None, "−ṙ û: along the Sun line", "沿日地连线：靠近或远离"),
             (S.ACCENT, None, "r λ̇ t̂: toward the apex", "朝向向点")]
    for i, (col, dash, en, zh) in enumerate(items):
        y = 104 + i * 44
        body.append(S.line(rx, y, rx + 26, y, col, w=S.W_EMPH if col == S.ACCENT else S.W_LINE,
                           head={S.INK: "white", S.INK_2: "ink", S.ACCENT: "accent"}[col]))
        body.append(S.bilabel(rx + 36, y + 4, en, zh, cls="nt"))
    body.append(S.text(rx, 262, "v = −ṙ û + r λ̇ t̂", "num"))
    body.append(S.text(rx, 292, "toward the apex: distance × the", "nt"))
    body.append(S.text(rx, 308, "Sun's angular rate, pure geometry", "nt"))
    body.append(S.text(rx, 324, "朝向向点的分量 = 距离 × 太阳角速度", "nt"))
    body.append(S.text(rx, 340, "纯几何，没有用到任何力", "nt"))
    body.append(S.text(24, 400, "16 s = one (sped-up) year; dashed: the Sun line · 虚线：日地连线", "nt"))
    return S.doc(418, "\n".join(body), css=css, defs=S.SUN_DEFS,
                 title="The Earth's velocity split along the Sun line and toward the apex",
                 desc=("Animation on an exaggerated elliptical example path: the Earth's velocity arrow is split into "
                       "a part along the line to the Sun and a part perpendicular to it, toward the apex, whose size "
                       "is the distance times the Sun's angular rate."))


# --------------------------------------------------------------------------------------------- 7.5
def fig_result(dist) -> str:
    """7.5-7.6: the result interval and where its width comes from."""
    k, d = dist["kappa"], dist["distance"]
    P0 = dist["year"]["value_d"] * 86400.0
    c = 299792.458
    K0 = k["primary_arcsec"] / 206264.806 * c
    r0 = P0 / (2 * math.pi) * K0 / 1e6                       # million km
    w = dist["w_kms"]
    parts = [  # (en, zh, lower %, upper %)
        ("tolerance on the pattern, w (enters twice)", "样式容差 w（出现两次）", 2 * w / K0, 2 * w / K0),
        ("κ: floor from disagreement", "κ：项目间分歧下限", k["floor_arcsec"] / k["primary_arcsec"], k["floor_arcsec"] / k["primary_arcsec"]),
        ("κ: five standard deviations", "κ：5 倍标准差", 5 * k["sigma_arcsec"] / k["primary_arcsec"], 5 * k["sigma_arcsec"] / k["primary_arcsec"]),
        ("uneven pace of the Sun, s²", "太阳不均匀，s²", d["s_max"] ** 2, 0.0),
        ("year and frame", "年长与参考架", dist["year"]["floor_d"] / dist["year"]["value_d"] + d["frame_frac"],
         dist["year"]["floor_d"] / dist["year"]["value_d"] + d["frame_frac"]),
    ]
    lo_rel, hi_rel = 1 - d["lo_km"] / 1e6 / r0, d["hi_km"] / 1e6 / r0 - 1
    sum_lo, sum_hi = sum(p[2] for p in parts), sum(p[3] for p in parts)
    assert abs(sum_lo - lo_rel) < 0.0006 and abs(sum_hi - hi_rel) < 0.0006, (sum_lo, lo_rel, sum_hi, hi_rel)
    # top: number line
    x0, x1, a, b = 60.0, 680.0, 147.6, 152.0

    def X(v):
        return x0 + (v - a) / (b - a) * (x1 - x0)

    lo, hi, au_hi = d["statement_lo_mkm"], d["statement_hi_mkm"], d["au_statement_hi_mkm"]
    comp = dist["comparison"]["semi_minor_km"] / 1e6
    ly = 92.0
    body = [S.line(x0, ly, x1, ly, S.GUIDE_2, w=S.W_GUIDE)]
    for v in (148, 149, 150, 151, 152):
        body.append(S.line(X(v), ly, X(v), ly + 5, S.INK_2, w=S.W_GUIDE))
        body.append(S.text(X(v), ly + 20, f"{v}", "nt tab", "middle"))
    body.append(S.text(x1, ly + 38, "million km · 百万千米", "nt", "end"))
    body.append(f'<rect x="{S.f(X(lo))}" y="{ly - 14}" width="{S.f(X(hi) - X(lo))}" height="14" rx="3" fill="{S.ACCENT}" fill-opacity="0.85"/>')
    body.append(S.text(X(lo), ly - 40, f"certain: {lo:.1f}–{hi:.1f} (longitude-averaged distance, about 1900)", "lb tab"))
    body.append(S.text(X(lo), ly - 22, "确定：经度平均的日地距离，约 1900 年", "zh"))
    body.append(S.line(X(r0), ly - 20, X(r0), ly + 6, S.INK, w=S.W_LINE))
    body.append(S.line(X(comp), ly + 26, X(comp), ly + 44, S.INK_2, w=S.W_LINE, dash="3 3"))
    body.append(S.text(X(comp) - 6, ly + 58, f"today's a and e imply {comp:.2f} (comparison only · 仅作对照)", "nt tab", "middle"))
    body.append(S.line(X(lo), ly + 76, X(au_hi), ly + 76, S.GUIDE_2, w=4))
    body.append(S.text(X(lo), ly + 94, f"astronomical unit, if Kepler's first two laws hold: {lo:.1f}–{au_hi:.1f}", "nt tab"))
    body.append(S.text(X(lo), ly + 110, "天文单位（若开普勒前两定律成立）", "nt"))
    # bottom: tornado
    tx, ty = 470.0, 286.0
    sc = 130 / 0.01  # 1 % = 130 px
    body.append(S.bilabel(24, ty - 52, "Where the width comes from", "宽度从哪里来", cls="lb", gap=18))
    body.append(S.text(tx - 6, ty - 30, "lower 下端", "nt", "end"))
    body.append(S.text(tx + 6, ty - 30, "upper 上端", "nt"))
    def pc(x):
        return f"{x * 100:.3f}" if x < 0.0005 else f"{x * 100:.2f}"

    for i, (en, zh, l, u) in enumerate(parts):
        y = ty + i * 36
        if l:
            body.append(f'<rect x="{S.f(tx - l * sc)}" y="{y - 8}" width="{S.f(l * sc)}" height="16" fill="{S.ACCENT}" fill-opacity="0.75"/>')
        if u:
            body.append(f'<rect x="{tx}" y="{y - 8}" width="{S.f(u * sc)}" height="16" fill="{S.ACCENT}" fill-opacity="0.75"/>')
        lab = f"−{pc(l)} %" if l else "0"
        body.append(S.text(tx - max(l * sc, 0) - 8, y + 4, lab, "nt tab", "end"))
        body.append(S.text(tx + u * sc + 8, y + 4, f"+{pc(u)} %" if u else "0", "nt tab"))
        body.append(S.text(24, y - 1, en, "nt"))
        body.append(S.text(24, y + 15, zh, "nt"))
    body.append(S.line(tx, ty - 16, tx, ty + 36 * len(parts) - 18, S.INK, w=S.W_LINE))
    yb = ty + 36 * len(parts) + 6
    body.append(S.text(tx - 8, yb, f"total −{sum_lo * 100:.2f} %", "lb tab", "end"))
    body.append(S.text(tx + 8, yb, f"+{sum_hi * 100:.2f} %  总计", "lb tab"))
    body.append(S.text(24, yb + 28, f"Centre line: κ = {k['primary_arcsec']}″, s = 0, w̄ = 0 give {r0:.2f} million km (white tick above).", "nt tab"))
    body.append(S.text(24, yb + 44, "Each bar: that input at its least favourable end.", "nt"))
    body.append(S.text(24, yb + 60, f"中线：κ = {k['primary_arcsec']}″、s = 0、w̄ = 0 时为 {r0:.2f} 百万千米（上图白色刻度）；每根条是该输入取最不利一端的影响。", "nt tab"))
    return S.doc(int(yb + 80), "\n".join(body),
                 title="The Earth-Sun distance interval and where its width comes from",
                 desc=(f"Number line: the certain longitude-averaged distance around 1900, {lo:.1f} to {hi:.1f} million km, "
                       f"with today's implied value {comp:.2f} inside. Bar chart: the tolerance on the pattern contributes "
                       f"about {parts[0][2] * 100:.2f} percent each way, kappa about {(parts[1][2] + parts[2][2]) * 100:.2f}, "
                       f"the Sun's uneven pace {parts[3][2] * 100:.2f} at the lower end, the year and frame almost nothing."))


# --------------------------------------------------------------------------------------------- 10.2
def fig_apparent_size() -> str:
    """10.2: a sphere of fixed size looks smaller when farther away."""
    body = []
    a = 34.0
    rows = ((96.0, 250.0, "early January: nearest", "一月初：最近", "R₁"), (226.0, 360.0, "early July: farthest", "七月初：最远", "R₂"))
    cam_x = 52.0
    for y, d, en, zh, Rl in rows:
        sx = cam_x + d
        th = math.degrees(math.asin(a / d))
        L = math.sqrt(d * d - a * a)
        for sgn in (1, -1):
            tx, ty = S.polar(cam_x, y, L, sgn * th)
            body.append(S.line(cam_x, y, tx, ty, S.INK_2, w=S.W_GUIDE))
        body.append(S.sun(sx, y, a))
        p0, p1 = S.polar(cam_x, y, 60, -th), S.polar(cam_x, y, 60, th)
        body.append(f'<path d="M{S.f(p0[0])} {S.f(p0[1])} A60 60 0 0 0 {S.f(p1[0])} {S.f(p1[1])}" fill="none" '
                    f'stroke="{S.ACCENT}" stroke-width="{S.W_EMPH}"/>')
        body.append(S.text(cam_x + 68, y + 5, "θ", "lb"))
        # camera
        body.append(f'<rect x="{cam_x - 30}" y="{y - 11}" width="22" height="22" rx="3" fill="{S.GUIDE_2}"/>')
        body.append(f'<path d="M{cam_x - 8} {y - 6} L{cam_x} {y - 9} L{cam_x} {y + 9} L{cam_x - 8} {y + 6} Z" fill="{S.GUIDE_2}"/>')
        body.append(S.line(cam_x, y + a + 22, sx, y + a + 22, S.INK_2, w=S.W_GUIDE))
        body.append(S.text((cam_x + sx) / 2, y + a + 38, "d", "nt", "middle"))
        body.append(S.bilabel(sx + a + 16, y - 4, en, zh, cls="nt"))
        body.append(S.text(sx + a + 16, y + 30, f"radius on camera: {Rl} pixels", "nt"))
    body.append(S.text(24, 30, "Same Sun, same camera, two distances · 同一个太阳、同一台相机、两个距离", "lb"))
    body.append(S.line(24, 318, 696, 318, S.GUIDE, w=S.W_GUIDE))
    body.append(S.text(24, 352, "d₁ / d₂ ≈ R₂ / R₁", "num"))
    body.append(S.text(250, 342, "sin θ = a / d;  R = θ / p", "lb tab"))
    body.append(S.text(250, 362, "a: Sun's radius 太阳半径; p: one pixel's angle 一个像素对应的角度", "nt"))
    body.append(S.text(24, 392, "Exaggerated: the real ratio is 1.034 · 放大示意：实际比值约 1.034", "nt"))
    return S.doc(410, "\n".join(body), defs=S.SUN_DEFS,
                 title="The Sun's apparent size at its nearest and farthest",
                 desc=("Diagram: a camera sees the same Sun at two distances; at the nearer distance the Sun spans a "
                       "larger angle theta and a larger radius in pixels, so the ratio of distances is the inverse "
                       "ratio of radii. The difference is exaggerated."))


# --------------------------------------------------------------------------------------------- 10.3
def fig_hmi(expl) -> str:
    """10.3-10.4: the Sun's radius in HMI pixels through 2020 and the safe interval for Q."""
    sh, daily = expl["shape"], expl["daily"]
    d0 = date(2020, 1, 1)
    pts = []
    for rec in daily:
        y_, m_, dd = (int(v) for v in rec["t_rec"][:10].split("."))
        pts.append(((date(y_, m_, dd) - d0).days, rec["R_px"]))
    x0, x1, y0, y1 = 92.0, 560.0, 60.0, 236.0
    lo, hi = 1852.0, 1944.0

    def X(i):
        return x0 + (i + 0.5) / 366 * (x1 - x0)

    def Y(v):
        return y1 - (v - lo) / (hi - lo) * (y1 - y0)

    body = [S.inline(24, 30, "Sun's radius in HMI pixels, one image a day, 2020", "2020 年每天一幅图像中太阳的半径（像素）", cls="nt")]
    for v in (1870, 1890, 1910, 1930):
        body.append(S.line(x0, Y(v), x1, Y(v), S.GUIDE, w=S.W_GUIDE))
        body.append(S.text(x0 - 10, Y(v) + 4, f"{v}", "nt tab", "end"))
    for m in range(12):
        i = (date(2020, m + 1, 1) - d0).days
        body.append(S.line(X(i), y1, X(i), y1 + 5, S.INK_2, w=S.W_GUIDE))
        body.append(S.text(X(i) + 2, y1 + 19, MONTHS_EN[m], "nt"))
        body.append(S.text(X(i) + 2, y1 + 34, MONTHS_ZH[m], "nt"))
    poly = " ".join(f"{S.f(X(i))},{S.f(Y(v))}" for i, v in pts)
    body.append(f'<polyline points="{poly}" fill="none" stroke="{S.SUN}" stroke-width="{S.W_EMPH}" stroke-linejoin="round"/>')
    imax = max(pts, key=lambda t: t[1])
    imin = min(pts, key=lambda t: t[1])
    bx = 586.0
    for (i, v), dy, en, zh in ((imax, -12, "largest, 5 January", "最大：1 月 5 日"), (imin, 24, "smallest, 5 July", "最小：7 月 5 日")):
        body.append(S.line(X(i), Y(v), bx - 6, Y(v), S.ACCENT, w=S.W_GUIDE, dash=S.DASH_GUIDE))
        body.append(S.circle(X(i), Y(v), 4.5, fill=S.ACCENT))
        body.append(S.text(X(i) + (10 if i < 180 else 0), Y(v) + dy, f"{en} · {zh} · {v:.2f}", "lb tab",
                           "start" if i < 180 else "middle"))
    body.append(S.line(bx, Y(imax[1]), bx, Y(imin[1]), S.ACCENT, w=S.W_LINE, head="accent"))
    body.append(S.line(bx, Y(imin[1]), bx, Y(imax[1]), S.ACCENT, w=S.W_LINE, head="accent"))
    ym = (Y(imax[1]) + Y(imin[1])) / 2
    body.append(S.text(bx + 12, ym - 6, f"{sh['ratio_measured']:.5f}", "num"))
    body.append(S.text(bx + 12, ym + 14, "largest ÷ smallest", "nt"))
    body.append(S.text(bx + 12, ym + 30, "最大 ÷ 最小", "nt"))
    # Q interval
    qa, qb, qx0, qx1 = 1.029, 1.039, 92.0, 680.0

    def Q(v):
        return qx0 + (v - qa) / (qb - qa) * (qx1 - qx0)

    qy = 362.0
    body.append(S.bilabel(24, qy - 66, "Q: Earth's largest ÷ smallest distance from the Sun, 2020",
                          "Q：2020 年日地最远距离 ÷ 最近距离", cls="lb", gap=18))
    body.append(S.line(qx0, qy, qx1, qy, S.GUIDE_2, w=S.W_GUIDE))
    for v in (1.030, 1.032, 1.034, 1.036, 1.038):
        body.append(S.line(Q(v), qy, Q(v), qy + 5, S.INK_2, w=S.W_GUIDE))
        body.append(S.text(Q(v), qy + 20, f"{v:.3f}", "nt tab", "middle"))
    ql, qh = sh["statement_q_lo"], sh["statement_q_hi"]
    body.append(f'<rect x="{S.f(Q(ql))}" y="{qy - 14}" width="{S.f(Q(qh) - Q(ql))}" height="14" rx="3" fill="{S.ACCENT}" fill-opacity="0.85"/>')
    body.append(S.text(Q(ql), qy - 22, f"certain 确定 {ql}–{qh}", "lb tab"))
    body.append(S.circle(Q(sh["ratio_measured"]), qy - 7, 4, fill=S.INK))
    de = sh["comparison_q_de441"]
    body.append(S.line(Q(de), qy + 26, Q(de), qy + 40, S.INK_2, w=S.W_LINE, dash="3 3"))
    body.append(S.text(Q(de), qy + 54, f"DE441 {de:.5f} (comparison only · 仅作对照); dot: measured {sh['ratio_measured']:.5f} 实测", "nt tab", "middle"))
    body.append(S.text(24, qy + 82, "Widest allowance: HMI's fitted size may change by ε = 10⁻³ over the year;", "nt tab"))
    body.append(S.text(24, qy + 98, f"next, SDO's distance from the Earth's centre ({sh['delta_sdo'] * 1e4:.1f} × 10⁻⁴ for each day).", "nt tab"))
    body.append(S.text(24, qy + 114, "最大的余量：HMI 拟合的太阳大小一年内可能变化 ε = 10⁻³；", "nt tab"))
    body.append(S.text(24, qy + 130, f"其次是 SDO 偏离地心的距离（每天 {sh['delta_sdo'] * 1e4:.1f} × 10⁻⁴）。", "nt tab"))
    return S.doc(int(qy + 150), "\n".join(body),
                 title="The Sun's radius in SDO/HMI images through 2020 and the interval for Q",
                 desc=(f"Line chart of the Sun's radius in pixels, largest {imax[1]:.2f} on 5 January and smallest "
                       f"{imin[1]:.2f} on 5 July, ratio {sh['ratio_measured']:.5f}. Below, the certain interval for the "
                       f"ratio of the Earth's largest to smallest distance, {ql} to {qh}, with DE441's {de:.5f} inside."))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    dist = load("sun_distance.json")
    expl = load("exploration.json")
    lons = sun_longitudes()
    figs = {
        "1-route-to-the-sun.svg": fig_route(load("distance_s6.json")),
        "2-angles-and-radians.svg": fig_angles(),
        "4-1-running-through-rain.svg": fig_rain(),
        "4-2-aberration-vectors.svg": fig_vectors(),
        "4-2b-largest-tilt.svg": fig_largest_tilt(),
        "5-3-kappa-determinations.svg": fig_kappa(dist),
        "6-2-hodograph.svg": fig_hodograph(lons, dist),
        "7-2-velocity-components.svg": fig_components(),
        "7-5-result-and-width.svg": fig_result(dist),
        "10-2-apparent-size.svg": fig_apparent_size(),
        "10-3-hmi-radius-2020.svg": fig_hmi(expl),
    }
    for name, svg in figs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"{name}: {len(svg.encode()) / 1024:.1f} kB")


if __name__ == "__main__":
    main()
