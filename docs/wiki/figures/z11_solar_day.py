"""Figures 3.1d and 3.1e for Study 014 (z11) wiki section 3.1: why noon to noon is not constant, and the view facing south.

Run from the repository root:  python docs/wiki/figures/z11_solar_day.py
The Sun's place comes from the low-precision formula of the Astronomical Almanac (cited, for illustration only; good to
about 0.01°). It is not an input of the study. Its uneven-pace term (the equation of centre) is checked against the study's own measured ρ (section
3.2, results/sun_motion.json): the ratio of the Sun's fastest to slowest daily motion among the stars.
Writes docs/wiki/figures/z11/3-1e-solar-day-length.svg and 3-1d-facing-south.svg.
"""
from __future__ import annotations

import datetime as dt
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import figstyle as S  # noqa: E402

STUDY = ROOT / "studies" / "014-z11-sky-geometry-and-time"
OUT_B = HERE / "z11" / "3-1e-solar-day-length.svg"
OUT_C = HERE / "z11" / "3-1d-facing-south.svg"
T_STAR = 86164.0905          # stellar day against the equinox (IERS; the study measures 86 164.2 s against the stars)
YEAR = 2026
J2000 = 2451545.0
LAT = 40.0


def jd(y, m, d, h=12.0):
    a = (14 - m) // 12
    yy, mm = y + 4800 - a, m + 12 * a - 3
    jdn = d + (153 * mm + 2) // 5 + 365 * yy + yy // 4 - yy // 100 + yy // 400 - 32045
    return jdn + (h - 12) / 24


def sun(t_jd, ecc=True, obl=True):
    """Apparent longitude λ, right ascension α and declination δ in degrees (Astronomical Almanac, low precision)."""
    n = t_jd - J2000
    L = (280.460 + 0.9856474 * n) % 360
    g = math.radians((357.528 + 0.9856003 * n) % 360)
    lam = L + (1.915 * math.sin(g) + 0.020 * math.sin(2 * g) if ecc else 0.0)
    eps = math.radians(23.439 - 4e-7 * n) if obl else 0.0
    lr = math.radians(lam)
    a = math.degrees(math.atan2(math.cos(eps) * math.sin(lr), math.cos(lr))) % 360
    d = math.degrees(math.asin(math.sin(eps) * math.sin(lr)))
    return lam % 360, a, d, L


def unwrap(x):
    return (x + 180) % 360 - 180


def day_length(t_jd, **kw):
    """True solar day: the sky turns 360° + Δα at 360° per T★, with Δα the Sun's gain in right ascension."""
    h = 0.5
    rate = unwrap(sun(t_jd + h, **kw)[1] - sun(t_jd - h, **kw)[1]) / (2 * h * 86400)    # degrees per second
    return T_STAR / (1 - T_STAR * rate / 360), rate * 86400


def year_days():
    t0 = jd(YEAR, 1, 1)
    return [t0 + k for k in range(365)]


def month_ticks(X):
    out = []
    names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    zh = ["1月", "2月", "3月", "4月", "5月", "6月", "7月", "8月", "9月", "10月", "11月", "12月"]
    t0 = jd(YEAR, 1, 1)
    for m in range(12):
        x = X(jd(YEAR, m + 1, 1) - t0)
        out.append((x, names[m], zh[m]))
    return out


def poly(pts):
    return "M" + " L".join(f"{S.f(x)},{S.f(y)}" for x, y in pts)


def fig_b(rho_measured):
    days = year_days()
    t0 = days[0]
    full = [day_length(t)[0] - 86400 for t in days]
    ell = [day_length(t, obl=False)[0] - 86400 for t in days]
    obl = [day_length(t, ecc=False)[0] - 86400 for t in days]
    eot = [4 * unwrap(sun(t)[3] - sun(t)[1]) for t in days]           # minutes: mean Sun minus true Sun, in time
    i_max, i_min = full.index(max(full)), full.index(min(full))
    # ρ from the same formula: fastest / slowest daily motion in longitude
    dl = [unwrap(sun(t + 0.5)[0] - sun(t - 0.5)[0]) for t in days]
    rho_formula = max(dl) / min(dl)
    da = [day_length(t)[1] for t in days]

    b = []
    b.append(S.bilabel(24, 28, "A · how much longer than 86 400 s each day is, from noon to noon",
                       "A · 每一天从正午到正午比 86 400 秒长多少", gap=15))
    x0, x1, yt, yb = 70, 690, 70, 300
    lo, hi = -30, 35

    def X(k):
        return x0 + k / 365 * (x1 - x0)

    def Y(v):
        return yb - (v - lo) / (hi - lo) * (yb - yt)

    for v in range(-30, 31, 10):
        b.append(S.line(x0, Y(v), x1, Y(v), S.GUIDE if v else S.GUIDE_2, 0.8 if v else 1.2))
        b.append(S.text(x0 - 8, Y(v) + 4, f"{v:+d} s" if v else "0", "nt", "end"))
    for x, en, zh in month_ticks(X):
        b.append(S.text(x + 2, yb + 16, en, "nt"))
    b.append(f'<path d="{poly([(X(k), Y(v)) for k, v in enumerate(ell)])}" fill="none" stroke="{S.SUN}" '
             f'stroke-width="1.5" stroke-dasharray="5 4"/>')
    b.append(f'<path d="{poly([(X(k), Y(v)) for k, v in enumerate(obl)])}" fill="none" stroke="{S.EARTH}" '
             f'stroke-width="1.5" stroke-dasharray="5 4"/>')
    b.append(f'<path d="{poly([(X(k), Y(v)) for k, v in enumerate(full)])}" fill="none" stroke="{S.ACCENT}" '
             f'stroke-width="2.6"/>')
    for i, lab in ((i_max, "max"), (i_min, "min")):
        b.append(S.circle(X(i), Y(full[i]), 3.5, fill=S.ACCENT))
    dd = lambda k: dt.date(YEAR, 1, 1) + dt.timedelta(days=k)  # noqa: E731
    b.append(S.text(X(i_max) - 6, Y(full[i_max]) - 8, f"{full[i_max]:+.1f} s ({dd(i_max):%b} {dd(i_max).day})", "nt", "end",
                    extra=f' style="fill:{S.ACCENT}"'))
    b.append(S.text(X(i_min), Y(full[i_min]) + 18, f"{full[i_min]:+.1f} s ({dd(i_min):%b} {dd(i_min).day})", "nt", "middle",
                    extra=f' style="fill:{S.ACCENT}"'))
    ly = yb + 40
    for col, dash, en, zh in ((S.ACCENT, None, "both causes (the real day)", "两个原因合起来（真实的日）"),
                              (S.SUN, "5 4", "uneven pace only (the Sun fastest in early January)", "只有速率不均（一月初太阳走得最快）"),
                              (S.EARTH, "5 4", "tilt only (the Sun's path is inclined 23.44° to the equator)", "只有倾斜（太阳的路径与赤道成 23.44°）")):
        b.append(S.line(30, ly - 4, 60, ly - 4, col, 2.4 if not dash else 1.5, dash=dash))
        b.append(S.inline(68, ly, en, zh, cls="nt"))
        ly += 18

    # ---- B: the bar
    yB = ly + 22
    b.append(S.bilabel(24, yB, "B · the shortest real day is still 200 s longer than the stellar day",
                       "B · 最短的真实的日仍比恒星日长 200 多秒", gap=15))
    bx0, bx1 = 70, 690
    v0, v1 = 86140, 86440

    def BX(v):
        return bx0 + (v - v0) / (v1 - v0) * (bx1 - bx0)

    by = yB + 42
    smin, smax = 86400 + min(full), 86400 + max(full)
    b.append(S.line(bx0, by, bx1, by, S.GUIDE_2, 1))
    for v in range(86150, 86441, 50):
        b.append(S.line(BX(v), by - 4, BX(v), by + 4, S.GUIDE_2, 1))
        b.append(S.text(BX(v), by + 18, f"{v:,}".replace(",", " "), "nt", "middle"))
    b.append(S.circle(BX(T_STAR), by, 5, fill=S.STAR))
    b.append(S.text(BX(T_STAR), by - 12, f"stellar day 恒星日 {T_STAR:.1f} s", "nt", "middle", extra=f' style="fill:{S.INK}"'))
    b.append(f'<rect x="{S.f(BX(smin))}" y="{by - 6}" width="{S.f(BX(smax) - BX(smin))}" height="12" rx="3" '
             f'fill="{S.ACCENT}" fill-opacity="0.6"/>')
    b.append(S.text(BX(smax), by - 12, f"real days 真实的日 {smin:.0f}–{smax:.0f} s", "nt", "end",
                    extra=f' style="fill:{S.ACCENT}"'))
    b.append(S.line(BX(86400), by - 10, BX(86400), by + 10, S.INK, 1.2))
    gap = smin - T_STAR
    yy = by + 44
    for t_, c_ in [
        (f"The Sun gains at least {min(da):.3f}° of right ascension a day (in September) and at most {max(da):.3f}° (in December).", "nt"),
        (f"The sky turns 360° in {T_STAR:.1f} s, so 1° takes {T_STAR / 360:.2f} s: the extra turn is {min(da):.3f}° × {T_STAR / 360:.2f} s = "
         f"{min(da) * T_STAR / 360:.1f} s at least,", "nt"),
        ("which is why every real day is longer than the stellar day.", "nt"),
        (f"太阳的赤经每天至少增加 {min(da):.3f}°（九月），至多 {max(da):.3f}°（十二月）。天空 {T_STAR:.1f} 秒转 360°，转 1° 要 {T_STAR / 360:.2f} 秒：", "zh"),
        (f"多转的部分至少 {min(da):.3f}° × {T_STAR / 360:.2f} 秒 = {min(da) * T_STAR / 360:.1f} 秒，所以每一个真实的日都比恒星日长。", "zh"),
    ]:
        b.append(S.text(24, yy, t_, c_))
        yy += 15 if c_ == "nt" else 16
        if t_.startswith("which"):
            yy += 4

    # ---- C: equation of time
    yC = yy + 26
    b.append(S.bilabel(24, yC, "C · the daily differences add up: sundial time minus clock time",
                       "C · 每天的差累积起来：日晷时间减钟表时间（时差）", gap=15))
    ct, cb = yC + 34, yC + 184
    elo, ehi = -16, 18

    def EY(v):
        return cb - (v - elo) / (ehi - elo) * (cb - ct)

    for v in (-15, -10, -5, 0, 5, 10, 15):
        b.append(S.line(x0, EY(v), x1, EY(v), S.GUIDE if v else S.GUIDE_2, 0.8 if v else 1.2))
        b.append(S.text(x0 - 8, EY(v) + 4, f"{v:+d} min" if v else "0", "nt", "end"))
    for x, en, zh in month_ticks(X):
        b.append(S.text(x + 2, cb + 16, en, "nt"))
    b.append(f'<path d="{poly([(X(k), EY(v)) for k, v in enumerate(eot)])}" fill="none" stroke="{S.ACCENT}" stroke-width="2.4"/>')
    k1, k2 = eot.index(max(eot)), eot.index(min(eot))
    b.append(S.text(X(k1), EY(eot[k1]) - 8, f"+{eot[k1]:.1f} min", "nt", "middle", extra=f' style="fill:{S.ACCENT}"'))
    b.append(S.text(X(k2) + 14, EY(eot[k2]) + 4, f"{eot[k2]:.1f} min", "nt", "start", extra=f' style="fill:{S.ACCENT}"'))
    yy = cb + 40
    for t_, c_ in [
        ("Check against our own data: in this formula the uneven pace makes the ratio of the Sun's fastest to slowest daily", "nt"),
        (f"motion among the stars ρ = {rho_formula:.4f}; section 3.2 measured ρ = {rho_measured:.4f} from the LASCO frames.", "nt"),
        ("The 23.44° tilt is not measured in this chapter: it is cited.", "nt"),
        (f"与我们自己的数据核对：在这个公式里，速率不均使太阳在恒星间每日移动的最快与最慢之比 ρ = {rho_formula:.4f}；", "zh"),
        (f"3.2 节由 LASCO 帧测得 ρ = {rho_measured:.4f}。23.44° 的倾角本章没有测，是引用值。", "zh"),
        (f"Sun's place: Astronomical Almanac low-precision formula (about 0.01°), year {YEAR}, at noon UT;", "nt"),
        ("for illustration, not an input. Stellar day against the equinox (IERS), because right ascension counts from it.", "nt"),
    ]:
        b.append(S.text(24, yy, t_, c_))
        yy += 15 if c_ == "nt" else 16
    H = int(yy + 14)
    svg = S.doc(H, "\n".join(b), title="Why noon to noon is not constant",
                desc="The length of each day from noon to noon minus 86 400 s through a year, with the two causes "
                     "(the elliptical orbit and the tilt of the Sun's path) drawn separately; a bar showing that the "
                     "shortest real day is still longer than the stellar day; and the equation of time.")
    OUT_B.write_text(svg, encoding="utf-8")
    return dict(max=full[i_max], min=full[i_min], rho=rho_formula, da_min=min(da), da_max=max(da), eot=(eot[k1], eot[k2]),
                i_max=i_max, i_min=i_min)


def fig_c():
    """Two moments for an observer at 40° N facing south, angles across the sky enlarged 20 times."""
    t = jd(YEAR, 12, 20)
    L, dα = day_length(t)
    wait = L - T_STAR
    dec = sun(t)[2]
    alt = 90 - LAT + dec
    zoom = 20
    b = []
    b.append(S.bilabel(24, 28, f"Facing south at {LAT:.0f}° N on December 20: the star comes back first, the Sun later",
                       f"北纬 {LAT:.0f}°、12 月 20 日面朝正南：星先回来，太阳后到", gap=15))
    pw, ph, gy = 320, 200, 0
    panels = [
        (24, "after one stellar day, 23 h 56 min 4.1 s", "一个恒星日之后：23 时 56 分 4.1 秒", 0.0, -dα),
        (376, f"after the true solar day, 24 h 0 min {L - 86400:.1f} s", f"一个真太阳日之后：24 小时 0 分钟 {L - 86400:.1f} 秒", dα, 0.0),
    ]
    top = 66
    for px, en, zh, star_ha, sun_ha in panels:
        gy = top + ph
        b.append(f'<rect x="{px}" y="{top}" width="{pw}" height="{ph}" rx="6" fill="#0E1830" stroke="{S.GUIDE}"/>')
        b.append(f'<rect x="{px}" y="{gy - 26}" width="{pw}" height="26" fill="{S.GROUND}"/>')
        cx = px + pw / 2
        b.append(S.line(cx, top + 8, cx, gy - 26, S.GUIDE_2, 1, dash="4 4"))
        b.append(S.text(cx, gy - 10, "S 南", "nt", "middle"))
        b.append(S.text(px + 10, gy - 10, "E 东", "nt"))
        b.append(S.text(px + pw - 10, gy - 10, "W 西", "nt", "end"))
        b.append(S.text(cx + 4, top + 18, "meridian 子午线", "nt"))
        scale = 2.6                               # px per degree of hour angle on the sky, before the zoom
        y_obj = gy - 26 - alt * 4.2

        def xpos(ha):                             # ha > 0: west of the meridian
            return cx + ha * zoom * scale * math.cos(math.radians(dec))

        b.append(S.star(xpos(star_ha), y_obj, -0.5))
        b.append(S.text(xpos(star_ha), y_obj - 14, "star 星", "nt", "middle", extra=f' style="fill:{S.STAR}"'))
        b.append(S.sun(xpos(sun_ha), y_obj, 9))
        b.append(S.text(xpos(sun_ha), y_obj + 26, "Sun 太阳", "nt", "middle", extra=f' style="fill:{S.SUN}"'))
        if sun_ha < 0:
            b.append(S.line(xpos(sun_ha) + 12, y_obj, xpos(star_ha) - 8, y_obj, S.ACCENT, 1.2, head="accent"))
        b.append(S.bilabel(px, gy + 24, en, zh, cls="nt", gap=15))
    yy = top + ph + 74
    for t_, c_ in [
        ("Yesterday at noon the star and the Sun crossed the meridian together. After one stellar day the star is back;", "nt"),
        (f"the Sun has moved {dα:.3f}° east among the stars, and the sky needs {dα:.3f}° × {T_STAR / 360:.2f} s/° = {wait:.0f} s", "nt"),
        (f"({wait / 60:.1f} min) more to bring it to the meridian. Angles across the sky are drawn 20 times larger.", "nt"),
        ("Near the equinoxes the wait is about 3.6 min; near the December solstice, about 4.4 min.", "nt"),
        (f"昨天正午，这颗星与太阳一起过子午线。一个恒星日之后星回来了；太阳却在恒星间往东挪了 {dα:.3f}°，", "zh"),
        (f"天空还要多转 {dα:.3f}° × {T_STAR / 360:.2f} 秒/度 = {wait:.0f} 秒（{wait / 60:.1f} 分钟）才把它带到子午线。", "zh"),
        ("天空中的角度放大了 20 倍画。春分、秋分前后要多等约 3.6 分钟；十二月冬至前后约 4.4 分钟。", "zh"),
    ]:
        b.append(S.text(24, yy, t_, c_))
        yy += 15 if c_ == "nt" else 16
        if t_.startswith("Near the"):
            yy += 4
    H = int(yy + 12)
    svg = S.doc(H, "\n".join(b), title="Facing south: the star comes back first, the Sun later",
                desc="Two views of the southern sky from 40 degrees north on December 20. After one stellar day a star "
                     "that crossed the meridian with the Sun yesterday is back on the meridian while the Sun is still "
                     "to the east; after the true solar day the Sun is on the meridian and the star has moved west.",
                defs=S.SUN_DEFS)
    OUT_C.write_text(svg, encoding="utf-8")
    return dict(dα=dα, wait=wait, L=L)


def main():
    rho = json.loads((STUDY / "results" / "sun_motion.json").read_text(encoding="utf-8"))["rho"]["rho1"]
    rb = fig_b(rho)
    rc = fig_c()
    print(OUT_B.name, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in rb.items()})
    print(OUT_C.name, {k: round(v, 4) for k, v in rc.items()})


if __name__ == "__main__":
    main()
