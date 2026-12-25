"""Figure 0 for Study 015 (z12) wiki: what the catalogue records look like and what is taken from them.

Run from the repository root, after the study:  python docs/wiki/figures/z12_source.py
Reads from the astrolab cache (fetched by the study; no network): CDS I/334 w1j00sol.dat and w2j00sol.dat, CDS I/256
planet.dat.gz, IERS EOP 20 C04 and Leap_Second.dat, and the two CDS ReadMe files (fetched once for this figure, with
provenance, by astrolab.fetch.http). Uses the study's own parsers (s12_orbits) for the counts.
Writes docs/wiki/figures/z12/0-catalogue-records.svg.
"""
from __future__ import annotations

import collections
import datetime as dt
import gzip
import math
import sys
from html import escape
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STUDY = ROOT / "studies" / "015-z12-solar-system-scale-and-gravity"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(STUDY))

import figstyle as S  # noqa: E402
import rawsrc as R  # noqa: E402
import s12_orbits as O  # noqa: E402

OUT = HERE / "z12" / "0-catalogue-records.svg"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
CSS = (f".mono {{ font-family: {MONO}; font-size: 11px; fill: {S.INK_2}; }} "
       f".monob {{ font-family: {MONO}; font-size: 11px; fill: {S.INK}; font-weight: 600; }}")
CW = 6.62                      # px per monospace character at 11 px
BODIES = ["Sun"] + O.PLANETS
GROUPS = [("W1", "W1J00 · Washington 6-inch", "W1J00 · 华盛顿六英寸"),
          ("W6", "W2J00 · Washington 6-inch", "W2J00 · 华盛顿六英寸"),
          ("B7", "W2J00 · Black Birch 7-inch", "W2J00 · Black Birch 七英寸")]
GCOL = {"W1": S.SUN, "W6": S.ACCENT, "B7": S.EARTH}
ZH_BODY = {"Sun": "太阳", "Mercury": "水星", "Venus": "金星", "EMB": "地月", "Mars": "火星", "Jupiter": "木星",
           "Saturn": "土星", "Uranus": "天王星", "Neptune": "海王星"}


def txt(part):
    raw = R.cached(part).read_bytes()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return raw.decode("utf-8", errors="replace")


def jd_to_dt(jd):
    return dt.datetime(2000, 1, 1, 12) + dt.timedelta(days=jd - 2451545.0)


def record(body, x, y, line, fields):
    """A raw line at exact character positions; fields = [(start, end, used, label_en, label_zh)] (0-based slice)."""
    body.append(f'<text x="{S.f(x)}" y="{y}" class="mono" xml:space="preserve">{escape(line)}</text>')
    for a, b, used, *_ in fields:
        seg = line[a:b]
        if used:
            body.append(f'<text x="{S.f(x + a * CW)}" y="{y}" class="monob" style="fill:{S.ACCENT}" '
                        f'xml:space="preserve">{escape(seg)}</text>')
        body.append(S.line(x + a * CW + 1, y + 4, x + b * CW - 1, y + 4, S.ACCENT if used else S.GUIDE_2, 1.4))


def callouts(body, x, y, fields, y0, step=None, label_x=None):
    """A number under each field, then a two-column legend: number, used / not used, English, Chinese below."""
    for k, (a, b, used, en, zh) in enumerate(fields):
        mid = x + (a + b) / 2 * CW
        col = S.ACCENT if used else S.INK_2
        body.append(S.text(mid, y + 18, str(k + 1), "nt", "middle", extra=f' style="fill:{col}" font-weight="700"'))
    half = (len(fields) + 1) // 2
    for k, (a, b, used, en, zh) in enumerate(fields):
        cx = 24 if k < half else 372
        ly = y0 + 32 * (k if k < half else k - half)
        col = S.ACCENT if used else S.INK_2
        body.append(S.text(cx, ly, f"{k + 1}", "nt", extra=f' style="fill:{col}" font-weight="700"'))
        body.append(S.text(cx + 14, ly, en, "nt", extra=f' style="fill:{col}"'))
        body.append(S.text(cx + 14, ly + 14, zh, "zh"))
    return y0 + 32 * half


def main():
    w1, w2, cmc = txt("w1j00sol.dat"), txt("w2j00sol.dat"), txt("planet.dat.gz")
    c04_text, leap_text = txt("eopc04.1962-now"), txt("Leap_Second.dat")
    rows = O.parse_transit(w1, "W1") + O.parse_transit(w2, "W2")
    moons = O.parse_cmc(cmc, set(O.MOONS))
    c04, leap = O.parse_c04(c04_text), O.parse_leap(leap_text)
    used = [r for r in rows if r["obj"] in BODIES]
    n_coord = sum(math.isfinite(r["ra"]) + math.isfinite(r["dec"]) for r in used)
    body = []

    # ---- A: one W1J00 record --------------------------------------------------------------------------
    body.append(S.bilabel(24, 28, "A · one place of Mars, as written in the USNO catalogue W1J00 (CDS I/334, w1j00sol.dat)",
                          "A · 火星的一个位置，USNO 星表 W1J00 原文（CDS I/334，w1j00sol.dat）", gap=15))
    lA = next(l for l in w1.splitlines() if l.startswith("Mars"))
    fA = [(0, 7, True, "used: body", "用：天体"),
          (8, 20, True, "used: right ascension, h min s of time", "用：赤经，时·分·秒（时间单位）"),
          (21, 27, False, "not used: absolute − Hipparcos, s of time", "不用：绝对位置 − 依巴谷（秒，时间）"),
          (28, 40, True, "used: declination, ° ′ ″ (an angle)", "用：赤纬，度·角分·角秒（角度）"),
          (41, 46, False, "not used: absolute − Hipparcos, ″ (angle)", "不用：绝对位置 − 依巴谷（角秒）"),
          (47, 60, True, "used: Julian date of the observation, UT1", "用：观测的儒略日（UT1）"),
          (61, 63, False, "not used: observer", "不用：观测者"),
          (64, 65, False, "not used: clamp east/west", "不用：夹具朝向"),
          (66, 69, True, "variant V5 only: limb or centre, RA / Dec", "只在变体 V5 用：测边缘还是中心")]
    record(body, 34, 66, lA, fA)
    yy = callouts(body, 34, 66, fA, 106)
    for i, (t_, c_) in enumerate([
        ("Byte positions and meanings are from the catalogue's ReadMe. Both coordinates are the apparent place", "nt"),
        ("of date, already reduced by USNO to agree with Hipparcos; what that put in is audited in section 3.", "nt"),
        ("字节位置与含义取自星表的 ReadMe。两个坐标都是当日视位置，USNO 已把它们归算到与依巴谷一致；", "zh"),
        ("这一归算往位置里放进了什么，见第 3 节的审计。", "zh")]):
        body.append(S.text(24, yy + 4 + 15 * i + (2 if i >= 2 else 0), t_, c_))
    yy += 60

    # ---- B: decoding that record, step by step ----------------------------------------------------------
    yB = yy + 24
    body.append(S.bilabel(24, yB, "B · turning that line into a direction and a time, every step written out",
                          "B · 把这一行变成一个方向和一个时刻，每一步都写出来", gap=15))
    rh, rm, rs = (float(v) for v in lA[8:20].split())
    dd, dm, ds = (float(v) for v in lA[28:40].replace("+", " ").split())
    jd = float(lA[47:60])
    ra_h = rh + rm / 60 + rs / 3600
    ra_deg = ra_h * 15
    de_deg = dd + dm / 60 + ds / 3600
    mjd = jd - 2400000.5
    t = jd_to_dt(jd)
    i0 = int(np.searchsorted(c04[0], mjd)) - 1
    m0, m1 = c04[0][i0], c04[0][i0 + 1]
    d0, d1 = c04[1][i0], c04[1][i0 + 1]
    dut = d0 + (d1 - d0) * (mjd - m0) / (m1 - m0)
    tai_utc = [v for m, v in leap if m <= mjd][-1]
    tt_ut1 = tai_utc - dut + 32.184
    tt_chk = float(O.tt_minus_ut1(np.array([jd]), c04, leap)[0])
    jd_tt = jd + tt_ut1 / 86400
    _, _, ra2, de2 = O.undo_of_date(np.array([math.radians(ra_deg)]), np.array([math.radians(de_deg)]),
                                    np.array([jd_tt]))
    ra2d, de2d = math.degrees(ra2[0]), math.degrees(de2[0])
    c04_lines = [l for l in c04_text.splitlines() if not l.startswith("#") and l.split()[4] in (f"{m0:.2f}", f"{m1:.2f}")]
    leap_line = [l for l in leap_text.splitlines() if l.strip() and not l.startswith("#") and float(l.split()[0]) <= mjd][-1]
    cosd = math.cos(math.radians(de_deg))
    steps = [
        ("1", f"Right ascension is written in hours, minutes and seconds of TIME: 24 h is the full turn, 360°, so 1 h = 15°.",
         f"赤经用时间单位写：时、分、秒。24 时是一整圈 360°，所以 1 时 = 360° ÷ 24 = 15°。"),
        ("", f"{rh:.0f} h + {rm:.0f}/60 h + {rs:.3f}/3600 h = {ra_h:.7f} h;   {ra_h:.7f} h × 15°/h = {ra_deg:.6f}°", None),
        ("2", "Declination is an ANGLE: degrees, arcminutes (′) and arcseconds (″); 1° = 60′ = 3600″.",
         "赤纬是角度：度、角分（′）、角秒（″）；1° = 60′ = 3600″。"),
        ("", f"{dd:.0f}° + {dm:.0f}′/60 + {ds:.2f}″/3600 = {dd:.0f}° + {dm / 60:.6f}° + {ds / 3600:.6f}° = {de_deg:.6f}°", None),
        ("3", f"JD {jd:.5f} (UT1) is {t:%Y-%m-%d %H:%M:%S} by the Earth's rotation. The motions run on terrestrial time TT:",
         f"JD {jd:.5f}（UT1）按地球自转是 {t:%Y-%m-%d %H:%M:%S}。轨道运动用地球时 TT："),
        ("", "TT − UT1 = (TAI − UTC) − (UT1 − UTC) + 32.184 s, from the IERS lines below (UT1 − UTC interpolated):",
         "TT − UT1 = (TAI − UTC) − (UT1 − UTC) + 32.184 秒，数取自下面的 IERS 原行（UT1 − UTC 线性内插）："),
        ("", f"UT1 − UTC = {d0:+.7f} + ({d1:+.7f} − {d0:+.7f}) × {mjd - m0:.5f} = {dut:+.5f} s", None),
        ("", f"TT − UT1 = {tai_utc:.0f} s − ({dut:+.5f} s) + 32.184 s = {tt_ut1:.3f} s", None),
        ("", f"JD(TT) = {jd:.5f} + {tt_ut1:.3f} s ÷ 86 400 s per day = {jd:.5f} + {tt_ut1 / 86400:.5f} = {jd_tt:.5f}", None),
        ("4", "USNO turned its reference stars to the equator and equinox of that date (IAU 1976/1980); we undo that turn:",
         "USNO 把参考星转到了当日的赤道与春分点（IAU 1976/1980）；我们把这次旋转撤销："),
        ("", f"(α, δ) = ({ra_deg:.6f}°, {de_deg:+.6f}°)  →  ({ra2d:.6f}°, {de2d:+.6f}°)", None),
        ("", f"Right: the direction among the reference stars. α moved {ra2d - ra_deg:+.4f}°, mostly precession 1977 → 2000.",
         f"右边是参考星参考架中的方向；α 移动了 {ra2d - ra_deg:+.4f}°，主要是 22 年的岁差（1977 → 2000）。"),
        ("5", f"A residual in right ascension is turned into an angle on the sky: (α_obs − α) × cos δ. Here cos δ = {cosd:.4f}, so",
         f"赤经残差换成天空上的角度：(α_obs − α) × cos δ。这里 cos δ = {cosd:.4f}，所以"),
        ("", f"a difference of 0.01 s (of time) in α = 0.01 × 15″ = 0.15″ along the equator; 0.15″ × {cosd:.4f} = {0.15 * cosd:.3f}″ on the sky",
         f"α 相差 0.01 秒（时间）= 0.01 × 15″ = 赤道上 0.15″（角秒）；0.15″ × {cosd:.4f} = 天空上 {0.15 * cosd:.3f}″"),
    ]
    yy = yB + 34
    for k, (num, en, zh) in enumerate(steps):
        if num:
            body.append(S.circle(31, yy - 4, 7, fill=S.ACCENT))
            body.append(S.text(31, yy, num, "nt", "middle", extra=f' style="fill:{S.PLATE}" font-weight="700"'))
        body.append(S.text(46, yy, en, "nt", extra=f' style="fill:{S.INK}"'))
        if zh:
            body.append(S.text(46, yy + 15, zh, "zh"))
        yy += (34 if num else 36) if zh else 20
        if k == 5:
            for ln in c04_lines:
                ln = " ".join(ln.split()[:8])
                body.append(f'<text x="58" y="{yy - 4}" class="mono" xml:space="preserve">C04: {escape(ln)}</text>')
                yy += 14
            body.append(f'<text x="58" y="{yy - 4}" class="mono" xml:space="preserve">Leap_Second.dat: '
                        f'{escape(" ".join(leap_line.split()))}   (TAI − UTC = {tai_utc:.0f} s)</text>')
            yy += 22
    assert abs(tt_chk - tt_ut1) < 1e-6, (tt_chk, tt_ut1)

    # ---- C: W2J00 and CMC records -------------------------------------------------------------------------
    yC = yy + 18
    body.append(S.bilabel(24, yC, "C · W2J00 records: which telescope, and what a missing coordinate looks like",
                          "C · W2J00 的记录：哪架望远镜，以及缺一个坐标时长什么样", gap=15))
    picks = [
        (next(l for l in w2.splitlines() if l.startswith("Mars") and l[61:63] == '7"'), "7-inch, Black Birch: automated, so no observer; group B7",
         "七英寸（Black Birch）：自动化，无观测者；B7 组"),
        (next(l for l in w2.splitlines() if l.startswith("Mars") and l[61:63] == '6"' and not l[17:23].strip()),
         "RA seconds blank: only the declination is used", "赤经的秒为空：只用赤纬"),
        (next(l for l in w2.splitlines() if l.startswith("Jupiter") and not l[31:36].strip()),
         "Dec arcseconds blank: only the right ascension is used", "赤纬的角秒为空：只用赤经"),
        (next(l for l in w2.splitlines() if l.startswith("Saturn") and l[57:58] == "R"),
         "R = the ring was measured, not the limb (dropped in variant V5)", "R = 测的是光环（变体 V5 去掉）"),
    ]
    yy = yC + 32
    for ln, en, zh in picks:
        body.append(f'<text x="34" y="{yy}" class="monob" xml:space="preserve">{escape(ln)}</text>')
        body.append(f'<text x="58" y="{yy + 15}" class="nt">{escape(en)}<tspan class="zh" dx="8">{escape(zh)}</tspan></text>')
        yy += 36
    for i, (t_, c_) in enumerate([
        ("Columns: body, RA (h min s), Dec (° ′ ″), JD (UT1), observer, clamp, limb flags RA / Dec, telescope.", "nt"),
        ('The last field, 6" or 7", is the telescope\'s aperture in INCHES, not seconds of arc.', "nt"),
        ("各列：天体、赤经（时·分·秒）、赤纬（度·角分·角秒）、儒略日（UT1）、观测者、夹具、边缘标志、望远镜。", "zh"),
        ('最后一列的 6" 或 7" 是望远镜口径，单位是英寸，不是角秒。', "zh")]):
        body.append(S.text(24, yy + 15 * i + (2 if i >= 2 else 0), t_, c_))
    yy += 80
    body.append(S.bilabel(24, yy, "and the Carlsberg Meridian Circle (CDS I/256, planet.dat): moons, times already in TT",
                          "以及卡尔斯伯格子午环（CDS I/256，planet.dat）：卫星，时间已是 TT", gap=15))
    lC = next(l for l in cmc.splitlines() if l[18:30].strip() == "Ganymede")
    fC = [(1, 8, False, "not used: CMC object code", "不用：CMC 天体编号"),
          (18, 30, True, "used: name", "用：名称"),
          (32, 46, True, "used: Julian date, already TT", "用：儒略日（已是 TT）"),
          (50, 62, True, "used: right ascension, h min s of time", "用：赤经，时·分·秒"),
          (64, 76, True, "used: declination, ° ′ ″", "用：赤纬，度·角分·角秒"),
          (78, 83, False, "not used: magnitude", "不用：星等")]
    yl = yy + 34
    record(body, 34, yl, lC, fC)
    yy = callouts(body, 34, yl, fC, yl + 40)
    body.append(S.text(24, yy + 4, "The moon's place minus its planet's place is formed against our own planet model from S2, "
                       "not an ephemeris.", "nt"))
    body.append(S.text(24, yy + 19, "卫星位置减去行星位置时，行星用的是我们 S2 自己的模型，不是历表。", "zh"))

    # ---- D: what is kept ----------------------------------------------------------------------------------
    yD = yy + 52
    body.append(S.bilabel(24, yD, "D · what is kept: every record of the Sun and the planets, nothing sampled away",
                          "D · 保留了什么：太阳与行星的全部记录，没有抽样丢弃", gap=15))
    c = collections.Counter((r["tel"], r["obj"]) for r in rows)
    other = {g: sum(v for (t_, b), v in c.items() if t_ == g and b not in BODIES) for g, *_ in GROUPS}
    cols = [b for b in BODIES if any(c[(g, b)] for g, *_ in GROUPS)]
    x0, colw = 226, 46
    yy = yD + 50
    for j, b in enumerate(cols):
        cx = x0 + colw * j + colw / 2
        body.append(S.text(cx, yy - 14, b, "nt", "middle", extra=f' style="fill:{S.INK}"'))
        body.append(S.text(cx, yy, ZH_BODY[b], "zh", "middle"))
    body.append(S.text(x0 + colw * len(cols) + 58, yy - 14, "minor planets", "nt", "middle"))
    body.append(S.text(x0 + colw * len(cols) + 58, yy, "小行星", "zh", "middle"))
    yy += 20
    for g, en, zh in GROUPS:
        body.append(S.circle(30, yy - 4, 4, fill=GCOL[g]))
        body.append(S.text(40, yy, en, "nt", extra=f' style="fill:{S.INK}"'))
        for j, b in enumerate(cols):
            n = c[(g, b)]
            body.append(S.text(x0 + colw * j + colw / 2, yy, str(n) if n else "–", "nt", "middle",
                               extra=f' style="fill:{S.ACCENT}"' if n else ""))
        body.append(S.text(x0 + colw * len(cols) + 58, yy, str(other[g]), "nt", "middle"))
        yy += 18
    body.append(S.line(24, yy - 10, 696, yy - 10, S.GUIDE, 0.8))
    yy += 6
    n_rows = len(used)
    n_single = 2 * n_rows - n_coord
    lines = [
        (f"Kept for the fit: all {n_rows} records of the Sun and seven planets (green). Each gives two coordinates,", "nt"),
        (f"except {n_single} that give one: 2 × {n_rows} − {n_single} = {n_coord} coordinates. "
         f"The {sum(other.values())} minor-planet records serve only X1 and V6.", "nt"),
        (f"拟合保留：太阳与七颗行星的 {n_rows} 条记录（绿）。每条给两个坐标，只有 {n_single} 条只给一个，", "zh"),
        (f"所以 2 × {n_rows} − {n_single} = {n_coord} 个坐标。小行星记录（{sum(other.values())} 条）只用于 X1 与变体 V6。", "zh"),
        (f"CMC: {len(cmc.splitlines())} records; the five moons give {len(moons)} "
         f"({', '.join(f'{k} {v}' for k, v in collections.Counter(r['obj'] for r in moons).most_common())}).", "nt"),
        (f"CMC：{len(cmc.splitlines())} 条记录，其中五颗卫星 {len(moons)} 条。", "zh"),
    ]
    for s_, cl in lines:
        body.append(S.text(24, yy, s_, cl))
        yy += 15
    yy += 10

    # the time line of the kept records
    tx0, tx1, ylo, yhi = 200, 690, 1977.0, 1996.5

    def X(yr):
        return tx0 + (yr - ylo) / (yhi - ylo) * (tx1 - tx0)

    body.append(S.bilabel(24, yy, "when: one tick per night with a record (colour = group)", "何时：每个有记录的夜晚一道刻线（颜色 = 组）",
                          cls="nt", gap=14))
    yy += 30
    for b in cols:
        body.append(S.inline(tx0 - 8, yy + 4, b, ZH_BODY[b], "end", "nt"))
        body.append(S.line(tx0, yy, tx1, yy, S.GUIDE, 0.6))
        for g, *_ in GROUPS:
            nights = sorted({int(r["jd"] + 0.5) for r in used if r["obj"] == b and r["tel"] == g})
            if not nights:
                continue
            d = "".join(f"M{S.f(X(jd_to_dt(n).year + (jd_to_dt(n).timetuple().tm_yday - 0.5) / 365.25))} {yy - 5}v10"
                        for n in nights)
            body.append(f'<path d="{d}" stroke="{GCOL[g]}" stroke-width="0.8" stroke-opacity="0.75"/>')
        yy += 17
    for yr in range(1978, 1997, 2):
        body.append(S.line(X(yr), yy - 8, X(yr), yy - 3, S.GUIDE_2, 1))
        body.append(S.text(X(yr), yy + 9, str(yr), "nt", "middle"))
    yy += 30
    body.append(S.text(24, yy, "Source: CDS I/334 (Rafferty, Holdenried & Urban 2016), CDS I/256 (Carlsberg Meridian Catalogues 1–11),",
                       "nt"))
    body.append(S.text(24, yy + 15, "IERS EOP 20 C04 and Leap_Second.dat; byte layouts from the CDS ReadMe files.", "nt"))
    H = int(yy + 32)
    svg = S.doc(H, "\n".join(body), title="What the catalogue records are, and how one becomes a direction and a time",
                desc="One W1J00 record of Mars with every field labelled as used or not used; the arithmetic that turns it "
                     "into a right ascension and declination in degrees, a terrestrial time and a direction in the frame of "
                     "the reference stars; W2J00 records showing the telescope field and one-coordinate observations; one "
                     "CMC moon record; and the counts and dates of every record kept for the fit.",
                css=CSS)
    OUT.write_text(svg, encoding="utf-8")
    print(OUT.name, len(svg) // 1024, "KB;", n_rows, "rows", n_coord, "coords; TT-UT1", round(tt_ut1, 3),
          "undo", round(ra2d - ra_deg, 4), round(de2d - de_deg, 4))


if __name__ == "__main__":
    main()
