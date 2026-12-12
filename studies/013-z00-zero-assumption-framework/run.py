"""Zero-assumption Z00 · Framework

Checks the framework of the series (F1), computes the worked examples X1 and X2, writes Z00's own
ledger, then loads every series ledger and checks it (F2). Pre-registration: README sections 1-4.

Run with:      python -m astrolab run 013-z00-zero-assumption-framework
Explore with:  python -m astrolab explore 013-z00-zero-assumption-framework --tag <topic> --set KEY=VALUE
"""
import math

from astrolab import ledger as L

# Tunable knobs (AGENTS.md section 2). Read inside main() at call time.
PARAMS = {
    "k": 5,                    # multiple of sigma in the conservative interval (criterion C2)
    "x1_floor_myr": 10.0,      # delta_sys of example X1, Myr (what is not propagated)
    "x1_threshold_myr": 4500,  # the age X1 asserts, Myr
}

# Verified constants (README section 3, log.md 2026-12-12). Uncertainties of unstated kind are 1 sigma.
CAI_AGE_MYR, CAI_AGE_SIG = 4567.30, 0.16                 # Connelly et al. 2012, Science 338, 651
T238_MYR, T238_SIG = 4468.3, 2.4                          # Jaffey et al. 1971, U-238 half-life
T235_MYR, T235_SIG = 703.81, 0.48                         # Jaffey et al. 1971, U-235 half-life


def pbpb_ratio(t_myr, t238, t235):
    """Radiogenic 207Pb*/206Pb* times 238U/235U at age t (the U ratio cancels in the inversion)."""
    l8, l5 = math.log(2) / t238, math.log(2) / t235
    return math.expm1(l5 * t_myr) / math.expm1(l8 * t_myr)


def pbpb_age(ratio, t238, t235, lo=1.0, hi=10000.0):
    """Invert pbpb_ratio by bisection (the ratio increases monotonically with t)."""
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if pbpb_ratio(mid, t238, t235) < ratio:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def x1_bound(k, floor_myr):
    """Conservative lower end of the Pb-Pb age under laboratory decay constants (criterion C2).

    The measured ratio is taken at the age's k-sigma lower end, each half-life at its k-sigma ends;
    the age is monotone in each decay constant, so the worst of the four corners is the minimum.
    """
    ratio = pbpb_ratio(CAI_AGE_MYR - k * CAI_AGE_SIG, T238_MYR, T235_MYR)  # the U ratio cancels
    corners = {}
    for s8 in (-1, 1):
        for s5 in (-1, 1):
            t8, t5 = T238_MYR + s8 * k * T238_SIG, T235_MYR + s5 * k * T235_SIG
            corners[f"t238{'+' if s8 > 0 else '-'}_t235{'+' if s5 > 0 else '-'}"] = pbpb_age(ratio, t8, t5)
    worst = min(corners, key=corners.get)
    ratio_age = CAI_AGE_MYR - k * CAI_AGE_SIG
    return {"ratio_at_lower_age": ratio, "ratio_age_lower_myr": ratio_age,
            "decay_shift_myr": ratio_age - corners[worst], "corner_ages_myr": corners, "worst_corner": worst,
            "lower_before_floor_myr": corners[worst], "lower_myr": corners[worst] - floor_myr}


CAI_U_RANGE = (137.409, 137.885)   # 238U/235U range in Allende CAIs, Brennecka et al. 2010, Science 327, 449


def u_ratio_error_absorbed(shift_myr):
    """Relative 238U/235U error that moves the Pb-Pb age at the published value by shift_myr.

    The measured 207Pb*/206Pb* equals pbpb_ratio(t) / U, so a relative error e in U reads as an age
    whose pbpb_ratio is (1 - e) times the true one; solve for e by bisection.
    """
    r0 = pbpb_ratio(CAI_AGE_MYR, T238_MYR, T235_MYR)
    target = pbpb_ratio(CAI_AGE_MYR - shift_myr, T238_MYR, T235_MYR)
    return 1.0 - target / r0


def z00_ledger(fw, x1):
    k04 = "K04"
    solids = {
        "id": "z00.solids_age", "kind": "certain" if x1["certain"] else "frontier",
        "statement": "The oldest solids of the Solar System formed at least "
                     f"{x1['threshold_myr']} Myr ago, or the uranium decay rates were not constant over "
                     "that time, or the U-Pb system of the dated inclusions was not closed.",
        "statement_zh": f"太阳系最老的固体形成于至少 {x1['threshold_myr']} Myr 之前，或者铀的衰变率在这段时间里"
                        "并不恒定，或者所测包体的 U–Pb 体系并不封闭。",
        "inputs": [
            {"class": "O", "what": "Pb isotope ratios of CAIs, expressed as the Pb-Pb age 4567.30 +/- 0.16 Myr",
             "what_zh": "CAI 的铅同位素比，表示为 Pb-Pb 年龄 4567.30 ± 0.16 Myr",
             "source": "Connelly et al. 2012, Science 338, 651"},
            {"class": "L", "block": k04, "what": "U-238 and U-235 half-lives measured in the laboratory",
             "what_zh": "实验室测得的 U-238 与 U-235 半衰期",
             "source": "Jaffey et al. 1971, Phys. Rev. C 4, 1889"},
            {"class": "M", "what": "Pb-Pb age equation; monotone interval arithmetic at k sigma",
             "what_zh": "Pb-Pb 年龄方程；k 倍 σ 的单调区间算术"},
        ],
        "lean": "ledger/SolidsAge.lean",
    }
    if not x1["certain"]:
        solids.update(frontier="measurement", needs="a more precise age or decay constants",
                      needs_zh="更精确的年龄或衰变常数")
        solids.pop("lean")
    sun = {
        "id": "z00.sun_age", "kind": "frontier", "frontier": "inference",
        "statement": f"The Sun is at least {x1['threshold_myr']} Myr old.",
        "statement_zh": f"太阳至少 {x1['threshold_myr']} Myr 老。",
        "inputs": [
            {"class": "DER", "ref": "z00.solids_age"},
            {"class": "E", "what": "uranium decay rates constant over 4.5 Gyr (laboratory half-lives outside "
                                   "their tested domain)",
             "what_zh": "铀衰变率在 4.5 Gyr 间恒定（实验室半衰期用到检验过的适用域之外）"},
            {"class": "H", "what": "closed U-Pb system of the dated inclusions, initial lead removed by the "
                                   "isochron model",
             "what_zh": "所测包体的 U-Pb 体系封闭，初始铅由等时线模型扣除"},
            {"class": "E", "what": "the Sun formed no later than the oldest solids",
             "what_zh": "太阳不晚于最老的固体形成"},
        ],
        "needs": "Z13: constancy of decay rates (independent clocks with different decay modes) and closed-"
                 "system behaviour (isochron linearity, concordance); a link between the Sun's age and the "
                 "meteorites' that does not assume they formed together",
        "needs_zh": "Z13：衰变率的恒定（不同衰变方式的独立时钟）与封闭体系（等时线的线性、谐和性）；"
                    "不预设二者同时形成的、把太阳年龄与陨石年龄联系起来的依据",
        "lean": "ledger/SunAge.lean",
    }
    return {"track": "framework", "framework_version": fw["version"], "entries": [solids, sun]}


def main(ctx):
    k = PARAMS["k"]
    floor = PARAMS["x1_floor_myr"]
    threshold = PARAMS["x1_threshold_myr"]

    fw = L.load_framework(ctx.path / "framework.yaml")
    f1_errors = L.framework_errors(fw)
    ctx.log(f"F1: {len(f1_errors)} framework problems")

    x1 = x1_bound(k, floor)
    x1.update(k=k, floor_myr=floor, threshold_myr=threshold, certain=x1["lower_myr"] >= threshold,
              inputs={"cai_age_myr": [CAI_AGE_MYR, CAI_AGE_SIG], "t238_myr": [T238_MYR, T238_SIG],
                      "t235_myr": [T235_MYR, T235_SIG]})
    lo, hi = CAI_U_RANGE
    x1["u_ratio"] = {"cai_range": list(CAI_U_RANGE), "cai_range_frac": (hi - lo) / lo,
                     "floor_absorbs_frac": u_ratio_error_absorbed(floor),
                     "margin_absorbs_frac": u_ratio_error_absorbed(floor + x1["lower_myr"] - threshold)}
    ctx.log(f"X1: the floor absorbs a 238U/235U error of {100 * x1['u_ratio']['floor_absorbs_frac']:.2f} %, "
            f"floor plus margin {100 * x1['u_ratio']['margin_absorbs_frac']:.2f} %; CAI range "
            f"{100 * x1['u_ratio']['cai_range_frac']:.2f} %")
    ctx.log(f"X1: lower end {x1['lower_myr']:.2f} Myr (worst corner {x1['worst_corner']}), "
            f"certain={x1['certain']}")

    ctx.save("ledger", z00_ledger(fw, x1))
    ledgers = L.load_ledgers(ctx.path.parent)
    # an explore run writes elsewhere: check the ledger it just built, not the stored one
    ledgers[ctx.path.name] = z00_ledger(fw, x1)
    f2_errors = L.ledger_errors(ledgers, fw)
    ctx.log(f"F2: {len(f2_errors)} ledger problems over {len(ledgers)} series ledgers")

    blocks_by_unit = {}
    for b in fw["knowledge_blocks"]:
        blocks_by_unit.setdefault(b["unit"], []).append(b["id"])
    units = []
    for u in fw["units"]:
        closure = sorted(L.prerequisite_closure(fw, u["code"]) - {u["code"]})
        units.append({**u, "closure": closure,
                      "available_blocks": sorted(b for c in closure + [u["code"]] for b in blocks_by_unit.get(c, []))})
    ctx.save("framework", {"version": fw["version"], "classes": fw["classes"], "criterion": fw["criterion"],
                           "elimination": fw["elimination"], "parts": fw["parts"],
                           "knowledge_blocks": fw["knowledge_blocks"], "units": units,
                           "dialogue_pool": fw.get("dialogue_pool", [])})
    ctx.save("examples", {"x1": x1, "x2": {"id": "z00.sun_age", "frontier": "inference",
                                            "extra_premises": ["E: decay rates constant",
                                                               "H: closed U-Pb system",
                                                               "E: Sun no later than the oldest solids"]}})
    agg = L.aggregate(ledgers, fw)
    ctx.save("ledger_all", agg)
    summary = {"framework_version": fw["version"], "params": dict(PARAMS),
               "f1_ok": not f1_errors, "f2_ok": not f2_errors, "errors": f1_errors + f2_errors,
               "n_units": len(fw["units"]) - 1, "n_parts": len([p for p in fw["parts"] if p["n"] > 0]),
               "n_blocks": len(fw["knowledge_blocks"]), "x1_lower_myr": round(x1["lower_myr"], 3),
               "x1_certain": x1["certain"], "counts": agg["counts"], "studies": agg["studies"]}
    ctx.save("summary", summary)
    return summary
