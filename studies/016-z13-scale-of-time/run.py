"""Zero-assumption Z13 · The scale of time

From measured U-Pb isotope ratios of Jack Hills zircon residues (Keller et al. 2019) and Pb isotope ratios of the
achondrite Erg Chech 002 (Krestianinov et al. 2023), with the laboratory half-lives of U-238 and U-235 (K04): the
two uranium clocks of a zircon and its oldest closed-system age, the radiogenic lead of Erg Chech 002, how long ago
some of that lead was made whatever its history, and when the rock formed if it stayed closed. Each age bound
keeps the constancy of decay rates (E) and, where used, closure (H) as named disjuncts.
Pre-registration: README sections 1-4 (2026-12-29).

Run with:      python -m astrolab run 016-z13-scale-of-time
Explore with:  python -m astrolab explore 016-z13-scale-of-time --tag <topic> --set KEY=VALUE
"""
import csv
import math
import random
from pathlib import Path

import numpy as np

from astrolab import ledger as L
import z13_clocks as C

# Tunable knobs (AGENTS.md section 2). Read inside main() at call time.
PARAMS = {
    "k": 5,                    # multiple of sigma in every interval (framework C1)
    "floor_rel": 0.0069,       # delta_sys: relative lowering of the radiogenic ratio (README 4.5; Z00 X1)
    "conc_k": 5,               # concordance test, multiple of sigma_delta (README 4.3; V4: 3)
    "ec002_select": "residues",   # README 4.3 primary; V1: "final" (residues plus W2b)
    "u_ec002": [137.8288, 0.0054 / 2],   # 238U/235U of Erg Chech 002 and its 1 sigma (Krestianinov et al. 2023, 2 sigma 0.0054)
    "u_zircon": [137.818, 0.045 / 2],    # 238U/235U assumed in the zircon reduction (Hiess et al. 2012, 2 sigma 0.045)
    "u_bulk": [137.786, 0.013 / 2],      # V3: bulk Solar System value (Connelly et al. 2012)
    "n_sim": 500,              # README 4.8 York check
}

HL = {"t238": 4468.3, "s238": 2.4, "t235": 703.81, "s235": 0.48}   # Jaffey et al. 1971, Myr, 1 sigma (K04)

KELLER_SHA = "61a38039f17896cb84bee54b368526f2a8e37cca"
URLS = {
    "zircon": f"https://raw.githubusercontent.com/brenhinkeller/JackHillsTIMS-TEA/{KELLER_SHA}/data/Jack%20Hills%20TIMS%20ReportTable.csv",
    "ec002": "https://pmc-oa-opendata.s3.amazonaws.com/PMC10465487.1/41467_2023_40026_MOESM4_ESM.xlsx",
    "ec002_text": "https://pmc-oa-opendata.s3.amazonaws.com/PMC10465487.1/PMC10465487.1.txt",
    "patterson": "https://meteorites.asu.edu/wp-content/uploads/Patterson1956.pdf",
}
U_STRING = "238U/235U = 137.8288 ± 0.0054"      # must appear in the paper's text (README 3)

# Patterson 1956, GCA 10, 230, Table 1: 206Pb/204Pb, 207Pb/204Pb, transcribed from the page image (X2)
PATTERSON = [("Nuevo Laredo", 50.28, 34.86), ("Forest City", 19.27, 15.95), ("Modoc", 19.48, 15.76),
             ("Henbury", 9.55, 10.38), ("Canyon Diablo", 9.46, 10.34)]
PATTERSON_U = 137.818    # today's terrestrial ratio, for X2 only

# Dialogue claims (README 2.4; never inputs)
KRESTIANINOV_AGE = (4565.56, 0.12)       # Ma, 2 sigma, Nat. Commun. 14, 4940
AMELIN_BIAS_MYR = (1.0, 2.0)             # GCA 392, 52: leachate-residue age bias
DESCH_T0 = 4568.7                        # Icarus 402, 115607 (arXiv:2212.00390)
Z00_X1 = 4528.66                         # z00.solids_age lower end (CAIs, Connelly et al. 2012)
CONNELLY_CAI = 4567.30


def floor_s(x, nd=1):
    return math.floor(x * 10 ** nd) / 10 ** nd


def ceil_s(x, nd=1):
    return math.ceil(x * 10 ** nd) / 10 ** nd


# ------------------------------------------------------------------------------------------------ data
def read_zircon(path):
    rows = list(csv.reader(open(path, encoding="utf-8", errors="replace")))
    out, grain_set = [], None
    for r in rows[5:]:
        lab = r[0].strip()
        if not lab:
            continue
        if not r[1].strip():
            grain_set = lab.split("::")[0]
            continue
        f = lambda i: float(r[i])
        out.append(dict(
            label=lab, set=grain_set, residue=not any(lab.endswith(s) for s in (" L1", " L2", " L3")),
            leachate=lab.split()[-1] if lab.split()[-1] in ("L1", "L2", "L3") else None,
            date68=f(1), date75=f(5), date76=f(9), disc_pct=f(13),
            pb206_pb204=f(19), y=f(20), sy_pct2=f(21), x=f(22), sx_pct2=f(23), r76=f(24), sr76_pct2=f(25), rho=f(32)))
    return out


def read_ec002(path):
    import openpyxl
    ws = openpyxl.load_workbook(path, data_only=True)["U-Pb data table"]
    out, session = [], None
    for row in ws.iter_rows(min_row=4, values_only=True):
        lab = row[0]
        if lab is None:
            continue
        lab = str(lab).strip()
        if row[6] is None:
            session = {"A167 session": "A167", "A170 session": "A170", "UCD data": "UCD"}.get(lab, lab)
            continue
        out.append(dict(label=lab, session=session, phase=row[1], x=float(row[6]), sx_pct2=float(row[7]),
                        y=float(row[8]), sy_pct2=float(row[9]), rho=float(row[10]), author_age=float(row[11]),
                        residue=lab.endswith("R"), final_leachate="W2b" in lab))
    return out


# ------------------------------------------------------------------------------------------------ S2 zircon
def zircon_analysis(zr, P, conc_k, admit_leachates=False, u=None):
    k, floor = P["k"], P["floor_rel"]
    u0, su = u or P["u_zircon"]
    rows = []
    for z in zr:
        if not (z["residue"] or (admit_leachates and z["leachate"] in ("L2", "L3"))):
            continue
        sx, sy = z["x"] * z["sx_pct2"] / 200, z["y"] * z["sy_pct2"] / 200
        c = C.concordance(z["x"], sx, z["y"], sy, z["rho"], u0, su, HL)
        sr = z["r76"] * z["sr76_pct2"] / 200
        t76 = C.age_nominal(z["r76"], u0, HL)
        lower = C.age_lower(z["r76"] - k * sr, u0 - k * su, HL, k, floor)
        lower_nom = C.age_lower_nominal(z["r76"] - k * sr, u0 - k * su, HL, floor)
        free = C.free_lower(z["r76"] - k * sr, u0 - k * su, HL, k, floor)
        conc = abs(c["delta"]) <= conc_k * c["sigma_delta"]
        rows.append(dict(label=z["label"], set=z["set"], residue=z["residue"], t238=c["t238"], t235=c["t235"], t76=t76,
                         delta=c["delta"], sigma_delta=c["sigma_delta"], z_delta=c["delta"] / c["sigma_delta"],
                         concordant=bool(conc), t76_lower=lower, t76_lower_nominal=lower_nom, free_lower=free, r76=z["r76"], sr76=sr,
                         pb207_u235=z["x"], pb207_u235_pct2=z["sx_pct2"], pb206_u238=z["y"], pb206_u238_pct2=z["sy_pct2"],
                         rho=z["rho"], r76_pct2=z["sr76_pct2"], pb206_pb204=z["pb206_pb204"],
                         author=dict(t238=z["date68"], t235=z["date75"], t76=z["date76"])))
    conc_rows = [r for r in rows if r["concordant"]]
    best = max(conc_rows, key=lambda r: r["t76_lower"]) if conc_rows else None
    return dict(rows=rows, n=len(rows), n_concordant=len(conc_rows), best=best)


# ------------------------------------------------------------------------------------------------ S3-S5 Erg Chech 002
def select_ec002(ec, how, session=None):
    sel = [e for e in ec if (e["residue"] if how == "residues" else (e["residue"] or e["final_leachate"]))]
    if session:
        sel = [e for e in sel if e["session"] == session]
    return sel


def ec002_fit(sel, P, u):
    k, floor = P["k"], P["floor_rel"]
    x = [e["x"] for e in sel]
    sx = [e["x"] * e["sx_pct2"] / 200 for e in sel]
    y = [e["y"] for e in sel]
    sy = [e["y"] * e["sy_pct2"] / 200 for e in sel]
    rho = [e["rho"] for e in sel]
    f = C.york(x, sx, y, sy, rho)
    infl = math.sqrt(max(1.0, f["mswd"]))
    sa = f["sa"] * infl
    gate = C.mswd_gate(f["n"])
    u0, su = u
    r_lo, r_hi = f["a"] - k * sa, f["a"] + k * sa
    return dict(n=f["n"], labels=[e["label"] for e in sel], a=f["a"], sa_york=f["sa"], sa=sa, b=f["b"], sb=f["sb"] * infl,
                mswd=f["mswd"], gate=gate, gate_pass=bool(f["mswd"] <= gate), r_lo=r_lo, r_hi=r_hi, u=u0, su=su,
                age_nominal=C.age_nominal(f["a"], u0, HL),
                age_5s=[C.age_nominal(r_lo, u0 - k * su, HL), C.age_nominal(r_hi, u0 + k * su, HL)],
                solid_lower=C.age_lower(r_lo, u0 - k * su, HL, k, floor),
                solid_lower_nominal=C.age_lower_nominal(r_lo, u0 - k * su, HL, floor),
                free_lower_nominal=C.free_lower_nominal(r_lo, u0 - k * su, HL, floor),
                free_lower=C.free_lower(r_lo, u0 - k * su, HL, k, floor),
                free_nominal=C.s_star(f["a"], C.lam(HL["t235"]), C.lam(HL["t238"]), u0))


# ------------------------------------------------------------------------------------------------ checks (README 4.8)
def checks(ec_sel, P):
    rng = np.random.default_rng(20261229)
    a_true, b_true = 0.6249, (10.294 / 9.307 - 0.6249) / (1 / 9.307)
    x0 = np.array([e["x"] for e in ec_sel])
    sx = np.array([e["x"] * e["sx_pct2"] / 200 for e in ec_sel])
    sy_rel = np.array([e["sy_pct2"] / 200 for e in ec_sel])
    rho = np.array([e["rho"] for e in ec_sel])
    pulls, mswds = [], []
    for _ in range(P["n_sim"]):
        yt = a_true + b_true * x0
        sy = yt * sy_rel
        z1, z2 = rng.standard_normal(len(x0)), rng.standard_normal(len(x0))
        xs = x0 + sx * z1
        ys = yt + sy * (rho * z1 + np.sqrt(1 - rho ** 2) * z2)
        f = C.york(xs, sx, ys, sy, rho)
        pulls.append((f["a"] - a_true) / f["sa"])
        mswds.append(f["mswd"])
    l8, l5 = C.lam(HL["t238"]), C.lam(HL["t235"])
    inv_err = max(abs(C.t_from_ratio(C.radiogenic_ratio(t, l5, l8, 137.8), l5, l8, 137.8) - t) for t in np.linspace(1, 4600, 200))
    pb_err = max(abs(C.t_from_pb_u(math.expm1(l8 * t), l8) - t) for t in np.linspace(1, 4600, 200))
    random.seed(7)
    worst = -1.0
    for _ in range(20000):
        s1, s2 = sorted((random.uniform(0, 5000), random.uniform(0, 5000)))
        if s2 - s1 < 1e-3:
            continue
        worst = max(worst, C.interval_ratio(s1, s2, l5, l8, 137.8) / C.production_ratio(s2, l5, l8, 137.8))
    return dict(york_mean_pull=float(np.mean(pulls)), york_sd_pull=float(np.std(pulls)), york_mean_mswd=float(np.mean(mswds)),
                york_pass=bool(abs(np.mean(pulls)) < 0.1 and abs(np.mean(mswds) - 1) < 0.1),
                clock_inversion_max_err_myr=inv_err, pbu_inversion_max_err_myr=pb_err,
                interval_over_production_max=worst, sstar_pass=bool(worst <= 1 + 1e-12))


# ------------------------------------------------------------------------------------------------ explorations
def x1_two_clocks(zan):
    rows = [r for r in zan["rows"] if r["concordant"]]
    vals = [(r["delta"] / r["t238"], r["sigma_delta"] / r["t238"], r["label"]) for r in rows]
    w = np.array([1 / s ** 2 for _, s, _ in vals])
    v = np.array([d for d, _, _ in vals])
    mean = float(np.sum(w * v) / w.sum())
    # the decay-constant part of sigma_delta is common to all residues; report it separately
    dc = math.hypot(HL["s238"] / HL["t238"], HL["s235"] / HL["t235"])
    return dict(n=len(vals), per_residue=[dict(label=l, frac=d, sigma=s) for d, s, l in vals], weighted_mean=mean,
                min_frac=float(v.min()), max_frac=float(v.max()), decay_constant_sigma_frac=dc,
                note="t235 - t238 over t238; positive from recent lead loss alone")


def x2_patterson():
    x = np.array([r[1] for r in PATTERSON])
    y = np.array([r[2] for r in PATTERSON])
    A = np.vstack([x, np.ones_like(x)]).T
    (b, a), res, *_ = np.linalg.lstsq(A, y, rcond=None)
    resid = y - (b * x + a)
    s2 = float(np.sum(resid ** 2) / (len(x) - 2))
    sb = math.sqrt(s2 / np.sum((x - x.mean()) ** 2))
    age = C.age_nominal(b, PATTERSON_U, HL)
    return dict(slope=float(b), slope_sigma=sb, intercept=float(a), rms_207_204=math.sqrt(s2),
                age_myr=age, age_range_2sigma=[C.age_nominal(b - 2 * sb, PATTERSON_U, HL), C.age_nominal(b + 2 * sb, PATTERSON_U, HL)],
                residuals=[dict(name=n, r=float(e)) for (n, *_), e in zip(PATTERSON, resid)],
                patterson_quoted_myr=4550, patterson_quoted_err_myr=70)


# ------------------------------------------------------------------------------------------------ ledger
def entries(r):
    s = r["statement"]
    k04 = {"class": "L", "block": "K04",
           "what": "U-238 and U-235 decay to Pb-206 and Pb-207 at the laboratory rates (half-lives 4468.3 +- 2.4 and "
                   "703.81 +- 0.48 Myr, 1 sigma), taken at their 5 sigma ends; Pb-204 is made by no decay",
           "what_zh": "U-238 与 U-235 按实验室速率衰变为 Pb-206 与 Pb-207（半衰期 4468.3 ± 2.4 与 703.81 ± 0.48 Myr，1σ），"
                      "取其 5σ 端点；Pb-204 不由任何衰变产生",
           "source": "Jaffey et al. 1971, Phys. Rev. C 4, 1889"}
    ec = {"class": "O", "what": "Pb isotope ratios (204Pb/206Pb, 207Pb/206Pb, errors and correlations) of the acid-leached "
                                "residues of Erg Chech 002, TIMS with double spike, blank subtracted",
          "what_zh": "Erg Chech 002 酸淋滤残留物的铅同位素比（²⁰⁴Pb/²⁰⁶Pb、²⁰⁷Pb/²⁰⁶Pb、误差与相关系数），双稀释剂 TIMS，已扣除本底",
          "source": "Krestianinov et al. 2023, Nat. Commun. 14, 4940, Supplementary Data"}
    uec = {"class": "O", "what": "238U/235U of Erg Chech 002, 137.8288 +- 0.0054 (2 sigma), taken at its 5 sigma low end; cited",
           "what_zh": "Erg Chech 002 的 ²³⁸U/²³⁵U，137.8288 ± 0.0054（2σ），取 5σ 低端；引用",
           "source": "Krestianinov et al. 2023, Nat. Commun. 14, 4940"}
    zr = {"class": "O", "what": "U-Pb isotope ratios (206Pb*/238U, 207Pb*/235U, 207Pb*/206Pb*, errors and correlation) of "
                                "chemically abraded zircon residues from the Jack Hills, CA-ID-TIMS with the EARTHTIME tracer; "
                                "238U/235U = 137.818 +- 0.045 assumed in the reduction, taken at its 5 sigma low end",
          "what_zh": "杰克山化学研磨锆石残留物的 U–Pb 同位素比（²⁰⁶Pb\\*/²³⁸U、²⁰⁷Pb\\*/²³⁵U、²⁰⁷Pb\\*/²⁰⁶Pb\\*、误差与相关系数），"
                     "EARTHTIME 稀释剂的 CA-ID-TIMS；归算中假定 ²³⁸U/²³⁵U = 137.818 ± 0.045，取 5σ 低端",
          "source": "Keller et al. 2019, Geochronology 1, 85 (GitHub brenhinkeller/JackHillsTIMS-TEA)"}
    york = {"class": "M", "what": "York regression with correlated errors; sigma times sqrt(MSWD) when MSWD > 1; gate MSWD <= 1 + 4 sqrt(2/nu)",
            "what_zh": "考虑相关误差的 York 回归；MSWD > 1 时 σ 乘以 √MSWD；门槛 MSWD ≤ 1 + 4√(2/ν)"}
    agem = {"class": "M", "what": "closed-system ratio R(t) = (e^(l235 t) - 1)/(U (e^(l238 t) - 1)), increasing in t; inverted at "
                                  "the lower ends of R and U, worst of four decay-constant corners, R lowered by the 0.69 % floor, "
                                  "minus the largest variant shift",
            "what_zh": "封闭体系比值 R(t) = (e^(λ235 t) − 1)/(U (e^(λ238 t) − 1))，随 t 增大；在 R 与 U 的低端反解，取衰变常数四角中最坏者，"
                       "R 先按 0.69 % 下限降低，再减去变体的最大移动"}
    freem = {"class": "M", "what": "lead made by uranium over any history has 207Pb/206Pb at most the production ratio "
                                   "(l235/l238) e^((l235 - l238) s)/U at its earliest time s (spine/Spine/Z13.lean); s* at the "
                                   "lower ends, worst corner, 0.69 % floor, minus the largest variant shift; only the 238U and 235U chains make 206Pb "
                                   "and 207Pb in amounts that matter (K04), and the 204Pb-free intercept removes primordial lead",
             "what_zh": "铀以任何历史产生的铅，其 ²⁰⁷Pb/²⁰⁶Pb 至多为最早时刻 s 的产生比 (λ235/λ238) e^((λ235 − λ238) s)/U"
                        "（spine/Spine/Z13.lean）；s* 取低端、最坏的角、0.69 % 下限，再减去变体的最大移动；只有 ²³⁸U 与 ²³⁵U 衰变链以有影响的数量"
                        "产生 ²⁰⁶Pb 与 ²⁰⁷Pb（K04），不含 ²⁰⁴Pb 的截距去掉了原始铅"}
    conc = {"class": "M", "what": "concordance |t235 - t238| <= 5 sigma (ratio errors, assumed U and decay constants); t76 lower "
                                  "end as for R(t); the largest over concordant residues, minus the largest variant shift",
            "what_zh": "谐和性 |t235 − t238| ≤ 5σ（比值误差、假定的 U 与衰变常数）；t₇₆ 下端同 R(t)；取谐和残留物中的最大值，"
                       "再减去变体的最大移动"}
    line_in = {"class": "DER", "ref": "z13.ec002_line"}
    solid_in = {"class": "DER", "ref": "z13.solids_age"}
    zircon_in = {"class": "DER", "ref": "z13.zircon_age"}
    rates_e = {"class": "E", "what": "the U-238 and U-235 decay rates were those measured in the laboratory over the whole time "
                                     "(half-lives measured over decades, used over billions of years)",
               "what_zh": "U-238 与 U-235 的衰变率在整段时间里都等于实验室测得的值（半衰期在几十年上测得，用到数十亿年上）"}
    certain = r["certain"]

    def frontier_if(e, ok, needs, needs_zh):
        if not ok:
            e.update(kind="frontier", frontier="measurement", needs=needs, needs_zh=needs_zh)
            e.pop("lean", None)
        return e

    line = frontier_if({
        "id": "z13.ec002_line", "kind": "certain",
        "statement": f"The {s['n_line']} acid-leached residues of the achondrite Erg Chech 002 lie on one straight line in the plane "
                     f"204Pb/206Pb, 207Pb/206Pb within their errors (MSWD {s['mswd']}, gate {s['gate']}); its intercept at "
                     f"204Pb/206Pb = 0, the 207Pb/206Pb of lead containing no 204Pb, lies between {s['r_lo']} and {s['r_hi']}.",
        "statement_zh": f"无球粒陨石 Erg Chech 002 的 {s['n_line']} 份酸淋滤残留物，在 ²⁰⁴Pb/²⁰⁶Pb、²⁰⁷Pb/²⁰⁶Pb 平面上落在一条直线上，偏离在误差以内"
                        f"（MSWD {s['mswd']}，门槛 {s['gate']}）；它在 ²⁰⁴Pb/²⁰⁶Pb = 0 处的截距，即不含 ²⁰⁴Pb 的铅的 ²⁰⁷Pb/²⁰⁶Pb，"
                        f"介于 {s['r_lo']} 与 {s['r_hi']} 之间。",
        "inputs": [ec, york], "lean": "ledger/Ec002Line.lean"}, certain,
        "a line that passes the MSWD gate of README 4.4", "通过 README 4.4 MSWD 门槛的直线")
    made = frontier_if({
        "id": "z13.lead_made_before", "kind": "certain",
        "statement": f"Some of the lead in Erg Chech 002 was made by uranium decay at least {s['T_free']} Myr ago, or the uranium "
                     f"decay rates were not constant over that time, or the uranium that made that lead had a 238U/235U today more than "
                     f"0.69 % below the rock's measured value. (No closure of the rock is assumed: the lead may have "
                     f"been made elsewhere, moved, mixed or partly lost; amendment 1, README 4.9.)",
        "statement_zh": f"Erg Chech 002 中的一部分铅由铀衰变产生于至少 {s['T_free']} Myr 之前，或者铀的衰变率在这段时间里并不恒定，"
                        f"或者产生这些铅的铀今天的 ²³⁸U/²³⁵U 比岩石的测量值低 0.69 % 以上。"
                        f"（不假定岩石封闭：铅可以在别处产生、被迁移、混合或部分丢失；修订 1，README 4.9。）",
        "inputs": [line_in, uec, k04, freem], "lean": "ledger/LeadMadeBefore.lean"}, certain and line["kind"] == "certain",
        "a certain z13.ec002_line", "确定的 z13.ec002_line")
    solid = frontier_if({
        "id": "z13.solids_age", "kind": "certain",
        "statement": f"The achondrite Erg Chech 002 formed (its U-Pb system closed) at least {s['T_solid']} Myr ago, or the "
                     f"uranium decay rates were not constant over that time, or its U-Pb system was not closed.",
        "statement_zh": f"无球粒陨石 Erg Chech 002 形成（其 U–Pb 体系封闭）于至少 {s['T_solid']} Myr 之前，或者铀的衰变率在这段时间里"
                        f"并不恒定，或者它的 U–Pb 体系并不封闭。",
        "inputs": [line_in, uec, k04, agem], "lean": "ledger/SolidsAge.lean"}, certain and line["kind"] == "certain",
        "a certain z13.ec002_line", "确定的 z13.ec002_line")
    zircon = frontier_if({
        "id": "z13.zircon_age", "kind": "certain",
        "statement": f"A fragment of zircon now in a metasedimentary rock of the Jack Hills, Western Australia ({s['zircon_label']}), "
                     f"formed (its U-Pb system closed) at least {s['T_zircon']} Myr ago, or the uranium decay rates were not "
                     f"constant over that time, or its U-Pb system was not closed. Its two uranium clocks agree "
                     f"(t235 - t238 = {s['zircon_delta']} Myr, {s['zircon_z']} sigma).",
        "statement_zh": f"现在位于西澳大利亚杰克山一块变质沉积岩中的一个锆石碎片（{s['zircon_label']}），形成（其 U–Pb 体系封闭）于至少 "
                        f"{s['T_zircon']} Myr 之前，或者铀的衰变率在这段时间里并不恒定，或者它的 U–Pb 体系并不封闭。它的两只铀钟一致"
                        f"（t₂₃₅ − t₂₃₈ = {s['zircon_delta']} Myr，{s['zircon_z']}σ）。",
        "inputs": [zr, k04, conc], "lean": "ledger/ZirconAge.lean"}, r["zircon_ok"],
        "a concordant residue (README 4.3)", "谐和的残留物（README 4.3）")
    plain = {
        "id": "z13.age_plain", "kind": "frontier", "frontier": "inference",
        "statement": f"Target beyond the frontier: Erg Chech 002 formed at least {s['T_solid']} Myr ago, with neither disjunct.",
        "statement_zh": f"边界之外的目标：Erg Chech 002 形成于至少 {s['T_solid']} Myr 之前，不带析取支。",
        "inputs": [solid_in, rates_e,
                   {"class": "H", "what": "Erg Chech 002 stayed closed to uranium and lead since it last melted (isochron "
                                          "linearity checks mixing, not a uniform disturbance; README 4.3)",
                    "what_zh": "Erg Chech 002 自上次熔融以来对铀和铅保持封闭（等时线的线性检验混合，检验不了均匀的扰动；README 4.3）"}],
        "needs": "decay rates shown constant over Gyr by a route that does not itself assume it (e.g. clocks with different decay "
                 "modes agreeing on one object, each with laboratory constants); closure of a meteorite shown by two clocks",
        "needs_zh": "用本身不预设它的途径证明衰变率在数十亿年间恒定（例如不同衰变方式、各用实验室常数的时钟在同一对象上一致）；"
                    "由两只钟证明陨石的封闭性"}
    sun = {
        "id": "z13.sun_age", "kind": "frontier", "frontier": "inference",
        "statement": f"Target beyond the frontier: the Sun is at least {s['T_solid']} Myr old.",
        "statement_zh": f"边界之外的目标：太阳至少 {s['T_solid']} Myr 老。",
        "inputs": [solid_in, rates_e,
                   {"class": "H", "what": "Erg Chech 002 stayed closed", "what_zh": "Erg Chech 002 保持封闭"},
                   {"class": "E", "what": "the Sun formed no later than the oldest solids that orbit it",
                    "what_zh": "太阳不晚于绕它运行的最老固体形成"}],
        "needs": "a measure of the Sun's own age (Z14: an energy budget, or solar oscillations) that does not assume it formed "
                 "with the meteorites",
        "needs_zh": "不预设太阳与陨石同时形成的太阳自身年龄的测量（Z14：能量账，或太阳振荡）"}
    crust = {
        "id": "z13.earth_crust_age", "kind": "frontier", "frontier": "inference",
        "statement": f"Target beyond the frontier: the Earth had solid crust at least {s['T_zircon']} Myr ago.",
        "statement_zh": f"边界之外的目标：地球至少在 {s['T_zircon']} Myr 之前已经有固态地壳。",
        "inputs": [zircon_in, rates_e,
                   {"class": "H", "what": "the zircon stayed closed", "what_zh": "锆石保持封闭"},
                   {"class": "H", "what": "the zircon grew in the Earth's crust (it is found in a sedimentary rock on Earth; where "
                                          "it grew is inferred from its chemistry, not measured here)",
                    "what_zh": "锆石生长于地壳之中（它是在地球上的一块沉积岩中找到的；在哪里生长由其化学成分推断，这里没有测量）"}],
        "needs": "the setting in which the zircon crystallised (its trace elements and oxygen isotopes, Z2x) and the same "
                 "resolution of decay-rate constancy as z13.age_plain",
        "needs_zh": "锆石结晶的环境（其微量元素与氧同位素，见后续单元），以及与 z13.age_plain 相同的衰变率恒定的消解"}
    d = r["dialogue"]
    d1 = {"id": "z13.dlg_ec002_age", "kind": "dialogue_verdict", "verdict": d["d1_verdict"],
          "claim": "Krestianinov et al. 2023, Nat. Commun. 14, 4940: Erg Chech 002 has a Pb-Pb isochron age of 4565.56 +- 0.12 Ma "
                   "(25 final leachates and residues, 238U/235U = 137.8288).",
          "statement": d["d1_text"], "statement_zh": d["d1_text_zh"],
          "inputs": [solid_in, rates_e]}
    d2 = {"id": "z13.dlg_leaching", "kind": "dialogue_verdict", "verdict": d["d2_verdict"],
          "claim": "Amelin et al. 2025, GCA 392, 52: acid leaching fractionates radiogenic Pb isotopes, biasing Pb-Pb ages of "
                   "leachates against residues by about 1-2 Myr, irregularly between the steps of Erg Chech 002.",
          "statement": d["d2_text"], "statement_zh": d["d2_text_zh"],
          "inputs": [line_in]}
    d3 = {"id": "z13.dlg_time_zero", "kind": "dialogue_verdict", "verdict": "beyond_frontier",
          "claim": "Desch et al. 2023, Icarus 402, 115607 (arXiv:2212.00390): the Solar System's time zero, the formation of "
                   "the first solids, is 4568.7 Myr ago, from Pb-Pb ages of achondrites tied by 26Al decay under the assumption "
                   "that 26Al was spread evenly.",
          "statement": d["d3_text"], "statement_zh": d["d3_text_zh"],
          "inputs": [solid_in, rates_e,
                     {"class": "H", "what": "26Al was distributed homogeneously in the early Solar System",
                      "what_zh": "早期太阳系中 ²⁶Al 分布均匀"}]}
    return [zircon, line, made, solid, plain, sun, crust, d1, d2, d3]


# ------------------------------------------------------------------------------------------------ main
def main(ctx):
    P = dict(PARAMS)
    k = P["k"]
    zpath = ctx.http(URLS["zircon"], label="Keller et al. 2019 Jack Hills CA-ID-TIMS table", suffix=".csv", max_bytes=500_000)
    epath = ctx.http(URLS["ec002"], label="Krestianinov et al. 2023 Erg Chech 002 U-Pb data table", suffix=".xlsx", max_bytes=500_000)
    tpath = ctx.http(URLS["ec002_text"], label="Krestianinov et al. 2023 open-access text", suffix=".txt", max_bytes=1_000_000)
    ctx.http(URLS["patterson"], label="Patterson 1956 GCA 10, 230 (scan; Table 1 typed into run.py)", suffix=".pdf", max_bytes=2_000_000)
    text = " ".join(Path(tpath).read_text(encoding="utf-8", errors="replace").replace("\u2009", " ").split())
    u_found = U_STRING in text
    ctx.log(f"uranium ratio string found in the paper's text: {u_found}")
    if not u_found:
        raise RuntimeError("the cited 238U/235U of Erg Chech 002 was not found in the paper's text")

    zr = read_zircon(zpath)
    ec = read_ec002(epath)
    ctx.log(f"zircon fractions {len(zr)} (residues {sum(z['residue'] for z in zr)}); Erg Chech 002 fractions {len(ec)}")

    # S2 zircon, primary and variants V4, V5
    z0 = zircon_analysis(zr, P, P["conc_k"])
    z_v4 = zircon_analysis(zr, P, 3)
    z_v5 = zircon_analysis(zr, P, P["conc_k"], admit_leachates=True)
    zb = z0["best"]
    z_shift = max(0.0, zb["t76_lower"] - min(v["best"]["t76_lower"] for v in (z_v4, z_v5) if v["best"]))
    T_zircon = zb["t76_lower"] - z_shift
    # reading check (README 4.8): our dates against the authors' Jaffey dates
    read_err = max(max(abs(r["t238"] - r["author"]["t238"]), abs(r["t235"] - r["author"]["t235"]), abs(r["t76"] - r["author"]["t76"]))
                   for r in z0["rows"])

    # S3-S5 Erg Chech 002, primary and variants V1-V3
    u_ec = tuple(P["u_ec002"])
    sel0 = select_ec002(ec, P["ec002_select"])
    e0 = ec002_fit(sel0, P, u_ec)
    v1 = ec002_fit(select_ec002(ec, "final"), P, u_ec)
    v2 = {s: ec002_fit(select_ec002(ec, P["ec002_select"], s), P, u_ec) for s in ("A167", "A170", "UCD")}
    v3 = ec002_fit(sel0, P, tuple(P["u_bulk"]))
    variants = dict(V1=v1, V3=v3, **{f"V2_{s}": f for s, f in v2.items()})
    solid_shift = max(0.0, max(e0["solid_lower"] - v["solid_lower"] for v in variants.values()))
    free_shift = max(0.0, max(e0["free_lower"] - v["free_lower"] for v in variants.values()))
    T_solid = e0["solid_lower"] - solid_shift
    T_free = e0["free_lower"] - free_shift
    certain = e0["gate_pass"]
    # the ledger's split (Lean modules): lower end under nominal decay constants after the variant shift, in 0.1 Myr
    # rounded down, and the decay-constant shift in 0.1 Myr rounded up; the statement is their difference
    def split(nominal, full, shift):
        a = math.floor((nominal - shift) * 10)
        d = math.ceil((nominal - full) * 10)
        return dict(lower_nominal_dmyr=a, decay_shift_dmyr=d, bound_dmyr=a - d, bound_myr=(a - d) / 10)
    lean = dict(zircon=split(zb["t76_lower_nominal"], zb["t76_lower"], z_shift),
                solid=split(e0["solid_lower_nominal"], e0["solid_lower"], solid_shift),
                free=split(e0["free_lower_nominal"], e0["free_lower"], free_shift),
                zircon_abs_z_centi=math.ceil(abs(zb["z_delta"]) * 100), conc_k_centi=int(P["conc_k"] * 100),
                mswd_centi=math.ceil(e0["mswd"] * 100), gate_centi=math.floor(e0["gate"] * 100),
                r_lo_e6=math.floor(e0["r_lo"] * 1e6), r_hi_e6=math.ceil(e0["r_hi"] * 1e6))
    chk = checks(sel0, P)
    ctx.log(f"York: a {e0['a']:.6f} +- {e0['sa']:.6f}, MSWD {e0['mswd']:.3f} (gate {e0['gate']:.3f}); T_solid {T_solid:.2f}, "
            f"T_free {T_free:.2f}; zircon {zb['label']} T {T_zircon:.2f}")

    # dialogue
    d1_in = e0["age_5s"][0] <= KRESTIANINOV_AGE[0] <= e0["age_5s"][1]
    leach_shift = abs(v1["age_nominal"] - e0["age_nominal"])
    floor_myr = e0["age_nominal"] - C.age_nominal(e0["a"] * (1 - P["floor_rel"]), u_ec[0], HL)
    d2_ok = leach_shift <= floor_myr
    dialogue = dict(
        d1_verdict="proved" if d1_in else "refuted", d1_inside=bool(d1_in),
        d1_text=f"Under Jaffey's constants our fit of the residues gives {e0['age_nominal']:.2f} Myr, interval at 5 sigma "
                f"{e0['age_5s'][0]:.2f}-{e0['age_5s'][1]:.2f} Myr; Krestianinov et al.'s 4565.56 +- 0.12 Ma lies "
                f"{'inside' if d1_in else 'outside'} it.",
        d1_text_zh=f"在 Jaffey 常数下，我们对残留物的拟合给出 {e0['age_nominal']:.2f} Myr，5σ 区间 {e0['age_5s'][0]:.2f}–{e0['age_5s'][1]:.2f} Myr；"
                   f"Krestianinov 等的 4565.56 ± 0.12 Ma {'在' if d1_in else '不在'}区间内。",
        d2_verdict="extended" if d2_ok else "refuted", d2_shift_myr=leach_shift, d2_floor_myr=floor_myr,
        d2_text=f"Adding the final leachates to the residues (V1) moves the nominal age by {leach_shift:.2f} Myr "
                f"(MSWD {v1['mswd']:.2f} against {e0['mswd']:.2f}); the 0.69 % floor is {floor_myr:.1f} Myr at this age, so it "
                f"{'covers' if d2_ok else 'does not cover'} the shift. Same effect, measured in the same data.",
        d2_text_zh=f"在残留物之外加入最终淋滤液（V1）使名义年龄移动 {leach_shift:.2f} Myr（MSWD {v1['mswd']:.2f}，主分析 {e0['mswd']:.2f}）；"
                   f"0.69 % 的下限在这个年龄处是 {floor_myr:.1f} Myr，{'覆盖' if d2_ok else '不能覆盖'}这一移动。同一效应，在同一份数据中测得。",
        d3_above=bool(DESCH_T0 >= T_solid),
        d3_text=f"Their time zero, 4568.7 Myr, lies {'above' if DESCH_T0 >= T_solid else 'below'} our lower bound for Erg "
                f"Chech 002 ({T_solid:.1f} Myr), as it must if both are right; it rests on 26Al homogeneity and on dating the "
                f"first solids, neither earned here.",
        d3_text_zh=f"他们的时间零点 4568.7 Myr {'高于' if DESCH_T0 >= T_solid else '低于'}我们对 Erg Chech 002 的下限（{T_solid:.1f} Myr），"
                   f"两者都对的话必然如此；它依赖 ²⁶Al 的均匀性与对最初固体的定年，这里都没有挣得。")

    x1 = x1_two_clocks(z0)
    x2 = x2_patterson()

    statement = dict(
        n_line=e0["n"], mswd=f"{e0['mswd']:.2f}", gate=f"{e0['gate']:.2f}",
        r_lo=f"{math.floor(e0['r_lo'] * 1e6) / 1e6:.6f}", r_hi=f"{math.ceil(e0['r_hi'] * 1e6) / 1e6:.6f}",
        T_free=f"{lean['free']['bound_myr']:.1f}", T_solid=f"{lean['solid']['bound_myr']:.1f}",
        T_zircon=f"{lean['zircon']['bound_myr']:.1f}",
        zircon_label=f"{zb['set']} {zb['label']}", zircon_delta=f"{zb['delta']:.2f}", zircon_z=f"{zb['z_delta']:.2f}")
    r = dict(certain=certain, zircon_ok=zb is not None, statement=statement, dialogue=dialogue)

    ctx.save("zircon", dict(params=P, half_lives=HL, primary=z0, V4=dict(n_concordant=z_v4["n_concordant"], best=z_v4["best"]),
                            V5=dict(n=z_v5["n"], n_concordant=z_v5["n_concordant"], best=z_v5["best"]),
                            variant_shift_myr=z_shift, T_zircon=T_zircon, reading_check_max_myr=read_err))
    ctx.save("ec002", dict(params=P, half_lives=HL, u_string_found=u_found, primary=e0, variants=variants,
                           solid_shift_myr=solid_shift, free_shift_myr=free_shift, T_solid=T_solid, T_free=T_free,
                           fractions=[dict(label=e["label"], session=e["session"], phase=e["phase"], x=e["x"], sx_pct2=e["sx_pct2"],
                                           y=e["y"], sy_pct2=e["sy_pct2"], rho=e["rho"], residue=e["residue"],
                                           final_leachate=e["final_leachate"]) for e in ec]))
    ctx.save("checks", chk)
    ctx.save("lean", lean)
    ctx.save("exploration", dict(x1_two_clocks=x1, x2_patterson=x2))
    ctx.save("dialogue", dialogue)
    fw = L.load_framework(ctx.path.parent / "013-z00-zero-assumption-framework" / "framework.yaml")
    led = {"track": "main", "framework_version": fw["version"], "entries": entries(r)}
    ctx.save("ledger", led)
    ledgers = L.load_ledgers(ctx.path.parent)
    ledgers[ctx.path.name] = led
    errors = L.ledger_errors(ledgers, fw)
    ctx.log(f"ledger: {len(errors)} problems over {len(ledgers)} series ledgers")
    summary = dict(framework_version=fw["version"], certain=bool(certain), T_zircon_myr=statement["T_zircon"],
                   zircon=statement["zircon_label"], r_interval=[statement["r_lo"], statement["r_hi"]], mswd=e0["mswd"],
                   T_free_myr=statement["T_free"], T_solid_myr=statement["T_solid"], z00_x1_myr=Z00_X1,
                   above_connelly=bool(T_solid > CONNELLY_CAI),
                   dialogue={"d1": dialogue["d1_verdict"], "d2": dialogue["d2_verdict"], "d3": "beyond_frontier"},
                   checks_pass=bool(chk["york_pass"] and chk["sstar_pass"] and read_err < 0.1), ledger_ok=not errors, errors=errors)
    ctx.save("summary", summary)
    return summary
