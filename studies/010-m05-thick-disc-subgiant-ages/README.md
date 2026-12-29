# M5 Milky Way thick disc: early formation from subgiant ages

> 中文：[README.zh.md](README.zh.md) · Web page online: [https://sudoghut.github.io/astrolab/studies/010-m05-thick-disc-subgiant-ages/web/](https://sudoghut.github.io/astrolab/studies/010-m05-thick-disc-subgiant-ages/web/)

> Write sections 1–4 BEFORE writing run.py (pre-registration). Edit them later only
> with a dated note explaining the change.

**Frozen 2026-11-15** after dual-gate review (gate 1: 3 rounds; Codex: 9 rounds; history in
`design/019-plan_*` section 6). Only a 5-row format trial of the catalogue had been seen.

## 1. Question

Paper: Xiang & Rix 2022, Nature 603, 599, arXiv:2203.12110 ("XR22"). Wiki article (the source of
this pre-registration, part 3):
[Study-010-thick-disc-early-formation](https://github.com/sudoghut/astrolab/wiki/Study-010-thick-disc-early-formation).
Plan: `design/019-plan_*` (section 4 is the design; quotes and numbers verified against the arXiv v1
PDF, including the Extended Data figures).

XR22 derive ages for 247,104 LAMOST/Gaia subgiants (α-enhanced Yonsei-Yale isochrones) and claim:
the age–[Fe/H] plane "splits into two almost disjoint parts, separated at 8 Gyr"; the old (thick)
disc "started 13 Gyr ago, only 0.8 Gyr after the Big Bang" (Extended Data Fig. 1: Gaussian mean
13.03 Gyr, width 1.81 Gyr, for early-phase stars with J<sub>φ</sub> > 500 kpc km/s and −1.05 < [Fe/H] < −0.95);
the old-disc sequence follows τ̄ = τ̄0 + a[Fe/H] with τ̄0 = 9.38 Gyr, a = −3.8 Gyr/dex and intrinsic
scatter of 0.82 ± 0.01 Gyr (main text: "less than 0.82±0.01 Gyr"), called an upper limit, so that enrichment from [Fe/H] ≈ −1 to +0.5 took
5–6 Gyr; most old-disc stars formed about 11 Gyr ago, at the time of the GSE merger.

1. **R1.** Without a chemical split, does the age distribution at fixed [Fe/H] show two almost
   disjoint parts, with the young part ending near 8 Gyr?
2. **R2.** Does the catalogue reproduce the 13 Gyr Gaussian mean of Extended Data Fig. 1, and how
   does it depend on selection, the error cut and the age scale?
3. **R3/R4.** Does XR22's linear-plus-scatter model reproduce τ̄0, a, the 5–6 Gyr span and the 0.82 Gyr
   scatter on the α-selected sample (σ<sub>sel</sub>), and is the intrinsic scatter of the old sequence below
   0.82 Gyr when the α cut is replaced by a background component?
4. **R7 (descriptive).** What total (deconvolved) age spread does the high-α disc have, compared with
   the asteroseismic "95% of the population was born within ∼1.5 Gyr" (Miglio et al. 2021)?
5. **R5, R6 (descriptive).** Plots of the halo–disc offset at [Fe/H] ≈ −1; age percentiles of
   low-J_φ ("splashed") old-disc stars.

## 2. Hypotheses and decision criteria

R1, R2 and R3/R4 carry verdicts; R7, R5, R6 and the age-scale envelope do not. All rules below are
fixed before the full catalogue is fetched (only a 5-row format trial has been seen). Where a
threshold is computed from the data (R1's null quantile), the procedure, not the number, is fixed in
advance.

### 2.0 Definitions shared by all parts

- **Catalogue columns:** Id, Age, e<sub>Age</sub> (Gyr), [Fe/H], e_[Fe/H], [alpha/Fe], e_[alpha/Fe] (may be
  blank), JPHI (kpc km/s), MKcomb.
- **S15:** e<sub>Age</sub>/Age < 0.15. **Full:** all rows with finite Age and e_Age > 0. Full is not
  selection-free: XR22's catalogue cuts (M<sub>K</sub>, Teff, the 20 Gyr isochrone boundary) are themselves
  age-dependent.
- **Early / late (XR22 eq. 1):** late if JPHI > 1500 and [α/Fe] < 0.16 ([Fe/H] < −0.5) or
  [α/Fe] < −0.16[Fe/H] + 0.08 ([Fe/H] ≥ −0.5); early otherwise. Rows with blank [α/Fe] are counted
  and excluded from every selection that uses [α/Fe]. "Above the α line" means [α/Fe] at or above
  the eq. 1 boundary.
- **Checks:** run.py asserts that the row count is 247,104, that Id is unique and that the median
  JPHI of the full catalogue lies in 1500–2100 (prograde positive). It reports the Full-sample
  correlation of e<sub>Age</sub>/Age with Age (diagnostic for the error mechanism, see M0).
- **M0 (observation model).** Latent ages τ are piecewise constant on cells of 0.05 Gyr over [0, 20]
  Gyr (the YY grid edge). For star i, g<sub>i</sub>(A | τ) is a Gaussian in A with mean τ and width e<sub>Age,i</sub>,
  truncated to [0, 20] and renormalised for each τ; the kernel of each latent cell is integrated over
  the cell (differences of Gaussian CDFs), so narrow kernels of young stars are not under-sampled.
  On S15 the likelihood of star i is L<sub>i</sub> = ∫ p(τ|θ) g<sub>i</sub>(Age_i|τ) dτ / ∫ p(τ|θ) P<sub>i</sub>(τ) dτ, with
  P<sub>i</sub>(τ) = ∫ g<sub>i</sub>(A|τ) dA from A = e<sub>Age,i</sub>/0.15 to 20 (the probability that a star of true age τ
  passes the 15% cut, given its e<sub>Age</sub>). On Full the denominator is 1.
  - *Deviation from plan 019 (0.02 Gyr grid):* 0.05 Gyr cells with cell-integrated kernels, because
    the R1 calibration needs about 10³ fits; the main R2 and R3/R4 fits and the R1 fit of the bin
    [−0.3, −0.1) are repeated at 0.02 Gyr (float32, in chunks) as a check.
  - *Compression:* since L<sub>i</sub> depends only on (Age_i, e<sub>Age,i</sub>), stars are grouped into cells of
    0.05 Gyr in Age and 20 quantile classes of the relative error r = e_Age/Age (per sample or bin),
    and the likelihood is a weighted sum over occupied cells (for the R3/R4 models, also 0.05 dex in
    [Fe/H]). Each cell uses e = (class median r) × (cell-centre Age); on S15 every class median is
    below 0.15, so every cell passes its own cut; the selection term of a star then uses its class's
    r rather than its own (an approximation, stated as a limitation; the cut boundary is at r = 0.15
    for every star, so no star is assigned zero probability). This encodes errors that scale
    with the observed age (the e = r·A mechanism of 2.1) in the real-data fits; the mocks test both
    mechanisms against it.
  - *Limitations:* treating e<sub>Age</sub> as given is an approximation (if errors scale with the age
    estimate, S15 is a cut on relative precision and P_i is misspecified; tested below); catalogue
    ages are isochrone posterior summaries shaped by the prior and the grid edge, not Gaussian
    measurements.
  - *Compression check:* the R2 deconvolved fit and the R3/R4 sample-A fit (S15 and Full) are
    repeated with 40 classes and without compression (one cell per star, each star's own e_Age in
    both numerator and selection term); changes are reported.
  - *Edge sensitivity:* (i) refit without stars with Age + 2 e<sub>Age</sub> > 20; (ii) an untruncated Gaussian
    observation model. Each verdict below is "robust" only if it holds on S15 and on Full.
- **Fitting.** Maximum likelihood (L-BFGS-B, analytic gradients for the mixtures) from 8 starts per
  model: for a K-component mixture, means at the (j + 0.5)/K quantiles of the observed ages with
  widths 1.5 Gyr and equal weights, plus 7 starts perturbing these (seeded, seed 0); the highest
  likelihood is kept, ties (within 0.01) broken by the earlier start. K is then chosen by BIC.
  Mock fits start from the corresponding data fit (for R1, the bin's data-fit mixture for each K;
  for R3/R4, the fitted parameters) plus 2 seeded perturbations. Uncertainties from a
  finite-difference Hessian at the optimum (flat priors make this the large-sample posterior; plan
  019 spoke of posterior medians, replaced because the grid likelihood is too slow for MCMC at this
  sample size), checked by 50 bootstrap resamples for σ<sub>sel</sub>.
  *Amendment (2026-11-15, after the smoke test, before the formal run; numerical, no criterion
  changed):* the R1 **data** fits (K = 1–4 and the K = 5 mode-matching fit) use 40 starts instead
  of 8 (`PARAMS["nstart_r1_data"]`), each bin with its own seeded random stream. Reason: a
  start-convergence check (5 seeds × 8 starts and 2 seeds × 40 starts per bin) found that with 8
  starts 3 of the 10 bins sometimes stopped in a worse local optimum (higher NLL by about 140–580)
  or missed a mode in the K = 5 fit, changing that bin's d (e.g. 0.454 vs 1.000); with 40 starts
  all seeds agreed. Disclosure: the smoke test had already shown the R1 data d values of both
  start settings; the change selects the higher-likelihood fit, as the 2.0 rule already intends,
  and is not chosen by its effect on d. Mock fits are unchanged (data fit + 2 perturbations).
  The same 40 starts are used for the other 1-D mixture data fits (R7 and the background slices
  that generate the sample-B misspecification mocks), and the sample-B f = 0.8 and f<sub>max</sub> data fits
  use the 8 starts of this rule plus the f = 1 optimum (code review, same date). Mock fits draw
  their start perturbations from their own mock set's random stream.
- **Error-scale factor f.** If true errors are f × e<sub>Age</sub>, two heuristic upper values are computed
  (heuristic because they rest on approximations, not on a full forward model): (i) in the late
  phase (eq. 1), in 0.1 dex [Fe/H] bins from −0.5 to 0.3, using only stars with Age − 2e_Age > 0 and
  Age + 2e_Age < 20 (so that truncation at the grid edges does not reduce the variance), the ratio
  of the observed age standard deviation to the rms e<sub>Age</sub> (true ages also spread, so f lies below
  it); (ii) from sample A, √(1 + σ<sub>sel</sub>²/⟨e²⟩), where σ<sub>sel</sub> is the M0 fit, which models the
  truncation. f<sub>max</sub> = min(i, ii), used as a sensitivity value, not as a proven bound. No data here bound f from below; a fixed f_min = 0.8 is used
  (wide binaries find XR22's errors consistent with the scatter of 11 pairs, Shariat, El-Badry &
  Bhattacharjee 2025, arXiv:2510.08675, which does not exclude modest overestimates). Sensitivity
  runs use f ∈ {0.8, 1, f<sub>max</sub>}; f = 0.8 is a chosen sensitivity value, not a data-supported lower
  bound, and robustness at f = 0.8 is read in that light.

### 2.1 R1 · The 8 Gyr split (verdict)

- **Sample and bins:** S15 (and Full, calibrated separately) with a valid age, regardless of [α/Fe]
  or JPHI, in five [Fe/H] bins of 0.2 dex: [−0.7, −0.5), [−0.5, −0.3), [−0.3, −0.1), [−0.1, 0.1),
  [0.1, 0.3).
- **Density model:** latent ages = mixture of K Gaussians (K = 1–4), each truncated to [0, 20] and
  normalised, fitted in M0; K by BIC. If BIC picks K = 4, K = 5 is also fitted; a mode counts only if
  a mode within 0.5 Gyr exists in both fits, and d and the edge are taken from the K = 4 fit. Bins
  hitting the cap are listed. Mocks follow the same rule.
- **Modes and valley:** density on the cell grid; a peak is a local maximum with prominence at least
  10% of the lower of the two peaks it separates. The valley is the deepest local minimum between 5
  and 11 Gyr with at least 10% of the latent mass on each side; depth d = density(valley) /
  min(highest peak on each side). No valley → d = 1.
- **Mocks (both null and power):** latent ages drawn from the generating model; relative errors
  r = e/Age resampled from the bin's **Full** sample; two error mechanisms, e = r·τ (errors scale
  with the true age) and e = r·A (errors scale with the observed age, computed iteratively from the
  draw); observed ages Gaussian around τ, truncated to [0, 20]; for S15 the cut e/A < 0.15 is applied
  and draws continue until the bin's observed count is reached. Null and power results are reported
  per mechanism; the bin counts as resolvable only if power ≥ 80% under both (a strict d* lowers the
  power and makes the bin "cannot resolve" rather than failing it).
- **Null and threshold (calibrated jointly with the decision rule):** two unimodal, log-concave,
  non-Gaussian latent families, each fitted to the bin in M0: a skew-normal and a two-piece (split)
  normal (different widths on each side of the mode). 50 mocks per family and error mechanism (four
  null sets). The decision rule is "a valley exists and d < d*" (strict), with
  d* = min(0.25, q<sub>1</sub>, …, q<sub>4</sub>), where q<sub>s</sub> is the 3rd smallest null d of set s, counting ties (q<sub>s</sub> = 0.25
  if fewer than 3 mocks of set s have a valley). Because the inequality is strict, mocks tied at q<sub>s</sub>
  do not pass, so in every null set at most 2 of 50 mocks (about 5%; binomial uncertainty about ±3%)
  pass the rule, ties included; d* ≤ 0.25 always. The realised false-positive rate of
  each set at d* is reported. *Deviation from plan 019:* the plan asked for a log-concave sensitivity
  check; a non-parametric log-concave deconvolution with truncation and the S15 term is not practical
  here, so a second parametric log-concave family is used and enters the threshold.
- **Power:** per bin, a two-component latent model built from XR22's numbers: an old component
  N(τ̄0 + a·[Fe/H]_centre, 0.82²) with τ̄0 = 9.38, a = −3.8 (8.6 Gyr at +0.2, 11.7 Gyr at −0.6), and a
  young component uniform from 1.5 Gyr to 7 Gyr (XR22's late phase, ending before 8 Gyr), with
  the old weight equal to the fraction of the bin's stars that are early with JPHI > 500 and above
  the α line (minimum 10%, so that the valley rule can apply). The true d of each generating model
  is computed and printed with the old weight; where it exceeds 0.1, the young edge is moved down by
  0.5 Gyr steps until it is ≤ 0.1 (expected only for [0.1, 0.3), to 6.5 Gyr). The edge is not moved
  further if mock power is low (for example because the Gaussian fit smooths the uniform edge); the
  generating models are recorded. 50 mocks; power = fraction passing the same rule
  (a valley and d < d*). Bins with power < 80% are "cannot resolve" and excluded.
- **Recorded per bin:** q<sub>s</sub> of each null set, d*, the realised false-positive rates and the power.
- **Per bin:** "almost disjoint" if a valley exists and d < d*. Young-side upper edge = 97.5th
  percentile of the latent mass younger than the valley (our proxy; XR22 give no definition).
- **Verdict:** **reproduced** if at least 3 bins are resolvable, at least 3 of them are almost
  disjoint, and the median young-side upper edge of the almost-disjoint bins lies in 6.5–9.5 Gyr.
  **Undetermined** if fewer than 3 bins are resolvable. **Not reproduced** otherwise.
- **Budget (all mock sets: R1, the R3/R4 recovery, sample B):** R1 has, per bin and sample, 4 null
  sets and 2 power sets of 50 mocks (300 mocks; 3,000 over 5 bins and 2 samples). run.py runs the
  first mock of every set, takes the projected total as the sum over sets of (number of mocks × time
  of that set's first mock) and prints it (the projection covers the mock sets only; the robustness refits are timed and
  reported separately). Sequence: if the total exceeds 4 h, every mock set drops to 30
  (R1 q<sub>s</sub> = 2nd smallest with the same strict rule, at most 1 of 30, a nominal 3.3%); the total is then re-projected with 30 per set, and if it still exceeds 8 h, run.py runs in the background
  and the elapsed time is reported. The counts used are written to the results.
- Reported without verdict: the eq. 1 cross-fractions (late stars older than 8 Gyr; early stars
  younger than 8 Gyr), as a descriptive reproduction of XR22 Fig. 2.

### 2.2 R2 · The 13 Gyr mean (verdict)

- **Primary selection (Extended Data Fig. 1):** S15, early (eq. 1), JPHI > 500, −1.05 < [Fe/H] < −0.95.
- **Statistic:** maximum-likelihood Gaussian fitted to the observed ages (no deconvolution; this is
  what the figure inset does), mean μ and width σ with errors.
- **Verdict:** **reproduced** if μ lies in 12.5–13.5 Gyr (a tolerance for the rounded "13 Gyr", not
  an error bar of the paper). Otherwise **not reproduced**. σ is compared with 1.81 Gyr without
  verdict.
- **Sensitivity, reported without verdict:** no early-phase filter; Full instead of S15; JPHI cuts 300
  and 700; error cuts 10% and 20%; the deconvolved latent Gaussian mean in M0 (with the S15
  selection term); the fractions of observed ages above 13.8 Gyr and above 18 Gyr.
- **Age-scale envelope (exploration, no verdict), magnitudes from the literature, not recomputed:**
  isochrone set, MIST +0.5 Gyr (XR22 Extended Data Fig. 4); [α/Fe] systematics of about 0.1 dex in
  LAMOST DD-Payne abundances (Xiang et al. 2019, arXiv:1908.09727) times XR22's sensitivity of 1–2 Gyr
  per 0.2 dex gives ±0.5–1 Gyr; these two are listed and added in quadrature (0.7–1.1 Gyr). Shown
  separately, not added (it overlaps both): a whole-pipeline re-analysis with ages 12.9% younger
  (Chen, Sun & Ye 2025, arXiv:2510.10092; −1.7 Gyr at 13 Gyr). Listed without a propagated age shift
  (no verified sensitivity found): LAMOST [Fe/H]/Teff offsets and the parallax zero point (Lindegren
  et al. 2021, arXiv:2012.01742, about −17 to −21 μas). The envelope is printed next to the 0.8 Gyr
  margin to the Big Bang.

### 2.3 R3/R4 · The old-disc sequence (verdicts)

- **[Fe/H] window:** −1.2 < [Fe/H] < 0.5 for samples A, B and 2e: XR22's sequence runs from
  [Fe/H] ≲ −1 to 0.5, and the halo is "predominately [Fe/H] < −1.2".
- **Sample A (reproduction):** S15, [α/Fe] above the eq. 1 line, JPHI > 500.
- **Model:** latent τ | [Fe/H]_i ~ N(τ̄0 + a[Fe/H]_i, σ²), truncated to [0, 20], in M0 (S15 selection
  term included). The degenerate form without truncation or selection,
  Age_i ~ N(τ̄0 + a[Fe/H]_i, σ² + e<sub>Age,i</sub>²) (XR22's), is also fitted.
- **Recovery (before the verdicts are read):** 50 mocks with the real [Fe/H] and e<sub>Age</sub>/Age of
  sample A's Full parent, generated from the fitted (τ̄0, a, σ) under both error mechanisms of 2.1,
  with the S15 cut applied. Tolerance: per mechanism, |bias| ≤ 0.1 Gyr in σ and ≤ 0.2 Gyr/dex in a, where bias = mean over
  the 50 mocks of (recovered − generating value); its Monte Carlo uncertainty (standard deviation
  / √n) is reported, and a bias within one such uncertainty of the tolerance is flagged "near
  tolerance" in the results (the rule itself is unchanged). If the e = r·A
  mechanism breaks the tolerance, the S15 verdicts are reported as not robust and the Full fits
  become primary; if the e = r·τ mechanism also breaks it, R3 and R4 are **cannot determine**.
- *Clarifications (2026-11-15, code review, before the formal run; the rules above did not cover
  these cases):* (i) if only the e = r·τ mechanism breaks the tolerance, S15 stays primary as
  stated and the result carries the flag "e = r·τ recovery failed"; (ii) when Full is primary, its
  robustness set is Full's own variants (a² e_[Fe/H]² added; for R3 also f = 0.8 and f<sub>max</sub> refitted
  on Full), since the S15 verdicts are then declared not robust.
- **R4 (verdict, on σ<sub>sel</sub> = the M0 σ of sample A at f = 1):** **reproduced** if |σ<sub>sel</sub> − 0.82| ≤ 0.1 Gyr.
  This is the tentative rule of plan 019, frozen without XR22's supplement, which could not be
  accessed. σ<sub>sel</sub> is the scatter of an α-selected sample (the α cut trims the young side at fixed
  [Fe/H] and lowers it), not the intrinsic scatter.
- **R3 (verdict):** **reproduced** if |a| × 1.5 dex (the span from −1 to +0.5) lies in 4.5–6.5 Gyr
  (XR22: "5–6 Gyr", ±0.5 Gyr). τ̄0 and a are reported against 9.38 and −3.8 without verdict (XR22's
  values come from all of Fig. 2e, so the like-for-like comparison is the Fig. 2e fit below).
- Each verdict is "robust" only if every one of these fits meets the same criterion individually:
  Full, and the version with a² e_[Fe/H]² added to the variance (which lowers σ; the unpublished
  age–[Fe/H] error covariance is not modelled in either version); for R3 also f = 0.8 and f<sub>max</sub>. The
  spans of all these fits are reported side by side. A primary pass with any failing sensitivity fit
  is reported as "reproduced, not robust". Recovery failures act as stated above (Full
  primary if only the e = r·A mechanism fails; R3 and R4 "cannot determine" if both fail). R4 checks XR22's number under XR22's error scale,
  and rescaling the errors moves σ<sub>sel</sub> almost one for one (at f<sub>max</sub> it tends to 0 by construction),
  so σ<sub>sel</sub> at f = 0.8 and f<sub>max</sub> is reported without entering R4's robustness. The span is also reported with the sample truncated at
  [Fe/H] < −0.2 and < 0.
- **Fig. 2e fit (no verdict):** S15, early, any JPHI, same model; τ̄0, a and σ compared with XR22's.
- **Intrinsic scatter (verdict):** sample B: S15, early, JPHI > 500, no α cut. Model: mixture of the
  old-sequence component above (weight 1 − f<sub>b</sub>) and a background component with a truncated Gaussian
  age distribution whose mean is linear in [Fe/H] (b0 + b1[Fe/H]) with width s, in M0.
  - Identifiability mocks: 50 per error mechanism from the fitted model. Misspecification mocks: 50 per error mechanism in which the
    background follows the empirical background population instead of the fitted Gaussian: the Full
    early stars with JPHI > 500 below the α line are split into three [Fe/H] slices (−1.2 to −0.6,
    −0.6 to 0, 0 to 0.5); in each, a latent age mixture (K = 1–4 by BIC) is fitted in M0; mock
    background stars take [Fe/H] resampled from the slice and latent ages from its fit. Old-sequence
    stars take [Fe/H] resampled from sample B and latent ages from the fitted old component. Each mock
    star then gets a relative error resampled from the Full stars of its [Fe/H] slice, an observed
    age under each error mechanism, truncation to [0, 20] and the S15 cut, in the fitted proportions.
  - Bias of a mock set = mean over its mocks of (recovered σ<sub>int</sub> − generating σ<sub>int</sub>), signed. There
    are four sets (identifiability and misspecification, each under both error mechanisms). If
    |bias| > 0.1 Gyr in any set, the verdict is **cannot determine** (bias uncertainties reported and
    flagged as for sample A);
    otherwise, with SE = the larger of the Hessian standard error of σ_int and the standard
    deviation of recovered σ_int across the identifiability mocks (both mechanisms), **confirmed** if
    σ_int + 1.645 SE < 0.82 Gyr (plan 019's criterion, with a one-sided 95% margin), **not confirmed**
    if σ_int − 1.645 SE ≥ 0.82 Gyr, and **cannot determine** otherwise (too imprecise to decide).
  - The physical claim depends on the error scale: the fit is repeated at f = 0.8 and f<sub>max</sub>, and the
    verdict is "robust" only if all three give the same verdict.

### 2.4 R7, R5, R6 (no verdict)

- **R7:** samples (all S15, early, JPHI > 500): sample A; [α/Fe] > 0.10; [α/Fe] > 0.18 (Miglio et al.
  2021 used [α/Fe] > 0.1 on the APOGEE scale; the LAMOST scale may differ by about 0.1 dex); each
  without a [Fe/H] cut and with [Fe/H] < −0.2. Latent age distribution: Gaussian mixture, K = 1–4 by
  BIC, in M0. Reported: the central 95% width of the latent distribution and the largest latent
  fraction in any 1.5 Gyr window (sliding on the cell grid), at f = 0.8, 1 and f<sub>max</sub>. Compared with
  Miglio et al.: 95% born within 1.52 (+0.54/−0.46) Gyr (their deconvolved distribution), as a
  qualified comparison across tracers.
- **R5:** age–[Fe/H] density plots of early stars split at JPHI = 500.
- **R6:** 5th and 10th percentiles (with 200 bootstrap resamples) of observed ages of early stars with
  −1.0 < [Fe/H] < −0.4, for JPHI < 500 and for JPHI > 500; the peak of the observed age distribution
  of early stars with JPHI > 500 (no volume correction; claim 3 is not testable here).

### 2.5 R-SEL (addendum 2026-11-17, T-031), pre-registered before any fit with the new selection term

This addendum registers a **re-test** of R1, the R3/R4 recovery and verdicts, and the sample-B
intrinsic scatter under an S15 selection term consistent with the error mechanisms of the mocks.
It does not change sections 2.0–2.4 or the verdicts recorded in section 5; those stay as the
outcome of the original pre-registration. Everything not restated here follows 2.0–2.3 unchanged.
The re-test labels carry the suffix "-SEL" (R1-SEL, R3-SEL, R4-SEL, intrinsic-SEL).

- **Why.** (1) M0's S15 term (2.0) is P<sub>i</sub>(τ) = ∫ g<sub>i</sub>(A|τ) dA over A ≥ e<sub>Age,i</sub>/0.15, i.e. it treats the
  error as fixed and makes the pass probability rise with τ. In both mocked mechanisms the relative
  error r is drawn independently of τ, and then the cut does not depend on τ: under e = r·A it is
  the cut r < 0.15; under e = r·τ, e/A = r/(1 + r z) with z the standard-normal deviate, again
  independent of τ. The term therefore over-weights young latent ages and inflates widths; the
  referee's synthetic check gave a σ bias of +0.31/+0.29 Gyr with the term and −0.02/−0.03 Gyr
  without it (section 6, point 1), matching our recovery bias (+0.28/+0.25 Gyr) and the sample-B
  biases (+0.13 to +0.18 Gyr). (2) In the data, however, r is not independent of age: the
  Full-sample correlation of e<sub>Age</sub>/Age with Age is +0.16 (`summary.json`, `checks.corr_relerr_age`),
  so the pass fraction may genuinely depend on age, and mocks that draw r independently of τ do not
  test that case. (3) R1's power model floors the old weight at 10%, which cannot pass the 10%
  side-mass rule (section 6, point 2). (4) The original run used 30 mocks per set (budget fallback),
  and R1's line between "undetermined" and "not reproduced" sits on that Monte Carlo noise (point 4).

- **Seen before this addendum (disclosure).** Everything in sections 5–7 and in `log.md`, in
  particular: all recorded verdicts; the R1 data d values, K, edges and powers of every bin under
  the old term (S15 d = 0.295, 0.454, 0.492, 1, 1; Full d = 0.386, 0.579, 0.479, 1, 1) and the
  power-model raw old weights (S15 0.415, 0.296, 0.153, 0.094, 0.121; Full 0.427, 0.308, 0.160,
  0.097, 0.122); the sample-A fits under
  the old term (S15: τ̄0 = 8.07, a = −4.00, σ = 2.67, span 6.00; Full: 8.70, −4.01, 2.58, 6.01) and
  every sample-A variant (span 5.7–6.2, σ<sub>sel</sub> 2.4–2.7); the recovery biases; sample B's
  σ<sub>int</sub> = 0.79 ± 0.02 Gyr with f<sub>bg</sub> = 0.53 and its mock biases; the deconvolved R2 means (12.19 S15,
  12.59 Full); f<sub>max</sub> = 2.81; R7 widths; corr(e/A, Age) = +0.16 and the median relative error
  0.075; the referee's synthetic-check numbers; the smoke-test diagnosis (log 2026-11-15) and the
  timings (smoke projection 4.6 h and formal projection 4.29 h at 50 per set; 2.55 h for the 30-per-set
  mock stage; total run 3.53 h). **Not seen:** any pass-fraction table P<sub>pass</sub> (defined below) on the
  data, and any fit, mock or likelihood value with either new term. Because the old-term results are
  known, the re-test is not blind to the data: a term that removes the upward σ bias is expected to
  lower σ<sub>sel</sub> and σ<sub>int</sub> (σ<sub>int</sub> = 0.79 is already below 0.82), so an "intrinsic-SEL confirmed" label
  is foreseeable in direction. Further foreseeable directions: (i) Full's R1 data fits are
  unchanged by the re-test (denominator 1, same random streams), with d = 0.386, 0.579, 0.479, 1, 1,
  all above the cap 0.25, so R1-SEL cannot be "reproduced, robust", and more resolvable bins push
  R1-SEL towards "not reproduced"; (ii) the Full sample-A fit is unchanged (span 6.01, inside the R3
  band; σ = 2.58, failing R4), so R4-SEL cannot be "reproduced, robust", and "R4-SEL not
  reproduced" is foreseeable from σ<sub>sel</sub> ≈ 2.67 minus a bias of about 0.25 Gyr; (iii) R3-SEL's Full
  span is inside its band. The rules below were chosen from the mechanism argument and the
  referee's points, not from their expected effect on any label.

- **SEL-0 Parent sets and the pass table.**
  - *Parent* Π of an analysis sample = the same selection on Full (valid rows) without the S15 cut:
    R1 bin b on S15 → Full ∩ bin b; sample A → Full ∩ above the α line ∩ JPHI > 500 ∩ [Fe/H] window
    (`selA_full`); sample B → Full ∩ early ∩ JPHI > 500 ∩ window (`selB_full`); Fig. 2e → Full ∩ early
    ∩ window; R2 deconvolved → the R2 primary selection on Full.
  - *[Fe/H] slices:* for samples A, B and Fig. 2e, the three slices of 2.3 ([−1.2, −0.6), [−0.6, 0.0),
    [0.0, 0.5)), assigned by lo ≤ [Fe/H] < hi; for R1 bins and R2 the whole sample is one slice.
  - *Age bins:* observed-age bins of 1 Gyr, [k, k + 1) for k = 0…19, with Age = 20 in the last bin.
    Within each slice, bins are merged deterministically: walk from the youngest bin upward,
    accumulating consecutive bins into a group until its parent count is ≥ n_min = 200, then close
    the group; if the last (oldest) group ends with fewer than 200 parent stars, merge it into the
    previous closed group (if there is none, the slice is one group). The merged groups are the
    *pass bins* of that slice.
  - *Pass fraction:* π<sub>s,b</sub> = (number of parent stars of slice s in pass bin b with e<sub>Age</sub>/Age < 0.15) /
    (number of parent stars of slice s in pass bin b); parent rows have Age > 0 (Full requires finite
    Age and e_Age > 0; a row with Age ≤ 0 has no relative error and is excluded from Π). No smoothing: P_pass,s(A) = π_s,b for A in
    pass bin b, piecewise constant in observed age. (A bin that contains an S15 star has π > 0
    because S15 ⊂ Π.) The tables are written to the results with their counts.

- **SEL-1 Selection terms in M0.** Numerators are unchanged (2.0, including compression: each cell's
  error e = class-median r × cell-centre Age, times f in the f-variants). Only the S15 denominator
  changes; on Full the denominator stays 1.
  - *Primary, term E (empirical, age-dependent):* for cell i in slice s,
    P_i(c) = Σ_b π_s,b · [Φ((u_b − m_c)/e_i) − Φ((l_b − m_c)/e_i)] / Z_i(c), where c is a latent cell
    with midpoint m_c, (l_b, u_b) are the pass-bin edges (in the truncated model the first bin starts at 0 and the last
    ends at 20, the range of g_i), e_i = f·e of the cell, and Z_i(c) is the
    same truncation normaliser over [0, 20] as in `m0.kernels` (midpoint convention, as the old
    term). The likelihood of cell i is ∫ p(τ|θ) g_i(Age_i|τ) dτ / Σ_c p_c(θ) P_i(c), i.e. the
    denominator ∫ p(τ|θ) ∫ g_i(A|τ) P_pass(A) dA dτ. In the untruncated variant Z = 1 and the first
    and last pass bins extend to −∞ and +∞. The floor rules of `m0.floored_terms` apply unchanged.
    Rationale and assumption: term E assumes P(pass | A, τ) = P_pass(A), i.e. given the observed
    age, passing S15 does not depend further on the latent age. Then
    p(A, pass | θ) = p(A|θ)·P_pass(A); the factor P_pass(Age_i) in the numerator does not depend on θ
    and drops, leaving this denominator. In the mocks (r keyed by τ, SEL-2) this assumption is
    violated to second order (the pass probability depends on τ through r and, under e = r·τ, on z),
    and the mocks measure the effect. Using the star's own kernel g_i (rather than a
    population-averaged one) keeps the code structure of 2.0; it is a first-order approximation (the
    selected stars' errors are smaller than their parents'), also measured by the mocks, and it
    reduces to term N when π is flat.
  - *Secondary, term N (none):* denominator 1 on S15. This is the limit for r independent of τ under
    both mocked mechanisms away from the age range's ends (the pass probability is then a constant and
    drops out); it is not exact under e = r·τ, where the numerator's shape changes slightly and, near
    0 and 20 Gyr, truncating observed ages to (0, 20) makes the pass probability depend on τ; the mocks
    measure both effects.
  - The old term of 2.0 is not fitted again in the re-test (its results are in section 5).
  - Verdicts use term E. Term N is a sensitivity: each -SEL label is also computed with term N, by the
    same rules and with its own mocks, and the label is reported as "selection-term robust" if the
    two bare labels agree (the verdict without its robustness qualifiers) and "selection-term
    sensitive" otherwise. Term N never replaces term E for a label.

- **SEL-2 Mock generator (all re-test mock sets).** As 2.1/2.3 except how r is drawn and how the
  mock's own term is built.
  - *r with the data's age dependence:* each mock star first gets its latent age τ (and [Fe/H] where
    relevant, as in 2.3: resampled from the parent Π of the sample, or from the background slice for
    misspecification background stars); its r is then drawn uniformly with replacement from the
    parent stars of the same slice whose observed Age lies in the pass bin (data edges, SEL-0) that
    contains τ (the pools are the data parent's pass bins, each with at least 200 stars by the merge
    rule, so no pool is empty; catalogue ages lie in [0, 20], and mock stars are kept only with observed
    ages in (0, 20), so every observed age has a pass bin in every variant). The observed age and
    catalogue error follow under each mechanism as in `mocks.observe`
    (e = r·τ or e = r·A). Keying by τ, not by the star's observed age, avoids a circular draw; under
    e = r·A the true pass probability of a star of latent age τ is then exactly π_s,b(τ), while under
    e = r·τ it differs (the cut depends on z), so the two mechanisms test term E under two
    misspecifications (a conservative test).
    This replaces the joint resampling of ([Fe/H], r) rows (sample A and identifiability mocks) and
    the slice pools of the misspecification mocks; old-sequence and background stars use the same
    rule.
  - *Mock parent and mock term:* the generator keeps every drawn star with an observed age in
    (0, 20) in draw order; the mock parent is that sequence up to and including the star that
    completes the target S15 count, i.e. the number of S15 stars of the data sample being mocked (for
    S15 mock sets); later draws of the same batch are discarded. The mock's term E is built from the mock
    parent by the SEL-0 procedure (merging recomputed on the mock parent counts), so the mocks test
    the whole procedure, including the estimation of π. Full mock sets (R1 on Full) need no parent.
  - *Generating models:* the data fits of the term under test (term E mocks from the term-E data fits,
    term N mocks from the term-N data fits); R1 null and power models as in 2.1 with SEL-3's changes;
    the misspecification background fits (Full, denominator 1) as in 2.3, refitted with the same
    40-start rule.
  - *Diagnostic (no verdict):* the sample-A recovery is also run with the original generator (r drawn
    with [Fe/H] from the parent rows, independent of τ), under both mechanisms and both terms
    (4 sets), to check the referee's synthetic result on the real sample.

- **SEL-3 R1-SEL.** Rules of 2.1 unchanged (bins, mixtures K = 1–4 with the K = 5 rule, 40 starts for
  data fits, mock fits from the data fit + 2 perturbations, valley and side-mass rule, two null
  families × two mechanisms, d* = min(0.25, q<sub>1</sub>…q<sub>4</sub>) with q<sub>s</sub> the 3rd smallest null d of 50, strict
  d < d*, power ≥ 80% under both mechanisms, verdict rule), with three variants: S15 with term E
  (primary), S15 with term N, and Full (denominator 1; changes only through SEL-2 mocks, the power
  floor and the mock count). Changes:
  - *Power floor:* the old weight is max(raw fraction, **0.12**) instead of max(raw, 0.10). Reason,
    from the rule's arithmetic only: the floor exists "so that the valley rule can apply" (2.1); with
    weight w the generating model's old-side mass is w·(1 − ε), with ε the old component's tail below
    the valley, and the 10% side-mass rule needs w·(1 − ε) ≥ 0.10. For the power models' young edges
    (6.5–7 Gyr) and old means (8.6–11.7 Gyr), ε ≤ 3%, so w ≥ 0.103 is needed; 0.12 is the next round
    value with a small margin. With 0.12 only the bin [−0.1, 0.1) is raised (seen raw fractions:
    S15 0.094, Full 0.097); all other bins keep their raw fractions.
  - *Floor sensitivity (fixed in advance, no label change):* R1-SEL's per-bin power and the verdict
    are also computed with a floor of 0.20 (which also raises [−0.3, −0.1) and [0.1, 0.3)) and
    reported next to the primary; the R1-SEL label is the one at 0.12. The null sets and d* are
    shared; new power sets are run only where the generating model changes: bins [−0.3, −0.1),
    [−0.1, 0.1) and [0.1, 0.3) in each of the three variants × two mechanisms = 18 sets of 50
    (900 mocks), numbered after the 106 main sets (SEL-8).
  - *Edge loop:* the young edge starts at 7.0 Gyr and is lowered in 0.5 Gyr steps (candidate edges 7.0, 6.5, …, 2.0 Gyr;
    the valley and d of each generating model are evaluated on the 0.05 Gyr latent grid) only while the generating model **has a valley** with true d > 0.1. If at 7.0 Gyr the
    generating model has no valley (d = 1, e.g. by the side-mass rule), the edge is not moved. If a
    valley exists at 7.0 Gyr with d > 0.1 but disappears at a lower edge, the last edge that had a
    valley is kept (and reported). The loop stops at the first edge with a valley and d ≤ 0.1, which
    is then the power model. If the loop ends without a valley with d ≤ 0.1 (either case above, or 2.0 Gyr
    reached), the bin's power model is flagged "power model invalid" and the bin is "cannot resolve"
    by construction (reported separately from low-power bins). (The original loop treated "no
    valley" as "d too large" and walked [−0.1, 0.1) down to 2.0 Gyr.) Checked offline on the
    generating models only (m0.tn_cells and m0.valley on the 0.05 Gyr grid, no data, using the seen
    raw fractions): with the 0.12 floor every bin of S15 and Full has a valley at 7.025 Gyr with
    true d ≤ 0.02 at edge 7.0 (old-side mass ≥ 0.118), except [0.1, 0.3), whose d = 0.151 at
    7.0 Gyr becomes 0.038 at 6.5 Gyr (as in the original run); the same holds at the 0.20 floor.
    The true d values are printed by run.py.
  - *Mocks:* 50 per set, SEL-2 generator, S15 term-E and term-N mocks fitted with the term under test.
  - *Labels:* R1-SEL = the 2.1 verdict on S15 term E. "Robust" as in 2.1 if Full gives the same
    verdict; "selection-term robust" if S15 term N gives the same bare verdict.

- **SEL-4 R3-SEL / R4-SEL.** Sample A fitted with term E (primary) and term N, same model, starts and
  Hessian errors as 2.3. f<sub>max</sub> is recomputed by the 2.0 definition with σ<sub>sel</sub> from the term-E fit
  (f<sub>ii</sub>); f<sub>i</sub> is unchanged (late-phase ratios do not depend on the term). Recovery: 50 mocks per
  mechanism per term (SEL-2 generator, generating values = that term's fit), tolerance per mechanism
  |bias σ| ≤ 0.1 Gyr and |bias a| ≤ 0.2 Gyr/dex with the Monte Carlo uncertainty and the
  "near tolerance" flag, and the 2.3 rules and clarifications for primacy: if e = r·A passes, S15
  (term E) is primary (with the flag if only e = r·τ fails); if only e = r·τ passes, the Full fit is
  primary and its own robustness set applies; if both fail, R3-SEL and R4-SEL are **cannot determine**.
  Verdict rules unchanged (R3: |a| × 1.5 in 4.5–6.5 Gyr; R4: |σ<sub>sel</sub> − 0.82| ≤ 0.1 Gyr at f = 1).
  Robustness sets as 2.3, with every S15 fit using term E (Full; a² e_[Fe/H]² added; for R3 also
  f = 0.8 and the recomputed f<sub>max</sub>). The same procedure with term N gives the term-N labels for the
  selection-term qualifier; for term N's own robustness set, f<sub>max</sub> is recomputed from term N's
  σ<sub>sel</sub>, and the f-refits use term N. The qualifier compares the bare labels. The span truncated at [Fe/H] < −0.2 and < 0, the edge-drop, untruncated,
  0.02 Gyr grid, 40-class and no-compression fits are repeated with term E and reported without
  verdict; the 50 bootstrap resamples of σ<sub>sel</sub> are run for term E only.

- **SEL-5 intrinsic-SEL.** Sample B's mixture (2.3) fitted with term E (primary) and term N (8 starts
  around the same term's sample-A fit; the f-variants add, as in 2.0, sample B's own f = 1 optimum
  under the same term).
  Identifiability and misspecification mocks: 50 per mechanism per term (8 sets), SEL-2 generator.
  Rules unchanged: cannot determine if |bias| > 0.1 Gyr in any of the term's four sets; otherwise SE
  = max(Hessian SE, s.d. of recovered σ<sub>int</sub> over the term's identifiability mocks of both mechanisms)
  and confirmed if σ<sub>int</sub> + 1.645 SE < 0.82, not confirmed if σ<sub>int</sub> − 1.645 SE ≥ 0.82, cannot
  determine otherwise; "robust" if f = 0.8 and the recomputed f<sub>max</sub> give the same label (both refits
  with term E); "selection-term robust" if term N gives the same bare label (term N's own f-refits
  use term N and f<sub>max</sub> recomputed from term N's sample-A σ<sub>sel</sub>).

- **SEL-6 Reported without verdict.** The pass tables (counts, π per slice and bin); the R2
  deconvolved latent Gaussian (S15 term E and term N, next to 12.19 and 12.59); the Fig. 2e fit with
  term E; the SEL-2 diagnostic; per set, the mean pass rate of the mocks against the data's S15
  fraction of the parent. R2's verdict (observed ages, no selection term) and R7 are not re-run.

- **SEL-7 Sensitivity variants (data fits only, no mocks, no verdict).** Term E with (i) pass bins of
  0.5 Gyr (same merge rule, n<sub>min</sub> = 200) and (ii) one slice for samples A and B (no [Fe/H] split), for
  sample A (σ<sub>sel</sub>, span) and sample B (σ<sub>int</sub>). Reported next to the primary values.

- **SEL-8 Mock count, seeds, budget, runtime and memory.**
  - *Mock count:* 50 per set, with **no reduced fallback** (the 4 h / 30-mock rule of 2.1 does not
    apply to the re-test). R1 q_s is the 3rd smallest of 50.
  - *Sets:* R1: 3 variants × 5 bins × 6 sets = 90; sample A recovery: 2 terms × 2 mechanisms = 4;
    sample B: 2 kinds × 2 mechanisms × 2 terms = 8; SEL-2 diagnostic: 4. In all 106 main sets,
    5,300 mocks, plus the 18 floor-sensitivity power sets (900 mocks).
  - *Seeds:* sets are numbered k = 0, 1, … in this loop nest (outermost first): R1 sets: variant
    (S15-E, S15-N, Full) > bin (in order) > kind (null_sn, null_sp, power) > mechanism (rtau, rA),
    k = 0–89; then sample-A recovery: term (E, N) > mechanism, k = 90–93; then sample B: term (E, N) >
    kind (identifiability, misspecification) > mechanism, k = 94–101; then the SEL-2 diagnostic:
    term (E, N) > mechanism, k = 102–105 (106 sets); then the floor-0.20 power sets of SEL-3:
    variant > bin (the three listed there, in order) > mechanism, k = 106–123. Mock j (j = 0…49) of set k uses its own
    stream `default_rng([seed, 31, k, j])`; data fits keep the 2.0 streams, with R1 sample codes
    0 = S15 term E, 1 = Full, 2 = S15 term N. Per-mock streams make an interrupted run resumable with
    identical results.
  - *Runtime estimate:* the original 66 sets averaged about 4.7 s per mock (projection 4.29 h for
    3,300 mocks; 2.55 h for the 1,914 mocks after the 66 timing mocks, which are not included).
    Splitting that average between R1 (60 sets) and samples A/B
    (6 sets) is not recorded; a consistent range is 3.5–4.5 s per R1 mock and 7–17 s per A/B mock.
    Term E adds one pass table and one P matrix per mock: about 21 Gaussian-CDF evaluations per
    (cell, latent cell) pair, < 0.1 s for 1-D R1 cells and about 1–3 s for the grouped samples. Hence:
    R1 4,500 mocks ≈ 4.4–5.6 h; floor-sensitivity 900 mocks ≈ 0.9–1.1 h; A/B 800 mocks ≈ 1.9–4.5 h;
    mocks in all ≈ 7.2–11.2 h; data fits
    (R1 15 bin-variants at 40 starts, samples A/B with both terms and their variants, bootstrap)
    ≈ 1–1.5 h (the original non-mock stage took about 1 h including R7). Total ≈ 8.2–12.7 h, run in the
    background on an otherwise idle machine (no other study's run at the same time; recorded in
    `log.md`). run.py times the first mock of every set and prints the projection; the check is
    repeated after every completed set, with projection = elapsed + Σ over remaining sets of (their mocks × the mean time per
    mock of finished sets of the same kind: R1, sample A/B, diagnostic; a kind not yet started uses the
    initial first-mock estimate of its sets); whenever it exceeds 16 h, run.py stops before the remaining mocks and the user is
    asked (mock counts are never reduced; resuming needs the user's explicit consent, recorded in
    `log.md`, and the same check, on total elapsed time across sessions, continues after resuming); every finished mock is already checkpointed, so a stop keeps
    all completed mocks, including those of a partly finished set, and a resumed run continues from them;
    no -SEL label is computed until every set has its 50 mocks.
  - *Memory:* the grouped likelihoods hold K and P (cells × 400 latent cells, float64) plus about
    four temporaries of the same size in `_ll_q`; sample B (≈ 79,000 S15 stars, tens of thousands of
    cells) needs about 1 GB at peak, the no-compression checks about 1.5 GB. Term E does not add a
    persistent array (it replaces P) and needs one extra temporary while P is built (accumulated
    edge by edge). Models are released after each fit, mocks run in one process, sequentially, and the
    run logs the peak working set per stage; the first formal run was stopped for low memory
    (log 2026-11-16), which is why the run must not share the machine.
  - Mock results are checkpointed per mock in the system cache directory (not the project
    directory), keyed by the PARAMS and code version, so a stopped run resumes.

- **SEL-9 Relation to the recorded verdicts and reporting.** The section 5 verdicts (R1 undetermined,
  R3/R4 and intrinsic scatter cannot determine) are the outcome of the original pre-registration and
  stay as recorded. The -SEL labels are reported in a new results subsection "Re-test with a
  consistent selection term (T-031)", next to (not replacing) them, each with its qualifiers
  (robust / not robust; selection-term robust / sensitive) and with term-N values side by side. The
  claim entries and wiki report both: the original labels as the pre-registered outcome and the
  -SEL labels as the current reading. A -SEL label that differs from the recorded one is not
  described as correcting it. Results go to new files (`r1_sel.json`, `r34_sel.json`, `sel.json`);
  `r1.json`, `r34.json` and `summary.json` are not overwritten.

- **SEL-10 Limitations.** P<sub>pass</sub> is a function of observed age estimated on the parent, which is
  itself selected (catalogue cuts, 2.0); it absorbs any dependence of r on age that comes from the
  error mechanism itself (under e = r·τ with r independent of τ, stars scattered to older A pass more
  often, so π can rise with A without a true τ dependence): the e = r·τ mocks test exactly this.
  Keying r by τ in the mocks approximates the data's dependence on observed age. The star's own
  kernel is used in the denominator. The R1 power floor makes the power model of bin [−0.1, 0.1)
  slightly richer in old stars (0.12) than its α-selected fraction (0.094 S15, 0.097 Full). Mock fits still start from the data fit with
  3 starts (section 6, point 5).

### 2.6 R1-SEL-FIT (addendum 2026-11-20, T-049), pre-registered before any mock fit with the new starts

This addendum registers a rerun of R1-SEL (2.5, SEL-3) in which every mock fit also uses
data-independent starts. It changes nothing else in 2.0–2.5 and no recorded label; the label it
produces is called R1-SEL-FIT.

- **Why.** The T-045 diagnostic (section 5.1, post hoc) regenerated the six power sets of bin
  [−0.7, −0.5) and found that the mocks without a valley are local optima of the mock fits: the
  original fits (the data fit's parameters plus 2 perturbations, 2.0 "Fitting" and SEL-3) gave an NLL that rises from some
  K to K + 1 in 27–38 of 50 mocks per set, which the global optima of nested models cannot do; with 8
  data-independent starts per K the bin's power was 1.00 in all six sets (recorded 0.58–0.88). The
  null sets and the other bins were not refitted, so whether R1-SEL's line between "undetermined"
  and "not reproduced" moves is open.

- **Seen before this addendum (disclosure).** Everything in sections 5–7 and `log.md`, in particular:
  the R1-SEL results of every bin and variant (data d: S15 term E 0.410, 0.579, 0.502, 1, 1; term N
  0.367, 0.580, 0.482, 1, 1; Full 0.386, 0.579, 0.479, 1, 1; d* = 0.25 (the cap) everywhere; no
  valley in any of the 3,000 null mocks; powers per bin and mechanism as in section 5.1; verdicts
  undetermined / not reproduced / undetermined); the recorded d values of every power mock (in the
  two resolvable bins up to 0.04 and 0.14); and the T-045 refit of bin [−0.7, −0.5)'s power sets
  (power 1.00 in all six, K = 3 or 4, 95th percentile of d at most 0.017). No null set and no other bin has been fitted
  with the new starts.

- **What changes (mock fits only).** In every R1 mock fit (null and power sets, all five bins, all
  three variants, primary and floor-0.20 power sets), for each K = 1–4 the fit is done twice on the
  same catalogue and model: (o) exactly as in SEL-3 (`run.fit_mixtures` from the data fit's
  parameters with 2 perturbations, then `run.shape_from_fits`, on the SEL-8 stream of the mock); (i)
  from 8 data-independent starts per K (`m0.mixture_starts` on the mock's compressed cells,
  `model.cells.A` and `model.cells.w`: the 2.0 quantile start plus 7 seeded perturbations) on a
  separate stream, consumed in the order K = 1, 2, 3, 4, then 5, `default_rng([seed, 45, k, j])` (the T-045 stream, so the
  power sets of bin [−0.7, −0.5) repeat T-045's fits). For each K the fit used is (i) if its NLL is
  lower than (o)'s by more than 0.01 (the tie rule of 2.0's start selection), else (o); a
  non-finite (i) NLL is never selected, and the existing non-finite-mock rule (`selaux.nonfinite`)
  applies unchanged. K is chosen by
  BIC on these fits. If K = 4 is chosen, K = 5 is fitted from 8 data-independent starts on stream (i)
  and compared in the same way with (o)'s K = 5 fit when (o) chose K = 4 (otherwise the (i) fit is
  used; deliberately, to repeat T-045, the data fit's K = 5 parameters are not added as a start in
  that case); the 2.1 mode-matching rule then applies. The catalogue (drawn before any fit) and (o) are
  unchanged, so (o) must reproduce the recorded R1-SEL d and valley flag of every mock.
- **Unchanged.** Data fits (40 starts, the 2.0 streams), power models (primary floor 0.12 and the
  0.20 sensitivity), null families, mock generator (SEL-2), set numbering and mock streams (SEL-8),
  50 mocks per set (90 main sets and 18 floor-sensitivity sets, 5,400 mocks), the d* rule, strict
  d < d*, power ≥ 80% under both mechanisms, the 2.1 verdict rule and the SEL-3 labels and
  qualifiers. R1-SEL-FIT = the 2.1 verdict on S15 term E with the new mock fits; "robust" if Full gives
  the same verdict; "selection-term robust" if S15 term N gives the same bare verdict; the floor-0.20
  verdict (with the d* of the new null fits, the null sets being shared as in SEL-3) is reported next
  to it without changing it.
- **Checks (a failure makes R1-SEL-FIT "not evaluable (reproduction)", reported and investigated
  before anything else).** Every data fit equals `r1_sel.json`: `data_fits.<variant>_<bin>` (the
  K = 1–4 mixture parameters, the skew-normal and split-normal parameters and both power models) and
  `variants.<variant>.bins[bin]` (d and K), each number within an absolute 10⁻⁹; for every mock, (o)'s
  d equals the recorded value within an absolute 10⁻⁹ and its valley flag is the same.
- **Reported (no verdict).** Per set: power or false-positive rate, q<sub>s</sub> and d* under the new fits next
  to the recorded ones; the number of mocks whose valley flag or pass changes; the number of mocks
  whose (o) NLL rises with K and whose new NLL does; the K chosen under (o) and under the new fits;
  the time per mock.
- **What the outcome can be (stated now).** The data fits do not change, so no bin can become
  almost disjoint (data d ≥ 0.367 against d* ≤ 0.25; the metal-rich bins have no valley), and
  "reproduced" is impossible. The question is only whether at least three bins are resolvable
  ("not reproduced") or fewer ("undetermined"). Expected: bin [−0.7, −0.5) resolvable in all three
  variants (T-045). The open part is the null sets: better fits may find valleys in some null mocks
  and lower d* below its cap; bins [−0.5, −0.3) and [−0.3, −0.1) stay resolvable if, under each
  mechanism, at least 40 of their 50 new power mocks have a valley with d < d* (under the original
  fits all have a valley and all d ≤ 0.04 and ≤ 0.14). The metal-rich bins may gain
  power if their power mocks' fits improve; they cannot become almost disjoint. Our expectation is
  "not reproduced" in all three variants, which would make R1-SEL-FIT "not reproduced (robust;
  selection-term robust)".
- **Runtime and machine.** T-045 measured about 4.2 s per mock for S15 term E and about 2.4 s for
  term N and Full, both fits included (its run log; `sel.json` gives 1.27 s per R1 mock for the original
  fit alone): 5,400 mocks ≈ 4.5–5 h, plus the 15 R1 data fits (≈ 25 min) and the pass tables; no data download, cache only. The run is started only on an otherwise idle
  machine (the R-SEL mock stage peaked at a 6.26 GB working set, log 2026-11-20). Checkpoints per mock in the system cache (`s010_selfit_mocks`), keyed by PARAMS and code;
  the SEL-8 projection rule applies with a stop at 12 h (resuming needs the user's consent, recorded
  in `log.md`); no label is computed until every set has its 50 mocks.
- **Reporting.** Results in a new file `r1_selfit.json`; `r1_sel.json` and the recorded R1 and
  R1-SEL labels are not overwritten. Section 5 reports R1-SEL-FIT next to R1-SEL as the rerun with
  improved mock fits, not as a correction of it; the claim and the wiki report both.
- **Code (none exists yet).** A new part `"selfit"` in `PARAMS["parts"]` runs only this rerun (pass
  tables of the R1 bins, R1 data fits, the 108 R1 sets); `PARAMS["selfit_seed_tag"] = 45`,
  `PARAMS["selfit_nstart"] = 8`, `PARAMS["selfit_stop_h"] = 12`; the checkpoint key leaves out
  `selfit_stop_h` and `parts`, as `_sel_key` leaves out `sel_stop_h` and `parts`.

### 2.7 R1-ERR (addendum 2026-11-21, T-054), pre-registered before any mock with scaled errors

This addendum registers an error-scale power test of R1-SEL-FIT (2.6). It changes nothing in
2.0–2.6 and no recorded label: R1, R1-SEL and R1-SEL-FIT keep their labels. R1-ERR produces a label
of its own, which says how far R1-SEL-FIT's label depends on the age-error scale. It is not a verdict
on XR22's claim.

- **Why.** R1-SEL-FIT reads "not reproduced". Its three metal-poor bins are resolvable (power 1.00),
  and their data valleys (d = 0.367–0.580) lie far above d* = 0.25. Its power mocks draw observed ages
  with the catalogue's quoted errors and fit them with the same errors (f = 1). If XR22's true age
  errors are larger than quoted, the f = 1 fit under-deconvolves a nearly disjoint latent split and
  partly fills its valley, and the R1-SEL-FIT power sets cannot see this (referee of 2026-11-21,
  section 6, points 1 and 9). R1-ERR asks: if the true errors are f × e<sub>Age</sub>, does XR22's idealised
  split, fitted exactly as R1-SEL-FIT fits it, reach the data's d in the metal-poor bins? The split
  is the primary power model of 2.1 and SEL-3, with true d < 0.001 in these bins.

- **Seen before this addendum (disclosure).** Everything in sections 5–7 and `log.md`, in particular:
  - the R1-SEL-FIT results (section 5.2): data d of the metal-poor bins (S15 term E 0.410, 0.579,
    0.502; term N 0.367, 0.580, 0.482; Full 0.386, 0.579, 0.479) and d = 1 in the metal-rich bins;
    d* = 0.25 in every set; power 1.00 in all 18 primary power sets of the metal-poor bins, whose
    fitted d never exceeds 0.073 (95th percentiles at most 0.017, 0.011 and 0.069 by bin, over the
    variants), with K = 3 or 4;
  - the generating models of these bins (old weight 0.415, 0.296, 0.153 on S15 and 0.427, 0.308,
    0.160 on Full; old mean 11.66, 10.90, 10.14 Gyr; old width 0.82 Gyr; young component uniform on
    1.5–7.0 Gyr);
  - the time per mock in these bins (S15 term E null 6.55 s and power 3.07 s; term N power 1.99 s;
    Full power 2.39 s; `r1_selfit.json` `per_set`);
  - the error-scale values and fits: f<sub>max</sub> = 2.81 (2.0), recomputed as 2.70 (term E) and 2.65
    (term N) in R-SEL; the sample-A, sample-B and R7 fits at f = 0.8 and f_max (other samples).

  **Not seen:** any R1 mock drawn with f ≠ 1, and any R1 data fit at f ≠ 1. While drafting this
  addendum we made only the rough estimate given under "What the outcome can be", by hand, and the
  binomial error rates of the decision rule (below); nothing else was computed.

- **What changes (mock generator only).** New power sets for the three metal-poor bins
  [−0.7, −0.5), [−0.5, −0.3) and [−0.3, −0.1), drawn with true errors f·e. In `mocks.observe` the
  standard-normal deviate z is multiplied by f and the catalogue error stays as it is: under
  e = r·τ, A = τ + f·r·τ·z and e = r·τ; under e = r·A, A = τ / (1 − f·r·z) and e = r·A (so
  A − τ = f·r·A·z = f·e·z). The rest of the SEL-2 generator is unchanged: r keyed by τ from the bin's
  data pass-bin pools, observed ages kept in (0, 20) by redrawing z, the S15 cut on the catalogue
  e/A, the mock parent and the mock's own term E. At f = 1 the generator is the existing one, draw
  for draw.
  - *Ladder:* f ∈ {1.2, 1.5, 2.0, 2.81}. 2.81 is f<sub>max</sub> of 2.0 (`r34.json`, `error_scale.f_max`).
    R-SEL's recomputed values (2.70 and 2.65) lie between 2.0 and 2.81, so the ladder brackets them.
    f_max is a heuristic upper value, not a supported error scale (2.0; section 7). f = 1 is
    R1-SEL-FIT itself and is not rerun.
  - *Generating models:* the primary power models (floor 0.12) of each bin and variant, as recorded
    in `r1_sel.json` (data fits at f = 1), the same at every f. The floor-0.20 power models are not
    used; among the metal-poor bins only [−0.3, −0.1) has one, and its power equalled the primary
    one in R1-SEL-FIT.
  - *No null sets, and d* is not recomputed.* The label compares power mocks with the data's d, not
    with d*, so d* enters no R1-ERR rule. Null mocks drawn from the f = 1 unimodal fits and blurred by
    f would also not be the right null for "true errors f × e_Age" (that null would be fitted at f),
    and they would cost about two thirds of the run. The reference threshold stays R1-SEL-FIT's
    d* = 0.25 (the cap; no null mock of the metal-poor bins had a valley).
  - *Fits:* every mock is fitted with f = 1 exactly as in R1-SEL-FIT (2.6). Fit (o) starts from the
    data fit plus 2 perturbations, and fit (i) from 8 data-independent starts per K. Per K the
    better-fit rule applies (tie 0.01), then BIC and the K = 5 rule. Valley and d are found on the
    0.05 Gyr grid, with the variant's own selection term (S15 term E built from the mock parent;
    term N; Full with denominator 1).
  - *Sets:* for each f, 3 variants × 3 bins × 2 mechanisms = 18 power sets; 72 sets in all, 50 mocks
    each (3,600 mocks), with no reduced fallback.
  - *Numbering and streams:* sets are numbered k = 0…71 in the loop nest f (ladder order) > variant
    (S15E, S15N, Full) > bin > mechanism (rtau, rA). Mock j of set k draws its catalogue and fit (o)
    from `default_rng([seed, 54, k, j])` and fit (i) from `default_rng([seed, 154, k, j])`, consumed
    as in 2.6. No other stream uses tags 54 and 154 (SEL-8 uses 31, R1-SEL-FIT 45, the data fits
    `[seed, 1000 + b, …]`).

- **Decision rules (fixed now).** For variant v, bin b, scale f and mechanism m, n_reach is the
  number of the 50 power mocks that have a valley and whose fitted d ≥ d<sub>data</sub>(v, b), the R1-SEL-FIT
  data d of that bin and variant (`r1_selfit.json` `variants.<v>.bins[b].d`). Mocks without a valley
  (d = 1 is a sentinel, not a dip) are not in n_reach; they are counted separately as n_novalley and
  reported. A blurred split that shows no dip at all does not reproduce the data's dip.
  *Amendment (2026-11-21, Codex review, before any R1-ERR mock):* the first draft counted mocks
  without a valley in n_reach, which would inflate it; changed to the definition above.
  - *Per bin:* "explainable at f" if n_reach / 50 ≥ 0.05 (at least 3 of 50) under at least one
    mechanism, otherwise "not explainable at f". Equivalently, at least 3 mocks have a valley and,
    among the mocks with a valley, the 3rd largest d is ≥ the data d.
  - *Why this rule and not the median.* The question is whether the data's d is consistent with an
    idealised split blurred by f, not whether it is typical of one. A one-sided 5% tail is the usual
    consistency criterion, and it mirrors the construction of d* (at most 2 of 50 null mocks pass).
    The valley-aware median rule (n_reach ≥ 25 of 50: at least half of the mocks have a valley with d ≥ data
    d) asks for typicality and would call a bin "not
    explainable" more easily, which favours the recorded label. It is reported (labels computed with
    it by the same structure) but not used. "At least one mechanism" is also the side less favourable
    to the recorded label: R1 needs power under both mechanisms, so a dip that either mechanism
    produces counts as explained.
  - *Precision (computed now from the binomial distribution, 50 mocks per mechanism, the two
    mechanisms treated as independent).* If the true fraction of mocks that have a valley with d ≥ data d is 2%
    under both mechanisms, a bin is called explainable with probability 0.15; if it is 5%, the call
    is missed with probability 0.29; at 10% it is missed with probability 0.01. "Not explainable" and
    "robust up to f = X" are therefore 50-mock estimates, not bounds; every n_reach / 50 is reported
    with its 95% Clopper–Pearson interval (for 0 of 50: 0–0.071; for 3 of 50: 0.013–0.165).
  - *E(f)* is the number of the three metal-poor bins explainable at f in S15 term E (primary). At
    f = 1, E = 0 from the R1-SEL-FIT record (every power mock d ≤ 0.073 against data d ≥ 0.410); it is
    computed from the per-mock d of `r1_selfit.json` and reported as the f = 1 row.
  - *Feasibility:* an f is "not feasible" if the generator fails (a `RuntimeError` of
    `mocks.catalogue_sel` or of the latent sampler) in one of the S15 term E power sets of that f,
    the sets used for the label. The ladder is cut there: no set at that f or a larger one is run
    after the failure, and those f values are reported as not feasible. A generator failure in a
    term N or Full set is reported for that set and does not cut the ladder; that variant's
    reported label at that f is "not evaluable at f".
  - *Label R1-ERR (exactly one of):*
    1. "not evaluable (reproduction)" if a check below fails;
    2. otherwise "not evaluable (non-finite)" if any set used for the label has a non-finite mock
       result (`selaux.nonfinite` on d, valley, k and pass_rate);
    3. otherwise "not evaluable (infeasible)" if f = 1.2 is not feasible;
    4. otherwise "sensitive at f = Y", with Y the smallest feasible ladder f where E(f) ≥ 2;
    5. otherwise "robust up to f = X", with X the largest feasible ladder f such that E(f′) = 0 for
       every feasible f′ ≤ f (X = 1 if E(1.2) = 1). It carries the qualifier "one bin explainable
       from f = Z" (Z the smallest feasible f with E(f) = 1, with the bin or bins named) when there
       is one, and "ladder ends at f = F_end" (F_end the largest feasible f) when the feasibility rule
       cuts the ladder.

    Cases 4 and 5 cover every remaining outcome, since either some feasible f has E(f) ≥ 2 or none
    has.
  - *Why two of three bins.* R1 (2.1) reads "reproduced" only with at least 3 almost-disjoint bins,
    and the metal-rich bins show no valley in the data. The recorded "not reproduced" could therefore
    turn only if all three metal-poor bins were compatible with an almost-disjoint split. "Sensitive"
    is set earlier, at two bins: each bin's call rests on one set of 50 mocks per mechanism, and two
    compatible bins already make the recorded reading insecure. The smallest f with E(f) = 3 ("all
    three bins explainable from f = W3") is reported next to the label.

- **Unchanged.** The data fits (40 starts, the 2.0 streams; they must equal `r1_sel.json`); the power
  models; the pass tables and r pools; R1-SEL-FIT's fit procedure; the valley rule; d* (R1-SEL-FIT's
  0.25); and every recorded label. R1-ERR computes no R1 verdict. The metal-rich bins are not run:
  their data show no valley, and R1-SEL-FIT's verdict does not rest on them (three metal-poor bins
  with power 1.00 already give it). The kernel stays Gaussian. The prior-shaped skewed kernel that
  T-054 lists as optional is not registered, because no specification of the shapes of XR22's age
  posteriors is available here; it stays an open question.

- **Checks (a failure makes R1-ERR "not evaluable (reproduction)", reported and investigated before
  anything else).** (a) The 9 data fits of the metal-poor bins (3 variants) equal `r1_sel.json` by
  the check of 2.6 (absolute 10⁻⁹). (b) Generator at f = 1: mock j = 0 of each of the 18 primary
  power sets of the metal-poor bins, regenerated by the new code at f = 1 on R1-SEL-FIT's streams
  (tags 31 and 45, with R1-SEL-FIT's set numbers), gives the recorded d and valley flag
  (`r1_selfit.json` `variants.<v>.bins[b].mocks.power_<mech>`, absolute 10⁻⁹).

- **Reported (no verdict).**
  - *Per set:* the 5th, 50th, 80th and 95th percentiles of the fitted d; n_reach with its 95%
    Clopper–Pearson interval; n_novalley; descriptively, the number of all mocks with d ≥ data d
    including those without a valley (n_reach + n_novalley); the fraction with a valley; the power at d* = 0.25 (a valley and d < 0.25); the K chosen; how often
    (i) was used; the number of mocks whose NLL rises with K; the mean pass rate of the mocks against
    the data's S15 fraction of the parent; the 5th, 50th and 95th percentiles of the observed ages
    (median over mocks) against the data bin's; the number of stars dropped by the redraw limit of
    `mocks.observe` (200 draws); generator failures; the time per mock.
  - *Per f:* the labels of S15 term N and Full by the same rules, next to the primary (they do not
    qualify it); the median-rule labels; and the 2.1 verdict R1 would read at f with the power at f
    against d* = 0.25.
  - *Companion data refit:* the 9 metal-poor data bins (3 variants) are refitted at each ladder f
    (`run.onedim` with f; 40 starts on the stream `default_rng([seed, 1000 + b, code, 50,
    round(100·f)])`; K = 1–4 by BIC and the K = 5 rule). Reported: d, K, valley, and whether
    d < 0.25. This shows what the data would give if the true errors were f × e_Age and the fit knew
    it. It is not decisive, because no mock calibration is done at that f.

- **What the outcome can be (stated now).** At f = 1, E = 0 (R1-SEL-FIT). The recovered d of the
  power mocks should rise with f, because the f = 1 fit leaves a residual blur of about
  √(f² − 1) × e. With e ≈ 0.8 Gyr at 10–11 Gyr (median relative error 0.075), that is about 0.5,
  0.9, 1.4 and 2.1 Gyr at f = 1.2, 1.5, 2.0 and 2.81. The gaps between the young edge (7.0 Gyr) and
  the old means are 4.7, 3.9 and 3.1 Gyr in the three bins, with an old width of 0.82 Gyr. A rough
  estimate by hand puts the recovered d below 0.37 at f ≤ 1.5 in every bin and leaves f = 2.0 and
  2.81 open, with bin [−0.3, −0.1) (the smallest gap) the first to reach. So "robust up to f = 1.5",
  "robust up to f = 2.0 / 2.81" and "sensitive at f = 2.0 / 2.81" are all foreseeable; "sensitive at
  f = 1.2 or 1.5" would contradict the estimate.
  - *Reading:* "robust up to f = X" means that XR22's idealised split, blurred by Gaussian errors up
    to X times the quoted ones (under either mechanism), does not produce the data's dips (within the
    precision above). "Sensitive at f = Y" means that R1-SEL-FIT's "not reproduced" holds only if the
    true errors are below about Y times the quoted ones. Neither shows that the split exists or that
    it does not.
  - *The generating model is "a 0.82 Gyr split blurred by f".* XR22's 0.82 Gyr width was deconvolved
    with the quoted errors. Under errors f times larger their own deconvolution would give a narrower
    old sequence, and at f ≳ 1.4 (√(f² − 1) × 0.8 Gyr ≳ 0.82 Gyr) the quoted width leaves no room for
    the added error variance, so a 0.82 Gyr intrinsic width is no longer consistent with XR22's own
    numbers. The mocks keep 0.82 Gyr at every f. That is the side less favourable to the recorded
    label: a wider old component fills the valley more easily.
  - *Plausibility of f is outside R1-ERR.* The only independent check cited here (Shariat, El-Badry
    & Bhattacharjee 2025, 11 wide pairs) finds the quoted errors consistent but does not exclude
    modest misestimates, and f_max is a heuristic upper value. At large f the mocks' observed ages
    may be wider than the data's; the reported percentiles show this, but it does not enter the rule.

- **Runtime and machine.** From R1-SEL-FIT's measured times in these bins (the overall mean of
  3.53 s per mock would give 3.5 h):

  | Sets | Sets (4 f values) | Mocks | s per mock (R1-SEL-FIT) | Hours |
  |---|---|---|---|---|
  | S15 term E power | 24 | 1,200 | 3.07 | 1.02 |
  | S15 term N power | 24 | 1,200 | 1.99 | 0.66 |
  | Full power | 24 | 1,200 | 2.39 | 0.80 |
  | Total | 72 | 3,600 | – | 2.48 |

  Larger f widens the mocks and may lengthen draws and fits; allowing up to 1.5 times gives
  2.5–3.7 h of mocks. Add the 9 data fits (about 15 min; 2.6 took about 25 min for 15), the 36
  companion refits (about 1 h) and check (b) (18 mocks, about 1 min): about 4–5 h in all. No data
  download, cache only. The run is started only on an otherwise idle machine (the R-SEL mock stage
  peaked at a 6.26 GB working set). Checkpoints per mock go to the system cache (`s010_err_mocks`),
  keyed by PARAMS and code. The SEL-8 projection rule applies with a stop at 16 h, well above the
  estimate (resuming needs the user's consent, recorded in `log.md`). Its projection groups are the
  (variant, f) pairs, so that slower sets at large f are not projected from faster ones: each group
  projects from its own first-mock times until one of its own sets has finished, then from its
  finished sets. No label is computed until every set that the rules run has its 50 mocks.

- **Reporting.** Results go to a new file `r1_err.json`, with `provenance_err.json` and
  `run_info_err.json`. `r1_sel.json` and `r1_selfit.json` are read, never written, and no recorded
  label changes. Section 5 reports R1-ERR in a new subsection after 5.2. The claim, the root tables,
  `STATUS.md` and the wiki give R1-ERR's label next to R1-SEL-FIT's as its error-scale qualifier
  ("not reproduced under the quoted errors; R1-ERR: robust up to f = X" or "sensitive at f = Y"),
  not as a correction of it.

- **Code (none exists yet).** A new part `"err"` in `PARAMS["parts"]` runs only this test, alone (it
  reads `r1_sel.json` and `r1_selfit.json`): pass tables of the metal-poor bins, their 9 data fits,
  check (b), the 72 sets and the companion refits. New PARAMS: `err_f = [1.2, 1.5, 2.0, 2.81]`,
  `err_bins = [0, 1, 2]`, `err_n_mock = 50`, `err_reach_frac = 0.05`, `err_min_bins = 2`,
  `err_seed_tag = 54`, `err_seed_tag_indep = 154`, `err_stop_h = 16`. `mocks.observe` and
  `mocks.catalogue_sel` get a keyword `f = 1.0` that scales only the deviate, and the R1-SEL-FIT
  mock function passes f through. The checkpoint key leaves out `parts` and `err_stop_h` (added to
  `selaux.NO_KEY_PARAMS`).
  - *Offline unit tests of the generator (no data):* with fixed τ and r, a large draw and no
    truncation in effect (τ and errors far from 0 and 20), (i) under e = r·τ the standard deviation
    of (A − τ)/e is f within its sampling error, and (ii) under e = r·A, at fixed τ, 1 − τ/A
    (which equals f·r·z) passes a Kolmogorov–Smirnov test against N(0, (f·r)²); (iii) at f = 1 `observe` and
    `catalogue_sel` return exactly the arrays of the current code for the same stream.

- **Amendments before any R1-ERR mock (2026-11-21)** (implementation choices, T-054; no rule above changes):
  1. *Generator failure.* A `RuntimeError` raised inside the mock's `mocks.catalogue_sel` call (which
     includes the latent sampler and the keyed r draw) is a generator failure; the mock is checkpointed
     with `gen_fail` and no d. A `RuntimeError` of the fits is not a generator failure and stops the run,
     as in R1-SEL-FIT. After a failure in an S15 term E set, no further mock of that set or of any set at
     that f or a larger one is run (mocks such sets ran before the failure are kept and reported); those
     sets leave the runtime projection. A failure in a term N or Full set does not stop that set.
  2. *Reported labels of S15 term N and Full.* An f at which the variant had a generator failure is left
     out of that variant's rules (as an infeasible f is) and named in the qualifier "not evaluable at
     f = …"; X ends there, as at a cut (X is the largest f below it with E = 0 at every smaller f), while
     Y, Z and W3 are taken over the variant's evaluable f values; the "ladder ends" qualifier follows the
     primary ladder.
  3. *Label text.* f is written as `str(float(f))` (1.0, 1.2, 1.5, 2.0, 2.81); bins as "[-0.3, -0.1)".
     The bins named after "one bin explainable from f = Z:" are all bins explainable at any feasible f
     with E(f) = 1, in bin order. "All three bins explainable from f = W3" is a separate field.
  4. *Reported items.* The d percentiles are over all mocks of a set (a mock without a valley has d = 1),
     as in R1-SEL-FIT's `per_set`, and also over the mocks with a valley. Stars dropped by the redraw
     limit are counted over every draw of the mock's catalogue call, including draws discarded after the
     parent closes. The f = 1 row counts n_reach in each variant from `r1_selfit.json`'s per-mock d with
     the same 3-of-50 rule. The 2.1 verdict "R1 would read at f" takes, for the three R1-ERR bins,
     resolvable = power at 0.25 ≥ 0.80 under both mechanisms and a valid power model, and takes the data
     d, the almost-disjoint flags and the two metal-rich bins (not run) from R1-SEL-FIT. The median rule
     uses the same "at least one mechanism" structure with n_reach ≥ 25.
  5. *Order and records.* Check (b) runs before the checkpoint folder is opened and its 18 mocks are
     not checkpointed; the 36 companion refits run after the 72 sets, are not checkpointed and are not
     in the projection; their stream uses the literal 50 as written above. With `err_n_mock` ≠ 50 (an
     exploration) no label is given, as in 2.6. The committed `PARAMS["parts"]` is `["err"]`.
- **Note after the first formal attempt (2026-11-21; no rule changes, no formal R1-ERR mock had run).** The first
  formal run, single-threaded (`OMP_NUM_THREADS`, `MKL_NUM_THREADS`, `OPENBLAS_NUM_THREADS` = 1), stopped
  at check (a) as "not evaluable (reproduction)": d and K of the 9 data fits matched, but the skew-normal
  and split-normal fits (and two K fits) differed from `r1_sel.json` by more than 10⁻⁹. Investigated as
  this section requires: an exploration with the default thread settings passed check (a) and check (b)
  (18 of 18). It then computed 10 R1-ERR power mocks (set 0 to 9, mock 0), which were not inspected, and
  was stopped; its checkpoints and output were deleted. The runs that wrote `r1_sel.json` and
  `r1_selfit.json` did not record their thread settings; that they used the default (multi-threaded)
  settings is inferred from this reproduction. The cause is inferred to be the thread count (presumably
  small floating-point differences amplified by the optimiser), not the code or the data. The formal run is therefore repeated with the default thread settings; `r1_err.json`
  now records them (`threads`, with the CPU count); every session of the run must use the same settings,
  and multi-threaded results need not be bitwise reproducible on another machine. The exploration also
  showed that an exploration wrote R1-ERR mock checkpoints into the formal folder; they now go to
  `s010_err_mocks_explore/<date>-<tag>`.

### 2.8 R1-ERRCAL (addendum 2026-11-22, T-059), pre-registered before any mock fitted with f ≠ 1

This addendum registers a calibration of R1 under enlarged age errors, with the error scale in the fit. It changes
nothing in 2.0–2.7 and no recorded label: R1, R1-SEL, R1-SEL-FIT and R1-ERR keep their labels. R1-ERRCAL gives, for
each of two error scales, the 2.1 verdict R1 would read if the true errors were f × e<sub>Age</sub> **and the fit knew it**. It
is reported next to R1-SEL-FIT and R1-ERR as a further qualifier, not as a verdict on XR22's claim.

- **Why.** R1-ERR (2.7, section 5.3) fitted every mock with f = 1. Its companion data refits, fitted with f, give
  much smaller valley depths at f = 2.0 and 2.81 (S15 term E 0.078, 0.465, 0.227 and 0.057, 0.271, 0.160; term N and
  Full below 0.25 in all three metal-poor bins at 2.81), but no mock calibration was done at those f, so they decide
  nothing. Its referee (section 6, R1-ERR point 8) named this as the most important additional test: draw the null
  and power mocks with f·e, fit them with f, and read the 2.1 verdict at each f. The referee also asked for a power
  model built from the data's fit at f and matched to the observed ages, and for a comparison of valley positions.
  **The data-matched power model is omitted:** 2.1 defines power against XR22's idealised split, and R1-ERRCAL keeps
  R1-SEL-FIT's primary power model so that "resolvable" means the same as in R1-SEL-FIT. Its direction is stated: the
  idealised split has a wide gap (young edge 7.0 Gyr, old means 10.1–11.7 Gyr), while a split shaped like the data's
  fits at f (valleys at 9.6–11 Gyr, more stars at 7–10 Gyr; R1-ERR referee point 1) would be harder to resolve, so
  keeping the idealised split makes "resolvable" easier and moves outcomes towards "not reproduced" rather than
  "undetermined". Valley positions are reported (below).

- **Seen before this addendum (disclosure).** Everything in sections 5–7 and `log.md`, in particular all R1-ERR
  results: the per-set d of every mock (fitted with f = 1), the labels, the 36 companion data refits at f = 1.2, 1.5,
  2.0, 2.81 (d, K, valley age) and the observed-age percentiles. **Not seen:** any mock fitted with f ≠ 1, any null fit
  (skew-normal or split-normal) with f ≠ 1, and any d* at f ≠ 1.

- **Scales and bins.** f ∈ {2.0, 2.81} (the two R1-ERR values at which the companion refits turned; f<sub>max</sub> = 2.81 is a
  heuristic upper value, see 2.0), in this order. The three metal-poor bins [−0.7, −0.5), [−0.5, −0.3), [−0.3, −0.1) in the three
  variants (S15 term E, primary; term N; Full), in the order S15E, S15N, Full as in R1-ERR. The metal-rich bins are
  not run (their data show no valley at f = 1; that a fit with f could create one is not tested here).

- **Data fits at f.** For each variant, bin and f: the K = 1–4 mixtures by `run.onedim` with f (40 starts on the
  stream `default_rng([seed, 1000 + b, code, 50, round(100·f)])`, R1-ERR's companion refits; K by BIC and the K = 5
  rule; `run.r1_data_refit`), which must reproduce R1-ERR's `companion_refits` d and K within 10⁻⁹ (check a); then
  the two unimodal null families (skew-normal, split-normal) fitted with f exactly as the 2.1 data fit does with f = 1
  (8 starts each: 3 deterministic + 5 seeded perturbations of the first, bounds as recorded, the variant's selection
  term), their perturbations drawn from the same stream after the mixture fits. Valley, d, valley age and the
  young-side edge (97.5th percentile of the latent mass younger than the valley) from the K fit as in 2.1.
  `run.r1_data_refit` is extended, not replaced: the mixture fits and K are computed first, exactly as now, so check
  (a) holds, and the null fits follow on the same stream.

- **Mocks.** For each (f, variant, bin): four null sets (skew-normal and split-normal at f × the two error mechanisms)
  and two power sets (the primary power model of R1-SEL-FIT, floor 0.12, as recorded in `r1_sel.json`, × the two
  mechanisms); 50 mocks each; 2 × 3 × 3 × 6 = 108 sets, 5,400 mocks. Catalogues by R1-ERR's generator with true errors
  f·e (2.7: only the deviate is scaled; the catalogue error and the S15 cut on e/A as recorded). Every mock is fitted
  **with f** (the kernels of `m0` at f), by R1-SEL-FIT's procedure (2.6: fit (o) from the data fit at f plus 2
  perturbations, fit (i) from 8 data-independent starts per K, the better-fit rule with tie 0.01, BIC, the K = 5 rule
  and the 2.1 mode-matching rule). Sets are numbered k = 0…107 in the loop nest f > variant > bin > set (null
  skew-normal e = r·τ, e = r·A, split-normal e = r·τ, e = r·A, power e = r·τ, e = r·A); mock j of set k draws its
  catalogue and fit (o) from `default_rng([seed, 59, k, j])` and fit (i) from `default_rng([seed, 159, k, j])`. Tags 59
  and 159 are used by no other stream.

- **Decision rules (fixed now), per f and variant.** d*(f) = min(0.25, q₁, …, q₄) per bin as in 2.1 (q<sub>s</sub> the 3rd
  smallest null d of set s, ties counted; 0.25 if fewer than 3 mocks of the set have a valley); a bin is resolvable if
  its power (a valley and d < d*(f)) is ≥ 0.80 under both mechanisms; almost disjoint if the data fit at f has a
  valley with d < d*(f). Verdict at f: the 2.1 rule on all five bins, with the three metal-poor bins from R1-ERRCAL
  at f and the two metal-rich bins taken from R1-SEL-FIT (resolvable or not, and not almost disjoint, as their data
  show no valley), as R1-ERR's amendment 4 does for "the 2.1 verdict R1 would read at f"; the metal-rich bins are not
  calibrated at f, which is stated with the verdict. So **"reproduced at f"** if at least three bins are resolvable, at
  least three of them almost disjoint (only the metal-poor bins can be) and the median young-side edge of the almost-
  disjoint bins lies in 6.5–9.5 Gyr; **"undetermined at f"** if fewer than three bins are resolvable; **"not
  reproduced at f"** otherwise.
  - *Label R1-ERRCAL* (S15 term E, primary): "at f = 2.0: <verdict>; at f = 2.81: <verdict>". The whole label is
    replaced by "not evaluable (reproduction)" if check (a) fails. Per f and variant, the verdict is replaced by "not
    evaluable (non-finite)" if any mock of that variant's sets at that f has a non-finite result (`selaux.nonfinite`), and by "not evaluable
    (generator)" if the generator fails (a `RuntimeError` of `mocks.catalogue_sel` or of the latent sampler) in one of
    its sets at that f; the failing mock is checkpointed with `gen_fail`, no further mock of that f and variant is run, and
    the other f is unaffected. Term N and Full give the same label, reported next to it.
  - *Reading (fixed now).* "Reproduced at f" means: if the true errors were f times the quoted ones, the data's dips,
    deconvolved with those errors, are as deep as an almost-disjoint split, and the test could see such a split.
    "Not reproduced at f" keeps R1-SEL-FIT's reading at that scale. Neither says that f is plausible; R1-ERR's
    plausibility notes (2.7) and the f_max caveat apply.

- **Reported (no verdict).** Per set: the d percentiles (5, 50, 80, 95), the fraction with a valley, q<sub>s</sub>, power at d*,
  the K chosen, how often (i) was used, the number whose NLL rises with K, the time per mock; the median valley age of
  the mocks with a valley against the data fit's valley age at f (the valley position the referee asked for); the
  null fits' parameters at f.

- **What the outcome can be (stated now).** At f = 2.0, S15 term E's bin [−0.5, −0.3) has data d = 0.465 at f, above
  any d* ≤ 0.25, so "reproduced at 2.0" is impossible in term E; "not reproduced at 2.0" if at least two of the three
  metal-poor bins stay resolvable ([−0.1, 0.1), resolvable in R1-SEL-FIT, counts as the third). At f = 2.81, term E's bin [−0.5, −0.3) has d = 0.271, also above 0.25: "reproduced at 2.81" is impossible
  in term E too, so **the primary label can only read "not reproduced" or "undetermined" at each f**. Term N and Full
  cannot read "reproduced at 2.0" either (their bin [−0.5, −0.3) has d = 0.430 and 0.421 at 2.0); at 2.81 (all three
  bins below 0.25: 0.063, 0.242, 0.145 and 0.054, 0.232, 0.142) they can read "reproduced at 2.81" only if each bin's
  d* (per bin, as in 2.1) exceeds that bin's data d: in bin [−0.5, −0.3) every q<sub>s</sub> above 0.242 / 0.232, and in the
  other two bins every q<sub>s</sub> above their data d, i.e. d* stays near its cap, the power holds and the edges fall in
  6.5–9.5 Gyr. Term E's bin [−0.7, −0.5) has its data valley at 10.975 Gyr at 2.81, at the edge of 2.1's 5–11 Gyr
  window. The open parts: deconvolving mocks with large f may create valleys in unimodal null mocks
  (lowering d*), and larger f may reduce power. Our guess: term E "not reproduced at 2.0; not reproduced at 2.81",
  term N and Full split between "reproduced" and "not reproduced" at 2.81 (if one metal-poor bin loses power or its
  d* falls below the data's d, the alternative is "not reproduced"; "undetermined" needs two bins to lose power).

- **Unchanged.** The power models (R1-SEL-FIT's primary, true d ≤ 0.02), the generator (R1-ERR's at f), the fit
  procedure (R1-SEL-FIT's, with f), the valley rule, the 2.1 verdict rule, and every recorded label. No R1 verdict at
  f = 1 is recomputed.

- **Runtime and machine.** R1-ERR's mocks took 4.01 s on average (5.76 s term E, 3.1 s term N and Full) with f = 1
  fits; R1-SEL-FIT's null mocks were slower (term E 6.55 s). Fits with f use the same kernels at a different width.
  Estimate: 5,400 mocks ≈ 6–8 h, plus the data and null fits (about 30 min), on an otherwise idle machine, with the
  default thread settings recorded as in R1-ERR (`threads`). Checkpoints per mock in the system cache
  (`s010_errcal_mocks`, explorations under `s010_errcal_mocks_explore/<date>-<tag>`), keyed by PARAMS and code; the
  SEL-8 projection rule with groups per (f, variant) and a stop at 16 h (resuming needs the user's consent). No label is
  computed until every set has its 50 mocks. Cache only, no download.

- **Reporting.** `r1_errcal.json`, `provenance_errcal.json`, `run_info_errcal.json`; `r1_sel.json`, `r1_selfit.json`
  and `r1_err.json` are read, never written. Section 5 reports R1-ERRCAL in a new subsection after 5.3; the claim, the
  root tables, `STATUS.md` and the wiki give it next to R1-SEL-FIT's and R1-ERR's labels.

- **Code (none exists yet).** A new part `"errcal"` in `PARAMS["parts"]` runs only this calibration, alone; PARAMS
  `errcal_f = [2.0, 2.81]`, `errcal_bins = [0, 1, 2]`, `errcal_n_mock = 50`, `errcal_seed_tag = 59`,
  `errcal_seed_tag_indep = 159`, `errcal_stop_h = 16`; the checkpoint key leaves out `parts` and `errcal_stop_h`.
  Offline tests: a mock fitted with f equals the model's likelihood at f; f = 1 reproduces R1-SEL-FIT's fit path; the
  set numbering and streams; the verdict rule on synthetic set results.

- **Amendments before any R1-ERRCAL mock (2026-11-22)** (implementation choices, T-059; no rule above changes):
  1. *Power models and data.* The primary power models (floor 0.12) are read from `r1_sel.json`
     (`data_fits.<variant>_<bin>.power_models.primary`); the f = 1 data fits are not rerun (R1-ERR refitted
     and checked them; JSON keeps the floats exactly). Each data fit at f must have the star count recorded
     in `r1_sel.json` for that bin and variant; a difference stops the run as a code error (no label).
  2. *Check (a).* For each f, variant and bin, d (absolute 10⁻⁹) and K of the data fit at f are compared
     with `r1_err.json` `companion_refits.<variant>.<f>` (matched by bin); a missing record counts as a
     mismatch. The mismatches are listed in `checks.data_fit_mismatches`; with any mismatch no mock is run
     and the labels of all three variants read "not evaluable (reproduction)".
  3. *Null fits at f.* The null-fit code of the 2.1 data fit is moved, unchanged, into one function
     (`run.r1_null_fits`) used by both the f = 1 fit (`r1_data_sel`) and the fit at f; at f it runs on the
     model built with f, after the K = 1–4 fits and (if K = 4 is chosen) the K = 5 fit, on the same stream.
  4. *Starts of fit (o).* The data fit at f's mixture per K (and its K = 5 fit when it chose K = 4). When the
     data fit at f did not fit K = 5, a mock's (o) K = 5 fit uses 3 starts from the mock's own data, exactly
     as R1-SEL-FIT does when its data fit had no K = 5 fit.
  5. *What "fitted with f" scales.* The model's kernel width and the selection term are computed with f·e
     (`m0.kernels` with f, as in R1-ERR's companion refits): for S15 term E the pass table is built from the
     mock parent's catalogue e/A, as in 2.6, and its terms are integrated with width f·e. The S15 cut, the
     cell compression and the catalogue error stay the quoted e (as in the generator, 2.7).
  6. *Order of the failure rules.* Per f and variant, "not evaluable (generator)" is checked first, then
     "not evaluable (non-finite)" (`selaux.nonfinite` on d, valley, k and pass_rate, the fields the rules use,
     as in 2.6 and 2.7). Mocks of a failing f and variant that ran before the failure are kept and reported.
     A set that is incomplete without a generator failure stops the evaluation with an error.
  7. *Resolvable* also needs a valid power model, as in R1-SEL-FIT (`r1_sel_bins`); every primary power model
     of the three bins is valid in `r1_sel.json`. The metal-rich bins enter the verdict with R1-SEL-FIT's
     `resolvable` (primary floor), `almost_disjoint` false and their recorded edge.
  8. *Label text.* f is written as `str(float(f))` (2.0, 2.81) and the verdict as "reproduced",
     "not reproduced" or "undetermined": "at f = 2.0: not reproduced; at f = 2.81: undetermined". With
     `errcal_n_mock` ≠ 50 (an exploration) no label is given, as in 2.6 and 2.7 (`computed_labels_not_used`).
  9. *Reported items.* Per set: the per-mock d and valley flags, d percentiles over all mocks and over mocks
     with a valley, the fraction with a valley, q_s and the pass fraction at d* (null sets), the power at d*
     (power sets), K chosen, use of (i), NLL rising with K, the mean pass rate, stars dropped by the redraw
     limit, and the mean time per mock. Valley ages: the mock fit result now also carries the valley age
     (`valley_t`, an added field that changes no number of R1-SEL-FIT or R1-ERR); per set only the median over
     mocks with a valley is stored (`median_valley_t_mocks`), next to the data fit's at f (`data_valley_t`).
     The data fits at f (d, K, valley, edge, peaks, BIC, fits per K, null parameters and convergence) are in
     `data_fits.<f>.<variant>[bin]`.
  10. *Order and records.* The 18 data fits run before any mock, are not checkpointed and are repeated on a
      resume (about 30 min). The run uses the default thread settings, recorded in `threads` as in R1-ERR.
  11. *Same mock inputs in every session (gate-1 review of the code).* The first session writes the data and null
      fits at f into the checkpoint folder (`errcal_data_fits.json`); a later session must reproduce them exactly
      (the same thread settings are required), else it stops before any mock. The power models come from
      `r1_sel.json`, the metal-rich bins' resolvable flags and edges from `r1_selfit.json`.

### 2.9 R1-ERRMM (addendum 2026-11-23, T-064), pre-registered before any mock drawn and fitted with different f

This addendum registers two checks of R1-ERRCAL (2.8, section 5.4): a null test in which the fit assumes a
larger error scale than the one the mocks were drawn with (a mismatched-f null), and a bootstrap of the data's
valley depth d at f = 2.81. It changes nothing in 2.0–2.8 and no recorded label: R1, R1-SEL, R1-SEL-FIT,
R1-ERR and R1-ERRCAL keep their labels. R1-ERRMM is reported next to R1-ERRCAL as a qualifier of its f = 2.81
verdicts, not as a verdict on XR22's claim.

- **Why.** R1-ERRCAL's referee (section 6, R1-ERRCAL points 2, 3 and 10): in 15 of the 18 data fits at f a
  component sits at the lower width bound σ = 0.10 Gyr (and in bin [−0.7, −0.5) one at the mean's upper bound,
  25 Gyr), and a narrow peak lowers d by construction. Mocks drawn and fitted with the same f cannot show whether
  a fit that assumes too large an f creates such dips. If a unimodal latent drawn with the quoted errors (or
  1.5 times them) and fitted with f = 2.81 often shows a valley as deep as the data's, the "reproduced at 2.81"
  readings of term N and Full (section 5.4) may come from the assumed f rather than the data. The referee also
  noted that the data's d has no uncertainty in the rule, while term N and Full pass by 0.008 and 0.018 in
  bin [−0.5, −0.3) and term E fails by 0.021.

- **Seen before this addendum (disclosure).** Everything in sections 5–7 and `log.md`, in particular all of
  R1-ERRCAL's results: the 18 data and null fits at f (parameters, d, K, valley ages, edges), every mock's d and
  valley flag (fitted with the f it was drawn with), including the per-mock d of its power sets (so the power
  as a function of a lower threshold could be computed, and was, by the gate-1 review of this addendum: see
  "What the outcome can be"), d*, power and the labels. **Not seen:** any mock drawn with one f and fitted with
  another (other than R1-ERR's, all fitted with f = 1), any null fit at f = 1.5, any bootstrap of the data, and
  the component parameters of any mock fit.

- **Part A: mismatched-f null.** Pairs (g, F) of the draw scale g and the fit scale F: (1.0, 2.81) and
  (1.5, 2.81), in this order. The three metal-poor bins [−0.7, −0.5), [−0.5, −0.3), [−0.3, −0.1) in the three
  variants S15E (primary), S15N, Full, in this order.
  - *Generating models.* The two unimodal null families of the variant and bin fitted **at g**: at g = 1.0 the
    null fits recorded in `r1_sel.json` (`data_fits.<variant>_<bin>.skewnorm`, `.splitnorm`; the null
    parameters behind R1-SEL-FIT's and R1-ERR's null mocks); at g = 1.5 new null fits, made by
    `run.r1_data_refit` with `nulls=True` at f = 1.5 (the K = 1–4 mixture fits of R1-ERR's companion refit at
    1.5, then the null fits on the same stream, exactly as R1-ERRCAL's data fits at f).
  - *Catalogues.* R1-ERR's generator with true errors g·e (2.7: only the deviate is scaled; the catalogue error
    and the S15 cut on e/A as recorded), under both error mechanisms.
  - *Fits.* Every mock is fitted **with F**, by R1-ERRCAL's procedure (2.8): the model built with F (kernels
    and, for term E, the selection term from the mock parent's pass table, at width F·e), fit (o) from the data
    fit at F plus 2 perturbations, fit (i) from 8 data-independent starts per K, the better-fit rule with tie
    0.01, BIC, the K = 5 rule and the 2.1 mode-matching rule. The starts of fit (o) are R1-ERRCAL's data fit at
    2.81 as recorded in `r1_errcal.json` (`data_fits["2.81"].<variant>[bin]`: `fits` with keys "1"–"4" read as
    K = 1–4, and `k5` as K = 5; all nine chose K = 4 and have a K = 5 fit); JSON keeps the floats exactly.
  - *Sets.* Per (g, F, variant, bin) four null sets (skew-normal and split-normal × e = r·τ, e = r·A), 50 mocks
    each: 2 × 3 × 3 × 4 = 72 sets, 3,600 mocks. No power sets are drawn: the power at F is R1-ERRCAL's (the
    per-mock d and valley flags of its power sets at 2.81, `r1_errcal.json` `per_set`), evaluated at the new
    threshold. This is deliberate: "resolvable" keeps R1-ERRCAL's meaning (an idealised split with true errors
    2.81·e). Power mocks drawn at g < F and fitted with F would probably be sharpened further and show equal or
    higher power, so keeping R1-ERRCAL's power can only make a bin unresolvable more easily, which matters only
    through "undetermined". Sets are numbered k = 0…71 in the loop nest pair > variant > bin > set (skew-normal
    e = r·τ, e = r·A, split-normal e = r·τ, e = r·A); mock j of set k draws its catalogue and fit (o) from
    `default_rng([seed, 64, k, j])` and fit (i) from `default_rng([seed, 164, k, j])`. Tags 64, 164, 65 and 165 are new:
    no earlier part uses them as a stream tag. Two seeds coincide with earlier streams, because numpy treats
    trailing zeros as absent: mock 0 of set 0 here and the original R1's set 64 (`default_rng([seed, 64])`), and
    part B's resample b = 0, j = 0 and the original R1's set 65 (`default_rng([seed, 65])`). The uses are
    unrelated (as for tag 59 in 2.8), so the coincidence does not matter.
  - *Recorded per mock* (added fields; no number of R1-SEL-FIT, R1-ERR or R1-ERRCAL changes): d, valley,
    valley age, young-side edge, K, how often fit (i) was used, and for the chosen K fit the number of
    components at each bound of `m0.fit_mixture`: log σ within 10⁻⁶ of ln 0.1 or of ln 10, μ within 10⁻⁶ of
    −5 or of 25 Gyr.
  - *Reported per set* (no verdict): the fraction with a valley; with a valley and d < 0.25; with a valley and
    d below the data's d at 2.81 in that bin and variant; the d percentiles (5, 50, 80, 95) over all mocks and
    over mocks with a valley; q_s; K chosen; use of fit (i); NLL rising with K; the mean pass rate; the median
    valley age of mocks with a valley; the fraction of mocks whose chosen fit has a component at σ = 0.1 Gyr,
    and at μ = 25 Gyr (and at the other two bounds); the mean time per mock. These answer the referee's
    question descriptively, including dips that the 2.1 rule (3 of 50) does not count.

- **Decision rule A (fixed now), per pair and variant.** Per bin, d*_mm = min(0.25, q₁, …, q₄) over the four
  mismatched null sets (q<sub>s</sub> the 3rd smallest d among the mocks of set s with a valley, ties counted; 0.25 if
  fewer than 3 mocks of the set have a valley), as 2.1 does for its own null sets. Resolvable: R1-ERRCAL's power
  sets at F have power (fraction with a valley and d < d*_mm) ≥ 0.80 under both mechanisms, and the power
  model is valid. Almost disjoint: R1-ERRCAL's data fit at F has a valley with d < d*_mm. The five-bin verdict
  at F is the 2.1 rule with the metal-rich bins from R1-SEL-FIT, exactly as in 2.8 (amendment 7), with d*_mm in
  place of R1-ERRCAL's d*.
  - *Label R1-ERRMM* (S15 term E, primary): "nulls drawn at f = 1.0: <verdict at 2.81>; nulls drawn at
    f = 1.5: <verdict at 2.81>", the verdict being "reproduced", "not reproduced" or "undetermined". Term N and
    Full give the same label, reported next to it. The failure rules are R1-ERRCAL's, per pair and variant: a
    generator failure (`RuntimeError` of `mocks.catalogue_sel` or of the latent sampler) gives "not evaluable
    (generator)" for that pair and variant, is checkpointed with `gen_fail`, and stops its further mocks; else
    a non-finite d, valley, k or pass_rate gives "not evaluable (non-finite)"; a set incomplete without a
    generator failure stops the evaluation with an error. If check (a) fails, the whole label (and reading B)
    is "not evaluable (reproduction)". With `errmm_n_mock` ≠ 50 (an exploration) no label is given, as in 2.8
    amendment 8.
  - *Reading A (fixed now)*, from R1-ERRCAL's verdict at 2.81 and R1-ERRMM's verdict at g:

| R1-ERRCAL at 2.81 | R1-ERRMM at g | Reading at g |
|---|---|---|
| reproduced | reproduced | **robust to an f mismatch**: unimodal latents with true errors g·e, fitted with 2.81, rarely give dips as deep as the data's |
| reproduced | not reproduced or undetermined | **f-mismatch sensitive**: such latents give dips as deep as the data's in some bin; the bins where d*_mm ≤ the data's d, and the set whose q<sub>s</sub> set d*_mm, are named |
| not reproduced | not reproduced | unchanged; the null at g adds nothing against "not reproduced" |
| not reproduced | undetermined | **power lost under the null at g**: with the mismatched threshold fewer than three bins are resolvable, so "not reproduced at 2.81" is not calibrated against that null; the bins that lost power are named |

An R1-ERRMM verdict "not evaluable (…)" gives no reading at that g. The table covers every case that can occur:
R1-ERRCAL's d*(2.81) is the cap 0.25 in all nine (variant, bin) cases, and d*_mm ≤ 0.25 by definition, so
d*_mm is never higher than R1-ERRCAL's d*; and R1-ERRCAL's 2.81 verdicts are "reproduced" (term N, Full) or
"not reproduced" (term E), never "undetermined". The rule cannot turn "not reproduced" into "reproduced": a
threshold that is equal or lower only keeps or removes almost-disjoint and resolvable bins. No reading says which f is true.

- **Part B: bootstrap of the data's d at F = 2.81.** For each metal-poor bin, B = 100 replicates, shared by the
  three variants. The bin's parent is the stars of the bin with finite Age, e<sub>Age</sub> > 0 and finite [Fe/H]
  (`run.flags` `valid`), in catalogue row order, of size n_parent; it is the same for all three variants.
  Replicate j (j = 0…99) draws `idx = rng.integers(0, n_parent, n_parent)` from `default_rng([seed, 65, b, j])`;
  the replicate's parent is those rows. Its S15 sample is the resampled stars with e<sub>Age</sub>/Age < 0.15 and
  Age > 0; for term E the pass table is rebuilt from the replicate's parent, as for a mock; Full uses the whole
  replicate parent. Each variant fits the replicate at F = 2.81 by the mock procedure above (fit (o) from the
  data fit at 2.81 plus 2 perturbations on `default_rng([seed, 65, b, j, 1 + code_v])`, fit (i) from 8
  data-independent starts on `default_rng([seed, 165, b, j, 1 + code_v])`, code_v as in `selaux.R1_CODES`), so a
  replicate costs about one mock fit per variant. The unresampled data fitted by the same procedure is
  replicate j = 100 (idx = all rows in order, no draw; its fit streams as above with j = 100). It shows how the
  cheaper procedure compares with R1-ERRCAL's 40-start data fit, and is not one of the 100. The pass rate of a
  replicate is its S15 size over n_parent (none for Full). Order: all of part A first, then part B per bin, per
  replicate j = 100, 0, 1, …, 99, per variant S15E, S15N, Full; one checkpoint per (bin, j, variant) and one
  stop clock for both parts.
  - *Caveats (stated now).* Fit (o) starts at the data's 2.81 solution, which may anchor replicates and
    understate the spread (the use of fit (i) is reported); pairing replicate j across the three bins is
    arbitrary, as the bins hold different stars; the three variants share resamples, so their differences are
    not inflated by resampling.
  - *Failures.* A `RuntimeError` of a replicate's fit (e.g. no K = 5 fit) is recorded as `fit_fail`; a
    replicate with a fit failure or a non-finite d, valley, k or pass_rate in any of the three bins is
    "failed" for that variant. If more than 5 of the 100 replicates fail for a variant, its reading B is "not
    evaluable (fits)".
  - *Recorded:* per replicate, bin and variant: d, valley, valley age, edge, K, use of fit (i), the bound counts
    and the pass rate; per (variant, bin) the 16th, 50th and 84th percentiles and the standard deviation of d
    (d = 1 without a valley) over the non-failed replicates, and the fraction with a valley and d < 0.25.
  - *Reading B (fixed now).* Replicate j's verdict at 2.81 is the 2.8 verdict with replicate j's d, valley and
    edge in each metal-poor bin, R1-ERRCAL's d*(2.81) (0.25 in all nine cases) and resolvability, and the
    metal-rich bins from R1-SEL-FIT. Per variant the fraction of the 100 replicates whose verdict equals
    R1-ERRCAL's at 2.81 is reported (a failed replicate counts as not equal); R1-ERRCAL's 2.81 verdict is
    called **stable under resampling** if that fraction is at least 0.80 and **unstable** otherwise. Both words
    are conditional on the registered fit procedure and on R1-ERRCAL's d* and resolvability, which are held fixed;
    they do not describe the uncertainty of the whole analysis. If
    replicate 100's verdict differs from R1-ERRCAL's, that is stated and the fraction is also given against
    replicate 100's verdict; if replicate 100 fails, that is stated and no fraction against it is given. With `errmm_n_boot` ≠ 100 (an exploration) no reading is given.

- **Checks.** (a) Before any mock: `r1_errcal.json` has status "evaluated" and its `params` equal the current
  PARAMS except `parts` and the `errmm_*` keys; for each variant and bin the K = 1–4 mixture fits at 1.5 made
  before the null fits reproduce R1-ERR's companion refits at 1.5 (`r1_err.json` `companion_refits.<variant>.1.5`,
  matched by bin: d within 10⁻⁹ and the same K), and each has the star count recorded in `r1_sel.json`. A
  failure stops the run before any mock and gives "not evaluable (reproduction)". The checkpoint key also
  covers the SHA-256 of the four results files read. (b) The offline tests check that a mock with g = F, the
  same D (the null parameters and fit (o) starts at F) and the same streams reproduces `run.r1_mock_errcal`'s
  result exactly.

- **What the outcome can be (stated now).** The cut-offs below are a deterministic consequence of R1-ERRCAL's
  recorded results (seen, see the disclosure), not of any R1-ERRMM result. From R1-ERRCAL's power sets at 2.81, the
  power of a bin falls below 0.80 only if d*_mm is at or below 0.013 / 0.020 / 0.075 (term E, bins
  [−0.7, −0.5) / [−0.5, −0.3) / [−0.3, −0.1)), 0.005 / 0.011 / 0.062 (term N) or 0.005 / 0.026 / 0.042 (Full).
  Term E's label reads "not reproduced" or, if two metal-poor bins lose power, "undetermined" for each g; it
  cannot read "reproduced". For term N and Full each of these cut-offs lies below the data's d in its bin, so a
  bin can lose power only where it has already stopped being almost disjoint: they read "reproduced" for a given
  g if and only if d*_mm stays above the data's d in all three metal-poor bins (about 0.0627 / 0.2419 / 0.1449
  in term N, 0.0537 / 0.2316 / 0.1422 in Full), and "not reproduced" or "undetermined" otherwise. The 2.1 rule's
  other condition, a median young-side edge of the almost-disjoint bins in 6.5–9.5 Gyr, uses the data fits' edges
  at 2.81, which R1-ERRMM does not change: with all three metal-poor bins almost disjoint the median edge is
  9.375 Gyr (term N: 9.375 / 9.775 / 9.075) and 9.325 Gyr (Full: 9.325 / 9.725 / 9.075), already inside the
  range, as recorded in R1-ERRCAL. Our guess:
  with g = 1.0 the fit at 2.81 over-deconvolves and produces valleys in some null mocks, but rarely three as deep
  as 0.24 in a set of 50, so term N and Full keep "reproduced" at g = 1.5 and possibly lose it at g = 1.0; the
  bootstrap finds the 2.81 verdicts of all three variants unstable (margins of 0.008–0.021 in d against a
  resampling spread we expect to be a few hundredths).

- **Unchanged.** The generator, the fit procedure at F, the valley rule, the 2.1 verdict rule, R1-ERRCAL's power
  sets and data fits, and every recorded label. The pair (1.0, 2.0) the referee also named is not run: no
  variant can read "reproduced" at 2.0 (bin [−0.5, −0.3) has data d 0.421–0.465 at 2.0, above any d* ≤ 0.25),
  so a mismatched null at 2.0 could only add "undetermined".

- **Runtime and machine.** R1-ERRCAL's null mocks at 2.81 took 9.36 s (term E), 3.11 s (term N) and 2.98 s
  (Full) on average, 5.15 s overall. Estimate: 3,600 mocks ≈ 5–6 h, 303 replicates × 3 variants (909 fits) ≈ 1–2 h,
  the nine fits at 1.5 about 15 min; 6.5–8.5 h in all, on an otherwise idle machine (no other study running), with the
  default thread settings recorded as in 2.8 (`threads`). R1-ERRCAL's first session was ended by Claude Code
  for lack of memory; the peak memory of the run is recorded (`selaux.peak_memory_mb`). Checkpoints per mock
  and per replicate in the system cache (`s010_errmm_mocks`, explorations under
  `s010_errmm_mocks_explore/<date>-<tag>`), keyed by PARAMS, code and the files read; the projection rule with
  groups per (pair, variant) and one group for part B, and a stop at 16 h (resuming needs the user's consent).
  The fits at 1.5 are written to the checkpoint folder by the first session and must be reproduced exactly by
  a later one, as in 2.8 amendment 11. No label is computed until every set has its 50 mocks and every bin its
  101 replicates in each variant. Cache only, no download.

- **Reporting.** `r1_errmm.json`, `provenance_errmm.json`, `run_info_errmm.json`; `r1_sel.json`,
  `r1_selfit.json`, `r1_err.json` and `r1_errcal.json` are read, never written. Section 5 reports R1-ERRMM in a
  new subsection after 5.4; the claim, the root tables, `STATUS.md` and the wiki give it next to R1-ERRCAL's
  labels.

- **Code (none exists yet).** A new part `"errmm"` in `PARAMS["parts"]` runs only this check, alone; PARAMS
  `errmm_pairs = [[1.0, 2.81], [1.5, 2.81]]`, `errmm_bins = [0, 1, 2]`, `errmm_n_mock = 50`,
  `errmm_seed_tag = 64`, `errmm_seed_tag_indep = 164`, `errmm_n_boot = 100`, `errmm_boot_f = 2.81`,
  `errmm_boot_tag = 65`, `errmm_boot_tag_indep = 165`, `errmm_boot_max_fail = 5`, `errmm_stop_h = 16`; the
  checkpoint key leaves out `parts` and `errmm_stop_h`. Offline tests: a mock with g = F equals
  `run.r1_mock_errcal`'s; the bound counts on a constructed fit; the set numbering and streams; the resampling
  (size, parent, S15 cut, pass table, replicate 100); decision rule A, reading A and reading B on synthetic
  results.

### 2.10 R1-FLOOR (addendum 2026-11-29, T-067 step 1), pre-registered before any refit with a raised width floor

This addendum registers a refit of R1-ERRCAL's nine data fits at f = 2.81 with the lower bound on the
components' widths raised from σ = 0.1 Gyr to 0.2 and 0.3 Gyr. It changes nothing in 2.0–2.9 and no recorded
label: R1, R1-SEL, R1-SEL-FIT, R1-ERR, R1-ERRCAL and R1-ERRMM keep their labels. R1-FLOOR is reported next to
R1-ERRCAL and R1-ERRMM as a qualifier of the f = 2.81 verdicts, not as a verdict on XR22's claim. It is step 1
of T-067; step 2 (a null with a sharp-edged unimodal latent, matched to the data) will be registered
separately.

- **Why.** R1-ERRMM's referee (section 6, R1-ERRMM points 1 and 11): in all nine data fits at 2.81 the "old"
  component sits at the width floor σ = 0.10 Gyr, as it does in 96–100% of the bootstrap replicates, but only in
  0–32% of the mismatched-f null mocks; the valley may exist because the old ridge collapses to a near-delta at
  a fit bound, not because the latent has a gap. If raising the floor removes the dips, term N's and Full's
  "reproduced at 2.81" rests on the floor, a fit bound rather than a physical scale.

- **Seen before this addendum (disclosure).** Everything in sections 5–7 and `log.md`, in particular all of
  R1-ERRCAL's and R1-ERRMM's results, and the referee's illustration (R1-ERRMM referee point 1): widening only
  the floor component in the recorded 2.81 fits, **without refitting**, gave in bin [−0.5, −0.3) d = 0.293
  (S15N) and 0.282 (Full) at σ = 0.2 Gyr and about 0.41 at σ = 0.5 Gyr, and in bin [−0.3, −0.1) d = 0.26–0.51
  for σ = 0.3–0.5 Gyr. A refit can only lower the NLL relative to that widened-but-not-refitted mixture, and may
  move other components and rebuild the dip, so the illustration is not a bound on the refit's d in either
  direction. **Not seen:** any fit with a width floor other than 0.1 Gyr.

- **Fits.** For each floor s ∈ {0.2, 0.3} Gyr (in this order), variant (S15E, primary; S15N; Full, in this
  order) and metal-poor bin ([−0.7, −0.5), [−0.5, −0.3), [−0.3, −0.1)): the data fit at F = 2.81 exactly as
  R1-ERRCAL's (`run.r1_data_refit` with f = 2.81, i.e. R1-ERR's companion refit: the variant's sample and
  selection term, 40 starts per K on the stream `default_rng([seed, 1000 + b, code, 50, 281])`, K = 1–4 by BIC,
  the K = 5 rule and the 2.1 mode-matching rule), with **only** the lower bound of every component's log σ in
  `m0.fit_mixture` changed from ln 0.1 to ln s, in all K = 1–4 fits and in the K = 5 fit. The starts are drawn
  from the same stream as at 0.1 and clipped to the new bounds (as `fit_mixture` already clips every start);
  the starts put log σ near ln 1.5 with small perturbations, so clipping at ln 0.3 would need a draw about 5σ
  below its centre and the starts are in practice identical. The two fits therefore differ only through the
  bound. No null fit, no mock and no power set is refitted. 18 fits.

- **Threshold and power (held fixed; why).** The bin rule uses d* = 0.25, the cap of 2.1, which is R1-ERRCAL's
  d*(2.81) in all nine (variant, bin) cases, and R1-ERRCAL's resolvability at 2.81 (all three metal-poor bins
  resolvable in every variant, power 0.90–1.00); the metal-rich bins come from R1-SEL-FIT, as in 2.8 amendment
  7. Null and power mocks at the new floors are not refitted in step 1. The argument: d* ≤ 0.25 by definition,
  so a bin whose refit d is ≥ 0.25 (or that has no valley) cannot be almost disjoint at any d* the mocks could
  give; and a "reproduced" verdict needs at least three almost-disjoint bins, i.e. all three metal-poor bins, so
  a lower d* or a lower power at the new floor could only remove bins, never add one. **The loss of
  "reproduced" is therefore decided by the data refit alone; whether the result would then read "not
  reproduced" or "undetermined" is not**, because power at the new floor is not computed (R1-ERR once lost bin
  power to 0.00–0.28 at large f). A change towards "reproduced", or "reproduced" kept, uses the most lenient
  threshold and an uncalibrated power, and is labelled as such. Computed with the held-fixed resolvability,
  "undetermined" does not occur, but only by construction.

- **Decision rule (fixed now), per floor and variant.** Per bin: almost disjoint at s if the refit at s has a
  valley with d < 0.25. Young-side edge (needed only for almost-disjoint bins): the 97.5th percentile of the
  refit's latent mass younger than its valley, as in 2.1. Verdict at s: the 2.1 rule on the five bins with the
  held-fixed resolvability, i.e. "reproduced" if at least three bins are almost disjoint (only metal-poor bins
  can be) and the median edge of the almost-disjoint bins lies in 6.5–9.5 Gyr, else "not reproduced".
  - *Label R1-FLOOR* (S15 term E, primary): "floor 0.2 Gyr: <L>; floor 0.3 Gyr: <L>", where "unchanged" and
    "changes" are relative to the original R1-ERRCAL verdict at 2.81 (not to the other floor) and <L> is one of:
    "verdict at 2.81 unchanged (reproduced; uncalibrated: d* and power at this floor not computed)";
    "verdict at 2.81 unchanged (not reproduced, or undetermined: power at this floor not computed)";
    "no longer reproduced (not reproduced, or undetermined: power at this floor not computed)";
    "changes to reproduced (uncalibrated: d* and power at this floor not computed)". Term N and Full give the
    same label, reported next to it.
  - *Failures.* A `RuntimeError`, a non-finite d or K, or, when the refit has a valley, a non-finite valley age
    or edge, in any of the variant's three refits at s gives "not evaluable (fit failure)" for that floor and
    variant; the other floor and variants are unaffected. A refit without a valley (d = 1, no valley age, no
    edge) is valid: that bin is not almost disjoint. If check (a) fails, the whole label is "not evaluable
    (reproduction)".
  - *Reading (fixed now)*, from R1-ERRCAL's verdict at 2.81 and R1-FLOOR's verdicts at 0.2 and 0.3:

| R1-ERRCAL at 2.81 | R1-FLOOR at 0.2 / 0.3 | Reading |
|---|---|---|
| reproduced | reproduced / reproduced | **not floor-driven up to 0.3 Gyr**: the dips survive a floor three times wider; a necessary condition only, since d* and power at these floors are not calibrated |
| reproduced | no longer / no longer | **rests on the width floor**: with the narrowest allowed width doubled, the dips are no longer almost disjoint in at least one bin, or the median edge leaves 6.5–9.5 Gyr; the bins are named (the loss of "reproduced" is decided by the data alone; "not reproduced" vs "undetermined" is not) |
| reproduced | reproduced / no longer | **rests on the floor between 0.2 and 0.3 Gyr**; the bins are named |
| reproduced | no longer / reproduced | **floor-sensitive, non-monotone**; reported with the bins and fits |
| not reproduced | not reproduced / not reproduced | unchanged |
| not reproduced | reproduced at either floor (whatever the other floor gives, mixed floors included) | **uncalibrated change**: the dips get deeper at a wider floor; not a verdict without nulls at that floor |

  If one floor is "not evaluable", the reading uses the other floor s alone: R1-ERRCAL "reproduced" and "no
  longer reproduced" at s: **rests on the floor up to s**; "reproduced" at s: **not floor-driven up to s
  (uncalibrated)**; R1-ERRCAL "not reproduced": "unchanged" or "uncalibrated change" as in the table. If both
  floors are "not evaluable", there is no reading. Any bin whose chosen K or K = 5 cap status changed between
  the fit at 0.1 and the refit at s is named with the reading. No reading says which floor or which f is true.

- **Reported (no verdict).** Per refit: d and Δd (the refit's d minus the fit at 0.1), valley, valley age, edge,
  peaks, K chosen, BIC per K, the chosen fit's components (μ, σ, weight), the number of components at each bound
  (log σ within 10⁻⁶ of ln s or of ln 10, μ within 10⁻⁶ of −5 or of 25 Gyr), whether each K fit converged, the
  wall time of the fit, the NLL of the chosen K fit together with the NLL of the same K at 0.1 (same-K ΔNLL:
  the likelihood cost of the wider floor), and the K selected at 0.1 with the NLL difference against that
  baseline fit (which may have a different K). The same-K ΔNLL should be ≥ 0, as the bound only shrinks the parameter space; a
  value below −10⁻⁶ is reported and flagged as a local optimum of one of the two fits, without changing any
  label. Where a bin's d at s crosses 0.25 (relative to the fit at 0.1) with
  |d<sub>s</sub> − 0.25| < (p84 − p16)/2, p16 and p84 from `r1_errmm.json` `bootstrap.<variant>.bins[i].d_pct_16_50_84` (the
  bootstrap of that bin and variant at the 0.1 floor), this is stated (reporting only); if p84 = 1 (replicates
  without a valley), this is stated instead of a range. Per variant and floor: the verdict, the almost-disjoint bins
  and the median edge.

- **Check (a).** Before the refits, the nine fits are run through the new code path with the floor at its
  default 0.1 Gyr (the bound is `np.log(0.1)` exactly, as now) and must reproduce R1-ERRCAL's
  `data_fits["2.81"].<variant>[bin]`: d (absolute 10⁻⁹), K, valley age and edge (exactly), the fitted
  parameters of the chosen K (absolute 10⁻⁶), and per variant R1-ERRCAL's verdict at 2.81. The run uses the same
  thread settings as recorded in `r1_errcal.json` (`threads`: all null, i.e. the defaults). `r1_errcal.json`
  must have status "evaluated" and `params` equal to the current PARAMS except `parts` and the `errmm_*` and
  `floor_*` keys. A failure gives "not evaluable (reproduction)" and no refit at a raised floor is run.

- **What the outcome can be (stated now).** R1-ERRCAL at 2.81: term E "not reproduced" (bin [−0.5, −0.3) d =
  0.271 ≥ 0.25, so only two metal-poor bins are almost disjoint); term N and Full "reproduced" (all three
  metal-poor bins almost disjoint, median edges 9.375 and 9.325 Gyr). The referee's illustration suggests that
  bin [−0.5, −0.3) moves above 0.25 at σ = 0.2 Gyr in term N and Full, but a refit can move other components
  and change K, so the refit may differ from the illustration in either direction. A wider floor also widens
  the young component's peak, which can move the edge; an edge above 9.5 Gyr alone removes "reproduced". Our
  guess: term N and Full read "no longer reproduced" at both floors ("rests on the width floor"); term E
  "verdict at 2.81 unchanged".

- **Unchanged.** The likelihood, the selection terms, the starts and streams, the valley rule, the 2.1 verdict
  rule, R1-ERRCAL's d* and power sets, and every recorded label. The floor of the original R1 (f = 1) fits is not
  changed.

- **Runtime and machine.** An earlier estimate put R1-ERRCAL's 18 data and null fits at about 30 min (2.8
  amendment 10; not timed separately). The nine mixture fits of check (a) plus the 18 refits (no null fits) are
  estimated at 20–45 min on one machine with no other study running, default thread settings recorded
  (`threads`); each fit's wall time is recorded in `r1_floor.json`. No checkpoints: an interrupted run is simply
  rerun. Cache only, no download.

- **Reporting.** `r1_floor.json`, `provenance_floor.json`, `run_info_floor.json` (record suffix `_floor`);
  `r1_sel.json`, `r1_selfit.json`, `r1_err.json`, `r1_errcal.json` and `r1_errmm.json` are read, never written.
  Private fields (the fits' `_p`, `_starts` and latent densities) are not saved. Section 5 reports R1-FLOOR in a
  new subsection after 5.5; the claim, the root tables, `STATUS.md` and the wiki give it next to R1-ERRCAL's and
  R1-ERRMM's labels.

- **Code (none exists yet).** A new part `"floor"` in `PARAMS["parts"]` runs only this refit, alone: it is added
  to `main()`'s allowed parts and to the run-alone checks; PARAMS `floor_sigma = [0.2, 0.3]`, `floor_bins =
  [0, 1, 2]`, `floor_f = 2.81`; the committed default of `parts` stays `["err"]`. `m0.fit_mixture` (and the model
  it belongs to) gains an optional width floor whose default 0.1 Gyr gives the bound `np.log(0.1)` exactly, so
  every existing fit is unchanged; `run.mixture_bounds` gains the same floor parameter (default 0.1), so
  R1-ERRMM's bound counts are unchanged. The params check of check (a) generalises `errmm_params_ok` (or a twin)
  to leave out `floor_*` too. Offline tests: the default bounds are bit-identical to the current ones and the
  default floor reproduces an existing fit exactly; a raised floor clips starts and keeps every fitted σ ≥ s;
  the bound counts at a floor; a refit without a valley is valid and not almost disjoint; the decision rule,
  labels and readings (including the single-floor cases) on synthetic refits.

### 2.11 R1-FLOOR2 (addendum 2026-11-29, T-067 step 2), pre-registered before any of these simulations

This addendum registers two simulation checks of what R1-FLOOR (2.10, section 5.6) left open: whether the data's
dips at f = 2.81 can come from over-deconvolving a latent that is gap-free across the valley region and has a sharp
old edge (part A), and whether the
data prefer a narrow old component beyond what a fit collapsing onto the width floor produces by itself (part B,
the R1-FLOOR referee's test (e)). It changes nothing in 2.0–2.10 and no recorded label: R1, R1-SEL, R1-SEL-FIT,
R1-ERR, R1-ERRCAL, R1-ERRMM and R1-FLOOR keep their labels. R1-FLOOR2 is reported next to them as a qualifier of
the f = 2.81 verdicts, not as a verdict on XR22's claim.

- **Why.** R1-ERRMM's referee (points 1, 11): the mismatched-f nulls are smooth and never contain a sharp old edge,
  which over-deconvolution could turn into a narrow spike with a trough beside it. R1-FLOOR's referee (points b1,
  b3, e): all 27 fits sit at the K = 4 cap and the recorded K = 5 fits keep the deciding dip without a floor
  component, so the data cannot yet separate a collapse onto the fit bound from a narrow real population; a
  parametric-bootstrap likelihood-ratio test between a wide and a narrow truth would.

- **Seen before this addendum (disclosure).** Everything in sections 5–7 and `log.md`, in particular all of
  R1-ERRCAL's, R1-ERRMM's and R1-FLOOR's results: R1-FLOOR's refits at floors 0.2 and 0.3 (d, K, components and
  their K = 5 parameters `k5_fit`) and their same-K ΔNLL; the K = 5 fits at floor 0.1 in `r1_errcal.json`, whose
  widths in bin [−0.5, −0.3) are all above 0.26 Gyr, i.e. nearly feasible at a 0.3 Gyr floor, and their d (0.176 /
  0.145 / 0.131, terms E / N / Full; referee) and the K = 5 d at the raised floors (0.177 / 0.145 / 0.130 at 0.2,
  0.172 / 0.140 / 0.128 at 0.3; ours); the referee's crossing floors and no-filter d values; R1-ERRMM's bootstrap; and, through the review of this
  addendum, the fill and cliff masses of the sharp-edged latents in the deciding bin [−0.5, −0.3) (fill about
  0.33–0.35, cliff about 0.13).
  The data's same-K ΔNLL at 0.3 (T4 below, all components floored) is known: bin [−0.5, −0.3) 9.716 / 13.653 /
  14.031, bin [−0.3, −0.1) 18.273 / 20.576 / 20.048 (terms E / N / Full). Because the K = 5 parameters were seen,
  a statistic that allows K = 5 can be anticipated to be much smaller than T4; the primary statistic below
  (allowing K = 5) was chosen with that knowledge. **Not seen:** any mock of this addendum, the NLL of any
  recorded K = 5 fit, any fit with the floor raised on the old side only, and the data's statistics of part B
  computed by its procedure.

- **Part A: a gap-free sharp-edge null.** It tests "no dip between the valley's flanking peaks", not global
  unimodality: features outside the valley region (for example the young peak at 2.5–2.8 Gyr) are kept as in the
  floor-0.3 refit, because forcing global unimodality would flatten them and make the null meaningless (decided
  2026-11-29 under the user's delegation, see the log). Bins [−0.7, −0.5), [−0.5, −0.3), [−0.3, −0.1) (in this order); variants
  S15E (primary), S15N, Full (in this order); draw scales g ∈ {1.0, 1.5} (in this order); fit scale F = 2.81.
  - *Construction of the latent, per variant and bin.* Start from R1-FLOOR's refit at floor 0.3 (its K = 4 mixture,
    rebuilt from `r1_floor.json` components by the likelihood's convention, `m0.mix_unpack`; every component,
    the old ridge included, has σ ≥ 0.3 Gyr), as cell masses p_j on the study grid (0.05 Gyr cells, 0–20 Gyr,
    `m0.mix_cells`). Let t_v be its valley age (recorded), and t_l and t_r the raw cell maxima (p_{j−1} ≤ p_j >
    p_{j+1}) nearest below and above t_v (the valley's two flanking peaks). The sharp-edged latent is
    p^s_j = p_j for t_j < t_l; p^s_j = max_{t_l ≤ t_i ≤ t_j} p_i (the running maximum, the gap filled to a
    non-decreasing density) for t_l ≤ t_j ≤ t_r; p^s_j = 0 for t_j > t_r (the cliff); then normalised to 1. It has
    no valley between the flanking peaks and a sharp edge at the old ridge; it keeps the young side.
  - *Match to the data (pre-registered threshold).* Reported per variant and bin: the mass the fill adds (before
    normalisation), the mass the cliff removes, and ΔNLL_match = NLL of the data under p^s at F = 2.81 (the
    variant's model, kernels and selection term) minus the NLL of the floor-0.3 refit. **If ΔNLL_match > 10, the
    null is "not matched to the data" and part A gives no reading for that variant and bin.** X = 10 is an explicitly
    heuristic matching cutoff, not a calibrated test: it is about the smallest cost the data put on widening the
    old ridge at all (T4 = 9.7–20.6, section 5.6), and a null fitting the data worse than that is not treated as a
    matched alternative.
  - *Mocks.* Latent ages drawn from p^s by cell (probability p^s<sub>j</sub>), then uniformly within the 0.05 Gyr cell;
    catalogues by R1-ERR's generator with true errors g·e under both error mechanisms (e = r·τ, the single
    mechanism of label A, as in part B; e = r·A, reported only), the
    variant's S15 cut and selection term and the bin's star count, as in R1-ERRMM part A. Each mock is fitted at
    F = 2.81 by R1-ERRMM's procedure (floor 0.1; fit (o) from R1-ERRCAL's data fit at 2.81 plus 2 perturbations,
    fit (i) from 8 data-independent starts per K, the better-fit rule with tie 0.01, K = 1–4 by BIC, the K = 5 rule
    and the 2.1 mode-matching rule). *Anchoring caveat:* fit (o) starts from the data fit, which has the valley; a
    mock without a gap may be drawn towards it from those starts; fit (i) limits this and its use is reported.
    Sets per (g, variant, bin, mechanism): 2 × 3 × 3 × 2 = 36 sets of n_A mocks. Set k (loop nest g > variant >
    bin > mechanism) mock j draws its catalogue and then its fit (o) perturbations from
    `default_rng([seed, 67, k, j])` (in that order), and its fit (i) starts from `default_rng([seed, 167, k, j])`.
  - *Matched control (reported, no label).* The same sharp-edged latents drawn with g = F = 2.81 and fitted at
    2.81 (mechanism e = r·τ only): 3 × 3 = 9 sets of n_A mocks, numbered k = 36…44 after part A's sets in the order
    variant > bin, same streams. It shows what the fit procedure does with a sharp edge when the error scale is
    right, separating that from over-deconvolution (g < F).
  - *Recorded per mock:* d, valley, valley age, edge, K, use of fit (i), the bound counts (σ at the 0.1 floor, μ at
    25 Gyr). *Per set:* the fraction with a component at the σ floor; with a valley and d < 0.25; with a valley and
    d ≤ the data's d at 2.81 (R1-ERRCAL's, floor 0.1) in that bin and variant; the number with a valley age within
    0.5 Gyr of the data's (R1-ERRCAL's valley age); q_s (the 3rd smallest d of mocks with a valley, as in 2.1); the
    time per mock.
  - *Label A (fixed now), per (g, variant, bin).* "the gap-free sharp-edge null reproduces the data's dip" if in its e = r·τ
    set (the single pre-specified mechanism; the e = r·A set is reported only) at least m mocks have a valley with d ≤ the data's d (m = 3 with n_A = 50, m = 2 with
    n_A = 30; when q_s exists, i.e. at least 3 mocks have a valley, this is equivalent to q_s ≤ the data's d;
    q_s is undefined otherwise and only the count rule applies), else "the gap-free sharp-edge null does not reproduce the
    data's dip". *Threshold:* 3 of 50 (2 of 30) is 2.1's own null convention (d* is the 3rd smallest null d per set, about
    5%), so "reproduces" means the data's dip would fail 2.1's rule against this null. A 0.10 rate would demand twice what 2.1 tolerates and is not
    used. *Failures, in this order, per (g, variant, bin), in the e = r·τ set:* a generator failure (`RuntimeError` of the catalogue
    or latent sampler) gives "not evaluable (generator)" and stops its further mocks; a non-finite d, valley, k or
    pass rate gives "not evaluable (non-finite)". *Clarification (2026-11-29, before any run):* an e = r·τ set with fewer than n_A mocks and no generator
    failure gives "not evaluable (incomplete)", a defensive guard. These take precedence over the label. With n_A not in {50, 30} (this takes precedence over the not-evaluable outcomes)
    no label is given.
  - *Reading A (fixed now), for the deciding bin [−0.5, −0.3) of term N and Full, per variant.* If the null is
    "not matched to the data": no reading. Else "reproduces" at some g → **the deciding dip is what
    over-deconvolving this gap-free sharp-edge latent gives at that g**, so that variant's "reproduced at 2.81" is
    not evidence for a gap; "does not reproduce" at both g → **this gap-free sharp-edge latent does not produce
    the dip** (no dip between the flanking peaks is needed to explain it). If one g is "not evaluable", the reading uses the other g and says so; if term N and Full read
    differently, both readings are reported and the summary says the result is mixed. Other bins and term E are
    reported without a reading.

- **Part B: a parametric-bootstrap likelihood-ratio test of the width floor.** Bins [−0.5, −0.3) and
  [−0.3, −0.1); variants S15E, S15N, Full; F = 2.81.
  - *Three fit stages, identical for the data and every mock.* Each stage fits K = 1–5 (K = 5 always), with fit
    (o) from the recorded data fits named below plus 2 perturbations and fit (i) from 8 data-independent starts
    per K; each stage's NLL for a K is the minimum over all its starts (the better-fit tie rule is not used here); for K = 5 the starts also include the stage's best K = 4 solution embedded with a
    fifth component (μ at the bin's median observed age, σ = 1 Gyr, logit −12). Stage 1, **floor 0.3 on all
    components** (fit (o) from R1-FLOOR's floor-0.3 refit and `k5_fit`; for K = 1–3 from R1-ERRCAL's fits clipped
    to the bound). Stage 2, **floor 0.3 on the old side only**, with the split built into the bounds: in each start,
    a component whose start mean exceeds t_v (the valley age of R1-ERRCAL's data fit at 2.81 for that variant and
    bin) is assigned "old" and bounded to μ ∈ [t_v, 25] Gyr and log σ ≥ ln 0.3; the others are "young", bounded to
    μ ∈ [−5, t_v] and log σ ≥ ln 0.1. A component therefore cannot cross t_v. Its starts: fit (o) from R1-FLOOR's
    floor-0.3 refit and `k5_fit`, each under its own assignment, plus 2 perturbations; stage 1's best solution for
    each K (warm start), under its own assignment; and the 8 data-independent starts. K = 1–3 use whatever starts
    exist, all-young ones included, and never fail for this reason. For K ∈ {4, 5} at least one start must have
    an old-assigned component (stage 1's warm start supplies one whenever any of its means exceeds t_v); if K = 4
    or K = 5 has none, stage 2 counts as failed for that mock (or, for the data, see check (a)). Stage 3, **floor 0.1** (fit (o) from R1-ERRCAL's fits and `k5`); its starts include stage 2's best
    solution for each K. The stages nest: stage 1's solution is feasible in stage 2 under its own assignment (its old
    components have σ ≥ 0.3 Gyr and means above t_v, its young ones means at or below t_v), and every stage-2 set
    lies inside stage 3's bounds; with each stage starting from the previous solution and taking the minimum over
    its starts, NLL(stage 3) ≤ NLL(stage 2) ≤ NLL(stage 1) up to the optimiser. Negative statistics are not assumed
    impossible: the optimiser can miss, so the mocks' statistics below −10⁻⁶ are counted and reported (and a data
    statistic below −10⁻⁶ gives "not evaluable (data fits)", check (a)).
  - *Implementation clarification (2026-11-29, before any run).* Stage 2's fit (o) starts for K = 1–3, which the text
    above leaves open, are R1-ERRCAL's fits (as in stage 1), each under its own assignment.
  - *Statistics.* With NLL*(stage) = min over K ∈ {4, 5}: **T5_old = NLL*(stage 2) − NLL*(stage 3)** (primary:
    the cost of widening only the old side, K = 5 allowed); T5_all = NLL*(stage 1) − NLL*(stage 3) (secondary);
    T4_all = NLL_4(stage 1) − NLL_4(stage 3) (secondary, the R1-FLOOR statistic). For the data, all three are
    computed by exactly this procedure (stage m ∈ {1, 2, 3}: fit (o) perturbations from
    `default_rng([seed, 69, b, code_v, m])`, fit (i) starts from `default_rng([seed, 169, b, code_v, m])`, code_v as in
    `selaux.R1_CODES`); the recorded-fit values (T4 from `r1_floor.json`, and the NLL of the recorded K = 5 fits
    evaluated by the likelihood) are reported next to them.
  - *Truths, per variant and bin.* Wide: the data's best stage-2 fit (the better by BIC of K = 4 and K = 5).
    Narrow: the data's best stage-3 fit (likewise). The choice is made at run time and recorded; the recorded fits
    (R1-FLOOR's floor-0.3 refit and `k5_fit`, R1-ERRCAL's fit and `k5`) are reported next to them as an
    alternative, not simulated.
  - *Mocks.* n<sub>B</sub> per truth, variant and bin (2 × 3 × 2 × n<sub>B</sub>; 600 with n<sub>B</sub> = 50). Latent ages from the truth
    mixture (truncated to [0, 20] as in the model), catalogues by R1-ERR's generator with true errors 2.81·e (the
    model the test is about), mechanism e = r·τ only (to keep the runtime), the variant's cut, selection term and
    star count. Set k (loop nest truth wide > narrow, variant, bin) mock j draws its catalogue from
    `default_rng([seed, 68, k, j])`; stage m's (m ∈ {1, 2, 3}) fit (o) perturbations from `default_rng([seed, 68, k, j, m])`
    and its fit (i) starts from `default_rng([seed, 168, k, j, m])` (separate streams per stage).
  - *Rule B (fixed now), per variant and bin, on T5_old.* Let n<sub>w</sub> and n<sub>n</sub> be the wide- and narrow-truth mocks whose
    three stages all succeeded. p = (1 + #{wide mocks with T5_old ≥ T5_old,data}) / (n_w + 1) (one-sided). Power =
    the fraction of narrow mocks j whose own p_j = (1 + #{wide mocks with T5_old ≥ T_j}) / (n_w + 1) is below
    0.05. Labels, in this order: (0) no label at all if n_B is not in {50, 30} (this takes precedence over every
    outcome, the not-evaluable ones included); (1) **"not evaluable (data fits)"** if the data's stages failed or a data statistic is
    below −10⁻⁶ (check (a)), **"not evaluable (generator)"** if a set has a generator failure, **"not
    evaluable (fits)"** if a set has more than 5 mocks with a failed stage (`RuntimeError` or a non-finite NLL;
    failed mocks are recorded and left out); (2) **"the data prefer a
    narrow component beyond floor collapse"** if p < 0.05; (3) **"undetermined (power)"** if power < 0.80 (2.1's
    `power_needed`); (4) **"consistent with floor collapse"** otherwise. T5_all and T4_all are reported with the
    same p and power, without labels. The smallest attainable p is 1/(n_w + 1) (about 0.02 with 50, 0.03 with 30).
  - *Recorded:* per mock T5_old, T5_all, T4_all, the chosen K and d at each stage (2.1 rule on the K-by-BIC fit
    with the K = 5 rule), the bound counts, and a "pinned" flag for the stage-2 best fit when a young component
    sits within 10⁻⁶ of μ = t_v with σ < `floor2_floor_wide` (0.3 Gyr) (an old population squeezed onto the young side of the split); the
    pinned rate is reported for the data, the wide set and the narrow set; per set the fraction of mocks whose stage-3 fit
    has a component at the 0.1 floor and a valley with d < 0.25 ("collapse that makes a dip").
  - *Reading B (fixed now), bin [−0.5, −0.3) of term N and Full.* Any "not evaluable (…)" label (data fits,
    generator, fits) or no label gives no reading. "Prefer a narrow component" → the data's fit
    gains more from a narrow old component than collapse onto the floor gives when the truth is wide, so the dip is
    not explained by floor collapse alone and R1-FLOOR's "rests on the width floor" describes the K = 4 rule
    rather than the data. "Consistent with floor collapse" (with power ≥ 0.80) → a wide old component explains the
    data as well as a narrow one, so the 2.81 "reproduced" of term N and Full rests on the old-side floor. "Undetermined
    (power)" → the test cannot tell the two truths apart at this sample size. The reading concerns only the width
    of the old side; the young side keeps the 0.1 floor in the primary statistic. If the data's stage-2 fit is
    pinned, the reading says so: part of the old population then sits at the split as a narrow young component, and
    T5_old understates the cost of widening it.

- **Checks.** (a) Before any mock: `r1_errcal.json` and `r1_floor.json` have status "evaluated"; their params equal
  the current PARAMS except `parts` and the `errmm_*`, `floor_*` and `floor2_*` keys, and `r1_floor.json`'s
  `floor_*` params equal the current ones; the K = 4 fits rebuilt from the recorded components (and R1-ERRCAL's
  `fits["4"]`) re-evaluated by the likelihood reproduce the recorded `nll` at both floors (absolute 10⁻⁶); every
  sharp-edged latent is non-decreasing on [t<sub>l</sub>, t<sub>r</sub>], zero beyond t<sub>r</sub> and normalised (10⁻¹²). A failure gives "not
  evaluable (reproduction)" for both parts and no mock is run. Then, still before any mock, the data's three stages
  of part B run for every (variant, bin) and their truths are written to the checkpoint folder; a resumed session
  must reproduce them exactly before any further mock. A failed data stage, or a data statistic below −10⁻⁶, gives
  "not evaluable (data fits)" for that (variant, bin), and no part B mock is run for it. (b) Offline tests: the construction on a
  constructed mixture; part A with p^s equal to a mixture's cell masses and g = F follows `run.r1_mock_errcal`'s
  fit path for the same catalogue; part B's stages give T ≥ 0 on synthetic data and the per-component bounds;
  the streams and set numbering; rules A and B, their precedence and the n ∈ {50, 30} handling on synthetic sets.

- **What the outcome can be (stated now).** Part A: in term E's bin [−0.5, −0.3) the data's d (0.271) exceeds 0.25,
  so "reproduces" there is easy and uninformative; for term N and Full (0.242, 0.232) it needs m mocks of a set
  with a dip at least that deep from a latent with no gap between the flanking peaks. With a fill of about
  0.33–0.35 and a cliff of about 0.13 in the deciding bin (seen through review), ΔNLL_match will probably exceed
  10 there, so part A will probably give "no reading" in that bin. Part B: allowing K = 5 and
  raising the floor only on the old side should shrink the statistic well below T4 (the disclosed K = 5 widths
  suggest that). We do not know which label part B will give; "undetermined (power)" is plausible because a
  narrow and a 0.3 Gyr wide old component blur to similar observed distributions at f = 2.81.

- **Unchanged.** Every recorded label, the generators, the fit procedure of earlier parts, the valley and verdict
  rules.

- **Runtime and machine.** R1-ERRMM's mocks averaged 6.25 s (term E 9.57 s, term N 4.88 s, Full 4.31 s; per set
  6.1–12.8 s, 3.3–6.9 s and 3.2–5.2 s). Part A: 1,800 mocks ≈ 3–3.5 h; matched control: 450 ≈ 0.8 h; part B: 600
  mocks with three K = 1–5 stages each ≈ 3.5–4.5 h; the data's part B fits a few minutes. In all about 7.5–9 h, close to the budget, so the first-mock projection may trigger the reduction below; on
  one machine with no other study running, default thread settings recorded (`threads`), the peak memory recorded.
  After the first mock of every set the total is projected; if it exceeds `floor2_budget_h` = 10 h, part A and
  its control drop bin [−0.7, −0.5) (15 sets: 12 in part A, 3 in the control); the total is then projected
  again, and only if it still exceeds 10 h every set drops to `floor2_n_mock_reduced` = 30 mocks (m = 2, p over
  n<sub>w</sub> + 1); and the results carry a reduction flag. Checkpoints per mock in the system cache
  (`s010_floor2_mocks`, explorations under `s010_floor2_mocks_explore/<date>-<tag>`), keyed by PARAMS (without
  `parts` and `floor2_stop_h`), code and the files read; a stop at `floor2_stop_h` = 16 h. Resuming a stopped run needs the user's consent. The authority to resume used here is the coordinator's
  reading of the user's delegation, not an explicit consent to this run: on 2026-11-29 the user set the goal "按"短的先跑"的顺序逐个做：T-066、T-070、T-067 第一步、T-065、T-067 第二步、T-069；T-068 先只做 kNN 预检查。…完成之前不要停下来",
  said "需要重装的部分全部同意" and "当前 chat session 中有不少我判断的习惯。如果未来有什么内容一定需要我来判断，请根据这个 chat session 我判断的习惯，自动帮我判断", and their habit for paused runs was always to resume ("同意恢复", "恢复 T-064"), so a resume
  follows that reading of the delegation and is logged as such. Cache only, no download.

- **Reporting.** `r1_floor2.json`, `provenance_floor2.json`, `run_info_floor2.json`; `r1_sel.json`, `r1_selfit.json`,
  `r1_err.json`, `r1_errcal.json`, `r1_errmm.json` and `r1_floor.json` are read, never written. Section 5 reports
  R1-FLOOR2 in a new subsection after 5.6: the sharp-edged latents (fill mass, cliff mass, ΔNLL_match, matched or
  not); per (g, variant, bin) the part A set summaries and label A, and the matched control; per (variant, bin)
  the data's T5_old, T5_all, T4_all (procedure and recorded fits), the null quantiles, p, power, label B, the
  collapse rates and the count of negative statistics; the runtime and any reduction. The claim, the root tables,
  `STATUS.md` and the wiki give it next to R1-FLOOR.

- **Code (none exists yet).** A new part `"floor2"` in `PARAMS["parts"]`, run alone (record suffix `_floor2`);
  PARAMS `floor2_f = 2.81`, `floor2_g = [1.0, 1.5]`, `floor2_bins_a = [0, 1, 2]`, `floor2_bins_b = [1, 2]`,
  `floor2_n_mock_a = 50`, `floor2_n_mock_b = 50`, `floor2_n_mock_reduced = 30`, `floor2_budget_h = 10`,
  `floor2_floor_wide = 0.3`, `floor2_match_max = 10`, `floor2_seed_tags = [67, 167, 68, 168, 69, 169]`,
  `floor2_alpha = 0.05`, `floor2_max_fail = 5`, `floor2_stop_h = 16` (power uses `power_needed`); the committed
  default of `parts` stays `["err"]`. Tags 67, 167, 68, 168, 69 and 169 are used by no earlier stream. As in 2.9, numpy
  treats trailing zeros as absent, so mock 0 of set 0 of parts A and B coincides with the original R1's set 67 or
  68 stream (`default_rng([seed, 67])`, `default_rng([seed, 68])`); the uses are unrelated, so the coincidence
  does not matter.

### 2.12 R1-FLOOR3 (addendum 2026-12-03, T-075), pre-registered before any of these fits or mocks

Post hoc; changes no label. It answers the R1-FLOOR2 referee (section 6, points 1, 2, 4, 9). Cache only. Run alone with
`"parts": ["floor3"]`; it writes `r1_floor3.json` only.

- *Data stages (check).* R1-FLOOR2's three nested stages are refitted on the data for bins [−0.5, −0.3) and [−0.3, −0.1)
  and every variant with R1-FLOOR2's streams; the run stops ("not evaluable (reproduction)") unless T5_old, T5_all and
  T4_all equal `r1_floor2.json`'s `data_b` within 1e-6.
- *(1) Where T5_old comes from (bin [−0.3, −0.1), every variant).* Per cell, the difference of the weighted
  log-likelihood terms between the stage-3 and the stage-2 fits that define T5_old (the better of K = 4 and 5 by NLL in
  each stage); the contributions sum to T5_old. Reported: the share of T5_old carried by the 1%, 5% and 10% of cells with
  the largest contribution, the contributions by 0.5 Gyr of observed age, and the ten largest cells (age, error, star
  weight), and a check that the contributions sum to T5_old. Age pile-up check: the number of the bin's stars with
  catalogue ages in [9.85, 9.95) Gyr against the mean of the ten neighbouring 0.1 Gyr bins in [9.35, 10.45) (the
  largest bin is also recorded).
- *(2) Over-deconvolution (bin [−0.3, −0.1), S15N and Full, the registered reading's variants).* For each g = 2.0 and
  2.4 (smaller than the fit's F = 2.81), a data-consistent wide truth: the data's stages refitted with the model built
  at f = g, the stage-2 best fit by BIC (σ<sub>old</sub> >= 0.3 Gyr) taken as the truth (revised at gate 1 before any mock: a truth
  inferred at F and blurred only by g × e would be sharper than the data and collapse by construction). Mocks from it
  with true errors g × e, R1-FLOOR2's generator, and stages fitted at F = 2.81; 50 mocks per (variant, g), catalogue seeds
  `[seed, 75, variant, g index, j]`, stage fits `[..., j, m]` and `[..., j, 100 + m]`, the truth's data fits
  `[seed, 75, variant, g index, 900 / 901, m]`. The truths and the data's own T5_old at f = g are recorded; a truth fit
  that fails makes that (variant, g) "not evaluable (truth fit)" (counted as failed mocks). The reading is to be read
  with the data's T5_old at f = g: if it is already large, the data prefer a narrow component even under the smaller
  errors, and "can produce" would not mean the preference comes from over-deconvolution. The range is mild (g/F = 0.71 and 0.85); a
  negative reading covers only mild over-deconvolution.
- *(3) The K = 4 cost in the deciding bin [−0.5, −0.3).* T4_old = NLL(stage 2, K = 4) − NLL(stage 3, K = 4) for the data,
  every variant (the 2.1 verdict uses K <= 4).
- *(4) Records.* `MockStore` records a manual pause and resume: a session that finds earlier sessions and finished mocks
  without a stop file appends a "continued" entry to `resumes.json`. R1-FLOOR2's part-A per-mock fields are not
  re-recorded (R1-FLOOR2 is not rerun).
- *Readings fixed now.*
  1. Decomposition (S15N, the registered reading's variant): "a few cells" if the top 5% of cells carry at least 50% of
     T5_old, otherwise "spread over many cells"; pile-up: "an age pile-up near 9.9 Gyr" if the fraction in [9.85, 9.95)
     exceeds twice the neighbours' mean, otherwise "no pile-up".
  2. Over-deconvolution (S15N and Full): if at g = 2.0 or 2.4 at least 5% of the mocks have T5_old >= the data's,
     "over-deconvolution can produce the data's preference"; otherwise "over-deconvolution at g = 2.0-2.4 does not
     produce it". A variant with more than 5 failed mocks (generation or stage fit) in either g set is "not evaluable
     (failed mocks)", and the reading is then "not evaluable"; "mixed" if S15N and Full differ.
  3. T4_old is reported without a threshold.
- *Seen before writing this.* R1-FLOOR2 and its referee (data T5_old 7.52 / 10.50 / 10.62 in bin [−0.3, −0.1); wide-truth
  95th percentiles 0.72 / 0.67 / 0.49; the truths on the 0.3 and 0.1 Gyr bounds).
- *Expected (stated now).* T5_old spread over many cells near 9.9 Gyr, no strong pile-up; with data-consistent truths
  the over-deconvolution reading is uncertain (the data's own T5_old at f = g is not known yet); T4_old in the deciding
  bin of order 1-10.
- *Sizes.* No new data; 2 x 2 x 50 = 200 part-B mocks (about 10 s each from R1-FLOOR2's projection; about 1 h, no
  checkpoints); data stages for 6 cells plus 4 for the truths at f = g.
- *Not modelled.* Error scales other than 2.0 and 2.4; the pile-up check uses the observed (error-convolved) ages.

### 2.13 R1-KFREE (addendum 2026-12-03, T-092), pre-registered before any fit with K > 5 or any of these mocks

Post hoc; changes no label. It answers the R1-FLOOR3 referee (section 6, R1-FLOOR3 points 8 and 10): in the deciding bin
[−0.5, −0.3) the 2.1 rule takes d from the K = 4 fit, which K = 5 beats clearly, so R1-ERRCAL's "reproduced at 2.81" for
term N and Full rests jointly on the K cap, f = f<sub>max</sub> and the 0.1 Gyr width floor. R1-KFREE recalibrates the 2.1 decision
in that bin with the cap moved from 4 to 6. Cache only. Run alone with `"parts": ["kfree"]`; it writes `r1_kfree.json`,
`provenance_kfree.json` and `run_info_kfree.json`, and reads `r1_sel.json`, `r1_selfit.json` and `r1_errcal.json`.

- *Scope.* Bin [−0.5, −0.3) only; the three variants (S15 term E, primary; term N; Full); f = 2.0, 2.4, 2.81 in this
  order (2.0 and 2.81 as in R1-ERRCAL; 2.4 between them, as in R1-FLOOR3). The width floor stays 0.1 Gyr; the other bins
  are not refitted.
- *Rule change (the only one).* Everywhere the 2.1 rule says K = 1–4 it reads K = 1–6: mixtures with K = 1–6 are fitted
  and K is chosen by BIC; if BIC picks K = 6, K = 7 is also fitted, a mode counts only if a mode within 0.5 Gyr exists in
  both fits, and d and the edge are taken from the K = 6 fit. The same rule is applied to the data and to every mock.
  Everything else of 2.1 and 2.8 is unchanged: the valley rule, d* = min(0.25, q₁, …, q₄), power ≥ 0.80 under both
  mechanisms with a valid power model, the generator, the S15 terms.
- *Data fits at f.* `run.r1_data_refit` with K = 1–6 on R1-ERRCAL's stream `default_rng([seed, 1000 + b, code, 50,
  round(100·f)])` (40 starts per K, the K = 7 fit if needed, then the two null families fitted with f on the same stream).
  *Check (a).* The K = 1–4 fits are drawn before anything new on that stream, so at f = 2.0 and 2.81 they must equal
  R1-ERRCAL's data fits (`r1_errcal.json` `data_fits`, every parameter within 10⁻⁹), and where R1-ERRCAL fitted K = 5
  (its mode-matching fit), the K = 5 fit must equal it too; a missing record counts as a mismatch (Codex, gate 1); any mismatch makes every label "not evaluable
  (reproduction)" and no mock is run. The null fits come later on the stream and so differ from R1-ERRCAL's; they are
  recorded.
- *Mocks.* Per (f, variant): four null sets (skew-normal and split-normal fitted at f, × the two error mechanisms) and
  two power sets (R1-SEL-FIT's primary power model, floor 0.12, from `r1_sel.json`, × the two mechanisms); 50 mocks each;
  3 × 3 × 6 = 54 sets, 2,700 mocks. Catalogues by R1-ERR's generator with true errors f·e; every mock fitted with f by
  R1-SEL-FIT's procedure with K = 1–6: fit (o) from the data fit at f for each K (and its K = 7 fit if it has one) plus
  2 perturbations, fit (i) from 8 data-independent starts per K, the better fit per K (tie 0.01), BIC, and the K = 7
  mode-matching fit (better of (o) and (i)) when K = 6 is chosen. Sets are numbered k = 0…53 in the loop nest
  f > variant > set (as R1-ERRCAL's order); mock j of set k draws its catalogue and fit (o) from
  `default_rng([seed, 92, k, j])` and fit (i) from `default_rng([seed, 192, k, j])`; tags 92 and 192 are used by no other
  stream. The failure rules of 2.8 apply per (f, variant): "not evaluable (generator)", then "not evaluable
  (non-finite)".
- *Readings fixed now.*
  1. *Bin reading* per (f, variant): "cannot resolve" if the bin is not resolvable at d*(f); else "almost disjoint" if
     the data fit at f has a valley with d < d*(f); else "not almost disjoint". If the data fit at f chose K = 6 (the new
     cap), " (at the K = 6 cap)" is appended to the reading (revised at gate 1, before any fit).
  2. *Label R1-KFREE* (S15 term E, primary): "at f = 2.0: <reading>; at f = 2.4: <reading>; at f = 2.81: <reading>";
     term N and Full give the same label, reported next to it. With `kfree_n_mock` ≠ 50 (an exploration) no label is
     given.
  3. *Conditional verdict* (reported, not a label) at f = 2.0 and 2.81: the 2.1 rule on the five bins with bin
     [−0.5, −0.3) from R1-KFREE and the other four as R1-ERRCAL recorded them at that f (bins [−0.7, −0.5) and
     [−0.3, −0.1) calibrated with K ≤ 4; the two metal-rich bins from R1-SEL-FIT). It mixes two K rules, which is stated
     with it. None at f = 2.4 (no calibration of the other bins there).
  4. *Meaning.* For term N and Full at f = 2.81 (R1-ERRCAL: "reproduced"): "almost disjoint" means the reproduction at
     2.81 does not rest on the K cap in this bin (it still rests on f = 2.81, on the floor and on the other bins' K ≤ 4
     fits); "not almost disjoint" or "cannot resolve" means it does, and the conditional verdict shows the consequence.
     At f = 2.0 (R1-ERRCAL: "not reproduced", bin d 0.42–0.47 with K ≤ 4), "almost disjoint" would mean the cap hid a dip.
     2.4 shows how fast the reading changes with f. A reading "at the K = 6 cap" again sits at a cap: "does not rest on
     the K cap" is then not claimed, whatever the reading. For the primary term E at 2.81 (R1-ERRCAL: "not reproduced",
     bin d 0.271 > d*), "almost disjoint" would make its conditional verdict follow the other bins; a "reproduced" would
     then rest on f = 2.81, the floor, the other bins' K ≤ 4 fits and the mixed rule, and would not replace R1-ERRCAL's
     label. None of this says that any f is plausible (2.7's notes and the f_max caveat apply).
- *Reported (no verdict).* Per set, as R1-ERRCAL: d percentiles (all mocks and valley-only), fraction with a valley, q<sub>s</sub>,
  the pass fraction or power at d*, K chosen (1–6), use of (i) per K and of the K = 7 fit, NLL rising with K, median valley
  age, mean pass rate, time per mock. Per data fit at f: d, K, valley age, edge, peaks, BIC and fit per K, the K = 7 fit,
  the null parameters and their NLL (next to R1-ERRCAL's null parameters at 2.0 and 2.81: the null fits now come later on
  the stream, so a change of d* mixes the K rule with different null fits), convergence, and the components at the
  bounds. The use of the K = 7 fit is recorded as `i_used_kmm` (with K ≤ 6 the name `i_used_k5` is the per-K flag of
  K = 5).
- *Seen before writing this.* All of R1-ERRCAL (data d 0.465 / 0.430 / 0.421 at 2.0 and 0.271 / 0.242 / 0.232 at 2.81 in
  this bin with K ≤ 4; d* at its cap 0.25 in every case; power 0.90–1.00; K = 4 chosen in 4,240 of 5,400 mocks),
  R1-FLOOR (K = 5 data d 0.13–0.18 at 2.81), R1-FLOOR2, R1-FLOOR3 and its referee (K = 5 beats K = 4 by 96 / 112 / 145 in
  NLL at f = 2.81 / 2.4 / 2.0, S15N). Not seen: any K = 6 fit, any d of a data fit at f = 2.4 (the referee's K = 4 and K = 5
  fits at 2.4 were seen: their NLL difference and the K = 4 old σ of 0.13 Gyr), any mock fitted with K > 5.
- *Expected (stated now).* BIC picks K = 5 or 6 in the data at every f. At 2.81 the data d falls to about 0.13–0.18. With
  up to six components, null mocks may show valleys more often, so d* may fall below its cap; power likely stays ≥ 0.80.
  Guess: term N and Full "almost disjoint" at 2.81 unless d* falls below the data's d; term E closer (its K = 4 d was
  0.271); at 2.0 "not almost disjoint" in every variant; 2.4 uncertain.
- *Sizes and runtime.* No new data; 9 data fits (about 20 min) and 2,700 mocks. R1-ERRCAL's mocks took 8.7 s (term E)
  and 3.7 s (term N, Full) with K ≤ 4 (and K = 5); fitting K = 1–6 (and 7) roughly doubles the fit work (the sum of the
  fitted orders goes from 10–15 to 21–28), so about 17 s and 8 s: about 900 × (17 + 8 + 8) s ≈ 8 h. Gate 1 noted that
  this bin's R1-ERRCAL mocks were slower than the average (term E 11–13 s for nulls) and that the cost grows faster
  than the sum of K, so the estimate is 8–14 h, on an otherwise idle machine with the default thread settings
  (recorded). A fit error in a mock (every start non-finite with no other fit for that K) would recur on a resume (the
  streams are fixed), so it is treated like a generator failure (gate 1, round 2): the mock is checkpointed with the
  error, no further mock of that (f, variant) is run, and its reading is "not evaluable (fit error)". Checkpoints per mock in the system cache (`s010_kfree_mocks`;
  explorations under `s010_kfree_mocks_explore/<date>-<tag>`), keyed by PARAMS and code; R1-ERRCAL's projection groups
  per (f, variant) and the 16 h stop (resuming needs the user's consent); the first session's data and null fits are
  fixed and a later session must reproduce them exactly (2.8 amendment 11). Results file well under 1 MB (2,700 d values).
- *Code (none exists yet).* A part `"kfree"` that runs alone; PARAMS `kfree_f = [2.0, 2.4, 2.81]`, `kfree_bins = [1]`,
  `kfree_kmax = 6`, `kfree_n_mock = 50`, `kfree_seed_tag = 92`, `kfree_seed_tag_indep = 192`, `kfree_stop_h = 16`. It
  reuses R1-ERRCAL's code (`main_errcal`, `errcal_evaluate`) on a copy of PARAMS with `kmax = 6` and the `errcal_*`
  settings replaced by the `kfree_*` ones; the record field `k5` of a data fit means the mode-matching fit, here
  K = 7. Offline tests: check (a) on synthetic records, the set numbering and streams, the bin reading and the
  conditional verdict on synthetic decisions.
- *Not modelled.* Other bins with K uncapped; K above 6; error scales other than the three; the width floor (kept at
  0.1 Gyr).

### 2.14 R1-VFNULL (addendum 2026-12-04, T-093), pre-registered before any constrained fit or any of these mocks

Post hoc; changes no label. It answers the R1-KFREE referee (section 6, R1-KFREE points 1, 3 and 10): in the deciding bin
[−0.5, −0.3) R1-KFREE's d* sat at its 0.25 cap because its skew-normal and split-normal nulls are worse than the data's
K = 5 fit by about 2,500–4,000 in NLL and their mocks choose K = 3–4, so each reading reduced to "is the data's K = 5 d
below 0.25?". R1-VFNULL calibrates that bin's 2.13 decision with nulls of the data's own complexity: the best K ≤ 6
mixtures constrained to have no valley, or no valley deeper than d = 0.25, in 2.1's 5–11 Gyr window; it adds a
likelihood-ratio test of each constraint, mocks with true errors smaller than the fit scale (over-deconvolution), and a
bootstrap of the data's d. Cache only. Run alone with `"parts": ["vfnull"]`; it writes `r1_vfnull.json`,
`provenance_vfnull.json` and `run_info_vfnull.json`, and reads `r1_kfree.json` only.

- *Scope.* Bin [−0.5, −0.3) (b = 1). Variants S15 term E (primary) and S15 term N; **Full is not run**, to keep the
  runtime within 10–16 h (in R1-ERRCAL and R1-KFREE Full's d in this bin lay within 0.014 of term N's at every f). Fit
  scales **F = 2.4 and 2.81** (where R1-KFREE's readings change); f = 2.0 is not a fit scale here, because the data's
  d at 2.0 (0.324 / 0.304) is above the 0.25 cap, so no d* ≤ 0.25 can make it almost disjoint. Draw scale **g = 2.0**
  for the over-deconvolution sets. The K rule of 2.13 (K = 1–6 by BIC, K = 7 mode matching when K = 6 is chosen)
  everywhere; the width floor stays 0.1 Gyr.
- *The constraint (fixed now).* For a latent with cell masses p<sub>j</sub> on the study grid (0.05 Gyr cells, 0–20 Gyr), let
  L<sub>j</sub> = max_{i ≤ j} p<sub>i</sub>, R<sub>j</sub> = max_{i ≥ j} p<sub>i</sub>, M<sub>j</sub> = min(L<sub>j</sub>, R<sub>j</sub>), and the **dip ratio**
  D = min p<sub>j</sub> / M<sub>j</sub> over the cells j with centres in 2.1's valley window [5, 11] Gyr (D = 1 if no window cell lies below
  the highest density on both of its sides). Every valley 2.1's rule can find in the window has d ≥ D (its flanking
  peaks are no higher than L<sub>j</sub> and R<sub>j</sub>), so D ≥ c implies 2.1's d ≥ c or no valley. D ignores 2.1's 10% side-mass
  condition and its prominence rule, so the constraint is slightly stricter than the rule. Two nulls:
  **"nodip"**, c = 0.90 (a dip shallower than 10% is not a valley under 2.1's prominence rule: the valley-free null)
  and **"cap"**, c = 0.25 (d ≥ 0.25: not almost disjoint at 2.1's cap, the boundary of the 2.1 null). The constraint
  acts only on window cells: features outside the window (the 2.7 Gyr peak) are free, and the old ridge near 10.5 Gyr is
  allowed as long as the density between it and the younger side does not fall below c times the lower of the two
  sides' highest densities. *Revised at gate 1, before any registered fit:* a dip centred just outside 5–11 Gyr is not
  always allowed, because the window-edge cells on its flank are constrained against the highest densities on both
  sides; and since the penalty aims at c + δ (below) while acceptance is at c, the nulls actually fitted sit at
  D ≥ 0.255 (cap) and D ≥ 0.905 (nodip). A rejection of the cap null is therefore evidence against the fitted null
  D ≥ 0.255 (accepted at D ≥ 0.25) (revised at gate 2), which implies a dip but is stricter than 2.1's rule (D ignores
  the side-mass and prominence conditions).
  Nothing else forces the 2.7 and 10.5 Gyr features; whether the null latent keeps a peak within 0.5 Gyr of R1-KFREE's data
  fit peaks near 2.7 and 10.5 Gyr is recorded (reported only).
- *Constrained fit (fixed now).* Maximum likelihood of a K-component mixture (2.0's parametrisation, bounds and 0.1 Gyr
  floor) under D ≥ c, by a quadratic penalty: minimise NLL(θ) + λ Σ<sub>j</sub> max(0, c + δ − p<sub>j</sub> / M<sub>j</sub>)² over the window cells,
  δ = 0.005, with λ = 10³, 10⁵, 10⁷ in turn (L-BFGS-B with the analytic gradient; each stage starts from the previous
  stage's solution). A start is **accepted** if, after the last stage, D ≥ c and 2.1's rule on its latent gives d ≥ c
  (d = 1 without a valley); its NLL is then the unpenalised NLL. Among accepted starts the lowest NLL wins, ties within
  0.01 going to the earlier start (2.0's rule). A K with no accepted start has no constrained fit.
  - *Data fits.* For each f ∈ {2.0, 2.4, 2.81}, variant and null: K = 1–6 with starts in this order: R1-KFREE's recorded
    data fit at f for that K; for K ≥ 2 the best constrained K − 1 fit embedded with an extra component (μ at the
    median observed age, σ = 1 Gyr, logit −12, as in 2.11); 40 data-independent starts (`m0.mixture_starts`,
    `nstart_r1_data`) drawn, K = 1–6 in order, from `default_rng([seed, 95, b, code_v, round(100·f), i_c])` (code_v as
    in `selaux.R1_CODES`; i_c = 1 for nodip, 2 for cap). The **null latent** at f is the accepted constrained fit with
    the lowest BIC over K = 1–6 (2.0's BIC, 3K − 1 parameters). With these fits,
    T40 = min_{K ∈ {5, 6}} NLL_c(K) − NLL_u*, where NLL_u* is the minimum of R1-KFREE's K = 1–6 data fits
    re-evaluated at f, of those constrained fits and (revised at gate 2) of unpenalised fits started from the K = 5
    and 6 constrained fits, as for T below (so T40 ≥ 0).
  - *A constrained fit far worse than the data's (fixed now; the lesson of 2.11).* No matching threshold like 2.11's
    ΔNLL_match ≤ 10 is used: the constrained fit is by construction the closest K ≤ 6 latent that meets the
    constraint, and the likelihood-ratio test below calibrates its cost. If the constrained fit is far worse than the
    data's (a large T), that null's sets still enter d* (2.1 takes the minimum over the null sets), and the test's
    rejection is itself the reading: the data require a dip deeper than that null allows, within K ≤ 6 Gaussian
    mixtures. T40 and T_data (below) are reported for every (f, variant, null).
- *Check (a), before any constrained fit.* `r1_kfree.json` has status "evaluated" and its params equal the current
  PARAMS except `parts` and the `vfnull_*` keys; for f ∈ {2.0, 2.4, 2.81} and both variants, R1-KFREE's recorded K = 1–6
  data fits, re-evaluated on the data model at f, reproduce the recorded BIC (absolute 10⁻⁶), the chosen K and, by
  2.1's rule (with the K = 7 mode matching if K = 6), the recorded d (10⁻⁹); R1-KFREE's power sets at 2.4 and 2.81 hold
  50 mocks each, and its bin decision at each F records `power_model_invalid` as true or false (revised at gate 1: a
  missing flag is a mismatch, not a default). A failure makes every reading "not evaluable (reproduction)" and nothing else runs.
- *Mocks.* Catalogues by R1-ERR's generator (2.7) from a null latent (the Gaussian mixture, each component truncated to
  [0, 20] Gyr as in the model; R1-FLOOR2's mixture sampler), with the bin's star count, error pools, S15 cut and
  selection term of the variant. Every mock is refitted at F by R1-KFREE's procedure (K = 1–6: fit (o) from R1-KFREE's
  data fit at F plus 2 perturbations, fit (i) from 8 data-independent starts per K, the better fit per K with tie 0.01,
  BIC, the K = 7 mode matching), which gives d; then constrained fits at F for the mock's own null c at K = 5 and 6,
  with starts: the data's constrained fit at F for that K and null plus 2 perturbations (`m0.perturb`, scale 0.2), the
  mock's own unconstrained fit at that K, and for K = 6 the mock's best constrained K = 5 fit embedded as above.
  **T = min_{K ∈ {5, 6}} NLL_c(K) − min(NLL_u*, that)** with NLL_u* the minimum over the mock's unconstrained
  K = 1–6 fits; T ≥ 0 (the log-likelihood gain of the unconstrained over the constrained fit). A mock with no accepted
  constrained fit at either K has no T (`c_fail`). *Revised at gate 1, before any registered fit:* after the
  constrained fits at K = 5 and 6, an unpenalised fit (L-BFGS-B, the same bounds) is started from each accepted
  constrained solution, and its NLL joins the candidates for NLL_u* (the minimum over all unconstrained candidates), so
  that the unconstrained side is optimised at least as well as the constrained side; the same is done for the data's
  T. Whether this polish lowered NLL_u* (by more than 0.01) is recorded per mock and counted per set.
  - *Part A (calibration), drawn and fitted at F.* Per (F, variant): nodip and cap null latents at F × the two error
    mechanisms (e = r·τ, e = r·A): 4 sets of 50.
  - *Part B (over-deconvolution), drawn with true errors g·e = 2.0·e from the null latent at f = 2.0 and fitted at F.*
    Per (F, variant): nodip and cap × e = r·τ only: 2 sets of 50. The null latents at 2.0 are fitted with the model at
    2.0, so they are data-consistent at the draw scale (as 2.12, revised at its gate 1). If the data's d at 2.0 stays
    above c + δ = 0.255, the cap constraint does not bind at 2.0, and the cap null at 2.0 is expected to equal
    R1-KFREE's data fit there; *revised at gate 1:* this is not assumed but recorded for every null latent (whether K
    agrees, the NLL difference and, at the same K, the largest absolute parameter difference).
  - *The data's T (primary).* The data are treated as one more mock: the unresampled bin through R1-ERRMM's replicate
    fit (`errmm_boot_fit`: the mock procedure on the data's own catalogue, the parent as in 2.9) at F with K = 1–6, then
    the constrained fits as for a mock of that null; fit (o) and the constrained perturbations from
    `default_rng([seed, 95, b, code_v, round(100·F), 10 + i_c])`, fit (i) from
    `default_rng([seed, 195, b, code_v, round(100·F), 10 + i_c])`. So T_data comes from the same procedure as the
    mocks' T; T40 is reported next to it.
  - *Numbering and streams.* Sets k in the loop nest part (A, B, bootstrap) > F (2.4, 2.81) > variant (S15E, S15N) >
    null (nodip, cap) > mechanism (r·τ, r·A): part A k = 0–15, part B k = 16–23, bootstrap k = 24–31 (below). Mock j of
    set k draws its catalogue, then its fit (o) perturbations, then its constrained-fit perturbations from
    `default_rng([seed, 93, k, j])`, and its fit (i) starts from `default_rng([seed, 193, k, j])`. Tags 93, 193, 94,
    194, 95 and 195 are used by no earlier stream; as in 2.9 and 2.11, numpy treats trailing zeros as absent, so mock 0
    of set 0 coincides with the original R1's set-93 stream `default_rng([seed, 93])`; the uses are unrelated.
  - *Failures (as 2.13).* A generator failure or a fit error of the unconstrained rule in a part-A set: no further
    mock of that (F, variant)'s part-A sets is run, and its reading 1 is "not evaluable (generator)" or "not evaluable
    (fit error)"; in a part-B set: that set stops and its reading 3 reads likewise. A non-finite d, valley, k or pass
    rate (`selaux.nonfinite`): "not evaluable (non-finite)". A `c_fail` mock keeps its d; more than 5 `c_fail` mocks in
    a set make reading 2 (part A) or the p_OD reading (part B) of that null "not evaluable (constrained fits)". A data
    constrained fit with no accepted K ∈ {5, 6}, or no accepted K at all, makes everything of that (f, variant, null)
    "not evaluable (constrained fits)"; with the null at F missing, the (F, variant)'s reading 1 is
    "not evaluable (constrained fits)" and its part-A sets are not run. *Revised at gate 1:* such sets are skipped up
    front (no mock is drawn and nothing is recorded as a generator failure). Part B needs only the null latent at
    g = 2.0: its 3-of-50 reading is evaluated whenever that latent exists, even if the null at F is missing (its p_OD,
    which needs T_data at F, is then "not evaluable (constrained fits)"); a part-B set whose latent at 2.0 is missing is
    skipped up front.
- *Part C: bootstrap of the data's d at F.* Per (F, variant) 100 replicates, as 2.9 part B: the bin's parent (`valid`,
  finite [Fe/H], catalogue order, size n_parent) resampled by `rng.integers(0, n_parent, n_parent)` from
  `default_rng([seed, 94, b, r])` (r = 0…99, shared by both F and both variants), fitted at F by `errmm_boot_fit` with
  K = 1–6 (fit (o) from R1-KFREE's data fit at F, on `default_rng([seed, 94, b, r, 1 + 10·i_F + code_v])`; fit (i) on
  `default_rng([seed, 194, b, r, 1 + 10·i_F + code_v])`; i_F = 0 for 2.4, 1 for 2.81). Recorded per replicate: the
  rule's d, valley, K and valley age, and the d of the replicate's K = 5 fit by 2.1's valley rule (no mode matching:
  the K = 5 d the referee asked for). Checkpointed as sets of 50 (k = 24–31: F > variant > r = 0–49, 50–99). A fit
  error is a failed replicate, not a cut.
- *Readings fixed now*, per (F, variant). With any `vfnull_*` value other than the registered ones (an exploration),
  no reading is given.
  1. *d\* and the bin reading.* d*_VF = min(0.25, q<sub>s</sub> over the four part-A sets), q<sub>s</sub> the 3rd smallest d among the
     set's mocks with a valley (ties counted; 0.25 if fewer than 3 have a valley): 2.1's rule with these nulls in place
     of the skew-normal and split-normal ones. Power at d*_VF from R1-KFREE's recorded power sets at F (the fraction of
     the 50 mocks per mechanism with a valley and d < d*_VF), with the power model's validity as R1-KFREE recorded it.
     Bin reading (2.13's strings): "cannot resolve" if the power is below 0.80 under either mechanism or the power model
     is invalid; else "almost disjoint" if R1-KFREE's data fit at F has a valley with d < d*_VF; else "not almost
     disjoint".
  2. *Likelihood-ratio readings*, per null, on part A: p<sub>m</sub> = (1 + #{mocks with T ≥ T<sub>data</sub>}) / (n<sub>m</sub> + 1) over the
     n_m mocks of the mechanism-m set that have a T; p = the larger of the two mechanisms' p_m. nodip: "the data require
     a dip" if p < 0.05, else "a valley-free latent is consistent with the data"; cap: "the data require D < 0.255" if
     p < 0.05, else "D ≥ 0.255 is consistent with the data" (strings revised at gates 1 and 2: the test is on the dip
     ratio D of the fitted null, see the constraint above). The smallest attainable p is 1/51.
  3. *Over-deconvolution*, per null, on part B: "over-deconvolution from g = 2.0 produces the data's dip" if at least
     3 of the 50 mocks have a valley with d ≤ R1-KFREE's data d at F (2.1's 3-of-50 convention), else
     "over-deconvolution from g = 2.0 does not produce the data's dip"; and p_OD (as in 2, over this set) with "the
     data's preference is within over-deconvolution" if p_OD ≥ 0.05, else "the data's preference is beyond
     over-deconvolution".
  4. *Bootstrap.* The fraction of the 100 replicates (failed ones count as disagreeing) whose status (a valley and
     d < d*_VF) equals the data's at F: "stable under resampling" if ≥ 0.80, else "unstable" (2.9's rule,
     `selaux.errmm_reading_b`); more than 5 failed replicates: "not evaluable (fits)"; without d*_VF: "not evaluable
     (no d*)".
  5. *Label R1-VFNULL* (S15 term E, primary; term N reported next to it): "at f = 2.4: <summary>; at f = 2.81:
     <summary>". Summary per (F, variant), *revised at gate 1, before any registered fit*: reading 1 if it is not
     evaluable or "cannot resolve"; else, if a calibration component (the cap reading 2, the nodip reading 2 or
     reading 4) is not evaluable, "<reading 1> (calibration incomplete: <components> not evaluable)"; else, if reading 4
     is "unstable", "mixed (bootstrap unstable)"; else "almost disjoint (calibrated)" if reading 1 is "almost disjoint"
     and the cap reading 2 is "the data require D < 0.255"; "not almost disjoint (calibrated)" if reading 1 is "not
     almost disjoint" and the cap reading 2 is "D ≥ 0.255 is consistent with the data"; otherwise "mixed" (a real
     disagreement between the quantile rule and the likelihood). Both calibrated labels need a stable bootstrap. The
     nodip and over-deconvolution readings are reported with the label, not in it (except that the nodip reading's
     being not evaluable is named in the summary).
  6. *Meaning.* "almost disjoint (calibrated)" at F: against null latents of the data's own complexity that have no
     valley or a valley no deeper than 0.25, fitted at the same F, the data's dip is deeper than the nulls give (the
     quantile rule), the likelihood rejects the fitted cap null D ≥ 0.255 (revised at gate 2), and resampling does not change the status; R1-KFREE's reading
     at F then does not rest on an uncalibrated d*. It still rests on the error scale F, the 0.1 Gyr floor and the
     Gaussian-mixture family. If in addition part B's cap null "produces the data's dip" at F, the same dip is what a
     latent that is not almost disjoint (the cap null at 2.0) gives with true errors 2.0·e when fitted at F, so the
     reading holds only if the true errors are close to F·e. "not almost disjoint (calibrated)": R1-KFREE's reading at
     F was set by the uncalibrated cap. "mixed": the quantile rule and the likelihood disagree
     (revised at gate 2); "mixed (bootstrap unstable)": resampling changes the status; "<reading 1> (calibration
     incomplete: …)": a calibration component could not be evaluated. Readings 1 and 2 are not independent confirmations (revised at gate 1): d*_VF is set mostly
     by the cap null's mocks, so the quantile rule and the cap likelihood ratio test nearly the same hypothesis on the
     same mocks; the bootstrap adds the sampling spread of the data's d. The nodip reading answers whether the data need
     any dip in 5–11 Gyr at F, not whether it is almost disjoint. None of this says that any f is plausible (2.7's notes and the f_max caveat apply); no recorded
     label changes, and no five-bin verdict is formed.
- *Reported (no reading).* Per data fit: the constrained fits per K (θ, NLL, D, accepted or not, peaks, the age of
  the smallest window ratio), BIC, the null latent (K, components, d by 2.1's rule, D, the features kept), T40, T<sub>data</sub>
  and R1-KFREE's NLL_u*; revised at gate 1: per null latent the age of its binding cell (smallest window ratio) and
  d<sub>rule</sub> − D, the comparison with R1-KFREE's data fit at f (above), and T<sub>data</sub> − T40 as an optimisation diagnostic (both sides
  polished, revised at gate 2, so that it compares like with like).
  Per set (also the count of mocks whose NLL_u* the polish lowered): d (percentiles 5, 50, 80, 95 over all mocks and over mocks with a valley), the
  fraction with a valley, q<sub>s</sub>, K chosen, use of (i) per K and of the K = 7 fit, NLL rising with K, the median valley
  age, T per mock and its 5th, 50th and 95th percentiles, the `c_fail` count, the mean pass rate and the time per
  mock. Bootstrap: the 16th, 50th and 84th percentiles of the rule's d and of the K = 5 d, the fraction with a valley
  and d < 0.25 (both), K chosen, and the agreement fraction against 0.25 as well as against d*_VF.
- *Seen before writing this.* All of R1-KFREE and its referee (data d 0.324 / 0.304 at 2.0, 0.257 / 0.234 at 2.4,
  0.176 / 0.145 at 2.81 for S15E / S15N; K = 5 chosen everywhere; d* at the cap; power 0.98–1.00; the per-set mock d
  and times) and everything earlier. While writing this, the dip ratio D of R1-KFREE's recorded data fits was computed:
  it equals their d to four decimals at every f and variant, so the cap constraint binds at 2.4 for S15N and at 2.81
  for both variants, and not at 2.0 or for S15E at 2.4. **Not seen:** any constrained fit, any mock of this part, any
  K = 5 bootstrap replicate.
- *Expected (stated now).* The nodip null costs the data hundreds in NLL and is rejected (p = 1/51) at both F; its
  mocks rarely form a valley, so its q<sub>s</sub> stay at 0.25. The cap null costs nothing for S15E at 2.4, a few units for S15N
  at 2.4 and more at 2.81; its mocks form valleys near 0.25, with q<sub>s</sub> about 0.18–0.22, so d*_VF falls below the cap.
  Guess: at 2.81 "almost disjoint (calibrated)" or "mixed" (if the likelihood does not reject the cap) in both
  variants; at 2.4 "not almost disjoint (calibrated)" in both (S15N's 0.234 above the new d*). Part B: the cap null
  at 2.0, fitted at 2.81, produces the data's dip (the data's own d falls from 0.30 to 0.15 between f = 2.0 and 2.81).
  Bootstrap: 16th–84th percentile half-widths of about 0.015; stable at 2.81, unstable at 2.4.
- *Sizes and runtime.* No new data. Data fits: 12 constrained fits (3 f × 2 variants × 2 nulls; K = 1–6 with 41–42
  starts × 3 penalty stages each) and 8 mock-procedure fits for T<sub>data</sub>. Mocks: part A 800, part B 400, bootstrap 400
  replicate fits: 1,600 units in 32 sets of 50. R1-KFREE's null mocks in this bin took 14–17 s (S15E) and 7–8.5 s (S15N)
  at 2.4 and 2.81; the constrained fits add about 27 L-BFGS-B runs at K = 5–6 per mock (+40–60%), so about 22 s and
  11 s per part-A/B mock and 15 s and 7.5 s per replicate: 600 × 22 + 600 × 11 + 200 × 15 + 200 × 7.5 s ≈ 6.8 h, plus
  the data fits (about 1–2 h), i.e. 8–9 h, on a machine with the default thread settings (recorded). *Measured at
  implementation, before any registered fit* (non-registered streams, seed 12345; another study's formal run was using
  the machine at the same time, so these are upper values): one constrained data fit (S15E, F = 2.81, nodip, K = 1–6
  with 41–42 starts each) took 126 s; one part-A mock from it (S15E, F = 2.81, e = r·τ) took 16.2 s (12.1 s for the
  K = 1–6 rule, 4.1 s for the constrained fits). Projection: 12 data fits ≈ 0.4 h; parts A and B 600 × 16 s (S15E)
  + 600 × 10 s (S15N, scaled by R1-KFREE's S15N/S15E ratio) ≈ 4.4 h; bootstrap 200 × 14 s + 200 × 7.5 s ≈ 1.2 h; in
  all about 6 h (at most about 8 h if the machine stays shared), well inside the 16 h stop. Checkpoints per
  mock in the system cache (`s010_vfnull_mocks`; explorations under `s010_vfnull_mocks_explore/<date>-<tag>`), keyed by
  PARAMS and code; projection groups per (part, F, variant) and a stop at 16 h (resuming needs the user's consent).
  The data fits are fixed by the first session (written to the checkpoint folder) and a later session must reproduce
  them exactly (2.8 amendment 11). Results file under 1 MB.
- *Code (none existed when this plan was committed).* A part `"vfnull"` that runs alone; PARAMS `vfnull_f = [2.4, 2.81]`, `vfnull_g = 2.0`,
  `vfnull_variants = ["S15E", "S15N"]`, `vfnull_bin = 1`, `vfnull_kmax = 6`, `vfnull_k_lrt = [5, 6]`,
  `vfnull_nulls = [["nodip", 0.9], ["cap", 0.25]]`, `vfnull_margin = 0.005`, `vfnull_lambdas = [1e3, 1e5, 1e7]`,
  `vfnull_n_mock = 50`, `vfnull_n_boot = 100`, `vfnull_seed_tags = [93, 193, 94, 194, 95, 195]`,
  `vfnull_alpha = 0.05`, `vfnull_max_fail = 5`, `vfnull_stable = 0.80`, `vfnull_stop_h = 16`; the registered values are
  fixed in the code, and any other value makes the run an exploration. It reuses `selfit_fits` (with an option to
  return its per-K fits and model; no number of an earlier part changes), `errmm_boot_fit`, R1-FLOOR2's mixture sampler
  and catalogue, and `selaux.run_mock_sets` / `MockStore`; the params checks of the other parts ignore `vfnull_*`.
  Offline tests: D and the penalty gradient; a constrained fit on a synthetic two-peak bin (accepted fits meet D ≥ c,
  T ≥ 0); the set numbering and streams; the readings on synthetic sets; check (a) on synthetic records.
- *Not modelled.* Full; f = 2.0 as a fit scale; draw scales other than 2.0; other bins; K above 6; non-Gaussian
  component shapes; the width floor (kept at 0.1 Gyr).

### 2.15 R1-VFSCAN (addendum 2026-12-05, T-097), pre-registered before any level-constrained fit or any of these mocks

Post hoc; changes no label. It answers the R1-VFNULL referee (section 6, R1-VFNULL points 1, 5 and 10). R1-VFNULL read
"not almost disjoint (calibrated)" in the deciding bin [−0.5, −0.3) at F = 2.4 and 2.81 for S15E and S15N, but (i) the
calibrated rule's power was taken from power sets with nearly empty gaps (d 0.001–0.01), so whether latents that are
almost disjoint but not empty (D = 0.10–0.20) would be detected is untested; (ii) the fitted d is biased low (a D = 0.255
latent refitted at F gives median d 0.10–0.20), so the data's d says nothing about the latent's D without a calibration
curve; (iii) the cap likelihood ratio gave the data's constrained fit a start at its own optimum and the mocks' not.
R1-VFSCAN draws mocks from latents of the data's complexity at fixed dip ratios D₀ across the boundary, refits them by
R1-KFREE's rule at F, and from them gives the calibrated rule's power, a test of each D₀ against the data's d, and the
cap likelihood ratio with one extended constrained search applied identically to the data and the mocks. Cache only.
Run alone with `"parts": ["vfscan"]`; it writes `r1_vfscan.json`, `provenance_vfscan.json` and `run_info_vfscan.json`,
and reads `r1_vfnull.json` and `r1_kfree.json` only. After it, this line (R1 in the deciding bin) stops, whatever it reads.

- *Scope.* Bin [−0.5, −0.3) (b = 1), variants S15E (primary) and S15N, fit scales F = 2.4 and 2.81 (as R1-VFNULL), both
  error mechanisms (e = r·τ, e = r·A), mocks drawn and fitted at F. **Levels D₀ ∈ {0.10, 0.15, 0.20, 0.255, 0.35,
  0.50}**: three almost disjoint ones, R1-VFNULL's boundary and two above it (needed because the data's d lies above
  most D = 0.255 mocks). K rule of 2.13 everywhere (K = 1–6 by BIC, K = 7 mode matching), width floor 0.1 Gyr.
- *Level latents (fixed now).* At each (F, variant, D₀): the maximum-likelihood K = 5 mixture (2.0's parametrisation,
  bounds and floor; K = 5 is what BIC chose for the data at both F in R1-KFREE and for R1-VFNULL's cap nulls) with dip
  ratio D = D₀ (2.14's D, window [5, 11] Gyr), fitted by a two-sided quadratic penalty: minimise
  NLL(θ) + λ [Σ<sub>j</sub> max(0, D₀ − p<sub>j</sub> / M<sub>j</sub>)² + max(0, D(θ) − D₀)²] (the first sum over the window cells as 2.14's penalty
  with target D₀; the second term on the minimum ratio, its gradient through the minimising cell and its M<sub>j</sub>'s argmax),
  λ = 10³, 10⁵, 10⁷ in turn (L-BFGS-B, analytic gradient, each stage from the previous one). A start is accepted if
  |D − D₀| ≤ 0.005 after the last stage; the lowest unpenalised NLL among accepted starts wins (ties within 0.01 to the
  earlier start). Starts in this order: R1-KFREE's recorded K = 5 data fit at F; R1-VFNULL's recorded K = 5 cap
  constrained data fit at F; 40 data-independent starts (`m0.mixture_starts`, K = 5) from
  `default_rng([seed, 98, b, code_v, round(100·F), i_lev])`, i_lev = 1–6 in the order of the levels. A level with no
  accepted start is "not evaluable (latent)" at that (F, variant). Recorded per latent: θ, components, NLL and its
  difference from R1-KFREE's K = 5 data fit at F, D, 2.1's d and valley on it, and its peaks.
- *Check (a), before any level fit.* `r1_vfnull.json` has status "evaluated" and `registered` true, and its params
  equal the current PARAMS except `parts` and the `vfscan_*` keys; R1-VFNULL's check (a) on `r1_kfree.json` (2.14),
  at the F of this part (2.4 and 2.81; *revised at gate 1*: f = 2.0 is not re-checked, since nothing here uses it),
  passes with the current code (2.14's params checks are extended to ignore `vfscan_*`; nothing else of R1-VFNULL
  changes); and the data's cap T at each (F, variant), recomputed by R1-VFNULL's mock procedure with its streams and
  starts, reproduces the recorded `data_T` T within 10⁻⁶ (absolute). A failure makes every reading "not evaluable
  (reproduction)" and nothing else runs.
- *Mocks.* Catalogues by R1-ERR's generator (2.7) from a level latent (R1-FLOOR2's mixture sampler, components truncated
  to [0, 20] Gyr), the bin's star count, error pools, S15 cut and selection term of the variant, true errors F·e; each
  refitted at F by R1-KFREE's procedure (as R1-VFNULL's part A: fit (o) from R1-KFREE's data fit at F plus 2
  perturbations, fit (i) from 8 data-independent starts per K), which gives d, valley and K. Sets numbered k in the loop
  nest F (2.4, 2.81) > variant (S15E, S15N) > level (in the order above) > mechanism (r·τ, r·A): k = 0–47, 50 mocks
  each (2,400). Mock j of set k: catalogue, fit (o) perturbations and the constrained perturbations from
  `default_rng([seed, 97, k, j])`, fit (i) from `default_rng([seed, 197, k, j])`, the extended round (below) from
  `default_rng([seed, 96, k, j])`. Tags 96, 196, 97, 197 and 98 are used by no earlier stream (numpy's trailing-zero
  coincidence with `default_rng([seed, 97])` as noted in 2.14; the uses are unrelated).
  - *Cap T in the D₀ = 0.255 sets only (8 sets, 400 mocks).* First R1-VFNULL's constrained procedure
    (`vf_mock_constrained`, c = 0.25, K = 5 and 6, starts from R1-VFNULL's recorded cap data fits at F plus 2
    perturbations, the mock's own unconstrained fit at K, the K = 5 solution embedded for K = 6, the polish of NLL_u*),
    giving **T_std**. Then one **extended round**, identical for the data and the mocks: for K = 5 and 6, constrained
    fits (c = 0.25) from the best accepted constrained solution at K (or, if none, the catalogue's own unconstrained fit
    at K) and 4 perturbations of it (`m0.perturb`, scale 0.2); NLL_c(K) is the lower of the two rounds; the polish
    (unpenalised L-BFGS-B) from each accepted solution of the round joins NLL_u*; **T_ext** = min_K NLL_c(K) −
    min(NLL_u*, that) ≥ 0. The data's T_ext applies the same round to the data's R1-VFNULL mock-procedure fit (its
    T_std is the recorded R1-VFNULL T), with the round's perturbations from
    `default_rng([seed, 196, b, code_v, round(100·F)])`. The data keep the advantage that their first-round start is
    their own constrained optimum; the extended round narrows, not removes, the asymmetry; the per-mock T_std − T_ext
    measures how much of it the round removes.
  - *Failures.* A generator failure or fit error of the unconstrained rule in a set stops that set (its level and
    mechanism "not evaluable (generator)" or "not evaluable (fit error)"); a non-finite d, valley or K:
    "not evaluable (non-finite)". In the 0.255 sets, a mock with no accepted constrained fit in either round has no T
    (`c_fail`); more than 5 in a set make reading 3 "not evaluable (constrained fits)". Sets of a level whose latent is
    missing are skipped up front.
- *Readings fixed now*, per (F, variant). With any `vfscan_*` value other than the registered ones (an exploration), no
  reading is given. d<sub>data</sub> is R1-KFREE's recorded data d at F; d*_VF is R1-VFNULL's recorded d* at (F, variant).
  1. *Power of the calibrated rule.* For D₀ ∈ {0.10, 0.15, 0.20}: power_m(D₀) = the fraction of the 50 mocks of
     mechanism m with a valley and d < d*_VF; power(D₀) = min over the two mechanisms. Reading: "the calibrated rule
     detects D ≤ L" with L the largest level such that power ≥ 0.80 at every tried level up to L; "the calibrated rule
     lacks power at D = 0.10" if power(0.10) < 0.80; "not evaluable (…)" if a level ≤ 0.20 is not evaluable.
  2. *Level test (the debiased calibration).* For each evaluable D₀: p_shallow,m = (1 + #{mocks without a valley or with
     d ≥ d_data}) / 51 and p_deep,m = (1 + #{mocks with a valley and d ≤ d_data}) / 51 for mechanism m;
     p_shallow = max_m, p_deep = max_m. D₀ is "excluded (the data's dip is too shallow)" if p_shallow < 0.025,
     "excluded (the data's dip is too deep)" if p_deep < 0.025, else "consistent" (*revised at the Codex gate*: α/2 =
     0.025 per tail, so that the two tails together are a 5% test; with 50 mocks a tail excludes only when no mock of
     either mechanism is on the data's side, p = 1/51). The consistent set (levels) is
     reported. **Summary (the label component):** "D ≤ 0.20 excluded" if all three levels 0.10, 0.15, 0.20 are
     evaluable and excluded as too shallow; "D ≤ 0.20 not excluded" if any of them is consistent or excluded as too
     deep; otherwise "not evaluable (…)" (naming the cause).
  3. *Cap likelihood ratio, extended.* With the 0.255 sets' T<sub>ext</sub>: p<sub>m</sub> = (1 + #{T<sub>ext</sub> ≥ T<sub>ext,data</sub>}) / (n<sub>m</sub> + 1) over
     the mocks with a T, p = max_m; "the data require D < 0.255" if p < 0.05, else "D ≥ 0.255 is consistent with the
     data" (2.14's strings). Reported with it: the same p with T_std (data: R1-VFNULL's T), the median and maximum of
     T_std − T_ext per set, and the data's T_std − T_ext.
  4. *Label R1-VFSCAN* (S15E primary, S15N next to it): "at f = 2.4: <reading 2 summary>; at f = 2.81: <reading 2
     summary>". Readings 1 and 3 are reported with it, not in it.
  5. *Meaning.* "D ≤ 0.20 excluded" at F: latents of the data's own complexity (K = 5) with an almost disjoint dip (D at
     0.10, 0.15 or 0.20), drawn and refitted at F, give dips deeper than the data's in all 50 mocks under each error
     mechanism; so, at error scale F, within K ≤ 6 Gaussian mixtures with the 0.1 Gyr floor, the data's dip
     is not that of an almost disjoint latent at those three levels (*revised at gate 1*: D below 0.10 and between
     0.20 and 0.25 is not tried; the label covers D < 0.10 only if d keeps rising with D, which the per-level
     readings show). "D ≤ 0.20 not
     excluded": an almost disjoint latent at some tried level gives the data's d often enough, and R1-VFNULL's
     "not almost disjoint (calibrated)" at F then means only that the data are also consistent with D ≥ 0.255. The
     consistent set is the debiased calibration: the dip ratios of K = 5 latents that reproduce the data's d at F.
     *Revised at gate 1:* "consistent" refers to the d statistic only, not to the likelihood: each level's NLL cost
     against the data's K = 5 fit is reported next to its reading, and a level that is consistent on d but costly in
     NLL is not a plausible latent. The debiasing also assumes that the generator reproduces how the data's own fit
     behaves; if mocks from a latent at the data's own D (the D of R1-KFREE's K = 5 data fit at F, reported) do not
     give the data's d, the generator or the error scale is mismatched as much as the latent is shallower, and the two
     cannot be told apart here. It still rests on F (R1-VFNULL's part B: over-deconvolution from 2.0 produces the data's dip), so no f is endorsed and
     no recorded label or five-bin verdict changes. Reading 3 says whether R1-VFNULL's cap reading survives a symmetric
     extended search.
- *Reported (no reading).* Per set: d percentiles (5, 16, 50, 84, 95, over all mocks and over mocks with a valley), the
  fraction with a valley, K chosen, the median valley age, time per mock; per (F, variant) the mock d percentiles
  (16, 50, 84) per mechanism against D₀ (the calibration curve), each level's NLL cost against R1-KFREE's K = 5 data
  fit and the data's own D at K = 5; in the 0.255 sets also T<sub>std</sub> and T<sub>ext</sub> per mock, `c_fail` and polish counts, and
  the data's T<sub>std</sub> − T<sub>ext</sub> (T<sub>ext</sub> need not be below T<sub>std</sub>: the round's polish can lower NLL_u* more than NLL_c).
  *Revised at gate 1:* in an exploration every reading (1–3 and each level's) is withheld, not only the label.
- *Seen before writing this.* All of R1-VFNULL and its referee and gate-1 notes: the data's d (0.257 / 0.234 at 2.4,
  0.176 / 0.145 at 2.81 for S15E / S15N) lies above every D = 0.255 cap mock in 6 of 8 sets (S15E 2.81 r·A: 4% of mocks
  reach it; S15N 2.81: 26% and 36%); d*_VF 0.113 / 0.131 (2.4) and 0.064 / 0.084 (2.81); valley-free mocks have d
  0.46–0.68. **Not seen:** any level-constrained fit, any mock from a level latent, any extended-round T.
- *Expected (stated now).* The mock d increases with D₀ and lies below D₀ at every level. At 2.4 (both variants) and
  at 2.81 for S15E, "D ≤ 0.20 excluded" (the data's dip is already shallower than most D = 0.255 mocks'); at 2.81 for
  S15N possibly "D ≤ 0.20 not excluded" at 0.20. Consistent sets around 0.35–0.50 at 2.4 and 0.255–0.35 at 2.81. The
  calibrated rule's power: high at 0.10, falling at 0.20 (d*_VF is 0.06–0.13). Extended T lower than T<sub>std</sub> by a few
  units in some mocks; the cap reading unchanged.
- *Sizes and runtime.* No new data. Check (a): 4 data T recomputations (about 1–2 min each). Level latents: 24 K = 5
  fits with 42 starts × 3 stages (about 20–40 s each). Mocks: 2,400 refits by the rule (R1-VFNULL measured about 12 s
  for S15E and 6.5 s for S15N per part-A rule fit) plus 400 constrained fits with an extended round (about 8 s each):
  1,200 × 12 + 1,200 × 6.5 + 400 × 8 s ≈ 7.1 h, plus about 0.3 h of data and latent fits, so about 7.5 h, well inside a
  16 h stop. Checkpoints per mock in the system cache (`s010_vfscan_mocks`; explorations under
  `s010_vfscan_mocks_explore/<date>-<tag>`), keyed by PARAMS, code and the input files' hashes; the level latents and
  the data's T are fixed by the first session (written to the checkpoint folder) and a later session must reproduce
  them exactly; resuming after the stop needs the user's consent. Results file under 1 MB.
- *Code (none existed when this plan was committed).* A part `"vfscan"` that runs alone; PARAMS
  `vfscan_f = [2.4, 2.81]`, `vfscan_variants = ["S15E", "S15N"]`, `vfscan_bin = 1`,
  `vfscan_levels = [0.10, 0.15, 0.20, 0.255, 0.35, 0.50]`, `vfscan_k_latent = 5`, `vfscan_tol = 0.005`,
  `vfscan_cap_level = 0.255`, `vfscan_low_levels = [0.10, 0.15, 0.20]`, `vfscan_n_mock = 50`,
  `vfscan_n_ext = 4`, `vfscan_seed_tags = [96, 196, 97, 197, 98]`, `vfscan_alpha = 0.05`, `vfscan_power = 0.80`,
  `vfscan_max_fail = 5`, `vfscan_stop_h = 16`; the registered values are fixed in the code and any other value makes the
  run an exploration. It reuses R1-VFNULL's functions (`vf_window`, `vf_penalty`, `vf_fit`'s staging,
  `vf_mock_constrained`, `vf_polish`, `vf_p`), `selfit_fits`, R1-FLOOR2's sampler and catalogue, `errmm_boot_fit`
  and `selaux.run_mock_sets` / `MockStore`. Offline tests: the upper penalty and its gradient; a level fit on a synthetic
  two-peak bin (accepted fits have |D − D₀| ≤ 0.005 from above and below); the set numbering and streams; readings 1–4
  on synthetic sets; check (a) on synthetic records.
- *Not modelled.* Full; other bins; f other than 2.4 and 2.81; draw scales other than F; K ≠ 5 latents; levels between
  0.20 and 0.255; non-Gaussian components; a wider floor.

## 3. Data (with size estimate)

| Input | Source (service / URL) | Selection | Est. rows / size |
|---|---|---|---|
| XR22 subgiant catalogue | VizieR J/other/Nat/603.599/table1 via the CfA mirror ASU interface (`vizier.cfa.harvard.edu/viz-bin/asu-tsv`), guarded `ctx.http`, cached | all rows; columns Id, Age, e<sub>Age</sub>, [Fe/H], e_[Fe/H], [alpha/Fe], e_[alpha/Fe], JPHI, MKcomb | 247,104 rows; measured 65 bytes/row on a 5-row trial (2026-11-15) → about 16 MB plus a 3 kB header (cap 50 MB; study budget 200 MB) |

The CDS TAP host (tapvizier.cds.unistra.fr) times out from this machine. The 2024 updated catalogue
(320,028 subgiants, NADC) returned 403 and is not used. No other data; comparison numbers are in
`PARAMS`.

## 4. Method

`run.py` fetches the catalogue once, checks it (row count, unique Id, JPHI sign), defines the samples
of 2.0 and runs R1, R2, R3/R4, R7, R5, R6 with the M0 likelihood on the latent grid. Kernels and
selection terms are precomputed for the occupied (Age, e<sub>Age</sub>) cells (about 10³–10⁴ per sample, cells ×
400 latent cells), so each likelihood evaluation is a weighted matrix–vector product; kernels stay in
memory and are never written to the project directory. Mock samples for R1 and the recovery checks
use their own generator, independent of the likelihood code. Analytic gradients are used for the
mixtures and the R3/R4 models. Cost estimate: one R1 evaluation about 1–3 ms, one R3/R4 evaluation
about 10–20 ms (cells are nearly one per star); a fit takes a few hundred evaluations. R1 calibration
is 3,000 mocks × about 12–15 fits (K and starts) × 0.3–1 s, about 3–12 h; the R3/R4 and sample-B mocks
(sample A: 50 per error mechanism, 100; sample B: 50 identifiability and 50 misspecification mocks
per mechanism, 200; 300 in all, × 3 starts × about 300 evaluations) add about 3–5 h, plus the robustness refits. The budget
rule of 2.1 therefore probably applies (30 mocks per set, about 60% of these times) and possibly the
background rule. This exceeds the minutes-scale runs of other studies; it is a one-off calibration,
cached results are reused by `explore`, and the main fits (without mocks) take minutes. The Monte Carlo uncertainty of every mock-based rate is written to the
results. All tunable numbers (cuts, bins,
grid, K range, mock counts, thresholds, seeds) are in `PARAMS`, saved with the results. Results go to
`results/` as small JSON files (no per-star output). A web page shows the age–[Fe/H] densities, the
R1 bin densities with valleys, the R2 histogram and fits, the R3/R4 sequence and the R7 spreads.

## 5. Results (2026-11-16)

Run of 2026-11-16 (`python -m astrolab run 010`, 3.53 h; catalogue from the cache). Page:
[`web/index.html`](web/index.html) (`python -m astrolab serve`); numbers in `results/*.json`.
**Mock budget:** the projection at 50 mocks per set was 4.29 h > 4 h, so by the pre-registered rule
every mock set used 30 (R1 q<sub>s</sub> = 2nd smallest null d). The projection was inflated by another
study's run on the same machine at the time (our scheduling); the reduced mode is the
pre-registered fallback and was applied as written.

| Criterion | Ours | Rule | Verdict |
|---|---|---|---|
| R1 8 Gyr split, S15 | resolvable bins 2 of 5; almost disjoint 0 | ≥ 3 resolvable, ≥ 3 almost disjoint, median edge 6.5–9.5 Gyr | **undetermined** |
| R1 8 Gyr split, Full | resolvable bins 2 of 5; almost disjoint 0 | same | **undetermined** (robust: same as S15) |
| R2 13 Gyr mean (observed ages, ED Fig. 1 selection) | μ = 12.93 ± 0.06 Gyr, σ = 2.40 ± 0.04 Gyr, n = 1891 | μ in 12.5–13.5 Gyr | **reproduced** |
| R3 sequence span | 6.00 Gyr over 1.5 dex (sample A) | 4.5–6.5 Gyr, if recovery passes | **cannot determine** (recovery failed) |
| R4 sequence scatter | σ = 2.67 Gyr (sample A) | \|σ − 0.82\| ≤ 0.1, if recovery passes | **cannot determine** (recovery failed) |
| Intrinsic scatter (sample B) | σ<sub>int</sub> = 0.79 ± 0.02 Gyr | needs \|mock bias\| ≤ 0.1 | **cannot determine** (mock bias +0.13 to +0.18) |

- **R1.** S15 bins [−0.7, −0.5) and [−0.5, −0.3) are resolvable (power 1.00/1.00 and 1.00/0.97 under
  the two error mechanisms) but their valleys are shallow (d = 0.29 and 0.45 against d* = 0.25);
  [−0.3, −0.1) has d = 0.49 but power 0; the two metal-rich bins show no valley (d = 1) and power 0.
  Full: [−0.5, −0.3) and [−0.3, −0.1) resolvable (d = 0.58, 0.48), [−0.7, −0.5) power 0.67. No null
  mock of any set had a valley below 0.25 (all realised false-positive rates 0), so d* stayed at its
  cap 0.25. Young-side edges where a valley exists: 8.6–9.4 Gyr (S15), 7.3–9.5 Gyr (Full). In words:
  where the data can resolve a split, the latent age density dips between the old and young phases
  but not to "almost disjoint"; for the metal-rich bins the error model cannot resolve one at all.
- **R2.** The observed-age Gaussian for old, metal-poor (−1.05 to −0.95), high-J_φ disc stars gives
  12.93 Gyr, inside the tolerance; XR22's width 1.81 Gyr against our 2.40 Gyr (no verdict).
  Sensitivity: no early-phase filter 12.67, Full 12.76, J<sub>φ</sub> > 300 / 700: 12.92 / 12.90, error cuts 10% /
  20%: 12.81 / 12.87; the deconvolved latent mean is lower: 12.19 (S15) and 12.59 (Full). 33% of the
  observed ages exceed 13.8 Gyr and 0.7% exceed 18 Gyr. Age-scale envelope (literature, not
  recomputed): ±0.7–1.1 Gyr in quadrature, and a whole-pipeline re-analysis 1.7 Gyr younger, against a
  0.87 Gyr margin to the Big Bang. So the 13 Gyr number is reproduced on the catalogue's own age scale,
  and is sensitive at the ~1 Gyr level to the scale and to deconvolution.
- **R3/R4.** The sample-A fit (τ̄0 = 8.07 Gyr, a = −4.00 Gyr/dex, σ = 2.67 Gyr; span 6.00 Gyr) would put
  R3 inside its band and R4 far outside, but neither verdict applies: in mocks drawn from that model,
  M0 recovers σ with a bias of +0.28 Gyr (e = r·τ) and +0.25 Gyr (e = r·A), beyond the 0.1 Gyr
  tolerance, so the pre-registered rule gives "cannot determine" for both. The cause was diagnosed
  before the run (log 2026-11-15): with the S15 cut, M0's selection term treats the error as fixed
  while under e = r·τ the cut does not depend on τ (section 7). XR22 Fig. 2e's own selection gives
  span 6.83 Gyr and σ = 2.71 Gyr.
- **Intrinsic scatter.** Sample B's two-component fit gives σ<sub>int</sub> = 0.79 ± 0.02 Gyr (close to XR22's
  0.82), but its mock biases (+0.13 to +0.18 Gyr in all four sets) exceed 0.1, so "cannot determine".
- **R5 (descriptive).** Of late-phase stars 23.6% have observed ages above 8 Gyr, and 19.4% of
  early-phase stars are younger than 8 Gyr (XR22 Fig. 2 split by eq. 1).
- **R6 (descriptive).** Early stars with −1.0 < [Fe/H] < −0.4: 5th/10th percentiles of observed age
  7.38 ± 0.39 / 9.54 ± 0.16 Gyr for J<sub>φ</sub> < 500 (n = 1956) and 6.09 ± 0.04 / 7.68 ± 0.04 Gyr for J_φ > 500
  (n = 41828); peak of the observed age distribution for J<sub>φ</sub> > 500 at 11.1 Gyr.
- **R7 (descriptive, across tracers).** The latent age distributions of old high-α samples are broad:
  at f = 1 the central 95% width is 12.6–13.0 Gyr and the largest fraction in any 1.5 Gyr window is
  0.24–0.38; only at f<sub>max</sub> = 2.81 and for [α/Fe] > 0.18 with [Fe/H] < −0.2 does it reach 0.80 (width
  9.7 Gyr). This is far from Miglio et al.'s 95% within 1.52 Gyr, but the two use different tracers,
  scales and deconvolutions; with the recovery bias above, our latent widths are upper-biased.
- **Reading after the referee (post hoc, 2026-11-16; the verdicts above stand as pre-registered).**
  (1) M0's S15 selection term is misspecified under *both* mocked error mechanisms, not only e = r·τ:
  with r independent of τ the cut e/A < 0.15 does not depend on τ under either mechanism (under
  e = r·A it is a cut on r alone), so the term pushes latent ages younger and wider; the referee's
  synthetic check reproduces the +0.3 Gyr σ bias with the term and recovers σ within 0.03 Gyr
  without it. This, not the data, is what makes R3/R4 and the intrinsic scatter undeterminable, and
  it is why S15 and Full differ (deconvolved R2 12.19 vs 12.59; τ̄0 8.07 vs 8.70). The README 2.0
  statement that compression "encodes errors that scale with the observed age" is therefore wrong
  (correction noted here; the frozen text is left as it was). (2) The R1 power model floors the old
  weight at 10%, which can never pass the 10% side-mass rule, so bin [−0.1, 0.1) was unresolvable by
  construction (generating model with young edge 2.0 Gyr, true d = 1). (3) Substantively: no
  resolvable R1 bin is almost disjoint (d = 0.29–0.58 against 0.25), so with one more resolvable bin
  R1 would read "not reproduced" rather than "undetermined"; R3's span is 5.7–6.2 Gyr in every
  sample-A variant (inside 4.5–6.5; XR22 Fig. 2e's own selection gives 6.83); R4's σ<sub>sel</sub> is 2.4–2.7 Gyr in every variant, about three times XR22's 0.82,
  so the comparison is probably not like for like (XR22's fit likely includes an outlier or
  background component, as our sample-B mixture does). A re-test with a selection term consistent
  with the mock mechanisms and a corrected power floor needs a new pre-registration (T-031).

### 5.1 Re-test with a consistent selection term (R-SEL, T-031; run 2026-11-19/20)

Pre-registered in section 2.5 (2026-11-17). Run with `"parts": ["sel"]` (`python -m astrolab run 010`)
from 2026-11-19 00:03 to 2026-11-20 04:13 on an otherwise idle machine. The run was interrupted
four times: Claude Code reaped it once under system memory pressure, a stale lock file stopped one
resume, and Windows briefly refused a file replace twice. It also stopped itself once under the 16 h
projection rule, whose projection counted checkpointed mocks not yet replayed as remaining work. Each
resume continued from the per-mock checkpoints with the user's explicit consent (`log.md`); the last
ran under a 20 h limit, through an uncommitted wrapper that only retries the refused file replace.
Both causes were fixed in the code afterwards (T-046, 2026-11-20; section 8).
Per-mock seeds make the numbers independent of the interruptions.

The run took 10.05 h of elapsed time over five sessions. This is the time the SEL-8 limit counts,
and each session refits the data and replays the checkpoints. The 6,200 mocks (124 sets of 50, with
no reduced fallback) took 5.97 h of compute (the sum of the per-mock fit times as checkpointed), against the
estimate of 7.2–11.2 h. The final session's data fits took about 0.73 h, against SEL-8's 1–1.5 h.
Peak working set: 6.26 GB in the mock stage and 3.47 GB in the data fits, well above SEL-8's estimate of about 1–1.5 GB. The estimate was wrong; the cause was not
investigated (the memory reap of 2026-11-19 happened under this load).

New files: `r1_sel.json`, `r34_sel.json` and `sel.json`. `r1.json`, `r34.json` and `summary.json`
are unchanged. The original run's `run_info.json` and `provenance.json` were copied to `orig_*.json`
before being overwritten. The Full sample-A fits reproduce the recorded ones exactly (τ̄0 = 8.70,
a = −4.01, σ = 2.58, span 6.01), and so do Full's R1 data d values (0.386, 0.579, 0.479, 1, 1), as
SEL-9 expects. The table below gives the -SEL labels next to the recorded ones; the recorded
verdicts above stand (SEL-9).

| Label | Term E (primary) | Term N (sensitivity) | -SEL label | Recorded (section 5) |
|---|---|---|---|---|
| R1-SEL | 2 of 5 bins resolvable, 0 almost disjoint (Full: same) | 3 of 5 resolvable, 0 almost disjoint → not reproduced | **undetermined** (robust; selection-term sensitive) | undetermined |
| R3-SEL | span 6.09 Gyr (a = −4.06 ± 0.04 Gyr/dex); robustness fits 5.93–6.25; recovery passes | recovery fails → cannot determine | **reproduced, robust**; selection-term sensitive | cannot determine |
| R4-SEL | σ<sub>sel</sub> = 2.55 ± 0.01 Gyr against 0.82 ± 0.1 | cannot determine | **not reproduced**; selection-term sensitive | cannot determine |
| intrinsic-SEL | σ<sub>int</sub> = 0.748 Gyr, SE 0.0098 → 0.764 < 0.82; f = 0.8 refit 0.814 → cannot determine | 0.717, SE 0.0085; confirmed at f = 1, 0.8, f<sub>max</sub> | **confirmed, not robust**; selection-term robust | cannot determine |

- **R1-SEL.**
  - **Data and calibration.** With term E, S15's data d values are 0.410, 0.579 and 0.502, plus d = 1
    (no valley) in the two metal-rich bins. The old term gave 0.295, 0.454 and 0.492. Term N gives
    0.367, 0.580 and 0.482. In every set no null mock had a valley below 0.25, so d* stayed at its
    cap 0.25.
  - **Bins [−0.5, −0.3) and [−0.3, −0.1).** Resolvable in all three variants (power 1.00).
  - **Bin [−0.7, −0.5) decides the label.** Its power is 0.80 / 0.58 under e = r·τ / e = r·A with
    term E (Monte Carlo ±0.06–0.07), 0.70 / 0.74 on Full, and 0.88 / 0.88 with term N. Only term N
    reaches 80% under both mechanisms, and its third resolvable bin turns term N's verdict into
    "not reproduced". No bin in any variant is almost disjoint (d = 0.37–0.58 against 0.25), so the
    line between "undetermined" and "not reproduced" is this one bin's power.
  - **Metal-rich bins and power models.** The metal-rich bins have no valley in the data and power 0.
    Every power model is valid: true d ≤ 0.04, with young edge 7.0 Gyr (6.5 Gyr for [0.1, 0.3)), as
    checked before the run.
  - **Floor 0.20 sensitivity.** Same verdict in all three variants. The power models of [−0.3, −0.1) and [0.1, 0.3) change but
    their power does not; only [−0.1, 0.1)'s power changes, to
    0.04 / 0.06 (term E), 0.60–0.68 (term N) and 0.36–0.52 (Full), and its data d is 1 anyway.
- **R3-SEL / R4-SEL.**
  - **Recovery and primacy.** Term E's recovery passes under both mechanisms (σ bias −0.051 / −0.066
    Gyr, a bias +0.090 / +0.072 Gyr/dex, none near tolerance), so S15 term E is primary. Term N's
    recovery fails under both (σ bias −0.142 / −0.168), so term N gives "cannot determine" for R3 and
    R4. That is why both labels are "selection-term sensitive": the qualifier reflects term N's
    failed recovery, not a contrary term-N verdict.
  - **Sample A fit and robustness.** Sample A with term E: τ̄0 = 8.72 ± 0.02 Gyr, a = −4.06 ± 0.04
    Gyr/dex, σ_sel = 2.55 ± 0.01 Gyr (bootstrap s.d. 0.009), span 6.09 Gyr; the old term gave 8.07,
    −4.00, 2.67 and 6.00. The R3 robustness fits span 6.01 (Full), 6.25 (a² e_[Fe/H]² added), 6.13
    (f = 0.8) and 5.93 (f_max = 2.70, recomputed from term E's σ_sel), all inside 4.5–6.5. R4's set
    gives σ_sel = 2.58 (Full) and 2.50.
  - **Extra term-E fits (no verdict).** Spans 5.69 ([Fe/H] < −0.2), 6.26 (< 0), 5.81 (edge-drop) and
    6.08–6.09 (untruncated, 0.02 Gyr grid, 40 classes, no compression), with σ_sel 2.47–2.57.
  - **Fig. 2e with term E (no verdict).** τ̄0 = 8.14, a = −4.69, σ = 2.57, span 7.03 Gyr (XR22: 9.38,
    −3.8, 0.82, "5–6 Gyr").
- **Intrinsic-SEL.**
  - **Term E fit.** Sample B gives σ<sub>int</sub> = 0.748 ± 0.009 Gyr (f<sub>bg</sub> = 0.44). The four mock biases are
    −0.003 and −0.016 (identifiability) and +0.067 and +0.049 (misspecification), all within 0.1. With
    SE = 0.0098 (the s.d. over the identifiability mocks), 0.748 + 1.645 SE = 0.764 < 0.82, so the
    label is confirmed.
  - **Error-scale refits.** At f = 0.8 the refit gives 0.814, and 0.814 ± 1.645 SE straddles 0.82, so
    "cannot determine". At f_max = 2.70 it gives 0.170, confirmed. The label is therefore "not
    robust".
  - **Term N.** It gives 0.717 at f = 1, 0.780 at f = 0.8 and 0.159 at f<sub>max</sub>: confirmed, robust. The
    bare labels agree, so intrinsic-SEL is selection-term robust.
- **Reported without verdict (SEL-6, SEL-7).**
  - **Pass tables.** The pass fraction π depends on observed age, not monotonically: 0.54–1.00 across slices and
    bins. In the metal-poor slice it rises from about 0.6 in the youngest bin to about 1.0 in the oldest. The data's S15 fraction of each parent is 0.83–0.95.
  - **Mock pass rates.** The mocks' mean pass rate is within −0.053 to +0.025 of the data's, and the
    R1 S15 mocks pass up to 5 points less often than the data.
  - **R2 deconvolved latent Gaussian.** μ = 12.61 Gyr with term E and 12.73 with term N (σ = 2.24 /
    2.21), against 12.19 with the old term on S15 and 12.59 on Full.
  - **SEL-2 diagnostic (original generator, r independent of τ).** σ bias +0.025 / +0.022 with term E
    and −0.014 / −0.024 with term N, and |a bias| ≤ 0.071. With age-independent errors both new
    terms recover σ. Term N fails only when the mocks carry the data's age dependence of r.
  - **SEL-7 variants.** 0.5 Gyr pass bins: σ<sub>sel</sub> 2.55, span 6.09, σ<sub>int</sub> 0.752. One slice: 2.53, 6.39,
    0.741.
- **Reading after the referee (post hoc, 2026-11-20; the -SEL labels above stand as pre-registered).**
  1. **R1-SEL's undetermined / not-reproduced line.** It is the power of bin [−0.7, −0.5), and that
     power is limited by mock fits that find no valley.
     - Power mocks of this bin that find a valley always find a deep one (median d 0.008–0.027). The
       misses are mocks without a valley: 10 and 21 of 50 for term E, 6 and 6 for term N, 15 and 13
       for Full.
     - BIC chose K = 1 in 2 and 4 of the term-E mocks (term N 0 and 3, Full 4 and 1). Each mock has
       40,000–46,000 stars drawn from a two-component model, so a converged K = 2 fit would not be
       expected to lose to K = 1 on BIC. Our inference is that the K ≥ 2 fits failed (a local optimum
       or a non-finite likelihood); the checkpoints store only the chosen K.
     - Mock fits start only from the data fit and 2 perturbations (rule of 2.0; point 5 of the
       original referee).
     - The label therefore measures the mock optimiser as much as the data. If this bin were
       resolvable, all three variants would read "not reproduced": no bin is almost disjoint (data
       d = 0.37–0.58, while power mocks in the two resolvable bins give d ≈ 0.03–0.06).
     - A diagnostic rerun of this bin with data-independent starts is registered (T-045; done, below:
       the misses are local optima of the mock fits).
     - The metal-rich bins have power 0 because K ≤ 4 Gaussians smear the generating model's uniform
       young edge: their power mocks give d ≈ 0.29–0.48 against a true 0.016–0.04. That is a limit
       of the density model, not of the data.
  2. **Term N's failed recovery and the R3/R4 qualifier.** The evidence points to the SEL-2
     generator as the cause of term N's failure (an inference: the original generator also differs by
     drawing r jointly with [Fe/H]).
     - The τ-keyed r pools are binned in observed age, so their pass fractions already contain the age
       dependence created by the errors themselves (SEL-10).
     - The recovery mocks pass 1.2–1.9 points less often than the data (term E 0.843 / 0.849, term N
       0.844 / 0.850, against 0.862),
       while the original generator matches the data (0.856 / 0.862) and term N recovers under it
       (σ bias −0.014 / −0.024).
     - So "selection-term sensitive" on R3/R4 records which generator is adopted, not a contrary
       result. Term N's span (6.19) lies in the R3 band, and its σ_sel (2.49) fails R4.
  3. **Term E's assumption.** SEL-1 calls the violation of term E's assumption under e = r·τ "second
     order". At fixed A, e/A depends on τ through z, so the violation is first order (corrected here;
     the frozen text is left as it was). Term E recovers within tolerance under both mechanisms
     anyway.
  4. **Intrinsic-SEL's margin.** The margin to 0.82 (0.072 Gyr) is comparable to:
     - the f = 0.8 shift (+0.065),
     - the misspecification mock biases (+0.049 / +0.067), and
     - the term E–N difference (−0.03).

     f_max drives σ_int to 0.17, so only the f = 0.8 refit can break the label. By linear
     interpolation, "confirmed" holds for f ≳ 0.83, a bound nothing here fixes. All mocks keep a
     Gaussian old component.

- **Diagnostic refit of the deciding bin (T-045; exploration, post hoc, 2026-11-20; the -SEL labels
  above stand).** Script `explore/t045_r1sel_power_refit.py` (about 20 min, cache only). It rebuilt bin
  [−0.7, −0.5)'s data fits (identical to `r1_sel.json`: d, K and all mixture parameters, difference 0)
  and regenerated its six power sets with the SEL-8 streams; the original mock fits reproduce every
  recorded d and valley flag (300 of 300) and every checkpointed K. It then refitted each catalogue with
  data-independent starts (the 2.0 quantile starts, 8 per K, K = 1–5, own stream) and kept, for each K,
  the better of the two fits.

  | Variant, mechanism | Power, recorded | Mocks without a valley | NLL rises with K (original fits) | Power, better fits | d of better fits, 95th percentile |
  |---|---|---|---|---|---|
  | S15 term E, e = r·τ | 0.80 | 10 | 29 of 50 | 1.00 | 0.017 |
  | S15 term E, e = r·A | 0.58 | 21 | 27 | 1.00 | 0.015 |
  | S15 term N, e = r·τ | 0.88 | 6 | 38 | 1.00 | 0.009 |
  | S15 term N, e = r·A | 0.88 | 6 | 37 | 1.00 | 0.009 |
  | Full, e = r·τ | 0.70 | 15 | 37 | 1.00 | 0.009 |
  | Full, e = r·A | 0.74 | 13 | 35 | 1.00 | 0.009 |

  - **The misses are local optima of the mock fits.** In 27–38 of 50 mocks per set the original fits'
    NLL rises from some K to K + 1, which the global optima of nested models cannot do, so the original fits missed those optima; with the independent starts
    it never does (0 of 300), and the better fits never do either. Every missed mock has a K ≥ 2 fit
    whose NLL the independent starts lower by at least 1,500. L-BFGS-B reported success for every fit,
    so the convergence flag does not detect these optima.
  - **With the better fits** BIC chooses K = 3 in 43–47 of 50 mocks and K = 4 in the rest (never K = 1
    or 2), every mock has a valley, and no mock that passed under the original fits fails. Power is
    1.00 in all six sets. It stays at or above 0.80 unless refitted null sets lower d* below 0.016 (the
    largest 80th percentile of d over the sets); the original fits found no valley in any of the bin's
    200 null mocks per variant, but those fits used the same optimiser, so this is not shown.
  - **What this means for R1-SEL (post hoc; the pre-registered label stands).** With converged mock fits
    bin [−0.7, −0.5) would be resolvable in all three variants. Each variant would then have three
    resolvable bins and none almost disjoint (data d = 0.37–0.58 against d* ≤ 0.25), which the 2.1 rule
    reads as "not reproduced". So the lost power of bin [−0.7, −0.5) is an artefact of the mock optimiser, as the
    referee inferred, and R1-SEL would read "not reproduced" if the null sets and the other resolvable
    bins hold up under the same refit. That is not tested here: better null fits could find valleys and
    lower d* from its cap 0.25, and the two other resolvable bins are more exposed to that than bin [−0.7, −0.5)
    (their recorded power mocks reach d = 0.03–0.14; power 1.00 at d* = 0.25); the metal-rich bins'
    power 0, attributed above to the density model, may also be partly optimiser-limited. A pre-registered rerun of R1-SEL with
    data-independent starts in every mock fit is registered as T-049 (done 2026-11-21, section 5.2:
    d* stayed at its cap (bin [0.1, 0.3)'s null sets gained 5 valleys, none passing) and the
    metal-poor bins held up, and R1-SEL-FIT reads "not reproduced (robust;
    selection-term robust)").

### 5.2 R1-SEL-FIT: R1-SEL rerun with data-independent starts in every mock fit (T-049; run 2026-11-20/21)

Pre-registered in section 2.6 (2026-11-20). Run with `"parts": ["selfit"]` (`python -m astrolab run 010`)
on an otherwise idle machine. The first session started on the evening of 2026-11-20. The 15 R1 data
fits passed the check. After the first set (k = 0, the S15 term-E skew-normal null set of bin
[−0.7, −0.5), about 10.9 s per mock) the projection was 16.17 h against the 12 h limit. The run
therefore stopped at 19:25 under the SEL-8 rule, with 157 mocks checkpointed
(`mocks.resumes[0].stopped`). On 2026-11-21 the user consented to resume with a 24 h limit (`log.md`;
`mocks.resumes[0].consent`, `mocks.stop_limit_h`); the number of mocks did not change. The resumed
session started at 03:12 and finished at 08:13 local time (13:13 UTC, `run_info_selfit.json`).

The stop rule counted 5.30 h of elapsed time over both sessions (`mocks.elapsed_h_total`); the resumed
session ran 5.11 h, data fits included (`runtime_h`). The 5,400 mocks (108 sets of 50: 90 main sets
and 18 floor-0.20 sets) took 5.29 h of fit time, against 2.6's estimate of 4.5–5 h. That is 3.53 s per
mock on average (`per_set[].mean_s_per_mock`):
- by variant, 4.67 s for S15 term E, 2.80 s for term N and 3.11 s for Full (T-045: about 4.2 and 2.4 s);
- by kind, 4.08 s for null mocks, and 2.62 s and 3.20 s for power mocks at floors 0.12 and 0.20.

Per-mock seeds make the numbers independent of the stop.

New files: `r1_selfit.json`, `provenance_selfit.json` and `run_info_selfit.json`. `r1_sel.json` and
every recorded label are unchanged. R1-SEL-FIT is a rerun of R1-SEL with improved mock fits, not a
correction of it: R1-SEL's label in section 5.1 stands as that block's pre-registered outcome.

- **Checks (2.6): all passed.** The 15 R1 data fits equal `r1_sel.json` within 10⁻⁹
  (`data_fit_mismatches` is empty). Fit (o) reproduces the recorded d and valley flag of all 5,400
  mocks (`mock_reproduction`: 0 mismatches). No mock had a non-finite likelihood (`nonfinite` is
  empty).
- **Label: R1-SEL-FIT is "not reproduced (robust; selection-term robust)"** (`label`), the outcome 2.6
  stated as expected. Every variant has 4 of 5 bins resolvable and none almost disjoint (data
  d = 0.367–0.580 against d* = 0.25), so the 2.1 rule gives "not reproduced" (`variants.<v>.verdict`).
  Full gives the same verdict (robust), and so does S15 term N (selection-term robust). This holds under the catalogue's quoted age errors: the power mocks are drawn and fitted with them (f = 1), so a nearly disjoint latent split blurred by larger true errors is not excluded (referee, section 6, point 1; error-scale test T-054, section 5.3: robust up to 1.5 times the quoted errors); and the power model is the most favourable shape, so the label means the data do not show XR22's idealised split (point 2).
- **Floor 0.20.** The label is the same (`label_floor_sensitivity`), with 4 of 5 bins resolvable in
  each variant (`floor_sensitivity.<v>`).
- **The verdict does not depend on the metal-rich bins.** The three metal-poor bins have power 1.00 in
  every variant, which already gives three resolvable bins.

| Variant | Resolvable bins, R1-SEL → R1-SEL-FIT | Almost disjoint | Verdict, R1-SEL → R1-SEL-FIT |
|---|---|---|---|
| S15 term E (primary) | 2 → 4 | 0 → 0 | undetermined → **not reproduced** |
| S15 term N | 3 → 4 | 0 → 0 | not reproduced → **not reproduced** |
| Full | 2 → 4 | 0 → 0 | undetermined → **not reproduced** |
| Label | – | – | undetermined (robust; selection-term sensitive) → **not reproduced (robust; selection-term robust)** |

Per bin, R1-SEL (`recorded_r1_sel`) next to R1-SEL-FIT (`variants.<v>.bins[i]`). Power is given under
e = r·τ / e = r·A. The FPR is the largest realised false-positive rate over the four null sets. The
data d values do not change (data fits unchanged); d = 1 means no valley.

| Variant | Bin [Fe/H] | Data d | Power, R1-SEL | Power, R1-SEL-FIT | FPR / q<sub>s</sub> / d*, R1-SEL → R1-SEL-FIT | Resolvable, R1-SEL → R1-SEL-FIT |
|---|---|---|---|---|---|---|
| S15 term E | [−0.7, −0.5) | 0.410 | 0.80 / 0.58 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | no → **yes** |
| S15 term E | [−0.5, −0.3) | 0.579 | 1.00 / 1.00 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | yes → yes |
| S15 term E | [−0.3, −0.1) | 0.502 | 1.00 / 1.00 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | yes → yes |
| S15 term E | [−0.1, 0.1) | 1 | 0 / 0 | 0.84 / 0.92 | 0 / 0.25 / 0.25 → same | no → **yes** |
| S15 term E | [0.1, 0.3) | 1 | 0 / 0 | 0.36 / 0.32 | 0 / 0.25 / 0.25 → same | no → no |
| S15 term N | [−0.7, −0.5) | 0.367 | 0.88 / 0.88 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | yes → yes |
| S15 term N | [−0.5, −0.3) | 0.580 | 1.00 / 1.00 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | yes → yes |
| S15 term N | [−0.3, −0.1) | 0.482 | 1.00 / 1.00 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | yes → yes |
| S15 term N | [−0.1, 0.1) | 1 | 0 / 0 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | no → **yes** |
| S15 term N | [0.1, 0.3) | 1 | 0 / 0 | 0.50 / 0.56 | 0 / 0.25 / 0.25 → same | no → no |
| Full | [−0.7, −0.5) | 0.386 | 0.70 / 0.74 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | no → **yes** |
| Full | [−0.5, −0.3) | 0.579 | 1.00 / 1.00 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | yes → yes |
| Full | [−0.3, −0.1) | 0.479 | 1.00 / 1.00 | 1.00 / 1.00 | 0 / 0.25 / 0.25 → same | yes → yes |
| Full | [−0.1, 0.1) | 1 | 0 / 0 | 0.98 / 0.98 | 0 / 0.25 / 0.25 → same | no → **yes** |
| Full | [0.1, 0.3) | 1 | 0 / 0 | 0.44 / 0.36 | 0 / 0.25 / 0.25 → same | no → no |

Floor-0.20 power sets. Only three bins have their own power model at floor 0.20; the null sets, d*
and the other bins are shared with the primary. R1-SEL is from `r1_sel.json` `floor_sensitivity`,
R1-SEL-FIT from `floor_sensitivity.<v>.bins[i]`. In R1-SEL the three verdicts at floor 0.20 were the
same as at floor 0.12.

| Variant | Bin [Fe/H] | Power, R1-SEL | Power, R1-SEL-FIT |
|---|---|---|---|
| S15 term E | [−0.3, −0.1) | 1.00 / 1.00 | 1.00 / 1.00 |
| S15 term E | [−0.1, 0.1) | 0.04 / 0.06 | 1.00 / 1.00 |
| S15 term E | [0.1, 0.3) | 0 / 0 | 0.34 / 0.30 |
| S15 term N | [−0.3, −0.1) | 1.00 / 1.00 | 1.00 / 1.00 |
| S15 term N | [−0.1, 0.1) | 0.68 / 0.60 | 1.00 / 1.00 |
| S15 term N | [0.1, 0.3) | 0 / 0 | 0.70 / 0.70 |
| Full | [−0.3, −0.1) | 1.00 / 1.00 | 1.00 / 1.00 |
| Full | [−0.1, 0.1) | 0.52 / 0.36 | 1.00 / 1.00 |
| Full | [0.1, 0.3) | 0 / 0 | 0.60 / 0.44 |

- **Reported without verdict (2.6, from `per_set`).**
  - **Valley flag changes: 334 of 5,400 mocks, all gains.** No mock lost a valley.
    - Null mocks: 5, all in bin [0.1, 0.3) (S15 term E 2, term N 1, Full 2). None of these valleys
      passes, so every FPR stays 0 and d* stays at its cap.
    - Primary power mocks: 306 (bin [−0.7, −0.5) 71, [−0.1, 0.1) 56, [0.1, 0.3) 179).
    - Floor-0.20 power mocks: 23.
  - **Pass changes: 825 mocks, all gains.** In every power set the new power minus the recorded
    power equals the number of changes. By kind: null 0, primary power 484 (bins [−0.7, −0.5) 71,
    [−0.1, 0.1) 286, [0.1, 0.3) 127), floor-0.20 power 341.
  - **NLL rising with K (K = 1–4).** Under (o) the NLL rises in 1,748 of 5,400 mocks: 509 null (508
    of them in bin [0.1, 0.3)), 737 primary power and 502 floor-0.20 power. Under the new fits it
    rises in 1: one null mock of Full, bin [0.1, 0.3), split-normal null, e = r·A (set k = 87).
  - **K chosen by BIC.** Under (o), K = 1 / 2 / 3 / 4 in 47 / 720 / 1,760 / 2,873 mocks. Under the
    new fits, 0 / 524 / 798 / 4,078.
    - Every power mock of the four bins above [−0.7, −0.5) now chooses K = 4.
    - In bin [−0.7, −0.5)'s power mocks, K = 3 in 273 of 300 and K = 4 in 27.
    - The null mocks of bin [0.1, 0.3) chose K = 2 in 599 of 600 under (o). Under the new fits they
      choose K = 2 in 524, K = 3 in 73 and K = 4 in 3.
  - **Bin [−0.7, −0.5) repeats T-045.** Its six power sets give the same K counts (K = 3 in 43–47 of
    50) and the same 95th percentiles of d (0.017, 0.015, 0.009, 0.009, 0.009, 0.009) as the
    diagnostic, as the shared stream intends.
  - **d of the new power mocks** (range of the set medians, and the largest 95th percentile;
    `d_new_quantiles_5_50_80_95`, both floors):
    - [−0.5, −0.3): 0.003–0.009, at most 0.011.
    - [−0.3, −0.1): 0.038–0.059, at most 0.069. R1-SEL's power mocks reached 0.14.
    - [−0.1, 0.1): 0.183–0.224, at most 0.259.
    - [0.1, 0.3): 0.234–0.275, at most 0.326.
    - The true d of the metal-rich power models is 0.016 and 0.038.
- **Reading (post hoc, 2026-11-21; no verdict).**
  - With converged mock fits, the null sets did not move d*, and the metal-poor bins kept or gained
    power. So R1-SEL's line between "undetermined" and "not reproduced" (section 5.1) was set by the
    mock optimiser, as the T-045 diagnostic suggested. With better mock fits all three variants read
    "not reproduced": the valleys present in the fits to the data (d = 0.37–0.58) are far from almost
    disjoint, under the quoted age errors (see the label bullet above).
  - Section 5.1 attributed the metal-rich bins' power 0 to the density model. That was only partly
    right. With better fits, bin [−0.1, 0.1) is resolvable in every variant, at both floors. In bin
    [0.1, 0.3) the power mocks still give median d ≈ 0.23–0.28 against a true 0.038, so its power stays
    at 0.30–0.70: the K ≤ 4 Gaussian smearing remains there.
  - The resolvability of bin [−0.1, 0.1) at floor 0.12 is narrow for S15 term E (power 0.84 under
    e = r·τ). This does not affect the verdict.

### 5.3 R1-ERR: error-scale power test of R1-SEL-FIT (T-054; run 2026-11-21/22)

Pre-registered in section 2.7 (2026-11-21). Run with `"parts": ["err"]` (`python -m astrolab run 010`) on
an otherwise idle machine with the default thread settings (`threads`; the first, single-threaded
attempt is described at the end of 2.7). One session, no stop: 4.21 h in all (`runtime_h`), of which
the 3,600 mocks took 4.02 h (`mocks.elapsed_h_total`, against 2.7's 2.5–3.7 h), the projection staying at
3.9–4.1 h against the 16 h limit. That is 4.01 s per mock on average: 5.76 s for S15 term E, 3.15 s for
term N and 3.12 s for Full; 3.68, 4.00, 4.10 and 4.26 s at f = 1.2, 1.5, 2.0 and 2.81
(`per_set[].mean_s_per_mock`). Cache only, no download.

New files: `r1_err.json`, `provenance_err.json` and `run_info_err.json`. `r1_sel.json`, `r1_selfit.json`
and every recorded label are unchanged; R1-ERR gives no R1 verdict.

- **Checks (2.7): all passed.** (a) The 9 data fits of the metal-poor bins equal `r1_sel.json` within
  10⁻⁹ (`checks.data_fit_mismatches` is empty). (b) The generator at f = 1 reproduces the recorded d and
  valley flag of all 18 R1-SEL-FIT mocks (`checks.generator_f1`: 18 of 18). Every f is feasible (no
  generator failure in any set), no set has a non-finite result, and no star was dropped by the redraw
  limit (`per_set[].dropped_by_redraw_limit` = 0 everywhere).
- **Label: R1-ERR is "robust up to f = 1.5 (one bin explainable from f = 2.0: [-0.3, -0.1))"**
  (`label`, case 5). In S15 term E, E(1.2) = E(1.5) = 0, E(2.0) = 1 (bin [−0.3, −0.1)) and
  E(2.81) = 0 (`variants.S15E.per_f`), so no f has E ≥ 2 and X = 1.5. The median rule gives the same
  label (`label_median_rule`). The outcome is one of those 2.7 listed as foreseeable ("robust up to
  f = 1.5"), and the hand estimate there (recovered d below 0.37 at f ≤ 1.5, bin [−0.3, −0.1) first to
  reach) held.
- **Reported labels (they do not qualify the primary).** S15 term N: "robust up to f = 1.5 (one bin
  explainable from f = 2.0: [-0.3, -0.1), [-0.5, -0.3))" (bin [−0.3, −0.1) at f = 2.0, bin
  [−0.5, −0.3) at f = 2.81). Full: **"sensitive at f = 2.81"**: at f = 2.81 bin [−0.5, −0.3) reaches in
  3 of 50 mocks (e = r·τ, exactly the threshold; 95% interval 0.013–0.165) and bin [−0.3, −0.1) in 35 of
  50 (e = r·τ). By the median rule both read "robust up to f = 1.5 (one bin explainable from f = 2.0:
  [-0.3, -0.1))".

Per bin in S15 term E: data d (R1-SEL-FIT), the median fitted d of the 50 power mocks under e = r·τ / e = r·A
(`per_set[].d_pct_5_50_80_95`, 50th), and n_reach of 50 under each mechanism. A median of 1 means that no
mock had a valley.

| Bin | Data d | f = 1.2 | f = 1.5 | f = 2.0 | f = 2.81 |
|---|---|---|---|---|---|
| [−0.7, −0.5) | 0.410 | 0.028 / 0.025; 0, 0 | 0.052 / 0.053; 0, 0 | 0.141 / 0.147; 0, 0 | 0.357 / 0.381; 0, 0 |
| [−0.5, −0.3) | 0.579 | 0.027 / 0.025; 0, 0 | 0.092 / 0.086; 0, 0 | 0.286 / 0.222; 0, 0 | 0.471 / 0.494; 1, 0 (3 without a valley) |
| [−0.3, −0.1) | 0.502 | 0.112 / 0.117; 0, 0 | 0.252 / 0.256; 0, 0 | 0.614 / 0.688; **50, 50** | 1 / 1; 0, 0 (all 50 without a valley) |
| E(f) | – | 0 | 0 | 1 | 0 |

- **The ladder is not monotone in bin [−0.3, −0.1).** At f = 2.0 every mock's valley is shallower than
  the data's (d 0.54–0.76). At f = 2.81 the blurred split has no valley at all in S15 (all 200 mocks of
  term E and term N; Full: 50 of 50 under e = r·A, 15 of 50 under e = r·τ). A dip that is
  not there does not reproduce the data's dip, so 2.7 counts these mocks out of n_reach; this is why
  E(2.81) = 0 in S15 term E. X is defined over every f′ ≤ f, so E(2.81) = 0 does not raise X above 1.5.
  So in term E bin [−0.3, −0.1) is explainable at f = 2.0 only, although the pre-registered qualifier
  reads "from f = 2.0". That term E reads "robust" and Full "sensitive at f = 2.81" rests on bin
  [−0.5, −0.3) reaching in 1 against 3 of 50 mocks, within the 50-mock precision of 2.7 (referee, point 2).
- **Other per-set numbers.** n_reach is 0 of 50 (95% interval 0–0.071) in every set at f ≤ 1.5. The fit
  chose K = 4 in every mock at f ≥ 1.5 (K = 3 in some mocks of bin [−0.7, −0.5) at f = 1.2). No mock's NLL rises
  with K after the better-fit rule (`nonmonotone` = 0); under fit (o) alone it does in 1,020 of 3,600
  (`o_nonmonotone`), so the data-independent starts mattered here as in 2.6. The mean pass rates of the
  S15 mocks (0.83–0.94) track the data's S15 fractions (0.872, 0.909, 0.935), a little lower at larger f.
- **The power model is younger than the data.** The mocks' median observed age is 6.3–6.6, 5.4–5.5 and
  4.7–4.8 Gyr in the three bins, against the data's 8.85, 7.43 and 6.02 Gyr; their 5th percentile is
  about 1.8–2.0 Gyr against 2.4–4.2 Gyr (`age_pct_5_50_95_median_over_mocks`, `data_age_pct_5_50_95`).
  The idealised split puts more weight in its young uniform component than the data have. Their
  95th percentile reaches the data's at f = 2.0 in the two lower bins (14.5 against 14.3 Gyr; 12.73
  against 12.72 Gyr) and passes it at f = 2.81 there (15.4, 13.4 Gyr); in bin [−0.3, −0.1) it stays at or
  below the data's (11.2 against 11.27 Gyr). This is reported, not part of any rule.
- **The 2.1 verdict R1 would read at f** (`variants.<v>.per_f.<f>.r1_verdict_at_f`; power at d* = 0.25
  in the R1-ERR bins, the rest from R1-SEL-FIT): "not reproduced" in every variant at f = 1.2 and 1.5. At f = 2.0 it is "undetermined" in S15 term E, where bin [−0.3, −0.1) loses its
  power at 0.25 (0.00) and bin [−0.5, −0.3) keeps 0.28 / 0.80, and "not reproduced" in term N and Full.
  At f = 2.81 it is "undetermined" in every variant.
- **Companion data refit (not decisive).** Refitting the data bins with f × e<sub>Age</sub> lowers their d: in
  S15 term E 0.342 / 0.574 / 0.417 at f = 1.2, 0.246 / 0.546 / 0.348 at 1.5, 0.078 / 0.465 / 0.227 at
  2.0 and 0.057 / 0.271 / 0.160 at 2.81 (`companion_refits`; K = 4 and a valley in every refit). So if the
  true errors were twice the quoted ones and the fit knew it, two of the three bins would show a valley
  below d* = 0.25, and at f = 2.81 all three would in term N and Full. Without a mock calibration at that
  f this does not show an almost-disjoint split.
- **Reading (post hoc, 2026-11-22; no verdict).**
  - R1-SEL-FIT's "not reproduced" does not rest on the quoted errors being exact. If the true errors are
    up to 1.5 times the quoted ones, XR22's idealised split, fitted as the data are fitted, leaves valleys
    far deeper than the data's in all three metal-poor bins (n_reach 0 of 50 in all 36 sets), under both
    error mechanisms and in all three variants.
  - At about twice the quoted errors, the bin with the smallest gap, [−0.3, −0.1), no longer separates
    the two readings: the blurred split reaches the data's d there. At 2.81 the two other bins come
    close (term N and Full reach in [−0.5, −0.3)). At these scales 2.7 already noted that XR22's own
    0.82 Gyr width would leave no room for the added error variance (f ≳ 1.4), and the mocks' observed
    ages are wider than the data's. f_max = 2.81 is a heuristic upper value, not a supported scale.
  - So the remaining room for XR22's idealised split is an age error about twice as large as quoted.
    Whether that is plausible is outside R1-ERR (2.7; Shariat, El-Badry & Bhattacharjee 2025, 11 wide
    pairs, find the quoted errors consistent).
  - This is a statement about XR22's idealised split, not about every split (referee, point 1). The
    power model is younger than the data and its gap starts at the 7.0 Gyr young edge, while the data's
    valleys lie at 7.5–9.8 Gyr; n_reach compares depth, not position. A split with more stars at 7–10 Gyr
    could fill its valley at a smaller f. The companion refits point the same way: with f in the fit the
    data's valleys deepen (below 0.25 in all three bins of term N and Full at f = 2.81, at 9.6–10.9 Gyr),
    so R1-SEL-FIT's "not reproduced" plausibly needs f ≲ 2 (referee, point 3). Neither is calibrated; a
    test with f in the likelihood and a data-matched power model is registered as T-059.

### 5.4 R1-ERRCAL: R1 calibrated at enlarged age errors with the error scale in the fit (T-059; run 2026-11-22/23)

Pre-registered in section 2.8 (2026-11-22). Run with `"parts": ["errcal"]` (`python -m astrolab run 010`) on
an otherwise idle machine with the default thread settings. It took three sessions. The first (2026-11-22
10:03) was ended after about 6.1 h by Claude Code because the system ran short of memory; this was neither
the 16 h stop rule nor a program error. A first resume on 2026-11-23 was refused by the lock file the
ended process had left. With the user's consent the stale lock was deleted and the run resumed at 06:11;
it replayed 3,334 checkpointed mocks and finished at 08:15. Before any mock, every session must reproduce
the data and null fits at f exactly (amendment 11); the resumed session did. The mocks took 8.13 h in all
(`mocks.elapsed_h_total`, against 2.8's estimate of 6–8 h); the last session took 2.07 h (`runtime_h`).
That is 5.41 s per mock on average: 8.72 s for S15 term E, 3.74 s for term N and 3.76 s for Full; 6.13 s
at f = 2.0 and 4.69 s at 2.81 (`per_set[].mean_s_per_mock`). Cache only, no download.

`r1_errcal.json` describes the last session only. `mocks.resumed` is false and `mocks.resumes` is empty
because they record only stops by the 16 h rule, and `threads` holds the last session's settings
(referee, point 6). The interruptions are recorded here and in `log.md`.

New files: `r1_errcal.json`, `provenance_errcal.json` and `run_info_errcal.json`. `r1_sel.json`,
`r1_selfit.json`, `r1_err.json` and every recorded label are unchanged.

- **Checks (2.8): all passed.** (a) The 18 data fits at f equal R1-ERR's companion refits within 10⁻⁹
  (`checks.data_fit_mismatches` is empty). No generator failure, no non-finite result, and no star dropped
  by the redraw limit in any set.
- **Label: R1-ERRCAL (S15 term E, primary) is "at f = 2.0: not reproduced; at f = 2.81: not
  reproduced"** (`label`). Term N and Full both read "at f = 2.0: not reproduced; at f = 2.81:
  reproduced" (`labels`). These are the outcomes 2.8 guessed.
- **Why.** In all 18 cases (two f × three variants × three bins), d* is at its cap of 0.25. In every null
  set either fewer than 3 mocks have a valley, or the 3rd smallest null d is at least 0.358. The power is
  0.90–1.00. So four bins are resolvable in every case: the three metal-poor bins, plus [−0.1, 0.1) from
  R1-SEL-FIT. The verdict therefore turns on how many metal-poor bins have a data valley with d < 0.25:

| f | Variant | Data d at f: [−0.7, −0.5) / [−0.5, −0.3) / [−0.3, −0.1) | Valley age at f (Gyr) | Almost disjoint | Median young-side edge (Gyr) | Verdict |
|---|---|---|---|---|---|---|
| 2.0 | S15 term E | 0.078 / **0.465** / 0.227 | 9.63 / 9.78 / 9.78 | 2 | 9.200 | not reproduced |
| 2.0 | S15 term N | 0.054 / **0.430** / 0.203 | 9.93 / 9.78 / 9.78 | 2 | 9.275 | not reproduced |
| 2.0 | Full | 0.052 / **0.421** / 0.205 | 9.88 / 9.78 / 9.78 | 2 | 9.250 | not reproduced |
| 2.81 | S15 term E | 0.057 / **0.271** / 0.160 | 10.98 / 10.23 / 9.63 | 2 | 9.275 | not reproduced |
| 2.81 | S15 term N | 0.063 / 0.242 / 0.145 | 10.93 / 10.23 / 9.58 | 3 | 9.375 | **reproduced** |
| 2.81 | Full | 0.054 / 0.232 / 0.142 | 10.93 / 10.18 / 9.58 | 3 | 9.325 | **reproduced** |

- **Other per-set numbers.**
  - Null sets: a valley appears in 0–52% of the mocks. In bins [−0.5, −0.3) and [−0.3, −0.1) it appears
    in 0–2 of 50 in every set except two with 3 of 50 (both f = 2.81, bin [−0.5, −0.3), split-normal: S15 term E
    with e = r·τ, q_s = 0.839; term N with e = r·A, q_s = 0.885). Wherever q_s is defined it is at least
    0.358; single null mocks reach lower (smallest valley d 0.142, in bin [−0.7, −0.5) of term N at f = 2.81,
    where the false-positive rate at d* is 0.02 in two sets).
  - Power mocks: median d is 0.003–0.060. Their median valley ages are 8.1–9.4 Gyr; the data's at f
    are 9.6–11.0 Gyr.
  - The fit chose K = 4 in 4,240 of the 5,400 mocks, K = 3 in 1,152 and K = 2 in 8. No mock's NLL
    rises with K after the better-fit rule; under fit (o) alone it does in 734 mocks.
- **Reading (post hoc, 2026-11-23; no verdict on XR22's claim).**
  - If the true errors were twice the quoted ones and the fit knew it, R1 would still read "not
    reproduced" in every variant. Bin [−0.5, −0.3)'s deconvolved dip (d 0.42–0.47) stays far shallower
    than the 0.25 an almost-disjoint split needs.
  - At 2.81 times the quoted errors the margins are small:
    - the primary term E reads "not reproduced" by 0.021 in d in that bin;
    - term N and Full read "reproduced" by 0.008 and 0.018 in d, and by 0.125 and 0.175 Gyr in the
      median edge (limit 9.5 Gyr);
    - the data's d has no uncertainty in the rule.

    The difference between the primary label and the other variants lies within these margins
    (referee, point 3).
  - The calibration constrains less than its rule suggests. d* is at its cap and the power is near 1 in
    all 18 cases, so at both f the verdict comes down to "data d < 0.25 in three bins and median edge
    ≤ 9.5 Gyr" (referee, point 1).
  - The deep dips at f are partly a property of the deconvolution itself:
    - in 15 of the 18 data fits at f one component sits at the lower width bound, σ = 0.10 Gyr: the
      oldest in bin [−0.3, −0.1) (9.9–10.1 Gyr) and in bin [−0.5, −0.3) at 2.81 (10.6 Gyr), and in bin
      [−0.7, −0.5) the one at 7.7 Gyr (f = 2.0) or 11.4 Gyr (2.81). The exceptions are the three fits of bin
      [−0.5, −0.3) at f = 2.0, whose narrowest width is 0.30–0.31 Gyr and whose dips are the shallow ones
      (d 0.42–0.47);
    - in bin [−0.7, −0.5) another component sits at the upper bound of the mean, 25 Gyr;
    - a narrow peak lowers d by construction.

    Mocks drawn and fitted with the same f cannot test whether a fit with too large an f creates such
    dips. That test, null mocks drawn with f = 1 or 1.5 and fitted with 2.0 or 2.81, is registered as
    T-064 (referee, points 2 and 10).
  - The power model does not look like the data at f. Its valleys lie at 8.1–9.4 Gyr; the data's lie at
    9.6–11.0 Gyr, with young-side edges at 9.0–9.8 Gyr. In term N and Full, "reproduced at 2.81"
    therefore means dips below 0.25 with a median edge before 9.5 Gyr, not an 8 Gyr split of XR22's
    shape (referee, point 4; 2.8 kept the idealised split and stated the direction of that choice).
    Bin [−0.7, −0.5)'s valley at 10.93–10.98 Gyr lies on the last cells of the 5–11 Gyr window.
  - Taken with R1-ERR: when the fit uses the quoted errors, R1-SEL-FIT's "not reproduced" is robust up to
    1.5 times them, and from 2.0 one bin becomes explainable (R1-ERR). When the fit knows the error scale,
    R1 still reads "not reproduced" at 2.0 in every variant (R1-ERRCAL). At 2.81 times the quoted errors it
    depends on the selection-term variant. f = 2.81 is a
    heuristic upper value (2.0), and Shariat, El-Badry & Bhattacharjee 2025 find the quoted errors
    consistent with 11 wide pairs.

### 5.5 R1-ERRMM: mismatched-f null and bootstrap of the data's d at f = 2.81 (T-064; run 2026-11-23/24)

Pre-registered in section 2.9 (2026-11-23). Run with `"parts": ["errmm"]` (`python -m astrolab run 010`) with the
default thread settings, in two sessions. The first (2026-11-23, evening) ran while study 012's run was also
running; Claude Code ended it because the system ran short of memory (neither the 16 h stop rule nor a program
error). By then 1,942 mocks were checkpointed: the resumed session's first projection counts 72 replayed plus
1,870 more checkpointed (`log.md` first gave 1,934, the count at the last progress line; corrected there). With
the user's consent (2026-11-24) the stale lock was deleted, after checking that no study-010 process was running,
and the run resumed at 12:25 from the checkpoints with the same PARAMS, alone on the machine. The first session
thus ran alongside study 012, contrary to 2.9's plan of an otherwise idle machine; the results are unaffected
(each mock and replicate has its own deterministic streams, and check (a) passed in both sessions). The run finished at 16:04 (13,143 s, `runtime_h` 3.65). Mocks and replicates took 7.28 h in all
(`mocks.elapsed_h_total`, against 2.9's estimate of 6.5–8.5 h). That is 6.25 s per mock on average (9.57 s
for S15 term E, 4.88 s for term N, 4.31 s for Full; `per_set[].mean_s_per_mock`) and 4.04 s per replicate fit
(`mocks.boot_mean_s`). Peak memory was 3,742 MB in part A and 5,144 MB in part B (`memory_peak_mb`). Cache
only, no download.

As for R1-ERRCAL, `mocks.resumed` is false and `mocks.resumes` is empty, because they record only stops by the
16 h rule, and `threads` holds the last session's settings (referee, point 8). The interruption is recorded
here and in `log.md`.

New files: `r1_errmm.json` (699 kB), `provenance_errmm.json` and `run_info_errmm.json`. The four files read
(`r1_sel.json`, `r1_selfit.json`, `r1_err.json`, `r1_errcal.json`; SHA-256 in `inputs_sha256`) and every
recorded label are unchanged.

- **Checks (2.9): all passed.** (a) The fits at 1.5 reproduce R1-ERR's companion refits and the star counts
  (`checks.input_and_fit_mismatches` is empty). All 72 sets have 50 mocks; no generator failure (`gen_fail` 0),
  no non-finite result and no star dropped by the redraw limit. Part B: no failed replicate in any variant.
- **Label: R1-ERRMM (S15 term E, primary) is "nulls drawn at f = 1.0: not reproduced; nulls drawn at
  f = 1.5: not reproduced"** (`label`). Term N and Full both read "nulls drawn at f = 1.0: reproduced; nulls
  drawn at f = 1.5: reproduced" (`labels`). Reading A: "unchanged" for term E; "robust to an f mismatch" for
  term N and Full at both g. 2.9 guessed that term N and Full would keep "reproduced" at g = 1.5 and possibly
  lose it at 1.0; they kept it at both.
- **Why.** Four bins are resolvable in every case (the three metal-poor bins, with power 0.90–1.00 at d*_mm, and
  [−0.1, 0.1) from R1-SEL-FIT). d*_mm falls below the cap 0.25 only in bin [−0.7, −0.5) at g = 1.0, where the
  skew-normal null sets give valleys with q<sub>s</sub> 0.224–0.261. There the data's d is far lower, so nothing changes.
  In the other two bins d*_mm is the cap. The verdicts are therefore R1-ERRCAL's at 2.81:

| g | Variant | d*_mm: [−0.7, −0.5) / [−0.5, −0.3) / [−0.3, −0.1) | Data d at 2.81 | d*_mm − data d | Almost disjoint | Median young-side edge (Gyr) | Verdict | Reading A |
|---|---|---|---|---|---|---|---|---|
| 1.0 | S15 term E | 0.243 / 0.25 / 0.25 | 0.057 / **0.271** / 0.160 | +0.186 / **−0.021** / +0.090 | 2 | 9.275 | not reproduced | unchanged |
| 1.5 | S15 term E | 0.25 / 0.25 / 0.25 | 0.057 / **0.271** / 0.160 | +0.193 / **−0.021** / +0.090 | 2 | 9.275 | not reproduced | unchanged |
| 1.0 | S15 term N | 0.238 / 0.25 / 0.25 | 0.063 / 0.242 / 0.145 | +0.175 / +0.008 / +0.105 | 3 | 9.375 | **reproduced** | robust to an f mismatch |
| 1.5 | S15 term N | 0.25 / 0.25 / 0.25 | 0.063 / 0.242 / 0.145 | +0.187 / +0.008 / +0.105 | 3 | 9.375 | **reproduced** | robust to an f mismatch |
| 1.0 | Full | 0.224 / 0.25 / 0.25 | 0.054 / 0.232 / 0.142 | +0.170 / +0.018 / +0.108 | 3 | 9.325 | **reproduced** | robust to an f mismatch |
| 1.5 | Full | 0.25 / 0.25 / 0.25 | 0.054 / 0.232 / 0.142 | +0.196 / +0.018 / +0.108 | 3 | 9.325 | **reproduced** | robust to an f mismatch |

- **Per-set numbers (descriptive, part A).**
  - Bin [−0.7, −0.5): 96–100% of the null mocks have a valley; q<sub>s</sub> is 0.224–0.353 at g = 1.0 and 0.281–0.435
    at 1.5; a valley with d < 0.25 occurs in 0–12% (g = 1.0) and 0–2% (1.5) of the mocks of a set. Their median
    valley ages are 9.35–9.55 Gyr; the data's at 2.81 are 10.93–10.98 Gyr.
  - Bin [−0.5, −0.3): valleys in 28–60% (g = 1.0) and 6–44% (1.5) of the mocks; q<sub>s</sub> 0.651–0.899; no null
    valley with d < 0.25. Median valley ages 8.73–9.05 Gyr; the data's 10.18–10.23 Gyr.
  - Bin [−0.3, −0.1): valleys in 0–1 of 50 mocks per set; q<sub>s</sub> is undefined (cap).
  - No null mock in any set has a valley with d below the data's d in its bin and variant
    (`frac_valley_d_lt_data` 0 in all 72 sets); the smallest d among the 1,576 null mocks with a valley is 0.180.
  - Width floor: the chosen fit has a component at σ = 0.1 Gyr in 10–32% (g = 1.0) and 2–16% (1.5) of the
    mocks of a set in bin [−0.7, −0.5), 0–4% in [−0.5, −0.3) and none in [−0.3, −0.1) (5.4% of all
    3,600). A component at μ = 25 Gyr: 0–4%.
  - The fit chose K = 4 in 3,295 mocks and K = 3 in 305. No mock's NLL rises with K after the better-fit rule;
    under fit (o) alone it does in 10.
- **Part B: bootstrap of the data's d at 2.81 (100 replicates per bin, shared by the variants).**

| Variant | R1-ERRCAL at 2.81 | Replicates with the same verdict | Reading B | Bin [−0.5, −0.3): d 16th / 50th / 84th percentile | Replicates with a valley and d < 0.25 in that bin |
|---|---|---|---|---|---|
| S15 term E | not reproduced | 93 of 100 | **stable under resampling** | 0.256 / 0.271 / 0.285 | 7 |
| S15 term N | reproduced | 69 of 100 | **unstable** | 0.228 / 0.243 / 0.256 | 71 |
| Full | reproduced | 91 of 100 | **stable under resampling** | 0.216 / 0.232 / 0.244 | 93 |

  - Replicate 100 (the unresampled data, fitted by the mock procedure) gives R1-ERRCAL's verdict in all three
    variants; its d equals R1-ERRCAL's data d within 1.2·10⁻⁴.
  - Other bins (16th–84th percentile of d): [−0.7, −0.5) 0.044–0.076 (term E), 0.012–0.074 (term N),
    0.036–0.069 (Full); [−0.3, −0.1) 0.150–0.166, 0.137–0.153, 0.135–0.150. A valley with d < 0.25 occurs in
    97–100% of the replicates of these bins. The recorded `d_sd` is not quoted: it counts d = 1 for the 2–3
    replicates without a valley in some of these bins, which inflates it to 0.12–0.15 (referee, point 7).
  - In every bin and variant 96–100% of the replicates have a component at σ = 0.1 Gyr; in bin [−0.7, −0.5)
    28–33% also have one at μ = 25 Gyr. Every replicate chose K = 4. Fit (i) was used in 0–1 replicates
    in bin [−0.5, −0.3), in 32–39 in [−0.7, −0.5) and in 5–15 in [−0.3, −0.1).
- **Reading (post hoc, 2026-11-24, after the referee; no verdict on XR22's claim).**
  - As registered, R1-ERRCAL's 2.81 verdicts hold against the mismatched-f null. Fitting the skew-normal and
    split-normal null families with F = 2.81 when they were drawn with the quoted errors (or 1.5 times them)
    does not create dips as deep as the data's: no null mock reaches the data's d in any bin.
  - The null families limit what this shows (referee, point 1). Every data fit at 2.81 (section 5.4) and
    96–100% of the bootstrap replicates have a component at the width floor σ = 0.1 Gyr, against 0–32% of the
    null mocks. The nulls are smooth and peak young; none has a sharp old edge. A unimodal latent distribution
    with a sharp old cutoff, from star formation that stops or from an isochrone-age pile-up, could be
    over-deconvolved into a floor-width spike with a trough beside it. "Robust to an f mismatch" therefore
    holds for smooth unimodal latents only. The referee widened only the floor component of the recorded
    2.81 fits (an illustration, not a refit; not saved): with σ = 0.2 Gyr bin [−0.5, −0.3) would give
    d 0.293 (term N) and 0.282 (Full), above 0.25. If a refit confirms this, term N's and Full's "reproduced
    at 2.81" depends on the σ = 0.1 Gyr floor of `m0.fit_mixture`, a fit bound and not a physical scale.
    A refit with a wider floor and a null with a sharp-edged latent are registered as T-067.
  - In the deciding bin [−0.5, −0.3) the null does no work (referee, point 2): d*_mm is the cap in every
    case (null q_s ≥ 0.651). Term N's and Full's verdicts rest on data d < 0.25, with margins of 0.008 and
    0.018, and should be read with reading B. In term N 29% of the resamples cross 0.25 and its 16th–84th
    percentile range (0.228–0.256) straddles it, so its "reproduced at 2.81" is unstable. Full's crosses in
    7%.
  - The bootstrap spread is a lower bound (referee, point 4). The replicates start from the data's 2.81 fit
    and stay in its basin (fit (i) used in 0–1 replicates of bin [−0.5, −0.3), K = 4 in all), and the fit sits
    at a parameter bound, where the bootstrap is not reliable. Full's "stable" (0.91) is therefore not firm.
    Term E's "not reproduced" is stable (0.93). 2.9's guess that all three would be unstable held for term N
    only.
  - The nulls calibrate d at other ages than where the data dip (referee, point 3): null valleys at
    9.35–9.55 Gyr and 8.73–9.05 Gyr against the data's 10.93–10.98 Gyr (last cells of the 5–11 Gyr window, in
    every replicate with a valley between 10.58 and 10.98 Gyr) and 10.18–10.23 Gyr. In bin [−0.7, −0.5) the 95th percentile
    of the replicates' young-side edge reaches 9.475 Gyr (term E), next to the 9.5 Gyr limit.

### 5.6 R1-FLOOR: the nine 2.81 data fits refitted with a wider width floor (T-067 step 1; run 2026-11-29)

Pre-registered in section 2.10 (passed the dual gate before any refit). Formal run `"parts": ["floor"]` on a
machine with no other study running, thread variables unset as in R1-ERRCAL; the first run took 467 s. A
referee then found that the reported-only component weights were shifted by one component (`floor_components`
put the reference logit last, the likelihood puts it first); after the fix (and saving each refit's K = 5
parameters for audit) the floor step was rerun (445 s) and gave identical d, verdicts, labels and readings, and
differs from the first run only in wall times and the corrected weights. Check (a) passed: the nine fits at
the default floor through the new code path reproduce R1-ERRCAL's 2.81 fits (d to 10⁻⁹, K, valley age, edge,
parameters to 10⁻⁶, the verdicts, d* = 0.25 in all nine), 12–27 s per fit. `r1_floor.json` 57 kB.

**Labels (R1-FLOOR).**

| Variant | R1-ERRCAL at 2.81 | Floor 0.2 Gyr | Floor 0.3 Gyr | Reading |
|---|---|---|---|---|
| S15E (primary) | not reproduced | verdict at 2.81 unchanged (not reproduced, or undetermined: power at this floor not computed) | the same | unchanged |
| S15N | reproduced | no longer reproduced (not reproduced, or undetermined: power at this floor not computed) | the same | rests on the width floor (the loss of "reproduced" is decided by the data alone; "not reproduced" vs "undetermined" is not) |
| Full | reproduced | the same as S15N | the same | the same as S15N |

**Valley depth d per bin** (at 0.1 → 0.2 → 0.3 Gyr; almost disjoint needs a valley with d < 0.25; every refit
has a valley):

| Variant | [−0.7, −0.5) | [−0.5, −0.3) | [−0.3, −0.1) |
|---|---|---|---|
| S15E | 0.057 → 0.165 → 0.327 | 0.271 → 0.317 → 0.357 | 0.160 → 0.196 → 0.266 |
| S15N | 0.063 → 0.157 → 0.320 | 0.242 → 0.289 → 0.330 | 0.145 → 0.183 → 0.254 |
| Full | 0.054 → 0.148 → 0.302 | 0.232 → 0.277 → 0.318 | 0.142 → 0.180 → 0.257 |

- **At 0.2 Gyr** term N and Full lose bin [−0.5, −0.3) (Δd +0.047 and +0.046) and keep two almost-disjoint bins
  (median edge 9.125 and 9.100 Gyr), so the three needed for "reproduced" are no longer there. Term E keeps its
  two ([−0.7, −0.5) and [−0.3, −0.1)), as at 0.1.
- **At 0.3 Gyr** no bin of any variant is almost disjoint.
- **Fits.** All 27 fits (9 at 0.1, 18 refits) choose K = 4, the cap, so K or cap status changed nowhere. Each
  refit has one or two components at the new floor: the old ridge (μ ≈ 11.4, 10.6 and 9.9 Gyr in the three
  bins, weights about 0.36, 0.23 and 0.14) and, in some bins, a young component near 2.5–2.8 Gyr; every refit of bin
  [−0.7, −0.5) has a component of about 0.1% weight at μ = 19.6–25 Gyr, at the 25 Gyr bound by the 10⁻⁶ count
  in S15E at 0.2, and within 10⁻⁴ of it in S15E and Full at 0.3. Valley ages move younger with the
  floor (bin [−0.5, −0.3): 10.18–10.23 Gyr at 0.1, 9.88–9.93 at 0.2, 9.63–9.68 at 0.3).
- **Likelihood cost.** Same-K ΔNLL (the refit minus the 0.1 fit) is 2.3–7.7 at 0.2 (deciding bin [−0.5, −0.3):
  3.5 in term N, 3.8 in Full) and 9.7–20.6 at 0.3; never negative (no local-optimum flag). Its nominal
  significance is not calibrated (the floor sits on a bound and K is capped).
- **Bootstrap comparison** (2.10, reporting only). The crossings of bin [−0.5, −0.3) at 0.2 (term N 0.289, Full
  0.277) exceed R1-ERRMM's bootstrap half-range (0.014); at 0.3 term N's bin [−0.3, −0.1) crosses by only 0.004,
  within its half-range (0.008).

**Reading (post hoc, 2026-11-29, after the referee; no verdict on XR22's claim).**
- As registered, term N's and Full's "reproduced at 2.81" rests on the width floor: with the narrowest
  allowed width doubled, bin [−0.5, −0.3) is no longer almost disjoint, which the data alone decide (d* ≤ 0.25),
  and whether the result would then read "not reproduced" or "undetermined" is open. Term E is unchanged.
- **The data cannot separate a fit-bound collapse from a narrow real population** (referee points b1, b3). All 27
  fits hit the K = 4 cap. The K = 5 fits at the 0.1 floor recorded in `r1_errcal.json` (used only for the
  mode-matching rule) have no floor component in bin [−0.5, −0.3), have widths above 0.26 Gyr, and on their own
  give d = 0.176, 0.145 and 0.131 (terms E, N, Full), below 0.25 (referee). So "rests on the width floor" holds
  for the pre-registered K = 4 rule, not for the data in general. The referee puts the floors at which term N's
  bins [−0.5, −0.3) and [−0.3, −0.1) cross 0.25 at about 0.12 and 0.29 Gyr (referee's interpolation).
- **K = 5 at the raised floors (ours, post hoc).** The K = 5 fits saved with the refits (`k5_fit`) give, in bin
  [−0.5, −0.3), d = 0.177 / 0.145 / 0.130 at 0.2 and 0.172 / 0.140 / 0.128 at 0.3 (terms E, N, Full), still below
  0.25; with five components the dip survives the wider floor too.
- Bin [−0.7, −0.5)'s loss at 0.3 is a side effect of the K = 5 mode-matching rule (a young spike of about 1% of
  the mass), not of the old ridge: without that filter its d at 0.3 is 0.034–0.038 (referee, point b2). It is
  not decisive, since bin [−0.5, −0.3) already decides.
- Narrow components appear on both sides of the valley and a component sits at the μ = 25 Gyr bound, which
  questions the f = 2.81 fits themselves (referee, point b5). Term N was already marginal at 0.1 (R1-ERRMM
  bootstrap of bin [−0.5, −0.3): 16th/50th/84th percentiles 0.228/0.243/0.256; point b6).
- T-067 step 2 (a new pre-registration) adds the test that could separate the two: a parametric-bootstrap
  likelihood-ratio test at 2.81 in bins [−0.5, −0.3) and [−0.3, −0.1), from a wide truth (the floor-0.3 refit)
  and a narrow truth (the floor-0.1 fit), each fitted at both floors with K = 5 allowed or the cap raised, next
  to the sharp-edged null.

### 5.7 R1-FLOOR2: a gap-free sharp-edge null and a likelihood-ratio test of the width floor (T-067 step 2; run 2026-11-29/30)

Pre-registered in section 2.11 (passed the dual gate before any simulation). Formal run `"parts": ["floor2"]`,
thread variables unset as in R1-ERRCAL. The run was paused by hand at the user's request after 3.28 h (2,430 of
2,850 mocks checkpointed) and resumed from the checkpoints; 4.26 h in all (second session 0.98 h). The reduction
rule was not triggered (first projection 5.54 h against the 10 h budget): 57 sets of 50 mocks, none failed, no
negative statistic. Check (a) passed. `r1_floor2.json` 201 kB. The pause and resume are not recorded in
`r1_floor2.json` (a records limitation, section 6, R1-FLOOR2 point 2).

**Part A (label A on the e = r·τ sets).** All 18 (g, variant, bin) read "the gap-free sharp-edge null reproduces
the data's dip". No sharp-edged latent was matched to the data: ΔNLL_match = 910–1986 in all nine (variant, bin)
cells against the cutoff 10 (the fill adds 0.41–0.44 / 0.33–0.35 / 0.035–0.040 of the mass in bins [−0.7, −0.5) /
[−0.5, −0.3) / [−0.3, −0.1), the cliff removes 0.16–0.18 / 0.13 / 0.095–0.097), so reading A gives no reading for
term N and Full in the deciding bin.

- Every part-A mock fit has a component at the 0.1 Gyr floor (floor rate 1.00 in all 36 sets), and 90–100% have a
  valley with d < 0.25. The mocks' dips are deeper than the data's (q<sub>s</sub> 0.000–0.049 against data d 0.054–0.271):
  in the e = r·τ sets, 41–47 of 50 at g = 1.0 and 12–22 of 50 at g = 1.5 in bin [−0.7, −0.5), and 50 of 50 in the
  other two bins, have a valley with d ≤ the data's d. No mock valley in any of the 36 sets lies within 0.5 Gyr of
  the data's valley age.
- Matched control (g = F = 2.81, e = r·τ, no label): floor rate 0.00–0.18; mocks with a valley and d ≤ the data's
  d: bin [−0.7, −0.5) 0 of 50 in every variant, bin [−0.5, −0.3) 23 / 2 / 0 (S15E / S15N / Full), bin [−0.3, −0.1)
  16 / 31 / 0; valleys within 0.5 Gyr of the data's: 0 / 0 / 0, 9 / 2 / 0, 14 / 35 / 0.

**Part B (primary statistic T5_old; 50 wide-truth and 50 narrow-truth mocks per cell, no failed mock, pinned rate
0 for the data and every set).**

| Bin | Variant | Data T5_old | p | Power | Label B |
|---|---|---|---|---|---|
| [−0.5, −0.3) | S15E | 0.00013 | 0.627 | 0.00 | undetermined (power) |
| [−0.5, −0.3) | S15N | 0.00037 | 0.784 | 0.08 | undetermined (power) |
| [−0.5, −0.3) | Full | 0.0012 | 0.686 | 0.02 | undetermined (power) |
| [−0.3, −0.1) | S15E | 7.52 | 0.0196 | 0.54 | the data prefer a narrow component beyond floor collapse |
| [−0.3, −0.1) | S15N | 10.50 | 0.0196 | 0.68 | the data prefer a narrow component beyond floor collapse |
| [−0.3, −0.1) | Full | 10.62 | 0.0196 | 0.74 | the data prefer a narrow component beyond floor collapse |

- Reading B (deciding bin, term N and Full, as registered): "the test cannot tell the two truths apart at this
  sample size", the same for both, so not mixed. Bin [−0.3, −0.1) has no registered reading. p = 0.0196 = 1/51 is
  the smallest p attainable with 50 mocks.
- Secondary statistics (no labels): T5_all of the data 1.74 / 1.88 / 1.71 in bin [−0.5, −0.3) and 7.52 / 10.50 /
  10.62 in bin [−0.3, −0.1); T4_all 9.72 / 13.65 / 14.03 and 18.27 / 20.58 / 20.05, equal to R1-FLOOR's same-K
  ΔNLL within 0.006; the recorded-fit T5 agrees with T5_all within 0.003. In bin [−0.5, −0.3) T4_all has p 0.039 /
  0.020 / 0.961 and power 0.00 / 0.14 / 0.04.
- Truths (BIC chose K = 5 for every truth). Bin [−0.5, −0.3): the wide and narrow truths are essentially the same mixture (equal to optimiser precision), with
  the old ridge at μ 10.51–10.53 Gyr and σ 0.405 / 0.334 / 0.311 Gyr (E / N / Full) in both; no component is at
  the 0.1 Gyr floor (the smallest σ, 0.264–0.266 Gyr, is the young 2.7 Gyr peak). Bin [−0.3, −0.1): the wide old
  ridge sits at the 0.3 Gyr bound (μ 9.88–9.92 Gyr), the narrow one at the 0.1 Gyr bound (μ 9.93–9.96 Gyr); both
  truths also carry a component of weight about 0.001 at the μ = 25 Gyr bound.
- Floor-collapse rates (stage-3 fit at the 0.1 floor with a valley d < 0.25), wide / narrow truth: bin
  [−0.5, −0.3) 0 / 0 (S15E, S15N) and 0.72 / 0.68 (Full); bin [−0.3, −0.1) 0 / 0.10, 0 / 0.08, 0.08 / 0.08.
- Wide-truth T5_old quantiles (5th / 50th / 95th): bin [−0.5, −0.3) 0.0000 / 0.0011 / 0.33 (S15E), 0.0001 / 0.087 /
  1.59 (S15N), 0.0001 / 0.063 / 17.8 (Full); bin [−0.3, −0.1) 0.0000 / 0.0032 / 0.72, 0.0000 / 0.0009 / 0.67,
  0.0000 / 0.0002 / 0.49. Mean time per mock 2.5–6.9 s in part A (3.97 s on average over the sets) and 3.4–7.0 s in
  the control; part B's per-mock times are not in `r1_floor2.json`. Peak memory 2,934.9 MB.
- *Records deviation (post hoc).* For each part-A mock `r1_floor2.json` keeps only d and the valley flag, with the
  per-set summaries; the other per-mock fields listed in 2.11's "Recorded per mock" (valley age, edge, K, use of
  fit (i), the bound counts) were not written to it. This deviates from 2.11's recording plan; the labels, which use
  the set counts, are unaffected, and part A is read as uninformative anyway. Recording them is part of T-075.

**Reading (post hoc, 2026-11-30, after the referee; no verdict on XR22's claim; the labels above stay as
registered).**
- **Part A is uninformative** (referee, point 3). No sharp-edged latent matched the data (ΔNLL_match ≥ 910), the
  draw scales g/F = 0.36 and 0.53 drive every mock onto the 0.1 floor, and no mock valley lies near the data's
  valley age; label A counts dips at any age. The 18 "reproduces" labels therefore say essentially nothing about
  the data's dip and are not evidence that the dip is an artefact.
- **In the deciding bin [−0.5, −0.3) the floor question is unresolved** (referee, point 1). Once K = 5 is allowed,
  the best fit at the 0.1 floor does not use the floor (T5_old ≈ 0), so the wide and narrow truths coincide and
  the power is about 0 by construction; the registered reading ("cannot tell the two truths apart at this sample
  size") misstates the cause. The 2.1 verdict uses K ≤ 4, where the fit does sit on the 0.1 floor; the cost of
  widening only the old side at K = 4 (T4_old) was not computed.
- **In bin [−0.3, −0.1) the data prefer a floor-bound old ridge over a 0.3 Gyr one (p = 1/51), but this does not
  establish a narrow population** (referee, point 4). The data's T5_old is also in the tail of the narrow truth
  (narrow mocks with T5_old ≥ the data's: 0, 1 and 2 of 50 for E / N / Full), the narrow truth itself sits on the
  0.1 Gyr bound, a burst narrower than 0.1 Gyr is astrophysically implausible, and over-deconvolution (true errors
  smaller than F·e) or an age pile-up near 9.9 Gyr would give the same result. This is registered as T-075.
- Part B tests the width of the old ridge, not whether the dip exists: both truths come from the data's own fits
  and already contain the dip (truth valley d 0.13–0.18 in bin [−0.5, −0.3), 0.001–0.02 in [−0.3, −0.1); referee,
  point 5).
- The floor results depend on the S15 error cut (referee, point 6): in bin [−0.5, −0.3) the Full sample collapses
  onto the floor in 72% of wide-truth mocks against 0% in S15N, and its T4_all has p 0.96 against 0.02 in S15N.
- **Summary.** Part A uninformative (no matched null); in the deciding bin the floor question is unresolved (with
  K = 5 the best fit needs no floor; the K = 4 floor cost was not tested); in bin [−0.3, −0.1) the data prefer a
  floor-bound old ridge to a σ = 0.3 Gyr one (p = 1/51), but error-scale misspecification explains this equally
  well (referee; T-075).

### 5.8 R1-FLOOR3: where the narrow-component preference comes from (T-075; run 2026-12-03)

Pre-registered in section 2.12 (passed the dual gate before any fit or mock). Formal run `"parts": ["floor3"]` (a
temporary committed PARAMS edit, reset with the results), cache only, 0.45 h, no failed mock. The data-stage check
passed (T5_old, T5_all and T4_all equal R1-FLOOR2's; the wide truths reproduce). `r1_floor3.json`.

- *Decomposition (bin [−0.3, −0.1)).* The per-cell contributions sum to T5_old within 1e-11 (7.52 / 10.50 / 10.62 for
  S15E / S15N / Full). Registered label (S15N): **"a few cells"** (top 5% of cells: share 5.89 of T5_old). By observed
  age (S15N): +12.7 in [9.5, 10.0), +28.4 in [10.0, 10.5), +12.0 in [10.5, 11.0) Gyr, against −15.1 in [8.5, 9.0), −12.3
  in [9.0, 9.5) and −15.8 in [11.0, 13.0); the ten largest cells lie at 7.98-10.43 Gyr with errors 0.16-0.30 Gyr.
- *Pile-up.* 442 S15N stars in [9.85, 9.95) Gyr against a neighbour mean of 465 (largest bin [9.75, 9.85) with 534):
  **"no pile-up"** (Full: 490 against 496).
- *Over-deconvolution.* Data-consistent wide truths (old σ at the 0.3 Gyr bound, μ 10.0-10.14 Gyr, weight 0.17-0.22);
  the data's own T5_old at f = g is 3.49 (g = 2.0) and 0.71 (g = 2.4) for S15N, 3.26 and 0.23 for Full. Fraction of mocks
  with T5_old ≥ the data's: S15N 0.98 (g = 2.0; mock 5/50/95% 13.0/17.9/21.4) and 0.60 (g = 2.4; 6.4/12.3/16.4); Full 1.00
  and 0.46. Reading: **"over-deconvolution can produce the data's preference"** (both variants).
- *T4_old in the deciding bin [−0.5, −0.3).* 7.52 (S15E), 10.92 (S15N), 11.61 (Full).
- *Records.* `MockStore` now records a manual continuation (not used by R1-FLOOR3, which keeps no checkpoints).

*Against the expectations stated before the run:* no pile-up and the T4_old order (S15E) held, T4_old slightly exceeded
the stated 1-10 for S15N and Full; "spread over many cells" held in substance (the registered label says "a few cells",
see below); the over-deconvolution reading had been left uncertain.

*Reading (with the referee, section 6 R1-FLOOR3; post hoc).*
- **The decomposition label is uninformative by its definition.** T5_old is the small net of large positive and negative
  sums (+94.2 and −83.7 for S15N, referee), so the share of the top cells exceeds 1 and any cancelling decomposition
  reads "a few cells". The by-age table shows the real structure: the narrow fit trades the ridge's wings
  ([8.5, 9.5) and [11, 13) Gyr) for its core ([9.5, 11) Gyr, thousands of stars), spread over many stars (half the positive
  mass needs about 1,500 stars, referee), not a handful of cells or a catalogue spike.
- **The narrow-component preference is not robust to the error scale.** With true errors 2.4·e (15% below F = 2.81) and a
  0.3 Gyr ridge, fitting at F gives T5_old at or above the data's about half the time, against a 95th percentile of
  0.5-0.7 when the errors are right (R1-FLOOR2's control); at g = 2.0 the data lie in the mocks' lower tail, so the
  reading rests mainly on g = 2.4 (referee). F = 2.81 is a heuristic upper value, not a measured one. So the p = 1/51
  preference is not robust evidence for σ < 0.3 Gyr; it says nothing about whether a ridge of about 0.3 Gyr is real (the
  truths themselves are such a ridge at about 10.0 Gyr). At f = g = 2.0 the data still prefer σ below 0.3 (T5_old 3.3-3.5),
  at 2.4 only 0.2-0.7, within the control's range; by the caveat of section 2.12 the "can produce" reading therefore
  rests on g = 2.4.
- **T5_old is fragile in f** (S15N: 3.49 / 7.21 / 0.71 / 3.85 / 10.50 / 14.19 at f = 2.0 / 2.2 / 2.4 / 2.6 / 2.81 / 3.0,
  referee), because the K = 5 surface trades the 7.5 Gyr component's width against the old ridge; T4_old in this bin is stable and
  large (13.7-21.1 over the same f).
- **The deciding bin's K = 4 verdict uses a capped, misspecified model.** At K = 4 and F = 2.81 forcing the old ridge
  to σ ≥ 0.3 costs 10.9 (S15N) and 11.6 (Full) in NLL, so the K = 4 fit genuinely uses the floor; but K = 5 beats K = 4
  by 96 / 112 / 145 in NLL at f = 2.81 / 2.4 / 2.0 (about 160 in BIC), and at f = 2.0 the K = 4 cost vanishes (T4_old
  0.0, old σ 0.32 Gyr) (referee). So the 2.1 reproduction for S15N and Full rests jointly on the K cap, f = f<sub>max</sub> and the
  0.1 Gyr floor; with K = 5 the dip (d about 0.13-0.18, R1-FLOOR) may survive, but under a rule that was never registered
  or calibrated.
- The width-floor line stops here. Follow-up: a calibrated rerun of the deciding bin's 2.1 decision with K chosen by BIC
  without the cap at 4, across an error-scale ladder, with null mocks from the uncapped fits (T-092).

### 5.9 R1-KFREE: the deciding bin's 2.1 decision with K up to 6 (T-092; run 2026-12-03/04)

Pre-registered in section 2.13 (passed the dual gate before any fit with K > 5 or any of these mocks). Formal run
`"parts": ["kfree"]` (a temporary committed PARAMS edit, reset with the results), cache only, 7.24 h in one session (no
resume), 2,700 mocks, no generator or fit failure. Check (a) passed (no mismatch with R1-ERRCAL's data fits at f = 2.0
and 2.81). `r1_kfree.json`.

- *Data fits.* BIC picks K = 5 in all nine (f, variant) cells, so no reading is at the K = 6 cap; every fit has a
  valley. d (S15E / S15N / Full): 0.324 / 0.304 / 0.297 at f = 2.0, 0.257 / 0.234 / 0.223 at 2.4, 0.176 / 0.145 / 0.131
  at 2.81 (R1-ERRCAL with K ≤ 4: 0.465 / 0.430 / 0.421 at 2.0 and 0.271 / 0.242 / 0.232 at 2.81). Valley ages
  9.03–9.53 Gyr and edges 8.68–8.88 Gyr (K ≤ 4: valleys 9.78–10.23, edges 9.48–9.83). BIC margin of K = 5 over K = 6:
  2.3 / 3.3 / 5.7 at 2.0, 14.7 / 15.4 / 22.5 at 2.4, 25.3 / 22.7 / 28.4 at 2.81.
- *Mocks.* d* = 0.25 (its cap) in all nine cells: q<sub>s</sub> is at the cap in 32 of the 36 null sets and 0.79–0.89 in the
  other four; 0–8% of null mocks per set have a valley (lowest null d 0.233). Power 0.98–1.00 under both mechanisms
  (power-mock d 0.001–0.010, 5th–95th percentiles). K chosen: null mocks mostly K = 4 (564, 484 and 300 of 600 at f = 2.0, 2.4, 2.81; K = 3
  rises to 213 at 2.81), K = 6 in 16 of 1,800; power mocks K = 5 (643 of 900) or 6 (255). Mean time per mock 13.9 s
  (S15E), 7.1 s (S15N), 7.7 s (Full).
- *Registered label.* R1-KFREE (S15E, primary): **"at f = 2.0: not almost disjoint; at f = 2.4: not almost disjoint;
  at f = 2.81: almost disjoint"**. S15N and Full: "at f = 2.0: not almost disjoint; at f = 2.4: almost disjoint; at
  f = 2.81: almost disjoint".
- *Conditional verdicts (reported, not labels; mixed K rules).* At f = 2.0 "not reproduced" in every variant (2 of 4
  resolvable bins almost disjoint), as R1-ERRCAL. At f = 2.81 "reproduced" in every variant (3 of 4; median edge
  9.18 / 9.08 / 9.08 Gyr); for S15E this differs from R1-ERRCAL's "not reproduced" and, by 2.13 item 4, does not
  replace R1-ERRCAL's label.

*Against the expectations stated before the run:* K = 5 or 6 in the data, the 2.81 d of about 0.13–0.18, power ≥ 0.80,
term N and Full "almost disjoint" at 2.81 and "not almost disjoint" in every variant at 2.0 all held; d* did not fall
below its cap; term E was also "almost disjoint" at 2.81.

*Reading (with the referee, section 6 R1-KFREE; post hoc).*
- **The null mocks do not calibrate d\*.** The skew-normal and split-normal nulls are worse than the K = 5 fits by
  about 2,500–4,000 in NLL, their mocks choose K = 3–4 rather than the data's K = 5 and almost never form a valley, so d*
  sits at its 0.25 cap and each reading reduces to "is the data's K = 5 d below 0.25?". A valley-free null of the
  data's complexity (a K ≤ 6 fit constrained to have no valley, keeping the 2.7 and 10.5 Gyr features) has not been
  tried; it is the most important open test (T-093).
- **The readings are a crossing in the error scale.** With K uncapped the data's d falls smoothly with f and crosses
  0.25 near f ≈ 2.25–2.45 (linear interpolation, referee), because the fitted components narrow as f grows (the
  over-deconvolution mechanism of section 5.8). So "almost disjoint" here means "if the true age errors are at least
  about 2.3–2.4 times those quoted"; at 2.0 times the dip is not almost disjoint in any variant.
- **The variant split at f = 2.4 carries no information.** The three d lie within 0.008–0.027 of 0.25, within about two of
  R1-ERRMM's K = 4 bootstrap half-widths (about 0.014); no K = 5 bootstrap was run.
- **K above 5 changes no reading, but d at 2.81 is loose.** The unchosen K = 6 fits give d within 0.005 of K = 5 at 2.0
  and 2.4, and 0.09–0.18 at 2.81 for an NLL gain of 2–5 (referee's recomputation), all below 0.25. Their extra component
  sits near the 0.1 Gyr floor (0.10–0.15 Gyr) in 8 of 9 cells; the chosen K = 5 fits have no component narrower than 0.26 Gyr, so the
  readings do not use the floor directly.
- **The 2.81 conditional verdict rests on capped bins.** It mixes this bin with R1-ERRCAL's K ≤ 4 bins; S15E's
  [−0.7, −0.5) valley lies at 10.975 Gyr, 0.025 Gyr inside the 11 Gyr window, so an uncapped refit there could flip
  S15E's conditional verdict (referee). It is not a label.
- *Correction to 2.13 (post hoc, 2026-12-04).* 2.13 said the null fits come later on the stream and so differ from
  R1-ERRCAL's. They are identical to R1-ERRCAL's in all six (f, variant) cells (`null_fits_r1_errcal` equals the data
  fits' null parameters), so the only change against R1-ERRCAL is the K rule. No reading changes.
- So, by 2.13 item 4: for term N and Full at 2.81 (already below 0.25 with K ≤ 4), "almost disjoint" means that the
  reproduction at 2.81 does not rest on the K cap in this bin; it still rests on f = 2.81, the 0.1 Gyr width floor, the
  other bins' K ≤ 4 fits and an uncalibrated d*. The cap changed a reading only for S15E at 2.81 (d 0.271 to
  0.176), whose conditional verdict does not replace R1-ERRCAL's label; at f = 2.0 no variant is almost disjoint either
  way. Whether the data require that dip at all, against a valley-free null of their own
  complexity, is open (T-093).

### 5.10 R1-VFNULL: the deciding bin's 2.1 decision calibrated with valley-free nulls of the data's complexity (T-093; run 2026-12-04/05)

Pre-registered in section 2.14 (passed the dual gate before any constrained fit or any of these mocks). Formal run
`"parts": ["vfnull"]` (a temporary committed PARAMS edit, reset with the results), cache only, 5.15 h in one session (no
resume), 1,600 units (1,200 mocks and 400 bootstrap replicates) with no generator, fit or constrained-fit failure (no
`c_fail` mock, no failed replicate). Check (a) passed (no mismatch with R1-KFREE). `r1_vfnull.json`.

- *Null latents.* nodip: K = 6 (the cap) in every (f, variant), D = 0.905; it keeps a peak near 10.5 Gyr at f = 2.0 and
  for S15E at 2.4, but not for S15N at 2.4 or at 2.81. cap: K = 5 in every cell, D = 0.255–0.258 at F (0.324 / 0.304 at 2.0); at f = 2.0 and for
  S15E at 2.4 it is R1-KFREE's data fit (the constraint does not bind). T40: nodip 302–418; cap 0 at 2.0 and for S15E at
  2.4, 0.48 (S15N, 2.4), 2.02 / 3.14 (S15E / S15N, 2.81).
- *The data's T (mock procedure).* nodip 340 / 413 at 2.4 and 303 / 348 at 2.81 (S15E / S15N); cap 0.00 / 0.48 at 2.4
  and 2.02 / 3.14 at 2.81. T − T40 is within 0.01 for the cap null; for nodip it is −7.7 / −4.3 at 2.4 and +0.06 / −0.62
  at 2.81 (the 42-start constrained data fits are not always the best constrained optimum). The polish lowered no data
  NLL_u*; in the mocks it lowered NLL_u* in 1–15 of 50 per set.
- *Part A.* Every mock of every set has a valley. nodip mocks: median d 0.46–0.68, q<sub>s</sub> 0.41–0.61; cap mocks: median d
  0.10–0.20, q<sub>s</sub> 0.064–0.161. d*_VF (set by the cap null under e = r·τ, under e = r·A for S15N at 2.81): 0.113 / 0.131 at
  2.4 and 0.064 / 0.084 at 2.81 (S15E / S15N). Power at d*_VF 1.00 under both mechanisms (R1-KFREE's power sets). The
  data's d (0.257 / 0.234 at 2.4, 0.176 / 0.145 at 2.81) lies above d*_VF everywhere: reading 1 "not almost disjoint"
  in all four cells. K chosen: nodip mocks K = 4 in 36–50 of 50; cap mocks K = 4 in 19–39 of 50 (37–39 at 2.81), K = 5
  otherwise; no mock chose K = 6. Median mock T: nodip 4–52, cap 2.8–12.2.
- *Reading 2.* nodip: p = 1/51 in all four cells, "the data require a dip". cap: p = 1.00 / 0.94 at 2.4 and 1.00 / 0.49 at
  2.81, "D ≥ 0.255 is consistent with the data".
- *Part B (null latents at f = 2.0, true errors 2.0·e, fitted at F).* "over-deconvolution from g = 2.0 produces the
  data's dip" for both nulls in all four cells (mocks with a valley and d ≤ the data's d: nodip 17 / 12 at 2.4 and
  50 / 7 at 2.81, cap 50 of 50 everywhere). p<sub>OD</sub>: nodip 1/51 ("beyond over-deconvolution"), cap 0.96–1.00 ("within
  over-deconvolution").
- *Bootstrap (part C).* 100 replicates, none failed; K = 5 in 84–99. Percentiles 16 / 50 / 84 of d: 0.239 / 0.255 /
  0.274 (S15E, 2.4), 0.213 / 0.229 / 0.249 (S15N, 2.4), 0.151 / 0.174 / 0.194 (S15E, 2.81), 0.120 / 0.142 / 0.160 (S15N,
  2.81); the K = 5 d is nearly identical. Agreement at d*_VF 0.98–1.00: "stable under resampling" everywhere. Against
  0.25 (reported): 0.61 for S15E at 2.4 (unstable), 0.87, 1.00, 1.00.
- *Registered label.* R1-VFNULL (S15E, primary): **"at f = 2.4: not almost disjoint (calibrated); at f = 2.81: not almost
  disjoint (calibrated)"**. S15N the same.

*Against the expectations stated before the run:* the nodip null was rejected at p = 1/51 at both F and its q<sub>s</sub> stayed
high, as expected, although every nodip mock has a valley (not "rarely"). The cap q<sub>s</sub> were 0.064–0.161, lower than the
expected 0.18–0.22, so at 2.81 the label is "not almost disjoint (calibrated)", not the guessed "almost disjoint
(calibrated)" or "mixed"; at 2.4 as guessed. Part B as expected. Bootstrap half-widths 0.017–0.021 (expected about
0.015), stable at both F (2.4 was expected to be unstable; it is unstable only against 0.25, for S15E).

*Reading (with the referee, section 6 R1-VFNULL; post hoc).*
- **The data require a dip, but the fitted d does not measure its depth.** The valley-free nulls are rejected at both F
  (data T 303–413 against part-A mock T of at most about 90). But a latent with D = 0.255, refitted at the same F,
  returns a median d of 0.10–0.20, and a valley-free latent returns a valley in every mock: the fit biases d low
  (plausibly because narrow components sharpen the peaks; not tested), so 2.1's raw "d < 0.25" says little without a
  calibrated threshold. The data's dip is shallower than these mocks': in 6 of the 8 cap sets no mock has a d as
  high as the data's (the exceptions are S15E at 2.81 under e = r·A, 4%, and S15N at 2.81, 26% and 36%), so, except
  for S15N at 2.81 where they lie inside it, the data sit at or beyond the shallow end of the D ≈ 0.255 null, not inside an almost-disjoint region. R1-KFREE's
  "almost disjoint" at 2.81 came from the uncalibrated cap (2.14, reading 6). (The cap likelihood ratio, p =
  0.49–1.00, does not use d and tests a different aspect of the same null.)
- **"Not almost disjoint (calibrated)" means "consistent with D ≥ 0.255", not "excludes D < 0.25".** The power at
  d*_VF comes from R1-KFREE's power sets, whose gaps are nearly empty (d 0.001–0.01); latents with D = 0.10–0.20 were not
  tried. For S15E at 2.4 the data's d (0.2575) is above 0.25, so no d* could make it almost disjoint and its cap test is
  empty (T ≈ 2·10⁻⁵).
- **The cap test may be conservative.** The data's constrained fits start from their own constrained optimum, the
  mocks' do not (`vf_mock_constrained` in `run.py`), so mock T may be inflated by a few units; at S15N, 2.81 (T<sub>data</sub>
  3.14 against a mock median of 2.8, p = 0.49) that could hide a rejection.
- **The nulls' mocks are simpler than the data.** The data and their replicates choose K = 5 (84–99%); the cap mocks
  choose K = 4 in 19–39 of 50, the nodip mocks in 36–50 of 50; the nodip latent drops the 10.5 Gyr peak at 2.81 (and for
  S15N at 2.4). Readings 1 and 2 use the same mocks and are one test, not two.
- **Over-deconvolution makes d non-identifiable at 2.81.** A valley-free latent drawn with 2.0·e and fitted at 2.81 gives
  d at or below the data's in 50 of 50 mocks (S15E); only the likelihood ratio separates it from the data.
- So the deciding bin's dip is required by the data (within K ≤ 6 Gaussian mixtures, at both error scales tried) but,
  with the threshold calibrated, it is not shown to be almost disjoint at any of them. No recorded label changes. Open,
  the referee's most important test, after which this line stops: an injection–recovery scan across the boundary
  (latents with D = 0.10–0.255, symmetric constrained starts), registered as T-097.

### 5.11 R1-VFSCAN: injection–recovery scan of the deciding bin's dip ratio across the boundary (T-097; run 2026-12-05)

Pre-registered in section 2.15 (passed the dual gate before any level fit or any of these mocks). Formal run
`"parts": ["vfscan"]` (a temporary committed PARAMS edit, reset with the results), cache only, 6.09 h in one session (no
resume), 2,400 mocks in 48 sets with no generator, fit or constrained-fit failure (no `c_fail` in either round). Check
(a) passed (no mismatch; the data's cap T reproduced within 10⁻⁶). `r1_vfscan.json`.

- *Level latents.* All 24 accepted (41–42 of 42 starts), |D − D₀| < 10⁻⁴; on each latent 2.1's d equals D₀. NLL cost
  against R1-KFREE's K = 5 data fit at F, for D₀ = 0.10 / 0.15 / 0.20 / 0.255 / 0.35 / 0.50: S15E 2.4: 31.9 / 14.3 /
  4.5 / 0.01 / 11.9 / 59.7; S15N 2.4: 24.1 / 9.3 / 1.6 / 0.7 / 19.3 / 82.1; S15E 2.81: 5.4 / 0.7 / 0.5 / 6.2 / 27.9 /
  70.9; S15N 2.81: 2.0 / 0.03 / 3.2 / 12.2 / 38.7 / 93.0. The data's own D at K = 5 equals its d: 0.257 / 0.234 at 2.4,
  0.176 / 0.145 at 2.81 (S15E / S15N). Valleys at 9.1–9.7 Gyr; at D₀ = 0.10–0.15 (both variants at 2.4, S15E at 0.10 at
  2.81) the latent reaches its D with a fourth peak at 7.1–7.3 Gyr, otherwise three peaks (about 2.7, 4.4–4.9 and 10.5
  Gyr).
- *Calibration curve* (median mock d, r·τ / r·A, D₀ = 0.10, 0.15, 0.20, 0.255, 0.35, 0.50): S15E 2.4: 0.058/0.064,
  0.083/0.107, 0.115/0.160, 0.143/0.187, 0.205/0.270, 0.257/0.337; S15N 2.4: 0.055/0.057, 0.091/0.099, 0.127/0.138,
  0.166/0.182, 0.245/0.264, 0.332/0.318; S15E 2.81: 0.037/0.046, 0.052/0.080, 0.079/0.113, 0.097/0.150, 0.169/0.214,
  0.173/0.228; S15N 2.81: 0.037/0.040, 0.070/0.065, 0.100/0.099, 0.132/0.139, 0.195/0.197, 0.174/0.193. The mock d lies
  below D₀ everywhere (about 0.35–0.80 D₀) and rises with D₀ up to 0.35; at 2.81 it flattens (S15E) or falls (S15N)
  from 0.35 to 0.50. For S15E r·A gives a larger d than r·τ (by up to 0.08); for S15N the two are within 0.02 (reversed in places). Every mock has a valley; K = 4 in 8–48 of
  50 per set, K = 5 otherwise, never K = 6.
- *Reading 1 (power at d*_VF, minimum over the mechanisms, at D₀ = 0.10 / 0.15 / 0.20).* S15E 2.4: 0.98 / 0.64 / 0.04,
  "the calibrated rule detects D ≤ 0.10"; S15N 2.4: 0.98 / 0.84 / 0.40, "detects D ≤ 0.15"; S15E 2.81: 0.78 / 0.26 /
  0.02, "lacks power at D = 0.10"; S15N 2.81: 0.98 / 0.80 / 0.22, "detects D ≤ 0.15".
- *Reading 2.* D₀ = 0.10, 0.15 and 0.20: "excluded (the data's dip is too shallow)" in all four cells, p_shallow = 1/51
  under both mechanisms (no mock reaches the data's d). D₀ = 0.255: excluded at 2.4 in both variants (0 of 100 mocks),
  consistent at 2.81 (p_shallow 0.098 for S15E, where 4 r·A mocks reach the data's d; 0.33 for S15N). 0.35 and 0.50
  consistent everywhere (for S15E at 2.4 no r·τ mock at 0.35 reaches the data's d; the maximum over the mechanisms makes
  it consistent). No level is excluded as too deep. Consistent sets {0.35, 0.50} at 2.4 and {0.255, 0.35, 0.50} at 2.81
  (both variants). Summary "D ≤ 0.20 excluded" in all four cells.
- *Reading 3 (cap likelihood ratio with T<sub>ext</sub>).* p = 1.00 / 0.84 at 2.4 and 1.00 / 0.47 at 2.81 (S15E / S15N): "D ≥
  0.255 is consistent with the data" everywhere; with T<sub>std</sub> the same p. The data's T<sub>ext</sub> 1.5·10⁻⁵ / 0.47 / 2.02 / 3.14,
  T<sub>std</sub> − T<sub>ext</sub> at most 0.019; mocks: median T<sub>std</sub> − T<sub>ext</sub> 0.01–0.10 per set, maximum 1.1–9.6, above 0.5 in 1–14 of 50.
- *Registered label.* R1-VFSCAN (S15E, primary): **"at f = 2.4: D ≤ 0.20 excluded; at f = 2.81: D ≤ 0.20 excluded"**.
  S15N the same.

*Against the expectations stated before the run:* the mock d rose with D₀ and lay below it (the flattening from 0.35 to
0.50 at 2.81 was not expected). "D ≤ 0.20 excluded" at 2.4 and for S15E at 2.81 as expected, and also for S15N at 2.81
(where "not excluded" at 0.20 was thought possible). Consistent sets at 2.4 as expected (0.35–0.50), at 2.81 wider than
expected (0.255–0.50). Power high at 0.10 (except S15E at 2.81, 0.78) and falling at 0.20, as expected. The extended T
lower by a few units in some mocks and the cap reading unchanged, as expected.

*Reading (with the referee, section 6 R1-VFSCAN; post hoc).*
- **The calibration fails closure on the data's own latent, so the label does not constrain D.** The level at the
  data's own D (0.255 at 2.4, which is essentially the data's fit: NLL cost 0.01 for S15E, 0.7 for S15N; 0.15 and 0.20
  at 2.81 for S15E, cost 0.7 and 0.5; 0.15 for S15N, cost 0.03) gives mock d below the data's in every mock (0 of 100 per variant and level reach it; for
  example S15E at 2.4: median 0.143 / 0.187 against 0.257; S15N at 2.81, level 0.15: 0.070 / 0.065 against 0.145). The
  caveat registered in 2.15 (reading 5) is triggered in all four cells: a mismatch of the generator or the error scale
  and a shallower latent cannot be told apart here.
- **The likelihood and the d calibration disagree.** The levels consistent on d cost 6–93 in NLL (0.35 and 0.50: 12–93; 0.255 at 2.81: 6.2 / 12.2) against
  the data's K = 5 fit, while the levels that fit (cost ≤ 1) are excluded on d. Something in the mock generator (error
  pools, mechanisms, truncation, Gaussian errors) or in F is misspecified, and that, not the latent, sets the readings.
- **The mocks are simpler than the data.** The data prefer K = 5 over K = 4 by 122–184 in BIC (R1-KFREE at 2.4 and
  2.81); mocks from K = 5 latents choose K = 4 in 16–96% of a set's mocks and never K = 6, as in R1-VFNULL. The low
  levels also differ in shape (a fourth peak at 7.1–7.3 Gyr at D₀ ≤ 0.15), so the curve mixes depth with topology; all
  valleys lie at 9.1–9.7 Gyr, not near Xiang & Rix's 8 Gyr.
- **Not the optimiser.** A mock's fit (o) starts from the data's fit (whose D is the data's d), which would pull the
  mocks toward the data's d; they still come out deeper. The extended round removed up to 9.6 units of the mocks' T
  disadvantage and changed no cap reading; for S15E at 2.4 the cap test is empty (T ≈ 2·10⁻⁵).
- **For S15E the error mechanism matters about as much as the effect** (r·A shallower than r·τ by 0.02–0.05 at D₀ = 0.15–0.20; for S15N the two differ by at most 0.02;
  under r·τ alone 0.35 is excluded for S15E at 2.4).
- So "D ≤ 0.20 excluded" holds only conditional on a mock generator that fails closure at or next to the data's own
  maximum-likelihood D; it is not evidence that the latent is not almost disjoint. With R1-VFNULL: the deciding
  bin's dip is required by the data, but its depth is not determined by injection calibrations with this generator. No
  recorded label or five-bin verdict changes. As pre-registered, the R1 line in the deciding bin stops here. Not
  scheduled (the referee recommends stopping): a closure check of the generator against the data on statistics other
  than d (section 7).

## 6. Referee notes

Independent referee, 2026-11-16 (a subagent that saw README sections 1-4, the code, the results, the
Lean argument and its quote / kind / body table, not sections 5-8; it ran offline synthetic checks).
Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | M0's S15 selection term is wrong under both mocked mechanisms (with r independent of τ the cut does not depend on τ); it drives the σ recovery bias (+0.28/+0.25), the sample-B bias and the S15/Full differences; the README 2.0 rationale for e = r·A is wrong | yes: the algebra of the cut under both mechanisms; our pre-run diagnosis found the same for r·τ; the referee's synthetic check (σ bias +0.31/+0.29 with the term, −0.02/−0.03 without) | **Accepted.** Verdicts stand as pre-registered ("cannot determine"); post-hoc reading in section 5; the 2.0 rationale corrected there; re-test registered as T-031. |
| 2 | R1 power floor of 10% can never pass the 10% side-mass rule; bin [−0.1, 0.1) unresolvable by construction | yes: `run.py` power model with `m0.valley`'s side-mass test; saved generating model young edge 2.0 Gyr, true d = 1 | **Accepted** (a flaw of the pre-registered specification, implemented as written); verdict stands; noted in section 5; fix in T-031. |
| 3 | R4's "cannot determine" hides a large discrepancy (σ<sub>sel</sub> 2.4–2.7 in all variants vs 0.82); R3's span is stably inside its band | yes (results) | **Accepted**; substantive reading reported in section 5 next to the formal labels. |
| 4 | R1's undetermined/not-reproduced line sits on Monte Carlo noise (Full bin 0 power 20/30) from the 30-mock fallback | yes | **Accepted**; open question (rerun at 50 per set). |
| 5 | Mock fits start from the data fit (3 starts) while data fits use 40 | yes | **Accepted limitation**; noted. |
| 6 | r drawn independently of τ in all mocks while corr(e/A, Age) = +0.16 in the data; f<sub>max</sub> = 2.81 is not a usable error scale; latent peaks pile up at the 20 Gyr edge in metal-rich bins | partly (correlation not recomputed by us; the rest from results) | **Accepted limitations**; noted in section 7. |
| 7 | R2's ML Gaussian on all stars is not exactly XR22's inset fit (σ 2.40 vs 1.81; 33% above 13.8 Gyr) | yes | **Accepted**; the verdict stands; section 5 states the sensitivity. |
| 8 | Lean: `mod_bin` encoded XR22's hedged "presumably the oldest thick disk stars" as an assertion tagged stated, stronger than its quote; `mod_ages`' quote is a fragment | yes | **Fixed**: relabelled `gap_bin`, GAP [reconstructed]; Lean test passes (now three gaps). `mod_ages`: minor, docstring kept (the Lean body is only an atom). |
| 9 | Literature on young α-rich stars (Chiappini et al. 2015, Martig et al. 2015; IDs given by the referee, unverified) | no | Noted as context for sample A's young tail; not used. |
| 10 | Most important additional test: rerun R3/R4 recovery, sample B and R1 bin [−0.3, −0.1) with a selection term consistent with the mocks, and fix the power floor | – | Registered as T-031 (new pre-registration). |

### Referee of the re-test (R-SEL, 2026-11-20)

The independent referee was a subagent. It saw README sections 1–4, the code, the three new results
files and the per-mock checkpoints, but not sections 5–8 or `log.md`. Because another study was
running, it made only short single-threaded checks. It recomputed every -SEL label from the saved
numbers and found each one as the rules give. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | R1-SEL's label, including its "selection-term sensitive", hinges on bin [−0.7, −0.5). That bin's power is lost to mock fits without a valley, including K = 1 chosen by BIC on 40,000+ stars drawn from a two-component model (failed K ≥ 2 fits, inferred). With that bin resolvable, every variant would read "not reproduced". | Yes, from the checkpoints: K = 1 in 2 and 4 of 50 mocks for term E (term N 0/3, Full 4/1); mocks without a valley were 10/21 (term E), 6/6 (term N) and 15/13 (Full); mocks with a valley have median d 0.008–0.027. | **Accepted** as a limitation of the mock fits; the rule was applied as written. Post-hoc reading in section 5.1. A diagnostic rerun with data-independent starts is registered (T-045). |
| 2 | Term N's recovery failure is built into the τ-keyed generator, whose pools are binned in observed age, so R3/R4's "selection-term sensitive" carries no data information. In some sets the mock pass rates do not match the data. | Yes. Recovery mocks pass 0.843/0.849 (term E) and 0.844/0.850 (term N) against the data's 0.862. Under the original generator they pass 0.856/0.862 and term N's bias is −0.014/−0.024. Sample-B misspecification mocks pass 0.903–0.908 against 0.883. | **Accepted**; section 5.1, reading 2. |
| 3 | Term E's assumption is violated to first order under e = r·τ, not to second order as SEL-1 says. Catalogue errors that depend on Teff or M<sub>K</sub> at fixed A are not mocked. The 17–20 Gyr pass bin, after a dip at 14–16 Gyr, looks like the grid-edge pile-up (the edge-drop fit gives σ<sub>sel</sub> 2.47 and span 5.81). | The wording point: yes, from the algebra. The rest: from the results. | **Accepted**. Wording corrected in section 5.1, reading 3; the untested error dependence and the edge effect are noted in section 7. |
| 4 | Intrinsic-SEL's margin (0.072 Gyr) is smaller than the systematics: the f = 0.8 shift (+0.065), the misspecification bias (+0.05/+0.07) and the term difference (−0.03). The f<sub>max</sub> check is one-sided. The old component is Gaussian in all mocks. Old-sequence mock stars draw [Fe/H] from the whole sample-B parent. | Yes, from the results and run.py's draw. | **Accepted**; section 5.1, reading 4; section 7. |
| 5 | R4-SEL carries no "robust" qualifier, while R1-SEL's "undetermined" does. | Yes. | **Rejected** as a defect. Section 2.3 attaches "robust / not robust" only to "reproduced" for R3/R4 (`selaux.with_robust`), while 2.1's R1 robustness applies to any verdict; both are as pre-registered. |
| 6 | The 16 h stop fired, and the limit was raised to 20 h with consent. | Yes. | Disclosed in section 5.1 and `log.md`. |
| 7 | Literature: Silva Aguirre et al. 2018 (arXiv:1710.09847) find that high- and low-α ages overlap; Miglio et al. 2021 (arXiv:2004.14806). | No; the IDs are the referee's and were not verified by us. | Noted as context; not used. |
| 8 | Most important additional test: rerun bin [−0.7, −0.5)'s power sets with data-independent starts, recording the NLL and convergence for each K. | – | Registered as T-045 (a diagnostic; it does not change the label). |

### Referee of R1-SEL-FIT (2026-11-21)

The independent referee was a subagent. It saw README sections 2.0–2.6, the code of the block and the
two results files (`r1_selfit.json`, `r1_sel.json`), but not sections 5–8 or `log.md`. It ran only
short single-threaded inspections of the JSON. It found no bug that changes d, d*, power, a verdict or
the label, and found every rule of 2.6 evaluated as written. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | The power mocks draw and fit ages with the catalogue's quoted errors (f = 1, Gaussian kernel). If XR22's true errors are larger or have prior-shaped tails, a nearly disjoint latent distribution would be under-deconvolved and its valley partly filled to the observed d ≈ 0.4–0.6, which the power sets cannot see; 2.6 has no error-scale sensitivity for R1 | yes (`run.py` power-mock generator; 2.0/2.3 vary f only for R3/R4) | **Accepted limitation**: the label reads "not reproduced under the catalogue's quoted age errors"; section 5.2, the root tables and the wiki say so. The test the referee proposes is registered as T-054 |
| 2 | The power model is the most favourable shape (hard-edged uniform young component plus a narrow old Gaussian, true d ≤ 0.02), and the fitted d of a K ≤ 4 Gaussian mixture is smoothed upward (bins 3–4: true d ≤ 0.04 recovered at ≈ 0.19–0.33); a softer split could fail the 0.25 cap. Data fits sit at K = 4 in every bin | yes (`r1_selfit.json` per-set d quantiles, K counts) | **Accepted limitation**: "not reproduced" means the data do not show XR22's idealised split, not that the phases overlap |
| 3 | Choosing between fit (o) and the data-independent fit by NLL (tie 0.01) could bias null and power sets differently | yes: the rule is the same in both; bins [−0.7, 0.1) still have 0 valleys in every null set, so d* stays at the pre-registered cap and is not set by the mocks; any false-valley inflation would have lowered d* (towards "undetermined") | **Rejected** as a bias of the obtained label |
| 4 | Precision of 50 mocks: bin [−0.1, 0.1) term E power 0.84 (rtau) is indistinguishable from 0.80 | yes | **Accepted**; that bin is not needed for the label: bins [−0.7, −0.5), [−0.5, −0.3), [−0.3, −0.1) are 50/50 in all 18 primary power sets of the three metal-poor bins (and in the 6 floor-0.20 sets of bin [−0.3, −0.1)) with d far below 0.25 |
| 5 | The non-monotone count covers K = 1–4 only (T-045 also counted K = 5); one Full null mock (set 87, bin [0.1, 0.3)) is still non-monotone after the better fit, so the new fits are not guaranteed global optima | yes (`run.py`, comment discloses it) | **Accepted**; reported in section 5.2 |
| 6 | All-star R1 bins mix young α-rich stars, accreted or halo stars and migrators, and subgiant selection multiplies the latent distribution by a smooth function of age | – | **Accepted** as a limit of the 2.1 design (interpretation, not validity of the test) |
| 7 | The run stopped early by the projection rule (first projection 16.2 h, actual 5.3 h; slow early sets suggest machine contention) and was resumed | yes: consent recorded in `log.md` (2026-11-21) | No action; results are deterministic |
| 8 | Literature: Shariat, El-Badry & Bhattacharjee 2025 (arXiv:2510.08675; 11 wide pairs do not exclude f > 1) and Chen, Sun & Ye 2025 (arXiv:2510.10092; age-scale shift) bear on point 1; young α-rich stars (Chiappini et al. 2015, Martig et al. 2015) and Kepler/APOKASC age distributions (Silva Aguirre et al. 2018, Miglio et al. 2021) on point 6 | the two 2025 papers are cited in this README; the others unverified (IDs given by the referee) | Noted; not used |
| 9 | Most important additional test: an error-scale power test for R1 (mocks drawn with f·e<sub>Age</sub>, f ∈ {1.2, 1.5, 2.0, f<sub>max</sub>}, fitted with f = 1), or more cheaply refit the data bins at several f | – | Registered as T-054 |

### Referee of R1-ERR (2026-11-22)

The independent referee was a subagent. It saw README sections 2.0, 2.6 and 2.7, the code of the block,
the tests and the three results files (`r1_err.json`, `r1_selfit.json`, `r1_sel.json`), but not sections
5–8 or `log.md`. It made only short inspections of the JSON. It found no bug and found every rule of 2.7
applied as written, with the label following from the per-set numbers. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | The generating model does not look like the data at any f: the mocks are 1.3–2.5 Gyr younger in median observed age, because the power model puts 57–85% of the stars uniformly on 1.5–7 Gyr; the data's valleys sit at 9.8, 7.5 and 9.3 Gyr while the mocks' gap starts at the 7.0 Gyr young edge, and n_reach compares depth only, not position. A split with more stars at 7–10 Gyr could fill the valley at a smaller f, so the true threshold could lie below 2.0 | yes (`age_pct_5_50_95_median_over_mocks`, `r1_sel.json` power models, `r1_selfit.json` `valley_t`) | **Accepted limitation** (as point 2 of the R1-SEL-FIT referee): R1-ERR's label is about XR22's idealised split, not about every split; stated in section 5.3's reading; see point 8 |
| 2 | The primary label at f = 2.81 hangs on the no-valley rule and on binomial noise: bin [−0.3, −0.1) has no valley in 50 of 50 mocks (so E(2.81) = 0 in term E), and primary and Full differ by 1 against 3 of 50 in bin [−0.5, −0.3), within the stated precision. "Explainable from f = 2.0" suggests the bin stays explainable at larger f, which it does not in term E. The ladder does not sample 2.0–2.81 | yes | **Accepted**: the label text is the pre-registered one and stands; section 5.3 states that bin [−0.3, −0.1) is explainable at f = 2.0 only in term E and loses its valley at 2.81, and that "sensitive at f = 2.81" (Full) against "robust" (term E) is within 50-mock precision. X = 1.5 does not depend on f = 2.81 |
| 3 | The companion refits point to sensitivity: with f in the likelihood the data's d falls below 0.25 in all three metal-poor bins of term N and Full at f = 2.81, with valleys moving to 9.6–11 Gyr; read together, R1-SEL-FIT's "not reproduced" plausibly needs f ≲ 2 | yes (`companion_refits`, valley ages 9.6–10.9 Gyr at 2.81) | **Accepted** as a reading, not a verdict (no mock calibration at that f, as 2.7 states); section 5.3 says so |
| 4 | The mocks' 95th percentile of observed age matches the data only at f ≈ 2.0 (two lower bins) or 2.81 (top bin); at f = 1.2 the mocks are too narrow on the old side, so either the old width exceeds 0.82 Gyr or f > 1 | yes | **Accepted** as a diagnostic, not a bound; reported in section 5.3 |
| 5 | Under e = r·τ the S15 pass rate falls with f (bin [−0.7, −0.5) 0.861 → 0.828 against the data's 0.872), and the fitter receives e = r·τ from the true age (inherited from SEL-2) | yes | **Accepted limitation**; no effect on the label (it holds under both mechanisms) |
| 6 | Code and rules: f scales only the deviate, e unchanged, no star dropped; `err_counts`, `err_explainable`, `err_label` match 2.7 and its amendments; checks passed; no moved goalposts | – | No action |
| 7 | Literature: Shariat, El-Badry & Bhattacharjee 2025 (arXiv:2510.08675) find XR22's quoted errors consistent with 11 wide pairs, which disfavours a random-error f much above 1.5, but pairs share [Fe/H] and model systematics and cannot see age-scale distortions that depend on age or [Fe/H]; other photometric subgiant and giant ages underestimate their errors by 2–5× | the 2025 paper is cited in 2.7; the "2–5×" statement is from the referee's search snippet, not verified | Noted; not used |
| 8 | Most important additional test: calibrate R1 at f = 2.0 and 2.81 with f in the likelihood (null and power mocks drawn with f·e and fitted with f), with a power model built from the data's f-deconvolved fit and matched to the observed-age marginal, comparing valley position as well as d | – | Registered as T-059 (backlog) |

### Referee of R1-ERRCAL (2026-11-23)

The independent referee was a subagent. It saw README sections 1–4, the code (`run.py`, `selaux.py`,
`mocks.py`, `m0.py`, the tests) and the results files (`r1_errcal.json` with its records, and the three
files it reads), but not sections 5–8 or `log.md`. It was told that the run had been interrupted and
resumed. It recomputed every label from the per-set d values and the data fits. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | The null threshold never applies: d* is the 0.25 cap in all 18 (f, variant, bin) cases. The few null mocks with a valley have d ≈ 0.36–0.9 (the referee's figure; in fact q<sub>s</sub> ≥ 0.358 wherever defined, single mocks down to 0.142). So the verdict reduces to "data d < 0.25 and median edge ≤ 9.5 Gyr", and the calibration only shows that smooth unimodal latents rarely give valleys | yes, except the range of single mocks (`d_star` 0.25 everywhere; q<sub>s</sub> ≥ 0.358 where defined; smallest valley d 0.142) | **Accepted limitation**; stated in section 5.4's reading |
| 2 | The data fits at f look over-deconvolved: the chosen K = 4 fits put a component at the lower width bound σ = 0.10 Gyr (`m0.py` `fit_mixture` bounds) in every case (in fact 15 of 18: not in bin [−0.5, −0.3) at f = 2.0), and in bin [−0.7, −0.5) one at the mean's upper bound (25 Gyr, giving the "peak" at 19.975 Gyr). A narrow peak lowers d mechanically. Mocks drawn and fitted with the same f never test a fit with an f larger than the true one, and age pile-ups from isochrone grids or priors could give such spikes too | yes in 15 of 18 (log σ = ln 0.1; the exceptions are bin [−0.5, −0.3) at f = 2.0, narrowest σ 0.30–0.31 Gyr, the shallow dips); μ = 25 in bin [−0.7, −0.5) | **Accepted**; stated in section 5.4; the test is registered as T-064 |
| 3 | The margins are small and the data's d has no uncertainty: bin [−0.5, −0.3) passes by 0.008 (term N) and 0.018 (Full) and fails by 0.021 (term E); the median edges are 0.125 / 0.175 Gyr below 9.5. The outcome is set by f, and f is not constrained | yes | **Accepted**; stated in section 5.4. A bootstrap of the data's d is part of T-064 |
| 4 | The data do not look like the power model: power-mock median d 0.003–0.06 with valleys at 8.1–9.4 Gyr, data d 0.05–0.27 with valleys at 9.6–11.0 Gyr and edges at 9.0–9.8 Gyr. Power is 0.9–1.0 everywhere, so "resolvable" carries no information. "Reproduced at 2.81" means "dips below 0.25", not an 8 Gyr split of XR22's shape | yes (`median_valley_t_mocks`, `data_valley_t`) | **Accepted limitation**; 2.8 kept the idealised split by design and stated the direction; section 5.4 says what the reading means |
| 5 | The metal-rich bins are taken at f = 1; this changes no verdict, since the three metal-poor bins alone are resolvable at both f | yes | No action |
| 6 | Records defect (`run.py`, `r1_errcal` record): `mocks.resumed` is false and `resumes` empty because only a 16 h stop counts as a resume; the two interruptions are invisible in `r1_errcal.json` except through `elapsed_h_total` 8.13 against `runtime_h` 2.07; `threads` holds the last session only | yes | **Accepted**; the interruptions are documented in section 5.4 and `log.md`; the code is not changed after the run |
| 7 | Resume: no bias or duplication. Each mock (k, j) has its own streams and one atomically written checkpoint; the checkpoint key hashes PARAMS, the code and the catalogue; the data-fit guard compares the full data and null fits exactly. 3,334 checkpointed mocks at the last start, 41 more than the 3,293 of the last progress line before the kill | yes (progress lines are printed per set, so up to 48 mocks can follow the last one) | No action |
| 8 | All 18 verdicts, the counts and the median edges recompute; the set numbering matches the loop nest; no goalposts moved; the outcome lies within the pre-registered outcome space and guess | yes | No action |
| 9 | Literature: Bovy, Hogg & Roweis 2011 (arXiv:0905.2979, extreme deconvolution) as the standard reference for mixture components collapsing towards zero width when errors are overestimated (the referee's recollection, unverified); arXiv:2510.10092 reports ages about 12.9% younger than XR22 with 10.8% scatter (found, not read) | not verified | Noted; not used |
| 10 | Most important additional test: a mismatched-f null. Draw the skew-normal and split-normal null mocks with f = 1 (and 1.5), fit them with f = 2.81 (and 2.0) by the same procedure, and record d, the valley rate and how often a component hits σ = 0.1 Gyr or μ = 25. If that over-deconvolution gives valleys with d < 0.25, the "reproduced at 2.81" readings come from the assumed f, not the data. Cheap companion: a bootstrap of the data's d in bin [−0.5, −0.3) at f = 2.81 | – | Registered as T-064 (backlog) |

### Referee of R1-ERRMM (2026-11-24)

The independent referee was a subagent. It saw README sections 1–4 (2.1 and 2.7–2.9 in particular), the code
(`run.py`, `selaux.py`, `test_errmm.py`) and the results files (`r1_errmm.json` and the four it reads), but not
sections 5–8 or `log.md`. It was told that the run had been interrupted and resumed. Because another study
was running it made only short read-only checks. It recomputed every label, reading and bootstrap fraction
from the per-set and per-replicate records and found each as recorded. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | The null family cannot produce the feature that makes the data's dips. Every data fit at 2.81 has its old component at the width floor σ = 0.10 Gyr, and so do 96–100% of the bootstrap replicates, against 0–32% of the mismatched null mocks (bin [−0.7, −0.5)) and 0–4% (the other bins). A unimodal latent with a sharp old cutoff, over-deconvolved with too large an F, can give a floor-width spike and a trough beside it; the smooth, young-peaked nulls never contain such an edge. Widening only the floor component of the recorded 2.81 fits (σ = 0.2 Gyr) gives d 0.293 (term N) and 0.282 (Full) in bin [−0.5, −0.3) | yes for the floor fractions (`frac_n_sig_lo`; section 5.4 for the data fits); the widening is the referee's illustration, not repeated by us | **Accepted limitation** (post hoc, section 5.5): "robust to an f mismatch" holds for smooth unimodal latents only; term N's and Full's 2.81 verdicts may depend on the σ floor. Floor refit and sharp-edged null registered as T-067 |
| 2 | In the deciding bin [−0.5, −0.3) the mismatched null does no work: d*_mm is the cap (null q<sub>s</sub> ≥ 0.651), so "robust" there only means data d < 0.25, with margins 0.008 (term N) and 0.018 (Full); resampling crosses 0.25 in 29% and 7% | yes | **Accepted**; section 5.5 reports reading A together with reading B |
| 3 | Valley positions and the edge rule sit near fixed limits: the data valley of bin [−0.7, −0.5) is at 10.93–10.98 Gyr (last cells of the 5–11 Gyr window), and at 10.58–10.98 Gyr in every replicate with a valley; null valleys at 9.35–9.55 Gyr; about 30% of that bin's replicates have a component at μ = 25 Gyr; its edge reaches 9.475 Gyr at the 95th percentile | yes (μ = 25 in 28–33%) | **Accepted limitation**; section 5.5 |
| 4 | The bootstrap is anchored (fit (i) used in 0–1 of 100 replicates in bin [−0.5, −0.3), K = 4 in all) and the estimator sits on a parameter bound (the σ floor), where the nonparametric bootstrap is not consistent; its spread (about 0.014) is a lower bound, and Full's 0.91 could fall below 0.80 with a larger spread | yes (`i_used_any`, K counts); the consistency point is the referee's (Andrews 2000) | **Accepted**; section 5.5: Full's "stable" is not firm; the design was registered with the anchoring caveat (2.9) |
| 5 | Power is reused from R1-ERRCAL (≥ 0.90 at every d*_mm); its idealised split has no floor-width ridge | yes | No change; as registered (2.9) |
| 6 | One f for all stars: if the quoted errors depend on age or [Fe/H] (e.g. overestimated for old stars), a uniform F over-deconvolves exactly the old ridge; neither g explores this | not testable from the results | **Accepted limitation**; section 7 |
| 7 | `errmm_evaluate_b`'s `d_sd` counts d = 1 for replicates without a valley, so it overstates the spread 5–10 times in bins [−0.7, −0.5) and [−0.3, −0.1) | yes (0.12–0.15 against 16th–84th ranges of about 0.03) | **Fixed in the report**: `d_sd` is not quoted; section 5.5 gives percentile ranges. The code is not changed after the run (as registered) |
| 8 | Records: the resume is not in `r1_errmm.json` (`resumed` false, only `elapsed_h_total` 7.28 against `runtime_h` 3.65 hints at it); the first projection counts 1,942 checkpointed mocks, not the 1,934 of `log.md`; `threads` holds the last session's settings | yes | **Fixed in the records**: section 5.5 and a correction line in `log.md` |
| 9 | Resume: no bias or duplication (no repeated d within or across sets, none shared with R1-ERRCAL's mocks; streams per (k, j); the fits at 1.5 compared exactly; the bootstrap resample regenerated per variant; set 38, split across the sessions, shows no break). All labels, readings and fractions recompute | the referee's checks; the labels and fractions also by us | No action |
| 10 | Literature: Bovy, Hogg & Roweis 2011 (arXiv:0905.2979, extreme deconvolution; components collapse when errors are overestimated); Andrews 2000 (Econometrica 68, 399; bootstrap at a parameter bound); Silverman 1981 and Hartigan & Hartigan 1985 (multimodality tests against a smooth or unimodal null) | not verified (the referee's recollection) | Noted; not used |
| 11 | Most important additional test: a null with a sharp-edged unimodal latent matched to the data (the data's 2.81 fit with the gap filled monotonically up to the old ridge, then a cliff; or a log-concave latent), drawn at g = 1.0 and 1.5 and fitted with 2.81, recording the floor rate and valleys with d ≤ 0.24 near 10.2 Gyr. A cheap first step: refit the nine 2.81 data fits with the width floor at 0.2 and 0.3 Gyr | – | Registered as T-067 (backlog) |

### Referee of R1-FLOOR (2026-11-29)

The independent referee was a subagent. It saw README sections 1–4 (2.1 and 2.8–2.10 in particular), the code
(`run.py`, `m0.py`, `selaux.py`, `test_floor.py`) and the results files (`r1_floor.json` of the first run and the
files it reads), but not sections 5–8 or `log.md`. It recomputed the labels and readings and found them as
recorded. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| a1 | The reported component weights are shifted by one component: `floor_components` put the reference logit last, `m0.mix_unpack` puts it first | yes | **Fixed** (`floor_components` calls `m0.mix_unpack`; test); the floor step was rerun and d, verdicts, labels and readings are identical |
| a2 | The K = 5 fits of the refits, which the mode-matching rule uses, were not saved, so that rule cannot be audited | yes | **Fixed**: `k5_fit` saved per refit in the rerun |
| b1, b3 | The data cannot separate a collapse onto the fit bound from a narrow real population. All 27 fits hit the K = 4 cap; the recorded K = 5 fits at 0.1 have no floor component in bin [−0.5, −0.3), widths above 0.26 Gyr, and d 0.176 / 0.145 / 0.131 (terms E, N, Full) below 0.25. The crossing floors of term N are about 0.12 Gyr (bin [−0.5, −0.3)) and 0.29 Gyr (bin [−0.3, −0.1)) | K = 4 in all 27: yes (`r1_floor.json`); the K = 5 d values recomputed from `r1_errcal.json` `k5` agree; the crossing floors are the referee's interpolation; ours, post hoc: the refits' own K = 5 fits (`k5_fit`) give d 0.177 / 0.145 / 0.130 at 0.2 and 0.172 / 0.140 / 0.128 at 0.3 in that bin | **Accepted**, the central post-hoc qualifier (section 5.6): "rests on the width floor" holds for the pre-registered K = 4 rule, not for the data in general; T-067 step 2 |
| b2 | Bin [−0.7, −0.5)'s loss at 0.3 comes from the K = 5 mode-matching rule (a young spike of about 1%), not the old ridge; without the filter d is 0.034–0.038 | the no-filter d recomputed from the saved components agrees | **Accepted**; not decisive (section 5.6) |
| b4 | The likelihood cost: same-K ΔNLL 2.3–7.7 at 0.2 (deciding bin 3.5 / 3.8), 9.7–20.6 at 0.3; its nominal significance is uncalibrated (bound, K cap) | yes | **Accepted**; reported without a significance (section 5.6) |
| b5 | Narrow components on both sides of the valley and a component at the μ = 25 Gyr bound question the f = 2.81 fits themselves | yes (floor components at μ ≈ 2.5–2.8 Gyr and on the old ridge; every refit of bin [−0.7, −0.5) has a component of about 0.1% weight at μ = 19.6–25 Gyr, at the 25 Gyr bound by the 10⁻⁶ count in S15E at 0.2 and within 10⁻⁴ of it in S15E and Full at 0.3, as in R1-ERRMM's replicates) | **Accepted limitation** (section 5.6) |
| b6 | Term N was already marginal at 0.1 (R1-ERRMM bootstrap 0.228 / 0.243 / 0.256) | yes (`r1_errmm.json`) | **Accepted** (section 5.6) |
| b7 | Edge shifts: the valley moves younger by about 0.3 Gyr per floor step (deciding bin 10.2 → 9.9 → 9.6 Gyr) and the edges drop; never decisive, since at 0.2 only [−0.7, −0.5) and [−0.3, −0.1) are almost disjoint, with edges of 9.3 and 8.9 Gyr | yes, from `r1_floor.json`: valley shifts 0.25–0.35 Gyr per step; edge drops 0.05–0.25 Gyr per step (0.10–0.50 Gyr from 0.1 to 0.3; the referee said 0.05–0.3); edges at 0.2 9.275–9.325 and 8.925 Gyr | Noted; no change |
| b8 | "Undetermined" vs "not reproduced": XR22's idealised power split (σ<sub>old</sub> 0.82 Gyr, a gap from 7.0 to about 10–11.7 Gyr) is not limited by a 0.3 Gyr floor, so power at the raised floor is probably still high, pointing to "not reproduced" rather than "undetermined" | not computed (the referee's argument, post hoc) | Noted; no change (2.10 leaves this open) |
| e | Most important additional test: a parametric-bootstrap likelihood-ratio test at 2.81 for bins [−0.5, −0.3) and [−0.3, −0.1), from a wide truth (the floor-0.3 refit) and a narrow truth (the floor-0.1 fit), fitted at both floors with K = 5 allowed or the cap raised | – | Added to T-067 step 2, next to the sharp-edged null |

### Referee of R1-FLOOR2 (2026-11-30)

The independent referee was a subagent. It saw README sections 1–4 (2.1 and 2.8–2.11 in particular), the code
(`run.py`, `m0.py`, `selaux.py`, `test_floor2.py`) and the results files (`r1_floor2.json` and the files it reads),
but not sections 5–8 or `log.md`. It recomputed p and power exactly from the per-mock statistics and found them as
recorded. Triage (all post hoc):

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | In bin [−0.5, −0.3) the BIC-chosen truths are K = 5 and the wide and narrow truths are essentially the same mixture (equal to optimiser precision) (old ridge μ 10.51–10.53 Gyr, σ 0.405 / 0.334 / 0.311 Gyr in both), so the power is about 0 by construction; the registered reading ("cannot tell the two truths apart at this sample size") misstates the cause: with K = 5 the fit at the 0.1 floor does not use the floor (T5_old ≈ 0). The 2.1 verdict uses K ≤ 4, where the fit does sit on the floor; the K = 4 cost (T4_old) was not computed | yes (`m0.mix_unpack` on the truths; we add that no component is at the 0.1 floor, the smallest σ being the young peak's 0.264–0.266 Gyr) | **Accepted** (important): label as registered; section 5.7 states the cause; T4_old in T-075 |
| 2 | The manual pause and resume are not recorded in `r1_floor2.json` (`mocks.resumed` false, `resumes` empty, `runtime_h` 0.98 and `run_info_floor2.json` cover the second session only; `elapsed_h_total` 4.26 is right): `MockStore` records resumes only after a stop at the 16 h limit. The code was unchanged between the sessions except `parts` (not in the key), the truths were compared exactly on resume and the streams are deterministic, so the numbers are unaffected | yes | **Accepted** as a records limitation; documented in section 5.7 and `log.md`; the fix is in T-075 |
| 3 | Label A ignores where the valley is. With no matched null, g/F = 0.36 and 0.53 driving floor collapse in 100% of mocks, and no mock valley within 0.5 Gyr of the data's, the 18 "reproduces" labels carry essentially no information about the data's dip | yes | **Accepted**: section 5.7 does not present part A as support for "the dip is an artefact" |
| 4 | Bin [−0.3, −0.1)'s "prefer a narrow component" may reflect misspecification rather than a narrow population: the data's T5_old is also in the tail of the narrow truth (narrow mocks ≥ data 0 / 1 / 2 of 50), the narrow truth sits on the 0.1 bound, a burst narrower than 0.1 Gyr is implausible, and over-deconvolution (true errors smaller than F·e) or an age pile-up near 9.9 Gyr would give the same | yes (the counts) | **Accepted** (key caveat): the label stands as registered but does not establish a real narrow population; T-075 |
| 5 | The truths come from the data's own fits and already contain the dip (truth valley d 0.13–0.18 in bin [−0.5, −0.3), 0.001–0.02 in [−0.3, −0.1)), so part B tests the width of the ridge, not the dip's existence | yes (2.1 valley rule on the truths) | **Accepted** (section 5.7) |
| 6 | Full and S15N behave differently: in bin [−0.5, −0.3) the wide-truth collapse rate is 0.72 in Full and 0 in S15N, and T4_all has p 0.96 (Full) against 0.02 (S15N, power 0.14); conclusions about the floor depend on the S15 error cut | yes | **Accepted** (section 5.7) |
| 7 | The split age t<sub>v</sub> (R1-ERRCAL's K = 4 valley) differs from the truths' K = 5 valleys; the pinned test would not catch a component just below t<sub>v</sub> (pinned rate 0, so inactive); the bin [−0.3, −0.1) truths have a weight-0.001 component at the μ = 25 bound (no practical effect). Nesting, T ≥ 0, the K = 5 embedding, the bounds and the p and power formulas were checked | – | Noted; no change |
| 8 | Literature: Xiang & Rix 2022 (arXiv:2203.12110, checked by the referee through a search); arXiv:2305.13431, arXiv:2607.02940, Haywood et al. 2016 (arXiv:1601.03989) and Bovy, Hogg & Roweis 2011 (arXiv:0905.2979) not verified (the referee's recollection) | partly | Noted; not used |
| 9 | Most important additional test, in bin [−0.3, −0.1): decompose the data's T5_old ≈ 10 by star or cell between the stage-2 and stage-3 fits (a few stars with small errors near 9.9 Gyr, or a catalogue age spike?); draw wide-truth (σ = 0.3) mocks at g = 2.0 and 2.4 and fit them at F = 2.81 (over-deconvolution check of the label); record T4_old in the deciding bin; make `MockStore` record manual resumes | – | Registered as T-075 (backlog) |

### Referee of R1-FLOOR3 (2026-12-03)

The independent referee was a subagent with sections 2.1 and 2.8-2.12, sections 5.4-5.7, the code and the results; it
reran the stages from the cache in scratch scripts (nothing written to the repository) and reproduced `r1_floor3.json`
at f = 2.81. Triage (post hoc):

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | The decomposition share is the top cells' sum over the net T5_old, the small difference of +94.2 and −83.7 (S15N), so any cancelling decomposition reads "a few cells"; the by-age table shows the narrow fit trading the wings for the core over thousands of stars | the by-age table and the label: yes (`r1_floor3.json`); the sums the referee's | **Accepted**: the label stands as registered and is read as uninformative (section 5.8) |
| 2 | The over-deconvolution rule is one-sided: at g = 2.0 the data lie in the mocks' lower tail (0.98 and 1.00 ≥ data), so the reading rests mainly on g = 2.4 | yes | Accepted (section 5.8) |
| 3 | T5_old is non-monotone and wide in f (S15N 3.49 / 7.21 / 0.71 / 3.85 / 10.50 / 14.19 at f = 2.0-3.0); T4_old in bin [−0.3, −0.1) stable (13.7-21.1); no optimiser failure found by cross-starting | the referee's scan | Accepted (section 5.8) |
| 4 | The truths are not wide: their old σ is on the 0.3 Gyr bound, and the data at f = g = 2.0 still prefer σ < 0.3 (at 2.4 only weakly) | yes (`over_deconvolution_truths`) | Accepted (section 5.8) |
| 5 | Mock fits start from the data's F fits (R1-FLOOR2's convention), which could favour the narrow optimum | yes | Noted |
| 6 | `MockStore` logs a replay of a fully finished store as "continued"; the pile-up docstring says "weighted" (counts are used) | yes | Noted (harmless; a finished store is removed by `finish()`) |
| 7 | The pile-up test cannot see a narrow component blurred to 0.2-0.6 Gyr; the largest neighbour bin [9.75, 9.85) has 534, about 3σ above the mean | yes (the counts) | Noted (section 5.8) |
| 8 | In the deciding bin K = 5 beats K = 4 by about 160 in BIC; T4_old 10.9 / 3.9 / 0.0 and the K = 4 old σ 0.10 / 0.13 / 0.32 at f = 2.81 / 2.4 / 2.0, so the 2.1 verdict rests on the K cap, f = f<sub>max</sub> and the floor | the referee's computation | **Accepted** (section 5.8); follow-up T-092 |
| 9 | Literature (unverified): Xiang & Rix 2022 arXiv:2203.12110; Bovy, Hogg & Roweis 2011 arXiv:0905.2979; Self & Liang 1987 (boundary likelihood-ratio tests); Shariat, El-Badry & Bhattacharjee 2025 arXiv:2510.08675 | not verified | Noted |
| 10 | Stop the width-floor line; next: the deciding bin's 2.1 decision with K uncapped (BIC, K up to 6) across f ∈ {2.0, 2.4, 2.81}, with null mocks from the uncapped fits | — | **Accepted**: T-092 |

### Referee of R1-KFREE (2026-12-04)

The independent referee was a subagent with sections 2.0, 2.1, 2.8 and 2.13, the code, the tests and the results
(`r1_kfree.json`, `r1_errcal.json`); it recomputed d, the valley and the NLL of the K = 4–6 data fits in scratch
scripts (nothing written to the repository). It found the labels as registered and no bug that changes a reading.
Triage (post hoc):

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | The nulls do not calibrate d*: they are worse than K = 5 by about 2,500–4,000 in NLL, their mocks choose K = 3–4 and rarely form a valley, so d* = 0.25 is the cap in every cell and the reading is "data d < 0.25"; a valley-free null of the data's complexity was not tried (the R1-FLOOR3 referee's "null mocks from the uncapped fits") | q<sub>s</sub> and K chosen: yes (`per_set`); the NLL gap from `bic` and `null_nll`: yes | **Accepted** (section 5.9); follow-up T-093 |
| 2 | The readings are a threshold crossing in f: d falls smoothly with f (components narrow), crossing 0.25 near f ≈ 2.25–2.45 | the d values: yes; the interpolation the referee's | Accepted (section 5.9) |
| 3 | The variant split at f = 2.4 is within about one bootstrap width of the cap (d − 0.25 = +0.008 / −0.016 / −0.027); no K = 5 bootstrap | yes | Accepted (section 5.9); a K = 5 bootstrap in T-093 |
| 4 | K = 6 fits: d within 0.005 of K = 5 at 2.0 and 2.4, 0.09–0.18 at 2.81 for 2–5 in NLL; no reading flips; the K = 6 optimum is not checked by check (a) | the referee's recomputation | Accepted (section 5.9) |
| 5 | The 2.81 conditional verdict needs R1-ERRCAL's capped bins; S15E's [−0.7, −0.5) valley at 10.975 Gyr is 0.025 Gyr inside the window | yes (`r1_errcal.json`) | Accepted (section 5.9) |
| 6 | Power mocks (d about 0.001, median valleys at 8.1–8.4 Gyr) do not resemble the data's split (d 0.13–0.32, valleys 9.0–9.5 Gyr), so "resolvable" is automatic | yes | Noted (a 2.8 choice) |
| 7 | The chosen K = 5 fits use no floor component (smallest σ 0.26 Gyr); the unchosen K = 6 fits put their extra component at 0.10–0.15 Gyr in 8 of 9 cells, so the floor shapes BIC's choice; mock floor use is recorded per mock but not summarised | the referee's | Noted |
| 8 | `nonmonotone` 1–3 in some null sets (anti-conservative if BIC under-selects K there); `o_nonmonotone` 49–50 of 50 in some power sets (fit (i) rescues them); the null fits are identical to R1-ERRCAL's although 2.13 and a code comment say they differ; the bin decision records carry `t: None` | yes | The null-fit statement corrected (section 5.9, and the comment in `run.py`); the others noted |
| 9 | Literature: Xiang & Rix 2022 arXiv:2203.12110; Bovy, Hogg & Roweis 2011 arXiv:0905.2979; Biernacki, Celeux & Govaert 2000 (BIC with misspecified shapes); Shariat, El-Badry & Bhattacharjee 2025 arXiv:2510.08675; Helmi et al. 2018 arXiv:1806.06038 and Bonaca et al. 2020 arXiv:2004.11384 (a merger-era burst could make a narrow ridge real) | not verified | Noted |
| 10 | Most important test: a data-matched valley-free null (the best K ≤ 6 fit constrained to have no valley or d ≥ 0.25 in 5–11 Gyr), ≥ 50 mocks per mechanism refitted by the full rule, d* and ΔNLL from them, also with true errors g < f; plus a 100-replicate bootstrap of the K = 5 d at 2.4 and 2.81 | — | **Accepted**: T-093 |

### Referee of R1-VFNULL (2026-12-05)

The independent referee was a subagent with section 2.14 (and 2.0–2.13 as needed), the code and the results
(`r1_vfnull.json`, `r1_kfree.json`), not sections 5–7 or the log. It recomputed d*_VF, the p-values, the part-B counts,
the bootstrap agreement and the labels from the JSON (all match) and found the readings evaluated as registered.
Triage (post hoc):

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | The constrained fits start asymmetrically: the data's from their own constrained optimum (T − T40 ≈ 0 for cap), a mock's from the data's optimum plus perturbations, so mock T can be inflated by a few units and the cap p biased upward (S15N, 2.81: T<sub>data</sub> 3.14, mock median 2.8); the polish only lowers the unconstrained side | yes (`vf_mock_constrained`, `run.py`) | **Accepted** (section 5.10); symmetric starts in T-097 |
| 2 | The cap test is empty for S15E at 2.4: the data's d 0.2575 > 0.255, T ≈ 2·10⁻⁵, p = 1, and no d* ≤ 0.25 could make it almost disjoint | yes | Accepted (section 5.10) |
| 3 | The penalty's gradient takes an argmax through L and R (non-smooth at ties), a plausible source of the nodip optimiser noise (T − T40 −7.7 / −4.3 at 2.4); D ≥ c is accepted without a tolerance (harmless: accepted D ≥ 0.2549) | the noise: yes; the cause plausible | Noted |
| 4 | d is biased low: cap latents (D = 0.255) refitted at F give median d 0.10–0.20, valley-free latents a valley in every mock (d 0.46–0.68); so 2.1's raw d < 0.25 means little uncalibrated, and the data's d is what a D ≈ 0.255 latent gives | partly: the bias yes (`per_set`); the last clause no: in 6 of 8 cap sets the data's d is above every mock's (our check), so the data's dip is shallower than a typical D ≈ 0.255 latent's | **Accepted in part** (section 5.10) |
| 5 | No power near the boundary: power at d*_VF is from R1-KFREE's near-empty-gap sets; latents with D = 0.10–0.20 untested, so the label means "consistent with D ≥ 0.255", not "excludes D < 0.25" | yes | **Accepted** (section 5.10); T-097 |
| 6 | The nulls' mocks are simpler than the data: data and replicates K = 5 (84–99%), cap mocks K = 4 in 37–39 of 50 at 2.81, nodip mocks K = 4 in 36–50 of 50 | yes | Accepted (section 5.10) |
| 7 | Over-deconvolution makes d non-identifiable at 2.81: a valley-free latent drawn with 2.0·e gives d ≤ the data's in 50 of 50 (S15E); only T separates them, so the nodip likelihood ratio is the robust result | yes | Accepted (section 5.10) |
| 8 | The quantile rule and the likelihood ratio use the same mocks (one test); d* is the minimum over sets and the r·τ sets give lower d; the nodip latent drops the 10.5 Gyr peak at 2.81 | yes (`features`) | Noted (the first stated in 2.14) |
| 9 | Literature: Xiang & Rix 2022 arXiv:2203.12110 describe a "rather sharp transition" near 8 Gyr, not an empty gap (consistent with a required but not almost disjoint dip); Bovy, Hogg & Roweis 2011 arXiv:0905.2979 on deconvolution artefacts; Sahlholdt et al. on isochrone-age artefacts (ID unverified) | not verified by us | Noted |
| 10 | Most important test: an injection–recovery scan across the boundary (constrained latents with D = 0.10, 0.15, 0.20, 0.255 at F, 50 mocks each, the mocks' constrained fits given the data's advantage), giving the power near 0.25, a debiased d-to-D curve and the T inflation; then stop this line | — | **Accepted**: T-097 (by the user's standing delegation; then the line stops) |

### Referee of R1-VFSCAN (2026-12-05)

The independent referee was a subagent with sections 1–4 of this README (2.13–2.15 in particular), the code
(`run.py`, `test_vfscan.py`) and the results (`r1_vfscan.json`, `r1_vfnull.json`, `r1_kfree.json`), not sections 5–7
or the log. It found no code bug that changes a reading and every reading evaluated as registered (α/2 per tail, the
maximum over the mechanisms, reading 1's run of levels, the summary logic, the cap test with T<sub>ext</sub>). Triage (post hoc):

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | Closure failure: the level at the data's own D (0.255 at 2.4, NLL cost 0.01 for S15E; 0.15 and 0.20 at 2.81 for S15E, cost 0.7 and 0.5; 0.15 for S15N, cost 0.03) is "excluded (too shallow)" with 0 of 50 mocks reaching the data's d under each mechanism; the caveat of 2.15 (reading 5) is triggered in every cell, so the label does not constrain D | yes (`latents`, `per_set`) | **Accepted** (section 5.11) |
| 2 | The likelihood contradicts the d calibration: the consistent levels (0.35, 0.50) cost 12–93 in NLL, a true latent would cost O(1); the generator, the error model or F is misspecified | yes (`dnll_vs_kfree_k5`; also 0.255 at 2.81 is consistent, cost 6.2 / 12.2) | **Accepted** (section 5.11) |
| 3 | The mocks are simpler than the data: the data prefer K = 5 over K = 4 by 122–184 in BIC, mocks choose K = 4 in 16–96% and never K = 6; part of the d bias may be a K-selection artefact | yes (`r1_kfree.json` BIC, `k_chosen`) | Accepted (section 5.11) |
| 4 | The optimiser asymmetry is not the cause: fit (o) starts every mock at the data's fit and the mock procedure reproduces the data's d, yet mocks come out deeper | yes | Accepted (section 5.11) |
| 5 | The low levels change shape: at D₀ = 0.10–0.15 a fourth peak at 7.1–7.3 Gyr; all valleys at 9.1–9.7 Gyr, not near 8 Gyr; the curve mixes depth with topology | yes (`latents` peaks) | Accepted (section 5.11) |
| 6 | The mechanism matters about as much as the effect: r·A shallower by 0.03–0.05; under r·τ alone 0.35 is excluded for S15E at 2.4 | for S15E (0.02–0.05 at D₀ = 0.15–0.20; set 8: 0 of 50); for S15N the two differ by at most 0.02 | Accepted in part (section 5.11) |
| 7 | The 1/51 floor and the four uncorrected cells are not an issue: every exclusion is 0 of 50 under both mechanisms with the 84th percentile well below the data's d; the summary needs all three low levels | yes | Noted |
| 8 | The test name `test_extended_round_never_raises_T` reads stronger than 2.15 ("T<sub>ext</sub> need not be below T<sub>std</sub>") | the test asserts only T<sub>ext</sub> ≥ 0 (with a comment saying so) | Noted (name only) |
| 9 | Literature: Xiang & Rix 2022 arXiv:2203.12110; Bovy, Hogg & Roweis 2011 arXiv:0905.2979 (deconvolution depends on the error model); isochrone-grid pile-ups as a source of extra structure (no ID) | not verified by us | Noted |
| 10 | Most important test: a closure check of the generator on statistics other than d (ΔBIC K = 4 → 5, the chosen-K distribution, a goodness-of-fit statistic) from mocks of the data's own K = 5 fit; if the data fall outside, every injection-calibrated reading from R1-ERRCAL on inherits the problem. Stop this line as pre-registered; further work should fix the generator, not the decision rule | — | **Not scheduled** (the referee recommends stopping; by the user's standing delegation); recorded in section 7 |

## 7. Open questions

- **A selection term consistent with the error mechanism (T-031, done).** Re-tested in section 5.1
  with an empirical age-dependent pass fraction (term E), a corrected power floor and r keyed by
  age. The -SEL labels are reported there next to the original ones.
- **R1-SEL's deciding bin (T-045, done as a diagnostic).** The power of bin [−0.7, −0.5) was lost to
  local optima of the mock fits; with data-independent starts it is 1.00 in all six sets, so R1-SEL
  would read "not reproduced" if the null sets and the other resolvable bins hold up under the same
  refit (section 5.1, post hoc; not tested). A pre-registered rerun of
  R1-SEL with such starts in every mock fit, null sets and all bins included, is T-049.
  **Closed by R1-SEL-FIT (T-049, 2026-11-21, section 5.2).** The null sets kept d* at its cap 0.25
  (no null mock passed), the three metal-poor bins have power 1.00 in every variant, and bin
  [−0.1, 0.1) became resolvable too. R1-SEL-FIT reads "not reproduced (robust; selection-term
  robust)", at both floors, under the catalogue's quoted age errors. R1-SEL's "undetermined" stands as
  its own pre-registered outcome.
- **Error scale of R1 (T-054).** R1's power mocks are drawn and fitted with the catalogue's quoted
  age errors (f = 1), so whether a nearly disjoint latent split blurred by larger true errors would
  look like the data's dip is untested (referee, section 6). An error-scale power test (mocks drawn
  with f·e<sub>Age</sub>, f ∈ {1.2, 1.5, 2.0, f<sub>max</sub>}, fitted with f = 1) is registered as T-054.
  **Closed by R1-ERR (T-054, 2026-11-22, section 5.3).** R1-ERR reads "robust up to f = 1.5 (one bin
  explainable from f = 2.0: [-0.3, -0.1))": up to 1.5 times the quoted errors the blurred split leaves
  valleys far deeper than the data's in all three metal-poor bins; from about twice the quoted errors
  bin [−0.3, −0.1) no longer separates the readings (Full reads "sensitive at f = 2.81"). A
  prior-shaped (skewed) error kernel stays untested, since no specification of XR22's age-posterior
  shapes is available here.
- **Calibration with the error scale in the fit (T-059, done).** R1-ERRCAL (section 5.4) reads "at f = 2.0:
  not reproduced; at f = 2.81: not reproduced" in S15 term E, and "reproduced at 2.81" in term N and Full, by
  margins of 0.01–0.02 in d. Open: whether fitting with too large an f creates dips from smooth latents (the
  data fits at f, 15 of 18, have a component at the width bound), and the data's d has no uncertainty. A mismatched-f null
  with a bootstrap of the data's d is registered as T-064.
  **Tested by R1-ERRMM (T-064, 2026-11-24, section 5.5).** Smooth unimodal nulls drawn with the quoted errors (or
  1.5 times them) and fitted with 2.81 never dip as deep as the data, so the 2.81 verdicts stand against that
  null; the bootstrap finds term E's "not reproduced" and Full's "reproduced" stable and term N's unstable; its spread is
  a lower bound (the fit is anchored and sits at a parameter bound), so Full's 0.91 is not firm (referee).
- **The width floor and sharp-edged latents (T-067).** Every data fit at 2.81 and nearly every bootstrap
  replicate has a component at the width floor σ = 0.1 Gyr, which the smooth nulls rarely reach. Whether term
  N's and Full's "reproduced at 2.81" survives a wider floor, and whether a unimodal latent with a sharp old
  edge, over-deconvolved, gives such dips, is registered as T-067 (refit the nine 2.81 data fits with the floor
  at 0.2 and 0.3 Gyr; then a sharp-edged null matched to the data, as a new pre-registration).
  **Step 1 done (R1-FLOOR, 2026-11-29, section 5.6).** With the floor at 0.2 or 0.3 Gyr, term N and Full are no
  longer reproduced (bin [−0.5, −0.3) rises above 0.25), term E is unchanged. But all fits are at the K = 4 cap
  and the recorded K = 5 fits at the 0.1 Gyr floor keep the dip below 0.25 without a floor component in the deciding bin
  [−0.5, −0.3) (referee), so the data
  cannot yet tell a fit-bound collapse from a narrow real population. Step 2 (open): the sharp-edged null and a
  parametric-bootstrap likelihood-ratio test at 2.81 for bins [−0.5, −0.3) and [−0.3, −0.1) (wide truth: the
  floor-0.3 refit; narrow truth: the floor-0.1 fit; fitted at both floors with K = 5 allowed or the cap raised).
  **Step 2 done (R1-FLOOR2, 2026-11-30, section 5.7; T-067 closed).** Post hoc (referee): the sharp-edged null was
  not matched to the data, so part A is uninformative; in the deciding bin [−0.5, −0.3) the floor question stays
  open (with K = 5 the best fit needs no floor, while the 2.1 verdict uses K ≤ 4 and the K = 4 cost of widening the
  old side was not computed); in bin [−0.3, −0.1) the data prefer a floor-bound old ridge to a 0.3 Gyr one
  (p = 1/51), which over-deconvolution or an age pile-up would explain as well. Open, registered as T-075: a per-star
  decomposition of that preference, wide-truth mocks drawn at g = 2.0 and 2.4 and fitted at 2.81, T4_old in the
  deciding bin, and resume records in `MockStore`. **Done (R1-FLOOR3, 2026-12-03, section 5.8; T-075 closed):** the
  narrow-component preference is spread over the ridge's core, with no pile-up, and is not robust to the error scale
  (over-deconvolution at g = 2.4 reproduces it); the width-floor line stops. In the deciding bin the K = 4 verdict uses a
  capped model that K = 5 beats by about 160 in BIC; open, registered as T-092: the 2.1 decision there with K uncapped
  across an error-scale ladder, calibrated with null mocks from the uncapped fits. **Done (R1-KFREE, 2026-12-04,
  section 5.9; T-092 closed):** BIC picks K = 5 at every f; the bin is "almost disjoint" at f = 2.81 in every variant
  (S15E included), "not almost disjoint" at 2.0, and at 2.4 within noise of the cap; d* stays at its cap because the
  smooth nulls never reach the data's complexity, so the reading is a crossing of d = 0.25 near f ≈ 2.3–2.4. Open,
  registered as T-093: a valley-free null of the data's complexity (a K ≤ 6 fit constrained to have no valley) to
  calibrate d* and a likelihood-ratio test, also with true errors smaller than the fitted scale, and a bootstrap of
  the K = 5 d. **Done (R1-VFNULL, 2026-12-05, section 5.10; T-093 closed):** the valley-free nulls are rejected
  (p = 1/51) at f = 2.4 and 2.81, so the data require a dip; but against the cap null (D ≥ 0.255) the calibrated
  threshold falls to 0.06–0.13 and the bin reads "not almost disjoint (calibrated)" at both f in both variants, because
  the fit biases d low. Open, registered as T-097 (after which the line stops): an injection–recovery scan across the
  boundary to give the power near d = 0.25 and a debiased d-to-D calibration. **Done (R1-VFSCAN, 2026-12-05, section
  5.11; T-097 closed):** latents at D = 0.10–0.20 give deeper dips than the data's in every mock, so "D ≤ 0.20
  excluded" at f = 2.4 and 2.81 in both variants, but mocks from latents at or next to the data's own maximum-likelihood D never reach
  the data's d (the generator fails closure), so the dip's depth is not determined; the line stops here. Not scheduled
  (referee): a closure check of the mock generator against the data on statistics other than d (ΔBIC K = 4 → 5, the
  chosen-K distribution, a goodness-of-fit statistic), which would bear on every injection-calibrated reading from
  R1-ERRCAL on.
- **Which error generator is right.** Open points from section 5.1, readings 2–4:
  - Term N fails recovery only under the τ-keyed generator, whose pools carry the age dependence
    of the pass fraction that the errors themselves create.
  - Catalogue errors that depend on Teff or M<sub>K</sub> at fixed observed age are not mocked.
  - The intrinsic-SEL label holds only for an error scale f ≳ 0.83, which nothing here bounds.
  - An old component with tails heavier than Gaussian was not tested.
  - One error scale f is applied to every star. Errors that depend on age or [Fe/H], for example
    overestimated for old stars, are not mocked (R1-ERRMM referee, point 6).
- **Limitations noted by the referee.** Mock fits start from the data fit with 3 starts while data
  fits use 40; f<sub>max</sub> = 2.81 (dominated by the true late-phase age spread and by σ<sub>sel</sub>) is not a
  usable error scale; latent peaks pile up at the 20 Gyr grid edge in metal-rich bins, which affects
  BIC and the K cap. For R1, R1-SEL-FIT (section 5.2) adds 8 data-independent starts per K to
  every mock fit.
- **R1 power.** Metal-rich bins have no power under the pre-registered generating model (one by
  construction, section 5); a model with a sharper young edge, or ages from a different pipeline,
  would be needed to resolve them. With better mock fits (R1-SEL-FIT, section 5.2), bin [−0.1, 0.1)
  is resolvable (power 0.84–1.00). Bin [0.1, 0.3) is not (power 0.30–0.70; its power mocks give
  median d ≈ 0.23–0.28 against a true 0.038), so the density-model limit remains there.
- **Absolute age scale.** The 13 Gyr mean moves by ~1 Gyr with the isochrone grid and α scale, and the
  deconvolved mean is 0.3–0.7 Gyr lower; an independent age scale (e.g. Chen, Sun & Ye 2025) on the
  same stars would show whether the onset epoch survives.
- **Mock budget (done in the re-test).** R-SEL used 50 mocks per set. The R1 line still sits on
  one bin's power (section 5.1). In R1-SEL-FIT it does not: three bins have power 1.00 in every
  variant (section 5.2).

## 8. Exploring via chat

How a coding agent answers "what if" questions about this study without touching `results/`
(rules: AGENTS.md section 2). All knobs below reuse the cached catalogue (about 16 MB, fetched once).

| Knob (`PARAMS`) | Meaning | Safe range | Cache only, or new data (size)? |
|---|---|---|---|
| `cut` | S15 relative-error cut e<sub>Age</sub>/Age | 0.10–0.20 | cache only |
| `r1_bins` | [Fe/H] bins of R1 | 0.1–0.3 dex wide, within −1 to 0.4 | cache only |
| `valley_lo`, `valley_hi` | age range searched for the R1 valley (Gyr) | 4–12 | cache only |
| `kmax` | largest mixture size for R1/R7 | 3–5 | cache only |
| `nstart`, `nstart_r1_data` | optimiser starts (models; 1-D mixture data fits) | 8–80 | cache only |
| `n_mock` | mocks per set (R1 calibration, recovery) | 2–50 (2 for a quick run; verdicts need the full count) | cache only |
| `seq_feh`, `seq_jphi` | [Fe/H] window and J<sub>φ</sub> cut of samples A/B | −1.5 to 0.5; 0–1000 | cache only |
| `r2_feh`, `r2_jphi` | R2 sample window and J<sub>φ</sub> cut | ±0.1 dex around −1; 0–1000 | cache only |
| `f_min` | error-scale sensitivity value | 0.6–1.0 | cache only |
| `grid_step` | latent grid step (Gyr) | 0.02–0.1 | cache only |
| `parts` | which pipeline runs: `["orig"]` (sections 2.0–2.4; `r1/r2/r34/r56/r7/summary.json`) and/or `["sel"]` (section 2.5 R-SEL; `r1_sel/r34_sel/sel.json`), or `["selfit"]` alone (section 2.6 R1-SEL-FIT; `r1_selfit.json`, records `provenance_selfit.json`, `run_info_selfit.json`; reads `r1_sel.json`), or `["err"]` alone (section 2.7 R1-ERR; `r1_err.json`, records `provenance_err.json`, `run_info_err.json`; reads `r1_sel.json` and `r1_selfit.json`), or `["errcal"]` alone (section 2.8 R1-ERRCAL; `r1_errcal.json`, records `provenance_errcal.json`, `run_info_errcal.json`; reads `r1_sel.json`, `r1_selfit.json` and `r1_err.json`), or `["errmm"]` alone (section 2.9 R1-ERRMM; `r1_errmm.json`, records `provenance_errmm.json`, `run_info_errmm.json`; reads `r1_sel.json`, `r1_selfit.json`, `r1_err.json` and `r1_errcal.json`), or `["floor"]` alone (section 2.10 R1-FLOOR; `r1_floor.json`, records `provenance_floor.json`, `run_info_floor.json`; reads `r1_selfit.json`, `r1_err.json`, `r1_errcal.json` and `r1_errmm.json`), or `["floor2"]` alone (section 2.11 R1-FLOOR2; `r1_floor2.json`, records `provenance_floor2.json`, `run_info_floor2.json`; reads the same and `r1_floor.json`); the committed value is `["err"]` (T-054) | either or both of orig/sel; selfit alone; err alone; errcal alone; errmm alone; floor alone; floor2 alone | cache only |
| `selfit_seed_tag`, `selfit_nstart`, `selfit_stop_h` | R1-SEL-FIT: stream tag of the data-independent starts, starts per K, stop limit (h) | 45 and 8 are pre-registered; 12 h | cache only |
| `err_f`, `err_bins`, `err_n_mock` | R1-ERR (section 2.7): error-scale ladder, R1 bins run, mocks per set | pre-registered [1.2, 1.5, 2.0, 2.81], [0, 1, 2], 50 (2 for a quick run; the label needs 50) | cache only |
| `err_reach_frac`, `err_min_bins` | R1-ERR: fraction of mocks reaching the data d that makes a bin explainable; bins needed for "sensitive" | 0.05 and 2 are pre-registered | cache only |
| `err_seed_tag`, `err_seed_tag_indep`, `err_stop_h` | R1-ERR: stream tags of the catalogue and fit (o), and of fit (i); stop limit (h) | 54 and 154 are pre-registered; 16 h | cache only |
| `errcal_f`, `errcal_bins`, `errcal_n_mock` | R1-ERRCAL (section 2.8): error scales (fitted with f), R1 bins run, mocks per set | pre-registered [2.0, 2.81], [0, 1, 2], 50 (2 for a quick run; the label needs 50) | cache only |
| `errcal_seed_tag`, `errcal_seed_tag_indep`, `errcal_stop_h` | R1-ERRCAL: stream tags of the catalogue and fit (o), and of fit (i); stop limit (h) | 59 and 159 are pre-registered; 16 h | cache only |
| `errmm_pairs`, `errmm_bins`, `errmm_n_mock` | R1-ERRMM (section 2.9): (g, F) pairs (drawn with g, fitted with F), R1 bins run, mocks per set | pre-registered [[1.0, 2.81], [1.5, 2.81]], [0, 1, 2], 50 (2 for a quick run; the label needs 50) | cache only |
| `errmm_n_boot`, `errmm_boot_f`, `errmm_boot_max_fail` | R1-ERRMM: bootstrap replicates per bin, fit scale, failed replicates allowed per variant | pre-registered 100, 2.81, 5 (3 for a quick run; the reading needs 100) | cache only |
| `errmm_seed_tag`, `errmm_seed_tag_indep`, `errmm_boot_tag`, `errmm_boot_tag_indep`, `errmm_stop_h` | R1-ERRMM: stream tags of the part-A catalogue and fit (o), of fit (i), of the resample and bootstrap fit (o), of bootstrap fit (i); stop limit (h) | 64, 164, 65, 165 are pre-registered; 16 h | cache only |
| `floor_sigma`, `floor_bins`, `floor_f` | R1-FLOOR (section 2.10): raised width floors σ (Gyr) of the refits, metal-poor bins, fit scale F | pre-registered [0.2, 0.3], [0, 1, 2], 2.81 (an exploration may try one or two other floors, e.g. `--set parts=["floor"] --set floor_sigma=[0.15]`, about 10–20 min; it gives labels but they are not R1-FLOOR's; readings are defined for at most two floors and more raise an error); check (a) needs the thread variables OMP/MKL/OPENBLAS_NUM_THREADS unset, as recorded in `r1_errcal.json`, so a run with e.g. `OMP_NUM_THREADS=1` fails check (a) on "threads" | cache only |
| `floor2_f`, `floor2_g`, `floor2_bins_a`, `floor2_bins_b`, `floor2_n_mock_a`, `floor2_n_mock_b`, `floor2_n_mock_reduced`, `floor2_budget_h`, `floor2_floor_wide`, `floor2_match_max`, `floor2_seed_tags`, `floor2_alpha`, `floor2_max_fail`, `floor2_stop_h` | R1-FLOOR2 (section 2.11): fit scale F; draw scales g of part A; bins of parts A and B; mocks per set (part A and the control; part B) and the reduced count; the budget that triggers the reduction (h); the wide floor (Gyr); the match cutoff X; stream tags (A catalogue and fit (o), A fit (i), B catalogue and fit (o), B fit (i), data fit (o), data fit (i)); α of p; failed mocks allowed per set; stop limit (h) | pre-registered 2.81, [1.0, 1.5], [0, 1, 2], [1, 2], 50, 50, 30, 10, 0.3, 10, [67, 167, 68, 168, 69, 169], 0.05, 5, 16 (power uses `power_needed`); labels only with 50 or 30 mocks per set; an exploration with fewer mocks (e.g. `--set parts=["floor2"] --set floor2_n_mock_a=2 --set floor2_n_mock_b=2`) runs every stage but gives no label; check (a) needs the study catalogue and the committed `r1_errcal.json` and `r1_floor.json` | cache only |
| `sel_n_mock` | R-SEL mocks per set (verdicts need 50) | 2–50 | cache only |
| `sel_power_floor`, `sel_power_floor_sens` | R1-SEL power-model floor and its sensitivity value | 0.10–0.30 | cache only |
| `sel_pass_width`, `sel_n_min` | pass-bin width (Gyr) and minimum parent count per pass bin (SEL-0) | 0.5–2; 100–500 | cache only |

- Exploration checkpoints: since 2026-11-22 (T-058) R-SEL and R1-SEL-FIT explorations, like R1-ERR's
  since T-054, keep their mock checkpoints under a sibling root (`s010_sel_mocks_explore`,
  `s010_selfit_mocks_explore`, `s010_err_mocks_explore`, each under `<date>-<tag>`; R1-ERRCAL's under
  `s010_errcal_mocks_explore`, T-059; R1-ERRMM's under `s010_errmm_mocks_explore`, T-064), never in the formal folders, so pruning exploration checkpoints cannot touch the formal ones.
- Rerun with an override: `python -m astrolab explore 010-m05-thick-disc-subgiant-ages --tag <topic> --set KEY=VALUE`
  (outputs in `explore/<date>-<topic>/`, not committed). The original pipeline needs
  `--set 'parts=["orig"]'`; without mocks
  (`--set n_mock=2 --set n_mock_reduced=2 --set n_boot=2 --set n_boot_r6=5`) it takes about 30 min,
  and the full calibration about 5 h. The R-SEL pipeline (the default) takes about 0.75 h of data fits
  plus mocks (`--set sel_n_mock=2` for a quick run; at 50 per set the mocks took 6 h of compute and
  the interrupted run 10 h in all). Its mocks are
  checkpointed in the cache under a key of the code and PARAMS, so an override starts a new folder
  (an exploration's folders sit under a separate root, see the item above);
  it needs about 6 GB of memory at peak (section 5.1). Since 2026-11-20 (T-046, after the R-SEL
  run; the code change gives a new checkpoint key) a refused file replace is retried for about 25 s
  before the run stops, and on a resume the projection counts mocks already checkpointed as
  finished, with their recorded times, instead of as remaining work (`selaux.run_mock_sets`; in the
  log of projections `mocks_left` now counts only mocks without a checkpoint, and
  `mocks_checkpointed_not_replayed` is new).
- Analyses `run.py` does not cover: a script `explore/<name>.py` with `def main(ctx)`, run with
  `python -m astrolab explore 010-m05-thick-disc-subgiant-ages --tag <topic> --script explore/<name>.py`.
  Existing: `explore/t045_r1sel_power_refit.py` (T-045: refit of bin [−0.7, −0.5)'s R1-SEL power mocks
  with data-independent starts, about 20 min).
  A script can `import run` and reuse `run.load`, `run.flags`, `run.onedim`, `run.grouped`,
  `run.fit_mixtures`, `run.fit_seq` and `m0`/`mocks` (see the execution log of `design/019-plan_*` for examples of
  convergence and recovery checks).
- Results files and keys: `summary.json` (all verdicts, key numbers, mock budget, `params`);
  `r1.json` (`bins.<sample>[i]`: d, d_star, power, edge, resolvable, almost_disjoint; `verdict`;
  `latent_density`, `grid_mid`); `r2.json` (`primary`, `sensitivity`, `checks`, `envelope`, `verdict`);
  `r34.json` (`sampleA`, `sampleA_sensitivity`, `fig2e`, `sampleB`, `recovery`, `sampleB_mock_bias`,
  `error_scale`, `primary`, `verdict`); `r56.json` (age–[Fe/H] histograms, cross-fractions, R6
  percentiles); `r7.json` (`rows`: median, 95% width, largest fraction within 1.5 Gyr).
  R-SEL: `r1_sel.json` (`variants.<S15E|S15N|Full>.bins[i]` and `.verdict`; `floor_sensitivity`;
  `label`; `data_fits` with the power models); `r34_sel.json` (`terms.<E|N>`: `sampleA`, `recovery`,
  `R3`, `R4`, `robustness_fits`, `error_scale`; `intrinsic.<E|N>`; `sampleA_extra_E`; `fig2e_E`;
  `shared_full_fits`; `labels`); `sel.json` (`pass_tables`, `data_pass_frac`, `r2_deconvolved`,
  `sel7`, `diagnostic`, `mock_pass_rates`, `mocks` with the runtime projections, `labels`,
  `memory_peak_mb`). R1-SEL-FIT: `r1_selfit.json` (`status`, `label`, `label_floor_sensitivity`,
  `variants`, `floor_sensitivity` as in `r1_sel.json`; `recorded_r1_sel`; `per_set` (valley counts,
  K chosen, NLL rising with K over K = 1–4 under (o) and under the new fits, how often (i) was used per K,
  changes in valley and pass, time per mock); `data_fit_mismatches`,
  `mock_reproduction`; `mocks` with the projections). The R1-SEL-FIT run (the committed default) takes
  about 5 h of mocks plus about 25 min of data fits, on an otherwise idle machine. The formal run took
  5.29 h of mock fit time, 3.53 s per mock, and 5.30 h of elapsed time with one stop and a resume
  (section 5.2). Its 12 h stop rule fired after the first set, whose mocks are the slowest (10.9 s each),
  so a rerun needs either a higher `selfit_stop_h` or a resume with consent.
  R1-ERR: `r1_err.json` (`status`; `label` (S15 term E: `label`, `case`, `X`, `Y`, `Z`, `Z_bins`,
  `F_end`, `W3`, `all_bins_explainable_from`) and `label_median_rule`; `checks` (`data_fit_mismatches`,
  `generator_f1`); `ladder`, `bins`, `data_d`, `cut_f`, `feasible`; `f1_row` (n_reach at f = 1 from
  `r1_selfit.json`); `variants.<S15E|S15N|Full>` with `label`, `label_median_rule` and `per_f.<f>`
  (`status`, `E`, `explainable_bins`, per-bin `n_reach`, `n_novalley`, `power_at_d_cap`,
  `r1_verdict_at_f`); `per_set` (per-mock `d` and `valley`, `n_reach` with `n_reach_cp95`, `n_novalley`,
  `n_d_ge_data_incl_novalley`, d percentiles over all mocks and over mocks with a valley, power at 0.25,
  K chosen, use of (i), NLL rising with K, pass rate, observed-age percentiles against the data's, stars
  dropped by the redraw limit, generator failures, time per mock); `companion_refits.<variant>.<f>`;
  `mocks` with the projections). The R1-ERR run (the committed default) is estimated at 4–5 h on an
  otherwise idle machine (section 2.7); its checkpoints are in the cache folder `s010_err_mocks`.
  `--set err_n_mock=2` gives no label and still takes about 1.3 h: the 9 data fits, check (b) and the 36
  companion data refits run in full, and only the mock sets shrink.
- R1-ERRCAL (section 2.8): the formal run is `"parts": ["errcal"]` (run alone; the committed default stays
  `["err"]`), with the default thread settings (recorded in `threads`), on an otherwise idle machine: about
  30 min of data fits at f plus 5,400 mocks, about 6–8 h in all. Checkpoints go to the cache folder
  `s010_errcal_mocks` (explorations: `s010_errcal_mocks_explore/<date>-<tag>`). It writes `r1_errcal.json`
  (`status`; `label` (S15 term E) and `labels.<variant>`; `checks.data_fit_mismatches`; `data_fits.<f>.<variant>`
  with the null parameters at f; `power_models`; `variants.<variant>` with `verdicts` and `per_f.<f>` (`status`,
  `verdict`, `median_edge`, per-bin `d_star`, `q`, `power`, `fpr`, `resolvable`, `almost_disjoint`, and the
  metal-rich bins from `r1_selfit.json`); `per_set`; `mocks` with the projections) and the records
  `provenance_errcal.json`, `run_info_errcal.json`. `--set errcal_n_mock=2` gives no label and takes about
  1 h (the 18 data fits run in full).
- R1-ERRMM (section 2.9): the formal run is `"parts": ["errmm"]` (run alone; the committed default stays
  `["err"]`), with the default thread settings, on an otherwise idle machine: about 15 min of fits at
  f = 1.5, 3,600 mocks and 909 bootstrap fits, about 6.5–8.5 h in all. Checkpoints go to the cache folder
  `s010_errmm_mocks` (explorations: `s010_errmm_mocks_explore/<date>-<tag>`); the part-B checkpoints are
  k = 72 + 3 × bin index + variant index, j = replicate (100 = unresampled). It writes `r1_errmm.json`
  (`status`; `label` and `labels.<variant>`; `checks.input_and_fit_mismatches`; `null_params.<g>`; `fits_at_g`;
  `variants.<variant>.per_pair.<g>` with `verdict`, `reading`, `errcal_verdict`, the named bins and per-bin
  `d_star_mm`, `q`, `power`, `resolvable`, `almost_disjoint`; `per_set` with the valley fractions, q<sub>s</sub> and
  bound fractions; `bootstrap.<variant>` with `frac_equal`, `reading`, `replicate_verdicts`, the unresampled
  verdict and per-bin d percentiles; `mocks`; `memory_peak_mb`) and the records `provenance_errmm.json`,
  `run_info_errmm.json`. `--set errmm_n_mock=2 --set errmm_n_boot=3` gives no label or reading.
- Example questions: "Does the R1 valley survive a stricter error cut?" → `--set cut=0.10`.
  "Is the 13 Gyr mean sensitive to the J<sub>φ</sub> cut?" → `--set r2_jphi=300` (R2 also reports 300 and 700).
  "What if the selection term conditioned on relative error instead of e?" → an `explore/` script
  (a post hoc question, see section 7).
- Findings that change what we know go into `log.md` (and the wiki article) on a branch.
