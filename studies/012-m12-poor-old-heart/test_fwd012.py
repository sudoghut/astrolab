"""Offline tests of R22-FWD (README 4.16, T-072)."""
import numpy as np

import fwd012 as FW


def test_precise_parallaxes_give_hard_counts():
    # a star at the Centre direction with a precise parallax at 8.122 kpc is inside; one at 2 kpc is not
    l = np.array([0.0, 0.0]); b = np.array([0.0, 0.0])
    plx = np.array([1 / 8.122, 1 / 2.0]); err = np.array([1e-4, 1e-4])
    p3, pc = FW.inside_probabilities(l, b, plx, err, "sph", [2.7], 0.0, 8.122, 4.0, k=600)
    assert p3[0] > 0.99 and p3[1] < 0.01 and pc[0] > 0.99


def test_noisy_parallax_pulled_inwards_and_counts():
    l = np.array([0.0]); b = np.array([0.0])
    p3_noisy, _ = FW.inside_probabilities(l, b, np.array([1 / 3.0]), np.array([0.2]), "sph", [2.7], 0.0, 8.122)
    p3_sharp, _ = FW.inside_probabilities(l, b, np.array([1 / 3.0]), np.array([1e-4]), "sph", [2.7], 0.0, 8.122)
    assert p3_noisy[0] > p3_sharp[0]
    c = FW.expected_counts(np.array([-2.5, -1.2, -0.5]), np.array([0.5, 1.0, np.nan]))
    assert c["-2.0"]["expected"] == 0.5 and c["-1.0"]["expected"] == 1.5 and c["-1.0"]["n_without_parallax"] == 0
    assert c["-1.5"]["sd"] == 0.5


def test_window_label_and_models():
    assert FW.window_label([17500, 18000, 18800]) == "consistent at every zero point"
    assert FW.window_label([16000, 18000]) == "consistent only at some zero points"
    assert FW.window_label([20000, 22000]) == "not consistent at any zero point"
    r2 = np.array([[4.0]]); z2 = np.array([[1.0]])
    assert np.isclose(FW.log_density("flat", [2.0, 1.0], r2, z2), FW.log_density("sph", [2.0], r2, z2)).all()


def test_off_plane_and_density_gate():
    l = np.array([0.0]); b = np.array([20.0])
    d = 8.122 / np.cos(np.radians(20.0))      # above the Centre: R about 0, r about 2.96 kpc
    p3, pc = FW.inside_probabilities(l, b, np.array([1 / d]), np.array([1e-4]), "sph", [2.7], 0.0, 8.122, k=800)
    assert pc[0] > 0.99 and p3[0] > 0.99
    lo, _ = FW.inside_probabilities(l, b, np.array([1 / d]), np.array([1e-4]), "flat", [2.7, 0.4], 0.0, 8.122, k=800)
    assert lo[0] > 0.99
    # the zero point changes the posterior
    a, _ = FW.inside_probabilities(np.array([0.0]), np.array([0.0]), np.array([1 / 6.0]), np.array([0.05]), "sph",
                                   [2.7], 0.0, 8.122)
    c, _ = FW.inside_probabilities(np.array([0.0]), np.array([0.0]), np.array([1 / 6.0]), np.array([0.05]), "sph",
                                   [2.7], 0.04, 8.122)
    assert abs(c[0] - a[0]) > 1e-3
    assert FW.density_gate({"a": "x", "b": "x"}) == "x"
    assert FW.density_gate({"a": "x", "b": "y"}) == "undetermined (density)"


def test_straddling_and_two_centres():
    assert FW.window_label([16000, 20000]) == "consistent only at some zero points"
    assert FW.density_gate({"a": "not consistent at any zero point", "b": "not consistent at any zero point"},
                           {"0": [16000, 20000]}) == "undetermined (density)"
    assert FW.density_gate({"a": "not consistent at any zero point"}, {"0": [20000, 21000]}) == \
        "not consistent at any zero point"
    # the density centre (R0_density) moves the posterior; the count boundary stays at R0
    l = np.array([0.0]); b = np.array([0.0])
    a, _ = FW.inside_probabilities(l, b, np.array([1 / 5.0]), np.array([0.05]), "sph", [2.7], 0.0, 8.122)
    c, _ = FW.inside_probabilities(l, b, np.array([1 / 5.0]), np.array([0.05]), "sph", [2.7], 0.0, 8.122,
                                   R0_density=9.0)
    assert abs(a[0] - c[0]) > 1e-3


def test_pit_uniform_for_the_true_prior():
    from model012 import cut_ii
    rng = np.random.default_rng(1)
    n = 3000
    l = rng.uniform(-30, 30, n); b = rng.uniform(5, 30, n) * rng.choice([-1, 1], n)
    # draw true distances from the prior along each line of sight (sph sigma 2.7, R0 8.2) on a fine grid
    from model012 import dist_grid
    d, plx, w = dist_grid(0.2, 30.0, 2000)
    true = np.empty(n)
    for i in range(n):
        lr = np.radians(l[i]); br = np.radians(b[i])
        r2 = d * d - 2 * d * 8.2 * np.cos(br) * np.cos(lr) + 8.2 ** 2
        pw = w * plx ** -4.0 * np.exp(-r2 / (2 * 2.7 ** 2))
        true[i] = rng.choice(plx, p=pw / pw.sum())
    err = np.full(n, 0.05)
    g = np.full(n, 14.0); bp_rp = np.full(n, 1.5)
    obs = true + rng.normal(0, err)               # zp = 0
    sel = obs < cut_ii(g, bp_rp)
    pit = FW.pit_values(l[sel], b[sel], obs[sel], err[sel], g[sel], bp_rp[sel], "sph", [2.7], 0.0, 8.2, k=600)
    sm = FW.pit_summary(pit)
    assert sm["D"] < 0.05 and sm["calibrated"]
    bad = FW.pit_summary(FW.pit_values(l[sel], b[sel], obs[sel], err[sel], g[sel], bp_rp[sel], "sph", [1.0], 0.0,
                                       8.2, k=600))
    assert bad["D"] > sm["D"]

