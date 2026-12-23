"""Shared design tokens and SVG helpers for the wiki figures.

The rules behind every value here are in design/031-plan_wiki-figure-design-language-and-animated-svg-figures.md.
Change a token there and here together. Figures are hand-built SVG: no plotting library, no fonts or
scripts loaded from elsewhere, so they render identically when GitHub shows them through an <img>.
"""
from __future__ import annotations

import math
from html import escape

# --- Colour tokens (section 2 of the design language) ---------------------------------------------
PLATE = "#0B1220"       # night plate: every figure sits on it, in light and dark GitHub themes
PLATE_EDGE = "#1C2840"
GROUND = "#060A13"      # below the horizon
INK = "#E6EBF5"         # primary text
INK_2 = "#93A1BC"       # secondary text, Chinese second line, axis text
GUIDE = "#2B3A58"       # reference geometry: grids, orbits, circles of constant something
GUIDE_2 = "#41557C"     # stronger guide: constellation lines, axes
SUN = "#F2B53A"
EARTH = "#56B4E9"
STAR = "#E9EEF8"
ACCENT = "#2FD1A4"      # the effect the text is about (measured, observed)
ALT = "#D68BB8"         # the alternative the text rules out (always dashed)

FONT = ("Inter, system-ui, -apple-system, 'Segoe UI', 'Helvetica Neue', 'PingFang SC', "
        "'Hiragino Sans GB', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif")

# --- Type scale (px at the 720-wide reference size) -----------------------------------------------
LABEL, LABEL_ZH, NOTE, NUMBER = 14, 13, 12, 22

# --- Strokes ---------------------------------------------------------------------------------------
W_GUIDE, W_LINE, W_EMPH = 1.0, 1.5, 2.5
DASH_GUIDE, DASH_ALT = "2 5", "6 4"

WIDTH = 720
MARGIN = 24


def f(x: float) -> str:
    """Compact number for SVG attributes."""
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


BASE_CSS = f"""
text {{ font-family: {FONT}; fill: {INK}; }}
.lb {{ font-size: {LABEL}px; font-weight: 600; }}
.zh {{ font-size: {LABEL_ZH}px; fill: {INK_2}; }}
.nt {{ font-size: {NOTE}px; fill: {INK_2}; }}
.num {{ font-size: {NUMBER}px; font-weight: 600; font-variant-numeric: tabular-nums; }}
.tab {{ font-variant-numeric: tabular-nums; }}
.anim {{ transform-box: view-box; transform-origin: 0 0; }}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
"""


def doc(height: int, body: str, *, title: str, desc: str, css: str = "", defs: str = "") -> str:
    """A complete SVG on the night plate. title/desc are the accessible name and description."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" width="{WIDTH}" '
        f'height="{height}" role="img" aria-labelledby="t d">\n'
        f"<title id=\"t\">{escape(title)}</title>\n<desc id=\"d\">{escape(desc)}</desc>\n"
        f"<style>{BASE_CSS}{css}</style>\n"
        f"<defs>{arrow_defs()}{defs}</defs>\n"
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="14" fill="{PLATE}" '
        f'stroke="{PLATE_EDGE}"/>\n{body}\n</svg>\n'
    )


def arrow_defs() -> str:
    """One arrowhead per role colour: a filled triangle 9 long, 7 wide, tip on the line's end."""
    out = []
    for name, col in (("sun", SUN), ("earth", EARTH), ("accent", ACCENT), ("alt", ALT), ("ink", INK_2), ("white", INK)):
        out.append(f'<marker id="ah-{name}" viewBox="0 0 9 7" refX="8.5" refY="3.5" markerWidth="9" '
                   f'markerHeight="7" markerUnits="userSpaceOnUse" orient="auto-start-reverse">'
                   f'<path d="M0,0 L9,3.5 L0,7 z" fill="{col}"/></marker>')
    return "".join(out)


def text(x, y, s, cls="lb", anchor="start", extra="") -> str:
    return f'<text x="{f(x)}" y="{f(y)}" class="{cls}" text-anchor="{anchor}"{extra}>{escape(s)}</text>'


def bilabel(x, y, en, zh, anchor="start", cls="lb", gap=16) -> str:
    """English line, Chinese line under it (English is authoritative, Chinese one step quieter)."""
    return text(x, y, en, cls, anchor) + text(x, y + gap, zh, "zh", anchor)


def inline(x, y, en, zh, anchor="start", cls="lb") -> str:
    """Short pair on one line: 'Sun 太阳'."""
    return (f'<text x="{f(x)}" y="{f(y)}" class="{cls}" text-anchor="{anchor}">{escape(en)}'
            f'<tspan class="zh" dx="6">{escape(zh)}</tspan></text>')


def line(x1, y1, x2, y2, col, w=W_LINE, dash=None, head=None, extra="") -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    h = f' marker-end="url(#ah-{head})"' if head else ""
    return (f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{col}" '
            f'stroke-width="{w}" stroke-linecap="round"{d}{h}{extra}/>')


def circle(cx, cy, r, fill="none", stroke=None, w=W_LINE, dash=None, extra="") -> str:
    s = f' stroke="{stroke}" stroke-width="{w}"' if stroke else ""
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"{s}{d}{extra}/>'


def sun(cx, cy, r=13) -> str:
    """Sun: disc with a soft halo (gradient id 'halo' added by doc defs via sun_defs())."""
    return circle(cx, cy, r * 2.2, fill="url(#halo)") + circle(cx, cy, r, fill=SUN)


SUN_DEFS = (f'<radialGradient id="halo"><stop offset="0.45" stop-color="{SUN}" stop-opacity="0.35"/>'
            f'<stop offset="1" stop-color="{SUN}" stop-opacity="0"/></radialGradient>')


def earth(cx, cy, r=7) -> str:
    return circle(cx, cy, r, fill=EARTH)


def star_r(mag: float) -> float:
    """Dot radius from visual magnitude: 2.6 px at mag 0 down to 0.8 px at mag 5."""
    return max(0.8, 2.6 - 0.36 * mag)


def star(cx, cy, mag, col=STAR) -> str:
    return circle(cx, cy, star_r(mag), fill=col)


def star_icon(cx, cy, r=8, col=STAR) -> str:
    """A named, single star the figure is about (five-pointed), as opposed to a dot in a star field."""
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = math.radians(90 + 36 * k)
        pts.append(f"{f(cx + rr * math.cos(a))},{f(cy - rr * math.sin(a))}")
    return f'<polygon points="{" ".join(pts)}" fill="{col}"/>'


# --- Motion helpers (section 5) --------------------------------------------------------------------

def pct(p: float) -> str:
    return f"{p * 100:.3f}".rstrip("0").rstrip(".") + "%"


def spin(name: str, period_s: float, turns: float, hold_s: float = 0.0) -> str:
    """Uniform rotation about the element's local origin (place the content around 0,0 and move the
    parent with translate). Negative turns = counter-clockwise on screen. Linear: physical motion
    that is uniform is never eased. hold_s: pause on the final state at the end of each cycle (only
    for a cycle that ends on a result, design language section 5)."""
    end = f"rotate({turns * 360:g}deg)"
    if hold_s:
        frames = (f"0% {{ transform: rotate(0deg); }} {pct(period_s / (period_s + hold_s))} {{ transform: {end}; }} "
                  f"100% {{ transform: {end}; }}")
    else:
        frames = f"from {{ transform: rotate(0deg); }} to {{ transform: {end}; }}"
    return (f"@keyframes {name} {{ {frames} }}\n"
            f".{name} {{ animation: {name} {period_s + hold_s:g}s linear infinite; }}\n")


def steps_visible(name: str, period_s: float, start: float, stop: float, visible_at_rest: bool) -> str:
    """Show an element only for start <= t/period < stop (a readout value). visible_at_rest is its
    state with motion off (the still frame: the first frame, or the final state of a cycle that
    ends on a result, design language section 5)."""
    frames = []
    if start > 0:
        frames.append("0% { opacity: 0; }")
    frames.append(f"{pct(start)} {{ opacity: 1; }}")
    if stop < 1:
        frames.append(f"{pct(stop)} {{ opacity: 0; }}")
    frames.append(f"100% {{ opacity: {1 if stop >= 1 else 0}; }}")
    rest = 1 if visible_at_rest else 0
    return (f"@keyframes {name} {{ {' '.join(frames)} }}\n"
            f".{name} {{ opacity: {rest}; animation: {name} {period_s:g}s step-end infinite; }}\n")


def path_keyframes(name: str, period_s: float, pts: list[tuple[float, float, float]]) -> str:
    """Data-driven motion: pts = [(fraction of period, x, y)], linear between samples."""
    body = " ".join(f"{pct(p)} {{ transform: translate({f(x)}px, {f(y)}px); }}" for p, x, y in pts)
    return (f"@keyframes {name} {{ {body} }}\n"
            f".{name} {{ animation: {name} {period_s:g}s linear infinite; }}\n")


def polar(cx, cy, r, ang_deg):
    """Screen point at math angle ang (counter-clockwise from +x, y up)."""
    a = math.radians(ang_deg)
    return cx + r * math.cos(a), cy - r * math.sin(a)


def moving_arrow(name: str, period_s: float, frames, col: str, w: float = W_LINE, head: bool = True,
                 dash: str | None = None, hold_s: float = 0.0) -> tuple[str, str]:
    """A vector whose foot, direction and length change over time (data-driven, linear between samples).
    frames = [(fraction of the motion, x, y, math angle deg, length px)]. Returns (css, svg). The shaft is
    a unit line scaled along x with a non-scaling stroke; the head is a separate triangle moved to the tip,
    so neither the stroke nor the head is distorted."""
    span = period_s / (period_s + hold_s)
    unwrapped, prev = [], None
    for p_, x, y, a, L in frames:
        if prev is not None:
            while a - prev > 180:
                a -= 360
            while a - prev < -180:
                a += 360
        prev = a
        unwrapped.append((p_ * span, x, y, a, L))
    if hold_s:
        unwrapped.append((1.0,) + unwrapped[-1][1:])
    hl = 9.0 if head else 0.0
    shaft = " ".join(f"{pct(p_)} {{ transform: translate({f(x)}px, {f(y)}px) rotate({f(-a)}deg) scale({f(max(L - hl, 0.01))}, 1); }}"
                     for p_, x, y, a, L in unwrapped)
    css = (f"@keyframes {name}s {{ {shaft} }}\n.{name}s {{ animation: {name}s {period_s + hold_s:g}s linear infinite; }}\n")
    _, x0, y0, a0, L0 = unwrapped[0]
    d = f' stroke-dasharray="{dash}"' if dash else ""
    svg = (f'<g class="anim {name}s" style="transform: translate({f(x0)}px, {f(y0)}px) rotate({f(-a0)}deg) scale({f(max(L0 - hl, 0.01))}, 1)">'
           f'<line x1="0" y1="0" x2="1" y2="0" stroke="{col}" stroke-width="{w}" vector-effect="non-scaling-stroke"{d}/></g>')
    if head:
        tip = " ".join(f"{pct(p_)} {{ transform: translate({f(x)}px, {f(y)}px) rotate({f(-a)}deg) translate({f(L)}px, 0px); }}"
                       for p_, x, y, a, L in unwrapped)
        css += f"@keyframes {name}h {{ {tip} }}\n.{name}h {{ animation: {name}h {period_s + hold_s:g}s linear infinite; }}\n"
        svg += (f'<g class="anim {name}h" style="transform: translate({f(x0)}px, {f(y0)}px) rotate({f(-a0)}deg) translate({f(L0)}px, 0px)">'
                f'<path d="M-9,-3.5 L0,0 L-9,3.5 z" fill="{col}"/></g>')
    return css, svg


def arrow_static(x, y, ang_deg, length, col, w=W_LINE, dash=None) -> str:
    """A fixed vector from (x, y) at math angle ang, the same shape as moving_arrow."""
    x2, y2 = polar(x, y, length, ang_deg)
    name = {SUN: "sun", EARTH: "earth", ACCENT: "accent", ALT: "alt", INK: "white"}.get(col, "ink")
    return line(x, y, x2, y2, col, w=w, dash=dash, head=name)
