"""Figure 6.5 for Z11 sections 6.3-6.5 (amendment 5, S6): the Earth-Sun distance from our own S2 and S3.

Reads studies/014-z11-sky-geometry-and-time/results/distance_s6.json, aberration_loop.json and
sun_distance.json (run the study first) and writes z11/7-5-distance-own-data.svg. The interval is
recomputed with the study's own distance_bounds and must agree with the saved one. Design language:
design/031 (figstyle.py). Every plotted number comes from the saved results.
"""
from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
import figstyle as S  # noqa: E402

OUT = HERE / "z11"
STUDY = ROOT / "studies" / "014-z11-sky-geometry-and-time"
RES = STUDY / "results"
ARCSEC, C_KMS, DAY = math.pi / 648000, 299792.458, 86400.0


def run_module():
    sys.path.insert(0, str(ROOT))
    spec = importlib.util.spec_from_file_location("z11_run_fig", STUDY / "run.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load(name):
    return json.loads((RES / f"{name}.json").read_text(encoding="utf-8"))


def contributions(mod, r, s3):
    """How far each input moves each end (million km): kappa split into its floor and its 5 sigma."""
    x = r["inputs"]
    db = mod.distance_bounds
    rest = (x["year_lo_d"], x["year_hi_d"], x["rho_hi"], x["w_kms"], x["omega_arcsec_per_yr"])
    full = db(x["kappa_lo"], x["kappa_hi"], *rest)
    k, sk, eps = s3["kappa"], s3["sigma_kappa"], 1e-3
    nofloor = db((k - 5 * sk) * (1 - eps), (k + 5 * sk) * (1 + eps), *rest)
    point = db(k, k, *rest)
    w = r["width_contributions"]
    out = [("κ: floor (halves, nutation)", "κ：下限（前后两半、章动）",
            full["lo_km"] - nofloor["lo_km"], full["hi_km"] - nofloor["hi_km"]),
           ("κ: 5σ and the scale", "κ：5σ 与尺度", nofloor["lo_km"] - point["lo_km"], nofloor["hi_km"] - point["hi_km"]),
           ("pattern tolerance w", "样式容差 w", w["w"]["lo_km"], w["w"]["hi_km"]),
           ("year P (with the epoch)", "年 P（含时代）", w["P"]["lo_km"], w["P"]["hi_km"]),
           ("uneven pace ρ (with the epoch)", "不均匀 ρ（含时代）", w["rho"]["lo_km"], w["rho"]["hi_km"]),
           ("frame rotation", "参考架转动", w["frame"]["lo_km"], w["frame"]["hi_km"])]
    return full, point, [(a, b, lo / 1e6, hi / 1e6) for a, b, lo, hi in out]


def fig(mod) -> str:
    r, s3, v1 = load("distance_s6"), load("aberration_loop"), load("sun_distance")
    full, point, parts = contributions(mod, r, s3)
    assert abs(full["lo_km"] - r["distance"]["lo_km"]) < 1 and abs(full["hi_km"] - r["distance"]["hi_km"]) < 1
    lo, hi, auhi = r["statement_lo_mkm"], r["statement_hi_mkm"], r["au_statement_hi_mkm"]
    c = r["comparison"]
    H = 640
    L, R = 250, 690
    xlo, xhi = 100.0, 190.0
    X = lambda v: L + (R - L) * (v - xlo) / (xhi - xlo)
    b = [S.bilabel(24, 30, "The Earth-Sun distance from our own data: Bradley's κ, LASCO's year",
                   "由我们自己的数据得到的日地距离：布拉德雷的 κ，LASCO 的年")]
    T = 78
    for v in range(100, 191, 10):
        b.append(S.line(X(v), T, X(v), T + 170, S.GUIDE, w=S.W_GUIDE) + S.text(X(v), T + 186, f"{v}", "nt", "middle"))
    b.append(S.text(R, T + 202, "million km · 百万千米", "nt", "end"))
    rows = [(T + 22, "S6, 1730s: certain", "S6，18 世纪 30 年代：确定"),
            (T + 78, "programmes ~1900 (§8.4, comparison)", "1900 年前后的观测项目（§8.4，对照）"),
            (T + 134, "κ = 20.05″, s = 0, w = 0", "κ = 20.05″，s = 0，w = 0")]
    for y, en, zh in rows:
        b.append(S.text(24, y + 4, en, "lb") + S.text(24, y + 20, zh, "zh"))
    y = rows[0][0]
    b.append(f'<rect x="{S.f(X(lo))}" y="{y - 9}" width="{S.f(X(hi) - X(lo))}" height="18" rx="3" '
             f'fill="{S.ACCENT}" fill-opacity="0.28" stroke="{S.ACCENT}" stroke-width="1.5"/>')
    b.append(S.line(X(hi), y, X(auhi), y, S.ACCENT, w=1.5, dash=S.DASH_ALT))
    b.append(S.text(X(lo), y - 14, f"{lo}", "nt", "middle") + S.text(X(hi), y - 14, f"{hi}", "nt", "middle"))
    y = rows[1][0]
    v1lo, v1hi = v1["distance"]["statement_lo_mkm"], v1["distance"]["statement_hi_mkm"]
    b.append(f'<rect x="{S.f(X(v1lo))}" y="{y - 7}" width="{S.f(X(v1hi) - X(v1lo))}" height="14" rx="2" '
             f'fill="{S.INK_2}" fill-opacity="0.35" stroke="{S.INK_2}" stroke-width="1"/>')
    b.append(S.text(X(v1lo) - 8, y + 4, f"{v1lo}-{v1hi}", "nt", "end"))
    y = rows[2][0]
    # the identity of section 6.1 at kappa's centre with s = 0 and w = 0: r = kappa c P / 2 pi
    pm = s3["kappa"] * ARCSEC * C_KMS * load("sun_motion")["interval"]["P_d"] * DAY / (2 * math.pi) / 1e6
    b.append(S.circle(X(pm), y, 4.5, fill=S.ACCENT))
    b.append(S.text(X(pm) - 10, y + 4, f"≈ {pm:.1f} (κ = {s3['kappa']:.2f}″)", "nt", "end"))
    sm = c["semi_minor_km"] / 1e6
    b.append(S.line(X(sm), T + 40, X(sm), T + 160, S.INK, w=1.0, dash=S.DASH_GUIDE))
    b.append(S.text(X(sm) + 6, T + 108, f"today: {sm:.2f}", "nt") + S.text(X(sm) + 6, T + 122, "comparison · 对照", "nt"))
    # bottom: where the width comes from
    T2 = T + 250
    b.append(S.bilabel(24, T2, "Where the width comes from: how far each input moves each end",
                       "宽度从哪里来：每项输入把两端各推多远", cls="lb"))
    C0 = 0.5 * (L + R) - 30
    sc = (R - 100 - C0) / max(max(abs(p[2]), abs(p[3])) for p in parts)
    for k, (en, zh, dlo, dhi) in enumerate(parts):
        yy = T2 + 48 + 34 * k
        b.append(S.text(24, yy, en, "nt") + S.text(24, yy + 14, zh, "zh"))
        if abs(dlo) > 1e-6:
            b.append(f'<rect x="{S.f(C0 - sc * abs(dlo))}" y="{yy - 7}" width="{S.f(sc * abs(dlo))}" height="14" fill="{S.ACCENT}" fill-opacity="0.6"/>')
        if abs(dhi) > 1e-6:
            b.append(f'<rect x="{S.f(C0)}" y="{yy - 7}" width="{S.f(sc * abs(dhi))}" height="14" fill="{S.ACCENT}" fill-opacity="0.6"/>')
        lab = f"−{abs(dlo):.2f} / +{abs(dhi):.2f}"
        b.append(S.text(R, yy + 4, lab, "nt", "end"))
    yb = T2 + 48 + 34 * len(parts)
    b.append(S.line(C0, T2 + 30, C0, yb - 10, S.GUIDE_2, w=1.0))
    b.append(S.text(C0 - 6, yb + 4, "lower end", "nt", "end") + S.text(C0 + 6, yb + 4, "upper end", "nt"))
    b.append(S.text(24, H - 34, f"Dashed: the semi-major axis if Kepler's first two laws hold (up to {auhi}). The epoch adds 0.05 d to P and 0.1 to ρ.", "nt"))
    b.append(S.text(24, H - 16, f"虚线：若开普勒前两定律成立，半长轴（至多 {auhi}）。时代条件给 P 加 0.05 d、给 ρ 加 0.1。", "zh"))
    return S.doc(H, "\n".join(b), title="The Earth-Sun distance from our own data, and where its width comes from",
                 desc="The certain interval for the longitude-averaged Earth-Sun distance in the 1730s from Bradley's "
                      "kappa and LASCO's year and rho, the interval the aberration programmes around 1900 would give "
                      "(comparison), the identity at kappa's centre with s = 0 and w = 0, today's value as a comparison, and bars showing how far "
                      "each input moves each end.")


def main():
    mod = run_module()
    OUT.mkdir(exist_ok=True)
    (OUT / "7-5-distance-own-data.svg").write_text(fig(mod), encoding="utf-8")
    print("wrote", OUT / "7-5-distance-own-data.svg")


if __name__ == "__main__":
    main()
