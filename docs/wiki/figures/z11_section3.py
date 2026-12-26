"""Figures for Study 014 (z11) wiki section 3, "Three motions in the sky".

Run from the repository root:  python docs/wiki/figures/z11_section3.py
Writes docs/wiki/figures/z11/*.svg. Figure 3.2 reads the Sun's 1900 ecliptic longitudes from the same
JPL Horizons query as the study's run.py, through the guarded fetch (cached; 23 kB).
Design rules: design/031-plan_wiki-figure-design-language-and-animated-svg-figures.md.
"""
from __future__ import annotations

import math
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))

import figstyle as S  # noqa: E402

OUT = HERE / "z11"

# Approximate J2000 positions (RA hours, Dec degrees, V magnitude) of the brighter northern stars,
# enough to draw recognisable constellations; the figure is a schematic, not a chart for observing.
STARS = {
    "Dubhe": (11.062, 61.75, 1.8), "Merak": (11.031, 56.38, 2.4), "Phecda": (11.897, 53.69, 2.4),
    "Megrez": (12.257, 57.03, 3.3), "Alioth": (12.900, 55.96, 1.8), "Mizar": (13.399, 54.93, 2.2),
    "Alkaid": (13.792, 49.31, 1.9), "Muscida": (8.504, 60.72, 3.4), "Talitha": (8.987, 48.04, 3.1),
    "TaniaA": (10.372, 41.50, 3.1), "psiUMa": (11.161, 44.50, 3.0), "nuUMa": (11.308, 33.09, 3.5),
    "Polaris": (2.530, 89.26, 2.0), "Yildun": (17.537, 86.59, 4.4), "epsUMi": (16.766, 82.04, 4.2),
    "zetUMi": (15.734, 77.79, 4.3), "etaUMi": (16.292, 75.76, 5.0), "Kochab": (14.845, 74.16, 2.1),
    "Pherkad": (15.345, 71.83, 3.0),
    "Caph": (0.153, 59.15, 2.3), "Schedar": (0.675, 56.54, 2.2), "gamCas": (0.945, 60.72, 2.4),
    "Ruchbah": (1.430, 60.24, 2.7), "Segin": (1.907, 63.67, 3.4),
    "Alderamin": (21.310, 62.59, 2.5), "Alfirk": (21.478, 70.56, 3.2), "Errai": (23.656, 77.63, 3.2),
    "iotCep": (22.828, 66.20, 3.5), "zetCep": (22.181, 58.20, 3.4),
    "Thuban": (14.073, 64.38, 3.7), "Eltanin": (17.943, 51.49, 2.2), "Rastaban": (17.507, 52.30, 2.8),
    "etaDra": (16.400, 61.51, 2.7), "zetDra": (17.146, 65.71, 3.2), "Altais": (19.209, 67.66, 3.1),
    "Grumium": (17.892, 56.87, 3.8), "Edasich": (15.415, 58.97, 3.3), "Giausar": (11.523, 69.33, 3.8),
    "kapDra": (12.558, 69.79, 3.9), "epsDra": (19.803, 70.27, 3.8),
    "Capella": (5.278, 46.00, 0.1), "Menkalinan": (5.992, 44.95, 1.9), "Mirfak": (3.405, 49.86, 1.8),
    "Algol": (3.136, 40.96, 2.1), "Vega": (18.616, 38.78, 0.0), "Deneb": (20.690, 45.28, 1.3),
    "Sadr": (20.370, 40.26, 2.2), "Gienah": (20.770, 33.97, 2.5), "delCyg": (19.750, 45.13, 2.9),
    "Castor": (7.577, 31.89, 1.6), "Mirach": (1.162, 35.62, 2.1), "Almach": (2.065, 42.33, 2.1),
    "CorCaroli": (12.934, 38.32, 2.9),
}
LINES = [
    ("Dubhe", "Merak", "Phecda", "Megrez", "Dubhe"), ("Megrez", "Alioth", "Mizar", "Alkaid"),
    ("Polaris", "Yildun", "epsUMi", "zetUMi", "Kochab", "Pherkad", "etaUMi", "zetUMi"),
    ("Caph", "Schedar", "gamCas", "Ruchbah", "Segin"),
    ("Alderamin", "Alfirk", "Errai", "iotCep", "zetCep", "Alderamin"), ("Alfirk", "iotCep"),
    ("Eltanin", "Rastaban", "Grumium", "Eltanin"), ("Eltanin", "Altais", "zetDra", "etaDra", "Edasich",
                                                    "Thuban", "kapDra", "Giausar"),
    ("Deneb", "Sadr", "Gienah"), ("Sadr", "delCyg"),
]
CONST_LABELS = [  # (anchor star, dx, dy, en, zh)
    ("Megrez", 0, -16, "Big Dipper", "北斗七星"), ("Kochab", 10, 18, "Little Dipper", "小北斗"),
    ("gamCas", 0, -14, "Cassiopeia", "仙后座"), ("Capella", 10, 4, "Capella", "五车二"),
]


def fig_sky_turns() -> str:
    """3.1a: the northern sky turning about the celestial pole, seen from latitude 42.4 N."""
    period = 24.0                          # one sidereal day shown in 24 s
    s, lat, lst0 = 3.0, 42.4, 11.0         # px per degree, observer latitude, starting sidereal time (h)
    px, py = 270.0, 212.0                  # north celestial pole on screen
    r_field = (90 - 28) * s
    horizon_y = py + lat * s

    def xy(ra, dec):
        r, h = (90 - dec) * s, math.radians((lst0 - ra) * 15)
        return -r * math.sin(h), -r * math.cos(h)  # local to the pole; west to the left

    sky = [S.circle(0, 0, lat * s, stroke=S.GUIDE_2, w=S.W_GUIDE, dash=S.DASH_GUIDE)]
    x, y = xy(*STARS["Dubhe"][:2])  # one star trail: the circle every star keeps to
    sky.append(S.circle(0, 0, math.hypot(x, y), stroke=S.GUIDE_2, w=S.W_GUIDE))
    for chain in LINES:
        pts = " ".join(f"{S.f(a)},{S.f(b)}" for a, b in (xy(*STARS[n][:2]) for n in chain))
        sky.append(f'<polyline points="{pts}" fill="none" stroke="{S.GUIDE_2}" stroke-width="{S.W_GUIDE}"/>')
    for name, (ra, dec, mag) in STARS.items():
        x, y = xy(ra, dec)
        sky.append(S.star(x, y, mag))
    css = S.spin("sky", period, -1) + S.spin("upright", period, 1)
    for anchor, dx, dy, en, zh in CONST_LABELS:
        x, y = xy(*STARS[anchor][:2])
        sky.append(f'<g transform="translate({S.f(x)} {S.f(y)})"><g class="anim upright">'
                   f'{S.inline(dx, dy, en, zh, cls="nt")}</g></g>')

    body = [
        f'<clipPath id="field"><circle cx="{px}" cy="{py}" r="{S.f(r_field)}"/></clipPath>',
        f'<g clip-path="url(#field)"><g transform="translate({px} {py})"><g class="anim sky">{"".join(sky)}</g></g></g>',
        S.circle(px, py, r_field, stroke=S.GUIDE, w=S.W_GUIDE),
        # ground: everything below the horizon
        f'<path d="M1 {S.f(horizon_y)} H{S.WIDTH - 1} V425 Q{S.WIDTH - 1} 439 705 439 H15 Q1 439 1 425 Z" fill="{S.GROUND}"/>',
        S.line(1, horizon_y, S.WIDTH - 1, horizon_y, S.INK_2, w=S.W_GUIDE),
        S.text(px, horizon_y + 22, "N · 北", "lb", "middle"),
        S.inline(36, horizon_y - 10, "horizon", "地平线", cls="nt"),
        # the pole: fixed, accent crosshair
        S.line(px - 9, py, px + 9, py, S.ACCENT, w=S.W_LINE), S.line(px, py - 9, px, py + 9, S.ACCENT, w=S.W_LINE),
        S.line(px + 12, py, 496, py, S.ACCENT, w=S.W_GUIDE, extra=' stroke-opacity="0.7"'),
        S.bilabel(504, py - 4, "north celestial pole: fixed", "北天极：不动（北极星就在旁边）", cls="nt"),
        # legend in the ground
        S.line(36, horizon_y + 40, 60, horizon_y + 40, S.GUIDE_2, w=S.W_LINE, dash=S.DASH_GUIDE),
        S.inline(68, horizon_y + 44, "stars inside never set", "圈内的星永不落下（拱极星）", cls="nt"),
        S.line(36, horizon_y + 66, 60, horizon_y + 66, S.GUIDE_2, w=S.W_LINE),
        S.inline(68, horizon_y + 70, "one star's daily circle (Dubhe)", "一颗星每天画的圆（天枢）", cls="nt"),
    ]
    # readout: sidereal hours elapsed on a 24-hour dial
    dx_, dy_, dr = 604, 84, 40
    dial = [S.circle(dx_, dy_, dr, stroke=S.GUIDE_2, w=S.W_GUIDE)]
    for hrs in range(24):
        a = 90 - hrs * 15
        x1, y1 = S.polar(dx_, dy_, dr - (8 if hrs % 6 == 0 else 4), a)
        x2, y2 = S.polar(dx_, dy_, dr, a)
        dial.append(S.line(x1, y1, x2, y2, S.INK_2, w=S.W_GUIDE))
        if hrs % 6 == 0:
            lx, ly = S.polar(dx_, dy_, dr + 13, a)
            dial.append(S.text(lx, ly + 4, f"{hrs}h", "nt", "middle"))
    css += S.spin("hand", period, 1)
    dial.append(f'<g transform="translate({dx_} {dy_})"><g class="anim hand">'
                f'{S.line(0, 0, 0, -(dr - 12), S.INK, w=S.W_EMPH)}</g></g>')
    dial.append(S.circle(dx_, dy_, 3, fill=S.INK))
    body += dial
    body.append(S.bilabel(dx_, dy_ + dr + 34, "sidereal hours elapsed", "已过的恒星时", anchor="middle", cls="nt"))
    body.append(S.bilabel(504, 262, "One full turn = 1 sidereal day", "转一整圈 = 1 个恒星日", cls="lb", gap=18))
    body.append(S.text(504, 304, "23 h 56 m 4 s · here 24 s", "nt tab"))
    body.append(S.text(504, 322, "此处用 24 秒演示一圈", "nt"))
    return S.doc(440, "\n".join(body), css=css,
                 title="The northern sky turning about the celestial pole",
                 desc=("Animated view facing north from latitude 42 degrees: the stars, with the Big Dipper "
                       "and Cassiopeia, turn counter-clockwise about the north celestial pole once per "
                       "sidereal day; stars within the dashed circle never set."))


def fig_two_days() -> str:
    """3.1b: why a sidereal day is shorter than a solar day (sped-up year of 4 solar days)."""
    T, n_solar = 20.0, 4                     # one sped-up year: 4 solar days = 5 turns against the stars
    hold = 2.0                               # the year ends on its result: hold the final counts
    frac = T / (T + hold)                    # fraction of the cycle that is motion
    cx, cy, R = 280.0, 222.0, 130.0
    body = [S.circle(cx, cy, R, stroke=S.GUIDE_2, w=S.W_GUIDE, dash=S.DASH_GUIDE), S.sun(cx, cy)]
    body.append(S.inline(cx, cy + 40, "Sun", "太阳", anchor="middle", cls="nt"))
    # distant stars far to the left: parallel rays
    for dy in (-50, 0, 50):
        body.append(S.line(40, cy + dy, 96, cy + dy, S.INK_2, w=S.W_LINE, head="ink"))
    for k, (t_, c_) in enumerate((("Light from a distant star, far to the left, arrives", "nt"),
                                  ("from the same direction anywhere on the orbit.", "nt"),
                                  ("远方恒星（在左边很远处）射来的光，", "zh"),
                                  ("在轨道上任何位置都从同一方向射来。", "zh"))):
        body.append(S.text(36, 34 + 16 * k + (4 if k >= 2 else 0), t_, c_))

    def ghost(t_frac, kind):
        phi = 360 * t_frac
        ex, ey = S.polar(cx, cy, R, phi)
        beta = 180 + 360 * (n_solar + 1) * t_frac
        tx, ty = S.polar(ex, ey, 20, beta)
        col = S.STAR if kind == "star" else S.SUN
        return (S.circle(ex, ey, 7, stroke=S.GUIDE_2, w=S.W_GUIDE)
                + S.line(ex, ey, tx, ty, col, w=S.W_LINE, extra=' stroke-opacity="0.55"'))

    for k in range(1, n_solar + 1):
        body.append(ghost(k / (n_solar + 1), "star"))
    for k in range(1, n_solar):
        body.append(ghost(k / n_solar, "sun"))
    css = S.spin("orbit", T, -1, hold) + S.spin("earthspin", T, -n_solar, hold)
    earth_g = (S.earth(0, 0, 9) + S.line(0, 0, -26, 0, S.ACCENT, w=S.W_EMPH)
               + S.circle(-26, 0, 3.2, fill=S.ACCENT))
    body.append(f'<g transform="translate({cx} {cy})"><g class="anim orbit"><g transform="translate({R} 0)">'
                f'<g class="anim earthspin">{earth_g}</g></g></g></g>')
    # legend + counters on the right
    lx = 468
    body.append(S.earth(lx + 11, 52, 7))
    body.append(S.inline(lx + 32, 57, "Earth", "地球", cls="nt"))
    body.append(S.line(lx, 92, lx + 22, 92, S.ACCENT, w=S.W_EMPH) + S.circle(lx, 92, 3.2, fill=S.ACCENT))
    body.append(S.bilabel(lx + 32, 96, "an observer's meridian", "观测者所在的子午方向", cls="nt"))
    body.append(S.line(lx, 132, lx + 22, 132, S.STAR, w=S.W_LINE, extra=' stroke-opacity="0.55"'))
    body.append(S.bilabel(lx + 32, 136, "faces the star again: 1 sidereal day", "再次对准恒星：1 个恒星日", cls="nt"))
    body.append(S.line(lx, 172, lx + 22, 172, S.SUN, w=S.W_LINE, extra=' stroke-opacity="0.55"'))
    body.append(S.bilabel(lx + 32, 176, "faces the Sun again: 1 solar day", "再次对准太阳：1 个太阳日", cls="nt"))

    def counter(x, y, n_events, label_en, label_zh, cls_prefix):
        out = [S.bilabel(x, y, label_en, label_zh, cls="nt")]
        # value k shows from the k-th event to the next; the final value through the hold, and is
        # also the still frame (with motion off the figure shows the year's result)
        for k in range(n_events + 1):
            name = f"{cls_prefix}{k}"
            css_k = S.steps_visible(name, T + hold, frac * k / n_events,
                                    frac * (k + 1) / n_events if k < n_events else 1.0, k == n_events)
            out.append((css_k, f'<text x="{x}" y="{y + 44}" class="num {name}">{k}</text>'))
        return out

    extra_css = ""
    for x, n, en, zh, p in ((lx, n_solar + 1, "turns against the stars", "相对恒星转过的圈数", "cs"),
                            (lx + 150, n_solar, "noons", "正午次数", "cn")):
        items = counter(x, 238, n, en, zh, p)
        body.append(items[0])
        for c, t in items[1:]:
            extra_css += c
            body.append(t)
    body.append(S.bilabel(lx, 320, "Sped up: 4 days a year, 5 turns.", "加速演示：一年 4 天，转 5 圈。", cls="nt"))
    body.append(S.bilabel(lx, 356, "Real: 365.256 days, 366.256 turns.", "真实的一年：365.256 天，366.256 圈。", cls="nt"))
    return S.doc(420, "\n".join(body), css=css + extra_css, defs=S.SUN_DEFS,
                 title="Why a sidereal day is shorter than a solar day",
                 desc=("Top-down animation: the Earth orbits the Sun while spinning. In a sped-up year of four "
                       "solar days the Earth turns five times relative to the distant stars, so each turn "
                       "against the stars is shorter than the time from noon to noon."))


# Bright stars near the ecliptic, approximate J2000 ecliptic longitude and latitude (deg), V magnitude.
ECL_STARS = [
    ("Pleiades", 60.0, 4.05, 2.9, "昴星团"),
    ("Aldebaran", 69.8, -5.47, 0.9, "毕宿五"), ("Elnath", 82.6, 5.38, 1.7, ""),
    ("Castor", 110.2, 10.1, 1.6, ""), ("Pollux", 113.2, 6.68, 1.1, "北河三"),
    ("Regulus", 149.8, 0.46, 1.4, "轩辕十四"), ("Denebola", 171.6, 12.3, 2.1, ""),
    ("Spica", 203.8, -2.05, 1.0, "角宿一"), ("Zubenelgenubi", 225.1, 0.33, 2.8, ""),
    ("Antares", 249.8, -4.57, 1.1, "心宿二"), ("Nunki", 282.4, -3.45, 2.0, ""),
    ("Deneb Algedi", 323.5, -2.6, 2.9, ""), ("Fomalhaut", 333.9, -21.1, 1.2, ""),
]
MONTHS_ZH = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]
MONTHS_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def sun_longitudes():
    """1900 daily observer ecliptic longitudes of the Sun from JPL Horizons (study 014's own query)."""
    sys.path.insert(0, str(ROOT / "studies" / "014-z11-sky-geometry-and-time"))
    import run  # the study's module: same URL and parser
    from astrolab import fetch
    url = run.HORIZONS.format(start="1900-01-01", stop="1901-01-01")
    text = fetch.http(url, max_bytes=200_000, note="wiki figures, z11 section 3").data.read_text(
        encoding="utf-8", errors="replace")
    lons, _ = run.ecliptic_longitudes(text)
    out, acc = [lons[0]], lons[0]
    for a, b in zip(lons, lons[1:]):
        acc += ((b - a) + 180) % 360 - 180
        out.append(acc)
    return out  # unwrapped, 366 values (1900-01-01 .. 1901-01-01)


def fig_sun_drift(lons) -> str:
    """3.2a: the Sun's year-long walk along the ecliptic, against the zodiac stars."""
    T = 24.0
    lam0 = lons[0]
    x0, x1 = 40.0, 680.0
    sx = (x1 - x0) / 360.0
    ymid = 150.0
    sy = sx  # equal scale in both directions: no distortion of the band

    def X(lam):
        return x0 + ((lam - lam0) % 360) * sx

    body = [f'<rect x="{x0}" y="{S.f(ymid - 22 * sy)}" width="{x1 - x0}" height="{S.f(44 * sy)}" '
            f'fill="{S.GUIDE}" fill-opacity="0.18"/>']
    body.append(S.line(x0, ymid, x1, ymid, S.SUN, w=S.W_GUIDE, dash=S.DASH_GUIDE, extra=' stroke-opacity="0.7"'))
    body.append(S.inline(x0, ymid - 22 * sy - 10, "ecliptic: the Sun's path among the stars", "黄道：太阳在恒星间的路径", cls="nt"))
    for name, lam, beta, mag, zh in ECL_STARS:
        if abs(beta) > 21:
            continue
        x, y = X(lam), ymid - beta * sy
        body.append(S.star(x, y, mag))
        if zh:
            up = name in ("Pleiades", "Pollux")
            anchor, dx = {"Pleiades": ("end", 4), "Pollux": ("start", 6)}.get(name, ("middle", 0))
            body.append(S.text(x + dx, y - 9 if up else y + 17, f"{name} {zh}", "nt", anchor))
    # trail + Sun, driven by the real 1900 longitudes
    n = len(lons) - 1
    pts = [(i / n, (lons[i] - lam0) * sx, 0.0) for i in range(n + 1)]
    css = S.path_keyframes("sunpos", T, pts)
    trail = " ".join(f"{pct_} {{ stroke-dashoffset: {S.f(640 - dx)}; }}" for pct_, dx in
                     ((S.pct(p), x) for p, x, _ in pts[::3] + [pts[-1]]))
    css += f"@keyframes trail {{ {trail} }}\n.trail {{ stroke-dasharray: 640; stroke-dashoffset: 640; animation: trail {T:g}s linear infinite; }}\n"
    body.append(f'<line x1="{x0}" y1="{ymid}" x2="{x1}" y2="{ymid}" stroke="{S.SUN}" stroke-width="{S.W_EMPH}" class="trail"/>')
    body.append(f'<g transform="translate({x0} {ymid})"><g class="anim sunpos">{S.sun(0, 0, 8)}</g></g>')
    # month ticks: where the Sun is on the 1st of each month
    axis_y = ymid + 22 * sy + 14
    body.append(S.line(x0, axis_y, x1, axis_y, S.GUIDE_2, w=S.W_GUIDE))
    d0 = date(1900, 1, 1)
    firsts = [(date(1900, m, 1) - d0).days for m in range(1, 13)]
    for m, d in enumerate(firsts):
        x = X(lons[d])
        body.append(S.line(x, axis_y, x, axis_y + 5, S.INK_2, w=S.W_GUIDE))
        body.append(S.text(x + 2, axis_y + 18, MONTHS_EN[m], "nt", "start"))
        body.append(S.text(x + 2, axis_y + 33, MONTHS_ZH[m], "nt", "start"))
    # longitude scale on top
    top = ymid - 22 * sy - 34
    for lam in range(0, 360, 30):
        x = X(lam)
        body.append(S.text(x, top, f"{lam}°", "nt tab", "middle"))
    body.append(S.text(x1, top - 18, "ecliptic longitude λ · 黄经 λ", "nt", "end"))
    body.append(S.inline(x1, axis_y + 56, "eastward →", "向东 →", anchor="end", cls="nt"))
    # date readout: month name while the Sun is in that month
    css_m = ""
    for m in range(12):
        a = firsts[m] / n
        b = (firsts[m + 1] / n) if m < 11 else 1.0
        css_m += S.steps_visible(f"mo{m}", T, a, b, m == 0)
        body.append(f'<text x="{x0}" y="{axis_y + 60}" class="lb mo{m}">1900 · {MONTHS_EN[m]} {MONTHS_ZH[m]}</text>')
    return S.doc(300, "\n".join(body), css=css + css_m, defs=S.SUN_DEFS,
                 title="The Sun drifting eastward along the ecliptic in 1900",
                 desc=("Animated strip of the sky band around the ecliptic: over one year the Sun moves "
                       "eastward past Aldebaran, Regulus, Spica and Antares, about one degree a day, "
                       "using its daily positions for 1900 from JPL Horizons."))


def fig_sun_speed(lons) -> str:
    """3.2b: the Sun's daily motion through 1900 (static chart)."""
    steps = [b - a for a, b in zip(lons, lons[1:])]
    n = len(steps)
    x0, x1, y0, y1 = 92.0, 560.0, 70.0, 262.0
    lo, hi = 0.938, 1.03

    def X(i):
        return x0 + (i + 0.5) / n * (x1 - x0)

    def Y(v):
        return y1 - (v - lo) / (hi - lo) * (y1 - y0)

    body = []
    for v in (0.95, 0.97, 0.99, 1.01):
        body.append(S.line(x0, Y(v), x1, Y(v), S.GUIDE, w=S.W_GUIDE))
        body.append(S.text(x0 - 10, Y(v) + 4, f"{v:.2f}°", "nt tab", "end"))
    body.append(S.inline(24, 34, "degrees per day", "每天移动的度数", cls="nt"))
    d0 = date(1900, 1, 1)
    for m in range(12):
        i = (date(1900, m + 1, 1) - d0).days
        body.append(S.line(X(i) - 0.5, y1, X(i) - 0.5, y1 + 5, S.INK_2, w=S.W_GUIDE))
        body.append(S.text(X(i) + 2, y1 + 19, MONTHS_EN[m], "nt"))
        body.append(S.text(X(i) + 2, y1 + 34, MONTHS_ZH[m], "nt"))
    mean = sum(steps) / n
    body.append(S.line(x0, Y(mean), x1, Y(mean), S.INK_2, w=S.W_GUIDE, dash=S.DASH_GUIDE))
    body.append(S.text(x0 + 8, Y(mean) + 17, f"average 平均 {mean:.4f}°", "nt tab"))
    pts = " ".join(f"{S.f(X(i))},{S.f(Y(v))}" for i, v in enumerate(steps))
    body.append(f'<polyline points="{pts}" fill="none" stroke="{S.SUN}" stroke-width="{S.W_EMPH}" stroke-linejoin="round"/>')
    imax, imin = max(range(n), key=steps.__getitem__), min(range(n), key=steps.__getitem__)
    vmax, vmin = steps[imax], steps[imin]
    bx = 586.0
    for i, v, dy, en, zh in ((imax, vmax, -12, "fastest, early January", "最快：一月初"),
                             (imin, vmin, 24, "slowest, early July", "最慢：七月初")):
        body.append(S.line(X(i), Y(v), bx - 6, Y(v), S.ACCENT, w=S.W_GUIDE, dash=S.DASH_GUIDE))
        body.append(S.circle(X(i), Y(v), 4.5, fill=S.ACCENT))
        body.append(S.text(X(i) + (10 if i < n / 2 else -10), Y(v) + dy, f"{en} · {zh} · {v:.3f}°",
                           "lb tab", "start" if i < n / 2 else "middle"))
    # rho: the ratio of the two levels, as a bracket in the right margin
    body.append(S.line(bx, Y(vmax), bx, Y(vmin), S.ACCENT, w=S.W_LINE, head="accent"))
    body.append(S.line(bx, Y(vmin), bx, Y(vmax), S.ACCENT, w=S.W_LINE, head="accent"))
    ym = (Y(vmax) + Y(vmin)) / 2
    body.append(S.text(bx + 12, ym - 8, f"ρ = {vmax / vmin:.3f}", "num"))
    body.append(S.text(bx + 12, ym + 12, "fastest ÷ slowest", "nt"))
    body.append(S.text(bx + 12, ym + 28, "最快 ÷ 最慢", "nt"))
    return S.doc(320, "\n".join(body),
                 title="The Sun's daily motion along the ecliptic through 1900",
                 desc=(f"Line chart of degrees moved per day: about {steps[imax]:.3f} in early January, "
                       f"{steps[imin]:.3f} in early July; the ratio rho is {steps[imax] / steps[imin]:.3f}."))


def fig_parallax_vs_aberration() -> str:
    """3.3a: a star near the ecliptic pole; what parallax would do versus what aberration does."""
    T = 16.0
    body, css = [], ""
    # left, top: the orbit seen from the star's side (from the north ecliptic pole); lambda = 0 to the right
    cx, cy, R = 150.0, 196.0, 80.0
    body.append(S.bilabel(24, 42, "Top view, from the star's side", "俯视：从恒星那一侧往下看",
                          cls="lb", gap=18))
    body.append(S.circle(cx, cy, R, stroke=S.GUIDE_2, w=S.W_GUIDE, dash=S.DASH_GUIDE))
    body.append(S.sun(cx, cy, 10))
    for m, lam_sun in ((0, 280.0), (3, 11.0), (6, 100.0), (9, 188.0)):  # approx. Sun longitude on the 1st
        ex, ey = S.polar(cx, cy, R + 18, lam_sun - 180)
        body.append(S.text(ex, ey + 4, f"{MONTHS_EN[m]} {MONTHS_ZH[m]}", "nt", "middle"))
    start = 280.0 - 180.0  # Earth's heliocentric longitude on 1 January
    css += S.spin("orb", T, -1)
    earth_g = (S.line(-R + 12, 0, -2, 0, S.ALT, w=S.W_LINE, dash=S.DASH_ALT)  # position: Sun -> Earth
               + S.line(0, 0, 0, -38, S.ACCENT, w=S.W_EMPH, head="accent")   # velocity: ccw tangent
               + S.earth(0, 0, 7))
    body.append(f'<g transform="translate({cx} {cy})"><g transform="rotate({-start})"><g class="anim orb">'
                f'<g transform="translate({R} 0)">{earth_g}</g></g></g></g>')
    # left, bottom: side view, so the reader sees where the star is and where the top view looks from
    sy, oy = 372.0, 452.0
    body.append(S.line(24, 322, 276, 322, S.GUIDE, w=S.W_GUIDE))
    body.append(S.inline(24, 344, "Side view", "侧视", cls="lb"))
    body.append(f'<ellipse cx="{cx}" cy="{oy}" rx="{R}" ry="9" fill="none" stroke="{S.GUIDE_2}" '
                f'stroke-width="{S.W_GUIDE}" stroke-dasharray="{S.DASH_GUIDE}"/>')
    body.append(S.circle(cx, oy, 6, fill=S.SUN))
    for ex in (cx - R, cx + R):
        body.append(S.line(ex, oy - 6, cx, sy + 10, S.INK_2, w=S.W_GUIDE, dash=S.DASH_GUIDE))
        body.append(S.earth(ex, oy, 5))
    body.append(S.star_icon(cx, sy, 9))
    body.append(S.inline(cx + 16, sy + 5, "the star", "那颗星", cls="lb"))
    body.append(S.text(24, oy + 32, "orbit edge-on · 轨道侧面", "nt"))
    body.append(S.text(24, oy + 52, "The star is near the ecliptic pole, much", "nt"))
    body.append(S.text(24, oy + 68, "farther away than drawn (not to scale).", "nt"))
    body.append(S.text(24, oy + 84, "星在黄极附近，实际远得多（未按比例）。", "nt"))

    def loop_panel(px, py, title_en, title_zh, offset_deg, col, dash, note_en, note_zh, cls):
        r = 62
        out = [S.bilabel(px - 92, 42, title_en, title_zh, cls="lb", gap=18),
               S.circle(px, py, r, stroke=col, w=S.W_LINE, dash=dash),
               S.bilabel(px - 92, py + r + 40, note_en, note_zh, cls="nt")]
        nonlocal css
        css += S.spin(cls, T, -1)
        out.append(f'<g transform="translate({px} {py})"><g transform="rotate({-(start + offset_deg)})"><g class="anim {cls}">'
                   f'{S.line(10, 0, r - 7, 0, col, w=S.W_GUIDE, extra=" stroke-opacity=\"0.6\"")}'
                   f'{S.circle(r, 0, 6, fill=col)}</g></g></g>')
        out.append(S.star_icon(px, py, 8))
        return out

    body += loop_panel(410, 196, "If it were parallax", "假如是视差", 180, S.ALT, S.DASH_ALT,
                       "shift: away from where Earth is", "与地球位置方向相反", "plx")
    body += loop_panel(612, 196, "Aberration (observed)", "光行差（实际观测）", 90, S.ACCENT, None,
                       "shift: where Earth is going", "跟随地球运动的方向", "abr")
    body.append(S.line(318, 322, 700, 322, S.GUIDE, w=S.W_GUIDE))
    body.append(S.star_icon(328, 341, 7))
    body.append(S.inline(342, 346, "the star's average position", "星的平均位置", cls="nt"))
    body.append(S.circle(328, 363, 5, fill=S.INK_2))
    body.append(S.inline(342, 367, "where the star appears", "它看上去的位置", cls="nt"))
    body.append(S.text(318, 394, "Loops use the top view's orientation;", "nt"))
    body.append(S.text(318, 410, "looking up from Earth they are mirror-reversed.", "nt"))
    body.append(S.text(318, 426, "两个圈按俯视图的方向画；从地球仰望时左右相反。", "nt"))
    body.append(S.line(318, 450, 340, 450, S.ALT, w=S.W_LINE, dash=S.DASH_ALT))
    body.append(S.inline(348, 454, "where Earth is", "地球的位置", cls="nt"))
    body.append(S.line(318, 472, 340, 472, S.ACCENT, w=S.W_EMPH, head="accent"))
    body.append(S.inline(348, 476, "where Earth is going", "地球运动的方向", cls="nt"))
    body.append(S.text(318, 516, "Same star, same year: the dots stay 90° apart.", "lb"))
    body.append(S.text(318, 534, "同一颗星、同一年：两个点始终相差 90°，即三个月。", "zh"))
    return S.doc(556, "\n".join(body), css=css, defs=S.SUN_DEFS,
                 title="Parallax versus aberration for a star near the ecliptic pole",
                 desc=("Animation: a top view of the Earth's orbit, looking down from the side of a star near the "
                       "ecliptic pole, and a side view showing that star far above the orbit. Two loops show "
                       "the star's yearly shift around its average position: parallax would follow the Earth's "
                       "position, while the observed aberration follows the Earth's direction of motion, a "
                       "quarter of a year ahead."))


def fig_loop_shapes() -> str:
    """3.3b: the aberration loop is a circle at the ecliptic pole and flattens toward the ecliptic."""
    T, kappa_px = 16.0, 58.0
    body, css = [], ""
    cols = [(150, 90, "at the ecliptic pole", "在黄极", "β = 90°"), (360, 40, "halfway", "中间纬度", "β = 40°"),
            (570, 8, "near the ecliptic", "靠近黄道", "β = 8°")]
    cy = 160.0
    for i, (cx, beta, en, zh, lab) in enumerate(cols):
        b = kappa_px * math.sin(math.radians(beta))
        body.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{kappa_px}" ry="{S.f(b)}" fill="none" stroke="{S.ACCENT}" stroke-width="{S.W_LINE}"/>')
        body.append(S.line(cx - 5, cy, cx + 5, cy, S.INK_2, w=S.W_GUIDE) + S.line(cx, cy - 5, cx, cy + 5, S.INK_2, w=S.W_GUIDE))
        body.append(S.text(cx, 52, lab, "lb tab", "middle"))
        body.append(S.inline(cx, 72, en, zh, anchor="middle", cls="nt"))
        # the dot: a point on a unit circle, squashed vertically by sin(beta)
        sb = math.sin(math.radians(beta))
        pts = [(k / 72, kappa_px * math.cos(2 * math.pi * k / 72), -kappa_px * sb * math.sin(2 * math.pi * k / 72))
               for k in range(73)]
        css += S.path_keyframes(f"lp{i}", T, pts)
        body.append(f'<g transform="translate({cx} {cy})"><g class="anim lp{i}"><circle r="6" fill="{S.ACCENT}"/></g></g>')
    # scale bar on the first loop: semi-major axis = kappa
    cx = cols[0][0]
    for x in (cx, cx + kappa_px):
        body.append(S.line(x, cy + kappa_px + 14, x, cy + kappa_px + 24, S.INK_2, w=S.W_GUIDE))
    body.append(S.line(cx, cy + kappa_px + 19, cx + kappa_px, cy + kappa_px + 19, S.INK_2, w=S.W_GUIDE))
    body.append(S.text(cx + kappa_px + 8, cy + kappa_px + 24, "κ ≈ 20.05″", "lb tab"))
    body.append(S.text(360, 274, "Every star's loop has the same long axis κ, along the ecliptic; it flattens by sin β.", "nt", "middle"))
    body.append(S.text(360, 292, "每颗星的小圈长轴都是 κ，沿黄道方向；越靠近黄道越扁（短轴 = κ·sin β）。", "nt", "middle"))
    return S.doc(310, "\n".join(body), css=css,
                 title="Shape of the aberration loop at different ecliptic latitudes",
                 desc=("Three animated loops: a circle of radius kappa for a star at the ecliptic pole, an "
                       "ellipse at latitude 40 degrees and an almost flat line near the ecliptic; the long "
                       "axis is always kappa, about 20.5 arcseconds."))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    lons = sun_longitudes()
    figs = {
        "3-1a-sky-turns.svg": fig_sky_turns(),
        "3-1b-sidereal-vs-solar-day.svg": fig_two_days(),
        "3-2a-sun-drifts-along-ecliptic.svg": fig_sun_drift(lons),
        "3-2b-sun-daily-motion-1900.svg": fig_sun_speed(lons),
        "3-3a-parallax-vs-aberration.svg": fig_parallax_vs_aberration(),
        "3-3b-aberration-loop-shapes.svg": fig_loop_shapes(),
    }
    for name, svg in figs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"{name}: {len(svg.encode()) / 1024:.1f} kB")


if __name__ == "__main__":
    main()
