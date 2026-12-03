"""Offline test of run.dr4_criteria (the DR4 glue) on synthetic DR4-shaped data (design plan 008)."""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
_spec = importlib.util.spec_from_file_location("m04_run_for_tests", HERE / "run.py")
run = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run)
import selection as sel  # noqa: E402

BH1, BH2, BH3 = (run.TARGETS[n]["gaia_dr3"] for n in ("Gaia BH1", "Gaia BH2", "Gaia BH3"))
NEW = 1234567890123456789


def solution(sid, **kw):
    s = dict(source_id=sid, nss_solution_type="Orbital", significance=40.0, goodness_of_fit=0.2, period=300.0,
             period_error=1.0, parallax=2.0, parallax_error=0.05, eccentricity=0.2, a_thiele_innes=5.0,
             b_thiele_innes=0.5, f_thiele_innes=-0.5, g_thiele_innes=5.0, rv_amplitude_robust=np.nan,
             mass_flame=1.0, radius_flame=1.0, phot_g_mean_mag=12.0, bp_rp=0.8)
    s.update(kw)
    return s


def build(tmp_path):
    ns, _ = run.ns_table()
    ns_ids = [int(i) for i in ns.gaia_dr3]
    surv = [9000000000000000001, 9000000000000000003, 9000000000000000005, 9000000000000000007]  # 19 digits
    ref = pd.DataFrame({
        "source_id": [str(i) for i in surv] + [str(BH1)],
        "known": [False] * 4 + [True], "vetoed": [False] * 5, "literature": [""] * 5,
        "period": [300.0, 300.0, 300.0, 300.0, 185.6], "period_error": [2.0] * 5,
        "m1_used": [1.0] * 5, "a0_mas": [1.0] * 5,
        "nss_solution_type": ["Orbital"] * 5, "significance": [30.0] * 5})
    d = tmp_path / "dr3"
    d.mkdir()
    (d / "bh_candidates.json").write_text(ref.to_json(orient="columns"), encoding="utf-8")

    ids = [BH1, BH2, BH3] + ns_ids + surv
    dr4 = {i: i for i in ids}
    dr4[surv[3]] = None                    # the fourth survivor does not resolve
    res = pd.DataFrame({"dr3_id": pd.array(ids, dtype="int64"), "dr4_id": pd.array([dr4[i] for i in ids], dtype="Int64"),
                        "reason": ["" if dr4[i] else "offset" for i in ids]})

    rows = [solution(BH1), solution(BH2, nss_solution_type="AstroSpectroSB1")]       # BH3: no solution
    rows += [solution(i) for i in ns_ids[:18]]                                         # 3 NS without solution
    rows += [solution(surv[0]),                                                        # persists
             solution(surv[1], nss_solution_type="OrbitalAlternative"),                # type-vetoed
             solution(surv[2], period=400.0)]                                          # period-changed
    rows += [solution(NEW, a_thiele_innes=20.0, g_thiele_innes=20.0)]                  # new S3 candidate
    sol = sel.apply_vetoes(pd.DataFrame(rows), run.PARAMS["unvalidated_types"], 0.5, run.RELEASES["dr4"]["rv_veto"])
    _, a0, fm = sel.solution_m2(sol, 1.0)
    sol["a0_mas"], sol["f_m"] = a0, fm
    screen = pd.DataFrame({"source_id": pd.array([surv[0], NEW], dtype="int64"), "m2": [5.0, 40.0]})
    recs = [{"name": n, "status": "computed", "evaluable": False} for n in run.TARGETS]
    return d, res, sol, recs, screen


def test_dr4_criteria_on_synthetic_release(tmp_path):
    d, res, sol, recs, screen = build(tmp_path)
    params = dict(run.PARAMS, release="dr4")
    out, f_rows, new_rows = run.dr4_criteria(params, run.release_constants("dr4"), res, sol, recs, screen, 2, d, sol, len(sol))

    labels = {r["source_id"]: r["label"] for r in f_rows}
    assert labels == {"9000000000000000001": "persists", "9000000000000000003": "type-vetoed",
                      "9000000000000000005": "period-changed", "9000000000000000007": "unresolved"}
    assert out["F"]["n"] == 4 and sum(out["F"]["counts"].values()) == 4

    assert out["S1"]["n_evaluable"] == 2 and out["S1"]["verdict"] == "pass"          # BH3 missing: not counted
    assert out["S2"]["n_eval"] == 18 and out["S2"]["catalogue_recall"] == "18/21"
    assert out["S2"]["verdict"] == "pass"
    assert out["V"]["n_counted"] == 20 and out["V"]["verdict"] == "pass"
    assert str(BH3) in out["V"]["without_solution_or_unresolved"]
    assert all(r["verdict"] == "not evaluable" for r in out["R"].values())
    assert out["S3"]["n_new"] == 1 and out["S3"]["_ids"] == [str(NEW)] and len(new_rows) == 1
    assert int(new_rows.source_id.iloc[0]) == NEW
    assert out["resolution"]["unresolved"] == 1


def test_dr4_criteria_s3_stop_rule_and_no_screen(tmp_path):
    d, res, sol, recs, screen = build(tmp_path)
    params = dict(run.PARAMS, release="dr4")
    out, _, new_rows = run.dr4_criteria(params, run.release_constants("dr4"), res, sol, recs, screen, 2, d, None, 60000)
    assert out["S3"]["verdict"] == "not evaluable" and len(new_rows) == 0
    out, _, _ = run.dr4_criteria(params, run.release_constants("dr4"), res, sol, recs, None, 60000, d, None, 0)
    assert out["S1"]["verdict"] == "fail" and out["S3"]["verdict"] == "not evaluable"
    assert out["S2"]["verdict"] == "pass"                                                 # independent of the screen


def test_outputs_list_covers_every_saved_name():
    import re
    src = (HERE / "run.py").read_text(encoding="utf-8")
    assigned = set(re.findall(r'(?<![A-Za-z_])out\["([a-z0-9_]+)"\]', src))
    assert assigned <= set(run.OUTPUTS)


class FakeCtx:
    """tap() answers from canned frames keyed by a substring of the query; records every query."""
    def __init__(self, answers):
        self.answers, self.queries = answers, []

    def tap(self, adql, *a, **k):
        self.queries.append(adql)
        for key, df in self.answers.items():
            if key in adql:
                return df.copy()
        raise AssertionError(f"unexpected query: {adql[:120]}")


def test_fetch_solutions_empty_is_typed_and_concat_keeps_ids_exact():
    empty = run.fetch_solutions(FakeCtx({}), "gaiadr4", "Gaia DR4", [], "x", optional=set())
    assert empty.source_id.dtype == "int64" and len(empty) == 0
    more = pd.DataFrame([solution(NEW)])
    both = pd.concat([empty, more], ignore_index=True)
    assert int(both.source_id.iloc[0]) == NEW


def test_fetch_solutions_keeps_same_type_solutions_and_blanks_doubled_flame():
    rows = pd.DataFrame([solution(NEW, period=300.0), solution(NEW, period=600.0, significance=10.0),
                         solution(BH1, mass_flame=1.0), solution(BH1, mass_flame=2.0)])   # BH1: doubled join row
    df = run.fetch_solutions(FakeCtx({"nss_two_body_orbit": rows}), "gaiadr4", "Gaia DR4", [NEW, BH1], "x")
    assert (df.source_id == NEW).sum() == 2                      # both Orbital solutions kept for R-sel
    b = df[df.source_id == BH1]
    assert len(b) == 1 and np.isnan(b.mass_flame.iloc[0]) and df.attrs["ambiguous_flame_sources"] == 1
    prim = sel.primary_solutions(df, run.PARAMS["unvalidated_types"], run.ASTROMETRIC_TYPES["dr4"])
    assert prim[prim.source_id == NEW].period.iloc[0] == 300.0   # R-sel, not row order


def test_available_columns_stops_when_metadata_lookup_fails():
    import pytest
    meta = pd.DataFrame({"table_name": ["gaiadr4.gaia_source"], "column_name": ["source_id"]})
    with pytest.raises(SystemExit, match="metadata lookup failed"):
        run.available_columns(FakeCtx({"tap_schema": meta}), "gaiadr4", "Gaia DR4")
    rows = [(f"gaiadr4.{tb}", c) for tb, cols in run.core_columns("dr4").items() for c in cols]
    assert ("gaiadr4.ap_xp", "source_id") in rows and ("gaiadr4.nss_two_body_orbit", "solution_type") in rows
    base = pd.DataFrame(rows + [("gaiadr4.ap_xp", "MASS_FLAME")], columns=["table_name", "column_name"])
    # DR4: the RV amplitude lives in all_source_rvs (2026-12-03); in gaia_source only it is not found: stop
    with pytest.raises(SystemExit, match="all_source_rvs.rv_amplitude_robust"):
        run.available_columns(FakeCtx({"tap_schema": pd.concat([base, pd.DataFrame(
            [("gaiadr4.gaia_source", "rv_amplitude_robust")], columns=base.columns)])}), "gaiadr4", "Gaia DR4")
    meta = pd.concat([base, pd.DataFrame([("gaiadr4.all_source_rvs", "rv_amplitude_robust")], columns=base.columns)])
    assert run.available_columns(FakeCtx({"tap_schema": meta}), "gaiadr4", "Gaia DR4") == {"rv_amplitude_robust",
                                                                                           "mass_flame"}
    for col in ("period_error", "semi_major_axis", "gof"):  # a needed NSS column missing: stop
        with pytest.raises(SystemExit, match=col):
            run.available_columns(FakeCtx({"tap_schema": meta[meta.column_name != col]}), "gaiadr4", "Gaia DR4")


def test_screen_selects_only_available_flame_columns():
    from screen import screen_adql
    q = screen_adql("dr4", flame=["mass_flame"])
    assert "ap.mass_flame " in q and "mass_flame_lower" not in q and "gaiadr4.ap_xp AS ap" in q
    assert "ap_xp" not in screen_adql("dr4", flame=[])
    assert "gaiadr3.astrophysical_parameters AS ap" in screen_adql("dr3")


def test_run_screen_collapses_doubled_flame_join():
    class Ctx(FakeCtx):
        def count(self, q):
            return 2
        def log(self, m):
            pass
    base = dict(source_id=NEW, nss_solution_type="Orbital", period=300.0, period_error=1.0, eccentricity=0.2,
                parallax=2.0, parallax_error=0.05, significance=40.0, goodness_of_fit=0.1, flags=0, a0_mas=5.0,
                f_m=1.0, ra=1.0, dec=1.0, l=1.0, b=1.0, phot_g_mean_mag=12.0, bp_rp=0.8, ruwe=1.0,
                mass_flame=1.0, mass_flame_lower=0.9, mass_flame_upper=1.1, radius_flame=1.0)
    rows = pd.DataFrame([base, dict(base, mass_flame=2.0), dict(base, source_id=BH1, period=185.0)])
    df, n = run.run_screen(Ctx({"WHERE q.f_m": rows}), run.PARAMS, "gaiadr4", "Gaia DR4", "dr4")
    assert n == 2 and len(df) == 2 and df.attrs["ambiguous_flame_sources"] == 1
    assert np.isnan(df[df.source_id == NEW].mass_flame.iloc[0]) and df[df.source_id == NEW].m1_used.iloc[0] == 1.0


def test_screen_adql_partial_flame_list_is_well_formed():
    from screen import screen_adql
    q = screen_adql("dr4", flame=["mass_flame", "radius_flame"])
    assert "g.ruwe, ap.mass_flame, ap.radius_flame FROM" in q and "mass_flame_upper" not in q


def _res_one_unresolved():
    ref = pd.DataFrame({"source_id": [NEW], "ra": [10.0], "dec": [0.0], "phot_g_mean_mag": [12.0]})
    return ref


def test_neighbourhood_metadata_cases(tmp_path):
    import json as _json
    import pytest
    nbs = run.RELEASES["dr4"]["neighbourhood"]

    class Ctx(FakeCtx):
        def log(self, m):
            pass

    # declared none: no lookup at all
    assert run.check_neighbourhood(Ctx({}), "gaiadr4", "Gaia DR4", None) is None
    # metadata unavailable: stop
    with pytest.raises(SystemExit, match="metadata unavailable"):
        run.check_neighbourhood(Ctx({"tap_schema.tables": pd.DataFrame({"table_name": []})}), "gaiadr4", "Gaia DR4", nbs)
    # configured table not listed (e.g. a different name): stop, never a silent fallback
    with pytest.raises(SystemExit, match="not in TAP_SCHEMA"):
        run.check_neighbourhood(Ctx({"tap_schema.tables": pd.DataFrame({"table_name": ["gaiadr4.gaia_source"]})}),
                                "gaiadr4", "Gaia DR4", nbs)
    # listed but columns differ: stop
    with pytest.raises(SystemExit, match="lacks"):
        run.check_neighbourhood(Ctx({"tap_schema.tables": pd.DataFrame({"table_name": ["gaiadr4.dr3_neighbourhood"]}),
                                     "tap_schema.columns": pd.DataFrame({"column_name": ["a", "b", "angular_distance"]})}),
                                "gaiadr4", "Gaia DR4", nbs)
    # listed and matching (qualified, upper-case names)
    ok = run.check_neighbourhood(Ctx({"tap_schema.tables": pd.DataFrame({"table_name": ["gaiadr4.dr3_neighbourhood"]}),
                                      "tap_schema.columns": pd.DataFrame({"column_name": [
                                          "gaiadr4.dr3_neighbourhood.DR3_SOURCE_ID", "SOURCE_ID", "ANGULAR_DISTANCE"]})}),
                                 "gaiadr4", "Gaia DR4", nbs)
    assert ok == nbs

    d = tmp_path / "dr3"
    d.mkdir()
    (d / "reference_ids.json").write_text(_json.dumps({"source_id": [str(NEW)], "ra": [10.0], "dec": [0.0],
                                                       "phot_g_mean_mag": [12.0]}), encoding="utf-8")
    empty_gs = pd.DataFrame({"source_id": pd.Series(dtype="int64"), "ra": [], "dec": [], "pmra": [], "pmdec": [],
                             "phot_g_mean_mag": []})
    rel = run.release_constants("dr4")
    res = run.resolve_dr3_ids(Ctx({"FROM gaiadr4.gaia_source": empty_gs}), "gaiadr4", "Gaia DR4", rel, d, None)
    assert "direct-id resolution only" in res.attrs["neighbourhood"] and res.dr4_id.isna().all()
    nb = pd.DataFrame({"old_id": [NEW], "new_id": [NEW + 2], "dist": [50.0]})
    found_new = pd.DataFrame({"source_id": [NEW + 2], "ra": [10.0], "dec": [0.0], "pmra": [0.0], "pmdec": [0.0],
                              "phot_g_mean_mag": [12.0]})
    ctx = Ctx({"FROM gaiadr4.dr3_neighbourhood": nb, f"IN ({NEW + 2})": found_new, "FROM gaiadr4.gaia_source": empty_gs})
    res = run.resolve_dr3_ids(ctx, "gaiadr4", "Gaia DR4", rel, d, nbs)
    assert int(res.dr4_id.iloc[0]) == NEW + 2 and res.reason.iloc[0] == "neighbourhood"
    assert not any("tap_schema" in q for q in ctx.queries)     # no metadata lookups after source-level data


def test_dr3_types_unaffected_by_dr4_setting():
    import screen
    old = screen.ASTROMETRIC_TYPES["dr4"]
    try:
        screen.ASTROMETRIC_TYPES["dr4"] = ("Orbital",)
        assert "'OrbitalAlternative'" in screen.mass_function_subquery("dr3")
        assert "'OrbitalAlternative'" not in screen.mass_function_subquery("dr4")
    finally:
        screen.ASTROMETRIC_TYPES["dr4"] = old


def test_dr3_orbit_queries_unchanged_by_the_dr4_view():
    """The DR4 view must not change a DR3 query (DR3 cache keys and results/dr3 stay valid)."""
    from screen import mass_function_subquery, orbit_from
    assert orbit_from("dr3") == "gaiadr3.nss_two_body_orbit"
    q = mass_function_subquery("dr3")
    assert "FROM gaiadr3.nss_two_body_orbit WHERE nss_solution_type IN (" in q and "RADIANS" not in q
    q4 = mass_function_subquery("dr4")
    # DR4 q1 reads the raw table (one nesting level fewer: the archive rejected the view inside q1-q3)
    assert "FROM gaiadr4.nss_two_body_orbit WHERE solution_type IN (" in q4 and ") AS o" not in q4
    assert "solution_type AS nss_solution_type" in q4 and "gof AS goodness_of_fit" in q4
    assert "COALESCE(g_thiele_innes, -semi_major_axis*" in q4 and "AS tg FROM" in q4
    v = orbit_from("dr4")
    for x in ("solution_type AS nss_solution_type", "gof AS goodness_of_fit", "correlations AS corr_vec",
              "COALESCE(a_thiele_innes, ", "g_thiele_innes_error"):
        assert x in v
    assert "c_thiele_innes" not in v and "h_thiele_innes" not in v
    assert "NULL" not in v and "CASE" not in v   # the archive's ADQL parses neither


def test_campbell_to_thiele_innes_round_trip():
    """The view's ADQL expressions, evaluated in numpy: a0 and cos i come back (selection.solution_m2)."""
    from screen import _DR4_TI
    rng = np.random.default_rng(1)
    n = 200
    a0, inc = rng.uniform(0.1, 20, n), rng.uniform(0, 180, n)
    w, node = rng.uniform(0, 360, n), rng.uniform(0, 180, n)
    fns = {"COS": np.cos, "SIN": np.sin, "RADIANS": np.radians}

    def ti(**el):
        return {k: eval(v, {"__builtins__": {}}, dict(fns, **el)) for k, v in _DR4_TI.items()}
    t = ti(semi_major_axis=a0, inclination=inc, arg_periastron=w, pos_ascending_node=node)
    df = pd.DataFrame({"a_thiele_innes": t["a"], "b_thiele_innes": t["b"], "f_thiele_innes": t["f"],
                       "g_thiele_innes": t["g"], "parallax": 2.0, "period": 300.0})
    _, a0_back, _ = sel.solution_m2(df, 1.0)
    assert np.allclose(a0_back, a0, rtol=1e-12)
    cosi = (t["a"] * t["g"] - t["b"] * t["f"]) / a0 ** 2
    assert np.allclose(cosi, np.cos(np.radians(inc)), atol=1e-12)
    # DR3 convention (Halbwachs et al. 2023): w = node = 0 -> A = a0, G = a0 cos i, B = F = 0
    one = ti(semi_major_axis=2.0, inclination=60.0, arg_periastron=0.0, pos_ascending_node=0.0)
    assert np.allclose([one["a"], one["b"], one["f"], one["g"]], [2.0, 0.0, 0.0, 1.0])


def test_fetch_solutions_dr4_query_uses_view_and_moved_tables():
    seen = []

    class Ctx(FakeCtx):
        def tap(self, adql, **kw):
            seen.append(adql)
            return pd.DataFrame([solution(NEW)])
    df = run.fetch_solutions(Ctx({}), "gaiadr4", "Gaia DR4", [NEW], "x")
    q = seen[0]
    assert "FROM (SELECT source_id" in q and "AS o JOIN gaiadr4.gaia_source AS g" in q
    assert "LEFT OUTER JOIN gaiadr4.ap_xp AS ap" in q and "LEFT OUTER JOIN gaiadr4.all_source_rvs AS rv" in q
    assert "rv.rv_amplitude_robust AS rv_amplitude_robust" in q and "g.rv_amplitude_robust" not in q
    assert "c_thiele_innes" not in q and "g.rv_nb_transits" in q
    assert np.isnan(df.c_thiele_innes.iloc[0]) and np.isnan(df.h_thiele_innes_error.iloc[0])
    seen.clear()
    run.fetch_solutions(Ctx({}), "gaiadr3", "Gaia DR3", [NEW], "x")
    assert "FROM gaiadr3.nss_two_body_orbit AS o" in seen[0] and "o.c_thiele_innes" in seen[0]
    assert "gaiadr3.astrophysical_parameters AS ap" in seen[0] and "all_source_rvs" not in seen[0]


# sha256 of the DR3 query texts built by main before the DR4 changes (2026-12-03): DR3 must stay
# byte-identical (cache keys, results/dr3).
DR3_QUERY_SHA256 = {
    "mass_function_subquery": "fccd6d6288deca8847b8646d4566b29a62d03ca6ada117a3c1c97dee98e8dc39",
    "screen_adql": "ef349302c7354f0e992b0b352071d0940a80983bf1a97f2871940102a7b2ebb5",
    "screen_from_where": "0c68c2acd937198f1c0ffbe3781c0cc702e3ac69cd408cb19c005d441fe51813",
    "fetch_solutions": "d151f6bf58c56839e52b112e89d1734327d4a048d5f9898994da89147d26b45e",
}


def test_dr3_query_texts_byte_identical():
    import hashlib
    from screen import mass_function_subquery, screen_adql, screen_from_where
    seen = []

    class Ctx(FakeCtx):
        def tap(self, adql, **kw):
            seen.append(adql)
            return pd.DataFrame([solution(NEW)])
    run.fetch_solutions(Ctx({}), "gaiadr3", "Gaia DR3", [5870569352746779008, 4318465066420528000], "x")
    texts = {"mass_function_subquery": mass_function_subquery("dr3"), "screen_adql": screen_adql("dr3"),
             "screen_from_where": screen_from_where("dr3"), "fetch_solutions": seen[0]}
    for k, v in texts.items():
        assert hashlib.sha256(v.encode()).hexdigest() == DR3_QUERY_SHA256[k], k


def test_dr4_unvalidated_types_are_astrometric_types():
    assert set(run.PARAMS["unvalidated_types"]) <= set(run.ASTROMETRIC_TYPES["dr4"])
    assert "OrbitalTargetedSearch" not in run.ASTROMETRIC_TYPES["dr4"]


def test_core_columns_dr4_include_rv_table_key():
    core = run.core_columns("dr4")
    assert core["all_source_rvs"] == ["source_id", "grvs_mag"] and "ap_xp" in core and "astrophysical_parameters" not in core
    assert "all_source_rvs" not in run.core_columns("dr3")


def test_fetch_solutions_dr4_doubled_rv_rows_blank_rv_only():
    rows = pd.DataFrame([solution(NEW, rv_amplitude_robust=10.0), solution(NEW, rv_amplitude_robust=12.0),
                         solution(BH1, mass_flame=1.0), solution(BH1, mass_flame=2.0),
                         solution(BH3, rv_amplitude_robust=5.0)])
    df = run.fetch_solutions(FakeCtx({"nss_two_body_orbit": rows}), "gaiadr4", "Gaia DR4", [NEW, BH1, BH3], "x")
    n, b, c = (df[df.source_id == i].iloc[0] for i in (NEW, BH1, BH3))
    assert np.isnan(n.rv_amplitude_robust) and n.mass_flame == 1.0          # RV ambiguous, FLAME kept
    assert np.isnan(b.mass_flame)                                            # FLAME ambiguous
    assert c.rv_amplitude_robust == 5.0 and c.mass_flame == 1.0              # not doubled: untouched
    assert df.attrs["ambiguous_rv_sources"] == 1 and df.attrs["ambiguous_flame_sources"] == 1


# ---- post-hoc DR4 decomposition (T-078; not a criterion)

def test_shifted_fm_scales_as_parallax_cubed_and_guards_nonpositive():
    assert np.isclose(sel.shifted_fm(1.0, 1.0, 1.0), 1.0 / 8.0)
    assert np.isnan(sel.shifted_fm(1.0, 0.02, -0.03)) and np.isnan(sel.shifted_fm(1.0, -1.0, 0.03))


def test_post_hoc_survivors_cells_and_drivers():
    ph = {"plx_shift_mas": 0.03, "giant_m1": [1.0], "rv_grvs_max": 12.0}
    from astrolab import orbits
    fm_for = lambda m2, m1: m2 ** 3 / (m1 + m2) ** 2       # f_M that gives M2 for M1
    rows = [  # M1-driven mass-below: big DR3 M1, small DR4 M1, same orbit
        dict(has_dr4=True, label="mass-below", f_m_dr3=fm_for(3.5, 5.0), f_m_dr4=fm_for(3.5, 5.0), m1_dr3=5.0,
             m1_dr4=1.0, parallax_dr4=1.0, m2_dr4=float(orbits.companion_mass(fm_for(3.5, 5.0), 1.0)), giant=True,
             rv_veto_applicable=True, grvs_mag=11.0, veto_rv=True),
        # orbit-driven mass-below: the DR4 orbit is small with either M1
        dict(has_dr4=True, label="mass-below", f_m_dr3=fm_for(3.5, 1.0), f_m_dr4=fm_for(2.0, 1.0), m1_dr3=1.0,
             m1_dr4=1.0, parallax_dr4=1.0, m2_dr4=2.0, giant=False, rv_veto_applicable=True, grvs_mag=13.5),
        dict(has_dr4=True, label="persists", f_m_dr3=fm_for(4.0, 2.0), f_m_dr4=fm_for(4.0, 2.0), m1_dr3=2.0,
             m1_dr4=2.0, parallax_dr4=0.3, m2_dr4=4.0, giant=True, rv_veto_applicable=False, grvs_mag=np.nan),
        dict(has_dr4=False, label="solution-gone"),
    ]
    out = sel.post_hoc_survivors(rows, ph, 3.0)
    assert out["n_survivors"] == 4 and out["n_matched"] == 3
    assert out["a_mass_below"] == {"n": 2, "m1_driven": 1, "orbit_driven": 1}
    assert out["a_mass_below_four_way"] == {"m1_only": 1, "orbit_only": 1, "either": 0, "both_needed": 0}
    assert out["a_m1_dr4_fallback_to_dr3"] == 0
    assert out["a_n_m2_gt_min"]["dr3_orbit_dr3_m1"] == 3 and out["a_n_m2_gt_min"]["dr4_orbit_dr4_m1"] == 1
    # persists at parallax 0.3: +0.03 shrinks f_M by (0.3/0.33)^3 = 0.75 -> M2 about 3.4, still > 3
    assert out["b_parallax_shift"]["+0.030"]["persists_m2_gt_min"] == 1
    assert out["c_giant_m1"]["1"]["persists_m2_gt_min"] == 1 and out["c_n_giants_matched"] == 2
    assert out["c_persists_m2_gt_m1"] == 1
    assert out["d_survivors"] == {"n_rv_applicable": 2, "n_rv_informative": 1, "n_applicable_grvs_missing": 0,
                                  "n_informative_rv_vetoed": 1,
                                  "rv_half_weak": True}


def test_dr4_criteria_returns_post_hoc_block(tmp_path):
    d, res, sol, recs, screen = build(tmp_path)
    params = dict(run.PARAMS, release="dr4")
    dr4, f_rows, _ = run.dr4_criteria(params, run.release_constants("dr4"), res, sol, recs, screen, 2, d, sol, len(sol))
    post = dr4["_post_hoc"]
    assert {"n_survivors", "n_matched", "d_controls"} <= set(post)
    assert all("has_dr4" in r for r in f_rows)
    assert all({"m1_dr4", "f_m_dr4", "parallax_dr4", "a0_dr4", "giant"} <= set(r) for r in f_rows if r["has_dr4"])


def test_post_hoc_targets_shift_sign_and_dr3_parallax(tmp_path):
    (tmp_path / "reproduction.json").write_text(json.dumps([
        {"name": "Gaia BH1", "parallax_mas": 2.0}, {"name": "Gaia BH3", "parallax_mas": None}]), encoding="utf-8")
    repro = [{"name": "Gaia BH1", "status": "computed", "f_m": [None, 8.0, None], "parallax_mas": 1.9, "m1": 0.93,
              "m2": [None, 9.9, None]},
             {"name": "Gaia BH3", "status": "computed", "f_m": [None, 33.0, None], "parallax_mas": 1.66, "m1": 0.76,
              "m2": [None, 34.5, None]},
             {"name": "Gaia BH2", "status": "unresolved"}]
    out = run.post_hoc_targets(repro, tmp_path, 0.03)
    assert set(out) == {"Gaia BH1", "Gaia BH3"}
    b1 = out["Gaia BH1"]
    assert b1["m2_plx+0.030"] < b1["m2_central"] < b1["m2_plx-0.030"]     # larger parallax -> smaller f_M
    from astrolab import orbits
    expect = float(orbits.companion_mass(8.0 * (1.9 / 2.0) ** 3, 0.93))
    assert np.isclose(b1["m2_with_dr3_parallax"], expect)
    assert "m2_with_dr3_parallax" not in out["Gaia BH3"]                  # no DR3 orbit


def test_screen_types_override_only_changes_the_type_list():
    from screen import screen_from_where, ASTROMETRIC_TYPES
    for rel in ("dr3", "dr4"):
        assert screen_from_where(rel) == screen_from_where(rel, types=None)
    keep = [t for t in ASTROMETRIC_TYPES["dr4"] if t not in ("VIMO", "AstroSpectroSB2")]
    q = screen_from_where("dr4", types=keep)
    assert "'VIMO'" not in q and "'AstroSpectroSB2'" not in q and "'AstroSpectroSB1'" in q


def test_post_hoc_params_merge_partial_override():
    ph = run.post_hoc_params({"post_hoc": {"plx_shift_mas": 0.05}})
    assert ph["plx_shift_mas"] == 0.05 and ph["giant_m1"] == [1.0, 1.5] and ph["rv_grvs_max"] == 12.0


def test_fetch_solutions_dr4_grvs_only_differs_keeps_rv_amplitude():
    seen = []

    class Ctx(FakeCtx):
        def tap(self, adql, **kw):
            seen.append(adql)
            return pd.DataFrame([solution(NEW, rv_amplitude_robust=10.0, grvs_mag=11.0),
                                 solution(NEW, rv_amplitude_robust=10.0, grvs_mag=11.5)])
    df = run.fetch_solutions(Ctx({}), "gaiadr4", "Gaia DR4", [NEW], "x")
    assert "rv.grvs_mag AS grvs_mag" in seen[0]
    r = df.iloc[0]
    assert len(df) == 1 and r.rv_amplitude_robust == 10.0 and np.isnan(r.grvs_mag)
    assert df.attrs["ambiguous_rv_sources"] == 0


def test_rv_informative_handles_missing_grvs():
    rows = [{"rv_veto_applicable": True, "grvs_mag": None}, {"rv_veto_applicable": True, "grvs_mag": np.nan},
            {"rv_veto_applicable": True, "grvs_mag": 12.0, "veto_rv": False}]
    out = sel.rv_informative(rows, 12.0)
    assert out == {"n_rv_applicable": 3, "n_rv_informative": 1, "n_applicable_grvs_missing": 2,
                   "n_informative_rv_vetoed": 0, "rv_half_weak": True}


# ---- post-hoc R1-R3 with the DR4 covariance (T-077; not a criterion)

def _campbell_row():
    from astrolab import orbits
    names = orbits.DR4_ORDER["Orbital"]
    n = len(names)
    row = {"nss_solution_type": "Orbital", "bit_index": 8191,
           "corr_vec": np.zeros(n * (n - 1) // 2), "parallax": 2.0, "semi_major_axis": 2.7, "period": 185.3}
    for nm in names:
        row.setdefault(nm, 1.0)
        row[f"{nm}_error"] = 0.01
    return pd.Series(row)


def test_post_hoc_dr4_mass_computed_and_failure():
    class Ctx:
        def log(self, m):
            pass
    t = run.TARGETS["Gaia BH1"]
    out = run.post_hoc_dr4_mass(Ctx(), "Gaia BH1", _campbell_row(), t, n=2000)
    assert out["status"] == "computed" and len(out["m2"]) == 3 and out["m2"][0] < out["m2"][1] < out["m2"][2]
    assert out["pass_2sigma"] == (abs(out["deviation_sigma"]) < 2) and "post hoc" in out["note"]
    assert out["label"] == ("post-hoc pass" if out["pass_2sigma"] else "post-hoc fail")
    bad = _campbell_row()
    bad["corr_vec"] = np.zeros(3)
    out = run.post_hoc_dr4_mass(Ctx(), "Gaia BH1", bad, t, n=100)
    assert out["status"] == "not evaluable" and "finite entries" in out["error"] and out["label"].startswith("not evaluable")


def test_dr4_view_exposes_campbell_errors_and_dr3_is_unchanged():
    from screen import orbit_from, ORBIT_ERR_PARAMS
    v = orbit_from("dr4")
    for c in ("semi_major_axis_error", "inclination_error", "arg_periastron", "pos_ascending_node_error",
              "semi_amplitude_primary_error"):
        assert c in v
    assert "semi_major_axis" in ORBIT_ERR_PARAMS["dr4"] and "semi_major_axis" not in ORBIT_ERR_PARAMS["dr3"]


def test_dr4_fetch_selects_every_campbell_error():
    from astrolab import orbits
    from screen import ORBIT_ERR_PARAMS, orbit_from
    for typ in orbits.DR4_ORDER:
        for nm in orbits.DR4_ORDER[typ]:
            assert nm in ORBIT_ERR_PARAMS["dr4"], nm
            assert f"{nm}_error" in orbit_from("dr4"), nm


def test_post_hoc_dr4_mass_type_error_is_not_evaluable():
    class Ctx:
        def log(self, m):
            pass
    bad = _campbell_row()
    bad["bit_index"] = None
    out = run.post_hoc_dr4_mass(Ctx(), "Gaia BH1", bad, run.TARGETS["Gaia BH1"], n=100)
    assert out["status"] == "not evaluable"


# ---- T-081: DR4 parallax bias (post hoc)

def test_fetch_parallax_bias_maps_missing_to_nan():
    seen = []

    class Ctx(FakeCtx):
        def tap(self, adql, **kw):
            seen.append(adql)
            return pd.DataFrame({"source_id": [NEW, BH1], "tentative_parallax_bias": [-0.05, None]})
    out = run.fetch_parallax_bias(Ctx({}), "gaiadr4", "Gaia DR4", [NEW, BH1, BH2])
    assert out[NEW] == -0.05 and np.isnan(out[BH1]) and np.isnan(out[BH2])
    assert "tentative_parallax_bias FROM gaiadr4.gaia_source" in seen[0]


def test_post_hoc_dr4_mass_with_bias_reports_the_dr4_paper_comparison():
    class Ctx:
        def log(self, m):
            pass
    t = run.TARGETS["Gaia BH1"]
    raw = run.post_hoc_dr4_mass(Ctx(), "Gaia BH1", _campbell_row(), t, n=2000)
    cor = run.post_hoc_dr4_mass(Ctx(), "Gaia BH1", _campbell_row(), t, n=2000, parallax_bias=-0.05,
                                parallax_floor=0.007)
    assert cor["m2"][1] < raw["m2"][1]                          # larger corrected parallax -> smaller f_M
    assert "vs_dr4_paper" in cor and "vs_dr4_paper" not in raw and "T-081" in cor["note"]
    nan = run.post_hoc_dr4_mass(Ctx(), "Gaia BH1", _campbell_row(), t, n=100, parallax_bias=np.nan)
    assert nan["status"] == "not evaluable" and "bias" in nan["error"]


def test_bias_corrected_counts():
    rows = [dict(has_dr4=True, label="persists", m2_dr4_corrected=3.5, m2_dr4_corrected_dr3_m1=4.0, parallax_bias=-0.06),
            dict(has_dr4=True, label="persists", m2_dr4_corrected=2.5, m2_dr4_corrected_dr3_m1=3.2, parallax_bias=-0.05),
            dict(has_dr4=True, label="mass-below", m2_dr4_corrected=np.nan, m2_dr4_corrected_dr3_m1=np.nan,
                 parallax_bias=np.nan),
            dict(has_dr4=False, label="solution-gone")]
    out = sel.bias_corrected_counts(rows, 3.0)
    assert out == {"n_matched": 3, "n_without_bias": 1, "median_bias_mas": -0.055, "n_m2_gt_min": 1,
                   "persists_m2_gt_min": 1, "n_persists": 2, "mass_below_m2_gt_min": 0,
                   "n_m2_gt_min_with_dr3_m1": 2}


def test_dr4_criteria_survivor_masses_with_parallax_bias(tmp_path):
    d, res, sol, recs, screen = build(tmp_path)
    params = dict(run.PARAMS, release="dr4")
    base, rows0, _ = run.dr4_criteria(params, run.release_constants("dr4"), res, sol, recs, screen, 2, d, sol, len(sol))
    bias = {int(i): -0.05 for i in sol.source_id}
    first = next(r for r in rows0 if r.get("has_dr4"))
    bias[int(first["source_id"])] = np.nan          # a source without a bias value (DR3 id = DR4 id here)
    out, rows, _ = run.dr4_criteria(params, run.release_constants("dr4"), res, sol, recs, screen, 2, d, sol,
                                    len(sol), plx_bias=bias)
    assert {r["source_id"]: r["label"] for r in rows} == {r["source_id"]: r["label"] for r in rows0}   # labels unchanged
    for r in rows:
        if not r.get("has_dr4"):
            continue
        if r["source_id"] == first["source_id"]:
            assert np.isnan(r["m2_dr4_corrected"])
        else:
            assert r["m2_dr4_corrected"] < r["m2_dr4"]                   # larger corrected parallax -> smaller M2
    assert out["_post_hoc"]["f_bias_corrected"]["n_without_bias"] == 1
    assert "f_bias_corrected" not in base["_post_hoc"]


def test_dr4_paper_comparison_uses_the_side_towards_ours():
    import pytest
    class Ctx:
        def log(self, m):
            pass
    t = run.TARGETS["Gaia BH3"]
    from astrolab import orbits
    names = orbits.DR4_ORDER["AstroSpectroSB1"]
    n = len(names)
    row = {"nss_solution_type": "AstroSpectroSB1", "bit_index": 32767, "corr_vec": np.zeros(n * (n - 1) // 2)}
    for nm in names:
        row[nm] = 1.0
        row[f"{nm}_error"] = 1e-6
    row.update(parallax=1.66, semi_major_axis=26.885, period=4142.85)       # M2 above 31.11
    out = run.post_hoc_dr4_mass(Ctx(), "Gaia BH3", pd.Series(row), t, n=500, parallax_bias=-1e-9)
    m2, sig = out["m2"][1], 0.5 * (out["m2"][2] - out["m2"][0])
    assert m2 > 31.11
    assert out["vs_dr4_paper"]["deviation_sigma"] == pytest.approx((m2 - 31.11) / np.hypot(sig, 0.62))


# ---- T-079 (post hoc)

def test_a1_ratio_is_one_for_a_consistent_dark_companion():
    plx, P, e, i = 2.0, 365.25, 0.3, 60.0
    a1_au = 1.5
    k = a1_au * sel.AU_KM * 2 * np.pi * np.sin(np.radians(i)) / (P * sel.DAY_S * np.sqrt(1 - e ** 2))
    import pytest
    assert sel.a1_ratio(a1_au * plx, plx, k, P, e, i) == pytest.approx(1.0, rel=1e-9)
    assert np.isnan(sel.a1_ratio(1.0, 0.0, k, P, e, i)) and np.isnan(sel.a1_ratio(1.0, 1.0, np.nan, P, e, i))
    assert np.isnan(sel.a1_ratio(1.0, 1.0, k, P, 1.0, i)) and np.isnan(sel.a1_ratio(1.0, 1.0, 0.0, P, e, i))


def test_fetch_flame_extra_fills_missing():
    class Ctx(FakeCtx):
        def tap(self, adql, **kw):
            if "ap_xp" in adql:
                return pd.DataFrame({"source_id": [NEW], "flags_flame": ["00"], "evolstage_flame": [480.0]})
            return pd.DataFrame({"source_id": [BH1], "mass_flame_spec": [1.2], "mass_flame_spec_lower": [1.1],
                                 "mass_flame_spec_upper": [1.3], "flags_flame_spec": [None]})
    out = run.fetch_flame_extra(Ctx({}), "gaiadr4", "Gaia DR4", [NEW, BH1])
    assert out[NEW]["flags_flame"] == "00" and np.isnan(out[NEW]["mass_flame_spec"])
    assert out[BH1]["mass_flame_spec"] == 1.2 and out[BH1]["flags_flame"] is None


def test_t079_readouts_and_dr4_criteria(tmp_path):
    d, res, sol, recs, screen = build(tmp_path)
    params = dict(run.PARAMS, release="dr4")
    bias = {int(i): -0.05 for i in sol.source_id}
    extra = {int(i): {"flags_flame": "00", "evolstage_flame": 300.0, "mass_flame_spec": 1.0} for i in sol.source_id}
    out, rows, _ = run.dr4_criteria(params, run.release_constants("dr4"), res, sol, recs, screen, 2, d, sol, len(sol),
                                    plx_bias=bias, flame_extra=extra)
    t = out["_post_hoc"]["t079"]
    assert t["persists"]["n"] == sum(r["label"] == "persists" for r in rows)
    assert set(t["persists"]["m2_gt_min"]) == {"m1_flame", "m1_flame_lower", "m1_flame_upper"}
    assert "a1_ratio_astrospectrosb1" in t
    for r in rows:
        if r.get("has_dr4"):
            assert "m2_m1_flame_spec" in r and r["m1_flame_spec"] == 1.0


def test_a1_readout_tie_rule_uses_the_archive_parallax():
    raw = np.array([1.0, 1.0 + 5e-4, np.nan])
    corr = raw * (1.0 / 1.06)                       # a tied solution seen through a corrected parallax
    out = sel.a1_readout(raw, corr, n_e0=1)
    assert out["reading"] == sel.A1_TIED and out["n_finite"] == 2 and out["n_ecc_assumed_zero"] == 1
    assert out["corrected"]["median"] < 0.95
    assert sel.a1_readout(np.array([1.0, 0.8]), np.array([0.9, 0.7]))["reading"] == sel.A1_FREE
    assert sel.a1_readout(np.array([np.nan]), np.array([np.nan]))["reading"] == sel.A1_NONE


def test_a1_ratio_tied_solution_seen_through_a_corrected_parallax():
    plx, P, e, i, a1 = 1.0, 800.0, np.nan, 60.0, 3.0     # e missing: pseudo-circular
    k = a1 * sel.AU_KM * 2 * np.pi * np.sin(np.radians(i)) / (P * sel.DAY_S)
    rho_raw = sel.a1_ratio(a1 * plx, plx, k, P, 0.0, i)
    rho_cor = sel.a1_ratio(a1 * plx, plx + 0.06, k, P, 0.0, i)
    assert abs(rho_raw - 1) < 1e-12 and abs(rho_cor - 1 / 1.06) < 1e-12


# ---- T-082 (post hoc)

def _sb1_row(a1=3.0, plx=1.0, P=800.0, e=0.3, i=60.0, err=1e-6):
    from astrolab import orbits
    names = orbits.DR4_ORDER["AstroSpectroSB1"]
    n = len(names)
    k = a1 * sel.AU_KM * 2 * np.pi * np.sin(np.radians(i)) / (P * sel.DAY_S * np.sqrt(1 - e ** 2))
    row = {"nss_solution_type": "AstroSpectroSB1", "bit_index": 32767, "corr_vec": np.zeros(n * (n - 1) // 2)}
    for nm in names:
        row[nm] = 1.0
        row[f"{nm}_error"] = err
    row.update(parallax=plx, semi_major_axis=a1 * plx, period=P, eccentricity=e, inclination=i,
               semi_amplitude_primary=k)
    return row


def test_rho_mc_known_dark_companion():
    import pytest
    from astrolab import orbits
    row = _sb1_row()
    mc = sel.rho_mc(row, 0.0, 0.0, {"m": 1.0}, n=500)
    assert mc["rho_q"][2] == pytest.approx(1.0, rel=1e-4)
    # parallax-free M2 equals the astrometric one for a consistent dark companion
    fm = orbits.mass_function(3.0, 1.0, 800.0)
    assert mc["m2_parallax_free"]["m"] == pytest.approx(float(orbits.companion_mass(fm, 1.0)), rel=1e-3)
    mc2 = sel.rho_mc(row, -0.06, 0.0, {"m": 1.0}, n=500)                # corrected parallax larger -> rho < 1
    assert mc2["rho_q"][2] == pytest.approx(1 / 1.06, rel=1e-4)


def test_dark_consistency_rule_and_per_draw_pair_exclusion():
    import pytest
    from astrolab import orbits
    row = _sb1_row(a1=3.0, plx=1.0, P=800.0, e=0.3, i=60.0, err=1e-6)
    # rho = 1 exactly: beta = 0 in every draw -> any luminous giant still leaves the pair excluded
    mc = sel.rho_mc(row, 0.0, 0.0, {"flame": 1.0}, n=400, lum_giant=50.0)
    ip = mc["inner_pair"]["flame"]
    assert ip["frac_beta_below_pair"] == 1.0 and ip["excluded"]
    out = sel.dark_consistency(mc, {"flame": 1.0})
    assert out["rho_consistent_with_1"] and out["m2_gt_m1_all"] and out["dark_consistent"]
    # a luminous companion: rho = 1/1.2 (corrected parallax 20% larger) -> beta = B (1 - rho), compare by hand
    mc2 = sel.rho_mc(row, -0.2, 0.0, {"flame": 1.0}, n=400, lum_giant=1e6)
    m2 = mc2["m2_parallax_free"]["flame"]
    beta = m2 / (1.0 + m2) * (1 - 1 / 1.2)
    lp = 2 * (m2 / 2) ** 4
    assert mc2["inner_pair"]["flame"]["beta_q97.7"] == pytest.approx(beta, rel=1e-3)
    assert mc2["inner_pair"]["flame"]["beta_pair_q2.3"] == pytest.approx(lp / (lp + 1e6), rel=1e-3)
    assert not mc2["inner_pair"]["flame"]["excluded"]                # a very luminous giant hides the pair
    assert not sel.dark_consistency(mc2, {"flame": 1.0})["dark_consistent"]
    # missing FLAME-spec is skipped; no luminosity -> not excluded
    mc3 = sel.rho_mc(row, 0.0, 0.0, {"flame": 1.0, "flame_spec": np.nan}, n=200)
    assert set(mc3["m2_parallax_free"]) == {"flame"} and not mc3["inner_pair"]["flame"]["excluded"]


def test_rho_mc_circular_and_invalid():
    import pytest
    from astrolab import orbits
    row = _sb1_row(e=0.0)
    names = orbits.DR4_ORDER["AstroSpectroSB1"]
    n = len(names)
    keep = [x for x in names if x not in ("arg_periastron", "eccentricity")]
    row = dict(row, bit_index=32635, corr_vec=np.zeros(len(keep) * (len(keep) - 1) // 2),
               arg_periastron_error=np.nan, eccentricity_error=np.nan, eccentricity=np.nan)
    mc = sel.rho_mc(row, 0.0, 0.0, {"m": 1.0}, n=200)
    assert mc["rho_q"][2] == pytest.approx(1.0, rel=1e-4)
    bad = dict(_sb1_row(), parallax=np.nan)
    with pytest.raises(ValueError):
        sel.rho_mc(bad, 0.0, 0.0, {"m": 1.0}, n=50)


# ---- T-083 (post hoc)

def test_injected_truth_dark_and_luminous():
    import pytest
    from astrolab import orbits
    tr = sel.injected_truth(1.0, [(3.0, 0.0)], 100.0, 1.0, 800.0, 0.2, 60.0)
    assert tr["beta"] == 0.0 and tr["semi_major_axis"] == pytest.approx(tr["a1_au"] * 1.0)   # dark: a0 = a1
    # rho of the truth is 1 for a dark companion
    rho = sel.a1_ratio(tr["semi_major_axis"], 1.0, tr["semi_amplitude_primary"], 800.0, 0.2, 60.0)
    assert rho == pytest.approx(1.0, rel=1e-9)
    lum = sel.injected_truth(1.0, [(1.5, 5.0), (1.5, 5.0)], 100.0, 1.0, 800.0, 0.2, 60.0)
    rho_l = sel.a1_ratio(lum["semi_major_axis"], 1.0, lum["semi_amplitude_primary"], 800.0, 0.2, 60.0)
    assert rho_l == pytest.approx(1 - lum["beta"] / lum["B"], rel=1e-9)


def test_injection_mocks_separate_dark_from_bright_pair():
    row = _sb1_row(a1=3.0, plx=1.0, P=800.0, e=0.3, i=60.0, err=1e-4)
    m1s = {"flame": 1.0}
    out = sel.injection_mocks(row, 0.0, 0.0, m1s, 1.0, 1.0,
                              {"dark": [(3.0, 0.0)], "bright": [(1.5, 50.0), (1.5, 50.0)]}, n_mocks=5, n_draws=200)
    assert out["dark"]["frac_dark_consistent"] == 1.0
    assert out["bright"]["frac_dark_consistent"] == 0.0



def test_t083_reading_and_boundary_pair():
    out = {"dark": {"frac_dark_consistent": 0.8}, "pair_light_x0.5": {"frac_dark_consistent": 0.6}}
    assert sel.t083_reading(out) == {"power": sel.T083_POWER, "light_model_sensitivity": sel.T083_HALF_PASSES}
    out = {"dark": {"frac_dark_consistent": 0.4}, "pair_light_x0.5": {"frac_dark_consistent": 0.1}}
    assert sel.t083_reading(out) == {"power": sel.T083_NO_POWER, "light_model_sensitivity": "not informative"}
    out = {"dark": {"frac_dark_consistent": 0.9}, "pair_light_x0.5": {"frac_dark_consistent": 0.1}}
    assert sel.t083_reading(out)["light_model_sensitivity"] == sel.T083_HALF_EXCLUDED
    assert sel.t083_reading({"dark": {"frac_dark_consistent": 0.9}})["light_model_sensitivity"] == "not evaluable"
    # a pair exactly at the boundary is called dark-consistent only rarely at realistic noise
    row = _sb1_row(a1=3.0, plx=1.0, P=800.0, e=0.3, i=60.0, err=0.01)
    m2 = 3.0   # f = 27/16 for M1 = 1, M2 = 3
    out = sel.injection_mocks(row, 0.0, 0.0, {"m": 1.0}, 1.0, 50.0, {"pair": [(m2 / 2, (m2 / 2) ** 4)] * 2},
                              n_mocks=40, n_draws=400)
    assert out["pair"]["frac_dark_consistent"] <= 0.15


# ---- T-084 (post hoc)

def test_null_mocks_dark_and_luminous():
    row = _sb1_row(a1=3.0, plx=1.0, P=800.0, e=0.3, i=60.0, err=1e-4)
    m1s = {"m": 1.0}
    dark = sel.null_mocks(row, 0.0, 0.0, m1s, 1.0, 1.0, "dark", n_mocks=5, n_draws=200, lum_dex=0.0)
    lum = sel.null_mocks(row, 0.0, 0.0, m1s, 1.0, 1.0, "luminous_equal", n_mocks=5, n_draws=200, lum_dex=0.0)
    mx = sel.null_mocks(row, 0.0, 0.0, m1s, 1.0, 1.0, "luminous_max", n_mocks=5, n_draws=200, lum_dex=0.0)
    assert dark["n_not_evaluable"] == 0 and lum["n_not_evaluable"] == 0 and mx["n_not_evaluable"] == 0
    # M2 for this orbit with M1 = 1 is well above 2 M1, so the luminous nulls have >= 3 members, none heavier than M1
    assert lum["members_median"] >= 3 and mx["members_median"] >= 3
    # a low-K orbit with M2 < M1: luminous_max is a single star of M2
    low = _sb1_row(a1=0.3, plx=1.0, P=800.0, e=0.3, i=60.0, err=1e-4)
    low["semi_amplitude_primary"] = 2.0
    one = sel.null_mocks(low, 0.0, 0.0, {"m": 1.5}, 1.5, 1.0, "luminous_max", n_mocks=3, n_draws=200, lum_dex=0.0)
    assert one["members_median"] == 1
    import pytest
    with pytest.raises(ValueError):
        sel.null_mocks(row, 0.0, 0.0, m1s, 1.0, 1.0, "bright")


def test_t084_summary_and_reading():
    per = {"a": {"frac_dark_consistent": 0.0, "n_mocks": 100}, "b": {"frac_dark_consistent": 0.3, "n_mocks": 100},
           "c": {"status": "not evaluable"}}
    s = sel.t084_summary(per, 1)
    assert s["n_sources"] == 2 and s["n_not_evaluable_sources"] == 1
    assert abs(s["lambda"] - 0.3) < 1e-12 and abs(s["p_at_least_one"] - 0.3) < 1e-12
    assert s["p_at_least_one_binomial_lo"] < 0.3 < s["p_at_least_one_binomial_hi"]
    assert sel.t084_reading(s) == sel.T084_EXPECTED
    assert sel.t084_reading({"n_sources": 5, "p_at_least_one": 0.01}) == sel.T084_UNLIKELY
    assert sel.t084_reading(sel.t084_summary({}, 1)) == "not evaluable"


# ---- T-085 (post hoc)

def test_rho_mc_error_model_defaults_and_scale():
    import pytest
    row = _sb1_row(err=1e-4)
    base = sel.rho_mc(row, 0.0, 0.0, {"m": 1.0}, n=300)
    same = sel.rho_mc(row, 0.0, 0.0, {"m": 1.0}, n=300, noise_scale=1.0, delta_mean=0.0, delta_sd=0.0, rho_scale=0.0)
    assert base["rho_q"] == same["rho_q"]
    scaled = sel.rho_mc(row, 0.0, 0.0, {"m": 1.0}, n=300, rho_scale=0.05)
    assert scaled["rho_q"][2] == pytest.approx(base["rho_q"][2] / 1.05, rel=1e-9)


def test_error_model_recovers_injected_offsets():
    import pytest
    rng = np.random.default_rng(3)
    rows = []
    for k in range(60):
        plx = rng.uniform(0.5, 3.0)
        r = _sb1_row(a1=rng.uniform(1.0, 4.0), plx=plx, err=2e-3)
        r["semi_major_axis"] *= 0.97                    # scale offset s = -0.03
        r["tentative_parallax_bias"] = 0.0
        rows.append(r)
    em = sel.error_model(rows, 0.0, n_draws=300, n_boot=50)
    assert em["n_ok"] == 60
    assert em["s"] == pytest.approx(-0.03, abs=5e-3)
    assert abs(em["delta_mas"]) < 0.01
    assert sel.t085_error_reading(em).startswith(sel.T085_INADEQUATE)
    assert sel.t085_error_reading({"s_ci95": [-0.01, 0.01], "delta_ci95": [-0.01, 0.01], "s_z": 1.0, "s": 0.0,
                                   "delta_mas": 0.0}) == sel.T085_ADEQUATE
    # a tiny but significant offset passes by the practical tolerance
    assert sel.t085_error_reading({"s_ci95": [-0.006, -0.004], "delta_ci95": [0.001, 0.003], "s_z": 1.1, "s": -0.005,
                                   "delta_mas": 0.002}) == sel.T085_ADEQUATE
    assert len(em["median_rho_minus_1_by_a0_snr_tertile"]) == 3
    assert sel.error_model(rows[:5], 0.0)["status"] == "not evaluable"


def test_survey_common_and_zero_upper():
    out = sel.survey_common({"a": [1, 0, -1, 0], "b": [1, 1, 0, 0]})
    assert out["p_at_least_one_common"] == 0.5 and out["mean_count"] == 0.75
    p = sel.p_zero_upper({"a": {"frac_dark_consistent": 0.0, "n_mocks": 200}, "b": {"frac_dark_consistent": 0.1,
                                                                                 "n_mocks": 200}})
    assert 0.1 < p < 0.12


def test_null_mocks_common_delta_and_outcomes():
    row = _sb1_row(a1=3.0, plx=1.0, P=800.0, e=0.3, i=60.0, err=1e-4)
    out = sel.null_mocks(row, 0.0, 0.0, {"m": 1.0}, 1.0, 1.0, "dark", n_mocks=4, n_draws=200, lum_dex=0.0,
                         common_delta=np.zeros(4), err={"noise_scale": 1.0, "rho_scale": 0.0})
    assert len(out["_outcomes"]) == 4 and set(np.unique(out["_outcomes"])) <= {-1, 0, 1}
    # the same error model in generation and analysis: a dark companion with a scale offset is still recovered
    off = sel.null_mocks(row, 0.0, 0.0, {"m": 1.0}, 1.0, 1.0, "dark", n_mocks=4, n_draws=200, lum_dex=0.0,
                         common_delta=np.zeros(4), err={"noise_scale": 1.0, "rho_scale": -0.2, "delta_mean": 0.0,
                                                        "delta_sd": 0.0})
    assert off["frac_rho_consistent_with_1"] == 1.0


# ---- T-086 (post hoc)

def test_zero_correlations_and_snr():
    row = _sb1_row(err=1e-3)
    row["corr_vec"] = np.full(len(row["corr_vec"]), 0.3)
    z = sel.zero_correlations([row])[0]
    assert np.all(z["corr_vec"] == 0.0) and np.all(row["corr_vec"] == 0.3)
    assert sel.snr(row, "semi_major_axis", "semi_major_axis_error") == 3.0 / 1e-3
    assert np.isnan(sel.snr({}, "x", "y"))


def test_null_mocks_per_source_term_keeps_main_sequence():
    row = _sb1_row(a1=3.0, plx=1.0, P=800.0, e=0.3, i=60.0, err=1e-4)
    a = sel.null_mocks(row, 0.0, 0.0, {"m": 1.0}, 1.0, 1.0, "dark", n_mocks=3, n_draws=200, lum_dex=0.0,
                       err={"noise_scale": 1.0, "rho_scale": 0.0})
    b = sel.null_mocks(row, 0.0, 0.0, {"m": 1.0}, 1.0, 1.0, "dark", n_mocks=3, n_draws=200, lum_dex=0.0,
                       err={"noise_scale": 1.0, "rho_scale": 0.0, "per_source_sd": 0.0})
    assert list(a["_outcomes"]) == list(b["_outcomes"])
    c = sel.null_mocks(row, 0.0, 0.0, {"m": 1.0}, 1.0, 1.0, "dark", n_mocks=3, n_draws=200, lum_dex=0.0,
                       err={"noise_scale": 1.0, "rho_scale": 0.0, "delta_sd": 0.01, "per_source_sd": 0.01})
    assert c["n_not_evaluable"] == 0


# ---- T-087 (post hoc)

def test_window_offset_and_rule():
    st = np.array([[1.01, 0.01, 1.0, 30.0]] * 40 + [[0.5, 0.01, 3.0, 30.0]] * 40 + [[0.5, 0.01, 1.0, 5.0]] * 40)
    w = sel.window_offset(st, 1.0, 18.6)
    assert w["n"] == 40 and abs(w["offset"] - 0.01) < 1e-12 and w["frac"] == 0.3
    assert sel.window_offset(st, 10.0, 18.6)["status"] == "not evaluable"
    assert sel.t087_selection_reading([0.01] * 19 + [-0.001]) == sel.T087_REPRODUCED
    assert sel.t087_selection_reading([0.01] * 18 + [-0.001] * 2) == sel.T087_NOT_REPRODUCED
    assert sel.t087_selection_reading([0.01] * 19 + [float("nan")]) == "not evaluable"
    # widening to +-50% and outlier clipping
    st2 = np.array([[1.0, 0.01, 1.4, 30.0]] * 35 + [[1.5, 0.001, 1.4, 30.0]])
    w2 = sel.window_offset(st2, 1.0, 18.6)
    assert w2["frac"] == 0.5 and w2["n_clipped"] == 1 and abs(w2["offset"]) < 1e-12


def test_selection_mock_truth_rho_one():
    rows = []
    for k in range(5):
        r = _sb1_row(a1=0.05, plx=1.0, P=800.0, e=0.3, i=60.0, err=1e-7)
        r["semi_major_axis"] = 9.9                 # replaced by the rho = 1 truth
        r["tentative_parallax_bias"] = 0.0
        r["semi_amplitude_primary_error"] = 1e-4
        rows.append(r)
    out = sel.selection_mock(rows, 0.0, 1.0, 0.0)
    assert len(out) == 5
    assert abs(out[0]["semi_major_axis"] - 0.05) < 1e-4


# ---- T-088 (post hoc)

def test_flip_threshold():
    assert abs(sel.flip_threshold(lambda v: v < 0.3, 0.0, 1.0) - 0.3) <= 0.011
    assert sel.flip_threshold(lambda v: True, 0.0, 1.0) is None
    assert sel.flip_threshold(lambda v: False, 0.0, 1.0) == 0.0
    # a non-monotone response: the first failing grid point wins over a later passing stretch
    assert abs(sel.flip_threshold(lambda v: not (0.2 <= v <= 0.3), 0.0, 1.0) - 0.2) <= 0.011

