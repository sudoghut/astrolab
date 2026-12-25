"""Figures for the Z12 wiki page (study 015, scale and gravity of the Solar System).

Reads studies/015-z12-solar-system-scale-and-gravity/results/*.json (run the study first) and writes
z12/*.svg. Every plotted number comes from the saved results; the ellipse of figure 2 is refitted with the
study's own ellipse_fit on the saved path. Design language: design/031 (figstyle.py).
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

OUT = HERE / "z12"
STUDY = ROOT / "studies" / "015-z12-solar-system-scale-and-gravity"
RES = STUDY / "results"
T0_JD = 2446800.5
AU_KM = 149597870.7
IAU_INV = {"Mercury": 6023600.0, "Venus": 408523.71, "EMB": 328900.56, "Mars": 3098703.59,
           "Jupiter": 1047.348644, "Saturn": 3497.9018, "Uranus": 22902.98, "Neptune": 19412.26}
NAMES = [("Sun", "太阳"), ("Mercury", "水星"), ("Venus", "金星"), ("Mars", "火星"), ("Jupiter", "木星"),
         ("Saturn", "土星"), ("Uranus", "天王星"), ("Neptune", "海王星")]
PLANETS = ["Mercury", "Venus", "EMB", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
TEL_COL = {"W1": S.EARTH, "W6": S.ACCENT, "B7": S.SUN}


def load(name):
    return json.loads((RES / f"{name}.json").read_text(encoding="utf-8"))


def orbits_module():
    spec = importlib.util.spec_from_file_location("s12_orbits_fig", STUDY / "s12_orbits.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def year(t):
    return 2000.0 + (np.asarray(t, float) + T0_JD - 2451545.0) / 365.25


# ---------------------------------------------------------------------------------------------------
def fig_residuals():
    """Residuals of every place, one row per body, both coordinates."""
    r = load("residuals")
    t = year(r["t"])
    body = np.array(r["body"])
    tel = np.array(r["tel"])
    ra = np.array([np.nan if x is None else x for x in r["ra"]], float)
    de = np.array([np.nan if x is None else x for x in r["de"]], float)
    a_ra = np.array(r["active_ra"], bool)
    a_de = np.array(r["active_de"], bool)
    rows = [(-1, "Sun", "太阳")] + [(PLANETS.index(n), n, z) for n, z in NAMES[1:]]
    L, R, T, RH = 150, 696, 74, 52
    X = lambda y: L + (R - L) * (y - 1977.0) / (1997.0 - 1977.0)
    H = T + RH * len(rows) + 70
    b = [S.bilabel(24, 30, "Every place minus the fitted motion, 1977–1996 (arcsec)",
                   "每一个位置减去拟合的运动，1977–1996 年（角秒）")]
    for yy in range(1978, 1997, 2):
        b.append(S.line(X(yy), T - 6, X(yy), T + RH * len(rows), S.GUIDE, w=S.W_GUIDE))
        b.append(S.text(X(yy), T + RH * len(rows) + 16, str(yy), "nt", "middle"))
    for k, (bi, en, zh) in enumerate(rows):
        y0 = T + RH * k + RH / 2
        Y = lambda v: y0 - max(-2.0, min(2.0, v)) * (RH / 2 - 4) / 2.0
        b.append(S.line(L, y0, R, y0, S.GUIDE_2, w=S.W_GUIDE))
        b.append(S.text(24, y0 - 2, en, "lb") + S.text(24, y0 + 14, zh, "zh"))
        m = body == bi
        sig = []
        dots = {te: set() for te in TEL_COL}
        for arr, act in ((ra, a_ra), (de, a_de)):
            ok = m & act & np.isfinite(arr)
            sig.append(float(np.sqrt(np.mean(arr[ok] ** 2))) if ok.any() else float("nan"))
            for ti, vi, te in zip(t[ok], arr[ok], tel[ok]):
                # one dot per half pixel: the figure is read by density, and this keeps the file small
                dots[te].add((round(X(ti) * 2) / 2, round(Y(vi) * 2) / 2))
        for te, ds in dots.items():
            if ds:
                d = "".join(f"M{x:g} {yv:g}h0" for x, yv in sorted(ds))
                b.append(f'<path d="{d}" stroke="{TEL_COL[te]}" stroke-opacity="0.55" stroke-width="1.8" '
                         f'stroke-linecap="round" fill="none"/>')
        rms = math.sqrt((sig[0] ** 2 + sig[1] ** 2) / 2)
        b.append(S.text(L - 8, y0 + 4, f"{rms:.2f}″", "nt tab", "end"))
    b.append(S.text(L - 8, T - 10, "rms", "nt", "end"))
    yl = H - 34
    x = 24
    for te, en, zh in (("W1", "W1J00 Washington 6-inch", "华盛顿六英寸，1977–82"),
                       ("W6", "W2J00 Washington 6-inch", "华盛顿六英寸，1985–96"),
                       ("B7", "W2J00 Black Birch 7-inch", "新西兰黑桦七英寸，1985–96")):
        b.append(S.circle(x + 4, yl - 4, 4, fill=TEL_COL[te]) + S.text(x + 14, yl, en, "nt") + S.text(x + 14, yl + 15, zh, "zh"))
        x += 228
    b.append(S.text(R, T - 10, "rows clipped at ±2″ · 每行截到 ±2″", "nt", "end"))
    return S.doc(H, "\n".join(b), title="Residuals of the fit, by body",
                 desc="For the Sun and each planet, the observed right ascension and declination minus the fitted "
                      "N-body motion, 1977 to 1996, coloured by instrument; the root-mean-square residual is printed "
                      "for each body.")


# ---------------------------------------------------------------------------------------------------
def fig_earth_orbit(O):
    """Earth's distance from the Sun and its departure from one fixed ellipse."""
    e = load("earth_path")
    orb = load("orbits")
    t = year(e["t"])
    P = np.stack([e["x"], e["y"], e["z"]], 1)
    el = O.ellipse_fit(P)
    nrm = el["normal"]
    e1 = P[0] - (P[0] @ nrm) * nrm
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(nrm, e1)
    x, y, z = P @ e1, P @ e2, P @ nrm
    th = np.arctan2(y, x)
    rr = np.hypot(x, y)
    dr = (rr - el["p"] / (1 + el["e"] * np.cos(th - el["varpi"]))) * AU_KM
    dz = z * AU_KM
    st = orb["statement"]
    L, R = 110, 696
    X = lambda v: L + (R - L) * (v - 1977.0) / (1997.0 - 1977.0)
    H = 560
    b = [S.bilabel(24, 30, "Earth's path, 1977–1996: one ellipse to within a few thousand km",
                   "地球的路径，1977–1996 年：与一个椭圆相差不过几千千米")]
    # top: distance from the Sun
    T1, H1 = 82, 150
    r = np.asarray(e["r"])
    lo, hi = 0.980, 1.020
    Y1 = lambda v: T1 + H1 * (hi - v) / (hi - lo)
    for v in (0.985, 1.0, 1.015):
        b.append(S.line(L, Y1(v), R, Y1(v), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y1(v) + 4, f"{v:.3f}", "nt", "end"))
    b.append(S.text(24, T1 - 16, "distance from the Sun (U)", "nt") + S.text(210, T1 - 16, "到太阳的距离（U）", "zh"))
    pts = " ".join(f"{S.f(X(a))},{S.f(Y1(v))}" for a, v in zip(t, r))
    b.append(f'<polyline points="{pts}" fill="none" stroke="{S.EARTH}" stroke-width="{S.W_LINE}"/>')
    # bottom: departure from the ellipse
    T2, H2 = 290, 160
    lim = 8000.0
    Y2 = lambda v: T2 + H2 / 2 - v * (H2 / 2) / lim
    for v in (-8000, -4000, 0, 4000, 8000):
        b.append(S.line(L, Y2(v), R, Y2(v), S.GUIDE if v else S.GUIDE_2, w=S.W_GUIDE)
                 + S.text(L - 8, Y2(v) + 4, f"{v:+d}".replace("+0", "0"), "nt", "end"))
    b.append(S.text(24, T2 - 16, "departure from the ellipse (km)", "nt") + S.text(240, T2 - 16, "偏离椭圆（千米）", "zh"))
    pts = " ".join(f"{S.f(X(a))},{S.f(Y2(v))}" for a, v in zip(t, dr))
    b.append(f'<polyline points="{pts}" fill="none" stroke="{S.ACCENT}" stroke-width="{S.W_LINE}"/>')
    pts = " ".join(f"{S.f(X(a))},{S.f(Y2(v))}" for a, v in zip(t, dz))
    b.append(f'<polyline points="{pts}" fill="none" stroke="{S.ALT}" stroke-width="1" stroke-dasharray="{S.DASH_ALT}"/>')
    for yy in range(1978, 1997, 2):
        b.append(S.text(X(yy), T2 + H2 + 18, str(yy), "nt", "middle"))
    b.append(S.line(R - 250, T2 - 14, R - 228, T2 - 14, S.ACCENT) + S.text(R - 222, T2 - 10, "in the plane · 面内", "nt"))
    b.append(S.line(R - 110, T2 - 14, R - 88, T2 - 14, S.ALT, dash=S.DASH_ALT) + S.text(R - 82, T2 - 10, "out of it · 面外", "nt"))
    mx = float(np.max(np.hypot(dr, dz)))
    b.append(S.text(24, H - 52, f"Largest departure on this 5-day sampling {mx:,.0f} km; stated bound {float(st['D_max_km']):,.0f} km (5σ + variants).", "nt"))
    b.append(S.text(24, H - 34, f"a = {st['aE_lo']}–{st['aE_hi']} U, e = {st['eE_lo']}–{st['eE_hi']}. The departures are the other planets' pulls.", "nt"))
    b.append(S.text(24, H - 16, "偏离来自其他行星的拉力：拟合的运动里有它们，一个固定的椭圆里没有。", "zh"))
    return S.doc(H, "\n".join(b), title="Earth's orbit and its departure from one ellipse",
                 desc="Top: the fitted Earth-Moon barycentre's distance from the Sun over 1977 to 1996. Bottom: its "
                      "departure from the single best-fitting ellipse with the Sun at a focus, in the plane and out "
                      "of it, in kilometres.")


# ---------------------------------------------------------------------------------------------------
def fig_q():
    orb = load("orbits")
    p = orb["parameters"]["q"]
    st = orb["statement"]
    pre = orb["configurations"]["prereg"]["parameters"]["q"]
    s = 1e-7
    L, R = 130, 560
    xlo, xhi = -14.0, 14.0
    X = lambda v: L + (R - L) * (v - xlo) / (xhi - xlo)
    H = 330
    b = [S.bilabel(24, 30, "How close is the pull to the inverse square? q − 2, in units of 10⁻⁷",
                   "引力离平方反比有多近？q − 2，以 10⁻⁷ 为单位")]
    T = 90
    for v in range(-12, 13, 4):
        b.append(S.line(X(v), T - 10, X(v), T + 150, S.GUIDE, w=S.W_GUIDE) + S.text(X(v), T + 168, f"{v:+d}".replace("+0", "0"), "nt", "middle"))
    v0 = (p["value"] - 2) / s
    lo, hi = (float(st["q_lo"]) - 2) / s, (float(st["q_hi"]) - 2) / s
    k5 = 5 * p["sigma"] / s
    y = T + 20
    b.append(S.text(24, y + 4, "this study", "lb") + S.text(24, y + 20, "本研究", "zh"))
    b.append(f'<rect x="{S.f(X(lo))}" y="{y - 7}" width="{S.f(X(hi) - X(lo))}" height="14" rx="3" fill="{S.ACCENT}" fill-opacity="0.35"/>')
    b.append(f'<rect x="{S.f(X(v0 - k5))}" y="{y - 7}" width="{S.f(X(v0 + k5) - X(v0 - k5))}" height="14" rx="3" fill="{S.ACCENT}" fill-opacity="0.55"/>')
    b.append(S.circle(X(v0), y, 4, fill=S.INK))
    b.append(S.text(X(hi) + 8, y + 4, f"{st['q_lo']}–{st['q_hi']}", "nt"))
    y2 = T + 64
    b.append(S.text(24, y2 + 4, "pre-registered", "nt") + S.text(24, y2 + 20, "预注册配置（停止）", "zh"))
    b.append(S.circle(X((pre - 2) / s), y2, 4, fill="none", stroke=S.INK_2, w=1.5))
    b.append(S.text(X((pre - 2) / s) + 10, y2 + 4, "stopped at gate (b) · 停在检验 (b)", "nt"))
    y3 = T + 112
    g = 1.6
    b.append(S.text(24, y3 + 4, "relativity", "nt") + S.text(24, y3 + 20, "相对论", "zh"))
    b.append(S.line(X(0), y3, X(g), y3, S.ALT, w=S.W_EMPH, dash=S.DASH_ALT))
    b.append(S.text(X(g) + 8, y3 + 4, "1.6: Mercury's perihelion · 水星近日点", "nt"))
    b.append(S.text(24, H - 52, f"Dark band: 5σ = {k5:.1f}; light band adds the largest variant shift δ = {p['delta'] / s:.1f} (V4).", "nt"))
    b.append(S.text(24, H - 34, "Relativity would mimic a shift of 1.6 (43″ per century at Mercury): inside the interval, so unseen (D3).", "nt"))
    b.append(S.text(24, H - 16, "深色带：5σ；浅色带再加上最大的变体移动 δ。相对论的移动在区间之内：这条边界看不到它（D3）。", "zh"))
    return S.doc(H, "\n".join(b), title="The power of the distance in the law of gravitation",
                 desc="The interval for q minus 2 from this study, its five-sigma part and the variant part, the "
                      "stopped pre-registered configuration's value, and the shift by which a power law would mimic "
                      "the relativistic perihelion advance of Mercury.")


# ---------------------------------------------------------------------------------------------------
def fig_scale():
    orb = load("orbits")
    st = orb["statement"]
    z11 = orb["z11_comparison"]
    L, R = 230, 580
    xlo, xhi = 100.0, 190.0
    X = lambda v: L + (R - L) * (v - xlo) / (xhi - xlo)
    H = 330
    b = [S.bilabel(24, 30, "The size of Earth's orbit, by two routes (million km)",
                   "地球轨道的大小，两条路线（百万千米）")]
    T = 86
    for v in range(100, 191, 10):
        b.append(S.line(X(v), T - 10, X(v), T + 150, S.GUIDE, w=S.W_GUIDE) + S.text(X(v), T + 168, str(v), "nt", "middle"))
    rows = [(float(st["AU_lo_km"]) / 1e6, float(st["AU_hi_km"]) / 1e6, "Z12: light time × c", "Z12：光行时间 × c", S.ACCENT, None),
            (z11["semi_minor_mkm"][0], z11["semi_minor_mkm"][1], "Z12: semi-minor axis", "Z12：半短轴", S.ACCENT, S.DASH_ALT),
            (z11["z11"][0], z11["z11"][1], "Z11: aberration (1730s)", "Z11：光行差（1730 年代）", S.EARTH, None)]
    for k, (lo, hi, en, zh, col, dash) in enumerate(rows):
        y = T + 14 + 44 * k
        b.append(S.text(24, y + 4, en, "lb") + S.text(24, y + 20, zh, "zh"))
        if dash:
            b.append(f'<rect x="{S.f(X(lo))}" y="{y - 7}" width="{S.f(X(hi) - X(lo))}" height="14" rx="3" fill="none" stroke="{col}" stroke-dasharray="{dash}"/>')
        else:
            b.append(f'<rect x="{S.f(X(lo))}" y="{y - 7}" width="{S.f(X(hi) - X(lo))}" height="14" rx="3" fill="{col}" fill-opacity="0.5"/>')
        b.append(S.text(X(hi) + 6, y + 4, f"{math.floor(lo * 10) / 10:.1f}–{math.ceil(hi * 10) / 10:.1f}", "nt"))  # rounded outward
    b.append(S.line(X(AU_KM / 1e6), T - 14, X(AU_KM / 1e6), T + 150, S.SUN, w=S.W_LINE, dash=S.DASH_GUIDE))
    b.append(S.text(X(AU_KM / 1e6), T - 18, "IAU 149.6 (comparison · 对照)", "nt", "middle"))
    b.append(S.text(24, H - 52, f"Light across a_E takes {st['T_lo_s']}–{st['T_hi_s']} s. The light time is the widest link: dropping", "nt"))
    b.append(S.text(24, H - 34, "the single-limb sightings (V5) moves it by 4σ. Z12 narrows Z11 by a factor of four and adds gravity.", "nt"))
    b.append(S.text(24, H - 16, f"光走过 a_E 要 {st['T_lo_s']}–{st['T_hi_s']} 秒。光行时间是最宽的一环。Z12 把 Z11 的区间收窄到四分之一。", "zh"))
    return S.doc(H, "\n".join(b), title="The astronomical unit from light time, compared with Z11",
                 desc="The astronomical unit from this study's light-time constant, the semi-minor axis that follows, "
                      "Z11's interval for the Earth-Sun distance from aberration, and the IAU value as a comparison.")


# ---------------------------------------------------------------------------------------------------
def fig_masses():
    orb = load("orbits")
    m = orb["S6"]["masses"]
    rb = orb["S6"]["route_b"]
    rows = [("Venus", "金星"), ("EMB", "地球+月球"), ("Mars", "火星"), ("Jupiter", "木星"),
            ("Saturn", "土星"), ("Uranus", "天王星"), ("Neptune", "海王星")]
    L, R = 150, 440
    lg_lo, lg_hi = math.log10(0.3), math.log10(2.0)
    X = lambda v: L + (R - L) * (math.log10(v) - lg_lo) / (lg_hi - lg_lo)
    T, RH = 84, 40
    H = T + RH * len(rows) + 96
    b = [S.bilabel(24, 30, "Planet masses from the planets' pulls (a) and from their moons (b), relative to IAU 2009",
                   "由行星间的拉力 (a) 与由卫星 (b) 得到的行星质量，相对于 IAU 2009 的值")]
    for v in (0.3, 0.5, 0.7, 1.0, 1.5, 2.0):
        b.append(S.line(X(v), T - 10, X(v), T + RH * len(rows), S.GUIDE_2 if v == 1.0 else S.GUIDE, w=S.W_GUIDE))
        b.append(S.text(X(v), T + RH * len(rows) + 16, f"{v:g}", "nt", "middle"))
    b.append(S.text(X(1.0), T - 14, "IAU 2009 = 1", "nt", "middle"))
    b.append(S.text(696, T - 14, "ratio to IAU 2009 · 与 IAU 2009 之比", "nt", "end"))
    for k, (n, zh) in enumerate(rows):
        y = T + RH * k + RH / 2
        ref = 1.0 / IAU_INV[n]
        en = "Earth+Moon" if n == "EMB" else n
        b.append(S.text(24, y, en, "lb") + S.text(24, y + 15, zh, "zh"))
        a = m[n]["route_a"]
        lo, hi = max(a["lo"] / ref, 0.3), min(a["hi"] / ref, 2.0)
        b.append(f'<rect x="{S.f(X(lo))}" y="{S.f(y - 10)}" width="{S.f(max(X(hi) - X(lo), 2))}" height="8" rx="2" fill="{S.ACCENT}" fill-opacity="0.6"/>')
        if n in rb:
            lo2, hi2 = rb[n]["lo"] / ref, rb[n]["hi"] / ref
            b.append(f'<rect x="{S.f(X(lo2))}" y="{S.f(y + 1)}" width="{S.f(max(X(hi2) - X(lo2), 2))}" height="8" rx="2" fill="{S.SUN}" fill-opacity="0.8"/>')
            b.append(S.text(696, y + 9, f"(b) {lo2:.4f}–{hi2:.4f}", "nt tab", "end"))
        b.append(S.text(696, y - 3, f"(a) {a['lo'] / ref:.3f}–{a['hi'] / ref:.3f}", "nt tab", "end"))
    yl = H - 62
    b.append(f'<rect x="24" y="{yl - 9}" width="18" height="8" rx="2" fill="{S.ACCENT}" fill-opacity="0.6"/>'
             + S.text(48, yl, "(a) mutual pulls in the fit of the places · 位置拟合中的相互拉力", "nt"))
    b.append(f'<rect x="24" y="{yl + 9}" width="18" height="8" rx="2" fill="{S.SUN}" fill-opacity="0.8"/>'
             + S.text(48, yl + 18, "(b) moons: Callisto, Ganymede, Titan, Iapetus, Oberon · 卫星", "nt"))
    b.append(S.text(24, H - 16, "Mercury's interval contains zero and is not shown. 水星的区间包含零，不画。", "nt"))
    return S.doc(H, "\n".join(b), title="Planet masses by two routes",
                 desc="For each planet, the interval for its mass ratio to the Sun from the planets' mutual pulls "
                      "and, for Jupiter, Saturn and Uranus, from the orbits of their moons, divided by the IAU 2009 "
                      "value, on a logarithmic axis.")


# ---------------------------------------------------------------------------------------------------
def fig_variants():
    orb = load("orbits")
    V = orb["variants"]
    cols = [("q", "q", "q"), ("tau", "τ", "τ"), ("mu.Mars", "Mars", "火星"), ("mu.EMB", "Earth+Moon", "地月"),
            ("mu.Jupiter", "Jupiter", "木星"), ("mu.Neptune", "Neptune", "海王星"), ("rot.z", "spin z", "转动 z")]
    vnames = [("V0", "step 0.5 d", "步长 0.5 天"), ("V1", "IAU 2006 frame", "IAU 2006 参考架"), ("V2", "no ΔT", "不用 ΔT"),
              ("V3", "phase terms", "位相项"), ("V4", "Sun-only offsets", "只给太阳偏移"),
              ("V5", "no single-limb", "去掉单边缘"), ("V6", "Ceres, Pallas, Vesta", "加三颗小行星"),
              ("V7", "clip at 4σ", "4σ 剔除")]
    L, T, CW, RH = 210, 96, 68, 34
    H = T + RH * len(vnames) + 80
    b = [S.bilabel(24, 30, "Where the widths come from: how far each variant moves each result (in σ)",
                   "区间宽度从哪里来：每个变体使每个结果移动多少（以 σ 计）")]
    for j, (_, en, zh) in enumerate(cols):
        x = L + CW * j + CW / 2
        b.append(S.text(x, T - 30, en, "nt", "middle") + S.text(x, T - 16, zh, "zh", "middle"))
    for i, (v, en, zh) in enumerate(vnames):
        y = T + RH * i + RH / 2
        b.append(S.text(24, y, f"{v} {en}", "nt") + S.text(24, y + 14, zh, "zh"))
        b.append(S.line(L, y + RH / 2, L + CW * len(cols), y + RH / 2, S.GUIDE, w=S.W_GUIDE))
        sh = V[v]["shift_sigma"]
        for j, (key, _, _) in enumerate(cols):
            x = L + CW * j + CW / 2
            s = sh[key]
            r = min(3 + 2.2 * abs(s), 15) if abs(s) < 2 else max(min(3 + 2.2 * abs(s), 16), 13)
            col = S.ACCENT if abs(s) < 2 else S.SUN
            b.append(S.circle(x, y, r, fill=col, extra=' fill-opacity="0.75"'))
            if abs(s) >= 2:
                b.append(f'<text x="{S.f(x)}" y="{S.f(y + 4)}" text-anchor="middle" font-size="11" font-weight="700" '
                         f'fill="{S.PLATE}">{s:+.1f}</text>')
    b.append(S.text(24, H - 34, "Disc area grows with the shift; gold marks shifts of 2σ or more. Each interval is 5σ plus the largest shift.", "nt"))
    b.append(S.text(24, H - 16, "圆越大移动越大；金色为 2σ 以上。每个区间是 5σ 加上最大的移动。", "zh"))
    return S.doc(H, "\n".join(b), title="Variant shifts",
                 desc="For each of the eight pre-registered variants, the shift of q, the light-time constant, four "
                      "mass ratios and the frame spin about z, in units of the primary fit's sigma.")


def main():
    O = orbits_module()
    OUT.mkdir(exist_ok=True)
    figs = {"1-residuals.svg": fig_residuals(), "2-earth-orbit.svg": fig_earth_orbit(O), "3-gravity-index.svg": fig_q(),
            "4-scale.svg": fig_scale(), "5-planet-masses.svg": fig_masses(), "6-variant-shifts.svg": fig_variants()}
    for name, svg in figs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()
