"""Figure 10.3-0 for Study 014 (z11) wiki section 10.3: what the Sun's radius in the HMI data is, and how it is read.

Run from the repository root, after the study:  python docs/wiki/figures/z11_s10_source.py
Reads from the astrolab cache: the JSOC keyword reply for hmi.Ic_720s in 2020 (fetched by the study) and two
Helioviewer JPEG 2000 renderings of HMI continuum images, 2020-01-05 and 2020-07-05 (fetched once for this figure;
see the provenance notes). No network. The study uses only the keyword reply; the pictures are shown so that the
reader can see what was measured, and their own limb is measured here as a check (not used by the study).
Writes docs/wiki/figures/z11/10-3-0-hmi-raw-data.svg.
"""
from __future__ import annotations

import json
import re
import sys
from html import escape
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))

import figstyle as S  # noqa: E402
import rawsrc as R  # noqa: E402

OUT = HERE / "z11" / "10-3-0-hmi-raw-data.svg"
DAYS = ("2020-01-05", "2020-07-05")
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
CSS = (f".mono {{ font-family: {MONO}; font-size: 11px; fill: {S.INK_2}; }} "
       f".monob {{ font-family: {MONO}; font-size: 11px; fill: {S.INK}; font-weight: 600; }}")


def hv_header(path):
    x = re.search(rb"<fits>.*?</fits>", Path(path).read_bytes(), re.S).group(0).decode(errors="replace")
    out = {}
    for k in ("DATE-OBS", "RSUN_OBS", "CDELT1", "CRPIX1", "CRPIX2"):
        m = re.search(rf"<{k}[^>]*>([^<]*)</", x)
        out[k] = m.group(1).strip()
    return out


def limb_radius(img, cx, cy):
    """Radius (px) of the steepest fall of the azimuthally averaged brightness: our own limb on the picture."""
    yy, xx = np.indices(img.shape)
    r = np.hypot(xx - cx, yy - cy)
    rb = (r * 4).astype(int)                               # quarter-pixel rings
    sums = np.bincount(rb.ravel(), img.ravel())
    cnt = np.bincount(rb.ravel())
    prof = sums / np.maximum(cnt, 1)
    rr = np.arange(len(prof)) / 4 + 0.125
    sel = (rr > 1400) & (rr < 1800)
    g = -np.gradient(prof)
    i = np.argmax(np.where(sel, g, -np.inf))
    a, b, c = g[i - 1], g[i], g[i + 1]                     # parabola through the peak
    return rr[i] + 0.25 * 0.5 * (a - c) / (a - 2 * b + c), rr, prof


def main():
    kw = {k["name"]: k["values"] for k in json.loads(R.cached("jsoc_info?ds=hmi.Ic_720s").read_text())["keywords"]}
    recs = []
    for d in DAYS:
        i = next(j for j, t in enumerate(kw["T_REC"]) if t.startswith(d.replace("-", ".")))
        recs.append({k: kw[k][i] for k in kw})
    body = []

    # ---- A: the two pictures ----------------------------------------------------------------------------
    body.append(S.bilabel(24, 28, "A · the Sun in SDO/HMI continuum light, nearest and farthest (Helioviewer renderings)",
                          "A · SDO/HMI 连续谱中的太阳，最近与最远时（Helioviewer 渲染图）", gap=15))
    imgs, hdrs, limbs = [], [], []
    for d in DAYS:
        p = R.cached(f"date={d}T00:00:00Z&sourceId=18")
        im = np.asarray(Image.open(p), float)
        h = hv_header(p)
        cx, cy = float(h["CRPIX1"]) - 1, float(h["CRPIX2"]) - 1
        rl, rr, prof = limb_radius(im, cx, cy)
        imgs.append(im); hdrs.append(h); limbs.append((rl, rr, prof))
    PW = 214
    half = 1800                                            # show +-1800 px around the centre (0.6" per px)
    sc = PW / (2 * half)
    ya = 56
    r_jan = limbs[0][0]
    for k, (d, im, h, (rl, _, _)) in enumerate(zip(DAYS, imgs, hdrs, limbs)):
        X = 24 + k * (PW + 16)
        c = 2048
        sub = im[c - half:c + half, c - half:c + half]
        body.append(R.image(X, ya, PW, PW, R.data_uri(np.clip(sub / 255.0, 0, 1) ** 0.9, (PW * 2, PW * 2), quality=82)))
        body.append(f'<rect x="{X}" y="{ya}" width="{PW}" height="{PW}" fill="none" stroke="{S.GUIDE_2}"/>')
        body.append(S.circle(X + PW / 2, ya + PW / 2, r_jan * sc, stroke=S.SUN, w=1.2, dash="4 3"))
        body.append(S.text(X + PW / 2, ya + PW + 16, f"{d} · {h['DATE-OBS'][11:16]} UTC", "nt", "middle"))
    xt = 24 + 2 * (PW + 16) + 4
    lines = [("Same scale in both (0.6″ per pixel).", "两幅比例相同（每像素 0.6″）。"),
             ("Gold dashed: the January edge.", "金色虚线：一月时的边缘。"),
             ("In July the disc is smaller:", "七月的日面更小："),
             ("the Sun is farther away.", "太阳更远了。")]
    yy = ya + 14
    for en, zh in lines:
        body.append(S.text(xt, yy, en, "nt", extra=f' style="fill:{S.INK}"'))
        body.append(S.text(xt, yy + 15, zh, "zh"))
        yy += 36

    # ---- B: the edge, as a brightness profile ------------------------------------------------------------
    yB = ya + PW + 46
    body.append(S.bilabel(24, yB, "B · the edge, as brightness against distance from the centre (averaged around the disc)",
                          "B · 边缘：亮度随离中心距离的变化（绕日面一周平均）", gap=15))
    gx0, gx1, gy0, gy1 = 70, 470, yB + 30, yB + 190
    rlo, rhi = 1500, 1700

    def GX(r_):
        return gx0 + (r_ - rlo) / (rhi - rlo) * (gx1 - gx0)

    vmax = max(l[2][(l[1] > rlo) & (l[1] < rhi)].max() for l in limbs)

    def GY(v):
        return gy1 - v / vmax * (gy1 - gy0)

    body.append(S.line(gx0, gy1, gx1, gy1, S.GUIDE_2, 1) + S.line(gx0, gy0, gx0, gy1, S.GUIDE_2, 1))
    for r_ in range(1500, 1701, 50):
        body.append(S.line(GX(r_), gy1, GX(r_), gy1 + 4, S.GUIDE_2, 1))
        body.append(S.text(GX(r_), gy1 + 16, f"{r_ * 0.6:.0f}″", "nt", "middle"))
    body.append(S.text((gx0 + gx1) / 2, gy1 + 32, "distance from the centre of the picture (1 pixel = 0.6″)", "nt", "middle"))
    body.append(S.text(gx0 - 6, gy0 + 4, "bright", "nt", "end"))
    body.append(S.text(gx0 - 6, gy1, "dark", "nt", "end"))
    for col, (rl, rr, prof), d in zip((S.SUN, S.EARTH), limbs, DAYS):
        m = (rr > rlo) & (rr < rhi)
        pts = " ".join(f"{GX(a):.1f},{GY(b):.1f}" for a, b in zip(rr[m][::2], prof[m][::2]))
        body.append(f'<polyline points="{pts}" fill="none" stroke="{col}" stroke-width="1.6"/>')
        body.append(S.line(GX(rl), gy0, GX(rl), gy1, col, 1, dash="3 3"))
    (r1, _, _), (r2, _, _) = limbs
    tx = 490
    for k, (en, zh, col) in enumerate((
            (f"January: edge at {r1:.1f} px = {r1 * 0.6:.1f}″", f"一月：边缘在 {r1:.1f} 像素 = {r1 * 0.6:.1f}″", S.SUN),
            (f"July: edge at {r2:.1f} px = {r2 * 0.6:.1f}″", f"七月：边缘在 {r2:.1f} 像素 = {r2 * 0.6:.1f}″", S.EARTH),
            (f"ratio {r1:.1f} / {r2:.1f} = {r1 / r2:.4f}", f"比值 {r1:.1f} / {r2:.1f} = {r1 / r2:.4f}", S.INK))):
        body.append(S.text(tx, gy0 + 12 + 40 * k, en, "nt", extra=f' style="fill:{col}"'))
        body.append(S.text(tx, gy0 + 27 + 40 * k, zh, "zh"))
    body.append(S.text(tx, gy0 + 138, "Our own check on these pictures;", "nt"))
    body.append(S.text(tx, gy0 + 153, "not used by the study.", "nt"))
    body.append(S.text(tx, gy0 + 170, "这是我们在图上的核对，研究不用它。", "zh"))

    # ---- C: what the study reads ---------------------------------------------------------------------------
    yC = gy1 + 62
    body.append(S.bilabel(24, yC, "C · what the study reads: HMI's own limb fit, one record a day from JSOC (verbatim)",
                          "C · 研究读的是什么：HMI 自己的边缘拟合，JSOC 每天一条记录（原文）", gap=15))
    yy = yC + 30
    hdr = f"{'T_REC':<26}{'RSUN_OBS':<14}{'CDELT1':<11}{'DSUN_OBS':<19}QUALITY"
    body.append(f'<text x="34" y="{yy}" class="mono" xml:space="preserve">{escape(hdr)}</text>')
    yy += 16
    for rc in recs:
        row = f"{rc['T_REC']:<26}{rc['RSUN_OBS']:<14}{rc['CDELT1']:<11}{rc['DSUN_OBS']:<19}{rc['QUALITY']}"
        body.append(f'<text x="34" y="{yy}" class="monob" xml:space="preserve">{escape(row)}</text>')
        yy += 16
    yy += 8
    a1, c1 = float(recs[0]["RSUN_OBS"]), float(recs[0]["CDELT1"])
    a2, c2 = float(recs[1]["RSUN_OBS"]), float(recs[1]["CDELT1"])
    R1, R2 = a1 / c1, a2 / c2
    en = [
        "RSUN_OBS is the Sun's angular radius in ″; CDELT1 is the scale in ″ per pixel. HMI's pipeline",
        "makes both from its own limb fit and the spacecraft's distance DSUN_OBS (from an ephemeris).",
        "In their ratio the distance cancels; what is left is the limb-fit radius in pixels.",
        "That ratio is all the study uses:  R = RSUN_OBS / CDELT1",
        f"  January: {a1:.6f}″ ÷ {c1:.6f}″ per px = {R1:.3f} px",
        f"  July:    {a2:.6f}″ ÷ {c2:.6f}″ per px = {R2:.3f} px",
        f"  ratio {R1:.3f} ÷ {R2:.3f} = {R1 / R2:.5f}.  Days with QUALITY ≠ 0 are dropped (2 of 366).",
    ]
    zh = [
        "RSUN_OBS 是太阳的角半径（单位角秒 ″）；CDELT1 是比例尺（每像素多少角秒）。",
        "HMI 管线由它自己的边缘拟合和飞船距离 DSUN_OBS（来自历表）算出这两个数。",
        "两者相除，距离消掉，剩下的是边缘拟合得到的、以像素计的半径。研究只用这个比值：",
        "R = RSUN_OBS ÷ CDELT1",
        f"  一月：{a1:.6f}″ ÷ 每像素 {c1:.6f}″ = {R1:.3f} 像素",
        f"  七月：{a2:.6f}″ ÷ 每像素 {c2:.6f}″ = {R2:.3f} 像素",
        f"  比值 {R1:.3f} ÷ {R2:.3f} = {R1 / R2:.5f}。QUALITY ≠ 0 的日子剔除（366 天中 2 天）。",
    ]
    for e in en:
        body.append(f'<text x="24" y="{yy}" class="nt" style="fill:{S.INK}" xml:space="preserve">{escape(e)}</text>')
        yy += 15
    yy += 4
    for z in zh:
        body.append(f'<text x="24" y="{yy}" class="zh" xml:space="preserve">{escape(z)}</text>')
        yy += 15
    yy += 10
    for i, (t, c) in enumerate([
        ("The pictures in A are Helioviewer's rescaled renderings (0.6″ per pixel), not the", "nt"),
        ("0.504″ per pixel frames the pipeline fitted; their ratio agrees with JSOC's to 0.01 %.", "nt"),
        ("A 中的图是 Helioviewer 重采样后的渲染（每像素 0.6″），不是管线拟合的原始帧", "zh"),
        ("（每像素 0.504″）；两种比值相差在 0.01 % 以内。", "zh"),
    ]):
        body.append(S.text(24, yy, t, c)); yy += 15
    yy += 6
    body.append(S.text(24, yy, "Source: NASA/SDO and the HMI science team; JSOC (jsoc.stanford.edu), series hmi.Ic_720s;", "nt"))
    body.append(S.text(24, yy + 15, "pictures via api.helioviewer.org.", "nt"))
    yy += 16
    H = int(yy + 51)
    svg = S.doc(H, "\n".join(body), title="What the Sun's radius in the HMI data is, and how it is read",
                desc="Two SDO/HMI continuum pictures of the Sun, January and July 2020, at the same scale with the January "
                     "edge marked; the brightness across the edge in both, with the edge positions and their ratio; and "
                     "the two JSOC keyword records the study reads, with the arithmetic that turns them into radii.",
                css=CSS)
    OUT.write_text(svg, encoding="utf-8")
    print(OUT.name, len(svg) // 1024, "KB; limb", round(r1, 2), round(r2, 2), round(r1 / r2, 5), "JSOC", round(R1 / R2, 5))


if __name__ == "__main__":
    main()
