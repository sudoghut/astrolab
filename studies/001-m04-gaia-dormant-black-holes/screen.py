"""Server-side ADQL for the dark-companion screen, parameterised by Gaia release.

The mass function is evaluated on the Gaia server in nested subqueries
(the archive's ADQL parser rejects the fully inlined expression in a WHERE clause):

  q1: astrometric-orbit solutions (orbit_from: DR4 columns renamed, Campbell -> Thiele-Innes), quality pre-cut, G filled for pseudo-circular orbits
  q2: photocentre semi-major axis a0 [mas] from Thiele-Innes constants (DR3 doc eq. 7.15)
  q3: astrometric mass function f_M [Msun] = (a0/parallax)^3 / P_yr^2
  outer: f_M threshold + join photometry (gaia_source) and FLAME masses (AP_TABLES)

Kept separate from run.py so it can be inspected or run on DR4 release day.
"""

_DR3_TYPES = (
    "Orbital", "AstroSpectroSB1",
    "OrbitalTargetedSearch", "OrbitalTargetedSearchValidated",
    "OrbitalAlternative", "OrbitalAlternativeValidated",
)
# Per release, so setting DR4's list on release day never changes a DR3 query. DR4: set on release day by
# the mechanical rule (types whose tally shows Thiele-Innes constants), under the information barrier.
# DR4 (release day 2026-12-03, information barrier, log.md): the tally on the DR4 orbit view below
# (Thiele-Innes constants published or converted from the published Campbell elements) is non-zero
# for exactly these types. The literal rule on the raw table (published a_thiele_innes only) gives
# OrbitalAlternative alone, because DR4 publishes Campbell elements for the other astrometric orbits.
ASTROMETRIC_TYPES = {"dr3": _DR3_TYPES,
                     "dr4": ("AstroSpectroSB1", "AstroSpectroSB2", "Orbital", "OrbitalAlternative",
                             "OrbitalPoorlyConstrained", "VIMO")}

SCHEMAS = {"dr3": "gaiadr3", "dr4": "gaiadr4"}  # dr4: confirmed in TAP_SCHEMA 2026-12-03
# Table holding the FLAME columns: DR4 moved them from astrophysical_parameters to ap_xp (same
# names; FLAME with GSP-Phot inputs, as in DR3), confirmed in TAP_SCHEMA 2026-12-03.
AP_TABLES = {"dr3": "astrophysical_parameters", "dr4": "ap_xp"}

# Orbit columns under their DR3 names. DR3: the table itself. DR4 renames nss_solution_type ->
# solution_type, goodness_of_fit -> gof, corr_vec -> correlations, has no C/H Thiele-Innes constants,
# and publishes Campbell elements (semi_major_axis a0 [mas], inclination, arg_periastron,
# pos_ascending_node [deg]; DR4 documentation 11.2.4.3.1) except for OrbitalAlternative, which keeps
# Thiele-Innes constants. The view converts Campbell to Thiele-Innes with the DR3 convention
# (Halbwachs et al. 2023): A = a0(cw cO - sw sO ci), B = a0(cw sO + sw cO ci),
# F = -a0(sw cO + cw sO ci), G = -a0(sw sO - cw cO ci), so AG - BF = a0^2 cos i and the a0 computed
# downstream equals semi_major_axis. Published constants are used where present (COALESCE). The
# errors of converted constants are NULL (the archive's ADQL has no NULL literal or CASE, so C/H and
# their errors are not selected at all on DR4; ORBIT_ERR_PARAMS).
_CW, _SW = "COS(RADIANS(arg_periastron))", "SIN(RADIANS(arg_periastron))"
_CO, _SO = "COS(RADIANS(pos_ascending_node))", "SIN(RADIANS(pos_ascending_node))"
_CI, _A0 = "COS(RADIANS(inclination))", "semi_major_axis"
_DR4_TI = {
    "a": f"{_A0}*({_CW}*{_CO}-{_SW}*{_SO}*{_CI})",
    "b": f"{_A0}*({_CW}*{_SO}+{_SW}*{_CO}*{_CI})",
    "f": f"-{_A0}*({_SW}*{_CO}+{_CW}*{_SO}*{_CI})",
    "g": f"-{_A0}*({_SW}*{_SO}-{_CW}*{_CO}*{_CI})",
}
_PLAIN = ["source_id", "ra", "ra_error", "dec", "dec_error", "parallax", "parallax_error", "pmra", "pmra_error",
          "pmdec", "pmdec_error", "center_of_mass_velocity", "center_of_mass_velocity_error", "eccentricity",
          "eccentricity_error", "period", "period_error", "t_periastron", "t_periastron_error", "significance",
          "flags", "bit_index"]
_RENAMED = {"nss_solution_type": "solution_type", "goodness_of_fit": "gof", "corr_vec": "correlations"}  # DR4 names
# Campbell elements kept under their DR4 names for the DR4 covariance (T-077, astrolab.orbits.dr4_covariance)
_CAMPBELL = ["semi_major_axis", "arg_periastron", "pos_ascending_node", "inclination", "semi_amplitude_primary"]
ORBIT_VIEW_COLUMNS = {
    "dr4": (_PLAIN
            + [f"{v} AS {k}" for k, v in _RENAMED.items()]
            + [f"COALESCE({x}_thiele_innes, {e}) AS {x}_thiele_innes" for x, e in _DR4_TI.items()]
            + [f"{x}_thiele_innes_error" for x in _DR4_TI]
            + [f"{c}{e}" for c in _CAMPBELL for e in ("", "_error")]),
}
# Raw columns each release's orbit queries read (checked against TAP_SCHEMA before any source-level data).
ORBIT_RAW_COLUMNS = {
    "dr3": None,   # run.CORE_COLUMNS (DR3 names)
    "dr4": _PLAIN + ["solution_type", "gof", "correlations"] + [f"{c}{e}" for c in _CAMPBELL for e in ("", "_error")]
           + [f"{x}_thiele_innes{e}" for x in "abfg" for e in ("", "_error")],
}
# Orbit parameters selected with their errors: DR4 has no C/H Thiele-Innes constants.
_ERR_ALL = ["ra", "dec", "parallax", "pmra", "pmdec", "a_thiele_innes", "b_thiele_innes", "f_thiele_innes",
            "g_thiele_innes", "c_thiele_innes", "h_thiele_innes", "center_of_mass_velocity",
            "eccentricity", "period", "t_periastron"]
ORBIT_ERR_PARAMS = {"dr3": _ERR_ALL,
                    "dr4": [p for p in _ERR_ALL if p not in ("c_thiele_innes", "h_thiele_innes")] + _CAMPBELL}


def orbit_from(release="dr3") -> str:
    """FROM item with the release's orbits under DR3 column names (DR3: the table itself)."""
    s = SCHEMAS[release]
    cols = ORBIT_VIEW_COLUMNS.get(release)
    if cols is None:
        return f"{s}.nss_two_body_orbit"
    return f"(SELECT {', '.join(cols)} FROM {s}.nss_two_body_orbit)"

_COLS = "source_id, nss_solution_type, period, period_error, eccentricity, parallax, parallax_error, significance, goodness_of_fit, flags"


def mass_function_subquery(release="dr3", plx_snr_min=5.0, types=None) -> str:
    """types: override of ASTROMETRIC_TYPES[release] (post-hoc counts only; None keeps the text unchanged)."""
    s = SCHEMAS[release]
    types = ", ".join(f"'{t}'" for t in (ASTROMETRIC_TYPES[release] if types is None else types))
    if release in ORBIT_VIEW_COLUMNS:
        # DR4: read the raw table directly (renamed columns, Campbell -> Thiele-Innes as in the view).
        # The view as one more nesting level makes the archive fail ("obtainedDataType is null").
        cols = ", ".join(f"{_RENAMED[c.strip()]} AS {c.strip()}" if c.strip() in _RENAMED else c.strip()
                         for c in _COLS.split(","))
        ti = ", ".join(f"COALESCE({x}_thiele_innes, {e}) AS t{x}" for x, e in _DR4_TI.items())
        q1 = (
            f"SELECT {cols}, {ti} FROM {s}.nss_two_body_orbit "
            f"WHERE {_RENAMED['nss_solution_type']} IN ({types}) AND parallax > 0 "
            f"AND parallax/parallax_error > {plx_snr_min}"
        )
    else:
        q1 = (
            f"SELECT {_COLS}, a_thiele_innes AS ta, b_thiele_innes AS tb, f_thiele_innes AS tf, "
            f"COALESCE(g_thiele_innes, -a_thiele_innes*f_thiele_innes/b_thiele_innes) AS tg "
            f"FROM {s}.nss_two_body_orbit "
            f"WHERE nss_solution_type IN ({types}) AND parallax > 0 AND parallax/parallax_error > {plx_snr_min}"
        )
    u = "0.5*(q1.ta*q1.ta+q1.tb*q1.tb+q1.tf*q1.tf+q1.tg*q1.tg)"
    v = "(q1.ta*q1.tg-q1.tb*q1.tf)"
    cols1 = ", ".join(f"q1.{c.strip()}" for c in _COLS.split(","))
    q2 = f"SELECT {cols1}, SQRT({u}+SQRT(POWER({u},2)-POWER({v},2))) AS a0_mas FROM ({q1}) AS q1"
    cols2 = ", ".join(f"q2.{c.strip()}" for c in _COLS.split(","))
    q3 = (
        f"SELECT {cols2}, q2.a0_mas, "
        f"POWER(q2.a0_mas/q2.parallax, 3)/POWER(q2.period/365.25, 2) AS f_m FROM ({q2}) AS q2"
    )
    return q3


def screen_from_where(release="dr3", fm_min=0.25, plx_snr_min=5.0, types=None) -> str:
    """FROM ... WHERE ... clause, usable with fetch.tap_count for a server-side size check."""
    return f"({mass_function_subquery(release, plx_snr_min, types)}) AS q WHERE q.f_m > {fm_min}"


FLAME_COLS = ("mass_flame", "mass_flame_lower", "mass_flame_upper", "radius_flame")


def screen_adql(release="dr3", fm_min=0.25, plx_snr_min=5.0, flame=True) -> str:
    """Screen query. flame=True selects all FLAME_COLS (the DR3 text); a list selects only those
    (a release lacking some); False/[] drops the FLAME join. The caller fills missing ones with NaN."""
    s = SCHEMAS[release]
    cols = ", ".join(f"q.{c.strip()}" for c in _COLS.split(","))
    ap = list(FLAME_COLS) if flame is True else [c for c in FLAME_COLS if flame and c in flame]
    ap_cols = ", " + ", ".join(f"ap.{c}" for c in ap) + " " if ap else " "
    ap_join = f"LEFT OUTER JOIN {s}.{AP_TABLES[release]} AS ap ON ap.source_id = q.source_id " if ap else ""
    return (
        f"SELECT {cols}, q.a0_mas, q.f_m, "
        f"g.ra, g.dec, g.l, g.b, g.phot_g_mean_mag, g.bp_rp, g.ruwe"
        f"{ap_cols}"
        f"FROM ({mass_function_subquery(release, plx_snr_min)}) AS q "
        f"JOIN {s}.gaia_source AS g ON g.source_id = q.source_id "
        f"{ap_join}"
        f"WHERE q.f_m > {fm_min}"
    )
