"""Open dataset of Z12 (design/033): the tables this study computed, for Hugging Face and the Wiki.

Every table is built only from ``results/*.json`` written by ``run.py``; nothing is edited by hand.
Text fields are bilingual ({"en", "zh"}); see ``astrolab/datasets.py`` for the contract.
"""
from __future__ import annotations

import json
import math
from functools import lru_cache
from pathlib import Path

import pandas as pd

REPO = "astrolab-z12-solar-system-scale-and-gravity"
WIKI = "Study-015-z12-solar-system-scale-and-gravity"
TAGS = ["solar-system", "astrometry", "celestial-mechanics", "transit-circle", "ephemeris-free", "gravity"]

TITLE = {
    "en": "Z12 · Scale and gravity of the Solar System: transit-circle residuals, the fitted motion and its parameters",
    "zh": "Z12 · 太阳系的尺度与引力：子午环残差、拟合出的运动及其参数",
}
SUMMARY = {
    "en": "The astrolab zero-assumption study Z12 fits the motions of the Sun and the planets to 8251 places measured "
          "with US Naval Observatory transit circles in 1977–1995, with no ephemeris and without assuming the law of "
          "gravitation: the power of the distance q, the light time τ, the masses and the Earth's orbit all come out of "
          "one fit. This dataset publishes what that fit produced: the residual of every observed coordinate, the fitted "
          "path of the Earth–Moon barycentre, all 115 fitted parameters with their σ, the shifts of the eight analysis "
          "variants, the scatter of every instrument × body × coordinate set, and the five moon orbits used to weigh "
          "Jupiter, Saturn and Uranus. You can redo the checks yourself: look for the light-time signal, the "
          "two-minute clock offset of the Black Birch telescope, or Kepler's laws in the Earth's path.",
    "zh": "astrolab 零预设系列研究 Z12 不用任何历表、也不假定引力定律，用美国海军天文台子午环在 1977–1995 年测得的 8251 个位置，"
          "拟合太阳与行星的运动：距离的幂次 q、光行时间 τ、各天体质量与地球轨道都出自同一个拟合。本数据集公开这个拟合产生的东西："
          "每个观测坐标的残差、拟合出的地月质心路径、全部 115 个拟合参数及其 σ、八个分析变体造成的移动、每个“仪器 × 天体 × 坐标”"
          "集合的离散，以及用来称量木星、土星、天王星的五颗卫星的轨道。你可以自己重做这些检验：找光行时间的信号、Black Birch "
          "望远镜约两分钟的时钟偏移，或者地球路径中的开普勒定律。",
}

SOURCES = {
    "usno_w1j00_w2j00": {
        "name": {"en": "USNO transit-circle catalogues W1J00 and W2J00, solar-system places (Rafferty, Holdenried & Urban 2016; CDS I/334)",
                 "zh": "美国海军天文台子午环星表 W1J00 与 W2J00 的太阳系天体位置（Rafferty、Holdenried 与 Urban 2016；CDS I/334）"},
        "url": "https://cdsarc.cds.unistra.fr/viz-bin/cat/I/334",
        "terms": {"en": "CDS general terms: use each catalogue under its own licence and cite it with CDS/VizieR; the catalogue is a US Naval Observatory publication (a US-government work) and its ReadMe names no restriction.", "zh": "CDS 通用条款：各星表按其自身许可使用，并引用星表与 CDS/VizieR；该星表是美国海军天文台的出版物（美国政府作品），其 ReadMe 未写任何限制。"},
        "terms_url": "https://cds.unistra.fr/legals/", "checked": "2026-12-25",
        "ack": {"en": "Rafferty, Holdenried & Urban 2016, Publ. USNO 2nd ser. XXVII part 1 (W1J00), and Holdenried & Rafferty 2016, part 2 (W2J00); VizieR catalogue I/334. This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France (doi:10.26093/cds/vizier; Ochsenbein, Bauer & Marcout 2000, A&AS 143, 23).", "zh": "Rafferty、Holdenried 与 Urban 2016，美国海军天文台出版物第二辑第 XXVII 卷第 1 部分（W1J00），以及 Holdenried 与 Rafferty 2016，第 2 部分（W2J00）；VizieR 星表 I/334。本研究使用了法国斯特拉斯堡 CDS 的 VizieR 星表访问工具（doi:10.26093/cds/vizier；Ochsenbein、Bauer 与 Marcout 2000，A&AS 143, 23）。"},
    },
    "cmc": {
        "name": {"en": "Carlsberg Meridian Catalogues 1–11, solar-system places (CDS I/256)",
                 "zh": "卡尔斯伯格子午环星表 1–11 的太阳系天体位置（CDS I/256）"},
        "url": "https://cdsarc.cds.unistra.fr/viz-bin/cat/I/256",
        "terms": {"en": "CDS general terms: use each catalogue under its own licence (CDS lists Open Licence, ODbL or CC BY) and cite it with CDS/VizieR; the catalogue's ReadMe names no licence. Only fitted moon parameters derived from it are published here.", "zh": "CDS 通用条款：各星表按其自身许可使用（CDS 列出开放许可、ODbL 或 CC BY），并引用星表与 CDS/VizieR；该星表的 ReadMe 未写许可。这里只发布由它拟合出的卫星参数。"},
        "terms_url": "https://cds.unistra.fr/legals/", "checked": "2026-12-25",
        "ack": {"en": "Carlsberg Meridian Catalogs Number 1–11 (1999), Copenhagen University Observatory, Royal Greenwich Observatory and Real Instituto y Observatorio de la Armada en San Fernando; VizieR catalogue I/256. This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France (doi:10.26093/cds/vizier).", "zh": "Carlsberg 子午环星表第 1–11 号（1999），哥本哈根大学天文台、皇家格林尼治天文台与圣费尔南多皇家海军天文台；VizieR 星表 I/256。本研究使用了法国斯特拉斯堡 CDS 的 VizieR 星表访问工具（doi:10.26093/cds/vizier）。"},
    },
    "iers_eop": {
        "name": {"en": "IERS Earth orientation parameters EOP 20 C04 (daily UT1−UTC)",
                 "zh": "IERS 地球定向参数 EOP 20 C04（每日 UT1−UTC）"},
        "url": "https://hpiers.obspm.fr/iers/eop/eopc04/",
        "terms": {"en": "No licence or terms are stated in the C04 files, their readme or the IERS Earth Orientation Centre pages.", "zh": "C04 文件、其说明文件与 IERS 地球定向中心网页均未写许可或条款。"},
        "terms_url": "https://eoc.obspm.fr/products/combined/C04.html", "checked": "2026-12-25",
        "ack": {"en": "Earth orientation data: IERS EOP 20 C04, IERS Earth Orientation Centre, Paris Observatory (Bizouard et al. 2019, J. Geod. 93, 621, for the C04 series).", "zh": "地球定向数据：IERS EOP 20 C04，IERS 地球定向中心，巴黎天文台（C04 序列见 Bizouard 等 2019，J. Geod. 93, 621）。"},
    },
    "iers_leap": {
        "name": {"en": "IERS leap-second table Leap_Second.dat (TAI−UTC)",
                 "zh": "IERS 闰秒表 Leap_Second.dat（TAI−UTC）"},
        "url": "https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat",
        "terms": {"en": "No licence or terms are stated in the file or on the IERS Earth Orientation Centre pages.", "zh": "文件与 IERS 地球定向中心网页均未写许可或条款。"},
        "terms_url": "https://hpiers.obspm.fr/eoppc/eop/eopc04/readme", "checked": "2026-12-25",
        "ack": {"en": "Leap seconds: IERS Bulletin C, Leap_Second.dat, IERS Earth Orientation Centre, Paris Observatory.", "zh": "闰秒：IERS C 公报 Leap_Second.dat，IERS 地球定向中心，巴黎天文台。"},
    },
    "jpl_horizons": {
        "name": {"en": "JPL Horizons: start states of Ceres, Pallas, Vesta and ten other minor planets at t₀ (search start only, never data)",
                 "zh": "JPL Horizons：谷神星、智神星、灶神星及另外十颗小行星在 t₀ 的初始状态（只作搜索起点，从不作为数据）"},
        "url": "https://ssd.jpl.nasa.gov/horizons/",
        "terms": {"en": "No usage or redistribution terms are stated; JPL's Solar System Dynamics group asks for a citation. Used only as search start states, not published here.", "zh": "未写使用或再分发条款；JPL 太阳系动力学组请求引用。这里只用作搜索的起始状态，不在此发布。"},
        "terms_url": "https://ssd.jpl.nasa.gov/about", "checked": "2026-12-25",
        "ack": {"en": "NASA/JPL Solar System Dynamics, Horizons system, https://ssd.jpl.nasa.gov (data retrieved 2026-12).", "zh": "NASA/JPL 太阳系动力学组，Horizons 系统，https://ssd.jpl.nasa.gov（2026 年 12 月取得）。"},
    },
}

CITATION = """@misc{astrolab_z12_2026,
  author       = {{astrolab (sudoghut)}},
  title        = {Zero-assumption Z12: Scale and gravity of the Solar System},
  year         = {2026},
  howpublished = {astrolab study 015-z12-solar-system-scale-and-gravity},
  url          = {https://github.com/sudoghut/astrolab/tree/main/studies/015-z12-solar-system-scale-and-gravity}
}"""

# ------------------------------------------------------------------------------------------------ constants of the code
# These mirror s12_orbits.py / run.py; they decode the integer and short codes in results/*.json.
T0_JD = 2446800.5                                   # t₀ = 1987-01-23 00:00 TT (s12_orbits.T0_JD)
T0 = pd.Timestamp("1987-01-23 00:00:00")            # the same instant as a calendar date, TT
PLANETS = ["Mercury", "Venus", "EMB", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]   # s12_orbits.PLANETS
GROUP_CATALOGUE = {"W1": "W1J00", "W6": "W2J00", "B7": "W2J00"}
GROUP_TELESCOPE = {"W1": "Washington six-inch transit circle", "W6": "Washington six-inch transit circle",
                   "B7": "Black Birch seven-inch transit circle (New Zealand)"}
ARCSEC = math.pi / 648000.0
DAY_S = 86400.0
VARIANT_CHANGE = {
    "V0": ("integration step 0.5 day instead of 1 day", "积分步长 0.5 天而不是 1 天"),
    "V1": ("undo IAU 2006/2000A precession-nutation instead of IAU 1976/1980", "撤销 IAU 2006/2000A 岁差章动而不是 IAU 1976/1980"),
    "V2": ("UT1 used as the time argument (no UT1→TT conversion)", "以 UT1 作为时间（不做 UT1→TT 换算）"),
    "V3": ("free phase term per disk planet and one common deflection term", "每颗有圆面的行星一个自由位相项，加一个共同的偏折项"),
    "V4": ("constant offsets for the Sun only (none for the planets)", "只保留太阳的常数偏移（行星不加偏移）"),
    "V5": ("drop single-limb Venus (P, F, N, S) and Saturn-ring (R) observations", "去掉金星单边缘（P、F、N、S）与土星光环（R）观测"),
    "V6": ("Ceres, Pallas and Vesta added as massive bodies with free constants", "把谷神星、智神星、灶神星作为常数自由的有质量天体加入"),
    "V7": ("clip at 4σ_g instead of 5σ_g", "按 4σ_g 而不是 5σ_g 剔除"),
}


@lru_cache(maxsize=None)
def _load(results: str, name: str) -> dict:
    return json.loads((Path(results) / f"{name}.json").read_text(encoding="utf-8"))


def _tt_datetime(t_days) -> pd.Series:
    """Days of TT from t₀ -> calendar date-time in TT, rounded to the second."""
    return (T0 + pd.to_timedelta(pd.Series(t_days, dtype=float), unit="D")).dt.round("s")


def _theta(results: Path) -> dict:
    o = _load(str(results), "orbits")
    return dict(zip(o["names"], o["theta"]))


def _param_meta(name: str) -> dict:
    """kind, body, group, component and unit of a fitted parameter, from its name in orbits.json."""
    p = name.split(".")
    m = dict(kind=None, body=None, group=None, component=None, unit="—")
    if p[0] in PLANETS:
        m.update(body=p[0], component=p[1])
        m.update(kind="initial_velocity", unit="U/d") if p[1].startswith("v") else m.update(kind="initial_position", unit="U")
    elif name == "q":
        m.update(kind="gravity_index")
    elif p[0] == "mu":
        m.update(kind="mass_ratio", body=p[1])
    elif name == "tau":
        m.update(kind="light_time", unit="d/U")
    elif name == "tau_ab":
        m.update(kind="aberration_nuisance", unit="d/U")
    elif p[0] == "rot":
        m.update(kind="frame_rotation", component=p[1], unit="rad/d")
    elif p[0] == "moon" and p[1].startswith("w_"):
        m.update(kind="moon_frequency", component=p[1], unit="rad/d")
    elif p[0] == "moon":
        m.update(kind="moon_amplitude", component=f"{p[1]}.{p[2]}", unit="U")
    elif p[0] == "off":
        m.update(kind="offset", body=p[1], group=p[2], component="dec" if p[3] == "de" else p[3], unit="″")
    elif p[0] == "dt":
        m.update(kind="epoch_offset", group=p[1], unit="d")
    else:
        raise ValueError(f"unknown parameter {name!r}")
    return m


# ------------------------------------------------------------------------------------------------ builders
def build_residuals(results: Path) -> pd.DataFrame:
    r = _load(str(results), "residuals")
    th = _theta(results)
    tau = th["tau"]
    dt_s = {"W1": 0.0, "W6": th["dt.W6"] * DAY_S, "B7": th["dt.B7"] * DAY_S}

    def status(val, active):
        return "not_observed" if val is None else ("used" if active else "clipped")
    n = len(r["t"])
    df = pd.DataFrame({
        "obs_id": range(n),
        "t_tt_d": r["t"],
        "datetime_tt": _tt_datetime(r["t"]),
        "body": ["Sun" if b < 0 else PLANETS[b] for b in r["body"]],
        "group": r["tel"],
        "catalogue": [GROUP_CATALOGUE[g] for g in r["tel"]],
        "telescope": [GROUP_TELESCOPE[g] for g in r["tel"]],
        "resid_ra_arcsec": [float("nan") if x is None else x for x in r["ra"]],
        "resid_dec_arcsec": [float("nan") if x is None else x for x in r["de"]],
        "status_ra": [status(x, a) for x, a in zip(r["ra"], r["active_ra"])],
        "status_dec": [status(x, a) for x, a in zip(r["de"], r["active_de"])],
        "geocentric_distance_u": r["rho_U"],
        "light_time_min": [round(x * tau * 1440.0, 4) for x in r["rho_U"]],
        "epoch_offset_s": [round(dt_s[g], 2) for g in r["tel"]],
    })
    return df


def build_earth_path(results: Path) -> pd.DataFrame:
    e = _load(str(results), "earth_path")
    return pd.DataFrame({
        "t_tt_d": e["t"], "datetime_tt": _tt_datetime(e["t"]),
        "x_u": e["x"], "y_u": e["y"], "z_u": e["z"], "r_u": e["r"], "h_u2_per_d": e["h"],
    })


def build_parameters(results: Path) -> pd.DataFrame:
    o = _load(str(results), "orbits")
    iv = o["parameters"]
    rows = []
    for name, val, sd in zip(o["names"], o["theta"], o["sigma"]):
        m = _param_meta(name)
        p = iv.get(name)
        rows.append(dict(name=name, kind=m["kind"], body=m["body"], group=m["group"], component=m["component"],
                         unit=m["unit"], value=val, sigma=sd, held=bool(sd == 0.0),
                         interval_lo=p["lo"] if p else float("nan"), interval_hi=p["hi"] if p else float("nan"),
                         delta=p["delta"] if p else float("nan"), delta_variant=p["delta_variant"] if p else None))
    return pd.DataFrame(rows)


def build_variants(results: Path) -> pd.DataFrame:
    o = _load(str(results), "orbits")
    iv = o["parameters"]
    rows = []
    for v, d in o["variants"].items():
        for k in d["values"]:
            rows.append(dict(variant=v, change=VARIANT_CHANGE[v][0], change_zh=VARIANT_CHANGE[v][1], parameter=k,
                             unit=_param_meta(k)["unit"], primary_value=iv[k]["value"], variant_value=d["values"][k],
                             shift=d["shift"][k], shift_sigma=d["shift_sigma"][k],
                             sets_delta=bool(iv[k]["delta_variant"] == v), variant_passes=bool(d["passes"])))
    return pd.DataFrame(rows)


def build_moons(results: Path) -> pd.DataFrame:
    o = _load(str(results), "orbits")
    floor = o["params"]["moon_floor"]
    rows = []
    for mn, m in o["S6"]["moons"].items():
        rows.append(dict(moon=mn, planet=m["planet"], n_coords=m["n"], period_d=m["period_d"], a_u=m["a_U"], e=m["e"],
                         sigma_arcsec=m["sigma_arcsec"], clipped_fraction=m["clipped_fraction"], inflation_f=m["F"],
                         mu_ratio=m["mu_ratio"], mu_ratio_sigma=m["mu_ratio_sd"], delta_variants=m["delta"],
                         floor=floor * abs(m["mu_ratio"]), interval_lo=m["lo"], interval_hi=m["hi"],
                         converged=bool(m["converged"]), stopped=bool(m["stop"])))
    return pd.DataFrame(rows)


def build_gates(results: Path) -> pd.DataFrame:
    o = _load(str(results), "orbits")
    P = o["params"]
    rms = o["S2"]["rms_by_set_arcsec"]
    fb = o["F_by_set"]
    rows = []
    for cfg in ("prereg", "amend1"):
        for s, d in o["configurations"][cfg]["gates"]["sets"].items():
            g, b, c = s.split(".")
            ok = d["n"] < 20 or (d["clipped_fraction"] <= P["max_clip_set"] and d["sigma_arcsec"] <= P["max_sigma"])
            rows.append(dict(configuration=cfg, set_name=s, group=g, body=b, coordinate="dec" if c == "de" else c,
                             n_coords=d["n"], clipped_fraction=d["clipped_fraction"], sigma_g_arcsec=d["sigma_arcsec"],
                             rms_arcsec=rms.get(s, float("nan")) if cfg == "amend1" else float("nan"),
                             binned_chi2_10d=fb.get(s, float("nan")) if cfg == "amend1" else float("nan"),
                             passes_set_gate=bool(ok)))
    return pd.DataFrame(rows)


# ------------------------------------------------------------------------------------------------ shared text
_FIT_EN = ("The fit (README 4.2–4.4, amended configuration of 4.9): the Sun at the origin and eight bodies (Mercury, Venus, "
           "the Earth–Moon barycentre EMB, Mars, Jupiter, Saturn, Uranus, Neptune) moving under pairwise attractions "
           "μ_j d^−q with one free power q; the unit of length U is fixed by the convention μ☉ = (2π/365.25)² U³ d⁻²; "
           "integration by a fixed-step 8th-order Runge–Kutta (Dormand–Prince 8(5,3) coefficients), step 1 day, forward "
           "and backward from t₀, with quintic Hermite interpolation between steps. The observer is the geocentre = EMB + "
           "a monthly wobble whose periods are searched in the data (sidereal 27.3172 d and draconic 27.2116 d found; the "
           "anomalistic month was not unique and is held out). A place is the direction to the body at the retarded time "
           "t − τ|r − G| (three iterations, τ free, in days per U), plus a free aberration nuisance term τ_ab, turned by a "
           "free star-frame rotation ω (t − t₀). Amendment 1: for the W6 and B7 groups the time used is the catalogue "
           "epoch plus one free offset per group, dt(W6) and dt(B7); W1 is the time reference. 102 free parameters, "
           "Levenberg–Marquardt with forward-difference Jacobian, converged when χ² changes by less than 10⁻⁴ of itself.")
_FIT_ZH = ("拟合（README 4.2–4.4，4.9 的修订配置）：太阳在原点，八个天体（水星、金星、地月质心 EMB、火星、木星、土星、天王星、海王星）"
           "在成对吸引 μ_j d^−q 下运动，所有成对作用共用一个自由的幂次 q；长度单位 U 由约定 μ☉ = (2π/365.25)² U³ d⁻² 定义；"
           "用定步长八阶龙格–库塔法（Dormand–Prince 8(5,3) 系数）积分，步长 1 天，从 t₀ 向前、向后，步间用五次埃尔米特插值。"
           "观测者在地心 = EMB + 一个逐月晃动，其周期从数据中搜索（找到恒星月 27.3172 天与交点月 27.2116 天；近点月不唯一，不放进模型）。"
           "一个位置是指向天体在推迟时刻 t − τ|r − G| 的方向（迭代三次，τ 自由，以天/U 计），加上自由的光行差冗余项 τ_ab，"
           "再按自由的恒星参考架转动 ω (t − t₀) 旋转。修订 1：W6 与 B7 两组使用的时刻是星表历元加上每组一个自由偏移 dt(W6)、dt(B7)；"
           "W1 是时间参照。共 102 个自由参数，用列文伯格–马夸特法拟合，雅可比矩阵用前向差分，χ² 的相对变化小于 10⁻⁴ 即收敛。")

_READ_EN = ("Read the USNO files w1j00sol.dat and w2j00sol.dat (CDS I/334) by the byte columns of the catalogue's ReadMe: "
            "object name, right ascension (hours, minutes, seconds of time → degrees), declination (degrees, ′, ″), the "
            "epoch as a Julian date, and the limb codes of each coordinate. In W2J00 the telescope is read from bytes "
            "62–63: a code starting with \"6\" is the Washington six-inch (group W6), any other is the Black Birch "
            "seven-inch (group B7); every W1J00 row is the Washington six-inch (group W1). A coordinate whose seconds field "
            "is blank was not observed and is kept as missing.")
_READ_ZH = ("按星表 ReadMe 的字节位置读取 USNO 文件 w1j00sol.dat 与 w2j00sol.dat（CDS I/334）：天体名、赤经（时、分、秒 → 度）、"
            "赤纬（度、′、″）、以儒略日表示的历元，以及每个坐标的边缘代码。W2J00 中的望远镜从第 62–63 字节读出：以“6”开头的是华盛顿六英寸"
            "（组 W6），其他的是 Black Birch 七英寸（组 B7）；W1J00 的每一行都是华盛顿六英寸（组 W1）。秒字段为空的坐标没有观测，记为缺失。")

_KEEP_EN = ("Keep every record of the Sun, Mercury, Venus, Mars, Jupiter, Saturn, Uranus and Neptune, with no sampling and no "
            "time cut: 8251 places (W1 3203, W6 3305, B7 1743), 15 804 observed coordinates. The minor planets in the same "
            "files are not in this fit (they enter only variant V6 and exploration X1).")
_KEEP_ZH = ("保留太阳、水星、金星、火星、木星、土星、天王星、海王星的每一条记录，不抽样、不截取时间：共 8251 个位置（W1 3203、W6 3305、"
            "B7 1743），15 804 个观测坐标。同一文件中的小行星不进入本拟合（只用于变体 V6 与探索 X1）。")

_TIME_EN = ("Turn the catalogue epochs, which are Julian dates in UT1, into TT: TT − UT1 = (TAI − UTC) − (UT1 − UTC) + "
            "32.184 s, with UT1 − UTC from the daily IERS EOP 20 C04 series and TAI − UTC from the IERS leap-second "
            "table; TAI − UT1 is interpolated linearly between the daily values (it is smooth across leap seconds, unlike "
            "UT1 − UTC). Then t = JD(TT) − 2 446 800.5, days from t₀ = 1987-01-23 00:00 TT. TDB is not used. Variant V2 "
            "skips this step and uses UT1 directly.")
_TIME_ZH = ("把以 UT1 儒略日给出的星表历元换成 TT：TT − UT1 = (TAI − UTC) − (UT1 − UTC) + 32.184 秒，UT1 − UTC 取自 IERS EOP 20 C04 "
            "每日序列，TAI − UTC 取自 IERS 闰秒表；TAI − UT1 在每日值之间线性插值（它在闰秒处是平滑的，UT1 − UTC 则不是）。然后 "
            "t = JD(TT) − 2 446 800.5，即从 t₀ = 1987-01-23 00:00 TT 起的天数。不使用 TDB。变体 V2 跳过这一步，直接用 UT1。")

_WEIGHT_EN = ("Weights and clipping (README 4.4): the 36 sets are group × body × coordinate. Each set's scatter is "
              "σ_g = 1.4826 × median |residual| over its coordinates still in use, and each coordinate is weighted by "
              "1/σ_g. Residuals beyond 5σ_g are clipped; σ_g, weights and clipping are re-estimated and the fit repeated "
              "until the clipped set no longer changes (at most five rounds; the amended fit needed two). 5 of the 15 804 "
              "coordinates were clipped (4 in right ascension, 1 in declination).")
_WEIGHT_ZH = ("权重与剔除（README 4.4）：36 个集合 = 组 × 天体 × 坐标。每个集合的离散 σ_g = 1.4826 × 仍在使用的坐标残差绝对值的中位数，"
              "每个坐标的权重为 1/σ_g。超过 5σ_g 的残差剔除；重新估计 σ_g、权重与剔除并重新拟合，直到被剔除的集合不再变化（最多五轮；"
              "修订拟合用了两轮）。15 804 个坐标中剔除了 5 个（赤经 4 个、赤纬 1 个）。")

_F_EN = ("σ of every parameter is its standard error from the weighted fit's covariance multiplied by the inflation factor "
         "F = 1.4756 for errors correlated in time (README 4.5): in each set, residuals are averaged in 10-day bins, "
         "χ²_bin = Σ n_b m_b² / (σ_g² N_bins), and F is the largest √max(1, χ²_bin) over sets with at least 10 bins "
         "(here set by the W1 Sun declinations, χ²_bin = 2.18). The σ in this dataset already includes F.")
_F_ZH = ("每个参数的 σ 是加权拟合协方差给出的标准误差乘以针对时间相关误差的放大因子 F = 1.4756（README 4.5）：在每个集合中把残差按 10 天"
         "分箱平均，χ²_bin = Σ n_b m_b² / (σ_g² N_bins)，F 取所有至少有 10 个箱的集合中 √max(1, χ²_bin) 的最大值（这里由 W1 太阳赤纬"
         "决定，χ²_bin = 2.18）。本数据集中的 σ 已经包含 F。")

_ORIGIN_EN = ("What is observation and what is ours: the places and epochs are USNO's observations, already processed by "
              "USNO (rotation to the equator and equinox of date with IAU 1976 precession and IAU 1980 nutation, annual "
              "aberration from an ephemeris Earth velocity, diurnal parallax and aberration, limb and phase reductions to "
              "the centre); the study undoes the rotation, fits the aberration freely as τ_ab, and bounds the rest by "
              "variants V1, V3 and V5. Everything else in this table comes from our fit. The start values of the orbits "
              "(Standish's approximate J2000 elements, typed into s12_orbits.py) served only as a search start.")
_ORIGIN_ZH = ("哪些是观测、哪些是我们的：位置与历元是 USNO 的观测，已经过 USNO 的处理（用 IAU 1976 岁差与 IAU 1980 章动转到当日赤道与春分点、"
              "用历表地球速度加周年光行差、周日视差与周日光行差、把边缘与位相观测归算到中心）；本研究撤销那个旋转，把光行差作为 τ_ab "
              "自由拟合，其余由变体 V1、V3、V5 界定。本表其余内容都来自我们的拟合。轨道的初值（Standish 的 J2000 近似根数，写在 "
              "s12_orbits.py 中）只作搜索起点。")

_USNO = ["usno_w1j00_w2j00", "iers_eop", "iers_leap"]

# ------------------------------------------------------------------------------------------------ tables
TABLES = [
    {
        "name": "transit_circle_residuals",
        "title": {"en": "Every observed place minus the fitted motion", "zh": "每个观测位置减去拟合的运动"},
        "summary": {
            "en": "One row per transit-circle observation of the Sun or a planet (8251 rows, 1977-09-30 to 1995-10-21): when it was taken, "
                  "which body and which telescope, the residual in right ascension and declination after the final fit, "
                  "whether each coordinate was used, clipped or not observed, and the body's distance from the geocentre "
                  "in the fitted model. This is the table behind Figure 1 of the article.",
            "zh": "每次子午环对太阳或行星的观测一行（8251 行，1977-09-30 至 1995-10-21）：观测时刻、哪个天体、哪架望远镜、最终拟合后的赤经与赤纬残差、"
                  "每个坐标是被使用、被剔除还是没有观测，以及拟合模型中该天体到地心的距离。文章图 1 就是由这张表画出的。",
        },
        "used_in": {"en": "sections 3, 5 and 6 (Figures 0 and 1)", "zh": "第 3、5、6 节（图 0、图 1）"},
        "sources": _USNO,
        "preprocessing": [
            {"en": _READ_EN, "zh": _READ_ZH},
            {"en": _KEEP_EN, "zh": _KEEP_ZH},
            {"en": _TIME_EN, "zh": _TIME_ZH},
            {"en": _FIT_EN, "zh": _FIT_ZH},
            {"en": "Residuals are formed in the frame of date, where the catalogue gives its places: the model direction is "
                   "turned to the true equator and equinox of date by the IAU 1976/1980 precession-nutation matrix "
                   "(ERFA pnm80 at the TT epoch), the same rotation USNO applied to its reference stars; this is the same "
                   "as undoing that rotation on the places. resid_ra = (α_obs − α_model) × cos δ_model, with the RA "
                   "difference wrapped to ±180°, and resid_dec = δ_obs − δ_model, both in arcseconds; then the fitted "
                   "constant offset of that body × group × coordinate is subtracted for the disk bodies (Sun, Mercury, "
                   "Venus, Mars, Jupiter, Saturn; Uranus and Neptune have none and anchor the frame). Rounded to 0.001″.",
             "zh": "残差在当日坐标系中形成，星表的位置就给在那里：用 IAU 1976/1980 岁差章动矩阵（ERFA pnm80，取 TT 历元）把模型方向转到当日"
                   "真赤道与春分点，这正是 USNO 施加在参考星上的旋转；这等同于在位置上撤销这个旋转。resid_ra = (α_obs − α_model) × cos δ_model"
                   "（赤经差折算到 ±180° 内），resid_dec = δ_obs − δ_model，都以角秒计；然后对有圆面的天体（太阳、水星、金星、火星、木星、土星）"
                   "减去该“天体 × 组 × 坐标”拟合出的常数偏移（天王星与海王星没有偏移，作为参考架的锚）。取整到 0.001″。"},
            {"en": _WEIGHT_EN, "zh": _WEIGHT_ZH},
            {"en": "Columns added for convenience: datetime_tt is t converted to a calendar date-time in TT (rounded to the "
                   "second; TT runs ahead of UTC by 48.184 s in 1977 to 61.184 s in 1995); epoch_offset_s is the amendment-1 "
                   "offset of the row's group in seconds (dt × 86 400: W1 0, W6 +39.18 s, B7 −121.29 s), which the model "
                   "added to t (t_tt_d itself does not include it); geocentric_distance_u is the model's distance from the "
                   "geocentre to the body at the retarded time (for the Sun, the geocentre's distance from the Sun), rounded "
                   "to 10⁻⁵ U; light_time_min = geocentric_distance_u × τ × 1440 min/d with the fitted τ = 0.0055289 d/U.",
             "zh": "为方便加上的列：datetime_tt 是把 t 换成以 TT 计的日历日期时间（取整到秒；TT 比 UTC 快 48.184 秒（1977 年）到 61.184 秒"
                   "（1995 年））；epoch_offset_s 是该行所属组在修订 1 中的偏移，以秒计（dt × 86 400：W1 为 0，W6 为 +39.18 秒，B7 为 −121.29 秒），"
                   "模型把它加到 t 上（t_tt_d 本身不含它）；geocentric_distance_u 是模型中地心到天体在推迟时刻的距离（对太阳是地心到太阳的距离），"
                   "取整到 10⁻⁵ U；light_time_min = geocentric_distance_u × τ × 1440 分钟/天，τ 为拟合值 0.0055289 天/U。"},
            {"en": _ORIGIN_EN, "zh": _ORIGIN_ZH},
        ],
        "columns": [
            ("obs_id", "int", "—", {"en": "Row number in the order of the fit (W1J00 file order, then W2J00 file order).",
                                    "zh": "拟合中的行号（先按 W1J00 文件顺序，再按 W2J00 文件顺序）。"}),
            ("t_tt_d", "float", "d", {"en": "Catalogue epoch converted to TT, in days from t₀ = JD 2 446 800.5 = 1987-01-23 00:00 TT (negative before t₀). Observation (converted).",
                                      "zh": "换成 TT 的星表历元，从 t₀ = JD 2 446 800.5 = 1987-01-23 00:00 TT 起的天数（t₀ 之前为负）。观测（经换算）。"}),
            ("datetime_tt", "datetime", "TT", {"en": "The same instant as a calendar date-time in TT (not UTC), rounded to the second.",
                                              "zh": "同一时刻的日历日期时间，以 TT 计（不是 UTC），取整到秒。"}),
            ("body", "string", "—", {"en": "Observed body: Sun, Mercury, Venus, Mars, Jupiter, Saturn, Uranus or Neptune.",
                                     "zh": "被观测天体：Sun（太阳）、Mercury（水星）、Venus（金星）、Mars（火星）、Jupiter（木星）、Saturn（土星）、Uranus（天王星）或 Neptune（海王星）。"}),
            ("group", "string", "—", {"en": "Instrument group: W1 = W1J00 Washington six-inch (1977–1982); W6 = W2J00 Washington six-inch; B7 = W2J00 Black Birch seven-inch, New Zealand (1985–1995 for the Sun and planets).",
                                      "zh": "仪器组：W1 = W1J00 华盛顿六英寸（1977–1982）；W6 = W2J00 华盛顿六英寸；B7 = W2J00 新西兰 Black Birch 七英寸（太阳与行星为 1985–1995）。"}),
            ("catalogue", "string", "—", {"en": "Source catalogue file: W1J00 or W2J00 (CDS I/334).", "zh": "来源星表：W1J00 或 W2J00（CDS I/334）。"}),
            ("telescope", "string", "—", {"en": "The transit circle that took the observation.", "zh": "进行这次观测的子午环。"}),
            ("resid_ra_arcsec", "float", "″", {"en": "Residual in right ascension, (α_obs − α_model) × cos δ, an angle on the sky, after subtracting the fitted offset; missing if RA was not observed. Our fit.",
                                               "zh": "赤经残差 (α_obs − α_model) × cos δ，是天空上的角度，已减去拟合的偏移；赤经没有观测时缺失。我们的拟合。"}),
            ("resid_dec_arcsec", "float", "″", {"en": "Residual in declination, δ_obs − δ_model, after subtracting the fitted offset; missing if Dec was not observed. Our fit.",
                                                "zh": "赤纬残差 δ_obs − δ_model，已减去拟合的偏移；赤纬没有观测时缺失。我们的拟合。"}),
            ("status_ra", "string", "—", {"en": "used = in the final weighted fit; clipped = beyond 5σ_g and given zero weight; not_observed = the catalogue has no RA.",
                                          "zh": "used = 用于最终加权拟合；clipped = 超过 5σ_g，权重为零；not_observed = 星表没有赤经。"}),
            ("status_dec", "string", "—", {"en": "Same as status_ra, for declination.", "zh": "同 status_ra，对赤纬。"}),
            ("geocentric_distance_u", "float", "U", {"en": "Model distance from the geocentre to the body at the retarded time, in U (≈ astronomical units). Our fit.",
                                                     "zh": "模型中地心到天体在推迟时刻的距离，以 U 计（约等于天文单位）。我们的拟合。"}),
            ("light_time_min", "float", "min", {"en": "Light travel time over that distance, distance × τ × 1440, with the fitted τ. Our fit.",
                                                "zh": "光走过这段距离的时间，距离 × τ × 1440，τ 为拟合值。我们的拟合。"}),
            ("epoch_offset_s", "float", "s", {"en": "Amendment-1 time offset of the group added to t in the model: 0 for W1, +39.18 s for W6, −121.29 s for B7. Our fit.",
                                              "zh": "修订 1 中该组加到 t 上的时间偏移：W1 为 0，W6 为 +39.18 秒，B7 为 −121.29 秒。我们的拟合。"}),
        ],
        "questions": [
            {"en": "Plot resid_ra_arcsec of Mars from group B7 against time. These residuals already include amendment 1's fitted −121 s clock offset; compare their scatter with σ_g = 2.62″ of the pre-registered fit in gate_scatter. How far does Mars move across the sky in 121 s near opposition?",
             "zh": "画出 B7 组火星的 resid_ra_arcsec 对时间的图。这些残差已经包含修订 1 拟合出的 −121 秒时钟偏移；把它们的离散与 gate_scatter 中预注册拟合的 σ_g = 2.62″ 比较。火星在冲日附近 121 秒内在天空中移动多远？"},
            {"en": "Group by body and compute the rms of the used residuals in each coordinate. Which body is measured best, and why might the disk bodies (Sun, Venus) be worse than Uranus and Neptune?",
             "zh": "按天体分组，计算每个坐标中被使用残差的均方根。哪个天体测得最好？为什么有圆面的天体（太阳、金星）可能比天王星和海王星差？"},
            {"en": "Plot light_time_min against datetime_tt for Jupiter: the light time swings by about 13 minutes over a year. Bin the RA residuals by light time — is anything left over?",
             "zh": "画出木星的 light_time_min 对 datetime_tt 的图：光行时间在一年内摆动约 13 分钟。按光行时间对赤经残差分箱——还剩下什么吗？"},
            {"en": "Count the rows with status clipped or not_observed per group and body. Which telescope gives only one coordinate most often?",
             "zh": "按组与天体统计 status 为 clipped 或 not_observed 的行数。哪架望远镜最常只给出一个坐标？"},
        ],
        "build": build_residuals,
    },
    {
        "name": "earth_path",
        "title": {"en": "The fitted path of the Earth–Moon barycentre, 1977–1995", "zh": "拟合出的地月质心路径，1977–1995"},
        "summary": {
            "en": "The heliocentric position of the Earth–Moon barycentre (EMB) from the fitted motion, every fifth day over "
                  "the span of the observations (1319 rows), with its distance from the Sun and the specific angular "
                  "momentum |r × v|. From these the study states that the path stays within 7820 km of one ellipse with "
                  "the Sun at a focus and that the areal rate is constant to 2.5 × 10⁻⁵ (Kepler's first and second laws as "
                  "measured facts). Figure 3 of the article.",
            "zh": "由拟合出的运动得到的地月质心（EMB）日心位置，在观测时间范围内每五天一点（1319 行），附到太阳的距离与比角动量 |r × v|。"
                  "研究由此得出：路径与一个以太阳为焦点的椭圆相差不超过 7820 km，面积速率恒定到 2.5 × 10⁻⁵（开普勒第一、第二定律作为测得的事实）。"
                  "文章图 3。",
        },
        "used_in": {"en": "section 7 (Figure 3)", "zh": "第 7 节（图 3）"},
        "sources": _USNO,
        "preprocessing": [
            {"en": "Inputs are the same transit-circle places, time conversion and fit as the table transit_circle_residuals "
                   "(USNO W1J00/W2J00 read by byte columns; UT1 → TT with IERS C04 and leap seconds; 8251 places of the Sun "
                   "and seven planets; σ_g weights and 5σ_g clipping).",
             "zh": "输入与 transit_circle_residuals 表相同的子午环位置、时间换算与拟合（按字节读取 USNO W1J00/W2J00；用 IERS C04 与闰秒表把 UT1 "
                   "换成 TT；太阳与七颗行星的 8251 个位置；σ_g 权重与 5σ_g 剔除）。"},
            {"en": _FIT_EN, "zh": _FIT_ZH},
            {"en": "With the fitted parameters, integrate once more and take the EMB's heliocentric position and velocity "
                   "on a daily grid of TT from t = −3401 d (1977-10-01) to +3193 d (1995-10-21), the whole days inside the span "
                   "of the observations, by the same quintic Hermite interpolation; keep every fifth "
                   "day (1319 rows; the last kept sample is 1995-10-17). The full daily path is what the study fits its ellipse to.",
             "zh": "用拟合出的参数再积分一次，在 TT 的逐日网格（t = −3401 天（1977-10-01）到 +3193 天（1995-10-21），即观测时间范围内的整天）上，用同样的五次埃尔米特插值取 EMB "
                   "的日心位置与速度；每五天保留一点（1319 行；最后一点是 1995-10-17）。研究拟合椭圆用的是完整的逐日路径。"},
            {"en": "Frame: heliocentric, with the axes of the catalogue star frame at t₀ (equatorial: x toward the equinox, "
                   "z toward the celestial pole); the fitted frame rotation ω turns observed directions only, not the "
                   "integration. Positions rounded to 10⁻⁷ U, r = |position| to 10⁻⁸ U, h = |r × v| to 10⁻¹⁰ U²/d "
                   "(h/2 is the areal rate).",
             "zh": "坐标系：日心，轴为 t₀ 时星表的恒星参考架（赤道坐标：x 指向春分点，z 指向天极）；拟合出的参考架转动 ω 只作用于观测方向，"
                   "不作用于积分。位置取整到 10⁻⁷ U，r = |位置| 取整到 10⁻⁸ U，h = |r × v| 取整到 10⁻¹⁰ U²/天（h/2 为面积速率）。"},
            {"en": "Everything in this table is a model output of our fit, not an observation. It is the barycentre of the "
                   "Earth and Moon, not the Earth's centre (the geocentre adds the fitted monthly wobble). The best-fit "
                   "ellipse itself (results/earth_path.json, key 'ellipse') is a single row of five numbers and is not "
                   "tabulated here.",
             "zh": "本表全部是我们拟合的模型输出，不是观测。它是地月质心，不是地心（地心还要加上拟合出的逐月晃动）。最佳椭圆本身"
                   "（results/earth_path.json 的 'ellipse'）只有一行五个数，这里不列表。"},
        ],
        "columns": [
            ("t_tt_d", "float", "d", {"en": "Time in days of TT from t₀ = 1987-01-23 00:00 TT.", "zh": "从 t₀ = 1987-01-23 00:00 TT 起的 TT 天数。"}),
            ("datetime_tt", "datetime", "TT", {"en": "The same instant as a calendar date-time in TT.", "zh": "同一时刻的日历日期时间，以 TT 计。"}),
            ("x_u", "float", "U", {"en": "Heliocentric x of the EMB (toward the equinox), in U.", "zh": "EMB 的日心 x 坐标（指向春分点），以 U 计。"}),
            ("y_u", "float", "U", {"en": "Heliocentric y of the EMB (in the equator, 90° east of x), in U.", "zh": "EMB 的日心 y 坐标（在赤道面内，x 以东 90°），以 U 计。"}),
            ("z_u", "float", "U", {"en": "Heliocentric z of the EMB (toward the north celestial pole), in U.", "zh": "EMB 的日心 z 坐标（指向北天极），以 U 计。"}),
            ("r_u", "float", "U", {"en": "Distance of the EMB from the Sun, |r|, in U.", "zh": "EMB 到太阳的距离 |r|，以 U 计。"}),
            ("h_u2_per_d", "float", "U²/d", {"en": "Specific angular momentum |r × v| (twice the areal rate), in U² per day.", "zh": "比角动量 |r × v|（面积速率的两倍），以 U²/天计。"}),
        ],
        "questions": [
            {"en": "Find the yearly largest and smallest r_u and compute a_E = (r_max + r_min)/2 and e_E = (r_max − r_min)/(r_max + r_min). Do you get the study's 1.000013 U and 0.01671?",
             "zh": "找出每年 r_u 的最大与最小值，计算 a_E = (r_max + r_min)/2 与 e_E = (r_max − r_min)/(r_max + r_min)。能得到研究的 1.000013 U 与 0.01671 吗？"},
            {"en": "Plot h_u2_per_d against time. How constant is it, as (max − min)/mean? Which planets' pulls do the wiggles come from?",
             "zh": "画出 h_u2_per_d 对时间的图。它有多恒定，按（最大 − 最小）/平均计？这些起伏来自哪些行星的牵引？"},
            {"en": "Fit a plane through the points (x_u, y_u, z_u) and find its tilt against the equator: you should recover the obliquity of the ecliptic, about 23.44°.",
             "zh": "对点 (x_u, y_u, z_u) 拟合一个平面，求它相对赤道的倾角：你应该得到黄赤交角，约 23.44°。"},
        ],
        "build": build_earth_path,
    },
    {
        "name": "fit_parameters",
        "title": {"en": "All 115 parameters of the fitted motion, with σ and intervals", "zh": "拟合运动的全部 115 个参数，附 σ 与区间"},
        "summary": {
            "en": "Every parameter of the amended primary fit: starting positions and velocities of the eight bodies at t₀, "
                  "the power of the distance q, eight mass ratios μᵢ/μ☉, the light time τ, the aberration nuisance τ_ab, "
                  "the star-frame rotation ω, the Moon terms, the per-group offsets of the disk bodies and the two epoch "
                  "offsets of amendment 1. For the 16 headline parameters the final interval value ± (5σ + δ) is given.",
            "zh": "修订后主拟合的每一个参数：八个天体在 t₀ 的初始位置与速度、距离的幂次 q、八个质量比 μᵢ/μ☉、光行时间 τ、光行差冗余项 τ_ab、"
                  "恒星参考架转动 ω、月球项、有圆面天体每组的偏移，以及修订 1 的两个历元偏移。对 16 个主要参数给出最终区间：值 ±（5σ + δ）。",
        },
        "used_in": {"en": "sections 4, 6, 8, 10 and 11", "zh": "第 4、6、8、10、11 节"},
        "sources": _USNO,
        "preprocessing": [
            {"en": "Inputs and data handling as in transit_circle_residuals: USNO W1J00/W2J00 places read by byte columns, "
                   "UT1 → TT with IERS C04 and leap seconds, 8251 places of the Sun and seven planets, residuals in the "
                   "frame of date (IAU 1976/1980 rotation undone).",
             "zh": "输入与数据处理同 transit_circle_residuals：按字节读取 USNO W1J00/W2J00 位置，用 IERS C04 与闰秒表把 UT1 换成 TT，太阳与七颗"
                   "行星的 8251 个位置，在当日坐标系中形成残差（撤销 IAU 1976/1980 旋转）。"},
            {"en": _FIT_EN, "zh": _FIT_ZH},
            {"en": "Start (README 4.3): approximate J2000 elements (search start only), μᵢ = 0, τ = τ_ab = 0, ω = 0, q = 2, "
                   "offsets and Moon amplitudes 0. First an unweighted fit and two fits weighted by σ_g, then a 5σ_g "
                   "pre-clip, then the Moon search (periods 5–60 d on a frequency grid of step 0.1/span; a minimum is "
                   "accepted if the next local minimum is higher by Δχ² ≥ 100), then the weighted, clipped fit.",
             "zh": "起点（README 4.3）：J2000 近似根数（只作搜索起点），μᵢ = 0，τ = τ_ab = 0，ω = 0，q = 2，偏移与月球幅度为 0。先做一次不加权拟合与"
                   "两次按 σ_g 加权的拟合，再按 5σ_g 预剔除，然后搜索月球（周期 5–60 天，频率网格步长 0.1/时间跨度；次低局部极小比最小值高 Δχ² ≥ 100 "
                   "才接受），最后做加权、剔除的拟合。"},
            {"en": _WEIGHT_EN, "zh": _WEIGHT_ZH},
            {"en": _F_EN, "zh": _F_ZH},
            {"en": "Held parameters: the anomalistic-month frequency moon.w_a and the 12 amplitudes of the terms at ω_s ± ω_a "
                   "(moon.p.*, moon.m.*) were not fitted, because that frequency was not unique in the data; they are 0 "
                   "with σ = 0 (held = true). 115 − 13 = 102 free parameters.",
             "zh": "固定的参数：近点月频率 moon.w_a 与 ω_s ± ω_a 处各项的 12 个幅度（moon.p.*、moon.m.*）没有拟合，因为该频率在数据中不唯一；"
                   "它们为 0，σ = 0（held = true）。115 − 13 = 102 个自由参数。"},
            {"en": "Intervals (README 4.5), for q, τ, τ_ab, ω, dt and the eight μᵢ only: value ± (5σ + δ), where δ is the "
                   "largest |x_V − x| over the eight variants V0–V7 (each a complete refit from this solution; see "
                   "variant_shifts) and delta_variant names the variant that sets it. Other rows leave these columns empty.",
             "zh": "区间（README 4.5），只对 q、τ、τ_ab、ω、dt 与八个 μᵢ：值 ±（5σ + δ），δ 是八个变体 V0–V7（每个都是从本解出发的完整重拟合；见 "
                   "variant_shifts）中 |x_V − x| 的最大值，delta_variant 是决定它的变体。其他行这几列为空。"},
            {"en": "All values here are our fit, not observations. The kind, body, group, component and unit columns are "
                   "decoded from the parameter names in results/orbits.json.",
             "zh": "这里的值全部是我们的拟合，不是观测。kind、body、group、component 与 unit 列由 results/orbits.json 中的参数名解码。"},
        ],
        "columns": [
            ("name", "string", "—", {"en": "Parameter name as in the code, e.g. Mars.vx, mu.Jupiter, off.Sun.W1.ra, dt.B7.",
                                     "zh": "代码中的参数名，如 Mars.vx、mu.Jupiter、off.Sun.W1.ra、dt.B7。"}),
            ("kind", "string", "—", {"en": "initial_position, initial_velocity (at t₀, heliocentric, star-frame axes), gravity_index (q), mass_ratio (μᵢ/μ☉), light_time (τ), aberration_nuisance (τ_ab), frame_rotation (ω), moon_frequency, moon_amplitude, offset, epoch_offset.",
                                     "zh": "initial_position、initial_velocity（t₀ 时刻，日心，恒星参考架的轴）、gravity_index（q）、mass_ratio（μᵢ/μ☉）、light_time（τ）、aberration_nuisance（τ_ab）、frame_rotation（ω）、moon_frequency（月球频率）、moon_amplitude（月球幅度）、offset（偏移）、epoch_offset（历元偏移）。"}),
            ("body", "string", "—", {"en": "Body the parameter belongs to (EMB = Earth–Moon barycentre); empty if none.", "zh": "参数所属天体（EMB = 地月质心）；没有则为空。"}),
            ("group", "string", "—", {"en": "Instrument group W1, W6 or B7 for offsets and epoch offsets; empty otherwise.", "zh": "偏移与历元偏移所属的仪器组 W1、W6 或 B7；其他为空。"}),
            ("component", "string", "—", {"en": "x, y, z, vx, vy, vz; ra or dec for offsets; w_s / w_d / w_a (sidereal, draconic, anomalistic) for Moon frequencies; term.cx … term.sz (cosine/sine amplitude vectors of terms s, d, p = ω_s + ω_a, m = ω_s − ω_a) for Moon amplitudes.",
                                          "zh": "x、y、z、vx、vy、vz；偏移为 ra 或 dec；月球频率为 w_s / w_d / w_a（恒星月、交点月、近点月）；月球幅度为 term.cx … term.sz（项 s、d、p = ω_s + ω_a、m = ω_s − ω_a 的余弦/正弦幅度向量）。"}),
            ("unit", "string", "—", {"en": "Unit of value and sigma: U, U/d, d/U, rad/d, ″ (arcsec), d, or — for ratios.", "zh": "value 与 sigma 的单位：U、U/d、d/U、rad/d、″（角秒）、d，比值为 —。"}),
            ("value", "float", "see unit", {"en": "Fitted value. To convert: rot.* × 365.25 × 206 264.8 gives ″ per year; dt.* × 86 400 gives seconds; 2π / moon.w_* gives the period in days.",
                                           "zh": "拟合值。换算：rot.* × 365.25 × 206 264.8 得每年角秒；dt.* × 86 400 得秒；2π / moon.w_* 得以天计的周期。"}),
            ("sigma", "float", "see unit", {"en": "Standard error, already multiplied by F = 1.4756; 0 for held parameters.", "zh": "标准误差，已乘以 F = 1.4756；固定参数为 0。"}),
            ("held", "bool", "—", {"en": "True if the parameter was held at 0 (not fitted).", "zh": "参数固定为 0（未拟合）时为 True。"}),
            ("interval_lo", "float", "see unit", {"en": "Lower end of value − (5σ + δ); headline parameters only.", "zh": "值 −（5σ + δ）的下端；只对主要参数。"}),
            ("interval_hi", "float", "see unit", {"en": "Upper end of value + (5σ + δ); headline parameters only.", "zh": "值 +（5σ + δ）的上端；只对主要参数。"}),
            ("delta", "float", "see unit", {"en": "δ, the largest shift of this parameter over the variants V0–V7.", "zh": "δ，该参数在变体 V0–V7 上的最大移动。"}),
            ("delta_variant", "string", "—", {"en": "The variant that sets δ.", "zh": "决定 δ 的变体。"}),
        ],
        "questions": [
            {"en": "Take q and its sigma: how many σ is q from exactly 2? Compare the interval width with the 1.6 × 10⁻⁷ by which a power law would mimic the relativistic advance of Mercury's perihelion.",
             "zh": "取 q 与它的 sigma：q 离 2 有几个 σ？把区间宽度与幂律模仿水星近日点相对论进动所需的 1.6 × 10⁻⁷ 比较。"},
            {"en": "Convert the three frame_rotation values to arcseconds per year. Which axis is least well constrained, and why might z be harder than x?",
             "zh": "把三个 frame_rotation 值换成每年角秒。哪个轴约束最差？为什么 z 轴可能比 x 轴难？"},
            {"en": "Turn 1/mu.Jupiter, 1/mu.Saturn … into 'how many planets make one Sun' and compare with the IAU values you know. Which masses are weakest, and is it the planets with few neighbours?",
             "zh": "把 1/mu.Jupiter、1/mu.Saturn……换成“多少个行星等于一个太阳”，与你知道的 IAU 值比较。哪些质量最弱？是不是那些邻居少的行星？"},
            {"en": "From moon.w_s and moon.w_d compute the two months in days. What is the period of the beat between them, and what does it correspond to?",
             "zh": "由 moon.w_s 与 moon.w_d 算出两个月的天数。它们之间的拍频周期是多少，对应什么现象？"},
        ],
        "build": build_parameters,
    },
    {
        "name": "variant_shifts",
        "title": {"en": "How the eight analysis variants move each headline parameter", "zh": "八个分析变体对每个主要参数的移动"},
        "summary": {
            "en": "Each variant V0–V7 changes one analysis choice (step size, precession model, time scale, phase terms, "
                  "offsets, single-limb data, minor-planet masses, clipping level) and refits everything from the primary "
                  "solution. This table gives, per variant and headline parameter, the refitted value and its shift, also "
                  "in units of the primary σ. The largest shift per parameter is δ, added to 5σ in every interval. "
                  "Figure 6 of the article.",
            "zh": "每个变体 V0–V7 改变一项分析选择（步长、岁差模型、时间尺度、位相项、偏移、单边缘数据、小行星质量、剔除水平），并从主解出发重拟合全部参数。"
                  "本表按变体与主要参数给出重拟合的值及其移动，也以主拟合的 σ 为单位给出。每个参数的最大移动就是 δ，加在每个区间的 5σ 之外。文章图 6。",
        },
        "used_in": {"en": "section 11 (Figure 6)", "zh": "第 11 节（图 6）"},
        "sources": _USNO + ["jpl_horizons"],
        "preprocessing": [
            {"en": "The primary solution is the amended fit described for transit_circle_residuals and fit_parameters "
                   "(USNO W1J00/W2J00 places, UT1 → TT with IERS, power-law N-body model, σ_g weights, 5σ_g clipping).",
             "zh": "主解是 transit_circle_residuals 与 fit_parameters 中描述的修订拟合（USNO W1J00/W2J00 位置，用 IERS 把 UT1 换成 TT，幂律 N 体模型，"
                   "σ_g 权重，5σ_g 剔除）。"},
            {"en": "Each variant rebuilds the observations with one change (README 4.5): V0 step 0.5 d; V1 the IAU 2006/2000A "
                   "precession-nutation (ERFA pnm06a) instead of IAU 1976/1980; V2 no UT1 → TT conversion; V3 a free phase "
                   "term ∝ (1 − cos i)/Δ per disk planet toward the Sun's direction plus one common term ∝ cot(E/2); V4 "
                   "offsets for the Sun only; V5 Venus single-limb (P, F, N, S) and Saturn-ring (R) coordinates dropped; "
                   "V6 Ceres, Pallas and Vesta added as massive bodies, started from JPL Horizons states at t₀ (search start "
                   "only) and first fitted alone to their own W1J00/W2J00 places; V7 clipping at 4σ_g.",
             "zh": "每个变体只改一处并重新构建观测（README 4.5）：V0 步长 0.5 天；V1 用 IAU 2006/2000A 岁差章动（ERFA pnm06a）而不是 IAU 1976/1980；"
                   "V2 不做 UT1 → TT 换算；V3 每颗有圆面的行星加一个朝太阳方向、∝ (1 − cos i)/Δ 的自由位相项，再加一个 ∝ cot(E/2) 的共同项；"
                   "V4 只保留太阳的偏移；V5 去掉金星单边缘（P、F、N、S）与土星光环（R）坐标；V6 把谷神星、智神星、灶神星作为有质量天体加入，"
                   "初值取 JPL Horizons 在 t₀ 的状态（只作搜索起点），先单独用它们自己的 W1J00/W2J00 位置拟合；V7 按 4σ_g 剔除。"},
            {"en": "Each variant is a complete weighted, clipped refit started from the primary solution, judged by the same "
                   "gates; all eight converged and passed. shift = variant value − primary value; shift_sigma = shift / σ "
                   "of the primary (σ includes F = 1.4756).",
             "zh": "每个变体都是从主解出发的完整加权、剔除重拟合，按同样的检验评判；八个全部收敛并通过。shift = 变体值 − 主值；shift_sigma = shift / "
                   "主拟合的 σ（σ 含 F = 1.4756）。"},
            {"en": "All numbers are our fits. Only the 16 headline parameters were stored per variant; the variants' other "
                   "parameters (orbits, Moon, offsets, V3's phase terms, V6's minor-planet masses) are not tabulated.",
             "zh": "所有数字都是我们的拟合。每个变体只保存了 16 个主要参数；变体的其他参数（轨道、月球、偏移、V3 的位相项、V6 的小行星质量）不列表。"},
        ],
        "columns": [
            ("variant", "string", "—", {"en": "Variant label V0–V7.", "zh": "变体标签 V0–V7。"}),
            ("change", "string", "—", {"en": "What the variant changes (English).", "zh": "该变体改动了什么（英文）。"}),
            ("change_zh", "string", "—", {"en": "What the variant changes (Chinese).", "zh": "该变体改动了什么（中文）。"}),
            ("parameter", "string", "—", {"en": "Headline parameter: q, tau, tau_ab, rot.x/y/z, dt.W6, dt.B7, mu.<body> (names as in fit_parameters).",
                                          "zh": "主要参数：q、tau、tau_ab、rot.x/y/z、dt.W6、dt.B7、mu.<天体>（名称同 fit_parameters）。"}),
            ("unit", "string", "—", {"en": "Unit of primary_value, variant_value and shift (— for ratios).", "zh": "primary_value、variant_value 与 shift 的单位（比值为 —）。"}),
            ("primary_value", "float", "see unit", {"en": "Value in the primary (amended) fit.", "zh": "主（修订）拟合中的值。"}),
            ("variant_value", "float", "see unit", {"en": "Value after the variant's refit.", "zh": "变体重拟合后的值。"}),
            ("shift", "float", "see unit", {"en": "variant_value − primary_value.", "zh": "variant_value − primary_value。"}),
            ("shift_sigma", "float", "σ", {"en": "Shift in units of the primary fit's σ of that parameter.", "zh": "以主拟合中该参数的 σ 为单位的移动。"}),
            ("sets_delta", "bool", "—", {"en": "True if this variant gives the largest |shift| for the parameter, i.e. sets δ.", "zh": "该变体对该参数的 |shift| 最大（即决定 δ）时为 True。"}),
            ("variant_passes", "bool", "—", {"en": "True if the variant's refit converged and passed all gates.", "zh": "变体重拟合收敛并通过全部检验时为 True。"}),
        ],
        "questions": [
            {"en": "Make a heat map of shift_sigma (variant × parameter). Which two variants dominate, and which parameters do they move?",
             "zh": "画出 shift_sigma 的热图（变体 × 参数）。哪两个变体起主导作用？它们移动了哪些参数？"},
            {"en": "V6 adds three massive asteroids. Why should that move the mass ratios of Mars and the Earth–Moon pair, and in which direction?",
             "zh": "V6 加入三颗有质量的小行星。为什么这会移动火星与地月的质量比？朝哪个方向？"},
            {"en": "V2 drops the UT1 → TT conversion (about a minute of time). Which parameters care, and is the effect bigger than V0's step-size change?",
             "zh": "V2 去掉 UT1 → TT 换算（约一分钟）。哪些参数受影响？影响比 V0 的步长变化大吗？"},
        ],
        "build": build_variants,
    },
    {
        "name": "moon_fits",
        "title": {"en": "Five moon orbits and the planet masses they give (route b)", "zh": "五颗卫星的轨道及其给出的行星质量（路线 b）"},
        "summary": {
            "en": "One row per moon (Callisto, Ganymede, Titan, Iapetus, Oberon) observed by the Carlsberg Meridian Circle: the "
                  "fitted orbit about its planet, the scatter of the fit, and the planet's mass ratio μ_p/μ☉ with its "
                  "interval. A planet's route-(b) mass is the intersection of its moons' intervals; it is compared with "
                  "route (a), the mass from the planets' mutual pulls in fit_parameters.",
            "zh": "卡尔斯伯格子午环观测的每颗卫星（木卫四、木卫三、土卫六、土卫八、天卫四）一行：拟合出的绕行星轨道、拟合的离散，以及行星质量比 "
                  "μ_p/μ☉ 及其区间。一颗行星路线 (b) 的质量是其各卫星区间的交集；它与路线 (a)（fit_parameters 中由行星相互牵引得到的质量）比较。",
        },
        "used_in": {"en": "section 10 (Figure 5)", "zh": "第 10 节（图 5）"},
        "sources": ["cmc"] + _USNO + ["jpl_horizons"],
        "preprocessing": [
            {"en": "Read CDS I/256 planet.dat (Carlsberg Meridian Catalogues 1–11) by byte columns: object name (bytes 19–30), "
                   "epoch as a Julian date in TT (bytes 33–46), RA (51–62) and Dec (65–76). Keep the rows of Callisto, "
                   "Ganymede, Titan, Iapetus and Oberon whose epoch lies within the span of the planet fit "
                   "(t = −3401.37 to +3193.32 d from t₀). No time-scale conversion is needed (TT already); no epoch offset "
                   "is applied.",
             "zh": "按字节位置读取 CDS I/256 planet.dat（卡尔斯伯格子午环星表 1–11）：天体名（第 19–30 字节）、以 TT 儒略日表示的历元（33–46）、"
                   "赤经（51–62）与赤纬（65–76）。保留木卫四、木卫三、土卫六、土卫八与天卫四中历元落在行星拟合时间范围内（从 t₀ 起 t = −3401.37 到 "
                   "+3193.32 天）的行。不需要时间尺度换算（已是 TT）；不加历元偏移。"},
            {"en": "The planet comes from our own S2 solution (fit_parameters), not an ephemeris: the planet's position at the "
                   "retarded time (three light-time iterations with the fitted τ), the geocentre with the fitted Moon terms, "
                   "and the fitted aberration term τ_ab and frame rotation ω are all held. The moon's place = planet + the "
                   "moon's planetocentric position, turned to the frame of date with IAU 1976/1980 (ERFA pnm80) like the "
                   "planets; residuals (α_obs − α) cos δ and δ_obs − δ in arcsec.",
             "zh": "行星取自我们自己的 S2 解（fit_parameters），不是历表：行星在推迟时刻的位置（用拟合的 τ 迭代三次）、带拟合月球项的地心、拟合的光行差项 "
                   "τ_ab 与参考架转动 ω 都固定。卫星位置 = 行星 + 卫星的行星心位置，像行星一样用 IAU 1976/1980（ERFA pnm80）转到当日坐标系；残差为 "
                   "(α_obs − α) cos δ 与 δ_obs − δ，以角秒计。"},
            {"en": "Moon model (README 4.6 S6 b): a Kepler ellipse about the planet with 11 free parameters — mean motion n, "
                   "semi-major axis a, eccentricity e, inclination, node, argument of pericentre, mean anomaly at t₀, linear "
                   "drifts of node and pericentre, and a constant offset per coordinate — with the planet's constant "
                   "μ_p = n² a^(q+1) using the fitted q. Start from the data: a circular-orbit period scan over 2–120 d, then "
                   "both reflections of the orbit plane tried, the one with the smaller scatter kept.",
             "zh": "卫星模型（README 4.6 S6 b）：绕行星的开普勒椭圆，11 个自由参数——平均运动 n、半长轴 a、偏心率 e、倾角、交点、近心点幅角、t₀ 的平近点角、"
                   "交点与近心点的线性漂移，以及每个坐标一个常数偏移——行星常数 μ_p = n² a^(q+1)，q 取拟合值。起点来自数据：在 2–120 天范围内按圆轨道"
                   "扫描周期，再试轨道面的两种反射，保留离散较小的一个。"},
            {"en": "Fit by nonlinear least squares with σ = 1.4826 × median |residual| and 5σ clipping, repeated until the "
                   "clipped set is stable (at most 6 rounds); no moon had any coordinate clipped. The σ of μ_p/μ☉ from the "
                   "covariance is multiplied by a per-moon inflation factor F for time-correlated errors (10-day bins, one "
                   "set per coordinate, as in README 4.5).",
             "zh": "用非线性最小二乘拟合，σ = 1.4826 × 残差绝对值的中位数，按 5σ 剔除，重复到被剔除的集合稳定（最多 6 轮）；没有卫星有坐标被剔除。"
                   "由协方差得到的 μ_p/μ☉ 的 σ 再乘以每颗卫星的放大因子 F（10 天分箱，每个坐标一个集合，同 README 4.5）。"},
            {"en": "Interval: μ_p/μ☉ ± (5σ + δ + floor), where δ is the largest change of μ_p/μ☉ when the planet comes from "
                   "each S2 variant V0–V7 instead of the primary, and floor = 10⁻⁴ × μ_p/μ☉ for the moon's own mass and the "
                   "planet's flattening.",
             "zh": "区间：μ_p/μ☉ ±（5σ + δ + floor），δ 是行星改由 S2 各变体 V0–V7 给出时 μ_p/μ☉ 的最大变化，floor = 10⁻⁴ × μ_p/μ☉，代表卫星"
                   "自身质量与行星扁率。"},
            {"en": "The CMC places and epochs are observations (Carlsberg's own reductions: apparent geocentric places in the "
                   "IAU 1976 system); everything else in this table is our fit.",
             "zh": "CMC 的位置与历元是观测（卡尔斯伯格自己的归算：IAU 1976 体系下的视地心位置）；本表其余内容都是我们的拟合。"},
        ],
        "columns": [
            ("moon", "string", "—", {"en": "Moon: Callisto, Ganymede, Titan, Iapetus or Oberon.", "zh": "卫星：Callisto（木卫四）、Ganymede（木卫三）、Titan（土卫六）、Iapetus（土卫八）或 Oberon（天卫四）。"}),
            ("planet", "string", "—", {"en": "The planet it orbits.", "zh": "它绕转的行星。"}),
            ("n_coords", "int", "—", {"en": "Number of observed coordinates in the fit (RA and Dec counted separately).", "zh": "拟合中的观测坐标数（赤经、赤纬分别计数）。"}),
            ("period_d", "float", "d", {"en": "Orbital period 2π/n.", "zh": "轨道周期 2π/n。"}),
            ("a_u", "float", "U", {"en": "Semi-major axis about the planet, in U.", "zh": "绕行星的半长轴，以 U 计。"}),
            ("e", "float", "—", {"en": "Fitted eccentricity parameter (unconstrained in sign; a small negative value means a near-circular orbit).", "zh": "拟合出的偏心率参数（不限定正负；很小的负值表示近圆轨道）。"}),
            ("sigma_arcsec", "float", "″", {"en": "Scatter of the moon's residuals, 1.4826 × median |residual|.", "zh": "卫星残差的离散，1.4826 × 残差绝对值的中位数。"}),
            ("clipped_fraction", "float", "—", {"en": "Fraction of coordinates clipped at 5σ.", "zh": "按 5σ 剔除的坐标比例。"}),
            ("inflation_f", "float", "—", {"en": "Per-moon inflation factor F for time-correlated errors.", "zh": "每颗卫星针对时间相关误差的放大因子 F。"}),
            ("mu_ratio", "float", "—", {"en": "The planet's constant over the Sun's, μ_p/μ☉ (the planet-to-Sun mass ratio).", "zh": "行星常数与太阳常数之比 μ_p/μ☉（行星与太阳的质量比）。"}),
            ("mu_ratio_sigma", "float", "—", {"en": "σ of mu_ratio, including inflation_f.", "zh": "mu_ratio 的 σ，含 inflation_f。"}),
            ("delta_variants", "float", "—", {"en": "δ: largest change of mu_ratio over the planet from S2 variants V0–V7.", "zh": "δ：行星取自 S2 变体 V0–V7 时 mu_ratio 的最大变化。"}),
            ("floor", "float", "—", {"en": "10⁻⁴ × mu_ratio, for the moon's own mass and the planet's flattening.", "zh": "10⁻⁴ × mu_ratio，代表卫星自身质量与行星扁率。"}),
            ("interval_lo", "float", "—", {"en": "mu_ratio − (5σ + δ + floor).", "zh": "mu_ratio −（5σ + δ + floor）。"}),
            ("interval_hi", "float", "—", {"en": "mu_ratio + (5σ + δ + floor).", "zh": "mu_ratio +（5σ + δ + floor）。"}),
            ("converged", "bool", "—", {"en": "True if the least-squares fit converged.", "zh": "最小二乘拟合收敛时为 True。"}),
            ("stopped", "bool", "—", {"en": "True if a stop rule fired (clipped > 5%, σ > 1.5″ or not converged); such a moon gives no interval.", "zh": "触发停止规则（剔除 > 5%、σ > 1.5″ 或不收敛）时为 True；这样的卫星不给区间。"}),
        ],
        "questions": [
            {"en": "Check Kepler's third law: compute n² a^(q+1) from period_d and a_u (q ≈ 2) and divide by μ☉ = (2π/365.25)². Do you get mu_ratio?",
             "zh": "检验开普勒第三定律：由 period_d 与 a_u 算 n² a^(q+1)（q ≈ 2），再除以 μ☉ = (2π/365.25)²。能得到 mu_ratio 吗？"},
            {"en": "Intersect the Callisto and Ganymede intervals to get Jupiter's route-(b) mass, then compare with mu.Jupiter's interval in fit_parameters. Do the two routes overlap?",
             "zh": "求木卫四与木卫三区间的交集，得到木星路线 (b) 的质量，再与 fit_parameters 中 mu.Jupiter 的区间比较。两条路线重叠吗？"},
            {"en": "Which moon gives the tightest mass, relative to its value? Is it the one with the most coordinates, the longest period or the largest orbit?",
             "zh": "相对于其值，哪颗卫星给出最紧的质量？是坐标最多的、周期最长的，还是轨道最大的？"},
        ],
        "build": build_moons,
    },
    {
        "name": "gate_scatter",
        "title": {"en": "Scatter and clipping of every instrument × body × coordinate set, before and after amendment 1",
                  "zh": "每个“仪器 × 天体 × 坐标”集合的离散与剔除，修订 1 前后"},
        "summary": {
            "en": "The fit judges itself set by set: each of the 36 instrument × body × coordinate sets gets its own scatter "
                  "σ_g, and a set fails if σ_g > 1.5″ or more than 5% of it is clipped. This table lists every set for the "
                  "pre-registered configuration (which stopped: Black Birch Mars right ascensions, σ_g = 2.62″) and for the "
                  "amended one with the two epoch offsets (which passed), plus the rms and the 10-day binned χ² behind the "
                  "inflation factor F.",
            "zh": "拟合逐个集合评判自己：36 个“仪器 × 天体 × 坐标”集合各有自己的离散 σ_g，σ_g > 1.5″ 或剔除超过 5% 的集合不通过。本表列出预注册配置"
                  "（停止了：Black Birch 火星赤经 σ_g = 2.62″）与加了两个历元偏移的修订配置（通过了）中的每个集合，并给出修订配置的均方根，以及放大因子 F "
                  "背后的 10 天分箱 χ²。",
        },
        "used_in": {"en": "sections 5 and 11", "zh": "第 5、11 节"},
        "sources": _USNO,
        "preprocessing": [
            {"en": "Both configurations use the same inputs as transit_circle_residuals (USNO W1J00/W2J00 places read by "
                   "byte columns, UT1 → TT with IERS C04 and leap seconds, 8251 places) and the same model and fitting, "
                   "fitted in the same run from the same start; prereg has no epoch offsets, amend1 adds dt(W6) and dt(B7) "
                   "(README 4.9).",
             "zh": "两种配置使用与 transit_circle_residuals 相同的输入（按字节读取 USNO W1J00/W2J00 位置，用 IERS C04 与闰秒表把 UT1 换成 TT，"
                   "8251 个位置）以及相同的模型与拟合方法，在同一次运行中从同一个起点拟合；prereg 没有历元偏移，amend1 加上 dt(W6) 与 dt(B7)"
                   "（README 4.9）。"},
            {"en": _WEIGHT_EN, "zh": _WEIGHT_ZH},
            {"en": "Per set, from the final fit: n_coords = observed coordinates (clipped included); clipped_fraction = share "
                   "beyond 5σ_g; sigma_g_arcsec = 1.4826 × median |residual| of the coordinates in use. Gate per set "
                   "(README 4.4 a–b): a set with at least 20 coordinates fails if clipped_fraction > 0.05 or σ_g > 1.5″. "
                   "passes_set_gate is recomputed here from these numbers and the thresholds in results/orbits.json; it "
                   "agrees with the run's own list of failing sets (only prereg B7.Mars.ra).",
             "zh": "每个集合取自最终拟合：n_coords = 观测坐标数（含被剔除的）；clipped_fraction = 超过 5σ_g 的比例；sigma_g_arcsec = 仍在使用坐标的 "
                   "1.4826 × 残差绝对值中位数。每个集合的检验（README 4.4 a–b）：至少有 20 个坐标的集合若 clipped_fraction > 0.05 或 σ_g > 1.5″ 则不通过。"
                   "passes_set_gate 由这里的数字与 results/orbits.json 中的阈值重新算出，与运行自己记录的不通过集合一致（只有 prereg 的 B7.Mars.ra）。"},
            {"en": "For amend1 only: rms_arcsec = root mean square of the used residuals; binned_chi2_10d = Σ n_b m_b² / "
                   "(σ_g² N_bins) with residuals averaged in 10-day bins (sets with at least 10 bins); F = max over sets of "
                   "√max(1, binned_chi2_10d) = 1.4756. These were not stored for prereg and are left empty there.",
             "zh": "只对 amend1：rms_arcsec = 被使用残差的均方根；binned_chi2_10d = Σ n_b m_b² / (σ_g² N_bins)，残差按 10 天分箱平均（至少有 10 个箱的集合）；"
                   "F = 各集合 √max(1, binned_chi2_10d) 的最大值 = 1.4756。prereg 没有保存这些量，留空。"},
            {"en": "All numbers are our fit's diagnostics, computed from the USNO observations.", "zh": "所有数字都是我们拟合的诊断量，由 USNO 的观测算出。"},
        ],
        "columns": [
            ("configuration", "string", "—", {"en": "prereg = the pre-registered configuration (no epoch offsets; stopped at gate b); amend1 = amendment 1 with dt(W6), dt(B7) (used for all results).",
                                              "zh": "prereg = 预注册配置（没有历元偏移；停在检验 b）；amend1 = 带 dt(W6)、dt(B7) 的修订 1（所有结果都用它）。"}),
            ("set_name", "string", "—", {"en": "Set key as in results/orbits.json: group.body.coordinate (de = declination).", "zh": "results/orbits.json 中的集合键：组.天体.坐标（de = 赤纬）。"}),
            ("group", "string", "—", {"en": "W1, W6 or B7 (see transit_circle_residuals).", "zh": "W1、W6 或 B7（见 transit_circle_residuals）。"}),
            ("body", "string", "—", {"en": "Observed body.", "zh": "被观测天体。"}),
            ("coordinate", "string", "—", {"en": "ra (right ascension, as (α_obs − α) cos δ) or dec (declination).", "zh": "ra（赤经，按 (α_obs − α) cos δ）或 dec（赤纬）。"}),
            ("n_coords", "int", "—", {"en": "Observed coordinates in the set.", "zh": "集合中的观测坐标数。"}),
            ("clipped_fraction", "float", "—", {"en": "Fraction clipped beyond 5σ_g.", "zh": "超过 5σ_g 被剔除的比例。"}),
            ("sigma_g_arcsec", "float", "″", {"en": "σ_g = 1.4826 × median |residual| of the used coordinates.", "zh": "σ_g = 1.4826 × 被使用坐标残差绝对值的中位数。"}),
            ("rms_arcsec", "float", "″", {"en": "Root mean square of the used residuals (amend1 only).", "zh": "被使用残差的均方根（只对 amend1）。"}),
            ("binned_chi2_10d", "float", "—", {"en": "χ² per bin of the 10-day mean residuals in units of σ_g (amend1 only); above 1 means errors correlated in time.", "zh": "以 σ_g 为单位、10 天平均残差的每箱 χ²（只对 amend1）；大于 1 表示误差在时间上相关。"}),
            ("passes_set_gate", "bool", "—", {"en": "True if the set passes gates (a) per set and (b): fewer than 20 coordinates, or clipped ≤ 5% and σ_g ≤ 1.5″.", "zh": "集合通过逐集合检验 (a) 与 (b) 时为 True：少于 20 个坐标，或剔除 ≤ 5% 且 σ_g ≤ 1.5″。"}),
        ],
        "questions": [
            {"en": "Compare sigma_g_arcsec between prereg and amend1 set by set. Which sets improved most with the epoch offsets, and why are they the fast movers seen from B7?",
             "zh": "逐个集合比较 prereg 与 amend1 的 sigma_g_arcsec。哪些集合因历元偏移改善最多？为什么它们是从 B7 看移动快的天体？"},
            {"en": "Plot sigma_g_arcsec of amend1 by body and coordinate. Why are declinations of the Sun and Venus the worst?",
             "zh": "按天体与坐标画出 amend1 的 sigma_g_arcsec。为什么太阳与金星的赤纬最差？"},
            {"en": "Compute √max(1, binned_chi2_10d) for every set and find the maximum: that is F. Which set sets it, and what would σ(q) be if F were 1?",
             "zh": "对每个集合计算 √max(1, binned_chi2_10d)，找出最大值：那就是 F。哪个集合决定它？如果 F 为 1，σ(q) 会是多少？"},
        ],
        "build": build_gates,
    },
]


# ------------------------------------------------------------------------------------------------ the data in the article
# User decision 2026-12-26 (AGENTS.md, open datasets): each step of the article that uses data names its table and
# columns, how to reproduce the article's numbers from them, and what to change to explore.
def _s(en, zh):
    return {"en": en, "zh": zh}


USES = [
    {"id": "fit-judged",
     "tables": {"transit_circle_residuals": ["body", "telescope", "t_tt_d", "resid_ra_arcsec", "resid_dec_arcsec",
                                             "status_ra", "status_dec"],
                "gate_scatter": ["configuration", "set_name", "sigma_g_arcsec", "clipped_fraction", "passes_set_gate"]},
     "reproduce": [
         _s("Group `transit_circle_residuals` by `body`, `telescope` and coordinate, keep the rows whose `status_ra` "
            "(or `status_dec`) is `used`, and take σ = 1.4826 × the median of the absolute residuals. Compare with "
            "`sigma_g_arcsec` of `gate_scatter` for `configuration` = `amend1`.",
            "把 `transit_circle_residuals` 按 `body`、`telescope` 与坐标分组，保留 `status_ra`（或 `status_dec`）为 `used` 的行，"
            "取 σ = 1.4826 × 残差绝对值的中位数。与 `gate_scatter` 中 `configuration` = `amend1` 的 `sigma_g_arcsec` 比较。"),
         _s("Count the clipped coordinates: 5 of 15 804 (0.03 %) in the amended configuration; every set has "
            "`passes_set_gate` true and the largest σ is 0.88″.",
            "数被剔除的坐标：修订后的配置中 15 804 个里有 5 个（0.03%）；每个集合的 `passes_set_gate` 都为真，最大的 σ 是 0.88″。"),
         _s("Now take `configuration` = `prereg`: the Black Birch Mars right ascensions have σ = 2.62″, above the "
            "1.5″ gate. That is the stop of section 5.",
            "再看 `configuration` = `prereg`：Black Birch 火星赤经的 σ = 2.62″，超过 1.5″ 的闸门。这就是第 5 节的停止。")],
     "explore": [
         _s("Plot the Black Birch right-ascension residuals against `t_tt_d`. Is the pattern a constant offset in time, "
            "as amendment 1 assumes, or does it drift?",
            "把 Black Birch 赤经残差对 `t_tt_d` 作图。图形是时间上的常数偏移（修订 1 的假定），还是在漂移？"),
         _s("Compute each body's rms in 10-day bins. Where are the residuals correlated in time, and by how much does "
            "that inflate σ (the factor F of section 12)?",
            "按 10 天分箱计算每个天体的均方根。残差在哪里随时间相关，它使 σ 放大多少（第 12 节的因子 F）？")]},
    {"id": "power",
     "tables": {"fit_parameters": ["name", "value", "sigma", "delta", "delta_variant", "interval_lo", "interval_hi"]},
     "reproduce": [
         _s("Take the row with `name` = `q`: `value` = 1.9999999992, `sigma` = 1.6287 × 10⁻⁷, `delta` = 2.22 × 10⁻⁷ "
            "from `delta_variant` V4.",
            "取 `name` = `q` 的行：`value` = 1.9999999992，`sigma` = 1.6287 × 10⁻⁷，`delta` = 2.22 × 10⁻⁷，来自 `delta_variant` V4。"),
         _s("The interval is value ± (5 × sigma + delta) = 1.9999999992 ± 1.036 × 10⁻⁶, rounded outward to "
            "1.99999896–2.00000104; compare with `interval_lo` and `interval_hi`.",
            "区间是 value ± (5 × sigma + delta) = 1.9999999992 ± 1.036 × 10⁻⁶，向外取整为 1.99999896–2.00000104；"
            "与 `interval_lo`、`interval_hi` 比较。"),
         _s("The star frame's turning: the rows `rot.x`, `rot.y`, `rot.z` (radians per day) times 206 264.8″ per radian "
            "and 365.25 days per year, each ± (5 sigma + delta), give the three components of section 6.",
            "恒星参考架的转动：`rot.x`、`rot.y`、`rot.z` 三行（弧度每天）乘以每弧度 206 264.8″ 与每年 365.25 天，"
            "各取 ± (5 sigma + delta)，得到第 6 节的三个分量。")],
     "explore": [
         _s("Use the fitted starting states (rows `Mercury.x` … `Neptune.vz`) to compute each planet's semi-major axis "
            "and period, and fit log(period) against log(a). Is the slope (q + 1)/2 = 1.5?",
            "用拟合出的初始状态（`Mercury.x` … `Neptune.vz` 各行）算出每颗行星的半长轴与周期，对 log(周期) 与 log(a) "
            "作直线拟合。斜率是否等于 (q + 1)/2 = 1.5？"),
         _s("How much of q's width is σ and how much the variants? What would halving σ buy (section 12)?",
            "q 的宽度中有多少来自 σ，多少来自变体？把 σ 减半能换来什么（第 12 节）？")]},
    {"id": "earth-orbit",
     "tables": {"earth_path": ["t_tt_d", "x_u", "y_u", "z_u", "r_u", "h_u2_per_d"]},
     "reproduce": [
         _s("For each year take the largest and smallest `r_u`; a is half their sum, averaged over the years "
            "(1.00001341 U), and e is (largest − smallest) / (largest + smallest) (0.016712192).",
            "每年取 `r_u` 的最大值与最小值；a 是两者和的一半，再对各年平均（1.00001341 U）；e = (最大 − 最小) ÷ (最大 + 最小)（0.016712192）。"),
         _s("`h_u2_per_d` is |r × v|, twice the rate of sweeping area. Its (largest − smallest) / mean is "
            "2.3819 × 10⁻⁵: Kepler's second law, measured.",
            "`h_u2_per_d` 是 |r × v|，即扫面积速率的两倍。它的 (最大 − 最小) ÷ 平均 = 2.3819 × 10⁻⁵：开普勒第二定律，测得。"),
         _s("Fit one ellipse with the Sun at a focus to (`x_u`, `y_u`, `z_u`) and take the largest distance of the path "
            "from it: 4.8565 × 10⁻⁵ U, the 7820 km of section 7 after 5σ, the variants and the length of U.",
            "对 (`x_u`, `y_u`, `z_u`) 拟合一个以太阳为焦点的椭圆，取路径偏离它的最大距离：4.8565 × 10⁻⁵ U，"
            "加上 5σ、变体并换成 U 的长度后就是第 7 节的 7820 千米。")],
     "explore": [
         _s("Plot the departure from the ellipse against time and look for Venus's synodic period (584 d) and "
            "Jupiter's (399 d). Which planet bends the Earth's path most?",
            "把偏离椭圆的量对时间作图，找金星的会合周期（584 天）与木星的会合周期（399 天）。哪颗行星使地球路径弯得最多？"),
         _s("Compute (1 + e)/(1 − e) and compare with Z11's gravity-free 1.031–1.0371 from the Sun's apparent size.",
            "计算 (1 + e)/(1 − e)，与 Z11 由太阳视大小、不用引力得到的 1.031–1.0371 比较。")]},
    {"id": "light-time",
     "tables": {"fit_parameters": ["name", "value", "sigma", "delta", "delta_variant"],
                "transit_circle_residuals": ["body", "geocentric_distance_u", "light_time_min", "resid_ra_arcsec"]},
     "reproduce": [
         _s("Take the row `name` = `tau`: 0.005528867 ± 0.000041574 days per U, `delta` 0.000168446 from V5. "
            "Its interval is 0.005152550–0.005905184.",
            "取 `name` = `tau` 的行：每 U 0.005528867 ± 0.000041574 天，`delta` 为 0.000168446，来自 V5。区间 0.005152550–0.005905184。"),
         _s("Multiply by the Earth's semi-major axis (1.00001299–1.00001383 U, section 7) and 86 400 s: T = 445.186–"
            "510.215 s; times c = 299 792.458 km/s, AU = 133.46–152.96 million km.",
            "乘以地球半长轴（1.00001299–1.00001383 U，第 7 节）与 86 400 秒：T = 445.186–510.215 秒；乘以 "
            "c = 299 792.458 km/s，天文单位 = 1.3346–1.5296 亿千米。"),
         _s("`light_time_min` is τ × `geocentric_distance_u` × 1440: from 2.1 min (Venus) to 4.0 h (Neptune), and 7.8–8.1 min for the Sun.",
            "`light_time_min` 是 τ × `geocentric_distance_u` × 1440：从 2.1 分钟（金星）到 4.0 小时（海王星），太阳为 7.8–8.1 分钟。")],
     "explore": [
         _s("For Mars, plot `resid_ra_arcsec` against `geocentric_distance_u`. Is any trend left that a different τ "
            "would remove? How large is it compared with the 0.7″ that section 8's simplified model leaves after the orbits absorb what they can?",
            "对火星，把 `resid_ra_arcsec` 对 `geocentric_distance_u` 作图。还剩下换一个 τ 就能去掉的趋势吗？"
            "它与第 8 节简化模型在轨道吸收之后剩下的 0.7″ 相比有多大？"),
         _s("Drop the single-limb observations (variant V5) and see how τ moves; why does this one choice matter most?",
            "去掉单边缘观测（变体 V5），看 τ 怎样移动；为什么偏偏这个选择影响最大？")]},
    {"id": "moons",
     "tables": {"moon_fits": ["moon", "planet", "period_d", "a_u", "mu_ratio", "mu_ratio_sigma", "delta_variants",
                              "floor", "interval_lo", "interval_hi"]},
     "reproduce": [
         _s("Callisto: `period_d` = 16.69051, `a_u` = 0.01258485. n = 2π / 16.69051 = 0.3764526 rad/d, and "
            "n² a³ = 2.82465 × 10⁻⁷ U³ d⁻²; divide by μ☉ = (2π/365.25)² = 2.9592339 × 10⁻⁴ to get `mu_ratio` = 9.5452 × 10⁻⁴.",
            "木卫四：`period_d` = 16.69051，`a_u` = 0.01258485。n = 2π ÷ 16.69051 = 0.3764526 弧度/天，n² a³ = "
            "2.82465 × 10⁻⁷ U³ d⁻²；除以 μ☉ = (2π/365.25)² = 2.9592339 × 10⁻⁴ 得 `mu_ratio` = 9.5452 × 10⁻⁴。"),
         _s("The interval is `mu_ratio` ± (5 × `mu_ratio_sigma` + `delta_variants` + `floor`), with the floor 10⁻⁴ of "
            "the value: 9.53861–9.55182 × 10⁻⁴ for Callisto. Where a planet has two moons, the planet's interval is the "
            "overlap.",
            "区间是 `mu_ratio` ± (5 × `mu_ratio_sigma` + `delta_variants` + `floor`)，floor 为值的 10⁻⁴：木卫四为 "
            "9.53861–9.55182 × 10⁻⁴。一颗行星有两颗卫星时，行星的区间取两者的重叠。")],
     "explore": [
         _s("Compare each moon's n² a³ with its planet's route-(a) ratio in `fit_parameters` (rows `mu.Jupiter`, "
            "`mu.Saturn`, `mu.Uranus`). Which route is narrower, and why?",
            "把每颗卫星的 n² a³ 与 `fit_parameters` 中该行星的路线 (a) 比值（`mu.Jupiter`、`mu.Saturn`、`mu.Uranus` 各行）比较。"
            "哪条路线更窄，为什么？"),
         _s("Kepler's third law with two moons of one planet: does (period ratio)² equal (a ratio)³ to within the "
            "errors?",
            "用同一颗行星的两颗卫星检验开普勒第三定律：(周期之比)² 是否在误差内等于 (a 之比)³？")]},
    {"id": "widths",
     "tables": {"variant_shifts": ["variant", "change", "parameter", "shift_sigma", "variant_passes"]},
     "reproduce": [
         _s("Sort the rows by |`shift_sigma`|. The largest are V5 on Mercury's mass ratio (11.6σ), V6 on Mars's "
            "(7.2σ) and the Earth–Moon pair's (5.6σ), and V5 on τ (4.1σ).",
            "按 |`shift_sigma`| 排序。最大的是 V5 对水星质量比（11.6σ）、V6 对火星（7.2σ）与地月（5.6σ），以及 V5 对 τ（4.1σ）。"),
         _s("For each `parameter` the largest |shift| over the variants is the δ added to 5σ in every stated interval.",
            "对每个 `parameter`，各变体中最大的 |shift| 就是每个陈述区间在 5σ 之外再加的 δ。")],
     "explore": [
         _s("Which parameters are limited by σ and which by a variant? Make the list, and say what new data would "
            "narrow each.",
            "哪些参数受 σ 限制，哪些受某个变体限制？列出来，并说明什么新数据能使每一个变窄。"),
         _s("V6 moves Mars and the Earth–Moon pair onto the IAU values while Ceres's own fitted mass is negative. What "
            "does that say about what the primary fit's μ for Mars contains?",
            "V6 把火星与地月移到 IAU 值上，而谷神星自己的拟合质量是负的。这说明主拟合中火星的 μ 包含了什么？")]},
]
