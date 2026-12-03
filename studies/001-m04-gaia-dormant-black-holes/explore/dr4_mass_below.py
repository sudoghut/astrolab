"""Exploration (T-002 referee triage): why do most DR3 survivors fall to M2 <= 3 Msun on DR4?

Compares, for the 51 DR3 survivors, the DR3 reference row (results/dr3/bh_candidates.json) with the
primary DR4 solution: M1 (DR3 m1_used vs DR4 FLAME from ap_xp), parallax, a0, period, f_M, and M2
recomputed with each M1, so the change splits into an M1 part and an orbit/parallax part.

Run: python -m astrolab explore 001 --tag dr4-mass-below --script explore/dr4_mass_below.py
Output: explore/<date>-dr4-mass-below/ (not committed). Never touches results/.
"""
import importlib.util
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main(ctx):
    # Reads run.PARAMS at module level: --set overrides do not reach this script. DR3 ids are
    # queried directly in DR4 (no dr3_neighbourhood fallback; all survivors resolve directly, and one has no
    # DR4 primary solution: the formal solution-gone case, has_dr4_primary = False).
    import sys
    sys.path.insert(0, str(HERE))
    run = _load("m04_run_explore", HERE / "run.py")
    import selection as sel
    from astrolab import orbits

    cand3 = run._rows(json.loads((HERE / "results" / "dr3" / "bh_candidates.json").read_text(encoding="utf-8")))
    cand3["source_id"] = cand3.source_id.astype("int64")
    surv = cand3[~cand3.known.astype(bool) & ~cand3.vetoed.astype(bool) & (cand3.literature != "refuted")]
    surv = surv.drop_duplicates("source_id")
    ids = [int(i) for i in surv.source_id]
    sol = run.fetch_solutions(ctx, "gaiadr4", "Gaia DR4", ids, "explore survivors")
    sol = sel.apply_vetoes(sol, run.PARAMS["unvalidated_types"], run.PARAMS["rv_ratio_min"],
                           run.RELEASES["dr4"]["rv_veto"])
    prim = sel.primary_solutions(sol, run.PARAMS["unvalidated_types"], run.ASTROMETRIC_TYPES["dr4"])
    p = prim.set_index("source_id")
    rows = []
    for r in surv.itertuples():
        sid = int(r.source_id)
        if sid not in p.index:
            rows.append({"source_id": str(sid), "has_dr4_primary": False})
            continue
        q = p.loc[sid]
        m1_4 = sel.m1_for(q, r.m1_used)
        c = sel.central_mass(q, m1_4)
        m2_dr3m1 = float(orbits.companion_mass(c["f_m"], float(r.m1_used)))
        rows.append({
            "source_id": str(sid), "has_dr4_primary": True, "type_dr3": r.nss_solution_type,
            "type_dr4": q.nss_solution_type,
            "m1_dr3": float(r.m1_used), "m1_dr4": float(m1_4), "flame_dr4": float(q.mass_flame),
            "plx_dr3": float(r.parallax), "plx_dr4": float(q.parallax),
            "a0_dr3": float(r.a0_mas), "a0_dr4": c["a0_mas"],
            "p_dr3": float(r.period), "p_dr4": float(q.period),
            "fm_dr3": float(r.f_m), "fm_dr4": c["f_m"],
            "m2_dr3": float(r.m2), "m2_dr4": c["m2"], "m2_dr4_with_dr3_m1": m2_dr3m1,
        })
    df = pd.DataFrame(rows)
    ok = df[df.has_dr4_primary]
    below = ok[ok.m2_dr4 <= 3.0]
    summary = {
        "n_survivors": len(df), "n_with_dr4_primary": int(len(ok)), "n_m2_dr4_le_3": int(len(below)),
        "of_those_m2_with_dr3_m1_le_3": int((below.m2_dr4_with_dr3_m1 <= 3.0).sum()),
        "median_ratio": {k: float(np.nanmedian(ok[f"{k}_dr4"] / ok[f"{k}_dr3"]))
                         for k in ("m1", "plx", "a0", "p", "fm", "m2")},
        "median_ratio_mass_below": {k: float(np.nanmedian(below[f"{k}_dr4"] / below[f"{k}_dr3"]))
                                    for k in ("m1", "plx", "a0", "p", "fm", "m2")},
        "n_dr3_m1_fallback_1": int((ok.m1_dr3 == 1.0).sum()),
        "n_dr4_flame_finite": int(np.isfinite(ok.flame_dr4).sum()),
        "type_change": ok.groupby(["type_dr3", "type_dr4"]).size().rename("n").reset_index().to_dict("records"),
    }
    ctx.save("summary", summary)
    ctx.save("survivors_dr3_vs_dr4", df.round(4))
    ctx.log(json.dumps(summary, indent=1))
