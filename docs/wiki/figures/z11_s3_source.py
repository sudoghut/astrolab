"""Figure 3.3-0 for Study 014 (z11) wiki section 3.3: from Busch's printed page to the numbers used.

Run from the repository root, after the study:  python docs/wiki/figures/z11_s3_source.py
Reads from the astrolab cache: the page image of Busch 1838, p. 55 (UC copy on the Internet Archive, fetched once
for this figure, see the provenance note in the cache), the two OCR files and the HathiTrust text the study fetched,
and studies/014-z11-sky-geometry-and-time/results/bradley_table.json. No network.
Writes docs/wiki/figures/z11/3-3-0-busch-page.svg.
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
STUDY = ROOT / "studies" / "014-z11-sky-geometry-and-time"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(STUDY))

import figstyle as S  # noqa: E402
import rawsrc as R  # noqa: E402
import s3_bradley as B  # noqa: E402

OUT = HERE / "z11" / "3-3-0-busch-page.svg"
TABLE = STUDY / "results" / "bradley_table.json"
PAGE = "reductionofobser00buscrich_0089.jp2"          # printed p. 55: the Kew table of gamma Draconis begins
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
CSS = (f".mono {{ font-family: {MONO}; font-size: 11.5px; fill: {S.INK_2}; }} "
       f".monob {{ font-family: {MONO}; font-size: 11.5px; fill: {S.INK}; font-weight: 600; }} "
       f".monos {{ font-family: {MONO}; font-size: 11px; fill: {S.INK}; }}")
# column edges on the page image (px of the 1192-wide image; the OCR coordinates are exactly twice these)
COL_DAY, COL_DIV, COL_SEC, COL_PREC, COL_END = 210, 362, 434, 511, 1018
TAB_TOP, TAB_BOT = 688, 1465


def ocr_row(pages, idx, gap, day):
    """The row of `day` in June 1726: the last row of the page starting with that day number."""
    hit = "?"
    for y, ws in B._rows(pages[idx], gap):
        if ws and ws[0]["t"] == day:
            hit = " ".join(w["t"] for w in ws[:3])
    return hit


def dr_row(text, after, day, sec):
    i = text.find(after)
    i = text.find("6.73", i)                       # June 3, 1726: the June rows follow
    m = re.search(rf"\n {day} \n \n (\S+) \n \n (\S+) \n", text[i:i + 40000])
    return f"{day} {m.group(1)} {m.group(2)}" if m else "?"


def main():
    page = Image.open(R.cached(PAGE)).convert("L")
    PWi, PHi = page.size
    arr = np.asarray(page, float) / 255.0
    uc = B.djvu_pages(R.cached("reductionofobser00buscrich_djvu.xml"))
    ox = B.djvu_pages(R.cached("reductionobserv00buscgoog_djvu.xml"))
    dr = R.cached("uc2_ark+=13960=t7dr2r44m").read_text(errors="replace")
    t = json.loads(TABLE.read_text(encoding="utf-8"))
    rows = [dict(zip(t["columns"], r)) for r in t["rows"]]
    kew = {r["date"]: r for r in rows if r["site"] == "K"}
    body = []

    # ---- A: the page ---------------------------------------------------------------------------------
    body.append(S.bilabel(24, 28, "A · Busch 1838, p. 55, as scanned",
                          "A · 印刷页原样（Busch 1838，第 55 页，扫描件）", gap=15))
    AW = 300
    sc = AW / PWi
    AH = PHi * sc
    ax0, ay0 = 24, 56
    body.append(R.image(ax0, ay0, AW, AH, R.data_uri(arr, (AW * 2, int(AH * 2)), quality=80)))

    def A(x, y):
        return ax0 + x * sc, ay0 + y * sc

    x0, y0 = A(COL_DAY, TAB_TOP)
    x1, _ = A(COL_PREC, TAB_TOP)
    x2, y2 = A(COL_END, TAB_BOT)
    body.append(f'<rect x="{S.f(x0)}" y="{S.f(y0)}" width="{S.f(x1 - x0)}" height="{S.f(y2 - y0)}" fill="{S.ACCENT}" '
                f'fill-opacity="0.12" stroke="{S.ACCENT}" stroke-width="1.4"/>')
    body.append(f'<rect x="{S.f(x1)}" y="{S.f(y0)}" width="{S.f(x2 - x1)}" height="{S.f(y2 - y0)}" fill="{S.PLATE}" '
                f'fill-opacity="0.45" stroke="{S.ALT}" stroke-width="1" stroke-dasharray="4 3"/>')
    # zoom box: rows June 17 .. June 25
    zy0, zy1 = 1088, 1262
    zx0, zx1 = COL_DAY, COL_END
    p0, q0 = A(zx0, zy0)
    p1, q1 = A(zx1, zy1)
    body.append(f'<rect x="{S.f(p0)}" y="{S.f(q0)}" width="{S.f(p1 - p0)}" height="{S.f(q1 - q0)}" fill="none" '
                f'stroke="{S.SUN}" stroke-width="1.6"/>')
    ly = ay0 + AH + 18
    body.append(f'<rect x="24" y="{ly - 10:.1f}" width="12" height="10" fill="{S.ACCENT}" fill-opacity="0.3" stroke="{S.ACCENT}"/>')
    body.append(S.text(42, ly, "used: date, reading (division), seconds", "nt"))
    body.append(f'<rect x="24" y="{ly + 6:.1f}" width="12" height="10" fill="{S.PLATE}" fill-opacity="0.6" stroke="{S.ALT}" stroke-dasharray="3 2"/>')
    body.append(S.text(42, ly + 16, "Busch's model columns: values not used", "nt"))
    body.append(S.text(24, ly + 34, "绿：采用（日期、读数格数、角秒）；", "zh"))
    body.append(S.text(24, ly + 50, "粉虚线：Busch 的模型列，数值不用", "zh"))

    # ---- B: the zoom ---------------------------------------------------------------------------------
    bx0 = 348
    body.append(S.bilabel(bx0, 28, "B · the gold box: γ Draconis at Kew, June 1726",
                          "B · 金框放大：Kew 的 γ Draconis，1726 年 6 月", gap=15))
    crop = arr[zy0:zy1, zx0:zx1]
    BWd = 348
    BHd = BWd * crop.shape[0] / crop.shape[1]
    by0 = 56
    body.append(R.image(bx0, by0, BWd, BHd, R.data_uri(crop, (int(BWd * 2), int(BHd * 2)), quality=86)))
    body.append(f'<rect x="{bx0}" y="{by0}" width="{BWd}" height="{BHd:.1f}" fill="none" stroke="{S.SUN}" stroke-width="1.6"/>')
    bs = BWd / (zx1 - zx0)
    # mark the used columns and the fold row (June 23 at y ~ 1185)
    body.append(f'<rect x="{bx0}" y="{by0}" width="{S.f((COL_PREC - zx0) * bs)}" height="{BHd:.1f}" fill="none" '
                f'stroke="{S.ACCENT}" stroke-width="1.3"/>')
    fy = by0 + (1185 - zy0) * bs
    body.append(f'<rect x="{bx0 + 1}" y="{S.f(fy - 5)}" width="{BWd - 2}" height="10" fill="none" stroke="{S.SUN}" '
                f'stroke-width="1" stroke-dasharray="3 2"/>')
    yb = by0 + BHd + 16
    body.append(S.text(bx0, yb, "June 23: the smallest reading, 0.23 division. The star", "nt"))
    body.append(S.text(bx0, yb + 15, "is crossing its dot; the printed reading has no sign.", "nt"))
    body.append(S.text(bx0, yb + 31, "6 月 23 日：最小读数 0.23 格。星正越过它的点；", "zh"))
    body.append(S.text(bx0, yb + 46, "印出的读数没有正负号。", "zh"))

    # ---- C: three transcriptions ---------------------------------------------------------------------
    cy = yb + 76
    body.append(S.bilabel(bx0, cy, "C · three transcriptions, compared row by row",
                          "C · 三份独立的转录，逐行比对", gap=15))
    srcs = [("UC scan, its OCR", "加州大学扫描本的 OCR", lambda d: ocr_row(uc, 88, 12, d)),
            ("Oxford scan, its OCR", "牛津扫描本的 OCR", lambda d: ocr_row(ox, 93, 6, d)),
            ("HathiTrust text", "HathiTrust 文本", lambda d: dr_row(dr, "Observations at Kew", d, None))]
    yy = cy + 30
    body.append(S.text(bx0, yy, "source", "nt"))
    body.append(S.text(bx0 + 150, yy, "June 18", "nt"))
    body.append(S.text(bx0 + 252, yy, "June 23", "nt"))
    yy += 17
    for en, zh, fn in srcs:
        a, b = fn("18"), fn("23")
        body.append(f'<text x="{bx0}" y="{yy}" class="nt">{escape(en)}</text>')
        bad = "O" in a.split()[1] if len(a.split()) > 1 else True
        body.append(f'<text x="{bx0 + 150}" y="{yy}" class="monos" xml:space="preserve"' +
                    (f' style="fill:{S.ALT}"' if bad else "") + f'>{escape(a)}</text>')
        body.append(f'<text x="{bx0 + 252}" y="{yy}" class="monos" xml:space="preserve">{escape(b)}</text>')
        yy += 16
    r18, r23 = kew["1726-06-18"], kew["1726-06-23"]
    body.append(f'<text x="{bx0}" y="{yy + 2}" class="nt" style="fill:{S.ACCENT}">kept (vote)</text>')
    body.append(f'<text x="{bx0 + 150}" y="{yy + 2}" class="monob" xml:space="preserve">18 {r18["division"]} {r18["seconds"]}</text>')
    body.append(f'<text x="{bx0 + 252}" y="{yy + 2}" class="monob" xml:space="preserve">23 {r23["division"]} {r23["seconds"]}</text>')
    yy += 20
    en_ = ("Pink: two of the three read \"O./O\". As digits",
           "(O → 0, / → 7 or 1) that is 0.70 or 0.10. Only 0.70",
           "passes the check: at Kew 1 division = 0.992226″, and",
           "0.70 × 0.992226″ = 0.6946″, printed as 0.70″ (0.10",
           "would give 0.10″). Every row must pass to 0.025″.")
    for k_, e in enumerate(en_):
        body.append(S.text(bx0, yy + 15 * k_, e, "nt"))
    yy += 81
    zh_ = ("粉：三份中有两份读成 \"O./O\"。按数字读",
           "（O → 0，/ → 7 或 1）是 0.70 或 0.10。只有 0.70 通过",
           "核对：Kew 处 1 格 = 0.992226″，0.70 × 0.992226″ =",
           "0.6946″，印作 0.70″。每一行都须在 0.025″ 内通过。")
    for k_, z in enumerate(zh_):
        body.append(S.text(bx0, yy + 15 * k_, z, "zh"))
    yy += 15
    cend = yy + 30

    # ---- D: restoring the side -----------------------------------------------------------------------
    dy = max(ly + 50, cend) + 34
    body.append(S.bilabel(24, dy, "D · which side of the dot: the only thing taken from Busch's model columns",
                          "D · 星在点的哪一侧：从 Busch 的模型列中只取这一点", gap=15))
    hdr = ["date", "reading", "″", "Busch: Sum", "Busch: Reduced", "which sum gives Reduced", "side", "used, ″"]
    xs = [24, 104, 170, 222, 312, 420, 598, 650]
    yy = dy + 32
    for x, h in zip(xs, hdr):
        body.append(S.text(x, yy, h, "nt"))
    yy += 6
    body.append(S.line(24, yy, 696, yy, S.GUIDE_2, 1))
    yy += 16
    page_rows = {}
    for y_, ws in B._rows(uc[88], 12):
        tx = [w["t"] for w in ws]
        if tx and tx[0] in ("19", "22", "23", "24", "25"):
            page_rows[tx[0]] = tx
    for d in ("19", "22", "23", "24", "25"):
        r = kew[f"1726-06-{d}"]
        tx = page_rows[d]
        nums = re.findall(r"[+\-—]?\s*\d+\.\d+", " ".join(tx[1:]).replace("—", "-"))
        nums = [float(n.replace(" ", "")) for n in nums]
        ssum, red = nums[-2], nums[-1]
        sec = float(r["seconds"])
        if abs(-ssum - sec - red) < 0.015:
            how, side = f"{-ssum:.2f} − {sec:.2f} = {red:.2f}", "−"
        else:
            how, side = f"{-ssum:.2f} + {sec:.2f} = {red:.2f}", "+"
        cells = [f"1726-06-{d}", r["division"], r["seconds"], f"{ssum:+.2f}", f"{red:.2f}", how, side, f"{r['y_south_arcsec']:+.3f}"]
        for i, (x, c) in enumerate(zip(xs, cells)):
            col = S.SUN if (d == "23" and i >= 5) else None
            body.append(f'<text x="{x}" y="{yy}" class="monos" xml:space="preserve"' + (f' style="fill:{col}"' if col else "") +
                        f'>{escape(c)}</text>')
        yy += 16
    yy += 6
    body.append(S.text(24, yy, "Busch's Reduced is his Sum (his corrections) with the reading taken on one side or the other. Up to June 22 the", "nt"))
    body.append(S.text(24, yy + 15, "reading is subtracted, from June 23 added: the star has crossed its dot. Only this sign is kept; the reading itself", "nt"))
    body.append(S.text(24, yy + 30, "gives the value: 0.23 × 0.992226″ = 0.228″, on the other side, so −0.228″.", "nt"))
    body.append(S.text(24, yy + 48, "Busch 的归算值是他的总改正与读数的和或差。到 6 月 22 日读数是减去的，从 23 日起是加上的：星越过了它的点。", "zh"))
    body.append(S.text(24, yy + 63, "只取这个符号；数值来自读数本身：0.23 × 0.992226″ = 0.228″，在另一侧，即 −0.228″。", "zh"))

    # ---- E: the whole table ----------------------------------------------------------------------------
    ey = yy + 96
    body.append(S.bilabel(24, ey, "E · the whole transcription", "E · 整个转录", gap=15))
    n = len(rows)
    nk = sum(r["site"] == "K" for r in rows)
    v3 = sum(r["votes"] == 3 for r in rows)
    both = sum(r["source"] == "both" for r in rows)
    img = sum(r["side_from"] == "image" for r in rows)
    nmis = sum(c[0] == "misprint" for c in B.S3_IMAGE_CHECKS)
    lines = [
        (f"{n} rows ({n - nk} Wanstead, {nk} Kew). {both} rows were read by both OCRs; in {v3} all three sources agree",
         f"共 {n} 行（Wanstead {n - nk} 行，Kew {nk} 行）。{both} 行两份 OCR 都读到；{v3} 行三份来源完全一致。"),
        ("on the reading and the seconds. Disagreements were settled on the page images; Busch's corrections (p. 56) applied.",
         "不一致之处对着页面图像核定，并用上 Busch 印出的勘误（第 56 页）。"),
        (f"Rows whose reading and seconds disagree on the page itself ({nmis}) are left out, not repaired.",
         f"页面上读数与角秒本身不符的行（{nmis} 行）剔除，不作修补。"),
    ]
    yy = ey + 30
    for en, zh in lines:
        body.append(S.text(24, yy, en, "nt", extra=f' style="fill:{S.INK}"'))
        body.append(S.text(24, yy + 15, zh, "zh"))
        yy += 34
    body.append(S.text(24, yy + 6, "Source: J. Busch, Reduction of the observations made by Bradley at Kew and Wansted (Oxford 1838);", "nt"))
    body.append(S.text(24, yy + 21, "scans: Internet Archive (UC copy, page image and OCR; Oxford copy, OCR), HathiTrust (text).", "nt"))
    H = int(yy + 37)
    svg = S.doc(H, "\n".join(body), title="From Busch's printed page to the numbers used",
                desc="Page 55 of Busch 1838 with the columns used and the columns not used marked; the rows of June 1726 "
                     "enlarged; the same rows in three independent transcriptions and the value kept; how the side of the "
                     "dot is read from Busch's arithmetic for five rows around the fold; and counts for the whole table.",
                css=CSS)
    OUT.write_text(svg, encoding="utf-8")
    print(OUT.name, len(svg) // 1024, "KB", n, nk, v3, both, img)


if __name__ == "__main__":
    main()
