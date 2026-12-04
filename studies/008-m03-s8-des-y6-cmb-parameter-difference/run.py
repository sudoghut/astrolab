"""M3 S8 tension: DES Y6 3x2pt against the CMB, parameter difference (README sections 1-4).

Pre-registration: README sections 1-4 (frozen 2026-11-15). Run with:
    python -m astrolab run 008-m03-s8-des-y6-cmb-parameter-difference
Step A only (formats and column maps, no statistics; written under explore/):
    python -m astrolab explore 008 --tag step-a --set step_a_only=true

R1  S8 means and 68% intervals of the CMB, DES 3x2pt and DES xi+- chains against D26.
R2  DES 3x2pt - CMB parameter difference, 1-D (S8) and 2-D (S8, Omega_m), D26 eqs. 17-19.
R3  DES xi+- - CMB parameter difference (descriptive).
R4  sensitivity: projection shift, MAP shift, algorithms, threshold, full-space Gaussian.
R5  published S8 summaries of other probes against the CMB chain (descriptive).
R6  full-space difference with normalizing flows (README 2.6, added 2026-11-16; runs in the separate TF
    environment through r6flow.py / flowshift.py; several hours). With r6_retrain False (README 2.7)
    R6 is not retrained: the recorded results/r6.json is checked and reused, never rewritten.
R6-NOMNU  the same without Sigma m_nu, and pop_size = 1 (README 2.7, T-040; r6nomnu.py; about 2.5 h).
          With r6_nomnu_retrain False (README 2.8) none of its runs (a)-(d) is done: the recorded
          results/r6_nomnu.json is checked and reused, never rewritten.
R6-SHUF   what Sigma m_nu adds: DES's Sigma m_nu column shuffled or drawn from its prior (README 2.8,
          T-044; r6shuf.py; about 4 h).
"""
import functools
import json
import re

import numpy as np

import r6flow
import r6ka
import r6ka2
import r6ka3
import r6ka4
import r6nomnu
import r6shuf
import s8diff

BASE = "https://desdr-server.ncsa.illinois.edu/despublic/y6a2_files/y6_key/chains_release/"

# Tunable knobs (AGENTS.md section 2). Read inside main() and passed on as arguments.
PARAMS = {
    "step_a_only": False,
    "chains": {
        "des_3x2pt": "32pt_wolensbin2_lin_lcdm_DV0723_R0723.txt",
        "cmb": "fiducial_cmb_tp_external_R1006.txt",
        "des_xipm": "12pt_wolensbin2_lin_lcdm_DV0723_R0723.txt",
        "des_xipm_nla": "shear_nla_wolensbin2_lcdm_DV0723_R0723.txt",
    },
    "positional_ok": ["des_3x2pt", "des_xipm", "des_xipm_nla"],
    # one-off cap for the 32pt chain only: user consent in chat, 2026-11-15 (log.md, README section 3)
    "max_bytes_32pt": 150 * 1024 ** 2,
    "mcmc_burn": 0.30,
    "max_saved_comments": 5000,
    "ess_flag": 2000,
    # R1 (published D26 means and 68% intervals)
    "published": {"cmb": [0.836, 0.012, 0.013], "des_3x2pt": [0.789, 0.012, 0.012],
                  "des_xipm": [0.783, 0.019, 0.015], "des_xipm_nla": [0.783, 0.019, 0.015]},
    "tol_mean": 0.002, "tol_end": 0.003, "mass": 0.68, "n_grid": 2000,
    # R2
    "published_nsigma": {"1d": 2.6, "2d": 2.2},
    "tol_nsigma": 0.15, "s_max": 0.03, "n_pairs": 4_000_000, "seeds": [0, 1, 2, 3, 4],
    "bw_variants": [0.5, 2.0], "bw_flag": 0.1, "support_frac_max": 0.01, "conv_spacing": 1e-4,
    # R4
    "proj_shift": 0.17 * 0.012, "map_shift": 0.793 - 0.789, "max_cond": 1e8,
    "corr_max": 0.999, "constrained_ratio": 0.25,
    # R5: name -> [mean, sigma_plus, sigma_minus, reference]
    "probes": {
        "KiDS-Legacy": [0.813, 0.018, 0.018, "arXiv:2503.19441 Table 4 (mean)"],
        "HSC Y3 (Zhang+ 2025)": [0.780, 0.029, 0.030, "arXiv:2507.01386"],
        "ACT DR6 + Planck lensing + BAO": [0.831, 0.023, 0.023, "arXiv:2304.05203"],
        "eROSITA eRASS1": [0.86, 0.01, 0.01, "arXiv:2402.08458 eq. 83"],
        "DES Y3 3x2pt": [0.776, 0.017, 0.017, "arXiv:2105.13549"],
        "KiDS-1000 3x2pt": [0.766, 0.020, 0.014, "arXiv:2007.15632"],
        "KiDS-1000 cosmic shear": [0.759, 0.024, 0.021, "arXiv:2007.15633"],
        "HSC Y3 shear (Li+ 2023)": [0.769, 0.031, 0.034, "arXiv:2304.00702"],
        "HSC Y3 shear (Dalal+ 2023)": [0.776, 0.032, 0.033, "arXiv:2304.00701"],
        "HSC Y3 3x2pt (Sugiyama+ 2023)": [0.775, 0.043, 0.038, "arXiv:2304.00705"],
    },
    "n_probe": 1_000_000,
    # R6 (README 2.6)
    "r6": True,
    "r6_published": 1.8, "r6_tol": 0.15, "r6_s_max": 0.07, "r6_lb_margin": 0.10, "r6_n": 100_000,
    "r6_seeds_main": [0, 1, 2, 3, 4], "r6_seeds_reported": [0, 1, 2],
    "r6_estimate": {"tol": 0.02, "max_iter": 1000, "step": 100_000},
    "r6_gate": {"mu1": 2.0, "mu2": 1.0, "curv": 0.3,
                "boxes": [[-0.6, 1.4, 0.05], [-0.6, 1.4, 0.05], [-0.6, 1.4, 0.05], [-0.1, 1.9, 0.1]],
                "n_exact": 2_000_000, "exact_seed": 999, "seeds": [10, 11, 12], "sample_seed_offset": 1000,
                "tol_mean": 0.10, "tol_each": 0.20},
    # R6-NOMNU (README 2.7, T-040). r6_retrain False: R6 is not rerun; results/r6.json is reused.
    "r6_retrain": False,
    "r6_nomnu": True, "r6_nomnu_seeds": [0, 1, 2, 3, 4], "r6_nomnu_s_max": 0.15,
    "r6_nomnu_bands": [1.00, 1.40], "r6_pop1": True,
    "r6_nomnu_f_crit": 6.39,          # F_0.95(4, 4): two-sided 10% test on the variance ratio
    # R6-SHUF (README 2.8, T-044). r6_nomnu_retrain False: R6-NOMNU is not rerun ((a)-(d) skipped,
    # whatever r6_nomnu and r6_pop1 say); results/r6_nomnu.json is checked and reused.
    "r6_nomnu_retrain": False,
    "r6_shuf": True, "r6_shuf_seeds": [0, 1, 2, 3, 4], "r6_shuf_s_max": 0.30, "r6_shuf_e_min": 0.20,
    "r6_shuf_band": [0.40, 0.60],
    "r6_shuf_gate": {"mu1": 1.1, "mu2": 0.55, "exact": 0.8601},
    "r6_shuf_seed_offsets": [1000, 2000, 3000],   # (S) DES permutation, (P) DES prior, (SS) CMB permutation
    "r6_shuf_prior": [0.06, 0.6],                # uniform Sigma m_nu prior of both chains (eV)
    "r6_shuf_knn_k": [20, 100],
    # R6-SHUF-KA (README 2.9, T-047 flow part). r6_shuf_retrain False: R6-SHUF is not rerun; results/r6_shuf.json
    # is read (README 2.9 amendment 1). r6_ka True only for the formal run (with R6, R6-NOMNU and R6-SHUF read).
    "r6_shuf_retrain": False,
    "r6_ka": False, "r6_ka_seeds": [15, 16, 17, 18, 19, 20, 21, 22, 23, 24],
    "r6_ka_family": {"mu1": 0.9, "mu2": 0.55, "curv": 0.3, "a": 2.5, "c": 1.4, "ubox": [0.05, 2.05, 0.2],
                     "boxes": [[-0.6, 1.4, 0.05], [-0.6, 1.4, 0.05], [-0.6, 1.4, 0.05]]},
    "r6_ka_exact": {"n6": 1.8087, "S": 0.9263, "n5": 0.3652},
    "r6_ka_seed_offsets": [5000, 6000],          # D6 rows default_rng(5000 + k); (S) permutation default_rng(6000 + k)
    # R6-SHUF-KA2 (README 2.10, T-063): the same test on a surrogate of the data (Gaussian mixtures fitted to the two
    # chains, committed as surrogate_t063.json, never refitted). r6_ka2 True only for the formal run (R6, R6-NOMNU,
    # R6-SHUF and R6-SHUF-KA read, not rerun).
    "r6_ka2": False, "r6_ka2_seeds": [25, 26, 27, 28, 29, 30, 31, 32, 33, 34],
    "r6_ka2_file": "surrogate_t063.json",
    "r6_ka2_sha256": "ba050dc4b15c945c2185398c21b97d0c8116208afc872bd71c842592323aff76",
    "r6_ka2_exact": {"n6": 1.3768, "S": 0.6678, "n5": 0.3341},
    "r6_ka2_seed_offsets": [8000, 9000],         # D6 rows default_rng(8000 + k); (S) permutation default_rng(9000 + k)
    # R6-SHUF-KA3-KNN (README 2.11, T-068 kNN part): kNN pre-check of the surrogate with the Sigma m_nu edge restored
    # by rejection (no flows, no TensorFlow). r6_ka3_knn True only for the formal run (R6-R6-SHUF-KA2 read, not rerun);
    # it reuses r6_ka2_file, r6_ka2_sha256, r6_ka2_seed_offsets and r6_n.
    "r6_ka3_knn": False, "r6_ka3_knn_seeds": [25, 26, 27, 28, 29], "r6_ka3_knn_k": [20, 100],
    "r6_ka3_knn_des_range": [0.06, 0.6], "r6_ka3_knn_cmb_min": 0.06,
    "r6_ka3_knn_accept_expected": {"des": 0.95848, "cmb": 0.99227},   # display; recomputed in full at run time
    "r6_ka3_knn_accept_tol": 0.005,
    # R6-SHUF-KA3-KNN2 (README 2.12, T-068): the referee's test (e), kNN only (no flows, no TensorFlow): the data
    # (seeds 0-19; check (a) against results/r6_shuf.json), P and E (seeds 30-49) and the discreteness-matched Pd and
    # Ed (pools of the chains' sizes; offsets: DES pool, CMB pool, weight permutations). True only for the formal run;
    # it reuses r6_ka2_file, r6_ka2_sha256, r6_ka2_seed_offsets, r6_ka3_knn_des_range, r6_ka3_knn_cmb_min,
    # r6_shuf_seed_offsets, r6_shuf_prior and r6_n. Seeds are inclusive ranges.
    "r6_ka3_knn2": False, "r6_ka3_knn2_seeds_data": [0, 19], "r6_ka3_knn2_seeds_sur": [30, 49],
    "r6_ka3_knn2_k": [20, 50, 100, 200], "r6_ka3_knn2_offsets": [12000, 13000, 14000], "r6_ka3_knn2_c_min": 0.5,
}

# The user's one-off exception to the 50 MB per-download cap (2026-11-15; log.md, README section 3),
# for this file only; T-038 requires it to be stated with each call.
APPROVED_CAP_EXCEPTION = {
    "file": "32pt_wolensbin2_lin_lcdm_DV0723_R0723.txt",
    "max_bytes": 150 * 1024 ** 2,
    "consent": "user approved 2026-11-15, recorded in this study's log.md and README section 3: "
               "one-off 150 MiB cap for the DES Y6 3x2pt chain only",
}

DERIVED = {"sigma_8", "sigma8", "s_8", "s8", "omega_lambda", "omega_nu", "omega_c", "omch2", "ommh2",
           "h0", "theta_star", "100theta_star"}


AMPLITUDE = {"a_s", "as", "log1e10as", "ln10^{10}a_s", "loga", "ln10_10_as", "log10as", "ln_as1e10",
             "logas", "ln10as", "ln_1e10_as", "logA_s".lower(),
             "a_s_1e9"}   # step-A amendment 2026-11-15: DES Y6 chains name A_s x 1e9 'a_s_1e9' 


def _parse_priors(lines):
    """CosmoSIS ini files echoed as '##' lines.

    values.ini: '## [section]' then '## name = lo start hi' (uniform range);
    priors.ini (between START_OF_PRIORS_INI and END_OF_PRIORS_INI): '## name = gaussian mu sigma'.
    Returns {section--name: {"range": (lo, hi)} or {"gaussian_sigma": s}}; inline ';' or '#' comments
    are stripped before matching.
    """
    out, section, block = {}, "", ""
    for line in lines:
        s = line.lstrip("#").strip()
        up = s.upper()
        if up.startswith("START_OF_"):
            block = up[len("START_OF_"):]
            continue
        if up.startswith("END_OF_"):
            block = ""
            continue
        s = re.split(r"[;#]", s)[0].strip()
        m = re.match(r"\[(.+)\]$", s)
        if m:
            section = m.group(1).strip().lower()
            continue
        if not section:
            continue
        m = re.match(r"([\w\-]+)\s*=\s*(.+)$", s)
        if not m:
            continue
        name, rhs = f"{section}--{m.group(1).lower()}", m.group(2).split()
        if block.startswith("PRIORS") and rhs and rhs[0].lower() in ("gaussian", "gauss", "normal") and len(rhs) >= 3:
            out.setdefault(name, {})["gaussian_sigma"] = float(rhs[2])
        elif block.startswith("PRIORS") and rhs and rhs[0].lower() == "uniform" and len(rhs) >= 3:
            out.setdefault(name, {})["uniform"] = (float(rhs[1]), float(rhs[2]))
        elif block.startswith("VALUES") and len(rhs) == 3:
            try:
                lo, _, hi = (float(x) for x in rhs)
            except ValueError:
                continue
            out.setdefault(name, {})["range"] = (lo, hi)
    for v in out.values():           # a priors.ini uniform prior narrows the values.ini range
        if "uniform" in v and "range" in v:
            v["range"] = (max(v["range"][0], v["uniform"][0]), min(v["range"][1], v["uniform"][1]))
    return out


def _support_names(names):
    """README 2.2: Omega_m and the amplitude parameter only."""
    keep = []
    for n in names:
        short = n.split("--")[-1].lower()
        if short in ("omega_m", "omegam") or short in AMPLITUDE:
            keep.append(n)
    return sorted(keep)


def _fetch(ctx, P, key):
    name = P["chains"][key]
    kw = {}
    if name == APPROVED_CAP_EXCEPTION["file"]:
        # the user's one-off exception, pinned to this file and size (not to PARAMS overrides)
        if P["max_bytes_32pt"] > APPROVED_CAP_EXCEPTION["max_bytes"]:
            raise ValueError("max_bytes_32pt exceeds the approved 150 MiB exception")
        kw = {"max_bytes": P["max_bytes_32pt"], "cap_consent": APPROVED_CAP_EXCEPTION["consent"]}
    return ctx.http(BASE + name, label=f"DES Y6 chain {name}", **kw)


def main(ctx):
    P = dict(PARAMS)
    # guards first, before any download or fit (R6-SHUF-KA, R6-SHUF-KA2, R6-SHUF-KA3-KNN read recorded files)
    if P["r6_ka"] and P["r6_shuf_retrain"]:
        raise ValueError("r6_ka reads the recorded R6-SHUF: r6_shuf_retrain must be false (README 2.9)")
    if P["r6_ka2"] and (P["r6_shuf_retrain"] or P["r6_ka"] or P["r6_retrain"] or P["r6_nomnu_retrain"]):
        raise ValueError("r6_ka2 reads the recorded R6, R6-NOMNU, R6-SHUF and R6-SHUF-KA: r6_retrain, "
                         "r6_nomnu_retrain, r6_shuf_retrain and r6_ka must be false (README 2.10)")
    if P["r6_ka3_knn"] and (P["r6_retrain"] or P["r6_nomnu_retrain"] or P["r6_shuf_retrain"] or P["r6_ka"]
                            or P["r6_ka2"]):
        raise ValueError("r6_ka3_knn reads the recorded R6 to R6-SHUF-KA2: r6_retrain, r6_nomnu_retrain, "
                         "r6_shuf_retrain, r6_ka and r6_ka2 must be false (README 2.11)")
    if P["r6_ka3_knn2"] and (P["r6_retrain"] or P["r6_nomnu_retrain"] or P["r6_shuf_retrain"] or P["r6_ka"]
                             or P["r6_ka2"] or P["r6_ka3_knn"]):
        raise ValueError("r6_ka3_knn2 reads the recorded R6 to R6-SHUF-KA3-KNN: r6_retrain, r6_nomnu_retrain, "
                         "r6_shuf_retrain, r6_ka, r6_ka2 and r6_ka3_knn must be false (README 2.12)")
    paths, formats, maps, status = {}, {}, {}, {}
    for key in ("des_3x2pt", "cmb", "des_xipm"):
        paths[key] = _fetch(ctx, P, key)
        formats[key] = s8diff.read_format(paths[key])
        maps[key], status[key] = s8diff.column_map(formats[key], key, key in P["positional_ok"])
        ctx.log(f"step A {key}: {formats[key]['ncols']} cols, {formats[key]['nrows']} rows, "
                f"header {'yes' if formats[key]['header'] else 'no'}, sampler {formats[key]['sampler']}; {status[key]}")
    def _status(k):
        return status[k] if not formats[k]["ragged_rows"] else f"{status[k]}, but {formats[k]['ragged_rows']} ragged rows: not loaded"

    def _saved(f):
        out = {kk: vv for kk, vv in f.items() if kk not in ("prior_lines", "comment_lines")}
        out["comment_lines"] = f["comment_lines"][:P["max_saved_comments"]]
        out["comment_lines_saved_truncated"] = len(f["comment_lines"]) > P["max_saved_comments"]
        return out

    formats_out = {k: {**_saved(f), "column_map": maps[k], "status": _status(k)} for k, f in formats.items()}
    ctx.save("formats", formats_out)
    if P["step_a_only"]:
        return {"step": "A"}

    chains, info = {}, {}

    def load(key):
        if maps[key] is None or formats[key]["ragged_rows"]:
            return None
        burn, why = s8diff.burn_in_fraction(formats[key]["sampler"], P["mcmc_burn"])
        c, inf = s8diff.load_chain(paths[key], maps[key], burn)
        inf.update({"burn_in": burn, "burn_reason": why, "ess_flag": inf["ess"] < P["ess_flag"]})
        chains[key], info[key] = c, inf
        return c

    for key in ("des_3x2pt", "cmb", "des_xipm"):
        load(key)

    # ---------------------------------------------------------------- R1 ----
    def r1_one(key, pub):
        c = chains.get(key)
        if c is None:
            return {"status": f"not evaluable ({status.get(key)}; ragged rows {formats[key]['ragged_rows']})"}
        iv = s8diff.interval_around_mean(c["s8"], c["w"], P["mass"], P["n_grid"])
        mean_ok = abs(iv["mean"] - pub[0]) <= P["tol_mean"]
        end_ok = (abs(iv["hi"] - (pub[0] + pub[1])) <= P["tol_end"]
                  and abs(iv["lo"] - (pub[0] - pub[2])) <= P["tol_end"])
        return {**iv, "published": pub, "mean_ok": mean_ok, "ends_ok": end_ok,
                "verdict": "reproduced" if (mean_ok and end_ok) else "not reproduced",
                "omega_m_mean": s8diff.wmean(c["omega_m"], c["w"]), "chain": info[key]}

    r1 = {k: r1_one(k, P["published"][k]) for k in ("cmb", "des_3x2pt", "des_xipm")}
    xi_key = "des_xipm"
    if not r1["des_xipm"].get("mean_ok"):
        paths["des_xipm_nla"] = _fetch(ctx, P, "des_xipm_nla")
        formats["des_xipm_nla"] = s8diff.read_format(paths["des_xipm_nla"])
        maps["des_xipm_nla"], status["des_xipm_nla"] = s8diff.column_map(
            formats["des_xipm_nla"], "des_xipm_nla", "des_xipm_nla" in P["positional_ok"])
        formats_out["des_xipm_nla"] = {**_saved(formats["des_xipm_nla"]),
                                       "column_map": maps["des_xipm_nla"], "status": _status("des_xipm_nla")}
        ctx.save("formats", formats_out)
        load("des_xipm_nla")
        r1["des_xipm_nla"] = r1_one("des_xipm_nla", P["published"]["des_xipm_nla"])
        xi_key = "des_xipm_nla" if r1["des_xipm_nla"].get("mean_ok") else None
    r1["r3_chain"] = xi_key
    for k, v in r1.items():
        if isinstance(v, dict) and "mean" in v:
            ctx.log(f"R1 {k}: mean {v['mean']:.4f} [{v['lo']:.4f}, {v['hi']:.4f}] -> {v['verdict']}")
    ctx.save("r1", r1)

    # ---------------------------------------------------------------- R2 ----
    gate = r1["cmb"].get("mean_ok") and r1["des_3x2pt"].get("mean_ok")
    des, cmb = chains.get("des_3x2pt"), chains.get("cmb")

    def vec(c, d, shift=0.0):
        s8 = c["s8"] + shift
        return s8[:, None] if d == 1 else np.column_stack([s8, c["omega_m"]])

    # prior support from '##' lines: Omega_m and the amplitude parameter only (README 2.2)
    priors = {k: _parse_priors(formats[k]["prior_lines"]) for k in ("des_3x2pt", "cmb")}
    ranges = {k: {n: v["range"] for n, v in priors[k].items() if "range" in v} for k in priors}
    support = {"status": "not performed (no prior ranges in either header)"}
    names = _support_names(set(ranges["des_3x2pt"]) | set(ranges["cmb"]))
    if names and des is not None and cmb is not None:
        support = {"status": "performed", "parameters": {}, "rule": "weight of each chain outside the other "
                   "chain's prior range, where that range is given"}
        bad, not_checkable = False, []
        for name in names:
            fr = {}
            for a, b in (("des_3x2pt", "cmb"), ("cmb", "des_3x2pt")):
                hdr = formats[a]["header"]
                low = [h.lower() for h in hdr] if hdr else []
                if name not in ranges[b]:
                    fr[f"{a}_outside_{b}"] = None          # no range given by the other chain
                    continue
                if name.split("--")[-1] in ("omega_m", "omegam"):
                    x = chains[a]["omega_m"]                # mapped column (header or positional)
                elif name in low:
                    x = chains[a]["data"][:, low.index(name)]
                else:
                    fr[f"{a}_outside_{b}"] = "not checkable (no named column)"
                    not_checkable.append(f"{a}: {name}")
                    continue
                lo, hi = ranges[b][name]
                fr[f"{a}_outside_{b}"] = float(np.sum(chains[a]["w"][(x < lo) | (x > hi)]))
            support["parameters"][name] = fr
            bad = bad or any(isinstance(v, float) and v > P["support_frac_max"] for v in fr.values())
        support["fails"] = bad
        support["not_checkable"] = not_checkable
        support["other_shared_ranges"] = sorted((set(ranges["des_3x2pt"]) & set(ranges["cmb"])) - set(names))
    amp = [n for n in names if n.split("--")[-1] in AMPLITUDE]
    support["amplitude_name"] = amp if amp else "none found"

    r2 = {"gate_r1_means": bool(gate), "support": support}
    if des is not None and cmb is not None:
        for d, tag in ((1, "1d"), (2, "2d")):
            base = s8diff.parameter_difference(vec(des, d), des["w"], vec(cmb, d), cmb["w"], P["n_pairs"], P["seeds"])
            variants_full = {f"bw_x{bw}": s8diff.parameter_difference(vec(des, d), des["w"], vec(cmb, d), cmb["w"],
                                                                      P["n_pairs"], P["seeds"], bw_factor=bw)
                             for bw in P["bw_variants"]}
            variants = {k: v["n_sigma"] for k, v in variants_full.items()}
            pub = P["published_nsigma"][tag]
            ok = abs(base["n_sigma"] - pub) <= P["tol_nsigma"] + 2 * base["s"]
            if not gate:
                verdict = "not evaluable (R1 gate)"
            elif not base["finite"]:
                verdict = "not evaluable (singular covariance or non-finite n_sigma)"
            elif base["s"] > P["s_max"]:
                verdict = "not evaluable (s > s_max)"
            elif support.get("fails"):
                verdict = "not evaluable (prior support); descriptive"
            else:
                verdict = "reproduced" if ok else "not reproduced"
            flag = any(abs(v - base["n_sigma"]) > P["bw_flag"] for v in variants.values())
            r2[tag] = {**base, "published": pub, "bandwidth_variants": variants,
                       "bandwidth_variant_diagnostics": {k: v["diagnostics"] for k, v in variants_full.items()},
                       "cell_flag_any": base["cell_flag"] or any(v["cell_flag"] for v in variants_full.values()),
                       "bandwidth_dependent": flag, "within_tolerance": bool(ok), "verdict": verdict}
            ctx.log(f"R2 {tag}: n_sigma {base['n_sigma']:.3f} (s {base['s']:.4f}) vs {pub} -> {verdict}")
        r2["1d"]["convolution_check"] = s8diff.convolution_check(des["s8"], des["w"], cmb["s8"], cmb["w"], P["conv_spacing"])
        r2["1d"]["convolution_check"]["note"] = "cross-check only; not used for the bandwidth flag"
        ms = {k: (s8diff.wmean(c["s8"], c["w"]), s8diff.wstd(c["s8"], c["w"])) for k, c in (("des", des), ("cmb", cmb))}
        r2["gaussian_means"] = s8diff.gaussian_estimate(ms["des"][0], ms["des"][1], ms["cmb"][0], ms["cmb"][1])
        r2["gaussian_modes"] = s8diff.gaussian_estimate(r1["des_3x2pt"]["kde_mode"], ms["des"][1],
                                                        r1["cmb"]["kde_mode"], ms["cmb"][1])
        # sensitivity: truncation to the overlap of the sampled Omega_m ranges
        lo = max(des["omega_m"].min(), cmb["omega_m"].min()); hi = min(des["omega_m"].max(), cmb["omega_m"].max())
        sel_d = (des["omega_m"] >= lo) & (des["omega_m"] <= hi); sel_c = (cmb["omega_m"] >= lo) & (cmb["omega_m"] <= hi)
        trunc = {"omega_m_range": [float(lo), float(hi)], "dropped_des": float(np.sum(des["w"][~sel_d])),
                 "dropped_cmb": float(np.sum(cmb["w"][~sel_c]))}
        for d, tag in ((1, "1d"), (2, "2d")):
            trunc[tag] = s8diff.parameter_difference(vec(des, d)[sel_d], des["w"][sel_d], vec(cmb, d)[sel_c],
                                                     cmb["w"][sel_c], P["n_pairs"], P["seeds"][:1])["n_sigma"]
        r2["truncated_sensitivity"] = trunc
    ctx.save("r2", r2)

    # ---------------------------------------------------------------- R3 ----
    r3 = {"chain": xi_key}
    if xi_key and cmb is not None:
        xi = chains[xi_key]
        for d, tag in ((1, "1d"), (2, "2d")):
            r3[tag] = s8diff.parameter_difference(vec(xi, d), xi["w"], vec(cmb, d), cmb["w"], P["n_pairs"], P["seeds"])
        ctx.log(f"R3 ({xi_key}): 1d {r3['1d']['n_sigma']:.3f}, 2d {r3['2d']['n_sigma']:.3f}")
    ctx.save("r3", r3)

    # ---------------------------------------------------------------- R4 ----
    r4 = {}
    if des is not None and cmb is not None:
        for name, sh in (("projection_shift", P["proj_shift"]), ("map_shift", P["map_shift"])):
            r4[name] = {"shift": sh, **s8diff.parameter_difference(vec(des, 1, sh), des["w"], vec(cmb, 1), cmb["w"],
                                                                   P["n_pairs"], P["seeds"])}
        rng = np.random.default_rng(P["seeds"][0])
        dp = s8diff.draw_pairs(vec(des, 1), des["w"], vec(cmb, 1), cmb["w"], P["n_pairs"], rng)
        r4["algorithms_1d"] = {"iso_density": r2["1d"]["n_sigma"], "equal_tail": s8diff.equal_tail(dp),
                               "gaussian": r2["gaussian_means"]}
        r4["threshold"] = {tag: {"n_sigma": r2[tag]["n_sigma"], "below_3": r2[tag]["n_sigma"] < 3}
                           for tag in ("1d", "2d")}
        # full space (Gaussian) over shared sampled parameters
        hd, hc = formats["des_3x2pt"]["header"], formats["cmb"]["header"]
        fs = {"status": "a chain has no header: sampled parameters beyond the mapped columns cannot be identified by name"}
        if hd and hc:
            low_d, low_c = [h.lower() for h in hd], [h.lower() for h in hc]
            def sampled(key, low):
                # README 2.4: sampled = has a '##' prior range, or a non-derived cosmological_parameters column
                by_range = {n for n in ranges[key] if n.startswith("cosmological_parameters--")}
                hdr = formats[key]["header"]
                # step-A amendment 2026-11-15: CosmoSIS writes derived parameters in upper case
                upper = {h.lower() for h in hdr if h.split("--")[0].isupper()}
                by_name = {n for n in low if n.startswith("cosmological_parameters--")
                           and n.split("--")[-1] not in DERIVED and n not in upper}
                return (by_range | by_name) & set(low)

            cand = sorted(sampled("des_3x2pt", low_d) & sampled("cmb", low_c))
            xa = np.column_stack([des["data"][:, low_d.index(n)] for n in cand]) if cand else None
            xb = np.column_stack([cmb["data"][:, low_c.index(n)] for n in cand]) if cand else None
            # full-space input: drop rows with a non-finite value in any candidate column (counted)
            wa_fs, wb_fs, fs_dropped = des["w"], cmb["w"], {}
            if xa is not None:
                ok_a, ok_b = np.all(np.isfinite(xa), axis=1), np.all(np.isfinite(xb), axis=1)
                fs_dropped = {"des_3x2pt": int(np.sum(~ok_a)), "cmb": int(np.sum(~ok_b))}
                xa, xb, wa_fs, wb_fs = xa[ok_a], xb[ok_b], des["w"][ok_a], cmb["w"][ok_b]
            has_om = any(n.split("--")[-1] in ("omega_m", "omegam") for n in cand)
            if xa is None or len(cand) < 2 or not has_om:
                fs = {"status": "chains share no sampled parameter beyond Omega_m (or Omega_m is not sampled in both)",
                      "candidates": cand}
            else:
                def _corr(x, w, i, j):
                    c = np.cov(x[:, [i, j]].T, aweights=w)
                    return abs(c[0, 1] / np.sqrt(c[0, 0] * c[1, 1]))

                # README 2.4: every column correlated above corr_max with another candidate, in either
                # chain, is excluded (both members of the pair)
                n_c = len(cand)
                drop = {i for i in range(n_c) for j in range(n_c) if i != j
                        and max(_corr(xa, wa_fs, i, j), _corr(xb, wb_fs, i, j)) > P["corr_max"]}
                keep = [i for i in range(n_c) if i not in drop]
                names = [cand[i] for i in keep]
                if len(keep) < 2 or not any(n.split("--")[-1] in ("omega_m", "omegam") for n in names):
                    fs = {"status": "after the correlation exclusions, Omega_m or a second sampled "
                                        "parameter is missing; stopped (README 2.4)", "candidates": cand,
                                        "kept": names}
                    keep = None
            if xa is not None and len(cand) >= 2 and has_om and keep is not None:
                fs = {"parameters": names, "rows_dropped_nonfinite": fs_dropped,
                      "all": s8diff.full_space_gaussian(xa[:, keep], wa_fs, xb[:, keep], wb_fs, P["max_cond"])}
                if ranges["des_3x2pt"]:
                    con = []
                    for i, n in zip(keep, names):
                        pr = priors["des_3x2pt"].get(n, {})
                        if "gaussian_sigma" in pr:
                            var_prior = pr["gaussian_sigma"] ** 2
                        elif "range" in pr:
                            lo, hi = pr["range"]
                            var_prior = (hi - lo) ** 2 / 12.0
                        else:
                            continue
                        if s8diff.wstd(xa[:, i], wa_fs) ** 2 < P["constrained_ratio"] * var_prior:
                            con.append(i)
                    fs["constrained_parameters"] = [cand[i] for i in con]
                    fs["constrained"] = (s8diff.full_space_gaussian(xa[:, con], wa_fs, xb[:, con], wb_fs, P["max_cond"])
                                         if con else {"status": "no data-constrained parameter"})
                else:
                    fs["constrained"] = {"status": "no prior ranges"}
        r4["full_space"] = fs
    ctx.save("r4", r4)

    # ---------------------------------------------------------------- R5 ----
    r5 = {}
    if cmb is not None:
        for name, (m, sp, sm, ref) in P["probes"].items():
            vals = []
            for seed in P["seeds"]:
                rng = np.random.default_rng(seed)
                x = s8diff.split_normal_draws(m, sp, sm, P["n_probe"], rng)
                ib = rng.choice(len(cmb["w"]), size=P["n_probe"], replace=True, p=cmb["w"])
                vals.append(s8diff.nsigma_binned((x - cmb["s8"][ib])[:, None])["n_sigma"])
            r5[name] = {"mean": m, "sigma_plus": sp, "sigma_minus": sm, "reference": ref,
                        "n_sigma": float(np.mean(vals)), "s": float(np.std(vals, ddof=1))}
    ctx.save("r5", r5)

    # ---------------------------------------------------------------- R6 ----
    fs_ok = (des is not None and cmb is not None and isinstance(r4.get("full_space"), dict)
             and "parameters" in r4["full_space"])
    if P["r6_retrain"]:                  # README 2.6, unchanged
        r6 = {"status": "not run (PARAMS r6 false)"}
        if P["r6"] and fs_ok:
            six = r4["full_space"]["parameters"]
            support6 = r6flow.support_all(six, chains, formats, ranges, P["support_frac_max"])
            arrays = r6flow.columns(chains, formats, six)
            short = [n.split("--")[-1] for n in six]
            amp = [c for c in short if c in AMPLITUDE]
            con_short = [n.split("--")[-1] for n in r4["full_space"].get("constrained_parameters", [])]
            cases = {"main": {"columns": short, "seeds": P["r6_seeds_main"]},
                     "s8_for_as": {"columns": [("s8" if c in amp else c) for c in short], "seeds": P["r6_seeds_reported"]},
                     "constrained": {"columns": con_short or amp + ["omega_m"], "seeds": P["r6_seeds_reported"]},
                     "flow_2d": {"columns": ["s8", "omega_m"], "seeds": P["r6_seeds_reported"]}}
            cfg = {"n": P["r6_n"], "estimate": P["r6_estimate"], "gate": P["r6_gate"], "cases": cases}
            ctx.log("R6: known-answer gate, then the chains (several hours)")
            # README 2.6 order (1): a failed R1 gate decides; the flows are then not run
            res = r6flow.run_flows(arrays, cfg, ctx.log) if gate else {"status": "not run (R1 gate failed)"}
            v, why = r6flow.verdict(res, support6, bool(gate), P["r6_published"], P["r6_tol"], P["r6_s_max"],
                                    P["r6_lb_margin"])
            # README 2.6: the binned-KDE n_sigma of (As, Omega_m) with the R2 estimator, next to its flow
            ka = np.column_stack([arrays["des_" + c] for c in cases["constrained"]["columns"]])
            kb = np.column_stack([arrays["cmb_" + c] for c in cases["constrained"]["columns"]])
            kde_con = s8diff.parameter_difference(ka, arrays["des_w"], kb, arrays["cmb_w"], P["n_pairs"], P["seeds"])
            r6 = {"parameters": six, "support": support6, "flows": res, "verdict": v, "reason": why,
                  "flow_1d": {"status": "not run (tensiometer 1.1.0 does not support a 1-D flow with its "
                                        "default settings; README 2.6 amendment 2026-11-18)"},
                  "kde_reference": {"1d": r2.get("1d", {}).get("n_sigma"), "2d": r2.get("2d", {}).get("n_sigma"),
                                    "constrained": kde_con.get("n_sigma"), "constrained_s": kde_con.get("s")},
                  "gaussian_reference": {"all": r4["full_space"].get("all", {}).get("n_sigma"),
                                         "constrained": r4["full_space"].get("constrained", {}).get("n_sigma")}}
            ctx.log(f"R6: {v} ({why})")
        ctx.save("r6", r6)
        r6_path = ctx.results / "r6.json"
    else:                                # README 2.7: reuse the recorded R6; no training, no write
        r6_path = ctx.study.results_dir / "r6.json"   # the recorded file, also in explore mode
    r6_rec = r6nomnu.check_r6(r6_path) if (P["r6_nomnu"] or not P["r6_retrain"]) else {"ok": False}
    r6_summary = (r6.get("verdict", r6.get("status")) if P["r6_retrain"]
                  else (r6_rec.get("verdict") if r6_rec["ok"] else f"not reused ({r6_rec.get('reason')})"))

    # ---------------------------------------------------------- R6-NOMNU ----
    nomnu = None
    nomnu_path = ctx.study.results_dir / "r6_nomnu.json"   # README 2.8 reuse: the recorded file
    if P["r6_nomnu_retrain"] and P["r6_nomnu"]:
        settings = {k: P[k] for k in ("r6_retrain", "r6_nomnu_seeds", "r6_nomnu_s_max", "r6_nomnu_bands",
                                      "r6_pop1", "r6_nomnu_f_crit", "r6_n", "r6_estimate", "r6_s_max")}
        settings["gates"] = r6nomnu.gate_settings(P["r6_gate"])
        args = dict(bands=P["r6_nomnu_bands"], s_max=P["r6_nomnu_s_max"], s_flag=P["r6_s_max"],
                    f_crit=P["r6_nomnu_f_crit"], settings=settings)
        six = r4["full_space"]["parameters"] if fs_ok else []
        short = [n.split("--")[-1] for n in six]
        if not r6_rec["ok"]:
            nomnu = r6nomnu.assemble({}, r6_rec, bool(gate), **args)
        elif not fs_ok or r6nomnu.DROPPED not in short:
            nomnu = r6nomnu.assemble({"status": "not run (no full-space parameter set with mnu)"}, r6_rec,
                                     bool(gate), **args)
        elif r6_rec.get("parameters") != short:   # the pairing with R6 needs the same parameter set
            nomnu = r6nomnu.assemble({"status": "not run (parameter set differs from recorded R6)"}, r6_rec,
                                     bool(gate), **args)
        elif not gate:                   # README 2.7 rule 1 (as R6: the flows are then not run)
            nomnu = r6nomnu.assemble({"status": "not run (R1 gate failed)"}, r6_rec, False, **args)
        else:
            # 5-D arrays from the 6-D column set (same finite-row mask); mnu is dropped per case
            arrays = r6flow.columns(chains, formats, six)
            cfg = r6nomnu.config(short, P["r6_nomnu_seeds"], P["r6_n"], P["r6_estimate"], P["r6_gate"],
                                 P["r6_pop1"])
            ctx.log("R6-NOMNU: 5-D gate, 5-D chains, then pop_size = 1 (about 2.5 hours)")
            res = r6flow.run_jobs(arrays, cfg, ctx.log, r6nomnu.plan)
            nomnu = r6nomnu.assemble(res, r6_rec, True, **args)
        nomnu["parameters"] = short
        nomnu["parameters_match_r6"] = bool(r6_rec.get("parameters") == short)
        ctx.log(f"R6-NOMNU: {nomnu['label']} ({nomnu['reason']})")
        ctx.save("r6_nomnu", nomnu)
        nomnu_path = ctx.results / "r6_nomnu.json"

    # ----------------------------------------------------------- R6-SHUF ----
    shuf = None
    shuf_path = ctx.study.results_dir / "r6_shuf.json"       # README 2.9 reuse: the recorded file
    if P["r6_shuf"] and not P["r6_shuf_retrain"]:
        # README 2.9 amendment 1: R6-SHUF is not rerun; its recorded file is read (never rewritten)
        if shuf_path.exists():
            shuf = json.loads(shuf_path.read_text(encoding="utf-8"))
            ctx.log(f"R6-SHUF: recorded ({shuf.get('label')}), not rerun")
    elif P["r6_shuf"]:
        rec6 = r6shuf.check_r6(r6_path)
        rec5 = r6shuf.check_nomnu(nomnu_path)
        keys = ("r6_retrain", "r6_nomnu_retrain", "r6_shuf", "r6_shuf_seeds", "r6_shuf_s_max", "r6_shuf_e_min",
                "r6_shuf_band", "r6_shuf_gate", "r6_shuf_seed_offsets", "r6_shuf_prior", "r6_shuf_knn_k",
                "r6_n", "r6_estimate")
        settings = {k: P[k] for k in keys}
        settings["gate_low"] = r6shuf.low_gate(P["r6_gate"], P["r6_shuf_gate"])
        six = r4["full_space"]["parameters"] if fs_ok else []
        short = [n.split("--")[-1] for n in six]
        if not (rec6["ok"] and rec5["ok"]):
            res = {"status": "not run (R6 or R6-NOMNU record not reusable)"}
        elif not fs_ok or r6shuf.MNU not in short:
            res = {"status": "not run (no full-space parameter set with mnu)"}
        elif rec6.get("parameters") != short or rec5.get("parameters") != short:
            res = {"status": "not run (parameter set differs from recorded R6 or R6-NOMNU)"}
        elif not gate:                   # README 2.8 rule 1 (as R6: the flows are then not run)
            res = {"status": "not run (R1 gate failed)"}
        else:
            # the 6-D arrays exactly as R6 exported them; DES/CMB and the mnu column by name
            arrays = r6flow.columns(chains, formats, six)
            cfg = r6shuf.config(short, P["r6_shuf_seeds"], P["r6_n"], P["r6_estimate"], P["r6_gate"],
                                P["r6_shuf_gate"], P["r6_shuf_seed_offsets"], P["r6_shuf_prior"],
                                P["r6_shuf_knn_k"])
            ctx.log("R6-SHUF: low-shift gate, then (S), (P), (SS), determinism and kNN (about 4 hours)")
            res = r6flow.run_jobs(arrays, cfg, ctx.log, functools.partial(r6shuf.plan, expected=(rec6, rec5)))
        shuf = r6shuf.assemble(res, rec6, rec5, bool(gate), P["r6_shuf_seeds"], P["r6_shuf_e_min"],
                               P["r6_shuf_s_max"], P["r6_shuf_band"], P["r6_shuf_gate"], settings)
        shuf["parameters"] = short
        ctx.log(f"R6-SHUF: {shuf['label']} ({shuf['reason']})")
        ctx.save("r6_shuf", shuf)
        shuf_path = ctx.results / "r6_shuf.json"

    # ----------------------------------------------------------- R6-SHUF-KA ----
    ka = None
    if P["r6_ka"]:
        import flowshift                 # numpy/scipy helpers only (ka_exact); no TensorFlow at module level
        rec6 = r6shuf.check_r6(r6_path)
        recs = r6ka.check_shuf(shuf_path)
        keys = ("r6_ka", "r6_ka_seeds", "r6_ka_family", "r6_ka_exact", "r6_ka_seed_offsets", "r6_shuf_e_min",
                "r6_shuf_s_max", "r6_shuf_band", "r6_n", "r6_estimate", "r6_retrain", "r6_nomnu_retrain",
                "r6_shuf_retrain")
        settings = {k: P[k] for k in keys}
        exact = r6ka.exact_values(P["r6_ka_family"], flowshift)
        ctx.log(f"R6-SHUF-KA: exact n6 {exact['n6']:.4f}, nS {exact['S']:.4f}, n5 {exact['n5']:.4f}, "
                f"phi {exact['phi']:.4f}")
        if not (rec6["ok"] and recs["ok"]):
            res = {"status": "not run (R6 or R6-SHUF record not reusable)"}
        elif not r6ka.exact_check(exact, P["r6_ka_exact"])["ok"]:
            res = {"status": "not run (a recomputed exact value differs from the registered one)"}
        else:
            cfg = r6ka.config(P["r6_ka_seeds"], P["r6_n"], P["r6_estimate"], P["r6_ka_family"],
                              P["r6_ka_seed_offsets"])
            ctx.log(f"R6-SHUF-KA: {3 * len(P['r6_ka_seeds'])} flows on the synthetic family (about 6-7 hours)")
            # the input array only keys the job folder (the 'ka' jobs draw their own rows)
            res = r6flow.run_jobs({"ka": np.zeros(1)}, cfg, ctx.log,
                                  functools.partial(r6ka.plan, expected=(rec6, recs)))
        ka = r6ka.assemble(res, rec6, recs, exact, P["r6_ka_exact"], P["r6_ka_seeds"], P["r6_shuf_e_min"],
                           P["r6_shuf_s_max"], P["r6_shuf_band"], settings)
        ctx.log(f"R6-SHUF-KA: {ka['label']} ({ka['reason']}); qualifier: {ka['summary'].get('qualifier')}")
        ctx.save("r6_ka", ka)
    elif (ctx.study.results_dir / "r6_ka.json").exists():
        # a run without r6_ka keeps the recorded R6-SHUF-KA summary (the file is read, never rewritten)
        ka = json.loads((ctx.study.results_dir / "r6_ka.json").read_text(encoding="utf-8"))

    # ----------------------------------------------------------- R6-SHUF-KA2 ----
    ka2 = None
    if P["r6_ka2"]:
        import flowshift                 # numpy/scipy helpers only (sur_exact); no TensorFlow at module level
        rec6 = r6shuf.check_r6(r6_path)
        recs = r6ka2.check_shuf(shuf_path)
        rec_ka = r6ka2.check_ka(ctx.study.results_dir / "r6_ka.json")
        sur = r6ka2.load_surrogate(ctx.study.path / P["r6_ka2_file"], P["r6_ka2_sha256"])
        keys = ("r6_ka2", "r6_ka2_seeds", "r6_ka2_file", "r6_ka2_sha256", "r6_ka2_exact", "r6_ka2_seed_offsets",
                "r6_shuf_e_min", "r6_shuf_s_max", "r6_shuf_band", "r6_n", "r6_estimate", "r6_retrain",
                "r6_nomnu_retrain", "r6_shuf_retrain", "r6_ka")
        settings = {k: P[k] for k in keys}
        exact = None
        if sur["ok"] and rec6["ok"] and recs["ok"]:      # the records first: the exact values take minutes
            exact = r6ka2.exact_values(sur, flowshift)
            ctx.log(f"R6-SHUF-KA2: exact n6 {exact['n6']:.4f}, nS {exact['S']:.4f}, n5 {exact['n5']:.4f}, "
                    f"phi {exact['phi']:.4f}")
        if not sur["ok"]:
            res = {"status": f"not run ({sur['reason']})"}
        elif not (rec6["ok"] and recs["ok"]):
            res = {"status": "not run (R6 or R6-SHUF record not reusable)"}
        elif not r6ka2.exact_check(exact, P["r6_ka2_exact"])["ok"]:
            res = {"status": "not run (a recomputed exact value differs from the registered one)"}
        else:
            cfg = r6ka2.config(P["r6_ka2_seeds"], P["r6_n"], P["r6_estimate"], sur, P["r6_ka2_seed_offsets"])
            ctx.log(f"R6-SHUF-KA2: {3 * len(P['r6_ka2_seeds'])} flows on the surrogate (about 5-6.5 hours)")
            # the input array only keys the job folder (the 'ka2' jobs draw their own rows)
            res = r6flow.run_jobs({"ka2": np.zeros(1)}, cfg, ctx.log,
                                  functools.partial(r6ka2.plan, expected=(rec6, recs)))
        ka2 = r6ka2.assemble(res, rec6, recs, rec_ka, sur, exact, P["r6_ka2_exact"], P["r6_ka2_seeds"],
                             P["r6_shuf_e_min"], P["r6_shuf_s_max"], P["r6_shuf_band"], settings)
        ka2["data_flow_values"] = r6ka2.data_values(r6_path, shuf_path, nomnu_path)   # README 2.10, descriptive
        ctx.log(f"R6-SHUF-KA2: {ka2['label']} ({ka2['reason']}); qualifier: {ka2['summary'].get('qualifier')}; "
                f"comparison: {ka2['summary'].get('comparison')}")
        ctx.save("r6_ka2", ka2)
    elif (ctx.study.results_dir / "r6_ka2.json").exists():
        # a run without r6_ka2 keeps the recorded R6-SHUF-KA2 summary (the file is read, never rewritten)
        ka2 = json.loads((ctx.study.results_dir / "r6_ka2.json").read_text(encoding="utf-8"))

    # ----------------------------------------------------------- R6-SHUF-KA3-KNN ----
    ka3 = None
    if P["r6_ka3_knn"]:
        import flowshift                 # numpy/scipy helpers only (sur_sample, knn); no TensorFlow at module level
        sur3 = r6ka3.load(ctx.study.path / P["r6_ka2_file"], P["r6_ka2_sha256"])
        data3 = r6ka3.check_data_knn(shuf_path, P["r6_n"])
        ctx.log(f"R6-SHUF-KA3-KNN: kNN on P, E and E_D x {len(P['r6_ka3_knn_seeds'])} seeds (about 5 min)")
        ka3 = r6ka3.run(sur3, data3, P["r6_n"], P["r6_ka3_knn_seeds"], P["r6_ka3_knn_k"], P["r6_ka2_seed_offsets"],
                        P["r6_ka3_knn_des_range"], P["r6_ka3_knn_cmb_min"], P["r6_ka3_knn_accept_tol"], flowshift,
                        ctx.log)
        ka3["settings"] = {k: P[k] for k in P if (k.startswith("r6_ka3_knn") and not k.startswith("r6_ka3_knn2"))
                           or k in ("r6_ka2_file", "r6_ka2_sha256", "r6_ka2_seed_offsets", "r6_n")}
        ctx.log(f"R6-SHUF-KA3-KNN: {ka3['label']}")
        ctx.save("r6_ka3_knn", ka3)
    elif (ctx.study.results_dir / "r6_ka3_knn.json").exists():
        ka3 = json.loads((ctx.study.results_dir / "r6_ka3_knn.json").read_text(encoding="utf-8"))

    # ----------------------------------------------------------- R6-SHUF-KA3-KNN2 ----
    ka4 = None
    if P["r6_ka3_knn2"]:
        import flowshift                 # numpy/scipy helpers only (variant_difference, sur_sample, knn)
        sur4 = r6ka3.load(ctx.study.path / P["r6_ka2_file"], P["r6_ka2_sha256"])
        rec4 = r6ka4.check_record(shuf_path, P["r6_n"])
        if fs_ok:
            six = r4["full_space"]["parameters"]
            # the chains exactly as R6-SHUF exported them (r6flow.columns; columns in R6's order)
            chains4 = r6ka4.data_chains(r6flow.columns(chains, formats, six), [c.split("--")[-1] for c in six])
        else:
            chains4 = {"ok": False, "reason": "no full-space parameter set (DES or CMB chain not loaded)"}
        ctx.log("R6-SHUF-KA3-KNN2: kNN on the data, P, E, Pd and Ed x 20 seeds (about 100-110 min)")
        ka4 = r6ka4.run(sur4, chains4, rec4, P["r6_n"], r6ka4.seed_list(P["r6_ka3_knn2_seeds_data"]),
                        r6ka4.seed_list(P["r6_ka3_knn2_seeds_sur"]), P["r6_ka3_knn2_k"], P["r6_ka2_seed_offsets"],
                        P["r6_ka3_knn2_offsets"], P["r6_shuf_seed_offsets"], P["r6_shuf_prior"],
                        P["r6_ka3_knn_des_range"], P["r6_ka3_knn_cmb_min"], P["r6_ka3_knn2_c_min"], flowshift,
                        ctx.log)
        ka4["settings"] = {k: P[k] for k in P if k.startswith("r6_ka3_knn2")
                           or k in ("r6_ka2_file", "r6_ka2_sha256", "r6_ka2_seed_offsets", "r6_ka3_knn_des_range",
                                    "r6_ka3_knn_cmb_min", "r6_shuf_seed_offsets", "r6_shuf_prior", "r6_n")}
        ctx.log(f"R6-SHUF-KA3-KNN2: {ka4['summary']['status']}; decision: {ka4['summary']['decision']}")
        ctx.save("r6_ka3_knn2", ka4)
    elif (ctx.study.results_dir / "r6_ka3_knn2.json").exists():
        ka4 = json.loads((ctx.study.results_dir / "r6_ka3_knn2.json").read_text(encoding="utf-8"))

    return {"r1": {k: v.get("verdict") for k, v in r1.items() if isinstance(v, dict)},
            "r2": {t: r2[t]["verdict"] for t in ("1d", "2d") if t in r2},
            "r2_nsigma": {t: r2[t]["n_sigma"] for t in ("1d", "2d") if t in r2},
            "r3_nsigma": {t: r3[t]["n_sigma"] for t in ("1d", "2d") if t in r3},
            "r6": r6_summary,
            **({"r6_nomnu": nomnu["summary"]} if nomnu else {}),
            **({"r6_shuf": shuf["summary"]} if shuf else {}),
            **({"r6_ka": ka["summary"]} if ka else {}),
            **({"r6_ka2": ka2["summary"]} if ka2 else {}),
            **({"r6_ka3_knn": ka3["summary"]} if ka3 else {}),
            **({"r6_ka3_knn2": ka4["summary"]} if ka4 else {})}
