"""Figure 3.2-0 for Study 014 (z11) wiki section 3.2: from a raw LASCO C3 frame to the Sun's place among the stars.

Run from the repository root, after the study:  python docs/wiki/figures/z11_s2_source.py
Reads raw LASCO C3 JPEG2000 frames from the astrolab cache (fetched by the study; no network here) and
studies/014-z11-sky-geometry-and-time/results/sun_motion.json. The occulter fit, the star finder and the pylon
measurement are the study's own functions, so what is drawn is what the analysis was given.
Writes docs/wiki/figures/z11/3-2-0-lasco-raw-frames.svg.
"""
from __future__ import annotations

import datetime as dt
import json
import math
import re
import sys
from html import escape
from pathlib import Path

import numpy as np
from scipy import ndimage

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STUDY = ROOT / "studies" / "014-z11-sky-geometry-and-time"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(STUDY))

import figstyle as S  # noqa: E402
import rawsrc as R  # noqa: E402
import s2_sun as S2  # noqa: E402

OUT = HERE / "z11" / "3-2-0-lasco-raw-frames.svg"
RES = STUDY / "results" / "sun_motion.json"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
CSS = (f".mono {{ font-family: {MONO}; font-size: 11.5px; fill: {S.INK_2}; }} "
       f".monob {{ font-family: {MONO}; font-size: 11.5px; fill: {S.INK}; font-weight: 600; }}")


def disp(img):
    return np.clip(img / 255.0, 0, 1) ** 0.8


def main():
    r = json.loads(RES.read_text(encoding="utf-8"))
    fr = r["frames"][0]
    path = R.cached(fr["name"])
    img = S2.load(path)
    occ = S2.occulter(img)
    stars = S2.find_stars(img, occ)
    pylon = S2.roll_state(img, occ)
    H0, W0 = img.shape
    body = []

    # ---- row 1 ---------------------------------------------------------------------------------------
    t = fr["name"][:10].replace("_", "-") + " " + fr["name"][12:20].replace("_", ":")
    body.append(S.bilabel(24, 28, f"A · one raw LASCO C3 frame as served, {t} UTC",
                          f"A · 一帧原始 LASCO C3 图像（原样），{t} UTC", gap=15))
    PW = 324
    ya, xa, xb = 58, 24, 24 + 324 + 24
    sc = PW / W0

    def P(x0, x, y):
        return x0 + x * sc, ya + y * sc

    body.append(R.image(xa, ya, PW, PW, R.data_uri(disp(img), (PW * 2, PW * 2), quality=80)))
    # finder's view: residual over local noise, with the masks the finder applies
    med = ndimage.median_filter(img, size=15)
    res = img - med
    mad = ndimage.median_filter(np.abs(res), size=15) * 1.4826 + 1e-6
    sn = ndimage.maximum_filter(np.clip(res / mad, 0, None), size=3)
    body.append(R.image(xb, ya, PW, PW, R.data_uri(np.clip((sn - 3) / 12, 0, 1) ** 0.7, (PW * 2, PW * 2), quality=80)))
    for x0 in (xa, xb):
        body.append(f'<rect x="{x0}" y="{ya}" width="{PW}" height="{PW}" fill="none" stroke="{S.GUIDE_2}"/>')
    # occulter circle and exclusion circle on both; pylon direction on A
    for x0 in (xa, xb):
        cx, cy = P(x0, occ[0], occ[1])
        body.append(S.circle(cx, cy, occ[2] * sc, stroke=S.SUN, w=1.4))
        body.append(S.circle(cx, cy, 1.25 * occ[2] * sc, stroke=S.SUN, w=1.0, dash="3 3"))
        body.append(S.line(cx - 4, cy, cx + 4, cy, S.SUN, 1.4) + S.line(cx, cy - 4, cx, cy + 4, S.SUN, 1.4))
    cx, cy = P(xa, occ[0], occ[1])
    a = math.radians(pylon)
    body.append(S.line(cx + math.cos(a) * occ[2] * 1.4 * sc, cy + math.sin(a) * occ[2] * 1.4 * sc,
                       cx + math.cos(a) * 300 * sc, cy + math.sin(a) * 300 * sc, S.EARTH, 1.4, dash="5 3"))
    for x, y, _ in stars:
        px, py = P(xb, x, y)
        body.append(S.circle(px, py, 3.2, stroke=S.ACCENT, w=1.2))
    # zoom squares
    N = 23
    best = None
    score = []
    for x, y, amp in stars:
        if 260 < math.hypot(x - occ[0], y - occ[1]) < 440 and 25 < amp < 150:
            c = res[int(round(y)) - 4:int(round(y)) + 5, int(round(x)) - 4:int(round(x)) + 5].clip(0)
            gy, gx = np.mgrid[-4:5, -4:5]
            m = c.sum()
            mxx, myy, mxy = (c * gx * gx).sum() / m, (c * gy * gy).sum() / m, (c * gx * gy).sum() / m
            ell = math.hypot(mxx - myy, 2 * mxy) / (mxx + myy)
            score.append((ell, x, y))
    _, bx_, by_ = min(score)
    best = (bx_, by_)
    zx, zy = best
    ix, iy = int(round(zx)), int(round(zy))
    x_lo, y_lo = ix - N // 2, iy - N // 2
    for x0 in (xa, xb):
        bx, by = P(x0, x_lo, y_lo)
        body.append(f'<rect x="{S.f(bx - 2)}" y="{S.f(by - 2)}" width="{S.f(N * sc + 4)}" height="{S.f(N * sc + 4)}" '
                    f'fill="none" stroke="{S.INK}" stroke-width="1.3"/>')

    yl = ya + PW + 18
    body.append(S.text(xa, yl, "As served (Helioviewer JPEG 2000, 8-bit, 1024 px).", "nt"))
    body.append(S.text(xa, yl + 15, "Dark disc: the occulter, which hides the Sun;", "nt"))
    body.append(S.text(xa, yl + 30, "blue dashed: the pylon that holds it.", "nt"))
    body.append(S.text(xa, yl + 47, "原样（Helioviewer JPEG 2000，8 位，1024 像素）。", "zh"))
    body.append(S.text(xa, yl + 62, "暗圆：遮住太阳的挡板；蓝虚线：支撑它的支架。", "zh"))
    body.append(S.text(xb, yl, "The finder's view: each pixel minus its 15×15", "nt"))
    body.append(S.text(xb, yl + 15, f"median, over the noise. Green: {len(stars)} stars kept", "nt"))
    body.append(S.text(xb, yl + 30, "(outside 1.25 × the occulter, off bright corona).", "nt"))
    body.append(S.text(xb, yl + 47, f"找星程序眼中的样子。绿：保留的 {len(stars)} 颗星", "zh"))
    body.append(S.text(xb, yl + 62, "（在挡板半径 1.25 倍之外，避开明亮日冕）。", "zh"))

    # ---- row 2: the occulter edge ----------------------------------------------------------------------
    y2 = yl + 92
    body.append(S.bilabel(24, y2, "B · where the Sun is: a circle fitted to the edge of the occulter's shadow",
                          "B · 太阳在哪里：对挡板阴影的边缘拟合一个圆", gap=15))
    gy0 = y2 + 28
    half = 100
    ox, oy = int(round(occ[0])), int(round(occ[1]))
    cut = img[oy - half:oy + half, ox - half:ox + half]
    BW = 220
    bs = BW / (2 * half)
    body.append(R.image(24, gy0, BW, BW, R.data_uri(disp(cut), (BW * 2, BW * 2), quality=82)))
    body.append(f'<rect x="24" y="{gy0}" width="{BW}" height="{BW}" fill="none" stroke="{S.GUIDE_2}"/>')
    yy_, xx_ = np.mgrid[0:H0, 0:W0]
    dark = img <= 0.5
    lab, _ = ndimage.label(dark & (np.hypot(xx_ - 512, yy_ - 512) < 140))
    disc = lab == lab[512, 512]
    edge = disc & ~ndimage.binary_erosion(disc)
    ey, ex = np.nonzero(edge)
    kept = np.abs(np.hypot(ex - occ[0], ey - occ[1]) - occ[2]) < 2.0
    dots = []
    for x, y, k in zip(ex, ey, kept):
        if abs(x - ox) < half and abs(y - oy) < half:
            px, py = 24 + (x - (ox - half) + 0.5) * bs, gy0 + (y - (oy - half) + 0.5) * bs
            dots.append(f'<rect x="{S.f(px - 0.8)}" y="{S.f(py - 0.8)}" width="1.6" height="1.6" fill="{S.EARTH if k else S.ALT}"/>')
    body.append("".join(dots))
    ccx, ccy = 24 + (occ[0] - (ox - half) + 0.5) * bs, gy0 + (occ[1] - (oy - half) + 0.5) * bs
    body.append(S.circle(ccx, ccy, occ[2] * bs, stroke=S.SUN, w=1.2))
    body.append(S.line(ccx - 7, ccy, ccx + 7, ccy, S.SUN, 1.6) + S.line(ccx, ccy - 7, ccx, ccy + 7, S.SUN, 1.6))
    sd = r["sun_proxy_scatter"]["occulter_sd_within_state_px"]
    steps = [
        ("1", ["Take the pixels of value 0 joined to the centre: the shadow."], ["取与中心相连、值为 0 的像素：阴影。"]),
        ("2", ["Its edge pixels. Blue: used. Pink: more than 2 px off the circle",
               "(the pylon, ragged bits), dropped over four rounds of the fit."],
              ["边缘像素。蓝：采用。粉：离圆超过 2 像素（支架、毛边），", "在四轮拟合中剔除。"]),
        ("3", [f"Least-squares circle: radius {occ[2]:.2f} px, rms {occ[3]:.2f} px, {occ[4]} pixels."],
              [f"最小二乘圆：半径 {occ[2]:.2f} 像素，均方根 {occ[3]:.2f} 像素，{occ[4]} 个像素。"]),
        ("4", [f"Its centre (gold), x = {occ[0]:.2f}, y = {occ[1]:.2f} px, stands for the Sun,",
               f"which the occulter is mounted to cover. Within one roll state",
               f"the centre scatters by {sd:.2f} px from frame to frame."],
              [f"圆心（金）x = {occ[0]:.2f}，y = {occ[1]:.2f} 像素，代表太阳：挡板正是为遮住",
               f"太阳而装。同一滚转状态内，圆心逐帧离散 {sd:.2f} 像素。"]),
    ]
    tx, yy = 24 + BW + 18, gy0 + 14
    for n, ens, zhs in steps:
        body.append(S.text(tx, yy, n, "lb", extra=f' style="fill:{S.SUN}"'))
        for e in ens:
            body.append(S.text(tx + 16, yy, e, "nt", extra=f' style="fill:{S.INK}"'))
            yy += 15
        for z in zhs:
            body.append(S.text(tx + 16, yy, z, "zh"))
            yy += 15
        yy += 6

    # ---- row 2b: one star ------------------------------------------------------------------------------
    y2b = gy0 + BW + 30
    body.append(S.bilabel(24, y2b, "C · one star from the white square, one cell per pixel",
                          "C · 白色方框里的一颗星，一格一像素", gap=15))
    cy0 = y2b + 28
    cell = 7.6
    scut = img[y_lo:y_lo + N, x_lo:x_lo + N]
    lo = np.percentile(scut, 10)
    body.append(R.image(24, cy0, N * cell, N * cell, R.data_uri(np.clip((scut - lo) / max(scut.max() - lo, 1), 0, 1) ** 0.7, fmt="PNG"),
                        pixelated=True))
    body.append(f'<rect x="24" y="{cy0}" width="{N * cell:.1f}" height="{N * cell:.1f}" fill="none" stroke="{S.INK}" stroke-width="1.3"/>')
    k = int(np.argmin(np.hypot(stars[:, 0] - zx, stars[:, 1] - zy)))

    def G(x, y):
        return 24 + (x - x_lo + 0.5) * cell, cy0 + (y - y_lo + 0.5) * cell

    for hb, col, dash in ((7, S.INK, "4 3"), (3, S.ACCENT, None)):
        p, q = G(ix - hb - 0.5, iy - hb - 0.5)
        body.append(f'<rect x="{S.f(p)}" y="{S.f(q)}" width="{S.f((2 * hb + 1) * cell)}" height="{S.f((2 * hb + 1) * cell)}" '
                    f'fill="none" stroke="{col}" stroke-width="1.3"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    px, py = G(stars[k, 0], stars[k, 1])
    body.append(S.line(px - 6, py, px + 6, py, S.SUN, 1.8) + S.line(px, py - 6, px, py + 6, S.SUN, 1.8))
    tx2, yy2 = 24 + N * cell + 18, cy0 + 14
    ens = ["The same finder as for the MASN01 frames (Figure 3.1-0): background and",
           "noise from the dashed 15×15 box; kept if ≥ 8 × noise; centre from a",
           f"Gaussian on the green 7×7 box: x = {stars[k, 0]:.2f}, y = {stars[k, 1]:.2f} px (gold cross).",
           "Two more rules here: outside 1.25 × the occulter's radius, and off bright",
           "corona (more than 3 × the scatter above the median at that radius)."]
    zhs = ["与 MASN01 各帧相同的找星方法（图 3.1-0）：背景与噪声取自虚线",
           "15×15 框；≥ 8 倍噪声才保留；中心由绿色 7×7 框上的高斯给出：",
           f"x = {stars[k, 0]:.2f}，y = {stars[k, 1]:.2f} 像素。",
           "这里另加两条：在挡板半径 1.25 倍之外；避开明亮日冕", "（比同半径处的中值高出 3 倍离散的部分）。"]
    for e in ens:
        body.append(S.text(tx2, yy2, e, "nt", extra=f' style="fill:{S.INK}"'))
        yy2 += 15
    yy2 += 6
    for z in zhs:
        body.append(S.text(tx2, yy2, z, "zh"))
        yy2 += 15
    zb = cy0 + N * cell

    # ---- row 3: the header ---------------------------------------------------------------------------
    y3 = zb + 36
    body.append(S.bilabel(24, y3, "D · the frame's header, verbatim: the time is read; the pointing is not",
                          "D · 帧头原文：读时刻；不读指向", gap=15))
    xml = re.search(rb"<fits>.*?</fits>", Path(path).read_bytes(), re.S).group(0).decode(errors="replace")
    notes = {"DATE_OBS": ("used: date", "用：日期", True), "TIME_OBS": ("used: time (UTC)", "用：时刻", True),
             "CRPIX1": ("not used: Sun centre from pointing", "不用：指向给出的日心", False),
             "CRPIX2": ("not used: (same)", "不用：同上", False),
             "CROTA": ("not used: roll angle (audit only)", "不用：滚转角（只作核查）", False),
             "CDELT1": ("not used: scale, ″ per pixel", "不用：每像素角秒数", False)}
    yy = y3 + 32
    for key, (en, zh, used) in notes.items():
        m = re.search(rf"<{key}[^>]*>[^<]*</{key}>", xml)
        body.append(f'<text x="34" y="{yy}" class="{"monob" if used else "mono"}" xml:space="preserve">{escape(m.group(0))}</text>')
        body.append(f'<text x="330" y="{yy}" class="nt"' + (f' style="fill:{S.ACCENT}"' if used else "") +
                    f'>{escape(en)}<tspan class="zh" dx="8">{escape(zh)}</tspan></text>')
        if used:
            body.append(S.circle(26, yy - 4, 2.6, fill=S.ACCENT))
        yy += 17

    # ---- row 4: the sampling through the year ----------------------------------------------------------
    y4 = yy + 22
    body.append(S.bilabel(24, y4, "E · the sample: the frame nearest 12:00 UTC, every 4 days, 100 frames",
                          "E · 取样：每 4 天取最接近 12:00 UTC 的一帧，共 100 帧", gap=15))
    t0 = dt.date(2020, 1, 1)
    tl_y = y4 + 40
    x_l, x_r = 40, 680
    span = 400.0

    def TX(d):
        return x_l + (d / span) * (x_r - x_l)

    body.append(S.line(x_l, tl_y, x_r, tl_y, S.GUIDE_2, 1))
    for mo in range(0, 14):
        d = (dt.date(2020 + (mo // 12), mo % 12 + 1, 1) - t0).days
        if d > span:
            break
        body.append(S.line(TX(d), tl_y + 3, TX(d), tl_y + 8, S.GUIDE_2, 1))
        lab = "2021" if mo == 12 else "JFMAMJJASOND"[mo % 12]
        body.append(S.text(TX(d) + 2, tl_y + 20, lab, "nt"))
    picks = [0, 23, 46, 69]
    for i, f_ in enumerate(r["frames"]):
        d = (dt.date.fromisoformat(f_["day"]) - t0).days
        moved = f_["day"] != f_["date"]
        col = S.ALT if moved else (S.SUN if i in picks else S.ACCENT)
        body.append(S.line(TX(d), tl_y - 10, TX(d), tl_y, col, 1.6 if i in picks else 1.0))
    body.append(S.text(x_r, tl_y - 16, "pink: moved to a later day (none within 12 h of noon)", "nt", "end",
                       extra=f' style="fill:{S.ALT}"'))
    # four thumbnails
    th_y = tl_y + 34
    tw = 150
    for j, i in enumerate(picks):
        f_ = r["frames"][i]
        im = S2.load(R.cached(f_["name"]))
        X = 24 + j * (tw + 20)
        body.append(R.image(X, th_y, tw, tw, R.data_uri(disp(im), (tw * 2, tw * 2), quality=74)))
        body.append(f'<rect x="{X}" y="{th_y}" width="{tw}" height="{tw}" fill="none" stroke="{S.SUN}" stroke-width="1"/>')
        d = (dt.date.fromisoformat(f_["day"]) - t0).days
        body.append(S.line(X + tw / 2, th_y, TX(d), tl_y + 1, S.SUN, 0.8, dash="2 3"))
        body.append(S.text(X + tw / 2, th_y + tw + 15, f"{f_['day']} · {f_['n_stars']} stars", "nt", "middle"))
    ny = th_y + tw + 38
    body.append(S.text(24, ny, "The star fields differ: the Sun has moved among the stars. The pylon turns with the spacecraft;"
                       , "nt"))
    body.append(S.text(24, ny + 15, "its angle is measured from the image, not taken from the header.", "nt"))
    body.append(S.text(24, ny + 31, "星空各不相同：太阳已在恒星间移动。支架随飞船转动，其角度从图像本身测出。", "zh"))
    body.append(S.text(24, ny + 51, "Source: SOHO/LASCO C3 (ESA/NASA), JPEG 2000 frames from api.helioviewer.org/jp2/LASCO-C3/", "nt"))
    H = int(ny + 67)

    svg = S.doc(H, "\n".join(body), title="From a raw LASCO C3 frame to the Sun's place among the stars",
                desc="A raw LASCO C3 frame and the same frame as the star finder sees it, with the occulter circle, the "
                     "exclusion circle, the pylon and the stars kept; the occulter's edge pixels with the fitted circle "
                     "whose centre stands for the Sun; one star enlarged pixel by pixel; the header lines read and not "
                     "read; and the sampling of 100 frames through 2020 with four raw frames.", css=CSS)
    OUT.write_text(svg, encoding="utf-8")
    print(OUT.name, len(svg) // 1024, "KB; stars", len(stars), "occ", [round(v, 2) for v in occ[:3]], "pylon", round(pylon, 1),
          "results occ", [round(v, 2) for v in fr["occulter"]])


if __name__ == "__main__":
    main()
