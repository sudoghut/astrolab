"""Figure 4.4b for Z11 section 4.4 (amendment 5f): the angle from the Sun to Bradley's push through the year,
against the two predictions (changing viewpoint 0 deg, moving observer -90 deg).

Reads studies/014-z11-sky-geometry-and-time/results/aberration_loop.json (run the study first) and writes
z11/4-4b-push-against-the-sun.svg. Design language: design/031 (figstyle.py). Every plotted number comes from
the saved results.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import figstyle as S  # noqa: E402

OUT = HERE / "z11"
RES = ROOT / "studies" / "014-z11-sky-geometry-and-time" / "results"


def fig() -> str:
    p = json.loads((RES / "aberration_loop.json").read_text(encoding="utf-8"))["push_vs_sun"]
    a, sg = p["angle_deg"], p["sigma_angle_deg"]
    uni = p["uniform_sun_from_equinox"]["angle_deg"]
    f = abs(uni - a)
    series = p["per_date_deg"]
    H = 440
    L, R, T, B = 110, 690, 80, 330
    ylo, yhi = -110.0, 15.0
    X = lambda d: L + (R - L) * d / 365.0
    Y = lambda v: T + (B - T) * (yhi - v) / (yhi - ylo)
    b = [S.bilabel(24, 30, "Where Bradley's push points, measured from the Sun, through the year",
                   "一年中布拉德雷的推动指向哪里（从太阳量起）")]
    for v in (0, -30, -60, -90):
        b.append(S.line(L, Y(v), R, Y(v), S.GUIDE, w=S.W_GUIDE) + S.text(L - 8, Y(v) + 4, f"{v}°".replace("-", "−"), "nt", "end"))
    for d, lab in ((0, "Jan"), (91, "Apr"), (182, "Jul"), (273, "Oct"), (365, "Jan")):
        b.append(S.text(X(d), B + 20, lab, "nt", "middle"))
    b.append(S.text(R, B + 40, "date in the year · 一年中的日期", "nt", "end"))
    # band: average +- (5 sigma + floor)
    w = 5 * sg + f
    b.append(f'<rect x="{S.f(L)}" y="{S.f(Y(a + w))}" width="{S.f(R - L)}" height="{S.f(Y(a - w) - Y(a + w))}" '
             f'fill="{S.ACCENT}" fill-opacity="0.18"/>')
    # predictions
    b.append(S.line(L, Y(0), R, Y(0), S.ALT, w=1.6, dash=S.DASH_ALT))
    b.append(S.text(R - 4, Y(0) - 8, "changing viewpoint predicts 0° · 视点改变预言 0°", "nt", "end"))
    b.append(S.line(L, Y(-90), R, Y(-90), S.INK, w=1.2, dash=S.DASH_GUIDE))
    b.append(S.text(R - 4, Y(-90) + 34, "moving observer predicts −90° · 运动的观测者预言 −90°", "nt", "end"))
    pts = " ".join(f"{S.f(X(d))},{S.f(Y(v))}" for d, v in series)
    b.append(f'<polyline points="{pts}" fill="none" stroke="{S.ACCENT}" stroke-width="2"/>')
    for d, v in series:
        b.append(S.circle(X(d), Y(v), 2.6, fill=S.ACCENT))
    b.append(S.text(24, H - 34, f"Year average {a:.2f}° ± {sg:.2f}°; band: ± (5σ + {f:.2f}°, the difference of the two Sun sources).".replace("-", "−", 1), "nt"))
    b.append(S.text(24, H - 16, f"一年平均 {a:.2f}° ± {sg:.2f}°；带：± (5σ + {f:.2f}°，两个太阳来源之差)。".replace("-", "−", 1), "zh"))
    return S.doc(H, "\n".join(b), title="The angle from the Sun to Bradley's push through the year",
                 desc="The angle from the Sun's direction to the push fitted to Bradley's readings, date by date "
                      "through one year, against the changing-viewpoint prediction (0 degrees) and the "
                      "moving-observer prediction (-90 degrees), with a band of the average plus or minus five "
                      "standard deviations and the difference between the two Sun sources.")


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "4-4b-push-against-the-sun.svg").write_text(fig(), encoding="utf-8")
    print("wrote", OUT / "4-4b-push-against-the-sun.svg")


if __name__ == "__main__":
    main()
