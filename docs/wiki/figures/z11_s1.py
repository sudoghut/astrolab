"""Figures for Study 014 (z11) wiki section 3.1, step S1: the stellar day from our own camera frames.

Run from the repository root, after the study:  python docs/wiki/figures/z11_s1.py
Reads studies/014-z11-sky-geometry-and-time/results/sky_rotation.json (no network).
Writes docs/wiki/figures/z11/3-1a-masn01-night.svg and 3-1c-counting-turns.svg.
Design rules: design/031-plan_wiki-figure-design-language-and-animated-svg-figures.md.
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

OUT = HERE / "z11"
RES = ROOT / "studies" / "014-z11-sky-geometry-and-time" / "results" / "sky_rotation.json"
CLOCK_DAY = 86400.0


def rotate(v, a, phi):
    c, s = math.cos(phi), math.sin(phi)
    d = sum(v[i] * a[i] for i in range(3))
    cr = (a[1] * v[2] - a[2] * v[1], a[2] * v[0] - a[0] * v[2], a[0] * v[1] - a[1] * v[0])
    return tuple(v[i] * c + cr[i] * s + a[i] * d * (1 - c) for i in range(3))


def to_pix(v, cam):
    th = math.acos(max(-1.0, min(1.0, v[2])))
    az = math.atan2(v[1], v[0])
    r = cam[2] * th * (1 + cam[3] * th ** 2 + cam[4] * th ** 4)
    return cam[0] + r * math.cos(az), cam[1] + r * math.sin(az), th


def fig_night(r) -> str:
    n1 = r["night1"]
    cam, ax = n1["camera"], n1["axis"]
    phis = [math.radians(p) for p in n1["phi_deg"]]
    H = 560
    cx, cy, scale = 272, 272, 0.43            # image pixel -> plate: centre of the zenith at (cx, cy)

    def P(x, y):
        return cx + (x - cam[0]) * scale, cy + (y - cam[1]) * scale

    body = []
    # the 70 deg circle (the edge of what was used) and the horizon
    for zen, dash, col in ((70, "4 4", S.GUIDE), (90, None, S.GUIDE_2)):
        pts = []
        for k in range(73):
            a = 2 * math.pi * k / 72
            v = (math.sin(math.radians(zen)) * math.cos(a), math.sin(math.radians(zen)) * math.sin(a),
                 math.cos(math.radians(zen)))
            x, y, _ = to_pix(v, cam)
            pts.append("%s,%s" % tuple(map(S.f, P(x, y))))
        d = f' stroke-dasharray="{dash}"' if dash else ""
        body.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{S.W_GUIDE}"{d}/>')
    # the measured star positions in the five frames (data)
    for xy in n1["detections_px"]:
        for x, y in xy:
            X, Y = P(x, y)
            body.append(S.circle(X, Y, 1.6, stroke=S.INK_2, w=0.8, extra=' opacity="0.7"'))
    # the fitted sky: each star on the sphere, turned through the night; arc + moving dot
    css = []
    period, nstep = 16.0, 10
    phi_end = phis[-1]
    for k, (lat, lon) in enumerate(zip(n1["star_lat_deg"], n1["star_lon_deg"])):
        la, lo = math.radians(lat), math.radians(lon)
        v = (math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))
        arc, kf, low = [], [], False
        for i in range(nstep + 1):
            w = rotate(v, ax, phi_end * i / nstep)
            x, y, th = to_pix(w, cam)
            low |= th > math.radians(80)
            X, Y = P(x, y)
            arc.append(f"{S.f(X)},{S.f(Y)}")
            kf.append((i / nstep, X, Y))
        if low:                                  # only stars that stay well above the horizon all night
            continue
        body.append(f'<polyline points="{" ".join(arc)}" fill="none" stroke="{S.ACCENT}" stroke-width="0.8" opacity="0.45"/>')
        name = f"s{k}"
        css.append(S.path_keyframes(name, period, kf))
        body.append(f'<g class="anim {name}" style="transform: translate({S.f(kf[0][1])}px, {S.f(kf[0][2])}px)">'
                    f'{S.circle(0, 0, 2.2, fill=S.ACCENT)}</g>')
    # the pole: the one point that does not move
    px, py, _ = to_pix(ax, cam)
    PX, PY = P(px, py)
    body.append(S.circle(PX, PY, 7, stroke=S.INK, w=S.W_LINE))
    body.append(S.line(PX - 11, PY, PX + 11, PY, S.INK, w=1.0) + S.line(PX, PY - 11, PX, PY + 11, S.INK, w=1.0))
    body.append(S.line(PX + 10, PY + 10, 440, 470, S.INK_2, w=1.0))
    zx, zy = P(cam[0], cam[1])
    body.append(S.circle(zx, zy, 2.5, fill=S.INK_2))
    body.append(S.text(zx + 6, zy - 6, "optical axis · 光轴", "nt"))
    # legend and readout (right column)
    X0 = 540
    body.append(S.bilabel(X0, 52, "MASN01, Maryland", "马里兰 MASN01 全天相机"))
    body.append(S.bilabel(X0, 92, "2024-01-11, 01-09 UTC", "01–09 UTC，8 小时，5 帧"))
    body.append(S.circle(X0 + 4, 142, 1.8, stroke=S.INK_2, w=0.8) + S.text(X0 + 14, 146, "star found in a frame", "nt"))
    body.append(S.text(X0 + 14, 162, "某一帧中找到的星", "zh"))
    body.append(S.circle(X0 + 4, 188, 2.2, fill=S.ACCENT) + S.text(X0 + 14, 192, "one rigid sphere, turned", "nt"))
    body.append(S.text(X0 + 14, 208, "同一个刚性球面转过去", "zh"))
    body.append(S.text(X0, 250, f"{n1['n_stars']} stars, one turning", "nt"))
    body.append(S.text(X0, 266, f"{n1['n_stars']} 颗星，一个转动", "zh"))
    body.append(S.text(X0, 292, f"misses by {n1['rms_px']:.2f} px rms", "nt"))
    body.append(S.text(X0, 308, f"均方根偏差 {n1['rms_px']:.2f} 像素", "zh"))
    body.append(S.bilabel(440, 488, "the point that does not move", "唯一不动的点", anchor="start", cls="nt"))
    body.append(S.text(X0, 380, f"turned {abs(n1['phi_deg'][-1]):.2f}° in", "nt"))
    body.append(S.text(X0, 396, "8 h of clock time", "nt"))
    body.append(S.text(X0, 412, "8 小时转过的角度", "zh"))
    body.append(S.text(24, H - 18, "Pixels as the camera stored them; arcs are the fitted motion over the night "
                                   "(sped up to 16 s).", "nt"))
    return S.doc(H, "\n".join(body), title="One night of stars from the MASN01 camera, fitted by one rigid rotation",
                 desc="Star positions found in five frames of the night of 2024-01-10/11 and the motion of one rigid "
                      "sphere turning about a fixed point fitted to them.", css="".join(css))


def fig_turns(r) -> str:
    fit = r["fit"]
    T, alpha = fit["T_s"], fit["alpha"]
    E1 = fit["rows"][0]["exptime"]
    sm = math.radians(r["horizon"]["sigma_m_used_deg"])
    rejected = set(r["horizon"]["rejected"])
    pts = []
    for row in fit["rows"]:
        tt = row["dt"] + alpha * (row["exptime"] - E1)
        n = round((row["phi"] - row["m"] + 2 * math.pi * tt / T) / (2 * math.pi))
        total = 2 * math.pi * n - (row["phi"] - row["m"])
        lead = math.degrees(total) - 360.0 * tt / CLOCK_DAY
        model = 360.0 * tt / T - 360.0 * tt / CLOCK_DAY
        sig = math.degrees(math.hypot(row["sigma"], 0.0 if row["label"].startswith("night1") else sm))
        pts.append((row["dt"] / 86400.0, lead, lead - model, sig, row["label"]))
    H = 540
    L, R, T0, B0, T1, B1 = 84, 690, 64, 300, 392, 478
    xmax, ymax = 380.0, 400.0
    X = lambda d: L + (R - L) * d / xmax
    Y = lambda v: B0 - (B0 - T0) * v / ymax
    Yr = lambda v: (T1 + B1) / 2 - (B1 - T1) / 2 * v / 1.0     # residual panel, +-1 deg
    b = []
    for v in range(0, 401, 100):
        b.append(S.line(L, Y(v), R, Y(v), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(v) + 4, f"{v}°", "nt", "end"))
    for d in range(0, 381, 60):
        b.append(S.line(X(d), B0, X(d), B0 + 4, S.GUIDE_2, w=1.0) + S.text(X(d), B0 + 18, str(d), "nt", "middle"))
    b.append(S.text((L + R) / 2, B0 + 36, "days after the first night · 第一夜之后的天数", "nt", "middle"))
    b.append(S.bilabel(L, 30, "How far the stars run ahead of the clock's day",
                       "恒星比钟表的一天多转了多少"))
    # the alternative: the sky turns once per clock day
    b.append(S.line(L, Y(0), R, Y(0), S.ALT, w=S.W_LINE, dash="6 5"))
    b.append(S.text(R, Y(0) - 8, "if the sky turned once per 86 400 s · 若一天 86 400 秒转一圈", "nt", "end"))
    # the fit
    b.append(S.line(X(0), Y(0), X(xmax), Y(360 * xmax * 86400 * (1 / T - 1 / CLOCK_DAY)), S.ACCENT, w=S.W_EMPH))
    for d, lead, res, sig, lab in pts:
        if lab in rejected:
            b.append(S.circle(X(d), Y(lead), 4.5, stroke=S.INK_2, w=1.2))
        else:
            b.append(S.circle(X(d), Y(lead), 4.5, fill=S.ACCENT))
    b.append(S.bilabel(X(12), Y(330), f"T★ = {T:,.1f} s, interval {r['statement_lo_s']}–{r['statement_hi_s']} s".replace(",", " ", 1),
                       f"区间 {r['statement_lo_s']}–{r['statement_hi_s']} 秒"))
    # residual panel
    b.append(S.line(L, Yr(0), R, Yr(0), S.ACCENT, w=1.0))
    for v in (-1, 1):
        b.append(S.line(L, Yr(v), R, Yr(v), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Yr(v) + 4, f"{v:+d}°", "nt", "end"))
    b.append(S.text(L - 8, Yr(0) + 4, "0", "nt", "end"))
    for d, lead, res, sig, lab in pts:
        x = X(d)
        b.append(S.line(x, Yr(res - sig), x, Yr(res + sig), S.INK_2, w=1.0))
        if lab in rejected:
            yy = Yr(max(-1.05, min(1.05, res)))
            b.append(S.circle(x, yy, 3.5, stroke=S.INK_2, w=1.2))
            b.append(S.text(x - 8, Yr(-0.75), "horizon check failed · 地平线检验未过", "nt", "end"))
        else:
            b.append(S.circle(x, Yr(res), 3.5, fill=S.ACCENT))
    b.append(S.text(L, T1 - 14, "left over after the fit (bars: 1σ, with the camera's turning) · 拟合后剩下的（误差棒 1σ，含相机转动）", "nt"))
    b.append(S.text(24, H - 16, f"{len(pts)} frames of MASN01, 2024-01-11 to 2025-01-10; hollow: dropped by the "
                                "pre-set horizon rule.", "nt"))
    return S.doc(H, "\n".join(b), title="The stars run ahead of the clock by about one degree a day",
                 desc="Angle by which the measured star rotation leads one turn per 86 400 s, for each MASN01 frame, "
                      "with the straight-line fit that gives the stellar day, and the residuals.")


def main():
    r = json.loads(RES.read_text(encoding="utf-8"))
    for name, svg in (("3-1a-masn01-night.svg", fig_night(r)), ("3-1c-counting-turns.svg", fig_turns(r))):
        (OUT / name).write_text(svg, encoding="utf-8")
        print(name, len(svg.encode()), "bytes")


if __name__ == "__main__":
    main()
