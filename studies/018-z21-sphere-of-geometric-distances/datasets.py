"""Open dataset of Z21 (design/033): the tables this study computed, for Hugging Face and the Wiki.

Every table is built only from ``results/*.json`` written by ``run.py``; nothing is edited by hand.
Text fields are bilingual ({"en", "zh"}); see ``astrolab/datasets.py`` for the contract.
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

import pandas as pd

REPO = "astrolab-z21-sphere-of-geometric-distances"
WIKI = "Study-018-z21-sphere-of-geometric-distances"
TAGS = ["gaia", "gaia-dr4", "parallax", "distance", "astrometry", "quasars", "parallax-zero-point"]

TITLE = {
    "en": "Z21 · The sphere of geometric distances: how far Gaia DR4 parallaxes give certain distances",
    "zh": "Z21 · 几何距离球：Gaia DR4 视差能给出确定距离的范围有多远",
}
SUMMARY = {
    "en": "The astrolab zero-assumption study Z21 asks how far out a distance can be known from geometry alone. A true "
          "parallax is never negative, so the mean parallax of any population bounds the offset that Gaia DR4's "
          "parallaxes keep after their bias correction from above; a lower bound needs the quasars to be far away, which "
          "the study keeps as a named condition. With that offset bounded and the instrument's errors inflated where they "
          "are underestimated, each source gets a certain interval of true parallax, hence of distance. This dataset "
          "publishes the offset measured per magnitude bin for Gaia-CRF4 quasars and the Large Magellanic Cloud, a random "
          "subset of the 200 000-source sample with each source's interval, the radius of the certainty sphere by "
          "magnitude and over the sky, and the named distances (Proxima Centauri, the Pleiades) with the published values "
          "they were compared with.",
    "zh": "astrolab 零预设系列研究 Z21 问：只靠几何，距离能确定到多远？真视差从不为负，所以任何一个族群的平均视差都给出 Gaia DR4 "
          "视差在偏差改正之后剩余偏移的上限；下限需要类星体足够远，本研究把这一点保留为一个具名条件。偏移有了界限，仪器的误差在被"
          "低估之处放大之后，每个源都得到真视差的确定区间，也就得到距离的确定区间。本数据集公开按星等箱测得的 Gaia-CRF4 类星体与"
          "大麦哲伦云的偏移、20 万个源的样本中的一个随机子集及每个源的区间、确定性球的半径随星等与天空方向的分布，以及具名的距离"
          "（比邻星、昴星团）和与之对照的已发表值。",
}

_GAIA_ACK = {
    "en": "This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), "
          "processed by the Gaia Data Processing and Analysis Consortium (DPAC, "
          "https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national "
          "institutions, in particular the institutions participating in the Gaia Multilateral Agreement. Cite Gaia "
          "Collaboration (2016), The Gaia mission, and Gaia Collaboration (2026), Gaia Data Release 4: content and properties.",
    "zh": "本工作使用了欧洲空间局（ESA）Gaia 任务的数据（https://www.cosmos.esa.int/gaia），数据由 Gaia 数据处理与分析联盟"
          "（DPAC，https://www.cosmos.esa.int/web/gaia/dpac/consortium）处理。DPAC 的经费由各国机构提供，特别是参加 Gaia 多边协议的"
          "机构。请引用 Gaia Collaboration (2016)《The Gaia mission》与 Gaia Collaboration (2026)《Gaia Data Release 4: content and "
          "properties》。",
}

SOURCES = {
    "gaia_dr4": {
        "name": {"en": "Gaia DR4 (ESA/Gaia/DPAC), tables gaiadr4.gaia_source and gaiadr4.gaia_crf4, queried through the "
                       "Gaia archive TAP service",
                 "zh": "Gaia DR4（ESA/Gaia/DPAC），gaiadr4.gaia_source 与 gaiadr4.gaia_crf4 两张表，经 Gaia 档案馆 TAP 服务查询"},
        "url": "https://gea.esac.esa.int/archive/",
        "terms": {"en": "Gaia data are distributed under the CC BY-NC 3.0 IGO licence (ESA Gaia licence page); they are "
                        "open and free to use provided credit is given to ESA/Gaia/DPAC (DR4 credit and citation "
                        "instructions). Commercial use falls under ESA's terms and conditions.",
                  "zh": "Gaia 数据按 CC BY-NC 3.0 IGO 许可发布（ESA Gaia 许可页面）；只要注明 ESA/Gaia/DPAC，即可免费公开使用"
                        "（DR4 署名与引用说明）。商业使用适用 ESA 的条款。"},
        "terms_url": "https://www.cosmos.esa.int/web/gaia-users/license",
        "checked": "2026-12-30",
        "ack": _GAIA_ACK,
        "licence_note": {"en": "Derived from Gaia data, which ESA distributes under CC BY-NC 3.0 IGO: these tables are "
                               "shared under the same CC BY-NC 3.0 IGO terms (non-commercial, credit ESA/Gaia/DPAC and this "
                               "study).",
                         "zh": "由 Gaia 数据导出，ESA 以 CC BY-NC 3.0 IGO 发布 Gaia 数据：这些表按同样的 CC BY-NC 3.0 IGO 条款共享"
                               "（非商业，注明 ESA/Gaia/DPAC 与本研究）。"},
    },
    "published_distances": {
        "name": {"en": "Published distances quoted for the dialogue, not recomputed: Proxima Centauri's DR4 parallax "
                       "(arXiv:2612.03619, Table 1) and the Pleiades' distance from Hipparcos (van Leeuwen 2009), VLBI "
                       "(Melis et al. 2014) and Gaia (Alfonso & García-Varela 2023)",
                 "zh": "对话中引用、未复算的已发表距离：比邻星的 DR4 视差（arXiv:2612.03619 表 1）与昴星团的距离：Hipparcos"
                       "（van Leeuwen 2009）、甚长基线干涉（Melis 等 2014）与 Gaia（Alfonso 与 García-Varela 2023）"},
        "url": "https://arxiv.org/abs/2612.03619",
        "terms": {"en": "Published values (facts) quoted with their sources; no table of the papers is redistributed.",
                  "zh": "引用已发表的数值（事实）及其出处；不再分发论文中的任何表。"},
        "terms_url": "https://arxiv.org/abs/2612.03619",
        "checked": "2026-12-30",
        "ack": {"en": "van Leeuwen, F. 2009, A&A 497, 209; Melis, C., et al. 2014, Science 345, 1029; Alfonso, J. & "
                      "García-Varela, A. 2023, A&A 677, A163; arXiv:2612.03619.",
                "zh": "van Leeuwen 2009，A&A 497, 209；Melis 等 2014，Science 345, 1029；Alfonso 与 García-Varela 2023，"
                      "A&A 677, A163；arXiv:2612.03619。"},
    },
}

CITATION = """@misc{astrolab_z21_2026,
  author       = {{astrolab (sudoghut)}},
  title        = {Zero-assumption Z21: The sphere of geometric distances},
  year         = {2026},
  howpublished = {astrolab study 018-z21-sphere-of-geometric-distances},
  url          = {https://github.com/sudoghut/astrolab/tree/main/studies/018-z21-sphere-of-geometric-distances}
}"""


@lru_cache(maxsize=None)
def _load(results: str, name: str) -> dict:
    return json.loads((Path(results) / f"{name}.json").read_text(encoding="utf-8"))


def build_offset(results: Path) -> pd.DataFrame:
    o = _load(str(results), "offset")
    rows = []
    for pop, key in (("quasars_in_crf4", "qso_bins_crf4"), ("quasars_all_rows", "qso_bins_all"), ("lmc", "lmc_bins")):
        for b in o[key]:
            g = b["gbin"] / 2
            rows.append({"population": pop, "solution": {31: "5p", 95: "6p"}.get(b.get("ap"), "5p+6p"),
                         "g_lo": g, "g_hi": g + 0.5, "n": int(b["n"]),
                         "z_uas": b["z"] * 1e3, "u": b["u"], "s_uas": b["s"] * 1e3,
                         "lo_uas": b["lo"] * 1e3, "hi_uas": b["hi"] * 1e3})
    return pd.DataFrame(rows)


def build_sample(results: Path) -> pd.DataFrame:
    s = _load(str(results), "sample_rows")
    df = pd.DataFrame(s["rows"], columns=s["columns"])
    lo, hi = df["plx_lo"], df["plx_hi"]
    df["d_lo_pc"] = (1000.0 / hi).where(hi > 0)
    df["d_hi_pc"] = (1000.0 / lo).where(lo > 0)
    df["finite"] = lo > 0
    df["within_2"] = (lo > 0) & (hi <= 2 * lo)
    df["within_1_1"] = (lo > 0) & (hi <= 1.1 * lo)
    df["source_id"] = df["source_id"].astype("int64")
    return df


def build_sphere(results: Path) -> pd.DataFrame:
    rows = _load(str(results), "sample")["sphere_by_g"]
    return pd.DataFrame([{"g_lo": r["g"], "g_hi": r["g"] + 1, "n": r["n"], "w_med_mas": r["W_med_mas"],
                          "d_finite_pc": r["D_inf_pc"], "d_within_2_pc": r["D_2_pc"], "d_within_1_1_pc": r["D_1.1_pc"]}
                         for r in rows])


def build_sky(results: Path) -> pd.DataFrame:
    rows = _load(str(results), "sample")["sky_map_g15"]
    return pd.DataFrame([{"healpix_nested_nside4": r["pix"], "l_deg": r["l"], "b_deg": r["b"], "n": r["n"],
                          "d_within_1_1_pc": r["D_pc"]} for r in rows])


def build_named(results: Path) -> pd.DataFrame:
    p, pl = _load(str(results), "proxima"), _load(str(results), "pleiades")
    rows = [{"object": "Proxima Centauri", "source_id": str(int(p["row"]["source_id"])), "n_members": 1,
             "plx_lo_mas": p["plx"][0], "plx_hi_mas": p["plx"][1], "d_lo_pc": p["pc"][0], "d_hi_pc": p["pc"][1],
             "light_years_lo": p["years"][0], "light_years_hi": p["years"][1], "published": "arXiv:2612.03619",
             "published_pc": 1000.0 / p["dr4_paper"][0], "inside": bool(p["pc"][0] <= 1000.0 / p["dr4_paper"][0] <= p["pc"][1])}]
    for c in pl["claims"]:
        rows.append({"object": "Pleiades (mean)", "source_id": "", "n_members": pl["n"], "plx_lo_mas": pl["plx"][0],
                     "plx_hi_mas": pl["plx"][1], "d_lo_pc": pl["pc_lo"], "d_hi_pc": pl["pc_hi"], "light_years_lo": None,
                     "light_years_hi": None, "published": f"{c['who']} ({c['ref']})", "published_pc": c["pc"],
                     "inside": c["verdict"] == "proved"})
    return pd.DataFrame(rows)


def _s(en, zh):
    return {"en": en, "zh": zh}


_INTERVAL = _s("Per source (README 4.3): lo = parallax − b − C_hi − 5 u σ − δ_c and hi = parallax − b − C_lo + 5 u σ + δ_c, "
               "with b = tentative_parallax_bias (when b is null: b = 0 and δ_c + max|b| of the sample), u the error "
               "inflation (the largest unit-weight error over the quasar and LMC bins, at least 1.5), δ_c = 0.020 mas. "
               "C_lo holds only if the quasars are farther than 100 kpc on average (z21.quasar_parallax).",
               "每个源（README 4.3）：lo = parallax − b − C_hi − 5uσ − δ_c，hi = parallax − b − C_lo + 5uσ + δ_c，其中 b = "
               "tentative_parallax_bias（b 为空时取 b = 0，并用 δ_c 加样本中最大的 |b|），u 为误差放大因子（类星体与 LMC 各箱中最大的"
               "单位权误差，至少 1.5），δ_c = 0.020 mas。C_lo 只在类星体平均比 100 kpc 更远时成立（z21.quasar_parallax）。")
_SELECT = _s("Sample (README 4.9, amendment 1): every gaiadr4.gaia_source row in 2000 HEALPix level-10 cells (nested) drawn "
             "uniformly without replacement with seed 21, fetched by source_id range (source_id // 2^39 is the "
             "level-10 cell), with astrometric_params 31 (five-parameter) or 95 (six-parameter) and ruwe < 1.4; "
             "260 141 sources, 1.59 × 10⁻⁴ of the catalogue's cells.",
             "样本（README 4.9，修订 1）：以种子 21 无放回均匀抽取的 2000 个 HEALPix 第 10 层天区（nested）中的每一行 "
             "gaiadr4.gaia_source，按 source_id 区间取得（source_id // 2^39 即第 10 层天区），astrometric_params 为 "
             "31（五参数）或 95（六参数），ruwe < 1.4；共 260 141 个源，占星表天区的 1.59 × 10⁻⁴。")

TABLES = [
    {
        "name": "offset_bins",
        "title": _s("The parallax offset left after Gaia's bias correction, per magnitude bin, for quasars and the LMC",
                    "Gaia 偏差改正之后剩下的视差偏移，按星等箱，类星体与大麦哲伦云"),
        "summary": _s("One row per population, solution type and half-magnitude G bin with at least 1000 sources: the "
                      "weighted mean of parallax − tentative_parallax_bias, the bin's unit-weight error u and the standard "
                      "error s inflated by u, and the bin's 5s interval. The largest hi_uas over all rows is C_hi "
                      "(z21.offset_upper, certain); the smallest lo_uas of the quasar rows minus 10 µas is C_lo "
                      "(z21.offset_lower, unless the quasars are nearer). Figure 2 of the article.",
                      "每个族群、解类型与半星等 G 箱一行（至少 1000 个源）：parallax − tentative_parallax_bias 的加权平均、该箱的单位"
                      "权误差 u、用 u 放大的标准误差 s，以及该箱的 5s 区间。所有行中最大的 hi_uas 就是 C_hi（z21.offset_upper，确定）；"
                      "类星体各行中最小的 lo_uas 减去 10 µas 就是 C_lo（z21.offset_lower，除非类星体更近）。文章图 2。"),
        "used_in": _s("sections 4 and 5 (Figure 2)", "第 4、5 节（图 2）"),
        "sources": ["gaia_dr4"],
        "preprocessing": [
            _s("Quasars: gaiadr4.gaia_crf4 joined to gaia_source on source_id, aggregated on the server in 48 source_id "
               "ranges (HEALPix level-1 cells; a range the archive stopped at 60 s was split in two). Kept: "
               "astrometric_params 31 or 95, ruwe < 1.4, tentative_parallax_bias not null, 14.0 ≤ G < 21.5. Two variants: "
               "rows with in_crf4 true, and all rows of the table; the wider bound is used.",
               "类星体：gaiadr4.gaia_crf4 按 source_id 连接 gaia_source，在服务器上按 48 个 source_id 区间（HEALPix 第 1 层的格；"
               "档案馆在 60 秒处中止的区间分成两半）聚合。保留：astrometric_params 为 31 或 95，ruwe < 1.4，"
               "tentative_parallax_bias 非空，14.0 ≤ G < 21.5。两个变体：in_crf4 为真的行，以及表中所有行；取较宽的界限。"),
            _s("LMC: eight 0.3° cones 3.5° from (80.894°, −69.756°) at position angles 0°–315°, stars with proper motion "
               "within 1.0 mas/yr of (1.85, 0.30) mas/yr and 13.0 ≤ G < 20.5, same quality cuts. Used for the upper bound "
               "only (their true parallax, about 0.02 mas, is ≥ 0 whatever it is).",
               "大麦哲伦云：距 (80.894°, −69.756°) 3.5°、方位角 0°–315° 的八个 0.3° 天区，自行在 (1.85, 0.30) mas/yr 的 1.0 mas/yr "
               "以内、13.0 ≤ G < 20.5 的恒星，同样的质量筛选。只用于上限（不论它们的真视差是多少，大约 0.02 mas，总是 ≥ 0）。"),
            _s("Per bin, sums n, Σw, Σwx, Σwx² with w = 1/σ² and x = parallax − b; z = Σwx/Σw, u² = (Σwx² − (Σwx)²/Σw)/(n − 1), "
               "s = u/√Σw; lo, hi = z ∓ 5s.",
               "每箱求和 n、Σw、Σwx、Σwx²，w = 1/σ²，x = parallax − b；z = Σwx/Σw，u² = (Σwx² − (Σwx)²/Σw)/(n − 1)，"
               "s = u/√Σw；lo、hi = z ∓ 5s。"),
        ],
        "columns": [
            ("population", "string", "—", _s("quasars_in_crf4, quasars_all_rows or lmc.", "quasars_in_crf4、quasars_all_rows 或 lmc。")),
            ("solution", "string", "—", _s("5p (astrometric_params 31), 6p (95), or 5p+6p for the LMC.", "5p（astrometric_params 31）、6p（95），LMC 为 5p+6p。")),
            ("g_lo", "float", "mag", _s("Lower edge of the G bin.", "G 箱的下边。")),
            ("g_hi", "float", "mag", _s("Upper edge of the G bin.", "G 箱的上边。")),
            ("n", "int", "—", _s("Sources in the bin.", "箱中的源数。")),
            ("z_uas", "float", "µas", _s("Weighted mean of parallax − b. Ours.", "parallax − b 的加权平均。我们的。")),
            ("u", "float", "—", _s("Unit-weight error: how much the bin's scatter exceeds the stated errors. Ours.", "单位权误差：箱内弥散超过给定误差的倍数。我们的。")),
            ("s_uas", "float", "µas", _s("Standard error of z_uas, inflated by u. Ours.", "z_uas 的标准误差，用 u 放大。我们的。")),
            ("lo_uas", "float", "µas", _s("z − 5s. Ours.", "z − 5s。我们的。")),
            ("hi_uas", "float", "µas", _s("z + 5s. Ours.", "z + 5s。我们的。")),
        ],
        "questions": [
            _s("Which population and bin sets C_hi? Does the LMC or the quasars give the tighter upper bound?",
               "C_hi 由哪个族群、哪个箱决定？大麦哲伦云和类星体，哪个给出更紧的上限？"),
            _s("Plot z_uas against g_lo for 5p and 6p quasars. Does the offset depend on magnitude after Gaia's correction?",
               "对 5p 与 6p 类星体画 z_uas 对 g_lo 的图。改正之后偏移还随星等变化吗？"),
            _s("How large is u in the faintest bins, and what does that say about the stated parallax errors?",
               "最暗的箱中 u 有多大？这对给定的视差误差说明了什么？"),
        ],
        "build": build_offset,
    },
    {
        "name": "sample_intervals",
        "title": _s("A random subset of the sample, with each source's certain parallax and distance interval",
                    "样本的一个随机子集，以及每个源的确定视差与距离区间"),
        "summary": _s("One row per sample source in the first 40 of the 2000 cells drawn (5918 sources, a random subset of "
                      "the sample): the measured parallax, its error and Gaia's tentative bias, the source's certain interval "
                      "of true parallax, the distance interval it gives, and whether the distance is finite, within a factor 2 "
                      "or within 10 %.",
                      "抽到的 2000 个天区中前 40 个天区里的每个样本源一行（5918 个源，样本的一个随机子集）：测得的视差、误差与 Gaia "
                      "的暂定偏差、该源真视差的确定区间、由它得到的距离区间，以及距离是否有限、是否在 2 倍或 10 % 以内。"),
        "used_in": _s("sections 6 and 7", "第 6、7 节"),
        "sources": ["gaia_dr4"],
        "preprocessing": [_SELECT, _INTERVAL,
                          _s("d_lo_pc = 1000/plx_hi and d_hi_pc = 1000/plx_lo (empty when that end is not positive).",
                             "d_lo_pc = 1000/plx_hi，d_hi_pc = 1000/plx_lo（该端不为正时为空）。")],
        "columns": [
            ("source_id", "int", "—", _s("Gaia DR4 source_id.", "Gaia DR4 的 source_id。")),
            ("g", "float", "mag", _s("G magnitude. Observation.", "G 星等。观测。")),
            ("ap", "int", "—", _s("astrometric_params: 31 five-parameter, 95 six-parameter.", "astrometric_params：31 为五参数，95 为六参数。")),
            ("plx", "float", "mas", _s("Parallax. Observation (Gaia's fit).", "视差。观测（Gaia 的拟合）。")),
            ("eplx", "float", "mas", _s("Its stated error σ. Observation.", "给定的误差 σ。观测。")),
            ("tpb", "float", "mas", _s("tentative_parallax_bias b (empty if null). Gaia's model.", "tentative_parallax_bias b（为空即没有）。Gaia 的模型。")),
            ("ruwe", "float", "—", _s("Renormalised unit weight error. Observation.", "重归一化单位权误差。观测。")),
            ("l", "float", "°", _s("Galactic longitude.", "银经。")),
            ("b", "float", "°", _s("Galactic latitude.", "银纬。")),
            ("plx_lo", "float", "mas", _s("Lower end of the certain true parallax. Ours.", "确定真视差的下端。我们的。")),
            ("plx_hi", "float", "mas", _s("Upper end. Ours.", "上端。我们的。")),
            ("d_lo_pc", "float", "pc", _s("Near end of the distance. Ours.", "距离的近端。我们的。")),
            ("d_hi_pc", "float", "pc", _s("Far end of the distance. Ours.", "距离的远端。我们的。")),
            ("finite", "bool", "—", _s("plx_lo > 0.", "plx_lo > 0。")),
            ("within_2", "bool", "—", _s("plx_hi ≤ 2 plx_lo.", "plx_hi ≤ 2 plx_lo。")),
            ("within_1_1", "bool", "—", _s("plx_hi ≤ 1.1 plx_lo.", "plx_hi ≤ 1.1 plx_lo。")),
        ],
        "questions": [
            _s("What fraction of the rows has a finite certain distance, and how does it change with g?",
               "多少比例的行有有限的确定距离？它怎样随 g 变化？"),
            _s("Recompute plx_lo with k = 3 instead of 5 (subtract 3 u eplx instead of 5 u eplx): how many more sources become finite?",
               "用 k = 3 代替 5 重算 plx_lo（减去 3 u eplx 而不是 5 u eplx）：多出多少个源有有限距离？"),
            _s("Are there rows with plx_hi < 0? What would each one mean?", "有没有 plx_hi < 0 的行？每一行意味着什么？"),
        ],
        "build": build_sample,
    },
    {
        "name": "sphere_by_magnitude",
        "title": _s("Radius of the certainty sphere by G magnitude", "确定性球的半径随 G 星等的变化"),
        "summary": _s("One row per one-magnitude G bin of the sample (at least 20 sources): the median width W of the "
                      "sources' parallax intervals, and the distances out to which a source with that width, centred on its "
                      "true parallax, has a finite distance (2/W), one certain within a factor 2 and one within 10 %. "
                      "Figure 3 of the article; z21.sphere states four of these values.",
                      "样本中每个一星等宽的 G 箱一行（至少 20 个源）：源视差区间宽度的中位值 W，以及区间以真视差为中心、宽度为 W 的源"
                      "在多远以内有有限距离（2/W）、2 倍以内确定的距离、10 % 以内确定的距离。文章图 3；z21.sphere 陈述其中四个值。"),
        "used_in": _s("section 7 (Figure 3)", "第 7 节（图 3）"),
        "sources": ["gaia_dr4"],
        "preprocessing": [_SELECT, _INTERVAL,
                          _s("D_R = 2(R − 1)/((R + 1) W) kpc for W in mas (Spine Z21.sphere_radius); D_∞ = 2/W.",
                             "D_R = 2(R − 1)/((R + 1) W) kpc，W 以 mas 计（Spine Z21.sphere_radius）；D_∞ = 2/W。")],
        "columns": [
            ("g_lo", "int", "mag", _s("Lower edge of the G bin.", "G 箱的下边。")),
            ("g_hi", "int", "mag", _s("Upper edge.", "上边。")),
            ("n", "int", "—", _s("Sample sources in the bin.", "箱中的样本源数。")),
            ("w_med_mas", "float", "mas", _s("Median interval width plx_hi − plx_lo. Ours.", "区间宽度 plx_hi − plx_lo 的中位值。我们的。")),
            ("d_finite_pc", "float", "pc", _s("2000/W: finite out to here. Ours.", "2000/W：在此以内距离有限。我们的。")),
            ("d_within_2_pc", "float", "pc", _s("Within a factor 2 out to here. Ours.", "在此以内距离在 2 倍以内确定。我们的。")),
            ("d_within_1_1_pc", "float", "pc", _s("Within 10 % out to here. Ours.", "在此以内距离在 10 % 以内确定。我们的。")),
        ],
        "questions": [
            _s("At which magnitude does the 10 % radius peak, and why do the brightest stars not reach farthest?",
               "10 % 半径在哪个星等最大？为什么最亮的星伸得并不最远？"),
            _s("If DR5 halves every interval width, how does each radius change?", "如果 DR5 把每个区间宽度减半，每个半径怎样变？"),
        ],
        "build": build_sphere,
    },
    {
        "name": "sky_radius_g15",
        "title": _s("The 10 % radius over the sky at G = 15–16", "G = 15–16 时 10 % 半径在天空上的分布"),
        "summary": _s("One row per HEALPix cell (nside 4, nested, Galactic): the number of G = 15–16 sample sources in the "
                      "cell and the median of their 10 % radius 2(1.1 − 1)/((1.1 + 1) W) (empty with fewer than 5 sources). "
                      "Figure 4 of the article.",
                      "每个 HEALPix 格一行（nside 4，嵌套编号，银道坐标）：格中 G = 15–16 的样本源数，以及它们 10 % 半径 "
                      "2(1.1 − 1)/((1.1 + 1) W) 的中位值（少于 5 个源时为空）。文章图 4。"),
        "used_in": _s("section 7 (Figure 4)", "第 7 节（图 4）"),
        "sources": ["gaia_dr4"],
        "preprocessing": [_SELECT, _INTERVAL],
        "columns": [
            ("healpix_nested_nside4", "int", "—", _s("HEALPix cell index, Galactic frame.", "HEALPix 格的编号，银道坐标系。")),
            ("l_deg", "float", "°", _s("Galactic longitude of the cell centre.", "格中心的银经。")),
            ("b_deg", "float", "°", _s("Galactic latitude of the cell centre.", "格中心的银纬。")),
            ("n", "int", "—", _s("G = 15–16 sample sources in the cell.", "格中 G = 15–16 的样本源数。")),
            ("d_within_1_1_pc", "float", "pc", _s("Median 10 % radius. Ours.", "10 % 半径的中位值。我们的。")),
        ],
        "questions": [
            _s("Which cells reach farthest? Compare them with the ecliptic latitude, where Gaia's scanning gives more visits.",
               "哪些格伸得最远？把它们与黄纬比较，Gaia 的扫描在那里给出更多次观测。"),
            _s("Does the radius depend on Galactic latitude (crowding in the plane)?", "半径与银纬（银盘中的拥挤）有关吗？"),
        ],
        "build": build_sky,
    },
    {
        "name": "named_distances",
        "title": _s("Proxima Centauri and the Pleiades: certain distances and the published values they were compared with",
                    "比邻星与昴星团：确定的距离，以及与之对照的已发表值"),
        "summary": _s("One row per comparison: the object's certain parallax and distance interval (Proxima: one source; "
                      "Pleiades: the mean of the selected members) and a published distance, with whether it lies inside.",
                      "每个对照一行：天体的确定视差与距离区间（比邻星：一个源；昴星团：选出的成员的平均），以及一个已发表的距离，和它是否"
                      "落在区间内。"),
        "used_in": _s("sections 8 and 10", "第 8、10 节"),
        "sources": ["gaia_dr4", "published_distances"],
        "preprocessing": [
            _s("Proxima: the gaia_source row with parallax > 500 mas within 0.1° of (217.4289°, −62.6795°), interval as "
               "for the sample; light-years from km = pc × 206 264.806 × a (z12.au_km, widened by 2 × 10⁻⁵) and c × 365.25 d.",
               "比邻星：(217.4289°, −62.6795°) 0.1° 以内视差 > 500 mas 的 gaia_source 行，区间按样本的做法；光年由 千米 = pc × "
               "206 264.806 × a（z12.au_km，加宽 2 × 10⁻⁵）与 c × 365.25 天得到。"),
            _s("Pleiades: members within 3° of (56.75°, 24.12°), proper motion within 5 mas/yr of (19.9, −45.4), parallax "
               "5–10 mas, the same quality cuts (a choice, so a dialogue); weighted mean of parallax − b ± (5 u s + δ_c), "
               "minus [C_lo, C_hi].",
               "昴星团：(56.75°, 24.12°) 3° 以内、自行在 (19.9, −45.4) 的 5 mas/yr 以内、视差 5–10 mas、同样质量筛选的成员（这是一种"
               "选择，所以属于对话）；parallax − b 的加权平均 ± (5us + δ_c)，再减去 [C_lo, C_hi]。"),
        ],
        "columns": [
            ("object", "string", "—", _s("Proxima Centauri or Pleiades (mean).", "Proxima Centauri 或 Pleiades (mean)。")),
            ("source_id", "string", "—", _s("Gaia DR4 source_id (Proxima only).", "Gaia DR4 的 source_id（只对比邻星）。")),
            ("n_members", "int", "—", _s("Sources averaged.", "参与平均的源数。")),
            ("plx_lo_mas", "float", "mas", _s("Lower end of the certain true parallax. Ours.", "确定真视差的下端。我们的。")),
            ("plx_hi_mas", "float", "mas", _s("Upper end. Ours.", "上端。我们的。")),
            ("d_lo_pc", "float", "pc", _s("Near end of the distance. Ours.", "距离的近端。我们的。")),
            ("d_hi_pc", "float", "pc", _s("Far end. Ours.", "远端。我们的。")),
            ("light_years_lo", "float", "yr", _s("Light travel time, near end (Proxima). Ours.", "光行时间，近端（比邻星）。我们的。")),
            ("light_years_hi", "float", "yr", _s("Light travel time, far end. Ours.", "光行时间，远端。我们的。")),
            ("published", "string", "—", _s("Who published the compared value.", "对照值的发表者。")),
            ("published_pc", "float", "pc", _s("The published distance (Proxima: 1000 / its DR4 parallax).", "发表的距离（比邻星：1000 / 其 DR4 视差）。")),
            ("inside", "bool", "—", _s("Whether published_pc lies in [d_lo_pc, d_hi_pc].", "published_pc 是否落在 [d_lo_pc, d_hi_pc] 中。")),
        ],
        "questions": [
            _s("Which Pleiades value lies outside our interval, and what premise of that measurement does the disagreement point to?",
               "昴星团的哪个值落在我们的区间之外？这一分歧指向那个测量的哪条前提？"),
            _s("How much of Proxima's interval width comes from the offset bounds and how much from its own error?",
               "比邻星区间的宽度有多少来自偏移的界限，有多少来自它自己的误差？"),
        ],
        "build": build_named,
    },
]

# ------------------------------------------------------------------------------------------------ the data in the article
USES = [
    {"id": "offset_upper",
     "tables": {"offset_bins": ["population", "g_lo", "g_hi", "n", "z_uas", "u", "s_uas", "hi_uas"]},
     "reproduce": [
         _s("Take the largest `hi_uas` over all rows: +30.38 µas, `population` lmc, G 16.0–16.5 (`z_uas` 25.73, `s_uas` "
            "0.93: 25.73 + 5 × 0.93). Round up: C_hi = +30.4 µas, the bound of z21.offset_upper.",
            "在所有行中取最大的 `hi_uas`：+30.38 µas，`population` 为 lmc，G 16.0–16.5（`z_uas` 25.73，`s_uas` 0.93："
            "25.73 + 5 × 0.93）。向上取整：C_hi = +30.4 µas，即 z21.offset_upper 的界限。"),
         _s("For the quasars alone (`population` quasars_in_crf4) the largest `hi_uas` is +2.94 µas (G 16.5–17.0); over "
            "all rows of gaia_crf4 (quasars_all_rows) +21.04 µas (G 21.0–21.5). The LMC sets the bound.",
            "只看类星体（`population` 为 quasars_in_crf4），最大的 `hi_uas` 是 +2.94 µas（G 16.5–17.0）；gaia_crf4 的全部行"
            "（quasars_all_rows）为 +21.04 µas（G 21.0–21.5）。界限由 LMC 定下。"),
         _s("The error inflation: the largest `u` is 1.904 (lmc, G 15.5–16.0), above the floor 1.5, so every source's "
            "error is multiplied by 1.904.",
            "误差放大：最大的 `u` 是 1.904（lmc，G 15.5–16.0），高于下限 1.5，所以每个源的误差都乘以 1.904。")],
     "explore": [
         _s("Plot `z_uas` against `g_lo` for the three populations (Figure 2). Why do the rows outside the CRF4 list rise "
            "with magnitude, and the LMC fall?",
            "按三个族群把 `z_uas` 对 `g_lo` 作图（图 2）。为什么 CRF4 名单之外的行随星等升高，LMC 却下降？"),
         _s("Subtract 20 µas, a parallax of the LMC from outside this series, from every lmc row: how low would C_hi go?",
            "从每个 lmc 行减去 20 µas（本系列之外的 LMC 视差）：C_hi 会降到多低？")]},
    {"id": "offset_lower",
     "tables": {"offset_bins": ["population", "g_lo", "z_uas", "s_uas", "lo_uas"]},
     "reproduce": [
         _s("Take the smallest `lo_uas` among the quasars_in_crf4 rows: −87.82 µas (G 21.0–21.5, `z_uas` −47.12, `s_uas` "
            "8.14). Subtract q_max = 10 µas and round down: C_lo = −97.9 µas, which holds unless the quasars are nearer "
            "than 100 kpc (z21.offset_lower).",
            "在 quasars_in_crf4 的行中取最小的 `lo_uas`：−87.82 µas（G 21.0–21.5，`z_uas` −47.12，`s_uas` 8.14）。减去 "
            "q_max = 10 µas 并向下取整：C_lo = −97.9 µas，除非类星体比 100 kpc 更近（z21.offset_lower）。")],
     "explore": [
         _s("Leave out the faintest bin: the smallest `lo_uas` is then −7.88 µas (G 20.5–21.0), and C_lo would be −17.9 µas. "
            "How much narrower would every interval be?",
            "去掉最暗的一箱：最小的 `lo_uas` 变成 −7.88 µas（G 20.5–21.0），C_lo 会是 −17.9 µas。每个区间会窄多少？")]},
    {"id": "finite",
     "tables": {"sample_intervals": ["g", "plx", "eplx", "tpb", "plx_lo", "plx_hi", "finite", "within_2", "within_1_1"]},
     "reproduce": [
         _s("Recompute `plx_lo` for one row from the formula of the preprocessing, e.g. the first row: 0.3949 − (−0.0506) − "
            "0.0304 − 5 × 1.904 × 0.0464 − 0.020 = −0.0467 mas: not finite.",
            "按预处理中的公式重算一行的 `plx_lo`，例如第一行：0.3949 − (−0.0506) − 0.0304 − 5 × 1.904 × 0.0464 − 0.020 = "
            "−0.0467 mas：不是有限距离。"),
         _s("Count: 398 of the 5918 rows are `finite`, 117 `within_2`, 2 `within_1_1`, and none has `plx_hi` < 0. "
            "The whole sample (not published row by row) gives 19 878, 5279, 189 and 17.",
            "计数：5918 行中 398 行 `finite`，117 行 `within_2`，2 行 `within_1_1`，没有 `plx_hi` < 0 的行。整个样本"
            "（未逐行发布）给出 19 878、5279、189 与 17。")],
     "explore": [
         _s("Recompute with k = 3 (3 × 1.904 × `eplx`) and with k = 1: how many rows become finite, and how many fall "
            "wholly below zero?",
            "用 k = 3（3 × 1.904 × `eplx`）和 k = 1 重算：多少行变成有限，多少行整个落到零之下？"),
         _s("Plot the fraction of `finite` rows against `g`: where does it fall below one in ten?",
            "把 `finite` 行所占比例对 `g` 作图：在哪里降到十分之一以下？")]},
    {"id": "sphere",
     "tables": {"sphere_by_magnitude": ["g_lo", "n", "w_med_mas", "d_finite_pc", "d_within_2_pc", "d_within_1_1_pc"]},
     "reproduce": [
         _s("At G 15–16, `w_med_mas` = 0.6112: D_1.1 = 2 × 0.1 / (2.1 × 0.6112) kpc = 155.8 pc, `d_within_1_1_pc`; "
            "D_∞ = 2 / 0.6112 kpc = 3272 pc, `d_finite_pc`.",
            "在 G 15–16，`w_med_mas` = 0.6112：D_1.1 = 2 × 0.1 / (2.1 × 0.6112) kpc = 155.8 pc，即 `d_within_1_1_pc`；"
            "D_∞ = 2 / 0.6112 kpc = 3272 pc，即 `d_finite_pc`。"),
         _s("The largest `d_within_1_1_pc` is 315.6 pc at G 12–13 (`w_med_mas` 0.3017); the brightest bin, G 8–9, "
            "reaches 271.6 pc. To the nearest pc these are z21.sphere's 316 and 272 (a measurement frontier, not a certain bound).",
            "最大的 `d_within_1_1_pc` 是 G 12–13 的 315.6 pc（`w_med_mas` 0.3017）；最亮的 G 8–9 一箱为 271.6 pc。"
            "取到最近的 pc，就是 z21.sphere 的 316 与 272（测量边界，不是确定的界限）。")],
     "explore": [
         _s("Of the 0.30 mas at G 12–13, 0.128 mas is the interval of the offset and 0.040 mas the two floors. Set both "
            "to zero: how far would the 10 % sphere reach?",
            "G 12–13 的 0.30 mas 中，0.128 mas 是偏移的区间，0.040 mas 是两个下限。把两者都设为零：10 % 距离球能伸到多远？")]},
    {"id": "sky",
     "tables": {"sky_radius_g15": ["l_deg", "b_deg", "n", "d_within_1_1_pc"]},
     "reproduce": [
         _s("Over the 155 cells with at least 5 sources, `d_within_1_1_pc` runs from 122.3 pc (l 101°, b −42°) to "
            "205.8 pc (l 259°, b −19°), median 152 pc: z21.sphere's 122–206 pc.",
            "在至少有 5 个源的 155 格中，`d_within_1_1_pc` 从 122.3 pc（l 101°，b −42°）到 205.8 pc（l 259°，b −19°），"
            "中位值 152 pc：即 z21.sphere 的 122–206 pc。")],
     "explore": [
         _s("Convert each cell to ecliptic latitude and plot the radius against it (Figure 4): does Gaia's scanning "
            "law show?",
            "把每格换算到黄纬，并把半径对它作图（图 4）：看得出 Gaia 的扫描规律吗？")]},
    {"id": "named",
     "tables": {"named_distances": ["object", "plx_lo_mas", "plx_hi_mas", "d_lo_pc", "d_hi_pc", "light_years_lo",
                                    "light_years_hi", "published", "published_pc", "inside"]},
     "reproduce": [
         _s("Proxima: `plx_lo_mas` 767.9378 and `plx_hi_mas` 768.2999 give 1000/768.2999 = 1.30158 and 1000/767.9378 = "
            "1.30219 pc; rounded outward, 1.3015–1.3022 pc. Light time 3.787–4.343 years with Z12's astronomical unit.",
            "比邻星：`plx_lo_mas` 767.9378 与 `plx_hi_mas` 768.2999 给出 1000/768.2999 = 1.30158 与 1000/767.9378 = "
            "1.30219 pc；向外取整为 1.3015–1.3022 pc。用 Z12 的天文单位，光行时间 3.787–4.343 年。"),
         _s("Pleiades: 133.22–136.48 pc; of the three `published_pc`, 120.19 (van Leeuwen 2009) is outside, 136.20 and "
            "135.74 inside (`inside`).",
            "昴星团：133.22–136.48 pc；三个 `published_pc` 中 120.19（van Leeuwen 2009）在区间外，136.20 与 135.74 在区间内"
            "（`inside`）。")],
     "explore": [
         _s("How wide would Proxima's interval in km be with the IAU's astronomical unit instead of Z12's?",
            "如果用 IAU 的天文单位代替 Z12 的，比邻星以 km 计的区间有多宽？")]},
]
