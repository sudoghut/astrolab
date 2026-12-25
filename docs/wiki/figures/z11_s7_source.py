"""Figure 7.7-0 for Study 014 (z11) wiki section 7.7: what the pulsar data look like and what is taken from them.

Run from the repository root, after the study:  python docs/wiki/figures/z11_s7_source.py
Reads the ten IPTA DR2 .tim files and the .par file of J1730-2304 from the astrolab cache (fetched by the study; no
network) and studies/014-z11-sky-geometry-and-time/results/roemer.json.
Writes docs/wiki/figures/z11/7-7-0-pulsar-raw-data.svg.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STUDY = ROOT / "studies" / "014-z11-sky-geometry-and-time"
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(STUDY))

import figstyle as S  # noqa: E402
import rawsrc as R  # noqa: E402
import s7_pulsar as P  # noqa: E402

OUT = HERE / "z11" / "7-7-0-pulsar-raw-data.svg"
RES = STUDY / "results" / "roemer.json"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
CSS = (f".mono {{ font-family: {MONO}; font-size: 11px; fill: {S.INK_2}; }} "
       f".monob {{ font-family: {MONO}; font-size: 11px; fill: {S.INK}; font-weight: 600; }}")
TELESCOPE = {"EFF": "Effelsberg", "JBO": "Jodrell Bank", "NRT": "Nançay", "J1730-2304_dr1dr2": "Parkes",
             "J1730-2304_ppta_legacy": "Parkes"}


def mjd_to_year(m):
    d = dt.date(1858, 11, 17) + dt.timedelta(days=float(m))
    return d.year + (d.timetuple().tm_yday - 0.5) / 365.25


def main():
    r = json.loads(RES.read_text(encoding="utf-8"))
    texts = {n: R.cached(f"/tims/{n}.tim").read_text() for n in P.TIM_FILES}
    par_text = R.cached("J1730-2304.IPTADR2.TDB.par").read_text()
    toas = []
    for n in P.TIM_FILES:
        toas += P.parse_tim(texts[n], n)
    body = []

    # ---- A: one line of a .tim file -------------------------------------------------------------------
    body.append(S.bilabel(24, 28, "A · one arrival time, as written in the IPTA file JBO.DFB.1400.tim",
                          "A · 一个到达时间，IPTA 文件原文（JBO.DFB.1400.tim 的第一条数据）", gap=15))
    line = next(l for l in texts["JBO.DFB.1400"].splitlines() if l.strip() and not l.split()[0] in ("FORMAT", "MODE"))
    w = line.split()
    fields = [
        (w[0], "file of the observation", "观测文件名", False),
        (w[1], "radio frequency, MHz", "射电频率，MHz", True),
        (w[2], "arrival time, MJD (days)", "到达时刻，MJD（天）", True),
        (w[3], "uncertainty, µs", "不确定度，微秒", True),
        (w[4], "telescope code", "望远镜代码", True),
    ]
    rest = " ".join(w[5:])
    x, y = 24, 64
    cw = 6.62                                  # px per monospace character at 11 px
    pos = []
    for tok, en, zh, used in fields:
        body.append(f'<text x="{S.f(x)}" y="{y}" class="{"monob" if used else "mono"}" xml:space="preserve"' +
                    (f' style="fill:{S.ACCENT}"' if used else "") + f">{escape(tok)}</text>")
        pos.append((x, x + len(tok) * cw, en, zh, used))
        x += (len(tok) + 1) * cw
    flag_txt = rest[:16] + " … -padd 0.526782"
    body.append(f'<text x="{S.f(x)}" y="{y}" class="mono" xml:space="preserve">{escape(flag_txt)}</text>')
    yy = y + 20
    for k, (a, b, en, zh, used) in enumerate(pos):
        mid = (a + b) / 2
        ly = yy + 18 * k
        body.append(S.line(mid, y + 4, mid, ly - 4, S.ACCENT if used else S.GUIDE_2, 1))
        body.append(f'<text x="{S.f(mid + 4)}" y="{ly}" class="nt"' + (f' style="fill:{S.ACCENT}"' if used else "") +
                    f'>{escape(("used: " if used else "not used: ") + en)}<tspan class="zh" dx="6">{escape(zh)}</tspan></text>')
    fx = x + 4
    body.append(S.line(fx + 40, y + 4, fx + 40, yy + 18 * 5 - 4, S.GUIDE_2, 1))
    body.append(f'<text x="{S.f(fx + 36)}" y="{yy + 18 * 5}" class="nt" text-anchor="end">flags: only -padd (whole pulses) is applied'
                f'<tspan class="zh" dx="6">标志：只用 -padd（整脉冲）</tspan></text>')
    yA = yy + 18 * 5 + 22
    days = 54846.4333358211001 - 54846
    body.append(S.text(24, yA, f"MJD 54846.4333358211 = day 54846 after 1858-11-17, plus 0.4333358211 × 86 400 s = "
                       f"{days * 86400:.4f} s,", "nt"))
    body.append(S.text(24, yA + 15, "that is 2009-01-15 10:24:00.2 by the observatory's clock.", "nt"))
    body.append(S.text(24, yA + 32, f"MJD 54846.4333358211 = 1858-11-17 之后第 54846 天，再加 0.4333358211 × 86 400 秒 = "
                       f"{days * 86400:.4f} 秒，", "zh"))
    body.append(S.text(24, yA + 47, "即天文台时钟的 2009-01-15 10:24:00.2。", "zh"))

    # ---- B: all arrival times ---------------------------------------------------------------------------
    yB = yA + 80
    body.append(S.bilabel(24, yB, f"B · all {len(toas)} arrival times in the ten files, by telescope and receiver",
                          f"B · 十个文件中的全部 {len(toas)} 个到达时间，按望远镜与接收机分行", gap=15))
    x0, x1 = 210, 690
    ylo, yhi = 1994.0, 2015.0

    def X(yr):
        return x0 + (yr - ylo) / (yhi - ylo) * (x1 - x0)

    ry = yB + 34
    pas = r["passage"]["day_of_year_tt"]
    n_drop = 0
    for n in P.TIM_FILES:
        sub = [t for t in toas if t["file"] == n]
        tel = TELESCOPE.get(n.split(".")[0], TELESCOPE.get(n, n))
        label = f"{tel} · {n.replace('J1730-2304_', '')}"
        body.append(S.text(x0 - 8, ry + 4, label, "nt", "end"))
        body.append(S.line(x0, ry, x1, ry, S.GUIDE, 0.6))
        dots = []
        for t in sub:
            yr = mjd_to_year(t["mjd_int"] + t["frac"])
            doy = (yr % 1) * 365.25
            near = min(abs(doy - pas), 365.25 - abs(doy - pas)) < P.SUN_GAP_D
            n_drop += near
            dots.append(f'<circle cx="{S.f(X(yr))}" cy="{ry}" r="1.6" fill="{S.ALT if near else S.ACCENT}"/>')
        body.append("".join(dots))
        body.append(S.text(x1 + 4, ry + 4, str(len(sub)), "nt"))
        ry += 17
    for yr in range(1995, 2016, 5):
        body.append(S.line(X(yr), ry - 8, X(yr), ry - 3, S.GUIDE_2, 1))
        body.append(S.text(X(yr), ry + 9, str(yr), "nt", "middle"))
    ry += 26
    body.append(S.text(24, ry, f"Pink: within {P.SUN_GAP_D:.0f} days of the yearly passage near the Sun (day {pas:.0f} of the year): "
                       f"{r['passage']['dropped']}, dropped before any fit.", "nt"))
    body.append(S.text(24, ry + 15, f"粉：每年从太阳背后经过（一年中的第 {pas:.0f} 天）前后 {P.SUN_GAP_D:.0f} 天内的到达时间，在任何拟合之前剔除："
                       f"{r['passage']['dropped']} 个。", "zh"))

    # ---- C: the timing solution file ------------------------------------------------------------------
    yC = ry + 44
    body.append(S.bilabel(24, yC, "C · the published timing solution (.par): used once, to start counting pulses",
                          "C · 公布的计时解（.par）：只用一次，作为数脉冲的起点", gap=15))
    par_lines = {l.split()[0]: l.rstrip() for l in par_text.splitlines() if l.split()}
    keep = [("RAJ", True), ("DECJ", True), ("F0", True), ("F1", True), ("DM", True), ("PMRA", True), ("PMDEC", True),
            ("PX", False), ("EPHEM", False), ("JUMP", False)]
    notes = {"RAJ": "right ascension, hours:minutes:seconds of time", "DECJ": "declination, °:′:″",
             "F0": "pulses per second", "F1": "its change per second", "DM": "dispersion (delay ∝ 1/f²)",
             "PMRA": "proper motion, mas per year", "PMDEC": "proper motion, mas per year",
             "PX": "parallax: not used", "EPHEM": "their planet ephemeris: not used", "JUMP": "their offsets: not used"}
    yy = yC + 30
    for k, used in keep:
        ln = par_lines[k] if k != "JUMP" else next(l for l in par_text.splitlines() if l.startswith("JUMP"))
        ln = " ".join(ln.split()[:2])
        body.append(f'<text x="34" y="{yy}" class="{"monob" if used else "mono"}" xml:space="preserve">{escape(ln[:46])}</text>')
        body.append(S.text(360, yy, notes[k], "nt", extra=f' style="fill:{S.ACCENT}"' if used else ""))
        if used:
            body.append(S.circle(26, yy - 4, 2.4, fill=S.ACCENT))
        yy += 15
    ra = par_lines["RAJ"].split()[1]
    h, m, s = (float(v) for v in ra.split(":"))
    hours = h + m / 60 + s / 3600
    de = par_lines["DECJ"].split()[1]
    dd, dm_, ds = (abs(float(v)) for v in de.split(":"))
    deg = -(dd + dm_ / 60 + ds / 3600)
    yy += 8
    for k_, e in enumerate((f"RAJ is written in units of time: 17 h 30 min {s:.4f} s = 17 + 30/60 + {s:.4f}/3600 = {hours:.6f} h.",
                            f"The sky turns 360° in 24 h of right ascension, so 1 h = 15° and {hours:.6f} × 15° = {hours * 15:.5f}°.",
                            f"DECJ is an angle in °, ′, ″: −(23 + 4/60 + {ds:.2f}/3600)° = {deg:.5f}°.")):
        body.append(S.text(24, yy + 15 * k_, e, "nt"))
    yy += 51
    for k_, z in enumerate((f"RAJ 以时间单位书写：17 时 30 分 {s:.4f} 秒 = 17 + 30/60 + {s:.4f}/3600 = {hours:.6f} 小时。",
                            f"赤经 24 小时对应 360°，所以 1 小时 = 15°，{hours:.6f} × 15° = {hours * 15:.5f}°。",
                            f"DECJ 是以 °、′、″ 写的角度：−(23 + 4/60 + {ds:.2f}/3600)° = {deg:.5f}°。")):
        body.append(S.text(24, yy + 15 * k_, z, "zh"))
    yy += 60
    body.append(S.text(24, yy, "Once the count is fixed, the fit uses only the arrival times, frequencies, telescope positions and "
                       "the Earth's path.", "nt"))
    body.append(S.text(24, yy + 15, "脉冲计数一经确定，拟合只用到达时间、频率、望远镜位置与地球的轨迹（7.7 节）。", "zh"))
    body.append(S.text(24, yy + 35, "Source: IPTA Data Release 2, VersionA, J1730-2304 (gitlab.com/IPTA/DR2).", "nt"))
    H = int(yy + 51)
    svg = S.doc(H, "\n".join(body), title="What the pulsar data look like and what is taken from them",
                desc="One raw line of an IPTA arrival-time file with each field labelled as used or not used; all arrival "
                     "times of the ten files on a time axis, with those near the passage behind the Sun dropped; and the "
                     "lines of the published timing solution used to start the pulse count, with the right ascension "
                     "converted from hours to degrees.", css=CSS)
    OUT.write_text(svg, encoding="utf-8")
    print(OUT.name, len(svg) // 1024, "KB; toas", len(toas), "near Sun", n_drop)


if __name__ == "__main__":
    main()
