"""Open dataset of Z14 (design/033): the tables this study computed, for Hugging Face and the Wiki.

Every table is built only from ``results/*.json`` written by ``run.py``; nothing is edited by hand.
Text fields are bilingual ({"en", "zh"}); see ``astrolab/datasets.py`` for the contract.
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone
from functools import lru_cache
from pathlib import Path

import pandas as pd

REPO = "astrolab-z14-the-sun"
WIKI = "Study-017-z14-the-sun"
TAGS = ["sun", "solar-irradiance", "total-solar-irradiance", "solar-radius", "luminosity", "energy-budget"]

TITLE = {
    "en": "Z14 · The Sun: 23.8 years of daily total solar irradiance, the Sun's size, brightness and power, and what can feed it",
    "zh": "Z14 · 太阳：23.8 年的逐日太阳总辐照度，太阳的大小、亮度与功率，以及什么能给它供能",
}
SUMMARY = {
    "en": "The astrolab zero-assumption study Z14 measures the Sun from the Earth, assuming no model of the Sun's interior "
          "and nothing about its age or what powers it. From the daily total solar irradiance of two spacecraft "
          "radiometers (SORCE TIM 2003–2020 and TSIS-1 TIM since 2018) and the measured angular radius of the disc, it "
          "bounds the disc's mean brightness (no distance needed), the Sun's radius and the power it sends, and compares "
          "that power with what chemistry, contraction, infall and nuclear fusion can supply. This dataset publishes the "
          "8036 valid days with their uncertainties, every interval the study computed with its status (certain or "
          "beyond the frontier), and the energy account of each candidate source, so you can redo the bounds and the "
          "elimination yourself.",
    "zh": "astrolab 零预设系列研究 Z14 从地球上测量太阳，不假定任何太阳内部的模型，也不假定它的年龄或给它供能的是什么。"
          "它由两台航天器辐射计（SORCE TIM 2003–2020 与 TSIS-1 TIM 2018 起）的逐日太阳总辐照度和测得的日面角半径，界定日面的"
          "平均亮度（不需要距离）、太阳的半径和它发出的功率，并把这个功率与化学、收缩、下落和核聚变能够提供的能量相比较。"
          "本数据集公开 8036 个有效日及其误差、研究算出的每个区间及其地位（确定的或在边界之外），以及每个候选能源的能量账，"
          "你可以自己重做这些界限与排除。",
}

SOURCES = {
    "sorce_tim": {
        "name": {"en": "SORCE TIM total solar irradiance, daily average, Level 3, version 20 (LASP LISIRD sorce_tsi_24hr_l3)",
                 "zh": "SORCE TIM 太阳总辐照度，日平均，3 级，第 20 版（LASP LISIRD sorce_tsi_24hr_l3）"},
        "url": "https://lasp.colorado.edu/lisird/data/sorce_tsi_24hr_l3",
        "terms": {"en": "No restriction on use or redistribution is stated; the dataset page asks publications using the "
                        "data to include an acknowledgement of SORCE and LISIRD (the text below). NASA mission data.",
                  "zh": "页面没有写明对使用或再分发的限制；数据集页面要求使用这些数据的出版物致谢 SORCE 与 LISIRD（下面的文字）。"
                        "NASA 任务数据。"},
        "terms_url": "https://lasp.colorado.edu/lisird/data/sorce_tsi_24hr_l3",
        "checked": "2026-12-29",
        "ack": {"en": "The results presented in this document rely on data measured from the Solar Radiation and Climate "
                      "Experiment (SORCE) and are available at https://lasp.colorado.edu/sorce/data/. These data were "
                      "accessed via the LASP Interactive Solar Irradiance Datacenter (LISIRD) (https://lasp.colorado.edu/lisird/).",
                "zh": "本文结果依赖太阳辐射与气候实验（SORCE）测得的数据，数据见 https://lasp.colorado.edu/sorce/data/；"
                      "这些数据经 LASP 交互式太阳辐照度数据中心（LISIRD，https://lasp.colorado.edu/lisird/）取得。"},
    },
    "tsis_tim": {
        "name": {"en": "TSIS-1 TIM total solar irradiance, daily average, Level 3, version 5 (LASP LISIRD tsis_tsi_24hr)",
                 "zh": "TSIS-1 TIM 太阳总辐照度，日平均，3 级，第 5 版（LASP LISIRD tsis_tsi_24hr）"},
        "url": "https://lasp.colorado.edu/lisird/data/tsis_tsi_24hr",
        "terms": {"en": "No restriction on use or redistribution is stated; the dataset page asks publications using the "
                        "data to include an acknowledgement of the TSIS-1 TIM and LISIRD (the text below). NASA mission data.",
                  "zh": "页面没有写明对使用或再分发的限制；数据集页面要求使用这些数据的出版物致谢 TSIS-1 TIM 与 LISIRD（下面的文字）。"
                        "NASA 任务数据。"},
        "terms_url": "https://lasp.colorado.edu/lisird/data/tsis_tsi_24hr",
        "checked": "2026-12-29",
        "ack": {"en": "The results presented in this document rely on data measured from the TSIS-1 Total Irradiance Monitor "
                      "(TIM). These data are available from the TSIS-1 website at https://lasp.colorado.edu/tsis/data/. "
                      "These data were accessed via the LASP Interactive Solar Irradiance Datacenter (LISIRD) "
                      "(https://lasp.colorado.edu/lisird/).",
                "zh": "本文结果依赖 TSIS-1 总辐照度监测器（TIM）测得的数据，数据见 TSIS-1 网站 https://lasp.colorado.edu/tsis/data/；"
                      "这些数据经 LASP 交互式太阳辐照度数据中心（LISIRD，https://lasp.colorado.edu/lisird/）取得。"},
    },
    "radius_cited": {
        "name": {"en": "The Sun's angular radius at 1 au, cited and not recomputed: Penna et al. 2002, A&A 384, 650 "
                       "(astrolabe); Sigismondi et al., arXiv:1512.08743 (heliometer of Auwers 1891; eclipses and transits)",
                 "zh": "1 au 处太阳的角半径，引用、未复算：Penna 等 2002，A&A 384, 650（等高仪）；Sigismondi 等，arXiv:1512.08743"
                       "（Auwers 1891 的量日仪；日食与凌日）"},
        "url": "https://arxiv.org/abs/1512.08743",
        "terms": {"en": "Three published values (facts) quoted with their sources; no table of the papers is redistributed.",
                  "zh": "引用三个已发表的数值（事实）及其出处；不再分发论文中的任何表。"},
        "terms_url": "https://arxiv.org/abs/1512.08743",
        "checked": "2026-12-29",
        "ack": {"en": "Penna, J. L., Jilinski, E. G., Andrei, A. H., et al. 2002, A&A 384, 650; Sigismondi, C., et al., "
                      "arXiv:1512.08743.",
                "zh": "Penna、Jilinski、Andrei 等 2002，A&A 384, 650；Sigismondi 等，arXiv:1512.08743。"},
    },
}

CITATION = """@misc{astrolab_z14_2026,
  author       = {{astrolab (sudoghut)}},
  title        = {Zero-assumption Z14: The Sun},
  year         = {2026},
  howpublished = {astrolab study 017-z14-the-sun},
  url          = {https://github.com/sudoghut/astrolab/tree/main/studies/017-z14-the-sun}
}"""

JYEAR = 365.25 * 86400


@lru_cache(maxsize=None)
def _load(results: str, name: str) -> dict:
    return json.loads((Path(results) / f"{name}.json").read_text(encoding="utf-8"))


def _date(jd: float) -> str:
    t = datetime(2000, 1, 1, 12, tzinfo=timezone.utc) + timedelta(days=jd - 2451545.0)
    return t.date().isoformat()


def build_daily(results: Path) -> pd.DataFrame:
    d = _load(str(results), "tsi_daily")
    s = _load(str(results), "sun")
    k, floor = s["params"]["k"], s["params"]["floor_tsi"]
    w = _load(str(results), "checks")["orbit_widening_rel"]       # amendment 1 (README 4.8)
    prov = set(d["provisional_jd"])
    rows = []
    for jd, inst, f, u, ft, sb in d["rows"]:
        rows.append({
            "date": _date(jd), "jd": jd, "instrument": inst, "tsi_1au_wm2": f, "u_1au_wm2": u,
            "tsi_true_earth_wm2": ft, "lo_wm2": round((f - k * u - floor) * (1 - w), 4),
            "hi_wm2": round((f + k * u + floor) * (1 + w), 4),
            "sin_b0": sb, "provisional": jd in prov,
        })
    return pd.DataFrame(rows)


def build_quantities(results: Path) -> pd.DataFrame:
    s = _load(str(results), "sun")
    st = s["statement"]
    rows = [
        ("F", "tsi", "z14.tsi", "certain", s["F"][0], s["F"][1], "W m^-2",
         "lowest day − 5σ − 5.0 W m⁻² to highest day + 5σ + 5.0 W m⁻², each widened by 3.5 × 10⁻⁴ (the 1 au reduction check)",
         "最低日 − 5σ − 5.0 W m⁻² 至最高日 + 5σ + 5.0 W m⁻²，各再加宽 3.5 × 10⁻⁴（1 au 归算核查）"),
        ("α", "angular_radius", "z14.angular_radius", "certain", s["alpha_arcsec"][0], s["alpha_arcsec"][1], "arcsec",
         "the three cited values, lowest − 5σ − 0.50″ to highest + 5σ + 0.50″", "三个引用值，最低 − 5σ − 0.50″ 至最高 + 5σ + 0.50″"),
        ("I_mean", "mean_disc_intensity", "z14.hotter_than_lab", "certain", s["intensity_lo"], None, "W m^-2 sr^-1",
         "F_lo / (π sin²α_hi); no distance", "F_lo / (π sin²α_hi)；不需要距离"),
        ("I_lab", "lab_thermal_ceiling", "z14.hotter_than_lab", "certain", None, s["intensity_lab"], "W m^-2 sr^-1",
         "σ T_lab⁴ / π at T_lab = 933.473 K (K05's tested domain, the aluminium point)",
         "σ T_lab⁴ / π，T_lab = 933.473 K（K05 的检验范围，铝点）"),
        ("T_b", "brightness_temperature", "z14.brightness_temperature", "frontier", s["T_b"][0], s["T_b"][1], "K",
         "(π I / σ)^(1/4) at the two ends of I; Planck's law beyond its tested domain (E)",
         "在 I 的两端取 (π I / σ)^(1/4)；普朗克定律用在检验范围之外（E）"),
        ("a", "earth_sun_distance", "z12.au_km", "certain", s["au_m"][0], s["au_m"][1], "m",
         "Z12's interval for the semi-major axis", "Z12 的半长轴区间"),
        ("R", "radius", "z14.radius", "certain", s["R_m"][0], s["R_m"][1], "m",
         "a sin α at the least favourable ends", "在最不利的两端取 a sin α"),
        ("L_iso", "luminosity_iso", "z14.luminosity_iso", "certain", s["L_iso"][0], s["L_iso"][1], "W",
         "4π a² F at the least favourable ends", "在最不利的两端取 4π a² F"),
        ("L", "luminosity", "z14.luminosity", "frontier", s["L_iso"][0], s["L_iso"][1], "W",
         "L_iso, if the Sun sends as much in every direction (H)", "L_iso，如果太阳在每个方向发出的都一样多（H）"),
        ("GM", "sun_gm", "z12.sun_gm", "certain", s["gm"][0], s["gm"][1], "m^3 s^-2", "Z12's interval", "Z12 的区间"),
        ("M", "sun_mass", "z12.sun_mass", "frontier", s["m_kg"][0], s["m_kg"][1], "kg",
         "GM / G with the laboratory G (E)", "用实验室的 G 求 GM / G（E）"),
        ("t_chem", "chemical_lifetime", "z14.chemical_limit", "certain", None, s["t_chem_s"] / JYEAR, "yr",
         "10⁹ J/kg × M_hi / L_lo", "10⁹ J/kg × M_hi / L_lo"),
        ("ṁ", "infall_rate", "z14.infall_rate", "certain", s["mdot"], None, "kg s^-1",
         "L_lo R_lo / GM_hi, for matter falling from rest and stopping at the visible surface; no G",
         "L_lo R_lo / GM_hi，对从静止落下、停在可见表面的物质；不需要 G"),
        ("e", "specific_energy", "z14.specific_energy", "frontier", s["e_spec"], None, "J kg^-1",
         "L_lo × T_solid / M_hi; needs isotropy (H), the Sun's age (E) and the mass (E)",
         "L_lo × T_solid / M_hi；需要各向同性（H）、太阳的年龄（E）与质量（E）"),
    ]
    return pd.DataFrame([{"symbol": a, "quantity": b, "entry": c, "status": d, "lo": lo, "hi": hi, "unit": u,
                          "how": h, "how_zh": hz} for a, b, c, d, lo, hi, u, h, hz in rows])


def build_energy(results: Path) -> pd.DataFrame:
    s = _load(str(results), "sun")
    led = _load(str(results), "ledger")
    cells = {c["cell"].split()[0]: c for e in led["entries"] if e["id"] == "z14.energy_source"
             for c in e["resolution"]["cells"]}
    m_hi, l_lo = s["m_kg"][1], s["L_iso"][0]
    eps = s["params"]["eps_chem"]
    rows = [
        ("C1", "chemical (bonds among neutral atoms)", "化学（中性原子之间的键）", eps, "K06 ceiling 10⁹ J/kg", "K06 上限 10⁹ J/kg"),
        ("C1", "chemical, hydrogen's own bond (H₂)", "化学，氢自身的键（H₂）", s["h2_chem_per_kg"], "4.478 eV per H₂ (NIST)",
         "每个 H₂ 4.478 eV（NIST）"),
        ("C2", "contraction of a polytrope of index 3", "指数为 3 的多方球的收缩", s["grav_per_kg"],
         "0.75 GM_hi / R_lo, a structure assumed (H)", "0.75 GM_hi / R_lo，假定了结构（H）"),
        ("C3", "infall onto the surface", "落到表面上", _infall_per_kg(s), "GM_hi / R_lo per kg fallen",
         "每落下一千克 GM_hi / R_lo"),
        ("C4", "fusion of hydrogen into helium", "氢聚变为氦", s["fusion_per_kg"], "0.71186 % of the mass (AME2020)",
         "质量的 0.71186 %（AME2020）"),
    ]
    out = []
    for cell, en, zh, per_kg, basis, basis_zh in rows:
        miss = cells.get(cell, {}).get("missing")
        out.append({
            "cell": cell, "mechanism": en, "mechanism_zh": zh, "per_kg_j": per_kg, "basis": basis, "basis_zh": basis_zh,
            # infall brings its own mass: per kilogram fallen, not per kilogram of the Sun
            "lifetime_yr": None if cell == "C3" else per_kg * m_hi / l_lo / JYEAR,
            "share_of_needed": None if cell == "C3" else per_kg / s["e_spec"],
            "status": "target" if cell == "C4" else ("not excluded" if miss else "excluded"),
            "why_not_excluded": miss or "",
        })
    return pd.DataFrame(out)


def _infall_per_kg(s: dict) -> float:
    return s["gm"][1] / s["R_m"][0]


_READ_EN = ("Read the LISIRD daily files (CSV through the LaTiS API: sorce_tsi_24hr_l3 and tsis_tsi_24hr). Keep a day if "
            "the irradiance at 1 au and its uncertainty are both present and positive (fill values −99 and 0 dropped); "
            "TSIS-1 days flagged provisional are kept out of the primary interval (none were present at the run). The "
            "uncertainty column is taken as 1σ.")
_READ_ZH = ("读取 LISIRD 的逐日文件（经 LaTiS 接口取 CSV：sorce_tsi_24hr_l3 与 tsis_tsi_24hr）。1 au 处辐照度与其误差都存在且为正"
            "的日子保留（填充值 −99 与 0 去掉）；TSIS-1 标为暂定的日子不进入主区间（运行时没有这样的日子）。误差列按 1σ。")
_MODEL_EN = ("What the instrument team already applied: the irradiance is reduced to 1 au with an ephemeris distance and "
             "corrected for the spacecraft's Doppler velocity (about 10⁻⁴, covered by the 5.0 W m⁻² floor). tsi_true_earth "
             "is their value at the Earth's actual distance; the ratio of the two columns gives their daily Earth–Sun "
             "distance, which the study checks against Z12's earned orbit (README 4.8): the largest difference, 1.76 × 10⁻⁴ "
             "in distance, widens every interval by 3.5 × 10⁻⁴.")
_MODEL_ZH = ("仪器组已经做的处理：辐照度用历表距离归算到 1 au，并改正航天器的多普勒速度（约 10⁻⁴，由 5.0 W m⁻² 的下限覆盖）。"
             "tsi_true_earth 是他们给出的地球实际距离处的值；两列之比给出他们的逐日日地距离，本研究把它与 Z12 挣得的轨道比对"
             "（README 4.8）：最大差值为距离的 1.76 × 10⁻⁴，使每个区间加宽 3.5 × 10⁻⁴。")

TABLES = [
    {
        "name": "tsi_daily",
        "title": {"en": "Daily total solar irradiance at 1 au, SORCE TIM and TSIS-1 TIM, 2003–2026",
                  "zh": "1 au 处的逐日太阳总辐照度，SORCE TIM 与 TSIS-1 TIM，2003–2026"},
        "summary": {
            "en": "One row per valid day per instrument: the irradiance at the Earth's mean distance with its 1σ "
                  "uncertainty, the day's interval at 5σ plus the 5.0 W m⁻² floor (and the reduction check), the value at the Earth's true distance, "
                  "and sin B₀ (the Earth's heliographic latitude) for the isotropy exploration X1. The lowest lo_wm2 and "
                  "highest hi_wm2 over all rows are the stated interval of z14.tsi. Figure 1 of the article.",
            "zh": "每台仪器每个有效日一行：地球平均距离处的辐照度及其 1σ 误差、该日在 5σ 加 5.0 W m⁻² 下限（及归算核查）时的区间、地球实际距离处的值，"
                  "以及供各向同性探索 X1 用的 sin B₀（地球的日面纬度）。所有行中最小的 lo_wm2 与最大的 hi_wm2 就是 z14.tsi 陈述的区间。"
                  "文章图 1。",
        },
        "used_in": {"en": "sections 4, 5 and 14 (Figures 1 and 5)", "zh": "第 4、5、14 节（图 1、图 5）"},
        "sources": ["sorce_tim", "tsis_tim"],
        "preprocessing": [
            {"en": _READ_EN, "zh": _READ_ZH},
            {"en": _MODEL_EN, "zh": _MODEL_ZH},
            {"en": "lo_wm2 = (tsi_1au_wm2 − 5 u_1au_wm2 − 5.0)(1 − 3.5 × 10⁻⁴) and hi_wm2 = (tsi_1au_wm2 + 5 u_1au_wm2 + "
                   "5.0)(1 + 3.5 × 10⁻⁴) (README 4.3–4.4, 4.8). The floor covers the 4.6 W m⁻² offset between the TIM and the "
                   "radiometers of the 1990s, traced to scattered light (Kopp & Lean 2011).",
             "zh": "lo_wm2 = (tsi_1au_wm2 − 5 u_1au_wm2 − 5.0)(1 − 3.5 × 10⁻⁴)，hi_wm2 = (tsi_1au_wm2 + 5 u_1au_wm2 + 5.0)"
                   "(1 + 3.5 × 10⁻⁴)（README 4.3–4.4、4.8）。下限覆盖 TIM 与 20 世纪 90 年代辐射计之间 4.6 W m⁻² 的偏差，"
                   "查明为杂散光（Kopp 与 Lean 2011）。"},
            {"en": "sin_b0: B₀ from the low-precision formula of Meeus (ch. 29) with the solar equator inclined 7.25° to the "
                   "ecliptic; an input of the exploration only (H), not of any ledger entry.",
             "zh": "sin_b0：B₀ 用 Meeus（第 29 章）的低精度公式，太阳赤道与黄道成 7.25°；只是探索的输入（H），不是任何账本条目的输入。"},
        ],
        "columns": [
            ("date", "date", "—", {"en": "UTC date of the daily average.", "zh": "日平均的 UTC 日期。"}),
            ("jd", "float", "d", {"en": "Julian date of the day's middle, as in the file.", "zh": "该日中点的儒略日，与文件一致。"}),
            ("instrument", "string", "—", {"en": "SORCE or TSIS-1.", "zh": "SORCE 或 TSIS-1。"}),
            ("tsi_1au_wm2", "float", "W m⁻²", {"en": "Irradiance at 1 au. Observation (processed by the team).", "zh": "1 au 处的辐照度。观测（仪器组处理过）。"}),
            ("u_1au_wm2", "float", "W m⁻²", {"en": "Its uncertainty, taken as 1σ. Observation.", "zh": "它的误差，按 1σ。观测。"}),
            ("tsi_true_earth_wm2", "float", "W m⁻²", {"en": "Irradiance at the Earth's actual distance. Observation, for comparison only.", "zh": "地球实际距离处的辐照度。观测，只作对照。"}),
            ("lo_wm2", "float", "W m⁻²", {"en": "tsi − 5σ − 5.0. Ours.", "zh": "tsi − 5σ − 5.0。我们的。"}),
            ("hi_wm2", "float", "W m⁻²", {"en": "tsi + 5σ + 5.0. Ours.", "zh": "tsi + 5σ + 5.0。我们的。"}),
            ("sin_b0", "float", "—", {"en": "Sine of the Earth's heliographic latitude B₀. Ours (Meeus formula).", "zh": "地球日面纬度 B₀ 的正弦。我们的（Meeus 公式）。"}),
            ("provisional", "bool", "—", {"en": "True for a TSIS-1 day flagged provisional (kept out of the primary interval).", "zh": "TSIS-1 标为暂定的日子为真（不进入主区间）。"}),
        ],
        "questions": [
            {"en": "On which day is lo_wm2 lowest, and what happened on the Sun that week?",
             "zh": "哪一天的 lo_wm2 最低？那一周太阳上发生了什么？"},
            {"en": "On the days both instruments measured, how large is the mean difference SORCE − TSIS-1, and is it larger than their uncertainties?",
             "zh": "在两台仪器都测量的日子里，SORCE − TSIS-1 的平均差有多大？它比它们的误差大吗？"},
            {"en": "Regress the irradiance, after removing an 81-day running median, on sin_b0. Does the Sun look brighter from its north or its south?",
             "zh": "扣除 81 天滑动中位数之后，把辐照度对 sin_b0 回归。从太阳的北边看还是南边看它更亮？"},
        ],
        "build": build_daily,
    },
    {
        "name": "sun_quantities",
        "title": {"en": "Every interval the study computed for the Sun, with its ledger entry and status",
                  "zh": "研究为太阳算出的每个区间，及其账本条目与地位"},
        "summary": {
            "en": "One row per quantity: its symbol, the ledger entry that states it, whether it is certain or beyond the "
                  "inference frontier, its lower and upper ends (one may be empty for a one-sided bound), its unit, and how "
                  "it is computed from the others. Z12's distance, GM and mass are repeated for convenience.",
            "zh": "每个量一行：符号、陈述它的账本条目、它是确定的还是在推理边界之外、它的下端与上端（单边界限只有一端）、单位，以及怎样由别的量算出。"
                  "为方便起见，重复列出 Z12 的距离、GM 与质量。",
        },
        "used_in": {"en": "sections 5–11", "zh": "第 5–11 节"},
        "sources": ["sorce_tim", "tsis_tim", "radius_cited"],
        "preprocessing": [
            {"en": "Copied from results/sun.json (run.py); the ends are the unrounded values the ledger statements round "
                   "outward. Status follows the ledger: certain entries use only O, L, M and certain DER inputs; frontier "
                   "entries need an E or H input.",
             "zh": "抄自 results/sun.json（run.py）；两端是账本陈述向外取整之前的值。地位按账本：确定条目只用 O、L、M 与确定的 DER 输入；"
                   "边界条目需要 E 或 H 输入。"},
        ],
        "columns": [
            ("symbol", "string", "—", {"en": "Symbol used in the article.", "zh": "文章中用的符号。"}),
            ("quantity", "string", "—", {"en": "Name of the quantity.", "zh": "量的名称。"}),
            ("entry", "string", "—", {"en": "Ledger entry id.", "zh": "账本条目编号。"}),
            ("status", "string", "—", {"en": "certain or frontier.", "zh": "certain（确定）或 frontier（边界之外）。"}),
            ("lo", "float", "unit", {"en": "Lower end (empty for an upper bound).", "zh": "下端（上界时为空）。"}),
            ("hi", "float", "unit", {"en": "Upper end (empty for a lower bound).", "zh": "上端（下界时为空）。"}),
            ("unit", "string", "—", {"en": "Unit of lo and hi.", "zh": "lo 与 hi 的单位。"}),
            ("how", "string", "—", {"en": "How it is computed, in English.", "zh": "怎样算出（英文）。"}),
            ("how_zh", "string", "—", {"en": "The same in Chinese.", "zh": "同上（中文）。"}),
        ],
        "questions": [
            {"en": "Which rows need no distance at all? Why can the disc's brightness be bounded before the Sun's size is known?",
             "zh": "哪些行完全不需要距离？为什么在知道太阳大小之前就能界定日面的亮度？"},
            {"en": "From the R row and the GM row, compute the escape speed at the surface, √(2GM/R).",
             "zh": "由 R 行与 GM 行算出表面的逃逸速度 √(2GM/R)。"},
        ],
        "build": build_quantities,
    },
    {
        "name": "energy_sources",
        "title": {"en": "The energy account: what each candidate source yields per kilogram and how long it could last",
                  "zh": "能量账：每个候选能源每千克给出多少、能维持多久"},
        "summary": {
            "en": "One row per candidate source of the Sun's power (the elimination cells of README 2.2): the energy it "
                  "releases per kilogram of the Sun, how long that would keep the Sun shining at L_lo with M_hi, its share "
                  "of what the Sun has needed since the oldest meteorite solids formed (z14.specific_energy), and whether "
                  "elimination v1 excludes it, with the reason when it does not.",
            "zh": "太阳功率的每个候选来源一行（README 2.2 的排除格）：每千克太阳质量释放的能量、以 L_lo 与 M_hi 计能让太阳发光多久、"
                  "占自最老的陨石固体形成以来太阳所需能量（z14.specific_energy）的比例，以及排除法 v1 是否排除了它，没排除时写明原因。",
        },
        "used_in": {"en": "sections 9–12 (Figure 4)", "zh": "第 9–12 节（图 4）"},
        "sources": ["sorce_tim", "tsis_tim", "radius_cited"],
        "preprocessing": [
            {"en": "per_kg_j from results/sun.json: K06's chemical ceiling 10⁹ J/kg and H₂'s 2.14 × 10⁸ J/kg; contraction "
                   "0.75 GM_hi/R_lo (polytrope n = 3, half of the released energy radiated); infall GM_hi/R_lo; fusion "
                   "0.71186 % of c². lifetime_yr = per_kg_j × M_hi / L_lo; share_of_needed = per_kg_j / e with "
                   "e = L_lo × T_solid / M_hi = 2.02 × 10¹³ J/kg. M uses the laboratory G (E), so lifetime_yr and "
                   "share_of_needed are frontier numbers; the status column is the ledger's.",
             "zh": "per_kg_j 取自 results/sun.json：K06 的化学上限 10⁹ J/kg 与 H₂ 的 2.14 × 10⁸ J/kg；收缩 0.75 GM_hi/R_lo"
                   "（多方指数 n = 3，释放能量的一半辐射出去）；下落 GM_hi/R_lo；聚变为 c² 的 0.71186 %。lifetime_yr = per_kg_j × M_hi / L_lo；"
                   "share_of_needed = per_kg_j / e，e = L_lo × T_solid / M_hi = 2.02 × 10¹³ J/kg。M 用了实验室的 G（E），所以 lifetime_yr 与 "
                   "share_of_needed 是边界之外的数；status 一列取自账本。"},
        ],
        "columns": [
            ("cell", "string", "—", {"en": "Elimination cell: C1 chemical, C2 gravitational and stored heat, C3 from outside, C4 nuclear (the target).", "zh": "排除格：C1 化学、C2 引力与储存的热、C3 来自外部、C4 核（目标）。"}),
            ("mechanism", "string", "—", {"en": "The mechanism, in English.", "zh": "机制（英文）。"}),
            ("mechanism_zh", "string", "—", {"en": "The same in Chinese.", "zh": "同上（中文）。"}),
            ("per_kg_j", "float", "J kg⁻¹", {"en": "Energy released per kilogram. Ours from cited constants.", "zh": "每千克释放的能量。我们由引用的常数算出。"}),
            ("basis", "string", "—", {"en": "Where the per-kilogram number comes from.", "zh": "每千克的数从哪里来（英文）。"}),
            ("basis_zh", "string", "—", {"en": "The same in Chinese.", "zh": "同上（中文）。"}),
            ("lifetime_yr", "float", "yr", {"en": "per_kg_j × M_hi / L_lo; empty for infall, whose kilograms are brought in. Ours (frontier: uses the laboratory G).", "zh": "per_kg_j × M_hi / L_lo；下落的千克是外来的，这一格为空。我们的（边界之外：用了实验室的 G）。"}),
            ("share_of_needed", "float", "—", {"en": "per_kg_j / e. Ours (frontier).", "zh": "per_kg_j / e。我们的（边界之外）。"}),
            ("status", "string", "—", {"en": "excluded, not excluded or target, from elimination v1.", "zh": "排除法 v1 的结果：excluded（已排除）、not excluded（未排除）或 target（目标）。"}),
            ("why_not_excluded", "string", "—", {"en": "What a certain exclusion would still need (from the ledger).", "zh": "确定地排除还缺什么（取自账本，英文）。"}),
        ],
        "questions": [
            {"en": "Which rows reach share_of_needed ≥ 1? What does that say, and why is it still not a certain conclusion?",
             "zh": "哪些行的 share_of_needed ≥ 1？这说明什么？为什么它仍然不是确定的结论？"},
            {"en": "Infall yields more per kilogram than contraction. How much mass per year would it need, and compare it with the Earth's mass.",
             "zh": "下落每千克给出的比收缩多。它每年需要多少质量？与地球的质量比较。"},
        ],
        "build": build_energy,
    },
]


# ------------------------------------------------------------------------------------------------ the data in the article
def _s(en, zh):
    return {"en": en, "zh": zh}


USES = [
    {"id": "tsi",
     "tables": {"tsi_daily": ["date", "instrument", "tsi_1au_wm2", "u_1au_wm2", "lo_wm2", "hi_wm2", "provisional"]},
     "reproduce": [
         _s("Take the smallest `lo_wm2` over all rows with `provisional` false: 1349.40 W m⁻², on 2003-10-29 (SORCE, "
            "`tsi_1au_wm2` 1357.268, `u_1au_wm2` 0.479: (1357.268 − 5 × 0.479 − 5.0)(1 − 3.5 × 10⁻⁴)). Round down: 1349.3.",
            "在 `provisional` 为假的所有行中取最小的 `lo_wm2`：1349.40 W m⁻²，2003-10-29（SORCE，`tsi_1au_wm2` 1357.268，"
            "`u_1au_wm2` 0.479：(1357.268 − 5 × 0.479 − 5.0)(1 − 3.5 × 10⁻⁴)）。向下取整：1349.3。"),
         _s("Take the largest `hi_wm2`: 1370.90 W m⁻², on 2015-02-06; round up: 1371.0. That is z14.tsi over 8036 days.",
            "取最大的 `hi_wm2`：1370.90 W m⁻²，2015-02-06；向上取整：1371.0。这就是 8036 天上的 z14.tsi。")],
     "explore": [
         _s("Use one `instrument` at a time (variant V2). Does either alone widen the interval?",
            "每次只用一台 `instrument`（变体 V2）。单用哪一台会使区间变宽吗？"),
         _s("Drop the floor and the reduction check. How much of the interval is the floor and how much is the Sun's variation?",
            "去掉下限（`lo_wm2` + 5.0）。区间里有多少是下限、多少是太阳自己的变化？"),
         _s("Plot `tsi_1au_wm2` by `date` (Figure 1): find the two solar minima and the drop of October 2003.",
            "按 `date` 画出 `tsi_1au_wm2`（图 1）：找出两个太阳活动极小期和 2003 年 10 月的下降。")]},
    {"id": "brightness",
     "tables": {"sun_quantities": ["symbol", "entry", "status", "lo", "hi", "unit"]},
     "reproduce": [
         _s("With F_lo = 1349.40 W m⁻² (row `F`) and α_hi = 960.44″ (row `α`): sin α_hi = 4.6563 × 10⁻³, and the mean "
            "intensity F_lo / (π sin²α_hi) = 1.981 × 10⁷ W m⁻² sr⁻¹ (row `I_mean`).",
            "取 F_lo = 1349.40 W m⁻²（`F` 行）与 α_hi = 960.44″（`α` 行）：sin α_hi = 4.6563 × 10⁻³，平均强度 "
            "F_lo / (π sin²α_hi) = 1.981 × 10⁷ W m⁻² sr⁻¹（`I_mean` 行）。"),
         _s("σ (933.473 K)⁴ / π = 1.370 × 10⁴ W m⁻² sr⁻¹ (row `I_lab`); the ratio is 1445 (1434 from the rounded numbers).",
            "σ (933.473 K)⁴ / π = 1.370 × 10⁴ W m⁻² sr⁻¹（`I_lab` 行）；比值为 1445（按取整后的数为 1434）。")],
     "explore": [
         _s("How hot would the laboratory's tested domain have to reach before `I_lab` passes `I_mean`? That temperature is "
            "the `T_b` row's lower end, 5755 K.",
            "实验室的检验范围要高到多少，`I_lab` 才会超过 `I_mean`？这个温度就是 `T_b` 行的下端 5755 K。"),
         _s("Use the copper point, 1357.77 K, or the tungsten carbide–carbon point, 3021 K (both assigned by radiometry "
            "with Planck's law), as T_lab instead. Does the conclusion change?",
            "改用铜点 1357.77 K 或碳化钨–碳点 3021 K（两者的温度都由辐射测温用普朗克定律指定）作为 T_lab。结论会变吗？")]},
    {"id": "size-power",
     "tables": {"sun_quantities": ["symbol", "lo", "hi", "unit", "how"]},
     "reproduce": [
         _s("R_lo = a_lo sin α_lo = 1.33463 × 10¹¹ m × sin 958.41″ = 6.2014 × 10⁸ m; R_hi = a_hi sin α_hi = 7.1223 × 10⁸ m "
            "(row `R`).",
            "R_lo = a_lo sin α_lo = 1.33463 × 10¹¹ m × sin 958.41″ = 6.2014 × 10⁸ m；R_hi = a_hi sin α_hi = 7.1223 × 10⁸ m（`R` 行）。"),
         _s("L_iso = 4π a² F: 4π (1.33463 × 10¹¹)² × 1349.40 = 3.0205 × 10²⁶ W and 4π (1.52959 × 10¹¹)² × 1370.90 = "
            "4.0305 × 10²⁶ W (row `L_iso`).",
            "L_iso = 4π a² F：4π (1.33463 × 10¹¹)² × 1349.40 = 3.0205 × 10²⁶ W，4π (1.52959 × 10¹¹)² × 1370.90 = 4.0305 × 10²⁶ W"
            "（`L_iso` 行）。")],
     "explore": [
         _s("Most of the width of `R` and `L_iso` comes from Z12's distance. Replace `a` by the IAU's 1.495978707 × 10¹¹ m "
            "(an input this series has not earned): how narrow do they become?",
            "`R` 与 `L_iso` 的宽度大多来自 Z12 的距离。把 `a` 换成 IAU 的 1.495978707 × 10¹¹ m（本系列尚未挣得的输入）：它们会变窄多少？"),
         _s("Divide `L_iso` by 4π R² to get the power per square metre of the surface. Compare with σ T⁴ at the `T_b` row.",
            "用 `L_iso` 除以 4π R² 得到表面每平方米的功率。与 `T_b` 行处的 σ T⁴ 比较。")]},
    {"id": "energy",
     "tables": {"energy_sources": ["cell", "mechanism", "per_kg_j", "lifetime_yr", "share_of_needed", "status",
                                   "why_not_excluded"],
                "sun_quantities": ["symbol", "lo", "hi"]},
     "reproduce": [
         _s("Chemistry: 10⁹ J/kg × 2.12569 × 10³⁰ kg / 3.0205 × 10²⁶ W = 7.038 × 10¹² s = 223 010 years; stated as at most "
            "224 000 years (row `t_chem`, first row of `energy_sources`).",
            "化学：10⁹ J/kg × 2.12569 × 10³⁰ kg / 3.0205 × 10²⁶ W = 7.038 × 10¹² s = 223 010 年；陈述为至多 224 000 年"
            "（`t_chem` 行，`energy_sources` 第一行）。"),
         _s("Infall: L_lo R_lo / GM_hi = 3.0205 × 10²⁶ × 6.2014 × 10⁸ / 1.418589 × 10²⁰ = 1.32 × 10¹⁵ kg s⁻¹ (row `ṁ`), for "
            "matter falling from rest and stopping at the visible surface.",
            "下落：L_lo R_lo / GM_hi = 3.0205 × 10²⁶ × 6.2014 × 10⁸ / 1.418589 × 10²⁰ = 1.32 × 10¹⁵ kg s⁻¹（`ṁ` 行），"
            "对从静止落下、停在可见表面的物质。"),
         _s("Needed per kilogram since the oldest solids: L_lo × 4519.1 Myr / M_hi = 2.02 × 10¹³ J/kg (row `e`); only "
            "fusion's `share_of_needed` exceeds 1.",
            "自最老的固体以来每千克所需：L_lo × 4519.1 Myr / M_hi = 2.02 × 10¹³ J/kg（`e` 行）；只有聚变的 `share_of_needed` 超过 1。")],
     "explore": [
         _s("Read `why_not_excluded` for C1. Which single certain measurement would exclude chemistry?",
            "读 C1 的 `why_not_excluded`。哪一个确定的测量能排除化学能？"),
         _s("Change the polytrope index from 3 to 1.5 (`--set polytrope_n=1.5`): how does contraction's lifetime change?",
            "把多方指数从 3 改成 1.5（`--set polytrope_n=1.5`）：收缩能维持的时间怎样变？")]},
    {"id": "isotropy",
     "tables": {"tsi_daily": ["jd", "instrument", "tsi_1au_wm2", "sin_b0"]},
     "reproduce": [
         _s("For each `instrument`, subtract from `tsi_1au_wm2` its running median over ±40 days, then fit a + b₁ `sin_b0` + "
            "b₂ `sin_b0`²: SORCE b₁ = −0.12 ± 0.09, TSIS-1 b₁ = 0.01 ± 0.14 W m⁻² (σ inflated by √5 for the day-to-day "
            "correlation).",
            "对每台 `instrument`，从 `tsi_1au_wm2` 中减去 ±40 天的滑动中位数，再拟合 a + b₁ `sin_b0` + b₂ `sin_b0`²：SORCE "
            "b₁ = −0.12 ± 0.09，TSIS-1 b₁ = 0.01 ± 0.14 W m⁻²（σ 按逐日相关乘以 √5）。"),
         _s("At 5σ the north–south difference over B₀ = ±7.25° is at most 0.14 (SORCE) and 0.18 (TSIS-1) W m⁻², about "
            "10⁻⁴ of the irradiance.",
            "在 5σ 下，B₀ = ±7.25° 范围内的南北差至多 0.14（SORCE）与 0.18（TSIS-1）W m⁻²，约为辐照度的 10⁻⁴。")],
     "explore": [
         _s("Use a 27-day window instead of 81 days. Does the solar rotation leak into b₁?",
            "用 27 天的窗口代替 81 天。太阳自转会漏进 b₁ 吗？"),
         _s("Why can this test say nothing about the directions far from the ecliptic, and what would?",
            "为什么这个检验对远离黄道的方向什么也说不了？什么能说？")]},
]
