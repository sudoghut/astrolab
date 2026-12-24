"""Figure for Z11 section 7.7 (amendment 6, S7): the pulsar route, and why it stopped.

Reads studies/014-z11-sky-geometry-and-time/results/roemer.json (run the study first) and writes
z11/7-7-pulsar-frontier.svg. Top: the residuals of the pre-registered model (no law of gravitation)
against the pulse period. Bottom: the yearly swing PP under the post-hoc model variants (reported only).
Design language: design/031 (figstyle.py). Every plotted number comes from the saved results.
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


def label(cfg: dict) -> tuple[str, str]:
    en = [f"slow degree {cfg['leg_deg']}"]
    zh = [f"缓慢项 {cfg['leg_deg']} 阶"]
    if cfg.get("fit_daily") is False:
        en.append("daily term fixed"); zh.append("周日项固定")
    if cfg.get("month_mod"):
        en.append("month varies"); zh.append("月项可变")
    if cfg.get("year_mod", 1) > 1:
        en.append("year varies"); zh.append("周年项可变")
    return ", ".join(en), "，".join(zh)


def fig() -> str:
    r = json.loads((RES / "roemer.json").read_text(encoding="utf-8"))
    if not r["stopped"]:
        raise SystemExit("the pre-registered S7 run passed; this figure shows the stopped case only")
    bc, dg = r["before_clip"], r["diagnostics"]
    per = dg["period_ms"]
    H = 770
    L, R = 70, 690
    b = [S.bilabel(24, 30, "The pulsar route: arrival times known to microseconds, our gravity-free model off by milliseconds",
                   "脉冲星路线：到达时间准到微秒，我们不用引力的模型却差了好几毫秒")]
    # top panel: residuals in ms against the year
    T, Hp = 80, 210
    ylim = 32.0
    mjd = bc["residuals"]["mjd"]; res = bc["residuals"]["ms"]
    x0, x1 = r["span_mjd"]
    X = lambda m: L + (R - L) * (m - x0) / (x1 - x0)
    Y = lambda v: T + Hp / 2 - (Hp / 2) * max(-ylim, min(ylim, v)) / ylim
    q = per / 4
    b.append(f'<rect x="{L}" y="{S.f(Y(q))}" width="{R - L}" height="{S.f(Y(-q) - Y(q))}" fill="{S.ACCENT}" fill-opacity="0.16"/>')
    for v in (per / 2, -per / 2):
        b.append(S.line(L, Y(v), R, Y(v), S.INK_2, w=1.0, dash=S.DASH_GUIDE))
    for v in (-30, -20, -10, 0, 10, 20, 30):
        b.append(S.line(L - 4, Y(v), L, Y(v), S.GUIDE_2, w=1.0) + S.text(L - 8, Y(v) + 4, f"{v}", "nt", "end"))
    b.append(S.line(L, T, L, T + Hp, S.GUIDE_2, w=1.0))
    for yr in range(1995, 2015, 5):
        m = 51544.5 + (yr - 2000) * 365.25
        b.append(S.line(X(m), T + Hp, X(m), T + Hp + 4, S.GUIDE_2, w=1.0) + S.text(X(m), T + Hp + 18, str(yr), "nt", "middle"))
    b.append(S.text(L - 8, T - 10, "ms", "nt", "end"))
    for m, v in zip(mjd, res):
        inside = abs(v) <= q
        b.append(S.circle(X(m), Y(v), 2.0, fill=S.ACCENT if inside else S.INK_2))
    b.append(S.text(R, Y(per / 2) - 6, f"half a pulse, {per / 2:.2f} ms · 半个脉冲", "nt", "end"))
    b.append(S.text(R, T + Hp + 36, f"band: a quarter pulse, the pre-registered limit · 带：四分之一脉冲，预注册的限度", "nt", "end"))
    b.append(S.text(L, T + Hp + 54, f"{bc['n']} arrival times: {bc['rms_ms']:.1f} ms rms, largest {bc['max_abs_ms']:.0f} ms "
                    f"({bc['max_abs_turn']:.1f} pulses); {100 * bc['frac_beyond_quarter_turn']:.0f} % outside the band", "nt"))
    b.append(S.text(L, T + Hp + 70, f"{bc['n']} 个到达时间：{bc['rms_ms']:.1f} ms rms，最大 {bc['max_abs_ms']:.0f} ms"
                    f"（{bc['max_abs_turn']:.1f} 个脉冲）；{100 * bc['frac_beyond_quarter_turn']:.0f} % 在带外", "zh"))
    # bottom panel: PP under the variants
    T2 = T + Hp + 120
    b.append(S.bilabel(24, T2, "The yearly swing PP under other model choices (after the stop; reported, not used)",
                       "其他模型选择下的周年摆动 PP（停止之后；只报告，不使用）"))
    cf = dg["configs"]
    lo, hi = 974.0, 1000.0
    L2, R2 = 380, 690
    X2 = lambda v: L2 + (R2 - L2) * (v - lo) / (hi - lo)
    yb = T2 + 44 + 34 * len(cf)
    for v in range(975, 1001, 5):
        b.append(S.line(X2(v), T2 + 34, X2(v), yb - 12, S.GUIDE, w=S.W_GUIDE) + S.text(X2(v), yb + 4, f"{v}", "nt", "middle"))
    b.append(S.text(R2, yb + 20, "PP, seconds · 秒", "nt", "end"))
    for k, c in enumerate(cf):
        y = T2 + 52 + 34 * k
        en, zh = label(c["config"])
        pre = " (pre-registered)" if k == 0 else ""
        b.append(S.text(24, y, en + pre, "nt") + S.text(24, y + 13, zh + ("（预注册）" if k == 0 else ""), "zh"))
        b.append(S.circle(X2(c["PP_s"]), y + 3, 4.5, fill=S.ACCENT if k == 0 else S.INK_2))
        b.append(S.text(X2(c["PP_s"]) + (-10 if c["PP_s"] > 990 else 10), y + 7, f"{c['PP_s']:.2f}", "nt",
                        "end" if c["PP_s"] > 990 else "start"))
    b.append(S.text(24, H - 34, f"Spread {dg['PP_min_s']:.1f}-{dg['PP_max_s']:.1f} s: no setting brings every residual within a quarter pulse.", "nt"))
    b.append(S.text(24, H - 16, f"范围 {dg['PP_min_s']:.1f}–{dg['PP_max_s']:.1f} s：没有哪一种设置能让每个残差都落在四分之一脉冲以内。", "zh"))
    return S.doc(H, "\n".join(b), title="The pulsar route stopped: residuals of a gravity-free model of the Earth's motion",
                 desc="Timing residuals of the pulsar J1730-2304 from 1994 to 2014 under the pre-registered model "
                      "of the Earth's motion without gravity, against a quarter and a half pulse period, and the "
                      "yearly swing of the arrival times under several post-hoc model choices.")


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "7-7-pulsar-frontier.svg").write_text(fig(), encoding="utf-8")
    print("wrote", OUT / "7-7-pulsar-frontier.svg")


if __name__ == "__main__":
    main()
