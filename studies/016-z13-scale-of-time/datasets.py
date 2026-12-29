"""Open dataset of Z13 (design/033): the tables this study computed, for Hugging Face and the Wiki.

Every table is built only from ``results/*.json`` written by ``run.py``; nothing is edited by hand.
Text fields are bilingual ({"en", "zh"}); see ``astrolab/datasets.py`` for the contract.
"""
from __future__ import annotations

import json
import math
from functools import lru_cache
from pathlib import Path

import pandas as pd

REPO = "astrolab-z13-scale-of-time"
WIKI = "Study-016-z13-scale-of-time"
TAGS = ["geochronology", "radiometric-dating", "uranium-lead", "zircon", "meteorite", "isochron"]

TITLE = {
    "en": "Z13 · The scale of time: two uranium clocks in Jack Hills zircons and the lead line of meteorite Erg Chech 002",
    "zh": "Z13 · 时间的刻度：杰克山锆石中的两只铀钟与 Erg Chech 002 陨石的铅直线",
}
SUMMARY = {
    "en": "The astrolab zero-assumption study Z13 reads time from radioactive decay, assuming no age, no model of the "
          "Earth or the Solar System, and not that decay rates stayed constant. From the published isotope ratios it "
          "recomputes every clock reading: the two uranium–lead clocks and the lead–lead clock of 36 acid-cleaned "
          "zircon fragments from the Jack Hills (Keller et al. 2019), and the straight line through the lead of 22 "
          "acid-cleaned residues of the meteorite Erg Chech 002 (Krestianinov et al. 2023), whose intercept bounds "
          "when its uranium made that lead with no assumption about the rock's history. This dataset publishes the "
          "ratios with every reading and bound the study computed, and the six line fits of the analysis variants, so "
          "you can redo the concordance test, the line and the bounds yourself.",
    "zh": "astrolab 零预设系列研究 Z13 由放射性衰变读出时间，不假定任何年龄、任何地球或太阳系模型，也不假定衰变率一直恒定。"
          "它由已发表的同位素比重算每一个时钟读数：杰克山 36 份经酸清洗的锆石碎片（Keller 等 2019）的两只铀–铅钟与铅–铅钟，"
          "以及陨石 Erg Chech 002 的 22 份经酸清洗的残留物（Krestianinov 等 2023）中铅的直线；这条直线的截距不需要任何关于"
          "这块岩石历史的假设，就能界定其中的铀在多久以前产生了这些铅。本数据集公开这些比值、研究算出的每个读数与下限，"
          "以及各分析变体的六个直线拟合，你可以自己重做谐和性检验、直线与下限。",
}

SOURCES = {
    "keller2019": {
        "name": {"en": "Keller et al. 2019, Geochronology 1, 85: CA-ID-TIMS table 'Jack Hills TIMS ReportTable.csv' (GitHub brenhinkeller/JackHillsTIMS-TEA)",
                 "zh": "Keller 等 2019，Geochronology 1, 85：CA-ID-TIMS 表“Jack Hills TIMS ReportTable.csv”（GitHub brenhinkeller/JackHillsTIMS-TEA）"},
        "url": "https://github.com/brenhinkeller/JackHillsTIMS-TEA/tree/61a38039f17896cb84bee54b368526f2a8e37cca",
        "terms": {"en": "MIT licence (the repository's LICENSE file): use, copy, modify and redistribute with the copyright and licence notice.",
                  "zh": "MIT 许可（仓库的 LICENSE 文件）：可使用、复制、修改与再分发，须保留版权与许可声明。"},
        "terms_url": "https://github.com/brenhinkeller/JackHillsTIMS-TEA/blob/61a38039f17896cb84bee54b368526f2a8e37cca/LICENSE",
        "checked": "2026-12-29",
        "ack": {"en": "Keller, C. B., Boehnke, P., Schoene, B., Harrison, T. M. 2019, Stepwise chemical abrasion–isotope dilution–thermal ionization mass spectrometry with trace element analysis of microfractured Hadean zircon, Geochronology 1, 85–97 (doi:10.5194/gchron-1-85-2019); data in GitHub brenhinkeller/JackHillsTIMS-TEA (MIT licence, copyright the authors).",
                "zh": "Keller、Boehnke、Schoene 与 Harrison 2019，Geochronology 1, 85–97（doi:10.5194/gchron-1-85-2019）；数据在 GitHub brenhinkeller/JackHillsTIMS-TEA（MIT 许可，版权归作者）。"},
    },
    "krestianinov2023": {
        "name": {"en": "Krestianinov et al. 2023, Nat. Commun. 14, 4940: Supplementary Data, sheet 'U-Pb data table' (Erg Chech 002)",
                 "zh": "Krestianinov 等 2023，Nat. Commun. 14, 4940：补充数据“U-Pb data table”表（Erg Chech 002）"},
        "url": "https://doi.org/10.1038/s41467-023-40026-6",
        "terms": {"en": "Creative Commons Attribution 4.0 International (CC BY 4.0), as stated in the article.",
                  "zh": "知识共享署名 4.0 国际许可（CC BY 4.0），如论文所述。"},
        "terms_url": "https://creativecommons.org/licenses/by/4.0/",
        "checked": "2026-12-29",
        "ack": {"en": "Krestianinov, E., Amelin, Y., Yin, Q.-Z., et al. 2023, Igneous meteorites suggest aluminium-26 heterogeneity in the early Solar Nebula, Nature Communications 14, 4940 (doi:10.1038/s41467-023-40026-6), CC BY 4.0; obtained from the PMC open-access subset.",
                "zh": "Krestianinov、Amelin、Yin 等 2023，Nature Communications 14, 4940（doi:10.1038/s41467-023-40026-6），CC BY 4.0；取自 PMC 开放获取子集。"},
    },
}

CITATION = """@misc{astrolab_z13_2026,
  author       = {{astrolab (sudoghut)}},
  title        = {Zero-assumption Z13: The scale of time},
  year         = {2026},
  howpublished = {astrolab study 016-z13-scale-of-time},
  url          = {https://github.com/sudoghut/astrolab/tree/main/studies/016-z13-scale-of-time}
}"""

VARIANT_CHANGE = {
    "primary": ("residues only, all three sessions, U = 137.8288 (pre-registered)", "只用残留物，三个时段，U = 137.8288（预注册）"),
    "V1": ("residues plus the final leachates (W2b)", "残留物加最终淋滤液（W2b）"),
    "V2_A167": ("residues of session A167 only", "只用 A167 时段的残留物"),
    "V2_A170": ("residues of session A170 only", "只用 A170 时段的残留物"),
    "V2_UCD": ("residues of the UCD session only", "只用 UCD 时段的残留物"),
    "V3": ("U = 137.786 ± 0.013 (2σ), the Solar System average of Connelly et al. 2012, instead of the rock's own", "U 取 Connelly 等 2012 的太阳系平均值 137.786 ± 0.013（2σ），而不是这块岩石自己的"),
}


@lru_cache(maxsize=None)
def _load(results: str, name: str) -> dict:
    return json.loads((Path(results) / f"{name}.json").read_text(encoding="utf-8"))


def build_zircon(results: Path) -> pd.DataFrame:
    z = _load(str(results), "zircon")
    best = z["primary"]["best"]
    rows = []
    for r in z["primary"]["rows"]:
        rows.append({
            "grain_set": r["set"], "fraction": r["label"],
            "pb206_u238": r["pb206_u238"], "pb206_u238_err_pct_2s": r["pb206_u238_pct2"],
            "pb207_u235": r["pb207_u235"], "pb207_u235_err_pct_2s": r["pb207_u235_pct2"],
            "rho": r["rho"], "pb207_pb206": r["r76"], "pb207_pb206_err_pct_2s": r["r76_pct2"],
            "pb206_pb204": r["pb206_pb204"],
            "t238_myr": round(r["t238"], 3), "t235_myr": round(r["t235"], 3), "t76_myr": round(r["t76"], 3),
            "delta_myr": round(r["delta"], 3), "sigma_delta_myr": round(r["sigma_delta"], 3),
            "z_delta": round(r["z_delta"], 3), "concordant": bool(r["concordant"]),
            "t76_lower_myr": round(r["t76_lower"], 2), "free_lower_myr": round(r["free_lower"], 2),
            "author_t238_myr": r["author"]["t238"], "author_t235_myr": r["author"]["t235"], "author_t76_myr": r["author"]["t76"],
            "is_best": (r["set"], r["label"]) == (best["set"], best["label"]),
        })
    return pd.DataFrame(rows)


def build_fractions(results: Path) -> pd.DataFrame:
    e = _load(str(results), "ec002")
    p = e["primary"]
    a, b = p["a"], p["b"]
    rows = []
    for q in e["fractions"]:
        sx, sy = q["x"] * q["sx_pct2"] / 200, q["y"] * q["sy_pct2"] / 200
        res = q["y"] - (a + b * q["x"])
        s = math.sqrt(sy ** 2 + (b * sx) ** 2 - 2 * b * q["rho"] * sx * sy)
        rows.append({
            "fraction": q["label"], "session": q["session"], "phase": q["phase"],
            "pb204_pb206": q["x"], "pb204_pb206_err_pct_2s": q["sx_pct2"],
            "pb207_pb206": q["y"], "pb207_pb206_err_pct_2s": q["sy_pct2"], "rho": q["rho"],
            "residue": bool(q["residue"]), "final_leachate": bool(q["final_leachate"]),
            "in_primary_fit": bool(q["residue"]), "in_v1_fit": bool(q["residue"] or q["final_leachate"]),
            "line_residual": res, "line_pull": res / s,
        })
    return pd.DataFrame(rows)


def build_fits(results: Path) -> pd.DataFrame:
    e = _load(str(results), "ec002")
    fits = {"primary": e["primary"], **e["variants"]}
    rows = []
    for name, f in fits.items():
        en, zh = VARIANT_CHANGE[name]
        rows.append({
            "fit": name, "change": en, "change_zh": zh, "n": f["n"], "intercept": f["a"],
            "intercept_sigma_york": f["sa_york"], "intercept_sigma": f["sa"], "slope": f["b"], "mswd": f["mswd"],
            "gate": f["gate"], "passes_gate": bool(f["gate_pass"]), "intercept_lo": f["r_lo"], "intercept_hi": f["r_hi"],
            "u238_u235": f["u"], "u238_u235_sigma": f["su"], "age_nominal_myr": round(f["age_nominal"], 3),
            "solid_lower_myr": round(f["solid_lower"], 2), "free_lower_myr": round(f["free_lower"], 2),
        })
    return pd.DataFrame(rows)


_KELLER_READ_EN = ("Read 'Jack Hills TIMS ReportTable.csv' at commit 61a38039 of brenhinkeller/JackHillsTIMS-TEA: a row "
                   "with an empty second column names the grain set (RSES58, RSES59, RSES60, RSES100); each other row is "
                   "one fraction, with columns 19 (²⁰⁶Pb/²⁰⁴Pb), 20–21 (²⁰⁶Pb*/²³⁸U and its 2σ %), 22–23 (²⁰⁷Pb*/²³⁵U), "
                   "24–25 (²⁰⁷Pb*/²⁰⁶Pb*) and 32 (the correlation ρ of the two U–Pb ratios); columns 1, 5 and 9 are the "
                   "authors' own dates, kept only to check our reading (largest difference 0.013 Myr).")
_KELLER_READ_ZH = ("读取 brenhinkeller/JackHillsTIMS-TEA 在提交 61a38039 时的“Jack Hills TIMS ReportTable.csv”：第二列为空的行给出颗粒组"
                   "（RSES58、RSES59、RSES60、RSES100）；其余每行是一份组分，第 19 列（²⁰⁶Pb/²⁰⁴Pb）、20–21 列（²⁰⁶Pb*/²³⁸U 及其 2σ 百分误差）、"
                   "22–23 列（²⁰⁷Pb*/²³⁵U）、24–25 列（²⁰⁷Pb*/²⁰⁶Pb*）与第 32 列（两个 U–Pb 比的相关系数 ρ）；第 1、5、9 列是作者自己的日期，"
                   "只用来核对我们的读取（最大差 0.013 Myr）。")
_KELLER_KEEP_EN = ("Keep the residues: fractions whose label has no leachate suffix (L1, L2, L3), 36 of them. A residue is "
                   "what remains of a fragment after the acid has removed the damaged parts that lose lead.")
_KELLER_KEEP_ZH = "保留残留物：标签没有淋滤液后缀（L1、L2、L3）的组分，共 36 份。残留物是酸去掉会丢铅的受损部分之后，碎片剩下的部分。"
_CLOCK_EN = ("Clocks (README 4.2): t₂₃₈ = ln(1 + ²⁰⁶Pb*/²³⁸U)/λ238, t₂₃₅ = ln(1 + ²⁰⁷Pb*/²³⁵U)/λ235, and t₇₆ solves "
             "²⁰⁷Pb*/²⁰⁶Pb* = (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1)) with U = 137.818, by bisection; λ = ln 2 / half-life, "
             "half-lives 4468.3 ± 2.4 and 703.81 ± 0.48 Myr (Jaffey et al. 1971). Concordant: |t₂₃₅ − t₂₃₈| ≤ 5 σ_Δ, "
             "σ_Δ from the two ratios' errors with ρ and both decay constants' 1σ.")
_CLOCK_ZH = ("时钟（README 4.2）：t₂₃₈ = ln(1 + ²⁰⁶Pb*/²³⁸U)/λ238，t₂₃₅ = ln(1 + ²⁰⁷Pb*/²³⁵U)/λ235，t₇₆ 用二分法解 "
             "²⁰⁷Pb*/²⁰⁶Pb* = (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1))，U = 137.818；λ = ln 2 / 半衰期，半衰期 4468.3 ± 2.4 与 "
             "703.81 ± 0.48 Myr（Jaffey 等 1971）。谐和：|t₂₃₅ − t₂₃₈| ≤ 5 σ_Δ，σ_Δ 由两个比值的误差（含 ρ）与两个衰变常数的 1σ 得到。")
_LOWER_EN = ("Lower ends (README 4.5): the ratio at −5σ, U at its −5σ end, the ratio lowered by the floor 0.69 %, and the "
             "worst of the four corners of the two half-lives at ±5σ. free_lower is the bound s* that needs no closure "
             "(section 8 of the article) for the same ratio.")
_LOWER_ZH = ("下端（README 4.5）：比值取 −5σ，U 取它的 −5σ 端，比值再按 0.69 % 的下限降低，两个半衰期取 ±5σ 四个角中最坏的一个。"
             "free_lower 是对同一比值不需要封闭性的界限 s*（文章第 8 节）。")
_EC_READ_EN = ("Read the sheet 'U-Pb data table' of the Supplementary Data xlsx (PMC open-access copy of PMC10465487) from "
               "row 4: a row with no ratio names the session (A167, A170, UCD); each other row is one fraction with "
               "columns 6–7 (²⁰⁴Pb/²⁰⁶Pb and 2σ %), 8–9 (²⁰⁷Pb/²⁰⁶Pb and 2σ %) and 10 (ρ). The table's age and U–Pb "
               "columns are not used. 55 fractions.")
_EC_READ_ZH = ("从第 4 行读取补充数据 xlsx（PMC10465487 的 PMC 开放获取副本）中的“U-Pb data table”表：没有比值的行给出测量时段"
               "（A167、A170、UCD）；其余每行是一份组分，第 6–7 列（²⁰⁴Pb/²⁰⁶Pb 及 2σ 百分误差）、8–9 列（²⁰⁷Pb/²⁰⁶Pb 及 2σ 百分误差）"
               "与第 10 列（ρ）。表中的年龄与 U–Pb 列不用。共 55 份。")
_YORK_EN = ("York (2004) straight line with correlated errors through the selected fractions; when MSWD > 1 the "
            "intercept's σ is multiplied by √MSWD; the gate is MSWD ≤ 1 + 4 √(2/ν), ν = n − 2. The intercept at "
            "²⁰⁴Pb/²⁰⁶Pb = 0 is the ²⁰⁷Pb/²⁰⁶Pb of lead with no ²⁰⁴Pb.")
_YORK_ZH = ("用 York（2004）含相关误差的直线拟合所选组分；MSWD > 1 时截距的 σ 乘以 √MSWD；门槛为 MSWD ≤ 1 + 4 √(2/ν)，ν = n − 2。"
            "²⁰⁴Pb/²⁰⁶Pb = 0 处的截距是不含 ²⁰⁴Pb 的铅的 ²⁰⁷Pb/²⁰⁶Pb。")

TABLES = [
    {
        "name": "jack_hills_zircon_clocks",
        "title": {"en": "Two uranium clocks and the lead clock of 36 Jack Hills zircon residues",
                  "zh": "36 份杰克山锆石残留物的两只铀钟与铅钟"},
        "summary": {
            "en": "One row per acid-cleaned zircon residue measured by Keller et al. (2019): its measured ratios with "
                  "their errors and correlation, and every reading the study computed from them: the two uranium clocks "
                  "t₂₃₈ and t₂₃₅, their difference and its σ, whether they agree within 5σ, the lead clock t₇₆ and its "
                  "lower end, and the authors' own dates for comparison. The oldest concordant residue, RSES58 z6.10d, "
                  "gives T_zircon = 4103.5 Myr. Figure 1 of the article.",
            "zh": "Keller 等（2019）测量的每份经酸清洗的锆石残留物一行：测得的比值及其误差与相关系数，以及研究由它们算出的每个读数："
                  "两只铀钟 t₂₃₈ 与 t₂₃₅、它们的差及其 σ、两者是否在 5σ 内一致、铅钟 t₇₆ 及其下端，以及作者自己的日期供对照。"
                  "最老的谐和残留物 RSES58 z6.10d 给出 T_zircon = 4103.5 Myr。文章图 1。",
        },
        "used_in": {"en": "sections 6 and 14 (Figure 1)", "zh": "第 6、14 节（图 1）"},
        "sources": ["keller2019"],
        "preprocessing": [
            {"en": _KELLER_READ_EN, "zh": _KELLER_READ_ZH},
            {"en": _KELLER_KEEP_EN, "zh": _KELLER_KEEP_ZH},
            {"en": _CLOCK_EN, "zh": _CLOCK_ZH},
            {"en": _LOWER_EN, "zh": _LOWER_ZH},
            {"en": "What is observation and what is ours: the ratios are the authors' measurements (ID-TIMS with the "
                   "EARTHTIME tracer, blank subtracted, U = 137.818 assumed for ²³⁵U); every age, difference and bound is "
                   "computed by the study.",
             "zh": "哪些是观测、哪些是我们的：比值是作者的测量（ID-TIMS，EARTHTIME 稀释剂，扣除本底，求 ²³⁵U 时假定 U = 137.818）；"
                   "每个年龄、差与下限都由本研究算出。"},
        ],
        "columns": [
            ("grain_set", "string", "—", {"en": "Grain set of the sample (RSES58, RSES59, RSES60, RSES100).", "zh": "样品的颗粒组（RSES58、RSES59、RSES60、RSES100）。"}),
            ("fraction", "string", "—", {"en": "Fraction label: grain, fragment and step (e.g. z6.10d).", "zh": "组分标签：颗粒、碎片与步骤（如 z6.10d）。"}),
            ("pb206_u238", "float", "—", {"en": "Radiogenic ²⁰⁶Pb*/²³⁸U. Observation.", "zh": "放射成因 ²⁰⁶Pb*/²³⁸U。观测。"}),
            ("pb206_u238_err_pct_2s", "float", "%", {"en": "Its 2σ error in percent. Observation.", "zh": "它的 2σ 百分误差。观测。"}),
            ("pb207_u235", "float", "—", {"en": "Radiogenic ²⁰⁷Pb*/²³⁵U. Observation.", "zh": "放射成因 ²⁰⁷Pb*/²³⁵U。观测。"}),
            ("pb207_u235_err_pct_2s", "float", "%", {"en": "Its 2σ error in percent. Observation.", "zh": "它的 2σ 百分误差。观测。"}),
            ("rho", "float", "—", {"en": "Correlation of the errors of the two U–Pb ratios. Observation.", "zh": "两个 U–Pb 比误差的相关系数。观测。"}),
            ("pb207_pb206", "float", "—", {"en": "Radiogenic ²⁰⁷Pb*/²⁰⁶Pb*. Observation.", "zh": "放射成因 ²⁰⁷Pb*/²⁰⁶Pb*。观测。"}),
            ("pb207_pb206_err_pct_2s", "float", "%", {"en": "Its 2σ error in percent. Observation.", "zh": "它的 2σ 百分误差。观测。"}),
            ("pb206_pb204", "float", "—", {"en": "Measured ²⁰⁶Pb/²⁰⁴Pb: how little common lead the fraction holds. Observation.", "zh": "测得的 ²⁰⁶Pb/²⁰⁴Pb：组分中普通铅有多少。观测。"}),
            ("t238_myr", "float", "Myr", {"en": "The ²⁰⁶Pb*/²³⁸U clock. Ours.", "zh": "²⁰⁶Pb*/²³⁸U 钟。我们的。"}),
            ("t235_myr", "float", "Myr", {"en": "The ²⁰⁷Pb*/²³⁵U clock. Ours.", "zh": "²⁰⁷Pb*/²³⁵U 钟。我们的。"}),
            ("t76_myr", "float", "Myr", {"en": "The ²⁰⁷Pb*/²⁰⁶Pb* clock with U = 137.818. Ours.", "zh": "U = 137.818 时的 ²⁰⁷Pb*/²⁰⁶Pb* 钟。我们的。"}),
            ("delta_myr", "float", "Myr", {"en": "t₂₃₅ − t₂₃₈. Ours.", "zh": "t₂₃₅ − t₂₃₈。我们的。"}),
            ("sigma_delta_myr", "float", "Myr", {"en": "1σ of that difference, decay constants included. Ours.", "zh": "该差的 1σ，含衰变常数。我们的。"}),
            ("z_delta", "float", "σ", {"en": "delta_myr / sigma_delta_myr. Ours.", "zh": "delta_myr / sigma_delta_myr。我们的。"}),
            ("concordant", "bool", "—", {"en": "True if |z_delta| ≤ 5. Ours.", "zh": "|z_delta| ≤ 5 时为真。我们的。"}),
            ("t76_lower_myr", "float", "Myr", {"en": "Lower end of t₇₆ (ratio and U at −5σ, floor, worst corner of the half-lives). Ours.", "zh": "t₇₆ 的下端（比值与 U 取 −5σ、下限、半衰期最坏的角）。我们的。"}),
            ("free_lower_myr", "float", "Myr", {"en": "Bound s* from the same ratio with no closure assumed. Ours.", "zh": "同一比值、不假定封闭时的界限 s*。我们的。"}),
            ("author_t238_myr", "float", "Myr", {"en": "The authors' ²⁰⁶Pb/²³⁸U date. Observation (theirs), for comparison only.", "zh": "作者的 ²⁰⁶Pb/²³⁸U 日期。作者的，只作对照。"}),
            ("author_t235_myr", "float", "Myr", {"en": "The authors' ²⁰⁷Pb/²³⁵U date, for comparison only.", "zh": "作者的 ²⁰⁷Pb/²³⁵U 日期，只作对照。"}),
            ("author_t76_myr", "float", "Myr", {"en": "The authors' ²⁰⁷Pb/²⁰⁶Pb date, for comparison only.", "zh": "作者的 ²⁰⁷Pb/²⁰⁶Pb 日期，只作对照。"}),
            ("is_best", "bool", "—", {"en": "True for the concordant residue with the largest t76_lower_myr (it sets T_zircon).", "zh": "t76_lower_myr 最大的谐和残留物为真（它决定 T_zircon）。"}),
        ],
        "questions": [
            {"en": "Plot delta_myr against t238_myr. Every residue sits above zero: what kind of disturbance pushes the ²³⁸U clock behind the ²³⁵U clock?",
             "zh": "把 delta_myr 对 t238_myr 作图。每份残留物都在零以上：什么样的扰动会使 ²³⁸U 钟落后于 ²³⁵U 钟？"},
            {"en": "Recompute t238_myr from pb206_u238 with λ238 = ln 2 / 4468.3 Myr, and compare with author_t238_myr.",
             "zh": "用 λ238 = ln 2 / 4468.3 Myr 由 pb206_u238 重算 t238_myr，并与 author_t238_myr 比较。"},
            {"en": "Drop the decay-constant terms from sigma_delta_myr. How many residues stay concordant?",
             "zh": "从 sigma_delta_myr 中去掉衰变常数项。还有多少份残留物是谐和的？"},
        ],
        "build": build_zircon,
    },
    {
        "name": "erg_chech_002_fractions",
        "title": {"en": "Lead isotope ratios of the 55 acid-leached fractions of Erg Chech 002", "zh": "Erg Chech 002 的 55 份酸淋滤组分的铅同位素比"},
        "summary": {
            "en": "One row per fraction of the meteorite Erg Chech 002 measured by Krestianinov et al. (2023): session, "
                  "leaching step, ²⁰⁴Pb/²⁰⁶Pb and ²⁰⁷Pb/²⁰⁶Pb with their errors and correlation, which fit uses it, and its "
                  "distance from the primary line in absolute terms and in σ. The 22 residues define the line whose "
                  "intercept every bound of the chapter starts from. Figure 2 of the article.",
            "zh": "Krestianinov 等（2023）测量的陨石 Erg Chech 002 的每份组分一行：测量时段、淋滤步骤、²⁰⁴Pb/²⁰⁶Pb 与 ²⁰⁷Pb/²⁰⁶Pb 及其误差与"
                  "相关系数、哪个拟合用它，以及它离主直线的距离（绝对值与以 σ 计）。22 份残留物定出那条直线，本章的每个下限都从它的截距出发。"
                  "文章图 2。",
        },
        "used_in": {"en": "sections 7, 8, 9 and 11 (Figures 2 and 3)", "zh": "第 7、8、9、11 节（图 2、图 3）"},
        "sources": ["krestianinov2023"],
        "preprocessing": [
            {"en": _EC_READ_EN, "zh": _EC_READ_ZH},
            {"en": "Selection: residue = label ending in R (22: A167 five, A170 thirteen, UCD four); final leachate = label "
                   "containing W2b (19). The primary fit uses the residues; variant V1 adds the final leachates (41).",
             "zh": "选择：残留物 = 标签以 R 结尾（22 份：A167 五份、A170 十三份、UCD 四份）；最终淋滤液 = 标签含 W2b（19 份）。主拟合用残留物；"
                   "变体 V1 再加最终淋滤液（41 份）。"},
            {"en": _YORK_EN, "zh": _YORK_ZH},
            {"en": "line_residual = ²⁰⁷Pb/²⁰⁶Pb − (a + b · ²⁰⁴Pb/²⁰⁶Pb) for the primary line (a, b); line_pull divides it by "
                   "√(σ_y² + b² σ_x² − 2 b ρ σ_x σ_y) with the 1σ errors.",
             "zh": "line_residual = ²⁰⁷Pb/²⁰⁶Pb − (a + b · ²⁰⁴Pb/²⁰⁶Pb)，(a, b) 为主直线；line_pull 再除以 √(σ_y² + b² σ_x² − 2 b ρ σ_x σ_y)，"
                   "用 1σ 误差。"},
        ],
        "columns": [
            ("fraction", "string", "—", {"en": "Fraction label from the table (session, aliquot and step: W1a, W1b, W2a, W2b leachates, R residue).", "zh": "表中的组分标签（时段、分样与步骤：W1a、W1b、W2a、W2b 为淋滤液，R 为残留物）。"}),
            ("session", "string", "—", {"en": "Laboratory session: A167 or A170 (the authors' session codes) or UCD (University of California, Davis).", "zh": "测量时段：A167 或 A170（作者的时段代码），或 UCD（加州大学戴维斯分校）。"}),
            ("phase", "string", "—", {"en": "The table's phase code for the fraction.", "zh": "表中该组分的物相代码。"}),
            ("pb204_pb206", "float", "—", {"en": "Measured ²⁰⁴Pb/²⁰⁶Pb. Observation.", "zh": "测得的 ²⁰⁴Pb/²⁰⁶Pb。观测。"}),
            ("pb204_pb206_err_pct_2s", "float", "%", {"en": "Its 2σ error in percent. Observation.", "zh": "它的 2σ 百分误差。观测。"}),
            ("pb207_pb206", "float", "—", {"en": "Measured ²⁰⁷Pb/²⁰⁶Pb. Observation.", "zh": "测得的 ²⁰⁷Pb/²⁰⁶Pb。观测。"}),
            ("pb207_pb206_err_pct_2s", "float", "%", {"en": "Its 2σ error in percent. Observation.", "zh": "它的 2σ 百分误差。观测。"}),
            ("rho", "float", "—", {"en": "Correlation of the two ratios' errors. Observation.", "zh": "两个比值误差的相关系数。观测。"}),
            ("residue", "bool", "—", {"en": "True for a residue (label ends in R).", "zh": "残留物（标签以 R 结尾）为真。"}),
            ("final_leachate", "bool", "—", {"en": "True for a final leachate (W2b).", "zh": "最终淋滤液（W2b）为真。"}),
            ("in_primary_fit", "bool", "—", {"en": "Used in the primary line (the residues).", "zh": "用于主直线（残留物）。"}),
            ("in_v1_fit", "bool", "—", {"en": "Used in variant V1 (residues and final leachates).", "zh": "用于变体 V1（残留物与最终淋滤液）。"}),
            ("line_residual", "float", "—", {"en": "Distance in ²⁰⁷Pb/²⁰⁶Pb from the primary line. Ours.", "zh": "以 ²⁰⁷Pb/²⁰⁶Pb 计离主直线的距离。我们的。"}),
            ("line_pull", "float", "σ", {"en": "That distance in units of the fraction's own σ. Ours.", "zh": "以该组分自身 σ 计的距离。我们的。"}),
        ],
        "questions": [
            {"en": "Fit a straight line to the residues yourself (any weighted method) and compare the intercept with 0.6246108.",
             "zh": "自己对残留物拟合一条直线（任何加权方法），把截距与 0.6246108 比较。"},
            {"en": "Plot line_pull of the final leachates by session. Are they off the line in one direction, as Amelin et al. 2025 describe?",
             "zh": "按时段画出最终淋滤液的 line_pull。它们是否像 Amelin 等 2025 所说的那样朝一个方向偏离直线？"},
            {"en": "Which session's residues sit furthest from the line? Compare with the variant fits.",
             "zh": "哪个时段的残留物离直线最远？与变体拟合对照。"},
        ],
        "build": build_fractions,
    },
    {
        "name": "erg_chech_002_line_fits",
        "title": {"en": "The primary line and five variant lines of Erg Chech 002, with the bounds each gives",
                  "zh": "Erg Chech 002 的主直线与五条变体直线，以及各自给出的下限"},
        "summary": {
            "en": "One row per straight-line fit: the pre-registered primary fit and the variants V1 (final leachates added), "
                  "V2 (one session at a time) and V3 (the Solar System average uranium ratio). Each row gives the intercept with "
                  "its σ before and after the MSWD inflation, the slope, MSWD and its gate, the 5σ interval of the "
                  "intercept, the uranium ratio used, the central age and the two lower bounds. The largest drop of a "
                  "variant bound below the primary one is the variant part of every stated bound (Figure 4).",
            "zh": "每个直线拟合一行：预注册的主拟合，以及变体 V1（加最终淋滤液）、V2（逐个时段）与 V3（太阳系平均的铀比）。每行给出截距及其在"
                  "MSWD 放大前后的 σ、斜率、MSWD 及其门槛、截距的 5σ 区间、所用的铀比、中心年龄与两个下限。变体下限比主下限低得最多的量，"
                  "就是每个陈述下限中的变体部分（图 4）。",
        },
        "used_in": {"en": "sections 7, 9, 11 and 13 (Figure 4)", "zh": "第 7、9、11、13 节（图 4）"},
        "sources": ["krestianinov2023"],
        "preprocessing": [
            {"en": _YORK_EN, "zh": _YORK_ZH},
            {"en": "age_nominal_myr inverts the intercept with central U and half-lives. solid_lower_myr and free_lower_myr "
                   "take the intercept and U at −5σ, the floor 0.69 % and the worst corner of the half-lives at ±5σ "
                   "(README 4.5); solid_lower assumes closure, free_lower does not (article sections 8–9).",
             "zh": "age_nominal_myr 用中心的 U 与半衰期反解截距。solid_lower_myr 与 free_lower_myr 把截距与 U 取 −5σ，加 0.69 % 的下限，"
                   "半衰期取 ±5σ 中最坏的角（README 4.5）；solid_lower 假定封闭，free_lower 不假定（文章第 8–9 节）。"},
        ],
        "columns": [
            ("fit", "string", "—", {"en": "primary, V1, V2_A167, V2_A170, V2_UCD or V3.", "zh": "primary、V1、V2_A167、V2_A170、V2_UCD 或 V3。"}),
            ("change", "string", "—", {"en": "What the fit changes, in English.", "zh": "拟合改变了什么（英文）。"}),
            ("change_zh", "string", "—", {"en": "The same in Chinese.", "zh": "同上（中文）。"}),
            ("n", "int", "—", {"en": "Number of fractions in the fit.", "zh": "拟合中的组分数。"}),
            ("intercept", "float", "—", {"en": "²⁰⁷Pb/²⁰⁶Pb at ²⁰⁴Pb/²⁰⁶Pb = 0. Ours.", "zh": "²⁰⁴Pb/²⁰⁶Pb = 0 处的 ²⁰⁷Pb/²⁰⁶Pb。我们的。"}),
            ("intercept_sigma_york", "float", "—", {"en": "Its 1σ from the York fit.", "zh": "York 拟合给出的 1σ。"}),
            ("intercept_sigma", "float", "—", {"en": "Its 1σ after multiplying by √MSWD when MSWD > 1.", "zh": "MSWD > 1 时乘以 √MSWD 之后的 1σ。"}),
            ("slope", "float", "—", {"en": "Slope of the line.", "zh": "直线的斜率。"}),
            ("mswd", "float", "—", {"en": "Mean square of weighted deviates.", "zh": "加权偏差的均方（MSWD）。"}),
            ("gate", "float", "—", {"en": "1 + 4 √(2/(n − 2)).", "zh": "1 + 4 √(2/(n − 2))。"}),
            ("passes_gate", "bool", "—", {"en": "mswd ≤ gate.", "zh": "mswd ≤ gate。"}),
            ("intercept_lo", "float", "—", {"en": "intercept − 5 intercept_sigma.", "zh": "intercept − 5 intercept_sigma。"}),
            ("intercept_hi", "float", "—", {"en": "intercept + 5 intercept_sigma.", "zh": "intercept + 5 intercept_sigma。"}),
            ("u238_u235", "float", "—", {"en": "²³⁸U/²³⁵U used.", "zh": "所用的 ²³⁸U/²³⁵U。"}),
            ("u238_u235_sigma", "float", "—", {"en": "Its 1σ.", "zh": "它的 1σ。"}),
            ("age_nominal_myr", "float", "Myr", {"en": "Central closed-system age.", "zh": "封闭体系的中心年龄。"}),
            ("solid_lower_myr", "float", "Myr", {"en": "Lower bound assuming closure, before the variant shift.", "zh": "假定封闭的下限，未减变体移动。"}),
            ("free_lower_myr", "float", "Myr", {"en": "Bound s* with no closure, before the variant shift.", "zh": "不假定封闭的界限 s*，未减变体移动。"}),
        ],
        "questions": [
            {"en": "Which variant moves the solid bound most, and is it the one with the fewest or the noisiest fractions?",
             "zh": "哪个变体使封闭下限移动最多？它是组分最少的那个，还是最嘈杂的那个？"},
            {"en": "V1 fails the gate. How much does its central age differ from the primary's, and how does that compare with the 1–2 Myr leaching bias of Amelin et al. 2025?",
             "zh": "V1 没有通过门槛。它的中心年龄与主拟合相差多少？与 Amelin 等 2025 的 1–2 Myr 淋滤偏差相比如何？"},
        ],
        "build": build_fits,
    },
]


# ------------------------------------------------------------------------------------------------ the data in the article
def _s(en, zh):
    return {"en": en, "zh": zh}


USES = [
    {"id": "clocks",
     "tables": {"jack_hills_zircon_clocks": ["fraction", "pb206_u238", "pb207_u235", "t238_myr", "t235_myr", "delta_myr",
                                             "sigma_delta_myr", "concordant", "t76_myr", "t76_lower_myr", "is_best"]},
     "reproduce": [
         _s("For RSES58 z6.10d: t₂₃₈ = ln(1 + `pb206_u238`) / (ln 2 / 4468.3) = 4141.06 Myr and t₂₃₅ = ln(1 + "
            "`pb207_u235`) / (ln 2 / 703.81) = 4141.92 Myr; `delta_myr` = 0.85 with `sigma_delta_myr` = 3.68, so the "
            "two clocks agree to 0.23σ.",
            "对 RSES58 z6.10d：t₂₃₈ = ln(1 + `pb206_u238`) / (ln 2 / 4468.3) = 4141.06 Myr，t₂₃₅ = ln(1 + `pb207_u235`) / "
            "(ln 2 / 703.81) = 4141.92 Myr；`delta_myr` = 0.85，`sigma_delta_myr` = 3.68，所以两只钟相差 0.23σ。"),
         _s("Keep the rows with `concordant` true (12) and take the largest `t76_lower_myr`: 4103.56 Myr from the row with "
            "`is_best` true. The ledger states it as 4103.5 (section 6).",
            "保留 `concordant` 为真的行（12 行），取最大的 `t76_lower_myr`：`is_best` 为真的那行给出 4103.56 Myr。账本写作 4103.5（第 6 节）。")],
     "explore": [
         _s("Change the concordance cut from 5σ to 3σ (variant V4 of the study). Which residue now sets the bound?",
            "把谐和判据从 5σ 改成 3σ（研究的变体 V4）。现在由哪份残留物决定下限？"),
         _s("Plot `delta_myr` / `t238_myr` for the concordant rows: that is exploration X1, the test of whether the two "
            "decay rates kept their ratio.",
            "对谐和的行画出 `delta_myr` / `t238_myr`：这就是探索 X1，检验两个衰变率是否保持了它们的比。"),
         _s("Plot `pb206_u238` against `pb207_u235` with the curve (e^{λ235 t} − 1, e^{λ238 t} − 1) (Figure 5). For the "
            "discordant rows, is it always t₂₃₈ < t₂₃₅ < t₇₆, the order lead loss gives?",
            "以 `pb207_u235` 为横轴、`pb206_u238` 为纵轴作图，并画上曲线 (e^{λ235 t} − 1, e^{λ238 t} − 1)（图 5）。对不谐和的行，"
            "是不是总有 t₂₃₈ < t₂₃₅ < t₇₆，即丢铅给出的顺序？")]},
    {"id": "line",
     "tables": {"erg_chech_002_fractions": ["fraction", "session", "pb204_pb206", "pb207_pb206", "rho", "in_primary_fit",
                                            "line_pull"],
                "erg_chech_002_line_fits": ["fit", "n", "intercept", "intercept_sigma", "mswd", "gate", "intercept_lo",
                                            "intercept_hi"]},
     "reproduce": [
         _s("Fit a York line to the 22 rows with `in_primary_fit` true (errors are 2σ percent: divide by 200 and multiply "
            "by the ratio). The intercept is 0.6246108 with σ 3.04 × 10⁻⁵, MSWD 1.49 against the gate 1 + 4√(2/20) = 2.26.",
            "对 `in_primary_fit` 为真的 22 行拟合 York 直线（误差是 2σ 百分数：除以 200 再乘以比值）。截距 0.6246108，σ 3.04 × 10⁻⁵，"
            "MSWD 1.49，门槛 1 + 4√(2/20) = 2.26。"),
         _s("σ × √1.49 = 3.72 × 10⁻⁵; ± 5σ gives `intercept_lo` 0.624425 and `intercept_hi` 0.624797 in the `primary` row.",
            "σ × √1.49 = 3.72 × 10⁻⁵；± 5σ 得到 `primary` 行的 `intercept_lo` 0.624425 与 `intercept_hi` 0.624797。")],
     "explore": [
         _s("Add the final leachates (`in_v1_fit`): the MSWD rises to 3.48 and the line fails its gate. Which session's "
            "leachates pull it?",
            "加入最终淋滤液（`in_v1_fit`）：MSWD 升到 3.48，直线没有通过门槛。是哪个时段的淋滤液把它拉开？"),
         _s("Drop the one residue with the largest ²⁰⁴Pb/²⁰⁶Pb. How much does the intercept move?",
            "去掉 ²⁰⁴Pb/²⁰⁶Pb 最大的那份残留物。截距移动多少？"),
         _s("Fit each `session` alone (rows `V2_A167`, `V2_A170`, `V2_UCD`; Figure 6). Why is A170's intercept the lowest "
            "and the least precise, though its residues look like the others?",
            "对每个 `session` 单独拟合（`V2_A167`、`V2_A170`、`V2_UCD` 行；图 6）。A170 的残留物看起来和别的一样，为什么它的截距最低、"
            "精度最差？")]},
    {"id": "made-before",
     "tables": {"erg_chech_002_line_fits": ["fit", "intercept_lo", "u238_u235", "u238_u235_sigma", "free_lower_myr"]},
     "reproduce": [
         _s("s* = ln(r U λ238 / λ235) / (λ235 − λ238). With r = `intercept_lo` × (1 − 0.0069) = 0.620117, U = 137.8288 − "
            "5 × 0.0027 = 137.8153 and the central half-lives, s* = 3133.3 Myr; the worst corner of the half-lives gives "
            "`free_lower_myr` = 3111.8 in the `primary` row.",
            "s* = ln(r U λ238 / λ235) / (λ235 − λ238)。取 r = `intercept_lo` × (1 − 0.0069) = 0.620117，U = 137.8288 − 5 × 0.0027 = "
            "137.8153，中心半衰期，s* = 3133.3 Myr；半衰期取最坏的角，得到 `primary` 行的 `free_lower_myr` = 3111.8。"),
         _s("The smallest `free_lower_myr` over the rows is 3104.9 (V2_A170); in the ledger's integer arithmetic it is "
            "stated as 3104.8 (section 8).",
            "各行中最小的 `free_lower_myr` 是 3104.9（V2_A170）；在账本的整数算术中写作 3104.8（第 8 节）。")],
     "explore": [
         _s("How large would the intercept have to be for s* to reach 4568 Myr? Is any lead on Earth or in a meteorite "
            "that rich in ²⁰⁷Pb?",
            "截距要多大，s* 才能达到 4568 Myr？地球上或陨石里有没有那么富 ²⁰⁷Pb 的铅？"),
         _s("Compute the ratio of all lead made from 4565.79 Myr ago to now, (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1)), and "
            "the production ratio p(s) at s = 3142.2 Myr. Why are they equal, and what does the gap between the two times mean?",
            "计算从 4565.79 Myr 以前到现在产生的全部铅的比值 (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1))，以及 s = 3142.2 Myr 处的产生比 p(s)。"
            "它们为什么相等？两个时间之差意味着什么？")]},
    {"id": "solid-age",
     "tables": {"erg_chech_002_line_fits": ["fit", "age_nominal_myr", "solid_lower_myr", "passes_gate"]},
     "reproduce": [
         _s("The `primary` row: `age_nominal_myr` = 4565.79 and `solid_lower_myr` = 4527.38. The smallest "
            "`solid_lower_myr` over the rows is 4519.11 (V2_A170); that is T_solid = 4519.1 (section 9).",
            "`primary` 行：`age_nominal_myr` = 4565.79，`solid_lower_myr` = 4527.38。各行中最小的 `solid_lower_myr` 是 "
            "4519.11（V2_A170）；这就是 T_solid = 4519.1（第 9 节）。")],
     "explore": [
         _s("Replace U with the Solar System average of Connelly et al. 2012 (row `V3`): the age moves by 0.45 Myr. How large is that next to the "
            "half-lives' 27.8 Myr?",
            "把 U 换成 Connelly 等 2012 的太阳系平均值（`V3` 行）：年龄移动 0.45 Myr。与半衰期的 27.8 Myr 相比有多大？"),
         _s("Keep the `primary` low end and move only the ²³⁵U half-life to 701.41 Myr, then only the ²³⁸U half-life to "
            "4480.3 Myr (Figure 7). Which costs more, and why?",
            "保留 `primary` 的下端，只把 ²³⁵U 半衰期移到 701.41 Myr，再只把 ²³⁸U 半衰期移到 4480.3 Myr（图 7）。哪个代价更大？为什么？")]},
]
