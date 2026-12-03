import numpy as np
import pandas as pd
import pytest

from astrolab import orbits


def test_a0_face_on_circular():
    # face-on circular orbit, omega = Omega = 0, i = 0: A = a, B = 0, F = 0, G = a
    assert orbits.a0_mas(2.0, 0.0, 0.0, 2.0) == pytest.approx(2.0)


def test_a0_inclined_orbit_matches_thiele_innes_definition():
    a, w, W, i = 1.7, 0.4, 1.1, 0.9
    A = a * (np.cos(w) * np.cos(W) - np.sin(w) * np.sin(W) * np.cos(i))
    B = a * (np.cos(w) * np.sin(W) + np.sin(w) * np.cos(W) * np.cos(i))
    F = -a * (np.sin(w) * np.cos(W) + np.cos(w) * np.sin(W) * np.cos(i))
    G = -a * (np.sin(w) * np.sin(W) - np.cos(w) * np.cos(W) * np.cos(i))
    assert orbits.a0_mas(A, B, F, G) == pytest.approx(a)


@pytest.mark.parametrize("m1,m2", [(0.93, 9.62), (1.07, 8.9), (1.0, 1.4), (0.5, 0.1), (2.0, 30.0)])
def test_companion_mass_roundtrip(m1, m2):
    f = m2**3 / (m1 + m2) ** 2
    assert orbits.companion_mass(f, m1) == pytest.approx(m2, rel=1e-8)


def test_mass_function_sun_jupiter_scale():
    # a1 = 1 AU, P = 1 yr -> f = 1 Msun
    assert orbits.mass_function(10.0, 10.0, orbits.DAYS_PER_YEAR) == pytest.approx(1.0)


def _synthetic_row(solution_type="Orbital", seed=1):
    names = [n for n in orbits.solution_parameters(solution_type) if n not in ("c_thiele_innes", "h_thiele_innes")]
    if solution_type == "AstroSpectroSB1":
        names = orbits.solution_parameters(solution_type)
    rng = np.random.default_rng(seed)
    n = len(names)
    row = {"source_id": 1, "nss_solution_type": solution_type}
    for p in orbits.solution_parameters(solution_type):
        row[p], row[f"{p}_error"] = np.nan, np.nan
    for p in names:
        row[p], row[f"{p}_error"] = rng.normal(), rng.uniform(0.1, 1.0)
    row["corr_vec"] = rng.uniform(-0.9, 0.9, n * (n - 1) // 2)
    return pd.Series(row), names


@pytest.mark.parametrize("stype", ["Orbital", "AstroSpectroSB1"])
def test_covariance_matches_official_nsstools(stype):
    nsstools = pytest.importorskip("nsstools")
    row, names = _synthetic_row(stype)
    ours_names, ours = orbits.covariance(row)
    ref = nsstools.NssSource(pd.DataFrame([row])).covmat()
    assert ours_names == list(ref.index) == names
    np.testing.assert_allclose(ours, ref.to_numpy())


# ---------------------------------------------------------------- Gaia DR4 Campbell elements (T-077)
def test_dr4_parameters_follow_the_data_model_bits():
    full = orbits.dr4_parameters("Orbital", 8191)
    assert full == orbits.DR4_ORDER["Orbital"] and len(full) == 12
    # data-model rows: Orbital Circular 8155 (arg_periastron and eccentricity fixed), Faceon 8167
    # (pos_ascending_node and inclination fixed), AstroSpectroSB1 Circular 32635
    circ = orbits.dr4_parameters("Orbital", 8155)
    assert "arg_periastron" not in circ and "eccentricity" not in circ and len(circ) == 10
    face = orbits.dr4_parameters("Orbital", 8167)
    assert "pos_ascending_node" not in face and "inclination" not in face and len(face) == 10
    sb1 = orbits.dr4_parameters("AstroSpectroSB1", 32635)
    assert "arg_periastron" not in sb1 and "eccentricity" not in sb1 and len(sb1) == 12
    assert len(orbits.dr4_parameters("AstroSpectroSB1", 32767)) == 14
    with pytest.raises(ValueError):
        orbits.dr4_parameters("Orbital", 32767)          # wrong width
    with pytest.raises(ValueError):
        orbits.dr4_parameters("SB1", 127)                 # no astrometric order


def _dr4_row(seed=0):
    rng = np.random.default_rng(seed)
    names = orbits.DR4_ORDER["Orbital"]
    n = len(names)
    A = rng.standard_normal((n, n))
    cov = A @ A.T + n * np.eye(n)
    errs = np.sqrt(np.diag(cov))
    corr = cov / np.outer(errs, errs)
    vec = [corr[i, j] for j in range(n) for i in range(j)]          # column-major upper triangle
    row = {"nss_solution_type": "Orbital", "bit_index": 8191, "corr_vec": np.ma.masked_array(vec)}
    for k, nm in enumerate(names):
        row[nm] = 1.0 + k
        row[f"{nm}_error"] = errs[k]
    return row, cov


def test_dr4_covariance_rebuilds_the_matrix():
    row, cov = _dr4_row()
    names, got = orbits.dr4_covariance(row)
    assert names == orbits.DR4_ORDER["Orbital"]
    assert np.allclose(got, cov)


def test_dr4_covariance_drops_nan_entries_of_fixed_parameters():
    row, cov = _dr4_row(1)
    names = orbits.DR4_ORDER["Orbital"]
    keep = [k for k, nm in enumerate(names) if nm not in ("arg_periastron", "eccentricity")]
    sub = cov[np.ix_(keep, keep)]
    e = np.sqrt(np.diag(sub))
    c = sub / np.outer(e, e)
    n = len(names)
    full = np.full((n, n), np.nan)
    for a, i in enumerate(keep):
        for b, j in enumerate(keep):
            full[i, j] = c[a, b]
    vec = [full[i, j] for j in range(n) for i in range(j)]
    row = dict(row, bit_index=8155, corr_vec=np.array(vec))
    for nm in ("arg_periastron", "eccentricity"):
        row[f"{nm}_error"] = np.nan
    got_names, got = orbits.dr4_covariance(row)
    assert got_names == [names[k] for k in keep] and np.allclose(got, sub)


def test_dr4_covariance_length_and_error_checks():
    row, _ = _dr4_row()
    with pytest.raises(ValueError, match="finite entries"):
        orbits.dr4_covariance(dict(row, corr_vec=np.asarray(row["corr_vec"])[:-1]))
    with pytest.raises(ValueError, match="finite error"):
        orbits.dr4_covariance(dict(row, parallax_error=np.nan))


def test_sample_companion_mass_dr4_centres_on_the_central_value():
    row, _ = _dr4_row(2)
    names = orbits.DR4_ORDER["Orbital"]
    small = {f"{nm}_error": 1e-6 for nm in names}
    row = dict(row, **small, parallax=2.0, semi_major_axis=3.0, period=185.0)
    out = orbits.sample_companion_mass_dr4(row, 0.93, 0.0, n=2000, seed=3)
    fm = orbits.mass_function(3.0, 2.0, 185.0)
    assert np.median(out["m2"]) == pytest.approx(float(orbits.companion_mass(fm, 0.93)), rel=1e-4)


def test_dr4_covariance_astrospectrosb1_order():
    names = orbits.DR4_ORDER["AstroSpectroSB1"]
    n = len(names)
    rng = np.random.default_rng(5)
    A = rng.standard_normal((n, n))
    cov = A @ A.T + n * np.eye(n)
    e = np.sqrt(np.diag(cov))
    c = cov / np.outer(e, e)
    row = {"nss_solution_type": "AstroSpectroSB1", "bit_index": 32767,
           "corr_vec": np.array([c[i, j] for j in range(n) for i in range(j)])}
    for k, nm in enumerate(names):
        row[f"{nm}_error"] = e[k]
    got_names, got = orbits.dr4_covariance(row)
    assert got_names == names and len(names) == 14 and np.allclose(got, cov)


def test_dr4_covariance_full_vector_ignores_values_at_fixed_positions():
    row, cov = _dr4_row(4)
    names = orbits.DR4_ORDER["Orbital"]
    n = len(names)
    vec = np.asarray(row["corr_vec"], float).copy()
    keep = [k for k, nm in enumerate(names) if nm not in ("arg_periastron", "eccentricity")]
    # entries at fixed parameters hold finite junk (a masked value that came back from a cache): by position
    # they are ignored
    row = dict(row, bit_index=8155, corr_vec=np.ma.masked_array(vec, mask=[False] * len(vec)))
    for nm in ("arg_periastron", "eccentricity"):
        row[f"{nm}_error"] = np.nan
    got_names, got = orbits.dr4_covariance(row)
    sub_cov = cov[np.ix_(keep, keep)]
    assert got_names == [names[k] for k in keep] and np.allclose(got, sub_cov)


def test_sample_companion_mass_dr4_checks_the_used_block_only():
    row, _ = _dr4_row(6)
    names = orbits.DR4_ORDER["Orbital"]
    n = len(names)
    vec = np.asarray(row["corr_vec"], float).copy()
    pos = {(i, j): k for k, (i, j) in enumerate((i, j) for j in range(n) for i in range(j))}
    w, t = names.index("arg_periastron"), names.index("t_periastron")
    vec[pos[(w, t)]] = 1.5                              # an impossible correlation outside the used block
    out = orbits.sample_companion_mass_dr4(dict(row, corr_vec=vec), 1.0, 0.0, n=200, seed=1)
    assert np.all(np.isfinite(out["m2"]))
    p, a = names.index("parallax"), names.index("semi_major_axis")
    vec[pos[(p, a)]] = 1.5                              # inside the used block: not positive definite
    with pytest.raises(np.linalg.LinAlgError):
        orbits.sample_companion_mass_dr4(dict(row, corr_vec=vec), 1.0, 0.0, n=200, seed=1)


def test_sample_companion_mass_dr4_bias_and_floor():
    row, _ = _dr4_row(2)
    names = orbits.DR4_ORDER["Orbital"]
    small = {f"{nm}_error": 1e-6 for nm in names}
    row = dict(row, **small, parallax=2.0, semi_major_axis=3.0, period=185.0)
    out = orbits.sample_companion_mass_dr4(row, 0.93, 0.0, n=2000, seed=3, parallax_bias=-0.05)
    fm = orbits.mass_function(3.0, 2.05, 185.0)               # corrected = parallax - bias
    assert np.median(out["m2"]) == pytest.approx(float(orbits.companion_mass(fm, 0.93)), rel=1e-4)
    out = orbits.sample_companion_mass_dr4(row, 0.93, 0.0, n=4000, seed=3, parallax_floor=0.01)
    assert np.std(out["parallax"]) == pytest.approx(0.01, rel=0.05)
