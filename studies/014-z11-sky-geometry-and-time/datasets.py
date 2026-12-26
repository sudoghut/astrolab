"""Open datasets of Z11 (study 014): the derived tables published on Hugging Face (design/033).

Every table is built from this study's ``results/*.json`` only; nothing is edited by hand. The text says, for
every table, where the data came from, what was done to it (with the thresholds the code uses), which values
are raw measurements, which are our fits, and which models went into the processing. The spec contract is in
``astrolab/datasets.py``.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

import pandas as pd


def _bi(en: str, zh: str) -> dict:
    return {"en": en, "zh": zh}


def _load(results: Path, name: str) -> dict:
    return json.loads((Path(results) / name).read_text(encoding="utf-8"))




def _src(name_en, name_zh, url):
    return {"name": _bi(name_en, name_zh), "url": url}


REPO = "astrolab-z11-sky-geometry-and-time"
WIKI = "Study-014-z11-sky-geometry-and-time"
TAGS = ["aberration", "sidereal-day", "sidereal-year", "history-of-astronomy", "pulsar-timing", "soho-lasco",
        "sdo-hmi", "all-sky-camera"]

TITLE = _bi("Zero-assumption Z11: sky geometry and time (derived tables)",
            "零预设 Z11：天空的几何与时间（派生数据表）")

SUMMARY = _bi(
    "The tables behind the first main-line unit of astrolab's zero-assumption series, which measures, from data "
    "we process ourselves, how fast the sky turns (the stellar day, from an all-sky camera in Maryland), how the "
    "Sun moves among the stars over a year (the sidereal year, from SOHO/LASCO C3 coronagraph frames), how large "
    "the yearly aberration loop of the stars is (from James Bradley's zenith-sector readings of 1727–1747, "
    "transcribed by us from Busch's 1838 edition), how the Sun's apparent size changes over a year (SDO/HMI), "
    "and how far a first attempt to time the pulsar J1730−2304 without a law of gravitation got before it "
    "stopped. Each table is one step of that chain: the transcribed readings, the per-frame measurements, the "
    "frame-to-frame matches, and the fit residuals.",
    "astrolab 零预设系列第一个主线单元背后的数据表。这个单元用我们自己处理的数据测量：天空转得多快（恒星日，"
    "来自马里兰的全天相机）；一年中太阳怎样在恒星之间移动（恒星年，来自 SOHO/LASCO C3 日冕仪图像）；"
    "恒星的周年光行差小圈有多大（来自詹姆斯·布拉德雷 1727–1747 年的天顶扇形仪读数，由我们从 Busch 1838 年的"
    "整理本转录）；一年中太阳的视大小怎样变化（SDO/HMI）；以及第一次尝试在不用引力定律的情况下给脉冲星 "
    "J1730−2304 计时，走到哪里停了下来。每张表是这条推理链中的一步：转录的读数、逐帧测量、帧与帧之间的匹配，"
    "以及拟合残差。")

SOURCES = {
    "busch1838": _src(
        "Busch 1838, Reduction of the Observations made by Bradley at Kew and Wansted (Oxford), Table V: two "
        "Internet Archive scans of the same edition (University of California copy reductionofobser00buscrich, "
        "Oxford copy reductionobserv00buscgoog) with their OCR, and the distantreader.org text of the HathiTrust "
        "scan (uc2 ark:/13960/t7dr2r44m)",
        "Busch 1838，《布拉德雷在 Kew 与 Wansted 的观测的归算》（牛津），表 V：Internet Archive 上同一版本的两份扫描"
        "（加州大学藏本 reductionofobser00buscrich、牛津藏本 reductionobserv00buscgoog）及其 OCR，以及 "
        "HathiTrust 扫描本的 distantreader.org 文本（uc2 ark:/13960/t7dr2r44m）",
        "https://archive.org/details/reductionofobser00buscrich"),
    "lasco_helioviewer": _src(
        "SOHO/LASCO C3 white-light coronagraph frames, as served by Helioviewer in JPEG2000 (quicklook)",
        "SOHO/LASCO C3 白光日冕仪图像，由 Helioviewer 以 JPEG2000 提供（快视图像）",
        "https://api.helioviewer.org/jp2/LASCO-C3/"),
    "masn01": _src(
        "MASN01 all-sky camera archive, University of Maryland (16-bit FITS frames)",
        "MASN01 全天相机存档，马里兰大学（16 位 FITS 图像）",
        "https://mdallsky.astro.umd.edu/masn01-archive/"),
    "sdo_hmi_jsoc": _src(
        "SDO/HMI image keywords from the Joint Science Operations Center (JSOC), series hmi.Ic_720s",
        "联合科学运行中心（JSOC）提供的 SDO/HMI 图像关键字，序列 hmi.Ic_720s",
        "http://jsoc.stanford.edu/"),
    "ipta_dr2": _src(
        "International Pulsar Timing Array Data Release 2 (IPTA DR2), VersionA, PSR J1730−2304: arrival-time "
        "files (.tim) and the timing solution (.par, search start only)",
        "国际脉冲星计时阵列第二次数据发布（IPTA DR2），VersionA，PSR J1730−2304：到达时间文件（.tim）与计时解"
        "（.par，只作搜索起点）",
        "https://gitlab.com/IPTA/DR2"),
    "tempo2": _src(
        "tempo2 observatory file observatories.dat (ITRF positions of the radio telescopes) and its aliases",
        "tempo2 的台站文件 observatories.dat（射电望远镜的 ITRF 位置）及其别名表",
        "https://bitbucket.org/psrsoft/tempo2"),
    "iers": _src(
        "IERS Bulletin C leap-second table Leap_Second.dat (TAI − UTC)",
        "IERS C 公报闰秒表 Leap_Second.dat（TAI − UTC）",
        "https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat"),
    "jpl_horizons": _src(
        "JPL Horizons: the Earth's position relative to the solar-system barycentre (used only to number the "
        "pulses at the start of the pulsar fit)",
        "JPL Horizons：地球相对太阳系质心的位置（只在脉冲星拟合开始时用来给脉冲编号）",
        "https://ssd.jpl.nasa.gov/horizons/"),
}


# Terms and acknowledgements, checked 2026-12-25 (design 033, rule 3).
_TERMS = {
    "busch1838": dict(
        terms=_bi("Public domain: printed in 1838; the Internet Archive marks the scan NOT_IN_COPYRIGHT.",
                  "公有领域：1838 年印行；互联网档案馆把该扫描标为 NOT_IN_COPYRIGHT（不受版权保护）。"),
        terms_url="https://archive.org/details/reductionofobser00buscrich",
        ack=_bi("Transcribed from A. L. Busch, Reduction of the observations made by Bradley at Kew and Wansted…, "
                "Oxford University Press, 1838; scan: Internet Archive (University of California Libraries).",
                "转录自 A. L. Busch，《Bradley 在 Kew 与 Wansted 所作观测的归算》，牛津大学出版社，1838；"
                "扫描件：互联网档案馆（加州大学图书馆）。")),
    "lasco_helioviewer": dict(
        terms=_bi("SOHO data are open for use; NRL asks that the LASCO acknowledgement accompany any use of the data. "
                  "Helioviewer states no further terms. The frames themselves are not redistributed here, only our measurements.",
                  "SOHO 数据开放使用；美国海军研究实验室要求凡使用 LASCO 数据都附上其致谢。Helioviewer 未写其他条款。"
                  "这里不再分发图像本身，只发布我们的测量值。"),
        terms_url="https://lasco-www.nrl.navy.mil/content/retrieve/retrieve.html",
        ack=_bi("The SOHO/LASCO data used here are produced by a consortium of the Naval Research Laboratory (USA), "
                "Max-Planck-Institut fuer Aeronomie (Germany), Laboratoire d'Astronomie (France), and the University of "
                "Birmingham (UK). SOHO is a project of international cooperation between ESA and NASA. Frames obtained "
                "through Helioviewer (Müller et al. 2017, A&A 606, A10).",
                "本文所用 SOHO/LASCO 数据由美国海军研究实验室、德国马普高空物理研究所、法国天文实验室与英国伯明翰大学组成的联合体制作。"
                "SOHO 是欧空局与 NASA 的国际合作项目。图像经 Helioviewer 取得（Müller 等 2017，A&A 606, A10）。")),
    "masn01": dict(
        terms=_bi("No data terms are published; the site footer reads \"Copyright © 2021. All rights reserved.\" "
                  "The images are not redistributed here.",
                  "未公布数据条款；网站页脚写着 \"Copyright © 2021. All rights reserved.\"（版权所有）。这里不再分发图像。"),
        terms_url="https://mdallsky.astro.umd.edu/",
        ack=_bi("All-sky images: Maryland All-Sky Network camera MASN01, University of Maryland Astronomy Observatory "
                "(funded through a LaunchUMD initiative); raw images not redistributed.",
                "全天图像：马里兰全天网络相机 MASN01，马里兰大学天文台（由 LaunchUMD 计划资助）；原始图像不再分发。"),
        licence_note=_bi(
            "The MASN01 images are © University of Maryland (all rights reserved) and are not included. The values in "
            "this table are our own measurements read off those images; we claim no copyright in them and do not license "
            "them under CC BY 4.0. Use them with credit to MASN01, University of Maryland Astronomy Observatory, and to this study.",
            "MASN01 图像版权属马里兰大学（保留所有权利），本数据集不含这些图像。本表的数值是我们从这些图像上读出的测量值；"
            "我们不对其主张版权，也不以 CC BY 4.0 许可它们。使用时请注明 MASN01（马里兰大学天文台）与本研究。")),
    "sdo_hmi_jsoc": dict(
        terms=_bi("SDO data are released without restriction (CC0 at JSOC); derived products should be labelled as such.",
                  "SDO 数据不加限制地公开（JSOC 标为 CC0）；派生产品应标明是派生产品。"),
        terms_url="http://jsoc.stanford.edu/JSOC_Data_Policy.html",
        ack=_bi("Courtesy of NASA/SDO and the AIA and HMI science teams. The table is a value-added product of this study.",
                "感谢 NASA/SDO 以及 AIA 与 HMI 科学团队。本表是本研究的派生产品。")),
    "ipta_dr2": dict(
        terms=_bi("No licence file is given in the release; the IPTA asks that users cite the data-release paper.",
                  "数据发布中没有许可文件；IPTA 请使用者引用数据发布论文。"),
        terms_url="https://ipta4gw.org/data-release/",
        ack=_bi("IPTA Data Release 2: Perera et al. 2019, MNRAS 490, 4666 (doi:10.1093/mnras/stz2857, arXiv:1909.04534).",
                "IPTA 第二次数据发布：Perera 等 2019，MNRAS 490, 4666（doi:10.1093/mnras/stz2857，arXiv:1909.04534）。")),
    "tempo2": dict(
        terms=_bi("The repository carries the GNU GPL v3 text (COPYING); no separate terms are stated for its data files. "
                  "Only the telescope coordinates (facts) were used; no tempo2 file is redistributed here.",
                  "仓库附有 GNU GPL v3 文本（COPYING）；对其数据文件未另写条款。这里只用了望远镜坐标（事实数据），不再分发任何 tempo2 文件。"),
        terms_url="https://bitbucket.org/psrsoft/tempo2/raw/master/COPYING",
        ack=_bi("Observatory positions from tempo2 (Hobbs, Edwards & Manchester 2006, MNRAS 369, 655).",
                "台站位置取自 tempo2（Hobbs、Edwards 与 Manchester 2006，MNRAS 369, 655）。")),
    "iers": dict(
        terms=_bi("No licence or terms are stated in the file or on the IERS Earth Orientation Centre pages.",
                  "文件与 IERS 地球定向中心网页均未写许可或条款。"),
        terms_url="https://hpiers.obspm.fr/eoppc/eop/eopc04/readme",
        ack=_bi("Leap seconds: IERS Bulletin C, Leap_Second.dat, IERS Earth Orientation Centre, Paris Observatory.",
                "闰秒：IERS C 公报 Leap_Second.dat，IERS 地球定向中心，巴黎天文台。")),
    "jpl_horizons": dict(
        terms=_bi("No usage or redistribution terms are stated; JPL's Solar System Dynamics group asks for a citation. "
                  "Used only to number the pulses at the start of the fit, not published here.",
                  "未写使用或再分发条款；JPL 太阳系动力学组请求引用。这里只在拟合开始时用来给脉冲编号，不在此发布。"),
        terms_url="https://ssd.jpl.nasa.gov/about",
        ack=_bi("NASA/JPL Solar System Dynamics, Horizons system, https://ssd.jpl.nasa.gov (data retrieved 2026-12).",
                "NASA/JPL 太阳系动力学组，Horizons 系统，https://ssd.jpl.nasa.gov（2026 年 12 月取得）。")),
}
for _k, _v in _TERMS.items():
    SOURCES[_k].update(_v, checked="2026-12-25")

CITATION = r"""
@misc{astrolab_z11_2026,
  author       = {astrolab (sudoghut)},
  title        = {Zero-assumption {Z11}: sky geometry and time},
  year         = {2026},
  howpublished = {GitHub},
  url          = {https://github.com/sudoghut/astrolab/tree/main/studies/014-z11-sky-geometry-and-time}
}
"""

# ---------------------------------------------------------------- constants quoted from the study code
SCALE_W = 0.98886        # s3_bradley.SCALE_W, arcsec per micrometer division at Wanstead
SCALE_K = 0.992226       # s3_bradley.SCALE_K, at Kew
UC_PAGE_OFFSET = 33      # s3_bradley.UC_PAGE_OFFSET: printed page = UC scan index - 33


def _col(name, dtype, unit, en, zh):
    return (name, dtype, unit, _bi(en, zh))


# ================================================================ 1. Bradley's readings

def build_bradley_readings(results: Path) -> pd.DataFrame:
    t = _load(results, "bradley_table.json")
    a = _load(results, "aberration_loop.json")
    df = pd.DataFrame(t["rows"], columns=t["columns"])
    kappa_stars = set(a["stars"])
    out = pd.DataFrame({
        "star": df["star"],
        "site": df["site"],
        "uc_scan_page": df["page"].astype(int),
        "printed_page": (df["page"] - UC_PAGE_OFFSET).astype(int),
        "date": df["date"],
        "division": df["division"].astype(float),
        "seconds_arcsec": df["seconds"].astype(float),
        "s1": df["s1"].astype(int),
        "dot_step": df["dot_step"].astype(int),
        "s2": df["s2"].astype(int),
        "side_from": df["side_from"],
        "y_south_arcsec": df["y_south_arcsec"].astype(float),
        "t_obs_d_from_1737": df["t_obs_d_from_1737"].astype(float),
        "ocr_copy": df["source"],
        "votes": df["votes"].astype(int),
        "used_for_kappa": (df["site"] == "W") & df["star"].isin(kappa_stars),
    })
    return out


BRADLEY_READINGS = {
    "name": "bradley_readings",
    "title": _bi("Bradley's zenith-sector readings, 1726–1747 (transcribed)",
                 "布拉德雷的天顶扇形仪读数，1726–1747（转录）"),
    "summary": _bi(
        "Every reading of Table V of Busch's 1838 reduction of Bradley's observations: 1 941 readings of 23 stars "
        "near the zenith made with Bradley's sector at Wanstead (1727–1747) and 63 readings of γ Draconis made at "
        "Kew (1726–1727). Each row is one night's micrometer reading of one star, with the date, the signed "
        "southward offset from the arc dot at which the sector was set, the time of the star's culmination, and "
        "how the row was read. The yearly loop of about ±20″ in y_south_arcsec is the aberration of light.",
        "Busch 1838 年对布拉德雷观测的归算中表 V 的全部读数：布拉德雷在 Wanstead 用扇形仪对天顶附近 23 颗星的 "
        "1 941 个读数（1727–1747），以及在 Kew 对天龙座 γ 的 63 个读数（1726–1727）。每行是某一夜对某颗星的一次"
        "测微器读数，附日期、相对扇形仪所对准的弧上刻点的带符号向南偏移、该星上中天的时刻，以及这一行是怎样读出的。"
        "y_south_arcsec 中约 ±20″ 的周年小圈就是光行差。"),
    "used_in": _bi("sections 3.3 and 4.4", "第 3.3、4.4 节"),
    "sources": ["busch1838"],
    "preprocessing": [
        _bi("Raw and derived. The raw measurements are Bradley's: the date and the micrometer reading in divisions "
            "(dates New Style, as Busch states). Busch's 'Seconds' column is his own conversion of the division "
            "and serves only as a checksum. His other columns (precession, nutation, aberration, 'Sum', 'Reduced to "
            "1730': corrections computed from the theory of his day) are his model; their values are never used as data. The page images from HathiTrust were "
            "refused (HTTP 403), so the two Internet Archive scans replaced them.",
            "原始与派生。原始测量是布拉德雷的：日期与以格计的测微器读数（Busch 说明日期为新历）。Busch 的“Seconds”"
            "一栏是他自己对格数的换算，只用作校验。他的其他各栏（岁差、章动、光行差、“Sum”、“Reduced to 1730”，即按他那个时代的理论算出的改正）是他的"
            "模型，其数值从不作为数据使用。HathiTrust 拒绝提供页面图像（HTTP 403），因此改用 Internet Archive 的两份扫描。"),
        _bi("Parsing. In each scan's OCR word file (_djvu.xml) the rows of Table V are read from the heading of "
            "the Wanstead reduction to the 'CORRECTIONS' page; each heading 'Assuming P = …' starts the next star "
            "(23 Wanstead stars in Busch's order, then γ Draconis at Kew). From each row only the date and the "
            "first two numbers (division, seconds) are taken. Common OCR confusions (l→1, O→0, S→5, B→8 and "
            "similar) are tried as variants, and a (division, seconds) pair is accepted only if |division × scale − "
            "seconds| ≤ 0.025″, with scale = 0.98886″ per division at Wanstead (Bradley's calibration) and "
            "0.992226″ at Kew (from screw pitch and focal length, Busch p. 2).",
            "解析。在每份扫描的 OCR 文字文件（_djvu.xml）中，从 Wanstead 归算的标题读到“CORRECTIONS”一页为止；每个"
            "“Assuming P = …”标题开始下一颗星（先是按 Busch 顺序的 23 颗 Wanstead 星，再是 Kew 的天龙座 γ）。每行只取"
            "日期和前两个数（格数、角秒）。常见的 OCR 混淆（l→1、O→0、S→5、B→8 等）作为候选逐一尝试；只有满足 "
            "|格数 × 尺度 − 角秒| ≤ 0.025″ 的（格数，角秒）对才被接受，尺度在 Wanstead 为每格 0.98886″（布拉德雷的"
            "标定），在 Kew 为每格 0.992226″（由螺距与焦距得出，Busch 第 2 页）。"),
        _bi("Merging and voting. The rows of the two scans are aligned by sequence matching on (day, division). A row "
            "found in only one copy is kept and marked (ocr_copy = 'uc' or 'ox'); an Oxford-only row is kept only if "
            "its pair passes the check. Year and month are carried forward within each star's table. Each row's "
            "(division, seconds) is the pair most often given by three sources: the UC OCR, the Oxford OCR, and the "
            "distantreader text (where a pair counts if it appears as two consecutive numbers passing the same "
            "check); 'votes' is that count.",
            "合并与投票。两份扫描的行按（日，格数）做序列比对对齐。只在一份扫描中出现的行保留并标记（ocr_copy = "
            "“uc”或“ox”）；只见于牛津本的行，只有其数对通过校验才保留。年与月在每颗星的表内向下沿用。每行的（格数，"
            "角秒）取三个来源中出现最多的一对：加州本 OCR、牛津本 OCR、distantreader 文本（在该文本中，一对数作为相邻"
            "两个数出现并通过同一校验才算）；“votes”就是这个次数。"),
        _bi("Corrections and checks on the page images. Busch's printed corrections (p. 56) that touch the date, "
            "division or seconds are applied (seven: five to division or seconds, two to dates). Twenty-seven rows "
            "flagged by the checks were read on the UC page images: one division the OCR could not read was set "
            "(its seconds are then division × scale), 13 rows printed with a division and seconds that disagree, "
            "with no correction by Busch, were left out, and 13 were confirmed as printed. Rows with votes = 0 are "
            "the six whose pair was set by a correction or on the image. The result, 2 004 rows, gives every star "
            "Busch's own count of observations (his p. 11–12, column m) or one more (four stars).",
            "勘误与对照页面图像的核查。应用 Busch 印出的勘误（第 56 页）中涉及日期、格数或角秒的七条（五条改格数或角秒，"
            "两条改日期）。核查标出的 27 行在加州本页面图像上逐一查看：一行 OCR 读不出的格数据图像补上（其角秒取格数 × "
            "尺度）；13 行印出的格数与角秒互相矛盾且 Busch 没有更正，予以剔除；13 行确认与印刷一致。votes = 0 的六行就是"
            "数对由勘误或图像确定的行。结果为 2 004 行，每颗星的行数等于 Busch 自己给出的观测次数（他的第 11–12 页 m 栏），"
            "或多一行（四颗星）。"),
        _bi("Side of the arc dot. The printed division is unsigned: it is the star's distance from the 5′ dot of the "
            "arc at which the sector was set. The signs are taken from Busch's own arithmetic, 'Reduced to 1730' = "
            "s1 × seconds + 300″ × k + s2 × Sum: s2 (one per star) is the sign under which most rows close; for each "
            "row, (s1, k) with s1 = ±1 and k from −3 to 3 is the one choice that closes the addition within 0.02″ "
            "(side_from = 'exact', 1 968 rows); otherwise the best choice within 2″ with every other choice more "
            "than 15″ off ('loose', 24 rows); 12 rows whose last two columns neither OCR read were read on the "
            "images and accepted if the best choice missed by at most 25″ and every other by more than 4 times "
            "that plus 15″ ('image'). A dot step k ≠ 0 is allowed only where the star's exact rows show one: ζ UMa "
            "alone, 15 rows from 1740 on. The values of Busch's Sum decide only the signs; they never enter "
            "y_south_arcsec.",
            "刻点的哪一侧。印出的格数不带符号：它是星到扇形仪所对准的弧上 5′ 刻点的距离。符号取自 Busch 自己的算术，"
            "“Reduced to 1730” = s1 × 角秒 + 300″ × k + s2 × Sum：s2（每颗星一个）取使多数行算式闭合的符号；对每一行，"
            "在 s1 = ±1、k 从 −3 到 3 中，取唯一使加法在 0.02″ 内闭合的（s1, k）（side_from = “exact”，1 968 行）；否则取"
            "2″ 以内的最佳选择，且其他每种选择都偏离 15″ 以上（“loose”，24 行）；两份 OCR 都没读出最后两栏的 12 行在图像上"
            "读取，最佳选择偏离不超过 25″、其他每种都超过其 4 倍加 15″ 时接受（“image”）。只有在该星的 exact 行显示换点时"
            "才允许 k ≠ 0：只有大熊座 ζ，1740 年起 15 行。Busch 的 Sum 数值只决定符号，从不进入 y_south_arcsec。"),
        _bi("Offset. y_south_arcsec = s2 × (s1 × division × scale + 300″ × dot_step), rounded to 0.001″. The common "
            "sign is set by Busch's example on p. 3: γ Draconis, with s2 = s1 = +1, is south of its dot by the "
            "reading.",
            "偏移。y_south_arcsec = s2 × (s1 × 格数 × 尺度 + 300″ × dot_step)，取到 0.001″。共同的符号按 Busch 第 3 页的"
            "例子确定：天龙座 γ 的 s2 = s1 = +1，按读数位于其刻点以南。"),
        _bi("Time of the reading (a model). t_obs_d_from_1737 is the time of the star's culmination in days from "
            "1737-01-01 0h. The Sun's right ascension is taken as λ₀ + 360° t / P, a uniform turn, with P = "
            "365.3351 d from this study's LASCO closure (table lasco_year_closure) and λ₀ = 202.72° estimated from "
            "the dates alone (the stars were observed at night, so on average a culmination fell near midnight); the "
            "star's right ascension for 1730 is Busch's (p. 6; the Kew rows use γ Draconis). The astronomers' day "
            "(noon to noon) is used, because it gives the smaller χ² in the fit (879.97 against 880.67 for the "
            "civil day). Moving P by one day moves κ by at most 0.005″. Two dates printed with a half day carry the "
            "suffix '.5' and add 0.5 d.",
            "读数的时刻（一个模型）。t_obs_d_from_1737 是该星上中天的时刻，以从 1737-01-01 0 时起的天数计。太阳赤经取为 "
            "λ₀ + 360° t / P（匀速转动），其中 P = 365.3351 天，来自本研究的 LASCO 闭合（表 lasco_year_closure），λ₀ = "
            "202.72° 只由日期估计（这些星都在夜间观测，平均而言上中天落在午夜附近）；星的赤经取 Busch 给出的 1730 年值"
            "（第 6 页；Kew 的行用天龙座 γ 的）。采用天文日（正午到正午），因为它在拟合中给出较小的 χ²（879.97，民用日为 "
            "880.67）。P 改变一天，κ 至多改变 0.005″。两个印成半日的日期带后缀“.5”，并加 0.5 天。"),
        _bi("used_for_kappa marks the 880 Wanstead readings of the seven stars that enter the fit of the constant of "
            "aberration κ (table bradley_stars): stars whose heading declination (90° minus Busch's assumed polar "
            "distance P) lies within 3° of the zenith declination estimated from the data, φ̂ = 51.779°, with at "
            "least 40 usable readings: τ Per, α Per, γ Per, 35 Cam, η UMa, β Dra and γ Dra. None of the 880 was "
            "clipped in the fit.",
            "used_for_kappa 标出进入光行差常数 κ 拟合（表 bradley_stars）的七颗星在 Wanstead 的 880 个读数：标题赤纬"
            "（90° 减 Busch 假定的极距 P）离由数据估计的天顶赤纬 φ̂ = 51.779° 在 3° 以内，且可用读数至少 40 个的星：英仙座 "
            "τ、英仙座 α、英仙座 γ、鹿豹座 35、大熊座 η、天龙座 β 与天龙座 γ。拟合中这 880 个读数无一被剔除。"),
    ],
    "columns": [
        _col("star", "string", "—",
             "Star, as named in Busch's Table V (Bayer or Flamsteed designation with the constellation abbreviated, "
             "e.g. 'gamma Dra'); 'Kew gamma Dra' is the Kew series.",
             "星名，按 Busch 表 V（拜耳或弗兰斯蒂德命名，星座缩写，如“gamma Dra”）；“Kew gamma Dra”是 Kew 的系列。"),
        _col("site", "string", "—", "W = Wanstead (Bradley's sector); K = Kew (Molyneux's instrument).",
             "W = Wanstead（布拉德雷的扇形仪）；K = Kew（莫利纽克斯的仪器）。"),
        _col("uc_scan_page", "int", "—",
             "Page index (leaf) of the University of California scan on the Internet Archive where the row is.",
             "该行在 Internet Archive 加州大学藏本扫描中的页序号（叶）。"),
        _col("printed_page", "int", "—", "Busch's printed page number (uc_scan_page − 33).",
             "Busch 原书的印刷页码（uc_scan_page − 33）。"),
        _col("date", "string", "—",
             "Date of observation, New Style, as YYYY-MM-DD; the suffix '.5' marks a date printed with a half day "
             "(2 rows).",
             "观测日期，新历，格式 YYYY-MM-DD；后缀“.5”表示印成半日的日期（2 行）。"),
        _col("division", "float", "division",
             "Micrometer reading as printed (after Busch's corrections), unsigned, in divisions of the screw.",
             "印出的测微器读数（已按 Busch 勘误改正），不带符号，以螺旋的格数计。"),
        _col("seconds_arcsec", "float", "arcsec",
             "Busch's 'Seconds' column: the division converted with the instrument's scale (Wanstead 0.98886″, Kew "
             "0.992226″ per division); our checksum of the transcription.",
             "Busch 的“Seconds”栏：用仪器尺度把格数换成角秒（Wanstead 每格 0.98886″，Kew 每格 0.992226″）；我们用作转录的校验。"),
        _col("s1", "int", "—",
             "+1 or −1 per row: which side of the arc dot the star was on (−1 where the reading folds back through "
             "zero).",
             "每行 +1 或 −1：星在刻点的哪一侧（读数穿过零而折回处为 −1）。"),
        _col("dot_step", "int", "—",
             "k: the number of 5′ (300″) arc dots between the dot used that night and the table's reference dot; "
             "non-zero only for ζ UMa from 1740.",
             "k：当夜所用刻点与该表参考刻点之间相隔的 5′（300″）刻点数；只有大熊座 ζ 自 1740 年起不为零。"),
        _col("s2", "int", "—", "+1 or −1 per star: Busch's sign for the star's table.",
             "每颗星 +1 或 −1：Busch 对该星之表的符号。"),
        _col("side_from", "string", "—",
             "How s1 and dot_step were decided: 'exact' (Busch's addition closes within 0.02″), 'loose' (within 2″, "
             "all others beyond 15″), 'image' (his last two columns read on the page image).",
             "s1 与 dot_step 怎样确定：“exact”（Busch 的加法在 0.02″ 内闭合）、“loose”（2″ 以内，其他都超过 15″）、"
             "“image”（他的最后两栏在页面图像上读取）。"),
        _col("y_south_arcsec", "float", "arcsec",
             "Southward offset of the star from the table's reference dot: s2 × (s1 × division × scale + 300″ × "
             "dot_step). The quantity fitted for κ.",
             "星相对该表参考刻点的向南偏移：s2 × (s1 × 格数 × 尺度 + 300″ × dot_step)。拟合 κ 时用的量。"),
        _col("t_obs_d_from_1737", "float", "d",
             "Time of the star's culmination in days from 1737-01-01 0h (astronomers' day; see preprocessing for "
             "the model of the Sun's right ascension used to place it within the day).",
             "该星上中天的时刻，以从 1737-01-01 0 时起的天数计（天文日；把它放进一天之内所用的太阳赤经模型见预处理）。"),
        _col("ocr_copy", "string", "—",
             "Which scan contained the row: 'both', 'uc' (University of California copy only) or 'ox' (Oxford copy "
             "only).",
             "哪份扫描中有这一行：“both”（两份都有）、“uc”（只有加州大学藏本）或“ox”（只有牛津藏本）。"),
        _col("votes", "int", "—",
             "How many of the three sources (UC OCR, Oxford OCR, distantreader text) gave the accepted (division, "
             "seconds) pair; 0 where it was set by Busch's corrections or on the page image.",
             "三个来源（加州本 OCR、牛津本 OCR、distantreader 文本）中给出被接受的（格数，角秒）对的个数；由 Busch "
             "勘误或页面图像确定的为 0。"),
        _col("used_for_kappa", "bool", "—",
             "True for the 880 Wanstead readings of the seven stars used in the fit of κ.",
             "进入 κ 拟合的七颗星在 Wanstead 的 880 个读数为 True。"),
    ],
    "questions": [
        _bi("Plot y_south_arcsec against t_obs_d_from_1737 for gamma Dra. Remove a straight line and fit a sine with "
            "a period of one year: what amplitude do you get, and how does it compare with the 20.05″ of the "
            "common fit?",
            "画出天龙座 γ 的 y_south_arcsec 随 t_obs_d_from_1737 的变化。减去一条直线后拟合周期一年的正弦：振幅是多少？"
            "与共同拟合的 20.05″ 相比如何？"),
        _bi("Compare the phase of the yearly wave for stars of different right ascension (e.g. tau Per, eta UMa, "
            "gamma Dra). How many days apart are their maxima, and why?",
            "比较不同赤经的星（如英仙座 τ、大熊座 η、天龙座 γ）的周年波相位。它们的极大相隔多少天？为什么？"),
        _bi("Count readings per month over all years. In which season did Bradley observe each star, and what does "
            "that say about when it culminated at night?",
            "按月份统计所有年份的读数。布拉德雷在哪个季节观测每颗星？这说明它在夜里什么时候上中天？"),
        _bi("Fit the Kew series (site == 'K') alone and compare its yearly amplitude with Wanstead's gamma Dra.",
            "单独拟合 Kew 的系列（site == 'K'），把它的周年振幅与 Wanstead 的天龙座 γ 比较。"),
    ],
    "build": build_bradley_readings,
}


# ================================================================ 2. per-star kappa

def build_bradley_stars(results: Path) -> pd.DataFrame:
    a = _load(results, "aberration_loop.json")
    kap = a["kappa"]
    rows = []
    for p in a["per_star"]:
        rows.append({"star": p["name"], "busch_table_index": int(p["star"]), "n_readings": int(p["n"]),
                     "kappa_s_arcsec": p["kappa"], "sigma_kappa_s_arcsec": p["sigma"], "chi2_nu": p["chi2_nu"],
                     "kappa_s_minus_kappa_arcsec": p["kappa"] - kap, "limit_arcsec": p["limit"],
                     "passes": bool(p["pass"])})
    return pd.DataFrame(rows)


BRADLEY_STARS = {
    "name": "bradley_stars",
    "title": _bi("Each star's own constant of aberration κ_s (Wanstead)",
                 "每颗星自己的光行差常数 κ_s（Wanstead）"),
    "summary": _bi(
        "For the seven Wanstead stars of the κ fit, the radius of the yearly aberration loop fitted to that star "
        "alone (κ_s), with the common law held at the joint fit of all 880 readings (κ = 20.053″ ± 0.057″). The "
        "test that one law fits every star is that each κ_s lies within its limit 5σ_s + δ_κ of κ.",
        "对进入 κ 拟合的七颗 Wanstead 星，只用该星拟合得到的周年光行差小圈半径（κ_s），共同规律固定在全部 880 个读数的"
        "联合拟合（κ = 20.053″ ± 0.057″）。“同一个规律适用于每颗星”的检验是：每个 κ_s 离 κ 不超过其界限 5σ_s + δ_κ。"),
    "used_in": _bi("section 3.3", "第 3.3 节"),
    "sources": ["busch1838"],
    "preprocessing": [
        _bi("Input: the 880 rows of bradley_readings with used_for_kappa = True (y_south_arcsec against "
            "t_obs_d_from_1737). Every number in this table is our fit, not a measurement.",
            "输入：bradley_readings 中 used_for_kappa = True 的 880 行（y_south_arcsec 对 t_obs_d_from_1737）。本表每个数"
            "都是我们的拟合结果，不是测量值。"),
        _bi("Common fit (model, README 4.7 S3 with amendment 5d). For star s: y = c_s + Δ_p + a_s t + b_s t² + "
            "N_s(t) + H_s(t) + κ ê_s·u(t) + τ_s J(t). Δ_p is one collimation offset per Busch period (1727–1731, "
            "1732–1735, 1736–1740, 1741–1747; the first is 0); N_s is a long-period sinusoid with one period common "
            "to all stars, free between 10 and 30 years (fitted 5 915.6 d); H_s a free half-year sinusoid; u(t) a "
            "unit circle of free period P_Y in a plane whose pole is free (two angles); ê_s the northward unit "
            "vector at the star from its 1730 position (Busch p. 6); τ_s = tan z_s and J(t) a yearly sinusoid of "
            "free amplitude and phase (refraction). A yearly instrument term common to all stars was dropped before "
            "any reading was fitted, because the identifiability test on the dates alone failed (worst σ(κ) = "
            "0.261″ > 0.2″ and |corr| = 0.931 > 0.9).",
            "共同拟合（模型，README 4.7 S3 与修订 5d）。对星 s：y = c_s + Δ_p + a_s t + b_s t² + N_s(t) + H_s(t) + "
            "κ ê_s·u(t) + τ_s J(t)。Δ_p 是按 Busch 时期（1727–1731、1732–1735、1736–1740、1741–1747；第一期为 0）各一个的"
            "准直偏移；N_s 是长周期正弦，周期为各星共用、在 10 到 30 年之间自由（拟合得 5 915.6 天）；H_s 是自由的半年正弦；"
            "u(t) 是周期 P_Y 自由的单位圆，所在平面的极自由（两个角）；ê_s 是由星的 1730 年位置（Busch 第 6 页）得到的向北"
            "单位矢量；τ_s = tan z_s，J(t) 是振幅与相位自由的周年正弦（大气折射）。所有星共有的周年仪器项在拟合任何读数之前"
            "就去掉了，因为只用日期做的可辨识性检验未通过（最坏 σ(κ) = 0.261″ > 0.2″，|相关| = 0.931 > 0.9）。"),
        _bi("Weights and clipping: an unweighted fit, weights from each period's scatter, a refit, one clip of "
            "points beyond 5 × 1.4826 × the median absolute deviation (none clipped), weights again, final fit. "
            "Result: κ = 20.053″ ± 0.057″, P_Y = 365.278 ± 0.051 d, χ²_ν = 1.07.",
            "权重与剔除：先做不加权拟合，再由每个时期的离散定权、重拟合，剔除一次超过 5 × 1.4826 × 中位绝对偏差的点"
            "（无一被剔除），再次定权，最终拟合。结果：κ = 20.053″ ± 0.057″，P_Y = 365.278 ± 0.051 天，χ²_ν = 1.07。"),
        _bi("Per star: κ_s is fitted with that star's own terms (mean, a, b, the long-period and half-year sine and "
            "cosine) refitted and every common parameter (pole, P_Y, long period, collimation offsets, refraction) "
            "held at the common fit. σ_s is from the covariance, scaled by √χ²_ν when χ²_ν > 1.",
            "逐星：拟合 κ_s 时重新拟合该星自己的各项（均值、a、b、长周期与半年项的正弦和余弦），所有共同参数（极、P_Y、"
            "长周期、准直偏移、折射）固定在共同拟合的值。σ_s 取自协方差，χ²_ν > 1 时乘以 √χ²_ν。"),
        _bi("Limit: 5σ_s + δ_κ with the floor δ_κ = 4.798″ (the difference of the two halves 1727–1737 and 1738–1747, "
            "4.738″, plus 0.06″ for annual nutation not modelled; the star-to-star scatter and the right-ascension "
            "shift terms are zero). passes = |κ_s − κ| ≤ limit.",
            "界限：5σ_s + δ_κ，下限 δ_κ = 4.798″（前后两半 1727–1737 与 1738–1747 之差 4.738″，加上未建模的周年章动 0.06″；"
            "星与星之间的散布项与赤经平移项都为零）。passes = |κ_s − κ| ≤ 界限。"),
    ],
    "columns": [
        _col("star", "string", "—", "Star name, as in bradley_readings.", "星名，与 bradley_readings 相同。"),
        _col("busch_table_index", "int", "—", "Position of the star's table in Busch's Table V, counted from 0.",
             "该星之表在 Busch 表 V 中的位置，从 0 数起。"),
        _col("n_readings", "int", "—", "Number of readings of the star in the fit.", "该星进入拟合的读数个数。"),
        _col("kappa_s_arcsec", "float", "arcsec", "κ_s: the star's own constant of aberration (fit).",
             "κ_s：该星自己的光行差常数（拟合值）。"),
        _col("sigma_kappa_s_arcsec", "float", "arcsec", "1σ uncertainty of κ_s.", "κ_s 的 1σ 不确定度。"),
        _col("chi2_nu", "float", "—", "Reduced χ² of the star's own fit.", "该星自身拟合的约化 χ²。"),
        _col("kappa_s_minus_kappa_arcsec", "float", "arcsec", "κ_s minus the common κ = 20.053″.",
             "κ_s 减去共同的 κ = 20.053″。"),
        _col("limit_arcsec", "float", "arcsec", "Allowed distance from κ: 5σ_s + δ_κ (δ_κ = 4.798″).",
             "允许离 κ 的距离：5σ_s + δ_κ（δ_κ = 4.798″）。"),
        _col("passes", "bool", "—", "True if |κ_s − κ| ≤ limit.", "|κ_s − κ| ≤ 界限时为 True。"),
    ],
    "questions": [
        _bi("Compute the weighted mean of kappa_s_arcsec with weights 1/σ². Is it close to the common κ = 20.053″?",
            "以 1/σ² 为权计算 kappa_s_arcsec 的加权平均。它接近共同的 κ = 20.053″ 吗？"),
        _bi("Divide kappa_s_minus_kappa_arcsec by sigma_kappa_s_arcsec. Is the scatter of these ratios larger than "
            "1, i.e. do the stars disagree beyond their own errors?",
            "把 kappa_s_minus_kappa_arcsec 除以 sigma_kappa_s_arcsec。这些比值的离散大于 1 吗？也就是说，星与星之间的差异"
            "是否超出各自的误差？"),
        _bi("How does σ_s scale with n_readings? Is it close to 1/√n?",
            "σ_s 怎样随 n_readings 变化？接近 1/√n 吗？"),
    ],
    "build": build_bradley_stars,
}


# ================================================================ 3. LASCO frames

def _lasco_time(name: str) -> pd.Timestamp:
    y, mo, d, h, mi, s, ms = map(int, re.match(r"(\d{4})_(\d\d)_(\d\d)__(\d\d)_(\d\d)_(\d\d)_(\d{3})", name).groups())
    return pd.Timestamp(year=y, month=mo, day=d, hour=h, minute=mi, second=s, microsecond=ms * 1000)


def build_lasco_frames(results: Path) -> pd.DataFrame:
    s = _load(results, "sun_motion.json")
    res = s["lambda_fit"]["resid_arcsec"]
    grp = s["geometry"]["group_of_frame"]
    rows = []
    for i, f in enumerate(s["frames"]):
        rows.append({
            "frame": i, "date_scheduled": pd.Timestamp(f["date"]).date(), "date_used": pd.Timestamp(f["day"]).date(),
            "file_name": f["name"], "time_utc": _lasco_time(f["name"]), "t_d": f["t_d"],
            "occulter_x_px": f["occulter"][0], "occulter_y_px": f["occulter"][1], "occulter_r_px": f["occulter"][2],
            "occulter_fit_rms_px": f["occ_fit_rms_px"], "n_sources": int(f["n_stars"]), "pylon_deg": f["pylon_deg"],
            "flipped": bool(f["flipped"]), "crota_header_deg": f["crota_audit"], "filter": f["filter"],
            "lambda_deg": f["lambda_deg"], "beta_arcsec": f["beta_arcsec"], "lambda_resid_arcsec": res[i],
            "geometry_group": int(grp[i])})
    return pd.DataFrame(rows)


LASCO_FRAMES = {
    "name": "lasco_frames",
    "title": _bi("The Sun among the stars: one row per LASCO C3 frame, 2020–2021",
                 "太阳在恒星之间：每幅 LASCO C3 图像一行，2020–2021"),
    "summary": _bi(
        "One hundred SOHO/LASCO C3 frames, one every four days from 2020-01-01 to 2021-01-31. For each frame: the "
        "time, the occulter's centre and radius measured in the image (our stand-in for the Sun's centre), the "
        "number of point sources found, the roll state read from the occulter pylon, and the Sun's position along "
        "and across its yearly path among the stars (λ, β) after all frames were tied together through their "
        "common stars. λ advances by 360° in one sidereal year.",
        "100 幅 SOHO/LASCO C3 图像，2020-01-01 至 2021-01-31 每四天一幅。每幅给出：时刻；在图像中测得的遮光板中心与半径"
        "（我们用它代表太阳中心）；找到的点源个数；由遮光板支架读出的滚转状态；以及所有图像通过共同的恒星连在一起之后，"
        "太阳沿其周年路径与垂直于路径的位置（λ、β）。一个恒星年里 λ 前进 360°。"),
    "used_in": _bi("section 3.2", "第 3.2 节"),
    "sources": ["lasco_helioviewer"],
    "preprocessing": [
        _bi("Frames. For 100 dates every 4 days from 2020-01-01, the Helioviewer directory of that day is listed and "
            "the frame nearest 12:00 UTC is taken; if none is within 12 h, the next day is tried, up to 3 days "
            "(2020-06-25 became 2020-06-27). All 100 are clear-filter frames. They are quicklook (level 0.5) images "
            "that Helioviewer has rescaled, compressed to JPEG2000 and turned so that solar north is up, using the "
            "roll in the header; that turning is a model inside the processed data. The header's WCS (CRPIX, CROTA, "
            "CDELT) is not used; CROTA is kept only as an audit column.",
            "图像。从 2020-01-01 起每 4 天一个日期，共 100 个；列出 Helioviewer 当天的目录，取最接近 12:00 UTC 的一幅；"
            "12 小时内没有就试下一天，至多 3 天（2020-06-25 改为 2020-06-27）。100 幅都是 clear 滤光片图像。它们是快视"
            "（0.5 级）图像，Helioviewer 已重新缩放、压缩为 JPEG2000，并按头部的滚转角转到太阳北向上；这种转动是处理后"
            "数据中自带的模型。头部的 WCS（CRPIX、CROTA、CDELT）不使用；CROTA 只作为审计列保留。"),
        _bi("Occulter (raw image measurement). The dark disc (pixels ≤ 0.5) around the image centre, within 140 px "
            "of (512, 512), is labelled; a circle is fitted to its edge pixels, four times, keeping edge pixels "
            "within 2 px of the circle (this also drops the pylon). The centre is our proxy for the Sun's centre; "
            "occulter_fit_rms_px is the rms of the kept edge pixels about the circle.",
            "遮光板（原始图像测量）。标记图像中心附近、离 (512, 512) 140 像素以内的暗盘（像素值 ≤ 0.5）；对其边缘像素拟合"
            "圆，共四次，每次只保留离圆 2 像素以内的边缘像素（这同时去掉了支架）。圆心是我们对太阳中心的代用量；"
            "occulter_fit_rms_px 是保留的边缘像素相对圆的均方根。"),
        _bi("Point sources. Background = median in a 15 px box; noise = 1.4826 × the median absolute deviation in "
            "the same box. Local peaks at least 8σ above it are kept if they are at least 12 px inside the non-zero "
            "area, outside 1.25 × the occulter radius, not on bright corona (background at most 3σ above the radial "
            "median profile), and unsaturated (< 255); the brightest 300 are centred by a 2-D Gaussian fit in a 7 × "
            "7 box and kept if the width is below 2.5 px. n_sources counts them (most frames reach the cap of 300).",
            "点源。背景为 15 像素方框内的中位数；噪声为同一方框内 1.4826 × 中位绝对偏差。高出背景至少 8σ 的局部峰值，"
            "若离非零区域边缘至少 12 像素、在遮光板半径的 1.25 倍以外、不在明亮的日冕结构上（背景不超过径向中位轮廓 3σ）"
            "且未饱和（< 255），则保留；最亮的 300 个用 7 × 7 方框内的二维高斯拟合定中心，宽度小于 2.5 像素才保留。"
            "n_sources 是其个数（多数图像达到 300 的上限）。"),
        _bi("Roll state. pylon_deg is the direction of the occulter's pylon (the zero-valued arm that turns with the "
            "spacecraft): the peak of the angular histogram (72 bins) of pixels ≤ 2 between 1.3 × the occulter "
            "radius and 400 px, refined by a circular mean. flipped = the pylon differs from frame 0's by more than "
            "90°.",
            "滚转状态。pylon_deg 是遮光板支架（随航天器转动、像素值为零的臂）的方向：在遮光板半径的 1.3 倍到 400 像素之间，"
            "像素值 ≤ 2 的像素的角度直方图（72 格）的峰，再用圆周平均细化。flipped 表示支架方向与第 0 帧相差超过 90°。"),
        _bi("Tying frames together (our fit). Stars are matched between frames (table lasco_pairs). Then the "
            "attitudes of all 100 frames, one radial distortion (centre and k₁) and the pixel scale are fitted in "
            "one bundle adjustment to 7 501 matched star pairs (75 clipped at 5σ; rms 0.236 px): a star's direction "
            "in frame a, turned by the two attitudes, must land on the same star in frame b (gnomonic projection). "
            "Frame 0 fixes the gauge; the scale, 57.0685″ per px, is fixed by the path closing on itself after a "
            "year, not by the header.",
            "把各帧连在一起（我们的拟合）。在帧与帧之间匹配恒星（表 lasco_pairs）。然后在一次整体平差中，对 7 501 个匹配的"
            "星对（5σ 剔除 75 个；均方根 0.236 像素）同时拟合 100 幅图像的姿态、一个径向畸变（中心与 k₁）和像元角尺度："
            "一颗星在 a 帧中的方向，经两帧的姿态转换后，必须落在 b 帧中同一颗星上（心射投影）。第 0 帧固定规范；尺度每像素 "
            "57.0685″ 由路径在一年后自行闭合来确定，而不是取自头部。"),
        _bi("λ and β (our fit). The occulter centre of each frame is carried through the fitted distortion and scale "
            "and turned by the frame's attitude. One great circle is fitted (least squares on the latitudes) to "
            "frames 0–91 (one turn); beta_arcsec is each frame's latitude from it, before any half-year term; "
            "lambda_deg is the longitude along it from frame 0, unwrapped and signed so that it increases.",
            "λ 与 β（我们的拟合）。每帧的遮光板中心经拟合的畸变与尺度换成方向，再按该帧的姿态转动。对第 0–91 帧（一圈）"
            "拟合一个大圆（对纬度做最小二乘）；beta_arcsec 是每帧离这个大圆的纬度，未扣除任何半年项；lambda_deg 是沿大圆从"
            "第 0 帧起的经度，已展开，并取使其增加的符号。"),
        _bi("Residual (our fit). lambda_resid_arcsec is the residual of λ(t) = λ₀ + 2π t / P + a₁ cos(2π t / P) + "
            "b₁ sin(2π t / P) + A sin(2π t / P_sa + φ) fitted to all 100 frames with P free (365.280 ± 0.016 d) and "
            "P_sa free between 150 and 200 d (179.6 d; this term stands for both the Sun's own half-year term and "
            "SOHO's halo orbit, which one year cannot separate); rms 47″. geometry_group is the quarter of 2020 (t_d "
            "÷ 91.5 d, the last 8 frames of 2021 forming group 4) used in the test that the scale and distortion "
            "stay steady.",
            "残差（我们的拟合）。lambda_resid_arcsec 是 λ(t) = λ₀ + 2π t / P + a₁ cos(2π t / P) + b₁ sin(2π t / P) + "
            "A sin(2π t / P_sa + φ) 对全部 100 帧拟合的残差，P 自由（365.280 ± 0.016 天），P_sa 在 150 到 200 天之间自由"
            "（179.6 天；这一项同时代表太阳自身的半年项与 SOHO 的晕轨道，一年的数据无法把两者分开）；均方根 47″。"
            "geometry_group 是 2020 年的季度（t_d ÷ 91.5 天，2021 年最后 8 帧为第 4 组），用于检验尺度与畸变是否稳定。"),
    ],
    "columns": [
        _col("frame", "int", "—", "Frame index, 0–99, in time order.", "帧序号，0–99，按时间顺序。"),
        _col("date_scheduled", "date", "—", "Scheduled date (every 4 days from 2020-01-01).",
             "计划日期（从 2020-01-01 起每 4 天）。"),
        _col("date_used", "date", "—", "Date of the frame actually used (differs once: 2020-06-25 → 2020-06-27).",
             "实际所用图像的日期（只有一次不同：2020-06-25 → 2020-06-27）。"),
        _col("file_name", "string", "—", "Helioviewer JPEG2000 file name.", "Helioviewer JPEG2000 文件名。"),
        _col("time_utc", "datetime", "—", "Observation time from the file name (UTC).", "由文件名得到的观测时刻（UTC）。"),
        _col("t_d", "float", "d", "Days since frame 0 (2020-01-01 11:54:07.595 UTC).",
             "自第 0 帧（2020-01-01 11:54:07.595 UTC）起的天数。"),
        _col("occulter_x_px", "float", "px", "x of the occulter centre in the image.", "遮光板中心在图像中的 x。"),
        _col("occulter_y_px", "float", "px", "y of the occulter centre in the image.", "遮光板中心在图像中的 y。"),
        _col("occulter_r_px", "float", "px", "Radius of the occulter's shadow.", "遮光板阴影的半径。"),
        _col("occulter_fit_rms_px", "float", "px", "rms of the edge pixels about the fitted circle.",
             "边缘像素相对拟合圆的均方根。"),
        _col("n_sources", "int", "—", "Point sources kept in the frame (at most 300).", "该帧保留的点源数（至多 300）。"),
        _col("pylon_deg", "float", "deg", "Direction of the occulter pylon in the image, from +x towards +y.",
             "遮光板支架在图像中的方向，从 +x 量向 +y。"),
        _col("flipped", "bool", "—", "Roll state: True if the pylon points more than 90° away from frame 0's.",
             "滚转状态：支架方向与第 0 帧相差超过 90° 时为 True。"),
        _col("crota_header_deg", "float", "deg", "The header's CROTA roll angle; audit only, not used.",
             "头部的 CROTA 滚转角；只作审计，未使用。"),
        _col("filter", "string", "—", "Filter from the header (all 'Clear').", "头部记录的滤光片（全部为“Clear”）。"),
        _col("lambda_deg", "float", "deg", "The Sun's longitude along its fitted great circle, from frame 0, unwrapped.",
             "太阳沿拟合大圆的经度，从第 0 帧起，已展开。"),
        _col("beta_arcsec", "float", "arcsec", "The Sun's latitude from the fitted great circle (no half-year term removed).",
             "太阳离拟合大圆的纬度（未扣除半年项）。"),
        _col("lambda_resid_arcsec", "float", "arcsec", "Residual of the λ(t) fit described in the preprocessing.",
             "预处理中所述 λ(t) 拟合的残差。"),
        _col("geometry_group", "int", "—", "Quarter group used in the image-geometry test (0–4).",
             "成像几何检验所用的季度分组（0–4）。"),
    ],
    "questions": [
        _bi("Fit a straight line to lambda_deg against t_d over the first 92 frames. How many days does the Sun take "
            "to cover 360° at that rate? Compare with the closure value 365.335 d.",
            "对前 92 帧的 lambda_deg 随 t_d 拟合直线。按这个速率，太阳走完 360° 要多少天？与闭合值 365.335 天比较。"),
        _bi("Take day-to-day differences of lambda_deg divided by the differences of t_d. When in the year is the Sun "
            "fastest among the stars, and when slowest? What is the ratio?",
            "取 lambda_deg 的逐帧差除以 t_d 的逐帧差。一年中太阳在恒星之间什么时候最快、什么时候最慢？比值是多少？"),
        _bi("Plot beta_arcsec against t_d. Fit a sinusoid with a period between 150 and 200 days: what period and "
            "amplitude do you find?",
            "画出 beta_arcsec 随 t_d 的变化。拟合周期在 150 到 200 天之间的正弦：得到什么周期和振幅？"),
        _bi("Do occulter_x_px and lambda_resid_arcsec correlate? What does that suggest about the occulter as a proxy "
            "for the Sun?",
            "occulter_x_px 与 lambda_resid_arcsec 相关吗？这说明用遮光板代表太阳有什么问题？"),
    ],
    "build": build_lasco_frames,
}


# ================================================================ 4. LASCO pairs

def build_lasco_pairs(results: Path) -> pd.DataFrame:
    s = _load(results, "sun_motion.json")
    day = [pd.Timestamp(f["day"]).date() for f in s["frames"]]
    rows = []
    for p in s["pairs"]:
        a, b = int(p["a"]), int(p["b"])
        kind = {1: "consecutive", 2: "two_apart"}.get(b - a, "year_apart")
        st = p["step_px"] or [float("nan"), float("nan")]
        rows.append({"frame_a": a, "frame_b": b, "kind": kind, "date_a": day[a], "date_b": day[b], "dt_d": p["dt_d"],
                     "n_matched": int(p["n"]), "n_clipped": int(p["n_clipped"]), "rms_px": p["rms_px"],
                     "rot_deg": p["rot_deg"], "scale": p["scale"], "sun_step_x_px": st[0], "sun_step_y_px": st[1]})
    return pd.DataFrame(rows)


LASCO_PAIRS = {
    "name": "lasco_pairs",
    "title": _bi("LASCO C3 frame pairs matched on their common stars",
                 "按共同恒星匹配的 LASCO C3 图像对"),
    "summary": _bi(
        "Every pair of LASCO C3 frames whose star fields were matched: all 99 neighbours (4 days apart), 97 pairs "
        "8 days apart, and 22 pairs about a year apart. For each pair: how many stars matched, the fitted "
        "similarity transform (rotation and scale), its rms, and for neighbours the Sun's step among the stars in "
        "pixels. These pairs are what the bundle adjustment of lasco_frames was fitted to.",
        "所有星场被匹配的 LASCO C3 图像对：全部 99 对相邻帧（相隔 4 天）、97 对相隔 8 天的帧，以及 22 对相隔约一年的帧。"
        "每对给出：匹配了多少颗星、拟合的相似变换（转角与尺度）及其均方根，以及对相邻帧给出太阳在恒星之间移动的一步"
        "（像素）。lasco_frames 的整体平差就是对这些帧对拟合的。"),
    "used_in": _bi("section 3.2", "第 3.2 节"),
    "sources": ["lasco_helioviewer"],
    "preprocessing": [
        _bi("Input: the point sources of each frame (lasco_frames, step 'Point sources'). All values here are our "
            "fits on star pixel positions.",
            "输入：每帧的点源（lasco_frames 的“点源”一步）。这里的所有数值都是我们对恒星像素位置的拟合。"),
        _bi("Matching by vote. For two frames, every star pair is compared over rotations about (512, 512) from −3° to "
            "+3° in 0.25° steps (and the same about a half turn), with shifts binned at 8 px (two bin offsets). The "
            "winning cell, if it has at least 8 votes, seeds a similarity transform (shift, rotation, common scale) "
            "refined on nearest neighbours with tolerances 8, 6 and 2 px; then one clip of stars beyond 5 × 1.4826 × "
            "the median absolute deviation on either axis, and a final fit.",
            "投票匹配。对两帧，把所有星对放在绕 (512, 512) 从 −3° 到 +3°、步长 0.25° 的转角上比较（绕半圈附近也一样），"
            "平移按 8 像素分格（两种格偏移）。得票最多的格若至少 8 票，就作为相似变换（平移、转角、共同尺度）的起点，"
            "依次以 8、6、2 像素的容差在最近邻上细化；然后在任一轴上剔除一次超过 5 × 1.4826 × 中位绝对偏差的星，再做最终拟合。"),
        _bi("Distortion at the similarity level: one radial term q → q (1 + k₁ |q|² / 512²) about a fitted centre, "
            "common to all frames, fitted to the neighbour matches (centre (518.15, 490.99) px, k₁ = −0.0287, "
            "rms 0.60 px over 3 809 star pairs). All pairs in this table are then matched again on the corrected "
            "positions with 6 px bins and 1.5 px tolerance, and kept only with at least 10 matched stars.",
            "相似变换层面的畸变：绕一个拟合中心的单个径向项 q → q (1 + k₁ |q|² / 512²)，所有帧共用，对相邻帧的匹配拟合"
            "（中心 (518.15, 490.99) 像素，k₁ = −0.0287，3 809 个星对上均方根 0.60 像素）。之后本表所有帧对都在改正后的位置上"
            "以 6 像素分格、1.5 像素容差重新匹配，匹配星数至少 10 颗才保留。"),
        _bi("Kinds. 'consecutive': frames k and k+1. 'two_apart': k and k+2, seeded by the product of the two "
            "consecutive transforms. 'year_apart': one of frames 0–7 (2020-01-01 to 01-29) against a frame 330–400 "
            "days later, both in the same (not flipped) roll state, matched directly (see lasco_year_closure).",
            "类别。“consecutive”：第 k 与 k+1 帧。“two_apart”：第 k 与 k+2 帧，以两个相邻变换之积为起点。“year_apart”："
            "第 0–7 帧之一（2020-01-01 至 01-29）与 330–400 天之后的一帧，两者处于同一（未翻转）滚转状态，直接匹配（见 "
            "lasco_year_closure）。"),
        _bi("Sun step (consecutive pairs only): the occulter centre of frame b mapped back into frame a's corrected "
            "pixels through the inverse similarity, minus frame a's occulter centre: the Sun's motion relative to "
            "the stars in those days, in pixels.",
            "太阳的一步（只对相邻帧）：b 帧的遮光板中心经相似变换的逆变换回到 a 帧改正后的像素，减去 a 帧的遮光板中心："
            "这几天里太阳相对恒星的移动，以像素计。"),
    ],
    "columns": [
        _col("frame_a", "int", "—", "Earlier frame (index into lasco_frames).", "较早的一帧（lasco_frames 中的序号）。"),
        _col("frame_b", "int", "—", "Later frame.", "较晚的一帧。"),
        _col("kind", "string", "—", "'consecutive', 'two_apart' or 'year_apart'.", "“consecutive”、“two_apart”或“year_apart”。"),
        _col("date_a", "date", "—", "Date of frame a.", "a 帧的日期。"),
        _col("date_b", "date", "—", "Date of frame b.", "b 帧的日期。"),
        _col("dt_d", "float", "d", "Time between the two frames.", "两帧之间的时间。"),
        _col("n_matched", "int", "—", "Stars matched after the clip.", "剔除后匹配的星数。"),
        _col("n_clipped", "int", "—", "Stars removed by the 5σ clip.", "被 5σ 剔除的星数。"),
        _col("rms_px", "float", "px", "rms distance of matched stars after the similarity fit.",
             "相似变换拟合后匹配星的均方根距离。"),
        _col("rot_deg", "float", "deg", "Rotation of the similarity transform from a to b.", "从 a 到 b 的相似变换的转角。"),
        _col("scale", "float", "—", "Scale factor of the similarity transform.", "相似变换的尺度因子。"),
        _col("sun_step_x_px", "float", "px",
             "x of the Sun's step among the stars from a to b, in frame a's pixels (consecutive pairs only; empty "
             "otherwise).",
             "从 a 到 b 太阳在恒星之间一步的 x 分量，以 a 帧像素计（只对相邻帧；其他为空）。"),
        _col("sun_step_y_px", "float", "px", "y of the same step (consecutive pairs only).", "同一步的 y 分量（只对相邻帧）。"),
    ],
    "questions": [
        _bi("For consecutive pairs, compute the length of the Sun's step divided by dt_d (px per day). Multiply by "
            "57.07″/px: how many arcminutes a day does the Sun move among the stars, and how does it change over the "
            "year?",
            "对相邻帧对，计算太阳一步的长度除以 dt_d（像素/天）。乘以 57.07″/像素：太阳每天在恒星之间移动多少角分？"
            "一年中怎样变化？"),
        _bi("Sum the step lengths of the consecutive pairs from frame 0 to 91. How many pixels make one full turn, "
            "and what pixel scale does that imply?",
            "把第 0 到 91 帧相邻帧对的步长加起来。转一整圈是多少像素？由此得到的像元角尺度是多少？"),
        _bi("How does n_matched fall from consecutive to two_apart to year_apart pairs, and why?",
            "从 consecutive 到 two_apart 再到 year_apart，n_matched 怎样减少？为什么？"),
    ],
    "build": build_lasco_pairs,
}


# ================================================================ 5. year closure

def build_lasco_year_closure(results: Path) -> pd.DataFrame:
    s = _load(results, "sun_motion.json")
    day = [pd.Timestamp(f["day"]).date() for f in s["frames"]]
    rows = []
    for c in s["closure"]["pairings"]:
        e, l_ = int(c["E"]), int(c["L"])
        rows.append({"first_frame": e, "later_frame": l_, "date_first": day[e], "date_later": day[l_],
                     "n_matched": int(c["n"]), "rms_px": c["rms_px"], "u_px": c["u_px"], "cross_px": c["cross_px"],
                     "P_d": c["P_d"]})
    return pd.DataFrame(rows)


LASCO_YEAR_CLOSURE = {
    "name": "lasco_year_closure",
    "title": _bi("When the Sun returns to the same stars: 22 year-apart pairings",
                 "太阳何时回到同一批恒星旁：22 个相隔一年的配对"),
    "summary": _bi(
        "Frames from January 2020 matched directly with frames about a year later on the same stars. Each pairing "
        "gives how far the Sun still is from its first place among those stars, and from that the time it took to "
        "return: one estimate of the sidereal year P. Their mean, 365.3351 d (σ 0.0060 d), is the value of P used in "
        "the study.",
        "2020 年 1 月的图像与约一年后的图像在同一批恒星上直接匹配。每个配对给出太阳离它在这些星之间的初始位置还差多远，"
        "并由此得到它回到原处所用的时间：恒星年 P 的一个估计。它们的平均 365.3351 天（σ 0.0060 天）就是本研究所用的 P。"),
    "used_in": _bi("section 3.2", "第 3.2 节"),
    "sources": ["lasco_helioviewer"],
    "preprocessing": [
        _bi("First frames E: frames 0–7 (2020-01-01 to 2020-01-29) that are not flipped. Later frames L: frames 330 "
            "to 400 days after frame 0 that are not flipped. Each (E, L) is matched directly on the distortion-"
            "corrected star positions (6 px bins, 1.5 px tolerance) and kept with at least 10 stars.",
            "首批帧 E：第 0–7 帧（2020-01-01 至 2020-01-29）中未翻转的。后来帧 L：第 0 帧之后 330 到 400 天、未翻转的帧。"
            "每个（E, L）在畸变改正后的恒星位置上直接匹配（6 像素分格，1.5 像素容差），至少 10 颗星才保留。"),
        _bi("Offset: the Sun of L (its occulter centre) is mapped into E's star frame; its offset from E's Sun is "
            "resolved along the direction of the Sun's step from E to E+1 (u_px) and across it (cross_px).",
            "偏移：把 L 帧的太阳（遮光板中心）映射到 E 帧的星场中；它相对 E 帧太阳的偏移分解为沿太阳从 E 到 E+1 那一步的方向"
            "（u_px）与垂直于它的方向（cross_px）。"),
        _bi("P_d = t_L − u / v − t_E, with v the Sun's speed in the step E → E+1 (px per day): the Sun was at E's "
            "place u / v days before t_L. Pairings with |u| / v > 8 d are dropped. P = mean of the 22 values; σ = "
            "their standard deviation ÷ √7, the number of distinct first frames.",
            "P_d = t_L − u / v − t_E，v 是太阳在 E → E+1 那一步中的速度（像素/天）：太阳在 t_L 之前 u / v 天位于 E 帧的位置。"
            "|u| / v > 8 天的配对舍去。P = 22 个值的平均；σ = 它们的标准差 ÷ √7（不同首批帧的个数）。"),
        _bi("These values use the similarity-level distortion (k₁ = −0.0287), not the bundle's. The interval stated "
            "for P (364.78–365.89 d) adds a floor of 0.52 d for the half-year term; it is not in this table.",
            "这些值用的是相似变换层面的畸变（k₁ = −0.0287），不是整体平差的。P 的陈述区间（364.78–365.89 天）另加了半年项"
            "的下限 0.52 天，不在本表中。"),
    ],
    "columns": [
        _col("first_frame", "int", "—", "Frame E from January 2020 (index into lasco_frames).",
             "2020 年 1 月的 E 帧（lasco_frames 中的序号）。"),
        _col("later_frame", "int", "—", "Frame L about a year later.", "约一年后的 L 帧。"),
        _col("date_first", "date", "—", "Date of frame E.", "E 帧的日期。"),
        _col("date_later", "date", "—", "Date of frame L.", "L 帧的日期。"),
        _col("n_matched", "int", "—", "Stars matched between E and L.", "E 与 L 之间匹配的星数。"),
        _col("rms_px", "float", "px", "rms of the match.", "匹配的均方根。"),
        _col("u_px", "float", "px", "Offset of L's Sun from E's, along the Sun's path.", "L 帧太阳相对 E 帧太阳的偏移，沿太阳路径方向。"),
        _col("cross_px", "float", "px", "The same offset across the path.", "同一偏移，垂直于路径方向。"),
        _col("P_d", "float", "d", "This pairing's estimate of the sidereal year.", "这一配对对恒星年的估计。"),
    ],
    "questions": [
        _bi("Compute the mean and standard deviation of P_d. Group by first_frame: is the scatter within a first frame "
            "smaller than between first frames?",
            "计算 P_d 的平均与标准差。按 first_frame 分组：同一首批帧内的离散是否小于不同首批帧之间的离散？"),
        _bi("Regress P_d on u_px. Is there a slope, which would mean the speed v is biased?",
            "把 P_d 对 u_px 做回归。有斜率吗？若有，说明速度 v 有偏差。"),
    ],
    "build": build_lasco_year_closure,
}


# ================================================================ 6. MASN01 frames

def build_masn01_frames(results: Path) -> pd.DataFrame:
    s = _load(results, "sky_rotation.json")
    n1 = s["night1"]
    used = {u["day"]: u for u in s["frames_used"]}
    fitted = dict(zip(s["fit"]["labels"], s["fit"]["norm_resid"]))
    rows = []
    for r in s["fit"]["rows"]:
        lab = r["label"]
        if lab.startswith("night1-"):
            j = int(lab.split("-")[1])
            extra = {"file_name": n1["frames"][j], "date_obs_utc": pd.Timestamp(n1["times_utc"][j]),
                     "selection": "night 1", "n_sources": len(n1["detections_px"][j]), "n_matched": None,
                     "n_clipped": None, "rms_px": float("nan"), "horizon_across_deg": float("nan"),
                     "horizon_along_deg": float("nan")}
        else:
            u = used[lab]
            extra = {"file_name": u["name"], "date_obs_utc": pd.Timestamp(u["t"]), "selection": u["why"],
                     "n_sources": u["n_det"], "n_matched": u["n"], "n_clipped": u["n_clipped"], "rms_px": u["rms_px"],
                     "horizon_across_deg": u["horizon_perp_deg"], "horizon_along_deg": u["horizon_along_deg"]}
        rows.append({"label": lab, "file_name": extra["file_name"], "date_obs_utc": extra["date_obs_utc"],
                     "selection": extra["selection"], "exptime_s": r["exptime"], "dt_s": r["dt"], "phi_rad": r["phi"],
                     "sigma_phi_rad": r["sigma"], "horizon_m_rad": r["m"], "n_sources": extra["n_sources"],
                     "n_matched": extra["n_matched"], "n_clipped": extra["n_clipped"], "rms_px": extra["rms_px"],
                     "horizon_across_deg": extra["horizon_across_deg"], "horizon_along_deg": extra["horizon_along_deg"],
                     "used_in_fit": lab in fitted, "norm_resid": fitted.get(lab, float("nan"))})
    df = pd.DataFrame(rows)
    for c in ("n_sources", "n_matched", "n_clipped"):
        df[c] = df[c].astype("Int64")
    return df


_MASN01_COMMON = [
    _bi("Raw input: the 16-bit pixels of MASN01 all-sky frames and two header keywords, DATE-OBS (the camera "
        "computer's UTC time at the start of the exposure) and EXPTIME. The header's CRVAL1/CRVAL2 (computed by the "
        "capture software from a sidereal-time formula) are never read.",
        "原始输入：MASN01 全天相机图像的 16 位像素，以及头部的两个关键字 DATE-OBS（相机电脑记录的曝光开始时刻，UTC）与 "
        "EXPTIME。头部的 CRVAL1/CRVAL2（采集软件用恒星时公式算出）从不读取。"),
    _bi("Frame choice. Night 1: folder 2024-01-11, the frames nearest 01:00, 03:00, 05:00, 07:00 and 09:00 UTC. "
        "Pre-registered later slots: the frame nearest 05:00 UTC on 2024-01-12, 2024-01-14, 2024-02-10, 2024-04-10, "
        "2024-07-10, 2024-10-10 and 2025-01-10; a missing folder or fewer than 30 matched stars moves to the next "
        "day (up to 3 tries). Amendment 5a, written before those frames were fetched: one frame in each of 2024-03, "
        "05, 06, 08, 09 and 11, the first day from the 10th to the 20th whose frame nearest 05:00 UTC is followed by "
        "the next frame at least 30 s later (a long automatic exposure, i.e. a dark sky), with no replacement. At "
        "most 20 frames were fetched.",
        "帧的选择。第 1 夜：2024-01-11 文件夹中最接近 01:00、03:00、05:00、07:00、09:00 UTC 的帧。预注册的后来时段："
        "2024-01-12、2024-01-14、2024-02-10、2024-04-10、2024-07-10、2024-10-10 与 2025-01-10 最接近 05:00 UTC 的帧；"
        "文件夹缺失或匹配到的星少于 30 颗时改用下一天（最多 3 次）。修订 5a（在取得这些帧之前写下）：在 2024 年 3、5、6、"
        "8、9、11 月各取一帧，取每月 10 日到 20 日中第一个这样的日子：最接近 05:00 UTC 的帧之后的下一帧至少相隔 30 秒"
        "（自动长曝光，即天空已暗），不替补。总共至多取 20 帧。"),
]

MASN01_FRAMES = {
    "name": "masn01_frames",
    "title": _bi("The turning sky: rotation angle of each MASN01 all-sky frame used for the stellar day",
                 "转动的天空：用于恒星日的每幅 MASN01 全天图像的转角"),
    "summary": _bi(
        "The eleven all-sky frames (five on the night of 2024-01-10/11, six on later dates to January 2025) that "
        "gave the sky's rotation angle about the celestial pole. The fit of angle against time over 305 turns gives "
        "the stellar day T★ = 86 164.219 s (interval 86 163.11–86 165.33 s). One frame (2025-01-10) was dropped by "
        "the horizon check.",
        "给出天空绕天极转角的 11 幅全天图像（2024-01-10/11 夜 5 幅，此后至 2025 年 1 月的日子 6 幅）。对 305 圈的转角与时间"
        "做拟合，得到恒星日 T★ = 86 164.219 秒（区间 86 163.11–86 165.33 秒）。其中一幅（2025-01-10）被地平线检验剔除。"),
    "used_in": _bi("section 3.1", "第 3.1 节"),
    "sources": ["masn01"],
    "preprocessing": _MASN01_COMMON + [
        _bi("Stars in each frame: local median background and 1.4826 × median absolute deviation in a 15 px box; "
            "peaks at least 8σ above it, centred by a 2-D Gaussian fit; saturated sources (≥ 98 % of the frame's "
            "maximum) and sources within 20 px of the image edge dropped; at most 400 kept; then only those within "
            "70° of the zenith. n_sources counts these.",
            "每帧的星：15 像素方框内的局部中位背景与 1.4826 × 中位绝对偏差；高出背景至少 8σ 的峰，用二维高斯拟合定中心；"
            "去掉饱和源（≥ 该帧最大值的 98 %）与离图像边缘 20 像素以内的源；至多保留 400 个；再只取离天顶 70° 以内的。"
            "n_sources 是其个数。"),
        _bi("Night 1 (our fit; the sky as a rigid sphere). A grid search seeded only by the clock's day, 86 400 s, "
            "finds a rough start (zenith pixel within 20 px of the image centre, focal length 0.91, 0.95 or 1 × the "
            "value for a 180° field across the short side, pole 10–80° from the optical axis; 48 matches). The five "
            "frames are then fitted together: camera model (zenith pixel, focal length, radial lens terms), the "
            "rotation axis (two angles), one rotation angle per frame (frame 0 = 0) and each star's position on the "
            "sphere: 129 stars, rms 0.28 px. phi_rad of the night-1 rows comes from this fit.",
            "第 1 夜（我们的拟合；把天空当作刚性球）。只以钟表的一天 86 400 秒为起点的网格搜索给出粗略起点（天顶像素离图像"
            "中心 20 像素以内，焦距为横跨短边 180° 视场之值的 0.91、0.95 或 1 倍，天极离光轴 10–80°；48 个匹配）。然后五帧"
            "一起拟合：相机模型（天顶像素、焦距、径向镜头项）、转轴（两个角）、每帧一个转角（第 0 帧为 0）以及每颗星在球面上"
            "的位置：129 颗星，均方根 0.28 像素。第 1 夜各行的 phi_rad 来自这个拟合。"),
        _bi("Later frames (our fit). With the camera model, the axis and the star positions of night 1 held, the "
            "rotation angle and a small camera tilt are searched in a window of ±(5σ of the prediction + 3°) around "
            "the angle predicted from all earlier frames, then refined with one 5σ clip (n_matched, n_clipped, "
            "rms_px). A frame is accepted only if the prediction's 5σ is below 0.2 turns (so the whole number of "
            "turns is certain) and at least 30 stars match. phi_rad is the accumulated angle (it does not wrap at 2π).",
            "后来的帧（我们的拟合）。固定第 1 夜的相机模型、转轴与恒星位置，在由此前所有帧预测的转角附近 ±（预测的 5σ + 3°）"
            "的窗口内搜索转角与相机的小倾斜，再剔除一次 5σ 后细化（n_matched、n_clipped、rms_px）。只有预测的 5σ 小于 0.2 圈"
            "（整圈数因而确定）且匹配星至少 30 颗时才接受该帧。phi_rad 是累计转角（不在 2π 处折回）。"),
        _bi("The camera's own turning (measured from the horizon). Strong edges in the horizon band (78–92° from the "
            "zenith) of night 1's first frame are registered in 3-D against each later frame. The component of that "
            "rotation along the pole axis gives horizon_m_rad (= −along, the correction to φ); the component across "
            "the axis is compared with what the stars show (horizon_across_deg). A frame whose across-axis "
            "disagreement exceeds 5 × the median (0.93°) is dropped: 2025-01-10 (1.22°).",
            "相机自身的转动（由地平线测得）。把第 1 夜第一帧地平线带（离天顶 78–92°）中的强边缘与每个后来的帧做三维配准。"
            "这个转动沿极轴的分量给出 horizon_m_rad（= −沿轴分量，对 φ 的改正）；垂直于极轴的分量与恒星所示的比较"
            "（horizon_across_deg）。垂直方向的不一致超过其中位数 5 倍（0.93°）的帧被剔除：2025-01-10（1.22°）。"),
        _bi("Fit of the stellar day (our fit). φ = −2π (dt + α (E − E₁)) / T + 2π n + m, with E the exposure time and "
            "E₁ that of the first frame; T and α by weighted least squares, n the nearest whole number of turns. "
            "Each later frame's σ is √(σ_φ² + σ_m²), σ_m = 0.178° (the larger of two estimates of the horizon's "
            "error along the axis). Result: T★ = 86 164.219 s, α = −1.02 ± 0.22, χ² = 8 for 8 degrees of freedom. "
            "norm_resid = (φ − model) / σ.",
            "恒星日的拟合（我们的拟合）。φ = −2π (dt + α (E − E₁)) / T + 2π n + m，E 为曝光时间，E₁ 为第一帧的曝光时间；"
            "T 与 α 用加权最小二乘，n 取最近的整圈数。每个后来帧的 σ 为 √(σ_φ² + σ_m²)，σ_m = 0.178°（地平线沿轴误差两种"
            "估计中较大的）。结果：T★ = 86 164.219 秒，α = −1.02 ± 0.22，自由度 8 时 χ² = 8。norm_resid = (φ − 模型) / σ。"),
    ],
    "columns": [
        _col("label", "string", "—", "'night1-0' … 'night1-4' for night 1, otherwise the date of the frame.",
             "第 1 夜为“night1-0”…“night1-4”，其他为该帧的日期。"),
        _col("file_name", "string", "—", "MASN01 FITS file name.", "MASN01 FITS 文件名。"),
        _col("date_obs_utc", "datetime", "—", "DATE-OBS from the header (start of exposure, UTC).",
             "头部的 DATE-OBS（曝光开始，UTC）。"),
        _col("selection", "string", "—", "Why the frame was taken: 'night 1', 'pre-registered' or 'amendment 5a'.",
             "取这一帧的依据：“night 1”、“pre-registered”或“amendment 5a”。"),
        _col("exptime_s", "float", "s", "Exposure time (EXPTIME).", "曝光时间（EXPTIME）。"),
        _col("dt_s", "float", "s", "DATE-OBS minus that of the first night-1 frame.", "DATE-OBS 减去第 1 夜第一帧的 DATE-OBS。"),
        _col("phi_rad", "float", "rad",
             "Accumulated rotation angle of the sky about the pole relative to the first frame (negative as time "
             "increases).",
             "天空绕天极相对第一帧的累计转角（随时间增加为负）。"),
        _col("sigma_phi_rad", "float", "rad", "1σ of phi_rad from the star fit (10⁻⁹ for the reference frame).",
             "由恒星拟合得到的 phi_rad 的 1σ（参考帧为 10⁻⁹）。"),
        _col("horizon_m_rad", "float", "rad", "Correction for the camera's own turning about the pole axis, from the horizon (0 on night 1).",
             "由地平线测得的相机绕极轴自身转动的改正（第 1 夜为 0）。"),
        _col("n_sources", "int", "—", "Point sources within 70° of the zenith.", "离天顶 70° 以内的点源数。"),
        _col("n_matched", "int", "—", "Stars matched to night 1's catalogue (later frames only).",
             "与第 1 夜星表匹配的星数（只对后来的帧）。"),
        _col("n_clipped", "int", "—", "Stars removed by the 5σ clip (later frames only).", "被 5σ 剔除的星数（只对后来的帧）。"),
        _col("rms_px", "float", "px", "rms of matched stars after the angle fit (later frames only).",
             "转角拟合后匹配星的均方根（只对后来的帧）。"),
        _col("horizon_across_deg", "float", "deg",
             "Disagreement between stars and horizon in the camera's turning across the pole axis (later frames only).",
             "恒星与地平线在相机垂直于极轴的转动上的不一致（只对后来的帧）。"),
        _col("horizon_along_deg", "float", "deg", "The horizon's measure of the camera's turning along the pole axis (later frames only).",
             "地平线测得的相机沿极轴的转动（只对后来的帧）。"),
        _col("used_in_fit", "bool", "—", "False for the frame dropped by the horizon check.", "被地平线检验剔除的帧为 False。"),
        _col("norm_resid", "float", "—", "Normalised residual of the final fit (empty if not used).",
             "最终拟合的归一化残差（未使用的帧为空）。"),
    ],
    "questions": [
        _bi("Using the night-1 rows only, fit phi_rad = −2π dt_s / T. What T do you get from five frames over eight "
            "hours, and how uncertain is it?",
            "只用第 1 夜的行，拟合 phi_rad = −2π dt_s / T。由八小时内的五帧得到什么 T？不确定度多大？"),
        _bi("For the rows with used_in_fit, compute (−(phi_rad − horizon_m_rad) / 2π) and dt_s / 86 164.2. Do they "
            "agree to a fraction of a turn? How many whole turns lie between the first and last frame?",
            "对 used_in_fit 的行，计算 −(phi_rad − horizon_m_rad) / 2π 与 dt_s / 86 164.2。两者在一圈的若干分之一以内一致吗？"
            "第一帧与最后一帧之间有多少整圈？"),
        _bi("With T★ = 86 164.2 s, the sky turns once more per year relative to the stars than relative to the Sun. "
            "Compute the year this implies, 86 164.2 s ÷ (86 400 s − 86 164.2 s), in days.",
            "取 T★ = 86 164.2 秒，一年中天空相对恒星比相对太阳多转一圈。计算由此得到的年长 86 164.2 秒 ÷ (86 400 秒 − "
            "86 164.2 秒)，以天计。"),
    ],
    "build": build_masn01_frames,
}


def build_masn01_frames_tried(results: Path) -> pd.DataFrame:
    s = _load(results, "sky_rotation.json")
    rows = []
    for t in s["frames_tried"]:
        rows.append({"slot": pd.Timestamp(t["slot"]).date(), "day": pd.Timestamp(t["day"]).date(),
                     "file_name": t.get("name"), "outcome": t["outcome"], "used": t["outcome"] == "used",
                     "n_sources": t.get("n_det"), "exptime_s": t.get("exptime", float("nan"))})
    df = pd.DataFrame(rows)
    df["n_sources"] = df["n_sources"].astype("Int64")
    df["exptime_s"] = df["exptime_s"].astype(float)
    return df


MASN01_FRAMES_TRIED = {
    "name": "masn01_frames_tried",
    "title": _bi("Every later MASN01 frame tried, and what happened to it",
                 "尝试过的每一个后来 MASN01 帧，以及它的结果"),
    "summary": _bi(
        "The log of frame selection after night 1: for each slot and candidate day, whether the archive folder "
        "existed, whether the frame met the dark-sky rule, how many stars it matched, and whether it was used. Six "
        "of the 25 attempts were used (one of them later dropped by the horizon check; see masn01_frames).",
        "第 1 夜之后选帧的记录：对每个时段与候选日，存档文件夹是否存在、该帧是否满足暗天规则、匹配了多少颗星、是否被采用。"
        "25 次尝试中有 6 次被采用（其中一帧后来被地平线检验剔除；见 masn01_frames）。"),
    "used_in": _bi("section 3.1", "第 3.1 节"),
    "sources": ["masn01"],
    "preprocessing": _MASN01_COMMON + [
        _bi("Outcomes as recorded by the run: 'archive folder missing'; 'gap … s < 30.0 s (not fetched)' (amendment "
            "5a's dark-sky rule failed, frame not downloaded); 'N matched stars < 30' (fetched, too few stars "
            "matched night 1's catalogue; n_sources and exptime_s are given for these); 'used'. The 2024-10-10 "
            "frame (25 stars) was not replaced because the cap of 20 frames had been reached.",
            "运行记录的结果：“archive folder missing”（存档文件夹缺失）；“gap … s < 30.0 s (not fetched)”（不满足修订 5a 的"
            "暗天规则，未下载）；“N matched stars < 30”（已下载，但与第 1 夜星表匹配的星太少；这些行给出 n_sources 与 "
            "exptime_s）；“used”（采用）。2024-10-10 的帧（25 颗星）没有替补，因为已达 20 帧的上限。"),
    ],
    "columns": [
        _col("slot", "date", "—", "The slot the attempt belongs to (its nominal date).", "该次尝试所属的时段（名义日期）。"),
        _col("day", "date", "—", "Archive folder (day) tried.", "尝试的存档文件夹（日期）。"),
        _col("file_name", "string", "—", "Frame nearest 05:00 UTC, if one was examined.", "若检查过帧，则为最接近 05:00 UTC 的帧。"),
        _col("outcome", "string", "—", "What happened, as logged by the run.", "运行记录的结果。"),
        _col("used", "bool", "—", "True if the frame entered the stellar-day fit.", "该帧进入恒星日拟合时为 True。"),
        _col("n_sources", "int", "—", "Point sources within 70° of the zenith (rejected fetched frames only).",
             "离天顶 70° 以内的点源数（只对下载后未采用的帧）。"),
        _col("exptime_s", "float", "s", "Exposure time (rejected fetched frames only).", "曝光时间（只对下载后未采用的帧）。"),
    ],
    "questions": [
        _bi("Which months failed, and why? Relate the failures with few stars to exptime_s and to the season "
            "(short summer nights at 05:00 UTC in Maryland).",
            "哪些月份失败了，为什么？把星太少的失败与 exptime_s 以及季节联系起来（马里兰夏季 05:00 UTC 夜短）。"),
    ],
    "build": build_masn01_frames_tried,
}


# ================================================================ 7. HMI daily radius

def build_hmi_daily_radius(results: Path) -> pd.DataFrame:
    e = _load(results, "exploration.json")
    rows = [{"t_rec": d["t_rec"], "date": pd.Timestamp(d["t_rec"][:10].replace(".", "-")).date(), "r_px": d["R_px"]}
            for d in e["daily"]]
    return pd.DataFrame(rows)


HMI_DAILY_RADIUS = {
    "name": "hmi_daily_radius",
    "title": _bi("The Sun's radius in SDO/HMI pixels, daily over 2020", "2020 年每天 SDO/HMI 图像中以像素计的太阳半径"),
    "summary": _bi(
        "The Sun's measured radius in pixels in one SDO/HMI continuum image a day (00:00 TAI) over 2020. Its "
        "largest value (early January) over its smallest (early July), 1.0341, is the ratio of the Sun's largest to "
        "smallest distance, without any ephemeris.",
        "2020 年每天一幅 SDO/HMI 连续谱图像（00:00 TAI）中测得的以像素计的太阳半径。最大值（1 月初）与最小值（7 月初）之比 "
        "1.0341，就是太阳最远与最近距离之比，不用任何历表。"),
    "used_in": _bi("section 9", "第 9 节"),
    "sources": ["sdo_hmi_jsoc"],
    "preprocessing": [
        _bi("One JSOC keyword query (jsoc_info, op=rs_list) for series hmi.Ic_720s, 2020.01.01_00:00:00_TAI, 366 "
            "records at one per day, keys T_REC, RSUN_OBS, CDELT1, DSUN_OBS, QUALITY. No image is downloaded.",
            "一次 JSOC 关键字查询（jsoc_info，op=rs_list）：序列 hmi.Ic_720s，从 2020.01.01_00:00:00_TAI 起每天一条，"
            "共 366 条，关键字 T_REC、RSUN_OBS、CDELT1、DSUN_OBS、QUALITY。不下载任何图像。"),
        _bi("Records with QUALITY ≠ 0, or with a missing, non-finite or non-positive RSUN_OBS, CDELT1 or DSUN_OBS, are "
            "dropped: 364 days remain.",
            "剔除 QUALITY ≠ 0，或 RSUN_OBS、CDELT1、DSUN_OBS 缺失、非有限或非正的记录：剩 364 天。"),
        _bi("r_px = RSUN_OBS / CDELT1, rounded to 10⁻⁵ px. By the JSOC keyword documentation, for HMI CDELT1 is "
            "computed from R_SUN (the limb fit on each image), DSUN_OBS and RSUN_REF, and RSUN_OBS = arcsin(RSUN_REF "
            "/ DSUN_OBS), so the ratio equals R_SUN, the radius measured by HMI's limb fit, and the ephemeris "
            "distance cancels. The value is therefore a pipeline product (HMI's limb fit), not our own measurement.",
            "r_px = RSUN_OBS / CDELT1，取到 10⁻⁵ 像素。按 JSOC 关键字文档，HMI 的 CDELT1 由 R_SUN（对每幅图像的边缘拟合）、"
            "DSUN_OBS 与 RSUN_REF 算出，而 RSUN_OBS = arcsin(RSUN_REF / DSUN_OBS)，所以这个比值等于 R_SUN，即 HMI 边缘拟合"
            "测得的半径，历表距离相互抵消。因此这个值是管线产品（HMI 的边缘拟合），不是我们自己的测量。"),
        _bi("Kept raw: the study uses the largest and smallest daily values (1936.683 px on 2020-01-05, 1872.883 px "
            "on 2020-07-05), with floors for daily sampling, limb-fit scatter and SDO's offset from the geocentre, "
            "to bound the ratio: 1.0310–1.0371.",
            "保留原值：研究用每日值中的最大与最小（2020-01-05 的 1936.683 像素、2020-07-05 的 1872.883 像素），加上每日抽样、"
            "边缘拟合离散与 SDO 偏离地心的下限，给出比值的范围：1.0310–1.0371。"),
    ],
    "columns": [
        _col("t_rec", "string", "—", "JSOC record time T_REC (TAI), as returned.", "JSOC 记录时刻 T_REC（TAI），原样。"),
        _col("date", "date", "—", "Date of the record.", "记录的日期。"),
        _col("r_px", "float", "px", "The Sun's radius in HMI pixels, RSUN_OBS / CDELT1 (= HMI's limb-fit R_SUN).",
             "以 HMI 像素计的太阳半径，RSUN_OBS / CDELT1（= HMI 边缘拟合的 R_SUN）。"),
    ],
    "questions": [
        _bi("Find the largest and smallest r_px and their dates. What is their ratio, and on which dates is the Sun "
            "nearest and farthest?",
            "找出 r_px 的最大值与最小值及其日期。比值是多少？太阳在哪天最近、哪天最远？"),
        _bi("Fit r_px with a constant plus a sine and cosine of period 365.25 d. What is the relative amplitude, and "
            "what eccentricity does it suggest (amplitude ≈ e)?",
            "用常数加周期 365.25 天的正弦与余弦拟合 r_px。相对振幅是多少？它意味着多大的偏心率（振幅 ≈ e）？"),
        _bi("Take second differences of r_px. How large is their rms, and what does that say about the scatter of "
            "the limb fit?",
            "取 r_px 的二阶差分。其均方根有多大？这说明边缘拟合的离散有多大？"),
    ],
    "build": build_hmi_daily_radius,
}


# ================================================================ 8. pulsar residuals

def build_pulsar_residuals(results: Path) -> pd.DataFrame:
    r = _load(results, "roemer.json")
    res = r["before_clip"]["residuals"]
    period_ms = r["period_s"] * 1e3
    df = pd.DataFrame({"mjd_tt": res["mjd"], "resid_ms": res["ms"]})
    df["resid_pulse_periods"] = df["resid_ms"] / period_ms
    df["beyond_quarter_pulse"] = df["resid_pulse_periods"].abs() > 0.25
    return df


PULSAR_RESIDUALS = {
    "name": "pulsar_residuals",
    "title": _bi("PSR J1730−2304: arrival-time residuals of the gravity-free model (the run that stopped)",
                 "PSR J1730−2304：不含引力模型的到达时间残差（停止了的那次运行）"),
    "summary": _bi(
        "Residuals of 613 pulse arrival times of the millisecond pulsar J1730−2304 (IPTA DR2, 1994–2014) after the "
        "pre-registered fit in which the Earth's path enters only as free yearly, monthly and slow terms, with no "
        "law of motion. The residuals are 2.57 ms rms and up to 28.2 ms (3.5 pulse periods), so this route stopped: "
        "a single 5σ clip would remove 2.28 % of the points, above the 2 % limit. The table shows what such a model "
        "leaves at this sampling.",
        "毫秒脉冲星 J1730−2304 的 613 个脉冲到达时间（IPTA DR2，1994–2014）在预注册拟合之后的残差。这个拟合中地球的路径只以"
        "自由的周年、月与缓慢项进入，不含任何运动定律。残差均方根 2.57 毫秒，最大 28.2 毫秒（3.5 个脉冲周期），因此这条路线"
        "停止了：一次 5σ 剔除会去掉 2.28 % 的点，超过 2 % 的上限。这张表展示了这样的模型在这种抽样下留下了什么。"),
    "used_in": _bi("section 6.6", "第 6.6 节"),
    "sources": ["ipta_dr2", "tempo2", "iers", "jpl_horizons"],
    "preprocessing": [
        _bi("Arrival times: all ten .tim files of IPTA DR2 VersionA for J1730−2304 (Effelsberg ×3, Jodrell Bank ×2, "
            "Nançay ×3, the Parkes PPTA legacy file and the dr1dr2 file): 648 TOAs in 18 systems. Lines whose first "
            "word is C or CC are comments; TIME offsets are added and -padd flags kept, as tempo2 does. A TOA is a "
            "product of each observatory's template matching, in the station's UTC, with an error. tempo2's station "
            "clock corrections (microseconds) are not applied.",
            "到达时间：IPTA DR2 VersionA 中 J1730−2304 的全部十个 .tim 文件（Effelsberg 3 个、Jodrell Bank 2 个、Nançay 3 个、"
            "Parkes 的 PPTA 旧文件与 dr1dr2 文件）：648 个到达时间，18 个系统。首词为 C 或 CC 的行是注释；TIME 偏移相加，"
            "-padd 标记保留，与 tempo2 的做法相同。到达时间是各台站模板匹配的产品，以台站的 UTC 计，附误差。不应用 tempo2 "
            "的台站时钟改正（微秒级）。"),
        _bi("Time scale: TT = UTC + (TAI − UTC) + 32.184 s, with TAI − UTC from the IERS leap-second table. mjd_tt is "
            "this TT as a Modified Julian Date.",
            "时间尺度：TT = UTC + (TAI − UTC) + 32.184 秒，TAI − UTC 取自 IERS 闰秒表。mjd_tt 是以简化儒略日表示的这个 TT。"),
        _bi("Pulse numbering (search start only). With the DR2 timing solution (.TDB.par: spin frequency, its "
            "derivative, dispersion measure, position) and JPL Horizons' Earth positions relative to the "
            "solar-system barycentre, each TOA's predicted phase is computed, each system's offset removed by a "
            "circular mean, and the pulse number N set to the nearest integer (all within 0.11 pulse, rms 0.0084). "
            "This is the only use of the .par file and of JPL.",
            "脉冲编号（只作搜索起点）。用 DR2 的计时解（.TDB.par：自转频率及其导数、色散量、位置）和 JPL Horizons 给出的"
            "地球相对太阳系质心的位置，计算每个到达时间的预测相位，用圆周平均去掉每个系统的偏移，脉冲号 N 取最近的整数"
            "（全部在 0.11 个脉冲以内，均方根 0.0084）。这是 .par 文件与 JPL 唯一的用处。"),
        _bi("The model (no law of motion; README 4.8). With N fixed, the arrival time minus the emission time of pulse "
            "N under the nominal spin is fitted by least squares as: a phase offset and spin terms; Legendre "
            "polynomials of degree 3–10 over the span (slow motion); harmonics 1–6 of a free yearly period, each "
            "with a linear slope in time; harmonics 1–2 of a free monthly period; the daily term −(site · n̂)/c, "
            "with station positions from tempo2's observatories.dat turned by the Earth rotation angle (UT1 ≈ UTC) "
            "and n̂ the .par direction corrected by two fitted angles and their slopes; a dispersion term D/f²; one "
            "offset per system after the first; and further sinusoids found in the residuals (periodogram 20 d to "
            "4 yr, added while the amplitude exceeds 5σ, at most 20; 13 were found).",
            "模型（不含运动定律；README 4.8）。N 固定后，用最小二乘拟合“到达时间减去名义自转下第 N 个脉冲的发射时间”，模型为："
            "相位偏移与自转项；跨整个时段的 3–10 阶勒让德多项式（缓慢运动）；自由周年周期的 1–6 次谐波，每个都带随时间的线性"
            "斜率；自由月周期的 1–2 次谐波；周日项 −(台站矢量 · n̂)/c，台站位置取自 tempo2 的 observatories.dat，按地球自转角"
            "转动（UT1 ≈ UTC），n̂ 为 .par 中的方向加上两个拟合角及其斜率的改正；色散项 D/f²；第一个系统之外每个系统一个偏移；"
            "以及在残差中找到的其他正弦项（周期图 20 天到 4 年，振幅超过 5σ 就加入，至多 20 个；找到 13 个）。"),
        _bi("The Sun's passage is placed from the data (day 348.1 of the year, where the yearly delay is largest); the "
            "35 TOAs within ±15 d of it each year are dropped (solar wind), leaving 613. Weights are 1/σ², each "
            "system's errors scaled once so that its χ²/dof = 1; the frequencies are refined and the model refitted.",
            "太阳经过的日子由数据确定（一年中第 348.1 天，此时周年延迟最大）；每年在其前后 ±15 天内的 35 个到达时间被剔除"
            "（太阳风），剩 613 个。权重为 1/σ²，每个系统的误差缩放一次使其 χ²/dof = 1；细化各频率后重新拟合。"),
        _bi("resid_ms = observed arrival time minus the fitted model, before any clipping; positive means late. The "
            "route stops here: a single 5σ clip (1.4826 × median absolute deviation of the normalised residuals) "
            "would remove 2.28 % > 2 %, and 13.5 % of residuals exceed a quarter of the pulse period. A test with "
            "JPL's noise-free Earth in place of the arrival times gave the same stop, so it is a property of this "
            "model at about 30 arrival times a year, not of the data. The system label of each TOA was not saved, "
            "so it is not in this table.",
            "resid_ms = 观测到达时间减去拟合模型，未做任何剔除；正值表示偏晚。路线在此停止：一次 5σ 剔除（归一化残差的 "
            "1.4826 × 中位绝对偏差）会去掉 2.28 % > 2 %，且 13.5 % 的残差超过四分之一个脉冲周期。用 JPL 的无噪声地球代替"
            "到达时间所做的检验得到同样的停止，所以这是该模型在每年约 30 个到达时间下的性质，而不是数据的性质。每个到达时间"
            "的系统标签没有保存，所以不在本表中。"),
        _bi("resid_pulse_periods = resid_ms divided by the pulse period 8.12280 ms (1/F0 from the .par file); "
            "beyond_quarter_pulse = |resid_pulse_periods| > 0.25.",
            "resid_pulse_periods = resid_ms 除以脉冲周期 8.12280 毫秒（.par 文件中的 1/F0）；beyond_quarter_pulse = "
            "|resid_pulse_periods| > 0.25。"),
    ],
    "columns": [
        _col("mjd_tt", "float", "d", "Arrival time as a Modified Julian Date in TT.", "到达时间，以 TT 的简化儒略日表示。"),
        _col("resid_ms", "float", "ms", "Arrival time minus the fitted gravity-free model.", "到达时间减去拟合的不含引力模型。"),
        _col("resid_pulse_periods", "float", "—", "The residual in units of the pulse period (8.12280 ms).",
             "以脉冲周期（8.12280 毫秒）为单位的残差。"),
        _col("beyond_quarter_pulse", "bool", "—", "True if the residual exceeds a quarter of the pulse period.",
             "残差超过四分之一个脉冲周期时为 True。"),
    ],
    "questions": [
        _bi("Plot resid_ms against mjd_tt. Are the large residuals spread evenly, or clustered at the ends of the "
            "span where the Legendre polynomials are least constrained?",
            "画出 resid_ms 随 mjd_tt 的变化。大残差是均匀分布，还是集中在勒让德多项式约束最弱的两端？"),
        _bi("Compute a periodogram of resid_ms. Is there power left near one year, or near 400–440, 292 or 225 days?",
            "计算 resid_ms 的周期图。在一年附近，或 400–440、292、225 天附近还有剩余的功率吗？"),
        _bi("Count arrival times per year. How does the sampling change between 1994 and 2014?",
            "按年统计到达时间。1994 到 2014 年之间抽样怎样变化？"),
    ],
    "build": build_pulsar_residuals,
}


TABLES = [BRADLEY_READINGS, BRADLEY_STARS, LASCO_FRAMES, LASCO_PAIRS, LASCO_YEAR_CLOSURE, MASN01_FRAMES,
          MASN01_FRAMES_TRIED, HMI_DAILY_RADIUS, PULSAR_RESIDUALS]


# ---------------------------------------------------------------- the steps of the article that use the data
# User decision 2026-12-26: the data are woven into the article. Each entry is placed in the Wiki where its
# step is argued (<!-- data: <id> -->) and says how to recompute the step's numbers from the published tables
# and what to vary to test them. Numbers quoted here are those of the article; the code is the study's run.py.

def _s(en: str, zh: str) -> dict:
    return {"en": en, "zh": zh}


USES = [
    {"id": "sky-rotation",
     "tables": {"masn01_frames": ["label", "dt_s", "exptime_s", "phi_rad", "sigma_phi_rad", "horizon_m_rad",
                                  "used_in_fit"],
                "masn01_frames_tried": ["slot", "outcome", "used"]},
     "reproduce": [
         _s("Night 1: take the five rows whose label starts with `night1`. `phi_rad` is how far the sky has turned "
            "since the first frame (negative as time grows). The last row has turned 120.04° in `dt_s` = 28 786.8 s, "
            "so at face value one turn takes 28 786.8 s × 360° / 120.04° = 86 332 s.",
            "第 1 夜：取 label 以 `night1` 开头的五行。`phi_rad` 是天空自第一帧以来转过的角（时间增加时为负）。"
            "最后一行在 `dt_s` = 28 786.8 秒内转了 120.04°，按字面一圈要 28 786.8 秒 × 360° ÷ 120.04° = 86 332 秒。"),
         _s("Fit −`phi_rad` = 2π (`dt_s` + α × `exptime_s`) / T to those five rows, weighting each by 1/`sigma_phi_rad`². "
            "You should get T ≈ 86 199 ± 54 s and α ≈ −0.81 ± 0.44 exposures.",
            "对这五行拟合 −`phi_rad` = 2π (`dt_s` + α × `exptime_s`) / T，每行权重 1/`sigma_phi_rad`²。"
            "应得 T ≈ 86 199 ± 54 秒，α ≈ −0.81 ± 0.44 个曝光长度。"),
         _s("All frames: keep the rows with `used_in_fit`, take the sky's own angle −(`phi_rad` − `horizon_m_rad`) "
            "(the camera's own turning, measured from the horizon, taken out; the whole turns are already counted in "
            "`phi_rad`) and fit the same line: T★ = 86 164.2 s with α = −1.02 ± 0.22.",
            "全部帧：保留 `used_in_fit` 为真的行，取天空自己的角 −(`phi_rad` − `horizon_m_rad`)（去掉由地平线测得的"
            "相机自身转动；整圈数已计入 `phi_rad`），拟合同一条直线：T★ = 86 164.2 秒，α = −1.02 ± 0.22。"),
         _s("The stated interval, 86 163.11–86 165.33 s, adds to five standard errors (5 × 0.025 s) the three named "
            "bounds of section 3.1 frame by frame (0.98 s); those bounds are rules of the study, not columns.",
            "陈述的区间 86 163.11–86 165.33 秒，是在五个标准误差（5 × 0.025 秒）之外，逐帧加上第 3.1 节点名的三个界"
            "（0.98 秒）；这些界是研究的规则，不是表中的列。")],
     "explore": [
         _s("Leave out one used frame at a time and refit. Does T★ stay inside 86 163.11–86 165.33 s?",
            "每次去掉一帧再拟合。T★ 是否始终在 86 163.11–86 165.33 秒之内？"),
         _s("Fix α = −0.5 (the middle of each exposure) instead of fitting it. How far does T★ move, and is the fit worse?",
            "把 α 固定为 −0.5（曝光中点）而不拟合它。T★ 移动多少？拟合变差了吗？"),
         _s("Drop `horizon_m_rad`. How much of T★ depends on the camera having been moved between months?",
            "不用 `horizon_m_rad`。T★ 有多少取决于相机在几个月之间被挪动过？"),
         _s("In `masn01_frames_tried`, which slots failed (`outcome`) and why? Would a different choice of months "
            "have changed the count of whole turns?",
            "在 `masn01_frames_tried` 中，哪些时段失败了（`outcome`），为什么？换几个月份，会改变整圈数吗？")]},

    {"id": "sun-motion",
     "tables": {"lasco_pairs": ["kind", "dt_d", "sun_step_x_px", "sun_step_y_px"],
                "lasco_year_closure": ["first_frame", "u_px", "P_d"],
                "lasco_frames": ["t_d", "lambda_deg", "beta_arcsec", "lambda_resid_arcsec"]},
     "reproduce": [
         _s("The Sun among the stars: for the `consecutive` rows of `lasco_pairs`, the step length "
            "√(`sun_step_x_px`² + `sun_step_y_px`²) is about 250 px in four days; divided by `dt_d` and multiplied by "
            "57.07″ per pixel it gives 0.94° to 1.02° a day.",
            "太阳在恒星之间：`lasco_pairs` 中 `consecutive` 的行，步长 √(`sun_step_x_px`² + `sun_step_y_px`²) 四天约 250 像素；"
            "除以 `dt_d`、乘以每像素 57.07″，得每天 0.94° 到 1.02°。"),
         _s("The year: the mean of `P_d` over the 22 rows of `lasco_year_closure` is 365.335 days; the error of the "
            "mean is about 0.006 days. The stated 364.78–365.89 days adds 0.52 days for the half-year swing.",
            "年：`lasco_year_closure` 22 行 `P_d` 的平均是 365.335 天，平均值的误差约 0.006 天。"
            "陈述的 364.78–365.89 天另加了半年摆动的 0.52 天。"),
         _s("The great circle: fit `beta_arcsec` against `t_d` with a sine of period free in 150–200 days: about "
            "±255″ at about 180 days; what remains is below 0.034°.",
            "大圆：用周期在 150–200 天之间自由的正弦拟合 `beta_arcsec` 对 `t_d`：约 ±255″、周期约 180 天；剩下的小于 0.034°。"),
         _s("The pace ρ: fit `lambda_deg` = a + b t + a yearly sine and cosine + a half-year sine and cosine (t = `t_d`). "
            "Differentiate the straight line plus the yearly term: its fastest over its slowest rate is ρ₁ = 1.069. "
            "`lambda_resid_arcsec` is this fit's residual (47″ rms).",
            "步调 ρ：拟合 `lambda_deg` = a + b t + 一年项的正弦与余弦 + 半年项的正弦与余弦（t = `t_d`）。"
            "对直线加一年项求导：最快与最慢之比 ρ₁ = 1.069。`lambda_resid_arcsec` 是这一拟合的残差（均方根 47″）。")],
     "explore": [
         _s("Drop the half-year term from the λ fit. How does ρ change, and why does the stated bound (1.122) allow for it?",
            "λ 的拟合中去掉半年项。ρ 怎样变？陈述的界（1.122）为什么要为它留出余量？"),
         _s("Fit a straight line to `lambda_deg` over the first 92 frames: how long does 360° take at that rate, "
            "against the closure value 365.335 days?",
            "对前 92 帧的 `lambda_deg` 拟合直线：按这个速率走 360° 要多久？与闭合值 365.335 天比较。"),
         _s("Group `P_d` by `first_frame`, or regress it on `u_px`: is any pairing pulling the year?",
            "按 `first_frame` 分组看 `P_d`，或者把它对 `u_px` 回归：有没有哪个配对在拉动年的长度？")]},

    {"id": "aberration-loop",
     "tables": {"bradley_readings": ["star", "site", "date", "t_obs_d_from_1737", "y_south_arcsec", "used_for_kappa"],
                "bradley_stars": ["star", "kappa_s_arcsec", "sigma_kappa_s_arcsec"]},
     "reproduce": [
         _s("Keep the 880 rows with `used_for_kappa` (seven Wanstead stars). For one star, say γ Dra, plot "
            "`y_south_arcsec` against `t_obs_d_from_1737`: a slow drift with a yearly swing of 10″–20″ on top.",
            "保留 `used_for_kappa` 为真的 880 行（Wanstead 的七颗星）。取一颗星，比如 γ Dra，画 `y_south_arcsec` 对 "
            "`t_obs_d_from_1737`：一条缓慢的漂移，上面叠着 10″–20″ 的周年摆动。"),
         _s("For each star remove a parabola in time, one long wave (period 10–30 years) and one offset for each of "
            "Bradley's four periods (1727–31, 1732–35, 1736–40, 1741–47). Fit what remains with a sine of one year: "
            "the amplitudes and phases differ from star to star.",
            "每颗星去掉时间的抛物线、一个长波（周期 10–30 年），以及布拉德雷四个时期（1727–31、1732–35、1736–40、1741–47）"
            "各一个偏移。用一年的正弦拟合剩下的部分：振幅与相位因星而异。"),
         _s("The common law: one unit vector u(t), turning once a year in a plane with a free pole, times κ; at each "
            "star the sector reads its component toward the star's north (the stars' directions are in Busch, page 6). "
            "Fitting all seven stars at once gives κ = 20.05″ ± 0.06″, a period of 365.28 ± 0.05 days and 0.73″ rms. "
            "`bradley_stars` lists each star's own κ with the plane and period held.",
            "共同的规律：一个在极点自由的平面内一年转一圈的单位矢量 u(t) 乘以 κ；扇形仪在每颗星处读出它朝该星北方的分量"
            "（星的方向见 Busch 第 6 页）。七颗星一起拟合，得 κ = 20.05″ ± 0.06″、周期 365.28 ± 0.05 天、均方根 0.73″。"
            "`bradley_stars` 列出平面与周期固定时每颗星自己的 κ。"),
         _s("The floor: refit the rows dated up to 1737 and those from 1738 separately: 20.095″ and 24.834″. "
            "Their difference, plus 0.06″ for nutation, is the 4.80″ floor of the stated 14.95″–25.17″.",
            "下限：把 1737 年及以前与 1738 年起的行分开重新拟合：20.095″ 与 24.834″。"
            "两者之差加上章动的 0.06″，就是陈述 14.95″–25.17″ 中 4.80″ 的下限。")],
     "explore": [
         _s("Move the split between the halves (1735, 1740): how does the floor, and so the interval, change? "
            "Whether to change the rule is an open question of the study.",
            "移动前后两半的分界（1735 年、1740 年）：下限以及区间怎样变？是否修改这条规则是研究的开放问题。"),
         _s("Leave out one star at a time. Does κ stay within 5 standard errors of 20.05″?",
            "每次去掉一颗星。κ 是否仍在 20.05″ 的五个标准误差之内？"),
         _s("Fit the Kew series (`site` = K) alone: Molyneux's instrument gives 20.19″ ± 0.21″.",
            "单独拟合 Kew 的序列（`site` = K）：Molyneux 的仪器给出 20.19″ ± 0.21″。"),
         _s("Count Old-Style years (move dates from 1 January to 24 March a year later) and refit: the fit should get "
            "about eleven times worse.",
            "按旧历计年（把 1 月 1 日到 3 月 24 日的日期推后一年）再拟合：拟合应变差约十一倍。")]},

    {"id": "push-vs-sun",
     "tables": {"bradley_readings": ["date", "t_obs_d_from_1737", "y_south_arcsec", "used_for_kappa"]},
     "reproduce": [
         _s("From the fit of section 3.3 take the loop's plane (its pole) and the push u(t) on every date.",
            "从第 3.3 节的拟合取小圈的平面（它的极）与每个日期的推动 u(t)。"),
         _s("For the same dates compute the Sun's direction with the Astronomical Almanac's low-precision formula "
            "(cited): n = days from 2000-01-01 12h; L = 280.460° + 0.9856474° n; g = 357.528° + 0.9856003° n; "
            "λ = L + 1.915° sin g + 0.020° sin 2g; obliquity 23.439°. Turn (λ, 0) into equatorial coordinates of date.",
            "对同样的日期用《天文年历》的低精度公式（引用）算太阳的方向：n = 自 2000-01-01 12 时起的天数；"
            "L = 280.460° + 0.9856474° n；g = 357.528° + 0.9856003° n；λ = L + 1.915° sin g + 0.020° sin 2g；"
            "黄赤交角 23.439°。把 (λ, 0) 换成当日的赤道坐标。"),
         _s("Project the Sun's direction into the loop's plane and measure the angle from it to u(t) about the plane's "
            "pole, positive in the sense the Sun drifts. Its average over a year is −89.77°; a changing viewpoint "
            "would give 0°, a moving observer −90°.",
            "把太阳的方向投影到小圈的平面上，绕平面的极量从它到 u(t) 的角，以太阳漂移的方向为正。一年平均为 −89.77°；"
            "视点改变会给出 0°，运动的观测者给出 −90°。"),
         _s("Without any formula: let the Sun start at the plane's crossing of the equator on 20.5 March and move "
            "evenly along the plane; the average angle comes out a few degrees from −90°.",
            "完全不用公式：让太阳在 3 月 20.5 日从这个平面与赤道的交点出发，沿平面匀速移动；平均角离 −90° 几度。")],
     "explore": [
         _s("Shift every date by 11 days (Old Style): the angle moves to about −100.6°. Which picture does that favour?",
            "把每个日期挪 11 天（旧历）：角变为约 −100.6°。这更支持哪一种图像？"),
         _s("Refit u(t) from the first half of the readings only (to 1737). Does the angle stay near −90°?",
            "只用前一半读数（到 1737 年）重新拟合 u(t)。角仍在 −90° 附近吗？"),
         _s("Add to the fit a part that follows the Sun's direction (a parallax term, one size for all stars) and "
            "fit it together with κ. How large can it be?",
            "在拟合中加一项跟随太阳方向的部分（视差项，所有星一个大小），与 κ 一起拟合。它最大能有多大？")]},

    {"id": "pulsar",
     "tables": {"pulsar_residuals": ["mjd_tt", "resid_ms", "resid_pulse_periods", "beyond_quarter_pulse"]},
     "reproduce": [
         _s("The rms of `resid_ms` is 2.6 ms and the largest |`resid_ms`| is 28 ms, 3.45 pulses (`resid_pulse_periods`).",
            "`resid_ms` 的均方根是 2.6 ms，最大的 |`resid_ms`| 是 28 ms，即 3.45 个脉冲（`resid_pulse_periods`）。"),
         _s("The share of rows with `beyond_quarter_pulse` is 14 %. Count the rows beyond five times the rms: 2.3 %, "
            "above the 2 % the rules allow, which is why the fit stopped.",
            "`beyond_quarter_pulse` 为真的行占 14 %。数一数超过五倍均方根的行：2.3 %，超过规则允许的 2 %，所以拟合停止。")],
     "explore": [
         _s("Compute a periodogram of `resid_ms` against `mjd_tt`. Is there power left near 400 or 220 days, the "
            "ripples a gravity-free model has to discover?",
            "对 `resid_ms`（以 `mjd_tt` 为时间）算周期图。400 天或 220 天附近还有功率吗？那是不用引力的模型要自己找出的起伏。"),
         _s("Plot `resid_ms` against time: are the large residuals at the ends of the span, or where timing is sparse?",
            "画 `resid_ms` 对时间：大残差在时间跨度的两端，还是在计时稀疏的地方？")]},

    {"id": "orbit-shape",
     "tables": {"hmi_daily_radius": ["date", "r_px"]},
     "reproduce": [
         _s("The largest `r_px` is 1936.68 px on 2020-01-05 and the smallest 1872.88 px on 2020-07-05; their ratio "
            "is 1936.68 / 1872.88 = 1.03407.",
            "最大的 `r_px` 是 2020-01-05 的 1936.68 像素，最小的是 2020-07-05 的 1872.88 像素；比值 1936.68 ÷ 1872.88 = 1.03407。"),
         _s("Take second differences of `r_px` from day to day: their rms gives the scatter of the limb fit, "
            "about 0.004 px.",
            "取 `r_px` 逐日的二阶差分：其均方根给出边缘拟合的散布，约 0.004 像素。"),
         _s("Multiply 1.03407 by 1 ∓ 0.00290 (the allowances of section 9.4) for the interval 1.031–1.0371, and "
            "e = (Q − 1)/(Q + 1) for 0.0153–0.0182.",
            "把 1.03407 乘以 1 ∓ 0.00290（第 9.4 节的余量）得区间 1.031–1.0371，再由 e = (Q − 1)/(Q + 1) 得 0.0153–0.0182。")],
     "explore": [
         _s("Fit `r_px` with a constant plus a sine and cosine of 365.25 days: the relative amplitude is close to e.",
            "用常数加 365.25 天的正弦与余弦拟合 `r_px`：相对振幅接近 e。"),
         _s("Change ε, the allowed drift of the fitted size, to 10⁻⁴: how narrow does Q become?",
            "把 ε（拟合大小允许的漂移）改为 10⁻⁴：Q 会变得多窄？")]},
]
