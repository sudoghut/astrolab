# M4: Gaia dormant black holes - DR3 reproduction and DR4-ready screen

> 中文：[README.zh.md](README.zh.md) · Web page online: [https://sudoghut.github.io/astrolab/studies/001-m04-gaia-dormant-black-holes/web/](https://sudoghut.github.io/astrolab/studies/001-m04-gaia-dormant-black-holes/web/)

> Sections 1-4 were written on 2026-11-11 BEFORE run.py (pre-registration).
> Later edits to them must carry a dated note.

## 1. Question

1. Can Gaia DR3 NSS astrometric orbits alone (no RV follow-up) reproduce the
   dark-companion masses of Gaia BH1 and BH2 published by El-Badry et al. (2023a,b)?
2. Can a fully server-side screen of all DR3 astrometric orbital solutions recover
   the known dormant compact objects (BH1, BH2, and the 21 neutron-star candidates of
   El-Badry et al. 2024) while downloading only MB-scale data?
3. Is that screen ready to run on Gaia DR4 (2026-12-02) by changing one parameter?

## 2. Hypotheses and decision criteria

**R1 (BH1).** The DR3 `Orbital` solution of source 4373465352415301632 with
M1 = 0.93 +/- 0.05 Msun (El-Badry et al. 2023a, Sec. 2.1) gives M2 consistent with
the published 9.62 +/- 0.18 Msun: |M2_ours - 9.62| < 2 sigma_combined.

**R2 (BH2).** The DR3 `AstroSpectroSB1` solution of 5870569352746779008 with
M1 = 1.07 +/- 0.19 Msun (El-Badry et al. 2023b, Sec. 3.5) gives M2 consistent with
8.9 +/- 0.3 Msun at 2 sigma. *Expectation noted in advance:* the DR3 period
(1352 +/- 45 d) differs from the RV-constrained 1277 d, so a moderate offset would not
be surprising; if R2 fails we report the offset and its cause rather than tuning.

**S1 (screen size and BH recovery).** The server-side screen returns < 50,000 rows
(< 20 MB) and both BH1 and BH2 appear with M2 > 3 Msun using their published M1.

**S2 (NS-candidate recall).** At least 19 of the 21 El-Badry et al. (2024) candidates
(>= 90%) pass the server-side pre-selection (`f_M > 0.25 Msun`). Recall below this
means the pre-selection is too aggressive for DR4 and must be loosened.

**S3 (new candidates, exploratory).** The number of solutions with M2 > 3 Msun under
an M1 estimate from Gaia FLAME (`astrophysical_parameters.mass_flame`, fallback 1 Msun)
is reported with no prior expectation. Each is labelled: known (literature) / likely
spurious (quality flags) / unexplained. No discovery claim is made in this study.

**D1 (DR4 readiness).** The same code produces valid ADQL for `release="dr4"` (schema
`gaiadr4`) and runs end to end for `release="dr3"`.
*Note 2026-11-14 (design plan 008):* the check now uses the schema mapped to `dr4` in
`screen.SCHEMAS` (`gaiadr4` unless release day shows otherwise) instead of the literal name; the
meaning of D1 is unchanged. D1 is a DR3-run criterion and is "not applicable" on the DR4 run.

### DR4 addendum to section 2 (2026-11-14, written before the DR4 release; pre-registration)

Evaluated on the DR4 run only (`PARAMS["release"] = "dr4"`). The DR3 criteria above are not
changed and keep being checked against the archived DR3 results in `results/dr3/`. All DR4
criteria are computed by `run.py` (design plan 008), not by hand on the day.

**Definitions used below.**
- *Information barrier*: the release-day decisions below (astrometric types, non-validated types,
  `covariance_trusted`, the DR4 reference epoch used for `epoch_gap_yr`, and - note 2026-11-14,
  before the release - the RV-amplitude column and the DR3-DR4 cross-match table specification or
  "none published") are made from metadata and documentation only (TAP_SCHEMA, the
  server-side type tally, an aggregate query that returns only counts per type, the DR4 data model
  and release papers; no source-level row or value is inspected) and logged in `log.md`, with the
  `PARAMS` / `RELEASES` / `screen.py` change committed, before any source-level DR4 data (targets,
  controls, survivors, screen) are fetched. They cannot be revisited after such data are seen
  without being reported as a post-hoc change.
- *Astrometric types*: mechanically, the DR4 solution types for which the server-side tally
  `SELECT nss_solution_type, COUNT(*), COUNT(a_thiele_innes) ... GROUP BY nss_solution_type` shows
  Thiele-Innes constants (COUNT(a_thiele_innes) > 0); `ASTROMETRIC_TYPES["dr4"]` in `screen.py`
  (one list per release since 2026-11-14, so DR3 queries are unaffected) is set to exactly this list
  (run-book step 1).
- *Non-validated types*: `PARAMS["unvalidated_types"]`. For DR4 these are the solution types the
  DR4 documentation (data model or release papers) describes as not validated or of lower
  reliability, decided from the documentation, written into `log.md` and into `PARAMS` with a date
  before the vetting query is fetched. Changing this formal parameter is a change to this
  pre-registration and is recorded as such.
- *Resolution*: a DR3 source_id "resolves" if it is present in DR4 `gaia_source` and passes the
  identity check, or else, if DR4 publishes a DR3-DR4 cross-match (neighbourhood) table, if that
  table maps it to a DR4 source (the neighbour with the smallest angular distance; two neighbours
  within 0.1 arcsec of the same distance, or a failed identity check, mean no match); the mapped
  DR4 id is then used. Identity check: against the DR3 position and G magnitude archived for all
  109 DR3 ids the study uses (the 87 DR3 rows with M2 > 3 Msun, the 21 NS candidates, BH3 and the
  literature-labelled sources; `results/dr3/reference_ids.json`), with the DR3 position moved to the
  DR4 reference epoch using the DR4 proper motion (no propagation if DR4 has none), the offset is
  < 2 arcsec and |G_DR4 - G_DR3| < 0.3 mag. A source that does not resolve is reported as
  `unresolved`, with the reason (not found / ambiguous: several rows for the id / offset / magnitude),
  and is never counted as a
  scientific outcome. Large-amplitude variable giants can fail the magnitude check; this errs
  towards `unresolved`, and the count is reported.
- *Missing data* (note 2026-11-14, design plan 008, before the release): a FLAME value that is
  NULL, a FLAME column the release lacks, and a FLAME value that is ambiguous (several FLAME rows for
  one source) all count as absent. A missing `gaia_source` or `astrophysical_parameters` table (or
  a TAP_SCHEMA lookup that lists neither) stops the run before any source-level data are fetched:
  it needs a release-day decision, logged under the information barrier.
- *Primary solution (R-sel)*, applied per source everywhere (targets, controls, survivors, new
  candidates): among the source's solutions of astrometric type, prefer validated over
  non-validated; among those prefer `AstroSpectroSB1`, then `Orbital`, then the other types; ties
  by the highest `significance`, then the smallest |`goodness_of_fit`|, then the lexicographically
  smallest `nss_solution_type`, then the smallest `period`, then the Thiele-Innes constants A, B, F,
  G ascending (missing values sort last; rows equal on all of these are one solution), so the choice
  never depends on row order. All solutions are saved; the
  criteria use the primary.
- *Vetoes*: (i) type veto: the primary solution is of a non-validated type; (ii) RV veto: DR4
  `rv_amplitude_robust` < `PARAMS["rv_ratio_min"]` (0.5) x the min-to-max RV range predicted from
  the primary orbit (2K with cos i = (AG - BF)/a0^2, as in section 5). On DR4 the RV veto applies
  only if P < 1000 d (at least two orbits within the ~66-month DR4 baseline) and e < 0.8 (a
  short periastron spike can fall between sparse RV epochs), and the column exists; otherwise it
  is "not applicable", never a veto. A missing eccentricity means a pseudo-circular solution, for which Gaia fixes
  e = 0 (note 2026-11-14, before the release; the DR3 code already used e = 0 in this case). Even within these limits, a sparsely sampled orbit can show a
  smaller range than predicted, so an RV veto is evidence, not proof. If DR4 renames the column,
  its documented successor with the same definition is used (`RELEASES[...]["rv_amplitude_column"]`;
  a configured name absent from TAP_SCHEMA stops the run, so a typo cannot switch the veto off), decided and logged in `log.md`
  before the vetting query (like the type list); if there is none, the RV veto is not applicable.
- *Uncertainties*: the DR4 entry of `RELEASES` in `run.py` has `covariance_trusted = False` until
  the `corr_vec` parameter order is confirmed on release day (run-book step 1.5) from documentation
  only (the DR4 data model or a DPAC `nsstools` release for DR4), and the change is logged, before
  the first formal DR4 run; while it is False, R1-R3 are "not evaluable" and only central values
  are reported. If it is changed after any formal DR4 run, that earlier run is reported as well.
  After the barrier, a `corr_vec` length check on BH1 may only set it back to False (reported),
  never to True.
  `RELEASES` is part of this pre-registration: any other change to it is recorded as such.

*Release-day decisions (2026-12-03, T-002; information barrier: from TAP_SCHEMA, aggregate tallies
and the DR4 documentation only, committed before any source-level DR4 data were fetched).*
DR4 was found to differ from DR3 in ways the addendum anticipated only in part:
- Schema `gaiadr4`; reference epoch 2017.5 (`epoch_gap_yr` = 1.5, as assumed).
- `nss_two_body_orbit` renames `nss_solution_type` -> `solution_type`, `goodness_of_fit` -> `gof`,
  `corr_vec` -> `correlations`, and has no C/H Thiele-Innes constants. It publishes Campbell
  elements (`semi_major_axis` a0 [mas], `inclination`, `arg_periastron`, `pos_ascending_node`) for
  the astrometric orbits (DR4 documentation 11.2.4.3.1); only `OrbitalAlternative` keeps the
  Thiele-Innes constants. The run reads the table through a view (`screen.orbit_from`) that restores
  the DR3 names and converts Campbell to Thiele-Innes with the DR3 convention; on all 132,616
  `OrbitalAlternative` rows the converted constants agree with the published ones to 3e-13 mas
  (largest absolute difference; the constants reach 467 mas), and AG - BF = a0^2 cos i holds to
  1e-15 on every type (aggregate checks). No angle is NULL for these six types (aggregate counts),
  so no solution drops out of the conversion.
- **Amendment to the astrometric-type rule (pre-registration change, before source-level data).**
  The literal rule (types whose tally shows published Thiele-Innes constants) gives
  `OrbitalAlternative` alone, because DR4 publishes Campbell elements for the other astrometric
  orbits; the rule was written assuming DR4 kept the DR3 parameterisation. It is applied instead to
  the view (published or converted Thiele-Innes constants), which gives `AstroSpectroSB1`,
  `AstroSpectroSB2`, `Orbital`, `OrbitalAlternative`, `OrbitalPoorlyConstrained`, `VIMO`
  (4,339,110 solutions).
- Non-validated types (`PARAMS["unvalidated_types"]`, formal parameter): `OrbitalPoorlyConstrained`
  (the documentation calls these "bonus" solutions with significance < 5, a significant portion of
  which may be noise) and `OrbitalAlternative` ("mainly for low S/N systems"; DR3's non-validated
  type). DR4 has no `OrbitalTargetedSearch` type. The DR3 value is kept in `results/dr3/summary.json`.
- **Amendment (FLAME table).** The addendum says a missing `astrophysical_parameters` table stops the
  run for a release-day decision. DR4 has no such table; the FLAME columns (same names; FLAME with
  GSP-Phot inputs, as in DR3) are in `ap_xp`, which takes its place (`screen.AP_TABLES`). The
  decision changes M1 (and so M2 and the `mass-below` label) relative to stopping.
- **Amendment (RV table).** `rv_amplitude_robust` (same name and definition) moved from
  `gaia_source` to `all_source_rvs`; the addendum's "documented successor" clause covers a renamed
  column, and is extended here to a moved one: it is read from `all_source_rvs`
  (`RELEASES["dr4"]["rv_amplitude_table"]`). Several RV rows for one source make its RV amplitude
  absent (counted as `ambiguous_rv_sources`), so the RV veto is not applicable to it.
- Cross-match: `dr3_neighbourhood` with `dr3_source_id`, the DR4 id in `source_id` (not
  `dr4_source_id` as assumed) and `angular_distance` in mas.
- `covariance_trusted` stays False: the `correlations` order is documented (`bit_index`), but it
  covers Campbell elements, and `astrolab.orbits` propagates Thiele-Innes covariances; extending it
  is a core-library change with its own review. R1-R3 are therefore "not evaluable" and only central
  values are reported.

**R1-DR4, R2-DR4.** Same rule as on DR3 (|M2_ours - M2_paper| < 2 sigma_combined), using the
primary DR4 solution of BH1 and BH2 with the M1 values of section 2. No DR4 solution or unresolved:
"not evaluable". R1b (comparison with the published DR3-only solution) is a DR3-only check and is
not evaluated on DR4.

**R3 (BH3).** If BH3 (4318465066420528000) resolves and has a DR4 solution of astrometric type,
M1 = 0.76 +/- 0.05 Msun (Gaia Collaboration, Panuzzo et al. 2024, arXiv:2404.10486v2, Table 3)
gives M2 consistent with the published 32.70 +/- 0.82 Msun: |M2_ours - 32.70| < 2 sigma_combined.
No DR4 solution: "not evaluable", not a failure.
*Expectation noted in advance:* the published mass comes from a pre-release run (NSS 4.1) of the
same pipeline on the same ~66 months of data, with a combined astrometric + RV (`AstroSpectroSB1`)
solution: f_M = 31.23 +/- 0.81 Msun, P = 4253.1 +/- 98.5 d. For an `AstroSpectroSB1` solution our
f_M = (a0/parallax)^3 / P^2 is the same quantity as their a1-based f_M (the parallax of that
solution is a0/a1), so no method offset is expected; their astrometry-only solution has f_M =
32.03 +/- 0.64 Msun, mostly because of its shorter period (4194.7 d), and would give M2 about
0.8 Msun higher. R3 is therefore a check of consistency between NSS 4.1 and the final DR4
pipeline, not an independent measurement.

**S1-DR4.** The DR4 screen returns < 50,000 rows (counted on the server first; at >= 50,000 S1-DR4
fails, the screen is not fetched, and the screen-dependent item S3-DR4 is "not evaluable" while
the rest is still computed; a tightened screen run afterwards is post-hoc and its S3 numbers are
never read as the pre-registered result), and each of BH1, BH2, BH3 that resolves and has a
DR4 solution has M2 > 3 Msun with its published M1 on its primary solution; a missing target is
listed as "not evaluable" for this part. At least 2 of the 3 targets must be evaluable for this
part to pass; with fewer, S1-DR4 is "not evaluable" (never a pass for lack of data).

**S2-DR4.** Of the 21 El-Badry et al. (2024) candidates, N<sub>eval</sub> are those that resolve and have a
DR4 solution of astrometric type; a candidate passes if its primary solution meets the screen
cuts (astrometric type, parallax S/N > 5, f_M > 0.25 Msun; the same meaning as `in_screen` on DR3),
evaluated on the fetched solution, so S2-DR4 does not depend on fetching the screen.
Pass: N<sub>eval</sub> >= 15 and passed >= ceil(0.9 N<sub>eval</sub>). N<sub>eval</sub> < 15: "not evaluable". The catalogue
recall (how many of the 21 have any DR4 solution) is reported separately. As on DR3, this test is
weak (the weakest DR3 f_M was 0.41 against a 0.25 cut).

**V-DR4 (vetoes on controls).** Controls: BH1, BH2, BH3 and the 21 NS candidates. A control is
vetoed if its primary solution is vetoed by (i) or (ii). Controls without a DR4 solution or
unresolved are listed and not counted; N<sub>ctrl</sub> is the number counted. Pass: N<sub>ctrl</sub> >= 15 and no
counted control is vetoed; N<sub>ctrl</sub> < 15: "not evaluable". The number of counted controls to which
the RV veto applies is reported with it (on DR3 it was 4 of 23): below 5 the RV half of the test
is reported as weak. A vetoed control means the veto rules fail on DR4; they are reported and not
retuned.

**F-DR4 (the 51 DR3 survivors).** Each of the 51 DR3 candidates that were not known, not vetoed
and not refuted gets exactly one label, the first that applies:
1. `unresolved` (see Resolution);
2. `solution-gone`: no DR4 solution of astrometric type;
3. `type-vetoed`: the primary solution is of a non-validated type;
4. `insufficient`: the primary solution's parallax <= 0 or parallax S/N <= 5, or a missing
   period, period error or a0 (of the DR4 primary solution, or of the archived DR3 values; note
   2026-11-14, before the release);
5. `rv-vetoed`: the RV veto applies and fires;
6. `mass-below`: M2 <= 3 Msun with M1 = DR4 FLAME `mass_flame` if it is a finite number for that source (a missing column or
   a NULL value counts as absent), else the DR3 `m1_used`;
7. `period-changed`: |P_DR4 - P_DR3| >= 3 sqrt(sigma_P,DR3^2 + sigma_P,DR4^2);
8. `persists`: none of the above.
Also reported, not used for labels: P_DR4/P_DR3 (values near 0.5 or 2 flagged as possible
aliases) and a0_DR4/a0_DR3. For P_DR3 > ~1000 d (beyond the DR3 baseline) the period test is weak.
The counts per label are the result, with the number of survivors to which the RV veto applied
(28 of the 51 have P_DR3 > 1000 d, so for them `persists` rests on period and mass only). No
discovery claim: `persists` means "still a candidate".

**S3-DR4 (new candidates, exploratory).** Membership: DR4 sources with at least one screen row of
M2 > 3 Msun (FLAME M1, fallback 1 Msun) that are not one of the 87 DR3 rows with M2 > 3 Msun after
resolution. Their primary solution is chosen among all their DR4 solutions (fetched for these
sources, not only the screen rows); labels, vetoes and the reported "primary M2 > 3" count use the
primary. Their ids are saved in full (in their own result files, so each stays under 1 MB). They are checked
against literature published after DR3 (including the Gaia DR4 release papers). No prior
expectation and no discovery claim.

### Post-hoc DR4 decomposition (T-078; written 2026-12-03 after the DR4 results and the referee, before this analysis is run)

Not a criterion: no DR4 verdict or label of the DR4 addendum changes. It answers the referee's
questions (section 6c) with readouts defined here before the code runs; they are not blind: the referee
already estimated (a)-(c) from the cached data, and the shift and the G_RVS limit were chosen with the
data in view, so these are reproducible readouts, not tests. It is computed by
`run.py` on the DR4 run from data the run already fetches (plus `grvs_mag` from `all_source_rvs`
and one server-side count) and saved in `summary.json` under `post_hoc_dr4`, with per-survivor
columns added to `survivors_dr4.json`. Knobs: `PARAMS["post_hoc"]`.

- *Sample*: the 51 DR3 survivors (F-DR4); the matched set is those with a DR4 primary solution.
- *(a) 2 x 2 decomposition*: for each matched survivor, M2 in four cells, {DR3 orbit, DR4 orbit}
  x {DR3 M1, DR4 M1}. DR3 orbit: the archived DR3 f_M (`results/dr3/bh_candidates.json`); DR4
  orbit: f_M of the DR4 primary; DR3 M1: the archived `m1_used`; DR4 M1: as in F-DR4 (DR4 FLAME if
  finite, else the DR3 `m1_used`). Readouts: the number with M2 > 3 Msun in each cell; among the
  F-DR4 `mass-below` survivors, "M1-driven" = M2(DR4 orbit, DR3 M1) > 3 and "orbit-driven" = the rest.
- *(b) Parallax arm*: DR4 orbit and DR4 M1 with the parallax shifted by +delta and -delta
  (`plx_shift_mas` = 0.03 mas: DR4 parallaxes are smaller than DR3 by a median 0.03 mas, so +delta moves
  towards DR3; both signs are computed; f_M scales as parallax^-3).
  Readouts: the number of matched survivors and of F-DR4 `persists` with M2 > 3 under each shift;
  the central M2 of BH1, BH2, BH3 under each shift and, for BH1 and BH2, with the DR3 parallax.
- *(c) External M1 arm*: for matched survivors flagged as giants by the study's existing rule
  (DR4 FLAME radius > 3 Rsun, or M<sub>G</sub> < 3 and BP-RP > 0.9), M1 set to each value of `giant_m1`
  (1.0 and 1.5 Msun) with the DR4 orbit. Readout: the number of F-DR4 `persists` with M2 > 3 for
  each value; also the number of `persists` with M2 > M1 (DR4 orbit and M1).
- *(d) RV informativeness*: a control or survivor whose RV veto is applicable is "RV-informative"
  if its `all_source_rvs.grvs_mag` <= `rv_grvs_max` (12.0, about the DR3 coverage of
  `rv_amplitude_robust`). Readouts: the number of RV-informative controls, how many of them are
  RV-vetoed, and "RV half weak" if fewer than 5 are informative (the threshold of V-DR4); the same
  counts for the survivors.
- *(e) Type exclusion*: the server-side count of the screen without the types in
  `exclude_types` (VIMO: the semi-major axis is that of the variable component; AstroSpectroSB2:
  luminous companion). Descriptive; S1-DR4 is not re-judged.
- DR4 known-issue lists (560 solutions to exclude, 686 with swapped components) are checked only if
  DPAC publishes them as an archive table or a small file; otherwise "not checked" is reported.

### Post-hoc R1-R3 with the DR4 covariance (T-077; written 2026-12-03 after the DR4 run, before this analysis is run)

Not a criterion. The DR4 addendum fixed `covariance_trusted = False` until the `corr_vec` order was confirmed, and
it allows that switch to go from True to False only after the information barrier, never to True. So the
pre-registered R1-R3 stay "not evaluable" for good. This section adds the same comparison as a post-hoc check,
with the covariance now built from DR4's documented order.

- *Order.* The DR4 data model (`nss_two_body_orbit`, field `bit_index`) lists the correlated parameters per type.
  Orbital: ra, dec, parallax, pmra, pmdec, semi_major_axis, arg_periastron, pos_ascending_node, inclination,
  eccentricity, period, t_periastron. AstroSpectroSB1: the first nine, then semi_amplitude_primary,
  center_of_mass_velocity, eccentricity, period, t_periastron. The bits after the leading 1 of `bit_index` are these
  parameters in this order (the last one is the Least Significant Bit); a cleared bit is a fixed parameter, and its
  correlations are NaN. The data model's Circular and Faceon rows (8155, 8167, 32635) clear exactly the expected
  bits, which confirms the bit convention and the positions of the angles and the eccentricity independently of
  the data; the order of the other parameters rests on the data model's list. `correlations` is the column-major upper triangle over
  the fitted parameters (`astrolab.orbits.dr4_covariance`).
- *Seen before writing this.* The DR4 run's central M2 (BH1 10.36, BH2 10.28, BH3 34.50), the T-078 readouts (with
  the DR3 parallax BH1 9.89 and BH2 8.26) and the referee's rough expectation (R1 near 2 sigma, R2 above 2.5 sigma).
  Also the three targets' `bit_index` and the number of finite correlations (12 parameters and 66 for BH1 and BH2,
  Orbital Elliptical; 14 and 91 for BH3, AstroSpectroSB1 Elliptical; exploration `dr4_target_correlations.py`).
  No covariance-based M2 has been computed.
- *Rule.* The same as R1-R3: M2 from 20,000 draws of (parallax, semi_major_axis, period) from their joint DR4
  covariance, with M1 ~ N(M1, sigma_M1) of section 2 (seed 42, as in DR3); sigma_ours = half the 16-84%
  range; pass if |M2_median - M2_paper| < 2 sigma_combined, sigma_combined = hypot(sigma_ours, sigma_paper).
  Labels: "post-hoc pass" or "post-hoc fail" for each of BH1, BH2 and BH3, or "not evaluable (<reason>)" when the
  covariance cannot be built (wrong length, a fitted parameter without an error, the (parallax,
  semi_major_axis, period) block not positive definite).
- *Expected (stated now).* From the central values and the T-078 parallax readout: BH3 within 2 sigma (its central
  value is about 2 sigma_paper high and sigma_ours adds in quadrature); BH2 high, the most likely post-hoc fail;
  BH1 a toss-up (its central value is about 4 sigma_paper high, but its DR4 sigma_ours is not yet known). Either way, the reading notes that BH2's DR4 primary is an astrometry-only solution while the
  paper's mass uses RVs, and that no parallax zero-point is applied.
- *Rerun.* Exposing the Campbell columns changes the text of every DR4 query, so the rerun fetches the DR4
  solutions again (counts and the screen count are server-side; the solution queries are under 100 rows). The
  pre-registered DR4 verdicts, labels and counts are compared with the committed run before the results are
  committed, and any difference is reported in log.md.
- Output: `summary.json` `post_hoc_dr4.r_dr4_covariance` and `reproduction.json` (`post_hoc_dr4_covariance` per
  target). The pre-registered verdicts in `summary.dr4.R` are unchanged.

### Post-hoc R1-R3 and survivor masses with the DR4 parallax bias (T-081; written 2026-12-03 after T-077, before this analysis is run)

Not a criterion; nothing pre-registered changes. The T-077 referee found that the uncorrected DR4 parallax probably
drives the high post-hoc masses. This repeats the T-077 rule and the survivor masses with the bias correction.

- *Correction ([V], read 2026-12-03).* The DR4 parallax-bias page says that the corrected parallax is parallax minus
  `tentative_parallax_bias` ("note the minus sign!"; https://www.cosmos.esa.int/web/gaia/dr4-parallax-bias-correction).
  The bias is computed for single stars, but the DR4 dormant-black-hole paper (Gaia Collaboration, Mazeh et al.,
  arXiv:2612.04279, Sect. 2.1) applies it to astrometric binaries, citing a validation (Fabricius et al. 2026) that
  it improves their parallaxes, and adds Gaussian noise of 7 micro-arcsec "to take the uncertainty on the parallax
  bias into account". We do the same: the orbit
  solution's parallax minus the same source's `gaia_source.tentative_parallax_bias`, and 0.007 mas added in
  quadrature to the parallax variance (`PARAMS["post_hoc"]["plx_floor_mas"]`). A source without a bias value is
  reported as such and not corrected.
- *Targets.* The T-077 rule (20,000 draws, seed 42, M1 of section 2, the 2 sigma rule against the original papers),
  labels "post-hoc pass" or "post-hoc fail". Reported descriptively alongside: the deviation from the DR4 paper's
  Table 1 masses (BH1 8.69 ± 0.20, BH2 8.89 ± 0.15, BH3 31.11 +0.62/−0.60 Msun; [V] from the arXiv HTML), which use
  improved orbits and their own M1 (0.93, 0.97, 0.81), so a difference there is expected and not a test.
- *Survivors.* For each matched DR3 survivor, M2 with the bias-corrected parallax (the DR4 orbit, f_M scaled as
  parallax^-3, and the F-DR4 M1); readouts: the number with M2 > 3 Msun, among the 9 `persists` and the 41
  `mass-below`, and with the DR3 M1. The labels of F-DR4 are not changed.
- *Seen before writing this.* The T-077 results and referee (the paper's corrected parallaxes are 0.055-0.061 mas
  above our raw ones; the referee's recomputed central M2 9.67, 8.53, 31.41); the T-078 readouts (+0.03 mas leaves 4
  of 9 persists). No bias value has been fetched.
- *Expected (stated now).* All three targets within 2 sigma of the original papers; BH1 about 3 sigma above the DR4
  paper's 8.69 (different orbits and M1); with a median bias of about −0.06 mas the survivors' masses fall further,
  so fewer than 4 of the 9 persists stay above 3 Msun.
- *Data.* One query: `tentative_parallax_bias` of the sources with fetched DR4 solutions (about 60 while the S3 stop
  rule fires, as now; at most the S3 candidates' ids in 500-id chunks otherwise, a few MB).
- Output: `summary.json` `post_hoc_dr4.r_dr4_bias_corrected` and `post_hoc_dr4.f_bias_corrected`; per target
  `post_hoc_dr4_bias_corrected` in `reproduction.json`; per survivor `parallax_bias`, `m2_dr4_corrected` in
  `survivors_dr4.json`.

### Post-hoc check of the persists' M1 and of a1 (T-079; written 2026-12-03 after T-081, before this analysis is run)

Not a criterion; nothing pre-registered changes. The T-078 and T-081 referees found that the 9 F-DR4 `persists` rest
on large DR4 FLAME M1 values (with the bias-corrected parallax, 4 stay above 3 Msun, three of them with M2 < M1), and
that scaling f_M with the parallax may be inconsistent for AstroSpectroSB1 solutions. Using the bias-corrected
parallax of T-081 throughout:

- *(a) Other M1 within Gaia DR4.* For each matched survivor, M2 with M1 at the FLAME (XP) 16% and 84% bounds
  (`mass_flame_lower/upper`) and with the FLAME mass from RVS spectroscopic parameters (`ap_rvs.mass_flame_spec`,
  where available); `ap_xp.flags_flame` and `evolstage_flame` are recorded. Readouts on the 9 persists: the number
  with M2 > 3 Msun at each M1, how many have a FLAME-spec mass, and how many have M2 > M1 (FLAME and FLAME-spec).
  Not done (stated now): masses from isochrones or from APOGEE/GALAH, which need data from outside the Gaia archive.
- *(b) a1 from astrometry and from the RV orbit (AstroSpectroSB1).* rho = a1_astro / a1_spec with a1_astro =
  a0 / corrected parallax (AU) and a1_spec = K P sqrt(1 − e²) / (2 pi sin i) (AU, from `semi_amplitude_primary`,
  period, eccentricity and inclination); rho = 1 for a dark companion with a consistent parallax. Readouts over the
  AstroSpectroSB1 survivors (33 of 50) and for BH3: rho is computed twice, with the archive parallax (rho_raw) and
  with the corrected one; median, range and the number within 5% of each, the number of rho_raw within 0.1%, and the
  rows where a missing eccentricity was set to 0 (pseudo-circular). Reading fixed now (revised the same day after
  gate-1 review, before the run): if every finite rho_raw is within 0.1% of 1, the fit ties a0 / parallax to the RV
  orbit, so rho is not an independent check, and the corrected rho equals parallax / (parallax − bias) identically and
  carries no information; the parallax-scaling concern of 6g item 3 then stands as a modelling question. Otherwise
  the corrected rho is reported as a check of the parallax (a luminous companion makes rho < 1). No finite rho_raw:
  "no finite rho".
- *(c) Dropped (stated now).* The reference-sample parallax difference of the original T-079 is replaced by the
  official bias correction of T-081 (the corrected parallaxes match the DR4 paper's to ≤ 0.009 mas).
- *Seen before writing this.* The T-078, T-077 and T-081 results and referees (in particular the four persists above
  3 Msun with M1 4.59, 4.54, 6.50 and 1.54). No FLAME-spec value, flag or rho has been computed.
- *Expected (stated now).* (a) At the FLAME 16% bound fewer persists stay above 3 Msun; FLAME-spec masses exist for
  only some of these giants. (b) rho_raw tied at 1 (Gaia's AstroSpectroSB1 model shares the orbit between the
  astrometric and RV parts), so not independent. Persists without a finite FLAME mass (M1 falls back to the DR3 value)
  are counted separately.
- *Data.* Two queries: `ap_xp` flags and `ap_rvs` FLAME-spec for the sources with fetched DR4 solutions (about 60
  while the S3 stop rule fires, as now; at most the S3 candidates' ids in 500-id chunks otherwise, a few MB).
- Output: `summary.json` `post_hoc_dr4.t079` (with `a1_ratio_targets`: BH3's raw and corrected rho and its own tie
  reading, by the same rule); per survivor the new fields in `survivors_dr4.json`; BH3's `a1_ratio_raw` and
  `a1_ratio_bias_corrected` in `reproduction.json`.

### Post-hoc Monte Carlo of rho and the parallax-free M2 (T-082; written 2026-12-03 after T-079, before this analysis is run)

Not a criterion; nothing pre-registered changes. The T-079 referee asked for the decisive, parallax-independent
quantities with their uncertainties. For every AstroSpectroSB1 survivor with a bias value, and for BH3:

- *Draws.* 4,000 draws (seed 42) of (parallax, semi_major_axis, inclination, semi_amplitude_primary, eccentricity,
  period) from their joint DR4 covariance (`astrolab.orbits.dr4_covariance`, the block of these six); the parallax is
  bias-corrected with the 0.007 mas floor of T-081; a fixed eccentricity (pseudo-circular) is 0.
- *Quantities.* rho = (a0 / corrected parallax) / a1_spec with a1_spec = K P sqrt(1 − e²) / (2 pi sin i); the
  parallax-free M2 from the spectroscopic mass function f = 1.0361e-7 (1 − e²)^1.5 K³ P / sin³ i (Msun, K in km/s, P in
  days) for M1 in {FLAME, FLAME-spec, 0.7 FLAME, 1.3 FLAME} (survivors) or the paper's M1 (BH3).
- *Dark-consistent (rule fixed now, from the referee):* (i) the 2.3-97.7% interval of rho contains 1; (ii) the
  parallax-free median M2 exceeds M1 for every M1 available; (iii) per draw and for every M1 available, the luminous
  fraction beta = B (1 − rho) with B = M2 / (M1 + M2) is below the fraction an inner pair of two M2/2 main-sequence
  stars would give, beta_pair = L<sub>pair</sub> / (L<sub>pair</sub> + L<sub>giant</sub>) with L<sub>pair</sub> = 2 (M2/2)^4 Lsun (bolometric, a crude
  main-sequence relation; conservative against the G band for cool giants) and L<sub>giant</sub> = `ap_xp.lum_flame`, in at
  least 97.725% of the draws. All three must hold. (Revised the same day after the dual gate, before the run: the
  first draft used the median M2 and the FLAME M1 only.) L<sub>giant</sub> depends on the distance, so (iii) is not
  parallax-free, and its uncertainty is not propagated. Draws with a non-finite rho or a parallax ≤ 0 are dropped
  and their number recorded (`n_ok`); in (iii) a dropped draw counts as not excluded (the fraction is over all
  draws); a source with no valid draw is "not evaluable"; a source without `lum_flame` cannot satisfy (iii).
- *Known answer (BH3).* With the paper's M1 (0.76): passes if rho's interval contains 1 and the parallax-free M2 is
  within 2 sigma_paper of 32.70 (the original paper's value, as for R3; the DR4 paper's 31.11 uses an improved orbit).
  `post_hoc_dr4.t082.reading` is "ok", "known answer failed" or "known answer not evaluable"; the survivor readouts
  are read only if it is "ok".
- *Readouts.* For the AstroSpectroSB1 survivors: the number evaluated, with rho consistent with 1, and
  dark-consistent; for each persist among them the full record.
- *Seen before writing this.* The T-079 results and referee (central rho, the referee's linear sigma_rho of about
  0.04, BH3 about 32.4 Msun from K). No Monte Carlo of rho or of the parallax-free M2 has been run.
- *Expected (stated now).* BH3 passes the known answer. Few survivors are dark-consistent; among the persists at
  most 5296919570584886016 (rho 0.97), and it fails (iii) unless its giant is very luminous relative to a 2 x 1.7 Msun
  pair.
- *Data.* `lum_flame` (listed in TAP_SCHEMA for `gaiadr4.ap_xp`) is added to the T-079 `ap_xp` query (the same
  about 60 sources; the changed query text means one new small query, not cache only).
- Output: `summary.json` `post_hoc_dr4.t082` (with `known_answer`); per survivor `t082` in `survivors_dr4.json`; BH3
  `t082_known_answer` in `reproduction.json`.

### Post-hoc calibration of the T-082 rule and DR4's K parameterisation (T-083; written 2026-12-03 after T-082, before the calibration is run)

Not a criterion; nothing pre-registered changes.

- *(A) K in DR4's AstroSpectroSB1 model (documentation, read 2026-12-03).* DR4 documentation 11.8.3 builds the
  combined solution on the astrometric model and writes K1 = kappa a1 sin i / (P sqrt(1 − e²)) with a1 = (angular a1) /
  parallax (eq. 11.110; kappa = 2 pi au/day, about 10879 km/s, so P divides; corrected 2026-12-03 after the
  referee: the first transcription, from extracted text that lost the fraction bar, put P in the numerator); the data model's `bit_index` table lists the AstroSpectroSB1 columns ra, dec, parallax, pmra,
  pmdec, semi_major_axis, arg_periastron, pos_ascending_node, inclination, semi_amplitude_primary,
  center_of_mass_velocity, eccentricity, period, t_periastron, all fitted for 32767 (verbatim), the order we use. The order is
  therefore not wrong (the firm part). The correlations of K with the inclination and the parallax are consistent with
  a joint fit sharing i, P, e and the parallax, but how exactly they arise is an inference (a K derived as a1/parallax
  would correlate negatively with the parallax, while all 42 cached rows are positive). K is an independently fitted
  value, not identically tied to the photocentre: rho is not 1 (for example 0.81-0.89 for 6058017496664039168). rho
  stays a joint check of the parallax and of the photocentre, and the Monte Carlo already uses the full covariance.
  (Revised the same day after gate-1 review, before the calibration runs.)
- *(C) Known-issue lists.* The two DR4 NSS lists (about 560 solutions to exclude, 686 component swaps) concern
  EclipsingSpectroSBx solutions only, not AstroSpectroSB1 or Orbital; they are not fetched.
- *(B) Injection calibration.* For each survivor that T-082 calls dark-consistent: mocks built from its own orbit
  (corrected parallax, period, eccentricity, inclination) and its own covariance block, with the true a0 and K of a
  giant of mass M1 (its FLAME M1, or the DR3 M1 if FLAME is missing) and luminosity `lum_flame` plus companions of total
  mass M2 (its parallax-free M2 with that M1) in four configurations: dark (one dark body); a main-sequence pair (two
  stars of M2/2); a main-sequence triple (three of M2/3); a neutron star of 1.4 Msun plus a main-sequence star of
  M2 − 1.4 (only if M2 > 1.5 Msun); and, to scan the boundary, the pair with its light scaled by 0.5, 1.5 and 2. The
  equal pair's light sits exactly on rule (iii)'s boundary, so its fraction is about 2.3% by construction and is not a
  measured false-positive rate; the scaled pairs measure how the rule behaves on either side. Main-sequence luminosity L = M^4 Lsun, as in the rule (so the calibration checks the rule against its own
  light model, not against real stars). Photocentre a0 = a (B − beta), primary orbit a1 = a B. 200 mocks per
  configuration (`PARAMS["post_hoc"]["t083_n_mocks"]`), each with one noise draw from the covariance block (with the parallax floor: a real parallax carries the bias uncertainty too, and rho_mc then models it as for the data) and the whole T-082
  rule (rho_mc with 4,000 draws, dark_consistency) applied as to the data. The mocks have no systematic term (the data's
  rho medians are below 1 for most survivors), no line blending of a luminous companion lowering K, and use bolometric
  rather than G-band light, so the dark fraction is an upper bound on the power and the calibration checks the rule
  against its own light model only.
- *Readouts.* Per configuration the fraction called dark-consistent and the fraction passing each condition. The
  rule's power is the dark fraction; its false-positive rate for a configuration is that configuration's fraction.
  Pairs at or above the boundary (equal pair, x1.5, x2) are called dark-consistent nominally at most about 2.3% of the time
  (rule (iii) is a one-sided test at that level), so their fractions check the implementation, not the
  rule's discrimination. Readings fixed now (revised twice before the run): power: if the dark fraction is at least
  0.5, "the rule has power for a dark companion on this source"; otherwise "the rule lacks power on this source".
  Light-model sensitivity: if the x0.5 pair's fraction is at least 0.5, "a pair half as bright as L = M^4 would be
  called dark-consistent"; otherwise "a pair half as bright as L = M^4 would mostly not be called dark-consistent"; read only when
  the power reading is "has power", otherwise reported as "not informative". The triple and the
  neutron-star configuration are reported without a threshold.
- *Seen before writing this.* T-082's result and its referee's single-source numbers (an inner triple excluded with
  fraction 0.62, a neutron star plus a main-sequence star not excluded). No mock has been run.
- *Expected (stated now).* Dark fraction high; the equal pair about 0.02 (by construction); x0.5 high, x1.5 and x2 low;
  triple substantial (its light is about 0.3 of the pair's); neutron star plus main-sequence star low, like the pair (for
  5296919570584886016 it carries about 0.9 of the pair's light). (Corrected before the run: the first draft expected
  the neutron-star case to be high, which mixed up "the data cannot exclude it" with "a mock of it is called
  dark-consistent".)
- Output: `summary.json` `post_hoc_dr4.t083` (per source); the per-survivor `t083` in `survivors_dr4.json`.

### Post-hoc survey-wide luminous null for the T-082 rule (T-084; written 2026-12-03 after T-083, before it is run)

Not a criterion; nothing pre-registered changes. It answers the T-083 referee (6j items 1, 2, 4, 11): how many of the
33 AstroSpectroSB1 survivors would the T-082 rule call dark-consistent if every one had a plausible luminous companion?
(Revised at gate 1 before any run: the first draft used only the equal split, which is the faintest split, not the
brightest, and whose reading would have passed by construction given T-083; the second drew c uniformly in [1, 2]
instead of from the coeval age.)

- *Mocks per survivor* (all 33 evaluated in T-082; all have `lum_flame`). Per mock, the truth is one draw from the
  source's posterior: (corrected parallax, K, P, e, i) from its covariance block with the 0.007 mas floor, as in
  `rho_mc`. With the source's base M1 (FLAME, or the DR3 M1 as fallback) this gives a true M2 from the spectroscopic
  mass function. The true giant luminosity is `lum_flame` x 10^N(0, 0.1 dex). Main-sequence members have L = c m^4
  Lsun with c = 1 + (m / M1)^2.5: a companion coeval with the giant has used a fraction (m / M1)^2.5 of its
  main-sequence life (lifetime proportional to M^−2.5), and its light grows roughly linearly from c = 1 at the zero-age
  to c = 2 at the terminal-age main sequence, so a member at M1 is at the end of the main sequence (c = 2). Three
  companion models, none with a member heavier than the giant:
  - *luminous_max*: floor(M2 / M1) stars of M1 plus one star of the remainder (a single star of M2 if M2 <= M1). L is
    convex in m, so at fixed total mass this is the brightest split allowed by stellar evolution;
  - *luminous_equal*: n = max(2, ceil(M2 / M1)) stars of M2 / n (the equal split with the fewest members allowed:
    faintest for that number of members; more members would be fainter still);
  - *dark*: no light (the power across the sample).
  The true a0 = a (B − beta) times the true parallax and K follow from Kepler's law (as in T-083). The observed values
  are the truth plus one noise draw from the covariance block with the floor, plus a parallax systematic delta ~ N(0,
  sigma_sys) (a bias-correction error), sigma_sys in {0, 0.02} mas. Each mock goes through `rho_mc` (4,000 draws,
  the catalogue `lum_flame`, the same four M1) and `dark_consistency`, exactly as the data.
- *Sizes.* 200 mocks per survivor, model and sigma_sys (`PARAMS["post_hoc"]["t084_n_mocks"]`): 39,600 rule
  evaluations (a few minutes), cache only, no new query.
- *Readouts.* Per model and sigma_sys: per-source fraction p<sub>s</sub> of the evaluable mocks called dark-consistent (the
  not-evaluable count is reported), the expected count lambda = sum p<sub>s</sub>, and P(N >= 1) = 1 − prod (1 − p<sub>s</sub>), against
  the 1 source observed.
- *The two luminous models bracket the plausible luminous companions* (luminous_max the bright end, luminous_equal
  the faint end among the fewest members; more members or white dwarfs are fainter still). Every luminous_max
  configuration is at least as bright as the rule's own pair, so its P(N >= 1) is expected below 0.05 from the rule's
  construction (condition (iii)) and says nothing against luminous companions in general; it is reported without a
  threshold.
- *Reading fixed now* (luminous_equal, sigma_sys = 0.02 mas; revised at gate 1 round 3, before any run): if
  P(N >= 1) >= 0.05, "the rule cannot exclude a coeval equal-split luminous companion across the survivors"; otherwise
  "even a coeval equal-split luminous companion is unlikely to produce the dark-consistent source (P < 0.05)"; "not
  evaluable" if no source is evaluable. The dark model can produce the observed count as well, so neither outcome
  is evidence for a dark companion. luminous_max and sigma_sys = 0 are reported without a threshold. Given T-083
  (the equal triple at about 0.42 of the pair's light sits below the x0.5 point, 0.11), "cannot exclude" is near
  certain before the run; the survey null adds the numbers: lambda and the other survivors' p<sub>s</sub>, robustness to
  sigma_sys and to posterior-drawn truth, and the luminous_max end of the bracket. P(N >= 1) is also reported with each
  p<sub>s</sub> moved by its binomial error (± sqrt(p (1 − p) / n)), so a reading near the threshold can be seen to be fragile.
- *Seen before writing this.* T-082 (one source dark-consistent: 5296919570584886016, M2 3.34 Msun, M1 1.54 Msun) and
  T-083 (its equal triple of 1.11 Msun stars passes in 0.49 of the mocks; a pair with half the rule's light in 0.11,
  with the rule's light in 0.005). 25 of 33 survivors pass (ii) in the data.
- *Expected (stated now).* For survivors with M2 up to 2 M1 luminous_max is one star (M2 <= M1) or a star of M1 plus
  a remainder, at least as bright as the rule's pair, so p<sub>s</sub> is about 0. For 5296919570584886016, luminous_max is two
  stars of 1.54 Msun (c = 2) plus one of 0.26 Msun, about 1.44 times the pair's light, so p<sub>s</sub> is below T-083's 0.005
  at 1x; P(N >= 1) for luminous_max is expected below 0.05 ("unlikely"), though posterior draws with a smaller M2 or a
  brighter giant could raise it. luminous_equal: three stars of 1.11 Msun at c about 1.44, about 0.42 of the pair's
  light, so p<sub>s</sub> about 0.1-0.3 for that source and P(N >= 1) above 0.05.
- *Not modelled.* M1 errors (M1 is held at its base value in the truth); the G-band light (for a cool giant and a hotter
  main-sequence companion the G-band light ratio exceeds the bolometric one, so the bolometric null is too faint and
  favours "cannot exclude"); a red-clump giant may have had a higher initial mass than its current M1 (mass lost on the
  red-giant branch), which would allow slightly heavier, brighter members (also favours "cannot exclude"); line blending (a damped K); white-dwarf inner companions and higher multiplicity (fainter);
  a giant is older than tau(M1) by its post-main-sequence time and L_TAMS / L_ZAMS is about 2-2.5 for 1-1.5 Msun, so
  members near M1 (and the 1.11 Msun members of luminous_equal) are slightly brighter than modelled (favours
  "unlikely" for both luminous models); sigma_sys = 0.02 mas is an
  assumed scale, not a measured one. The rule's binary outcome is used rather than the
  continuous statistic.
- Output: `summary.json` `post_hoc_dr4.t084`.

### Post-hoc measurement of the T-082 rule's error model and survey null rerun (T-085; written 2026-12-03 after T-084, before it is run)

Not a criterion; nothing pre-registered changes. It answers the T-084 referee (6k items 1-3, 7, 8, 11): T-084 assumed
the parallax-correction error (sigma_sys = 0.02 mas, independent per source); here the rule's error model is measured.

- *Reference sample (new query, counted first).* DR4 AstroSpectroSB1 giants whose companion light is negligible, so
  rho should be 1: `parallax / parallax_error > 10`, `bp_rp > 0.9`, M<sub>G</sub> < 2 with the corrected parallax, the
  mass function with the astrometric inclination f / sin³ i = FSPEC (1 − e²)^1.5 |K|³ P / |sin i|³ < 0.02 Msun (so
  M2³ / (M1 + M2)² < 0.02: for M1 about 1.5 Msun the companion is below about 0.5 Msun and beta / B below about 0.005),
  eccentricity fitted (non-NULL), and a fixed 1-in-11 subsample `MOD(source_id, 11) = 0`. Server counts (2026-12-03,
  async): 29,315 without the subsample, **2,738** with it (about 3 MB with the correlation vectors; section 3 table).
  (Revised at gate 1 before any row was fetched: the first draft cut on f without sin³ i, which does not bound M2 and
  admits face-on systems with a luminous 1 Msun companion; counts then 48,335 and 2,080 with a 1-in-23 subsample.) Columns: the 14 AstroSpectroSB1 parameters with their errors,
  `bit_index`, `correlations`, `tentative_parallax_bias`, G, BP − RP.
- *Measurement.* For each row `rho_mc` (1,000 draws, the same bias correction and 0.007 mas floor) gives the median
  rho and sigma_rho = half the 16-84% width; z = (rho − 1) / sigma_rho. A weighted least-squares fit of rho − 1 = s +
  delta / parallax_c (weights 1 / sigma_rho², rows with |z| > 5 about the median excluded, the excluded fraction
  reported) measures a scale offset s (of K or a0) and a common parallax error delta = parallax_true − parallax_c; the
  excess scatter is s<sub>z</sub> = 1.4826 MAD of the residual z. 95% intervals from 200 bootstrap resamples of the rows (the
  clipping mask of the full sample is reused). The median rho − 1 is also reported in tertiles of a0 / sigma_a0, since
  a selection on significance or on K near the f cut can bias rho.
- *Readings fixed now.*
  1. Error model: each part passes if its 95% interval contains 0 or it is within a practical tolerance (|s| <= 0.01,
     |delta| <= 0.005 mas), and s_z <= 1.2; "the rule's error model is adequate" if all pass, otherwise "the rule's
     error model is not adequate" with the failing parts named.
  2. Data: the T-082 rule re-applied to the 33 survivors with the measured model (block with the floor scaled by
     s_z², the mean corrected parallax shifted by delta with delta's bootstrap spread added, rho divided by 1 + s),
     the catalogue `lum_flame`: "5296919570584886016 stays dark-consistent under the measured error model", "does not
     stay ...", or "not evaluable"; the count of dark-consistent survivors is reported.
  3. Survey: T-084's luminous_equal null with the measured model in the mocks (observed a0 x (1 + s), noise with the
     floor x s_z, a common delta_k ~ N(delta, its bootstrap spread) shared by all sources in mock k), each mock analysed
     with the same corrected rule as the data in reading 2: P(N >= 1) over the mock realisations (common-mode, not a
     product over sources), read with T-084's strings and threshold (0.05). As in T-084, "cannot exclude" is near
     certain given T-083. The observed count is given both as T-082's (1) and as reading 2's.
- *Also reported, without thresholds.* luminous_max and dark; a giant luminosity rescaled to the corrected distance,
  lum x (parallax_raw / parallax_c)², in both truth and rule (if FLAME used the uncorrected parallax), for the data and
  the mocks; P(N >= 1) with p<sub>s</sub> = 0 replaced by its 95% upper limit 1 − 0.05^(1/n); the per-source product as in T-084.
  The models are paired (the same truth and noise draws for every model of a source).
- *Sizes.* 2,738 rows (about 3 MB), 2,738 rule evaluations for the measurement, 3 models x 2 luminosities x 33 x 200
  = 39,600 for the survey (a few minutes).
- *Seen before writing this.* T-082-T-084 (the survivors' median rho is 0.946, 28 of 33 below 1; rho of
  5296919570584886016 is 1.13 raw and 0.965 corrected), and the server counts above; no row of the reference sample.
- *Expected (stated now).* If the survivors' low rho is a systematic, the reference sample shows s below 0 (a few
  percent) and the model is "not adequate"; then correcting for s raises the data's rho and 5296919570584886016
  likely stays dark-consistent, unless s<sub>z</sub> is well above 1. The survey reading stays "cannot exclude".
- *Not modelled.* The reference sample differs from the survivors (smaller a0, so larger relative errors; a giant cut
  by colour and M<sub>G</sub>, not FLAME); hierarchical triples in it would pull s below 0 (light, not error), while selection on
  K near the cut and on a0 significance pushes rho up; any trend of rho with distance is read as a parallax error;
  delta is one number for the whole sky; only delta's bootstrap spread is propagated (not s's, nor their covariance);
  a per-source parallax error is assumed to be absorbed in s<sub>z</sub>, which scales every parameter; the G-band and
  line-blending caveats of T-084 stand.
- Output: `summary.json` `post_hoc_dr4.t085` (error model, data re-evaluation, survey).

### Post-hoc error model in the survivors' regime and rerun (T-086; written 2026-12-03 after T-085, before it is run)

Not a criterion; nothing pre-registered changes. It answers the T-085 referee (6l items 1-3, 6, 7, 13). Cache only:
the T-085 reference sample (2,738 rows) is reused, no new query.

- *Matched reference rows.* Rows whose K S/N (|K| / sigma_K) and a0 S/N (a0 / sigma_a0) are both at least the 16th
  percentile of the same quantities over the 33 AstroSpectroSB1 survivors (computed in `run.py` from the survivors'
  DR4 solutions; the cut values are reported). If fewer than 100 rows match, the percentile is lowered through 10, 5
  and 0 until at least 100 do (the percentile used is reported); with fewer than 100 even at 0, reading 1 is "not
  evaluable" and readings 2 and 3 use T-085's all-row (s, delta). The interval widths are reported next to reading 1.
- *Error model* (`error_model` as in T-085) on the matched rows, with the catalogue correlations and with them set to
  zero; also on all rows with them set to zero.
- *Primary model for readings 2 and 3:* the matched (s, delta), no noise scaling (s<sub>z</sub> = 1: the scatter is not
  rescaled, since s<sub>z</sub> < 1 rests on the unexplained catalogue correlations and was measured on rho only; s<sub>z</sub> = 1 stays
  primary even if the matched s<sub>z</sub> comes out above 1, which then understates the scatter and is reported), the common
  delta_k ~ N(delta, its bootstrap spread) as in T-085, plus a per-source parallax zero-point term N(0, sigma_ps) drawn
  independently for each source and mock, sigma_ps = 0.015 mas (`PARAMS["post_hoc"]["t086_ps_sd_mas"]`; an assumed
  scale of zero-point variation with position, magnitude and colour, from the literature the T-085 referee cited,
  unverified). The rule adds sigma_ps² and the bootstrap variance of delta to the parallax variance, shifts it by
  delta and divides rho by 1 + s; the mocks are generated and analysed with the same model (as in T-085).
- *Readings fixed now.*
  1. Error model (matched rows, with the correlations): T-085's reading 1 and tolerances.
  2. Data: "5296919570584886016 stays dark-consistent under the matched error model", "does not stay ...", or "not
     evaluable" (catalogue `lum_flame`); the count of dark-consistent survivors is reported.
  3. Survey: luminous_equal, the primary model, common-mode P(N >= 1) against 0.05 with T-084's strings ("cannot
     exclude" is near certain given T-083).
- *Also reported, without thresholds.* luminous_max and dark; the same with sigma_ps = 0; the matched error model
  without the correlations and the all-row one without them.
- *Sizes.* About 2,738 x 3 rule evaluations for the error models, 2 variants x 3 models x 33 x 200 = 39,600 for the
  survey; cache only.
- *Seen before writing this.* T-085's results and its referee's numbers (on K S/N > 15, 1,186 rows: s = −0.0027,
  delta = +0.0022 mas, s<sub>z</sub> = 0.82; s<sub>z</sub> 0.95 with the correlations zeroed on all rows).
- *Expected (stated now).* Matched reading 1 "adequate" (close to the referee's K S/N > 15 numbers); s<sub>z</sub> with the
  correlations zeroed near 1; 5296919570584886016 probably stays dark-consistent, though the added parallax variance
  (0.015 mas on a corrected parallax of about 0.41 mas) widens its rho and may push condition (iii) below 97.7%; the
  survey reads "cannot exclude", with a dark mean count back near T-084's 2.7.
- *Not modelled.* sigma_ps is assumed, not measured, and partly double counts zero-point scatter already in the
  reference residuals (conservative: it widens rho); the matched rows still differ from the survivors in a0 and K
  themselves; the T-084 and T-085 caveats (G band, line blending, luminosity) stand.
- Output: `summary.json` `post_hoc_dr4.t086`.

### Post-hoc rule offset in the survivors' parallax windows and a selection mock (T-087; written 2026-12-03 after T-086, before it is run)

Not a criterion; nothing pre-registered changes. It answers the T-086 referee (6m items 1, 3, 9). Cache only (the
T-085 reference sample, 2,738 rows).

- *Window offset.* For each of the 33 survivors, the reference rows whose corrected parallax is within ±30% of the
  survivor's and whose K S/N is at least 18.6 (T-086's matched K cut; no a0 S/N cut). If fewer than 30 rows qualify the
  window widens to ±50%; below 30 even then, that survivor is "not evaluable". The offset o is the weighted mean of
  rho − 1 (weights 1 / sigma_rho², the per-row measurement uncertainty of rho as in T-085; rows with |z − median z| > 5
  clipped as in T-085), with its standard error inflated by the Birge ratio sqrt(chi² / dof) when that exceeds 1; the
  window's size and median are reported. The K and a0 cuts are T-086's computed values.
- *Data.* The T-082 rule re-applied to each survivor with rho divided by 1 + o (its own window), no other change
  (catalogue errors, the 0.007 mas floor, catalogue `lum_flame`); also with o ± its standard error.
- *Selection mock.* Each reference row is taken as a truth with rho = 1 (its a0 replaced by a1_spec x corrected
  parallax from its own K, P, e, i), given one noise draw from its covariance block with the floor, and re-selected on
  the noisy values: f / sin³ i < 0.02 and K S/N >= 18.6, with and without a0 S/N >= 40.7. The catalogue errors are
  kept (Gaia's a0 error does not scale with a0, and the truth a0 differs little from the observed one since the
  reference rho is near 1). 20 independent noise realisations; the T-085 error model is fitted to each selected set.
- *Readings fixed now.*
  1. Data: "5296919570584886016 stays dark-consistent with its parallax-window offset", "does not stay ...", or "not
     evaluable".
  2. Selection: if, over the 20 realisations of the mock with the a0 S/N cut, the median delta is >= 0.009 mas (half
     T-086's matched +0.0178) and delta > 0 in at least 19 of 20, "T-086's matched delta is reproduced by the
     reference selection"; otherwise "not reproduced". The reading does not single out the a0 cut: the mock without
     it is the contrast.
- *Also reported, without thresholds.* The offsets of all survivors (median, range); the count of dark-consistent
  survivors; the mock without the a0 cut; the data reading at o ± its standard error; the mock's predicted rho excess
  s + delta / 0.414 at the source's parallax (s and delta are degenerate), against T-086's +0.033.
- *Sizes.* 2,738 rule evaluations for the per-row rho, 33 x 3 for the data, two mock fits; cache only, a few minutes.
- *Seen before writing this.* T-086 and its referee's quick window (parallax 0.3-0.6 mas, K S/N >= 18.6: rho − 1 =
  −0.0002 ± 0.0069, 151 rows; +0.035 ± 0.019 with the a0 S/N >= 40.7 cut, 23 rows).
- *Expected (stated now).* The window offset of 5296919570584886016 near 0, so it stays dark-consistent; the selection
  mock with the a0 cut reproduces a positive delta ("reproduced"), the one without it does not.
- *Not modelled.* The mock's truths are reference rows already selected on their observed f (a second selection on
  noisy values approximates the first: rows can scatter out but not in, so the f-cut part is likely underestimated);
  the survivors were themselves selected on a noisy a0 (through M2 > 3 Msun), a bias the window offset does not
  carry; the window offset assumes the reference giants share the survivors' error
  behaviour at the same parallax; a single offset per window, no per-source zero-point term.
- Output: `summary.json` `post_hoc_dr4.t087`.

### Post-hoc margins of 5296919570584886016 and a public-catalogue record (T-088; written 2026-12-03 after T-087, before it is run)

Not a criterion; nothing pre-registered changes. It answers the T-087 referee (6n items 1, 8, 10).

- *Margins (cache only).* For 5296919570584886016 and each of the four M1, the inner-pair exclusion fraction of
  condition (iii) under the T-082 rule as run, and with T-087's window offset o and o ± its standard error. Flip
  thresholds for the T-082 rule (seed 42, 4,000 draws, the other inputs as run): the first failing point on a 21-point
  grid over the bracket, refined by bisection against the last passing grid point (the Monte Carlo makes the response
  not strictly monotone, notably for the scatter; a failing stretch narrower than a grid step, 1/20 of the bracket,
  can be missed; the thresholds are for this seed): the rho offset o in [0, 0.1], the
  mean parallax shift delta in [0, 0.05] mas, an extra parallax scatter in [0, 0.05] mas and a giant-luminosity
  factor in [1, 3]; "none in range" if the rule passes on the whole grid. Each is also given in units of its own
  uncertainty where one exists: o in units of T-087's standard error, delta and the scatter in units of the source's
  parallax error (with the floor), the luminosity factor in dex against T-084's assumed 0.1 dex.
- *Public-catalogue record (single-row queries, about 10 kB).* The source's DR3 position (`gaiadr3.gaia_source`, by
  source_id); GALEX GR6+7 (VizieR `II/335/gr6x7`, positions, NUV and FUV magnitudes and errors only) within 5 arcsec;
  SIMBAD by the identifier `Gaia DR3 <id>`, and if that finds nothing, a 5 arcsec cone on its positions: object type,
  spectral type and the number of references.
- *Readings fixed now* (descriptive, no model):
  1. Margins: the four thresholds side by side, with their uncertainty units; no ranking (the quantities have
     different units and the brackets are our choice).
  2. Ultraviolet: "GALEX has an NUV detection within 5 arcsec (separation recorded)", "no GALEX row within 5 arcsec (not observed or not
     detected; the catalogue lists detections only)", "GALEX rows within 5 arcsec without an NUV magnitude", or "not
     evaluable" (query failure, or rows without an NUV column). Each GALEX row's separation from the Gaia position is
     stored (GALEX's resolution is about 5 arcsec, so a row may be a neighbour); the SIMBAD cone fallback takes the
     nearest row and stores up to the five nearest rows with their separations. o's threshold in units of T-087's standard error measures
     its distance from 0, not from T-087's o. No inference about an inner triple is drawn: a quantitative ultraviolet test would need
     stellar-atmosphere models of a cool giant and of the companions, which are not among this project's verified
     inputs.
  3. SIMBAD: "SIMBAD lists a spectral type", "SIMBAD lists the source without a spectral type", or "SIMBAD does not
     list the source".
- *Seen before writing this.* T-082 to T-087 and their referees' flip estimates (o +0.017, delta +0.0073 mas, scatter
  0.0095 mas, luminosity x 1.14, for M1 = 0.7 x FLAME). No catalogue entry of the source has been looked at.
- *Expected (stated now).* The thresholds near the referee's estimates; GALEX NUV
  detection is uncertain (G about 12, a cool giant at b about −9 degrees); SIMBAD lists the source, probably without a
  spectral type.
- Output: `summary.json` `post_hoc_dr4.t088`.

### Post-hoc retry and freeze of the public-catalogue record (T-089; written 2026-12-03 after T-088, before it is run)

Not a criterion; nothing pre-registered changes. It answers the T-088 referee (6o; section 7: retry once, then freeze).

- *Endpoint probe (done before writing this, 2026-12-03 evening; through `astrolab.fetch`, one-row queries on
  known objects).* The CDS endpoints still fail: SIMBAD TAP (`simbad.cds.unistra.fr`) returns the "Page unavailable —
  CDS" page and VizieR TAP (`tapvizier.cds.unistra.fr`) times out (as study 010 already records for this machine). The
  CfA mirrors answer: SIMBAD TAP at `simbad.cfa.harvard.edu/simbad/sim-tap` (M 31 found) and VizieR's ASU interface at
  `vizier.cfa.harvard.edu` (study 010's route). The probe also showed that **T-088's GALEX table name was wrong**:
  `II/335/gr6x7` does not exist; the GR6+7 catalogue in II/335 is `II/335/galex_ais` (GUVcat_AIS, Bianchi et al. 2017,
  "the revised GALEX catalog of UV sources from GR6+7"). So T-088's GALEX query would have failed even with CDS up. No
  row near 5296919570584886016 has been looked at.
- *Retry (once, through the mirrors, by `ctx.http`).* GALEX: the ASU TSV of `II/335/galex_ais` within 5 arcsec of the
  source's DR3 position (`-c.rs=5`; columns RAJ2000, DEJ2000, NUVmag, e_NUVmag, FUVmag, e_FUVmag; the separation from
  the Gaia position computed by us). SIMBAD: T-088's two ADQL queries unchanged (by the identifier `Gaia DR3 <id>`,
  then the 5 arcsec cone), sent to the CfA sim-tap sync endpoint as CSV. The DR3 position is T-088's (already in the
  record). About 10 kB. A reply that is not the expected table (an ASU reply without RAJ2000, DEJ2000 and NUVmag; a
  SIMBAD reply whose first line is not the CSV header, e.g. an error page served with HTTP 200) counts as a failed
  query; any query failure is recorded, except the download-limit errors, which stop the run as everywhere in this
  project. VizieR's empty result (the `#Column` lines without data) reads "no GALEX row"; an `#INFO Error=` line is a
  failed query. The probe's replies are in the cache (`astrolab.fetch`, notes "T-089 endpoint probe") and summarised in
  `log.md`; the GALEX probe on M 31 returned the table description with zero rows (the endpoint and the table answered,
  but no data row of this table was seen). What is frozen is the reply the run received; a reply cached by an earlier
  exploration or attempt would be reused (the record's `frozen_on` is the run's date).
- *Readings.* T-088's readings 2 (ultraviolet) and 3 (SIMBAD), unchanged, with "not evaluable" if a mirror query
  fails or returns no table.
- *Freeze.* The run writes `results/catalogue_record.json` holding T-088's record as committed (copied from the
  committed `summary.json` `post_hoc_dr4.t088.record`, not re-queried; if there is none, "not available" and T-089
  is "not evaluable") and the T-089 record, with the date and the endpoints. It is written with the other result files
  only after the whole run succeeds, so the freeze takes effect with the first successful run; a frozen file that cannot
  be read stops the run before anything is written. Every later run reads this file and sends no catalogue query, so reruns cannot change `summary.json`;
  `summary.json` gains `post_hoc_dr4.t089` (the T-089 record) and keeps `post_hoc_dr4.t088.record` as recorded. If
  the mirrors also fail, the "not evaluable" outcome is what is frozen. Changing the frozen file needs a new to-do item.
- *Expected (stated now, as T-088's).* GALEX NUV detection uncertain (G about 11.5, a cool giant at b about −11°;
  GALEX AIS avoided parts of the plane); SIMBAD lists the source, probably without a spectral type.
- *Scope.* No inference about an inner triple (T-088's reading 2 still applies: a quantitative UV test needs stellar
  atmospheres outside this project's verified inputs).

### Post-hoc NUV test of the inner-pair alternative (T-094; written 2026-12-04 after T-089, before it is run)

Not a criterion; nothing pre-registered changes, and the frozen `catalogue_record.json` is not touched. It answers the
T-089 referee (6p items 1, 2 and 9): is the GALEX NUV detection of 5296919570584886016 (NUV = 19.22 ± 0.09 AB at
0.24 arcsec, 5n) consistent with the giant alone, and does it exclude a main-sequence inner pair of total mass M2? The
test is empirical: the NUV − G of field stars in the same sky region and at the same distance stands in for model
atmospheres and for an ultraviolet extinction law, which are not among this project's verified inputs.

*Revised at gate 1, before any query (2026-12-04; review of the plan and code, no data seen):* a failed query is not
frozen (Freeze); a missing e<sub>NUV</sub> makes (b) "not evaluable (no NUV error)"; (b) adds an evolved template variant and
no longer claims the pair is faint "on every side"; DM<sub>far</sub> uses the smaller of the raw and the bias-corrected DR4
parallax; (a) is decided with non-detections both excluded and ranked redder; GUVcat matches must be one-to-one; the
M2 keys follow T-082's key family; the referee's estimate is quoted as 1–2.4 mag.

- *Seen before writing this (2026-12-04).* The frozen T-089 record (one GUVcat_AIS row, NUV 19.22 ± 0.09, no FUV
  magnitude) and the referee's unverified estimates (6p item 1). Documentation only, no catalogue row of the field:
  the VizieR description of `II/335/galex_ais` (read on `vizier.cfa.harvard.edu`: the columns RAJ2000, DEJ2000, NUVmag,
  e_NUVmag, FUVmag, e_FUVmag, Nafl and Fafl (artifact flags), Nexf and Fexf (extraction flags), NUVexp and FUVexp
  (exposure times, s), r.fov (distance from the field centre, deg) and E(B-V) (Schlegel et al. reddening) exist); the
  GUVcat paper's abstract (Bianchi, Shiao & Thilker 2017, ApJS 230, 24, arXiv:1704.05903, read: AIS depth NUV about
  20.8 AB, duplicate measurements removed); the Gaia archive's `TAP_SCHEMA` (metadata: `gaiadr3.gaia_source` has
  ag_gspphot, ebpminrp_gspphot, teff_gspphot, logg_gspphot, mh_gspphot, ruwe; `gaiadr3.astrophysical_parameters` has
  teff_gspspec, logg_gspspec, mh_gspspec, flags_gspspec); and Mamajek's online dwarf sequence
  `https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt` (read through a web reader: "Version
  2022.04.16", columns SpT, Teff, ..., Bp-Rp, ..., M<sub>G</sub>, ..., Msun, missing values "...", and the Teff, Bp-Rp and Msun
  of A5V-K0V, e.g. F0V 7220 K, 0.377, 1.61 Msun; Msun is not monotonic in Teff there: A7V 1.77, A8V 1.81). The table
  accompanies Pecaut & Mamajek 2013 (ApJS 208, 9; arXiv:1307.2657, from a search result only, [S]); the file is [V] for
  its version line and columns, its rows are fetched by the run (below), not transcribed. The source's numbers used
  below come from committed results: DR4 parallax 0.3527 mas and tentative bias −0.0612 mas, so the bias-corrected
  parallax ϖ<sub>s</sub> = 0.4139 mas (T-081), distance modulus 11.92; parallax-free M2 (T-082 medians) 3.34 (FLAME), 3.63
  (FLAME-spec), 2.93 (0.7 x FLAME) and 3.71 Msun (1.3 x FLAME), so each member of an equal pair has 1.46-1.85 Msun;
  DR3 position, G = 11.485 and BP − RP = 1.592 (T-088).
- *Data (new queries, sent once, then frozen).*
  1. GALEX: the ASU TSV of `II/335/galex_ais` at the CfA mirror (T-089's route, by `ctx.http`) within 1.5 deg of the
     source's DR3 position (`-c.rd=1.5`, `-sort=_r`, `-out.max=100000`), columns RAJ2000, DEJ2000, NUVmag, e_NUVmag,
     FUVmag, e_FUVmag, Nafl, Nexf, Fafl, NUVexp, FUVexp, r.fov, E(B-V). If VizieR answers with an error, the request
     is sent once more without the last two (optional, descriptive) columns. VizieR's ASU has no row count, so the
     reply is bounded instead of counted: at most 100,000 rows and `max_bytes` 20 MB (below the 50 MB cap). Expected
     about 20,000-45,000 rows (GUVcat_AIS averages about 3,300 sources per square degree; 7.1 square degrees), 3-6 MB.
     If the reply holds exactly 100,000 rows it is truncated: the rows must then be in increasing distance (checked
     from our own separations; otherwise "not evaluable"), and the analysis radius becomes the largest separation
     returned.
  2. Gaia DR3 window (Gaia archive TAP, async): `gaiadr3.gaia_source` within 1.5 deg, `phot_g_mean_mag < 17`,
     `parallax_over_error > 5`, `ruwe < 1.4` and `parallax` between 0.75 ϖ_s and 1.25 ϖ_s (0.310-0.517 mas), plus the
     source itself by source_id; columns source_id, ra, dec, phot_g_mean_mag, bp_rp, parallax, parallax_error, ruwe,
     ag_gspphot, ebpminrp_gspphot, teff_gspphot, logg_gspphot, mh_gspphot. Counted on the server first (`ctx.count`);
     above 50,000 rows the whole test is "not evaluable" and nothing is fetched (no narrowing). Expected 2,000-15,000
     rows, under 2 MB. The DR3 parallaxes are used raw (no zero-point correction: the DR3 offset, of order −0.02 mas
     (Lindegren et al. 2021, [U]), is under 5% of the window centre and smaller than its ±25% width).
  3. Neighbours: every `gaiadr3.gaia_source` row within 6 arcsec of the source (no magnitude cut; source_id, ra, dec,
     phot_g_mean_mag, bp_rp, parallax), at most 50 rows.
  4. The source's `gaiadr3.astrophysical_parameters` row: teff_gspspec, logg_gspspec, mh_gspspec, flags_gspspec (one
     row; the Gaia RVS spectroscopic parameters, reported only).
  5. Mamajek's dwarf table (the URL above, by `ctx.http`, under 1 MB); its version line is recorded.
  In all about 5-10 MB, within the study budget. RAVE DR6 is not queried: its column names are not verified here, its
  few epochs cannot constrain a 1,125-day orbit's inner pair, and item 4 gives the star's spectroscopic parameters.
- *Matching and coverage (fixed now).* M<sub>G,obs</sub> = G + 5 log10(ϖ / mas) − 10 with each star's raw DR3 parallax (for the
  source: its ϖ<sub>s</sub>, M<sub>G,obs</sub> = −0.43); M<sub>G,obs</sub> and BP − RP are observed, reddened quantities. A Gaia star's GALEX match
  is the nearest GUVcat row within 3 arcsec. A star is *covered* if at least 5 GUVcat rows (any flags) lie within
  3 arcmin of it and it lies at least 3 arcmin inside the analysis radius (GUVcat lists detections only; this is how
  coverage is told from non-detection). A covered star without a match is a *non-detection* and counts as fainter in
  NUV than every detection (NUV − G = +infinity in all ranks and quantiles). A match is *clean* if Nafl = 0 and Nexf
  is 0 or 1 (Nexf read as SExtractor's FLAGS, 1 = neighbours or bad pixels, 2 = deblended, higher bits worse; this
  reading of the column is ours, [U]); a covered star whose match is not clean is dropped. The source's own GALEX row
  is the nearest GUVcat row within 3 arcsec of its DR3 position in the cone; its NUV and e<sub>NUV</sub> are the observed
  values (if it has no NUV, every reading is "not evaluable"; if it has an NUV but no e<sub>NUV</sub>, (b) is "not evaluable
  (no NUV error)"). Matches are one-to-one (gate 1): a GUVcat row that is the match of more than one window star is
  flagged, those stars are dropped from the locus and the templates, and their number is reported (stars outside the
  downloaded window cannot be checked this way).
- *(a) Giant alone.* Locus giants: window stars other than the source with |BP − RP − 1.592| ≤ 0.15 and
  |M<sub>G,obs</sub> − (−0.43)| ≤ 1.0, covered, clean or non-detected. p is computed two ways (gate 1): p<sub>red</sub> = the fraction of
  them with NUV − G smaller (bluer) than the source's NUV − G (19.22 − 11.485 = 7.73), non-detections ranked redder
  than every detection; p<sub>det</sub> = the same fraction among the detected ones only. Fewer than 10 such giants, or no
  detection among them: "not evaluable". Readings (exact): "NUV excess relative to the single-giant locus" if
  p < 0.05 both ways; "NUV deficit relative to the single-giant locus" if p > 0.95 both ways; otherwise "consistent
  with the single-giant locus". Also stored: n, the number of non-detections, both p, the locus median and
  16th/84th percentiles of NUV − G.
- *(b) Inner pair.* For each M2 key (T-082's parallax-free medians under the keys T-082 stored: flame, flame_spec,
  flame_x0.7, flame_x1.3, or dr3_m1, flame_spec, dr3_m1_x0.7, dr3_m1_x1.3 under T-082's FLAME fallback; the keys used
  are recorded) the members have m = M2 / 2 (an equal split: for a fixed total mass it gives the least main-sequence
  light, since luminosity rises much faster than linearly with mass ([implied], standard stellar structure), so it is
  the pair hardest to exclude). From Mamajek's table (rows with Teff 5,000-10,000 K and finite Msun, M<sub>G</sub> and Bp-Rp,
  sorted by Msun, equal masses averaged): M<sub>G</sub>(m) and (BP − RP)_0(m) by linear interpolation in Msun, and
  M<sub>G,faint</sub>(m) = the largest M<sub>G</sub> among rows with |Msun − m| ≤ 0.1 (the interpolated value if there is none).
  Extinction, two variants: *window* = the medians of ag_gspphot and ebpminrp_gspphot over the window stars other
  than the source (finite values only); *source* = the source's own GSP-Phot A<sub>G</sub> and E(BP − RP) (variant "not
  evaluable" if missing). Two template kinds per m (gate 1): *dwarf* = Mamajek's mean dwarf, colour (BP − RP)_0(m),
  template window centred on M<sub>G</sub>(m), pair magnitude M<sub>G,faint</sub>(m); *evolved* = near the end of the main sequence,
  colour (BP − RP)_0(m) + 0.15 (cooler) and M<sub>G</sub> = M<sub>G,faint</sub>(m) − 0.75 (brighter) for both the template window and the
  pair (the offsets +0.15 and −0.75 are [reconstructed], ours (typical of 1.5–1.9 Msun stars near the end of the main sequence; not from a verified isochrone)). Templates: window stars with |BP − RP − (colour + E)| ≤ 0.10 and |M<sub>G,obs</sub> − (window M<sub>G</sub> + A<sub>G</sub>)| ≤ 0.5,
  covered, clean or non-detected. Because they lie at the source's distance, their observed NUV − G carries about the
  source's reddening, so no ultraviolet extinction coefficient is needed. With σ<sub>ϖ</sub> = the source's DR4 parallax error
  combined with the 0.007 mas floor (T-081) and DM<sub>far</sub> = 5 log10(100 / (min(ϖ<sub>raw</sub>, ϖ<sub>s</sub>) − 2 σ<sub>ϖ</sub>)) (ϖ<sub>raw</sub> = the DR4
  parallax before the bias correction, 0.3527 mas; gate 1): G<sub>pair</sub> = pair M<sub>G</sub> + A<sub>G</sub> + DM<sub>far</sub> − 2.5 log10 2;
  NUV_pair = G<sub>pair</sub> + the 97.7th percentile of the templates' NUV − G (linear interpolation, a non-detection entering
  as +infinity; if the interpolation touches a non-detection, so that a few non-detections at the faint end suffice,
  the kind is "not evaluable"). A kind excludes if NUV_pair < NUV_obs − 2 e<sub>NUV</sub>. Conservative sides: the distance
  (DM<sub>far</sub>), the dwarf's magnitude (M<sub>G,faint</sub>), the template percentile (97.7th) and the giant's own NUV, which is
  ignored; age and colour within the main sequence are covered only approximately, by the two template kinds.
  Reading per M2 key and extinction variant (exact): "excluded at the registered threshold" if both template kinds
  exclude; "not excluded" if either kind does not exclude; otherwise "not evaluable" (fewer than 10 templates of a
  kind, or a percentile that is a non-detection; or no extinction, or no e<sub>NUV</sub>). Also stored per kind: the central
  prediction (window M<sub>G</sub>, DM from ϖ<sub>s</sub>, the templates' median) and NUV_obs minus it, the template counts and A<sub>G</sub>, E
  used. Summary (exact): "excluded at every M2 value under every evaluable extinction variant" (the window variant
  must be evaluable); "not excluded at some M2 value or extinction variant"; "not evaluable" (window variant not
  evaluable; "not evaluable (no NUV error)" if the source has no e<sub>NUV</sub>).
- *(c) Blending (referee 6p item 2).* Readings (exact): "no other Gaia DR3 source within 6 arcsec"; "Gaia DR3
  neighbours within 6 arcsec, none with G < 20.5 that is blue (BP − RP < 1.0) or lacks a colour"; "a Gaia DR3
  neighbour within 6 arcsec with G < 20.5 that is blue (BP − RP < 1.0) or lacks a colour: the NUV may be blended";
  "not evaluable" (query failure). The neighbours (G, BP − RP, parallax, separation) are stored.
- *(d) The source's GALEX row.* "the source's GALEX row is clean (Nafl = 0, Nexf 0 or 1)", "the source's GALEX row is
  flagged (values recorded)" or "not evaluable"; NUVexp, FUVexp, r.fov and E(B-V) are stored (an FUVexp of 0 would
  explain the missing FUV magnitude). A flagged row does not change readings (a)-(b); it is reported with them.
- *(e) Parameters (reported only).* The source's GSP-Spec Teff, log g, [M/H] and flags and GSP-Phot Teff, log g,
  [M/H], A<sub>G</sub>, E(BP − RP); no reading.
- *Failures.* Any query failure is recorded and the readings that need it are "not evaluable"; the download-limit
  errors stop the run as everywhere in this project.
- *Freeze.* The run writes `results/nuv_record.json`: the query metadata (endpoints, row counts, truncation, analysis
  radius, Mamajek's version line), the source's GALEX row, the neighbours, the source's Gaia parameters, the window
  extinction medians, the Mamajek rows used, the source inputs above, and the per-star rows the readings use (the
  window stars inside the giant window or any template window, with their match, one-to-one flag and coverage), with
  the date. Only a complete record is frozen (gate 1): if any of the five queries failed (an error other than the
  download limits: a timeout, an HTTP error, a host down), the file is written with the status "not frozen (query
  failed: <which>)" and the next run queries again (reusing what `astrolab.fetch` has cached); the registered Gaia
  count stop rule (above 50,000 rows) is an outcome, not a failure, and is frozen. Likewise (gate 2) a reply that
  arrived but whose content is unusable (an "#INFO Error" line on the fallback request, no table in the ASU reply,
  missing columns, an unsorted truncated reply, a dwarf table without its header) is an outcome: it is frozen, and
  the readings that need it are "not evaluable (<reason>)". It is written with the other result
  files only after the whole run succeeds; a frozen file that cannot be read stops the run before anything is
  written. Every later run reads a frozen file, sends none of these queries and recomputes the readings from it;
  `summary.json` gains `post_hoc_dr4.t094` (the readings and their numbers). Changing the frozen file needs a new
  to-do item.
- *Expected (stated now).* (a) "consistent with the single-giant locus"; (b) "excluded at every M2 value under every
  evaluable extinction variant", the pair about 1–2.4 mag brighter in NUV than observed (the referee's estimate, 6p item 1);
  (c) no blue neighbour; (d) clean, with no or a short FUV exposure.
- *Scope and limits.* (b) tests only a main-sequence inner pair of two equal stars of the stated masses; unequal
  pairs with an evolved or compact member are not tested, and a coeval pair of stars more massive than the giant
  would have evolved first (not used here). An exclusion removes this alternative only; it does not establish a
  compact object. The test assumes that field stars in the ±25% parallax window share the source's extinction
  (b = −10.9 deg, about 0.46 kpc below the plane: most of the dust column is in front of all of them; assumed, not
  tested), that the templates' metallicity and age are those of a possible pair, and that the GSP-Phot medians are
  adequate for the pair's A<sub>G</sub>; non-detections are handled through ranks and quantiles, not by modelling the GALEX
  depth. A "consistent" (a) does not by itself exclude a pair, and a "not excluded" (b) is not evidence for one.
- Output: `summary.json` `post_hoc_dr4.t094`; `results/nuv_record.json`.

### Post-hoc NUV re-derivation and activity check (T-096; written 2026-12-04 after T-094, before it is run)

Not a criterion; nothing pre-registered changes. The frozen `nuv_record.json` and `catalogue_record.json` are not
touched, and T-094's readings (5o) stand as computed. It answers the T-094 referee (6q items 1-5, 7 and 10): one
tightly scoped re-derivation of T-094's (a) and (b) with a coverage rule that tells GALEX tile gaps from
non-detections, a monotonic mass sequence, an explicit (b) summary rule, and central and conservative predictions
with and without the DR4 parallax-bias correction, plus one chromospheric-activity discriminator. After it this line
stops: whatever T-096 reads, no further re-analysis of these data is registered (a new to-do item would have to bring
new data, e.g. an ultraviolet spectrum).

*Revised at gate 1, before any query (2026-12-04; review of the plan and code; no new queries, the frozen T-094 rows were examined):* the known-answer
sample is a bluer, brighter box (BP − RP < 0.8, G < 14.5, at least 20 stars, at most max(1, floor(0.05 n)) unmatched),
chosen after seeing T-094's matched NUV of the old box (disclosed below); T-094's box is kept as a descriptive sample;
R<sub>cut</sub> is a robust value (the 99.9th percentile snapped to 0.50 or 0.55 deg), the r.fov check uses 0.02 deg and stores
the median and 99th percentile of the differences; the activity reference adds a log g window and a histogram over the
row cap is "not evaluable (reference too large)"; the order of the checks before the (b) summaries is stated; the
activity percentiles are stored as q50, q84 and q97_7; the Mamajek members and the effect of the alternative rule are
corrected and stated; the expectations now say that the check may fail and that a bias-corrected exclusion hinges on
the extinction choice. The `nuv_record.json` pin compares line-ending-normalised bytes.
*Revised at gate 2, before any
query (2026-12-04; no new queries):* the edge margin is max(0.02 deg, the measured 99th percentile of the r.fov
differences); the alternative Mamajek choice is reported for both pairs; the known-answer expectation is restated with
the GUVcat-row counts of the unmatched stars.

- *Seen before writing this (2026-12-04; this is a post-hoc test).* Everything in 5o and 6q: (a) "NUV excess relative
  to the single-giant locus" (n = 20 covered giants, 17 non-detections, 3 detections with NUV − G 9.07, 9.57 and 9.96;
  p = p<sub>det</sub> = 0; the source's NUV − G 7.73; two shared-match giants and one flagged detection dropped); (b) per cell as
  in 5o, the one evaluable cell window:flame_x0.7 (dwarf kind: 12 templates, median NUV − G 4.138, 97.7th percentile
  4.346) with the central prediction 18.46, the faint-side prediction 19.35 and the threshold 19.035 (NUV_obs
  19.218 ± 0.092), DM 11.916 (from ϖ<sub>s</sub>) and DM<sub>far</sub> 12.380 (from ϖ<sub>raw</sub> − 2σ_ϖ, σ<sub>ϖ</sub> = 0.00926 mas); with the bias
  correction (DM<sub>far</sub> 12.015) the faint-side NUV would be 18.99 (6q item 5, our arithmetic); the summary "not
  evaluable"; (c) no Gaia neighbour within 6 arcsec; (d) Nafl = 1, r.fov 0.46 deg, FUVexp = NUVexp = 189 s; (e)
  GSP-Spec 4366 K, log g 1.63, [M/H] −0.17 and GSP-Phot 4340 K, 1.69, −0.47; the window extinction medians A<sub>G</sub> 0.280,
  E(BP − RP) 0.152 and the source's 0.445, 0.235; the referee's counts (18 of 129 covered stars with BP − RP < 1.0 and
  G < 15 unmatched; 96 of 234 covered matches with Nafl ≠ 0) and Mamajek's non-monotonic rows. At gate 1 (S1) the
  reviewer reported, and we checked in the frozen T-094 per-star rows (the stars in T-094's windows only, not the whole
  Gaia window), the matched NUV of that old known-answer box: of its 129 covered, unshared stars, 18 unmatched and,
  of the 111 matched, 13 with NUV > 20 (up to 20.99; NUV − G 5.1-6.3 at BP − RP 0.85-0.97, G 14.4-15, 189 s
  exposures); 14 of the 18 unmatched have G > 14.4 and BP − RP > 0.75, all with at least 6 GUVcat rows within
  3 arcmin; among the stars the reviewer's colour fit predicts brighter than NUV ≈ 19, about 4 of 48 are unmatched
  (the reviewer's figure, not recomputed by us). So the old box
  reaches the AIS depth and would test depth, not coverage. In the same rows, the new box (BP − RP < 0.8, G < 14.5)
  holds 26 stars covered under T-094's rule, 3 of them unmatched (G 13.55-14.47, BP − RP 0.63-0.75, 11-30 GUVcat rows within 3 arcmin), the matched
  ones with NUV ≤ 18.96 and NUV − G ≤ 4.89; BP − RP < 0.7 and G < 14.5 would hold 14 (1 unmatched). The new box was
  chosen after seeing these numbers. From the frozen `mamajek_rows` (no new data), the monotonic rule below drops
  A7V (7760 K, 1.77 Msun) and A3V (8600 K, 1.86 Msun): the members of flame_x0.7 (1.46 Msun), flame (1.67 Msun) and
  flame_spec (1.81 Msun) are unchanged; flame_x1.3 (1.85 Msun) changes from M<sub>G</sub> 1.78, (BP − RP)_0 0.135 to 2.04,
  0.209 (M<sub>G,faint</sub> 2.27 both). The alternative choice, dropping the cooler row of each pair (A8V, 7590 K, 1.81 Msun,
  and A4V, 8250 K, 1.93 Msun, instead of A7V and A3V), would give flame_spec M<sub>G</sub> 2.12 and (BP − RP)_0 0.234 instead
  of 2.24 and 0.305, and would put flame_x1.3 back at T-094's M<sub>G</sub> 1.78 and (BP − RP)_0 0.135 (M<sub>G,faint</sub> 2.19 instead
  of 2.27): flame_x1.3's change is entirely due to which row of the pair is dropped. It is not used. Documentation only, no new catalogue row: the VizieR column list of
  `II/335/galex_ais` (CfA mirror, read 2026-12-04): RAfdeg and DEfdeg, "RA/DE of center of field (avaspra/avaspdec)",
  deg; tile, "Tile number (tilenum)"; img, "Image number"; r.fov, "Distance of the source from the center of the field
  (fov_radius)", deg, listed range up to 0.6; the GUVcat abstract (arXiv:1704.05903: two versions, GUVcat_AIS_fov055
  and GUVcat_AIS_fov050; which one VizieR holds is not stated there); the Gaia DR3 data model of
  `astrophysical_parameters` (read 2026-12-04): `activityindex_espcs` [nm], "the excess equivalent width factor in the
  cores of the Ca II infrared triplet lines with respect to the template inactive spectrum",
  `activityindex_espcs_uncertainty` [nm], `activityindex_espcs_input` ("M1" GSP-Spec, "M2" GSP-Phot parameters); and
  the Gaia DR3 documentation of ESP-CS (read 2026-12-04: processed stars with G ≲ 13, Teff 3000-7000 K, log g 3.0-5.0
  and [M/H] −0.5 to 1.0, about 2 million stars; values from about −0.1 to 1.0 nm; nominal uncertainties about
  0.001 nm, pixel noise only). The source's log g (1.63 GSP-Spec, 1.69 GSP-Phot) is outside ESP-CS's range, so its
  index is expected to be empty and (f) is expected to be a formality ("not evaluable (no ESP-CS index for the
  source)"); it is kept because it costs one row and would be informative if the expectation is wrong.
- *Source inputs.* Taken from the frozen `nuv_record.json` (`source_inputs`, not recomputed): the DR3 position, G and
  BP − RP, ϖ<sub>raw</sub> = 0.35268 mas (the DR4 parallax), ϖ<sub>s</sub> = 0.41389 mas (bias-corrected), σ<sub>ϖ</sub> = 0.00926 mas, M<sub>G,obs</sub> and
  the four M2 keys; and the GSP-Spec [M/H] from its `gspspec`. If that file is not a frozen record, T-096 reads "not
  evaluable (no frozen T-094 record)" and nothing is queried.
- *Data (new queries, sent once, then frozen in a new file).*
  1. GALEX: T-094's CfA ASU request (`II/335/galex_ais`, 1.5 deg, `-sort=_r`, `-out.max=100000`, at most 20 MB) with
     four columns added: RAfdeg, DEfdeg, tile, img (17 columns). A new URL, so a new download of about 0.9 MB (T-094's
     13 columns were 684,213 bytes for 6,947 rows). If VizieR answers with an error line, the request is sent once more
     without the four columns (T-094's URL exactly, which `astrolab.fetch` may serve from its cache) and coverage uses
     the fallback rule below. r.fov is required (a reply without it is "not evaluable").
  2. Gaia DR3 window: T-094's count and query unchanged (the same ADQL, so the cache may serve them; 15,052 rows, about
     1-2 MB if fetched again). Its mh_gspphot is stored this time for the comparison giants.
  3. Mamajek's table: T-094's URL (55,680 bytes; cached). Its version line must be T-094's ("Version 2022.04.16");
     otherwise every (b) cell is "not evaluable" (Mamajek version changed).
  4. The source's `gaiadr3.astrophysical_parameters` row: activityindex_espcs, activityindex_espcs_uncertainty,
     activityindex_espcs_input (one row, under 1 kB).
  5. Only if the source's index is not null: a reference distribution computed on the server: stars in
     `gaiadr3.astrophysical_parameters` JOIN `gaiadr3.gaia_source` with a non-null activityindex_espcs, teff_gspphot
     within ±250 K of the source's GSP-Phot Teff and logg_gspphot within ±0.5 of the source's GSP-Phot log g (both
     from item 2; gate 1: the reference must be giants like the source, so it may well be empty, since ESP-CS
     processed log g 3.0-5.0 only) and G between 10.5 and 12.5; counted first (`ctx.count`), then a histogram in
     0.005 nm bins (GROUP BY on the server, at most 2,000 rows, a few kB). A histogram over the row cap is "not
     evaluable (reference too large)", not a stop.
  In all about 1 MB of new data (up to about 3 MB if the cache no longer holds T-094's replies), within the study
  budget. The XP spectrum is left out: Ca II H and K emission (393-397 nm) is far narrower than the XP resolution at
  the blue end of BP, and reading the 330-400 nm region would need model spectra outside this project's verified
  inputs.
- *Coverage (replaces T-094's; 6q item 1).* Field centres: the distinct (RAfdeg, DEfdeg) of the cone's rows, rounded
  to 0.0001 deg. R<sub>cut</sub> (gate 1, robust to a stray row): the 99.9th percentile of the cone's r.fov, snapped to 0.50 deg
  if it is at most 0.505, else to 0.55 deg if at most 0.555, else the percentile itself (GUVcat's versions cut at 0.50
  or 0.55 deg); stored with the r.fov summary (number, median, 99th and 99.9th percentiles, maximum, rows above R<sub>cut</sub>).
  Consistency check: for at least 99% of the rows with finite values, |r.fov − the row's separation from its own field
  centre| ≤ 0.02 deg (gate 1: the field centre is the aspect-solution pointing, which may differ slightly from the
  detector centre; the median and 99th percentile of the differences are stored); otherwise the known-answer check reads "not evaluable (field centres inconsistent with
  r.fov)" and (a) and (b) are "not evaluable (coverage)". Edge margin (gate 2): m = max(0.02 deg, the measured 99th
  percentile of those differences); with the 0.02 deg check passed, m can exceed 0.02 deg only marginally; stored. A
  Gaia star is *covered* if it lies within R<sub>cut</sub> − m of at least one field centre and at least 3 arcmin inside the
  analysis radius (as T-094). Fallback (field columns unavailable, so no differences are measured and m = 0.02 deg):
  covered if some GUVcat row j within 3 arcmin of the star has r.fov_j + sep_j ≤ R<sub>cut</sub> − m (by the triangle
  inequality the star then lies within R<sub>cut</sub> − m of row j's field centre). The rule does not
  depend on whether the star itself is detected. Matching, cleanliness, the one-to-one rule and non-detections are
  T-094's (nearest GUVcat row within 3 arcsec; clean = Nafl 0 and Nexf 0 or 1; stars sharing a match dropped; a
  covered star without a match is a non-detection, NUV − G = +infinity). T-094's coverage is also stored per star
  (descriptive).
- *Known-answer check (registered; pass criterion; revised at gate 1).* KA stars: window stars other than the
  source with BP − RP < 0.8 and G < 14.5 (in the frozen T-094 rows their matched NUV is at most 18.96, about 1.8 mag
  above the AIS depth of about 20.8; the box was chosen after seeing those rows, see above), covered under the new
  rule and not sharing a match. Reading (exact): "passed" if there are at least 20 and at most max(1, floor(0.05 n))
  of them are unmatched; "failed (k of n unmatched)" otherwise; "not evaluable (fewer than 20 stars)". Stored
  (descriptive): the same counts for the new box under T-094's coverage, and T-094's box (BP − RP < 1.0, G < 15)
  under both coverages (expected 18 of 129 under T-094's, as the referee found; under the new coverage the
  depth-limited red stars remain unmatched). Unless the check reads "passed", (a) and every (b) summary are "not
  evaluable (coverage)": (b)'s template quantiles and (a)'s ranks both use non-detections, and a giant
  non-detection that is a tile gap would move the source's rank, so neither is read without a working coverage. The
  activity reading does not depend on the check.
- *(a) Giant alone.* T-094's (a) unchanged (locus giants with |BP − RP − 1.592| ≤ 0.15 and |M<sub>G,obs</sub> + 0.43| ≤ 1.0;
  p<sub>red</sub> and p<sub>det</sub>; the readings "consistent with the single-giant locus", "NUV excess relative to the single-giant
  locus" (p < 0.05 both ways), "NUV deficit relative to the single-giant locus" (p > 0.95 both ways); fewer than 10
  giants or no detection: "not evaluable"), with the new coverage. Descriptive only (6q item 7): the comparison
  giants' GSP-Phot [M/H] (number with a value, median, 16th and 84th percentiles) beside the source's (GSP-Phot −0.47,
  GSP-Spec −0.17), and p with flagged detections kept.
- *(b) Inner pair.*
  - Members (6q item 4): Mamajek's rows with Teff 5,000-10,000 K and finite Msun, M<sub>G</sub> and Bp-Rp, sorted by Teff
    (ascending); a row is kept only if its Msun is at least the largest Msun of the cooler rows kept before it
    (otherwise dropped and listed); equal masses averaged; M_G(m) and (BP − RP)_0(m) by linear interpolation in Msun on
    the kept rows; M_G,faint(m) = the largest M_G among the kept rows within 0.1 Msun of m. The kept sequence is
    monotonic in Msun and in Teff.
  - Extinction: the window variant only (the window stars' GSP-Phot medians, as T-094). The source variant is dropped
    (6q item 3: its template selection picks intrinsically cooler stars; a correct variant needs an ultraviolet
    extinction coefficient, not among this project's verified inputs). The source's own A_G (0.445) is larger than the
    window's (0.280); this would make a pair fainter, i.e. it works toward "not excluded", and is reported as a limit.
  - Template kinds (dwarf, evolved), their windows and the M2 keys: T-094's.
  - Four predictions per M2 key and template kind, NUV_pair = G<sub>pair</sub> + a template quantile of NUV − G, G<sub>pair</sub> =
    M_G + A_G + DM − 2.5 log10 2:
    - *central, bias-corrected*: M<sub>G</sub> = the template-window M<sub>G</sub> (dwarf: M<sub>G</sub>(m); evolved: M<sub>G,faint</sub>(m) − 0.75),
      DM = 5 log10(100 / ϖ_s), the templates' median;
    - *central, raw parallax*: the same with DM = 5 log10(100 / ϖ<sub>raw</sub>);
    - *conservative, bias-corrected*: M<sub>G</sub> = the pair magnitude (dwarf: M<sub>G,faint</sub>(m); evolved: M<sub>G,faint</sub>(m) − 0.75),
      DM = 5 log10(100 / (ϖ_s − 2σ_ϖ)), the templates' 97.7th percentile;
    - *conservative, raw parallax*: the same with DM = 5 log10(100 / (ϖ<sub>raw</sub> − 2σ_ϖ)) (T-094's choice, since
      ϖ_raw < ϖ_s).
    For a prediction, a kind is "not evaluable" if it has fewer than 10 templates or its quantile touches a
    non-detection (T-094's rule); otherwise it excludes if NUV_pair < NUV_obs − 2 e_NUV (one threshold for all four,
    19.035).
  - Reading per M2 key and prediction (T-094's rule): "excluded at the registered threshold" if both kinds exclude;
    "not excluded" if either kind does not exclude; otherwise "not evaluable".
  - Summary per prediction (explicit; replaces T-094's): with E = the keys whose reading is not "not evaluable":
    "excluded at every M2 key" if every key is excluded; "excluded at every evaluable M2 key (k of 4; not evaluable:
    <keys>)" if E is neither empty nor all keys and every key in E is excluded; "not excluded at some evaluable M2 key
    (<keys>)" if some key in E is not excluded; "not evaluable (no evaluable M2 key)" if E is empty. Before these:
    checked in this order: "not evaluable (no NUV error)" without e_NUV, then "not evaluable (coverage)" if the
    known-answer check did not pass ((a) needs no e_NUV, so it is "not evaluable (coverage)" whenever the check did
    not pass).
  - Dependence on the bias (one reading each for the central and the conservative pair of summaries, exact): "same
    with and without the DR4 parallax-bias correction" if the two summaries fall in the same of the four categories
    above; "depends on the DR4 parallax-bias correction" otherwise; "not evaluable" if either is not one of the four.
  - Stored per key, kind and prediction: the predicted NUV, NUV_obs minus it, the DM, the template counts and the
    quantile.
- *(f) Activity.* A = activityindex_espcs, s = its uncertainty (0 if null); q50, q84 and q97.7 of the reference from
  the histogram (linear inside a bin; stored as q50, q84 and q97_7). Readings (exact): "active (Ca II IRT index above the 97.7th percentile of
  similar stars)" if A − 2s > q97.7; "inactive (Ca II IRT index at or below the 84th percentile of similar stars)" if
  A + 2s ≤ q84; "intermediate" otherwise; "not evaluable (no ESP-CS index for the source)" if A is null (or the source
  has no row); "not evaluable (fewer than 100 reference stars)"; "not evaluable (reference too large)"; "not
  evaluable (<error>)" after a failed query or a reply that cannot be read. Stored: A, s, the input flag, the reference count and percentiles. Caveat: the light of
  an F-type companion in the RVS band could fill in the Ca II cores relative to a single-giant template, so "active"
  does not exclude a pair; it removes the need for one.
- *Combined reading (exact; T-096's (a) with (f)).* (a) "excess" and (f) "active": "the NUV excess has a chromospheric
  explanation (Ca II IRT active); it does not require an inner pair"; (a) "excess" and (f) "inactive": "the NUV excess
  is not accompanied by Ca II IRT activity; an inner pair and metallicity remain"; (a) "excess" and (f) intermediate or
  not evaluable: "the cause of the NUV excess is not determined by this test"; (a) "consistent" or "deficit": "no NUV
  excess to explain"; (a) not evaluable: "not evaluable".
- *Failures and freeze.* As T-094: download-limit errors stop the run; a failed query (network, HTTP, timeout) leaves
  the record "not frozen (query failed: <which>)" and the next run queries again (reusing the cache); a reply that
  arrived but cannot be used (a VizieR error line on the fallback request, no table, missing columns, an unsorted
  truncated reply, a dwarf table without its header) is an outcome and is frozen, with the readings that need it "not
  evaluable (<reason>)". The run writes `results/nuv2_record.json` (query metadata, R<sub>cut</sub>, the field centres and the
  consistency check, the source's GALEX row, the window extinction, the kept and dropped Mamajek rows and the members,
  the activity row and reference histogram, and the per-star rows the readings use: the giant window, every template
  window and the known-answer sample, with both coverages, the match, the one-to-one flag and [M/H]) with the date,
  only after the whole run succeeds; a frozen file that cannot be read stops the run before anything is written. Every
  later run reads it, sends none of these queries and recomputes the readings; `summary.json` gains
  `post_hoc_dr4.t096`. It runs inside the normal `python -m astrolab run 001` path, after T-094 (no temporary switch).
  Changing the frozen file needs a new to-do item.
- *Expected (stated now; revised at gates 1 and 2).* Known-answer check: uncertain. It passes only if at most 1
  unmatched star remains among at least 20 box stars under the new coverage (the new rule can also add stars that
  T-094's rule left out, and n can fall below 20, which reads "not evaluable (fewer than 20 stars)"). In the frozen
  rows 3 of the 26 stars of the new box are unmatched under T-094's coverage; two of them have the lowest and the
  third-lowest GUVcat-row counts within 3 arcmin of the 26 (11 and 18, against a median of 31), as expected near a
  tile edge, the third 30 (a similar fraction, 4 of 48, was seen among stars predicted brighter than NUV ≈ 19 in the
  old box). If it fails, (a) and (b) are "not evaluable (coverage)": T-096 cannot then tell tile gaps
  from non-detections, T-094's frozen readings stand as they are, and the line stops anyway. If it passes: (a) stays "NUV
  excess relative to the single-giant locus" (the source is bluer than every detected giant; dropping gap stars
  removes non-detections, which never rank bluer). (b): more cells evaluable; both central summaries "excluded at every
  M2 key" or "... every evaluable M2 key" (the 1.46 Msun central prediction is 0.76 mag brighter than observed with ϖ<sub>s</sub>
  and about 0.41 mag with ϖ<sub>raw</sub>); conservative with the bias correction excluded (by about 0.05 mag for flame_x0.7,
  more for the heavier keys), without it "not excluded at some evaluable M2 key (flame_x0.7)"; so the conservative
  bias reading "depends on the DR4 parallax-bias correction" and the central one "same with and without the DR4
  parallax-bias correction". A conservative, bias-corrected exclusion margin of about 0.05 mag is far smaller than the
  source-versus-window difference in A<sub>G</sub> (0.445 − 0.280 ≈ 0.16 mag, more in NUV), so such an "excluded" hinges on the
  extinction choice (window medians) as much as on the bias. (f) "not evaluable (no ESP-CS index for the source)"; combined "the cause of the NUV
  excess is not determined by this test".
- *Scope and limits.* As T-094 (an equal main-sequence pair only; field stars in the ±25% parallax window assumed to
  share the source's extinction; templates assumed to share a possible pair's metallicity and age; non-detections
  handled by ranks and quantiles). A covered star may still fall in a masked region of its image; the known-answer
  check measures this only for bright blue stars. The window extinction is used for the pair while the source's own
  A<sub>G</sub> is about 0.16 mag larger: any bias-corrected exclusion with a margin below that is extinction-dependent. Exclusion of the pair removes this alternative only and does not
  establish a compact object; "not excluded" is not evidence for a pair; no black-hole claim follows either way.
- Output: `summary.json` `post_hoc_dr4.t096`; `results/nuv2_record.json`.

## 3. Data (with size estimate)

| Input | Source | Selection | Est. rows / size |
|---|---|---|---|
| BH1, BH2 full NSS rows incl. `corr_vec` | `gaiadr3.nss_two_body_orbit` (TAP gaia) | 3 source_ids | 2 rows, < 10 kB |
| BH coordinates/photometry | `gaiadr3.gaia_source` | 3 source_ids | 3 rows |
| Screen | `nss_two_body_orbit` JOIN `gaia_source` LEFT JOIN `astrophysical_parameters` | astrometric orbit types, `parallax_over_error > 5`, `f_M > 0.25` (computed in ADQL) | to be checked with COUNT first; expect 10^3-10^4 rows, < 5 MB |
| NS candidates | El-Badry et al. 2024 Table 1 (21 source_ids, M2, P) | transcribed from arXiv:2405.00089v2 HTML | 21 rows, in `ns_candidates_elbadry2024.json` |

*Note 2026-11-14 (design plan 008):* the DR3 rerun adds one input, the DR3 position and G of the
109 DR3 ids the study uses (`gaiadr3.gaia_source`, < 200 rows, < 50 kB), archived as
`reference_ids.json` for the DR4 identity check.

The DR3 table has ~443k solutions in total; we never download it. The mass
function is evaluated on the server.

### DR4 addendum to section 3 (2026-11-14, before the DR4 release)

| Input | Source | Selection | Est. rows / size |
|---|---|---|---|
| DR4 schema, tables, columns, solution types | `TAP_SCHEMA`; GROUP BY on `nss_two_body_orbit` | metadata | < 1,000 rows each |
| Resolution of DR3 ids | DR4 `gaia_source` (and the DR3-DR4 cross-match table if published) | 109 unique DR3 source_ids (87 DR3 rows with M2 > 3 incl. BH1, BH2 and the 51 survivors; 21 NS; BH3; literature-labelled) | < 300 rows |
| All solutions of the screen candidates (S3-DR4, and the veto columns of the DR4 candidate table) | DR4 `nss_two_body_orbit` JOIN `gaia_source` LEFT JOIN `astrophysical_parameters`, by id in chunks of <= 500 | sources with a screen row of M2 > 3 not already fetched as targets, controls or resolved ids | counted on the server first; expected a few x 10^3 rows. Stop rule: above 50,000 rows (~15 MB at ~300 bytes/row) S3-DR4 is "not evaluable" and nothing is fetched; no post-hoc narrowing. Bounded anyway by the screen (< 50,000 rows) times the solutions per source |
| Target, control and survivor solutions | DR4 `nss_two_body_orbit` JOIN `gaia_source` LEFT JOIN `astrophysical_parameters` | the resolved ids | < 500 rows |
| Screen | same query as DR3 on the DR4 schema | same cuts | counted on release day; DR3 gave 3,343. Above 50,000: S1-DR4 fails and is recorded first (run-book step 2) |
| Post-hoc T-085 reference sample (2026-12-03) | DR4 `nss_two_body_orbit` JOIN `gaia_source` (async) | AstroSpectroSB1 giants with f / sin³ i < 0.02 Msun, `MOD(source_id, 11) = 0` (section 2, T-085) | counted: 2,738 rows (29,315 without the subsample), about 3 MB |
| Post-hoc T-088 public-catalogue record (2026-12-03; superseded by T-089: the table name was wrong and CDS was down) | `gaiadr3.gaia_source` by id; VizieR `II/335/gr6x7` (GALEX) 5 arcsec cone; SIMBAD by identifier (5 arcsec cone as fallback) | 5296919570584886016 only (section 2, T-088) | 3-4 single-row queries, about 10 kB |
| Post-hoc T-089 retry (2026-12-03) | CfA mirrors: VizieR ASU `II/335/galex_ais` (GALEX GUVcat_AIS GR6+7) 5 arcsec cone; SIMBAD sim-tap (`simbad.cfa.harvard.edu`), T-088's two queries; then frozen in `results/catalogue_record.json` | 5296919570584886016 only (section 2, T-089) | 2-3 single-row requests, about 10 kB, once |
| Post-hoc T-094 NUV test (2026-12-04) | CfA VizieR ASU `II/335/galex_ais` 1.5 deg cone (13 columns incl. flags and exposures); Gaia DR3 `gaia_source` 1.5 deg parallax window (G < 17, counted first) and 6 arcsec neighbour cone; the source's `astrophysical_parameters` row; Mamajek's dwarf table (version 2022.04.16 read); then frozen in `results/nuv_record.json` | the field around 5296919570584886016 (section 2, T-094) | GALEX about 20,000-45,000 rows, 3-6 MB (bounded: 100,000 rows, 20 MB); Gaia 2,000-15,000 rows (stop above 50,000), under 2 MB; the rest under 0.1 MB; once |
| Post-hoc T-096 NUV re-derivation and activity check (2026-12-04) | CfA VizieR ASU `II/335/galex_ais` 1.5 deg cone with the field columns RAfdeg, DEfdeg, tile, img (17 columns); T-094's Gaia DR3 window and Mamajek table (the same requests; may come from the cache); the source's ESP-CS activity index (`astrophysical_parameters`); a server-side histogram of the index for similar stars, only if the source has one (counted first); then frozen in `results/nuv2_record.json` | the field around 5296919570584886016 (section 2, T-096) | GALEX 6,947 rows, about 0.9 MB (bounded: 100,000 rows, 20 MB); activity 1 row, under 1 kB; histogram at most 2,000 rows, a few kB; about 1 MB new, up to about 3 MB if T-094's Gaia and Mamajek replies are no longer cached; once |
| DR3 reference values | `results/dr3/` (archived DR3 run: periods and their errors, a0, M1 used; `reference_ids.json` with DR3 position and G of the 109 ids, fetched in the DR3 rerun before 2026-11-25) | committed files | < 1 MB |

The release-day count and its size estimate (rows x ~300 bytes) are written into this table
before the screen is fetched. Result files stay under 1 MB (AGENTS.md section 1): the screen
points are thinned in `run.py` when the screen is large (design plan 008, section 2.4).

*Release-day count (2026-12-03, run-book step 2, server-side aggregates only):* the DR4 screen
(six astrometric types through the orbit view, `parallax_over_error > 5`, `f_M > 0.25`) has
**134,063 rows** (~40 MB at ~300 bytes/row), of 4,339,110 astrometric solutions. This is above
50,000, so by the pre-registered rule S1-DR4 fails, the screen is not fetched and S3-DR4 is "not
evaluable"; there is no post-hoc narrowing. By type (descriptive): Orbital 96,017,
AstroSpectroSB1 18,723, OrbitalPoorlyConstrained 17,053, OrbitalAlternative 2,242, VIMO 27,
AstroSpectroSB2 1. Without the two vetoed types the count would still be 114,768, so the outcome
does not depend on the type-rule amendment.

## 4. Method

- a0 from Thiele-Innes constants (DR3 doc eq. 7.15); for pseudo-circular solutions
  without G, use G = -AF/B (DR3 doc) via COALESCE in the screen query.
- f_M = (a0 / parallax)^3 / P<sub>yr</sub>^2 assumes the companion is dark (photocentre =
  primary). A luminous companion shrinks the photocentre orbit, so this M2 is a
  lower bound in that case; a triple can mimic a massive dark companion.
- M2 solves M2^3 = f_M (M1 + M2)^2.
- Uncertainties (R1, R2): Monte Carlo over the full covariance of
  (parallax, A, B, F, G, P) rebuilt from `corr_vec` in the official `nsstools` order
  (verified by unit test against nsstools), and M1 ~ N(M1, sigma_M1).
- Screen: per-row central M2 with M1 from FLAME (flag when missing; flag giants by
  absolute magnitude and FLAME radius when available).

### DR4 addendum to section 4 (2026-11-14, before the DR4 release)

- Method unchanged; the release is the parameter `PARAMS["release"]` (design plan 008). The vetoes
  and the solution choice used on DR4 are defined in the section 2 addendum.
- A formal run refuses to overwrite results of another release that are not archived in
  `results/<release>/` (both directions).
- DR4 type names, the non-validated types and the `corr_vec` order (`covariance_trusted`) are
  confirmed on release day (run-book steps 1.4-1.5) and logged before the first formal DR4 run.

## 5. Results (2026-11-11)

Pre-registered criteria:

| | Result | Verdict |
|---|---|---|
| R1 | BH1: M2 = 13.3 +2.9/-2.3 Msun (DR3 astrometry only) vs 9.62 +/- 0.18 (astrometry + RV): +1.4 sigma | pass (low power, see s6) |
| R2 | BH2: M2 = 8.52 +0.61/-0.56 Msun vs 8.9 +/- 0.3: -0.6 sigma | pass |
| S1 | 3,343 rows (0.4 MB) of 169,227 astrometric solutions; with published M1, BH1 M2 = 12.8, BH2 M2 = 8.5 (> 3) | pass |
| S2 | 21/21 NS candidates pass `f_M > 0.25` (weakest f_M = 0.41) | pass (weak test, see s6) |
| S3 | 87 solutions with M2 > 3 Msun: 2 known; 5 without pre-registered labels | report |
| D1 | DR4 ADQL generated (`results/dr4_screen_query.json`); schema name to confirm on release day | pass (generation only) |

Post-hoc additions (after the referee review, NOT pre-registered; marked * on the web page):

- **R1b**: against El-Badry et al. 2023a's own *astrometry-only* solution (a0 = 3.00 +/- 0.22 mas,
  M2 = 12.8 +/- 2.0 Msun) we get a0 = 3.02 mas (+0.09 sigma) and M2 = 13.3 Msun (+0.23 sigma).
- **Predicted RV range** from the astrometric orbit (2K, with cos i = (AG - BF)/a0^2) matches
  El-Badry et al. Table E1 for all six listed sources (e.g. 167 vs 171 +/- 10, 49 vs 50 +/- 2 km/s).
- **Vetoes**: (i) non-validated `OrbitalAlternative`/`OrbitalTargetedSearch` solutions; (ii)
  `rv_amplitude_robust` < 0.5 x predicted RV range. On 23 positive controls (BH1, BH2, 21 NS):
  0 vetoed — but only 4 of the 23 have `rv_amplitude_robust`, so veto (ii) is weakly tested on positives.
- Where `rv_amplitude_robust` exists, veto (ii) agrees with the literature verdict in every case
  (vetoes 3640889032890567040, 6281177228434199296, 3664684869697065984; keeps BH2).
- After vetoes and literature: **51 unknown candidates remain, all giants and/or low-significance
  solutions; no unlabelled main-sequence host survives.** No discovery is claimed.
- 4 vetted sources carry more than one NSS solution; joins now use (source_id, nss_solution_type).
- *Note 2026-11-14 (design plan 008):* from now on a control counts as vetoed if its primary
  solution (R-sel, DR4 addendum to section 2) is vetoed, on DR3 as on DR4, instead of any of its
  rows. On DR3 this changes no number: no control row was vetoed and BH1/BH2 have one solution each.
- 0 rows are lost to NULL a0 in the server-side computation.

### 5b. DR4 run (2026-12-03, T-002)

Formal run of the DR4 addendum (`results/`; DR3 archived in `results/dr3/`), with the release-day
decisions and amendments of section 2 (note 2026-12-03). 126 s; all result files < 21 kB.

| Criterion | Verdict | Numbers |
|---|---|---|
| Resolution | 109/109 resolved | 107 by direct id, 2 through `dr3_neighbourhood`; 0 unresolved |
| R1-R3 | not evaluable | `covariance_trusted` = False (DR4 correlations over Campbell elements). Central M2: BH1 10.36 (paper 9.62 +/- 0.18), BH2 10.28 (8.9 +/- 0.3), BH3 34.50 (32.70 +/- 0.82) Msun |
| S1-DR4 | fail | screen 134,063 rows >= 50,000 (screen not fetched); the target part holds (all three M2 > 3) |
| S2-DR4 | pass | 20/20 NS candidates with a DR4 solution pass the cuts (needed 18; 20/21 have a solution) |
| V-DR4 | pass | 0 of 23 controls vetoed; RV veto applicable to 18 (see 6c, item 2) |
| F-DR4 (51 survivors) | 9 persists, 41 mass-below, 1 solution-gone | 0 unresolved, type-vetoed, insufficient, rv-vetoed or period-changed |
| S3-DR4 | not evaluable | screen not fetched (S1-DR4 bound) |

Data quirks: `rows_dropped_null_a0` = 0; no ambiguous FLAME or RV rows; no source with two
solutions of the same type. BH2's DR4 primary is an astrometry-only `Orbital` solution (it also has
an `SB1` solution; DR3 had `AstroSpectroSB1`); BH3's is `AstroSpectroSB1` with P = 4142.9 +/- 96.4 d
(paper 4253.1 d).

*Reading (post hoc, 2026-12-03, after the referee; not a criterion):* the 41 `mass-below` labels
come almost entirely from M1, not from the orbits. For the matched survivors the DR4 orbits keep
a0 (median ratio 0.98) and P (1.00), and f_M rises by 10%, but DR4 FLAME (`ap_xp`) gives M1 a
median 0.45 times the DR3 FLAME value (for the 41: DR3 M1 mostly 3-6 Msun, DR4 M1 median 1.3 Msun,
range 0.84-3.1, about half near 1 Msun). With
the DR4 orbits and the DR3 M1, 32 of the 41 would stay above 3 Msun
(`explore/dr4_mass_below.py`); the other 9 fall below 3 Msun with either M1. F-DR4 therefore mostly
compares two FLAME versions; neither
`mass-below` nor `persists` is evidence about a dark companion. The central M2 of BH1 and BH2
are 8-16% above the published values, mainly through a smaller DR4 parallax (section 6c, item 3).

### 5c. Post-hoc DR4 decomposition (2026-12-03, T-078)

Readouts of the plan in section 2 (`summary.json` `post_hoc_dr4`; per-survivor columns in
`survivors_dr4.json`). Post hoc and not blind (section 2); no DR4 verdict or label changed.

| Readout | Result |
|---|---|
| (a) M2 > 3 by cell, 50 matched survivors | DR3 orbit + DR3 M1: 50; DR3 orbit + DR4 M1: 11; DR4 orbit + DR3 M1: 41; DR4 orbit + DR4 M1: 9 |
| (a) the 41 `mass-below`, as planned | 32 "M1-driven", 9 "orbit-driven" |
| (a) the 41, order-independent (added after the referee) | M1 change alone suffices only: 29; orbit change alone only: 2; either alone: 7; both needed: 3 |
| (b) parallax +0.03 / -0.03 mas | persists above 3: 4 / 9 of 9; matched above 3: 4 / 13 |
| (b) targets, central M2 [Msun] | BH1 10.36 (+0.03: 9.98; DR3 parallax: 9.89; paper 9.62); BH2 10.28 (9.36; 8.26; paper 8.9); BH3 34.50 (32.77; no DR3 orbit; paper 32.70) |
| (c) giant M1 = 1.0 / 1.5 Msun (48 of 50 matched flagged giants) | persists above 3: 1 / 2 of 9; persists with M2 > M1: 5 |
| (d) RV-informative (applicable and G_RVS <= 12) | controls: 3 of 18 applicable, 0 RV-vetoed ("RV half weak"); survivors: 22 of 27, 0 RV-vetoed (1 applicable without `grvs_mag`) |
| (e) screen without VIMO and AstroSpectroSB2 | 134,035 rows (28 fewer) |

Reading (with the referee, 6d): the DR4 FLAME revision of the giants' M1 is the main reason the
DR3 survivors fall below 3 Msun (29 only through M1, 7 through either change, 3 need both); only 2
fall only through the DR4 orbit (the DR4 orbit alone would demote 9). Of the 9 `persists`, 8 rest on DR4 FLAME M1 of 1.85-6.5 Msun; at
M1 = 1.0 Msun all but one fall below 3 Msun, at 1.5 Msun all but two (5595854104759609728 stays at
3.03). The one that stays in every arm (5296919570584886016, M1 1.54, f_M 2.27) is above 3 Msun at
M1 = 1.0 and at +0.03 mas. The parallax arm and the RV readouts are proxies, not
tests (6d).

### 5d. Post-hoc R1-R3 with the DR4 covariance (2026-12-03, T-077)

The rule of section 2 ("Post-hoc R1-R3 with the DR4 covariance"), on the archive DR4 solutions with their raw
parallaxes; `summary.json` `post_hoc_dr4.r_dr4_covariance`. The pre-registered R1-R3 stay "not evaluable".

| Target | DR4 solution | M2 [Msun] (16/50/84%) | Paper | Deviation | Post-hoc label |
|---|---|---|---|---|---|
| BH1 | Orbital (astrometry only) | 9.52 / 10.37 / 11.25 | 9.62 ± 0.18 | +0.85 sigma | pass |
| BH2 | Orbital (astrometry only) | 9.90 / 10.27 / 10.65 | 8.9 ± 0.3 | +2.86 sigma | fail |
| BH3 | AstroSpectroSB1 | 33.80 / 34.50 / 35.22 | 32.70 ± 0.82 | +1.65 sigma | pass |

This matches the forecast written before the run (BH2 fail, BH3 pass, BH1 uncertain). Rerunning with the
Campbell columns refetched the DR4 solutions; the pre-registered DR4 verdicts, the T-078 readouts and the survivor
labels are identical to the committed run.

*Reading (with the referee, 6f; post hoc).* All three central values are high mainly because the raw DR4
parallaxes are low: no parallax zero-point is applied. DR4 publishes `gaia_source.tentative_parallax_bias`, and
the DR4 dormant-black-hole paper (Gaia Collaboration, Mazeh et al., arXiv:2612.04279, numbers as reported by the
referee and not yet checked against the paper) uses corrected parallaxes 0.055-0.061 mas larger than ours. With
those, the central M2 would be about 9.67, 8.53 and 31.41 Msun, all within 2 sigma (referee's recomputation). So
the BH2 "post-hoc fail" should not be read as evidence of tension with El-Badry et al. 2023b; it probably reflects
the uncorrected parallax of an astrometry-only solution (to be checked in T-081). BH1's pass rests on a DR4 archive
uncertainty (±0.86) about 4-5 times the published mass uncertainties (0.18 in El-Badry et al. 2023a, 0.20 reported
for the DR4 paper); BH3's sigma_ours (0.71) depends on the a0-period correlation of 1.00 (without the correlations
it is 2.45, referee's recomputation). A zero-point-corrected rerun with a parallax floor is registered as T-081.

### 5e. Post-hoc R1-R3 and survivor masses with the DR4 parallax bias (2026-12-03, T-081)

The plan of section 2 (T-081); `summary.json` `post_hoc_dr4.r_dr4_bias_corrected` and `f_bias_corrected`. 82 bias
values fetched, none missing; the pre-registered DR4 verdicts and the other post-hoc readouts are unchanged.

| Target | tentative_parallax_bias | corrected parallax (ours / DR4 paper) | M2 [Msun] | vs original paper | vs DR4 paper | Post-hoc label |
|---|---|---|---|---|---|---|
| BH1 | −0.054 mas | 2.112 / 2.114 | 9.70 (+0.82/−0.79) | +0.10 sigma | +1.22 sigma | pass |
| BH2 | −0.061 mas | 0.847 / 0.848 | 8.55 (±0.37) | −0.74 sigma | −0.85 sigma | pass |
| BH3 | −0.046 mas | 1.706 / 1.715 | 31.88 (+0.76/−0.74) | −0.74 sigma | +0.79 sigma | pass |

Survivors (central values, no floor): median bias −0.060 mas (range −0.046 to −0.069, like the targets'). With the
corrected parallax 4 of the 50 matched survivors have M2 > 3 Msun, all 4 of them `persists` (of 9); none of the 41
`mass-below`. With the DR3 M1 instead, 27 would.

Against the forecast: all three targets within 2 sigma, as expected; BH1 is +1.22 sigma from the DR4 paper, not the
forecast "about 3 sigma" (the forecast used about sigma_paper alone; the archive solution's sigma is about 0.8 Msun);
4 persists remain, not "fewer than 4".

*Reading (with the referee, 6g; post hoc).* The bias correction removes the T-077 offsets: our corrected parallaxes
equal the DR4 paper's to ≤ 0.002 mas for BH1 and BH2 (0.009 for BH3, whose improved orbit changes its parallax), and
the T-077 "BH2 post-hoc fail" disappears. The post-hoc pass of BH1 is weak: its sigma (about 0.8) cannot separate
the original paper's 9.62 from the DR4 paper's 8.69. The "4 of 9 persists" is a fragile central-value count set by M1, not by the parallax:
all four lie just above 3 Msun (3.33, 3.22, 3.20, 3.13), three of them have M2 < M1 (DR4 FLAME M1 4.59, 4.54, 6.50
Msun), so an ordinary companion is not excluded, and the fourth (5296919570584886016) has an M1 that changed from 3.30
to 1.54 Msun between DR3 and DR4. An independent M1 for the persists is T-079.

### 5f. Post-hoc check of the persists' M1 and of a1 (2026-12-03, T-079)

The plan of section 2 (T-079); `summary.json` `post_hoc_dr4.t079`. The pre-registered DR4 verdicts and the other
post-hoc readouts are unchanged.

*(a) The 9 persists, bias-corrected parallax.* With M1 at the FLAME median, 16% and 84% bounds: 4, 4 and 4 with
M2 > 3 Msun (all 9 have finite FLAME bounds, none falls back to the DR3 M1). 8 of 9 have a FLAME-spec mass; with it,
1 of the 8 tested stays above 3 Msun (5296919570584886016: M1 1.90, M2 3.41), and 5312973707356934016 is untested
(no FLAME-spec mass). M2 > M1: 3 with FLAME, 2 with FLAME-spec. FLAME flags: seven of nine carry the output-warning
digit (C = 1, the third of "ABCD"); 6058017496664039168 has '2012' (low-S/N input, evolstage and age removed).

| Persist | FLAME M1 (16-84%) | FLAME-spec M1 | M2 FLAME | M2 FLAME-spec | rho raw / corrected |
|---|---|---|---|---|---|
| 2165818043058152576 | 4.54 (4.46-4.61) | 3.46 | 3.22 | 2.79 | – |
| 2168144330479387008 | 3.78 (3.70-4.03) | 4.09 | 2.52 | 2.63 | 0.78 / 0.68 |
| 2183428714641582976 | 2.09 (1.90-2.30) | 2.90 | 2.44 | 2.87 | 1.09 / 0.91 |
| 5296919570584886016 | 1.54 (1.46-1.59) | 1.90 | 3.13 | 3.41 | 1.13 / 0.97 |
| 5312973707356934016 | 6.50 (6.35-6.65) | – | 3.20 | – | – |
| 5353676837544003200 | 1.85 (1.75-2.01) | 1.12 | 2.15 | 1.71 | 1.19 / 0.95 |
| 5595854104759609728 | 4.59 (4.07-4.85) | 3.10 | 3.33 | 2.71 | 1.16 / 0.88 |
| 5968984130270654208 | 2.98 (2.85-3.29) | 3.45 | 2.67 | 2.87 | – |
| 6058017496664039168 | 4.76 (4.50-5.10) | 4.48 | 2.87 | 2.77 | 0.89 / 0.85 |

*(b) a1 (AstroSpectroSB1).* rho is **not tied**: none of the 33 survivors' rho_raw is within 0.1% of 1 (median
1.050, range 0.78-1.27; 10 within 5%); with the corrected parallax the median is 0.945 (0.68-1.06; 14 within 5%).
BH3: rho_raw 1.021, corrected 0.993. Reading: "not tied: rho with the corrected parallax is reported as a check of
the parallax". The expectation stated before the run (tied) was wrong.

*Reading (with the referee, 6h; post hoc).* In DR4's AstroSpectroSB1 model K1 and a0 are fitted separately (all 14
parameters free), so the DR4 addendum's note that the a0-based f_M "is the same quantity" as the a1-based one does
not hold in DR4; for BH3, M2 from a1 = K-based (no parallax) is about 32.4 Msun (referee; approximately the raw-parallax 34.50
scaled by rho_raw^-3), close to the published 32.70. The corrected rho has an upper envelope near 1 and a one-sided tail below 1, strongest for bright
giants (6058017496664039168 at about −10 sigma, referee): the signature of luminous companions or triples, and
independent support for the sign and approximate size of the bias correction (referee). The FLAME 16-84% bounds are
model-internal (−11% to +11% of the median, mostly narrower) while FLAME and FLAME-spec differ by 6-40% for the same
stars (five of eight by 20% or more), so "4/4/4" says nothing about robustness. No persist is confirmed: of the four
above 3 Msun, three have M2 < M1 (one of these, 5595854104759609728, also shows luminous light in rho, 0.88), and the
fourth (5296919570584886016: M2 above 3 Msun with every M1 tried, M2 > M1, rho 0.97, consistent with a dark companion
at 1 sigma) cannot exclude an inner binary of two stars of about 1.7 Msun
(the standard triple false positive). A Monte Carlo over the full covariance of rho (with the
luminous-light bound 1 − rho) and of the parallax-free M2, with BH3 as the known answer, is registered as T-082.

### 5g. Post-hoc Monte Carlo of rho and the parallax-free M2 (2026-12-03, T-082)

The plan of section 2 (T-082); `summary.json` `post_hoc_dr4.t082`. The pre-registered DR4 verdicts and the other
post-hoc readouts are unchanged.

*Known answer.* BH3: rho 0.956-1.035 (2.3-97.7%), parallax-free M2 32.52 Msun (−0.21 sigma_paper from 32.70):
passes; `reading` "ok".

*Survivors.* All 33 AstroSpectroSB1 survivors evaluated (no dropped draws); 23 have rho consistent with 1; **1 is
dark-consistent by the rule**: 5296919570584886016 (rho 0.775 / 0.965 / 1.193; parallax-free M2 3.34 with FLAME M1,
3.63 with FLAME-spec, 2.93 with 0.7 FLAME, 3.71 with 1.3 FLAME, all above M1; lum_flame 126 Lsun; inner pair
excluded in 99.8-100% of the draws for every M1). The other five AstroSpectroSB1 persists are not: four do not exclude
an inner pair (2168144330479387008, 2183428714641582976, 5353676837544003200, 5595854104759609728, the last also not
M2 > M1 for every M1), and 6058017496664039168 has rho 0.81-0.89 and also fails (ii). The expectation stated before the run (that
5296919570584886016 would fail (iii)) was wrong: draws with a large K have both a low rho and a large M2, so the
pair they would need is brighter (corr(rho, M2) = −0.95, referee).

*Reading (with the referee, 6i; post hoc).* "Dark-consistent" here means only: a giant with an unseen companion of
about 3 Msun whose light is below that of one equal-mass main-sequence pair, under stated assumptions. It does not
exclude an inner triple of main-sequence stars (exclusion fraction 0.62, referee), a neutron star plus a main-sequence
star, or K damped by a blended companion's lines; (iii) has no known-answer or false-positive calibration; lum_flame
is not propagated (the fraction falls to 0.977 at 2 L and 0.69 at 3 L, referee; for the FLAME M1: for 0.7 x FLAME (iii) fails at about 1.14 L, referee, 5l); and rho depends on the parallax
bias correction (1.13 with the raw parallax). At 2.9-3.7 Msun the companion is in the mass gap and below the DR4
dormant-black-hole paper's 5 Msun threshold (the source is not in that paper). No black-hole or discovery claim is
made. The referee also found that DR4's AstroSpectroSB1 correlations of K with the inclination and the parallax
follow a pattern that should not appear if K came from the RVs alone: either K is tied to the astrometry in the
model or the assumed order around K is wrong; to be checked (T-083) before any rho interval is quoted as
calibrated. A calibration of (iii) by injection and that check are registered as T-083; a high-resolution spectrum
(a second set of lines) would be decisive but is outside this project.

### 5h. Post-hoc injection calibration of the T-082 rule (2026-12-03, T-083)

The plan of section 2 (T-083); `summary.json` `post_hoc_dr4.t083`. The pre-registered DR4 verdicts and the other
post-hoc readouts are unchanged.

*(A), (C).* The column order of DR4's AstroSpectroSB1 solutions matches the data model's `bit_index` table, so the K
correlations of 6i are not an order error. How they arise is only inferred: eq. 11.110 writes the model's K in terms of the
astrometry, but a K derived that way would correlate negatively with the parallax, while all 42 cached rows are
positive, so that sign stays unexplained. The DR4 known-issue lists do not apply.

*(B) 5296919570584886016* (the only source the rule passes; M1 1.54 Msun FLAME, M2 3.34 Msun, lum_flame 126 Lsun),
200 mocks per configuration, fractions of mocks:

| Configuration | true beta | dark-consistent | rho consistent with 1 | excludes inner pair |
|---|---|---|---|---|
| dark | 0 | 0.94 | 0.94 | 0.995 |
| equal pair (2 x 1.67 Msun) | 0.110 | 0.005 | 0.655 | 0.005 |
| pair light x0.5 | 0.058 | 0.11 | 0.885 | 0.12 |
| pair light x1.5 | 0.156 | 0 | 0.385 | 0 |
| pair light x2 | 0.197 | 0 | 0.11 | 0 |
| triple (3 x 1.11 Msun) | 0.035 | 0.49 | 0.91 | 0.555 |
| neutron star + 1.94 Msun star | 0.101 | 0 | 0.685 | 0 |

M2 > M1 holds in all mocks of every configuration; none is not evaluable. Readings fixed before the run: power "the
rule has power for a dark companion on this source" (0.94); light-model sensitivity "a pair half as bright as L = M^4
would mostly not be called dark-consistent" (0.11). The pairs at and above the boundary pass at 0.005, 0 and 0, within
the nominal 2.3% (implementation check). Against the expectations stated before the run: dark high, equal pair about
0.02 (0.005), x1.5 and x2 low, triple substantial (0.49), neutron star plus main-sequence star low (0), as expected;
"x0.5 high" was wrong (0.11): the rule passes a companion only if its light lies well below the boundary, resolving
beta to about 0.04-0.05 (referee).

*Reading (with the referee, 6j; post hoc).* The rule separates a dark companion from the equal pair it was built
against, but that pair (two 1.67 Msun stars, heavier than the 1.54 Msun giant) and the neutron-star case (a 1.94 Msun
star) are implausible for main-sequence companions coeval with a giant anyway. The plausible luminous alternative with
every member below M1, a triple of 1.11 Msun stars, is called dark-consistent in 49% of its mocks: the rule does not
separate a dark companion from it. The mocks are centred on the observed values of a source selected as 1 of 33
(winner's curse: the power and the low rates are optimistic; at the nominal 2.3% per source the chance that at least
one of 33 boundary pairs passes is about one half, referee), and the systematics (a rho offset, a bias-correction error
beyond the 0.007 mas floor, lum_flame) are not injected. So 5296919570584886016 stays "dark-consistent by the rule" in
the narrow sense of 5g, the rule is no discriminator against an inner triple, and no black-hole or discovery claim is
made. Follow-up: a luminous null limited by stellar evolution, with truths drawn from the posteriors, over all 33
AstroSpectroSB1 survivors (T-084).

### 5i. Post-hoc survey-wide luminous null (2026-12-03, T-084)

The plan of section 2 (T-084); `summary.json` `post_hoc_dr4.t084`. The pre-registered DR4 verdicts and the other
post-hoc readouts are unchanged (checked: the summary is identical apart from `t084` and its parameters). 33
survivors, 200 mocks each per model and sigma_sys, none not evaluable.

| Model | sigma_sys (mas) | lambda | P(N >= 1) (binomial band) | p<sub>s</sub> of 5296919570584886016 |
|---|---|---|---|---|
| luminous_max | 0 | 0.025 | 0.025 (0.000-0.049) | 0.005 |
| luminous_max | 0.02 | 0.125 | 0.118 (0.046-0.186) | 0.02 |
| luminous_equal | 0 | 0.28 | 0.259 (0.196-0.318) | 0.175 |
| luminous_equal | 0.02 | 0.46 | 0.391 (0.293-0.477) | 0.23 |
| dark | 0 | 2.83 | 0.981 | 0.69 |
| dark | 0.02 | 2.70 | 0.969 | 0.62 |

Reading fixed before the run (luminous_equal, sigma_sys 0.02 mas): **"the rule cannot exclude a coeval equal-split
luminous companion across the survivors"** (P(N >= 1) = 0.39), as expected. Against the other expectations: the
luminous_equal p<sub>s</sub> for 5296919570584886016 (0.175-0.23) held; the luminous_max p<sub>s</sub> for that source failed at both sigma_sys
(0.005 at 0 and 0.02 at 0.02 mas, not below 0.005), and P(N >= 1) for luminous_max held at 0 (0.025) but failed at
0.02 mas (0.118, not below 0.05; 11 sources nonzero), and the plan's
argument that luminous_max would fall below 0.05 "from the rule's construction" was wrong: condition (iii) bounds each
source at about 2.3%, not the union over 33 (up to about 0.53), and says nothing about sigma_sys, which lies outside
the rule's error model (referee).

*Reading (with the referee, 6k; post hoc).* Under the null that each survivor has a coeval main-sequence triple or
pair of equal stars, the rule calls one or more survivors dark-consistent with probability 0.26-0.39, so the one
observed is not unusual; under the dark model about 2.7 would be expected. The observed count of 1 discriminates
neither way (Poisson-binomial P(N = 1) 0.15 all dark against 0.33 all luminous_equal at sigma_sys 0.02, referee).
The null rests mostly on one source (5296919570584886016 gives half to five-eighths of lambda; the rule has power, dark p<sub>s</sub> > 0.25, on
4 of 33) and on an assumed sigma_sys: from 0 to 0.02 mas P(N >= 1) for luminous_max grows about fivefold. The binomial
band ignores the 19-28 sources at p<sub>s</sub> = 0 (with their 95% upper limits P(N >= 1) would reach 0.36-0.54, referee). The
truth is drawn from posteriors centred on selected data, so the dark power for the persisting source falls from 0.94
(T-083, centred) to 0.62-0.69. No black-hole or discovery claim. Follow-up: measure the rule's error model on DR4
AstroSpectroSB1 giants with a negligible companion light (rho should be 1), then rerun with that offset and scatter,
common-mode and independent, and paired models (T-085).

### 5j. Post-hoc measured error model and survey rerun (2026-12-03, T-085)

The plan of section 2 (T-085); `summary.json` `post_hoc_dr4.t085`. The pre-registered DR4 verdicts and the other
post-hoc readouts are unchanged (checked: the summary is identical apart from `t085` and its parameters).

*Error model* (2,738 reference rows, all evaluated; 0.07% clipped from the fit): median rho − 1 = +0.017; s = −0.0066 (95%
−0.0107 to −0.0024); delta = +0.0078 mas (0.0049 to 0.0108); s<sub>z</sub> = 0.78 (0.74 to 0.81). Median rho − 1 by a0 S/N
tertile: +0.036, +0.018, +0.009. Reading 1: **"the rule's error model is not adequate (common parallax error
delta)"** (delta above the 0.005 mas tolerance; s passes only by the tolerance on its point value; s<sub>z</sub> passes).

*Data* (reading 2): **"5296919570584886016 stays dark-consistent under the measured error model"**; it is the only
dark-consistent survivor of 33, with the catalogue luminosity and with the luminosity rescaled to the corrected
distance.

*Survey* (reading 3, luminous_equal, catalogue luminosity): common-mode P(N >= 1) = 0.32 (per-source product 0.31;
with the p<sub>s</sub> = 0 upper limits 0.51): **"the rule cannot exclude a coeval equal-split luminous companion across the
survivors"**. Reported without a threshold: luminous_max 0.09 (rescaled luminosity 0.03); dark mean count 3.5
(rescaled 4.5) against 1 observed; p<sub>s</sub> of 5296919570584886016 0.175 (luminous_equal), 0.025 (luminous_max), 0.775
(dark).

*Against the expectations stated before the run:* the source staying dark-consistent and the survey reading held; the
rest failed: s is −0.7%, not a few percent; the model fails on delta, not on s; the combined correction does not
raise the data's rho at about 1 mas (s raises it by about 0.7%, delta lowers it by about 0.8%; arithmetic, not stored); and the reference sample's rho is above 1, the
opposite of the survivors' median 0.946.

*Reading (with the referee, 6l; post hoc).* The reference sample does not reproduce the survivors' low rho, so that offset is not explained by a calibration error of the rule measured on this reference sample: it points to companion light or to effects specific to the survivors.
The referee suggests the measured delta is a selection effect of the reference sample, not a parallax error (to be
tested in T-086): rho − 1 falls with the K signal-to-noise ratio (+0.075, +0.046, +0.006 below 8, 8-15, above 15,
referee) and falls towards the f cut (the proposed mechanism is not confirmed), and on the 1,186 rows with K S/N > 15
(the survivors' regime) the fit gives s = −0.0027, delta = +0.0022 mas, s<sub>z</sub> = 0.82, which would read "adequate"
(referee). s<sub>z</sub> < 1 depends on DR4's catalogue correlations (0.95 with them set to zero,
referee), whose order T-083 checked against the data model but whose positive parallax-K correlation is unexplained; an
s<sub>z</sub> below 1 shrinks the survivors' errors and likely makes the rule more decisive (dark mean count 3.5-4.5 against
2.7-2.8 in T-084, which also used an independent 0.02 mas parallax error), so the survey numbers here are likely
optimistic. 5296919570584886016's status does not hinge on s<sub>z</sub> (its inner pair
is excluded in 99.8-100% of the T-082 draws). The common-mode term used only the bootstrap error of delta (0.0016
mas), not a position-dependent zero-point scatter, so the clustering concern of 6k item 2 is still untested. No
black-hole or discovery claim. Follow-up: the error model in the survivors' regime, with and without the
correlations, with a separate per-source zero-point term, and readings 2 and 3 rerun with it and with s<sub>z</sub> = 1 (T-086).

### 5k. Post-hoc error model in the survivors' regime and rerun (2026-12-03, T-086)

The plan of section 2 (T-086); `summary.json` `post_hoc_dr4.t086`. The pre-registered DR4 verdicts and the other
post-hoc readouts are unchanged (checked: the summary is identical apart from `t086` and its parameters).

*Matched rows:* 308 of 2,738 at the 16th percentile (K S/N >= 18.6, a0 S/N >= 40.7). Error model with the
correlations: s = −0.0100 (95% −0.0171 to −0.0028), delta = +0.0178 mas (0.0070 to 0.0298), s<sub>z</sub> = 0.80; without the
correlations: s = −0.0097, delta = +0.0177 mas, s<sub>z</sub> = 0.98; all rows without the correlations: s = −0.0059, delta =
+0.0074 mas, s<sub>z</sub> = 0.95. Reading 1: **"the rule's error model is not adequate (common parallax error delta)"** (s
passes its 0.01 tolerance only on its point value, |s| = 0.00999; its interval excludes 0).

*Data* (reading 2, primary model): **"5296919570584886016 does not stay dark-consistent under the matched error
model"**; 0 of 33 survivors are dark-consistent, also without the per-source term (sigma_ps = 0).

*Survey* (reading 3, luminous_equal, primary model): common-mode P(N >= 1) = 0.16 (product 0.17, with the p<sub>s</sub> = 0
upper limits 0.42): **"the rule cannot exclude a coeval equal-split luminous companion across the survivors"**.
Without thresholds: luminous_max 0.045 (sigma_ps = 0: 0.03); dark mean count 2.09 (2.63); p<sub>s</sub> of 5296919570584886016
0.105 (luminous_equal), 0.005 (luminous_max), 0.61 (dark). The survey still compares with T-082's observed 1, while the
same model gives 0 on the data (`n_observed_t086_data`); under the dark model P(N >= 1) = 0.91, so 0 would be about a
9% outcome (referee).

*Against the expectations stated before the run:* s<sub>z</sub> near 1 without the correlations (0.98) and the survey reading
held; reading 1 ("adequate" expected), the source staying dark-consistent, and the dark mean count back near 2.7 (2.09
with sigma_ps, 2.63 without) failed.

*Reading (with the referee, 6m; post hoc).* The change of reading 2 is not robust. Only condition (iii) fails, and
only for M1 = 0.7 x FLAME (1.08 Msun): its inner-pair exclusion fraction falls from 0.998 (T-082) to 0.914 without and
0.822 with sigma_ps, against 0.977; conditions (i) and (ii) hold in every variant (referee). The shift alone (s, delta)
gives 0.931, sigma_ps alone 0.940, s alone 0.999 (referee). The matched rows are matched in S/N but not in parallax
(median 1.47 mas, only 5 below 0.6 mas; the source is at 0.414 mas), so delta / parallax is extrapolated to the source;
reference rows at parallax 0.3-0.6 mas with K S/N >= 18.6 give rho − 1 = −0.0002 ± 0.0069 (151 rows), about 4 sigma
from the matched model's +0.028 there, and the offset appears only when the a0 S/N cut is added, consistent with a
selection effect of the f cut combined with the a0 S/N cut (referee, mechanism not confirmed). s and delta are
degenerate (bootstrap correlation −0.88; adding delta lowers chi² by 7.2), and the sign of delta is opposite to the
over-correction reported for bright stars in DR3 (referee, unverified). What is robust: for the 0.7 x FLAME M1,
condition (iii) sits near its 97.7% edge, so a 1-3% shift of rho or about 0.01 mas of extra parallax scatter decides
it. 5296919570584886016's status therefore stays open: "dark-consistent by the rule" under T-082-T-085, not under the
matched model, and the matched model is probably biased. No black-hole or discovery claim. Follow-up: the offset
measured directly in the survivors' parallax window, with a mock of the reference selection to test the proposed
mechanism, pre-registered before any rerun (T-087).

### 5l. Post-hoc rule offset in the survivors' parallax windows and a selection mock (2026-12-03, T-087)

The plan of section 2 (T-087); `summary.json` `post_hoc_dr4.t087`. The pre-registered DR4 verdicts and the other
post-hoc readouts are unchanged (checked: the summary is identical apart from `t087` and its parameters).

*Window offsets* (cuts K S/N >= 18.62, T-086's values; all 33 windows evaluable, 32 at ±30% and one (5595854104759609728) at ±50%): median +0.0008, range
−0.0048 to +0.0083. For 5296919570584886016: o = +0.0003 ± 0.0078 (119 rows, Birge ratio 0.83, median +0.0036).

*Data* (reading 1): **"5296919570584886016 stays dark-consistent with its parallax-window offset"**; it is the only
dark-consistent survivor, also at o ± its standard error.

*Selection mock* (reading 2): with the a0 S/N cut the median delta over 20 realisations is +0.0036 mas, positive in 14
of 20 (predicted rho excess at 0.414 mas +0.007, against T-086's +0.033); without it −0.0015 mas, positive in 6:
**"T-086's matched delta is not reproduced by the reference selection"**.

*Against the expectations stated before the run:* the window offset near 0 and the source staying dark-consistent
held; the mock without the a0 cut not reproducing held; the mock with the a0 cut reproducing failed (about a fifth of
T-086's excess).

*Reading (with the referee, 6n; post hoc).* The selection makes a small positive delta, and T-086's +0.0178 sits near
the 95th percentile of the mock realisations (1 of 20 above it), so it is most simply that small bias plus a
fluctuation of about 2 sigma (referee); understated catalogue errors or the s-delta degeneracy may contribute. The
window offset is a fair, if anything conservative, calibration for this source (its K S/N 19.4 and sigma_rho about 0.10
match the window; the reference sample's steep trend of rho with K S/N is likely an f-cut artefact (per the referee's mock) the survivor does not
share, referee). Across T-082 to T-087 5296919570584886016 is dark-consistent by the rule except under T-086's
extrapolated model; the condition closest to failing is always (iii) for M1 = 0.7 x FLAME (fraction 0.995-0.998 against 0.97725, referee). It would fail at a rho offset of +0.017 (about 2 standard errors from the window value; robust), a
mean parallax shift of +0.0073 mas, an extra per-source parallax scatter of 0.0095 mas (within the 0.01-0.015 mas discussed in the literature, unverified; fragile), or a giant luminosity 1.14 times lum_flame (+0.055 dex; fragile; about 1.56
times if lum_flame used the uncorrected parallax, unverified) (all referee, seed 42). The luminosity sensitivity quoted
in 5g and 6i (0.977 at 2 L) does not apply to this M1 and understated the fragility. So the status is "marginally
dark-consistent by the rule", and the rule does not separate it from an inner triple (T-083). Further calibration on
Gaia's orbit catalogue cannot settle it (it cannot constrain the per-source parallax term at 0.01 mas, the luminosity
or the triple alternative, referee); the decisive test is a spectrum (lines of a luminous companion), outside this
project. No black-hole or discovery claim. Follow-up within reach: store the (iii) margins and the flip thresholds,
and check the source's ultraviolet and spectral energy distribution in public photometry by a single-row query
(T-088).

### 5m. Post-hoc margins of 5296919570584886016 and a public-catalogue record (2026-12-03, T-088)

The plan of section 2 (T-088); `summary.json` `post_hoc_dr4.t088`. The pre-registered DR4 verdicts and the other
post-hoc readouts are unchanged (checked).

*Margins* (reading 1). Condition (iii) fractions for M1 = FLAME, FLAME-spec, 0.7 x FLAME, 1.3 x FLAME: 1.0, 1.0,
0.998, 1.0 as run; the same at T-087's o; 0.999 and 0.99325 for 0.7 x FLAME at o ∓ its standard error (threshold
0.97725). Flip thresholds of the rule as run (seed 42): rho offset 0.0175 (2.23 T-087 standard errors from 0),
mean parallax shift +0.0075 mas (0.81 parallax errors with the floor as stored; the referee notes the right yardstick for this zero-point shift is the bias correction, of which it is 12%), extra parallax scatter 0.0097 mas (1.05
parallax errors), giant luminosity x 1.1375 (0.056 dex, against T-084's assumed 0.1 dex). All four are set by the
0.7 x FLAME M1 (1.08 Msun), the only M1 near its edge: with the FLAME M1 the referee finds no flip in rho offset, 0.047
mas, 0.034 mas and x 2.0; with FLAME-spec only x 2.86; with 1.3 x FLAME none in range (referee). The expectation
(thresholds near the referee's T-087 estimates) held.

*Catalogue record* (readings 2 and 3): **"not evaluable"** for both: the VizieR query timed out and SIMBAD returned an
HTTP 404 page ("Page unavailable — CDS") on 2026-12-03; the DR3 position was recorded (b about −10.9 degrees). No study
in this repository had completed a VizieR or SIMBAD query before, so an endpoint problem is not excluded (referee).
"Not evaluable" was a registered outcome for the ultraviolet reading but not for SIMBAD's. The GALEX and SIMBAD
expectations could not be tested. The inner-triple question, which T-088 had narrowed out of scope before the run,
remains unaddressed.

*Reading (with the referee, 6o; post hoc).* A fair summary: by the T-082 rule 5296919570584886016 is dark-consistent
with its narrowest margin in condition (iii) at the lowest M1 tried (0.7 x FLAME), which also sets all four flip thresholds; there it flips at a giant luminosity
0.056 dex higher, at a mean parallax shift of +0.0075 mas (+0.010 mas if the luminosity is rescaled with the distance;
12% of the applied −0.061 mas bias correction, so the verdict needs DR4's tentative bias right to about 7.5 µas), at an
extra scatter of 0.010 mas, or at a rho offset of +0.018; with the nominal FLAME M1 it flips only at a mean shift of 0.047 mas, a scatter of 0.034 mas or a luminosity about twice as high (referee). The thresholds move by about 10-12% with the Monte Carlo seed, and seed
42's base fraction for 0.7 x FLAME (0.998) sits about 1.5 sigma above the average over seeds (0.9962, referee). The
rule does not test the inner-triple alternative, so no compact-object or black-hole claim follows. This line of
post-hoc work on the source stops here: everything decisive needs a high-resolution spectrum or modelled ultraviolet
photometry, outside this project. One retry of the catalogue record is registered (T-089): an endpoint probe, then the
record, then the queries are frozen so that later runs cannot change it.

### 5n. Retry and freeze of the public-catalogue record (2026-12-04, T-089)

The plan of section 2 (T-089); `results/catalogue_record.json` (frozen 2026-12-04) and `summary.json`
`post_hoc_dr4.t089`. One run (`python -m astrolab run 001`, 551 s); the two catalogue queries went to the CfA
mirrors once (about 2.6 kB); every other result file is unchanged apart from line endings and the run records, and
T-088's record is copied as committed ("not evaluable").

*GALEX* (reading 2): **"GALEX has an NUV detection within 5 arcsec (separation recorded)"**: one GUVcat_AIS row at
0.24 arcsec from the Gaia position, NUV = 19.22 ± 0.09 (AB), no FUV magnitude. *SIMBAD* (reading 3, by the identifier
`Gaia DR3 5296919570584886016`): **"SIMBAD lists the source without a spectral type"**: main identifier UCAC2 3641786,
object type SB* (spectroscopic binary), 5 references. The SIMBAD expectation held; the GALEX one ("uncertain") is now
answered by a detection.

*Reading (with the referee, 6p; post hoc).*
- The separation is consistent with the giant itself: its proper motion (about 7 mas/yr) moves it by at most about
  0.09 arcsec between the GALEX epochs and 2016.0, well below GALEX's astrometric scatter. Blending by a Gaia
  neighbour within the 5 arcsec PSF was not checked, and the GALEX flags and exposure times were not stored; the
  missing FUV may simply mean no FUV exposure, so it carries no information.
- SB* with a UCAC2 main identifier most likely comes from SIMBAD's ingestion of the Gaia DR3 orbit itself; the
  referee, reading the SIMBAD page, found the references to be catalogue entries (Gaia, RAVE DR6 and astrometric
  catalogues), not a study of this object (unverified: the run stored only the number of references). So SB* is not
  taken as an independent confirmation of the orbit.
- No inference about an inner triple is drawn here, as registered. For the record only: the referee's
  order-of-magnitude estimate (from memory of GALEX colour–temperature grids, unverified) puts a reddened K giant alone
  at NUV ≈ 19.1–19.7 (± about 1 mag), a main-sequence inner pair of 2 × 1.5–1.7 Msun 1–2.4 mag brighter than
  observed, and a pair of 2 × 1.1 Msun within the uncertainty. Whether the NUV can constrain the inner pair at all is
  left to a new pre-registration with verified inputs (the star's spectroscopic parameters, if a survey such as RAVE
  DR6 has them; a dust map; a UV colour calibration), registered as T-094. The frozen record stays as it is.

### 5o. Post-hoc NUV test of the inner-pair alternative (2026-12-04, T-094)

The plan of section 2 (T-094); `results/nuv_record.json` (frozen 2026-12-04) and `summary.json` `post_hoc_dr4.t094`.
One run (`python -m astrolab run 001`, 570.6 s, commit 664c84b); each of the five queries was sent once. GALEX (CfA
VizieR `II/335/galex_ais`, 1.5 deg): 6,947 rows, 684,213 bytes, not truncated, all 13 columns. The plan expected
20,000-45,000 rows: GALEX AIS coverage of this field is sparse. Gaia DR3 window: counted 15,051 rows (15,052 returned
with the source); 6 arcsec neighbour cone: 0 rows; GSP-Spec: 1 row; Mamajek's table: 55,680 bytes, "Version
2022.04.16". Window extinction medians (14,237 stars): A<sub>G</sub> 0.280, E(BP − RP) 0.152; the source's own: 0.445, 0.235.
The earlier post-hoc readouts are unchanged, and so are the other result files except the run records: `run_info.json`
and `provenance.json` changed; `provenance.json` gained the T-094 query entries and lost T-089's GALEX and SIMBAD query
entries, because the frozen `catalogue_record.json` is now read instead of queried (that file keeps its own endpoints,
row counts and reply lines, not the request URLs). `catalogue_record.json` is not touched.

*Readings (as registered, mechanical).*
- (a) **"NUV excess relative to the single-giant locus"**: the source's NUV − G is 7.73; n = 20 comparison giants
  (covered; 17 non-detections, 3 clean detections), p = 0 and p<sub>det</sub> = 0. The three detections have NUV − G 9.07, 9.57
  and 9.96 (from the frozen per-star rows), so the source is at least 1.3 mag bluer; with 17 of 20 non-detected the
  locus median and percentiles are not defined (stored as null). Two giants sharing a GUVcat match (NUV − G 8.1 and 8.6)
  and one flagged detection were dropped as registered.
- (b) Per M2 key and extinction variant: *window*: flame "not evaluable" (dwarf: 2 templates; evolved: the template
  percentile is a non-detection), flame_spec "not evaluable" (1 and 9 templates), **flame_x0.7 "not excluded"**,
  flame_x1.3 "not evaluable" (0 and 1 templates); *source*: all four "not evaluable" (fewer than 10 templates, or the
  percentile a non-detection). In the one evaluable cell (window, flame_x0.7, m = 1.46 Msun per member) the dwarf kind
  (12 templates, none non-detected) gives a faint-side pair NUV of 19.35 against the threshold 19.03
  (NUV_obs − 2 e<sub>NUV</sub>), so it does not exclude; its central prediction is 18.46, 0.76 mag brighter than the observed
  19.22; the evolved kind is "not evaluable" (percentile a non-detection). Summary: **"not evaluable"** (the registered
  rule: any non-evaluable window cell makes the summary "not evaluable"; see 6q item 2).
- (c) **"no other Gaia DR3 source within 6 arcsec"**.
- (d) **"the source's GALEX row is flagged (values recorded)"**: Nafl = 1 (Nexf 0, Fafl 0), NUV 19.218 ± 0.092 at
  0.24 arcsec, r.fov 0.46 deg, E(B-V) 0.20, no FUV magnitude with FUVexp = NUVexp = 189 s: the FUV band was exposed, so
  the missing FUV is a non-detection, not a missing exposure (5n's open point).
- (e) GSP-Spec Teff 4366 K, log g 1.63, [M/H] −0.17 (GSP-Phot 4340 K, 1.69, −0.47); reported only.

*Against the expectations (stated before the run).* (c) held. (a) did not (expected "consistent", read "excess"); (b)
did not (expected excluded everywhere with the pair 1-2.4 mag too bright; read "not evaluable", the one evaluable cell
"not excluded", its central prediction 0.76 mag too bright); (d) did not (expected clean with no or a short FUV
exposure; read flagged, FUV exposed for 189 s).

*Reading (with the referee, 6q; post hoc, 2026-12-04).*
- The coverage rule counts GALEX tile gaps as non-detections (6q item 1, verified: 18 of 129 covered stars with
  BP − RP < 1.0 and G < 15, which should be well above the AIS depth, are unmatched). So most of the "template
  percentile is a non-detection" verdicts in (b) (5 of the 8 cells) and probably 2-3 of the 17 giant non-detections in
  (a) are coverage artefacts. The frozen readings are left as computed.
- (a)'s excess is large in size (the source is at least 1.3 mag bluer than every detected locus giant, whose NUV of
  21.3-21.8 lies beyond the AIS depth of about 20.8 and is therefore biased bright) but weak in probability: the source
  ranks first of 21 (about 0.048), and p<sub>det</sub> rests on 3 detections. GALEX artifact flags are common in this field
  (96 of 234 covered matches have Nafl ≠ 0: 30 with Nafl = 1, 51 with Nafl = 17, 15 with other values) and flagged stars' NUV − G look like clean ones, but flagged comparison stars are dropped while
  the source is kept. Working against an excess: the source's larger A<sub>G</sub> (0.445 against the window's 0.28). Working
  for it: the source's lower metallicity ([M/H] −0.17 / −0.47; the comparison giants' [M/H] are not stored).
- The excess has the size of the hypothesised pair: removing a giant at NUV ≳ 21 leaves about 19.3-19.5, near the
  faint-side pair prediction of 19.35. That match holds only for the faint-side prediction of the lightest key pair
  (2 × 1.46 Msun); its central prediction (18.46) and the heavier keys would over-produce the NUV. Competing explanations are chromospheric Mg II emission (an active giant) and
  metallicity; neither is tested here.
- (b)'s "not excluded" rests on stacked conservative choices (6q item 5): DM<sub>far</sub> ignores the −0.061 mas DR4 parallax
  bias and subtracts 2σ (+0.46 mag, about 0.35 of it from ignoring the bias), M<sub>G,faint</sub> adds +0.22 and the 97.7th percentile
  +0.21. Centrally the 2 × 1.46 Msun pair would be at NUV 18.46, 0.76 mag brighter than observed, i.e. excluded; so
  whether it is excluded rests mainly on whether DR4's tentative parallax bias is real. The margin is thin: with the bias correction applied (DM<sub>far</sub> from ϖ<sub>s</sub> − 2σ_ϖ, 12.01 instead of 12.38) the faint-side pair NUV becomes 18.99 against the threshold 19.035, excluded by only about 0.05 mag (post hoc, our arithmetic from the stored numbers). The heavier M2 keys could not
  be evaluated, partly because Mamajek's masses are not monotonic in Teff (6q item 4).
- Honest summary (post hoc): in this record the source shows an NUV excess of at least 1.3 mag over the single-giant
  locus, comparable to the faint-side prediction (19.35) for the lightest key pair (2 × 1.46 Msun; the central prediction
  18.46 and the heavier keys would over-produce it); the inner-pair alternative is not excluded
  (centrally it would be, conservatively it is not). No black-hole claim follows either way, and the earlier
  "dark-consistent by the rule" reading (5g, 5m) stands as it was. One tightly scoped re-derivation with a
  chromospheric-activity discriminator is registered as T-096, after which this line stops.

### 5p. Post-hoc NUV re-derivation and activity check (2026-12-04, T-096)

The plan of section 2 (T-096); `results/nuv2_record.json` (frozen 2026-12-04) and `summary.json` `post_hoc_dr4.t096`.
One run (`python -m astrolab run 001`, 590.0 s; code b36b525, results 6b7dee0). GALEX with the field columns (CfA
VizieR `II/335/galex_ais`, 1.5 deg): 6,947 rows, 913,859 bytes; T-094's Gaia DR3 window and Mamajek table were read
from the cache (the same requests); the ESP-CS activity row was queried (1 row); no reference histogram was needed.
`nuv_record.json` and `catalogue_record.json` are unchanged; `provenance.json` gained the T-096 entries and lost
T-094's (their record stays in commit e05105d and in `nuv_record.json`).

*Coverage.* Three GALEX fields; all 6,947 rows' r.fov agree with the distance to their field centre (median |Δ| 3 ×
10⁻⁷ deg, 99th percentile 9 × 10⁻⁷ deg); the 99.9th percentile of r.fov is 0.5496, so R<sub>cut</sub> = 0.55 deg and R<sub>edge</sub> =
0.53 deg (margin 0.02 deg). Mamajek version 2022.04.16; A7V and A3V dropped by the monotonic rule.

*Known-answer check:* **"failed (2 of 29 unmatched)"** (allowance max(1, floor(0.05 × 29)) = 1). The two unmatched
stars are 5296497564275129600 (G 14.47, BP − RP 0.63, 0.477 deg from its field centre, 30 GUVcat rows within 3 arcmin)
and 5296846865377476992 (G 13.81, BP − RP 0.73, 0.491 deg, 18 rows). Descriptive: T-094's coverage on the new box 3 of
31 unmatched (the plan's "3 of 26" came from T-094's frozen rows, which hold 139 of the box's stars; T-096's record
stores all 161); T-094's box under the new coverage 7 of 125, under T-094's 21 of 150.

*Readings (as registered, mechanical).* With the check failed: (a) **"not evaluable (coverage)"**; (b) all four
summaries **"not evaluable (coverage)"**, and the bias dependence "not evaluable"; (f) **"not evaluable (no ESP-CS
index for the source)"** (the source has no `activityindex_espcs`); combined **"not evaluable"**. The per-key cells
are computed and stored in `summary.json` but, by the registered order of checks, are not readings and are not quoted
as results. T-094's frozen readings (5o) stand as they are.

*Against the expectations (stated before the run).* The known-answer check was stated as uncertain, with the failure
branch spelled out ("T-096 cannot then tell tile gaps from non-detections, T-094's frozen readings stand, and the line
stops anyway"); that branch applies. The activity null was expected (ESP-CS covers log g 3-5; the source's GSP-Spec
log g is 1.63).

*Reading (with the referee, 6r; post hoc, 2026-12-04).*
- The failure is not a tile gap, a matching problem or a code error: both unmatched stars lie inside an observed field
  with detections from the same tile and image 33-57 arcsec away, and matched separations (median 0.5-0.6 arcsec) do
  not change with distance from the field centre (referee; the positions and counts verified from the record).
- It is local GALEX incompleteness near bright NUV sources at the field rim (exploratory, the referee's post-hoc cut):
  only 4 GUVcat rows in the cone have NUV < 13, and 3 of the 7 unmatched stars of T-094's box lie within 90 arcsec of
  one, against 1 of 118 matched stars (verified with the referee's read-only script). No field-centre rule can see it.
  A rule excluding such stars would make the check pass (0 of 27), but adopting it now would move the goalposts; it is
  not adopted.
- The check is strict by construction: with n = 29 and an allowance of 1 it fails with probability 0.11, 0.22 and 0.43
  for true per-star loss rates of 2%, 3% and 5% (binomial, verified).
- What the whole NUV line rests on (post hoc): the source's single 189 s detection is flagged (Nafl = 1) and lies in the
  rim zone (r.fov 0.46 deg), where GALEX's edge flag (bit 1) is set on 52% of rows at r.fov 0.40-0.45 and on 98-99%
  beyond 0.45, and on 28 of the 31 rows within 3 arcmin of the source. The (a) rule also drops flagged detections while
  keeping non-detections (6r item 2), which near the rim pushes comparisons toward "non-detection". So T-094's NUV
  excess rests on one flagged rim detection with no clean comparison detections in the same zone.
- As registered, **this line stops**: no further re-analysis of these data. Progress needs new ultraviolet data (a
  second GALEX visit is not available in AIS; a Swift/UVOT image or an ultraviolet spectrum would). No black-hole
  claim follows either way, and the "dark-consistent by the rule" reading (5g, 5m) stands as it was.

## 6. Referee notes (independent subagent, 2026-11-11)

Triage of the referee report (verified = checked by us against code, results or the paper text):

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | Pre-registered qc labels hit both real BHs (BH1 `low-significance`, BH2 `giant`); `significance<20` never fires on OA rows | yes | Accepted as a lesson: labels must be validated on positive controls before use (now done for the vetoes). |
| 2 | FLAME M1 for giants inflates M2; a 3-4 Msun MS companion of a giant is hidden, so M2 > 3 is not a BH signature for giants | yes | Accepted limitation; giants reported as a separate class. |
| 3 | S1 as written ("published M1") was not what the code evaluated | yes | Fixed: S1 now uses published M1. |
| 4 | R1 has little power (sigma_comb ~ 2.6 Msun) and compares to the joint fit | yes | Added R1b vs the DR3-only published solution (post-hoc). |
| 5 | S2 cannot fail (weakest f_M 0.41) | yes | Accepted; recorded. The cut's DR4 suitability is not shown by S2. |
| 6 | 6281177228434199296 ruled out by RV follow-up (El-Badry+23a App. E) | yes (paper text) | Literature labels added (`data/literature_vetting.json`). |
| 7 | OA solutions mostly spurious; periods at harmonics of the 63 d precession | partly (OA statements quoted from Arenou+23 / Holl+23 by the referee; not read by us) | Post-hoc type veto, validated on controls. Period-alias veto not adopted (no validated rule). |
| 8 | No AMRF triage for triples; parallax (Eddington) bias at low S/N; P > baseline | yes | Open questions (s7). |
| 9 | D1 not evaluated; 169,227 hard-coded | yes | Fixed: D1 field + full DR4 query; count now from the server. |
| 10 | ADQL SQRT without clip could drop rows | yes | Measured: 0 rows dropped; kept as a test. |

### 6b. Argument referee (Lean argument and wiki article, 2026-11-14, T-010)

An independent subagent saw the three papers, `argument/Argument.lean` and the citation-type-content table
from `tests/test_lean_arguments.py`, not our article. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | One shared threshold "mass >= 5 Msun" made the BH2 and BH3 quotes (about 8.9 and 32.7 Msun companions) carry a claim about masses they do not discuss; BH1's abstract says "> 5" | yes | Per-system thresholds: BH1 `> 5`, BH2 `>= 8.0`, BH3 `>= 30` Msun; NUM binding now `> 5.0`. |
| 2 | `mod_ns3` was stronger than its quote: the BH3 sentence excludes neutron stars only, not white dwarfs | yes | `mod_ns3` now concludes `NoNS3`; new `lit_wd3` (LIT [implied], Chandrasekhar limit) takes it to BH3. |
| 3 | `mod_fit3` [stated] covers the method, not the step from an estimate to a bound | yes | `mod_fit3` is [implied], like `mod_fit1`/`mod_fit2`. |
| 4 | "Redundant" BH1 mass routes all rest on the same follow-up RVs | yes | Article says redundancy is robustness to dropping one premise, not to a problem in the RV data. |
| 5 | `num_astro1` is redundant and binds a median of a low-significance DR3 solution | yes | Stated in the article; no Lean verdict depends on it. |
| 5b | (from review of the fixes) `lit_wd3` lacked `NoStar3`; `mod_dark2` quote names only a 9 Msun single star | yes | `lit_wd3` takes `NoStar3`; `mod_dark2` is [implied] (mass-luminosity relation). |
| 6 | Minor wording (`Faint2` scope, BH3 conclusion quote, `lit_ns1` neutron-star maximum 2.3-2.5 Msun) | yes | Fixed. |

Verdicts after the fixes: `explicit_insufficient` (GAP `gap_few3`), `stated_insufficient`, 8 BH1 mass-route
premises redundant.

### 6c. Referee of the DR4 run (independent subagent, 2026-12-03)

The referee saw the pre-registration, code and results, not our reading. Triage:

1. *F-DR4 `mass-below` is an M1 effect* (DR3 FLAME giant masses of 3-6 Msun, which Creevey et al.
   2023, arXiv:2206.05870, call unreliable above 2 Msun, against DR4 FLAME about half near 1 Msun;
   the referee counts 8 survivors with DR4 masses of 1.02-1.05 Msun and radii of 27-68 Rsun, possibly a
   grid or prior edge; our exploration finds 9 in that mass range; radii and the edge not checked). **Accepted, verified** (`explore/dr4_mass_below.py`: 32 of 41 stay above 3 Msun with
   the DR3 M1); reported in 5b. The survivors were selected just above 3 Msun, so a re-estimate is
   expected to fall (winner's curse). Labels unchanged (as pre-registered).
2. *The RV veto lost power*: DR4 gives `rv_amplitude_robust` down to G_RVS <= 14 (DR3: the bright
   stars only), where single-transit noise inflates the range; 12 of 23 controls have an observed
   over predicted range above 3 (up to 15), so for them the veto cannot fire. **Accepted, verified**
   (`vetting_controls.json`). Post hoc (2026-12-03): the RV half of V-DR4 is reported as weak
   although 18 controls are formally applicable (`rv_half_weak` = False as computed); the
   "same definition" wording of the RV amendment is completed by this coverage change.
3. *BH1/BH2 central M2 high through the parallax*: DR4 parallaxes are smaller (BH1 2.095 -> 2.058,
   BH2 0.859 -> 0.787 mas; the matched survivors' median ratio 0.96); f_M scales as parallax^-3,
   and neither run applies a parallax zero-point. BH3 agrees in a1 and is high only through its
   shorter period (about 1 sigma in P). **Accepted as a limitation**; a parallax-bias arm is
   part of T-078. R1-R3 remain "not evaluable" as pre-registered (T-077 for the covariance); the
   central values must not be read as consistent.
4. *VIMO (semi-major axis of the variable component) and AstroSpectroSB2 (luminous companion)
   are not dark-companion f_M inputs*, yet the amended type rule includes them. **Accepted**; no
   effect on any verdict (screen not fetched; no target, control or survivor uses them). To be
   excluded before any later screen run (T-078).
5. *Reporting*: `survivors_dr4.json` lacks the DR4 M1, parallax and f_M (accepted, T-078; the
   exploration script reproduces them); the label order puts `mass-below` before `period-changed`
   (as pre-registered: noted); DR4 known issues (560 solutions to be excluded, 686 with swapped
   components) not cross-checked against the 9 `persists` and the targets (T-078). The
   Campbell -> Thiele-Innes conversion, the id resolution and the information barrier (commit
   times and cache retrieval times) were checked and found correct.

Most important further test (referee): a 2 x 2 decomposition of every survivor's M2 into
{DR3, DR4 orbit} x {DR3, DR4 M1}, with a parallax-bias arm and an external M1 arm (T-078).

### 6d. Referee of the post-hoc decomposition (independent subagent, 2026-12-03, T-078)

All readouts were recomputed by the referee from the results files and match. Triage:

1. *The planned "M1-driven / orbit-driven" split depends on the order of the counterfactual.*
   **Accepted, verified, fixed (post hoc):** the order-independent four-way table (29 / 2 / 7 / 3) is
   added to `post_hoc_dr4` and to 5c; also a count of sources whose DR4 M1 falls back to the DR3 value
   (0). The "orbit" axis includes the parallax change.
2. *The parallax arm is not a zero-point test*: the 0.03 mas was measured on the same selected
   sample (the referee's figures from the cached DR3 and DR4 rows: median DR4 - DR3 = -0.035 mas, about -2 times
   the DR3 error, spread -0.18 to +0.12; not in the results files); in
   `AstroSpectroSB1` solutions the RV ties a1, so scaling f_M as parallax^-3 overstates their
   sensitivity (also BH3); a uniform shift ignores the magnitude/colour dependence; the DR3-parallax
   substitution mixes two fits (BH2 8.26 is about -2 sigma from 8.9). **Accepted as a limitation**;
   a reference-sample measurement is T-079.
3. *(d) on the survivors measures their selection*: they had passed the DR3 RV veto by construction,
   so "0 RV-vetoed" is expected; G_RVS <= 12 is a crude proxy (informativeness depends on the
   predicted range against the noise); a missing `grvs_mag` counts as not informative (now counted:
   1 survivor); `dr4.V.rv_half_weak` (False, as pre-registered) and `post_hoc_dr4.d_controls.rv_half_weak`
   (True, proxy) coexist and must be read as such. **Accepted** (limitations; the count added).
4. *(c) is neither giant-specific (48 of 50) nor two-sided* (read only on `persists`; at M1 = 2.0, 6
   matched survivors exceed 3 Msun, 2 of them `mass-below`); 1.0-1.5 Msun is low for luminous giants;
   `mass_flame_lower/upper` and FLAME flags are unused. **Accepted as a limitation**; an independent M1
   for the 9 `persists` is T-079.
5. *`persists` rests on a weak period test* (2168144330479387008: P 1253 -> 1826 d still persists;
   DR3 periods beyond the DR3 baseline). **Accepted** (as pre-registered; noted).
6. *Presentation*: causal-sounding labels for an order-dependent split, and "RV half weak" on a proxy.
   **Accepted**: 5c reports the four-way table and calls (b) and (d) proxies.

Most important next test (referee): check the DR4 M1 of the 9 `persists` independently
(`mass_flame_lower`, FLAME/GSP-Phot flags, HR-diagram masses, spectroscopic or asteroseismic masses
where they exist); then measure the DR3 -> DR4 NSS parallax difference on a non-selected reference
sample (T-079).

### 6f. Referee of the post-hoc R1-R3 (independent subagent, 2026-12-03, T-077)

1. *No bug in the covariance or the Monte Carlo*; the sampled spreads of parallax, a0 and period equal the published
   errors; a row-major reading of the triangle is not positive definite for any target, and the correlation pattern
   is physical (arg_periastron with t_periastron 0.98/0.59/0.79; BH3 a0 with P 1.00). For BH1 and BH2 the 3 x 3
   correlations do not matter (zero correlation gives the same M2); BH3's sigma depends on the a0-P correlation.
   **Noted** (section 5d).
2. *The missing parallax zero-point dominates*: DR4's `tentative_parallax_bias` (column confirmed in TAP_SCHEMA);
   the DR4 dormant-black-hole paper's corrected parallaxes are 0.055-0.061 mas above ours, which would bring all three
   within 2 sigma. **Accepted** (the main limitation); T-081.
3. *No parallax floor* (the DR4 paper adds about 7 micro-arcsec). **Accepted**; T-081.
4. *Astrometry-only versus improved joint orbits*: BH2's DR4 primary is astrometry-only (no combined solution); the
   DR4 paper's improved orbits use RVs and are 3-4 times more precise. **Accepted limitation.**
5. *M1 values* (DR4 paper: 0.93 ± 0.08, 0.97 ± 0.06, 0.81 ± 0.05): secondary. **Noted.**
6. *BH3's period difference is not what drives its +1.8 Msun* (a0 and P move together along the ridge). **Accepted**;
   the forecast's period sentence understated this.
7. *Overstatement by omission in log.md* (labels without the astrometry-only and zero-point caveats). **Accepted**:
   log and section 5d carry them.
8. *Literature*: Gaia Collaboration, Mazeh et al., arXiv:2612.04279 (DR4 dormant black holes: BH1 8.69 ± 0.20, BH2
   8.89 ± 0.15, BH3 31.11 (+0.62/−0.60) Msun from improved orbits; to be verified against the paper before use, T-081);
   arXiv:2612.02782 and 2612.04307 seen in search results only. No `gaiadr4.bh_two_body_orbit` table was found by the
   referee in the paper (the archive lists one; its relation to the paper is unverified).

### 6g. Referee of the bias-corrected post-hoc analysis (independent subagent, 2026-12-03, T-081)

1. *No bug*: the sign follows the DR4 page ("parallax - tentative_parallax_bias") and is applied the same way to
   targets and survivors; our corrected parallaxes match the DR4 paper's (2.112/0.847/1.706 against
   2.114/0.848/1.715 mas), a strong external check. The floor enters the targets' Monte Carlo only; the survivors use
   central values (as planned). **Noted** (5e).
2. *The "4 of 9 persists" is driven by M1, not the parallax* (27 with the DR3 M1; the four are just above 3 Msun; 3 of
   4 have M2 < M1; the fourth's M1 changed 3.30 → 1.54). **Accepted** (5e); T-079.
3. *For AstroSpectroSB1 solutions (BH3, 33 of 50 survivors (the referee said 30; recounted), 6 of 9 persists) scaling f_M as parallax^-3 at fixed a0
   may be inconsistent with the joint fit* (whether a0 and K are tied is unverified). **Accepted as a limitation**; a
   parallax-free check from K, P, e and i is added to T-079.
4. *A single-star bias on an orbit solution's parallax*: justified by the DR4 paper (Fabricius et al. 2026) for
   binaries, moot for the targets (match to ≤ 0.002 mas), less certain for giants at G 10-13. **Accepted limitation.**
5. *The survivors' bias distribution matches the targets'* (−0.046 to −0.069). **Noted.**
6. *Remaining differences from the DR4 paper are in the orbits* (BH1: same parallax and M1, 9.70 against 8.69 from the
   archive a0 and P); M1 differences (BH2 1.07 against 0.97) do not change the labels. **Noted.**
7. *The forecast misses are reported honestly*; the log should say why doubling the shift (0.03 → 0.06 mas) left 4
   persists and that 3 of the 4 have M2 < M1. **Accepted**: 5e and the log.
8. *Literature*: Lindegren et al. 2026 (DR4 parallax-bias recipe; cited on the ESA page, no arXiv ID; unverified);
   Fabricius et al. 2026 (cited by arXiv:2612.04279; unverified).

### 6h. Referee of the persists' M1 and a1 check (independent subagent, 2026-12-03, T-079)

1. *The a1 formula and units are correct* (recomputed for all 42 AstroSpectroSB1 rows, exact match). **Noted.**
2. *DR4's AstroSpectroSB1 model is not tied* (all 14 parameters fitted; `semi_major_axis` is the photocentre a0), so
   the pre-run expectation was wrong and the DR4 addendum's "same quantity" note does not hold in DR4; for BH3 the
   a1-from-K route gives about 32.4 Msun with the raw parallax. **Accepted** (5f).
3. *The rho scatter exceeds the quoted errors* (linear propagation without correlations, median sigma_rho 0.037;
   chi² 290 raw, 390 corrected over 33); the corrected rho has an upper envelope near 1 and a one-sided low tail,
   strongest for bright giants: luminous companions or triples, not a parallax error; the "kinematic parallax" minus
   the raw parallax has a median of +0.031 mas (+0.044 to +0.048 for G > 11.5) against the bias of +0.060.
   **Accepted** (referee's computation; 5f); the README's "a check of the parallax" is a joint check of parallax and
   darkness.
4. *The FLAME 16/84% bounds are model-internal* (the referee said ±2-5%; recounted: −11% to +11%, mostly narrower)
   while FLAME and FLAME-spec differ by 6-40% (the referee said 20-40%; five of eight are in that range); the
   persists are selected on high M1. **Accepted**: "4/4/4" is not a robustness statement.
5. *FLAME-spec* (GSP-Spec inputs; preliminary calibrated values; models from the main sequence to the RGB tip) is
   probably better for giants but contaminated by a luminous companion in the composite RVS spectrum (referee's
   judgement). `flags_flame` "ABCD": seven of nine persists carry C = 1 (the referee said eight; recounted); '2012' means low-S/N input and evolstage/age
   removed (6058017496664039168). **Noted.**
6. *No persist is confirmed* (the referee wrote "not a candidate"; gate-1 review: overstated for the fourth);
   5296919570584886016 is "a mass-gap-range companion consistent with dark at 1 sigma,
   unconfirmed"; 5312973707356934016's M1 = 6.50 on the main sequence (BP−RP 1.17, R 5.6 Rsun) is doubtful.
   **Accepted** (5f).
7. *Minor*: several `ap_xp`/`ap_rvs` rows per source would be overwritten silently (none in the cache); "1 of 9" should
   read "1 of 8 tested, 1 untested". **Accepted** (5f); the first noted.
8. *Literature*: verified this session: the DR4 data model (`nss_two_body_orbit`, `ap_xp`), the DR4 FLAME documentation
   (16.3.5), arXiv:2612.04279 (requires M2 > M1; none of the checked persists listed). Unverified: Halbwachs et al.
   2023 (2206.05726), Creevey et al. 2023 (2206.05864), Fouesneau et al. 2023 (2206.05992), Recio-Blanco et al. 2023
   (2206.05541), Shahaf et al. 2023 (2209.00828), El-Badry et al. 2024 (2403.12146).

### 6i. Referee of the rho Monte Carlo (independent subagent, 2026-12-03, T-082)

1. *The per-draw rule is correct* (reproduced from cache: rho 0.775/0.965/1.193, fraction 1.0 with the FLAME M1); corr(rho, M2) = −0.95
   through K/sin i, so the exclusion effectively rests on a0 and the corrected parallax; a diagonal covariance gives
   the same verdict. **Noted** (5g).
2. *DR4 AstroSpectroSB1 correlations around K look anomalous* (corr(i, K) changes sign at 90 degrees and grows with
   |cos i|; corr(parallax, K) positive in all 42 rows, up to 0.97): either K is tied to the astrometry or the order
   around K is wrong; this widens rho for this source (0.775-1.193 against 0.834-1.115 diagonal). **Accepted**: to be
   checked (T-083).
3. *(iii) excludes only one equal-mass main-sequence pair*: an inner triple (fraction 0.62), four stars (0.45), or a
   neutron star plus a main-sequence star are not excluded; the BH3 known answer never exercises (iii), so (iii) has
   no false-positive calibration. **Accepted**: injection calibration in T-083.
4. *K damped by a blended companion's lines* would raise rho towards 1 and lower the parallax-free M2 (about 13%
   damping, f about 0.09 in the RVS band, would turn a pair's rho 0.84 into 0.965). **Accepted as a limitation.**
5. *lum_flame errors*: fraction 0.977 at 2 L, 0.69 at 3 L (for the FLAME M1; for 0.7 x FLAME about 1.14 L, 5l); extinction (b about −9 degrees) and a blue companion could
   bias it low; other biases (the raw-parallax distance, the companion's light) make it high. **Accepted as a
   limitation.**
6. *The bolometric M^4 relation is conservative for pairs* (G-band beta_pair 0.151 against 0.11), not for item 3.
   **Noted.**
7. *rho depends on the bias correction* (1.13 with the raw parallax); (iii) survives shifts of +0.01 to +0.06 mas.
   **Noted.**
8. *The label*: "a giant with an unseen companion of about 3 Msun whose light is below that of one equal main-sequence
   pair, under stated assumptions"; no black-hole claim; below the DR4 paper's 5 Msun cut; the source is not in
   arXiv:2612.04279 ([V], absence). SIMBAD could not be queried; Shahaf et al. (2209.00828, 2309.15143), El-Badry et
   al. (2402.06722), Arenou et al. (2206.05595) unverified. **Accepted** (5g).

### 6j. Referee of the injection calibration (independent subagent, 2026-12-03, T-083)

1. *The configuration the rule excludes is the implausible one*: the equal pair's members (1.67 Msun) and the
   neutron-star case's star (1.94 Msun) are heavier than the 1.54 Msun giant, so coeval main-sequence stars would have
   evolved; the plausible triple (3 x 1.11 Msun) is called dark-consistent in 49% of mocks. **Accepted** (5h leads with
   this, not with the power).
2. *Selection and look-elsewhere*: 1 of 33 sources, mocks centred on its observed (selected) K and M2; corr(rho, M2) =
   −0.95 makes an upward K fluctuation likely (winner's curse); at the nominal 2.3% per source, P(at least one of 33
   passes) is about 0.5 for boundary pairs. **Accepted as a limitation**; a survey-wide null is registered (T-084).
3. *Coarse resolution in beta*: x0.5 passes only 11%, so beta is resolved to about 0.04-0.05. **Noted** (5h; the x0.5
   expectation was wrong).
4. *Systematics not injected*: the population rho offset (most survivors below 1) and a bias-correction error well above
   0.007 mas (bias −0.061 mas; rho 1.13 raw) would move the power and the rates. **Accepted as a limitation** (T-084).
5. *lum_flame fixed in truth and analysis*: an L from the uncorrected parallax is high by about 1.37 (conservative); a
   single-star parallax could be off either way (fraction 0.69 at 3 L, 6i); FLAME flags 1010 and a narrow FLAME mass
   interval (1.46-1.59). **Accepted as a limitation.**
6. *Light model*: coeval companions near the terminal-age main sequence are about twice as bright as L = M^4
   (conservative for pairs); bolometric rather than G-band light is conservative for a cool giant; line blending not
   modelled. **Noted** (stated in section 2).
7. *200 mocks*: binomial sigma about 0.017 at 0.94 and 0.035 at 0.49; the equal pair's 1/200 against about 4.6
   expected (Poisson P(<= 1) about 0.06) hints that the rule is conservative but does not measure the rate. **Noted.**
8. *Code*: the Kepler, photocentre and K formulas are correct; the floor enters the mock noise once and the analysis
   once, as for the data; the configurations use independent noise (no common random numbers, so the light scan can be
   non-monotone through noise); the boundary-pair test bound (0.15) is loose. **Noted** (not changed).
9. *Documentation*: README (A), the plan and the log wrote eq. 11.110 with P in the numerator; K scales with a1/P.
   **Fixed** (section 2 and the log; the code was right).
10. *Literature* (from memory, unverified): Shahaf et al. arXiv:2209.00828 and 2309.15143 (triage with the equal inner
    pair as the luminous limit, triples discussed); El-Badry et al. 2209.06833, 2302.07880, 2402.06722; Halbwachs et
    al. 2206.05726; Panuzzo et al. 2404.10486; El-Badry 2403.12146. **Noted** (to verify before citing).
11. *Most important additional test*: an evolution-limited luminous null (every main-sequence member at or below M1,
    isochrone G-band light, triples and white-dwarf inner systems), truths drawn from the posteriors of M2 and the
    giant's luminosity, the continuous statistic compared with the observed one, repeated over all 33 survivors to get
    the expected number of false "dark-consistent" sources against the 1 observed. **Accepted**: T-084.

### 6k. Referee of the survey-wide luminous null (independent subagent, 2026-12-03, T-084)

1. *sigma_sys is assumed and drives the result*: the tentative bias corrections are −0.046 to −0.067 mas (17% of the
   parallax for 5296919570584886016, rho 1.13 raw against 0.97 corrected); 0 to 0.02 mas multiplies luminous_max's
   P(N >= 1) by about 5 and luminous_equal's lambda by 1.6. **Accepted as a limitation**; measure it (T-085).
2. *delta is independent per mock and per source*, while a bias-model error is common-mode (all corrections about
   −0.06 mas) and would cluster false positives. **Accepted**: T-085 (common-mode case).
3. *The rho offset is not modelled* (median rho of the 33 is 0.946, 28 below 1). **Accepted**: T-085.
4. *Effectively a one-source test*: dark p<sub>s</sub> > 0.25 on 4 of 33; 5296919570584886016 gives 0.23 of lambda 0.46; without
   it P(N >= 1) for luminous_equal is 0.21 (0.02 mas) and 0.10 (0). **Noted** (5i).
5. *The count of 1 does not discriminate*: P(N = 1) 0.148 all dark against 0.327 all luminous_equal (sigma_sys 0.02),
   P(N <= 1) 0.18 against 0.94. **Noted** (5i: not evidence either way).
6. *Truth from posteriors centred on selected data*, noised again (posterior predictive), and not conditioned on the
   observed a0: the dark power for the persisting source falls to 0.62-0.69; net direction not established. **Accepted
   as a limitation.**
7. *lum_flame's distance*: if FLAME used the uncorrected parallax, L for 5296919570584886016 is high by about 1.38
   (0.14 dex, above the assumed 0.1 dex), biasing p<sub>s</sub> up. **Accepted**: T-085 (giant luminosity consistent with the
   corrected distance).
8. *Code*: no sign or formula bug; seeds distinct; but the models are unpaired (no common random numbers: luminous_max
   above luminous_equal for 5272116340604356736 and 5616598899870232704 at the 1-2/200 level, noise); the binomial band
   gives zero width at p<sub>s</sub> = 0 (19-28 sources; with 95% upper limits P(N >= 1) 0.36-0.54); lg does not scale with the
   drawn parallax or delta; the truth keeps the unclipped eccentricity draw; a coeval member at M1 would itself be
   evolving, so luminous_max is not strictly the brightest. **Noted**; pairing and the band in T-085.
9. *Expectations*: luminous_equal held; luminous_max's p<sub>s</sub> for 5296919570584886016 failed at both sigma_sys and its
   P(N >= 1) at 0.02 mas, and the "from the rule's construction"
   argument was wrong (2.3% per source, not over 33; sigma_sys outside the rule's model). **Accepted** (5i).
10. *Literature* (from memory, unverified): Lindegren et al. arXiv:2012.01742 (zero-point residuals about 0.015 mas);
    Shahaf et al. 2209.00828; Arenou et al. 2206.05595; El-Badry et al. 2402.06722; Eker et al. 1807.02059 (L about
    M^4.3 for 1-2.4 Msun); evolstage_flame 1080 for 5296919570584886016 may mean core-helium burning. **Noted** (to
    verify before citing).
11. *Most important additional test*: measure the error model on AstroSpectroSB1 giants with a small mass function
    (rho should be 1) by a server-side query with the same bias correction, then rerun T-084 with that offset and
    scatter (common-mode and independent) and a giant luminosity consistent with the corrected distance.
    **Accepted**: T-085.

### 6l. Referee of the measured error model (independent subagent, 2026-12-03, T-085)

1. *s<sub>z</sub> = 0.78 comes from the catalogue correlations*: sigma_rho is a median 1.18 times larger with `corr_vec` than
   with it zeroed, and s<sub>z</sub> is 0.95 with the correlations zeroed (s, delta barely move); the parallax-K correlation
   (median +0.24) drives it. If the order were wrong, s<sub>z</sub> < 1 would be an artefact that makes the rule about 22% more
   decisive. **Accepted as a limitation**: the order was checked against the DR4 data model in T-083 (verbatim), but
   the positive parallax-K correlation is unexplained; s<sub>z</sub> = 1 and zeroed correlations in T-086.
2. *s<sub>z</sub> is measured on rho but applied to all parameters* (it also narrows the parallax-free M2 posterior).
   **Accepted**: T-086.
3. *The common-mode term is not common-mode in practice*: delta_sd_boot (0.0016 mas) is the error of the mean, not a
   zero-point variation with position, magnitude and colour (about 0.01-0.02 mas); P(N >= 1) common (0.32) is about the
   product (0.31). **Accepted**: a separate per-source and position-dependent term in T-086.
4. *s and delta are anti-correlated* (bootstrap −0.81) and constrained near 1/parallax about 1 mas⁻¹; survivors at
   smaller parallax sit on an extrapolation. **Noted** (stated as not modelled; size not quantified).
5. *Reading 1's tolerance uses the point value of s* (its interval reaches −0.0107). **Noted** (5j states it).
6. *delta is most likely a K-noise selection effect*: rho − 1 by K S/N +0.075, +0.046, +0.006 and falling towards the
   f cut (an Eddington-type bias through K in rho's denominator); f < 0.01 gives s = −0.021, delta = +0.023 mas;
   K S/N > 15 (1,186 rows) gives s = −0.0027 [−0.0070, +0.0011], delta = +0.0022 [−0.0024, +0.0066] mas, s<sub>z</sub> = 0.82,
   "adequate". **Accepted** (5j); the matched regime in T-086.
7. *The reference sample is not representative* (small a0 and K, low S/N, selected on rho's denominator). **Accepted**:
   T-086.
8. *The survivors' low rho is not reproduced* (reference +0.017): it points to companion light, as expected for
   M2 > 3 Msun survivors with luminous inner companions. **Accepted** (5j).
9. *5296919570584886016 is robust to this* (inner pair excluded in 99.8-100% of T-082 draws for all four M1).
   **Noted** (5j).
10. *Minor*: M<sub>G</sub> without extinction; the eccentricity cut implicit through NULL arithmetic; seeds could collide in
    principle (not among the 33); mock truth from the unscaled block while the noise is scaled. **Noted.**
11. *Expectations*: the source and the survey reading held; s's size, the failing part, the direction of the correction
    and the sign of the reference rho failed. **Accepted** (5j).
12. *Literature* (from memory, unverified): Lindegren et al. arXiv:2012.01742 and 2012.03380; Zinn 2101.07252; Riess et
    al. 2012.08534; Huang et al. 2101.09691; Maíz Apellániz 2110.01475 (parallax errors underestimated, k about 1.1-1.4,
    spatial floor about 10 µas); Arenou et al. 2206.05595, Babusiaux et al. 2206.05989, Holl et al. 2206.05439,
    Halbwachs et al. 2206.05726 (NSS validation: uncertainties underestimated); Shahaf et al. 2209.00828; Lucy &
    Sweeney 1971, AJ 76, 544. **Noted** (to verify before citing).
13. *Most important additional test*: the error model on reference rows matched to the survivors' K and a0 S/N, with
    and without the correlations, then readings 2 and 3 with s_z = 1 and the matched (s, delta), plus a separate
    per-source zero-point scatter of about 0.01-0.02 mas. **Accepted**: T-086.

### 6m. Referee of the matched error model (independent subagent, 2026-12-03, T-086)

1. *The matched delta is very likely a selection effect, and readings 2 and 3 rest on it*: the matched rows are
   matched in S/N, not in parallax (median 1.47 mas; the source at 0.414 mas is beyond their 1/parallax range, where
   the model predicts rho − 1 = +0.033 ± 0.010); rows at 0.3-0.6 mas with K S/N >= 18.6 give −0.0002 ± 0.0069 (151),
   +0.003 ± 0.009 with a0 S/N >= 20 (63), and +0.035 ± 0.019 only with the a0 S/N >= 40.7 cut (23); proposed
   mechanism: the f cut is a cut on K, so an a0 S/N cut at fixed parallax keeps rows with a0 high relative to K.
   **Accepted** (5k); the direct measurement and a selection mock in T-087.
2. *s and delta are degenerate* (bootstrap −0.88; s alone +0.0007, delta alone +0.0048 mas; delta lowers chi² by 7.2;
   G and 1/parallax correlate at 0.76); delta persists in subsets (0.016-0.029), as a built-in selection would.
   **Accepted** (5k).
3. *Why the source flips*: only (iii), only for 0.7 x FLAME; fractions 0.998 (T-082), 0.931 shift only, 0.869 delta
   only, 0.999 s only, 0.991 bootstrap variance only, 0.940 sigma_ps alone, 0.914 ps0, 0.822 primary; the flip occurs at
   delta about 0.012-0.013 mas with s = −0.010 and about 0.007 mas with s = 0; it hinges on the functional form (the s-only fit, the delta-only fit of +0.0048 mas and the direct window keep it). **Accepted** (5k: not robust; (iii) near its edge for that M1).
4. *Literature runs the other way*: DR3's correction is reported to over-correct bright stars (true − corrected < 0),
   opposite to delta > 0. **Noted** (unverified; DR4's bias documentation not checked).
5. *Code*: only delta's bootstrap spread is propagated, s fixed and the s-delta covariance ignored (rho spread 0.0138
   against 0.010 with it; pushes towards failing (iii), small next to the shift); reading 1's s passes by 3e-6 under the
   tolerance; `n_observed` reports T-082's 1 while reading 2 gives 0; matching on a0 S/N does not control parallax
   (design flaw). **Accepted** (5k states the tolerance edge and both counts; the design in T-087).
6. *Expectations*: s<sub>z</sub> without correlations and the survey reading held; reading 1, the source and the dark count
   failed; the stated risk was the added variance, but the shift alone also breaks (iii). **Accepted** (5k).
7. *Reading 3 is nearly moot*: the same model observes 0; under the dark null 0 is about a 9% outcome. **Noted** (5k).
8. *Literature* (from memory, unverified): Lindegren et al. arXiv:2012.01742; Riess et al. 2012.08534; Zinn 2101.07252;
   Huang et al. 2101.09691; Maíz Apellániz 2110.01475; Groenewegen 2106.08128; Arenou et al. 2206.05595; Halbwachs et
   al. 2206.05726. **Noted** (to verify before citing).
9. *Most important additional test*: measure the offset directly in each survivor's parallax window (K S/N matched,
   no a0 S/N cut, or the cut interaction modelled by injection), with a mock of the reference selection (f / sin³ i <
   0.02 plus the a0 S/N cut) to confirm the +delta / parallax signature, pre-registered before any rerun.
   **Accepted**: T-087.

### 6n. Referee of the parallax-window offset and selection mock (independent subagent, 2026-12-03, T-087)

1. *The (iii) margins are not stored*: only pass or fail per variant; the referee's values for 0.7 x FLAME are 0.998 at
   o and 0.993 at o + SE. **Accepted**: T-088.
2. *Code*: `window_offset` checks min_n before clipping (harmless: all windows >= 49 rows, at most one clipped); the
   Birge ratio is 0.78-0.92 in every window, so the SE is never inflated; seeds 1-5 give 0.9953-0.9973 for the
   0.7 x FLAME fraction (margin about 0.02); the selection-mock test only checks the truth a0; the readings are
   evaluated as written. **Noted.**
3. *The window offset is fair for this source, if anything conservative*: K S/N 19.4, sigma_rho about 0.10 against the
   window's 22.8 and 0.092; the window offset depends on the K S/N choice (weighted −0.003 to +0.018, unweighted +0.009
   to +0.044 for 18.6-22 down to 12-18.6), a reference-sample artefact of the f cut on a noisy K that a mock reproduces
   and that the survivor does not share. **Accepted** (5l).
4. *The survivor's own a0 selection* (M2 3.13 near the 3 Msun threshold) biases rho by about +0.3% (rough estimate, not
   run), well below the +1.7% at which it would fail. **Noted.**
5. *T-086's matched delta*: near the 95th percentile of the mock (1 of 20 above it), so a small selection bias plus a
   2-sigma fluctuation; re-selecting at f < 0.01 (truths can scatter in) disfavours the f x a0 mechanism (mock −0.0010
   and −0.0035 mas against data +0.024 and +0.0125); understated errors or the s-delta degeneracy may explain the rest.
   **Accepted** (5l).
6. *The window cannot test what decides (iii)*: parallax-driven rho scatter (uncorrelated with M2); the window's chi² /
   dof barely changes with a 0-0.01 mas per-source term. **Accepted** (5l).
7. *Expectations*: the mock with the a0 cut reproducing failed; the others held. **Accepted** (5l).
8. *Robustness of 5296919570584886016*: dark-consistent under T-082 to T-085 and T-087, not under T-086's extrapolated
   model; (iii) for 0.7 x FLAME fails at o = +0.017, delta = +0.0073 mas, sigma_ps = 0.0095 mas or L x 1.14 (x 1.56 if
   lum_flame used the uncorrected parallax); noise x 1.3 still gives 0.9875; the 5g / 6i luminosity figure cannot apply
   to this M1. **Accepted** (5l; the 5g / 6i figure is corrected there).
9. *Literature* (from memory, unverified): Lindegren et al. arXiv:2012.01742, 2012.03380; Vasiliev & Baumgardt
   2102.09568; Maíz Apellániz 2110.01475; Halbwachs et al. 2206.05726; Arenou et al. 2206.05595; Shahaf et al.
   2209.00828; El-Badry et al. 2209.06833; Gaia Collaboration (BH3) 2404.10486. **Noted** (to verify before citing).
10. *Next step*: further Gaia calibration is unlikely to change the conclusion; decisive are multi-epoch high-resolution
    spectra (outside this project); within reach, a single-row ultraviolet (GALEX or Swift) or spectral-energy check
    for a triple of about 1.1 Msun stars next to the K giant, and storing the margins and flip thresholds.
    **Accepted**: T-088 (spectra outside the project).

### 6o. Referee of the margins and catalogue record (independent subagent, 2026-12-03, T-088)

1. *All four thresholds come from the 0.7 x FLAME M1* (per M1: FLAME none / 0.047 mas / 0.034 mas / x 2.0; FLAME-spec
   only x 2.86; 1.3 x FLAME none), which is not stated in the stored thresholds. **Accepted** (5m names the binding M1
   and gives the referee's per-M1 values).
2. *"Parallax errors (with floor)" is the wrong yardstick for a mean shift*: the statistical error is already in the
   Monte Carlo; the shift is a zero-point systematic, 12% of the −0.061 mas bias correction. **Accepted** (5m).
3. *The parallax-shift threshold holds the luminosity fixed*: rescaling it with the distance gives 0.0103 mas
   (0.0097-0.0103 over seeds 42-46). **Accepted** (5m).
4. *Monte Carlo noise*: over 20 seeds the thresholds move by at most about 10% (10-12% from the ranges given) (rho offset 0.0156-0.0194, shift
   0.0069-0.0084, scatter 0.0097-0.0109, luminosity 1.1375-1.1625); seed 42's base fraction 0.998 is about 1.5 sigma
   above the 40,000-draw average 0.9962 ± 0.0004; each threshold is biased high by up to one resolution step.
   **Noted** (5m).
5. *Minor*: the DR3 position query is recorded with release "Gaia DR4" in provenance; "not evaluable" was not a
   registered SIMBAD outcome; the rho-offset value is measured from 0 (2.19 standard errors from T-087's o); b is
   −10.9 degrees, not about −9. **Noted** (5m; the provenance label is left as run).
6. *Readings and expectations*: reading 1 evaluated as written; readings 2 and 3 "not evaluable"; no repository study
   had completed a CDS query before, so an endpoint problem is not excluded; the thresholds expectation held; the
   catalogue expectations untestable; the triple question unaddressed. **Accepted** (5m).
7. *Stop this line*: T-078 to T-088 converge; further Gaia calibration cannot reach the levels that matter (about
   7 µas of zero-point, about 0.05 dex of luminosity); at most one lookup of DR4 quality and line-broadening columns
   (RUWE, ipd_frac_multi_peak, vbroad, ...; DR4 names unverified). **Accepted**: the line stops; the quality-column
   lookup is not registered (it cannot decide the triple question either).
8. *Catalogue record*: failed queries are not cached, so a later run would re-query CDS and could change `summary.json`;
   one retry (endpoint probe on a known object, then the record, then freeze) is recommended, not gating closure.
   **Accepted**: T-089.
9. *Literature* (unverified unless noted): Lindegren et al. arXiv:2012.01742 (confident); Creevey et al. 2206.05864
   (FLAME; which parallax its luminosity used); Panuzzo et al. 2404.10486; Shahaf et al. 2209.00828; El-Badry
   2403.12146. **Noted** (to verify before citing).

### 6p. Referee of the catalogue-record retry (independent subagent, 2026-12-04, T-089)

1. *The record says more than "no inference" suggests*: a reddened K giant alone predicts NUV ≈ 19.1–19.7 (± about
   1 mag), a main-sequence inner pair of 2 × 1.5–1.7 Msun would be 1–2.4 mag brighter than the observed 19.22, a pair
   of 2 × 1.1 Msun within the uncertainty (the referee's estimates from memory, unverified). **Noted** in 5n (labelled
   unverified, no inference drawn); the quantitative comparison is registered as T-094; the registered scope sentence stands.
2. *Blending not checked*: the GALEX PSF is about 5 arcsec; no Gaia neighbour cone, and the GALEX artefact flags,
   field radius and exposure times were not stored. **Accepted**: part of T-094 (the frozen record is not changed).
3. *Epoch*: proper motion about 7.4 mas/yr gives at most about 0.09 arcsec; the haversine separation is right.
   **Noted** (5n).
4. *A code change in the run commit* (the SIMBAD header check). **Rejected**: the run commit contains only result
   files; the header change is the gate commit before it, and the run was the only one that queried the mirrors
   for this source (provenance times; the earlier endpoint probe queried M 31).
5. *Parser edge case*: a header without a dashes line returns no rows, read as "no GALEX row". **Noted** (the column
   and `#Name` checks make it unlikely; not the case here).
6. *SIMBAD*: SB* most likely from Gaia DR3's own NSS solution; the bibcodes are catalogue entries (RAVE DR6 among
   them; read by the referee on the SIMBAD page, not stored by the run). **Accepted** (5n, labelled unverified).
7. *Readings applied as registered*; the plan was committed before the queries. **Noted**.
8. *Literature* (unverified): El-Badry et al. 2209.06833; Tanikawa et al. 2209.05632; Gaia Collaboration, Arenou et al.
   2206.05595; Shahaf et al. 2209.00828; Bianchi et al. 1704.05903 (GUVcat). **Noted** (to verify before citing).
9. *Most important check*: the star's RAVE DR6 parameters and epoch RVs, a predicted photospheric NUV against giant
   plus inner pair with E(B−V) from a 3D dust map, and one GALEX query with flags, exposure times and a Gaia neighbour
   cone. **Accepted**: T-094.

### 6q. Referee of the NUV test (independent subagent, 2026-12-04, T-094)

We verified items 1, 2, 4 and 5 against the code and the frozen record.

1. *Coverage counts GALEX survey gaps as non-detections* (`nuv.py` lines 290-294; the rule in section 2): GUVcat keeps
   only r.fov < 0.5 deg, so a star in a gap between tiles can have 5 or more GUVcat rows within 3 arcmin and no data.
   Verified: of 129 covered stars with BP − RP < 1.0 and G < 15 (expected NUV well above the AIS depth), 18 (14%) are
   unmatched. Most "template percentile is a non-detection" verdicts in (b) (5 of 8 cells) and probably 2-3 of the 17
   giant non-detections in (a) are coverage artefacts. **Accepted**: a corrected coverage is part of T-096; the frozen
   readings are unchanged.
2. *The (b) summary*: the window flame_x0.7 cell is evaluable and "not excluded", but the summary is "not evaluable"
   because any non-evaluable window cell overrides (`nuv.py` lines 571-574). The registered text ("not evaluable
   (window variant not evaluable)") is ambiguous between "any" and "all" window cells; the gated code reads "any".
   **Accepted**: the registered summary stands as computed; post hoc we report that the only evaluable window cell
   reads "not excluded" (5o); T-096 states the summary rule explicitly.
3. *The "source" extinction variant* chooses templates by observed colour centred on (BP − RP)_0 + E_source, so at
   window-level extinction it picks intrinsically cooler templates, not hotter and more reddened ones; this biases the
   prediction fainter (toward "not excluded"). **Accepted** as a design limitation; part of T-096.
4. *Mamajek's mass interpolation is non-monotonic* (verified: Msun 1.75 at 7400 K, 1.77 at 7760 K, 1.81 at 7590 K;
   1.86 at 8600 K, 1.88 at 8100 K), producing jumps ((BP − RP)_0 0.305 at m = 1.813 against 0.135 at m = 1.853), which
   is why the flame_x1.3 cells have few templates. **Accepted**: fixed in T-096.
5. *(b)'s threshold stacks conservative choices*: DM<sub>far</sub> ignores the −0.061 mas DR4 parallax-bias correction and
   subtracts 2σ (+0.46 mag, about 0.35 of it from ignoring the bias), M<sub>G,faint</sub> (+0.22), the 97.7th percentile (+0.21).
   Centrally the 1.46 Msun pair would be at NUV 18.46, 0.76 mag brighter than observed: excluded centrally. "Not
   excluded" rests mainly on whether the tentative DR4 parallax bias is real. The margin is thin: with the bias correction applied (DM<sub>far</sub> from ϖ<sub>s</sub> − 2σ_ϖ, 12.01 instead of 12.38) the faint-side pair NUV becomes 18.99 against the threshold 19.035, excluded by only about 0.05 mag (post hoc, our arithmetic from the stored numbers). **Accepted**, reported post hoc (5o).
6. *Minor*: template M<sub>G</sub> from raw DR3 parallaxes (zero-point about −0.02 mas, about 0.1 mag); no AB/Vega issue (the
   comparison is empirical NUV − G); the shared-match logic is correct. **Noted**.
7. *Systematics*: (a)'s excess is large in size (the source at least 1.3 mag bluer than the giant locus; the 3
   detections at the survey limit, Eddington-biased bright) but weak in probability (rank 1 of 21, about 0.048; p<sub>det</sub>
   from 3 detections). Artifact flags are common in this field (96 of 234 covered matches have Nafl ≠ 0: 30 with Nafl = 1, 51 with Nafl = 17, 15 with other values) and flagged
   stars' NUV − G look like clean ones, though flagged comparison stars are dropped while the source is kept (an asymmetry); the source lies
   near the r.fov edge (0.46 deg). Metallicity: the source's [M/H] is −0.17 / −0.47 and more metal-poor giants are
   brighter in NUV; the comparison giants' [M/H] are not stored. The source's higher A<sub>G</sub> (0.445 against the window's
   0.28) works against the excess. The excess has the size of the hypothesised pair: subtracting a giant at NUV ≳ 21
   leaves about 19.3-19.5, near the faint-side pair prediction 19.35; competing explanations: chromospheric Mg II
   emission, metallicity. **Accepted** (5o).
8. *Honest summary* (referee, post hoc): an NUV excess of at least 1.3 mag over the giant locus, comparable to the
   faint-side prediction for the lightest key pair (2 × 1.46 Msun; the central prediction and heavier keys would over-produce); the inner-pair alternative is not excluded (centrally it would be, conservatively it is not);
   no black-hole claim either way; the earlier "dark-consistent by the rule" reading stands as it was. **Accepted** (5o).
9. *Literature*: Bianchi, Shiao & Thilker 2017, arXiv:1704.05903 (already verified in section 2); unverified: Anguiano
   et al. 2022 (identifier not checked), El-Badry et al. 2023 (Gaia BH1), arXiv:2209.06833, the GALEX GR6/7 artifact-flag
   documentation, and the RS CVn chromospheric Mg II literature. **Noted** (to verify before citing).
10. *Most important test*: one tightly scoped re-derivation, then stop: coverage from the GUVcat r.fov of neighbouring
    rows (with the known-answer check that the bright F-star non-detections vanish), a monotonic Mamajek mass sequence,
    an explicit (b) summary rule, the central prediction alongside the conservative one with its dependence on the DR4
    parallax bias stated; plus an independent discriminator: the source's Gaia DR3 `activityindex_espcs` (Ca II
    infrared-triplet chromospheric index, one row) and/or its XP spectrum near 330-400 nm. **Accepted**: by the user's
    authorisation of 2026-11-29, decided on the user's behalf following their decision habits: the referee's most
    important test is registered as T-096 (one tightly scoped re-derivation plus the activity-index discriminator,
    after which this line stops).

### 6r. Referee of the NUV re-derivation (independent subagent, 2026-12-04, T-096)

The referee saw the T-096 plan, `nuv2.py`, `nuv.py`, the `t096_record` path of `run.py`, the tests and the frozen
records (and read the cached GALEX reply locally; no queries), not sections 5-7 or log.md. It found no code bug that
changes a reading and judged the rules applied as registered (the failure was not rescued). We verified items 1, 3
and 4 against the record and the cached reply.

1. *Why the known-answer check failed.* Not tile gaps (both stars inside a field, same-tile detections 33-57 arcsec
   away), not matching (separations stable with radius, no shared match), but suppression near bright NUV sources at
   the rim: one NUV 11.70 row 57 arcsec from the first star, which sits in an empty hole about 57 arcsec in radius
   (about 7.6 rows expected), one NUV 11.96 row 83 arcsec from the second; in T-094's box 3 of 7 unmatched against 1
   of 118 matched lie within 90 arcsec of an NUV < 13 row (one-sided Fisher p about 4 × 10⁻⁴; the cut and radius are
   the referee's post-hoc choices). **Accepted** as a post-hoc explanation (5p); the registered reading is unchanged.
2. *Asymmetric flag rule (inherited from T-094):* clean detections need Nafl = 0 while non-detections are kept, and
   near the rim nearly every detection carries the edge flag, so the rule pushes template quantiles toward
   "non-detection" and (a) toward "excess". It did not change a reading here (`p_with_flagged_detections` = 0).
   **Accepted limitation** of T-094's rule; 5p.
3. *The check is strict:* P(fail) 0.11 / 0.22 / 0.43 at per-star loss 2% / 3% / 5%; it tests "loss below about 3%".
   **Accepted**; 5p.
4. *The source's own row:* Nafl = 1 at r.fov 0.46, 28 of 31 rows within 3 arcmin edge-flagged; the NUV excess rests on
   one flagged rim detection. **Accepted**; 5p and section 7.
5. *Honesty:* the box was chosen after seeing T-094's rows (disclosed) and still failed; the per-key cells must not be
   quoted as results; a bright-neighbour exclusion would make the check pass but would move the goalposts. **Agreed**;
   not adopted.
6. Minor: `query_galex` retries once on any `#INFO ... Error=` line (harmless here). **Noted.**
7. Literature (all unverified by the referee): Bianchi et al. 2017 (arXiv:1704.05903, GUVcat_AIS: r.fov cuts 0.50 and
   0.55 deg, the rim discouraged); Morrissey et al. 2007 (ApJS 173, 682: NUV edge flag, reflections near bright
   sources); Bianchi et al. 2014 (Adv. Space Res. 53, 900); Lanzafame et al. 2023 (arXiv:2206.05766, ESP-CS: log g
   3.0-5.0, consistent with the null). **Noted** (to verify before citing).
8. *Most important test:* a rim-matched, flag-symmetric version of (a), or a check whether the source's NUV flux is an
   edge reflection (another ultraviolet image). The referee recommends **stopping the line as registered**, since the
   first would be new post-hoc analysis of the same data. **Accepted: the line stops**, no follow-up registered (by the
   user's authorisation of 2026-11-29, decided on the user's behalf following their decision habits: the plan and the
   referee both say stop); new ultraviolet data are listed in section 7 as an open question, not scheduled.

## 7. Open questions

- *Done 2026-12-03 (5b):* DR4 release day (2026-12-02): confirm schema via TAP_SCHEMA, run the screen and the vetoes, and
  use DR4 epoch astrometry/RVs to test the 51 surviving (giant / low-significance) candidates.
- Add AMRF triage (Shahaf et al.) to separate triples and luminous companions; validate on controls.
- Propagate parallax uncertainty into f_M for the screen (Eddington bias at parallax S/N 5-20).
- A validated period-alias veto (Gaia scanning-law harmonics) for short-period solutions.
- BH2: compare with its published DR3-only solution (arXiv:2302.07880) as a tight test like R1b.

- *2026-12-03 (DR4 run; done in 5c except the known-issue lists):* the 2 x 2 decomposition of the survivors' M2 ({DR3, DR4 orbit} x
  {DR3, DR4 M1}) with a parallax-bias arm and an external M1 arm; per-survivor DR4 M1, parallax
  and f_M in `survivors_dr4.json`; VIMO and AstroSpectroSB2 out of the screen types; RV veto aware
  of the G_RVS coverage; DR4 known-issue lists (T-078). Covariances over Campbell elements so that
  R1-R3 can be evaluated (T-077).

- *2026-12-03 (T-078 referee):* an independent M1 for the 9 `persists` (FLAME lower bound and flags,
  HR-diagram masses, spectroscopic or asteroseismic masses), and the DR3 -> DR4 NSS parallax
  difference on a non-selected reference sample matched in G and P (T-079). *Done 2026-12-03 (5f): the M1 part done with FLAME bounds/flags and FLAME-spec (other mass routes not attempted); the reference-sample part dropped in favour of the bias correction of T-081; follow-up T-082.*

- *2026-12-03 (T-077 referee):* rerun the post-hoc R1-R3 and the T-078 parallax readouts with DR4's
  `tentative_parallax_bias` and a parallax floor, and compare with the original papers and the DR4 dormant-black-hole
  paper (arXiv:2612.04279, verified first) (T-081). *Done 2026-12-03 (5e): all three within 2 sigma.*

- *2026-12-03 (T-079 referee):* a Monte Carlo over the full DR4 covariance of rho (with the luminous-light bound
  1 − rho) and of the parallax-free M2 from K1, P, e and i for the AstroSpectroSB1 survivors and BH3 (known answer:
  rho about 1 and about 32-33 Msun); a persist would count as dark-consistent only if rho is consistent with 1 at 2
  sigma, M2 > M1 over {FLAME, FLAME-spec, ±30%}, and the luminous-light limit excludes a main-sequence companion or an
  inner pair of mass M2 (T-082). *Done 2026-12-03 (5g): one source passes the rule; calibration in T-083.*

- *2026-12-03 (T-082 referee):* calibrate condition (iii) by injecting giant + main-sequence pair, giant + triple and
  giant + neutron star + main-sequence photocentre signals into the DR4 covariance of the AstroSpectroSB1 survivors and
  measuring how often each is called dark-consistent; check the DR4 AstroSpectroSB1 parameterisation and correlation
  order around K (the anomalous corr(i, K) and corr(parallax, K)); check the DR4 known-issue lists for the survivors
  (T-083). A high-resolution spectrum of 5296919570584886016 would be decisive but is outside this project. *Done
  2026-12-03 (5h): the rule has power for a dark companion but does not separate it from an inner triple; the column
  order around K is right (the sign of corr(parallax, K) unexplained); the known-issue lists do not apply.*

- *2026-12-03 (T-083 referee):* an evolution-limited luminous null (main-sequence members at or below M1, isochrone
  G-band light, triples and white-dwarf inner systems), truths from the posteriors, systematics (rho offset,
  bias-correction error) injected, over all 33 AstroSpectroSB1 survivors: the expected number of false
  "dark-consistent" sources against the 1 observed (T-084). *Done 2026-12-03 (5i): the rule cannot exclude a coeval
  equal-split luminous companion across the survivors; the count of 1 discriminates neither way.*

- *2026-12-03 (T-084 referee):* measure the rule's error model (rho offset and scatter beyond the formal errors,
  including a common-mode parallax-bias error) on DR4 AstroSpectroSB1 giants with a small mass function by a
  server-side query, then rerun the survey null with that error model, paired models (common random numbers), upper
  limits for p<sub>s</sub> = 0 and a giant luminosity consistent with the corrected distance (T-085). *Done 2026-12-03 (5j): the
  model is "not adequate" on delta, most likely a selection effect of the reference sample; 5296919570584886016 stays
  dark-consistent; the survey still "cannot exclude".*

- *2026-12-03 (T-085 referee):* the error model on reference rows matched to the survivors' K and a0 S/N, with and
  without the catalogue correlations, rho-only scaling instead of all parameters, a separate per-source
  (position-dependent) zero-point scatter, and readings 2 and 3 rerun with it and with s<sub>z</sub> = 1 (T-086). *Done
  2026-12-03 (5k): 5296919570584886016 does not stay dark-consistent under the matched model, but the change is not
  robust (a delta extrapolated beyond the matched parallaxes, probably a selection effect).*

- *2026-12-03 (T-086 referee):* measure the rule's offset directly in each survivor's parallax window (K S/N matched,
  no a0 S/N cut), with a mock of the reference selection (f / sin³ i < 0.02 plus an a0 S/N cut) to test whether the
  cut alone produces a +delta / parallax signature; pre-register, then rerun reading 2 (T-087). *Done 2026-12-03
  (5l): the source stays dark-consistent with its window offset; the selection reproduces only part of T-086's delta;
  the Gaia-calibration line is closed (it cannot settle the source).*

- *2026-12-03 (T-087 referee):* store the condition (iii) margins and the flip thresholds (o, delta, sigma_ps, L) for
  5296919570584886016; check its ultraviolet (GALEX, Swift) and spectral energy distribution in public photometry by a
  single-row query for an inner triple of about 1.1 Msun stars (T-088). Multi-epoch high-resolution spectra would be
  decisive but are outside this project. *Done 2026-12-03 (5m): margins stored (all set by the 0.7 x FLAME M1); the
  catalogue record was not evaluable (CDS unavailable); the post-hoc line on this source stops.*

- *2026-12-03 (T-088 referee):* retry the public-catalogue record once (endpoint probe on a known object, then GALEX and
  SIMBAD), then freeze the queries so that later runs cannot change `summary.json` (T-089). *Done 2026-12-04 (5n):
  GALEX NUV 19.22 at 0.24 arcsec, SIMBAD SB* without a spectral type; frozen in `catalogue_record.json`.*

- *2026-12-04 (T-089 referee):* pre-register whether the NUV detection can check the inner-pair alternative: the
  star's spectroscopic parameters and epoch RVs (RAVE DR6, if listed), its predicted photospheric NUV with E(B−V) from a 3D dust map against
  giant plus a main-sequence inner pair over the M2 range, and one GALEX query with flags, exposure times and a Gaia
  neighbour cone (T-094). *Done 2026-12-04 (5o; empirical field locus instead of a dust map and model colours, RAVE not
  queried): (a) an NUV excess over the single-giant locus, (b) "not evaluable" with the one evaluable window cell "not
  excluded" (centrally excluded), (c) no Gaia neighbour within 6 arcsec, (d) the GALEX row flagged; frozen in
  `nuv_record.json`.*

- *2026-12-04 (T-094 referee):* one tightly scoped re-derivation of the NUV test, then stop: coverage from the GUVcat
  r.fov of neighbouring rows (known-answer check: the bright F-star non-detections vanish), a monotonic Mamajek mass
  sequence, an explicit (b) summary rule, central and conservative predictions side by side with their dependence on
  the DR4 parallax bias, plus the source's Gaia DR3 `activityindex_espcs` and/or its XP spectrum as a discriminator against
  chromospheric activity (T-096; a new post-hoc pre-registration). *Done 2026-12-04 (5p): the known-answer check
  failed (2 of 29), so every reading is "not evaluable (coverage)"; no ESP-CS index for the source; post hoc, the
  failure is incompleteness near bright rim sources, and the NUV excess rests on one flagged rim detection. The line
  stops; only new ultraviolet data (a UVOT image or a spectrum) could take it further (not scheduled).*

## 8. Exploring via chat

How a coding agent answers "what if" questions about this study without touching `results/`
(rules: AGENTS.md section 2). Added 2026-11-14 (T-010, after implementation).

| Knob (`PARAMS`) | Meaning | Safe range | Cache only, or new data (size)? |
|---|---|---|---|
| `release` | Gaia data release (`dr3`, `dr4` once published) | `dr3`, `dr4` | `dr4`: new queries (run-book `gaia-dr4-release-day`, count first) |
| `fm_min` | server-side cut on the astrometric mass function [Msun] | 0.1-1.0 | new screen and vetting queries; 0.1 gives 22,512 rows (~3 MB, log.md), count first |
| `plx_snr_min` | parallax S/N cut | 3-20 | new screen and vetting queries; count first |
| `m2_bh_min` | M2 above which a screen row is a candidate [Msun] | 2-10 | new vetting query (the candidate id list changes), small |
| `rv_ratio_min` | RV veto threshold (observed / predicted RV range) | 0.2-1.0 | cache only |
| `unvalidated_types` | solution types vetoed as not validated | any subset of `screen.ASTROMETRIC_TYPES[release]` (DR3: Orbital, AstroSpectroSB1, OrbitalTargetedSearch(Validated), OrbitalAlternative(Validated)) | cache only |
| `post_hoc` | knobs of the post-hoc DR4 decomposition (T-078; readouts only): `plx_shift_mas`, `giant_m1`, `rv_grvs_max`, `exclude_types` | shift 0-0.05 mas; giant M1 0.8-2 Msun; G_RVS 10-14; any subset of the DR4 types | cache only, except `exclude_types` (one server-side count) |

- Rerun with an override: `python -m astrolab explore 001 --tag <topic> --set KEY=VALUE`
  (outputs in `explore/<date>-<topic>/`, not committed; seconds from cache). A list is passed as JSON,
  e.g. in bash `--set 'unvalidated_types=["OrbitalAlternative"]'`.
- Analyses `run.py` does not cover: a script `explore/<name>.py` with `def main(ctx)`, run with
  `python -m astrolab explore 001 --tag <topic> --script explore/<name>.py`.
- Results files and keys (every run writes all of them; files that do not apply to a release hold a
  short placeholder): `summary.json` (`R1_BH1`, `R2_BH2`, `S1_*`, `S2_*`, `S3_*`, `post_hoc`; on DR4 also
  `dr4`, `screen_descriptive`), `reproduction.json` and `targets.json` (the three black holes),
  `bh_candidates.json` (M2 > 3 Msun rows with labels and vetoes), `screen_points.json`, `ns_recall.json`,
  `vetting_controls.json`, `reference_ids.json` and `dr4_screen_query.json` (DR3 run),
  `survivors_dr4.json`, `new_candidates_dr4.json`, `new_candidate_ids_dr4_a/_b.json` (DR4 run),
  `release.json`.
- Example questions:
  - "How many candidates survive if the RV veto is stricter?" -> `--set rv_ratio_min=0.8` (cache only).
  - "Does a tighter pre-selection still recover the NS candidates?" -> `--set fm_min=0.5` (count first).
  - "Which DR3 candidates would a 5 Msun threshold leave?" -> `--set m2_bh_min=5.0` (small new query).
- Findings that change what we know go into `log.md` and the wiki article
  ([Study-001-gaia-dormant-black-holes](https://github.com/sudoghut/astrolab/wiki/Study-001-gaia-dormant-black-holes))
  on a branch.

*Script (2026-12-03, T-002):* `python -m astrolab explore 001 --tag dr4-mass-below --script
explore/dr4_mass_below.py` compares the 51 DR3 survivors' DR3 reference rows with their primary
DR4 solutions (M1, parallax, a0, P, f_M, M2 with either M1); one small DR4 query (~54 rows).
