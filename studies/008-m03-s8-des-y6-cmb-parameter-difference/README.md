# M3 S8 tension: DES Y6 3x2pt vs CMB parameter difference and multi-probe summary

> 中文：[README.zh.md](README.zh.md) · Web page online: [https://sudoghut.github.io/astrolab/studies/008-m03-s8-des-y6-cmb-parameter-difference/web/](https://sudoghut.github.io/astrolab/studies/008-m03-s8-des-y6-cmb-parameter-difference/web/)

> Write sections 1–4 BEFORE writing run.py (pre-registration). Edit them later only
> with a dated note explaining the change.

## 1. Question

Paper: DES Collaboration 2026, DES Y6 3x2pt cosmology, arXiv:2601.14559 v2 ("D26"). Wiki article
(source of this pre-registration, part 3):
[Study-008-des-y6-s8-cmb](https://github.com/sudoghut/astrolab/wiki/Study-008-des-y6-s8-cmb).
Plan: `design/017-plan_*`.

D26 compares its ΛCDM 3x2pt posterior with a primary-CMB posterior (Planck 2018 + ACT-DR6 +
SPT-3G DR1, TT/TE/EE, no CMB lensing) using the parameter-difference probability (Sec. IV.6,
eqs. 17–19). It reports 2.6σ in S8, 2.2σ in the S8–Ωm plane and 1.8σ in the full parameter space,
and concludes that there is "no substantial evidence for a discrepancy" (Sec. VIII). S8 ≡ σ8 (Ωm/0.3)^0.5.

1. **R1.** Do the public DES Y6 chains reproduce the published S8 means of the CMB (0.836
   +0.012/−0.013), DES 3x2pt (0.789 +0.012/−0.012) and DES cosmic shear ξ± (0.783 +0.019/−0.015)?
2. **R2.** Do the same chains reproduce the 2.6σ (S8) and 2.2σ (S8–Ωm) DES–CMB parameter
   differences?
3. **R3 (descriptive).** What is the parameter difference between DES cosmic shear and the CMB?
4. **R4 (exploration).** How sensitive are the R2 numbers to projection effects, to the algorithm
   (iso-density, equal-tail, Gaussian), and to the threshold of 3σ; what does a Gaussian
   approximation give in the full parameter space?
5. **R5 (descriptive).** Where do the published S8 summaries of other probes, and of the
   previous generation, sit relative to the same CMB chain?
6. **R6 (added 2026-11-16, section 2.6).** Does a normalizing-flow estimate over the six sampled
   ΛCDM parameters reproduce D26's full-space 1.8σ?

## 2. Hypotheses and decision criteria

Only R1 and R2 (and, added later, R6) carry verdicts. All rules below are fixed before any chain is downloaded. (Exception, dated: R6 in section 2.6 was added on 2026-11-16, after the download
and after R1–R5 were known, and is disclosed there.)

### 2.0 Step A: reading the chains (no statistics)

The chain formats are not documented beyond D26's `read_chains_y6.py`, which reads only the
Nautilus 3x2pt chain (Ωm in column 0, σ8 in column −7, log-weight in column −3) and a flow chain
(Ωm in column 0, σ8 in column 1, unit weights); it does not cover the CMB chain. The run therefore
has two steps. **Step A** downloads the chains and records, for each, only its format: the comment
lines (with any `#sampler=` and `##` prior-range lines), the number of columns, the header line, the
column map found by the rules below, and the row counts. It computes no statistic of any parameter.
If the rules below cannot map a chain, a dated amendment to the column mapping only (nothing else)
may be written after step A and before step B; this is the only allowed post-download change. Such
an amendment may use column names and metadata, external documentation, the column count and the
values of the first ten rows (to recognise, for example, a weight or a log-likelihood column), but
no mean, quantile or other summary of the parameters to be tested. The R1 mean test is then the
check of the mapping; a failed R1 does not allow a second remapping.
**Step B** computes everything else.

**Column rules.**
- The header is the first line that starts with a single `#` (not `##`) whose number of
  whitespace-separated fields (after the `#`) equals the number of fields in each data row.
- Names are matched case-insensitively on the part after the last `--`. Ωm: `omega_m` or `omegam`;
  σ8: `sigma_8` or `sigma8`; a stored S8: `s_8` or `s8`. Exactly one column must match each; zero
  or several matches make the chain "not mapped".
- Weights, in order of priority: `weight` (in Cobaya this is the multiplicity), then `log_weight`
  (exponentiated after subtracting its maximum); never `old_weight`. No weight column: unit weights.
- A header that lacks a needed name makes the chain "not mapped"; there is no positional fallback
  for a chain with a header. Without any header line, the three Nautilus chains (`32pt_…`,
  `12pt_…`, `shear_nla_…`) use the layout of `read_chains_y6.py`; any other chain is "not mapped".
  `read_chains_y6.py` documents this layout only for the 32pt chain; for the two ξ± chains (other
  nuisance parameters) the R1 mean test is the safeguard against a wrong column.
- Burn-in: if the `#sampler=` line names a nested sampler (nautilus, multinest, polychord) or an
  importance or flow sampler, no burn-in; if it names an MCMC sampler (metropolis, emcee, mcmc), the
  first 30% of rows are dropped; if there is no sampler line, no burn-in and this is recorded.
- Rows with a non-finite value in a used column, or zero weight, are dropped; the counts of rows with
  a non-finite value in any column and in the used columns are both reported.
- A stored S8 must agree with σ8 (Ωm/0.3)^0.5 to 1e-4 in every row, else the chain is flagged and
  the derived value is used. The effective sample size (Σw)²/Σw² is reported; below 2,000 it is
  flagged.
- A "not mapped" chain that is not fixed by the step-A amendment makes every item using it "not
  evaluable".

**Step-A amendment (2026-11-15, after step A and before step B; column mapping only).** *Procedural note (referee,
2026-11-15): section 2.0 allows an amendment only when a chain cannot be mapped; all three chains
were mapped, so this amendment, which names columns for sections 2.2 and 2.4, is outside that
scope. It was made from column names only, before any statistic, and touches no verdict; without
change (2) the R4 full-space Gaussian would have been about 1.26σ instead of 0.89σ (computed
without the correlation cut; section 6).* Step A
found all three chains to be CosmoSIS Nautilus output with headers; Ωm, σ8, the stored S8 and the
log-weight were mapped by the rules above without change. Two naming facts seen only in the headers
complete the mapping: (1) the amplitude parameter is named `cosmological_parameters--a_s_1e9`
(A<sub>s</sub> × 10⁹), which is added to the amplitude names of section 2.2; (2) CosmoSIS writes derived
parameters with an upper-case section name (for example `COSMOLOGICAL_PARAMETERS--SIGMA_12`), so
such columns count as derived in section 2.4. No statistic of any chain was computed before this
amendment.

### 2.1 R1 (verdict per chain)

Weighted mean of S8, and the 68% interval around it: the shortest interval containing the mean and
68% of the weight, found on a weighted kernel density estimate (KDE) of S8 (verdict definition);
the interval with 34% of the weight on each side of the mean is reported alongside, without verdict.
- "Reproduced" for a chain if |mean − published| ≤ 0.002 (the published means are rounded to
  0.001) **and** each interval end is within 0.003 of the published one. Published: CMB 0.836
  (+0.012/−0.013), DES 3x2pt 0.789 (+0.012/−0.012), DES ξ± 0.783 (+0.019/−0.015).
- Gates use the means only (the mean identifies the chain; the interval ends test the interval
  definition): R2 is evaluated as a reproduction only if the CMB and 3x2pt means pass; R3 uses the
  `12pt_…` chain if its mean passes, otherwise `shear_nla_…` if its mean passes (the NLA chain is
  downloaded only then), otherwise R3 is not computed.
- The weighted mean of Ωm in the 3x2pt chain is reported against 0.333, without verdict.

### 2.2 R2 (verdict for 1-D and 2-D separately)

The parameter-difference n<sub>σ</sub> from the original chains (no truncation, no re-weighting), with the
estimator of section 4. Let s be the standard deviation of n<sub>σ</sub> over the five seeds.
- "Reproduced" if |n<sub>σ</sub> − published| ≤ 0.15 + 2s (published: 2.6 in S8, 2.2 in S8–Ωm; the 0.15
  allowance covers D26's unquoted normalizing-flow noise and the rounding to 0.1). Otherwise "not
  reproduced".
- "Not evaluable" if the R1 gate fails, or if s > 0.03. No rerun with other settings.
- **Prior support.** The test uses prior ranges, not where the samples fell. For each sampled
  cosmological parameter that both chains share (Ωm and the amplitude parameter, A<sub>s</sub> or
  ln(10¹⁰A_s), when present under the same name), the prior range is taken from the chain's `##`
  lines (CosmoSIS `values.ini`) if present. If more than 1% of the DES weight lies outside the CMB
  prior range, or vice versa, R2 is "not evaluable" and the result is reported as descriptive. If no
  prior ranges are available in either header, the test is recorded as "not performed" and R2
  stays evaluable. σ8 and S8 are derived and have no prior range. As a sensitivity (no verdict), the
  1-D and 2-D n<sub>σ</sub> are also reported after truncating both chains to the overlap of their sampled
  ranges in Ωm, with the fraction of weight dropped.
- Bandwidth variants (×0.5, ×2) and the 1-D convolution cross-check are reported; a change of more
  than 0.1σ is flagged as bandwidth-dependent and does not change the verdict.
- **Estimator calibration (done 2026-11-15, before any download, on synthetic data only).** For a
  Gaussian P(Δp) with true n<sub>σ</sub> = 2.6 (1-D) and 2.2 (2-D), the estimator of section 4 (N = 4,000,000,
  binned, Scott bandwidth) gave, over five seeds: 1-D mean 2.5999, s = 0.0036 (bandwidth ×0.5:
  s = 0.0045; ×2: s = 0.0032); 2-D mean 2.2023, s = 0.0066 (×0.5: s = 0.0203; ×2: s = 0.0043); all
  biases below 0.008 in absolute value. Before step A, the committed `s8diff.nsigma_binned` must
  reproduce these numbers with the same seeds (each mean within 0.005, each s within a factor of
  1.5 of the value above); the rerun is logged in `log.md`. The earlier unbinned design (scipy `gaussian_kde` on a
  20,000-point fit subset, N = 400,000) gave s = 0.053 in 2-D and was replaced for that reason. The
  calibration script is `explore/estimator_calibration.py`; its test repeats a shorter version.
- Reported alongside, without verdict: the Gaussian estimate (difference of the means over the root
  sum of squared standard deviations), and the same with the weighted-KDE modes in place of the
  means.

### 2.3 R3 (descriptive)

n<sub>σ</sub> between the ξ± chain selected by R1 and the CMB chain, 1-D and 2-D, same estimator. D26
quotes no such number; no verdict.

### 2.4 R4 (exploration, no verdict)

- **Projection effects:** shift every DES 3x2pt S8 sample by +0.17 × 0.012 = +0.00204 (D26 App. B
  Table 9: (truth − mean)/σ = +0.17, i.e. the simulated mean comes out low) and recompute the 1-D
  n<sub>σ</sub>; expected: a smaller difference. A second variant replaces the DES mean by D26's published
  MAP (0.793): shift by +0.004. These are simulation-based or summary-based variants, not corrections.
- **Algorithm:** on the same 1-D S8 comparison, (a) iso-density (eq. 18); (b) equal-tail: p = the
  weighted probability that Δp lies on the far side of 0 from the weighted median of Δp,
  Δ<sub>ET</sub> = 1 − 2p, n<sub>σ</sub> = √2 erf⁻¹(Δ<sub>ET</sub>); (c) the Gaussian estimate.
- **Threshold:** for each R2 number, the largest threshold that the number reaches (it reaches
  every threshold up to its own value), and whether that is below 3.
- **Full space (Gaussian):** over the cosmological parameters that both chains *sample*
  (identified from the `##` prior-range lines or the CosmoSIS `cosmological_parameters--` names that
  are not derived; derived columns such as σ8, S8, h0 when H0 is sampled, and any column whose
  correlation with another selected column exceeds 0.999, are excluded), the χ² = Δμᵀ (C<sub>A</sub> + C<sub>B</sub>)⁻¹ Δμ
  with k degrees of freedom, converted to n<sub>σ</sub> via its probability and eq. 19. Reported twice: with
  all such parameters, and with the data-constrained ones (DES posterior variance below 0.25 of the
  variance of a uniform distribution over the DES prior range from the `##` lines). A parameter with
  a non-uniform (for example Gaussian) prior uses its prior variance in that cut instead, and is
  excluded from the second variant if that variance is not given. If the condition number of
  C<sub>A</sub> + C<sub>B</sub> exceeds 1e8, or the chains share no sampled parameter beyond Ωm, or no prior ranges are
  available for the second variant, the item records that and stops.

### 2.5 R5 (descriptive)

Each published S8 summary against the CMB chain, 1-D, iso-density estimator. A summary is modelled
as a split normal whose *mean* equals the published central value (the location is shifted by
−√(2/π)(σ₊ − σ₋) from the mode), with the published σ₊ and σ₋; N independent draws from it are paired
with N weighted draws from the CMB chain. Probes: KiDS-Legacy (mean 0.813 ± 0.018; the 0.76σ of its
paper is against Planck Legacy, not this CMB), HSC Y3 (Zhang et al. 2025, 0.780 +0.029/−0.030), ACT
DR6 + Planck lensing + BAO (0.831 ± 0.023), eROSITA eRASS1 (0.86 ± 0.01). Previous generation: DES
Y3 3x2pt (0.776 ± 0.017), KiDS-1000 3x2pt (0.766 +0.020/−0.014) and cosmic shear (0.759
+0.024/−0.021), HSC Y3 2023 (shear 0.769 +0.031/−0.034 and 0.776 +0.032/−0.033; 3x2pt 0.775
+0.043/−0.038). No average or joint χ²: the probes are correlated (shared footprints, the ACT
combination includes Planck lensing and BAO, eROSITA's mass calibration uses weak lensing) and S8
with exponent 0.5 is not each probe's best-constrained direction. These n<sub>σ</sub> are a uniform
approximation and are not comparable with the significances in the probes' own papers.

### 2.6 Addendum 2026-11-16: R6-FLOW, the full-space difference with normalizing flows (T-027, plan 024)

Written before any normalizing flow was trained on the chains; only the tensiometer source code and
synthetic data (below) were used. It adds one verdict, R6, and changes nothing above. Revised the
same day after the gate-1 review, still before any flow was trained on the chains.

**What D26 states and what it does not** (arXiv:2601.14559v2, read 2026-11-16): the full-space
number is 1.8σ for 3x2pt against the CMB (Table 6, PTE 0.08), computed with eqs. 17–19 where the
density P̂ of the parameter difference is "given by the normalizing flow model", "executed by the
tensiometer code"; the ΛCDM model has the six free parameters As, Ωm, h, Ωb, ns and Σmν, with As (not
ln As or S8) the sampled amplitude (Sec. IV.1, Table 3). D26 does not state which parameters enter
the full-space difference, the flow settings, the number of flows, or an uncertainty on 1.8σ. The
parameter set below is therefore our reconstruction.

**Known when this was written.** The iso-density Δ is not invariant under a nonlinear change of
coordinates, and the Gaussian full-space numbers of R4 and section 6 already show it: 0.89σ for the
six parameters with As, 1.48σ with S8 in place of As, 1.26–1.36σ for other sets, 0.32σ for (As, Ωm),
2.21σ for (S8, Ωm). The verdict uses As because D26 samples As; the S8 variant is reported beside it.

**Parameters.** The six parameters of the R4 full-space item ("all" variant), as mapped from the
chain headers: `cosmological_parameters--a_s_1e9`, `--h0`, `--mnu`, `--n_s`, `--omega_b`,
`--omega_m`. Same chains, rows, weights and burn-in as R2 (the DES 3x2pt and CMB chains; the R1 gate
applies).

**Prior support.** The R2 rule is applied to all six parameters: for each, the weight of each chain
outside the other chain's prior range (from the `##` lines) is computed; if it exceeds 1% for any
parameter, R6 is reported as descriptive (no verdict). Each direction is checked only where the
other chain's header gives a range; a direction without one is listed as not checked and does not
withhold the verdict (as in R2), and a parameter with no range in either header is listed as not
checkable. "Prior support fails" means that at least one checked fraction exceeds 1%; partial or
wholly unchecked support permits a verdict, as R2's "not performed" does.

**Estimator** (tensiometer 1.1.0 in the separate environment of T-027: TensorFlow 2.21 with the
legacy Keras 2 API, `TF_USE_LEGACY_KERAS=1`, which tensiometer's flows need; under Keras 3 the flow has
no trainable weights). For repetition k (seed k):
1. Seed numpy and TensorFlow with `tf.keras.utils.set_random_seed(k)` and
   `tf.config.experimental.enable_op_determinism()`.
2. Draw N = 100,000 indices from each chain independently, with probability proportional to the
   weights, with replacement (numpy `default_rng(k)`); Δθ = θ<sub>DES</sub> − θ<sub>CMB</sub> are equally weighted samples
   of P(Δθ), as in R2. tensiometer's `parameter_diff_chain` is not used: it pairs rows in a fixed
   cyclic order without random numbers.
3. A getdist `MCSamples(samples=Δθ, names=<the six names>, ignore_rows=0)` (default sampler, unit
   weights, no ranges given).
4. `flow_from_chain(chain, feedback=0, plot_every=0)`, all other settings tensiometer's defaults
   (*dated clarification 2026-11-18, from the referee, after the run: in tensiometer 1.1.0 the ten
   "trainings" are warm restarts: populations 2–10 continue from the previous population's weights,
   only the optimiser restarts; the settings are unchanged*):
   an affine masked autoregressive flow, `pop_size=10` trainings of `epochs=100` each with its
   default early-stopping schedule, the best kept by validation loss (`validation_split=0.1`); the
   default settings are written into the results.
5. `estimate_shift(flow, tol=0.02, max_iter=1000, step=100000)` returns Δ and its Clopper–Pearson
   68% interval (low, up); n<sub>σ</sub> = √2 erf⁻¹(Δ) (eq. 19). The estimate has converged if
   σ(up) − σ(low) ≤ 0.02, computed from the returned interval.
Five repetitions, seeds 0–4. n̄ = mean of the five n<sub>σ</sub>, s = their sample standard deviation (ddof = 1).

**Known-answer gate (synthetic, run before the chains).** The calibration step of `flowshift.py`
(the study's TF-side module, run by `run.py` before any flow on the chains) uses a 6-D synthetic
difference distribution with the structures expected here, with an analytic density:
- a curved pair, like the As–Ωm ridge: x₁ ~ N(2.0, 1), x₂ = z + 0.3 (x₁ − 2.0)² with z ~ N(1.0, 1)
  (unit Jacobian, so p(x₁, x₂) = N(x₁; 2.0, 1) N(x₂ − 0.3 (x₁ − 2.0)²; 1.0, 1)); the curvature 0.3 is
  set qualitatively, not from the chains; N(m, 1) denotes a normal with mean m and standard deviation 1;
- three flat-topped box directions with 0 inside the plateau (a uniform variable on [−0.6, 1.4] minus an
  independent normal variable of width 0.05), like h, ns and Ωb;
- one box direction with 0 about one edge width inside its lower edge (a uniform variable on [−0.1, 1.9]
  minus an independent normal variable of width 0.1), like Σmν against the CMB's lower bound at 0.06 eV.
Its reference n<sub>σ</sub> is computed by Monte Carlo from the analytic density with 2,000,000 draws
(`default_rng(999)`; sampling error about 0.001σ, negligible against the tolerances): 2,000,000
points z<sub>i</sub> are drawn from the synthetic distribution itself, the analytic log-density log p is
evaluated exactly at each z<sub>i</sub> and at 0 (no density estimate), Δ<sub>ref</sub> = the fraction of z<sub>i</sub> with
log p(z<sub>i</sub>) > log p(0), and n<sub>σ</sub> = √2 erf⁻¹(Δ<sub>ref</sub>); it was not computed before this was written. "Exact value" below means this reference. The estimator above (steps 1, 3–5; the synthetic samples are
drawn fresh for each seed with `default_rng(1000 + k)`, N = 100,000) is run for seeds 10, 11, 12,
none of which was used during the design. The gate passes if the mean flow n<sub>σ</sub> is within 0.10 of the
exact value and each of the three within 0.20; a gate repetition that fails, has not converged or is a
lower bound fails the gate (dated clarification 2026-11-16, from the stage-2 code review, before any
run). A repetition whose interval end is undefined (for example the flow density at 0 undefined) has
not converged. If it fails, R6 is "not evaluable" and no flow is
trained on the chains. The gate tests the flow's accuracy on these structures, not the 1.8 level: its
exact n<sub>σ</sub> need not be near 1.8. Seen during the design (all with seed 0, on simpler synthetic cases, before
any flow on the chains): a single 100-epoch flow gave 0.03σ against an exact 0.003σ (a cusped,
nearly zero-shift case), 0.93σ against 0.61σ (cusped boxes with a Gaussian pair), the same with 300
epochs on 200,000 points, 1.38σ against 1.64σ (flat-topped boxes, one flow), and the default ten
trainings 1.618σ against 1.640σ on that last case; this is why the defaults are used and why the
gate exists.

**Verdict (R6).** The conditions are applied in this order; the first that applies decides:
(1) the R1 gate fails → "not evaluable"; (2) the known-answer gate fails → "not evaluable";
(3) a repetition fails, gives a non-finite n<sub>σ</sub> or has not converged → "not evaluable"; (4) prior
support fails → "descriptive"; (5) the lower-bound rule below; (6) s > 0.07 → "not evaluable";
(7) the band rule.
- "Reproduced" if |n̄ − 1.8| ≤ 0.15 + 2s (the 0.15 allowance as in R2: D26's unquoted flow noise and
  the rounding to 0.1); otherwise "not reproduced".
- "Not evaluable" if the known-answer gate fails, if s > 0.07, if any repetition fails or returns a
  non-finite n<sub>σ</sub>, if any estimate has not converged, or if the R1 gate fails. No rerun with other
  settings.
- If an estimate returns Δ = 1 (no flow sample below the density at 0), n<sub>σ</sub> is recorded as a lower
  bound from the interval's lower end and counts as converged. If any repetition is a lower bound,
  n̄ and s are not used: R6 is "not reproduced" if the smallest lower bound exceeds
  1.8 + 0.15 + 0.10 = 2.05, otherwise "not evaluable".
- s ≤ 0.07 allows for the resampling noise of five repetitions; if the true spread were 0.05, s would
  exceed 0.07 by chance with probability about 0.10 (χ² with 4 degrees of freedom), an accepted risk
  of "not evaluable".

**Reported, not decisive** (same estimator, seeds 0–2, so that the run stays within a few hours):
the six-parameter flow with S8 in place of As; the two data-constrained parameters of R4 (As, Ωm), next to the binned-KDE n<sub>σ</sub> of the same pair
computed in the same run with the R2 estimator (the only on-chain check of the curved directions);
the 1-D S8 (not run, see the amendment of 2026-11-18) and 2-D (S8, Ωm) flows next to this study's binned-KDE values (`r2.json` `1d.n_sigma`
2.6735 and `2d.n_sigma` 2.1777); each repetition's Δ, interval and training time; the R4 Gaussian
values beside the flow values. Like R2, R6 uses the chains as they are: no prior flow, no truncation.

**Data and environment.** No new download: the two chains are read from the cache through `ctx.http`
(the existing run, with the ξ± chain, is charged 163.0 MiB of the 200 MiB budget). The six columns,
S8 and the weights are passed to the TF environment as one temporary file in the cache staging area
(about 9 MB), written and deleted inside `try/finally`, never a cache entry; the interpreter is
resolved from `%LOCALAPPDATA%` at run time and only its availability and package versions are
saved. Expected run time about 3–4 hours (each training about 10 minutes).

**Amendment 2026-11-18 (after a stalled run, before any secondary result was seen): the 1-D flow is
not run.** The formal run of 2026-11-17 finished the known-answer gate (seeds 10–12), the main case
(seeds 0–4), the S8-for-As case and the constrained case (seeds 0–2 each; about 4–13 minutes per
repetition), then ran for 20 hours on the first 1-D repetition (S8 alone) without finishing and was
stopped. Diagnosis on synthetic data only: with tensiometer's default settings a 2-D flow trains in
seconds, but a 1-D flow never starts training, because tensiometer 1.1.0's
`trainable_bijectors.min_var_permutations` draws random permutations until it finds one different
from the identity, and in one dimension the identity is the only permutation, so the loop never
ends. The 1-D flow is therefore not run and is reported as "not run (tensiometer 1.1.0 does not
support a 1-D flow with its default settings)"; the binned-KDE 1-D value (`r2.json` `1d.n_sigma`)
stays the reference. Nothing else changes (all other cases keep `max_iter = 1000`). Nothing of the
stopped run was opened: no job result file and no log line with a Δ or n<sub>σ</sub> was read; its job folder
was deleted. The whole R6 is rerun from scratch (the job cache is keyed by the configuration);
with fixed seeds the gate and main results are expected to be identical. (A first version of this
amendment, the same day, wrongly blamed the iteration cap of the constrained case and capped the
reported cases at 100 iterations; that was withdrawn before any run.)

### 2.7 Addendum 2026-11-18: R6-NOMNU, the full-space difference without Σmν (T-040)

Written after R6 and its referee review, before any flow without Σmν or with `pop_size = 1` was
trained on the chains. It changes nothing above; R6's recorded verdict, "not evaluable", stays as
recorded, and R6 itself is not retrained: with the new key `"r6_retrain": False`, run.py loads the
recorded `results/r6.json`, checks that it is complete (`flows.complete` true, `flows.gate.passed`
true, five repetitions in `flows.main` for seeds 0–4, each finite, `flows.main.n_bar` = 1.69853 and
`flows.main.s` = 0.0977, both to 4 decimals), does not call R6's training and does not rewrite `r6.json`,
and passes n̄₆ and the per-seed n₆,k to R6-NOMNU; if the file is missing or does not pass these checks,
R6-NOMNU is "not evaluable". This reuse path, the `pop_size` argument and a gate whose dimension follows
its box count (the current `flowshift` gate helpers assume six dimensions) are code to be written at the
code stage; none exists yet.

*Why.* R6 gave 1.61–1.86σ for the six-parameter difference; the referee found, post hoc, that Σmν alone
gives 1.74σ (section 6). Removing Σmν tests whether the full-space number is carried by that prior-edge
direction. Separately, tensiometer's ten "populations" turned out to be warm restarts of one
initialisation (section 2.6 step 4), so whether they help is open. In tensiometer 1.1.0
(`synthetic_probability.py`), `flow_from_chain(chain, **kwargs)` passes its keyword arguments to both
the callback and `global_train`, whose loop `while ind <= pop_size` skips already-built layers, recompiles
a fresh Adam optimiser, trains up to 100 epochs per round with the default early-stopping scheduler and
keeps the weights with the lowest final validation loss: `pop_size = 1` is one initialisation trained
once, without warm restarts or selection.

*Seen before this addendum.*
- R6 main case, seeds 0–4 (A<sub>s</sub>, h, Σmν, n<sub>s</sub>, Ωb, Ωm): 1.857, 1.643, 1.719, 1.605, 1.669; n̄₆ = 1.699,
  s = 0.098; R6 gate s = 0.135 over seeds 10–12, exact value 2.371; S8-for-A_s case 1.714; (A<sub>s</sub>, Ωm)
  flow 0.401 (binned KDE 0.381); (S8, Ωm) flow 2.143; Gaussian full space 0.89σ (six parameters) and
  0.32σ for (A<sub>s</sub>, Ωm).
- 1-D binned-KDE differences (`explore/referee_r6_marginals.py`, one seed): Σmν 1.737σ, the other five
  0.21–0.89σ each; pairs (Σmν, A<sub>s</sub>) 1.27σ, (Σmν, Ωm) 0.99σ. Σmν means: CMB 0.122 ± 0.056 (against the
  0.06 eV edge), DES 0.384 ± 0.147. Prior support passed for all six parameters. Each R6 training took
  about 12.5 min (6-D) or 5 min (2-D).
- *Predictability, both ways.* The marginals and the (A<sub>s</sub>, Ωm) flow point to a low 5-D value ("mainly
  Σmν"). A Gaussian χ² bookkeeping on recorded numbers only (done while drafting this addendum) points
  higher. Mapping: n<sub>σ</sub> ↔ χ² by equal tail probability, two-sided Gaussian n<sub>σ</sub> against χ² with k degrees
  of freedom (k = 6 for six parameters, 5 for five, 1 for one). Then 1.699σ in 6-D corresponds to an
  effective χ² ≈ 11.0; Σmν's own 1.737² ≈ 3.0 is 27.5% of it; if
  Σmν carried exactly that share, the 5-D value would be about 1.41σ, and about 1.94σ if it carried
  nothing. The bookkeeping assumes independent Gaussian directions, while (Σmν, A<sub>s</sub>) is 1.27σ. The
  band edges below come from it. Also seen: all other entries of `results/r6.json` and section 6 (among
  them the gate repetitions 2.374, 2.273, 2.541; the S8-for-A_s spread 0.041; P(ΔΣmν > 0) = 0.935; the
  referee's own 1.742σ; and the referee's note that the `ranges` prior bijector depends on the seed).

*Question.* Is the DES − CMB difference in (A<sub>s</sub>, h, Ωb, n<sub>s</sub>, Ωm) clearly smaller than in the six
parameters? Separately, does `pop_size = 1` change n̄ or s relative to the default?

*Method.*
- Data and estimator as R6: same chains, rows, weights, burn-in and R1 gate; section 2.6 steps 1–5
  (N = 100,000, `estimate_shift(tol=0.02, max_iter=1000, step=100000)`); the only change is dropping the
  `mnu` column: the 5-D arrays are taken from the 6-D column set (same finite-row mask), then `mnu` is
  dropped. Seeds 0–4; with the same seed the 5-D resampled rows are R6's 6-D rows, so the comparison is
  paired. R6's prior-support result (all six passed) applies to the five kept parameters and is not
  re-applied.
- Flow settings: R6's defaults, only the dimension changes; for the comparison
  `flow_from_chain(..., pop_size=1)` with everything else unchanged. The `pop_size` actually passed is
  recorded (not the signature default).
- Known-answer gate (5-D): R6's synthetic distribution without the edge box `boxes[3]` = [−0.1, 1.9,
  0.1] (the curved pair plus the three flat boxes; since `synthetic()` draws x₁, x₂ and then the boxes in
  order, with the same generators the 5-D gate rows are R6's first five columns); its exact n<sub>σ</sub> by the same Monte Carlo (2,000,000 draws, `default_rng(999)`), not
  computed before this was written; seeds 10–12, R6's tolerances (mean within 0.10, each within 0.20);
  run before the chains with default settings; if it fails, the default 5-D case is "not evaluable" and
  (b) is not run, while (c) and (d) still run (descriptive only). The R6 6-D gate is kept as recorded.
- Runs: (a) 5-D gate, default; (b) 5-D chains, default, seeds 0–4; (c) 5-D and 6-D gates with
  `pop_size = 1`, seeds 10–12; (d) 5-D and 6-D chains with `pop_size = 1`, seeds 0–4. Baseline n̄₆ is
  R6's recorded 1.699 (seeds 0–4).

*Label for R6-NOMNU, fixed now* (a reading of the full-space number, not a verdict on D26; rules in
order, the first that applies decides):
1. R1 gate or 5-D gate fails → "not evaluable".
2. A default 5-D repetition fails, is non-finite or has not converged → "not evaluable".
3. If any repetition is a lower bound, n̄₅ is not used: "not mainly Σmν" if the minimum over all five
   repetitions (finite values and bounds) is ≥ 1.40, otherwise "not evaluable".
4. s₅ > 0.15 → "not evaluable". With s₅ ≤ 0.15 the half-width 2s₅/√5 ≤ 0.134 < 0.20, so I can never
   straddle both edges; the risk of "not evaluable" here is P(s > 0.15) ≈ 0.06 if the true σ = 0.10 and
   ≈ 0.29 if it is 0.135.
5. Otherwise the interval I = n̄₅ ± 2 s₅/√5 (unrounded values, s with ddof = 1; about 88% coverage with
   4 degrees of freedom) decides: I ⊂ (−∞, 1.00] → **"the full-space shift is mainly the Σmν
   direction"** (at least 0.70 below n̄₆; with the mapping above, 1.00σ in 5-D is χ² = 5.89 against 10.97,
   at least 46% of the effective χ² lost); I ⊂ [1.40, ∞) → **"not mainly Σmν: the other directions carry most of the shift"** (1.41σ is the value
   expected if Σmν carried only its own 1-D share); I ⊂ (1.00, 1.40) → "partly the Σmν
   direction"; otherwise (I straddles 1.00 or 1.40) → "between the two adjacent
   labels (not decided)".
6. s₅ ≤ 0.07 (R6's stability threshold) is reported as a flag and does not decide the label. Reason:
   these bands are 0.4σ wide, whereas R6 needed ±0.15 around 1.8, and R6's measured spreads (0.098;
   gate 0.135) show that 0.07 as a decisive rule would make "not evaluable" the likely outcome.

*`pop_size` comparison (descriptive, no label),* per dimension: "spreads differ" only if the variance
ratio (larger over smaller) exceeds F₀.₉₅(4, 4) = 6.39 (s ratio > 2.53; a two-sided 10% test), otherwise "no detectable difference in spread with
five repetitions"; "means differ" if |n̄₁ − n̄₁₀| > 2√(s₁²/5 + s₁₀²/5) (a descriptive heuristic, not a calibrated
test; the paired per-seed differences are also reported). The `pop_size = 1` gate results are
reported but do not gate (d); a failed `pop_size = 1` repetition is reported as failed.

*Reported.* Per seed: Δ, interval, n<sub>σ</sub>, training time and the `pop_size` used; paired differences
n₆,k − n₅,k for both settings; both 5-D gate exact values; the R6 numbers beside the new ones.

*Runtime.* From R6 (10,583 s; chain trainings 746–759 s in 6-D, 308–315 s in 2-D; gate trainings 769–807 s):
5-D default about 650 s × 8 ≈ 1.5 h; `pop_size = 1` not measured (R6's 750 s ÷ 10 rounds is a lower guess;
round 1 may be the longest), guessed ≤ 1 h for 16 trainings; about 2.5 h in venv-tf (`TF_USE_LEGACY_KERAS=1`), scheduled apart from other CPU runs; no data
downloaded (chains from the cache). PARAMS: `"r6_nomnu": True`, `"r6_nomnu_seeds": [0, 1, 2, 3, 4]`,
`"r6_nomnu_s_max": 0.15`, `"r6_nomnu_bands": [1.00, 1.40]`, `"r6_pop1": True`, `"r6_retrain": False`; output
`results/r6_nomnu.json`.

### 2.8 Addendum 2026-11-19: R6-SHUF, what Σmν adds to the full-space difference (T-044)

Written after R6-NOMNU and its referee review, before any flow was trained on a shuffled or
prior-replaced Σmν column. It changes nothing above; the R6 and R6-NOMNU labels stay as recorded, and
neither is retrained. The per-seed values are read from the recorded files:
- n₆,k from `results/r6.json` with section 2.6/2.7's checks (`flows.complete` and `flows.gate.passed`
  true; `flows.main` repetitions for seeds 0–4, each finite, converged and not a lower bound;
  `flows.main.n_bar` = 1.6985 and `flows.main.s` = 0.0977 to 4 decimals);
- n₅,k from `results/r6_nomnu.json`, default case only (`flows.complete` and `flows.gate5.passed`
  true; `flows.nomnu` repetitions for seeds 0–4, each finite, converged and not a lower bound;
  `flows.nomnu.n_bar` = 0.5236 and `flows.nomnu.s` = 0.0402 to 4 decimals; not the `pop_size = 1`
  cases).
If either file is missing or fails these checks, R6-SHUF is "not evaluable".

*Why.* R6-NOMNU found that without Σmν the difference is 0.52σ, against 1.70σ in six parameters. Its
referee (section 6) showed with a k-nearest-neighbour (kNN) density estimate that shuffling DES's Σmν
column, which keeps its marginal and breaks its correlations with the other DES parameters, lowers the
6-D value from 1.270/1.572σ to 0.781/0.795σ (k = 20/100), and that drawing DES's Σmν from its prior
lowers it to 0.690/0.608σ. The kNN estimator is not calibrated: on R6's synthetic gate distributions
(a design check run while drafting this addendum, synthetic data only, seeds 10–12, N = 100,000; the
script is added as `explore/t044_knn_gate_design.py` in the same change) it gives 2.03–2.24σ against the exact 2.371 (6-D)
and 2.02–2.16σ against 2.386 (5-D), 0.13–0.37σ low at k = 20, 50 and 100. This addendum therefore uses
R6's flows, the estimator that passed the gate; kNN is reported beside them as descriptive.

*Seen before this addendum.* Everything in sections 5–6 (R6, R6-NOMNU and both referee tables),
including the kNN numbers above, the Gaussian conditional χ² of Σmν given the other five (4.35 against
its marginal 2.74), DES's Σmν 0.384 ± 0.147 against the uniform prior's 0.330 ± 0.156, and the 1-D
difference with DES's Σmν drawn from the prior (1.05σ). From the kNN numbers, with the kNN 5-D value
(0.556/0.466) in place of n₅, the quantities defined below would be φ ≈ 0.68, ψ ≈ 0.13, ρ ≈ 0.19 at
k = 20 and φ ≈ 0.70, ψ ≈ 0.17, ρ ≈ 0.13 at k = 100; the expected label is therefore "mainly through
DES-side correlations". No flow has been trained on a shuffled or prior-replaced column. The prior
range was read from the cached chains' headers while drafting: both the DES 3x2pt and the CMB chain
give `mnu = 0.06 0.0773062 0.6` in their `[cosmological_parameters]` values section and no Σmν entry
in a priors section, i.e. a uniform prior on [0.06, 0.6] eV (the CosmoSIS default within the values
range).

*Question.* Of what Σmν adds to the 6-D DES − CMB difference over the 5-D one, what fraction disappears
when Σmν's correlations with the other **DES** parameters are broken (the CMB chain's own Σmν
correlations are kept)?

*Method.*
- Data, rows, weights, burn-in, the R1 gate, N = 100,000, the flow settings (tensiometer defaults,
  `pop_size` not passed) and `estimate_shift(tol=0.02, max_iter=1000, step=100000)` exactly as R6
  (section 2.6); 6-D parameters (A<sub>s</sub>, h, Σmν, n<sub>s</sub>, Ωb, Ωm); seeds 0–4; TensorFlow seeded with k as in
  R6.
- For seed k the DES and CMB rows are drawn exactly as in R6's `resampled_difference`: the same two
  `rng.choice` calls, in the same order, on `default_rng(k)`; a unit test checks that with no column
  change the difference is bitwise equal to `resampled_difference`. So every variant is paired with R6
  and R6-NOMNU at the same seed. Then only resampled Σmν columns are changed, before the difference is
  taken:
  - **(S) DES shuffled:** the N resampled DES Σmν values are permuted with
    `numpy.random.default_rng(1000 + k).permutation(N)` (DES's weighted Σmν marginal is kept; its
    pairing with the other DES parameters is broken);
  - **(P) DES prior:** the N resampled DES Σmν values are replaced by `default_rng(2000 + k).uniform(0.06,
    0.6, N)` (DES's marginal and correlations both replaced by the prior);
  - **(SS) both shuffled, descriptive:** as (S), and the N resampled CMB Σmν values are permuted with
    `default_rng(3000 + k).permutation(N)` (both chains' Σmν correlations broken; no label).
  All other columns are unchanged. Flows are trained on the resulting 6-D differences, giving n<sub>S,k</sub>,
  n<sub>P,k</sub> and n<sub>SS,k</sub>. The same differences, and the 5-D difference without Σmν at the same seed,
  are also passed to the kNN estimator, reported only: each sample x is whitened with the sample mean m
  and covariance Σ (z = (x − m)L with LLᵀ = Σ⁻¹), the density proxy of a point is its distance to its
  k-th nearest neighbour among the samples (k = 20 and 100), and n<sub>σ</sub> = √2 erf⁻¹(f) with f the fraction
  of samples whose proxy distance is smaller than the origin's (as in `explore/t044_knn_gate_design.py`);
  it is computed in venv-tf on the arrays the flows are trained on.
- Environment: the run records the versions and flow settings as R6 does; they must equal those in
  both recorded files (`flows.versions`: tensorflow 2.21.0, tensiometer 1.1.0, getdist 1.7.7, numpy
  2.5.5, legacy_keras 1; and `flows.settings`), otherwise R6-SHUF is "not evaluable" (rule 1).
  Determinism check, reported only: R6 seed 0 is retrained once through the new draw path with no
  column change (so it checks that path as well as TensorFlow determinism; a new job folder is used,
  no earlier result can be picked up) and its n<sub>σ</sub> is compared with the recorded 1.8569; if they differ
  by more than 0.02, the result carries the flag "cross-run pairing approximate" and φ̄ is still read.
- Low-shift known-answer gate (6-D, run first, default settings): R6's 6-D synthetic distribution
  (section 2.6, `flowshift.synthetic`) with the curved pair moved to μ₁ = 1.1, μ₂ = 0.55 (curvature
  and the four boxes unchanged); its exact n<sub>σ</sub>, by R6's Monte Carlo (2,000,000 draws,
  `default_rng(999)`), is 0.8601, computed while drafting this revision (synthetic data only; the
  candidates tried were (μ₁, μ₂) = (0.5–1.3, 0–0.65), exact 0.28–1.14, and 1.1/0.55 was chosen as the
  value nearest the expected range of n<sub>S</sub>); seeds 10–12, R6's tolerances (mean within 0.10, each within
  0.20). R6's recorded 6-D gate (exact 2.371) stays as the high-shift check. The low-shift gate tests one
  point (0.86) inside the expected range of n<sub>S</sub> and n<sub>P</sub> (0.6–1.0) in 6-D, on a synthetic distribution,
  not the whole range or the shuffled and prior-replaced distributions themselves; n₅ (0.52, 5-D) is recorded and not re-gated. R6's design notes
  and the R6-NOMNU referee (item 5) show flows biased high at small shifts; the low-shift gate bounds
  that bias at 0.86 in 6-D, and any remaining bias moves φ in a direction not known in advance.

*Quantities, per seed k* (all from flows, paired): E<sub>k</sub> = n₆,k − n₅,k (what Σmν adds);
φ<sub>k</sub> = (n₆,k − n<sub>S,k</sub>) / E<sub>k</sub> (the fraction removed by breaking Σmν's DES-side correlations);
ψ<sub>k</sub> = (n<sub>S,k</sub> − n<sub>P,k</sub>) / E<sub>k</sub> (DES's own Σmν marginal against its prior);
ρ<sub>k</sub> = (n<sub>P,k</sub> − n₅,k) / E<sub>k</sub> (what remains with DES's Σmν at its prior: the CMB chain's Σmν, including
its CMB-side correlations, against the prior, the effect of the sixth dimension itself, and any
residual). φ<sub>k</sub> + ψ<sub>k</sub> + ρ<sub>k</sub> = 1 identically; the split depends on the order chosen (shuffle, then prior)
and is not a unique decomposition. φ<sub>k</sub> can lie outside [0, 1] (above 1 if n<sub>S,k</sub> < n₅,k, below 0 if
n<sub>S,k</sub> > n₆,k); the rules below cover both. Means and s (ddof = 1) over the five seeds; φ is also
reported on the χ²-equivalent scale (descriptive): φ<sub>χ</sub>²,k = (χ²₆,k − χ²<sub>S,k</sub>)/(χ²₆,k − χ²₅,k), each χ² from
its n<sub>σ</sub> by section 2.7's mapping (k = 6 degrees of freedom for n₆ and n<sub>S</sub>, 5 for n₅).

*Label for R6-SHUF, fixed now* (a reading of the 6-D number, not a verdict on D26; rules in order, the
first that applies decides):
1. R1 gate fails, the R6 or R6-NOMNU records fail their checks, or the versions or flow settings differ
   from the recorded ones → "not evaluable".
2. The low-shift gate fails (a repetition failed, non-finite, not converged or a lower bound, or the
   tolerances missed) → "not evaluable (low-shift gate)"; the variants are still run and reported as
   descriptive only.
3. Any (S) or (P) repetition fails, is non-finite, has not converged or is a lower bound → "not
   evaluable". ((SS) and the determinism check do not decide.)
4. Any E<sub>k</sub> ≤ 0.20 → "not evaluable" (the ratio is unstable; the recorded E<sub>k</sub> are 1.03–1.38).
5. s<sub>φ</sub> > 0.30 → "not evaluable". (Expected s<sub>φ</sub>: each flow value scatters by about 0.1σ in 6-D, so
   n₆,k − n<sub>S,k</sub> scatters by about 0.14 and φ<sub>k</sub> by about 0.12 for E ≈ 1.2.)
6. Otherwise the interval I<sub>φ</sub> = φ̄ ± 2 s<sub>φ</sub>/√5 (unrounded values) decides: I<sub>φ</sub> ⊂ [0.60, ∞) → **"what Σmν
   adds is mainly through its correlations with the other DES parameters"**; I<sub>φ</sub> ⊂ (−∞, 0.40] →
   **"what Σmν adds is mainly not through its DES-side correlations (the Σmν direction itself,
   including the CMB side and the prior)"**; otherwise (I<sub>φ</sub> reaches into (0.40, 0.60)) → "between the
   two labels (not decided)". Why a band and not 0.50: s<sub>φ</sub> measures training and resampling scatter
   only, not the chains' own finite-sample noise, which section 6 (item 2) puts at about ±0.03 per n<sub>σ</sub>
   (chain-row bootstrap, R2); the variants share the same rows, so that noise is largely common to
   n₆, n<sub>S</sub> and n₅, and even uncorrelated it would move φ by about √2 × 0.03 / 1.2 ≈ 0.035. The
   ±0.10 band around 0.50 is about three times that (a heuristic, not a derived uncertainty of φ).

*Reported, descriptive.* Per seed n<sub>S,k</sub>, n<sub>P,k</sub>, n<sub>SS,k</sub>, Δ, intervals, training times; E<sub>k</sub>, φ<sub>k</sub>, ψ<sub>k</sub>,
ρ<sub>k</sub> with means and s; n̄<sub>S</sub>, n̄<sub>P</sub>, n̄<sub>SS</sub> with s; the kNN values of all variants; the determinism check;
the low-shift gate's repetitions and exact value. ψ̄, ρ̄, (SS) and kNN get no label.

*Runtime.* R6's 6-D chain trainings took 745–759 s and its gate trainings 769–807 s; 19 trainings (the
3 low-shift gate trainings, 5 × S, P, SS and the determinism check) ≈ 4.0 h in venv-tf (`TF_USE_LEGACY_KERAS=1`, through the project venv's subprocess as for R6),
run after study 010's T-031 run has finished (that run requires an otherwise idle machine); no data
downloaded (chains from the cache). PARAMS: `"r6_shuf": True`, `"r6_shuf_seeds": [0, 1, 2, 3, 4]`,
`"r6_shuf_s_max": 0.30`, `"r6_shuf_e_min": 0.20`, `"r6_shuf_band": [0.40, 0.60]`,
`"r6_shuf_gate": {"mu1": 1.1, "mu2": 0.55, "exact": 0.8601}`,
`"r6_shuf_seed_offsets": [1000, 2000, 3000]`, `"r6_shuf_prior": [0.06, 0.6]`, `"r6_shuf_knn_k": [20, 100]`;
output `results/r6_shuf.json`. R1–R5 run as usual (seconds). R6 and R6-NOMNU are not retrained and
their result files are read, not rewritten: R6 through the existing `"r6_retrain": False` path; for
R6-NOMNU a new key `"r6_nomnu_retrain": False` skips all of its runs (a)–(d), including the
`pop_size = 1` cases, whatever `"r6_nomnu"` and `"r6_pop1"` say, and checks and reads
`results/r6_nomnu.json` instead. This reuse path, the column variants and the kNN report are code to
be written at the code stage; none exists yet.

### 2.9 Addendum 2026-11-22: R6-SHUF-KA, a known-answer test of φ (T-047, flow part)

Written after R6-SHUF, its referee review and T-047's first, flow-free part (section 5), before any flow was trained
on the synthetic family below. It changes nothing above: the R6, R6-NOMNU and R6-SHUF labels stay as recorded, and
nothing is retrained. **It is a known-answer test of the estimator of φ (section 2.8), reported next to R6-SHUF's
label as a qualifier; it is not a verdict on D26.**

*Why.* R6-SHUF reads "what Σmν adds is mainly through its correlations with the other DES parameters" with φ̄ = 0.671,
s<sub>φ</sub> = 0.037 and I<sub>φ</sub> = [0.638, 0.704]. Its referee (section 6, R6-SHUF points 2 and 11) noted that the flow gates bound
each n<sub>σ</sub>'s bias only at single points (2.37 and 0.86 in 6-D, 2.39 in 5-D): corrected by the gates' mean offsets,
I<sub>φ</sub> = [0.601, 0.669], just above 0.60, and a bias of n<sub>S</sub> against n₆ of about 0.045σ would move the label. The gates
do not test φ itself, a ratio of differences of three flow outputs. This addendum measures the bias of φ directly on
a synthetic family whose exact n₆, n<sub>S</sub> and n₅ are known and whose φ is close to the data's.

*Seen before this addendum.* Everything in sections 5–7 and log.md, in particular R6-SHUF's per-seed values and the
numbers above, the recorded gates' per-seed values (R6's 6-D gate 2.374, 2.273, 2.541; the low-shift gate's s = 0.14;
the 5-D gate's s ≈ 0.06), and the flow-free conditional means of T-047's first part. While drafting (synthetic data
only, numpy, no flow): three search grids over the family's parameters, all with μ₂ = 0.55, κ = 0.3 and R6's three
other boxes: (i) u's box [−0.1, 1.9] with edge 0.1, μ₁ ∈ {0.6, 0.9, 1.2}, a ∈ {1, 2, 3}, c ∈ {0.9, 1.9} (18 members,
200,000 draws each); (ii) u's box [lo, lo + 2] with edge 0.1, lo ∈ {0.1, 0.3, 0.5}, a ∈ {1, 1.5, 2}, c ∈ {1.0, 1.4},
μ₁ ∈ {0.6, 0.9} (36 members, 150,000 draws); (iii) lo ∈ {−0.1, 0, 0.05}, edge ∈ {0.1, 0.2, 0.3}, a ∈ {2, 2.5, 3},
c ∈ {1.4, 1.9}, μ₁ ∈ {0.6, 0.9} (108 members, 100,000 draws); grid (ii) was printed only for members with n₆ ≈
1.3–2.1 and n₅ ≈ 0.3–0.8, grid (iii) only for n₆ ≈ 1.4–2.1, n<sub>S</sub> ≈ 0.7–1.3 and n₅ ≈ 0.3–0.8. Among the members of (iii) with n₆ within 0.2 of the data's
1.70 and φ within 0.05 of R6-SHUF's band edge 0.60 (two: φ 0.603 with n<sub>S</sub> 0.81, and φ 0.610 with n<sub>S</sub> 0.92), the one
whose n<sub>S</sub> is closest to the data's 0.909 was chosen; so the choice used R6-SHUF's band edge and n<sub>S</sub>. Its exact values
at 2,000,000 draws with seeds 999 and 998 agree within 0.0002 (n₅ within 0.0004); this agreement is tighter than the
Monte Carlo standard error (about 0.0012, 0.0007, 0.0004) and is not cited as the precision. The closed forms and the
three grids are `explore/t047_ka_design.py`, added in the same change. No flow has been trained on any member.

*The synthetic family (6-D, the analogue of the DES − CMB difference).* A latent v ~ U(0.05, 2.05); the Σmν-like
column u = v − N(0, 0.2²); the curved pair x₁ ~ N(μ₁ + a(v − c), 1), x₂ = N(μ₂, 1) + κ(x₁ − μ₁)²; three boxes b<sub>i</sub> =
U(−0.6, 1.4) − N(0, 0.05²) (R6's gate boxes); with μ₁ = 0.9, μ₂ = 0.55, κ = 0.3, a = 2.5, c = 1.4 (corr(u, x₁) ≈
0.78). So u is coupled to the curved pair through v (the analogue of Σmν's DES-side correlations), and u's own offset
from 0 adds to the shift. Its three variants: **D6**, the 6-D vector (x₁, x₂, u, b₁, b₂, b₃); **DS**, u replaced by an
independent draw from its marginal (the product of u's marginal and the rest's, which a permutation of the u column
gives asymptotically); **D5**, u dropped. Each has a closed-form density (the integral over v of a Gaussian times a
uniform). Exact values: n<sub>σ</sub> = √2 erf⁻¹(P(log p(X) > log p(0))) from 2,000,000 draws of D6 by
`explore/t047_ka_design.sample` with `default_rng(999)` (draw order: v, the u noise, x₁, x₂, the three boxes, each a
full vector), DS by permuting its u column with `default_rng(1000)` (the same generator as R6-SHUF's (S) at k = 0, used
here only for the exact value), D5 by dropping u: **n₆ = 1.8087, n<sub>S</sub> = 0.9263, n₅ = 0.3652, φ<sub>exact</sub> = (n₆ − n<sub>S</sub>)/(n₆ −
n₅) = 0.6113**. The run recomputes them with the same code, generators and draw order; a difference above 0.005 in
any of them is rule 1.

*Method.* Seeds k = 15–24 (ten seeds; as TensorFlow seeds they overlap none used by R6, R6-NOMNU, R6-SHUF or the gates,
0–4 and 10–12). For seed k: N = 100,000 rows of D6 by the same `sample` from `default_rng(5000 + k)`; the DS rows are
the same rows with the u column permuted by `default_rng(6000 + k).permutation(N)` (as R6-SHUF's (S) permutes the
resampled DES Σmν column); the D5 rows are the same rows without the u column. A flow is trained on each with R6's
settings and call (tensiometer defaults, `pop_size` not passed, `estimate_shift(tol=0.02, max_iter=1000,
step=100000)`, TensorFlow seeded with k), giving n̂₆,k, n̂<sub>S,k</sub>, n̂₅,k; φ̂<sub>k</sub> = (n̂₆,k − n̂<sub>S,k</sub>)/(n̂₆,k − n̂₅,k), paired as
in R6-SHUF; b<sub>k</sub> = φ̂<sub>k</sub> − φ<sub>exact</sub>. Environment as R6-SHUF: the versions and flow settings must equal those recorded in
`results/r6.json` and `results/r6_shuf.json`. R6-SHUF's inputs to the qualifier are the unrounded φ̄<sub>R6</sub> and s<sub>φ,R6</sub>
from `results/r6_shuf.json` (`quantities.phi.mean` and `.s`, five seeds), whose label must be the recorded one.

*Label R6-SHUF-KA (rules in order; the first that applies decides).*
1. The versions or flow settings differ from the recorded ones, an exact value differs from the numbers above by more
   than 0.005, or `results/r6_shuf.json` is missing or its label differs from the recorded one → "not evaluable".
2. Any training fails, is non-finite, has not converged or is a lower bound → "not evaluable".
3. Any Ê<sub>k</sub> = n̂₆,k − n̂₅,k ≤ 0.20, or s<sub>b</sub> > 0.30 → "not evaluable" (R6-SHUF's limits).
4. Otherwise I<sub>b</sub> = b̄ ± 2 s<sub>b</sub>/√10: I<sub>b</sub> ⊂ (0, ∞) → **"flows overestimate φ (bias b̄)"**; I<sub>b</sub> ⊂ (−∞, 0) → **"flows
   underestimate φ (bias b̄)"**; otherwise → **"no bias of φ detected (I<sub>b</sub> = [..])"**.

*Qualifier of R6-SHUF (reported; fixed now).* Except under rules 1–3, with the half-width w = 2√(s<sub>φ,R6</sub>²/5 + s<sub>b</sub>²/10)
(the two seed sets are independent) and I<sub>φ,corr</sub> = (φ̄<sub>R6</sub> − b̄) ± w, read in this order:
- I<sub>φ,corr</sub> ⊂ [0.60, ∞) → "R6-SHUF's label holds after the known-answer correction";
- I<sub>φ,corr</sub> ⊂ (−∞, 0.40] → "R6-SHUF's label reverses after the known-answer correction";
- otherwise, if φ̄<sub>R6</sub> − w < 0.60 (the interval would reach below 0.60 even with no bias) → **"known-answer correction
  not decisive (test too noisy: w = ..)"**, which says nothing about R6-SHUF's label;
- otherwise → "R6-SHUF's label is not decided after the known-answer correction".
So a noisy test never overrides a decisive correction, and a "not decided" due only to the test's noise is labelled as
such.
It is reported next to R6-SHUF's label (section 5, the root tables, `STATUS.md`, the claim, the wiki), which stays as
recorded. Caveats stated with it: the family is one synthetic member near φ = 0.61, not the chains; its n₆, n<sub>S</sub> and n₅
(1.81, 0.93, 0.37) differ from the data's (1.70, 0.91, 0.52); and DS breaks all of u's correlations, while R6-SHUF's
(S) breaks only the DES-side ones and keeps the CMB chain's (the recorded (SS) ≈ (S) suggests this matters little). So
the bias is transferred, not measured, for the data.

*Reported, descriptive.* Per seed n̂₆,k, n̂<sub>S,k</sub>, n̂₅,k, Ê<sub>k</sub>, φ̂<sub>k</sub>, b<sub>k</sub> and the training times; the mean offsets n̄<sub>v</sub> −
n<sub>v,exact</sub> with s; s<sub>b</sub>; I<sub>b</sub>; w; I<sub>φ,corr</sub>.

*Expected outcome (stated now).* On the synthetic gates the flow values scattered by about 0.13 (6-D) and 0.06 (5-D)
per seed, more than on the chains; with ∂φ/∂n₆ ≈ 0.27, ∂φ/∂n<sub>S</sub> ≈ −0.69 and ∂φ/∂n₅ ≈ 0.42 at the exact point, s<sub>b</sub> ≈
0.10 is expected (not 0.04), so the half-width of I<sub>b</sub> is about 0.06 and w ≈ 0.07. Then, unless the bias is large
enough to make the corrected interval decisive, "test too noisy" applies if s<sub>b</sub> ≳ 0.10 (φ̄<sub>R6</sub> − w < 0.60 for w >
0.071), and otherwise "holds" needs b̄ ≲ 0. R6's gates and the R6-NOMNU referee
(item 5) suggest flows biased high at small n<sub>σ</sub> (n₅ ≈ 0.37 and n<sub>S</sub> ≈ 0.93 more than n₆ ≈ 1.81), which would lower φ̂
(a negative b); the gate offsets (+0.025, +0.009, −0.028) are mixed. Our guess: "no bias of φ detected" as the label,
and "test too noisy" or "holds" as the qualifier, about equally likely.

*Runtime.* R6's 6-D trainings took 745–807 s; 30 trainings (three variants × ten seeds, the 5-D ones somewhat faster)
≈ 6.0–6.7 h in venv-tf (`TF_USE_LEGACY_KERAS=1`, through the project venv's subprocess as for R6 and R6-SHUF), plus the
exact values (seconds), run when no other study is running. No data downloaded; the chains are not read. PARAMS:
`"r6_ka": False` (true only for the formal run, alone; R1–R5 run as usual, R6, R6-NOMNU and R6-SHUF are read, not
rerun), `"r6_ka_seeds": [15, 16, 17, 18, 19, 20, 21, 22, 23, 24]`, `"r6_ka_family": {"mu1": 0.9, "mu2": 0.55, "curv":
0.3, "a": 2.5, "c": 1.4, "ubox": [0.05, 2.05, 0.2], "boxes": [[-0.6, 1.4, 0.05], [-0.6, 1.4, 0.05], [-0.6, 1.4,
0.05]]}`, `"r6_ka_exact": {"n6": 1.8087, "S": 0.9263, "n5": 0.3652}`, `"r6_ka_seed_offsets": [5000, 6000]`; output
`results/r6_ka.json`, and a key `R6_KA` in `summary.json`. Code checks before the formal run (synthetic, no flow): the
closed-form densities against numerical integration over v; DS rows have u's marginal and are independent of the rest;
the rule order and the qualifier. None of this code exists yet.

*Amendments before any R6-SHUF-KA flow (2026-11-22).* Implementation choices made while writing the code (flowshift's
`ka` jobs, `r6ka.py`, `run.py`'s `r6_ka` path, `test_r6ka.py`, the conclusion check, the web section), before any flow
was trained on the family (the code was run on synthetic rows without flows); no rule above is changed.
1. `"r6_shuf_retrain": False` (new): R6-SHUF is not rerun; `results/r6_shuf.json` is read and never rewritten, in
   every run (before, a run with `r6_shuf` true retrained it). `r6_ka` true with `r6_shuf_retrain` true is refused. A
   run without `r6_ka` keeps the recorded `r6_ka.json`'s summary.
2. The summary key is `r6_ka` (as `r6_shuf` and `r6_nomnu`), not `R6_KA`; the summary is the run's return value
   (`run_info.json`), as for the other R6 blocks. Fewer than two seeds (an exploration) is "not evaluable".
3. The family's functions are copied unchanged into `flowshift.py` with a `ka_` prefix, because the flow jobs run
   `flowshift.py` isolated (`python -I`) and cannot import the explore script; `test_r6ka.py` checks identical draws
   and log densities against `explore/t047_ka_design.py`, and identical draws under the TF environment's numpy (2.5.5)
   and the project's (1.26.4). The exact values are recomputed in the project environment with `flowshift.ka_exact`
   (2,000,000 draws, seed 999, the (S) permutation from seed 1000).
4. If R6's or R6-SHUF's record is not reusable, or a recomputed exact value is off by more than 0.005, no flow is
   trained (rule 1 decides "not evaluable"); if the environment differs from the records, only the `meta` job runs.
   A crashed flow job is recorded as failed and the run continues (as R6-SHUF), so rule 2 decides; the job folder
   is then removed, and a rerun (which needs a reason in log.md) would retrain all 30 flows.
5. The flow job folder is keyed, as for R6, by a dummy input array, the configuration, `flowshift.py` and the TF
   environment's packages; the `ka` jobs draw their own rows.

### 2.10 Addendum 2026-11-24: R6-SHUF-KA2, a known-answer test of φ on a surrogate of the data (T-063)

Written after R6-SHUF-KA (section 2.9), its results (section 5) and its referee review (section 6), before any flow
was trained on the surrogate below. It changes nothing above: the R6, R6-NOMNU, R6-SHUF and R6-SHUF-KA labels and
R6-SHUF-KA's qualifier stay as recorded, and nothing is retrained. **It is a second known-answer test of the estimator
of φ, on a distribution built from the data's own two chains, reported next to R6-SHUF's label and R6-SHUF-KA's
qualifier; it is not a verdict on D26.**

*Why.* R6-SHUF-KA found no bias of φ on one synthetic family (b̄ = +0.020, I<sub>b</sub> = [−0.006, 0.045]), but there the
flows read each n<sub>σ</sub> 0.07–0.12σ low, and b̄ ≈ 0 is the residual of offsets that largely cancel in the ratio; the
corrected interval's lower end is 0.010 above 0.60. Its referee (section 6, R6-SHUF-KA points 1, 3 and 7) asked for the
test on a surrogate of the data's own 6-D difference, with (S) built as R6-SHUF builds it (the DES Σmν column
permuted, the CMB chain's correlations kept), because the family's n₅, its coupling through one latent variable and
its DS (all of u's correlations broken) differ from the data's.

*Seen before this addendum.* Everything in sections 5–7 and log.md, in particular R6-SHUF's and R6-SHUF-KA's per-seed
values and summaries. While drafting (no flow): `explore/t063_surrogate_design.py`, added in the same change, was
written with the fit settings, K's range and the selection rule below, then run once (1,059 s); its output was read:
the BIC of K = 1–8 for each chain (decreasing at every step for both, so K = 8, the top of the range, was selected for
both), the effective sample sizes (ESS 10,472 DES, 10,401 CMB) and the exact values below. Nothing was changed after
seeing them; in particular K's range was not extended although the BIC still fell at K = 8 (with 100,000 resampled
rows of chains whose ESS is about 10,000, many rows repeat, which favours more components; the range was fixed in
advance to bound the cost of the exact values).

*The surrogate.* For each chain (DES 3x2pt and CMB; the six R6 parameters in R6's order A<sub>s</sub>·10⁹, h₀, Σmν, n<sub>s</sub>, Ω<sub>b</sub>,
Ω<sub>m</sub>; rows and weights as R6, no burn-in for these nested-sampling chains): the columns are standardised with the DES
chain's weighted mean and standard deviation (one affine map for both chains, so the surrogate's difference is an
affine image of a difference in R6's units and every n<sub>σ</sub> is unchanged by the map); 100,000 rows are drawn with
replacement by weight (`default_rng(7000)` for DES, `default_rng(7001)` for CMB); a full-covariance Gaussian mixture is
fitted to them with scikit-learn 1.5.1's `GaussianMixture` (n_init 4, max_iter 2000, tol 10⁻⁵, reg_covar 10⁻⁶,
random_state 0) for K = 1–8; the K with the lowest BIC is kept (K = 8 for both). The fitted weights, means and
Cholesky factors and the standardisation are committed as `surrogate_t063.json` (the design output's content; its
keys `exact`/`exact_check` renamed `exact_design`/`exact_check_design` and a note added; SHA-256 of its bytes with `\n` line endings `ba050dc4b15c945c2185398c21b97d0c8116208afc872bd71c842592323aff76`), so the
run never refits. Three variants, each a Gaussian mixture with a closed-form density, in standardised units:
- **D6**: a − c, a drawn from the DES mixture and c from the CMB mixture (64 components);
- **DS**: as D6, but a's Σmν drawn independently of a's other five (the DES mixture's Σmν marginal times its
  five-parameter marginal, 64 components, convolved with the CMB mixture: 512 components); the CMB side keeps all its
  correlations, as R6-SHUF's (S) does; its rows are the D6 rows with the DES Σmν column permuted before the
  difference, as R6-SHUF's (S) (which gives the product asymptotically);
- **D5**: Σmν dropped (the five-parameter marginal of D6).
Draws (as `sample` and `rows` in `explore/t063_surrogate_design.py`): for a row block from a generator, all DES rows
first, then all CMB rows; each mixture draw is one uniform per row for the component (`searchsorted(cumsum(w), u,
side="right")`, the index clipped to K − 1) followed by a standard-normal block (n, 6), mapped by the component's mean
and Cholesky factor. Exact values (Monte Carlo estimates of the closed-form densities' n<sub>σ</sub>): n<sub>σ</sub> = √2 erf⁻¹(P(log p(X) > log p(0))) from 2,000,000 rows from
`default_rng(999)`, DS from the same rows with the DES Σmν column permuted by `default_rng(1000).permutation`:
**n₆ = 1.3768, n<sub>S</sub> = 0.6678, n₅ = 0.3341, φ<sub>exact</sub> = 0.6800**. With seeds 998/997 they were 1.3798, 0.6684, 0.3348.
The Monte Carlo standard errors at 2,000,000 rows are about 0.0008, 0.0006 and 0.0004, so the n₆ difference (0.003) is
about 2.7 standard errors of a difference, a chance fluctuation of that size among three comparisons being not
unusual; the Monte Carlo error of φ<sub>exact</sub> is about 0.001. These are not the precision of the rule below, which compares
a recomputation with the same seeds (deterministic). The run
recomputes them from the committed file with the same code and generators; a difference above 0.005 in any of them is
rule 1.

*How close the surrogate is to the data (stated now, not a rule).* The surrogate's exact n₆, n<sub>S</sub> and n₅ (1.38, 0.67,
0.33) are lower than the flows' values on the data (1.70, 0.91, 0.52), while φ<sub>exact</sub> (0.68) is close to R6-SHUF's
φ̄ (0.67). Either the mixture smooths the chains (for example Σmν's prior edge at 0.06 eV, which no Gaussian
reproduces) and so shortens the difference, or the flows read the data high, or both; this addendum cannot tell which.
So the surrogate matches the data's structure (its two chains, the DES-side and CMB-side correlations, (S) as
R6-SHUF builds it) better than R6-SHUF-KA's family, but not its n<sub>σ</sub> values; n₅ in particular is not matched by either
test (0.33 and 0.37 against 0.52). Two further limits of the transfer: the data's rows are partly discrete (each side's
100,000 rows are resampled from chains with ESS about 10,000, so each DES row appears about ten times, paired with
different CMB rows), while the surrogate's rows are continuous draws, so a flow bias tied to that structure is not
tested; and the mixtures have no hard prior edges (the DES mixture puts 4.2% of its Σmν mass outside the prior [0.06,
0.6] eV, the CMB mixture 0.8%), so behaviour at those edges is not tested either. The DES mixture's linear R² of Σmν on
the other five parameters is 0.867 (the chain's: 0.87, section 5), a check made by the gate-1 reviewer after the
draft.

*Method.* Seeds k = 25–34 (ten seeds; as TensorFlow seeds they overlap none used by R6, R6-NOMNU, R6-SHUF, R6-SHUF-KA
or the gates: 0–4, 10–12, 15–24). For seed k: N = 100,000 D6 rows from `default_rng(8000 + k)` (DES block, then CMB
block, as above), multiplied column by column by the standardisation scale (so the flows see R6's units; the centre
cancels in the difference); the DS rows are the same draws with the DES Σmν column permuted by
`default_rng(9000 + k).permutation(N)` before the difference; the D5 rows are the D6 rows without Σmν. A flow is
trained on each with R6's settings and call (tensiometer defaults, `pop_size` not passed, `estimate_shift(tol=0.02,
max_iter=1000, step=100000)`, TensorFlow seeded with k), giving n̂₆,k, n̂<sub>S,k</sub>, n̂₅,k; φ̂<sub>k</sub> = (n̂₆,k − n̂<sub>S,k</sub>)/(n̂₆,k −
n̂₅,k); b<sub>k</sub> = φ̂<sub>k</sub> − φ<sub>exact</sub>; b̄ and s<sub>b</sub> are the mean and the sample standard deviation (ddof = 1) over the ten seeds. Environment as R6-SHUF-KA: the versions and flow settings must equal those recorded in
`results/r6.json` and `results/r6_shuf.json` (and are reported against `results/r6_ka.json`'s). Inputs to the qualifier: φ̄<sub>R6</sub> and s<sub>φ,R6</sub> (unrounded)
from `results/r6_shuf.json` (`quantities.phi.mean` and `.s`), whose `label` must be the recorded "what Σmν adds is
mainly through its correlations with the other DES parameters"; for the comparison, b̄<sub>KA</sub> and s<sub>b,KA</sub> from
`results/r6_ka.json` (`numbers.b_bar` and `numbers.s_b`), whose `label` must be the recorded "no bias of φ detected
(I<sub>b</sub> = [-0.006, 0.045])".

*Label R6-SHUF-KA2 (rules in order; the first that applies decides).*
1. The versions or flow settings differ from the recorded ones (those of `results/r6.json` and
   `results/r6_shuf.json`); `surrogate_t063.json`'s hash differs from the one above; one of n₆, n<sub>S</sub>, n₅ recomputed
   differs from the numbers above by more than 0.005 (φ<sub>exact</sub> is then computed from the recomputed three); or
   `results/r6_shuf.json` is missing or its label differs from the recorded one → "not evaluable". (A missing or
   changed `results/r6_ka.json` makes only the comparison below "not evaluable".)
2. Any training fails, is non-finite, has not converged or is a lower bound → "not evaluable".
3. Any Ê<sub>k</sub> = n̂₆,k − n̂₅,k ≤ 0.20, or s<sub>b</sub> > 0.30 → "not evaluable" (R6-SHUF's limits).
4. Otherwise I<sub>b</sub> = b̄ ± 2 s<sub>b</sub>/√10: I<sub>b</sub> ⊂ (0, ∞) → **"flows overestimate φ on the surrogate (bias b̄)"**; I<sub>b</sub> ⊂
   (−∞, 0) → **"flows underestimate φ on the surrogate (bias b̄)"**; otherwise → **"no bias of φ detected on the
   surrogate (I<sub>b</sub> = [..])"**. (Numbers in the label text rounded to three decimals; decisions use unrounded values. The factor 2, not a t quantile with 9 degrees of freedom, as in section 2.9; the
   interval with t₀.₉₇₅,₉ = 2.26 is reported beside it, descriptive.)

*Qualifier of R6-SHUF (reported; fixed now).* Except under rules 1–3, exactly as section 2.9's with this test's b̄ and
s<sub>b</sub>: w = 2√(s<sub>φ,R6</sub>²/5 + s<sub>b</sub>²/10), I<sub>φ,corr</sub> = (φ̄<sub>R6</sub> − b̄) ± w, read in order: ⊂ [0.60, ∞) → "R6-SHUF's label holds after
the surrogate correction"; ⊂ (−∞, 0.40] → "R6-SHUF's label reverses after the surrogate correction"; otherwise, if
φ̄<sub>R6</sub> − w < 0.60 → "surrogate correction not decisive (test too noisy: w = ..)"; otherwise → "R6-SHUF's label is not
decided after the surrogate correction". It is reported next to R6-SHUF's label and R6-SHUF-KA's qualifier, which
stay as recorded; neither qualifier supersedes the other, and both are shown wherever R6-SHUF's label appears
(section 5, the root tables, `STATUS.md`, the claim, the wiki).

*Comparison with R6-SHUF-KA (reported; fixed now).* Except under rules 1–3, and "not evaluable" if
`results/r6_ka.json` is missing or its label differs from the recorded one: Δb = b̄ − b̄<sub>KA</sub> with standard error
σ<sub>Δ</sub> = √(s<sub>b</sub>²/10 + s<sub>b,KA</sub>²/10) (independent seed sets): |Δb| > 2σ_Δ → "the bias of φ differs between the family and the
surrogate (Δb = ..)"; otherwise → "no difference in the bias of φ detected between the family and the surrogate (Δb =
.. ± ..)". (The R6-SHUF-KA referee suggested reading a move of b̄ by ≳ 0.01 as a dependence on the distribution; with
s<sub>b</sub> ≈ 0.04 per test, σ<sub>Δ</sub> ≈ 0.018, so a move of 0.01 cannot be resolved by ten seeds and is not used as the threshold.)

*Reported, descriptive.* Per seed n̂₆,k, n̂<sub>S,k</sub>, n̂₅,k, Ê<sub>k</sub>, φ̂<sub>k</sub>, b<sub>k</sub> and the training times; the mean offsets n̄<sub>v</sub> −
n<sub>v,exact</sub> with s, and their comparison with R6-SHUF-KA's (−0.073, −0.116, −0.098); s<sub>b</sub>; I<sub>b</sub>; w; I<sub>φ,corr</sub>; Δb and σ<sub>Δ</sub>;
the surrogate's exact values next to the data's flow values.

*Expected outcome (stated now).* R6-SHUF-KA's s<sub>b</sub> = 0.040 with per-variant scatter of about 0.05, and the larger
sensitivities here (below; |∂φ/∂n<sub>S</sub>| about 1.4 times the family's), suggest s<sub>b</sub> ≈ 0.04–0.06 (I<sub>b</sub> half-width ≈
0.025–0.04, w ≈ 0.041–0.050; the "test too noisy" branch would need s<sub>b</sub> ≳ 0.10). At the surrogate's exact point (E = n₆ − n₅ = 1.04,
smaller than the family's 1.44) ∂φ/∂n₆ ≈ 0.31, ∂φ/∂n<sub>S</sub> ≈ −0.96 and ∂φ/∂n₅ ≈ 0.65, so equal offsets weigh more than on
the family. Linearised, R6-SHUF-KA's mean offsets (−0.073, −0.116, −0.098) would give b ≈ +0.025, and R6's gate offsets
(n₆ +0.025, n<sub>S</sub> −0.028, n₅ +0.009) b ≈ +0.040; both positive, mainly through n<sub>S</sub>. Our guess: "no bias of φ detected on
the surrogate" or "flows overestimate φ", about equally likely, with b̄ of a few hundredths; the qualifier "holds" if
b̄ ≲ 0.02–0.03 (φ̄<sub>R6</sub> − 0.60 − w for the w above) and "not decided" above; "no difference detected" in the comparison.

*Runtime.* R6-SHUF-KA's 30 trainings took 18,812 s (5.2 h; 421–1,214 s each); 30 trainings here ≈ 5–6.5 h in venv-tf
(`TF_USE_LEGACY_KERAS=1`, through the project venv's subprocess as for R6), plus the exact values (the design script's fits and two
sets of exact values took 1,059 s), run when no other study is running. No data downloaded; the chains
are not read by this block (the surrogate file replaces them). PARAMS: `"r6_ka2": False` (true only for the formal run,
alone; R1–R5 run as usual; R6, R6-NOMNU, R6-SHUF and R6-SHUF-KA read, not rerun), `"r6_ka2_seeds": [25, …, 34]`,
`"r6_ka2_file": "surrogate_t063.json"`, `"r6_ka2_sha256": "ba050dc4…aff76"` (in full), `"r6_ka2_exact": {"n6":
1.3768, "S": 0.6678, "n5": 0.3341}`, `"r6_ka2_seed_offsets": [8000, 9000]`; output `results/r6_ka2.json`, and a key
`r6_ka2` in the run summary. Code checks before the formal run (no flow): the mixture densities against direct sums of
Gaussian densities and the DS density's marginals against the DES mixture's; DS rows have the product marginals;
under the TF environment's numpy (2.5.5) and the project's (1.26.4), bit-identical generator streams and mapped
rows equal within 10⁻¹² (a failure blocks the formal run until explained); the rule order, the qualifier and
the comparison. None of this code exists yet apart from the design script.

### 2.11 Addendum 2026-11-29: R6-SHUF-KA3-KNN, a kNN pre-check of an edge-preserving surrogate (T-068, kNN part only)

Written after R6-SHUF-KA2 (section 2.10), its results (section 5) and its referee review (section 6, R6-SHUF-KA2 points
2, 3 and 9), before any row of the edge-preserving surrogate below was drawn and before any kNN value on it was
computed. It changes nothing above: every label, qualifier and comparison of R6–R6-SHUF-KA2 stays as recorded, and no
flow is trained. **It is a descriptive pre-check with the study's uncalibrated kNN estimator (section 2.8), not a
known-answer test and not a verdict on D26.** Its only use is to decide whether T-068's flow part (a known-answer test
of φ on the same edge-preserving surrogate, to be pre-registered separately; the user asked for the kNN part first) is
worth running.

*Why.* R6-SHUF-KA2's surrogate (Gaussian mixtures fitted to the two chains, `surrogate_t063.json`) has no hard prior
edges: the DES mixture puts 4.2% of its Σmν mass outside the prior [0.06, 0.6] eV and the CMB mixture 0.8% below 0.06
eV (section 2.10), while the chains themselves stop at those edges. Its exact n<sub>σ</sub> (1.38, 0.67, 0.33) are about
0.2–0.3σ below the flows' values on the data (1.70, 0.91, 0.52). The R6-SHUF-KA2 referee (section 6, points 2, 3 and 9)
found with the study's kNN estimator that this gap is partly in the distribution itself (mostly for n<sub>S</sub> and n₅, about
half for n₆) rather than in the flows. The referee suggested that the missing Σmν edge may be what shortens the
surrogate's difference and drives the sign of the n<sub>S</sub> offset: near that edge, (S) puts DES's box-like Σmν next to the
origin. This pre-check asks one question: does restoring the Σmν edge move the surrogate's kNN n<sub>σ</sub> toward the data's
kNN n<sub>σ</sub>?

*Seen before this addendum.* Everything in sections 5–7 and log.md. In particular:
- the data's kNN values, recorded in `results/r6_shuf.json` (`knn.per_seed`, seeds 0–4, k = 20 and 100). At k = 100
  they are 1.506–1.572 (D6, key "none"), 0.797–0.913 (DS, key "S") and 0.466–0.538 (D5, key "5d");
- the R6-SHUF-KA2 referee's kNN values on the plain surrogate's training rows at seeds 25 and 26 (k = 20 / k = 100):
  n₆ 1.36/1.32 and 1.38/1.31, n<sub>S</sub> 0.77/0.72 and 0.84/0.78, n₅ 0.18/0.36 and 0.40/0.32 (referee; computed outside the
  run and not in any results file);
- the mass fractions inside the cuts implied by the mixtures' Σmν marginals, 0.95848 (DES inside [0.06, 0.6]) and
  0.99227 (CMB ≥ 0.06). These were computed in closed form from `surrogate_t063.json` by the gate-1 reviewer of this
  addendum; they fix the expected acceptance fractions in rule 1.
No row of the edge-preserving surrogate has been drawn, and no kNN value on it, or on the plain surrogate at seeds
27–29, has been computed.

*The two surrogates.* Both use the committed mixtures unchanged: `r6_ka2_file`, checked against `r6_ka2_sha256` as in
section 2.10, with no refit. They are in the file's standardised units, with Σmν in physical units
m = center[2] + scale[2]·z (Σmν is column 2 in R6's order). N = `P["r6_n"]` (100,000) rows per side and seed.
- **Plain (P)**: R6-SHUF-KA2's training rows, exactly `sur_train_rows` at seed k. N DES draws then N CMB draws from
  `default_rng(o₀ + k)`; the DS rows permute the DES Σmν column with `default_rng(o₁ + k).permutation(N)` before the
  difference; D5 drops Σmν; the rows are multiplied by the scale. Here (o₀, o₁) = `r6_ka2_seed_offsets` = (8000, 9000).
- **Edge (E)**, the primary edge surrogate: the same mixtures truncated by rejection. The DES side keeps only draws
  with 0.06 ≤ m ≤ 0.6 eV; the CMB side keeps only draws with m ≥ 0.06 eV, and has no upper cut, since the CMB chain's
  Σmν mass near 0.6 eV is negligible and the chain shows no upper pile-up. The sampler, for one side, from the
  generator G = `default_rng(o₀ + k)`:
  1. draw a block of N rows with `sur_sample(m, N, G)`;
  2. keep the rows that satisfy the side's condition, in draw order;
  3. repeat with further blocks from the same G until at least N rows are kept;
  4. take the first N.
  All DES blocks are drawn first, then all CMB blocks from the same G, which keeps the plain surrogate's draw order.
  E shares about 96% of P's DES draws, but its CMB draws are new and the row pairing differs, so the correlation
  between E and P is partial (the same holds for E<sub>D</sub>); the comparison below is paired by seed all the same.
  DS permutes the accepted DES Σmν column with `default_rng(o₁ + k).permutation(N)` before the difference. D5 drops
  Σmν. Rows are multiplied by the scale, as for P. A truncated mixture is still a closed-form density, but its
  difference is not, so this pre-check has no exact n<sub>σ</sub>.
- **Acceptance fraction** of a side: the number of rows satisfying the cut, among all rows drawn in all blocks for that
  side (before the first N are taken), divided by the number of all rows drawn. It is recorded per side and seed.
- **Edge, DES only (E<sub>D</sub>)**, reported and not used by the label: as E, but with only the DES side truncated (the CMB
  side's acceptance is then 1 by construction).
- Seeds k = 25–29 for every surrogate. That is five seeds, the same number as the data's kNN record. The plain
  surrogate at seeds 25–29 is therefore exactly R6-SHUF-KA2's training rows at those seeds.
- kNN: the study's `knn_nsigma_multi` (section 2.8; `flowshift.py`) on the D6, DS and D5 rows of each surrogate and
  seed, with k = 20 and 100. It is invariant under the scale multiplication (whitening).

*What is compared.* The primary comparison is at k = 100; k = 20 is reported only, because at N = 100,000 the k = 20
values scatter by up to 0.2σ between seeds on the data (D6 1.07–1.43).
- The target is the recorded data kNN: for each variant v ∈ {D6, DS, D5}, m<sub>v</sub> is the five-seed mean recorded in
  `results/r6_shuf.json` (keys "none", "S", "5d", k = 100), with standard deviation s<sub>data,v</sub>. The label is
  descriptive relative to that recorded mean, not to a true data value. At k = 100 the recorded means are 1.527,
  0.871 and 0.501, with standard errors s<sub>data,v</sub>/√5 of 0.012, 0.022 and 0.014.
- Per seed k, the paired difference is Δ<sub>v,k</sub> = E<sub>v,k</sub> − P<sub>v,k</sub>. Its mean over the five seeds is Ē<sub>v</sub> − P̄<sub>v</sub>.
- The movement is linear: M<sub>v</sub> = sign(m<sub>v</sub> − P̄<sub>v</sub>)·(Ē<sub>v</sub> − P̄<sub>v</sub>). It is positive when the edge moves the surrogate in the
  data's direction, including an overshoot past m<sub>v</sub>, which counts as movement toward the data. The overshoot is
  reported separately.
- The seed scatter is the paired standard error σ<sub>v</sub> = s(Δ<sub>v,k</sub>)/√5, with s the sample standard deviation (ddof = 1)
  over the five seeds. The paired form is primary: E shares about 96% of P's DES draws, but its CMB draws
  are new and the row pairing differs, so the correlation between E and P is partial; the paired σ<sub>v</sub> is valid whatever
  the correlation, because it is estimated from Δ's own scatter. The same applies to E<sub>D</sub>. The unpaired √(s<sub>P,v</sub>²/5 + s<sub>E,v</sub>²/5) is reported next to it.
- The data's seed scatter does not enter M<sub>v</sub>'s sign rule except through m<sub>v</sub>. It is reported.

*Label R6-SHUF-KA3-KNN (rules in order; the first that applies decides).*
1. Any of the following gives "not evaluable":
   - `r6_ka2_file`'s hash differs from `r6_ka2_sha256`;
   - E's sampler with cuts (−∞, ∞) on both sides at seed 25 is not bit-identical to `sur_train_rows` at seed 25 (D6,
     DS and D5);
   - `results/r6_shuf.json`'s `knn` record is missing, has k other than [20, 100] or seeds other than 0–4, lacks one
     of the variants "none", "S", "5d" or a finite value for any seed and k, or its settings' `r6_n` differs from N;
   - any kNN value of P, E or E<sub>D</sub> is non-finite;
   - an acceptance fraction of E or E<sub>D</sub> differs from its closed-form expectation by more than 0.005. A larger
     difference means the truncation is not the one described above. The expectations are recomputed at run time
     in full precision from the committed mixtures' Σmν marginals and stored; the 5-decimal values 0.95848 (DES) and
     0.99227 (CMB) are for display (1 exactly for E_D's CMB side).
2. Per variant: if |m<sub>v</sub> − P̄<sub>v</sub>| ≤ 2·s<sub>data,v</sub>/√5 (P is not clearly separated from the data's recorded mean, so the
   direction toward the data is not defined), "none (P within the data's scatter)"; otherwise "toward" if
   M<sub>v</sub> > 2σ_v, "away" if M<sub>v</sub> < −2σ_v, and "none" otherwise. For rule 3 both kinds of "none" count as "none". With
   the referee's two seeds the gaps |m<sub>v</sub> − P̄<sub>v</sub>| are about 0.12–0.21, against 2·s<sub>data,v</sub>/√5 of 0.025–0.044, so this
   condition is expected to pass (disclosed; not computed for seeds 27–29).
3. Label: all three "toward" gives **"the edge moves kNN n<sub>σ</sub> toward the data"**; all three "none" gives **"no
   movement"**; anything else gives **"mixed (D6: .., DS: .., D5: ..)"**. Numbers in the reported text are rounded to
   three decimals; the decisions use unrounded values.

Why these choices:
- **The factor 2** is the one used throughout R6-SHUF–R6-SHUF-KA2. With five paired seeds (4 degrees of freedom), ±2
  standard errors covers about 88% two-sided (about 94% for each one-sided direction). This is a pre-check, so the
  looser coverage is accepted rather than raising the factor to t₀.₉₇₅,₄ = 2.78.
- **Five seeds** match the data's record and keep the run short. The referee's two seeds suggest an unpaired seed scatter
  of 0.01–0.03; the smallest resolvable movement is ≳ 0.04–0.06,
  depending on variant (more for D6 at k = 20); that is a quarter or less of the 0.2–0.3σ gap.
- **"Toward" is required in all three variants** because the gap is in all three. D5 does not contain Σmν, so it can
  move only through the other five parameters' correlations with the removed Σmν tails (the DES mixture's linear R² of
  Σmν on the other five is 0.867). Its movement is expected to be small, and its sign is not predicted. The top label
  is therefore nearly unreachable, and "mixed" or "no movement" are the realistic outcomes. For D6 and DS we guess
  (not derived) that the direction is up, toward the data: cutting the Σmν tails narrows the DES side's Σmν spread
  relative to the origin's offset, and for DS it removes permuted rows that land on the far side of the origin.
- **The CMB side is cut at 0.06 only**, because the data's CMB chain stops there. E<sub>D</sub> isolates the DES edge, which the
  referee named as the likely mechanism.
- **The kNN estimator is uncalibrated** (section 2.8). That is acceptable here, because the same estimator is applied
  to the data and to both surrogates; the label is about relative movement, not about any n<sub>σ</sub>'s true value.

*Reading for T-068's flow part (stated now).*
- **"The edge moves kNN n<sub>σ</sub> toward the data":** the edge may be one of the reasons the surrogate differs from the
  data, so a
  flow known-answer test on E (ten seeds, R6-SHUF-KA2's method) is worth running, and its pre-registration will follow
  this one.
- **"No movement":** within this estimator's resolution, the Σmν edge is not what shortens the surrogate's difference.
  A flow test on E would mostly repeat R6-SHUF-KA2, and the gap needs another explanation: the rows' discreteness
  (R6-SHUF-KA2 referee point 4), or the smoothing of other features.
- **"Mixed" with at least one variant "toward":** the flow test on E is worth running, read only for the variants that
  moved toward the data. The next pre-registration will say which.
- **"Mixed" with no variant "toward"** (only "none" and "away"): no flow test on E.
The reading changes no earlier label and is not a statement about the flows' bias on the data.

*Reported, descriptive.*
- For every surrogate (P, E, E<sub>D</sub>), seed and variant: the kNN value at k = 20 and k = 100.
- For E and E<sub>D</sub>: the acceptance fraction per side and seed, next to its expectation.
- For every surrogate and variant: X̄<sub>v</sub> and s<sub>X,v</sub>; Δ<sub>v,k</sub>, M<sub>v</sub> with the paired and unpaired σ<sub>v</sub>, any overshoot, and the
  per-variant outcome; and the same quantities for E<sub>D</sub> against P.
- The data's m<sub>v</sub> and s<sub>data,v</sub>.
- φ<sub>kNN</sub> = (n₆ − n<sub>S</sub>)/(n₆ − n₅) at k = 100, from the five-seed means, for P, E, E<sub>D</sub> and the data; omitted, with the
  reason, if |n₆ − n₅| < 10⁻³ or a value is non-finite.
- The plain surrogate's values at seeds 25 and 26, next to the referee's.

*Expected outcome (stated now).* The truncation removes little mass (about 4% DES, 1% CMB), but it removes it where
(S) places DES's Σmν next to the origin. Our guess is a small upward movement in DS (n<sub>S</sub>) and D6, D5 within 2σ_v, and so
"mixed" (with DS and possibly D6 "toward") or "no movement", about equally likely. "Toward" in all three would be a
surprise.

*Runtime and code.*
- **Runtime:** kNN only, in the project venv, with no TensorFlow and no training. Three surrogates × five seeds × three
  variants make 45 kNN evaluations on 100,000 rows. This is estimated at about 10–40 min from the cost of a k = 101 tree
  query on 100,000 six-dimensional rows. One such call is timed in the offline tests and the time is recorded there.
  The run happens when no other study is running. No data is downloaded, and the chains are not read (the surrogate
  file replaces them).
- **PARAMS:**
  - `"r6_ka3_knn": False` (true only for the formal run; R1–R5 run as usual; R6–R6-SHUF-KA2 are read, not rerun);
  - `"r6_ka3_knn_seeds": [25, 26, 27, 28, 29]`, `"r6_ka3_knn_k": [20, 100]`, `"r6_ka3_knn_des_range": [0.06, 0.6]`,
    `"r6_ka3_knn_cmb_min": 0.06`, and `"r6_ka3_knn_accept_expected": {"des": 0.95848, "cmb": 0.99227}` with
    `"r6_ka3_knn_accept_tol": 0.005`;
  - existing PARAMS reused, not duplicated: `r6_ka2_file`, `r6_ka2_sha256`, `r6_ka2_seed_offsets` and `r6_n`;
  - a guard: `r6_ka3_knn` true is refused unless `r6_retrain`, `r6_nomnu_retrain`, `r6_shuf_retrain`, `r6_ka` and
    `r6_ka2` are all false;
  - the section 8 table gets rows for the new PARAMS.
- **Output:** `results/r6_ka3_knn.json`, and a key `r6_ka3_knn` in the run summary. Nothing else changes.
- **Checks before the formal run (offline tests):**
  - the rejection sampler keeps exactly N rows, all inside the cuts, in draw order;
  - with infinite cuts it reproduces `sur_rows`/`sur_train_rows` bit for bit;
  - the acceptance fraction follows the definition above, and its closed-form expectation is recomputed from the
    mixture marginals;
  - the guard works;
  - every label branch and rule 1 work on synthetic inputs, including an overshoot;
  - one 100,000-row `knn_nsigma_multi` call is timed.
- None of this code exists yet.

*What section 5 will report.* The label, with the per-variant outcomes, M<sub>v</sub> and σ<sub>v</sub>; the table described under
"Reported, descriptive", including φ<sub>kNN</sub>; the reading for T-068's flow part; and a sentence that the kNN estimator is
uncalibrated and that this pre-check changes no earlier label.

### 2.12 Addendum 2026-12-03: R6-SHUF-KA3-KNN2, the referee's test (e) before any flow test on the edge surrogate (T-068)

Written after R6-SHUF-KA3-KNN (section 2.11), its results (section 5) and its referee (section 6, points 1, 3 and 8),
before any of the computations below. It changes no earlier label, trains no flow, and is not a verdict on D26. **It
decides, by a rule fixed now, whether T-068's flow part (a known-answer test of φ on the edge surrogate) is run at
all.**

*Why.* R6-SHUF-KA3-KNN found the Σmν edge closing about a quarter of the kNN gap between the plain surrogate and the
data (D6 marginally "toward"), and its referee found the data's D6 kNN value strongly k-dependent (1.247 at k = 20,
1.527 at k = 100) while the surrogates are nearly flat in k. A likely reason is the data's row discreteness: the data's
rows are drawn with replacement from finite weighted chains (`flowshift.variant_difference`), so they repeat, and kNN
distances at small k fall on repeated points; the surrogates' rows are all distinct. The referee recommended, before
any flow test: about 20 seeds, k ∈ {20, 50, 100, 200}, and P and E matched to the data's discreteness.

*Seen before this addendum.* Everything in sections 5–7 and log.md, in particular `results/r6_shuf.json` (`knn`, seeds
0–4, k = 20 and 100) and `results/r6_ka3_knn.json` (P, E, E<sub>D</sub> at seeds 25–29). The referee's discreteness resampling
(rows repeated as in the chains) "did not reproduce the data's k pattern" (referee; computed outside the run; its
construction is not recorded). No kNN value at k = 50 or 200, none at seeds 30–49, and none on a
discreteness-matched surrogate has been computed by our code (the offline timing test uses seed 99).

*Samples* (N = `r6_n` = 100,000 rows per side and seed; variants D6, DS, D5 as in section 2.8):
- **Data**: the data's rows by `flowshift.variant_difference` from the cached chains (as R6-SHUF), seeds 0–19.
  *Check (a):* seeds 0–4 at k = 20 and 100 must reproduce `r6_shuf.json`'s `knn.per_seed` within 10⁻⁹, else the record
  is "not evaluable (data reproduction)". The recorded values were computed in the TensorFlow environment (numpy 2.5.5),
  this run uses the project venv (numpy 1.26.4); the rows are exact and a flip of a distance comparison would move n<sub>σ</sub>
  by about 10⁻⁵, but if check (a) fails the record is not evaluable and the TensorFlow environment is not reinstalled
  for this test.
- **P** and **E**: R6-SHUF-KA3-KNN's plain and edge surrogates (same code and streams), seeds 30–49.
- **Pd** and **Ed** (discreteness-matched): for each side, a finite pool of the chain's size is drawn from the
  surrogate (Pd: `sur_sample`; Ed: the same rejection-truncated sampler as E) and given the chain's own weight vector
  (the cached chain's weights, randomly permuted); the N rows are then drawn with replacement from the two pools by
  `flowshift.variant_difference`, exactly as the data's rows are drawn from the chains (the same DS permutation and D5
  column drop). Seeds 30–49; streams `default_rng(o + seed)` with offsets o = 12000 (DES pool), 13000 (CMB pool),
  14000 (weight permutations) and the data's offsets for the resampling. So Pd and Ed have the data's weight-induced multiplicity
  (an iid pool with the chain's weights permuted independently of position). They do not reproduce how weight
  correlates with position (small weights in the tails) or the near-duplicates of an autocorrelated chain, so a reading
  1 of "does not explain" leaves those open (gate 1). Each chain's Kish effective sample size is reported with the
  repeated-row fractions.
- kNN: `flowshift.knn_nsigma_multi` at k ∈ {20, 50, 100, 200} on every sample, seed and variant.

*Readouts.* For every sample and variant: the 20-seed mean and standard deviation per k; the k-slope
s = n(k = 20) − n(k = 200) per seed and its mean; the fraction of repeated rows (rows equal to an earlier row) for the
data and for Pd, Ed (P and E have none). Paired comparisons by seed index (Ed against Pd, E against P): Δ and its paired
standard error σ = s(Δ)/√20.

*Readings, fixed now (descriptive; the kNN estimator is uncalibrated, section 2.8).*
1. **Discreteness and the k pattern (D6).** "discreteness explains the data's k-dependence" if the data's mean D6
   slope lies within 2 combined standard errors of Pd's and more than 2 from P's; "discreteness does not explain it"
   if it is more than 2 from both; "undetermined" otherwise.
2. **The edge at matched discreteness**, per variant at k = 100: the gap G<sub>v</sub> = m<sub>v</sub>(data) − m<sub>v</sub>(Pd) and the movement
   M<sub>v</sub> = sign(G<sub>v</sub>)·(m<sub>v</sub>(Ed) − m<sub>v</sub>(Pd)) with paired σ<sub>v</sub>; the share closed c<sub>v</sub> = M<sub>v</sub> / |G<sub>v</sub>| (if |G<sub>v</sub>| > 2 combined
   standard errors; otherwise "no gap at matched discreteness").
3. **Decision on T-068's flow part (fixed now).** The flow test (on Ed, the discreteness-matched edge surrogate,
   because the flows train on resampled, discrete rows like the data's) is run only if, at k = 100, M<sub>v</sub> > 2σ_v **and**
   c<sub>v</sub> ≥ 0.5 for D6 and for DS (the edge closes at least half of the gap at the data's discreteness in the variants
   that φ's numerator uses). Otherwise the flow part is **not run**: T-068 closes with this test, and the flow
   part is recorded as not worth running, with the reason. "No gap at matched discreteness" in D6 and DS also closes it
   (then the gap of section 2.11 was discreteness, and a flow test on E would test nothing the data need).

*Expected (stated now).* Pd and Ed show a data-like k-slope (reading 1 "explains"), and at matched discreteness the
gap shrinks; the edge closes about a quarter of what remains (as at k = 100 in section 2.11), so the flow part is not
run. Running it would need the TensorFlow environment again (CLAUDE.local.md); the decision above is made first.

*Runtime and code.* kNN only, project venv, cache only (the chains are read from the cache as in R6-SHUF; nothing is
downloaded): 5 samples × 20 seeds × 3 variants = 300 `knn_nsigma_multi` calls with four k values, about 6–8 s each
(5.5 s for two k in section 2.11), about 30–40 min. *Measured at implementation (offline test, before any
run):* one call with four k values takes about 20 s, so the run takes about 100–110 min.
*Implementation choices fixed before any run:* Pd and Ed pools are converted to the chains' physical units
(center + scale·z, R6's column order, checked against the surrogate and `r6_shuf.json`) so they go through the data's
own code path; combined standard errors are √(se<sub>data</sub>² + se<sub>X</sub>²) of the seed-wise slopes (reading 1) and
√(s<sub>data</sub>²/n + s<sub>Pd</sub>²/n), unpaired (reading 2); "within 2" means ≤ 2 and "more than 2" means > 2; reading 3 runs the
flow part at c<sub>v</sub> = 0.5 exactly but not at M<sub>v</sub> = 2σ_v exactly; a non-finite kNN value makes the record "not evaluable"
(decision "not decided"); the reading-3 texts are "run the flow test on E" and "flow part not run: T-068 closes with
this test (the flow part is not worth running)", with the reason. A PARAMS switch `"r6_ka3_knn2": False` (true only for the formal
run, set back afterwards), `"r6_ka3_knn2_seeds_data": [0, 19]`, `"r6_ka3_knn2_seeds_sur": [30, 49]`,
`"r6_ka3_knn2_k": [20, 50, 100, 200]`, `"r6_ka3_knn2_offsets": [12000, 13000, 14000]`, `"r6_ka3_knn2_c_min": 0.5`;
the same guard as `r6_ka3_knn` (refused with any retrain or `r6_ka`/`r6_ka2`/`r6_ka3_knn` true). Output
`results/r6_ka3_knn2.json` and a key `r6_ka3_knn2` in the run summary. Offline tests: the discreteness-matched sampler
(pool sizes, weights, repetition), check (a) on synthetic records, every reading branch, the guard.

## 3. Data (with size estimate)

| Input | Source (service / URL) | Selection | Est. rows / size |
|---|---|---|---|
| DES Y6 3x2pt chain `32pt_wolensbin2_lin_lcdm_DV0723_R0723.txt` | `https://desdr-server.ncsa.illinois.edu/despublic/y6a2_files/y6_key/chains_release/`, via `ctx.http` with `max_bytes = PARAMS["max_bytes_32pt"]` (150 MiB) | whole file (user-approved one-off exception, 2026-11-15) | 144,252,036 bytes; of order 10⁵ rows (about 1 kB per row of ~40 columns) |
| CMB chain `fiducial_cmb_tp_external_R1006.txt` | same, via `ctx.http` (default cap) | whole file | 11,782,940 bytes; of order 10⁴–10⁵ rows |
| DES ξ± chain `12pt_wolensbin2_lin_lcdm_DV0723_R0723.txt` | same | whole file | 14,875,711 bytes; of order 10⁴–10⁵ rows |
| fallback only: `shear_nla_wolensbin2_lcdm_DV0723_R0723.txt` | same | only if the R1 mean test fails for `12pt_…` | 10,029,183 bytes |
| Published S8 summaries | papers (R5) | in `PARAMS` | – |

Total 170,910,687 bytes (163.0 MiB), or 180,939,870 bytes (172.6 MiB) with the fallback, under the
200 MiB study budget (charged also for cached reads). The 50 MB per-download cap is exceeded only for
the 3x2pt chain, by the user's explicit one-off consent (2026-11-15, recorded in `log.md`); the cap
for that call is `PARAMS["max_bytes_32pt"]` = 150 MiB, passed for that exact URL only. The files are
cached outside Dropbox and parsed in memory; only summaries go into `results/`. Not fetched: the
2x2pt chain (128 MB), the nonlinear-bias and wCDM chains (257 MB to 4.5 GB), the fixed-neutrino-mass
chain (76 MB), any KiDS, ACT, SPT or eROSITA product.

## 4. Method

1. **Step A** (section 2.0): fetch the chains, record formats and column maps, save
   `results/formats.json`. No statistic.
2. **Step B**, R1: weighted means; a weighted Gaussian KDE of S8 on a grid of 2,000 points between
   the weighted 0.01% and 99.99% quantiles (Scott's rule with the effective sample size); the
   shortest interval containing the mean and 68% of the KDE mass, and the equal-34% interval.
   Endpoints are grid points: each candidate lower end is a grid point at or below the mean, and its
   upper end is the first grid point at which the cumulative KDE mass (trapezoidal) reaches the lower
   end's value plus 0.68; the grid spacing (range/2,000) is far below the 0.003 tolerance.
3. **R2 estimator** (D26 eqs. 17–19), for p = S8 (1-D) and p = (S8, Ωm) (2-D):
   - draw N = 4,000,000 indices from each chain independently, with probability proportional to the
     weights, with replacement; Δp_i = p_DES,i − p_CMB,i are equally weighted samples of P(Δp)
     (eq. 17);
   - whiten: z = (Δp − mean) L with L the Cholesky factor of the inverse sample covariance of Δp
     (in 1-D, division by the standard deviation); the point Δp = 0 maps to z₀;
   - binned Gaussian kernel density estimate: histogram of z on a regular grid (8,000 cells in 1-D,
     1,024 × 1,024 in 2-D) spanning, on each axis, the sample quantiles 10⁻⁶ and 1 − 10⁻⁶ extended to
     include z₀, with a margin of five bandwidths; samples outside the grid count as below the
     threshold and their number is reported; the ratio of cell size to h is recorded and the run is
     flagged if it exceeds 1/3; smoothed with
     a Gaussian filter of width h = N^(−1/(d+4)) (Scott's rule in whitened units, d = dimension);
     the density at z₀ by linear interpolation of the smoothed grid;
   - Δ = fraction of the N samples lying in cells whose smoothed density is strictly above the
     density at z₀ (eq. 18 with the binned estimate in place of the normalizing flow); n_σ =
     √2 erf⁻¹(Δ) (eq. 19); if Δ = 1 exactly, n_σ is reported as a lower bound with Δ = 1 − 1/N;
   - five seeds (0–4); mean n<sub>σ</sub> and its standard deviation s; repeated with h × 0.5 and h × 2;
   - 1-D cross-check: P(Δp) by numerical convolution of the two weighted Gaussian KDEs of S8 (Scott's
     rule with each chain's effective sample size) on a common grid of spacing 10⁻⁴ covering the
     union of the two chains' weighted 0.01%–99.99% S8 ranges and their difference; Δ = mass of the
     grid points with density above the density at 0.
4. R3, R4 and R5 as in section 2.
5. Summaries only (means, intervals, n<sub>σ</sub> per seed and variant, effective sample sizes, row counts,
   column maps) go to `results/*.json`, each under 1 MB.

Systematics we cannot test here: DES's own systematics and blinding, the choice of CMB likelihoods,
the accuracy of D26's normalizing flows (only bounded through the tolerance), and the
interpretation step `gap_conv` (wiki 2.3).

## 5. Results

Run 2026-11-15 (`python -m astrolab run 008`, 71 s from cache). Step A downloaded 170,910,687 bytes
in three guarded fetches; all three chains are CosmoSIS Nautilus output with headers (3x2pt: 64
columns, 115,920 rows; CMB: 18, 36,000; ξ±: 39, 19,456) and were mapped by name; one dated
column-mapping amendment (section 2.0). Page: [`web/index.html`](web/index.html). Numbers are from
`results/*.json`.

**R1 (verdict per chain): all three reproduced.**

| Chain | weighted mean S8 (published) | shortest 68% interval around the mean (published) | ESS | verdict |
|---|---|---|---|---|
| CMB | 0.8357 (0.836) | [0.8229, 0.8481] ([0.823, 0.848]) | 10,401 | reproduced |
| DES Y6 3x2pt | 0.7893 (0.789) | [0.7777, 0.8019] ([0.777, 0.801]) | 10,472 | reproduced |
| DES Y6 ξ± | 0.7834 (0.783) | [0.7671, 0.8010] ([0.768, 0.802]) | 10,061 | reproduced |

The stored S8 columns agree with σ8 (Ωm/0.3)^0.5 to 1e-4 in every row. The 3x2pt mean Ωm is
0.3328 (published 0.333). Rows dropped: zero weight (CMB 8,309; 3x2pt 13,263; ξ± 403) and non-finite
values in the used columns (677; 226; 41), as is usual for Nautilus output. The ξ± chain passed, so the NLA
fallback was not downloaded.

**R2 (verdict): both reproduced.**

| Projection | n<sub>σ</sub> (5 seeds) | s | bandwidth ×0.5 / ×2 | D26 | tolerance 0.15 + 2s | verdict |
|---|---|---|---|---|---|---|
| S8 (1-D) | 2.674 | 0.0023 | 2.675 / 2.673 | 2.6 | 0.155 | reproduced |
| S8–Ωm (2-D) | 2.178 | 0.0112 | 2.191 / 2.172 | 2.2 | 0.172 | reproduced |

*Uncertainty (post hoc, referee):* s is the spread over resampling seeds only. A bootstrap over chain
rows (20 replicates) gives 2.679 ± 0.030 (1-D) and 2.189 ± 0.034 (2-D); with these the verdicts are
unchanged (|2.68 − 2.6| = 0.08 < 0.15 + 2 × 0.03).

- Prior support (Ωm and A<sub>s</sub>, from the `##` ranges): no weight of either chain lies outside the other
  chain's prior range; the test was performed and passed.
- Cross-checks (no verdict): 1-D numerical convolution 2.642 (biased low by about 0.03: the KDE
  bandwidth of each chain broadens P(Δp); not independent support for 2.6); Gaussian estimate with means 2.677,
  with KDE modes 2.652; truncation to the common sampled Ωm range drops no weight
  (1-D 2.676, 2-D 2.191). No bandwidth dependence and no grid flag.
- The 1-D value lies 0.07σ above D26's 2.6 (outside its rounding band [2.55, 2.65), within the
  registered allowance); this is about one bootstrap standard deviation (0.03). The three estimators
  share the same chains and draws, so their agreement does not locate the difference.

**R3 (descriptive).** DES ξ± against the CMB: 2.53σ in S8 and 2.18σ in S8–Ωm (s = 0.004, 0.005).

**R4 (exploration, no verdict).**
- Projection effects: shifting DES S8 up by +0.00204 (Table 9) gives 2.55σ; using D26's MAP
  (+0.004) gives 2.44σ. Both directions lower the difference, as expected.
- Algorithms on the same 1-D comparison: iso-density 2.674, equal-tail 2.670, Gaussian 2.677. The 1-D
  posteriors are close to Gaussian, so the choice of algorithm does not matter here.
- Threshold: both R2 numbers are below 3; the 1-D number would be at or above a threshold of 2.67
  or lower (a threshold of 2.5 would classify it as a difference; the MAP variant would sit at 2.44).
- Full space (Gaussian approximation, not a reproduction): over the six sampled parameters both
  chains share (A<sub>s</sub>, h, Σmν, n<sub>s</sub>, Ωb, Ωm), χ² = 6.45 for k = 6, n<sub>σ</sub> = 0.89; over the two
  data-constrained ones (A<sub>s</sub>, Ωm), n<sub>σ</sub> = 0.32. Both are far below D26's 1.8σ, and below our own
  2.18σ in the S8–Ωm plane. The Gaussian number depends on the parametrization (post hoc,
  `explore/referee_checks.py`): (S8, Ωm) 2.21σ, (A<sub>s</sub>, Ωm) 0.32σ; six parameters with S8 in place of
  A<sub>s</sub> 1.48σ, six plus S8 1.36σ, six plus σ12 1.26σ. S8 is a nonlinear combination of A<sub>s</sub> and Ωm, so
  the DES posterior is curved in the sampled parameters, and h, n<sub>s</sub>, Σmν and Ωb are largely
  prior-dominated in DES; a Gaussian in those coordinates dilutes the difference. This is why D26
  needs normalizing flows; no Gaussian number here is a test of D26's 1.8σ.

**R5 (descriptive).** Published S8 summaries against the same CMB chain (split normals with the
published means; not comparable with each paper's own significance):

| Probe | S8 | n<sub>σ</sub> vs CMB |
|---|---|---|
| ACT DR6 + Planck lensing + BAO | 0.831 ± 0.023 | 0.18 |
| KiDS-Legacy | 0.813 ± 0.018 | 1.04 |
| HSC Y3 3x2pt (Sugiyama+ 2023) | 0.775 (+0.043/−0.038) | 1.44 |
| eROSITA eRASS1 | 0.86 ± 0.01 | 1.51 |
| HSC Y3 shear (Dalal+ 2023) | 0.776 (+0.032/−0.033) | 1.71 |
| HSC Y3 (Zhang+ 2025) | 0.780 (+0.029/−0.030) | 1.74 |
| HSC Y3 shear (Li+ 2023) | 0.769 (+0.031/−0.034) | 1.93 |
| DES Y3 3x2pt | 0.776 ± 0.017 | 2.83 |
| KiDS-1000 cosmic shear | 0.759 (+0.024/−0.021) | 2.92 |
| KiDS-1000 3x2pt | 0.766 (+0.020/−0.014) | 3.14 |

If the central values are read as modes rather than means (KiDS-1000 and HSC 2023 may quote
modes; post hoc), KiDS-1000 3x2pt moves from 3.14σ to 2.93σ and KiDS-1000 shear from 2.92σ to
2.83σ; the others change by 0.1σ or less. Grouped as registered: the previous generation (DES Y3,
KiDS-1000, HSC Y3 2023) at 1.4–3.1σ from this CMB; the other current probes (KiDS-Legacy, HSC Y3
2025, ACT, eROSITA) at 0.2–1.7σ; DES Y6 3x2pt itself at 2.67σ in S8 (R2). Survey by survey, KiDS
moved a lot (2.9–3.1σ to 1.0σ), DES a little (2.83σ to 2.67σ), HSC hardly at all (1.4–1.9σ to
1.74σ). eROSITA lies above the CMB, the lensing probes below it.

**R6-FLOW (verdict, addendum 2026-11-16, section 2.6): not evaluable.** Run of 2026-11-18
(`python -m astrolab run 008`, 10,583 s; tensiometer 1.1.0, TensorFlow 2.21.0, legacy Keras; all
earlier results reproduce exactly, only timing and provenance fields changed). Numbers from
`results/r6.json`; every repetition converged, none was a lower bound; each training took
about 12.5 minutes (6-D) or 5 minutes (2-D).

| Case | n<sub>σ</sub> per seed | n̄ | s | reference |
|---|---|---|---|---|
| Known-answer gate (synthetic 6-D; seeds 10–12) | 2.374, 2.273, 2.541 | 2.396 | – | exact 2.371: mean within 0.10, each within 0.20, **passed** |
| **Main: (A<sub>s</sub>, h, Σmν, n<sub>s</sub>, Ωb, Ωm), seeds 0–4** | 1.857, 1.643, 1.719, 1.605, 1.669 | **1.699** | **0.098** | D26 1.8; Gaussian 0.887 |
| S8 in place of A<sub>s</sub> (seeds 0–2) | 1.749, 1.670, 1.722 | 1.714 | 0.041 | Gaussian 1.48 |
| (A<sub>s</sub>, Ωm) (seeds 0–2) | 0.396, 0.405, 0.401 | 0.401 | 0.004 | binned KDE, same run, 0.381; Gaussian 0.323 |
| (S8, Ωm) (seeds 0–2) | 2.158, 2.126, 2.144 | 2.143 | 0.016 | binned KDE (R2) 2.178 |
| 1-D flow in S8 | not run (amendment 2026-11-18) | – | – | binned KDE (R2) 2.674 |

- **Verdict.** Conditions (1)–(5) of section 2.6 do not apply: the R1 gate and the known-answer gate
  passed, all five repetitions converged with finite n<sub>σ</sub>, prior support passed (no weight of either
  chain outside the other's prior range for any of the six parameters), and no repetition is a lower
  bound. Condition (6) applies: s = 0.098 > 0.07, so R6 is **not evaluable**, and the band rule is not
  applied. No rerun with other settings, as registered.
- **Descriptive (not a verdict).** The five main-case values span 1.61–1.86σ around D26's single
  1.8σ; their mean, 1.70, lies 0.10 below it. Training noise is the limiting factor: one flow
  training moves n<sub>σ</sub> by about 0.1σ (s = 0.098 on the chains; the three gate values scatter by 0.13
  on the synthetic case), so a single flow number such as D26's 1.8σ carries a training uncertainty
  of about this size, which D26 does not quote.
- **Parametrization (descriptive).** Unlike the Gaussian approximation of R4 (0.89σ with A<sub>s</sub>,
  1.48σ with S8), the flow gives nearly the same value in both parametrizations (seeds 0–2: 1.740
  with A<sub>s</sub>, 1.714 with S8). On the two planes where both estimators exist, flow and binned KDE agree
  within 0.04σ ((A<sub>s</sub>, Ωm) 0.401 against 0.381; (S8, Ωm) 2.143 against 2.178).
- *Post hoc remark (2026-11-18, not a change of rule):* section 2.6 accepted a 10% chance of "not
  evaluable" if the true spread were 0.05; the observed spreads (s = 0.098 on the chains, s = 0.135
  over the three gate seeds) suggest a true spread of about 0.1, for which s > 0.07 is the likely
  outcome. The 0.07 threshold was set from the design runs without a measured spread; this is recorded, the label
  stands.

**Reading.** The public chains reproduce D26's inputs and its 1-D and 2-D differences: the numbers
behind the conclusion are reproduced. Whether 2.6–2.7σ is "no substantial evidence" is the interpretation
step `gap_conv` of the wiki's Lean analysis (a 3σ-as-evidence usage, not stated by D26); the numbers
show how close it is to that line (2.67σ, and 2.44–2.55σ under D26's own projection-effect estimates).
For DES the "easing" is small: the earlier DES Y3 result was 2.83σ from this CMB, the Y6 3x2pt
result 2.67σ. Most of the easing in R5 comes from KiDS.

- **Full space (R6, added 2026-11-18).** The flow estimate of the six-parameter difference is
  1.6–1.9σ over five trainings (mean 1.70), around D26's 1.8σ, but its training scatter (0.1σ)
  exceeds the registered stability limit, so R6 gives no verdict. The full-space number is not
  reproduced or refuted; it is bracketed.
- **Post hoc (referee, 2026-11-18; section 6): the full-space number may be mostly Σmν.** The CMB
  chain's Σmν sits against the shared prior edge at 0.06 eV (0.122 ± 0.056) while DES is
  prior-dominated (0.384 ± 0.147); Σmν alone gives a 1-D difference of 1.74σ, the other five
  parameters 0.21–0.89σ each (`explore/referee_r6_marginals.py`). If the 6-D number is carried by this prior-edge direction, D26's 1.8σ
  (and our 1.6–1.9σ) would say little about a disagreement in the data-constrained directions,
  where the flow gives 0.40σ for (A<sub>s</sub>, Ωm). A 1-D marginal does not decide the 6-D number; the
  pre-registered test is T-040 (a 5-D flow without Σmν).

**R6-NOMNU (addendum 2026-11-18, section 2.7, T-040): the full-space shift is mainly the Σmν
direction.** Run of 2026-11-18 (`python -m astrolab run 008`, 7,098 s; R1–R5 unchanged; R6 reused from
the recorded `results/r6.json`, checks passed, not retrained; numbers in `results/r6_nomnu.json`).

| Run | n<sub>σ</sub> per seed | n̄ | s | Outcome |
|---|---|---|---|---|
| (a) 5-D gate, default (seeds 10–12) | 2.401, 2.331, 2.452 | 2.395 | – | exact 2.386: **passed** |
| (b) 5-D chains (A<sub>s</sub>, h, n<sub>s</sub>, Ωb, Ωm), default (seeds 0–4) | 0.478, 0.551, 0.518, 0.576, 0.494 | **0.524** | 0.040 | I = [0.488, 0.560] ⊂ (−∞, 1.00] |
| R6, 6-D chains, default (recorded) | 1.857, 1.643, 1.719, 1.605, 1.669 | 1.699 | 0.098 | – |
| (c) 5-D gate, `pop_size = 1` | 2.253, 2.215, 2.328 | 2.265 | – | exact 2.386: failed (mean 0.12 low; reported only) |
| (c) 6-D gate, `pop_size = 1` | 2.372, 2.376, 2.529 | 2.425 | – | exact 2.371: passed (reported only) |
| (d) 5-D chains, `pop_size = 1` | 0.408, 0.464, 0.509, 0.479, 0.434 | 0.459 | 0.039 | – |
| (d) 6-D chains, `pop_size = 1` | 1.803, 1.823, 1.655, 1.832, 1.626 | 1.748 | 0.099 | – |

- **Label (pre-registered, rule 5): "the full-space shift is mainly the Σmν direction".** Rules 1–4
  do not apply (R1 and the 5-D gate pass; every repetition finite and converged; no lower bound;
  s₅ = 0.040 ≤ 0.15). Flag (rule 6): s₅ ≤ 0.07. Paired per seed, n₆ − n₅ = 1.38, 1.09, 1.20, 1.03,
  1.17 (mean 1.17).
- **What it means.** Without Σmν the DES − CMB difference in the other five parameters is about 0.5σ;
  with the pre-registered mapping that is an effective χ² of 3.65 against 10.97 for 1.699σ in 6-D,
  so about two thirds of the full-space difference goes with Σmν, the direction in which the CMB
  chain sits against the 0.06 eV prior edge. D26's full-space 1.8σ (and R6's 1.6–1.9σ) therefore
  mostly goes with Σmν; in the other five parameters the difference is about 0.5σ (h, n<sub>s</sub> and Ωb are
  themselves largely prior-dominated in DES; in the data-constrained pair (A<sub>s</sub>, Ωm) the R6 flow gives
  0.40σ). Section 2.7 had both predictions on record: the
  marginals and the (A<sub>s</sub>, Ωm) flow pointed low; the Gaussian χ² bookkeeping (1.41σ if Σmν carried
  only its 1-D share) pointed higher. The outcome lies below the lower band edge (1.00) and far below the
  bookkeeping's 1.41σ, so the bookkeeping's independence assumption does not hold here.
- **`pop_size` comparison (descriptive, no label).** Training time per flow falls from about 670–
  705 s (5-D) and 746–759 s (6-D, R6) to 71–83 s. Spread: variance ratios 1.05 (5-D) and 1.03 (6-D), "no detectable difference in
  spread with five repetitions" in both. Means: 5-D "means differ" (n̄ 0.459 against 0.524; the
  difference 0.065 exceeds the heuristic threshold 0.050; paired per-seed differences −0.070,
  −0.087, −0.009, −0.097, −0.060); 6-D "means do not differ by the heuristic" (1.748 against 1.699;
  threshold 0.124). The `pop_size = 1` 5-D gate is 0.12 low against its exact value, outside R6's
  tolerance, so with one population the flow underestimates the known-answer case in 5-D; the
  restarts of the default appear to help there (three gate seeds and five paired chain seeds). Neither run changes the label.
- **Post hoc (referee, 2026-11-18; section 6): Σmν together with its correlations, and partly the
  prior.** The label stands, but "the Σmν direction" is narrower than what the checks show. In the
  Gaussian approximation Σmν adds a conditional χ² of 4.35 given the other five, more than its
  marginal 2.74. A k-nearest-neighbour (kNN) density estimate of the 6-D difference gives 1.27/1.57σ
  (k = 20/100) on the real chains, 0.78/0.80σ with DES's Σmν column shuffled (its marginal kept, its
  correlations with the other parameters broken) and 0.69/0.61σ with DES's Σmν drawn from the uniform
  prior [0.06, 0.6] eV. So most of what Σmν adds to the 6-D number comes from it jointly with its DES correlations
  (probably the A<sub>s</sub>–Σmν degeneracy; an inference), and the near-equality of the 1-D Σmν value
  (1.74σ) and the 6-D flow value (1.70σ) is largely a coincidence (an inference). DES's Σmν is close
  to its prior (0.384 ± 0.147, against the prior's 0.330 ± 0.156); with DES's Σmν replaced by the prior the 1-D
  difference is still 1.05σ, i.e. about 1σ of the 1-D "shift" is the CMB chain at the prior edge
  against the DES prior. Shuffling keeps that placement but still removes most of what Σmν adds over the 5-D value (about
  70% at k = 20 and 100), so the placement is the smaller part and the correlations the larger. The 5-D value (0.52σ; kNN
  0.56/0.47σ, Gaussian 0.21σ) is therefore less affected by the Σmν prior edge; it is not a
  data-constrained number either (h, n<sub>s</sub> and Ωb are largely prior-dominated in DES; (A<sub>s</sub>, Ωm) 0.40σ). Dropping Σmν here means
  marginalising over it; conditioning on a fixed Σmν (DES's fixed-mass chain, 76 MB, above the
  50 MB per-download cap) would answer a different question and is not done. A pre-registered
  shuffle and prior-replacement check is registered as T-044.

**R6-SHUF (addendum 2026-11-19, section 2.8, T-044): what Σmν adds is mainly through its
correlations with the other DES parameters.** Run of 2026-11-20 (`python -m astrolab run 008`,
04:13–08:18, 14,707 s against the estimated 4.0 h; no other study run on the machine; R1–R5
unchanged; R6 and R6-NOMNU read from their recorded files, checks passed, not retrained; numbers in
`results/r6_shuf.json`). Each flow training took 754–776 s, except the first gate training (523 s).

| Run | n<sub>σ</sub> per seed | n̄ | s | Outcome |
|---|---|---|---|---|
| Low-shift gate, 6-D synthetic (seeds 10–12) | 0.839, 0.689, 0.969 | 0.832 | – | exact 0.8601: **passed** (mean 0.028 low; largest single deviation 0.171, seed 11) |
| (S) DES Σmν shuffled (seeds 0–4) | 0.914, 0.949, 0.862, 0.893, 0.929 | **0.909** | 0.033 | – |
| (P) DES Σmν from the prior | 0.526, 0.617, 0.497, 0.528, 0.594 | 0.552 | 0.051 | – |
| (SS) both chains' Σmν shuffled (descriptive) | 0.907, 0.918, 0.841, 0.919, 0.962 | 0.909 | 0.044 | – |
| R6, 6-D (recorded) | 1.857, 1.643, 1.719, 1.605, 1.669 | 1.699 | 0.098 | – |
| R6-NOMNU, 5-D (recorded) | 0.478, 0.551, 0.518, 0.576, 0.494 | 0.524 | 0.040 | – |
| Determinism check (R6 seed 0 through the new draw path) | 1.857 | – | – | recorded 1.8569; difference 0.000 |

- **Label (pre-registered, rule 6): "what Σmν adds is mainly through its correlations with the other
  DES parameters".** Rules 1–5 do not apply: R1 passes; the versions and flow settings equal both
  recorded files; the low-shift gate passes; every (S) and (P) repetition is finite, converged and not
  a lower bound; E<sub>k</sub> = 1.379, 1.091, 1.201, 1.029, 1.174 (all > 0.20); s<sub>φ</sub> = 0.037 ≤ 0.30. φ<sub>k</sub> =
  0.684, 0.636, 0.714, 0.692, 0.630; φ̄ = 0.671, I<sub>φ</sub> = [0.638, 0.704] ⊂ [0.60, ∞). No flag (the
  determinism difference is 0.000 ≤ 0.02: R6 seed 0 is reproduced exactly; the other seeds and
  R6-NOMNU use the same draw path, which a unit test checks).
- **The rest of the split (descriptive).** ψ̄ = 0.306 (s 0.029; 0.28–0.35 per seed) and ρ̄ = 0.023
  (s 0.055; −0.047 to 0.085). On the χ² scale φ<sub>χ</sub>² = 0.601 (0.56–0.64). Read in the registered order
  (shuffle, then prior; the split is not unique): of the 1.17σ that Σmν adds over the 5-D value, about
  two thirds goes when DES's Σmν is decoupled from DES's other parameters, about a third when DES's
  own Σmν marginal is then replaced by the prior, and almost nothing remains: with DES's Σmν at its
  prior the 6-D value (0.552) is within 0.03σ of the 5-D value (0.524).
- **(SS) agrees with (S)** (0.909 both; paired per-seed differences −0.031 to +0.034): shuffling the CMB
  chain's Σmν as well changes nothing visible (descriptive).
- **What it means.** Section 6 found that DES's Σmν against the CMB, with DES's Σmν drawn from the
  prior, still differs by 1.05σ in 1-D, because the CMB chain sits at the 0.06 eV prior edge. In six
  dimensions, what remains with DES's Σmν at its prior is only about 0.03σ over the 5-D value
  (n̄<sub>P</sub> − n̄₅ = 0.029σ; ρ̄ = 0.023 of E).
  ρ̄ lumps together the CMB chain's Σmν against the prior, the sixth dimension itself and any residual,
  and does not separate them; nothing in it is of the size of the 1-D 1.05σ (a reading of ρ̄; n<sub>P</sub> and
  n₅ are not gated). By the registered label (near the edge of the gates' calibration; see the post
  hoc item below), what Σmν adds to the full-space number comes mostly from how DES's Σmν co-varies with its other parameters (which
  parameters is not tested here; the referee's A<sub>s</sub>–Σmν degeneracy remains an inference), and about a
  third from DES's Σmν marginal (0.384 ± 0.147) differing from its prior (0.330 ± 0.156). Combined
  with R6-NOMNU: the 5-D value without Σmν is about 0.5σ, and the 6-D value (R6 1.6–1.9σ, around D26's
  1.8σ) exceeds it by E ≈ 1.17σ, of which about two thirds goes with DES's own Σmν correlations and
  a small remainder (ρ̄) is left once DES's Σmν is at its prior. Section 2.8 expected this label from the kNN numbers
  (φ ≈ 0.68/0.70); its expected ψ (0.13/0.17) and ρ (0.19/0.13) were not borne out.
- **kNN, descriptive (not calibrated, section 2.8).** Means over the five seeds, k = 20/100: real
  1.247/1.527, (S) 0.917/0.871, (P) 0.699/0.538, (SS) 0.946/0.869, 5-D 0.533/0.501. From these means
  φ would be 0.46 at k = 20 and 0.64 at k = 100. Per seed, φ is 0.58–0.70 at k = 100 (in line with
  the flows) but 0.12–0.89 at k = 20, where the real-chain value scatters from 1.07 to 1.43 between
  seeds. So kNN at k = 100 agrees with the flow label and kNN at k = 20 does not; section 2.8's kNN
  expectation (φ ≈ 0.68 at k = 20) rested on one seed. The kNN values are not used for the label.
- **Limits.** The low-shift gate checks one point (0.86) in 6-D, on a synthetic distribution; it
  passes, but one of its three trainings was 0.17 low, so a single flow training at this level may
  be off by up to about 0.2σ (from three trainings; an inference). n<sub>S</sub> (0.91) is close to the gated point and n₆ (1.70) lies between it
  and R6's gate (2.371); n₅ (0.52, 5-D) and n<sub>P</sub> (0.55) lie below both, where R6's design notes found
  flows biased high, and are not gated. A high bias in n₅ shrinks E and raises φ; a high bias in n<sub>P</sub>
  raises ρ and lowers ψ, not φ. The seed scatter s<sub>φ</sub> excludes the chains' own finite-sample noise;
  section 2.8's band allows for about 0.035 of it, and I<sub>φ</sub>'s lower end is 0.038 above 0.60.
- **Post hoc (referee, 2026-11-20; section 6): the label is robust to training scatter but sits near
  the edge of what the gates certify.** s<sub>φ</sub> (0.037, against the 0.12 expected in section 2.8) is
  small partly by construction: n<sub>S</sub> and n₅ vary little between seeds, and φ moves by only about 0.28
  per unit of n₆, the noisiest input. The gates bound a mean bias only to about ±0.1σ. Correcting
  each input by its own gate's mean offset (n₆ by R6's gate, +0.025; n₅ by the 5-D gate, +0.009; n<sub>S</sub>
  by the low-shift gate, −0.028) gives φ̄ = 0.635 and I<sub>φ</sub> = [0.601, 0.669], still above 0.60 but by
  0.001 (our recomputation; a post hoc check, not a rule, and the gate offsets are themselves noisy:
  the low-shift gate's three trainings scatter by s = 0.14). If n<sub>S</sub> were biased low by about 0.045σ
  relative to n₆ (the low-shift gate reads 0.028 low), or n₅ biased high by about 0.075σ (the
  direction R6's design notes found for flows at small shifts), the label would become "between". Shuffling replaces the joint
  distribution of Σmν and the other DES parameters by the product of their marginals, so φ measures
  what that change does to the difference; it does not show which DES parameters carry the
  correlation, or whether DES's low-Σmν region moves them away from the CMB. A known-answer test of φ
  itself and a check of DES's conditional means in Σmν bins are registered as T-047.

**Conditional means in Σmν bins (exploration, post hoc, 2026-11-20, T-047 first part; no flow).**
Script `explore/t047_conditional_means.py` (cache only, about a minute, single-threaded). Both
chains are binned in Σmν at the DES chain's weighted quintiles (edges 0.239, 0.359, 0.452, 0.529 eV;
outer bins open); in each bin the weighted mean and standard deviation of each other parameter are
compared, offset = (DES − CMB) / √(σ<sub>DES</sub>² + σ<sub>CMB</sub>²) of the conditional distributions, and the 2-D
offset in (A<sub>s</sub>, Ωm) uses the summed conditional covariances (Gaussian approximation, χ² with 2
degrees of freedom expressed as a two-sided n<sub>σ</sub>).

| Σmν bin (eV) | CMB weight (ESS) | Ωm | h | Ωb | n<sub>s</sub> | A<sub>s</sub> | (A<sub>s</sub>, Ωm) 2-D |
|---|---|---|---|---|---|---|---|
| < 0.239 | 0.953 (9,882) | −0.21 | +0.01 | −0.54 | −0.56 | −0.67 | 0.33 |
| 0.239–0.359 | 0.044 (474) | −0.78 | +0.32 | −0.88 | −0.40 | −0.75 | 0.78 |
| 0.359–0.452 | 0.003 (38) | −1.07 | +0.57 | −1.13 | −0.26 | −0.81 | 1.05 |
| 0.452–0.529 | 0.001 (23) | −1.30 | +0.77 | −1.24 | −0.20 | −0.99 | 1.37 |
| ≥ 0.529 | 0.000 (13) | −1.53 | +0.99 | −1.41 | −0.26 | −1.24 | 1.80 |
| marginal (no binning) | – | +0.34 | +0.10 | −0.56 | −0.45 | −0.75 | 0.32 |

Each DES bin holds 0.20 of the weight (effective sample size, ESS, 1,862–2,393). Linear ties of Σmν
to the other five parameters, DES / CMB: multiple R² 0.867 / 0.926; partial correlations Ωm
+0.93 / −0.80, h +0.92 / −0.73, Ωb −0.86 / +0.79, n<sub>s</sub> +0.39 / +0.30, A<sub>s</sub> +0.78 / +0.09; pairwise
correlations Ωm +0.39 / +0.76, h +0.06 / −0.80, Ωb +0.00 / +0.83, n<sub>s</sub> +0.05 / −0.18, A<sub>s</sub>
−0.07 / +0.18.

- **Reading (descriptive).** In the DES chain a linear regression of Σmν on all five other
  parameters has R² = 0.87, with large partial correlations (conditional linear associations) with
  Ωm, h, Ωb and A<sub>s</sub>, although the pairwise correlations are small except with Ωm (+0.39). So the
  pairwise correlations do not describe Σmν's linear ties, and shuffling DES's Σmν breaks a joint
  relation with the other parameters rather than one pair; which parameters matter for φ is not
  shown. In the lowest Σmν bin, where 95% of the CMB weight lies, the conditional mean offsets of Ωm
  and A<sub>s</sub> and the Gaussian 2-D (A<sub>s</sub>, Ωm) offset are similar to, or smaller than, their marginal
  counterparts (Ωm −0.21 against +0.34; A<sub>s</sub> −0.67 against −0.75; in raw units Ωm −0.0048 against
  +0.0092, A<sub>s</sub> −0.126 against −0.138 in 10⁻⁹; 2-D 0.33σ against 0.32σ). This compares means and a
  Gaussian summary, not the full conditional distributions, and says nothing causal. The Ωm, h, Ωb,
  A<sub>s</sub> and 2-D offsets grow in size with Σmν (n<sub>s</sub> does not). Across the bins the CMB's conditional means of Ωm, h and Ωb change more than
  DES's (Ωm: CMB 0.322 → 0.384, DES 0.318 → 0.344; h: 0.668 → 0.625 against 0.669 → 0.680; Ωb:
  0.0503 → 0.0572 against about 0.0458 throughout); for A<sub>s</sub> both change (DES 1.993 → 1.949, CMB
  2.119 → 2.170). That the CMB's shifts follow its geometric degeneracy is an interpretation, not
  measured here. Above 0.36 eV the offsets compare DES with a CMB tail of ESS 13–38, so those rows
  are poorly determined. The sign change of the Ωm offset between the bins and the marginal is a
  mixture effect: the CMB weight sits in the lowest bin, the DES weight is spread over all five.
- **Limits.** Conditional means and covariances, per parameter and for one pair, not the 6-D
  difference; φ (a 6-D, partly non-linear quantity) cannot be read off them, and these numbers are
  not a check of φ = 0.67. One binning (quintiles of DES); no error bars (the ESS per bin is given).
  Bin offsets use conditional standard deviations and the marginal row marginal ones (the low-bin
  comparison holds in raw units too, above). The known-answer test of φ (T-047's flow part) needs a
  TensorFlow environment, which was removed after T-044 and is reinstalled only with the user's
  consent. Exploration output was deleted after these numbers were copied.

**R6-SHUF-KA (addendum 2026-11-22, section 2.9, T-047 flow part): no bias of φ detected (I<sub>b</sub> = [−0.006, 0.045]);
qualifier: R6-SHUF's label holds after the known-answer correction.** Run of 2026-11-22 (`python -m astrolab run
008` with `r6_ka` true, set back to false afterwards; 04:44–09:58, 18,812 s against the estimated 6.0–6.7 h; no other
study run on the machine; R1–R5 unchanged; R6, R6-NOMNU and R6-SHUF read from their recorded files, not retrained;
numbers in `results/r6_ka.json`). Each flow training took 421–1,214 s.

| Variant | exact (recomputed) | n̂ per seed (k = 15–24) | mean offset n̄ − exact | s |
|---|---|---|---|---|
| D6 (6-D) | 1.8087 | 1.726, 1.632, 1.742, 1.712, 1.713, 1.794, 1.753, 1.704, 1.734, 1.851 | −0.073 | 0.058 |
| DS (u permuted) | 0.9263 | 0.793, 0.706, 0.872, 0.803, 0.880, 0.853, 0.798, 0.836, 0.790, 0.771 | −0.116 | 0.052 |
| D5 (u dropped) | 0.3652 | 0.268, 0.270, 0.229, 0.331, 0.289, 0.296, 0.337, 0.229, 0.183, 0.244 | −0.098 | 0.048 |

- **Label (pre-registered, rule 4): "no bias of φ detected (I<sub>b</sub> = [−0.006, 0.045])".** Rules 1–3 do not apply: the
  recomputed exact values (1.80867, 0.92631, 0.36518; φ<sub>exact</sub> = 0.61127) are within 3·10⁻⁵ of the registered ones; the
  versions and flow settings equal those in `results/r6.json` and `results/r6_shuf.json`; R6-SHUF's record carries its
  label; all 30 trainings are finite, converged and not lower bounds; Ê<sub>k</sub> = 1.362–1.606 (all > 0.20); s<sub>b</sub> = 0.040 ≤
  0.30. φ̂<sub>k</sub> = 0.640, 0.680, 0.575, 0.658, 0.585, 0.628, 0.675, 0.589, 0.609, 0.672; b̄ = +0.020, s<sub>b</sub> = 0.040, I<sub>b</sub> =
  b̄ ± 0.025 = [−0.006, 0.045], which contains 0.
- **Qualifier (pre-registered): "R6-SHUF's label holds after the known-answer correction".** w = 2√(0.0366²/5 +
  0.0400²/10) = 0.041; I<sub>φ,corr</sub> = (0.6712 − 0.0197) ± 0.041 = [0.610, 0.693] ⊂ [0.60, ∞). The "test too noisy" branch
  does not arise (φ̄<sub>R6</sub> − w = 0.630 ≥ 0.60). The lower end is 0.010 above 0.60.
- **Against the expected outcome (section 2.9).** The label is the guessed one and the qualifier one of the two
  guessed. The test was less noisy than expected (s<sub>b</sub> = 0.040 against about 0.10) because each variant's n̂ scattered by
  only about 0.05 per seed (s = 0.058, 0.052, 0.048), against the 0.13 seen on the 6-D synthetic gates; the offsets are
  nearly uncorrelated between variants (r ≤ 0.26), so this is not a cancellation within a seed. The expected sign was not
  borne out: section 2.9 expected flows biased high at small n<sub>σ</sub> (a negative b); here all three variants read low, and
  b̄ is a small residual (+0.020, not significant) of offsets of −0.07 to −0.12σ that largely cancel in the ratio
  (linearised: 0.27·δ₆ − 0.69·δ<sub>S</sub> + 0.42·δ₅ = +0.020).
- **Limits (as stated in section 2.9, and the referee's points 1–3, section 6).** One synthetic family near φ = 0.61, not
  the chains; its n₆, n<sub>S</sub> and n₅ (1.81, 0.93, 0.37) differ from the data's (1.70, 0.91, 0.52), so the n₅ end in
  particular is not matched; DS breaks all of u's correlations, while R6-SHUF's (S) keeps the CMB chain's; u is coupled
  to the curved pair through one latent variable. The bias of φ is transferred to the data, not measured on it. The
  mean offsets of the individual n<sub>σ</sub> (each about 4–7 standard errors of the mean over the ten seeds from 0) are a finding about this family (post hoc,
  descriptive): the flows underestimate each n<sub>σ</sub> here, unlike R6's gates (offsets n₆ +0.025, n₅ +0.009, n<sub>S</sub> −0.028), so the
  per-variant bias depends on the distribution, and b̄ ≈ 0 rests on its cancellation between variants on this family.
  Post hoc margins (not rules): with b̄ scaled by the ratio of the gaps (the family's exact n₆ − n₅ = 1.44 over the data's Ē = 1.17) and w unchanged the
  corrected lower end is 0.606 (0.602 if s<sub>b</sub> is scaled too); with a t quantile (9 degrees of freedom) in place of 2
  it is 0.605; all stay above 0.60, the last two only just. If the data's offsets
  followed the gates' pattern instead, the correction would differ by an amount of the size of the margin; a known-answer
  test on a surrogate of the data's own difference is registered as T-063.

**R6-SHUF-KA2 (addendum 2026-11-24, section 2.10, T-063): flows underestimate φ on the surrogate (bias −0.052);
qualifier: R6-SHUF's label holds after the surrogate correction; comparison: the bias of φ differs between the family
and the surrogate (Δb = −0.071).** Run of 2026-11-24 (`python -m astrolab run 008` with `r6_ka2` true, set back to
false afterwards; 16:05–20:39, 16,409 s against the estimated 5–6.5 h; no other study run on the machine; R1–R5
unchanged (their files differ only in line endings); R6, R6-NOMNU, R6-SHUF and R6-SHUF-KA read from their recorded
files, not retrained; numbers in `results/r6_ka2.json`). Each flow training took 449–597 s.

| Variant | exact (recomputed, surrogate) | n̂ per seed (k = 25–34) | mean offset n̄ − exact | s | flows on the data |
|---|---|---|---|---|---|
| D6 (6-D) | 1.3768 | 1.295, 1.387, 1.446, 1.500, 1.426, 1.465, 1.401, 1.346, 1.415, 1.407 | +0.032 | 0.058 | 1.699 |
| DS (DES Σmν permuted) | 0.6678 | 0.724, 0.697, 0.763, 0.727, 0.694, 0.755, 0.706, 0.735, 0.720, 0.744 | +0.059 | 0.023 | 0.909 |
| D5 (Σmν dropped) | 0.3341 | 0.301, 0.299, 0.326, 0.328, 0.331, 0.358, 0.363, 0.303, 0.314, 0.315 | −0.010 | 0.022 | 0.524 |

- **Label (pre-registered, rule 4): "flows underestimate φ on the surrogate (bias -0.052)".** Rules 1–3 do not apply:
  the surrogate file's hash is the registered one; the recomputed exact values (1.37677, 0.66778, 0.33414;
  φ<sub>exact</sub> = 0.68000) are within 5·10⁻⁵ of the registered ones; the versions and flow settings equal those in
  `results/r6.json` and `results/r6_shuf.json` (and `results/r6_ka.json`'s); R6-SHUF's record carries its label; all 30
  trainings are finite, converged and not lower bounds; Ê<sub>k</sub> = 0.994–1.172 (all > 0.20); s<sub>b</sub> = 0.033 ≤ 0.30.
  φ̂<sub>k</sub> = 0.574, 0.635, 0.610, 0.660, 0.669, 0.642, 0.670, 0.586, 0.631, 0.607; b̄ = −0.052, s<sub>b</sub> = 0.033,
  I<sub>b</sub> = b̄ ± 0.021 = [−0.073, −0.031] ⊂ (−∞, 0). With t₀.₉₇₅,₉ = 2.26 (descriptive): [−0.076, −0.028].
- **Qualifier (pre-registered): "R6-SHUF's label holds after the surrogate correction".** w = 2√(0.0366²/5 +
  0.0334²/10) = 0.039; I<sub>φ,corr</sub> = (0.6712 + 0.0517) ± 0.039 = [0.684, 0.762] ⊂ [0.60, ∞). The "test too noisy"
  branch does not arise (φ̄<sub>R6</sub> − w = 0.632 ≥ 0.60). R6-SHUF-KA's qualifier (corrected interval [0.610, 0.693]) stays
  as recorded; neither supersedes the other.
- **Comparison with R6-SHUF-KA (pre-registered): "the bias of φ differs between the family and the surrogate
  (Δb = -0.071)".** Δb = −0.0517 − 0.0197 = −0.0714, σ<sub>Δ</sub> = √(0.0334²/10 + 0.0400²/10) = 0.0165; |Δb| = 4.3 σ<sub>Δ</sub> > 2 σ<sub>Δ</sub>.
- **Against the expected outcome (section 2.10).** Neither guessed label occurred: section 2.10 guessed "no bias
  detected" or "flows overestimate φ" with b̄ of a few hundredths (its linearised estimates positive); b̄ is negative. The qualifier is the
  guessed "holds"; the comparison is not the guessed "no difference detected". s<sub>b</sub> = 0.033 is a little below the
  expected 0.04–0.06. The mean offsets are n₆ +0.032 (s 0.058), n<sub>S</sub> +0.059 (s 0.023) and n₅ −0.010 (s 0.022), against
  the family's −0.073, −0.116 and −0.098: here the flows read n<sub>S</sub> high, there all three low. Linearised at the
  surrogate's exact point (∂φ/∂n₆ = 0.307, ∂φ/∂n<sub>S</sub> = −0.959, ∂φ/∂n₅ = 0.652) the contributions are +0.010, −0.056 and
  −0.007 (sum −0.053), so b̄ comes almost entirely from n<sub>S</sub> (its mean offset is 7.9 standard errors of the mean from 0;
  descriptive, our computation). The per-seed offsets of n₆ and n₅ are correlated (r = 0.56; 0.24 and 0.11 with n<sub>S</sub>),
  as expected for paired rows; φ̂<sub>k</sub> is computed per seed.
- **How close the surrogate is to the data.** The surrogate's exact values (1.38, 0.67, 0.33) are below the flows'
  values on the data (1.70, 0.91, 0.52), as section 2.10 stated before the run. The referee's flow-free check (kNN,
  the study's own estimator, on surrogate training rows of seeds 25 and 26, k = 20 and 100; not repeated by us) gives
  n₆ 1.31–1.38, n<sub>S</sub> 0.72–0.84, n₅ 0.18–0.40, against 1.51–1.57, 0.80–0.91 and 0.47–0.54 for kNN on the data
  (`results/r6_shuf.json`, k = 100; our check). So for n<sub>S</sub> and n₅ the gap is mostly in the distribution itself (the
  mixture smooths the chains); for n₆ about half of it is (kNN on the data 1.51–1.57 against the flows' 1.70; the kNN
  estimator is uncalibrated). The bias is measured about 0.2–0.3σ away from the data's operating point. This partly
  answers, post hoc and by a descriptive estimator, the question section 2.10 left open.
- **Reading (post hoc, 2026-11-24, after the referee; not a label).** The two known-answer tests disagree (b̄ = +0.020
  on the family, −0.052 on the surrogate; 4.3σ_Δ), so the flows' bias of φ depends on the distribution by 0.05–0.07,
  more than the qualifiers' half-widths (w = 0.039 and 0.041). Neither test measures the bias on the data, and the two
  do not bound it: for the data it is not determined to better than about ±0.05–0.07. R6-SHUF's label holds under both
  measured corrections (lower ends 0.610 and 0.684; uncorrected φ̄<sub>R6</sub> − w = 0.632 with this test's w). It would be
  lost (lower end below 0.60) only if the flows overestimated φ on the data by more than φ̄<sub>R6</sub> − w − 0.60 = +0.032
  (+0.030 with R6-SHUF-KA's w = 0.041), that is 0.012 (0.010) more than the family's b̄. Treating the two tests as two
  draws of the data's bias (the referee's illustration: mean −0.016, standard deviation 0.051), the corrected φ is
  0.687 with an interval of about [0.581, 0.793] (our computation: ±2√(0.051² + s<sub>φ,R6</sub>²/5), the two-draw spread
  combined with R6-SHUF's seed scatter, s<sub>φ,R6</sub> = 0.0366), which would read "not decided". The pre-registered
  label, qualifier and comparison stand as recorded; this reading is reported beside them. A test on a surrogate that
  keeps the data's hard Σmν prior edge is registered as T-068.

**R6-SHUF-KA3-KNN (addendum 2026-11-29, section 2.11, T-068 kNN part): "mixed (D6: toward, DS: none, D5: none)";
reading "a flow test on E is worth running, read only for D6".** Run of 2026-11-29 (`python -m astrolab run 008` with
`r6_ka3_knn` true, set back to false; 299 s in all, of which 215 s for the 45 kNN calls; no flows; numbers in
`results/r6_ka3_knn.json`). The kNN estimator is not calibrated (section 2.8); the label is descriptive, relative to
the data's recorded five-seed kNN mean, and changes no earlier label.

- *Rule 1 passed.* The surrogate's hash; E's sampler with infinite cuts at seed 25 bit-identical to `sur_train_rows`
  (D6, DS, D5); the data kNN record (k = [20, 100], seeds 0–4, three variants, `r6_n` = 100,000); all kNN values
  finite. Acceptance fractions: DES 0.95811–0.95915 against the closed-form 0.958479, CMB 0.99225–0.99247 against
  0.992266 (E<sub>D</sub>'s CMB side 1 by construction), all within the 0.005 tolerance.
- *Five-seed means at k = 100 (standard deviation in brackets).*

| Variant | Data m<sub>v</sub> (s.e.) | P | E | E<sub>D</sub> | E: M<sub>v</sub> (paired σ<sub>v</sub>; unpaired) | E outcome | E<sub>D</sub>: M<sub>v</sub> (paired σ<sub>v</sub>), outcome |
|---|---|---|---|---|---|---|---|
| D6 | 1.527 (0.012) | 1.325 (0.047) | 1.379 (0.045) | 1.387 (0.038) | +0.054 (0.020; 0.029) | toward | +0.061 (0.031), none |
| DS | 0.871 (0.022) | 0.710 (0.041) | 0.748 (0.083) | 0.751 (0.066) | +0.038 (0.035; 0.042) | none | +0.041 (0.036), none |
| D5 | 0.501 (0.014) | 0.364 (0.038) | 0.338 (0.055) | 0.361 (0.020) | −0.026 (0.040; 0.030) | none | −0.003 (0.020), none |

- P is clearly separated from the data in every variant (gaps 0.202, 0.162, 0.137 against 2 s.e. of 0.025, 0.044,
  0.027), so every direction is defined; no overshoot. Per-seed Δ for D6 (seeds 25–29): +0.078, +0.068, −0.004, +0.022,
  +0.105; for DS: +0.021, +0.020, +0.147, +0.070, −0.068; for D5: −0.052, +0.060, −0.120, +0.077, −0.093.
- φ<sub>kNN</sub> = (n₆ − n<sub>S</sub>)/(n₆ − n₅) from the means at k = 100: P 0.640, E 0.607, E<sub>D</sub> 0.620, data 0.639.
- The plain surrogate at seeds 25 and 26 reproduces the R6-SHUF-KA2 referee's values (k = 20 / 100): D6 1.355/1.324
  and 1.377/1.311 (referee 1.36/1.32, 1.38/1.31), DS 0.771/0.716 and 0.839/0.776 (0.77/0.72, 0.84/0.78), D5
  0.179/0.364 and 0.404/0.319 (0.18/0.36, 0.40/0.32). The k = 20 values are in the results file.
- *Post-hoc reading (2026-11-29, after the referee; section 6; not a label).* The label stands, but the D6 "toward" is
  marginal: M/σ = 2.73, below t₀.₉₇₅,₄ = 2.78 and the Bonferroni threshold over three variants (3.96), with σ itself
  uncertain by about 35% at 4 degrees of freedom; E<sub>D</sub>, which differs from E only by the 0.8% CMB cut, gives D6 "none".
  D6 and DS move by the same share of their gaps (27% and 24%; their M differ by 0.016 ± 0.040 in n<sub>σ</sub>), so the edge closes about a quarter of the kNN gap (D6 27% ± 10%, DS 24% ± 22% of the gap, paired seed scatter) and E stays 0.15, 0.12 and 0.16 below the data. φ<sub>kNN</sub> does not move toward the data
  (P already 0.640 against 0.639). The data's D6 kNN value is strongly k-dependent (1.247 at k = 20 against 1.527 at k = 100), while the surrogates are nearly flat in k (referee). So the Σmν edge is not the main cause of the surrogate's shorter difference, and a flow test on E is
  of limited value; T-068's flow part stays open (section 7).

### R6-SHUF-KA3-KNN2 (addendum 2.12, T-068; run 2026-12-04)

Formal run with `"r6_ka3_knn2": True` (a temporary committed PARAMS edit, reset with the results), project venv, cache
only, 35 min (faster than the 100–110 min measured under load). Check (a) passed exactly (the data's seeds 0–4 at
k = 20 and 100 equal `r6_shuf.json`, max |Δ| = 0). Kish ESS: DES 10,472 of 102,431 rows, CMB 10,401 of 27,014.
`r6_ka3_knn2.json`.

Means over 20 seeds (data seeds 0–19, surrogates 30–49) at k = 20 / 50 / 100 / 200:

| Sample | D6 | DS | D5 |
|---|---|---|---|
| data | 1.268 / 1.507 / 1.560 / 1.546 | 0.934 / 0.879 / 0.859 / 0.824 | 0.527 / 0.542 / 0.525 / 0.494 |
| P | 1.321 / 1.311 / 1.311 / 1.301 | 0.636 / 0.669 / 0.676 / 0.680 | 0.325 / 0.292 / 0.308 / 0.301 |
| E | 1.385 / 1.363 / 1.347 / 1.350 | 0.652 / 0.693 / 0.716 / 0.740 | 0.344 / 0.345 / 0.334 / 0.311 |
| Pd | 1.409 / 1.363 / 1.345 / 1.320 | 0.662 / 0.691 / 0.693 / 0.696 | 0.396 / 0.350 / 0.332 / 0.318 |
| Ed | 1.449 / 1.390 / 1.380 / 1.375 | 0.736 / 0.742 / 0.734 / 0.751 | 0.424 / 0.377 / 0.363 / 0.345 |

- **Reading 1 (registered): "discreteness does not explain it".** The data's mean D6 slope s = n(k = 20) − n(k = 200)
  (2.12) is −0.278 (s.e. 0.041); Pd's +0.089 (0.024), P's +0.020 (0.021): z = 7.8 and 6.5 combined standard errors.
- **Reading 2 (registered), k = 100:** a gap in every variant: D6 G = 0.215, M = 0.035 (σ 0.021), c = 0.16; DS
  G = 0.167, M = 0.041 (σ 0.019), c = 0.25; D5 G = 0.193, M = 0.031 (σ 0.028), c = 0.16.
- **Reading 3 (registered decision): "flow part not run: T-068 closes with this test (the flow part is not worth
  running)"**: the edge does not close at least half of the gap at the data's discreteness in D6 (M ≤ 2σ, c < 0.5) or
  DS (c < 0.5). The TensorFlow environment is not reinstalled.
- The data's mean D6 at k = 100 over seeds 0–19 is 1.560 (1.527 over the five seeds of section 2.11).

*Against the expectations stated before the run:* the decision (flow part not run; the edge closing about a quarter
of what remains: c 0.16–0.25) held; the expected data-like k-slope of Pd and Ed failed (reading 1 "does not explain"
instead of "explains"), and the expected shrinking of the gap at matched discreteness was slight (k = 100, data − P
0.249 / 0.183 / 0.217 against data − Pd 0.215 / 0.167 / 0.193).

*Reading (with the referee, section 6 R6-SHUF-KA3-KNN2; post hoc).*
- **The decision is robust.** It does not depend on k = 100 or the 2σ factor: c<sub>D6</sub> = −0.28 / 0.19 / 0.16 / 0.24 and
  c<sub>DS</sub> = 0.27 / 0.27 / 0.25 / 0.43 at k = 20 / 50 / 100 / 200 (referee); D6 alone (about 3σ below 0.5) decides it.
- **The registered z values overstate the separations.** The data's standard error measures only resampling noise
  around one fixed chain, while the surrogates' also include pool-to-pool variation; against the spread of single
  surrogate seeds the k = 100 gaps are about 2.6 (D6), 3.2 (DS) and 2.4 (D5) seed standard deviations and reading 1's
  about 3.4, against the registered 6.5–7.8 (reading 1) and 9.0–10.5 (reading 2's G over its combined standard error),
  so about 2–4 times smaller (referee). No Pd seed reaches the data's mean in any variant at k = 100 (the data's lowest seeds do overlap the highest Pd
  seeds), and the lowest Pd slope (−0.081)
  stays above the data's (−0.278), so both conclusions stand with smaller significances.
- **"Paired" gave no variance reduction for Pd/Ed**: rejection shifts the Ed pool rows, so the shared permutation and
  resampling attach to different points (seed-wise correlations 0.33 / −0.16 / −0.34, against 0.49 / 0.20 / 0.04 for P/E; referee). The paired σ is still
  valid. The repeated-row fraction (data 0.044%, Pd 0.042%) counts identical (DES, CMB) pairs, not the reuse of each
  component (about ten per effective point), which Pd matches by construction.
- **Where the gap comes from.** Both chains are nautilus importance samples (not autocorrelated), and the core's
  effective resolution of the data and Pd agree (referee), so "discreteness does not explain it" is fairly robust. The
  referee finds the truncated DES mixture has about 40% less Σmν mass in [0.06, 0.10] eV than the chain, and D5 (no Σmν
  column) shows a similar gap, which points to the mixture's shape in five or six dimensions, not the edge or the
  discreteness, as the more likely source of the remaining gap (referee's computation, not in a results file).
- So T-068 closes: the Σmν edge closes about a quarter of the surrogate's kNN gap at k = 100 (c<sub>DS</sub> up to 0.43 at
  k = 200), the flow test on the edge surrogate
  is not run, and the bias of φ on the data stays undetermined to about ±0.05–0.07 (section 7). No follow-up is
  registered; the referee's optional chain bootstrap (the data's own realization variance and whether its k-slope is a
  property of the posterior) is recorded in section 7.

## 6. Referee notes

Independent referee, 2026-11-15 (subagent with the pre-registration, code and results only; it read
the cached chains with the study's own functions and downloaded nothing). Triage:

1. **R4 full-space Gaussian depends on the parametrization** (serious for interpretation, not a
   bug). *Accepted*; checked post hoc with `explore/referee_checks.py`: (S8, Ωm) 2.21σ, (A<sub>s</sub>, Ωm)
   0.32σ, six with S8 for A<sub>s</sub> 1.48σ. Section 5 now states that no Gaussian number tests D26's 1.8σ.
2. **The seed spread s is not the uncertainty of n<sub>σ</sub>.** *Accepted*; a chain-row bootstrap gives
   ±0.030 (1-D) and ±0.034 (2-D), ten times s. The verdicts are unchanged; the s > 0.03 gate and the
   +2s term were close to vacuous, and the 0.15 allowance carried the tolerance. Quoted precision in
   section 5 and the wiki now uses the bootstrap.
3. **The 1-D result (2.674) lies above D26's rounding band; the convolution check is biased low.**
   *Accepted*; three estimators agree on about 2.67, so the 0.07σ is between the chains and D26's
   flow estimate; the convolution (2.64) is no longer cited as support.
4. **The step-A amendment went beyond its allowed scope.** *Accepted as a procedural point*;
   labelled in section 2.0. It used column names only, came before any statistic, and touches no
   verdict. Without the upper-case rule the full-space Gaussian would have been 1.26σ (σ12 included),
   which is item 1's parametrization dependence again.
5. **R5 mean-versus-mode convention.** *Accepted*; reading central values as modes moves KiDS-1000
   3x2pt from 3.14σ to 2.93σ and KiDS-1000 shear from 2.92σ to 2.83σ; the change is reported
   beside the registered numbers. ACT's combination shares Planck lensing with Planck primary data
   only weakly; noted.
6. **Choice of CMB combination** (a lensing-inclusive or PR4-based CMB has lower S8). *Accepted
   limitation*: the study inherits D26's CMB; R1 identifies the chain by its S8 mean only.
7. **Minor:** the Ωm truncation sensitivity is vacuous (identical priors); R5 shares seeds across
   probes; `h0` in `DERIVED` is re-admitted through the prior ranges (fragile but correct). *Accepted*;
   no change to results.
8. **Checked and fine** (by the referee): whitening, grid offsets, equal-tail side, split-normal
   construction, interval search, weighted covariances; non-finite and zero-weight rows all carry
   zero weight; ESS about 1.0 × 10⁴ per chain; cell/h 0.026 (1-D) and 0.127 (2-D).

### Referee, R6-FLOW (independent subagent, 2026-11-18)

The referee saw README sections 1–4, the code and the results, not sections 5–8 or the log; it ran
short offline checks from the cache and read tensiometer's source. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | **The full-space number may be mostly the Σmν direction.** The CMB chain has Σmν = 0.122 ± 0.056, against the shared prior edge at 0.06; DES has 0.384 ± 0.147, prior-dominated over 0.06–0.6. The 1-D difference in Σmν alone, with the study's binned estimator, is 1.74σ (P(ΔΣmν > 0) = 0.935); the other five 1-D differences are 0.21–0.89σ, and the pairs (Σmν, A<sub>s</sub>) and (Σmν, Ωm) 1.27σ and 0.99σ. The prior-support check cannot see this: both chains share the same prior ranges | yes: we reran the referee's cache-only script (3 s; its chain labels were swapped, corrected by row count): Σmν 1.742σ; then rewrote it with the study's own loaders as `explore/referee_r6_marginals.py` (one seed, 400,000 draws), which gives the numbers quoted here (Σmν 1.737σ) | **Accepted** (post hoc, 2026-11-18). Section 5 reading extended; the R6 label stands. A 1-D marginal does not decide the 6-D number, so this is suggestive, not shown. The decisive test (a 5-D flow without Σmν) is registered as T-040. |
| 2 | **`pop_size = 10` is not ten independent initialisations.** tensiometer 1.1.0's `global_train` skips layers that are already built (the model is built at initialisation), so populations 2–10 continue from the previous population's weights; only the optimiser and learning-rate schedule restart. Section 2.6 step 4 ("ten trainings … the best kept") describes the settings, not what the code does | yes: `synthetic_probability.py` lines 1051–1063 (the loop that skips built layers) and the referee's 3-population test (population 2 starts at population 1's final weights) | **Accepted** (dated clarification in section 2.6 step 4, 2026-11-18): each repetition is one initialisation trained in up to ten successive rounds; the seed spread is single-initialisation spread. The settings were tensiometer's defaults as registered; the verdict is unchanged. A `pop_size = 1` comparison is part of T-040. |
| 3 | The known-answer gate already showed a spread (s = 0.135 over seeds 10–12) about twice the registered limit 0.07, whose justification assumed a true spread of 0.05; "not evaluable" was predictable from the gate | yes (results) | Accepted; already in the post hoc remark of section 5, the gate spread added there. |
| 4 | The Clopper–Pearson "convergence" measures only the Monte Carlo sampling of one fixed flow (half-width about 0.0008 in Δ, 30–50 times smaller than the seed spread); the saved intervals are not uncertainties of n<sub>σ</sub> | yes | Accepted; noted (section 5 does not quote them). |
| 5 | Smaller: the Monte Carlo error of the gate reference is about 0.002σ, not 0.001σ; the `ranges` prior bijector takes each repetition's range from that sample's minimum and maximum, so it varies with the seed; `main` and `s8_for_as` use the same resampling seeds (paired, not independent); with ESS about 10⁴ per chain, 100,000 draws repeat rows, so validation rows duplicate training rows | yes | Accepted as limitations; none changes the label. The paired seeds make the A<sub>s</sub>/S8 comparison (1.740 against 1.714) a paired one. |
| 6 | The verdict order, the independent re-derivation in `test_conclusions.py`, the lower-bound handling and the analytic gate density are correct; the s ≤ 0.07 rule withheld a verdict that the band alone would have called "reproduced" (0.10 from 1.8, within 0.345), so it is not a moved goalpost; the amendment of 2026-11-18 is consistent with the results | – | None. |
| 7 | Literature (unverified, the referee's memory): Raveri & Doux 2021 (arXiv:2105.03324, flow-based shifts); Raveri & Hu 2019 (arXiv:1806.04649); Lemos et al. 2021 (arXiv:2012.09554); Raveri, Zacharegkas & Hu 2020 (arXiv:1912.04880, prior-dominated directions). D26's PTE 0.08 corresponds to 1.75σ | no | Context for T-040; to be raised to [V] before use. |


### Referee, R6-NOMNU (independent subagent, 2026-11-18)

The referee saw README sections 1–4, the code and the results, not sections 5–8 or the log; it was
limited to short single-threaded checks on the cached chains (no flow training), because study 010's
run was using the machine. We reran its scripts and reproduced every number below. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | The label re-derives from the saved numbers (n̄₅ 0.52363, s₅ 0.04021, I = [0.4877, 0.5596]; rules 1–4 do not apply); the 5-D column drop, seed pairing, gate construction, `pop_size` passing, rule order and comparison are correct | yes | None. |
| 2 | Σmν contributes jointly with its correlations: Gaussian conditional χ² 4.35 against marginal 2.74; kNN 6-D 1.27/1.57σ real, 0.78/0.80σ with DES Σmν shuffled, 0.69/0.61σ with DES Σmν from its prior; the 1.41σ band edge (Σmν's own 1-D share) has no firm basis | yes (our rerun) | **Accepted** (post hoc, section 5): the label is read as "Σmν together with its correlations"; the band edges were already reported as resting on a failed independence assumption. Label unchanged. |
| 3 | DES Σmν is close to prior-dominated (0.384 ± 0.147 against 0.330 ± 0.156; histogram rising to 0.6 eV); the CMB has 13% of its weight below 0.07 eV; with DES Σmν from the prior the 1-D difference is 1.05σ against 1.74σ | yes | **Accepted**: about 1σ of the 1-D Σmν shift is prior placement; the 5-D number is less affected by the Σmν prior edge (section 5), though h, n<sub>s</sub> and Ωb are themselves largely prior-dominated in DES. |
| 4 | Marginalising over Σmν is not the only way to drop it; conditioning (DES's fixed-Σmν chain, 76 MB) answers a different question | yes (size from the pre-registration's chain list) | Accepted; section 5 states that the question is the marginal one; the conditional chain exceeds the 50 MB cap and would need the user's consent; not registered. |
| 5 | The gate tests Δ ≈ 0.98, not the result's regime (Δ ≈ 0.40); the design notes show flows biased high at small shifts, so 0.52 is if anything high; kNN 0.56/0.47 agrees, Gaussian 0.21 is lower | yes | Accepted limitation; the label (I ⊂ (−∞, 1.00]) is robust to a downward bias. |
| 6 | `pop_size = 1` underfits: lower in all five 5-D seeds (paired mean −0.065, s 0.034), fails the 5-D gate, passes the 6-D gate; the restarts reduce bias, not spread (s ≈ 0.04 in 5-D, 0.10 in 6-D for both) | yes | Accepted; the unpaired "means" heuristic is as pre-registered, the paired differences are reported in section 5. |
| 7 | On success `results/r6_nomnu.json` `r6_reused.reason` holds R6's own verdict reason ("s = 0.0977 > 0.07"), which reads like a failure reason | yes (`r6nomnu.py`) | Noted here: `r6_reused.ok` is the reuse outcome; `reason` is R6's recorded reason. Not changed (would need a rerun). |
| 8 | The reuse check does not test that `n_bar` and `s` agree with the per-seed values | yes | Accepted limitation (low risk: the file is checked against recorded values to 4 decimals). |
| 9 | Literature (from memory, not verified by the referee or us): Raveri & Hu 2019 (arXiv:1806.04649), Raveri, Zacharegkas & Hu 2020 (arXiv:1912.04880), Raveri & Doux 2021 (arXiv:2105.03324), Lemos et al. 2021 (arXiv:2012.09554), Krause et al. 2021 (arXiv:2105.13548) | no | Context only; not used; to be verified before any use. |
| 10 | Most important next test: the shuffle and prior-replacement check, pre-registered, with a non-flow estimator on the 6-D and (Σmν, A<sub>s</sub>, Ωm) differences (minutes of CPU) | – | Registered as T-044. |

### Referee, R6-SHUF (independent subagent, 2026-11-20)

The referee saw README sections 1–4, the code, the results and the run log, not sections 5–8 or
`log.md`; it was limited to short single-threaded checks (no flow training) because study 003's run
was using the machine. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | The label re-derives from the saved numbers (φ<sub>k</sub> 0.684, 0.636, 0.714, 0.692, 0.630; φ̄ 0.6712, s<sub>φ</sub> 0.0366, I<sub>φ</sub> = [0.6385, 0.7040]); rules applied in order (`r6shuf.py`); the variants change only the Σmν column(s) after R6's two `rng.choice` calls (`flowshift.py`); the determinism check reproduces R6 seed 0 exactly; the recomputed low-shift exact value is 0.86006 | yes (our recomputation; determinism difference 0.0) | None. |
| 2 | **The margin is smaller than what the gates certify.** With each input corrected by its gate's mean offset (+0.025, +0.009, −0.028), φ̄ = 0.635 and I<sub>φ</sub> = [0.601, 0.669]; n<sub>S</sub> biased low by about 0.045σ relative to n₆, or n₅ biased high by about 0.075σ, would give "between". n₅ was gated only at 2.39 | yes (our recomputation gives the same numbers) | **Accepted** (post hoc, section 5): the label stands as registered; it is reported as robust to training scatter but near the edge of the calibration. Known-answer test of φ registered as T-047. |
| 3 | The low-shift gate's three trainings scatter by s ≈ 0.14 (0.839, 0.689, 0.969), four times the chain variants' s (0.033); it bounds a mean bias only loosely | yes | Accepted limitation (section 5). |
| 4 | s<sub>φ</sub> is small partly by construction: ∂φ/∂n₆ ≈ 0.28, and n<sub>S</sub> and n₅ vary little, so the noisiest input (n₆, s = 0.098) is damped; the 0.037 is not unusual precision | yes ((n̄<sub>S</sub> − n̄₅)/Ē² = 0.28) | Accepted (section 5). |
| 5 | The low-shift gate reuses R6's gate seeds (10–12) and `sample_seed_offset` (1000), so its draws are R6's gate draws with the curved pair moved, not an independent realisation | yes (`PARAMS["r6_gate"]`, `results/r6_shuf.json` `settings.gate_low`) | Accepted; noted here. As registered (section 2.8 uses R6's gate distribution and seeds). |
| 6 | kNN in the run: φ = 0.64 at k = 100 (0.58–0.70 per seed) but 0.45 at k = 20 (mean of the per-seed values, 0.12–0.89; 0.46 from the means); section 2.8's kNN expectation at k = 20 rested on one seed | yes | Accepted (section 5 states it). kNN stays descriptive. |
| 7 | Shuffling replaces the joint distribution by the product of marginals; φ measures what that does to the difference, not which DES parameters carry the correlation or whether low Σmν moves DES away from the CMB | – | Accepted (section 5); the label's wording is kept. A no-flow check of DES's conditional (A<sub>s</sub>, Ωm) means in Σmν bins is part of T-047. |
| 8 | (SS) ≈ (S) and (P) ≈ n₅, so the "shuffle, then prior" order shows no artefact; the (P) range equals both chains' header range; shuffling keeps the Σmν range the flow's `ranges` bijector sees | yes | None. |
| 9 | Process: the low-shift gate point was chosen near the expected n<sub>S</sub>, which came from kNN numbers already seen | yes (section 2.8 states it) | Already on record in section 2.8; a calibration point, not a decision threshold. |
| 10 | Literature: Raveri & Doux 2021 (arXiv:2105.03324) report flow/KDE shift estimators agreeing with the exact tension within about 0.5σ in difficult cases, usually 0.2σ or better (the referee's web search; not checked by us); Lemos et al. 2021 (arXiv:2012.09554, not read) | no | Context only; not used. |
| 11 | Most important next test: a known-answer test of φ itself (a synthetic family in which the Σmν-like box is correlated with the curved pair on the "DES" side, exact n₆, n<sub>S</sub> and n₅ known; recover φ within about 0.05 with the same pipeline), and first, without flows, DES's conditional (A<sub>s</sub>, Ωm) means in Σmν bins against the CMB | – | Registered as T-047. |

### Referee, R6-SHUF-KA (independent subagent, 2026-11-22)

The referee saw README sections 1–4, the code (`r6ka.py`, `flowshift.py`'s `ka_*` functions and `ka` job, `run.py`'s
`r6_ka` block, `test_r6ka.py`, the conclusion check, `explore/t047_ka_design.py`) and the results, not sections 5–8 or
`log.md`; no flow was trained. It recomputed every summary number from the per-seed values (b̄ = 0.0197, s<sub>b</sub> = 0.0400,
I<sub>b</sub> = [−0.0056, 0.0450], w = 0.0414, I<sub>φ,corr</sub> = [0.6101, 0.6929]) and the exact values (within 3·10⁻⁵). Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | **Transfer to the data is the weak point.** The per-variant offsets here (n₆ −0.073, n<sub>S</sub> −0.116, n₅ −0.098; s.e. ≈ 0.017) are 3–11 times the gates' and of the other sign for n₆ and n₅; b̄ ≈ 0 is a residual of their cancellation (δ₆ − δ<sub>S</sub> ≈ +0.043, the size of R6-SHUF's 0.045 flip threshold). The lower end of I<sub>φ,corr</sub> is 0.010 above 0.60; scaled to the data's Ē it is about 0.607, with a t quantile 0.605 | yes (our recomputation: 0.606 with b̄ scaled by 1.44/1.17, 0.602 with s<sub>b</sub> scaled too, 0.605 with t₉) | **Accepted** (post hoc, section 5): the margins are stated next to the qualifier, which stays as registered; T-063 registered. |
| 2 | DS makes u independent of everything; R6-SHUF's (S) keeps the CMB-side correlations; (SS) ≈ (S) supports that this matters little but it is not tested on the family | yes (as section 2.9 discloses) | Accepted limitation (section 5). |
| 3 | n₅ (0.37) and Ê (1.36–1.61) differ from the data's (0.52; 1.03–1.38), and ∂φ/∂n₅ ≈ 0.42; the coupling runs through one latent (corr(u, x₁) ≈ 0.78), while DES's Σmν is tied to five parameters jointly (R² 0.87, section 5) | yes | Accepted limitation (section 5); covered by T-063. |
| 4 | No code bugs: `ka_*` equal the explore script, seeds and permutation as registered, rule and qualifier order as registered; minor: `r6ka.plan()` catches only `RuntimeError`, so another exception from a flow job would abort the run instead of being recorded under rule 2 (not triggered) | yes (`r6ka.py`) | Noted; not changed after the run (no effect on this result). |
| 5 | s<sub>b</sub> = 0.04 (expected 0.10) because the per-variant scatter is about 0.05 and the offsets are weakly correlated (r ≤ 0.26), not because of cancellation within a seed; no rule moved | yes (our recomputation: r = 0.26, −0.04, 0.01) | **Accepted**; section 5's explanation corrected before it was recorded. |
| 6 | Literature: Raveri & Doux 2021 (arXiv:2105.03324; the referee checked the abstract) find flow estimators within 0.5σ of the exact value in difficult cases and generally within 0.2σ, larger than the 0.045 that would move R6-SHUF's label, so φ relies on cancellation between variants; Raveri, Zacharegkas & Hu 2020 (arXiv:1912.04880) and Lemos et al. 2021 (arXiv:2012.09554) not verified | first by the referee; others no | Context only; not used. |
| 7 | Most important next test: a known-answer test on a surrogate built from the data's own 6-D difference (for example a Gaussian mixture or the trained D6 flow fitted to it), with (S) built as R6-SHUF does; cheaper: two or three sibling family members spanning n₅ ≈ 0.3–0.6 and corr(u, ·) ≈ 0.4–0.8, reporting the qualifier as family-dependent if b̄ moves by ≳ 0.01 | – | Registered as T-063 (backlog). |

### Referee, R6-SHUF-KA2 (independent subagent, 2026-11-24)

The referee saw README sections 1–4, the code (`r6ka2.py`, `flowshift.py`'s surrogate functions and `ka2` job,
`run.py`'s `r6_ka2` block, `test_r6ka2.py`, `explore/t063_surrogate_design.py`, `surrogate_t063.json`) and the results,
not sections 5–8 or `log.md`; no flow was trained (study 012's run was using the machine). It recomputed every summary
number from the per-seed records (the hash; exact values within 5·10⁻⁵; b̄ = −0.0517, I<sub>b</sub> = [−0.0728, −0.0306];
w = 0.0390, I<sub>φ,corr</sub> = [0.6840, 0.7619]; Δb = −0.0714, σ<sub>Δ</sub> = 0.0165, |Δb|/σ_Δ = 4.33) and found the rules applied as
written. Triage:

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | **The correction does not transfer: the two known-answer tests contradict each other.** The family gave b̄ = +0.020, the surrogate −0.052 (4.3σ_Δ), so the bias of φ depends on the distribution by 0.05–0.07, more than w = 0.039. Uncorrected, φ̄<sub>R6</sub> − w = 0.632; if the data's bias exceeded about +0.032 (0.012 beyond the family's), the interval would fall below 0.60. Taking the two tests as two draws (mean −0.016, sd 0.051) gives a corrected φ of about 0.69 with an interval of about [0.58, 0.79], "not decided" | yes (our recomputation: threshold +0.032, +0.030 with R6-SHUF-KA's w; the illustration gives 0.687, [0.581, 0.793] with R6-SHUF's seed scatter s<sub>φ</sub>²/5 included) | **Accepted** (post hoc, section 5): the qualifier stays as registered and is reported with this caveat wherever it appears (section 5, root tables, `STATUS.md`, claim, wiki, web page); T-068 registered. |
| 2 | **The surrogate differs from the data by 4–10 times the bias being measured.** Exact 1.38, 0.67, 0.33 against the flows' 1.70, 0.91, 0.52 on the data. kNN (the study's estimator) on surrogate training rows (seeds 25, 26; k = 20/100): n₆ 1.31–1.38, n<sub>S</sub> 0.72–0.84, n₅ 0.18–0.40; on the data (k = 100) 1.51–1.57, 0.79–0.91, 0.47–0.54; so the gap is in the distribution (mixture smoothing), not the flows reading the data high | partly (the data's kNN values from `results/r6_shuf.json`: 1.51–1.57, 0.80–0.91, 0.47–0.54; the referee's lower end 0.79 is the SS variant's 0.789; by kNN the gap is mostly in the distribution for n<sub>S</sub> and n₅, about half for n₆, the kNN estimator being uncalibrated; the surrogate kNN not repeated) | **Accepted** (post hoc, section 5): the bias is measured about 0.2–0.3σ from the data's operating point; the kNN estimator stays descriptive. |
| 3 | **b̄ comes almost entirely from n<sub>S</sub>, whose offset changes sign between the tests** (+0.059, s 0.023, t = 7.9 here; −0.116 on the family). The family has hard box edges, the surrogate none; the data have the Σmν prior edge at 0.06 eV (the DES mixture puts 4.2% of its Σmν mass outside [0.06, 0.6], the CMB mixture 0.8% and has excess kurtosis +3.0 there); the DES mixture's h₀ and n<sub>s</sub> marginals are flat-topped (excess kurtosis −0.74 and −0.63); (S) is where DES's box-like Σmν becomes an independent factor (P(ΔΣmν < 0) ≈ 6% in the surrogate). Failure scenario: on the data the flows behave as on the family at the edge, read n<sub>S</sub> low, and the true bias is positive. Also (unverified): tensiometer's `prior_bijector='ranges'` takes the sample ranges, so it behaves differently with hard-edged rows | partly (our linearisation: contributions +0.010, −0.056, −0.007; the 4.2% and 0.8% are in section 2.10; the kurtosis values and the 6% not repeated) | **Accepted** as the main limitation (post hoc, section 5); the edge-preserving test is T-068. |
| 4 | The data's rows are discrete (each DES row appears about ten times; ESS about 10,000), so the flows' 10% validation split shares near-duplicates with training and early stopping cannot detect overfitting on the data; on the surrogate validation rows are new. This could bias the data in a way the surrogate cannot show | yes (as section 2.10 discloses; R6-FLOW referee point 5) | Accepted limitation; not testable with this surrogate. |
| 5 | The surrogate's own uncertainty is not explored: one mixture fit on one resample (`default_rng(7000)`/`(7001)`), K = 8 at the top of the range with the BIC still falling; since point 1 shows the bias depends on the distribution, another K or resample could move b̄ by a few hundredths; w covers only seed scatter | yes (section 2.10) | Accepted limitation (section 5). |
| 6 | Minor, interval construction: the factor 2 against t₀.₉₇₅,₉ = 2.26 changes nothing; the ratio bias of φ̂ from noise in Ê is about 0.001; the per-seed n₆ and n₅ offsets are correlated (0.56) because rows are paired, handled by using per-seed φ̂; s<sub>b</sub> (0.033) is near the expected 0.04–0.06; w leaves out the chains' finite-sample noise (about 0.035 in φ, section 2.8) and any transfer systematic | yes (t interval [−0.076, −0.028]; r = 0.56) | Accepted; noted. |
| 7 | No code bug affects the result: the surrogate functions match the design script, the DS components are correct, the scaling cancels in the difference, rows and seeds are paired as registered, and the rule directions are right (strict `lo > 0` for I<sub>b</sub>, inclusive `lo >= 0.60` for the qualifier, φ<sub>corr</sub> = φ̄ − b̄). Cosmetic: `r6ka2.py` lines 153–154 (with `assemble` at line 237) give the reason "results/r6_shuf.json missing or its label differs" also when `results/r6.json` fails its check; `r6ka.plan` catches only `RuntimeError` while `r6ka2.plan` catches `Exception` | yes (`r6ka2.py`, `r6ka.py` line 97) | Noted; not changed after the run (no effect on this result). |
| 8 | Literature: Raveri & Doux 2021 (arXiv:2105.03324, flow and KDE tension estimators; identifier checked by the referee, whether it quantifies bias near prior edges not checked); Dacunha et al. 2022 (arXiv:2112.05737) and Raveri, Doux & Pandey 2024 (arXiv:2409.09101) (identifiers seen, contents unverified); Lemos et al. 2021 (arXiv:2012.09554, from memory). The referee knows no published calibration of flow parameter-shift bias near hard prior edges | no | Context only; not used. |
| 9 | Most important next test: a known-answer test on an edge-preserving surrogate (the same mixtures with DES Σmν truncated to [0.06, 0.6], optionally the CMB side at 0.06; with one truncated coordinate the difference density stays nearly closed-form), rerun with the same ten seeds to see whether the n<sub>S</sub> offset moves toward the family's; first, cheaply, kNN on the edge surrogate to see whether its n values move toward the data's | – | Registered as T-068 (backlog; the flow part needs venv-tf, so the user is asked before reinstalling it). |

### Referee, R6-SHUF-KA3-KNN (independent subagent, 2026-11-29)

The referee saw README sections 1–4, the code (`r6ka3.py`, `run.py`'s `r6_ka3_knn` block, `test_r6ka3.py`,
`flowshift.py`'s surrogate and kNN functions) and the results, not sections 5–8 or `log.md`. It recomputed the label and
every outcome from the per-seed records and found the rules applied as written. Triage, post hoc, 2026-11-29 (no
label changes):

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | **D6 "toward" is marginal.** M/σ = 2.73 < t₀.₉₇₅,₄ = 2.78; the Bonferroni threshold over three variants is 3.96; σ carries about 35% relative uncertainty with 4 degrees of freedom. E<sub>D</sub>, which differs only by the 0.8% CMB cut, gives D6 "none" (M 0.061, σ 0.031). | Yes, from `r6_ka3_knn.json` (per-seed Δ for D6 +0.078, +0.068, −0.004, +0.022, +0.105) | Accepted, post hoc; reported with the label in section 5 |
| 2 | **The edge closes about a quarter of the gap.** D6 and DS move by the same share (27% and 24%; their M differ by 0.016 ± 0.040 in n<sub>σ</sub>; D6 27% ± 10%, DS 24% ± 22% of the gap, paired seed scatter); about three quarters remain (E 0.15, 0.12 and 0.16 below the data). | Yes | Accepted; the Σmν edge is not the main cause |
| 3 | **The data's kNN target is not stable across k.** The data's D6 kNN value is strongly k-dependent (1.247 at k = 20 against 1.527 at k = 100), while the surrogates are nearly flat in k; the referee's discreteness resampling (rows repeated as in the chains) did not reproduce the data's k pattern. | k-dependence yes (from `r6_shuf.json`); the resampling is the referee's, not in any results file | Accepted; leads to the recommended prerequisite in section 7 |
| 4 | Pairing gives little variance reduction (per-variant correlation of P and E across seeds +0.54, +0.35, −0.81). | Yes | Disclosed in section 2.11 (partial correlation); no change |
| 5 | φ<sub>kNN</sub> does not move toward the data: P 0.640, E 0.607, data 0.639. | Yes | Accepted |
| 6 | Code minors: rows are rebuilt three times per seed (once per variant; wasteful, harmless); coincidences between values come from the n<sub>σ</sub> grid of the estimator; the 0.005 acceptance tolerance is about 8 standard errors of the sampled fraction. | Yes | Noted; no change |
| 7 | Literature (not verified): Loftsgaarden & Quesenberry 1965 and Mack & Rosenblatt 1979 (k-nearest-neighbour density estimation and its k-dependent bias); Raveri & Doux 2021 (arXiv:2105.03324). | Not verified | Noted |
| 8 | Reading: the label stands; the edge moves D6 and DS up by about a quarter of the gap and is not the main cause, so a flow test on E is of limited value. Before any flow test, test (e): about 20 seeds, k ∈ {20, 50, 100, 200}, P and E matched to the data's row discreteness. | — | Accepted; T-068's flow part stays open with this prerequisite (section 7) |

### Referee, R6-SHUF-KA3-KNN2 (independent subagent, 2026-12-04)

The referee saw sections 2.8–2.12, sections 5–6 for the earlier parts, the code (`r6ka4.py`, `run.py`'s `r6_ka3_knn2`
block, `test_r6ka4.py`) and the results; it recomputed the readings from `r6_ka3_knn2.json` and the cached chains (read
only). Triage, post hoc, 2026-12-04 (no label or decision changes):

| # | Point | Verified | Action |
|---|---|---|---|
| 1 | **The data's standard error is too small**: it measures resampling around one fixed chain, the surrogates' include pool variation; against single surrogate seeds the k = 100 gaps are 2.6 / 3.2 / 2.4 seed sd and reading 1 about 3.4, against the registered 6.5–10.5; both conclusions survive (no Pd seed reaches the data's mean; lowest Pd slope −0.081 against −0.278) | the sd values and slopes: yes (`stats`, `slopes`) | Accepted (section 5) |
| 2 | **Pd and Ed are paired in name only**: rejection shifts the Ed pool rows (seed-wise correlation 0.33 / −0.16 / −0.34 against 0.49 / 0.20 / 0.04 for P/E); the paired σ is valid; the test checks only equal repeated fractions | correlations the referee's | Accepted (section 5); not changed after the run |
| 3 | **The repeated-row fraction measures identical pairs**, not component reuse (about N/ESS ≈ 10 per effective point), which Pd matches by construction | yes | Noted (section 5) |
| 4 | **Discreteness caveat largely moot**: both chains are nautilus importance samples (not autocorrelated); weight correlates with position only in the outer 2.5% of the CMB mass; the core's effective resolution matches Pd's | the referee's computation | Accepted (section 5) |
| 5 | **Mixture shape, not edge**: the truncated DES mixture has about 40% less Σmν mass in [0.06, 0.10] eV than the chain; D5 (no Σmν) has a similar gap (G 0.193) | G<sub>D5</sub>: yes; the Σmν marginal the referee's | Accepted (section 5) |
| 6 | **Decision robust**: c<sub>D6</sub> −0.28 / 0.19 / 0.16 / 0.24, c<sub>DS</sub> 0.27 / 0.27 / 0.25 / 0.43 at k = 20–200; the 2σ condition irrelevant; only c<sub>min</sub> ≤ 0.24 at k = 200 would flip D6 | the referee's computation from the stored values | Accepted (section 5) |
| 7 | **Honesty**: readings 1–3 follow the rules as written; the expected Pd/Ed slope failed; the data's D6 mean is 1.560 over 20 seeds against 1.527 over five; the reading-3 run text says "on E" while 2.12 names Ed (the registered string) | yes | Accepted (section 5) |
| 8 | Literature (unverified): Raveri & Doux 2021 arXiv:2105.03324; Raveri, Zacharegkas & Hu 2020 arXiv:1912.04880; Raveri & Hu 2019 arXiv:1806.04649; Lemos et al. 2021 arXiv:2012.09554; Lange 2023 arXiv:2306.16923 (nautilus) | no | Noted |
| 9 | **Stop the flow line on E/Ed**; optional: a bootstrap of each chain's own points (about 20 bootstraps, k ∈ {20, 100, 200}) for the data's realization variance and whether its k-slope is a property of the posterior; anything about the remaining gap belongs to the mixture fit | — | Accepted: T-068 closes; the bootstrap is recorded in section 7, not registered |

## 7. Open questions

1. The full-space 1.8σ: R6 (2026-11-18) brackets it at 1.6–1.9σ but is not evaluable because one flow
   training scatters by about 0.1σ. A verdict would need a new, pre-registered estimator whose
   scatter is measured first (for example the mean of more trainings, or a flow ensemble).
   R6-NOMNU (2026-11-18) shows that most of it goes with Σmν (0.52σ without Σmν), and the referee's
   checks that this is Σmν jointly with its DES correlations and partly the prior shape (section 6;
   pre-registered check T-044), so a verdict on the data-constrained pair (A<sub>s</sub>, Ωm) (R6 flow 0.40σ)
   matters more than a sharper 6-D number. R6-SHUF's pre-registered label (T-044, 2026-11-20) is that
   the Σmν part is mainly DES's own Σmν correlations (φ̄ = 0.67); R6-SHUF itself does not show which DES parameters carry them.
   Its referee (post hoc) found the label near the edge of what the gates certify (bias-corrected
   I<sub>φ</sub> = [0.601, 0.669]); a known-answer test of φ is registered as T-047. Its no-flow first part
   (conditional means, 2026-11-20, post hoc; section 5) finds DES's Σmν tied linearly to the other
   five parameters jointly (R² = 0.87), not to one of them, and in the lowest Σmν bin (A<sub>s</sub>, Ωm) mean
   offsets similar to the marginal ones (descriptive; not a test of φ). Its flow part, R6-SHUF-KA
   (2026-11-22, pre-registered), detects no bias of φ on a synthetic family (I<sub>b</sub> = [−0.006, 0.045]),
   and R6-SHUF's label holds after the correction (I<sub>φ,corr</sub> = [0.610, 0.693]); the flows read each
   n<sub>σ</sub> 0.07–0.12σ low there, so the transfer to the data rests on cancellation between variants
   (referee); a known-answer test on a surrogate of the data's own difference is T-063. R6-SHUF-KA2 (T-063,
   2026-11-24, pre-registered) finds the flows underestimate φ on a Gaussian-mixture surrogate of the two chains
   (b̄ = −0.052), and R6-SHUF's label holds after that correction ([0.684, 0.762]); but the two known-answer tests
   disagree (Δb = −0.071, 4.3σ_Δ), so the bias for the data is not determined to better than about ±0.05–0.07 (post hoc,
   referee): the label would be lost if the data's bias exceeded about +0.03. The surrogate has no hard Σmν prior edge;
   a test on one that keeps it is T-068. Its kNN pre-check (R6-SHUF-KA3-KNN, 2026-11-29) is "mixed" (D6 toward,
   marginally); post hoc, the edge closes about a quarter of the kNN gap and the data's D6 kNN value is strongly k-dependent (1.247 at k = 20 against 1.527 at k = 100), while the surrogates are nearly flat in k, so T-068's flow part stays open. Recommended before any flow test: the referee's test (e), about 20
   seeds, k ∈ {20, 50, 100, 200}, and P and E matched to the data's row discreteness. *Done (R6-SHUF-KA3-KNN2,
   2026-12-04, section 5; T-068 closed):* discreteness does not explain the data's k-pattern, the edge closes 16–25%
   of the gap at matched discreteness, so the flow part is not run; the remaining gap points to the mixture's shape
   (referee). The bias of φ on the data stays undetermined to about ±0.05–0.07. Not registered (the referee recommends
   stopping): a bootstrap of each chain's own points for the data's realization variance and whether its k-slope is a
   property of the posterior.
2. How much does the S8 difference change with a lensing-inclusive or Planck-PR4-based CMB
   (D26 reports 1.0σ in full space against Planck 2018 alone)?
3. Do KiDS-1000 and HSC Y3 (2023) quote means or modes? R5 shows a 0.1–0.2σ dependence.

## 8. Exploring via chat

How a coding agent answers "what if" questions about this study without touching `results/`
(rules: AGENTS.md section 2).

| Knob (`PARAMS`) | Meaning | Safe range | Cache only, or new data (size)? |
|---|---|---|---|
| `n_pairs` | resampled pairs per estimate | 1e6–1e7 | cache only |
| `seeds` | seeds of the estimator | any list of ≥ 2 integers | cache only |
| `bw_variants` | bandwidth factors reported beside the base | 0.25–4 | cache only |
| `proj_shift`, `map_shift` | shifts of DES S8 in R4 | ±0.01 | cache only |
| `published_nsigma`, `tol_nsigma` | R2 targets and allowance (changing them is not the registered verdict) | – | cache only |
| `probes` | R5 summaries: name -> [mean, σ₊, σ₋, reference] | any published S8 | cache only |
| `chains` | chain file names on the DES server | other files in `chains_release/` | new data: check sizes first (50 MB cap; only the 32pt chain has the user-approved exception) |
| `r6_retrain`, `r6_nomnu_retrain` | `False`: R6 / R6-NOMNU are not retrained; the recorded `results/r6.json` / `results/r6_nomnu.json` are checked and reused (README 2.7, 2.8) | keep `False` (`True` retrains for hours) | cache only |
| `r6_shuf` | run R6-SHUF (README 2.8): flows on DES's Σmν column shuffled (S), drawn from the prior (P) and both chains shuffled (SS) | `False` skips it; with `r6_shuf_retrain` false (the default since 2026-11-22, README 2.9 amendment 1) the recorded `r6_shuf.json` is only read; `r6_shuf_retrain=True` retrains it (about 4 h of flows in venv-tf) | cache only |
| `r6_shuf_seeds`, `r6_shuf_seed_offsets` | R6-SHUF seeds k (paired with R6 and R6-NOMNU) and the offsets of the (S), (P), (SS) generators | the registered `[0..4]`, `[1000, 2000, 3000]` | cache only |
| `r6_shuf_s_max`, `r6_shuf_e_min`, `r6_shuf_band` | R6-SHUF label rules 4–6 (changing them is not the registered label) | – | cache only |
| `r6_shuf_gate` | low-shift gate: curved-pair means and the recorded exact n<sub>σ</sub> | – | cache only |
| `r6_shuf_prior`, `r6_shuf_knn_k` | Σmν prior range used by (P); k of the descriptive kNN values | prior from the chain headers; k 10–200 | cache only |
| `r6_shuf_retrain` | retrain R6-SHUF instead of reading `results/r6_shuf.json` | `False` (default); `True` only with `r6_ka` false | cache only |
| `r6_ka`, `r6_ka_seeds`, `r6_ka_family`, `r6_ka_exact`, `r6_ka_seed_offsets` | run R6-SHUF-KA (README 2.9): ten seeds × three flows on the synthetic family; the family; the registered exact values; the generators of the D6 rows and the (S) permutation | `r6_ka` `False` (true only for the formal run, about 6–7 h in venv-tf, with R6, R6-NOMNU and R6-SHUF read); the rest pre-registered (an exploration may use fewer seeds, e.g. `--set r6_ka=True --set r6_ka_seeds=[15,16]`, about 80 min, writing only to its own folder; at least two seeds) | no download |
| `r6_ka2`, `r6_ka2_seeds`, `r6_ka2_file`, `r6_ka2_sha256`, `r6_ka2_exact`, `r6_ka2_seed_offsets` | run R6-SHUF-KA2 (README 2.10): ten seeds × three flows on the Gaussian-mixture surrogate of the two chains; the committed surrogate and its hash; the registered exact values; the generators of the D6 rows and the (S) permutation | `r6_ka2` `False` (true only for the formal run, about 5–6.5 h in venv-tf, with R6, R6-NOMNU, R6-SHUF and R6-SHUF-KA read; refused together with `r6_ka` or `r6_shuf_retrain`); the rest pre-registered (an exploration may use fewer seeds, e.g. `--set r6_ka2=True --set r6_ka2_seeds=[25,26]`, about 80 min plus the exact values, writing only to its own folder; at least two seeds); the surrogate is never refitted (`explore/t063_surrogate_design.py` shows how it was made) | no download |
| `r6_ka3_knn`, `r6_ka3_knn_seeds`, `r6_ka3_knn_k`, `r6_ka3_knn_des_range`, `r6_ka3_knn_cmb_min`, `r6_ka3_knn_accept_expected`, `r6_ka3_knn_accept_tol` | run R6-SHUF-KA3-KNN (README 2.11, T-068 kNN part): the kNN pre-check of the surrogate with the Σmν edge restored by rejection; reuses `r6_ka2_file`, `r6_ka2_sha256`, `r6_ka2_seed_offsets` and `r6_n` | `r6_ka3_knn` `False` (true only for the formal run; refused unless `r6_retrain`, `r6_nomnu_retrain`, `r6_shuf_retrain`, `r6_ka` and `r6_ka2` are false); the rest pre-registered (`accept_expected` is for display, the run recomputes it in full precision). An exploration may use fewer seeds or another cut, e.g. `--set r6_ka3_knn=True --set r6_ka3_knn_seeds=[25,26]`. One 100,000-row kNN call took 5.5 s in the offline test (single thread), so the formal run's 45 calls take about 5 min | no download |
| `r6_ka3_knn2`, `r6_ka3_knn2_seeds_data`, `r6_ka3_knn2_seeds_sur`, `r6_ka3_knn2_k`, `r6_ka3_knn2_offsets`, `r6_ka3_knn2_c_min` | run R6-SHUF-KA3-KNN2 (README 2.12, T-068): the referee's test (e), kNN on the data (check (a) against `r6_shuf.json`), P, E and the discreteness-matched Pd, Ed; reuses `r6_ka2_file`, `r6_ka2_sha256`, `r6_ka2_seed_offsets`, `r6_ka3_knn_des_range`, `r6_ka3_knn_cmb_min`, `r6_shuf_seed_offsets`, `r6_shuf_prior` and `r6_n` | `r6_ka3_knn2` `False` (true only for the formal run; refused with any retrain or `r6_ka`/`r6_ka2`/`r6_ka3_knn` true); the rest pre-registered; seeds are inclusive ranges and the data range must include 0–4. An exploration may use fewer surrogate seeds, e.g. `--set r6_ka3_knn2=True --set r6_ka3_knn2_seeds_sur=[30,34]`. One 100,000-row kNN call with four k took about 20 s in the offline test, so the formal run's 300 calls take about 100–110 min | no download; chains from the cache |

- Rerun with an override: `python -m astrolab explore 008-m03-s8-des-y6-cmb-parameter-difference --tag <topic> --set KEY=VALUE`
  (outputs in `explore/<date>-<topic>/`, not committed; about 70 s from cache: R6, R6-NOMNU and R6-SHUF are read,
  not rerun, by default).
- Analyses `run.py` does not cover: a script `explore/<name>.py` with `def main(ctx)`, run with
  `python -m astrolab explore 008-m03-s8-des-y6-cmb-parameter-difference --tag <topic> --script explore/<name>.py`.
  Existing: `explore/estimator_calibration.py` (the synthetic calibration of the estimator);
  `explore/referee_checks.py` (post hoc: Gaussian by parametrization, chain-row bootstrap, R5 with modes).
- Results files and keys: `results/formats.json` (step A: headers, column maps, row counts);
  `results/r1.json` (per chain: `mean`, `lo`, `hi`, `equal_lo`, `equal_hi`, `kde_mode`, `verdict`,
  `chain` diagnostics); `results/r2.json` (`1d`, `2d`: `n_sigma`, `s`, `per_seed`,
  `bandwidth_variants`, `verdict`; `support`; `gaussian_means`; `gaussian_modes`;
  `truncated_sensitivity`); `results/r3.json`; `results/r4.json` (`projection_shift`, `map_shift`,
  `algorithms_1d`, `threshold`, `full_space`); `results/r5.json` (per probe `n_sigma`);
  `results/r6_shuf.json` (R6-SHUF: `label`, `reason`, `numbers` (`phi_bar`, `s_phi`, `interval`),
  `quantities` (per seed E, φ, ψ, ρ, φ<sub>χ</sub>²), `means`, `flows` (`gate_low`, `S`, `P`, `SS`,
  `determinism`), `knn`, `records`, `environment`, `flags`).
- Example questions: "what if the CMB were shifted by 1σ?" -> a script that shifts the CMB samples;
  "how does KiDS-Legacy's 0.815 mode (not the mean) compare?" -> `--set` on `probes`.
- Findings that change what we know go into `log.md` (and, for a paper study, the wiki article)
  on a branch.

