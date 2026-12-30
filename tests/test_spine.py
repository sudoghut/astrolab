"""Machine checks for the argument spine of the zero-assumption series (`spine/`, Lean 4 + Mathlib).

The spine states each chapter's chain of reasoning in Lean, in the order of the chapter: a step can use only
what was declared before it, and the final theorem of each chapter lists every hypothesis it still needs.
These tests:
1. build `spine/` with `lake build --wfail` in a build directory outside the project (Mathlib's 5-6 GB of
   compiled files must never sit in a synced folder): ASTROLAB_SPINE_BUILD, default ~/.cache/astrolab/spine;
2. run `spine/Audit.lean`: every declaration uses only Lean's three standard axioms (so no `sorry`, no new
   `axiom`), and print the final theorem's hypotheses;
3. check those hypotheses against the list the wiki's Lean appendix names, and the NUM bounds written in
   the Lean source against the study's results.

Skipped, never downloaded, when lake, the spine's toolchain or the Mathlib cache is missing in the build
directory (the user installs them once: see AGENTS.md, the Lean section).
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SPINE = ROOT / "spine"
BUILD = Path(os.environ.get("ASTROLAB_SPINE_BUILD", Path.home() / ".cache" / "astrolab" / "spine"))
SOURCES = ["lakefile.toml", "lean-toolchain", "lake-manifest.json", "Spine.lean", "Audit.lean"]
Z11_RESULTS = ROOT / "studies" / "014-z11-sky-geometry-and-time" / "results" / "aberration_loop.json"
Z11_WIKI = ROOT / "docs" / "wiki" / "Study-014-z11-sky-geometry-and-time.md"

Z12_RESULTS = ROOT / "studies" / "015-z12-solar-system-scale-and-gravity" / "results" / "orbits.json"
Z12_WIKI = ROOT / "docs" / "wiki" / "Study-015-z12-solar-system-scale-and-gravity.md"
# Hypotheses of Z12.scale, in order; the wiki's appendix names each (section 15.1).
Z12_HYPS = ["τ", "aE", "e", "T", "AU", "b", "GM", "hτ", "haE", "he", "hT", "hAU", "hb", "hGM"]

Z13_WIKI = ROOT / "docs" / "wiki" / "Study-016-z13-scale-of-time.md"
Z13_DIR = ROOT / "studies" / "016-z13-scale-of-time"
# Hypotheses of Z13.scale_of_time, in order; the wiki's appendix names each (section 15.1).
Z13_HYPS = ["a", "b", "U", "r", "rlo", "s₁", "s₂", "t", "t₀", "hb", "hab", "hU", "hrlo", "hlo", "hfree", "hclosed",
            "ht₀"]
Z13_THEOREMS = ("scale_of_time", "clock", "slope_up", "slope_down", "newer_poorer", "older_richer", "made_before",
                "clock_strictMono", "age_from_clock")

Z14_WIKI = ROOT / "docs" / "wiki" / "Study-017-z14-the-sun.md"
Z14_DIR = ROOT / "studies" / "017-z14-the-sun"
# Hypotheses of Z14.sun, in order; the wiki's appendix names each (section 15.1).
Z14_HYPS = ["F", "Flo", "α", "shi", "Imax", "σ", "T", "Tlab", "ε", "M", "Mhi", "L", "Llo", "E", "t", "GM", "GMhi", "R",
            "Rlo", "mdot", "hpos", "hF", "hshi", "hL", "hR", "hGM", "hM", "hdisc", "hthermal", "hgap", "hstore",
            "hfeed"]
Z14_THEOREMS = ("sun", "disc_integral", "mean_le_max", "mean_lower", "hotter", "store_lifetime", "infall_release_le",
                "infall_rate", "contraction_unbounded")

Z21_WIKI = ROOT / "docs" / "wiki" / "Study-018-z21-sphere-of-geometric-distances.md"
Z21_DIR = ROOT / "studies" / "018-z21-sphere-of-geometric-distances"
# Hypotheses of Z21.sphere, in order; the wiki's appendix names each (section 12.1).
Z21_HYPS = ["A", "d", "p", "x", "b", "c", "err", "ε", "Clo", "Chi", "R", "hA", "hp", "hx", "herr", "hClo", "hChi", "hlo",
            "hRtol"]
Z21_THEOREMS = ("sphere", "parallax_pos", "no_certain_negative", "weighted_mean_nonneg", "offset_le", "offset_ge",
                "true_parallax_bounds", "distance_bounds", "within_ratio", "sphere_radius", "finite_radius")

# Hypotheses of Z11.sun_distance, in order; the wiki's appendix names each (section 11.1).
Z11_HYPS = ["ScaleGood", "InstrumentSteady", "hscale", "hinst", "L", "P", "v", "K", "Pyr", "s", "D",
            "hrel", "hK", "hP", "hρ", "hid"]


def spine_available() -> str | None:
    if not shutil.which("lake") or not shutil.which("elan"):
        return "lake/elan not installed"
    want = (SPINE / "lean-toolchain").read_text(encoding="utf-8").strip()
    r = subprocess.run(["elan", "toolchain", "list"], capture_output=True, text=True)
    if want.split(":")[-1] not in r.stdout:
        return f"Lean toolchain {want} not installed (not downloading it)"
    if not (BUILD / ".lake" / "packages" / "mathlib" / ".lake" / "build").is_dir():
        return f"Mathlib cache not present in {BUILD} (not downloading it)"
    return None


def sync_sources() -> None:
    (BUILD / "Spine").mkdir(parents=True, exist_ok=True)
    for name in SOURCES:
        shutil.copy2(SPINE / name, BUILD / name)
    for f in (SPINE / "Spine").glob("*.lean"):
        shutil.copy2(f, BUILD / "Spine" / f.name)


def test_spine_sources_have_no_escape_hatches():
    for f in [SPINE / "Spine.lean", *sorted((SPINE / "Spine").glob("*.lean"))]:
        code = re.sub(r"/-.*?-/", "", f.read_text(encoding="utf-8"), flags=re.S)
        code = re.sub(r"--[^\n]*", "", code)
        for bad in ("sorry", "admit", "axiom ", "native_decide", "implemented_by", "extern"):
            assert bad not in code, f"{f.name} uses {bad.strip()}"


@pytest.fixture(scope="module")
def audit_output():
    reason = spine_available()
    if reason:
        pytest.skip(reason)
    sync_sources()
    r = subprocess.run(["lake", "build", "--wfail"], cwd=BUILD, capture_output=True, text=True, timeout=3600)
    assert r.returncode == 0, f"lake build --wfail failed:\n{r.stdout[-4000:]}\n{r.stderr[-2000:]}"
    a = subprocess.run(["lake", "env", "lean", "Audit.lean"], cwd=BUILD, capture_output=True, text=True,
                       timeout=1800)
    assert a.returncode == 0, f"audit failed:\n{a.stdout[-4000:]}\n{a.stderr[-2000:]}"
    return a.stdout


def test_spine_only_standard_axioms(audit_output):
    assert "AUDIT Spine.Z11:" in audit_output
    assert "AUDIT Spine.Z12:" in audit_output
    assert "AUDIT Spine.Z13:" in audit_output
    assert "AUDIT Spine.Z14:" in audit_output
    assert "AUDIT Spine.Z21:" in audit_output
    assert "non-standard axiom" not in audit_output


def test_z11_final_hypotheses_are_the_named_ones(audit_output):
    m = re.search(r"HYPS Z11\.sun_distance: \[(.*?)\]", audit_output)
    assert m, audit_output
    assert [h.strip() for h in m.group(1).split(",")] == Z11_HYPS


def test_z11_wiki_appendix_names_every_hypothesis():
    text = Z11_WIKI.read_text(encoding="utf-8")
    sec = text[text.index("## 11. Appendix"):text.index("## 12.")]
    for h in Z11_HYPS:
        assert f"`{h}`" in sec, f"wiki section 11 does not name the spine hypothesis {h}"
    for name in ("sun_distance", "data_choose", "speed_interval", "largest_tilt", "tan_sub_le",
                 "v_over_c_lt", "velocity_west_of_sun", "viewpoint_shift", "radial_part_averages_out"):
        assert f"`{name}`" in sec, f"wiki section 11 does not name the theorem {name}"
        assert re.search(rf"\btheorem {name}\b", (SPINE / "Spine" / "Z11.lean").read_text(encoding="utf-8"))


def test_z11_phase_bounds_match_results():
    """PhaseData in Z11.lean: -89.78 <= a <= -89.75, 0.44 <= sigma <= 0.45, f <= 3.85 (f the difference between
    the two Sun sources)."""
    src = (SPINE / "Spine" / "Z11.lean").read_text(encoding="utf-8")
    for frag in ("ha_lo : -89.78 ≤ a", "ha_hi : a ≤ -89.75", "hσ0 : 0.44 ≤ σ", "hσ : σ ≤ 0.45", "hf : f ≤ 3.85"):
        assert frag in src, frag
    p = json.loads(Z11_RESULTS.read_text(encoding="utf-8"))["push_vs_sun"]
    a, s = p["angle_deg"], p["sigma_angle_deg"]
    f = abs(p["uniform_sun_from_equinox"]["angle_deg"] - a)
    assert -89.78 <= a <= -89.75 and 0.44 <= s <= 0.45 and 0 <= f <= 3.85


def test_z11_loop_bounds_match_results():
    """LoopData: kappa between 14.95 and 25.17 arcsec, the S3 statement."""
    src = (SPINE / "Spine" / "Z11.lean").read_text(encoding="utf-8")
    assert "arcsec 14.95 ≤ κ ∧ κ ≤ arcsec 25.17" in src
    r = json.loads(Z11_RESULTS.read_text(encoding="utf-8"))
    assert r["kappa_lo"] >= 14.95 and r["kappa_hi"] <= 25.17


def test_z12_final_hypotheses_are_the_named_ones(audit_output):
    m = re.search(r"HYPS Z12\.scale: \[(.*?)\]", audit_output)
    assert m, audit_output
    assert [h.strip() for h in m.group(1).split(",")] == Z12_HYPS


def test_z12_wiki_appendix_names_every_hypothesis():
    text = Z12_WIKI.read_text(encoding="utf-8")
    sec = text[text.index("### 15.1"):text.index("## 16.")]
    for h in Z12_HYPS[7:]:
        assert f"`{h}`" in sec, f"wiki section 15.1 does not name the spine hypothesis {h}"
    for name in ("scale", "circular_rate", "rate_ratio", "light_time", "au_interval", "inside_z11", "sun_gm"):
        assert f"`{name}`" in sec, f"wiki section 15.1 does not name the theorem {name}"
        assert re.search(rf"\btheorem {name}\b", (SPINE / "Spine" / "Z12.lean").read_text(encoding="utf-8"))


def test_z12_bounds_match_results():
    """The intervals Z12.lean assumes (tau, a_E, e) contain the study's stated intervals, and the derived bounds
    (T, AU, GM) contain the study's."""
    src = (SPINE / "Spine" / "Z12.lean").read_text(encoding="utf-8")
    for frag in ("0.005152550 ≤ τ ∧ τ ≤ 0.005905184", "1.00001299 ≤ aE ∧ aE ≤ 1.00001383",
                 "0.016711 ≤ e ∧ e ≤ 0.016713", "445.186 ≤ T ∧ T ≤ 510.216", "133.4e6 ≤ AU ∧ AU ≤ 153.0e6"):
        assert frag in src, frag
    r = json.loads(Z12_RESULTS.read_text(encoding="utf-8"))
    tau = r["parameters"]["tau"]
    assert 0.005152550 <= tau["lo"] + 1e-9 and tau["hi"] <= 0.005905184 + 1e-9
    s3 = r["S3"]
    for key, lo, hi in (("a_E", 1.00001299, 1.00001383), ("e_E", 0.016711, 0.016713)):
        v, sg = s3["primary"][key], s3["sigma"][key]
        d = max(abs(x[key] - v) for x in s3["by_variant"].values())
        assert lo <= v - 5 * sg - d and v + 5 * sg + d <= hi, key
    assert 445.186 <= r["S4"]["T_lo_s"] and r["S4"]["T_hi_s"] <= 510.216
    assert 133.4e6 <= r["S4"]["AU_lo_km"] and r["S4"]["AU_hi_km"] <= 153.0e6
    assert 9.4e10 <= r["S5"]["GM_lo"] and r["S5"]["GM_hi"] <= 1.42e11


def test_z13_final_hypotheses_are_the_named_ones(audit_output):
    m = re.search(r"HYPS Z13\.scale_of_time: \[(.*?)\]", audit_output)
    assert m, audit_output
    assert [h.strip() for h in m.group(1).split(",")] == Z13_HYPS


def test_z13_wiki_appendix_names_every_hypothesis():
    text = Z13_WIKI.read_text(encoding="utf-8")
    sec = text[text.index("### 15.1"):text.index("## 16.")]
    for h in Z13_HYPS[9:]:
        assert f"`{h}`" in sec, f"wiki section 15.1 does not name the spine hypothesis {h}"
    src = (SPINE / "Spine" / "Z13.lean").read_text(encoding="utf-8")
    for name in Z13_THEOREMS:
        assert f"`{name}`" in sec, f"wiki section 15.1 does not name the theorem {name}"
        assert re.search(rf"\b(theorem|def) {name}\b", src)


def test_z13_spine_formulas_are_the_studys():
    """The s* and the clock that Z13.lean proves things about are the ones run.py computes with."""
    import importlib.util
    import math
    spec = importlib.util.spec_from_file_location("z13_clocks_spine", Z13_DIR / "z13_clocks.py")
    C = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(C)
    a, b, U = C.lam(703.81), C.lam(4468.3), 137.8288
    for r in (0.5, 0.6246, 0.62):
        assert math.isclose(C.s_star(r, a, b, U), math.log(r * U * b / a) / (a - b), rel_tol=1e-12)
    for t in (100.0, 4565.0):
        clock = math.expm1(a * t) / math.expm1(b * t)
        assert math.isclose(C.radiogenic_ratio(t, a, b, U) * U, clock, rel_tol=1e-12)
    src = (SPINE / "Spine" / "Z13.lean").read_text(encoding="utf-8")
    assert "log (rlo * U * b / a) / (a - b) ≤ s₂ ∧ t₀ ≤ t" in src


def test_z14_final_hypotheses_are_the_named_ones(audit_output):
    m = re.search(r"HYPS Z14\.sun: \[(.*?)\]", audit_output, flags=re.S)
    assert m, audit_output
    assert [h.strip() for h in m.group(1).split(",")] == Z14_HYPS


def test_z14_wiki_appendix_names_every_hypothesis():
    text = Z14_WIKI.read_text(encoding="utf-8")
    sec = text[text.index("### 15.1"):text.index("## 16.")]
    for h in Z14_HYPS[20:]:
        assert f"`{h}`" in sec, f"wiki section 15.1 does not name the spine hypothesis {h}"
    src = (SPINE / "Spine" / "Z14.lean").read_text(encoding="utf-8")
    for name in Z14_THEOREMS:
        assert f"`{name}`" in sec, f"wiki section 15.1 does not name the theorem {name}"
        assert re.search(rf"\btheorem {name}\b", src)


def test_z14_spine_formulas_are_the_studys():
    """The bounds Z14.sun proves (mean intensity Flo / (pi shi^2) against sigma Tlab^4 / pi, eps Mhi / Llo,
    Llo Rlo / GMhi) are the ones run.py states, and the measured gap hgap holds for the study's numbers."""
    import math
    r = json.loads((Z14_DIR / "results" / "sun.json").read_text(encoding="utf-8"))
    sigma = 5.670374419e-8
    shi = math.sin(math.radians(r["alpha_arcsec"][1] / 3600))
    i_lo = r["F"][0] / (math.pi * shi ** 2)
    assert math.isclose(i_lo, r["intensity_lo"], rel_tol=1e-9)
    i_lab = sigma * r["params"]["t_lab"] ** 4 / math.pi
    assert math.isclose(i_lab, r["intensity_lab"], rel_tol=1e-9)
    assert i_lab < i_lo and r["hotter"] is True
    assert math.isclose(r["params"]["eps_chem"] * r["m_kg"][1] / r["L_iso"][0], r["t_chem_s"], rel_tol=1e-9)
    assert math.isclose(r["L_iso"][0] * r["R_m"][0] / r["gm"][1], r["mdot"], rel_tol=1e-9)
    src = (SPINE / "Spine" / "Z14.lean").read_text(encoding="utf-8")
    assert "Tlab < T ∧ t ≤ ε * Mhi / Llo ∧ Llo * Rlo / GMhi ≤ mdot" in src


def test_z21_final_hypotheses_are_the_named_ones(audit_output):
    m = re.search(r"HYPS Z21\.sphere: \[(.*?)\]", audit_output, flags=re.S)
    assert m, audit_output
    assert [h.strip() for h in m.group(1).split(",")] == Z21_HYPS


def test_z21_wiki_appendix_names_every_hypothesis():
    text = Z21_WIKI.read_text(encoding="utf-8")
    sec = text[text.index("### 12.1"):text.index("## 13.")]
    for h in Z21_HYPS[11:]:
        assert f"`{h}`" in sec, f"wiki section 12.1 does not name the spine hypothesis {h}"
    src = (SPINE / "Spine" / "Z21.lean").read_text(encoding="utf-8")
    for name in Z21_THEOREMS:
        assert f"`{name}`" in sec, f"wiki section 12.1 does not name the theorem {name}"
        assert re.search(rf"\btheorem {name}\b", src)


def test_z21_spine_formulas_are_the_studys():
    """The interval and radius formulas Z21 proves are the ones run.py applies: Proxima's interval is
    x - b - Chi - eps .. x - b - Clo + eps with eps = k u sigma + delta_c, and the sphere radius is 2(R-1)/((R+1)W)."""
    import math
    o = json.loads((Z21_DIR / "results" / "offset.json").read_text(encoding="utf-8"))
    pr = json.loads((Z21_DIR / "results" / "proxima.json").read_text(encoding="utf-8"))
    k, dc = o["params"]["k"], o["params"]["delta_c"]
    row = pr["row"]
    eps = k * o["u"] * row["eplx"] + dc
    assert math.isclose(pr["plx"][0], row["plx"] - row["tpb"] - o["C"][1] - eps, rel_tol=1e-12)
    assert math.isclose(pr["plx"][1], row["plx"] - row["tpb"] - o["C"][0] + eps, rel_tol=1e-12)
    smp = json.loads((Z21_DIR / "results" / "sample.json").read_text(encoding="utf-8"))
    for r in smp["sphere_by_g"]:
        w = r["W_med_mas"]
        assert math.isclose(r["D_1.1_pc"], 2000 * (1.1 - 1) / ((1.1 + 1) * w), rel_tol=1e-12)
        assert math.isclose(r["D_inf_pc"], 2000 / w, rel_tol=1e-12)
    src = (SPINE / "Spine" / "Z21.lean").read_text(encoding="utf-8")
    assert "D ≤ 2 * (R - 1) / ((R + 1) * W)" in src
    assert "x - b - Chi - ε ≤ p ∧ p ≤ x - b - Clo + ε" in src
