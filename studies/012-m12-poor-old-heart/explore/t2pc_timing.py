"""T2-PC (README 4.19, T-095) timing before the formal run: one closure mock (simulate + sigma-hat (ii) + step 1 without
the q profile + fit_pow, on as many stars as the data's T2b sample) and one sigma-only mock, at theta_D, on streams
that are not registered (seed 99, names t2pc_timing_*), plus the baseline check on the data. Cache only; writes only
to explore/<date>-<tag>/, never results/ and never the T2-PC checkpoints.

Run: python -m astrolab explore 012 --tag t2pc-timing --script explore/t2pc_timing.py
"""
import numpy as np

import pc012 as PC
import run


def main(ctx):
    P = dict(run.PARAMS)
    paths = run.fetch_files(ctx, dict(P, first_download=False))
    mh, _, _, load = run.load_and_check(paths, P, ctx)
    rec = run.t2pc_records(ctx, P)
    arr = run.t2_arrays(mh, *P["t2_mh_range"])
    k = int(P["grid_nodes"])
    m5 = np.abs(arr["b"]) >= float(P["t2pc_bmin_deg"])
    nb5 = int(m5.sum())
    base = run.t2pc_baseline(P, arr, m5, k, rec)
    ctx.log(f"baseline: {base}")
    lf_r, errs, mrec = run.mock_inputs(mh, dict(P, lf_mh_max=float(P["t2pow_lf_mh_max"])))
    mi = {"lf": lf_r, "errs": errs, "ext": tuple(float(x) for x in rec["ext"]), "declared": run.sim_cuts(load)}
    P99 = dict(P, seed=99)
    theta = rec["t2b_pow_theta"]
    closure = run.t2pc_mock(P99, mi, k, "t2pc_timing_closure", nb5, theta, True)()
    ctx.log(f"closure mock: {closure['secs']:.1f} s (generation {closure['secs_gen']:.1f} s, sigma-hat "
            f"{closure['secs_sigma_fit']:.1f} s, power law {closure['secs_pow']:.1f} s)")
    sig = run.t2pc_mock(P99, mi, k, "t2pc_timing_sigma", nb5, theta, False)()
    ctx.log(f"sigma-only mock: {sig['secs']:.1f} s")
    proj = PC.budget_decision([closure["secs"]], [sig["secs"]], int(P["t2pc_n_stage"]), int(P["t2pc_max_stages"]),
                              int(P["t2pc_n_final"]), int(P["t2pc_n_stage_reduced"]), float(P["t2pc_budget_h"]))
    out = {"n_stars": nb5, "theta": theta, "baseline": base, "restricted_lf": mrec, "closure_mock": closure,
           "sigma_only_mock": sig, "projection_from_one_mock": proj,
           "note": "streams seed 99, t2pc_timing_*: not registered; one mock each, a rough estimate"}
    ctx.save("t2pc_timing", out)
    return {"closure_s": round(closure["secs"], 1), "sigma_only_s": round(sig["secs"], 1),
            "projected_h": round(proj["projected_h"], 2), "baseline_passed": base["passed"]}
