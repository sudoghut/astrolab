# M12 Poor old heart: Gaia XP metallicities of the oldest Milky Way stars

> 中文：[README.zh.md](README.zh.md) · Web page online: [https://sudoghut.github.io/astrolab/studies/012-m12-poor-old-heart/web/](https://sudoghut.github.io/astrolab/studies/012-m12-poor-old-heart/web/)

> Write sections 1–4 BEFORE writing run.py (pre-registration). Edit them later only
> with a dated note explaining the change.

## 1. Question

Rix et al. 2022 (ApJ 941, 45; arXiv:2209.02722; "R22") estimate [M/H] for about 2 million bright
giants within 30° of the Galactic Centre from Gaia DR3 XP spectra, with an XGBoost model trained on
APOGEE DR17. They report about 18,000 stars with −2.7 < [M/H] < −1.5, a spherical-Gaussian extent of
σ<sub>RGC</sub> ≈ 2.7 kpc, at least about 5×10⁷ M☉ of stars, no net rotation below [M/H] = −2 and rotation-dominated
orbits near −1, and read the population as the most ancient proto-Galactic component of the Milky Way.

Using only R22's two public files (Zenodo record 7035810), we ask:

1. Do R22's counts reproduce from the public sample, and which of the paper's inconsistent numbers does
   it support? (T1)
2. Does the spatial extent reproduce, and does it survive a likelihood that includes the sample's own
   selection, a flattened or power-law shape, and the "most stars within 5 kpc" statement? (T2a, T2b)
3. Does the rotation–metallicity relation reproduce: no net rotation below −2, rotation dominated near
   −1, and how sharp is the transition? (T3)
4. How much do these results lean on the metallicity scale and errors? (T4)
5. How many of the metal-poor stars are GSE or halo stars passing through, and do most have apocentres
   below 5 kpc? (T5)
6. How does the mass depend on the conversion choices? (T6, no verdict)

The tests are derived from Part 3 of the wiki article
([Study-012](https://github.com/sudoghut/astrolab/wiki/Study-012-poor-old-heart)), which maps each to a
premise or gap of the Lean decomposition (`argument/Argument.lean`). The age ordering ("older than the
disc", `gap_onezone`) and the proto-Galactic reading (`gap_proto`) cannot be tested with these files;
they are explorations (section 4.9).

This section and sections 2–4 were written on 2026-11-21, before any data file was downloaded or opened.
Our only contact with the data was the Zenodo landing page: file names, sizes, MD5 checksums, licence and
the one-paragraph description ("1.5 million stars" with XGBoost T<sub>eff</sub>, log g and [M/H]; "1.2 million
stars" with Galactocentric coordinates, actions and basic orbital parameters). The column layout is not
documented there; it is read at load time (section 3), and every test is defined on quantities R22
describe.

## 2. Hypothesis and decision criteria

The hypothesis under test is R22's description of the metal-poor population as numbers that the public
sample should reproduce (T1, T2a, T3), and as properties that should survive our checks (T2a version
(ii), T2b, T4, T5).

**Conventions.**
- Bootstrap intervals are central 95% percentile intervals over resamples of stars.
- Where a p-value is computed from N mocks with k at least as extreme as the data, p<sub>boot</sub> = (1 + k)/(1 + N).
  The design below uses mock pass counts and bias medians, not p-values; pass counts are reported with
  their binomial standard error, √(n·p(1 − p)), which is about 4 at 80 of 100.
- Each test has its own label. A test that cannot be evaluated is labelled "undetermined" with the
  reason (for example "data not in the files", "method bias", "unmodelled selection", "fit at bound").
- Labels are checked in the order written; the first that applies is the label.

| Test | Quantity | Labels (decision rules) |
|---|---|---|
| **T1** recount | counts in the metallicity file: N([M/H] < −2), N(< −1.5), N(−2.7 < [M/H] < −1.5), N(< −1), total N. R22's statements and their samples: abstract (∼18,000 for −2.7 < [M/H] < −1.5; sample 2 million); Section III.2 (>4,000 below −2; ∼18,000 below −1.5; almost 100,000 below −1; no sample named); Fig. 4 caption (∼5,000; ∼20,000; nearly 100,000; sample ∼1.7 million); Section IV (∼20,000 below −1.5; ∼70,000 below −1; sample ∼2 million) | For each statement, a **count label** (our count against R22's number) and, where a sample is named, a separate **fraction label** (our count / our total × R22's sample size, against R22's number); each **agrees** or **disagrees**. "∼X" agrees if within X ± 5%; "almost/nearly 100,000" agrees if within 90,000–99,999; ">X" agrees if above X. A statement whose named sample differs from our total by more than 5% is also marked **sample differs** (the abstract always will). **Summary:** **abstract reproduced** if the abstract's count label agrees; **not reproduced** otherwise; its fraction label is reported next to it. For each inconsistent pair (18,000/20,000; >4,000/5,000; 100,000/70,000) we report which the file supports by count label: one, both, or neither |
| **T2a** σ<sub>RGC</sub> | maximum-likelihood σ of a spherical Gaussian in Galactocentric radius for the [M/H] < −1.5 stars, in version (i) (R22's eq. 1 as written) and version (ii) (selection on the observed parallax), section 4.3; 200 bootstrap resamples; 100 known-answer mocks at σ = 2.7 kpc | If parallaxes are missing from the files and not fetched, both labels are **undetermined (data not in the files)** and the rules below do not apply. **Reproduction** (version (i)): **not reproduced** if the fit is at a bound (section 4.3); **reproduced** if σ̂ is within 2.4–3.0 kpc; **not reproduced** otherwise. **σ of the population** (version (ii)): **undetermined (fit at bound)** if the data fit is at a bound; **undetermined (method bias)** if the median mock bias of version (ii) exceeds 0.1 kpc in absolute value, whatever the interval; **undetermined (unmodelled selection)** if the load check L6 finds a parallax-dependent cut that is not in the likelihood; otherwise **consistent with 2.7 kpc** if the 95% interval lies within 2.4–3.0 kpc, **different** if it lies entirely outside, **undetermined** otherwise. The bias gate is tested at σ = 2.7 kpc only. Reported next to the labels: the mock bias distribution of both versions (median and its bootstrap standard error), version (ii) − (i), and the reference fits for −1.5 < [M/H] < −1 and −1 < [M/H] < −0.5 |
| **T2b** shape and 5 kpc | the section 4.3 version (ii) likelihood on the stars at Galactic latitude 5° or more from the plane: step 1, spherical against flattened Gaussian (q free); step 2, if step 1 prefers flattened, flattened Gaussian against flattened cored power law. Mock checks (100 each): false positive (q = 1 with a completeness falling towards the plane and with distance, not modelled in the fit), power (q = 0.5), step 2 (best flattened Gaussian) | If T2a is undetermined for missing data, the shape label and f₅ are **undetermined (data not in the files)**. **Checks first, overriding the step labels:** **undetermined** if any applicable check fails: fewer than 80 of 100 false-positive mocks give "spherical adequate", fewer than 80 of 100 power mocks give "flattened preferred", or (when step 2 is reached) fewer than 80 of 100 step-2 mocks give "flattened Gaussian adequate". Exception: if step 1 gives "flattened preferred" with the false-positive and power checks passed and only the step-2 check fails, the shape label is **flattened (step 2 undetermined)** and f₅ uses the flattened Gaussian. Pass counts are reported with their binomial errors (a rough calibration). **Step 1:** **flattened preferred** if 2ΔlnL > 10 and the profile-likelihood 95% interval of q (where 2ΔlnL from the maximum reaches 3.84) lies entirely below 0.8; **prolate preferred** if 2ΔlnL > 10 and that interval lies entirely above 1 (reported; f₅ then uses the flattened-Gaussian fit); **spherical adequate** otherwise. The same profile interval is used in the mocks; the bootstrap q interval on the data is reported alongside. **Step 2:** **power law preferred** if ΔBIC > 10 in its favour (N = the number of stars at latitude 5° or more, Δk = 1); **flattened Gaussian adequate** otherwise. **5 kpc:** the fraction f₅ of the chosen model's stars within a 3D radius of 5 kpc of the Centre (power law normalised within 18 kpc; the spherical model when the shape is undetermined), with a 95% interval from 200 bootstrap refits of that model: **undetermined** with the same reason when T2a version (ii) is undetermined for fit at bound, method bias, unmodelled selection or missing data (a straddling T2a interval does not propagate); otherwise **most within 5 kpc confirmed** if the interval lies entirely above 0.5, **not confirmed** if entirely below, **undetermined** otherwise. The control population (giants with −1 < [M/H] < −0.5 in the same footprint) is fitted the same way and reported only |
| **T3** rotation | J<sub>φ</sub>/J<sub>tot</sub> from the kinematics file, joined on `source_id`; primary sample 3 < R<sub>apo</sub> < 7 kpc; 1000 bootstrap resamples. (a) the mean over all stars with [M/H] < −2; (b) the mean for −1.1 < [M/H] < −0.9; (c) the 10–90% width of a logistic fit to the means in 0.2 dex bins centred on −2.0, −1.8, …, −0.6. Known-answer width w₀ (section 4.5) | **(a)**, in this order, δ = 0.05: **no net rotation** if the 95% interval lies within [−0.05, 0.05] (more conservative than a two one-sided test at 90%; this takes precedence even if the interval excludes 0); **net rotation** if its lower end is above 0; **net counter-rotation** if its upper end is below 0; **undetermined** otherwise. **(b)** **rotation dominated** if the interval lies entirely above 0.5; **not rotation dominated** if entirely below 0.5; **undetermined** otherwise. **(c)** **undetermined (fit failed)** if the logistic fit does not converge on the data; **sharp** if the width interval lies entirely below w₀ + 0.1 dex; **gradual** if entirely above max(0.4 dex, w₀ + 0.1 dex); **undetermined** otherwise; w₀ is the primary one (from per-star [M/H] errors if the file gives them, otherwise from a 0.1 dex blur), the 0.15 and 0.2 dex variants are reported. The all-R_apo sample is reported as a variant with its own labels |
| **T4** leverage of the metallicity scale | under variants (i) [M/H] ± 0.1 dex; (ii) added Gaussian noise of 0.1 and 0.2 dex (10 realisations each); (iii) T<sub>eff</sub>–log g edge removed within each 0.25 dex [M/H] bin (1st–99th and 5th–95th percentiles): the T2a version (ii) σ (point estimate on the shifted, noisy or trimmed [M/H] < −1.5 sample; version (i) reported), the T3 (a) and (b) labels of the primary sample, and the T6 mass with R22's own choices. Counts: elasticity Δln N per 0.1 dex against the slope-only prediction from the observed metallicity distribution | **robust** if, in every variant, σ changes by less than 0.3 kpc, the T3 (a) and (b) labels are unchanged, and the T6 mass (R22's choices) changes by less than a factor 3; in variant (ii) a label counts as changed if it differs from the baseline in at least 6 of the 10 realisations, and σ and the mass are the medians over the 10; a change into or out of "undetermined" in a downstream label counts as a change; the σ condition is skipped, and this is stated, when T2 is undetermined for missing data in the baseline. **sensitive** otherwise, naming the variants and quantities. Counts carry no label; a count that changes by more than a factor 2 in variant (ii) at 0.1 dex is flagged "dominated by scatter from above" (a heuristic) |
| **T5** GSE and halo stars | among the kinematics-file stars with [M/H] < −1.5: the fraction g with e ≥ 0.75 and R<sub>apo</sub> ≥ 10 kpc, and the fraction a₅ with R<sub>apo</sub> < 5 kpc; variants −1.9 < [M/H] < −1.2 and [M/H] < −1.2; 1000 bootstrap resamples | **g:** **minor** if the interval lies entirely below 0.10; **moderate** if it lies within 0.10–0.25; **major** if entirely above 0.25; **undetermined** otherwise. **a₅:** **most apocentres below 5 kpc confirmed** if the interval lies entirely above 0.5; **not confirmed** if entirely below; **undetermined** otherwise |
| **T6** mass | M = N × m<sub>giant</sub> × f_bright × f, section 4.8 | no label: a table of M under each choice, and whether R22's own choices (N(< −1.5), 800 M☉, f_bright = 1, f = 2.5) with our count give at least 5×10⁷ M☉ |

**Overall reading.** Two readings, each formed mechanically from the labels.
- **Reproduction.** **"Not reproduced"** if any of these holds: T1's abstract is not reproduced; T2a's
  reproduction label is not reproduced; T3 (a) is net rotation or net counter-rotation; T3 (b) is not
  rotation dominated (a clear contradiction of R22's statement is not "partly"). **"R22's numbers
  reproduce from the public sample"** if T1's abstract is reproduced, T2a's reproduction label is
  reproduced, T3 (a) is no net rotation and T3 (b) is rotation dominated. **"Partly reproduced"**
  otherwise (an undetermined T3 label, or T2a's reproduction label undetermined for missing data),
  listing the tests.
- **Robustness of R22's picture.** **"Holds under our checks"** if T2a's σ of the population is
  consistent with 2.7 kpc, T2b's 5 kpc fraction is confirmed, T4 is robust, T5's g is minor or moderate
  and a₅ is confirmed. **"Challenged"** if T2a's σ is different, T2b's 5 kpc fraction is not confirmed,
  T4 is sensitive, T5's g is major or a₅ is not confirmed (naming which). **"Undetermined"** otherwise,
  naming the undetermined tests.

T2b's shape label, T3 (c) and T6 are reported separately and do not enter the readings.

**What would change our mind about the method.**
- If the load checks show that the metallicity file is not R22's sample (total below 1.0 million, or
  1% or more duplicated `source_id`s), the run stops and the reading is fixed by a dated amendment.
- If a known-answer check fails, the label it guards is undetermined, as stated in the table; the bias
  is reported, and a method change is possible only as a dated amendment followed by a new run.
- If the files lack parallaxes or photometry, T2 and the parallax-based parts of T6 are undetermined
  unless the user agrees to the server-side addition (section 3).

## 3. Data (with size estimate)

| Input | Source (service / URL) | Selection | Est. rows / size |
|---|---|---|---|
| R22 metallicity file `xp_gc_mh.csv` | Zenodo record 7035810 (version v0.1; concept DOI 10.5281/zenodo.7035809, the one R22 cite), CC BY 4.0, via `ctx.http` (`https://zenodo.org/records/7035810/files/xp_gc_mh.csv`; the exact download URL is confirmed on the record page at implementation), MD5 7257c98622573a4a625571fc973859c5 | all rows | about 1.5 million rows ("1.5 million stars"), 98.5 MB |
| R22 kinematics file `xp_gc_kinematics.csv` | same record, `https://zenodo.org/records/7035810/files/xp_gc_kinematics.csv`, MD5 b220c27aacff1f2f03d5a1f2b5fca147 | all rows | about 1.2 million rows ("1.2 million stars"; R22 Section II.2: 1.58 million with RVS velocities, 1.25 million with RVS velocities and ϖ/σ_ϖ ≥ 5; Section II.4: orbits for about 1.25 million, with δv<sub>RVS</sub> < 5 km/s), 115.3 MB |
| Optional: Gaia DR3 `source_id, l, b, parallax, parallax_error, phot_g_mean_mag, bp_rp` for the stars with [M/H] < −0.5 (the [M/H] < −1.5 stars for T2 and T6, plus the −1.5 to −0.5 stars for the reference fits and the T2b control population) | Gaia archive TAP, `gaiadr3.gaia_source`, via `ctx.tap`, queries on `source_id` lists of 2,000, sized first with `ctx.count` | only if load check L2 finds these columns missing, and only with the user's agreement (as run: section 4.13 — six columns without l, b, no count queries; 469,041 rows, about 23 MB, 235 queries) | the number of [M/H] < −0.5 stars, recorded at load (10⁵–10⁶ rows × 7 columns, about 10–40 MB, with proportionally more queries, about 50–500, counted first); if the user agrees only to the [M/H] < −1.5 stars (about 20,000 rows, 1–2 MB, about 10 queries), the reference fits and the control population are "not computed", the empirical luminosity function uses the [M/H] < −1.5 stars with ϖ/σ_ϖ > 10 (the isochrone variant if fewer than 500), and nothing else changes |

**The exception and the budget mechanism.** The two files exceed the 50 MB single-download limit and
together the 200 MB study budget. The user agreed on 2026-11-21 to download them once, keep them in the
system cache outside the project, and exceed the study budget for these two files (recorded in
`TODO.md`, T-021; `log.md`, 2026-11-21; plan
[`design/028-plan_*`](https://github.com/sudoghut/astrolab/blob/main/design/028-plan_m12-poor-old-heart-paper-study.md)).
- The per-file limit is lifted with `cap_consent` (T-038), naming that consent.
- The study budget needs a new core-library capability, built in the implementation stage with
  dual-gate review: a consent-gated budget exception for named files, mirroring `cap_consent`. It removes
  only the named files' bytes from a run's budget (it does not raise the budget), records the consent in
  the provenance, and changes no limit in `astrolab/config.py`. `--refresh`, and explorations run with
  refresh, must not re-download the two files. If the cache evicts a file, a new download needs the
  user's agreement again. The run cannot start until this mechanism has passed review.
- The optional TAP addition fits the normal budget once the named-file exception removes the two files'
  bytes. It is an additional fetch, made only with the user's agreement, and it must run before
  2026-11-25 or after the Gaia DR4 release day (the Gaia archive is announced offline from 2026-11-25 to
  12-02).

**Load-time checks** (before any test; each result is written to `results/load.json`).
- **L1 checksums.** Both MD5s must match. *Failure:* stop.
- **L2 columns.** The columns are mapped by name to `source_id`, [M/H], T<sub>eff</sub>, log g (metallicity
  file) and `source_id`, J<sub>R</sub>, J<sub>φ</sub>, J<sub>z</sub>, eccentricity, R<sub>apo</sub>, and, if present, positions and velocities
  (kinematics file); the mapping is recorded. Also recorded: whether `l, b`, parallax, its error, G and
  BP − RP are present. *Failure:* without `source_id` or [M/H], stop; if several columns are candidates
  for one quantity, stop and fix the mapping by dated amendment; without actions, eccentricity or R<sub>apo</sub>,
  T3 and T5 are undetermined (data not in the files); without parallaxes or photometry, see the
  optional TAP row.
- **L3 rows and duplicates.** Total rows of each file recorded. *Failure:* 1% or more duplicated
  `source_id`s: stop (section 2); below 1%: all copies of a duplicated `source_id` are dropped and the
  number recorded.
- **L4 join.** The fraction of kinematics rows whose `source_id` is in the metallicity file is
  recorded; below 99%, the join uses the matched rows and the fraction is stated.
- **L5 units and signs.** Among stars with [M/H] > −0.5 in the kinematics file, the median J<sub>φ</sub> must be
  positive and the median R<sub>apo</sub> between 2 and 15 (kpc). *Failure:* if the median J<sub>φ</sub> is negative, the
  sign of J<sub>φ</sub> is flipped and recorded; if it is exactly zero, stop and amend; if R<sub>apo</sub> is out of range, its unit is identified from the file's
  header and recorded by dated amendment before any test.
- **L6 cuts between R22's query and the file.** Where the columns exist, histograms of ϖ (bins of
  0.01 mas), ϖ/σ_ϖ (0.1), BP magnitude and BP − RP (0.05 mag), l and b (0.5°) are compared with R22's
  query (parallax < 1 mas, |b| < 30°, |l| < 30°, BP < 15.5, 1.0 < BP − RP < 3.5, the luminosity cut). A cut
  on quantity X at c is declared if, inside the range R22's query allows, the histogram falls from at
  least 50 stars per bin to 0 at c. For ϖ/σ_ϖ, a cut is also declared if fewer than 0.01% of stars have
  ϖ/σ_ϖ < 1; this rule gives no value c and only feeds "undetermined (unmodelled selection)" or an
  amendment that adds the cut to the likelihood. A declared parallax-dependent cut (in ϖ or ϖ/σ_ϖ) not in section 4.3's likelihood makes
  T2a version (ii) "undetermined (unmodelled selection)", unless it is added to the likelihood by a dated
  amendment before any fit. Any declared tighter cut on another quantity (l, b, BP, BP − RP) is applied
  in the mocks.
- **L7 metallicity range.** Minimum, maximum and the 0.1th percentile of [M/H] are recorded, with the
  number of stars below −2.5.

## 4. Method

### 4.1 Coordinates and samples

- Galactocentric frame: R0 = 8.2 kpc, the Sun in the plane (z☉ = 0); x towards the Centre. These are our
  choices (R22 do not state theirs for eq. 1).
- Parallax zero point: ϖ<sub>corr</sub> = ϖ + 0.02 mas for the model; cuts apply to the raw ϖ.
- Metal-poor sample for T2: all stars of the metallicity file with [M/H] < −1.5.
- Kinematics sample for T3 and T5: kinematics-file stars joined to the metallicity file, used as given
  (no further cut).
- Random seeds are fixed and saved in the results.

### 4.2 T1

Direct counts on the metallicity file. Labels as in section 2. The bands are fixed above; Poisson noise
(√N, about 1% at 18,000) is reported and not used.

### 4.3 T2a

- **Density along a line of sight.** For star i at (l<sub>i</sub>, b<sub>i</sub>), the true parallax ϖ (mas) maps to the
  distance d = 1/ϖ (kpc) and Galactocentric radius R(ϖ). n<sub>i</sub>(ϖ) ∝ ϖ⁻⁴ ρ(x, y, z), here
  ρ = exp(−R²/(2σ²)). The likelihood is conditional on each star's direction; the footprint enters only
  through which stars are in the sample (and, in T2b, through the f₅ integral).
- **Grid.** 300 nodes, log-spaced in distance from 0.2 to 30 kpc. Check: doubling the nodes must change
  σ̂ by less than 0.01 kpc on the data; otherwise the grid is doubled until it does.
- **Version (i), R22 as written.** L<sub>i</sub> = ∫ n<sub>i</sub>(ϖ) N(ϖ<sub>corr,i</sub>; ϖ, σ<sub>ϖ,i</sub>) dϖ / ∫ n<sub>i</sub>(ϖ) dϖ, both over
  true distances 1–30 kpc. R22's eq. 1 needs a range and does not state one; ours is fixed now: the
  query's parallax < 1 mas taken as a range in true distance (1 kpc), and 30 kpc as an outer limit
  beyond which a Gaussian of a few kpc around the Centre contributes nothing.
- **Version (ii), selection on the observed parallax.** With cut_i = min(1 mas, 100·10^(0.2(0.9 −
  (G<sub>i</sub> − 1.5(BP − RP<sub>i</sub> − 1))))) mas on the raw parallax, and the raw parallax distributed as
  N(ϖ − 0.02, σ<sub>ϖ,i</sub>): L<sub>i</sub> = ∫ n<sub>i</sub>(ϖ) N(ϖ<sub>corr,i</sub>; ϖ, σ<sub>ϖ,i</sub>) dϖ / ∫ n<sub>i</sub>(ϖ) Φ((cut_i − ϖ + 0.02)/σ<sub>ϖ,i</sub>) dϖ, over
  0.2–30 kpc. Derivation of the selection term: ϖ is the true (zero-point-corrected) parallax; the raw
  parallax is ϖ<sub>raw</sub> = ϖ<sub>corr</sub> − 0.02 ~ N(ϖ − 0.02, σ<sub>ϖ,i</sub>), so the probability that the raw parallax
  passes the cut is P(ϖ<sub>raw</sub> < cut_i) = Φ((cut_i − (ϖ − 0.02))/σ<sub>ϖ,i</sub>) = Φ((cut_i − ϖ + 0.02)/σ<sub>ϖ,i</sub>). This is
  what "cuts on the raw ϖ" means here. The distance dependence that the BP < 15.5 limit and the
  luminosity cut introduce through the luminosity function is not in this likelihood; the mocks measure
  its effect.
- **Fit.** σ by bounded one-dimensional minimisation (Brent) on 0.5–10 kpc. A data fit within 0.05 kpc
  of a bound is "at the bound": version (i) is then not reproduced and version (ii) undetermined (fit at
  bound). Bootstrap and mock fits at a bound are kept at the bound value.
- **Intervals.** 200 bootstrap resamples of stars (a floor).
- **Reference fits.** Versions (i) and (ii) for −1.5 < [M/H] < −1 and −1 < [M/H] < −0.5, reported only:
  point fits (no bootstrap or mocks), on a fixed random subsample of 50,000 stars where a bin has more
  (seed 12012, stated in the results).
- **Known-answer mocks** (100, a floor), generated before the data are fitted:
  - *Positions.* 3D positions drawn from the model (a spherical Gaussian with σ = 2.7 kpc around the
    Centre) over the query's field (|l| < 30°, |b| < 30°) and true distances 0.5–30 kpc; the likelihood
    integrates over 0.2–30 kpc, which contains this range.
  - *Luminosity function.* The LF sample is the metallicity-file stars with ϖ/σ_ϖ > 10 and [M/H] < −1
    (all metallicities if fewer than 500 such stars). For each LF star, M′ = G − 1.5(BP − RP − 1) +
    5 log10(ϖ_corr/100) and its observed BP − RP are taken; its colour is dereddened with the extinction
    model below at its own (b, d). Each mock star draws one LF star: its M′ and intrinsic colour. We
    assume that the luminosity function does not depend on distance. Limitation: the LF sample already
    passed M′ < 0.9, so stars scattered in from just fainter magnitudes are missing and the bias may be
    understated.
  - *Extinction.* A<sub>G</sub> = a·exp(−|b|/b_d)·min(d, 8 kpc)/8 kpc, with A<sub>BP</sub> and E(BP − RP) from the Gaia DR3
    extinction coefficients (fixed at implementation, recorded by dated amendment before any fit).
    (a, b_d) are chosen on a fixed grid (a from 0 to 5 mag in steps of 0.05; b_d from 1° to 20° in steps
    of 0.5°): at each grid point one mock is simulated (with the LF dereddened by the same (a, b_d)), and
    the median and 90th percentile of observed BP − RP are compared with the data's metal-poor stars in
    |b| bins 0–5°, 5–10°, 10–20°, 20–30° (8 statistics for 2 parameters); the grid point with the least
    sum of squared differences is kept, ties broken by the smallest a, then the smallest b_d.
  - *Observed quantities.* G and BP from M′, the colour and A at the mock distance; parallax errors drawn
    in 0.25 mag bins of G by resampling the data's σ_ϖ within the bin; then every cut (parallax < 1 mas,
    the luminosity cut, BP < 15.5, 1.0 < BP − RP < 3.5, and any tighter cut declared by L6) applied to the
    simulated observed quantities.
  - *Size.* Mock stars are drawn until the post-cut count equals the data's number of [M/H] < −1.5 stars.
  Both versions are fitted to every mock; the bias is median(σ̂) − 2.7 kpc, with a bootstrap standard
  error over mocks.
- If parallaxes or photometry are missing (L2) and not fetched, T2a and T2b are "undetermined (data not
  in the files)".

### 4.4 T2b

- **Likelihood.** The version (ii) likelihood of section 4.3, conditional on each star's direction,
  applied to the stars at latitude |b| ≥ 5° (variants 3° and 8°, reported); ρ is replaced by each model.
- **Models.** Spherical Gaussian (σ); flattened Gaussian exp(−(x² + y² + z²/q²)/(2σ²)) with q in 0.2–1.5;
  flattened cored power law (r<sub>q</sub>² + r<sub>c</sub>²)^(−α/2), r<sub>q</sub>² = x² + y² + z²/q², with r<sub>c</sub> in 0.05–3 kpc, α in
  1–8, q in 0.2–1.5 (Kurbatov et al. 2024's single-component slope 3.4 and Aurora slope 4.5 are quoted
  for comparison).
- **Fits.** Nelder–Mead from 5 starts (the spherical σ̂ with q = 1, and four draws within the parameter
  ranges), the best kept. ΔBIC = 2ΔlnL − Δk·ln N in favour of the more complex model, with N the number
  of stars at |b| ≥ 5° and Δk = 1.
- **Profile interval of q.** q on a grid of step 0.05 over 0.2–1.5 (27 points), σ refitted at each.
  The value at q̂ is the Nelder–Mead flattened fit (σ fitted there); the profile is the grid values plus
  that node, and lnL_max is the larger of that fit and the best grid value. The 95% interval is where
  2Δ = 2[lnL_max − lnL_profile(q)] ≤ 3.84; its ends are found by linear interpolation of 2Δ between
  adjacent nodes. If 2Δ crosses 3.84 more than twice, the interval is [lowest crossing, highest
  crossing], including any interior region above 3.84, and is reported with a flag. If 2Δ stays below 3.84 at q = 0.2 or q = 1.5, that end of the interval is the
  grid edge. Check: lnL_profile(1.0) must equal the
  spherical fit's lnL (to 0.01). Used for the step-1 label on the data and in every mock.
- **Bootstrap.** 200 resamples of the |b| ≥ 5° stars, each refitting all three models (5 starts each);
  they give the f₅ interval of whichever model is chosen and the bootstrap q interval reported alongside.
- **Mocks** (100 each, floors), generated as in section 4.3 and cut at |b| ≥ 5°:
  - false positive: q = 1, σ = 2.7 kpc, with a completeness c(b, d) = 1 − 0.5·exp(−(|b| − 5°)/5°)·
    min(d, 8 kpc)/8 kpc applied as a random thinning. c(b, d) is deliberately not in the fitted
    likelihood. The check's scope is robustness to this specified completeness, which falls towards the
    plane and with distance, not to every possible unmodelled selection. If the data's σ̂ (T2a version
    (ii)) differs from 2.7 kpc by more than 0.2 kpc, a second set of 100 false-positive mocks is
    generated at σ̂, and the check must pass in both sets;
  - power: q = 0.5, σ = 2.7 kpc;
  - step 2 (only if step 2 is reached, after step 1 on the data): the best-fitting flattened Gaussian;
    the step-2 label is evaluated in every step-2 mock, whatever its step-1 outcome.
  If the false-positive or the power check fails, step 2 and its mocks are skipped and reported as not
  run.
- **5 kpc fraction.** f₅ = the model's star fraction within r < 5 kpc of the Centre (3D, all directions;
  the power law normalised within 18 kpc).
- **Control population.** Giants with −1 < [M/H] < −0.5 at |b| ≥ 5°, fitted with the same three models
  (5 starts each) and the q profile, point fits only (no bootstrap or mocks), on a fixed random subsample
  of 50,000 stars if there are more (seed 12012); reported only.

### 4.5 T3

- **Quantity.** J<sub>φ</sub>/J<sub>tot</sub> with J<sub>tot</sub> = √(J<sub>R</sub>² + J<sub>φ</sub>² + J<sub>z</sub>²), from the file's actions (sign fixed by L5).
  If the file gives positions and velocities, mean v<sub>φ</sub> is reported too, also with R0 = 8.0 and 8.4 kpc;
  the actions themselves are not recomputed.
- **Samples.** Primary: 3 < R<sub>apo</sub> < 7 kpc. Variant: all R<sub>apo</sub> (its own labels, reported).
- **Statistics.** (a) mean over [M/H] < −2; (b) mean over −1.1 < [M/H] < −0.9; (c) means in 0.2 dex bins
  centred on −2.0, −1.8, …, −0.6 (8 bins), fitted with f = a + (b − a)/(1 + exp(−([M/H] − m)/s)),
  s in 0.01–2 dex, by least squares weighted by the bins' variances; the variances come from a first
  bootstrap pass of 1000 resamples and are then held fixed. Width = 2 ln 9 · |s|. A fit with s at a bound
  or not converged counts as not converged: on the data, T3 (c) is "undetermined (fit failed)"; in a
  bootstrap resample, it is kept at the bound value and the number of such resamples is reported. The
  labelled intervals come from a second pass of 1000 bootstrap resamples (a floor), refitting (c) each time.
- **Known answer w₀.** 100 mocks: each star keeps its [M/H] as the true value, gets J<sub>φ</sub>/J<sub>tot</sub> = 0 below
  −1.0 and 0.8 above, plus Gaussian scatter with the data's standard deviation in its bin (stars outside
  the 8 bins use the nearest bin's); the observed [M/H] is the true value plus N(0, e) with e the star's
  error if the file gives it (primary), otherwise 0.1 dex (primary when there are no errors), and 0.15,
  0.2 dex (variants); the mock is binned and fitted exactly as the data; w₀ = median width over the 100
  mocks (about 0.30 dex expected for 0.1 dex).

### 4.6 T4

- Variants: (i) [M/H] + 0.1 and − 0.1; (ii) [M/H] plus N(0, 0.1) and N(0, 0.2), 10 noise realisations
  each; (iii) in each 0.25 dex [M/H] bin, remove stars outside the 1st–99th (and, separately, 5th–95th)
  percentiles of T<sub>eff</sub> or of log g.
- In each variant (each realisation in (ii)): T1 counts (elasticity); T2a σ in both versions, as point
  estimates on the variant's [M/H] < −1.5 sample (no new mocks or bootstrap); the T3 (a) and (b) labels of
  the primary sample (1000 new bootstrap resamples); the T6 mass with R22's choices. In variant (ii), σ
  and the mass are the medians over the 10 realisations, and a T3 label counts as changed if it differs
  from the baseline in at least 6 of them.
- Elasticity: Δln N per 0.1 dex shift; the slope-only prediction is ln 10 × (d log10 N/d[M/H]) at the
  cut, from the observed cumulative distribution over ±0.2 dex.

### 4.7 T5

Fractions g and a₅ over the joined kinematics stars with [M/H] < −1.5 (variants −1.9 < [M/H] < −1.2 and
[M/H] < −1.2), 1000 bootstrap resamples (a floor). The RVS, ϖ/σ_ϖ ≥ 5 and δv<sub>RVS</sub> < 5 km/s selection
favours the near side of the Centre and so biases R<sub>apo</sub>; this is stated with the result. The effect of
removing the g stars on the T1 count and the T6 mass is reported, extrapolating the RVS-subsample
fraction to the whole tail (an assumption).

### 4.8 T6

- N: N(< −1.5) from T1, and N × (1 − g) with g from T5.
- m<sub>giant</sub>: 800 M☉ (R22), 1,000 and 2,000 M☉ (our reading of the M4 numbers).
- f_bright: the fraction of the [M/H] < −1.5 stars with ϖ_corr/σ_ϖ > 5 whose colour-corrected
  M<sub>G</sub> = G − 1.5(BP − RP − 1) + 5 log10(ϖ<sub>corr</sub>/100) is below 0.5 (the ϖ/σ_ϖ cut biases this towards
  nearer stars; stated); without parallaxes or photometry, f_bright = 1 and "not computed".
- f: 1 and 2.5.
- Output: a table of M for every combination, and whether R22's choices (N(< −1.5), 800, f_bright = 1,
  2.5) give at least 5×10⁷ M☉.

### 4.9 Explorations (no verdict)

Entries for README section 8, run with `python -m astrolab explore`, not part of the formal run:
σ per [M/H] bin (−2.5 to −2, −2 to −1.5, −1.5 to −1); an exponential slope fitted to the counts below
[M/H] = −2, compared with Chen et al. 2025's k ≈ 0.6–2.0 (only about 0.5 dex of their range overlaps);
J<sub>φ</sub>/J<sub>tot</sub> against [M/H] next to the old-disc regime ("older than the disc" cannot be tested here); the
metal-poor stars split by T5 orbit class, compared in extent and rotation (the proto-Galactic reading
cannot be tested here).

### 4.10 Cost and order

- **Order.** Download (once, under the budget exception) → L1–L7 → the extinction grid → the T2a
  known-answer mocks and the T2b false-positive and power mocks (they use the data's directions,
  magnitudes, colours and errors, but fit no model to the data's parallaxes) and the T3 w₀ mocks → T1 →
  T2a → T2b step 1 on the data → T2b step-2 mocks (only if step 2 is reached) → T2b step 2 → T3 → T5 →
  T6 → T4.
- **Cost.** A likelihood evaluation over about 20,000 stars × 300 nodes takes of order 0.1 s; a
  one-parameter fit about 25 evaluations, a two-parameter fit about 150, a three-parameter fit about 300
  (each per start).
  - Extinction grid: 101 × 39 ≈ 3,900 simulated mocks (no likelihood), about 1 hour.
  - T2a: 2 versions × (1 + 200 bootstrap + 100 mocks) one-parameter fits, about 30 minutes.
  - T2b bootstrap: 200 × (25 + 5 × 150 + 5 × 300) ≈ 455,000 evaluations, about 12.5 hours.
  - T2b mocks: per mock, the spherical fit, the flattened fit (5 starts) and the q profile (27 × 25);
    200 mocks ≈ 300,000 evaluations, about 8.5 hours; step-2 mocks (if reached) add the power-law fit,
    100 × (5 × 150 + 5 × 300) ≈ 225,000 evaluations, about 6 hours.
  - T3 (two bootstrap passes, 100–300 w₀ mocks), T1, T5, T6: minutes. T4: about 8 variants (10
    realisations in (ii)) × (2 one-parameter fits + T3), about 1 hour.
  - Reference fits and control population (point fits on at most 50,000 stars, about 0.25 s per
    evaluation): 2 bins × 2 versions × 25, plus 3 models × 5 starts and the q profile, about 3,000
    evaluations, about 15 minutes.
  - Second false-positive set (only if the data's σ̂ differs from 2.7 kpc by more than 0.2 kpc): 100 ×
    (25 + 5 × 150 + 27 × 25) ≈ 145,000 evaluations, about 4 hours.
  - Total about 30 hours on one core, or about 34 hours with the second false-positive set (the upper
    bound); if the false-positive or power check fails, step 2 and its mocks are not run (about 24–28
    hours). A short timing run measures it before the formal run.
- **Floors.** 200 bootstrap resamples (T2a, T2b), 1000 per pass (T3), 1000 (T5); 100 mocks per check
  (T2a, T2b, T3 w₀). These are not reduced. Because the projected time exceeds 12 hours, the run is
  checkpointed and continued in later idle periods; the counts stay.
- **Scheduling.** The formal run waits until no other study is running.
- **Results** (`results/`): `load.json`, `t1.json`, `t2.json`, `t3.json`, `t4.json`, `t5.json`,
  `t6.json`, `summary.json`, each below 1 MB (binned or summarised; no per-star tables).

### 4.11 Systematics we know about but do not test

- Purity of the metal-poor tail against independent spectroscopy (`gap_pure`; renamed `stat_pure` on
  2026-11-25 after the referee, section 6 point 12): no unbiased
  spectroscopic subset is available (APOGEE is the training set; PIGS was pre-selected as metal-poor;
  GSP-Spec does not reach low [M/H]).
- The full selection function (dust map, crowding, XP completeness) beyond the latitude cut and the
  mock extinction model; the T2a bias gate is tested at σ = 2.7 kpc only.
- R22's potential, used for the actions and orbital parameters, taken as given.
- Ages and α abundances (not in the files).

### 4.12 Amendments before any fit (2026-11-21)

Implementation choices fixed on 2026-11-21 while writing `run.py` and its helper modules, before any data
file was downloaded or read (no fit has been made). Sections 1–4.11 are unchanged; where they leave a
detail open, it is fixed here. (This subsection replaces the earlier placeholder "4.12 Amendments before the
run: None yet.")

1. **L2 column names.** A column name is reduced to lower-case letters and digits ("[M/H]" → "mh",
   "phot_g_mean_mag" → "photgmeanmag") and compared with fixed candidate lists in `data012.py`
   (`MH_CANDIDATES`, `KIN_CANDIDATES`; for example [M/H]: mh, mhxgboost, mhxgb, xgbmh, xgboostmh, mhpred, mhxp,
   metallicity, feh; J<sub>φ</sub>: jphi, lz, actphi, actionphi, jphikpckms; R<sub>apo</sub>: rapo, apo, apocenter, apocentre, rmax).
   Several matches for one quantity, or no `source_id` or [M/H], stop the run (section 3, L2). T<sub>eff</sub> and log g
   are needed only for T4 variant (iii), which is "not computed" without them.
2. **Positions.** If the metallicity file has no l, b but has ra, dec, l and b are computed with astropy
   (ICRS to Galactic). l is used in (−180°, 180°].
3. **L6 detection.** Histograms run over the populated range inside R22's allowed range, with bin edges at
   multiples of the bin width. A cut at c is declared where the outermost populated bin on one side has at
   least 50 stars and every bin beyond it, up to the end of the allowed range, is empty (an empty bin inside
   the populated range is a hole, not a cut; R22's own limits are range ends, not cuts). L6 uses all stars of
   the metallicity file and the raw parallax. Every declared cut with a value (including parallax-dependent
   ones) is applied in the mocks (section 4.3, "any tighter cut declared by L6").
4. **T2 sample and grid.** Stars with a non-finite l, b, ϖ, σ<sub>ϖ</sub>, G or BP − RP, or σ<sub>ϖ</sub> ≤ 0, are left out of the
   T2 likelihoods and counted (`t2.json: sample.n_dropped_nonfinite`). Metallicity bins are lo ≤ [M/H] < hi.
   The integrals are trapezoid sums in parallax over the log-spaced nodes; version (i) has its own 300 nodes
   log-spaced over 1–30 kpc, version (ii) 300 over 0.2–30 kpc. The node-doubling check is applied to both
   versions and stops at 1,200 nodes (memory: about 0.4 GB per likelihood at 20,000 stars); if it has not
   converged there, `t2.json: grid_check.passed` is false. Convergence is recorded per version
   (`grid_check.converged`): if version (i) has not converged, T2a's reproduction label is "undetermined (grid
   not converged)"; if version (ii) has not, T2a's σ of the population, T2b's shape and f₅ and T4's σ condition
   are (T4 is then that label unless another condition makes it "sensitive"). Either way both readings carry
   `pending_amendment` (with the reason codes `grid_not_converged_i` / `_ii`) and wait for a dated amendment. The
   mocks are fitted at 300 nodes before the data fit (section 4.10 order); if the check adopts more nodes,
   every mock is regenerated from its seed and refitted at the adopted number. The parallax Gaussian of each
   star is stored relative to its largest node (its logarithm kept separately), so a parallax outlier does not
   underflow in the single-precision matrices.
5. **Luminosity function.** The LF sample's ϖ/σ_ϖ > 10 uses the raw parallax (section 4.1: cuts on the raw ϖ).
   Each LF star's M′ is turned into an intrinsic M<sub>G0</sub> = M′ + 1.5(BP − RP − 1) − A<sub>G</sub>, intrinsic colour
   BP − RP − E(BP − RP) and intrinsic BP − G, with the extinction model at its own (b, d = 1/ϖ_corr). A mock
   star at distance d gets G = M<sub>G0</sub> + μ(d) + A<sub>G</sub>, BP − RP = colour₀ + E(BP − RP), BP = G + (BP − G)₀ + (A<sub>BP</sub> − A<sub>G</sub>).
   This needs BP magnitudes in the file (the mocks apply BP < 15.5); without them the run stops at L2 like the
   other missing T2 columns. The optional TAP addition of section 3 therefore also fetches
   `phot_bp_mean_mag` (documentation only: the addition is still made only with the user's agreement).
6. **Extinction coefficients.** Constant ratios A<sub>G</sub> : A<sub>BP</sub> : A<sub>RP</sub> = 0.789 : 1.002 : 0.589 per unit A<sub>V</sub>
   (Wang & Chen 2019, ApJ 877, 116), so A<sub>BP</sub> = 1.270 A<sub>G</sub> and E(BP − RP) = 0.523 A<sub>G</sub>. This simplifies the
   colour-dependent Gaia DR3 law.
7. **Extinction grid.** Each grid point simulates one spherical mock at σ = 2.7 kpc with as many stars as the
   T2 sample, all grid points with the same random seed (common random numbers, so the comparison between
   grid points is not dominated by mock noise). The |b| bins are [lo, hi). A statistic missing in the mock or
   the data but not both (an empty |b| bin) adds a penalty of 100 instead of being dropped. Finished rows of
   the grid (one value of a) are checkpointed, so a pause loses at most one row.
8. **Mock parallax errors.** σ<sub>ϖ</sub> is resampled from all stars of the metallicity file in the mock star's 0.25 mag
   G bin (the nearest populated bin if it is empty); the raw parallax is 1/d − 0.02 + N(0, σ<sub>ϖ</sub>).
9. **T2b fits.** Nelder–Mead with bounds (xatol 10⁻⁴, fatol 10⁻⁴, at most 3,000 evaluations per start); σ of the
   flattened Gaussian on 0.5–10 kpc as in T2a. The power law's first start is r<sub>c</sub> = 1 kpc, α = 3.4, q = the
   flattened fit's q; the four other starts of every model are uniform draws within its ranges. ΔBIC uses the
   number of stars fitted (the data's |b| ≥ 5° stars, or the mock's size). T2b mocks have as many stars as the
   data at |b| ≥ 5°. The data's power-law fit is always made and reported; it is labelled only at step 2. The
   latitude variants (3°, 8°) are point fits of the three models with the q profile, reported only. The
   bootstrap resamples the |b| ≥ 5° stars. The data's power-law fit is made together with the step-1 fits,
   before the step-2 mocks (section 4.10 lists step 2 after them); the step-2 mocks are drawn from the
   flattened-Gaussian fit and do not depend on the power-law fit, so the order does not change any number.
10. **Bounds.** σ is "at a bound" within 0.05 kpc of 0.5 or 10 kpc (section 4.3); the logistic s is at a bound
    within 0.1% of 0.01 or 2 dex.
11. **T3 bootstrap.** Each resample of the N stars of a T3 sample draws K ~ Binomial(N, n/N) stars uniformly
    from the n stars with [M/H] < −0.5 (the only ones any T3 statistic uses); this equals resampling all N in
    distribution. Bins are [c − 0.1, c + 0.1).
12. **Logistic fit.** Bins without stars or with zero bootstrap variance are left out; fewer than 5 usable bins
    count as not converged. Starting values: a and b the means of the first and last two bins, m = −1.2, s = 0.1
    (bounded trust-region least squares, `scipy.optimize.least_squares`). If no bootstrap resample gives a
    width, T3 (c) is "undetermined". T1's total counts the rows with a finite [M/H]; rows without one are
    reported (`t1.json: counts.n_nonfinite_mh`).
13. **w₀ mocks.** Made on the primary sample; mock J<sub>φ</sub>/J<sub>tot</sub> values are not clipped to [−1, 1]; the all-R_apo
    variant uses the primary w₀. The per-bin scatter is the standard deviation of the data's J_φ/J_tot in the
    bin of the star's [M/H].
14. **v<sub>φ</sub>.** From the file's v<sub>φ</sub> column, or from Galactocentric x, y, v_x, v_y, with the sign set so that the
    median of the [M/H] > −0.5 stars is positive. The R0 = 8.0 and 8.4 kpc variants are recomputed with
    astropy from heliocentric ra, dec, ϖ + 0.02, proper motions and radial velocity when the kinematics file
    has them (z☉ = 0, solar motion (11.1, 245, 7.3) km/s), otherwise "not computed".
15. **T4.** Noise is drawn per star of the metallicity file and the joined kinematics stars inherit it. Trimming
    keeps T_eff and log g within the percentiles (inclusive) of each 0.25 dex bin. The elasticity is reported at
    the cuts −2, −1.5 and −1. The "dominated by scatter from above" flag uses the median count over the ten
    0.1 dex realisations, a change by more than a factor 2 either way.
16. **Running.** Seeds: a base seed 20261121 with a named stream per task, and 12012 for the subsamples. The
    Zenodo URLs with `?download=1` were confirmed on the record page on 2026-11-21. The two files are fetched
    with `cap_consent` and `budget_consent` (both citing T-021 and this study's log); `allow_download` is true only
    when `PARAMS["first_download"]` is set (section 8). A formal run refuses counts below the floors of section
    4.10, a partial run (`parts` other than all six) and grid sizes other than the pre-registered ones. A paused
    run continues from its checkpoints: the checkpoint key hashes the effective PARAMS without the run-only keys
    (including `first_download`), the helper modules and `run.py` without its PARAMS literal, and the files'
    checksums. Each restart computes at least one checkpointed unit before the time guard can pause it. If L2
    finds T2 columns missing, the run stops and asks for the user's decision on the optional TAP
    addition (`PARAMS["t2_missing_ok"]` is set only if the user declines it).

### 4.13 Amendments after the download, before any fit (2026-11-23)

The formal first run of 2026-11-23 downloaded the two files (L1: both MD5s match) and stopped at L2. **Seen
before this amendment:** the column headers of both files (metallicity file: `source_id, ra, dec,
teff_xgboost, logg_xgboost, mh_xgboost_rgb`; kinematics file: `source_id, x, y, z, v_x, v_y, v_z, j_r, j_phi,
j_z, r_apo, ecc`), the first data row of each, and, to size the TAP addition for the user, the number of rows
of the metallicity file and of stars below three [M/H] values (1,586,888 rows; 469,041 below −0.5, 100,458
below −1.0, 30,589 below −1.5; no non-finite [M/H]). No other value was looked at and no fit was made.
The count below −1.5 is T1's own N(< −1.5) and an input of T6; it was seen before the formal run, and no
rule or threshold is changed here (T1's and T6's rules are those of sections 2 and 4.2, 4.8).
Sections 1–4.12 are unchanged except as stated here.

1. **L2 name of [M/H].** `mh_xgboost_rgb` (normalised `mhxgboostrgb`) is added to the [M/H] candidates in
   `data012.py`. It is the file's only metallicity column, and no other column matches any [M/H] candidate, so
   the mapping is not ambiguous. The kinematics columns map with the existing lists.
2. **The user's decision on the TAP addition.** The metallicity file has no ϖ, σ<sub>ϖ</sub>, G, BP − RP or BP; it has
   ra, dec (l, b by 4.12 item 2). On 2026-11-23 the user agreed in chat to the full addition (offered: the
   full addition, the [M/H] < −1.5 stars only, or none). `PARAMS["gaia_addition"]` is true; `t2_missing_ok`
   stays false.
3. **The addition as run.** `gaiadr3.gaia_source`, columns `source_id, parallax, parallax_error,
   phot_g_mean_mag, bp_rp, phot_bp_mean_mag`, for the stars with [M/H] < −0.5 after L3 (469,041), on sorted
   `source_id` lists of 2,000 (235 queries) through `ctx.tap`, charged to the study budget. Against
   section 3's row: (a) `phot_bp_mean_mag` is fetched, as 4.12 item 5 already states; (b) l and b are not
   fetched: they come from the file's ra, dec for every star (4.12 item 2); (c) there is no `ctx.count`: a
   query lists at most 2,000 distinct `source_id`s and `gaia_source` has one row per `source_id`, so it
   returns at most that many rows, and `max_rows` is set to the list length so the guard refuses anything
   larger; the total is bounded by 469,041 rows × 6 columns (about 23 MB as 8-byte values). A count per
   list would double the number of queries and add nothing.
4. **Stars without the columns.** Stars with [M/H] ≥ −0.5 get no ϖ or photometry (NaN), and stars the
   archive does not return (none expected) are left out by 4.12 item 4; the numbers are recorded
   (`load.json: L2.addition`). A duplicated `source_id` in the reply, or one not asked for, stops the run.
   Every test that uses these columns selects stars below −0.5 (the T2 sample below −1.5, the reference fits
   −1.5 to −0.5, the T2b control −1.0 to −0.5, the LF below −1.0, T6 below −1.5), except two inputs that
   section 3 and 4.12 define on all stars of the file, which now use the stars with [M/H] < −0.5: L6's
   histograms of ϖ, ϖ/σ_ϖ, BP and BP − RP and the ϖ/σ_ϖ < 1 fraction rule (4.12 item 3; l and b still
   use every star; the fraction on this subset can differ from the whole file's in either direction), and the mock
   parallax-error sampler of 4.12 item 8 (and the LF fallback "all metallicities" in `run.mock_inputs`).
   T4's noise variants select the T2 sample on perturbed [M/H]; a star from [M/H] ≥ −0.5 scattered below
   −1.5 (a 5σ jump at 0.2 dex, about 0.3 stars expected) has no parallax and is left out.
5. **When.** The queries run before 2026-11-25, when the Gaia archive goes offline until the DR4 release
   day; their results are cached (Gaia DR3 does not change), so later runs and explorations read the
   cache. If they cannot finish in time, the run is repeated after the release day with nothing changed
   (completed queries stay cached). While the archive is offline, `--refresh` must not be used: it would
   query all 235 lists again and fail.
6. **Code and tests.** `run.gaia_addition` (called from the load step after L3, before l and b are
   computed); `test_s012_run.py`: `test_gaia_addition` (only [M/H] < −0.5, sorted, each id once, lists of
   at most the chunk size with `max_rows` equal to the list length, an unmatched id recorded, the pipeline
   completes on the merged columns), `test_gaia_addition_duplicate_stops` and
   `test_gaia_addition_unasked_id_stops`.
7. **f_bright without photometry (gate-2 review of this amendment).** The archive can return a parallax with
   no G or BP − RP. Such stars are left out of f_bright (section 4.8) instead of counting as faint, and the
   number of them among the stars passing f_bright's ϖ<sub>corr</sub>/σ<sub>ϖ</sub> > 5 cut is recorded (`t6.json`:
   `n_no_photometry`); T2 already leaves them out (4.12 item 4). The mock parallax-error sampler (4.12 item 8)
   needs only G and σ<sub>ϖ</sub>, so stars without BP or BP − RP stay in it (`err_stars` counts its stars).
8. **Service (2026-11-23, after this amendment passed review).** The first live query found the ESA Gaia
   archive already in its downtime (every TAP request returned an "ESDC Archives downtime" page, two days
   before the announced 2026-11-25). The addition is therefore served by NOIRLab Astro Data Lab's mirror of
   the same table (`ctx.tap` service `datalab`, table `gaia_dr3.gaia_source`, same column names; the values are
   Gaia DR3's, not compared with the ESA archive here because it is offline). This replaces item 3's table
   and item 5's timing for the addition (the `--refresh` caution of item 5 now concerns only the two Zenodo
   files); everything else in items 3–7 is unchanged. Every id comes from Gaia DR3, so `n_unmatched` is
   expected to be 0; a non-zero count would point to an incomplete mirror. Seen while testing the mirror
   (two queries through `fetch.tap`: the first 5 ids, 39 s, and the first 2,000-id list, 5.7 s): the six
   columns of the first three stars, and, as a check for sentinel values on that cached list, the ranges of
   the five columns (no NULL; σ<sub>ϖ</sub> > 0; G 8.1–15.4, BP − RP 1.00–3.47, BP ≤ 15.50, ϖ −1.11 to 0.97 mas). The
   run reuses that cached list, so its provenance entry carries the diagnostic's note; the others record the
   mirror.

### 4.14 R22-CHK: the J<sub>φ</sub>/J<sub>tot</sub> curve and the count definition (2026-11-29, T-070), pre-registered before any of these checks

**Why.** The referee of the formal run (section 6, points 2 and 6) raised two questions that no label tests:
- why our J<sub>φ</sub>/J<sub>tot</sub> curve lies above R22's number at −1.5 and 0.1–0.2 below it from −1.0 to −0.6;
- whether R22's counts refer to an R<sub>GC</sub> < 4 kpc subset.

R22-CHK is a set of **descriptive diagnostics**. It changes no T1–T6 label and neither reading of section 2.
`results/r22_chk.json` is not read by `stats012.py`, by the summary or by `test_conclusions.py`. Section 5
reports R22-CHK under its own heading, and section 6 records its referee under its own heading. Any change to
the earlier post-hoc text of section 6 that R22-CHK prompts is marked post hoc and dated. R22-CHK was written
after the formal results and the referee's report, so it is pre-registered against the checks, not against
the data.

**Seen before this addendum.**
- All section 5 numbers, among them:
  - the T1 counts: N<sub>S0</sub> = 5,606 / 30,589 / 100,458 below −2 / −1.5 / −1;
  - T5's 14,972 kinematics stars below −1.5 (correction 2026-11-29, post hoc: the kinematics subset S1 has 15,063
    stars below −1.5; 14,972 is T5's count after removing non-finite ecc and R_apo);
  - the T3 bin means 0.168, 0.215, 0.283, 0.341, 0.419, 0.542, 0.695 and 0.818 for the bins centred on
    −2.0 … −0.6 (primary sample).
- The referee's own computations (section 6):
  - about 18,500 below −1.5 for 3D r < 4 kpc, and 4,185 / 22,967 / 75,782 below −2 / −1.5 / −1 for cylindrical
    R < 4 kpc, both from the kinematics file's R_GC < 4 kpc fraction applied to the full counts;
  - "R<sub>apo</sub>-pixel averaging changes nothing";
  - per-star medians "fit the metal-rich end but not the metal-poor end";
  - 88% of the kinematic [M/H] < −1.5 stars at r < 5 kpc.
- What these numbers imply:
  - V0 in the extra bin [−1.6, −1.4) is predictable from the neighbouring disclosed bins as about 0.31. That is
    near the 0.30 edge of the window around R22's 0.25.
  - Given the referee's median remark, V1 may reach "partly matched" through the point at −0.8.
  - In Part B, N<sub>S0</sub>(< −2) = 5,606 already agrees with ">4,000".
  - S2/S3 cannot reach ∼18,000 (window 17,100–18,900), since S1 has only 14,972 stars below −1.5 (15,063 by
    the correction above; the argument holds).
  - S4/S5 repeat the referee's disclosed estimate.
  - Two priors on S7: the referee's estimate puts about 60% of the stars below −1.5 within 3D r < 4 kpc (about
    18,500 of 30,589); and T1's N(< −2)/N(< −1.5) = 0.183. "Supported" (below) needs S7 to keep 56–62% of the
    stars below −1.5 (17,100–18,900) but more than 71% of those below −2 (over 4,000 of 5,606), so the most
    metal-poor stars would have to be about 1.15–1.3 times more centrally concentrated. "Supported" is
    therefore a priori unlikely.
  The overall labels below are not determined by these numbers (S7, Part B). Single predetermined comparisons
  remain, such as S0's agreement with ">4,000", which is why such statements serve only as consistency
  statements.
- None of the variants below has been computed by us. No new data are needed.

**R22's numbers compared** (verified verbatim on arxiv.org/html/2209.02722v1, section 6):
- J<sub>φ</sub>/J<sub>tot</sub> from Section IV: 0.25 at [M/H] = −1.5 and "∼0.9" at −0.8.
  - The referee's Fig. 6 readings (about 0.68 at −1.0 and 0.95 at −0.6) are figure readings, approximate.
  - A value of ∼0.3 at −1.3 from the Fig. 6 caption (paraphrase, not verified verbatim) is reported next to
    them. (Note 2026-11-29: verified verbatim in Section III.3, "which increases gradually to ∼0.3 at
    [M/H]=−1.3"; it still enters no label.)
  - None of these enters a label.
- Counts:
  - abstract: ∼18,000 with −2.7 < [M/H] < −1.5;
  - Section III.2: >4,000 below −2, ∼18,000 below −1.5, almost 100,000 below −1;
  - Fig. 4 caption: ∼5,000, ∼20,000 and nearly 100,000 for "the entire sample of ∼1.7 million objects";
  - Section IV: ∼20,000 below −1.5, ∼70,000 below −1.

The caption's bottom panel splits the sample at R<sub>GC</sub> < 4 kpc, "which are the focus of our analysis".

**Columns that exist** (L2, `load.json`):
- metallicity file: `source_id, ra, dec, teff_xgboost, logg_xgboost, mh_xgboost_rgb`;
- kinematics file: `source_id, x, y, z, v_x, v_y, v_z, j_r, j_phi, j_z, r_apo, ecc`.

So two candidate causes cannot be tested:
- a different [M/H] column (the files have only `mh_xgboost_rgb`);
- R22's δv<sub>RVS</sub> < 5 km/s cut (Section II.4; there is no RVS-error column).

These are reported as "not testable (not in the files)".

**Frame of the positions (geometric, distance-free test).** Each joined star's direction (l, b) is computed
from the metallicity file's ra, dec. It is compared with the direction implied by (x, y, z) under each candidate
convention. Every convention is mapped into one common heliocentric Galactic frame: +x from the Sun towards
l = 0, +y towards l = 90°, +z towards b = 90°. The same mapping serves the direction test and, with the Centre
at (R0, 0, 0) in that frame, the R<sub>GC</sub> cuts.
- **H (heliocentric).** The Sun is at the origin and the Centre at (s·R0, 0, 0). Here s = +1 if l = 0 maps to
  +x and s = −1 if it maps to −x; s is decided by the direction test, i.e. by which sign of x gives the smaller
  median angle. The heliocentric vector is (s·x, s·y, z). For R<sub>GC</sub>, x<sub>gc</sub> = x − s·R0, y<sub>gc</sub> = y and z<sub>gc</sub> = z, so
  the Centre lies at the origin in both cases. R0 = 8.2 kpc and z<sub>sun</sub> = 0.
- **G− (Sun at (−R0, 0, z<sub>sun</sub>), x towards the Centre).** The heliocentric vector is (x + R0, y, z − z<sub>sun</sub>),
  rotated by the tilt below.
- **G+ (Sun at (+R0, 0, z<sub>sun</sub>), x away from the Centre).** The heliocentric vector is (R0 − x, −y, z − z<sub>sun</sub>):
  the x and y axes are flipped so that +x points from the Sun to the Centre. It is also rotated by the tilt.
- **y-mirror forms** of each: y is flipped (the heliocentric y-component changes sign).

For G− and G+, R<sub>GC</sub> is the file's own (x, y, z) radius about the origin (3D r and cylindrical R). For H it is
the radius of (x<sub>gc</sub>, y<sub>gc</sub>, z<sub>gc</sub>).

The Galactocentric conventions are tried with R0 = 8.2 kpc fixed, and with R0 free on a grid 7.5–9.0 kpc in
steps of 0.05 kpc (the value that minimises the median angle; reported). Each is tried with z<sub>sun</sub> = 0 and with
z<sub>sun</sub> = 20.8 pc. These are all forms of the same convention. The **tilt** is defined by its effect. After each
form's own axis mapping and translation, the vector from the Sun to the Centre is (R0, 0, −z<sub>sun</sub>). The tilt is the
unique rotation about the y axis that maps it onto (√(R0² + z<sub>sun</sub>²), 0, 0), so that the Centre's heliocentric
direction is exactly (l, b) = (0, 0). Equivalently, for a right-handed active rotation, v<sub>h</sub> = R<sub>y</sub>(−θ)·v with
tan θ = z<sub>sun</sub>/R0. The same rule applies to G−, G+ and their y-mirror forms. For z<sub>sun</sub> = 0 it is the identity.

astropy's Galactocentric frame is G− in this notation, with roll = 0 and galcen_distance = √(R0² + z<sub>sun</sub>²); that
distance puts the Sun at (−R0, 0, z<sub>sun</sub>), and astropy's sin θ = z<sub>sun</sub>/galcen_distance is the same angle as
tan θ = z<sub>sun</sub>/R0. The default galcen_v_sun does not matter for positions. astropy is used only in an offline test,
which checks the hand-written mapping against it to 1e-9 in direction. Both use the same direction convention:
unit vectors, and the angle between two directions as arccos of their dot product, clipped to [−1, 1].
Post-implementation note 2026-11-29: the roll = 0 cross-check holds to 1e-9 after calibrating astropy's
~5e-7 rad roll offset (an intrinsic misalignment of astropy's roll = 0 reference with the Galactic frame,
measured on a probe star at the north Galactic pole and applied with one fixed sign).
- A convention is **accepted** if its median angular difference is below 1° and no other convention is also
  below 1°. All forms of one convention (fixed or free R0, z<sub>sun</sub> 0 or 20.8 pc, and for H the sign s) count as
  one convention, and a convention's median is the minimum of its forms' medians.
- Within an accepted convention, the form used is the one with the lowest median angular difference. Ties
  within 0.01° are broken in this order: the fixed R0 = 8.2 kpc form; then z<sub>sun</sub> = 0; then, among free-R0
  forms, the smaller R0; then the convention order H, G−, G+; then unmirrored before mirrored; then
  (clarification 2026-11-29) H's sign s = +1 before −1. That single form is used for every R<sub>GC</sub> cut on the
  kinematics file's positions (V5, V6, V9, S2–S5). The chosen form and every form's median are reported.
- S7 uses (l, b, d) directly, with R0 = 8.2 kpc and no tilt.
- Otherwise the frame is **unclear**, and every R<sub>GC</sub> variant (V5, V6, V9, S2, S3, S4, S5) is "not computable
  (frame unclear)". S7 does not depend on it.
- Every median is reported. The Zenodo record's description is the prior and is quoted in section 5; it does
  not override the test.
- R<sub>GC</sub> in the accepted frame: 3D r and cylindrical R about the Centre.

**Part A, the curve.** ⟨J<sub>φ</sub>/J<sub>tot</sub>⟩ uses the same ratio (J<sub>tot</sub> = √(J<sub>R</sub>² + J<sub>φ</sub>² + J<sub>z</sub>²)), sign and joined sample
as T3 (section 4.5). V0 is R22's stated sample (3 < R<sub>apo</sub> < 7 kpc) and statistic (the mean ratio). A match by
another variant therefore reproduces R22's numbers with a different sample or statistic; it does not explain
them.

Values are computed in T3's 8 bins and in one extra bin, [−1.6, −1.4), for R22's point at −1.5. R22's point
at −0.8 uses T3's bin [−0.9, −0.7). For each variant and bin we report:
- the value;
- the number of stars;
- a bootstrap standard error (resamples of stars, `chk_boot` = 200, a floor; one random stream per variant,
  `rng_for(seed, "chk_<variant>")`);
- the distance |value − R22| at both points.

| Variant | Sample | Statistic |
|---|---|---|
| V0 (baseline) | primary, 3 < R<sub>apo</sub> < 7 kpc | mean |
| V1 | primary | median |
| V2 | primary | R<sub>apo</sub>-pixel average: within each bin, the mean in the 8 pixels [3.0, 3.5), [3.5, 4.0), …, [6.5, 7.0) kpc, then the unweighted average over the pixels with ≥ 20 stars. If no pixel in a bin has ≥ 20 stars, the value is not computed there and V2 cannot match that point |
| V3 | all R<sub>apo</sub> | mean |
| V4 | R<sub>apo</sub> < 5 kpc | mean |
| V5 | 3D r < 4 kpc (all R<sub>apo</sub>) | mean |
| V6 | cylindrical R < 4 kpc (all R<sub>apo</sub>) | mean |
| V7 | primary with raw ϖ/σ_ϖ ≥ 5 (parallaxes from the Gaia addition; every bin lies below −0.5) | mean |
| V8 | all R<sub>apo</sub> | median |
| V9 | 3D r < 4 kpc (all R<sub>apo</sub>) | median |

V7 uses the raw parallax and ≥ 5: R22 write "≥ 5" in Section II.2 and "> 5" in II.4, and the difference is
immaterial at this precision. The kinematics file should already carry R22's cut, so V7 is expected to be close
to V0. It is a consistency check, not a candidate explanation: it is reported only and enters no curve label.

**Part A labels.**
- A variant **matches a point** if |value − R22| ≤ `chk_tol` = 0.05. It **matches R22** if it matches both
  points: 0.25 in [−1.6, −1.4) and 0.9 in [−0.9, −0.7).
  - 0.05 is about one bin step of the curve near −1.5 (the disclosed means rise 0.058 from −1.6 to −1.4).
  - It is about a third of one bin step near −1 (0.15).
  - It also covers the rounding in "∼0.9".
- The overall **curve label**, checked in this order:
  - **"no gap at the quoted points"**, if V0 matches R22;
  - **"matched by …"**, if V0 does not, and one or more of V1–V6, V8, V9 match R22 (all are listed);
  - **"partly matched by …"**, if no variant matches R22, but one of V1–V6, V8, V9 either (i) matches at least
    one point that V0 does not match, or (ii) has summed |diff| ≤ 0.5 × V0's summed |diff| over the two points,
    route (ii) applying only when both sums are finite and V0's sum is positive (all are listed);
  - **"not matched"**, otherwise.
- A missing or non-finite value (for example V2 with no qualifying pixel, or an empty R<sub>GC</sub> bin) cannot match a
  point and cannot satisfy the summed-distance test.
- No variant outside the table is labelled. Further combinations are explorations (section 8).

**Part B, the counts.** N([M/H] < −2), N(< −1.5) and N(< −1) are computed in these samples.

*Labelled samples:*
- **S0**: the whole metallicity file (= T1).
- **S7**: S0 with a parallax-based R<sub>GC</sub> < 4 kpc, in two forms, 3D (S7r) and cylindrical (S7R).
  - The distance is d = 1/(ϖ + 0.02 mas). The direction is (l, b) from ra, dec. R0 = 8.2 kpc and the Sun is in
    the plane (section 4.1).
  - Every S0 star below −0.5 has a parallax from the Gaia addition (469,041 rows, none unmatched), so all three
    thresholds are covered.
  - Stars with ϖ<sub>corr</sub> ≤ 0 count as outside, and their number is reported separately. So is the number with no
    parallax (none expected).

*Reported only (no label, for the reasons under "Seen before this addendum"):*
- **S1**: the kinematics subset (joined rows).
- **S2**: S1 with 3D r < 4 kpc (file positions).
- **S3**: S1 with cylindrical R < 4 kpc.
- **S4**: the referee's estimator, N<sub>S0</sub> × N<sub>S2</sub>/N<sub>S1</sub> per threshold.
- **S5**: the same estimator with S3.
- **S6**: S0 with raw ϖ/σ_ϖ ≥ 5. Stars below −0.5 without a parallax fail the cut.

Since no star lies below −2.7 (L7), the abstract's −2.7 < [M/H] < −1.5 equals N(< −1.5). R22's |l|, |b| < 30°
and BP < 15.5 already hold for every row (L6), so they are not a variant.

**Part B labels.**
- Each pair (statement, sample) gets a **primary** label with T1's tolerances, **agrees** or **disagrees**:
  - "∼X" agrees within X ± 5%;
  - "almost/nearly 100,000" agrees within 90,000–99,999;
  - ">X" agrees above X.
  A **secondary** label applies ±10% to "∼X" and is reported alongside; "almost/nearly 100,000" keeps
  90,000–99,999 and ">X" keeps "above X" in both tiers. The same rules apply to every statement, including the
  Fig. 4 caption's ∼5,000 and ∼20,000 and Section IV's ∼20,000 and ∼70,000.
- **Subset label**, from primary labels and S0 and S7 only, statement by statement. A statement **supports the
  subset reading** if S7r or S7R agrees with it and S0 does not. The statements that can support it are the
  abstract's ∼18,000 and III.2's ∼18,000. III.2's ">4,000" and "almost 100,000" cannot: S0 already agrees with
  ">4,000", and S0's 100,458 misses the "almost 100,000" window only by 458. They are consistency statements:
  their S7 labels are reported, and ">4,000" enters the condition below.
  - **"R<sub>GC</sub> < 4 kpc subset supported"**, if one form of S7 (S7r or S7R) supports both ∼18,000 statements and
    also agrees with ">4,000".
  - **"partly supported"**, if at least one statement supports the subset reading, but the condition above
    fails.
  - **"not supported"**, otherwise.
- For the Fig. 4 caption and Section IV, which name the whole sample, we list the samples (S0, S7r, S7R) whose
  primary labels agree. No label is given.

**Implementation and cost.**
- **A part `"chk"` in `run.py`, run alone as a formal run.**
  - Today the code cannot run it: `main()` requires the six formal parts (`FORMAL_FIXED`, checked in `main()`),
    `test_s012_run.py` asserts `PARAMS["parts"]` equals them, and `main()` always calls `timing_estimate`,
    builds the checkpoint store, saves `load` and `summary`, and in a formal run calls `finish_checkpoints`
    and `remove_paused_records`. Formal runs take no `--set`.
  - The implementation must therefore first: (1) add a dedicated chk branch in `main()`, taken right after the
    load checks and before timing, the store and any checkpoint handling; (2) revise `FORMAL_FIXED`, the
    formal-run validation and the tests so that exactly two values of `parts` are accepted: the six parts, or
    `["chk"]` with every `chk_*` other than `chk_boot` equal to its registered value (below) and `chk_boot` any
    integer ≥ 200; (3) make the chk
    branch skip timing, checkpoints and the formal clean-up, and save only `r22_chk.json` with the record
    suffix `_chk`; (4) give the chk branch its own stop path: if `load_and_check` must run first, the chk
    branch calls it inside its own `try`, and on any `StopRun` or check failure it writes only `r22_chk.json`
    with status "not evaluable" and the reason (or nothing), and never touches `load.json`, `summary.json` or
    `t1.json`–`t6.json` (today `main()` saves `load` and `summary` when a load check stops). This
    implementation passes the dual gate before the run.
  - The trigger is then a temporary committed PARAMS edit, `"parts": ["chk"]`, reset to the six parts right
    after the run and logged, as with `first_download`.
- **What the chk path does not do.** It does not call `timing_estimate`, the checkpoint store,
  `finish_checkpoints` (which deletes the formal checkpoint folders) or `remove_paused_records`. It does not
  save `load.json` or `summary.json`.
- **Output.** It writes only `results/r22_chk.json` (well under 1 MB) and the records `provenance_chk.json`
  and `run_info_chk.json` (`ctx.record_suffix = "_chk"`). The load checks are redone in memory, and the L1 MD5s
  must match. The chk run re-reads the 235 cached Gaia queries, so its provenance is written in the T-071
  digested form (about 150 kB), with another full copy archived in the cache (`provenance_full/`).
- **A new offline test.** A chk run on synthetic files leaves `summary.json`, `load.json` and `t1.json`–
  `t6.json` byte-identical, both for a successful chk run and for one stopped by a failed load check.
- **Why a part.** The numbers stay traceable to `results/` (AGENTS.md section 2). A plain exploration would
  not commit them.
- **Inputs.**
  - The two Zenodo files come from the cache only (no `allow_download`). If the cache has evicted one, the run
    stops and the user is asked.
  - The Gaia DR3 addition comes from the cache. If it was evicted, the same 235 Data Lab queries run again
    through `ctx.tap` (about 20 MB, within the budget, under the user's consent of 2026-11-23).
- **New PARAMS**, each used only by `"chk"`: `chk_extra_bin` [−1.6, −1.4], `chk_tol` 0.05,
  `chk_rapo_pixels` [3.0, 7.0, 0.5], `chk_pixel_min` 20, `chk_rgc_kpc` 4.0, `chk_boot` 200 (floor 200),
  `chk_frame_tol_deg` 1.0 and `chk_frame_r0_grid` [7.5, 9.0, 0.05].
- **Runtime.** Loading and checking the two files takes a few minutes (section 8). The diagnostics and the
  frame test take seconds to a minute. Total about 5–10 minutes.

**What section 5 reports.**
- The frame test (every convention's median angle, and the free R0).
- The Part A table: every variant × the nine bins, with n and SE; the distances at the two quoted points; the
  figure readings, marked approximate.
- The curve label.
- The Part B table: every sample × three thresholds, with each statement's primary and secondary labels, and
  the ϖ<sub>corr</sub> ≤ 0 and no-parallax counts. The predetermined consistency comparisons (S0 against ">4,000" and
  "almost 100,000") are marked as predetermined, so they are not read as new evidence.
- The subset label and the Fig. 4 / Section IV lists.
- The two "not testable" causes.

### 4.15 T2-CAL: a σ- and q-calibrated known-answer grid for T2 (2026-11-29, T-069), pre-registered before any of these mocks

**Why.** The formal run's T2a known-answer mocks at σ = 2.7 kpc recover 2.211 kpc in version (ii), so T2a's
σ of the population and T2b's f₅ are "undetermined (method bias)" (section 5). The bias was measured at one σ
only, and T2b's q̂ was never mapped to a true q. The referee (section 6, points 3 and 15) proposed a
known-answer grid in σ and q, a mapping of the data's σ̂ and q̂ to true values, f₅ recomputed at the calibrated
values, and a posterior-predictive check of the mocks' observed quantities. T2-CAL does this.

T2-CAL gives **new labels of its own**. It changes no T1–T6 label and neither reading of section 2.
`results/t2cal.json` is not read by `stats012.py`, by the summary or by `test_conclusions.py`. Section 5
reports T2-CAL under its own heading. T2-CAL was written after the formal results and the referee's report, so
it is pre-registered against the mocks, not against the data.

**Consent and delegation.** The user's goal of 2026-11-29 lists T-069 and says "完成之前不要停下来" ("do not
stop before it is finished"); the same day the user delegated decisions that would need them to the
coordinator, to be made by their habits (resuming paused runs: yes). The design choices below marked
"(delegated)" were made that way and are recorded in `log.md`.

**Seen before this addendum.**
- All section 5 numbers, among them:
  - T2a version (ii) on the data: σ̂ = 2.713 kpc, 95% [2.687, 2.738]; version (i) 2.704 [2.678, 2.730];
  - the formal mocks at σ = 2.7 kpc: version (ii) median 2.211 kpc, 16–84% [2.200, 2.219]; version (i) 2.198;
  - T2b on the data (|b| ≥ 5°, 29,995 stars): flattened σ = 3.735 kpc, q = 0.397; spherical σ = 2.695 kpc;
  - the formal T2b mocks at σ = 2.7 kpc: power (q = 0.5, no completeness thinning) median q̂ 0.406;
    false positive (q = 1, with the falling completeness) median q̂ 0.706;
  - f₅ = 0.672 (spherical), 0.555 (flattened), 0.885 (power law);
  - the formal extinction fit (a = 3.6 mag, b<sub>d</sub> = 2.5°; the referee's sum of squared colour differences 0.32).
- The referee's estimates (section 6, point 3): if the bias holds near the data, the true σ is about 3.2 kpc
  and the spherical f₅ about 0.51 (0.57 at σ = 3.0, 0.49 at 3.3); q̂ = 0.40 maps to a true q of about 0.5.
- Our own analytic note: the spherical f₅ is f₅(σ) = erf(x/√2) − √(2/π)·x·e^(−x²/2) with x = 5 kpc/σ
  (model012 `f5_sph`): 0.670 at 2.7, 0.573 at 3.0, 0.514 at 3.2, 0.500 at 3.25, 0.487 at 3.3 kpc. The f₅
  threshold of 0.5 therefore sits near the expected σ, which is why the f₅ label is marked "statistical
  interval only" and needs the closure check below.
- No T2-CAL mock has been drawn or fitted.

**Common settings.** Every mock is generated by the formal machinery (`gen_sim`, `M.simulate`) with the formal
luminosity function and error resampling rebuilt from the data as in the formal run, the declared cuts, and the
extinction point fixed to `t2.json`'s (a = 3.6 mag, b<sub>d</sub> = 2.5°); the extinction grid is not rerun. Every
`FORMAL_FIXED` value except `parts` must hold (`grid_nodes` 300, the extinction grid ranges, `t2_mh_range`).

**Part A: the σ grid (T2a version (ii)).**
- σ<sub>true</sub> ∈ {2.7, 3.0, 3.3, 3.6} kpc, q = 1, 100 mocks each (400), the floor of section 4.3; full footprint, as
  many stars as the data's [M/H] < −1.5 sample. Version (ii) is fitted and mapped; version (i) is fitted and
  its percentiles are reported only (not mapped).
- Streams `rng_for(seed, "t2cal_sigma_<σ>_<i>")`. The 2.7 set uses new streams, so it independently
  replicates the formal set.
- Per set: median, 2.5th, 16th, 84th and 97.5th percentiles and the MAD of σ̂, the number at a bound, and
  (reported, no label) the sum of squared differences of the eight colour statistics of section 4.3 (median
  and 90th percentile of BP − RP in four |b| bins) against the data.
- **A closure set** (S1): after the mapping, 100 further mocks at the σ point value (streams
  `t2cal_sclose_<i>`).

**Part B: the q grid (T2b).**
- q<sub>true</sub> ∈ {0.4, 0.5, 0.7, 1.0}, 100 mocks each (400). The value 0.4 is added to the three of point 15
  because the data's q̂ = 0.397 sits below the formal power mocks' median 0.406 at q = 0.5, so a grid starting
  at 0.5 might not bracket it (a choice made knowing those two numbers).
- σ of the q mocks: σ<sub>q</sub> = 3.735 kpc × κ, κ = σ<sub>A</sub> / 2.713 kpc, where σ<sub>A</sub> is Part A's point value (fallback below).
  This assumes the flattened fit carries the same relative bias as the spherical one; check (c) tests it.
  Part B therefore runs after Part A.
- Generated as the formal power mocks (no completeness thinning), at |b| ≥ 5°, with as many stars as the
  data's |b| ≥ 5° sample; fitted with T2b step 1's flattened Gaussian (5 starts; no profile interval) and the
  spherical fit. Streams `t2cal_q_<q>_<i>` and `t2cal_q_<q>_<i>_starts`.
- Per set: percentiles and MAD of q̂ and of the flattened σ̂.
- **A closure set** (S1): 100 mocks at (σ<sub>q</sub>, the q point value), streams `t2cal_qclose_<i>`.
- **A completeness arm** (S3): q = 1.0 with the formal false-positive completeness (`completeness=True`) at
  σ<sub>q</sub>, 100 mocks (streams `t2cal_qc1.0_<i>`); and the same at q = 0.7 if the runtime rule below allows
  (reported only). Without thinning the q calibration assumes the mocks' completeness; the formal
  false-positive mocks show that a completeness falling towards the plane moves q̂ from 1 to about 0.71.
  - *Post-hoc note (2026-12-01, referee C3, section 6):* this motivation is not supported. At σ<sub>q</sub> = 4.56 kpc,
    q = 1 gives q̂ 0.698 without thinning and 0.682 with it, so the flattening bias is intrinsic to the
    direction-conditional estimator, and the completeness arm has little power. The registered text above is
    unchanged.

**Mapping to true values.**
- A Neyman belt per part: at each grid point the 2.5th, 50th and 97.5th percentiles of the recovered value,
  interpolated linearly in the true value between grid points.
- **Check (a), monotonicity.** Each of the three curves must increase strictly with the true value; otherwise
  that part is "not evaluable (non-monotone calibration)".
- **Point value**: where the median curve equals the data's estimate (σ̂ = 2.713 kpc; q̂ = 0.397).
- **95% interval**: all true values whose band contains the estimate; the lower end is where the 97.5% curve
  equals it, the upper end where the 2.5% curve equals it. The data's own bootstrap interval is not added: the
  mock scatter is the sampling scatter of a sample of the data's size. This interval covers only that
  statistical scatter, not the mocks' model error (S1), which is why the closure sets, the colour SSD and the
  PPC are reported with it.
- **A normal-approximation band** is also reported: median ± 1.96 × 1.4826 × MAD at each grid point, mapped the
  same way. If the run is reduced to 50 mocks per set (runtime rule), the labels of the reduced part use this
  band instead of the percentile band.
- An end outside the grid is reported as open ("< 2.7", "> 3.6", "< 0.4", "> 1.0"); labels then use only the
  side inside the grid and are "undetermined (beyond the grid)" if that is not enough.
- **Fallbacks.** With no σ point value (the estimate outside the median curve's range): the Part A closure set
  is skipped and the σ and f₅ labels rest on the open interval; σ<sub>q</sub> = 3.735 × 2.7/2.211; the f₅ interval is
  open-ended on that side; the spherical PPC runs at σ = 2.7 × 2.713/2.211. With no q point value: the q closure
  set and the flattened PPC are not run (stated), check (c) is computed on the q grid set at the grid end
  nearest q̂ (reported), and the q label is "undetermined (no q point value)". This case is deliberately
  conservative: without a point value neither the q closure check nor the flattened PPC can be run.
- **Check (b), replication.** Part A's 2.7 set must reproduce the formal median 2.211 kpc to within 0.005 kpc
  (about 3.4 standard errors of the difference of two 100-mock medians, each with a standard error of about
  0.001); otherwise every T2-CAL label is "not evaluable (replication)".
- **Check (c), σ<sub>q</sub>** (S4). In the q closure set (at σ<sub>q</sub> and the q point value), the median flattened σ̂ must
  lie within 3% of the data's 3.735 kpc; otherwise the q label is "undetermined (σ<sub>q</sub> mismatch)".
- **Closure checks** (S1). The Part A closure set's median σ̂ must lie within 0.005 kpc of 2.713; otherwise the
  σ and f₅ labels are "undetermined (interpolation)". The Part B closure set's median q̂ must lie within 0.005
  of 0.397; otherwise the q label is "undetermined (interpolation)".
- **f₅.** The calibrated spherical f₅ is `f5_sph` at the σ point value, with its interval from the σ interval
  ends (f₅ decreases with σ; an open σ end gives an open f₅ end). Reported without a label: the flattened f₅
  (`f5_flat`) at σ<sub>fl</sub> = 3.735 × median(σ<sub>q</sub>/σ̂<sub>fl</sub>) of the q closure set, and at the q point; with no q point
  value it is not reported.

**Posterior-predictive checks (PPC)** (S2). Each label is tagged by the PPC of its own mocks.
- **Spherical PPC** (tags σ<sub>true</sub> and f₅): five spherical mocks at the σ point value over the full footprint
  (streams `t2cal_ppcs_<i>`), pooled, against the data's [M/H] < −1.5 stars. Judged on ϖ, G and BP − RP only;
  |b| is reported but excluded from the judgement, because the data are flattened (q̂ ≈ 0.4) and a spherical
  model puts too many stars at high latitude, so a |b| mismatch is expected and says nothing about the σ
  calibration.
- **Flattened PPC** (tags q<sub>true</sub>): five flattened mocks at (σ<sub>q</sub>, the q point value) at |b| ≥ 5° (streams
  `t2cal_ppcf_<i>`), pooled, against the data's |b| ≥ 5° stars. Judged on ϖ, G, BP − RP and |b|.
- For each quantity judged: the two-sample Kolmogorov–Smirnov distance D. With about 30,000 stars every p-value
  is tiny, so each PPC uses D: **realism established** if every judged D ≤ 0.05; **realism not established** if
  any judged D > 0.10; **marginal** otherwise. These are threshold-based classifications of the pooled D; each
  mock's own D is reported next to the pooled D. Reported with each: the medians of the four quantities in |b| bins
  (0–5°, 5–10°, 10–20°, 20–30° for the spherical PPC; 5–10°, 10–20°, 20–30° for the flattened PPC), and as a
  yardstick D(ϖ) between the pooled Part A sets at 3.0 and 3.3 kpc (what a 0.3 kpc change in σ does to D).
  For the spherical PPC, D(ϖ) within each |b| bin is reported next to the pooled value, as a note only.
- **Tags.** When a label's PPC is not "established", the label is followed by "(conditional: mock realism
  <marginal | not established>)". With no q point value the flattened PPC is not run and the q label is followed
  by "(conditional: mock realism not checked)".

**Labels** (each in the order written; check failures first).
- **σ<sub>true</sub> (Part A).** **not evaluable (…)** if check (a) or (b) fails; **undetermined (interpolation)** if the
  closure check fails; **undetermined (beyond the grid)** if the in-grid side of the interval does not decide;
  **consistent with 2.7 kpc** if the calibrated 95% interval lies within 2.4–3.0 kpc (T2a's band); **different
  from 2.7 kpc** if it lies entirely outside it; **undetermined** otherwise.
- **f₅ (calibrated, spherical).** **not evaluable (…)** if the σ label is; **undetermined (interpolation)** if
  the σ closure check fails; **undetermined (beyond the grid)** if the in-grid side does not decide; **most
  within 5 kpc (calibrated; statistical interval only)** if the interval lies entirely above 0.5; **not most
  within 5 kpc (calibrated; statistical interval only)** if entirely below; **undetermined** otherwise. The
  spherical model is used because T2b's shape is undetermined (section 5).
- **q<sub>true</sub> (Part B).** **not evaluable (…)** if check (a) fails for Part B or the global Part A replication check (b)
  fails; **undetermined
  (no q point value)** if there is no q point value; **undetermined (σ<sub>q</sub> mismatch)** if check (c) fails;
  **undetermined (interpolation)** if the q
  closure check fails; **undetermined (beyond the grid)** if the in-grid side does not decide; **undetermined
  (completeness)** if the data's q̂ = 0.397 is not below the lower bound of the q = 1.0 completeness set (its
  2.5th percentile; after a reduction to 50 mocks, its normal-approximation lower bound median − 1.96 × 1.4826 ×
  MAD); **flattened (calibrated; formal completeness model rejected as the cause)** if the calibrated 95%
  interval lies entirely below 0.8 (T2b's threshold); **undetermined** otherwise. ("Prolate" is not a label: it
  would need the interval entirely above 1.0, the grid's open end.)
- **PPCs.** As above.

**Why these choices.** The bands (2.4–3.0 kpc, 0.5 and 0.8) are the formal T2a and T2b thresholds, so the
calibrated labels answer the same questions. The D thresholds are effect sizes for samples of tens of
thousands, where significance tests reject any visible mismatch: 0.05 is about the largest shift a reader
would not notice in a histogram, 0.10 a clear mismatch; the 3.0/3.3 yardstick shows what they mean in σ. The
closure tolerance in σ (0.005 kpc) is about four standard errors of a 100-mock median; the tolerance in q
(0.005) and check (c)'s 3% (about 0.1 kpc) are judgement thresholds. All were set before any mock was drawn.

**Expected outcome** (a guess, stated now): σ<sub>true</sub> about 3.2 kpc, so "different from 2.7 kpc"; f₅ near 0.5,
so probably "undetermined"; q<sub>true</sub> about 0.5, and the completeness arm probably keeps 0.397 below its 2.5th
percentile, so "flattened (calibrated; formal completeness model rejected as the cause)"; the PPCs (spherical
and flattened) are unknown, because the referee found the extinction fit poor.

**Run.**
- A standalone part `"t2cal"`, following the R22-CHK pattern: `main()` dispatches at its top, like
  `main_chk`; a formal run accepts exactly three values of `parts` (the six parts, `["chk"]`, or `["t2cal"]` with
  every `t2cal_*` at its registered value and every `FORMAL_FIXED` value except `parts`), and the tests accept
  them. The trigger is a temporary committed PARAMS edit, reset afterwards and logged.
- Inside `main_t2cal`, fetching (cache only, `first_download` forced off) and the load checks run inside its own
  try. A violation of the PARAMS guard raises before anything is read and writes **nothing**. `main_t2cal`
  catches StopRun and check failures and saves them as a "not evaluable" `results/t2cal.json`; any unexpected
  exception propagates, nothing is written, and no other results file is touched. It never touches `load.json`,
  `summary.json`, `t1.json`–`t6.json` or `r22_chk.json`, and uses record suffix `_t2cal`.
- Checkpoints: one per mock in `<cache>/s012_checkpoints/t2cal/<key>` for formal runs and under the explore
  subdirectory for explorations, recorded as a path relative to the cache. The run pauses at `stop_after_hours`
  and continues on the next start with the same PARAMS; a pause writes `provenance_t2cal.json` and
  `run_info_t2cal.json` with a "paused" status, never the `_paused` suffix of the formal run. Resuming needs no
  new consent (see "Consent"). After a complete run the t2cal key folder is deleted; the formal checkpoint
  folders are not touched.
- **Order.** Part A grid → mapping → Part A closure → Part B grid → mapping → Part B closure → completeness arm
  (q = 1.0, then q = 0.7 if allowed) → PPCs.
- **Runtime**, from the formal run (0.13 s per version (ii) evaluation over the data's size; the T2a mocks about
  1.5 s per fit; a flattened 5-start fit about 420 evaluations at 0.157 s, plus the spherical fit and mock
  generation, so about 80–100 s per Part B mock): Part A with closure about 500 × 6 s ≈ 0.8 h; Part B with
  closure about 500 × 80–100 s ≈ 11–14 h; the completeness arm about 100–200 × 80–100 s ≈ 2–6 h; the PPCs
  minutes. Total about 15–19 h, so the 15 h reduction rule below is expected to fire.
- **Reduction rule (delegated).** After the first 10 Part B mocks the run projects the total compute time from
  the summed per-mock compute times (not wall time). If the projection with the q = 0.7 completeness set is
  within 15 h, everything runs at 100. Otherwise the q = 0.7 completeness set is dropped; if the projection is
  still above 15 h, Part B (grid and closure) and the completeness arm drop to 50 mocks per set, the labels of
  Part B say "50 mocks per set" and use the normal-approximation band. Part A always runs 100. The projection
  and the decision are written to a checkpoint record, so a resumed run uses the same counts.
- **New PARAMS** (used only by `"t2cal"`): `t2cal_sigma_grid` [2.7, 3.0, 3.3, 3.6], `t2cal_n_sigma` 100,
  `t2cal_q_grid` [0.4, 0.5, 0.7, 1.0], `t2cal_n_q` 100, `t2cal_n_close` 100, `t2cal_n_comp` 100,
  `t2cal_comp_q` [1.0, 0.7], `t2cal_n_ppc` 5, `t2cal_ks_good` 0.05, `t2cal_ks_bad` 0.10,
  `t2cal_rep_tol_kpc` 0.005, `t2cal_close_tol` [0.005, 0.005], `t2cal_sigq_tol` 0.03,
  `t2cal_reduce_h` 15, `t2cal_n_reduced` 50.
- **Offline tests** (synthetic): the belt and the normal band with open ends; checks (a), (b), (c) and the
  closure checks; every label branch with boundaries, including the fallbacks and the completeness rule; the
  PPC thresholds; the reduction rule and its persisted decision; the parts guard and the dispatch; that a
  t2cal run, also one stopped by a failed check or paused, leaves the formal result files byte-identical;
  result size under 1 MB.

**What section 5 reports.** Both grids' percentile and MAD tables (σ̂ in version (ii), version (i) percentiles;
q̂ and flattened σ̂), the colour SSD per σ set, checks (a), (b), (c) and the closure medians, the point values
and both 95% intervals (open ends marked), the calibrated spherical f₅ and the reported flattened f₅, the
completeness arm, both PPC tables with the yardstick and each label's tag, the four labels, the mock counts actually used, the
runtime and the reduction decision.

### 4.16 R22-FWD: forward-modelled counts within R<sub>GC</sub> < 4 kpc (2026-12-03, T-072), pre-registered before any of these counts

Post hoc relative to T1-T6 and R22-CHK; it changes no earlier label. It answers the R22-CHK referee (R1): the
parallax-based counts S7r and S7R depend on the zero point and on noisy parallaxes (44% of the stars below −1.5 have
ϖ/σ_ϖ < 5), so a count that cuts on 1/ϖ is not diagnostic. Cache only (the metallicity file with the Gaia addition's
parallaxes; no new data; section 3 unchanged).

- *Posterior per star.* For each star in the metallicity file with a parallax: on the T2a grid (300 nodes, 0.2-30 kpc),
  the posterior over its true parallax is n(ϖ) ∝ ϖ⁻⁴ ρ(r, z) (the T2 line-of-sight prior) times N(ϖ<sub>raw</sub> + zp; ϖ,
  σ<sub>ϖ</sub>). It conditions on the parallax alone: selection that depends only on the parallax cancels, but the magnitude
  and luminosity cuts carry distance information through the luminosity function, which is not modelled (as in T2a),
  so the count can be biased by it. The probabilities P(r < 4 kpc) (3D) and P(R < 4 kpc) (cylindrical) are summed over the stars below −2, −1.5 and
  −1, with a Poisson-binomial standard deviation.
- *Densities, fixed from `results/t2.json` (revised at gate 1, before any count).* Four effective priors for the
  selected stars, each fitted to (or bracketing) the [M/H] < −1.5 stars and used for every threshold: the T2a version
  (ii) spherical Gaussian, σ = 2.7128 kpc; a wider spherical Gaussian, σ = 3.6 kpc (a sensitivity bound, not a fit:
  T-069's T2-CAL puts the data's σ̂ above its σ = 3.6 kpc curve, ignoring the flux limit); T2b's flattened Gaussian (σ = 3.7355 kpc, q = 0.3967) and power law (r<sub>c</sub> = 1.3909 kpc,
  α = 4.5585, q = 0.2285), whose shape label is "undetermined (checks failed)". The posterior of a star with a noisy
  parallax is largely its prior, so the density choice can decide the count.
- *Convention.* The file's own (R22-CHK R1): radii counted about R0 = 8.122 kpc, the Sun in the plane (the file's
  z<sub>sun</sub> = 20.8 pc is neglected, as in S7), and zero points zp ∈ {0 (the file's), 0.02 (R22's stated), 0.04} mas; the
  densities are evaluated about R0 = 8.2 kpc, the value they were fitted with.
- *Reading fixed now* (cylindrical R < 4 kpc, below −1.5, as S7R). For each density, over the three zero points: if
  every expected count lies in R22-CHK's window 17,100-18,900 for the two "∼18,000" statements, "consistent at every
  zero point"; if some do, or the counts lie on both sides of the window (the zero points sample a continuum),
  "consistent only at some zero points"; otherwise "not consistent at any zero point". The reading is
  "undetermined (density)" if, at some zero point, the four densities' counts lie on both sides of the window or if
  the four labels differ; otherwise the common label. The spread (minimum and maximum over the densities at each zero
  point) is reported next to the window. "Consistent"
  means that R22's number matches the model-expected true count, not that R22's (naive 1/ϖ) procedure is reproduced.
  The 3D version and the other thresholds are reported without a label; the Poisson-binomial SD is reported but does
  not enter the label (it ignores the density's own uncertainty).
- *Seen before writing this.* R22-CHK (S7R 20,065 at zp = 0.02; 18,077 at zp = 0 per its referee; 13.8k-21k over 0-0.04
  mas) and the T2 and T2-CAL results; no forward-modelled count.
- *Expected (stated now).* The priors concentrate stars towards the Centre, so stars with noisy parallaxes are pulled
  inwards: the expected counts above the raw S7 counts at the same zero point for the spherical densities; the four
  densities probably disagree, giving "undetermined (density)".
- *Not modelled.* The luminosity function (a star's apparent magnitude carries distance information not used here);
  the misfit of every prior's shape for the selected, flux-limited sample (a density centred on the Galactic Centre
  cannot reproduce a fall-off centred on the Sun; T2-CAL's mocks); a metallicity dependence of the density for
  −1.5 < [M/H] < −1 (T2's reference fit gives σ about 2.59 kpc there, so the −1 counts are likely high; corrected
  2026-12-03 after the run: a narrower prior raises the inside count, so they are likely low, by about 1%, referee F4); the posterior is
  applied to every star in the file with a parallax, including those failing T2's luminosity and ϖ<sub>raw</sub> < 1 mas cuts
  (nearby, precise; negligible for the inside counts); the file's z<sub>sun</sub>.
- *Formal run.* `parts = ["fwd"]` (a temporary committed PARAMS edit, reset afterwards, as for R22-CHK); it writes
  only `results/r_fwd.json`.

### 4.17 R22-FWD-SC: self-consistent priors per zero point (2026-12-03, T-090), pre-registered before any of these fits

Post hoc; changes no earlier label. It answers the R22-FWD referee (F2, F5, F9): R22-FWD's densities were fitted at zp =
0.02 mas and reused at 0 and 0.04. Cache only.

- *Refits.* At each zp ∈ {0, 0.02, 0.04} mas, the T2 version (ii) likelihood (300 nodes, R0 = 8.2 kpc, as T2) is refitted
  with that zero point: the spherical Gaussian on the T2a sample (all [M/H] < −1.5 stars with finite T2 quantities, Brent
  as T2a); the flattened Gaussian and the power law on the T2b sample (|b| >= 5°; Nelder-Mead from the T2b first start
  plus 4 random starts, seed fixed, bounds of `model012.BOUNDS`). A fit within 0.05 of a bound is reported as at the bound.
- *Calibration.* For each refitted prior, the probability integral transform (PIT) of each fitted star's raw parallax
  under the prior, the parallax error and the selection cut of version (ii): PIT_i = ∫ n(ϖ) Φ((ϖ<sub>raw,i</sub> − ϖ + zp)/σ<sub>i</sub>) dϖ /
  ∫ n(ϖ) Φ((cut_i − ϖ + zp)/σ<sub>i</sub>) dϖ. A calibrated prior gives uniform PITs; D is the Kolmogorov-Smirnov distance of the
  PITs from uniform, and the decile counts are reported. A prior is "calibrated" if D <= 0.05.
- *Counts.* As R22-FWD (R0 = 8.122 kpc for the radii, the density about 8.2 kpc; cylindrical and 3D; below −2, −1.5, −1),
  with each refitted density at its own zero point.
- *Readings fixed now* (cylindrical, below −1.5, window 17,100-18,900, R22-FWD's window_label and density_gate over the
  zero points, each density with its own refits):
  1. Over the three refitted densities: the density gate's label.
  2. Over the calibrated priors only (a density counts if its prior is calibrated at every zero point; this is not an
     estimate of the zero point): the density gate's label; "no calibrated prior" if none is.
  For both, a label other than "undetermined" gets the suffix "(rests on an at-bound or unconverged fit)" if any of the
  densities it uses has, at any zero point, a fit at a bound or (flattened, power law) whose best start did not converge.
- *Seen before writing this.* R22-FWD's results and its referee's quick refits (spherical σ 3.509/2.713/2.425 kpc, counts
  18,685/21,896/22,580; power law 18,130/20,727/21,432 with r<sub>c</sub> at the 3 kpc bound at zp 0; the spherical σ 2.71 prior's
  PIT top decile 9,899 against 3,058 expected; the power law's PIT nearly uniform). No PIT distance has been computed.
- *Expected (stated now).* Reading 1 "consistent only at some zero points" (if the flattened density agrees) or
  "undetermined (density)"; the power law calibrated and the spheres not, so reading 2 "consistent only at some zero
  points", the window reached only near zp 0.
- *Not modelled.* As R22-FWD (luminosity function, metallicity dependence, z<sub>sun</sub>); the zero point is a fixed grid, not
  fitted; D <= 0.05 is a convention, not a test (with about 30,000 stars any misfit is significant), computed in-sample
  with fitted parameters (biased low), and it also measures underestimated parallax errors and the zero point, not only
  the density. Runtime: about 1,300 likelihood evaluations per zero point (three T2b-size fit sets), cache only.
- *Formal run.* `parts = ["fwdsc"]` (a temporary committed PARAMS edit, reset afterwards); it writes only
  `results/r_fwd_sc.json`.

### 4.18 T2-POW: the model family behind T2-CAL (2026-12-03, T-076), registered before its own mocks and refits

**Why.** T2-CAL (4.15, section 5) mapped the data's σ̂ = 2.713 kpc beyond its Gaussian grid (> 3.6 kpc), and both
posterior-predictive checks failed on BP − RP (D ≈ 0.25) and the spherical one on ϖ (D 0.13). Its referee (section 6,
C2 and C4) named the most likely cause: a single Gaussian is the wrong model family (T2b's data prefer a cored power
law, ΔBIC 9,539), with the luminosity-function sample ([M/H] < −1.0, redder giants), underestimated σ<sub>ϖ</sub> and the
zero point as further contributors, and found `compute_hours` under-reported and the κ rule for σ<sub>q</sub> unsound. T2-POW
tests these. **It gives readings of its own, changes no T1–T6 or T2-CAL label, and is not read by `stats012.py`, the
summary or `test_conclusions.py`.** Post hoc: it was written after T2-CAL's results and referee.

**Seen before this addendum.** Everything in sections 5–7 and `log.md`, in particular T2-CAL's tables (Part A medians
2.209 / 2.359 / 2.495 / 2.623 kpc at σ = 2.7 / 3.0 / 3.3 / 3.6; the PPC D values; the colour offsets of 0.1–0.2 mag
at |b| ≥ 5°) and T2b's power-law fit on the data (|b| ≥ 5°: r<sub>c</sub> = 1.391 kpc, α = 4.559, q = 0.2285; `t2.json`). No
power-law mock, no mock with a different luminosity-function sample and no refit of the data with scaled σ<sub>ϖ</sub> has been
computed. *Corrected at gate 1, before any T2-POW fit:* refits with a shifted zero point **were** already seen:
R22-FWD-SC (4.17, section 5) reports the spherical version (ii) σ̂ on the same T2a sample and likelihood as 3.509 /
2.713 / 2.425 kpc at zp 0 / 0.02 / 0.04 mas, the power-law fit at its q bound (q within 0.05 of 0.2) at every zero
point, and the power-law prior calibrated for ϖ (PIT D 0.023). T2b's q = 0.2285 is itself within 0.05 of the fit
bound 0.2 (the project's at_bound rule), so P1 and P2 inherit a bound-limited q, not a free best fit.

**Common settings.** As T2-CAL: the formal machinery (`M.simulate` with the formal error sampler, the declared cuts,
the extinction point (a, b<sub>d</sub>) = (3.6 mag, 2.5°) of `t2.json`), every `FORMAL_FIXED` value except `parts`, full
footprint, as many stars per mock as the data's [M/H] < −1.5 sample (30,589), and the T2a version (ii) spherical fit
σ̂ (`M.fit_sigma`), the same quantity T2-CAL's Part A maps. Cache only.

**(1) Known-answer arms** (100 mocks each; streams `rng_for(seed, "t2pow_<arm>_<i>")`):
- **P1**: the cored power law of T2b's data fit, ρ ∝ (m² + r<sub>c</sub>²)^(−α/2) with m² = x² + y² + z²/q² (Galactocentric,
  R0 = 8.2 kpc), r<sub>c</sub> = 1.391 kpc, α = 4.559, q = 0.2285, drawn to m ≤ 170 kpc (every star the mocks can accept has
  d < 30 kpc, so |r<sub>GC</sub>| ≤ 38.2 kpc and m ≤ 38.2/q ≈ 167 kpc: the bound changes nothing on the accepted region, so the
  sampler draws the likelihood's untruncated model there; revised at gate 1 from 40 kpc, before any mock), with the
  formal luminosity function ([M/H] < −1.0).
- **P2**: as P1, with the luminosity function built from the [M/H] < −1.5 stars only (the "restricted LF"; if fewer
  than `lf_min_stars` such stars exist, the record is "not evaluable" rather than falling back to all metallicities).
- **G2**: T2-CAL's Gaussian at σ = 2.7 kpc, q = 1, with the restricted LF: it separates the effect of the LF from
  that of the model family (against T2-CAL's 2.7 set, median 2.209 kpc).
Positions for P1 and P2: m by inverse-CDF sampling of p(m) ∝ m²(m² + r<sub>c</sub>²)^(−α/2) on a fine grid in [0, 170] kpc, the
direction isotropic, z scaled by q. The power law was fitted at |b| ≥ 5°; the mocks use the full footprint, as the
data's σ̂ does (stated).
Per arm: the median, 2.5th, 16th, 84th and 97.5th percentiles and MAD of σ̂ (ii), the number at a bound, and the
colour SSD against the data (as T2-CAL). **PPC per arm**: the first five mocks of the arm pooled against the data's
[M/H] < −1.5 stars, the two-sample KS distance D of ϖ, G, BP − RP and |b| (|b| judged for the flattened power-law
arms P1 and P2, as T2-CAL's flattened PPC; reported, not judged, for the spherical G2, as T2-CAL's spherical PPC;
revised at gate 1), classified as T2-CAL: established if every judged D ≤ 0.05, not established if any > 0.10, marginal
otherwise; the medians in the four |b| bins are reported.

**Readings (fixed now; reported, no T2 label changes).**
- Per arm: **"reproduces the data's σ̂"** if 2.713 kpc lies within the arm's 2.5–97.5% range of σ̂; otherwise **"σ̂
  above the data"** or **"σ̂ below the data"**.
- Overall (the first that applies):
  1. P1 or P2 reproduces σ̂ and its PPC is established or marginal: **"a power law like T2b's reproduces the data's
     σ̂ and observables: T2-CAL's σ > 3.6 kpc reflects the Gaussian model family"**;
  2. P1 or P2 reproduces σ̂, but neither of those arms' PPCs is established or marginal: **"a power law reproduces
     σ̂ but not the observables (mock realism not established)"**;
  3. neither reproduces σ̂: **"a power law like T2b's does not reproduce the data's σ̂"** (if neither reproduces σ̂ and
     a power-law arm is not evaluable, the reading is "not evaluable (<reason>)" instead; an arm with no finite σ̂
     makes the whole record not evaluable).
- The LF effect (reported, no reading): G2's median σ̂ and D(BP − RP) against T2-CAL's 2.7 set and spherical PPC,
  with the Monte Carlo standard error of the median shift (1.2533 × 1.4826 × MAD/√n per set, in quadrature; G2 uses
  its own streams).

**(2) Data refits (reported, no reading).** First a baseline refit (σ<sub>ϖ</sub> × 1.0, zero point 0.02) must reproduce
`t2.json`'s σ̂(ii) = 2.7128 kpc within 10⁻³ kpc, else the record is "not evaluable (baseline refit)" and no mock is run
(added at implementation, before any fit). Then the data's version (ii) σ̂ refitted with σ<sub>ϖ</sub> scaled by 1.1, 1.2 and 1.3,
and with the zero point 0.00 and 0.04 mas instead of 0.02 (one at a time; five fits; the two zero-point refits
replicate R22-FWD-SC's 3.509 and 2.425 kpc, the new information being f5_sph), each with `f5_sph` at the refitted σ̂ (not calibrated: the T2-CAL mapping is not rerun) and the shift from 2.713 kpc.

**(3) `compute_hours`.** `main_t2cal` sums every mock set (Part A, its closure, Part B, its closure, the completeness
sets and the PPCs) into `compute_hours`; an offline test covers it. T2-CAL is not rerun: `results/t2cal.json` keeps its
recorded value and the section 5 note.

**(4) The σ<sub>q</sub> rule.** For any future T2-CAL run, the κ rule is replaced by the Part A recovery relation: with
ρ(σ) = median σ̂(ii)/σ from Part A, interpolated linearly in σ (and extrapolated linearly from the last two grid points
beyond the grid), σ<sub>q</sub> solves σ<sub>q</sub>·ρ(σ<sub>q</sub>) = 3.735 kpc (the data's flattened σ̂). This assumes the flattened fit's relative
bias follows the spherical one's dependence on σ (check (c) still tests it). T2-POW reports what T2-CAL's recorded
Part A gives (computed from the record only). *Amendment before any mock or fit (2026-12-03, from the record only):*
with ρ = 0.818 / 0.786 / 0.756 / 0.729 at σ = 2.7 / 3.0 / 3.3 / 3.6 kpc, the extrapolated σ·ρ(σ) peaks at about
3.06 kpc (σ ≈ 5.8 kpc) and never reaches 3.735 kpc, so the rule has no solution: no Gaussian σ<sub>q</sub> makes the flattened
fit's σ̂ match the data under this recovery relation. It is reported as "no solution" with the maximum: under this pre-chosen
linear-ρ extrapolation, which reaches 2.2 kpc beyond the grid, the Gaussian calibration cannot reproduce the data's
flattened σ̂ (a linear extrapolation of the medians instead would reach 3.735 kpc near σ ≈ 6.2 kpc; gate 1). Part B is not rerun here: with the model family in doubt a
Gaussian q calibration would not settle q (post-hoc decision, recorded).

**Expected outcome (stated now).** A centrally concentrated power law gives a smaller spherical σ̂ than a Gaussian
with similar f₅; P1's σ̂ is hard to guess (2.3–3.0 kpc). The restricted LF should make the mocks bluer and lower
D(BP − RP) (to perhaps 0.10–0.20), and G2's σ̂ may move by a few hundredths. Most likely overall reading: 2 or 3. The
data refits: σ<sub>ϖ</sub> × 1.3 lowers σ̂ (a broader error kernel), perhaps by 0.1–0.2 kpc; the zero-point refits should
reproduce R22-FWD-SC's 3.509 and 2.425 kpc (the first version of this text guessed ±0.1 kpc without these values in
mind; corrected at gate 1).

**Run.** A standalone part `"t2pow"` (a temporary committed PARAMS edit, reset afterwards), dispatched at the top of
`main()` like `"t2cal"`; it writes only `results/t2pow.json` (records `provenance_t2pow.json`, `run_info_t2pow.json`),
and never `load.json`, `summary.json`, `t1.json`–`t6.json`, `r22_chk.json` or `t2cal.json`. New PARAMS (used only
by `"t2pow"`, registered values enforced in a formal run): `t2pow_n` 100, `t2pow_n_ppc` 5, `t2pow_pow`
[1.391, 4.559, 0.2285], `t2pow_mmax_kpc` 170, `t2pow_lf_mh_max` −1.5, `t2pow_g2_sigma` 2.7, `t2pow_err_scale`
[1.1, 1.2, 1.3], `t2pow_zp` [0.0, 0.04]. No checkpoints are needed: about 300 mocks × 6–8 s ≈ 0.6 h plus five data fits.
Offline tests: the power-law sampler (the distribution of m and the axis ratio), the readings, the σ<sub>q</sub> rule, the
`compute_hours` sum, the parts guard. Not run while another study runs.

### 4.19 T2-PC: a footprint-matched power-law closure for T2 (2026-12-04, T-095), registered before any of its mocks

**Why.** T2-POW (4.18, section 5) read "a power law like T2b's does not reproduce the data's σ̂" (P1/P2 σ̂(ii)
2.09/2.06 kpc against 2.713), but its referee (section 6, P1, P2, P11) found two design faults: the flattened mocks
put most accepted stars at |b| < 5°, where the data have 1.9% of theirs, and the mocks took T2b's *fitted* (r<sub>c</sub>, α, q)
as the truth without checking that a refit recovers them. T2-PC repeats the test on the data's own T2b footprint
(|b| ≥ 5°) with inputs tuned until the mocks' refitted power law matches the data's. **Readings of its own; no T1–T6,
T2-CAL or T2-POW label changes; not read by `stats012.py`, the summary or `test_conclusions.py`.** Post hoc.

**Seen before this addendum.** Everything in sections 5–7, including T2-POW's results and referee, and `t2.json`'s T2b
record on |b| ≥ 5° (n = 29,995): spherical σ̂(ii) 2.6950 kpc, flattened (3.735, 0.397), power law (r<sub>c</sub>, α, q) =
(1.3909, 4.5585, 0.2285), and the 3° and 8° latitude variants. Not seen: any power-law mock restricted to |b| ≥ 5°, and
any power-law refit of any mock (T2b's step 2 on mocks was never reached). *Seen at implementation (2026-12-04,
before the run):* one timing mock at θ<sub>D</sub> on a non-registered stream (seed 99), whose refit gave θ̂ = (0.05, 6.11,
0.200), r<sub>c</sub> and q at the fit's lower bounds; no stage, median or final-set value has been computed.

**Sample and machinery.** As T2-POW P2 (formal machinery, `M.simulate`, the extinction point (3.6 mag, 2.5°), the
restricted luminosity function [M/H] < −1.5, version (ii) likelihood, cache only), with mock positions from the cored
power law of 4.18 and **only stars at |b| ≥ 5°** (`simulate(..., bmin=5)`), 29,995 stars per mock, matching the data's
T2b sample. The fits are T2b's on that sample: spherical σ̂(ii) (`M.fit_sigma`) and the power law (`M.step1` without the
q profile for the flattened start, then `M.fit_pow` with `t2b_starts` = 5 starts).
*Baseline check (before any mock).* The data's |b| ≥ 5° sample refitted must give σ̂(ii) within 10⁻³ kpc of 2.6950 and
lnL at the recorded power-law θ within 10⁻⁶ (relative) of `t2.json`'s; otherwise "not evaluable (baseline)".

**(1) Closure stages** (at most four, k = 0…3; 20 mocks each; streams `rng_for(seed, "t2pc_<k>_<i>")`). Stage 0 uses
the data's θ<sub>D</sub> = (1.3909, 4.5585, 0.2285). Each mock is refitted (σ̂(ii) and θ̂); the stage's median θ̂ is compared with
θ<sub>D</sub>. **Closure is reached** at the first stage with |r̂<sub>c</sub> − 1.3909| ≤ 0.15 kpc, |α̂ − 4.5585| ≤ 0.15 and
|q̂ − 0.2285| ≤ 0.02 (medians). Otherwise the next input is θ_{k+1} = θ<sub>k</sub> + (θ<sub>D</sub> − median θ̂<sub>k</sub>), clipped to r<sub>c</sub> ∈ [0.05,
5] kpc, α ∈ [1.5, 8], q ∈ [0.1, 1.5] (the generator accepts q below the fit's 0.2 bound). If no stage reaches closure,
the stage with the smallest Σ|median θ̂ − θ<sub>D</sub>|/tolerance is "best" and closure is "not reached". A mock whose power-law
fit fails (non-finite) counts as failed; more than 2 failed mocks in a stage make the record "not evaluable (fits)".
Stage 0 is also the footprint control: its median σ̂(ii) against T2-POW P2's 2.057 kpc shows the footprint effect alone
(reported, no reading).

*Revised at gate 1, before any stage mock (2026-12-04).* (a) **Pinned components.** A component is "pinned" when
its stage median lies within 10⁻³ of a power-law fit bound (`model012.BOUNDS["pow"]`: r<sub>c</sub> [0.05, 3.0] kpc, α [1.0, 8.0],
q [0.2, 1.5]); the implementation's timing mock at θ<sub>D</sub> refitted to r<sub>c</sub> and q at their bounds. For a pinned component
the step is max(|θ<sub>D</sub> − median|, 2 × that component's previous step) in the direction of θ<sub>D</sub> − median (so it doubles
while the component stays pinned; the previous step is the unclipped one, zero before stage 1), the normal step
otherwise, then clipped as before; closure cannot be reached while any median is pinned (a pinned median never counts
as within tolerance). Each stage records, per component, the number of fits at a fit bound (within 10⁻³ of the bound, `pc012.at_bound_counts`)
and the number of non-converged power-law fits; they are reported with the closure reading, and if closure is
reached, also the fraction of the closure stage's fits with any component at a bound. (b) **Noise-tied tolerance.**
Per stage and component, SE_median = 1.2533 × 1.4826 × MAD/√n<sub>valid</sub>; the closure test uses the effective tolerance
max(t2pc_tol_j, 2 × SE_median_j), and each stage records the MAD, SE and effective tolerance. The best-stage distance
keeps the registered `t2pc_tol`. (c) **Failures.** A mock whose generation stops with "mock acceptance too low" counts
as a failed mock, like a non-finite fit (other exceptions stop the run); in the final set more than `t2pc_max_fail`
failed generations make the record "not evaluable (generation)", and the remaining mocks form the set (the PPC pools
the first five generated ones). The stage medians use the valid fits only, at least n − `t2pc_max_fail` of them
(else "not evaluable (fits)"); with the reduced stages 2 failures of 10 (20%) are accepted as registered. The budget
reduction applies to stages 1–3; stage 0 keeps its 20 mocks. (d) **Report.** A per-stage table of θ<sub>in</sub>, median
σ̂(ii) and median θ̂ is reported; it shows how σ̂ moves with θ<sub>in</sub> within the tolerance. (e) **Bounds.** The input
bounds (r<sub>c</sub> up to 5 kpc, α from 1.5, q from 0.1) differ from the fit bounds on purpose: the input is a truth for the
generator, the fit has its own bounds; the target θ<sub>D</sub> lies inside both.

**(2) Final set.** 100 mocks (streams `"t2pc_final_<i>"`) at the closure input (or the best stage's), σ̂(ii) only;
the median, 2.5/16/84/97.5 percentiles and MAD. PPC: the first five pooled against the data's |b| ≥ 5° stars, KS D of
ϖ, G, BP − RP and |b| (all judged), classified as T2-CAL (≤ 0.05 established, > 0.10 not established, else marginal).

**Readings (fixed now).**
- Closure: "reached at stage k" or "not reached (best stage k)".
- σ̂: "reproduces the data's σ̂ (|b| ≥ 5°)" if 2.6950 kpc lies within the final set's 2.5–97.5% range, else "σ̂ below
  the data" or "σ̂ above the data".
- Overall (first that applies): (1) closure reached, σ̂ reproduced, PPC established or marginal: **"a closure-matched
  power law reproduces the data's σ̂ and observables at |b| ≥ 5°: T2-CAL's σ beyond its grid reflects the Gaussian
  model family"**; (2) closure reached, σ̂ reproduced, PPC not established: **"a closure-matched power law reproduces
  σ̂ but not the observables"**; (3) closure reached, σ̂ not reproduced: **"a closure-matched power law does not
  reproduce the data's σ̂ (|b| ≥ 5°)"**; (4) closure not reached: **"undetermined (closure not reached)"**, with the
  best stage's σ̂ reported.

**Expected (stated now).** Restricting to |b| ≥ 5° raises stage 0's σ̂ well above T2-POW's 2.06 (perhaps 2.3–2.6 kpc).
The refitted q̂ is biased (T2-CAL: q̂ low for q = 1), so the inputs move, most likely q upward; α and r<sub>c</sub> are hard to
guess. Most likely overall reading: 3 or 4; reading 1 would need the PPC to pass, which the reddened colours make
unlikely.

**Cost and run.** One power-law fit on about 30,000 stars took 963 likelihood evaluations on the data (`t2.json`); the
implementation measures the time per mock before the run and writes it here. *Measured 2026-12-04 at implementation, before the run* (one mock each at θ<sub>D</sub> on unregistered streams, seed 99, `explore/t2pc_timing.py`, while another study's run shared the machine): a closure mock took 193 s (generation 0.1 s, σ̂(ii) 1.9 s, power law 191 s) and a σ̂-only mock 2.1 s, so the full plan projects to 80 × 193 s + 100 × 2.1 s ≈ 4.4 h, within the 10 h budget. At most 80 closure mocks with power-law
fits and 100 σ̂-only mocks; if stage 0's mean time per mock × 80 plus the final set exceeds 10 h, the closure stages use
10 mocks each (decided from stage 0's timing only, before its medians are looked at). Checkpoints per mock in the
system cache (`s012_t2pc_mocks`), keyed by PARAMS and code. A standalone part `"t2pc"` (a temporary committed PARAMS
edit, reset afterwards); it writes only `results/t2pc.json` (records `provenance_t2pc.json`, `run_info_t2pc.json`).
New PARAMS (used only by `"t2pc"`, registered values enforced in a formal run): `t2pc_bmin_deg` 5, `t2pc_n_stage` 20,
`t2pc_n_stage_reduced` 10, `t2pc_max_stages` 4, `t2pc_tol` [0.15, 0.15, 0.02], `t2pc_in_bounds` [[0.05, 5.0],
[1.5, 8.0], [0.1, 1.5]], `t2pc_n_final` 100, `t2pc_n_ppc` 5, `t2pc_max_fail` 2, `t2pc_budget_h` 10. Offline tests: the
stage update and clipping, the closure test, the readings, the |b| cut in the mocks, the parts guard. Not run while
another study runs.

## 5. Results

Formal run of 2026-11-23/24 (`python -m astrolab run 012`, the PARAMS specified in sections 3–4, including amendments 4.12 and 4.13; web page
`web/index.html`). Every number below is in `results/` (`summary.json`, `t1.json`–`t6.json`, `load.json`,
`run_info.json`).

**Run history.** Five sessions, all with the same PARAMS:
- (1) 2026-11-23: downloaded the two Zenodo files (98,513,191 and 115,266,771 bytes; L1 MD5s match) and
  stopped at L2 as pre-registered (column `mh_xgboost_rgb` not a candidate; no parallaxes or photometry),
  which led to amendment 4.13. 74 s.
- (2) The same day: stopped at the first TAP query, because the ESA archive returned its downtime page, not a
  VOTable. This led to 4.13 item 8 (Data Lab mirror).
- (3)–(5): the full run from checkpoints under the 10 h stop rule (`stop_after_hours`):
  - (3) paused at `t2b_boot_24` after 37,790 s;
  - (4) 2026-11-24 00:30–10:30, paused at `t2b_boot_164` after 36,206 s;
  - (5) 20:41–23:24, completed after 9,823 s, and the checkpoints were removed as the code does on
    completion.
- Together (3)–(5) took 83,819 s (23.3 h), inside the 20.4–30.4 h projected from measured evaluation times.
- The memory-pressure stop of 2026-11-24 hit study 010's run, not this one. Each resume reads the same
  checkpoint key (a hash of PARAMS, code and the data MD5s), and every unit has its own named random stream,
  so a resumed unit is the one a single session would have computed.

**Budget and provenance.**
- 19.8 MB (19,794,952 bytes) were charged to the 200 MB budget, mostly the 235 Gaia DR3 queries of the
  addition: 469,041 rows for 469,041 ids, none unmatched.
- The two Zenodo files (213.8 MB) are exempt under the user's consent of 2026-11-21.
- The run's provenance log was 9.9 MB in the templated format, mostly the 469,041 `source_id`s of the 235
  queries, above the 1 MB guideline for results files (AGENTS.md 1.1). On the user's decision (2026-11-29,
  option A) the core library gained a digested form (T-071, design/029): `results/provenance.json` (146 kB)
  keeps every record and field, but each request with at least 100 varying parameters carries a fingerprint
  (count, sha256, first and last parameter) instead of the list (234 of 237 records). The full templated
  file is kept outside the project at `<astrolab cache>/provenance_full/012-m12-poor-old-heart/provenance-20261125T0424540000.json` (10,405,257 bytes; its sha256 and size are
  recorded in `digested_from`), and `astrolab.provenance.expand(json, full=...)` checks it against the
  fingerprints and restores every request. The digested file was made from the run's own log, without
  rerunning; future formal runs write this form automatically when the templated log exceeds 1 MB.

**Load checks (`load.json`).**
- L1: both MD5s match.
- L2: the mapping of 4.13 item 1.
- L3: 1,586,888 metallicity rows and 1,250,764 kinematics rows, no duplicated `source_id`.
- L4: join fraction 1.0000.
- L5: the median J<sub>φ</sub> is negative (−1,059), so J<sub>φ</sub> is flipped to positive = prograde, as section 4.1
  prescribes.
- L6: no parallax-dependent cut (ϖ/σ_ϖ < 1 for 2.7% of the stars below −0.5).
- L7: [M/H] spans −2.616 to 0.603; the 0.1th percentile is −2.214, and 29 stars lie below −2.5.

**Overall readings** (section 2, mechanical):
- **Reproduction: "not reproduced"** (T1, T3 (a)).
- **Robustness of R22's picture: "challenged"** (T4, T5 a₅).

Section 6 qualifies both readings (post hoc). They stand as labels.

| Test | Label | Key numbers |
|---|---|---|
| T1 recount | **not reproduced** (abstract count disagrees; fraction label disagrees) | N(−2.7 < [M/H] < −1.5) = N(< −1.5) = 30,589 against ∼18,000 (no star is below −2.7). N(< −2) = 5,606 (">4,000" agrees; "∼5,000" disagrees). N(< −1) = 100,458 ("almost 100,000" disagrees, since the window is 90,000–99,999; "∼70,000" disagrees). Total 1,586,888. Pairs: 18,000/20,000 → neither; >4,000/5,000 → first; 100,000/70,000 → neither |
| T2a σ, reproduction (version (i)) | **reproduced** | σ̂ = 2.704 kpc, 95% [2.678, 2.730]; not at a bound; grid converged (300 nodes, change 2·10⁻⁷ kpc on doubling) |
| T2a σ of the population (version (ii)) | **undetermined (method bias)** | σ̂ = 2.713 kpc [2.687, 2.738]. Known-answer mocks at σ = 2.7 kpc recover 2.211 kpc (median; bias −0.489 ± 0.001 kpc; version (i): 2.198, −0.502), far beyond the 0.1 kpc gate. (ii) − (i) = 0.009 kpc. Reference fits (50,000-star subsamples): 2.587/2.596 kpc for −1.5 to −1.0 and 2.828/2.832 kpc for −1.0 to −0.5 |
| T2b shape | **undetermined (checks failed)** | False-positive check 0 of 100: all 100 mocks with q = 1 and the falling completeness gave "flattened preferred", median q̂ 0.71. Power check 100 of 100: median q̂ 0.41 for a true 0.5. On the data (29,995 stars at \|b\| ≥ 5°): flattened σ = 3.74 kpc, q = 0.397, profile 95% [0.395, 0.401], bootstrap [0.389, 0.406], 2ΔlnL = 7,942. Power law: r<sub>c</sub> = 1.39 kpc, α = 4.56, q = 0.23 (ΔBIC 9,539 over the flattened Gaussian, reported; step 2 not run because a check failed). Latitude variants 3° and 8°: q 0.399–0.402 and 0.369–0.375 |
| T2b f₅ (spherical model, as the shape is undetermined) | **undetermined (method bias)**, inherited from T2a (ii) | f₅ = 0.672 [0.663, 0.679]; flattened 0.555 [0.546, 0.565]; power law 0.885 [0.851, 0.938] (reported) |
| T3 (a) J<sub>φ</sub>/J<sub>tot</sub>, [M/H] < −2 | **net rotation** | 0.125, 95% [0.089, 0.157] (primary sample 3 < R<sub>apo</sub> < 7 kpc); mean v<sub>φ</sub> 18.0 km/s (file) |
| T3 (b) −1.1 < [M/H] < −0.9 | **rotation dominated** | 0.542 [0.534, 0.551]; mean v<sub>φ</sub> 88.9 km/s |
| T3 (c) transition width | **gradual** | 10–90% width 1.35 dex [1.14, 1.61] against w₀ = 0.262 dex (0.1 dex blur; 0.379 and 0.493 at 0.15 and 0.2 dex), so the threshold max(0.4, w₀ + 0.1) = 0.4 dex. Bin means from −2.0 to −0.6: 0.168, 0.215, 0.283, 0.341, 0.419, 0.542, 0.695, 0.818 |
| T3 all-R_apo variant | (a) net rotation; (b) **not rotation dominated**; (c) gradual | 0.085 [0.063, 0.109]; 0.461 [0.455, 0.468]; width 1.18 [1.06, 1.32] dex (reported, not in the readings) |
| T4 metallicity scale | **sensitive** (shift +0.1 dex → T3 (b)) | Under the +0.1 shift, T3 (b) becomes "not rotation dominated". Every other variant keeps both T3 labels. σ (version (ii)) stays within 2.685–2.737 kpc (≤ 0.03 kpc from 2.713), and the mass with R22's choices within 4.63–7.94·10⁷ M☉ (factor ≤ 1.32 from 6.12·10⁷). N(< −1.5) is 23,140 / 39,675 under ±0.1 dex and 31,469 / 34,040 (medians) under 0.1 / 0.2 dex noise. The elasticities match the slope-only prediction to within about 15% (at −2: +0.423 against 0.488), and no count is dominated by scatter from above |
| T5 g (GSE-like, e ≥ 0.75 and R<sub>apo</sub> ≥ 10 kpc) | **moderate** | 0.137 [0.132, 0.143] (14,972 kinematics stars with [M/H] < −1.5, i.e. 49% of the 30,589); variants 0.125 (−1.9 to −1.2) and 0.128 (< −1.2) |
| T5 a₅ (R<sub>apo</sub> < 5 kpc) | **not confirmed** | 0.410 [0.402, 0.417]; variants 0.475 [0.469, 0.480] (−1.9 to −1.2) and 0.456 [0.450, 0.461] (< −1.2) |
| T6 mass (no label) | R22's choices give ≥ 5·10⁷ M☉: **yes** | 30,589 × 800 M☉ × 1 × 2.5 = 6.12·10⁷ M☉. The table spans 1.81·10⁷ to 1.53·10⁸ M☉ over m<sub>giant</sub> 800/1,000/2,000 M☉, f_bright 1 or 0.857 (computed on 21,003 stars with ϖ/σ_ϖ > 5), f 1 or 2.5, and N or N(1 − g) |

**What the labels say, before the referee's points.**
- The public metallicity file contains about 1.7 times the abstract's count of stars below −1.5.
- The spherical extent reproduces R22's 2.7 kpc to within 0.01 kpc. But the same estimator recovers 2.2 kpc
  from mocks built at 2.7 kpc, so the population's σ cannot be read from it. The bias test was run at
  σ = 2.7 kpc only.
- The flattening test cannot tell a flattened population from the specified falling completeness.
- The stars below −2 rotate a little; those near −1 are rotation dominated; the transition is gradual.
- Rotation domination near −1 depends on a 0.1 dex shift of the metallicity scale.
- Only 41% of the kinematic metal-poor stars have apocentres below 5 kpc.
- R22's mass arithmetic, applied to our count, gives 6.1·10⁷ M☉.

### R22-CHK (addendum 4.14, T-070)

Formal run of 2026-11-29 (`parts = ["chk"]`, a temporary committed PARAMS edit, reset afterwards; 53 s; cache
only). Every number is in `results/r22_chk.json` (records `provenance_chk.json`, `run_info_chk.json`).
`summary.json`, `load.json` and `t1.json`–`t6.json` are unchanged. R22-CHK changes no T1–T6 label and
neither reading.

**Not testable (not in the files):** a different [M/H] column (only `mh_xgboost_rgb`), and R22's
δv<sub>RVS</sub> < 5 km/s cut (no RVS-error column).

**Frame test** (1,250,764 joined stars).
- Medians per convention: H 10.512°, **G− 0.109°**, G+ 11.767°. G− is accepted.
- The chosen form is the free-R0 form with R0 = 8.1 kpc and z<sub>sun</sub> = 20.8 pc (0.109°). The other G− forms:
  free R0 8.1 kpc with z<sub>sun</sub> = 0, 0.199°; fixed R0 8.2 kpc, 0.375° (z<sub>sun</sub> = 20.8 pc) and 0.429° (z<sub>sun</sub> = 0).
  The mirrored forms lie at 24.5–27.0°.
- R<sub>GC</sub> for V5, V6, V9 and S2–S5 is therefore the file's own radius about the origin.

**Part A, the curve.** Values per bin (bins named by their centre; the last column is the extra bin):

| Variant | n | −2.0 | −1.8 | −1.6 | −1.4 | −1.2 | −1.0 | −0.8 | −0.6 | [−1.6, −1.4) |
|---|---|---|---|---|---|---|---|---|---|---|
| V0 (primary, mean (baseline)) | 830,766 | 0.168 | 0.215 | 0.283 | 0.341 | 0.419 | 0.542 | 0.695 | 0.818 | 0.305 |
| V1 (primary, median) | 830,766 | 0.244 | 0.335 | 0.458 | 0.534 | 0.665 | 0.824 | 0.935 | 0.974 | 0.480 |
| V2 (primary, R<sub>apo</sub>-pixel average) | 830,766 | 0.163 | 0.220 | 0.288 | 0.347 | 0.426 | 0.560 | 0.712 | 0.818 | 0.309 |
| V3 (all R<sub>apo</sub>, mean) | 1,250,764 | 0.148 | 0.179 | 0.235 | 0.259 | 0.342 | 0.461 | 0.623 | 0.767 | 0.247 |
| V4 (R<sub>apo</sub> < 5 kpc, mean) | 414,742 | 0.142 | 0.173 | 0.247 | 0.267 | 0.341 | 0.405 | 0.517 | 0.652 | 0.260 |
| V5 (3D r < 4 kpc, mean) | 365,371 | 0.117 | 0.147 | 0.204 | 0.216 | 0.279 | 0.368 | 0.491 | 0.626 | 0.210 |
| V6 (cylindrical R < 4 kpc, mean) | 410,735 | 0.113 | 0.131 | 0.203 | 0.215 | 0.281 | 0.373 | 0.506 | 0.642 | 0.210 |
| V7 (primary, ϖ/σ_ϖ ≥ 5, mean (reported only)) | 183,692 | 0.168 | 0.215 | 0.283 | 0.341 | 0.419 | 0.542 | 0.695 | 0.818 | 0.305 |
| V8 (all R<sub>apo</sub>, median) | 1,250,764 | 0.160 | 0.189 | 0.267 | 0.292 | 0.456 | 0.693 | 0.897 | 0.967 | 0.275 |
| V9 (3D r < 4 kpc, median) | 365,371 | 0.102 | 0.135 | 0.212 | 0.210 | 0.334 | 0.506 | 0.701 | 0.860 | 0.208 |

At R22's two quoted points (0.25 at −1.5, using the extra bin; ∼0.9 at −0.8):

| Variant | at −1.5: value ± SE (n) | distance to 0.25 | at −0.8: value ± SE (n) | distance to 0.9 |
|---|---|---|---|---|
| V0 | 0.305 ± 0.009 (4,584) | 0.055 | 0.695 ± 0.002 (37,985) | 0.205 |
| V1 | 0.480 ± 0.019 (4,584) | 0.230 | 0.935 ± 0.001 (37,985) | 0.035 |
| V2 | 0.309 ± 0.010 (4,584) | 0.059 | 0.712 ± 0.002 (37,985) | 0.188 |
| V3 | 0.247 ± 0.007 (8,305) | 0.003 | 0.623 ± 0.002 (60,584) | 0.277 |
| V4 | 0.260 ± 0.009 (3,841) | 0.010 | 0.517 ± 0.003 (34,770) | 0.383 |
| V5 | 0.210 ± 0.008 (5,108) | 0.040 | 0.491 ± 0.003 (36,272) | 0.409 |
| V6 | 0.210 ± 0.007 (6,203) | 0.040 | 0.506 ± 0.003 (40,634) | 0.394 |
| V7 | 0.305 ± 0.010 (4,584) | 0.055 | 0.695 ± 0.002 (37,985) | 0.205 |
| V8 | 0.275 ± 0.014 (8,305) | 0.025 | 0.897 ± 0.002 (60,584) | 0.003 |
| V9 | 0.208 ± 0.012 (5,108) | 0.042 | 0.701 ± 0.004 (36,272) | 0.199 |

**Curve label: "matched by V8"** (all R<sub>apo</sub>, median: 0.025 and 0.003 from the two points). Point A alone is
matched by V3, V4, V5, V6, V8 and V9; point B only by V1 and V8. V0 (R22's stated sample and statistic) is 0.055
and 0.205 away. V7 equals V0 in every bin, as expected for a consistency check.

**Part B, the counts.**

| Sample | N(< −2) | N(< −1.5) | N(< −1) |
|---|---|---|---|
| S0 (whole metallicity file) | 5,606 | 30,589 | 100,458 |
| S1 (kinematics subset) | 2,715 | 15,063 | 50,784 |
| S2 (S1, 3D r < 4 kpc (file positions)) | 1,521 | 9,126 | 32,080 |
| S3 (S1, cylindrical R < 4 kpc) | 2,027 | 11,310 | 38,310 |
| S4 (referee's estimator with S2 (reported only)) | 3,141 | 18,533 | 63,459 |
| S5 (referee's estimator with S3 (reported only)) | 4,185 | 22,968 | 75,783 |
| S6 (S0, ϖ/σ_ϖ ≥ 5 (reported only)) | 3,155 | 17,213 | 57,083 |
| S7r (S0, parallax-based 3D r < 4 kpc) | 2,497 | 15,612 | 55,272 |
| S7R (S0, parallax-based cylindrical R < 4 kpc) | 3,529 | 20,065 | 67,342 |

S7 excludes 121 stars below −1.5 (707 below −1) with ϖ + 0.02 mas ≤ 0; no star below −1 lacks a parallax (results; section 4.13: every star below −0.5 has an addition parallax).

Statements and the samples that agree (S0's comparisons with ">4,000" and "almost 100,000" are predetermined
and are not new evidence):

| Statement | primary: agrees | secondary only (±10%) |
|---|---|---|
| abstract ∼18,000 (−2.7 to −1.5) | S4, S6 | none |
| III.2 >4,000 (< −2) | S0 (predetermined), S5 | none |
| III.2 ∼18,000 (< −1.5) | S4, S6 | none |
| III.2 almost 100,000 (< −1) (S0 disagrees: predetermined) | none | none |
| Fig. 4 ∼5,000 (< −2) | none | none |
| Fig. 4 ∼20,000 (< −1.5) | S7R | S4 |
| Fig. 4 nearly 100,000 (< −1) | none | none |
| IV ∼20,000 (< −1.5) | S7R | S4 |
| IV ∼70,000 (< −1) | S7R | S4, S5 |

**Subset label: "not supported"**: neither S7r (15,612) nor S7R (20,065) lies in the 17,100–18,900 window of
the two ∼18,000 statements. S7R agrees with the whole-sample statements of Fig. 4 (∼20,000) and Section IV
(∼20,000 and ∼70,000).

**What the labels say, before the referee's points.** One variant, the median over all apocentres, lands on
both of R22's quoted curve points; R22's stated sample and statistic do not. Under the registered parallax
convention, an R<sub>GC</sub> < 4 kpc cut does not give ∼18,000 stars below −1.5.

### T2-CAL (addendum 4.15, T-069)

Formal run of 2026-11-30 to 2026-12-01 (`parts = ["t2cal"]`, a temporary committed PARAMS edit, reset
afterwards; cache only). It ran in three sessions:
- 2026-11-30: paused at the user's request after about 1.4 h;
- 2026-12-01: paused by `stop_after_hours` after 10 h;
- 2026-12-01: completed after 1.3 h (4,669 s, the only session `run_info_t2cal.json` records).

Wall time was about 12.7 h. The file's `compute_hours` (6.935 h) omits the Part B closure set, the
completeness sets and the PPCs, so it under-reports the compute (referee C1; the true compute is about
11.5–12.5 h, referee).

Every number is in `results/t2cal.json` (records `provenance_t2cal.json`, `run_info_t2cal.json`).
`summary.json`, `load.json`, `t1.json`–`t6.json` and `r22_chk.json` are unchanged. T2-CAL changes no T1–T6
label and neither reading. The reduction rule did not fire: after the first 10 Part B mocks (66.3 s each) the
projection was 13.29 h ≤ 15 h, so every set has 100 mocks.

**Part A, the σ grid** (version (ii), 100 mocks per σ, full footprint, 30,589 stars per mock):

| σ<sub>true</sub> (kpc) | median σ̂ (ii) | 2.5–97.5% | median σ̂ (i) | colour SSD against the data |
|---|---|---|---|---|
| 2.7 | 2.209 | [2.188, 2.227] | 2.196 | 0.323 |
| 3.0 | 2.359 | [2.333, 2.382] | 2.347 | 0.331 |
| 3.3 | 2.495 | [2.470, 2.522] | 2.484 | 0.337 |
| 3.6 | 2.623 | [2.598, 2.650] | 2.613 | 0.343 |

- No mock fit is at a bound.
- Check (a) passes: every curve increases.
- Check (b) passes: the 2.7 set's median is 2.2088 kpc, against the formal 2.2108 kpc.
- The recovery ratio σ̂/σ_true falls from 0.82 at 2.7 kpc to 0.73 at 3.6 kpc.
- The data's σ̂ = 2.713 kpc lies above the 97.5% curve at 3.6 kpc (2.650). There is no point value, and both
  ends of the 95% interval are open, "> 3.6 kpc", in the percentile band and in the normal band. The Part A
  closure set was therefore skipped (fallback of section 4.15).

**f₅ (calibrated, spherical).** Both ends of the interval are open below f5_sph(3.6 kpc) = 0.413. Reported
without a label: the flattened f₅ is 0.345 at σ<sub>fl</sub> = 4.89 kpc and q = 0.436 (not a calibrated value; see
section 6, C2).

**Part B, the q grid** (100 mocks per q, |b| ≥ 5°, 29,995 stars per mock). With no σ point value, σ<sub>q</sub> =
3.735 kpc × 2.7/2.2108 = 4.562 kpc (κ = 1.2213, the fallback).

| q<sub>true</sub> | median q̂ | 2.5–97.5% | median flattened σ̂ (kpc) |
|---|---|---|---|
| 0.4 | 0.368 | [0.361, 0.377] | 3.510 |
| 0.5 | 0.447 | [0.437, 0.454] | 3.476 |
| 0.7 | 0.572 | [0.558, 0.585] | 3.448 |
| 1.0 | 0.698 | [0.680, 0.713] | 3.432 |

- Check (a) passes.
- The data's q̂ = 0.397 maps to a point value of 0.436, 95% [0.426, 0.447] (normal band [0.427, 0.446]) (not a
  calibrated value; see section 6, C2).
- The closure set (100 mocks at σ<sub>q</sub> and q = 0.436) has median q̂ 0.3985, within 0.005 of 0.397: passed.
- **Check (c) fails.** The closure set's median flattened σ̂ is 3.486 kpc, 6.7% below the data's 3.735 kpc
  (tolerance 3%).

**Completeness arm** (σ<sub>q</sub>, with the formal completeness thinning). At q = 1.0 the median q̂ is 0.682 and the
2.5th percentile 0.669; the data's 0.397 lies below it. At q = 0.7 (reported only) the median is 0.560,
2.5–97.5% [0.548, 0.575].

**PPCs** (five pooled mocks each; D ≤ 0.05 established, D > 0.10 not established):

| PPC | D(ϖ) | D(G) | D(BP − RP) | D(\|b\|) | outcome |
|---|---|---|---|---|---|
| spherical (σ = 3.313 kpc, the fallback 2.7 × 2.713/2.211; full footprint) | 0.130 | 0.075 | 0.265 | 0.069 (not judged) | realism not established |
| flattened (σ<sub>q</sub> = 4.562 kpc, q = 0.436; \|b\| ≥ 5°) | 0.064 | 0.092 | 0.251 | 0.077 | realism not established |

- Each mock's own D(BP − RP) is 0.263–0.267 (spherical) and 0.248–0.254 (flattened).
- At |b| ≥ 5° the mocks are redder than the data: the median BP − RP is higher by 0.11, 0.21 and 0.24 mag
  (spherical) and 0.12, 0.20 and 0.19 mag (flattened) in the bins 5–10°, 10–20° and 20–30°. At 0–5° the
  difference is 0.01 mag.
- In the spherical PPC the mocks' median ϖ is lower than the data's by 0.014–0.023 mas in every |b| bin. Its
  D(ϖ) within the bins (a note only) is 0.178, 0.128, 0.140 and 0.180 for 0–5°, 5–10°, 10–20° and 20–30°.
- The yardstick D(ϖ) between the pooled 3.0 and 3.3 kpc sets is 0.019.

**Labels** (as registered):
- σ<sub>true</sub>: **"different from 2.7 kpc (conditional: mock realism not established)"**
- f₅: **"not most within 5 kpc (calibrated; statistical interval only) (conditional: mock realism not
  established)"**
- q<sub>true</sub>: **"undetermined (σ<sub>q</sub> mismatch) (conditional: mock realism not established)"**
- spherical and flattened PPC: **"realism not established"**

**What the labels say, before the referee's points.** The calibration maps the data's σ̂ above 2.7 kpc, as
4.15 expected. But the mapped value lies beyond the grid (> 3.6 kpc), not near the expected 3.2 kpc, so the
calibrated spherical f₅ is below 0.413. Both PPCs fail on BP − RP, so every label is conditional. q is
undetermined because the mocks' flattened σ̂ falls 6.7% short of the data's (check (c)).

### R22-FWD (addendum 4.16, T-072)

Formal run of 2026-12-03 (`parts = ["fwd"]`, a temporary committed PARAMS edit, reset afterwards; 26 s; cache only).
Every number is in `results/r_fwd.json` (records `provenance_fwd.json`, `run_info_fwd.json`); no other result file
changed. 100,458 stars below −1 counted (30,589 below −1.5; none lacks a parallax).

Expected counts below −1.5 within cylindrical R < 4 kpc (rounded; Poisson-binomial SD about 50):

| Density | zp 0 | zp 0.02 | zp 0.04 | label |
|---|---|---|---|---|
| sph σ 2.7128 | 20,640 | 21,896 | 22,138 | not consistent at any zero point |
| sph σ 3.6 | 18,510 | 20,325 | 21,070 | consistent only at some zero points |
| flat | 20,640 | 21,815 | 21,947 | not consistent at any zero point |
| pow | 19,086 | 20,779 | 21,264 | not consistent at any zero point |

Spread over the densities: 18,510-20,640 (zp 0), 20,325-21,896 (0.02), 21,070-22,138 (0.04). The 3D counts (r < 4
kpc) are 13,246-17,149; below −2, 3,255-3,989 (cylindrical); below −1, 62,229-73,515 (cylindrical).

**Reading: "undetermined (density)"** (the labels differ; no zero point straddles the window). It rests on the σ =
3.6 kpc sphere at zp 0 (18,510); without it, the three fitted densities agree on "not consistent at any zero point"
(the power law at zp 0 misses the window by 186).

*Against the expectations stated before the run:* the four densities disagreeing ("undetermined (density)") held;
the counts lying above the raw S7 counts at the same zero point held for σ 2.7128 but failed for σ 3.6 (narrowly in the cylindrical counts, by about 4% in 3D)
(20,325 against 20,344 at 0.02 and 21,070 against 21,093 at 0.04, cylindrical, the naive counts recomputed at R0 =
8.122 by the referee; 13,246 against 13,738 in 3D at zp 0).

*Reading (with the referee, R22-FWD referee section; post hoc).* The label is sensitive to two choices, the σ 3.6 bound at zp 0 and this one: the
densities were fitted at zp = 0.02 and reused at 0 and 0.04. Refitting the spherical σ at each zero point (version
(ii) likelihood) gives σ = 3.509, 2.713, 2.425 kpc and counts 18,685, 21,896, 22,580; a refitted power law gives
18,130, 20,727, 21,432; so with self-consistent priors the expected true count is about 18,000 only if zp ≈ 0 (the file's
convention), and about 20,700-22,600 at the more plausible 0.02-0.04 mas (referee), which the referee compares with R22's "∼20,000" (Fig. 4,
Section IV), although R22 give that number for the whole sample or without a named subset. The spherical σ 2.71 prior is badly miscalibrated for the observed parallaxes (its top decile of the
probability integral transform holds 9,899 stars against 3,058 expected), which biases its count high; the power law is
nearly calibrated (referee). Stars with ϖ/σ_ϖ > 5 contribute 12,100-12,900 under every prior, the noisy ones 6,000-9,600
set by the prior (referee). A ±0.1 dex shift of the metallicity scale moves the −1.5 count by about ±25-30% (T4),
which dwarfs every term here. So R22-FWD neither supports nor refutes the subset reading of "∼18,000": a naive 1/ϖ count
and a model-expected true count are different quantities; the subset reading needs zp ≈ 0, which matches the file but
not R22's stated 0.02 mas. Follow-up: self-consistent priors per zero point with a calibration check (T-090).

### R22-FWD-SC (addendum 4.17, T-090)

Formal run of 2026-12-03 (`parts = ["fwdsc"]`, a temporary committed PARAMS edit, reset afterwards; cache only). Every
number is in `results/r_fwd_sc.json`; no earlier result file changed.

Refits (version (ii), R0 = 8.2 kpc): spherical σ 3.509 / 2.713 / 2.425 kpc at zp 0 / 0.02 / 0.04 mas; flattened (σ, q)
(4.587, 0.451) / (3.735, 0.397) / (3.419, 0.327); power law (r<sub>c</sub>, α, q) (3.0, 3.959, 0.211) / (1.391, 4.559, 0.228) /
(0.05, 5.231, 0.214); all converged; the power law is flagged at a bound at every zero point (q within 0.05 of 0.2; r<sub>c</sub>
at 3.0 kpc at zp 0 and 0.05 kpc at 0.04). PIT distances D: spherical 0.190 / 0.261 / 0.380, flattened 0.141 / 0.150 /
0.160, power law 0.020 / 0.023 / 0.026: only the power law is calibrated (D <= 0.05).

Expected counts below −1.5 within cylindrical R < 4 kpc (3D in brackets):

| Density | zp 0 | zp 0.02 | zp 0.04 |
|---|---|---|---|
| sph (refit) | 18,685 (13,365) | 21,896 (16,388) | 22,580 (17,547) |
| flat (refit) | 18,625 (13,205) | 21,815 (16,393) | 22,451 (17,797) |
| pow (refit) | 18,160 (13,812) | 20,779 (16,342) | 21,495 (17,249) |

**Reading 1 (three refitted densities): "consistent only at some zero points (rests on an at-bound or unconverged
fit)".** **Reading 2 (calibrated priors: the power law): "consistent only at some zero points (rests on an at-bound or
unconverged fit)".** In both, the window is reached only at zp 0. Against the expectations stated before the run:
reading 1 "consistent only at some" (the flattened density agreed), the power law calibrated and the spheres not, and
the window reached only near zp 0 held; not anticipated were the flattened Gaussian also being uncalibrated and the
qualifier firing on both readings.

*Reading (with the referee, R22-FWD-SC referee section; post hoc).* The qualifier is a technical artefact: with relaxed
bounds the power law's q stays at 0.211 (an interior optimum), r<sub>c</sub> moves 3.00 → 3.07 at zp 0 and the counts do not
change (18,160 → 18,158; 21,495 unchanged at 0.04) (referee). What the zp-0 in-window count depends on is q ≈ 0.21: with
q fixed at 0.4, 0.6 or 1.0 it is 18,953-19,213, outside the window (referee); so the only in-window self-consistent count
needs an extremely flattened power law at zp ≈ 0, and q ≈ 0.2 for the metal-poor heart likely absorbs latitude-dependent
selection or extinction that the model omits. The likelihood prefers zp ≈ +0.005 mas over 0.02-0.04 (also for the other
densities), which is not credible as a measurement against Lindegren et al.'s 0.02-0.04 mas and reads as misspecification
(referee). The PIT ordering tracks that preference but its differences (0.003-0.007) are below a KS critical value of about 0.008 at n ≈ 30,000, so the PIT cannot tell the zero points apart, and every D (>= 0.020) is above that value, so no fit is calibrated in a test sense (referee). In 3D the window is reached at zp 0.04 (17,249-17,797)
and missed at zp 0, so the zero point that supports "∼18,000" flips with the radius definition. Conclusion: the subset reading
of R22's "∼18,000" is neither supported nor refuted; the remaining levers move the count by about 0.25-5k (error scale about 0.25k, zero point and q 1-4k, 3D against cylindrical 4-5k) and the metallicity scale by 25-30%, none pinned down without modelling the luminosity function and
selection, which this study does not do. Nothing here is evidence against R22. The post-hoc count checks stop here.

### T2-POW (addendum 4.18, T-076)

Formal run of 2026-12-04 (`parts = ["t2pow"]`, a temporary committed PARAMS edit, reset afterwards; cache only;
0.16 h). Every number is in `results/t2pow.json`; no earlier result file changed. The baseline refit reproduced
σ̂(ii) = 2.7128 kpc (within 10⁻³ kpc); the restricted luminosity function has 5,250 stars (formal: 16,596).

| Arm | median σ̂(ii) (kpc) | 2.5–97.5% | reading | PPC D (ϖ / G / BP − RP / \|b\|) | PPC |
|---|---|---|---|---|---|
| P1 (power law, formal LF) | 2.090 | 2.072–2.104 | σ̂ below the data | 0.134 / 0.151 / 0.492 / 0.675 | not established |
| P2 (power law, restricted LF) | 2.057 | 2.036–2.074 | σ̂ below the data | 0.123 / 0.132 / 0.427 / 0.686 | not established |
| G2 (Gaussian 2.7, restricted LF) | 2.214 | 2.190–2.236 | σ̂ below the data | 0.134 / 0.057 / 0.167 / (0.092) | not established |

No mock σ̂ at a bound. **Overall reading (registered): "a power law like T2b's does not reproduce the data's σ̂"**
(both power-law arms about 0.6 kpc below 2.713 kpc). LF effect (reported): G2's median minus T2-CAL's 2.7 set is
+0.006 ± 0.002 kpc; D(BP − RP) 0.167 against T2-CAL's spherical 0.265 (drawn at σ = 3.31 kpc, not 2.7, so the shift
mixes σ and LF); the colour SSD falls from 0.247 (P1) to 0.057 (P2). Data refits (reported): σ̂(ii) 2.661 / 2.617 /
2.578 kpc at σ<sub>ϖ</sub> × 1.1 / 1.2 / 1.3 (f5_sph 0.683 / 0.698 / 0.711) and 3.509 / 2.425 kpc at zp 0 / 0.04 mas (f5_sph
0.434 / 0.764; R22-FWD-SC reproduced). σ<sub>q</sub> rule: no solution (σ·ρ(σ) peaks at 3.055 kpc at σ = 5.77 kpc, target
3.735). `compute_hours` now sums every T2-CAL mock set (offline test; `t2cal.json` keeps its recorded 6.935 h).

*Against the expectations stated before the run:* reading 3 (one of the two expected), the restricted LF making the
mocks bluer (SSD 0.247 → 0.057), G2 moving by a few hundredths (+0.006), σ<sub>ϖ</sub> × 1.3 lowering σ̂ (by 0.13 kpc) and the
zero-point refits reproducing R22-FWD-SC all held; P1's σ̂ (2.09) fell below the guessed 2.3–3.0 kpc and D(BP − RP)
stayed above the guessed 0.10–0.20 for the power-law arms.

*Reading (with the referee, T2-POW referee section; post hoc).* The registered reading holds as a statement about
these mocks, but it is not yet usable as evidence about the data's density profile.
- **The power-law mocks do not have the data's latitude footprint.** With q = 0.2285 most accepted mock stars lie at
  |b| < 5° (pooled D(|b|) 0.68; in the referee's geometry check 91% of in-field draws at |b| < 5°, 79% at |b| < 3°),
  where the data have 594 of 30,589 stars (1.9%; `t2.json`). The mocks use the full footprint because the data's σ̂ does
  (4.18), but the data's footprint is effectively |b| ≳ 3–5° (the XP selection and extinction near the plane are not
  modelled, and the fixed extinction law was tuned on colours, not counts). The mocks' σ̂ is therefore measured mostly
  on low-latitude sightlines; "σ̂ below the data" is likely at least partly a footprint artefact (plausible because the likelihood is
  direction-conditional, but untested until T-095). Even at 20–30°, P1's median ϖ
  is 0.196 mas against the data's 0.125 (D(ϖ) 0.36 in that bin).
- **The inputs are fitted, not true, parameters.** P1 and P2 use T2b's fitted (r<sub>c</sub>, α, q) as truth, with q at its fit
  bound, while T2-CAL showed that the estimator recovers about 0.82 σ for a Gaussian; P1's 2.090 / 2.713 = 0.77 is of
  the same size. No power-law closure was run (the mocks were not refitted with T2b's power-law fit), so whether a
  power law whose *recovered* parameters match the data's gives σ̂ ≈ 2.713 is untested.
- The LF matters about six times more for the power law (P1 − P2 0.033 kpc) than for the Gaussian (0.006); no single
  data-side lever (σ<sub>ϖ</sub> × 1.3: −0.13 kpc; zero point) closes the 0.6 kpc gap. The σ<sub>q</sub> "no solution" is forced by the
  chosen linear-ρ extrapolation (stated in 4.18).
- So T2-CAL's model-family question stays open: the single-Gaussian calibration is not rescued, and the power law is
  neither confirmed nor excluded. The test that would decide it, a footprint-matched (|b| ≥ 5°) power-law closure, is
  registered as T-095.

### T2-PC (addendum 4.19, T-095)

Formal run of 2026-12-04, 04:05–09:03 (`parts = ["t2pc"]`, a temporary committed PARAMS edit, 5107abd, reset
afterwards, a220cde; cache only). Compute 18,157 s ≈ 5.04 h against the projected 4.40 h, so the stages were not
reduced (20 mocks each). Every number is in `results/t2pc.json`; no earlier result file changed. The baseline check
passed: the data's |b| ≥ 5° sample (n = 29,995) refitted to σ̂(ii) = 2.6950 kpc (shift 0) and to the recorded
power-law lnL (relative difference 0). No mock generation or fit failed and every power-law fit converged; the
effective tolerance equalled the registered one at every stage (2 × SE_median was below it).

| Stage | θ<sub>in</sub> (r<sub>c</sub>, α, q) | median θ̂ (r̂<sub>c</sub>, α̂, q̂) | fits at a bound (r<sub>c</sub> / α / q, of 20) | median σ̂(ii) (kpc) | distance |
|---|---|---|---|---|---|
| 0 | (1.391, 4.559, 0.2285) | (0.05, 6.105, 0.200) | 15 / 0 / 20 (r<sub>c</sub> and q pinned) | 2.290 | 20.68 |
| 1 | (2.732, 3.012, 0.2570) | (1.598, 4.757, 0.2051) | 0 / 0 / 1 | 2.594 | 3.87 |
| 2 | (2.525, 2.813, 0.2804) | (1.607, 4.634, 0.2217) | 0 / 0 / 0 | 2.623 | 2.28 |
| 3 | (2.309, 2.738, 0.2872) | (1.569, 4.598, 0.2269) | 0 / 0 / 0 | 2.632 | 1.53 |

Target θ<sub>D</sub> = (1.391, 4.559, 0.2285), tolerance (0.15 kpc, 0.15, 0.02); the distance is Σ|median θ̂ − θ<sub>D</sub>|/tolerance.

- **Closure (registered): "not reached (best stage 3)".** Stage 3 misses only on r<sub>c</sub> (|Δ| 0.178 kpc > 0.15); α
  (0.039) and q (0.0016) are inside.
- **Footprint control** (reported, no reading): stage 0's median σ̂(ii) is 2.290 kpc against T2-POW P2's 2.057, a
  shift of +0.233 kpc from the footprint alone.
- **Final set** (100 mocks at stage 3's input, none failed, no σ̂ at a bound): σ̂(ii) median 2.625 kpc, 2.5–97.5%
  2.606–2.651, 16–84% 2.616–2.636 (MAD 0.0065); the data's 2.6950 lies above: **"σ̂ below the data"**. PPC (five
  mocks pooled against the data's |b| ≥ 5° stars): D(ϖ) 0.032, D(G) 0.075, D(BP − RP) 0.191, D(|b|) 0.220:
  **"realism not established"**.
- **Overall reading (registered): "undetermined (closure not reached)"**; the best stage's σ̂(ii) median is 2.632 kpc
  (2.5–97.5% 2.610–2.654, 20 mocks).

*Against the expectations stated before the run:* the footprint raised stage 0's σ̂ well above 2.06 (2.290, just below the
guessed 2.3–2.6 kpc); the input q moved upward (0.2285 → 0.287), as guessed; the overall reading is
4, one of the two expected; the PPC did not pass, as expected. Not guessed: the input α had to fall from 4.56 to about
2.7 and r<sub>c</sub> to rise to about 2.3 kpc.

*Reading (with the referee, T2-PC referee section; post hoc).* The registered reading stands: "undetermined (closure
not reached)".
- The footprint alone raised σ̂ by 0.23 kpc, about a third of T2-POW's gap (0.66 kpc against 2.713; 0.64 kpc against
  the |b| ≥ 5° value 2.695); the stage updates of the inputs closed most of the rest.
- Near closure the remaining gap is small: the final set's median lies 0.07 kpc (2.6%) below the data's 2.6950, and
  the referee's regression over stages 1–3, which we checked, predicts σ̂ 2.622–2.630 kpc at θ̂ = θ<sub>D</sub>, about 0.065 kpc
  (2.4%) below; the r<sub>c</sub> miss contributes about 0.016 kpc. The 2.5–97.5% band is Monte Carlo scatter only. In T2-POW's
  data refits a parallax zero point of 0 or 0.04 mas (±0.02 from 0.02) moves σ̂ by +0.80/−0.29 kpc, more than the gap,
  while σ<sub>ϖ</sub> × 1.1 moves it by only −0.05 kpc, less than the gap; those refits use the full sample (n = 30,589) and move
  only the data side (a different zero point would also move θ<sub>D</sub> and so the closure). The gap is therefore comparable
  to or inside the known systematics (precise, not accurate), and T2-CAL's σ beyond its grid is not settled by the
  model family either way.
- The mocks are still not realistic (D(|b|) 0.22, D(BP − RP) 0.19), so the input that reaches near-closure is tuned in
  a mock world whose selection differs from the data's; θ<sub>in</sub> and the final σ̂ could move with a better selection
  model.
- The substantive finding is the selection bias of the version (ii) power-law fit, which the likelihood omits: in
  this mock world the data's α̂ 4.56 corresponds to an input α of about 2.7, q is biased by about −0.06, and at θ<sub>D</sub>
  the refit pins r<sub>c</sub> and q at their bounds. T2b's α (4.56) is therefore not a slope measurement and should not be
  compared with literature slopes (such as the 4.5 quoted in 4.4) without a selection correction; the size of the
  correction is uncertain while the mocks are not realistic.
- Nothing here changes the T1–T6, T2-CAL or T2-POW labels or the claims' status. The closure line stops here (section
  6); a direction-conditional test is left as an open question (section 7).

## 6. Referee notes

Independent referee (2026-11-25; a subagent given sections 1–4, the code, the results and the Lean
quote–type–content table, not our conclusions). It recomputed every label and both readings from the
results files and found them correct, and it found no label-changing bug and no moved goalpost. Its
points were triaged against the files and R22's arXiv v1. The quotes below were checked verbatim on
arxiv.org/html/2209.02722v1.

Every interpretation in this section is **post hoc, 2026-11-25**: none changes a label or a reading of
section 5. Numbers marked "(referee)" are the referee's own computations, not repeated by us.

| # | Point | Status |
|---|---|---|
| 1 | **T3 (a) tests R22's abstract, which contradicts R22's own body.** The abstract says "Stars with [M/H] < −2 show no net rotation" and Section IV says "J<sub>phi</sub>/J<sub>tot</sub>(M/H<−2)≈0", but Section III.3 says "starting already at [M/H]<−2 there is some, albeit small, net J<sub>phi</sub>/J<sub>tot</sub>" and "some modest net rotation is present in the population well below [M/H]<−1.5". Our 0.125 [0.089, 0.157] agrees with III.3; under our δ = 0.05 rule R22's own Fig. 6 would also read "net rotation" (referee). Contamination from above shifts the bin's true [M/H] upward (count slope 2.1 dex per dex at −2, `t4.json`), which inflates the value but does not create it: the mean v<sub>φ</sub> is 18.0 km/s (file); median ratio 0.20 and 58% prograde (referee). | Accepted (post hoc): T3 (a)'s contribution to "not reproduced" contradicts the abstract and Section IV, not the paper as a whole. The pre-registration took the abstract as R22's claim (stated as such in Lean `stat_norot`, which flags III.3). |
| 2 | **T1 may compare different samples.** The Fig. 4 caption shows the whole sample ("∼20,000 stars with [M/H]<−1.5") and a subset "with presumed Galactocentric radii R<sub>GC</sub><4 kpc (in green), which are the focus of our analysis"; Section III.2 gives "∼18,000 with [M/H]<−1.5" without naming a sample. Applying the kinematics file's R<sub>GC</sub> < 4 kpc fraction to the full counts gives about 18,500 below −1.5 for 3D r < 4 kpc, and 4,185 / 22,967 / 75,782 below −2 / −1.5 / −1 for cylindrical R < 4 kpc (referee; crude, the kinematics file favours the near side). R22's own numbers are inconsistent: 18,000 × 800 × 2.5 = 3.6·10⁷ M☉, below the stated ≳5·10⁷. | Accepted as a possible explanation, only partly supported: the same caption gives ∼20,000 for the entire ∼1.7 million sample, and our file has 30,589 below −1.5 (32,769 scaled to 1.7 million), so the whole-sample statement is not matched either; only the referee's crude 3D r < 4 kpc estimate is near 18,000 (cylindrical R < 4 kpc: 22,967). Not verified; registered as T-070. T1's label follows the pre-registered rule (the abstract names the 2 million sample, not an R<sub>GC</sub> cut). |
| 3 | **The T2a bias decides f₅.** The mocks recover 2.21 kpc for 2.7 kpc with a 16–84% spread of ±0.01 kpc, so if the bias holds near the data, the true σ is about 3.2 kpc and the spherical f₅ falls from 0.67 to about 0.51 (0.57 at σ = 3.0, 0.49 at 3.3; referee). R22's eq. 1 conditions only on direction and ignores the BP < 15.5 flux limit acting through the luminosity function. The mocks' realism is unproven: extinction fit SSD 0.32 over eight colour statistics (a = 3.6 mag, b<sub>d</sub> = 2.5°), parallax errors resampled by G only, bias measured at one σ, no comparison of the mocks' observed ϖ, G, BP − RP and \|b\| with the data. σ is stable across latitude cuts (2.695–2.697 kpc) and T4 variants. | Accepted: "undetermined (method bias)" is the honest label, and the size of the bias is model-dependent. The σ-calibrated grid with a posterior-predictive check is registered as T-069. |
| 4 | **T2b's false-positive check fails by construction at this N.** All 100 q = 1 mocks with the falling completeness give q̂ ≈ 0.71, and the power mocks recover 0.41 for 0.5, so the data's 0.40 maps roughly to a true q of about 0.5 (referee), which is still flattened and close to Kurbatov et al. 2024 (arXiv:2410.22250, not re-verified here). With 2ΔlnL ≈ 7,900 and q intervals 0.005 wide, the "2ΔlnL > 10" test has no power to protect against a misspecified model at N = 30,000; the checks correctly overrode it. The power-law slope α = 4.56 is close to the Aurora slope 4.5 quoted in section 4.4. | Accepted (post hoc reading only). |
| 5 | **T5 a₅ is very likely selection-driven.** The kinematics file holds 49% of the [M/H] < −1.5 stars (14,972 of 30,589; it needs RVS and ϖ/σ_ϖ ≥ 5), favouring the near side, and distance errors inflate R<sub>apo</sub> (R22 say so). 88% of these stars lie at r < 5 kpc but only 41% have R<sub>apo</sub> < 5; among stars at r < 3 kpc, 66% do (referee). In R22's own range (−1.9 to −1.2), a₅ = 0.475 [0.469, 0.480], so the median apocentre is about 5 kpc against R22's mean of about 4 kpc. | Accepted (post hoc): the "challenged" reading leans on this label. |
| 6 | **T4 "sensitive" is a threshold effect.** T3 (b) = 0.542 [0.534, 0.551]; the bin means rise by about 0.6–0.8 per dex near −1, so a 0.1 dex shift moves the value by about 0.06–0.08 and crosses 0.5. Nothing else changes: σ by ≤ 0.03 kpc, the mass by a factor ≤ 1.32. Related, and not tested by any label: against R22's numbers (Section IV: 0.25 at −1.5 and about 0.9 at −0.8; the referee read about 0.68 at −1.0 and 0.95 at −0.6 from Fig. 6), our J<sub>φ</sub>/J<sub>tot</sub> curve lies above at −1.5 (0.28–0.34 near −1.5) and 0.1–0.2 below from −1.0 to −0.6 (0.542 at −1.0, 0.695 at −0.8, 0.818 at −0.6). With R22's curve, T3 (b) would not be near the threshold. | Accepted (post hoc). The curve mismatch is registered as T-070. |
| 7 | **XP at the metal-poor end.** XGBoost cannot extrapolate beyond its labels: the minimum is −2.616 and the 0.1th percentile −2.214, so the [M/H] < −2 bin is compressed. R22's precision is measured on training-set stars. The T4 trims show no concentration of the tail at the T<sub>eff</sub>–log g edges (the 5–95% trim removes 16% of the tail against 14% overall, referee). Crowding-blended XP spectra are untested. | Accepted limitation (section 4.11). |
| 8 | **T1 rule brittleness.** 100,458 counts as "disagrees" with "almost 100,000" (window 90,000–99,999), so the 100,000/70,000 pair reports "neither" although the file supports 100,000. | Accepted; the rule is applied as written and does not affect the readings. |
| 9 | **T3 (c) fit shape.** The logistic's upper asymptote is 1.05, above the physical maximum of 1, and the centre (−0.91) sits near the top of the bin range, so the plateau is barely sampled and the width is partly extrapolated; the w₀ mocks have their plateau inside the range. "Gradual" (1.35 dex against the 0.4 dex threshold) probably survives. | Accepted (reported only; T3 (c) is not in the readings). |
| 10 | **The Gaia addition ran on the Data Lab mirror, not the ESA archive named in 4.13 item 3.** | Rejected: 4.13 item 8 (2026-11-23, before the formal run) records the switch to Data Lab's `gaia_dr3.gaia_source` and says it replaces item 3's table. |
| 11 | **Resume.** Named random streams per unit, one checkpoint key (hash of PARAMS, code and data MD5s), 237 distinct provenance entries; no sign of bias or duplication. The checkpoint folder was deleted on completion, so per-session reuse cannot be audited directly. | No change. |
| 12 | **Lean: `gap_pure` is not a pure gap.** R22 Section III.2: "the low-[M/H] portion of n_*([M/H]) is not severely contaminated by spurious [M/H] estimates from some of the far more numerous stars of higher (true) metallicity"; Section II.3: a selection by [M/H]_XP "appears to be nearly pure". Our atom `Pure` ("not dominated") is weaker than that. | Fixed: renamed `stat_pure`, STAT [stated] with the III.2 quote and a note that the claim is qualitative, rests on training-set validation and the parallax distribution, and that Section IV still asks "How pure are the XP selected samples in this regime?". `explicit_insufficient` now rests on four gaps; `stated_insufficient` is unchanged. Lean test passes. |
| 13 | **Lean: `gap_template` overstates the gap.** R22 adopt M4 explicitly as their template (`mod_m4`). | Fixed: the note now says what is reconstructed is the template's application to this sample (luminosity cut, population, 800 M☉ arithmetic, GSE stars). The other gaps (`gap_sel`, `gap_onezone`, `gap_proto`) were found honest, and every [stated] quote was verified against the arXiv text and found no stronger than the Lean body. |
| 14 | **Literature** (referee, not verified here): Arentsen et al. 2020 (arXiv:1910.06337) and Ardern-Arentsen et al. 2024 (arXiv:2312.03847) find rotation persisting at low metallicity in the inner Galaxy, in line with T3 (a); Belokurov & Kravtsov 2022 (arXiv:2203.04980) find a sharp spin-up of in-situ stars, while our "gradual" fits a mixture with g ≈ 13% GSE-like stars; Chen et al. 2025 (arXiv:2511.18901) on the spread between XP metal-poor tails. | Noted. |
| 15 | **Most important next test:** a σ-calibrated known-answer grid for T2 (mocks at σ = 2.7, 3.0, 3.3, 3.6 kpc and q = 0.5, 0.7, 1), mapping the data's σ̂ and q̂ to true values and recomputing f₅, with a posterior-predictive check of the mocks' observed ϖ, G, BP − RP and \|b\| against the data; or the empirical luminosity function and BP < 15.5 limit inside the likelihood. | Registered as T-069. |

**Post-hoc summary (2026-11-25).** The mechanical readings stand: "not reproduced" and "challenged".
Their grounds are weaker than the labels suggest:
- **"Not reproduced"** rests on two tests:
  - T1, where R22's ∼18,000 may refer to an R<sub>GC</sub> < 4 kpc subset (referee; only partly supported: the Fig. 4 caption gives ∼20,000 for the entire ∼1.7 million sample, which our file also does not match);
  - T3 (a), where our net rotation agrees with R22's own Section III.3 and contradicts only the abstract
    and Section IV.
- **"Challenged"** rests on two tests:
  - T4, where a 0.1 dex shift crosses the 0.5 threshold of T3 (b), a threshold effect enlarged by our curve
    lying below R22's;
  - T5 a₅, which the RVS and parallax selection of the kinematics file probably biases low.
- The quantities R22 put most weight on remain undetermined because of method bias: the population's
  extent and the "most within 5 kpc" fraction.

### Referee, R22-CHK (independent subagent, 2026-11-29)

The referee recomputed every R22-CHK label and found them correct. Every interpretation below is **post hoc,
2026-11-29** and changes no label. Numbers marked "(referee)" are the referee's computations, not repeated by
us.

| # | Point | Status |
|---|---|---|
| R1 | **Part B is not diagnostic: distance systematics decide it.** The file's positions follow astropy's defaults (R0 = 8.122 kpc, z<sub>sun</sub> = 20.8 pc) with d = 1/ϖ_raw and no zero point (median 1/d − ϖ = −7e-7 mas, referee). Under that convention S7R gives 18,077 below −1.5, which agrees with both ∼18,000 statements, so the subset label would read "partly supported" (referee). Across parallax zero points of 0–0.04 mas the S7 counts span about 13.8k–21k (referee's table). 44% of the [M/H] < −1.5 stars have ϖ/σ_ϖ < 5 (1 − 17,213/30,589 from S6). R22 state a 0.02 mas zero point, but the file uses none (referee). | Accepted (post hoc). The registered label "not supported" stands, but it is not evidence against the subset reading: the question is undetermined by distance systematics. A forward-modelled count is registered as T-072. |
| R2 | **"Matched by V8" is not a physical explanation.** V8 is the median over all R<sub>apo</sub>, so it differs from R22's stated sample (3 < R<sub>apo</sub> < 7 kpc) and statistic (the mean ratio) in two ways, and different mechanisms carry the two points. Point A is matched by 6 of the 8 label candidates; only point B discriminates. V8 was registered after the referee's remark on medians had been disclosed. V8 misses narrowly R22's third number, "∼0.3 at [M/H]=−1.3" (Section III.3; −1.3 is a bin edge in the registered bins: V8's adjacent bins are 0.292 [−1.5, −1.3) and 0.456 [−1.3, −1.1), 0.374 interpolated; the referee's value centred on −1.3 is 0.356–0.365 (referee), about 0.06 above 0.3, just outside the 0.05 tolerance), and no variant of the file's curve reproduces all three numbers together (referee). A metallicity-scale shift would need about 0.5 dex to close the gap (referee). | Accepted (post hoc). The label "matched by V8" stands as registered. |
| R3 | **A disclosed count was wrong.** Section 4.14 disclosed S1 as 14,972 stars below −1.5; the kinematics subset has 15,063 (14,972 is T5's count after removing non-finite ecc and R<sub>apo</sub>). | Corrected with a dated note in 4.14. The argument (S2/S3 cannot reach 17,100) still holds. |
| R4 | **Minor.** V3, V5, V6, V8 and V9 include stars with NaN R<sub>apo</sub> (negligible). The free-R0 value 8.1 kpc is a grid artefact; the file's value is 8.122 kpc (R1). V7 is identical to V0, as expected. | Accepted; no change. |
| R5 | **The frame test is robust.** G− at 0.109° against 10.5° for the next convention, confirmed independently by the exact 1/ϖ match (R1). | No change. |
| R6 | **Literature** (referee, not verified here): Lindegren et al. 2021 (arXiv:2012.01742, parallax zero point); Bailer-Jones 2015 (arXiv:1507.02105) and Luri et al. 2018 (arXiv:1804.09376) on distances from parallaxes; GRAVITY Collaboration 2018 (arXiv:1807.09409, R0); Bennett & Bovy 2019 (arXiv:1809.03507, z<sub>sun</sub>); Belokurov & Kravtsov 2022 (arXiv:2203.04980). | Noted. |

### Referee, T2-CAL (independent subagent, 2026-12-01)

The referee was given the code and the results, not our conclusions. It recomputed every T2-CAL label and
found them all as registered in 4.15, with no goalposts moved. Every interpretation below is **post hoc,
2026-12-01** and changes no label. Numbers marked "(referee)" are the referee's own computations, not repeated
by us.

| # | Point | Status |
|---|---|---|
| C1 | **`compute_hours` under-reports.** It sums only Part A, the Part A closure set and the Part B grid (run.py lines 1388–1446 and 1524). The Part B closure set, the completeness sets and the PPCs are not added, so 6.935 h is too low. The wall time was 1.4 + 10.0 + 1.3 h ≈ 12.7 h; the true compute is about 11.5–12.5 h (referee). | Accepted: a records defect with no effect on any label. Section 5 states the under-report; `log.md` has a correction line. The code fix is T-076 (3). |
| C2 | **The κ rule for σ<sub>q</sub> assumed a constant relative bias, and Part A shows it is not constant.** The recovery ratio falls from 0.82 to 0.73 as σ rises, and check (c) caught the mismatch as designed. q̂'s bias also depends on σ: the formal mocks at q = 0.5 and σ = 2.7 kpc gave q̂ 0.406, against 0.447 here at σ<sub>q</sub> = 4.56 kpc. That difference is larger than the width of the q interval. | Accepted (post hoc). The q point 0.436 [0.426, 0.447] must not be quoted as a calibrated value. Under the mock model the data (q̂ 0.397) lie far below q = 1 (median q̂ about 0.68–0.70), so "flattened under the mock model" looks robust. That is a post-hoc reading, not the label. T-076 (4) replaces the κ rule. |
| C3 | **The motivation for the completeness arm is not supported.** Section 4.15 says a completeness falling towards the plane moves q̂ from 1 to about 0.71. At σ<sub>q</sub> = 4.56 kpc, q = 1 already gives q̂ 0.698 without thinning and 0.682 with it. The flattening bias is intrinsic to the direction-conditional estimator, and the completeness arm has little power. | Accepted (post hoc). A dated note is added to 4.15; the registered text is unchanged. |
| C4 | **Both PPCs fail badly, and σ̂ is beyond the grid. The most likely driver is that the Gaussian is the wrong model.** At \|b\| ≥ 5°, where dust is small, the mocks are 0.1–0.2 mag redder in BP − RP (D ≈ 0.25–0.27), and their ϖ is lower by 0.014–0.023 mas in every \|b\| bin. T2b's data prefer a cored power law (ΔBIC 9,539, α = 4.56, section 5), and Kurbatov et al. 2024 (arXiv:2410.22250, abstract verified by the referee) find power laws, with an Aurora slope of −4.5, in the inner Galaxy. So "σ<sub>true</sub> > 3.6 kpc" and "f₅ < 0.413" may mean "no Gaussian fits" rather than "the population is wider"; the power-law f₅ was 0.885 [0.851, 0.938]. Further contributors (referee): (a) the LF sample ([M/H] < −1.0) includes redder giants, and the extinction model under-reddens nearby stars; (b) Gaia σ<sub>ϖ</sub> is underestimated by up to about 30% (El-Badry, Rix & Heintz 2021, arXiv:2101.05282, verified by the referee); (c) the zero point is degenerate with σ; (d) the estimator's slope of about 0.43 amplifies any σ̂ offset about 2.3-fold, so a σ̂ wrong by about 0.2 kpc (8%) would bring f₅ back to 0.5 (referee); (e) a latitude-dependent selection and GSE contamination (g ≈ 0.14, T5) are absent from the mocks. | Accepted (post hoc), and the main caveat. The labels stand as registered and are already tagged "conditional: mock realism not established". The σ and f₅ results say more about a mismatch between the mocks or the model family and the data than about the population. T-076 (1) tests power-law known-answer mocks; T-076 (2) tests inflated σ<sub>ϖ</sub> and zero-point shifts. |
| C5 | **The run's mechanics are sound.** The resume path is fine: deterministic named streams, a key that hashes the PARAMS, code and data, code unchanged between 676d9b5 and 9c01fe1 except for the parts reset, atomic writes and a persisted reduction decision. The checkpoints were deleted after completion, so reuse across sessions cannot be audited afterwards. The spherical PPC had to run at σ = 3.31 kpc, which explains only about 0.03–0.04 of its D(ϖ) = 0.13 (referee). The belt intervals carry only the mock scatter (about ±0.02 kpc). | Noted. |
| C6 | **The labels are correct.** The referee recomputed every label from the file; all match 4.15. | No change. |
| C7 | **Literature.** Rix et al. 2022 (arXiv:2209.02722); Kurbatov et al. 2024 (arXiv:2410.22250, verified by the referee); El-Badry, Rix & Heintz 2021 (arXiv:2101.05282, verified by the referee); Belokurov & Kravtsov 2022 (arXiv:2203.04980); Horta et al. 2021 (arXiv:2007.10374), Arentsen et al. 2020 (arXiv:1910.06337) and Ardern-Arentsen et al. 2024 (arXiv:2312.03847), not verified; Lindegren et al. 2021 (identifier not checked). | Noted. |

**Reading after the referee (post hoc, 2026-12-01).** The registered labels are σ different from 2.7 kpc, f₅
not most within 5 kpc and q undetermined (σ<sub>q</sub> mismatch), all conditional. Both PPCs fail (BP − RP D ≈ 0.25), so
the Gaussian calibration does not establish σ or f₅. The referee's most likely explanation is that a single
Gaussian is the wrong model family; the power-law fit that T2b prefers gives f₅ 0.885. That is T-076.

### Referee, R22-FWD (independent subagent, 2026-12-03)

| # | Point | Status |
|---|---|---|
| F1 | **No code bug changes a number**; the grid converges (k = 300/600/1200: 20,640.4/20,640.1/20,639.6; 0.05-50 kpc: 20,638). | No change. |
| F2 | **The prior is not self-consistent with the zero point**: refits give σ 3.509/2.713/2.425 kpc and counts 18,685/21,896/22,580 (zp 0/0.02/0.04); a refitted power law 18,130/20,727/21,432; with refits, sph and pow read "consistent only at some zero points". | Accepted (post hoc, section 5): T-090. |
| F3 | **The Poisson-binomial SD (about 50) is no error bar**: the systematics are 20-80 times larger. | Noted (it was kept out of the label). |
| F4 | **A wording error in 4.16 "Not modelled"**: a narrower prior raises the inside count, so the −1 counts are likely low, not high (σ 2.59 gives 51,709 against 51,114 for −1.5 to −1 at zp 0.02, about 1%). | Accepted: dated note in 4.16. |
| F5 | **Systematics**: the zero point dominates (about 1-3k per 0.02 mas; self-consistent 18.1k-22.6k); the σ 2.71 prior is miscalibrated (PIT top decile 9,899 against 3,058), biasing high, the power law nearly calibrated; R0 ±0.1 kpc moves the count by about ∓300; the metallicity scale (±0.1 dex) by ±25-30%; the omitted luminosity function matters only through the prior's misfit. | Accepted (section 5). |
| F6 | **Expectations and a forking path**: "undetermined (density)" held; "above the raw S7 counts" failed marginally for σ 3.6; the cylindrical form was chosen as S7R, whose naive count had matched; in 3D the reading is also undetermined (from below). | Accepted (section 5). |
| F7 | **Comparability**: a naive 1/ϖ count and a model-expected true count differ; the subset reading needs zp ≈ 0 (the file's), against R22's stated 0.02 and Lindegren et al.; nothing here is evidence against R22. | Accepted (section 5). |
| F8 | **Literature** (unverified): Rix et al. arXiv:2209.02722; Lindegren et al. 2012.01742; Zinn 2012.01916; Huang et al. 2101.09691; Bailer-Jones 1507.02105, Bailer-Jones et al. 2012.05220; Anderson et al. 1706.05055; Andrae et al. 2302.02611; El-Badry, Rix & Heintz 2101.05282; Kurbatov et al. 2410.22250. | Noted. |
| F9 | **Most important additional test**: refit each density at each zero point (or the zero point jointly with the power law), report a PIT of ϖ<sub>obs</sub> for every prior, recount, in 3D too; about 2 minutes, cache only, as a dated post-hoc variant. | Accepted: T-090. |

### Referee, R22-FWD-SC (independent subagent, 2026-12-03)

| # | Point | Status |
|---|---|---|
| G1 | **No bug changes a number or a label**; the zp-0 power-law fit reproduces (lnL 40,340.008, count 18,160); the PIT and refits are correct. | No change. |
| G2 | **The "at bound" flag catches interior optima**: with q free down to 0.03, q stays 0.2106 at zp 0; relaxing r<sub>c</sub> moves the counts by at most 2 stars. The qualifier is correct as registered but immaterial. | Accepted (section 5). |
| G3 | **The zp-0 in-window count depends on q ≈ 0.21**: fixed q 0.4/0.6/1.0 gives 18,953/19,213/19,188 at zp 0 (ΔlnL −1,140 at 0.4) and 21,650-22,000 at 0.02; q ≈ 0.2 likely absorbs unmodelled latitude-dependent selection or extinction. | Accepted (section 5). |
| G4 | **The zero-point likelihood** (power law, relaxed): lnL 39,732/40,340/40,159/39,503 at zp −0.02/0/0.02/0.04, peak near +0.005 mas, count there about 18,800; σ<sub>ϖ</sub> x 1.2 at 0.02 raises lnL by 88 and the count by about 245; not credible as a zero-point measurement (misspecification). | Accepted (section 5). |
| G5 | **The PIT does not distinguish the zero points**: D differences 0.003-0.007 against a KS critical value of about 0.008 at n ≈ 30,000; the deciles are heavy in the middle (predictive too wide). | Accepted (section 5). |
| G6 | **Forking path in the geometry**: in 3D the window is reached at zp 0.04 by all three densities and missed at zp 0. | Accepted (section 5). |
| G7 | **Expectations**: both readings as expected; not anticipated the flattened Gaussian uncalibrated and the qualifier on both. | Accepted (section 5). |
| G8 | **Literature** (unverified): Rix et al. arXiv:2209.02722; Lindegren et al. 2012.01742; Zinn 2012.01916; Huang et al. 2101.09691; El-Badry, Rix & Heintz 2101.05282; Maíz Apellániz 2110.01475; Andrae et al. 2302.02611; Gneiting, Balabdaoui & Raftery 2007, JRSS-B 69, 243. | Noted. |
| G9 | **Stop here**: a joint fit of the power law with zp and an error scale under a Lindegren-like prior would likely give about 18,000-22,000, not discriminating; the levers move the count by about 0.25-5k against the metallicity scale's 25-30%. | Accepted: no follow-up registered; the count checks stop. |

### Referee, T2-POW (independent subagent, 2026-12-04)

| # | Point | Status |
|---|---|---|
| P1 | **Latitude footprint mismatch (decisive)**: with q = 0.2285 about 91% of in-field P1/P2 draws are at \|b\| < 5° (79% at < 3°; G2 25%), the data have 1.9% (594 of 30,589); pooled D(\|b\|) 0.68 against 0.09 for G2; the data's effective footprint is \|b\| ≳ 3–5°, which the mocks (full footprint, `bmin = 0`) and the fixed extinction law do not reproduce; "σ̂ below the data" is likely at least partly an artefact (untested until T-095). | Accepted (section 5); the data fraction verified (`t2.json` n_b_ge_5 = 29,995); follow-up T-095. |
| P2 | **Fitted parameters used as truth**: the estimator's recovery bias (0.82 σ for a Gaussian in T2-CAL) is inherited twice; P1's ratio 0.77 is of that size; no power-law closure (refit of the mocks with T2b's power-law fit); q at its fit bound. | Accepted (section 5); T-095. |
| P3 | **High-latitude bins also disagree**: at 20–30° P1's median ϖ 0.196 against 0.125 and G 13.16 against 14.01 (D(ϖ) 0.36); the mocks' magnitude selection is not in the version (ii) likelihood. | Accepted (section 5); verified from `bin_medians`. |
| P4 | **\|b\| and BP − RP distances**: \|b\| is not constrained by the direction-conditional likelihood, so its mismatch disqualifies the mocks rather than the power law; BP − RP is dominated by the reddened plane (the restricted LF lowers the colour SSD 0.247 → 0.057). | Accepted (section 5). |
| P5 | **LF effect confounded**: T2-CAL's spherical PPC was at σ = 3.31, so the −0.098 change in D(BP − RP) mixes σ and LF (the record says so); σ̂ shift +0.0057 ± 0.0020 kpc, SE formula correct; the LF matters about six times more for the power law. | Noted (section 5). |
| P6 | **Per-arm interval ignores the data's own uncertainty** ([2.687, 2.738]); immaterial at a 0.6 kpc gap. | Noted. |
| P7 | **σ<sub>q</sub> rule**: checked by hand (maximum 3.056 kpc at σ = 5.77); the "no solution" is forced by the linear-ρ extrapolation, as 4.18 states. | Noted. |
| P8 | **Sampler, m bound, data refits**: no bug; m ≤ 170 kpc sufficient; refits consistent (baseline and R22-FWD-SC reproduced). | No change. |
| P9 | **Readings applied as written**; the wording "like T2b's" overreaches without the footprint and closure qualifiers. | Accepted: the qualifiers are stated with the reading (section 5) and in the summary rows; the registered label is unchanged. |
| P10 | **Literature** (unverified): Rix et al. 2209.02722; Andrae, Rix & Chandra 2302.02611; Zhang, Green & Rix 2303.02189; Martin et al. 2308.01344; Arentsen et al. 1910.06337; Ardern-Arentsen et al. 2312.07664; Horta et al. 2007.10374; Belokurov & Kravtsov 2203.04980; Iorio et al. 1707.03833 (no support for q ≈ 0.23 in metal-poor inner populations). | Noted. |
| P11 | **Most important test**: fit σ̂(ii) for data and P1/P2 mocks on \|b\| ≥ 5° (or resample the mocks to the data's (l, b)); refit T2b's power law on the mocks and check recovery of (1.391, 4.559, 0.2285); iterate the inputs until the recovered parameters match, then compare σ̂(ii). | Accepted: T-095. |

### Referee, T2-PC (independent subagent, 2026-12-04)

| # | Point | Status |
|---|---|---|
| PC1 | **Mocks still not realistic**: D(\|b\|) 0.22 (the mocks crowd toward the 5° edge: in the 5–10° bin median \|b\| 7.18° against the data's 8.12°); D(BP − RP) 0.19 (at 20–30° the mocks are redder, 1.41 against 1.28); the extinction model A<sub>G</sub> = 3.6 e^(−\|b\|/2.5°) is weak; the closure mapping is tuned in a mock world whose selection differs, so θ<sub>in</sub> and the final σ̂ could move. | Accepted as a limitation: it is what the PPC label says; no change. |
| PC2 | **Slow convergence in r<sub>c</sub>**: the unit-gain fixed-point update moved the input r<sub>c</sub> 2.73 → 2.52 → 2.31 kpc while the median r̂<sub>c</sub> stayed at 1.598/1.607/1.569 (r<sub>c</sub> is barely identifiable near the solution; the α gain is about 0.5–0.6); a fifth stage or a damped or Newton update would probably have closed, so "not reached" says little. The pinned-doubling rule never fired. | Accepted as a limitation of the design; no rerun (it would be post hoc). |
| PC3 | **Implied result not in the readings**: the version (ii) power-law fit is strongly biased by the selection the likelihood omits: in this mock world the data's α̂ 4.56 corresponds to an input α of about 2.7, q is biased by about −0.06, and at θ<sub>D</sub> the refit pins r<sub>c</sub> and q at their bounds. T2b's α is not a slope measurement without a selection correction; its size is uncertain given PC1. | Accepted; reported as post hoc (section 5, descriptive, no label). |
| PC4 | **σ̂ would very likely be "below" even with closure**: a regression over stages 1–3 (60 mocks, stage intercepts; slopes r<sub>c</sub> +0.088, α −0.413, q −1.568; residual SD 0.0047) predicts σ̂ 2.622–2.630 kpc at θ̂ = θ<sub>D</sub>, about 0.065 kpc below 2.695; the r<sub>c</sub> miss contributes about 0.016. But the 2.5–97.5% band is Monte Carlo scatter only, and T2-POW's data refits move σ̂ by −0.05 kpc (σ<sub>ϖ</sub> × 1.1) and +0.80/−0.29 kpc (zp ±0.02 mas), so a 2.4% gap is inside known systematics: precise, not accurate. | Accepted (we verified the regression); post hoc (section 5), softened there: the zero-point shift exceeds the gap, the σ<sub>ϖ</sub> × 1.1 shift does not, so "comparable to or inside". |
| PC5 | **Rules applied as written**: baseline, budget, failures, pinned flags, effective tolerance, closure, best stage, final set, σ̂ reading, PPC class and overall reading 4; the disclosed seed-99 timing mock matched stage 0. | Confirmed. |
| PC6 | **Minor code**: the footprint control hard-codes T2PC_P2_MEDIAN = 2.057 (`run.py` line 1962) instead of reading `t2pow.json` (correct now); the m ≤ 170 kpc truncation would cut the model at q<sub>in</sub> near 0.1 (the generator allows it; not hit: minimum q<sub>in</sub> 0.2285); percentiles at n = 20 are near the extremes (reported only). | Accepted as limitations; no code change. |
| PC7 | **Tolerances not on a common noise scale** (about 1σ for r<sub>c</sub>, 5σ for α and 7σ for q of the mock-to-mock SD); θ<sub>D</sub> has no bootstrap uncertainty. | Accepted as a limitation. |
| PC8 | **Literature**: Rix et al. 2022 arXiv:2209.02722; Lindegren et al. 2021 arXiv:2012.01742; Rix & Bovy 2013 arXiv:1301.3168; Gourieroux, Monfort & Renault 1993 (indirect inference, J. Appl. Econometrics); unverified: Gonzalez et al. 2012 arXiv:1204.4004, Cantat-Gaudin et al. 2023 arXiv:2208.09335. | Noted. |
| PC9 | **Most important test**: direction-conditional mocks (each data star's own (l, b), distance from the model times the full selection along that line of sight, refit). The referee recommends stopping the closure line (reading 1 is blocked by the PPC; the σ̂ gap is far below the systematics), and at most running that test once. | Decided on the user's behalf under the user's 2026-11-29 delegation, following the user's decision habits: no follow-up registered; T2's closure line stops here (the referee recommends stopping; the direction-conditional mocks are left as an open question in section 7). |

## 7. Open questions

- **T-090: self-consistent priors for R22-FWD.** R22-FWD (T-072, 2026-12-03) read "undetermined (density)", but its
  densities were fitted at zp = 0.02 and reused at 0 and 0.04 (referee F2): refit each density at each zero point (or the
  zero point jointly with the power law), report a probability integral transform of the observed parallaxes for every
  prior, and recount (cylindrical and 3D). *Done 2026-12-03 (section 5 R22-FWD-SC): the window is reached only at zp 0
  (cylindrical; with the only calibrated prior, an extremely flattened power law), or at zp 0.04 in 3D; the subset reading is neither supported nor
  refuted; the post-hoc count checks stop here.*

- **T-076: the model family behind T2.** T2-CAL (T-069; section 4.15, results in section 5, referee in
  section 6, all 2026-12-01) labelled σ "different from 2.7 kpc", f₅ "not most within 5 kpc" and q
  "undetermined (σ<sub>q</sub> mismatch)". All three are conditional, because both PPCs fail (BP − RP D ≈ 0.25). The
  referee's most likely explanation (post hoc) is that a single Gaussian is the wrong model family. T-076:
  - known-answer mocks from the data's best power-law T2b model, asking whether the spherical σ̂ lands near
    2.713 kpc and whether the PPC distances fall below 0.10;
  - refits with σ<sub>ϖ</sub> inflated and the zero point shifted;
  - fixes to `compute_hours` and to the σ<sub>q</sub> rule.

  *Done 2026-12-04 (section 5 T2-POW): "a power law like T2b's does not reproduce the data's σ̂" (P1/P2 2.09/2.06 kpc),
  but the mocks' latitude footprint is not the data's and the inputs were not closure-tested (referee), so the model
  family stays open; σ<sub>q</sub> rule "no solution"; `compute_hours` fixed.*
- **T-095: a footprint-matched power-law closure for T2.** Fit σ̂(ii) for the data and power-law mocks on |b| ≥ 5°
  (or resample the mocks to the data's (l, b)); refit T2b's power law on the mocks and iterate the inputs until the
  recovered (r<sub>c</sub>, α, q) match the data's; then compare σ̂(ii) (T2-POW referee P1, P2, P11).

  *Done 2026-12-04 (section 5 T2-PC): "undetermined (closure not reached)" (the best stage, 3, misses only on r<sub>c</sub>); the
  final set's σ̂(ii) 2.625 kpc [2.606, 2.651] lies 0.07 kpc (2.6%) below the data's 2.6950, comparable to or inside the
  known zero-point systematics (referee, post hoc), and the PPC fails (D(|b|) 0.22, D(BP − RP) 0.19); post hoc, in these mocks the version (ii) power-law
  fit is strongly biased by selection (α̂ 4.56 from an input α of about 2.7). No follow-up; the closure line stops (section
  6, PC9).*
- **Direction-conditional mocks for T2 (not scheduled).** Mocks placed on each data star's own (l, b), with distances
  drawn from the model times the full selection along that line of sight, then refitted (T2-PC referee PC9): the one
  test left that addresses the mocks' realism. The referee would run it at most once; not registered.
- **T-070: the J<sub>φ</sub>/J<sub>tot</sub> curve and the count definition.** Tested by R22-CHK (section 4.14; results in
  section 5, referee in section 6, both 2026-11-29). The curve label is "matched by V8" (the median over all
  apocentres), which is not a physical explanation (referee R2). The subset label is "not supported", but
  distance systematics decide it (referee R1). Both questions remain open in substance.
- **T-072: a forward-modelled R<sub>GC</sub> < 4 kpc count.** Use the file's own convention (d = 1/ϖ_raw, R0 = 8.122 kpc,
  z<sub>sun</sub> = 20.8 pc), with T2's fitted density convolved with each star's σ<sub>ϖ</sub>, reported next to a parallax
  zero-point band of 0–0.04 mas (referee R1).
- **Purity against independent spectroscopy** stays untested (section 4.11; Lean `stat_pure`).

## 8. Exploring via chat

How a coding agent answers "what if" questions about this study without touching `results/`
(rules: AGENTS.md section 2).

| Knob (`PARAMS`) | Meaning | Safe range | Cache only, or new data (size)? |
|---|---|---|---|
| `parts` | which tests to run (`t1` always; `t2`, `t3`, `t4`, `t5`, `t6`), or `["chk"]` alone for R22-CHK (section 4.14; writes only `r22_chk.json`, records `provenance_chk.json`, `run_info_chk.json`) | any subset of the six; `["t1", "t3", "t5", "t6"]` runs in minutes; `["chk"]` about 5–10 min; `["t2cal"]` alone for T2-CAL (section 4.15; writes only `t2cal.json`, records `provenance_t2cal.json`, `run_info_t2cal.json`; about 15–19 h, paused at `stop_after_hours` and continued on the next start; while paused `t2cal.json` has status "paused"). A formal run accepts only the six parts, `["chk"]` or `["t2cal"]` | cache only |
| `chk_extra_bin`, `chk_tol`, `chk_rapo_pixels`, `chk_pixel_min`, `chk_rgc_kpc`, `chk_boot`, `chk_frame_tol_deg`, `chk_frame_r0_grid` | R22-CHK (section 4.14): the extra bin for R22's −1.5 point, the match tolerance, V2's R<sub>apo</sub> pixels and minimum stars, the R<sub>GC</sub> cut, bootstrap resamples, the frame-test tolerance and R0 grid | registered [−1.6, −1.4], 0.05, [3.0, 7.0, 0.5], 20, 4.0, 200, 1.0, [7.5, 9.0, 0.05]; a formal chk run needs these values (`chk_boot` any integer ≥ 200), an exploration may change them (e.g. `chk_rgc_kpc=3.0`, `chk_boot=20`) | cache only |
| `t2cal_sigma_grid`, `t2cal_n_sigma`, `t2cal_q_grid`, `t2cal_n_q`, `t2cal_n_close`, `t2cal_n_comp`, `t2cal_comp_q`, `t2cal_n_ppc`, `t2cal_ks_good`, `t2cal_ks_bad`, `t2cal_rep_tol_kpc`, `t2cal_close_tol`, `t2cal_sigq_tol`, `t2cal_reduce_h`, `t2cal_n_reduced`, `t2cal_ext` | T2-CAL (section 4.15): the σ and q grids and their mock counts, the closure and completeness sets, the PPC mocks and D thresholds, the replication, closure and σ<sub>q</sub> tolerances, the reduction rule, and the extinction point taken from `t2.json` | registered [2.7, 3.0, 3.3, 3.6], 100, [0.4, 0.5, 0.7, 1.0], 100, 100, 100, [1.0, 0.7], 5, 0.05, 0.10, 0.005, [0.005, 0.005], 0.03, 15, 50, [3.6, 2.5]; a formal t2cal run needs these values and every `FORMAL_FIXED` value except `parts`; an exploration may lower the counts (e.g. `t2cal_n_sigma=10`). The yardstick pools all `t2cal_n_sigma` mocks of the 3.0 and 3.3 sets, regenerated from their streams without fits; checkpoints are under `s012_checkpoints/t2cal/` (explorations under `explore/`) and deleted after a complete run. The paused status lives in `t2cal.json` (status "paused"); the run_info and provenance records are the ordinary `_t2cal` ones. The checkpoint key includes the code, so a code edit starts a new key folder: delete stale folders under `s012_checkpoints/t2cal/` by hand. Stream names format the grid values with `:g` (`t2cal_sigma_3_<i>` for 3.0, `t2cal_q_0.4_<i>`), and the completeness sets with one decimal (`t2cal_qc1.0_<i>`) | cache only |
| `t2_mh_range` | [M/H] range of the T2 sample (lo ≤ [M/H] < hi) | e.g. `[-2.5, -2.0]`, `[-2.0, -1.5]`, `[-1.5, -1.0]` (σ per bin, section 4.9) | cache only |
| `t2a_boot`, `t2a_mocks`, `t2b_boot`, `t2b_mocks` | bootstrap resamples and mocks of T2 | an exploration may lower them (a formal run may not) | cache only |
| `t2b_bmin_deg` | latitude cut of T2b | 3–10 | cache only |
| `R0_kpc`, `plx_zp_mas` | Galactocentric distance of the Sun; parallax zero point | 8.0–8.4; 0.0–0.04 | cache only |
| `t3_rapo_kpc`, `t3_bin_centers`, `t3_delta` | T3 apocentre range, bins, equivalence margin | apocentre ranges within 1–15 kpc | cache only |
| `t4_noise_dex`, `t4_shift_dex` | T4 noise and shift | 0.05–0.3 | cache only |
| `t6_m_giant`, `t6_f` | T6 mass per giant and factor | any positive | cache only |
| `stop_after_hours` | pause (checkpointed) after this many hours; 0 = no limit | 0–24 | cache only |
| `gaia_addition` | fetch the missing T2 columns from Gaia DR3 for [M/H] < −0.5 (section 4.13) | true (user consent 2026-11-23); false with `t2_missing_ok` = true is the decline route. Since only [M/H] < −0.5 has parallaxes, `t2_mh_range`, `control_mh` and `ref_bins` above −0.5 leave no stars | cache after the first run (about 23 MB, 235 queries) |
| `first_download` | allow the one consented download of the two Zenodo files | `false` except in the single formal first run | new data: 213.8 MB, only with the user's recorded consent |

- **The first download.** The two files are downloaded once, under the user's exception of 2026-11-21 (T-021,
  `log.md`). The formal first run is started with `PARAMS["first_download"] = True` (`allow_download=True` in
  `ctx.http`); right after that run the value is set back to `False` and the change committed, so every later run
  and exploration reads the files from the cache only (`budget_consent` without `allow_download`). If the cache
  has evicted a file, a new download needs the user's agreement again (AGENTS.md 1.6); `--refresh` raises
  instead of re-downloading.
- Rerun with an override: `python -m astrolab explore 012-m12-poor-old-heart --tag <topic> --set KEY=VALUE`
  (outputs in `explore/<date>-<topic>/`, not committed). Loading and the L1–L7 checks take a few minutes on the
  1.5 million rows; `parts=["t1","t3","t5","t6"]` then runs in minutes, while T2 needs hours (an evaluation of the
  likelihood takes about 0.08–0.14 s at 20,000 stars and 300 nodes). Explorations keep their checkpoints in the
  cache under `s012_checkpoints/explore/<date>-<topic>/` (delete them when done), apart from the formal run's.
  Resetting `first_download` to `False` does not change the checkpoint key, so a formal run paused after the
  download continues from its checkpoints.
- Analyses `run.py` does not cover: a script `explore/<name>.py` with `def main(ctx)`, run with
  `python -m astrolab explore 012-m12-poor-old-heart --tag <topic> --script explore/<name>.py`.
- Results files and keys: `load.json` (L1–L7: `L1` checksums, `L2` column mapping and presence, `L3_*`
  duplicates, `L4` join fraction, `L5` signs and units, `L6` declared cuts, `L7` [M/H] range); `t1.json`
  (`counts`, `statements` with count and fraction labels, `pairs`, `summary`); `t2.json` (`t2a`: `fits`,
  `intervals`, `mock_bias`, `reproduction_label`, `population_label`, `reference_fits`; `t2b`: `checks`, `data`
  with the step-1 fits and q profile, `step2`, `shape_label`, `f5`, `f5_interval`, `f5_label`,
  `latitude_variants`, `control`; `mocks`: LF, extinction grid; `grid_check`); `t3.json` (`primary`, `all_rapo`
  with intervals and labels, `w0`, `vphi`); `t4.json` (`label`, `broken`, `variants`, `elasticity`); `t5.json`
  (`samples` with g and a₅); `t6.json` (`table`, `r22_choices_mass`); `summary.json` (`labels`,
  `reading_reproduction`, `reading_robustness`, `timing`); `r22_chk.json` (section 4.14: `status`, `not_testable`,
  `frame` with every form's median and `chosen_form`, `curve` with `variants` (per bin value, n, SE), `points` and
  `label`, `counts` with `samples`, `s7_excluded`, `statements` (primary and secondary labels) and `subset`).
- Example questions:
  - "Is the extent different for the most metal-poor stars?" → `--set t2_mh_range=[-2.5,-2.0] --set parts=["t2"]`
    with fewer mocks (section 4.9, no verdict).
  - "Does the rotation trend depend on the apocentre range?" → `--set t3_rapo_kpc=[1.0,5.0] --set parts=["t3"]`.
  - "How does R0 change σ?" → `--set R0_kpc=8.0 --set parts=["t2"]`.
  - "How steep is the tail below −2?" (Chen et al. 2025) → a script `explore/tail_slope.py` fitting an
    exponential to the counts below −2.
  - "Do the GSE-like stars rotate differently?" (section 4.9) → a script splitting the T3 sample by the T5 orbit
    classes.
- Findings that change what we know go into `log.md` (and, for a paper study, the wiki article)
  on a branch.
