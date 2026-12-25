"""Figure 3.1-0 for Study 014 (z11) wiki section 3.1: from a raw MASN01 frame to star positions.

Run from the repository root, after the study:  python docs/wiki/figures/z11_s1_source.py
Reads the five raw night-1 FITS frames from the astrolab cache (fetched by the study, no network here) and
studies/014-z11-sky-geometry-and-time/results/sky_rotation.json. The star finder is the study's own
find_stars(), so the circles are exactly what the fit was given.
Writes docs/wiki/figures/z11/3-1-0-masn01-raw-frames.svg.
"""
from __future__ import annotations

import json
import math
import sys
from html import escape
from pathlib import Path

import numpy as np
from astropy.io import fits
from scipy import ndimage

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STUDY = ROOT / "studies" / "014-z11-sky-geometry-and-time"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(STUDY))

import figstyle as S  # noqa: E402
import rawsrc as R  # noqa: E402
from s1_sky import find_stars  # noqa: E402
from z11_s1 import rotate  # noqa: E402

OUT = HERE / "z11" / "3-1-0-masn01-raw-frames.svg"
RES = STUDY / "results" / "sky_rotation.json"
MIN_SEEN = 4
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
CSS = (f".mono {{ font-family: {MONO}; font-size: 11.5px; fill: {S.INK_2}; }} "
       f".monob {{ font-family: {MONO}; font-size: 11.5px; fill: {S.INK}; font-weight: 600; }}")


def lens_r(cam, th):
    return cam[2] * th * (1 + cam[3] * th ** 2 + cam[4] * th ** 4)


def zenith_of(xy, cam):
    """Zenith angle (deg) of image pixels under the fitted lens model."""
    r = np.hypot(xy[..., 0] - cam[0], xy[..., 1] - cam[1])
    th = r / cam[2]
    for _ in range(30):
        th = th - (lens_r(cam, th) - r) / (cam[2] * (1 + 3 * cam[3] * th ** 2 + 5 * cam[4] * th ** 4))
    return np.degrees(th)


def ring_pts(cam, zen_deg, n=96):
    rr = lens_r(cam, math.radians(zen_deg))
    return [(cam[0] + rr * math.cos(2 * math.pi * k / n), cam[1] + rr * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]


def to_pix(v, cam):
    th = math.acos(max(-1.0, min(1.0, v[2])))
    az = math.atan2(v[1], v[0])
    rr = lens_r(cam, th)
    return cam[0] + rr * math.cos(az), cam[1] + rr * math.sin(az)


def snr_map(img):
    """The finder's view: (image - 15x15 median) / (15x15 MAD sigma), exactly as find_stars builds it."""
    bkg = ndimage.median_filter(img, size=15)
    res = img - bkg
    mad = ndimage.median_filter(np.abs(res), size=15) * 1.4826 + 1.0
    return res, bkg, mad


def snr_disp(snr):
    return np.clip(snr / 14.0, 0, 1) ** 0.6


def main():
    r = json.loads(RES.read_text(encoding="utf-8"))
    n1 = r["night1"]
    cam = n1["camera"]
    paths = [R.cached(name) for name in n1["frames"]]
    imgs = [fits.getdata(p).astype(float) for p in paths]
    hdr = fits.getheader(paths[0])
    H0, W0 = imgs[0].shape
    res0, bkg0, mad0 = snr_map(imgs[0])

    found = find_stars(imgs[0])
    zen = zenith_of(found[:, :2], cam)
    used = np.array(n1["detections_px"][0])
    body = []

    # ---- row 1: the raw frame and the finder's view --------------------------------------------------
    body.append(S.bilabel(24, 28, "A · one raw frame as the archive stores it, 2024-01-11 00:59:53 UTC, 26 s",
                          "A · 档案中存放的一帧原始图像，2024-01-11 00:59:53 UTC，曝光 26 秒", gap=15))
    PW = 324
    PH = PW * H0 / W0
    ya = 58
    xa, xb = 24, 24 + PW + 24
    sc = PW / W0

    def P(x0, x, y):
        return x0 + x * sc, ya + y * sc

    body.append(R.image(xa, ya, PW, PH, R.data_uri(R.stretch(imgs[0], 0.5, 99.5, 3), (PW * 2, int(PH * 2)), quality=78)))
    snr0 = res0 / mad0
    body.append(R.image(xb, ya, PW, PH, R.data_uri(snr_disp(snr0), (PW * 2, int(PH * 2)), quality=80)))
    for x0 in (xa, xb):
        body.append(f'<rect x="{x0}" y="{ya}" width="{PW}" height="{PH:.1f}" fill="none" stroke="{S.GUIDE_2}"/>')
    # on A: horizon band and the 70 degree limit
    outer, inner = ring_pts(cam, 92.0), ring_pts(cam, 78.0)
    d = ("M" + " L".join("%s,%s" % tuple(map(S.f, P(xa, *p))) for p in outer) + " Z M" +
         " L".join("%s,%s" % tuple(map(S.f, P(xa, *p))) for p in inner[::-1]) + " Z")
    body.append(f'<clipPath id="cpA"><rect x="{xa}" y="{ya}" width="{PW}" height="{PH:.1f}"/></clipPath>')
    body.append(f'<g clip-path="url(#cpA)"><path d="{d}" fill="{S.EARTH}" fill-opacity="0.22" fill-rule="evenodd" '
                f'stroke="{S.EARTH}" stroke-width="0.8"/>')
    body.append('<polyline points="' + " ".join("%s,%s" % tuple(map(S.f, P(xa, *p))) for p in ring_pts(cam, 70.0)) +
                f'" fill="none" stroke="{S.SUN}" stroke-width="1.1" stroke-dasharray="4 3"/></g>')
    # on B: what the finder returned
    body.append(f'<clipPath id="cpB"><rect x="{xb}" y="{ya}" width="{PW}" height="{PH:.1f}"/></clipPath><g clip-path="url(#cpB)">')
    body.append('<polyline points="' + " ".join("%s,%s" % tuple(map(S.f, P(xb, *p))) for p in ring_pts(cam, 70.0)) +
                f'" fill="none" stroke="{S.SUN}" stroke-width="1.1" stroke-dasharray="4 3"/>')
    for (x, y, _), z in zip(found, zen):
        px, py = P(xb, x, y)
        body.append(S.circle(px, py, 2.8, stroke=S.ALT if z > 70 else S.INK_2, w=0.9))
    for x, y in used:
        px, py = P(xb, x, y)
        body.append(S.circle(px, py, 3.6, stroke=S.ACCENT, w=1.5))
    body.append("</g>")

    # zoom star: a used star of middling brightness in the open sky
    best = None
    for x, y in sorted(used.tolist(), key=lambda p: abs(math.hypot(p[0] - cam[0], p[1] - cam[1]) - 200)):
        k = int(np.argmin(np.hypot(found[:, 0] - x, found[:, 1] - y)))
        fx_, fy_ = int(round(found[k, 0])), int(round(found[k, 1]))
        snr_k = snr0[fy_, fx_]
        flat = np.ptp(bkg0[fy_ - 12:fy_ + 13, fx_ - 12:fx_ + 13]) < 6 * mad0[fy_, fx_]
        if 20 < snr_k < 80 and flat:
            best = (x, y, k)
            break
    zx, zy, zk = best
    N = 25
    ix, iy = int(round(found[zk, 0])), int(round(found[zk, 1]))
    x_lo, y_lo = ix - N // 2, iy - N // 2
    for x0 in (xa, xb):
        bx, by = P(x0, x_lo, y_lo)
        body.append(f'<rect x="{S.f(bx - 2)}" y="{S.f(by - 2)}" width="{S.f(N * sc + 4)}" height="{S.f(N * sc + 4)}" '
                    f'fill="none" stroke="{S.SUN}" stroke-width="1.4"/>')

    yl = ya + PH + 18
    body.append(S.text(xa, yl, "As stored (brightness stretched only).", "nt"))
    body.append(S.text(xa, yl + 15, "Blue: horizon band 78–92° from the zenith,", "nt"))
    body.append(S.text(xa, yl + 30, "whose edges measure the camera's turning.", "nt"))
    body.append(S.text(xa, yl + 45, "Gold dashed: 70°, the limit for stars.", "nt"))
    body.append(S.text(xa, yl + 62, "原样（只拉伸亮度）。蓝：离天顶 78–92° 的地平线带，", "zh"))
    body.append(S.text(xa, yl + 77, "其边缘用来测相机的转动。金色虚线：70°，取星的界限。", "zh"))
    body.append(S.text(xb, yl, "What the star finder sees: each pixel minus the", "nt"))
    body.append(S.text(xb, yl + 15, "median of its 15×15 box, over the box's noise.", "nt"))
    body.append(S.circle(xb + 4, yl + 26, 3.6, stroke=S.ACCENT, w=1.5))
    body.append(S.text(xb + 13, yl + 30, f"in the fit ({len(used)} here; 129 over the night)", "nt"))
    body.append(S.circle(xb + 4, yl + 41, 2.8, stroke=S.INK_2, w=0.9))
    body.append(S.text(xb + 13, yl + 45, f"found, not linked ({len(found)} found in all)", "nt"))
    body.append(S.circle(xb + 4, yl + 56, 2.8, stroke=S.ALT, w=0.9))
    body.append(S.text(xb + 13, yl + 60, "found beyond 70°, or outside the lens circle", "nt"))
    body.append(S.text(xb, yl + 77, "找星程序看到的：每个像素减去 15×15 中值、再除以噪声。", "zh"))

    # ---- row 2: one star, pixel by pixel -------------------------------------------------------------
    y2 = yl + 108
    body.append(S.bilabel(24, y2, "B · the gold square, one cell per pixel: how one position is measured",
                          "B · 金色方框，一格一像素：一个位置是怎样测出来的", gap=15))
    cell = 8.4
    gx0, gy0 = 24, y2 + 28
    cut = imgs[0][y_lo:y_lo + N, x_lo:x_lo + N]
    lo = np.percentile(cut, 10)
    body.append(R.image(gx0, gy0, N * cell, N * cell, R.data_uri(np.clip((cut - lo) / (cut.max() - lo), 0, 1) ** 0.6, fmt="PNG"),
                        pixelated=True))
    body.append(f'<rect x="{gx0}" y="{gy0}" width="{N * cell:.1f}" height="{N * cell:.1f}" fill="none" stroke="{S.SUN}" stroke-width="1.4"/>')

    def G(x, y):
        return gx0 + (x - x_lo + 0.5) * cell, gy0 + (y - y_lo + 0.5) * cell

    for half, col, dash in ((7, S.INK, "4 3"), (2, S.EARTH, "2 2"), (3, S.ACCENT, None)):
        p, q = G(ix - half - 0.5, iy - half - 0.5)
        body.append(f'<rect x="{S.f(p)}" y="{S.f(q)}" width="{S.f((2 * half + 1) * cell)}" height="{S.f((2 * half + 1) * cell)}" '
                    f'fill="none" stroke="{col}" stroke-width="1.3"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>")
    cxp, cyp = G(found[zk, 0], found[zk, 1])
    body.append(S.line(cxp - 6, cyp, cxp + 6, cyp, S.SUN, 1.8) + S.line(cxp, cyp - 6, cxp, cyp + 6, S.SUN, 1.8))
    # the steps, with this star's numbers
    peak, sig, bg = res0[iy, ix], mad0[iy, ix], bkg0[iy, ix]
    tx = gx0 + N * cell + 22
    steps = [
        ("1", f"Background: median of the dashed 15×15 box = {bg:.0f} counts.",
         f"背景：虚线 15×15 框的中值 = {bg:.0f}。"),
        ("2", f"Noise: 1.48 × median |pixel − background| in the box = {sig:.0f}.",
         f"噪声：框内 |像素 − 背景| 的中值 × 1.48 = {sig:.0f}。"),
        ("3", f"Brightest pixel: {peak:.0f} above background = {peak / sig:.1f} × noise.",
         f"最亮像素：比背景高 {peak:.0f}，是噪声的 {peak / sig:.1f} 倍。"),
        ("4", "Kept if ≥ 8 × noise, highest in its blue 5×5 box, not saturated.",
         "条件：≥ 8 倍噪声，是蓝色 5×5 框里最高的，且未饱和。"),
        ("5", "Centre: a round Gaussian fitted to the green 7×7 box.",
         "中心：对绿色 7×7 框拟合圆形高斯。"),
        ("6", f"Recorded: x = {found[zk, 0]:.2f}, y = {found[zk, 1]:.2f} px (gold cross).",
         f"记下：x = {found[zk, 0]:.2f}，y = {found[zk, 1]:.2f} 像素（金色十字）。"),
    ]
    yy = gy0 + 12
    for n, en, zh in steps:
        body.append(S.text(tx, yy, n, "lb", extra=f' style="fill:{S.SUN}"'))
        body.append(S.text(tx + 16, yy, en, "nt", extra=f' style="fill:{S.INK}"'))
        body.append(S.text(tx + 16, yy + 15, zh, "zh"))
        yy += 34
    body.append(S.text(tx, yy + 2, "Each frame keeps at most its 400 strongest points.", "nt"))
    body.append(S.text(tx, yy + 17, "每帧最多保留最强的 400 个点。", "zh"))

    # ---- row 3: the header ---------------------------------------------------------------------------
    y3 = max(gy0 + N * cell, yy + 17) + 34
    body.append(S.bilabel(24, y3, "C · the frame's header, verbatim: two lines are read, the rest is left",
                          "C · 帧头原文：只读两行，其余不用", gap=15))
    yy = y3 + 32
    notes = {"DATE-OBS": ("used: the time of the frame", "用：拍摄时刻"),
             "EXPTIME": ("used: exposure length", "用：曝光长度"),
             "CRVAL1": ("not used: software's sky solution", "不用：软件的天空解"),
             "CRVAL2": ("not used: (same)", "不用：同上"),
             "SITELAT": ("not used: the site", "不用：地点"),
             "SITELONG": ("not used: the site", "不用：地点")}
    for key in ("DATE-OBS", "EXPTIME", "CRVAL1", "CRVAL2", "SITELAT", "SITELONG"):
        card = hdr.cards[key].image.rstrip()
        card = card.split(" / ")[0].rstrip()
        is_used = key in ("DATE-OBS", "EXPTIME")
        body.append(f'<text x="34" y="{yy}" class="{"monob" if is_used else "mono"}" xml:space="preserve">{escape(card)}</text>')
        en, zh = notes[key]
        body.append(f'<text x="380" y="{yy}" class="nt"' + (f' style="fill:{S.ACCENT}"' if is_used else "") +
                    f'>{escape(en)}<tspan class="zh" dx="8">{escape(zh)}</tspan></text>')
        if is_used:
            body.append(S.circle(26, yy - 4, 2.6, fill=S.ACCENT))
        yy += 17

    # ---- row 4: the night ----------------------------------------------------------------------------
    y4 = yy + 20
    body.append(S.bilabel(24, y4, "D · the five frames of the night around the fixed point, as the finder sees them",
                          "D · 这一夜的五帧，不动点附近，找星程序眼中的样子", gap=15))
    tw, gap = 124, 10
    pole = to_pix(n1["axis"], cam)
    lat, lon = np.radians(n1["star_lat_deg"]), np.radians(n1["star_lon_deg"])
    vec = np.stack([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)], 1)
    axis = n1["axis"]
    phis = [math.radians(p) for p in n1["phi_deg"]]
    # follow the three stars of the fit nearest the fixed point among those found in at least MIN_SEEN frames
    cands = []
    for k, v in enumerate(vec):
        ps = [to_pix(rotate(tuple(v), axis, ph), cam) for ph in phis]
        seen = sum(min(math.hypot(q[0] - ps[j][0], q[1] - ps[j][1]) for q in n1["detections_px"][j]) < 2.0
                   for j in range(len(phis)))
        if seen >= MIN_SEEN:
            cands.append((math.hypot(ps[0][0] - pole[0], ps[0][1] - pole[1]), k, ps))
    cands.sort()
    follow = cands[:3]
    xs = [pole[0]] + [p[0] for _, _, ps in follow for p in ps]
    ys = [pole[1]] + [p[1] for _, _, ps in follow for p in ps]
    crop = int(max(max(xs) - min(xs), max(ys) - min(ys)) + 60)
    x1 = int(max(8, min(W0 - crop - 8, (max(xs) + min(xs)) / 2 - crop / 2)))
    y1 = int(max(8, min(H0 - crop - 8, (max(ys) + min(ys)) / 2 - crop / 2)))
    ty0 = y4 + 28
    s = tw / crop
    for j, im in enumerate(imgs):
        X = 24 + j * (tw + gap)
        sub = im[y1 - 8:y1 + crop + 8, x1 - 8:x1 + crop + 8]
        rr, _, mm = snr_map(sub)
        sn = ndimage.maximum_filter((rr / mm)[8:-8, 8:-8], size=3)   # display only: each dot drawn 3 px wide
        body.append(R.image(X, ty0, tw, tw, R.data_uri(np.clip((sn - 3) / 10, 0, 1) ** 0.7, (tw * 2, tw * 2), quality=80)))
        body.append(f'<rect x="{X}" y="{ty0}" width="{tw}" height="{tw}" fill="none" stroke="{S.GUIDE_2}"/>')
        for col, (_, k, ps) in zip((S.SUN, S.EARTH, S.ALT), follow):
            body.append(S.circle(X + (ps[j][0] - x1) * s, ty0 + (ps[j][1] - y1) * s, 5, stroke=col, w=1.4))
        qx, qy = X + (pole[0] - x1) * s, ty0 + (pole[1] - y1) * s
        body.append(S.line(qx - 4, qy - 4, qx + 4, qy + 4, S.ACCENT, 1.5) + S.line(qx - 4, qy + 4, qx + 4, qy - 4, S.ACCENT, 1.5))
        body.append(S.text(X + tw / 2, ty0 + tw + 16, f"{n1['times_utc'][j][11:16]} UTC · {n1['exptime_s'][j]:.0f} s", "nt", "middle"))
    ny = ty0 + tw + 38
    body.append(S.text(24, ny, "Circles: three stars of the fit, found in 4 or 5 frames; ×: the point that does not move (Fig. 3.1a); "
                       "dots drawn 3 px wide.", "nt"))
    body.append(S.text(24, ny + 16, "圆圈：拟合中的三颗星，至少在 4 帧中找到；绿色 ×：唯一不动的点（图 3.1a）。为便于看清，光点按 3 像素宽画出。", "zh"))
    src = R.request_of(n1["frames"][0]).rsplit("/", 1)[0].replace("https://", "")
    body.append(S.text(24, ny + 36, "Source: Maryland All-Sky Network, MASN01 raw FITS archive, mdallsky.astro.umd.edu/masn01-archive/", "nt"))
    H = int(ny + 52)

    svg = S.doc(H, "\n".join(body), title="From a raw MASN01 frame to the star positions used in the fit",
                desc="A raw all-sky frame from the MASN01 camera and the same frame as the study's star finder sees it, "
                     "with every point found, the stars used by the fit, the 70 degree limit and the horizon band; one "
                     "star enlarged pixel by pixel with its background box, peak box and centring box and the six steps "
                     "of the measurement; the frame header with the two lines that are used; and the five frames of the "
                     "night with three stars followed through them around the fixed point.", css=CSS)
    OUT.write_text(svg, encoding="utf-8")
    print(OUT.name, len(svg) // 1024, "KB; found", len(found), "used", len(used), "followed", [f[1] for f in follow])


if __name__ == "__main__":
    main()
