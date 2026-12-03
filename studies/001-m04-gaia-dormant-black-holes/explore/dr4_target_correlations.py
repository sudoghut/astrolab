"""Exploration (T-077 design): the raw DR4 orbit rows of BH1, BH2, BH3 (solution type, subtype, bit_index, the
length of `correlations` and which *_error columns are finite), to fix the Campbell parameter order per type.

Run: python -m astrolab explore 001 --tag dr4-target-corr --script explore/dr4_target_correlations.py
Output: explore/<date>-dr4-target-corr/ (not committed). Never touches results/. One query of 3-4 rows.
"""
import numpy as np

IDS = [4373465352415301632, 5870569352746779008, 4318465066420528000]   # BH1, BH2, BH3 (resolved directly)
PARAMS = ["ra", "dec", "parallax", "pmra", "pmdec", "semi_major_axis", "arg_periastron", "pos_ascending_node",
          "inclination", "semi_amplitude_primary", "center_of_mass_velocity", "eccentricity", "period", "t_periastron"]


def main(ctx):
    cols = ", ".join(["source_id", "solution_type", "subtype", "bit_index", "correlations"]
                     + [f"{p}_error" for p in PARAMS])
    df = ctx.tap(f"SELECT {cols} FROM gaiadr4.nss_two_body_orbit WHERE source_id IN "
                 f"({', '.join(str(i) for i in IDS)})", label="BH orbit rows (DR4, raw)", max_rows=20)
    out = []
    for r in df.itertuples():
        corr = np.asarray(r.correlations, dtype=float) if r.correlations is not None else np.array([])
        fin = [p for p in PARAMS if np.isfinite(getattr(r, f"{p}_error"))]
        n_corr, n_fin = len(corr), int(np.isfinite(corr).sum())
        m = len(fin)
        out.append({"source_id": str(r.source_id), "solution_type": r.solution_type, "subtype": r.subtype,
                    "bit_index": int(r.bit_index), "bits_set": int(bin(int(r.bit_index)).count("1")),
                    "corr_len": n_corr, "corr_finite": n_fin, "finite_error_params": fin, "n_finite_errors": m,
                    "expected_pairs": m * (m - 1) // 2, "corr_type": type(r.correlations).__name__})
    ctx.save("rows", {"rows": out})
    for o in out:
        ctx.log(str(o))
