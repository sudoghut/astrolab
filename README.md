# astrolab

[English](#english) · [中文](#中文)

---

## English

**Agent-driven astronomy research on a personal laptop.**

An open experiment: can a coding agent plus one laptop (MB-scale data, minute-scale
compute) do and advance real astronomical research using public survey data
(Gaia, SDSS, DESI, LIGO/Virgo/KAGRA, pulsar timing arrays, ...)?

### How it works

- **Coarse map first, detail on demand.** The [Atlas](atlas/) is a coarse, scale-ordered map of
  the universe (cosmology → large-scale structure → local universe → Milky Way → stars, plus
  cross-cutting time-domain/GW). Each landmark result is a graded *claim*
  (`established` / `tension` / `hint` / `contested` / `refuted`).
- **One folder per question.** Each study in [`studies/`](studies/) has a pre-registered
  README (question, hypothesis, decision criteria written *before* the code), a re-runnable
  `run.py`, small JSON results with full provenance, tests asserting its conclusions, and a web
  page designed freely for that question (the Atlas is only the overview map).
- **Laptop-scale by construction.** Heavy lifting happens on public servers via ADQL/TAP
  (filtering, aggregation, derived quantities computed server-side). The core library refuses
  oversized downloads, caches in the system cache directory, and records where every number came from.
- **Roadmap = landmark results.** The environment grows by reproducing important, verifiable
  2022–2026 results ([ROADMAP.md](ROADMAP.md)); each reproduction adds library capability and
  leaves open questions for new research.
- **Agents first.** [AGENTS.md](AGENTS.md) is the operating manual for coding agents (data-download
  limits come first). Reusable research workflows live in [`.claude/skills/`](.claude/skills/),
  e.g. independent referee review. No notebooks.

### Status

The Atlas and every study's web page are online at [sudoghut.github.io/astrolab](https://sudoghut.github.io/astrolab/)
(published from `main` by a workflow that runs after every merge; locally: `python -m astrolab serve`).
Each study's page is at `https://sudoghut.github.io/astrolab/studies/<id>/web/`.

| Study | Result |
|---|---|
| [000 · smoke test](studies/000-smoke-test_gaia-dr3-10pc-census/) | Gaia DR3 10 pc census; pipeline check |
| [001 · M4 Gaia dormant black holes](studies/001-m04-gaia-dormant-black-holes/) | Gaia BH1/BH2 masses reproduced from DR3 astrometry alone; server-side screen of all 169,227 DR3 astrometric orbits (~0.5 MB downloaded); referee-reviewed; vetoes validated on 23 positive controls. DR4 release-day run (2026-12-03): 109/109 ids resolved; R1-R3 not evaluable (DR4 covariance not propagated; BH3 central 34.5 Msun); the pre-registered screen has 134,063 rows, above its bound (S1-DR4 fails); of the 51 DR3 survivors 9 persist and 41 fall below 3 Msun, mostly because DR4 FLAME revises the giants' M1 (post hoc, T-078: 29 only through M1, 2 only through the orbit, 7 through either); post-hoc R1-R3 with the DR4 covariance (T-077): BH2 2.9 sigma high with the raw parallax; with DR4's parallax bias correction (T-081) all three within 2 sigma (9.70, 8.55, 31.88 Msun), and 4 of the 9 persists stay above 3 Msun, set by M1; post hoc T-079: no persist is confirmed; of the other 8, five fall below 3 Msun and three have M2 < M1 (the a1 check shows luminous light in some), and 5296919570584886016 stays consistent with a dark companion at 1 sigma, an inner binary not excluded at T-079 (see T-082); post hoc T-082: 5296919570584886016 dark-consistent by the rule (about 3 Msun; only one equal main-sequence pair excluded; no black-hole claim); post hoc T-083: the rule has power for a dark companion but does not separate it from an inner triple (49% of triple mocks pass); the K column order is right, the K correlations unexplained (survey-wide null in T-084); post hoc T-084: across the 33 survivors the rule cannot exclude a coeval equal-split luminous companion (P(N >= 1) 0.39; about 2.7 expected if all were dark; the 1 observed discriminates neither way; error model to be measured in T-085); post hoc T-085: the measured error model reads "not adequate" on a small parallax term (a selection effect of the reference sample per the referee, to be tested in T-086); the reference rho is above 1, so the survivors' low rho points to companion light or effects specific to them; 5296919570584886016 stays dark-consistent (no black-hole claim); the survey still cannot exclude; post hoc T-086: under the S/N-matched error model 5296919570584886016 is no longer dark-consistent, but the referee finds the change not robust (an extrapolated delta, probably a selection effect); robust, per the referee, is that it sits at the edge of condition (iii) for the 0.7 x FLAME M1; status open (parallax-window test in T-087); post hoc T-087: with the offset measured at its own parallax 5296919570584886016 stays dark-consistent, but only marginally (condition (iii) for the lowest M1 fails at a giant luminosity x 1.14 or 0.0095 mas of extra parallax scatter, referee), not distinguished from an inner triple; Gaia calibration cannot settle it (a spectrum could; UV/SED check in T-088); post hoc T-088: all its flip thresholds are set by the lowest M1 (0.7 x FLAME): a giant 0.056 dex brighter or a 7.5 µas parallax zero-point error flips it, while with the nominal FLAME M1 it survives up to about twice the giant's luminosity (both referee); catalogue record not evaluable (CDS unavailable); T-089 retried it through the CfA mirrors and froze it: GALEX NUV 19.22 at 0.24 arcsec, SIMBAD SB* without a spectral type; whether the NUV can test an inner pair is T-094; post hoc T-094 (empirical field locus): an NUV excess of at least 1.3 mag over the single-giant locus, comparable to the faint-side prediction for the lightest pair tried (2 x 1.46 Msun), not its central one; inner-pair exclusion not evaluable (its one evaluable case excluded centrally, not conservatively); no Gaia neighbour within 6 arcsec; GALEX row flagged; post hoc T-096: the re-derivation's known-answer coverage check failed (2 of 29), so every reading is not evaluable; no activity index for the source; per the referee, the NUV excess rests on one flagged rim detection; the NUV line stops |
| [002 · M1 DESI BAO and evolving dark energy](studies/002-m01-desi-bao-evolving-dark-energy/) | BAO-only and no-CMB combinations reproduced; the compressed-CMB-prior result reproduced conditionally (reading B; post hoc, DESI's public chain configuration supports it, the likelihood source is not public), robust in a narrow sense to the θ* calibration and the r_d formula |
| [003 · M2 Hubble tension: SH0ES ladder and host selection](studies/003-m02-hubble-tension-distance-ladder/) | R22's printed fit reproduced (H0 73.04; the pre-registered 47-parameter target was a different fit, not reproduced); restricting the ladder to the CCHP hosts (post-data host labelling) lowers H0 by about 2 km/s/Mpc, not significant once a host-level random effect is modelled; the excess calibrator scatter is consistent with one outlying host (N5584), also with that choice simulated, but a pre-registered comparison does not distinguish it from host-level scatter spread over all hosts (R2-RE-D: diffuse models with τ = 0.077 and 0.105 mag not excluded, an underpowered null with about 50% power against a single offset host; R2-RE-G, a composite shape test with τ refitted: undetermined, power 0.49; it excludes Gaussian diffuse scatter, p 0.016, not independently of R2-RE-D; under heavy-tailed, Student-t diffuse scatter, R2-RE-GT, the same test is undetermined, p 0.052, power 0.32; profiled over the tail weight, R2-RE-GTP: model-limited; post hoc, calibrated p ≤ 0.031 for ν ≥ 6, boundary at ν = 4, not excluded at ν = 3; an outside constraint on ν from the Hubble-flow SNe, R2-RE-NU: not evaluable, no excess scatter beyond C; post hoc, a Hubble-flow scatter of the calibrators' size is disfavoured at about 3.5σ; the like-for-like joint test of the calibrator and Hubble-flow SN scatter, R2-RE-SN: not determinable by this method, power 0.22; post hoc (referee), its D comes from N5584 alone and is sensitive to C's relative normalisation, T-073); Cepheids and TRGB agree on the same hosts; referee-reviewed; R2-RE-SN-SC (T-073): D depends on how C is scaled, and the likelihood over the grid does not settle which scaling holds; D ≈ 0 without N5584; the registered comparison does not separate one offset host from diffuse scatter (post hoc, with injections tuned to the data, the joint pattern favours one offset host); R2-RE-SN-J (T-080): with the host choice built in, r = 3.62, mildly favours one offset host, but not robust to its Monte Carlo error (bootstrap 90% interval 1.9–7.3), and for a single-SN host it cannot tell an offset host from a heavy-tailed SN draw; this line of tests stops |
| [004 · M7 wide binaries: Newton or MOND](studies/004-m07-wide-binaries-gravity-test/) | C26's sample rebuilt server-side (639 pairs against C26's 1,421; not the same sample); with bootstrap errors the test cannot tell Newton from MOND and has no power (referee, post hoc); with C26's stated error formula it leans to MOND; the extended sample failed its pre-registered power gate and was not run; a shifted-field exploration (post hoc) shows the relaxed degrouping loss is mostly chance neighbours |
| [005 · M9 NANOGrav 15-yr background](studies/005-m09-nanograv-gwb-power-law/) | power-law amplitude within NANOGrav's interval and spectral-index tension of the same order (descriptive) under the DMX noise model; clearly different under the DMGP noise model (post hoc) |
| [006 · M8 galaxies at z ≈ 14](studies/006-m08-z14-galaxies-number-density/) | number density reproduced; the constant-efficiency prediction lies above N26's baseline robustly, while whether the UV scatter it needs (about 1–2 mag) matches N26's depends on the calibration of the z ≈ 8 luminosity function (undetermined, prior-dominated) |
| [007 · M10 GWTC-4.0 binary black hole masses](studies/007-m10-gwtc4-bbh-mass-35msun/) | O4a event sample reproduced (84 of 84); the full sample is not reproduced as registered (O1–O3 59 of 69 by the rule; 69 with a post-hoc FAR fallback); the 35 M☉ local peak depends on the selection-function model (exploration) |
| [008 · M3 S8: DES Y6 against the CMB](studies/008-m03-s8-des-y6-cmb-parameter-difference/) | parameter difference reproduced (S8 2.67σ, S8–Ωm 2.18σ); the full 6-D difference from a normalizing flow (1.70σ) is descriptive only (training scatter above the registered limit, no verdict); it comes mostly from the Σmν direction (0.52σ without it) and from Σmν's correlations with the other DES parameters (known-answer tests of that shuffle fraction φ: no flow bias detected on a synthetic family, R6-SHUF-KA; flows underestimate φ by 0.052 on a surrogate of the data, R6-SHUF-KA2; the label holds after either correction, but the two biases differ by 4.3 standard errors, so the bias on the data is not determined; post hoc. An edge-preserving surrogate moves the kNN n_σ toward the data only marginally, in D6 alone (R6-SHUF-KA3-KNN "mixed"); post hoc, the Σmν edge closes about a quarter of the gap; R6-SHUF-KA3-KNN2 (T-068): at the data's own discreteness the edge closes 16–25%, so by the registered rule the flow test is not run and the bias on the data stays undetermined; the line stops) |
| [009 · M6 Milky Way outer rotation curve](studies/009-m06-mw-outer-rotation-curve-decline/) | J23's power law and mass reproduced under their assumptions; part of the 3σ comes from the prior and the errors are not independent; with correlated errors a flat curve is rejected at ≥ 2σ (high-f covariances only; about 3–5σ over the squared-exponential kernels, post-hoc reading), a Keplerian decline cannot be told apart from a shallower one, and NFW is disfavoured |
| [010 · M5 thick disc from subgiant ages](studies/010-m05-thick-disc-subgiant-ages/) | the 13 Gyr mean reproduced (12.93 Gyr); with a consistent selection term the old-disc span is reproduced (6.09 Gyr) but its scatter is not (2.55 against 0.82 Gyr), both sensitive to the choice of selection term (the original verdicts, "cannot determine", stay recorded); the intrinsic scatter is confirmed below 0.82 Gyr but not robust; the 8 Gyr split: the recorded R1-SEL label stays "undetermined"; the pre-registered rerun with improved mock fits (R1-SEL-FIT, T-049) gives "not reproduced (robust; selection-term robust)": four of five metallicity bins resolvable, none almost disjoint, under the catalogue's quoted age errors and an idealised split model; R1-ERR (T-054): robust up to 1.5 times the quoted age errors, one bin explainable from 2.0 times; R1-ERRCAL (T-059), with the error scale in the fit: still not reproduced at 2.0 times in every variant, and at 2.81 times not reproduced in the primary variant but reproduced in two others, by margins of 0.01–0.02 in valley depth; R1-ERRMM (T-064): smooth unimodal nulls drawn with smaller errors and fitted at 2.81 times never dip as deep as the data, so these verdicts stand against that null, but a bootstrap finds one of the two "reproduced" unstable (its spread is a lower bound, so the other's stability is not firm), and the fits at 2.81 have components at the narrowest width allowed (referee, post hoc; whether the verdicts depend on it is T-067); R1-FLOOR (T-067 step 1): with that narrowest width doubled or tripled, the two "reproduced" variants are no longer reproduced (decided by the data alone; "not reproduced" or "undetermined" is open), the primary stays not reproduced; but every fit is at the four-component cap and five-component fits at the 0.1 Gyr floor keep the dip without a floor component in the deciding bin [−0.5, −0.3) (referee, post hoc), so a fit-bound collapse and a narrow real population are not yet separated; R1-FLOOR2 (T-067 step 2): a sharp-edged null could not be matched to the data, so its "reproduces" labels say little; in the deciding bin the floor question stays open (with five components the best fit needs no narrow ridge; the four-component cost was not tested); in the next bin the data prefer the narrowest allowed old ridge to a 0.3 Gyr one (p = 1/51), but error-scale misspecification explains this equally well (referee, post hoc; T-075); R1-FLOOR3 (T-075): that preference is spread over the ridge core and not robust to the error scale, and the deciding bin's K = 4 verdict uses a capped model that K = 5 beats by about 160 in BIC (referee, post hoc); width-floor line closed; R1-KFREE (T-092): with up to six components (five chosen) the deciding bin's dip is almost disjoint at 2.81 times the quoted errors in every variant and not at 2.0 times, but the smooth nulls do not calibrate the threshold, so this is the dip crossing it near 2.3–2.4 times (referee, post hoc); R1-VFNULL (T-093): valley-free nulls of the data's complexity are rejected (a dip is required), but with the threshold calibrated on a cap null the dip is not almost disjoint at 2.4 or 2.81 times in either variant; power near the boundary untested (referee, post hoc); R1-VFSCAN (T-097): the injection–recovery scan excludes D ≤ 0.20 at 2.4 and 2.81 times, but the mock generator fails closure (mocks from latents at or next to the data's own D never reach the data's d), so the dip's depth is undetermined; the line stops (referee, post hoc) |
| [011 · M11 Radcliffe Wave oscillation](studies/011-m11-radcliffe-wave-oscillation/) | mixed: K24's B = 0.84 reproduced and the standing wave excluded in the main fit, but not robustly (the preference vanishes without the Orion region or without kernel weights, and drops below the exclusion threshold without one of four source catalogues); the phase spread and the model-free b̂ are undetermined; the cluster fit is partly reproduced (3 of 6 shape parameters), the clouds-only and column-(6) fits are not (no baseline, σ or weight convention among 16 reproduces the clouds-only fit; post hoc, T-056), so the tests refer to our implementation; the CO velocities do not favour the travelling wave; the free-ω₀ potential test is withdrawn (likelihood ill-posed in ω₀); with the divisor fixed, ω₀ is prior-driven (data prefer 59 km/s/kpc, about as tight as K24's prior; post hoc, T-056); with K24's per-sightline cloud positions the clouds-only fit is partly reproduced (3–4 of 6), and the origin of s cannot explain the rest (post hoc, T-061); a weight control finds that weight and sample both contribute (path-dependent for δ), but the counted parameters are strongly influenced by K24's priors (δ and γ mostly prior-held), so the partial reproduction depends on the prior width and the total weight (referee, post hoc; T-065); R-PFREE (T-074): without K24's δ/γ/φ priors the likelihood puts δ at about 563 pc (formal sample) and 1,261 pc (sample S) against K24's 798 pc, so K24's value is a prior-likelihood compromise in our pipeline and more weight overshoots it; conditional on s₀'s prior (degenerate with δ); the post-hoc line stops |
| [012 · M12 poor old heart](studies/012-m12-poor-old-heart/) | concluded: not reproduced (abstract count: 30,589 stars below −1.5 against ∼18,000; net rotation 0.125 below −2 against the abstract's none) and challenged (rotation domination near −1 flips under a +0.1 dex shift; apocentres below 5 kpc 41%); R22's 2.7 kpc reproduced (2.704 kpc) but the estimator recovers 2.2 kpc from 2.7 kpc mocks, so the population extent and the 5 kpc fraction are undetermined; referee (post hoc): our net rotation agrees with R22's own Section III.3, R22's ∼18,000 may refer to an R_GC < 4 kpc subset (only partly supported: the Fig. 4 caption gives ∼20,000 for the entire sample, which our file also does not match), and a₅ is probably selection-driven; R22-CHK (T-070, 2026-11-29): the J_φ/J_tot curve is matched only by the median over all apocentres (not a physical explanation; referee, post hoc), and the R_GC < 4 kpc count is decided by distance systematics (cylindrical S7R count 18,077 under the file's own convention; about 13.8k–21k over parallax zero points; referee, post hoc), so both questions stay open; T2-CAL (T-069, 2026-12-01): labels σ different from 2.7 kpc, f₅ not most within 5 kpc and q undetermined (σ_q mismatch), all conditional; both posterior-predictive checks fail (BP − RP D ≈ 0.25), so the Gaussian calibration does not establish σ or f₅; the referee's most likely explanation (post hoc) is that a single Gaussian is the wrong model family (the power-law fit preferred by T2b gives f₅ 0.885), T-076; R22-FWD (T-072, 2026-12-03): forward-modelled counts within 4 kpc read "undetermined (density)" (18.5k-22.1k); with priors refitted per zero point about 18,000 only at zero point 0 (referee), so the subset reading of "~18,000" is neither supported nor refuted; R22-FWD-SC (T-090): with self-consistent priors only a strongly flattened power law passes the D <= 0.05 calibration convention, and it reaches ~18,000 only at zero point 0 (cylindrical) or 0.04 (3D); the count checks stop here; T2-POW (T-076): power-law mocks give σ̂ 2.06–2.09 kpc, below the data's 2.71, but their latitude footprint is not the data's and no closure was run (referee, post hoc), so the model family stays open (T-095); T2-PC (T-095, 2026-12-04, post hoc): on the data's |b| ≥ 5° footprint the closure was not reached ("undetermined (closure not reached)"); the footprint alone raised the mocks' σ̂ to 2.29 kpc, and near closure they give 2.625 kpc, 0.07 kpc (2.6%) below the data's 2.695; referee (post hoc): the gap is comparable to or inside known systematics, and in these mocks (which fail the PPC) the power-law fit's slope is strongly biased by selection (4.56 from an input of about 2.7); the closure line stops here |
| [013 · Zero-assumption Z00: framework](studies/013-z00-zero-assumption-framework/) | active (framework v2): the zero-assumption series builds astronomy from direct observations, lab-tested laws and mathematics; admission classes, certainty criterion (k = 5, interval arithmetic), syllabus of 22 units in 6 parts with 14 knowledge blocks, Lean-checked certainty ledger; since v2 every unit has three layers (derivation as a textbook chapter, dialogue with research of the last five years, exploration past the frontier); first run: X1 certain (oldest solids ≥ 4500 Myr, or uranium decay rates not constant, or the U–Pb system not closed; conservative lower end 4528.7 Myr), X2 (the Sun ≥ 4500 Myr) beyond the inference frontier |
| [014 · Zero-assumption Z11: sky geometry and time](studies/014-z11-sky-geometry-and-time/) | concluded, rebuilt from our own data (T-112): the stellar day from all-sky camera frames; the sidereal year (364.78–365.89 d) and ρ from LASCO C3 frames; Bradley's aberration loop, κ 14.95–25.17″, from his own 1727–1747 readings; so the longitude-averaged Earth–Sun distance in the 1730s is certain at 107.4–185.1 million km, as a disjunction with named conditions (pattern, star frame, epoch, instruments). The width comes almost entirely from the weak later half of Bradley's readings. The first version (literature κ, 148.0–151.5) is kept as a comparison. The pulsar route (J1730-2304) stopped as pre-registered: a model of the Earth's motion without gravity misses the arrival times by up to 3.5 pulses, so it cannot count them; both entries are frontiers. Exploration: the ratio of the Earth's farthest to nearest distance in 2020 is certain at 1.031–1.0371 without gravity (SDO/HMI); dialogue: DE440/DE441 extended, Gaia's acceleration and Gaia-CRF3 beyond the frontier |
| [015 · Zero-assumption Z12: scale and gravity of the Solar System](studies/015-z12-solar-system-scale-and-gravity/) | concluded: from USNO transit-circle places of 1977–1996 (amendment 1; the pre-registered configuration stopped and is reported), the power of the distance in gravity q = 1.99999896–2.00000104; the AU from light time 133.5–153.0 million km; the Sun's mass 1.41–2.13 × 10³⁰ kg; planet masses by two routes (mutual pulls, moons) that agree. [Handbook chapter](https://github.com/sudoghut/astrolab/wiki/Study-015-z12-solar-system-scale-and-gravity) |

See [STATUS.md](STATUS.md), the to-do list [TODO.md](TODO.md) (finished items move to [DONE.md](DONE.md)), and the design documents in [`design/`](design/) (all in Chinese).

### Background reading

- [Five Years of Astronomy (2021–2026): A Plain-Language Review](https://github.com/sudoghut/astrolab/wiki/Five-Years-of-Astronomy-2021-2026)
  (wiki, English and Chinese): what changed in astronomy over the last five years, with the
  emphasis on the results this project sets out to reproduce. Source: [`docs/wiki/`](docs/wiki/).

### Quick start

```bash
pip install numpy scipy pandas pyarrow astropy pyvo astropy-healpix emcee platformdirs pyyaml requests pytest nsstools
python -m astrolab status          # studies, claims, cache
python -m astrolab run 001         # re-run a study (cached after the first run)
python -m pytest                   # library tests + each study's conclusion tests
python -m astrolab serve           # Atlas and study pages at http://127.0.0.1:8765/atlas/web/
```

### Configuration

- **Data limits** live in `astrolab/config.py` (per download, per TAP query, per study run, cache size).
  They are deliberate guards (AGENTS.md section 1); do not raise them or set `ASTROLAB_*` overrides
  without a recorded reason.
- **Cache**: the system cache directory (`%LOCALAPPDATA%\astrolab\Cache` on Windows), never the
  project folder. `python -m astrolab cache [info|prune|clear]`.
- **Gaia archive login (optional).** Anonymous jobs on the ESA Gaia archive stop after 60 s; a free
  Gaia archive account gets much longer limits. astrolab finds credentials in this order:
  1. environment variables `GAIA_USERNAME` and `GAIA_PASSWORD`;
  2. a `.env` file at the project root: copy `.env.example` to `.env` and fill in both lines. `.env`
     is git-ignored. If the project folder is synced (e.g. Dropbox), the file is synced too; use the
     environment variables instead if that matters;
  3. otherwise `python -m astrolab gaia-login` asks interactively (password not echoed).

  The password is never stored by astrolab: only the session cookie returned by the archive is kept,
  in `%LOCALAPPDATA%\astrolab\gaia_session.json` (outside the project). With credentials configured
  and no cookie yet, Gaia queries log in once automatically. `python -m astrolab gaia-logout` ends the
  session and deletes the cookie. The cookie works like a password while the session lasts: on Windows the
  file inherits the user-only permissions of the profile folder (`chmod` has no effect there).

### License

[MIT](LICENSE). Data products remain under the terms of their original providers
(ESA Gaia, DESI, LVK, NANOGrav, ...); this repository stores only small derived results.

---

## 中文

**在个人电脑上、由编程智能体（coding agent）驱动的天文学研究。**

这是一个开放的实验：只依靠编程智能体和一台个人电脑（本地数据为 MB 级，单次运算以分钟计），
能否基于公开巡天数据（Gaia、SDSS、DESI、LIGO/Virgo/KAGRA、脉冲星计时阵 Pulsar Timing Arrays 等）
进行并推动真正的天文学研究？

### 工作方式

- **先有粗粒度的总图，细节按需补充。** [总览图（Atlas）](atlas/)按尺度排列整个宇宙：
  宇宙学、大尺度结构（large-scale structure）、近邻宇宙、银河系、恒星，另加时域与引力波（gravitational waves）等横向主题。
  每个代表性结果都是一个带等级的结论（claim），等级分为：已坐实（established）、张力（tension）、
  迹象（hint）、有争议（contested）、被否定（refuted）。
- **每个问题一个文件夹。** [`studies/`](studies/) 下的每个研究都包含以下内容：
  - 预注册（pre-registration）的 README：问题、假设和判据都在写代码**之前**定好；
  - 可以重跑的 `run.py`；
  - 带完整来源记录（provenance）的小体积 JSON 结果；
  - 断言结论仍然成立的测试；
  - 为该问题自由设计的网页。Atlas 只是总图，研究网页不必拘泥于它的形式。
- **从设计上就控制在个人电脑的规模。** 繁重的计算交给公开服务器，通过 ADQL/TAP 在服务器端完成筛选、
  聚合和派生量计算。核心库会拒绝超限下载，缓存（cache）放在系统缓存目录，并记录每个数字的来源。
- **路线图（roadmap）由代表性结果构成。** 环境的成长方式是复现 2022–2026 年重要且可验证的结果（见 [ROADMAP.md](ROADMAP.md)）。
  每完成一次复现，核心库就增加相应能力，同时留下可供新研究的开放问题（open questions）。
- **以智能体为先。** [AGENTS.md](AGENTS.md) 是写给编程智能体的操作手册，第一条就是数据下载约束。
  可复用的研究流程放在 [`.claude/skills/`](.claude/skills/)，例如独立审稿（referee review）。本项目不使用 notebook。

### 进展

Atlas 与每个研究的网页在线发布于 [sudoghut.github.io/astrolab](https://sudoghut.github.io/astrolab/)（每次合并后由工作流从 `main` 自动发布；本地浏览用 `python -m astrolab serve`）。每个研究的网页在 `https://sudoghut.github.io/astrolab/studies/<id>/web/`。

| 研究 | 结果 |
|---|---|
| [000 · 冒烟测试（smoke test）](studies/000-smoke-test_gaia-dr3-10pc-census/) | Gaia DR3 中 10 pc 以内的天体普查；用于检查整条管线（pipeline） |
| [001 · M4 Gaia 休眠黑洞（dormant black holes）](studies/001-m04-gaia-dormant-black-holes/) | 只用 DR3 天体测量（astrometry）就复现了 Gaia BH1、BH2 的质量；在服务器端筛选了 DR3 全部 169,227 个天体测量轨道解，只下载约 0.5 MB；经过独立审稿；否决规则（veto）在 23 个已知正样本（positive controls）上验证无误。DR4 发布日运行（2026-12-03）：109/109 个编号解析；R1–R3 不可评估（DR4 协方差尚未传播；BH3 中心值 34.5 M☉）；预注册筛选有 134,063 行，超过上限（S1-DR4 不通过）；51 个 DR3 幸存候选中 9 个仍在，41 个降到 3 M☉ 以下，主要因为 DR4 FLAME 修订了巨星的 M1（事后分解 T-078：29 个只有 M1 变化才够，只有轨道变化才够的 2 个，两者单独都够的 7 个）；事后 R1-R3（DR4 协方差，T-077）：用原始视差时 BH2 高 2.9σ；用 DR4 视差偏差改正后（T-081）三个都在 2σ 内（9.70、8.55、31.88 M☉），9 个 persists 中 4 个仍高于 3 M☉，由 M1 决定；事后 T-079：没有一个 persist 得到确认，其余 8 个中 5 个 M2 低于 3 M☉、3 个 M2 < M1（a1 检查显示其中几个有发光成分），5296919570584886016 在 1σ 内仍与暗伴星相容，T-079 时不能排除内层双星（见 T-082）；事后 T-082：5296919570584886016 按规则与暗伴星相容（约 3 M☉，只排除了一对等质量主序星；不作黑洞声明）；事后 T-083：规则对暗伴星有功效，但不能把它与内层三星区分开（三星模拟 49% 通过）；K 的列顺序无误，K 的相关仍未解释（全样本零假设见 T-084）；事后 T-084：在 33 个幸存候选上，规则不能排除同龄、等质量拆分的发光伴星（P(N >= 1) 0.39；若全为暗伴星预期约 2.7 个；观测到的 1 个没有判别力；误差模型待 T-085 实测）；事后 T-085：实测误差模型因一个小的视差项读为"不充分"（审稿人认为是参考样本的选择效应，待 T-086 检验）；参考样本的 rho 高于 1，所以幸存候选偏低的 rho 指向伴星的光或其特有的效应；5296919570584886016 仍相容（不作黑洞声明）；全样本仍不能排除；事后 T-086：在信噪比匹配的误差模型下 5296919570584886016 不再相容，但审稿认为这一变化不稳健（delta 外推，很可能是选择效应），审稿认为稳健的是它在 0.7 × FLAME 的 M1 下处在条件 (iii) 的边缘；状态未定（视差窗口检验见 T-087）；事后 T-087：用在其自身视差处测得的偏移，5296919570584886016 仍相容，但只是勉强（最低 M1 下的条件 (iii) 在巨星光度 × 1.14 或视差额外散布 0.0095 mas 时不通过，审稿），与内层三星不可区分；Gaia 定标解决不了（光谱可以；紫外与能谱检查见 T-088）；事后 T-088：它的翻转阈值都由最低的 M1（0.7 × FLAME）决定：巨星亮 0.056 dex 或视差零点偏 7.5 µas 即翻转，而用名义的 FLAME M1 时光度约高一倍才翻转（均为审稿）；星表记录不可评估（CDS 不可用）；T-089 经 CfA 镜像重试并冻结：GALEX NUV 19.22（0.24 角秒），SIMBAD 为 SB*、没有光谱型；NUV 能否检验内层双星见 T-094；事后 T-094（经验的天区轨迹）：相对单颗巨星轨迹有至少 1.3 星等的 NUV 超出，与所试最轻双星（2 × 1.46 M☉）的暗端预测相当（中心预测会过多）；内层双星排除检验不可评估（唯一可评估的情形按中心值被排除、按保守值未被排除）；6 角秒内没有 Gaia 邻星；GALEX 行带标记；事后 T-096：重导出的已知答案覆盖检查失败（29 颗中 2 颗），全部读数不可评估；该源没有活动指数；审稿认为 NUV 超出依赖于一次带标记的边缘探测；近紫外这条线停止 |
| [002 · M1 DESI 重子声学振荡（Baryon Acoustic Oscillations, BAO）与演化暗能量](studies/002-m01-desi-bao-evolving-dark-energy/) | 只用 BAO 与不含宇宙微波背景（CMB, Cosmic Microwave Background）的组合已复现；压缩 CMB 先验的结果为有条件复现（解读 B；事后，DESI 公开的链配置支持这一解读，似然源码不公开），在较窄的意义上对 θ* 标定与 r_d 公式稳健 |
| [003 · M2 哈勃张力：SH0ES 距离阶梯与宿主选择](studies/003-m02-hubble-tension-distance-ladder/) | 复现 R22 印出的拟合（H0 73.04；预注册的 47 参数目标是另一个拟合，未复现）；把阶梯限于 CCHP 宿主（数据之后的宿主标注）使 H0 降低约 2 km/s/Mpc，加入宿主级随机效应（random effect）后不显著；多出的定标星（calibrator）离散与一个离群宿主（outlying host）N5584 相容，把这一选择放进模拟后也是如此，但预注册的比较不能把它与分布在所有宿主上的宿主级离散区分开（R2-RE-D：τ = 0.077 与 0.105 mag 的分散模型未被排除，对单个偏移宿主的功效只有约 50%，是功效不足的零结果；R2-RE-G，重新拟合 τ 的复合形状检验：无法判定，功效 0.49；它排除了高斯分散离散，p 0.016，但与 R2-RE-D 并不独立；在重尾的 Student-t 分散离散下，R2-RE-GT，同一检验无法判定，p 0.052，功效 0.32；在尾部权重上作剖面，R2-RE-GTP：受模型限制；事后看，ν ≥ 6 时校准 p ≤ 0.031，ν = 4 时在边界上，ν = 3 时不排除；由哈勃流超新星对 ν 的外部约束 R2-RE-NU：不可评估，超出 C 没有额外散布；事后看，与校准星同样大小的哈勃流散布约在 3.5σ 上不受支持；校准星与哈勃流超新星散布的同类联合检验 R2-RE-SN：此方法无法判定，功效 0.22；事后（审稿），其 D 只来自 N5584，并对 C 的相对归一化敏感，T-073）；同宿主上造父变星（Cepheids）与红巨星支顶端（TRGB, Tip of the Red Giant Branch）一致；经过独立审稿；R2-RE-SN-SC（T-073）：D 取决于 C 的缩放，网格上的似然不能判定哪种缩放成立；去掉 N5584 后 D ≈ 0；登记的比较不能区分一个偏移宿主与弥散散布（事后，注入按数据调过：联合模式支持一个偏移宿主）；R2-RE-SN-J（T-080）：纳入宿主选择后 r = 3.62，略微支持一个偏移宿主，但对蒙特卡洛误差不稳健（自助法 90% 区间 1.9–7.3），且对单超新星宿主无法区分偏移宿主与重尾的超新星抽样；这一系列检验停止 |
| [004 · M7 宽双星：牛顿还是 MOND（Modified Newtonian Dynamics，修正牛顿动力学）](studies/004-m07-wide-binaries-gravity-test/) | 在服务器端重建 C26 的样本（639 对，C26 为 1,421 对；样本不同）；自助法（bootstrap）误差下检验无法区分牛顿与 MOND，且没有功效（审稿，事后）；用 C26 写明的误差公式时偏向 MOND；扩大样本未通过预注册的功效门槛，没有运行；平移视场（shifted field）的探索（事后）表明宽松去群（relaxed degrouping）的损失大部分来自偶然邻居（chance neighbours） |
| [005 · M9 NANOGrav 15 年引力波背景](studies/005-m09-nanograv-gwb-power-law/) | 在 DMX 噪声模型（逐段色散量，dispersion measure）下，幂律（power law）振幅在 NANOGrav 的区间内，谱指数（spectral index）张力为同一量级（描述性）；在 DMGP 噪声模型（色散量的高斯过程，Gaussian process）下差别明显（事后） |
| [006 · M8 z ≈ 14 星系](studies/006-m08-z14-galaxies-number-density/) | 数密度复现；恒定效率模型的预言稳健地高于 N26 的基准，而它所需的紫外弥散（UV scatter，约 1–2 mag）是否与 N26 相符，取决于 z ≈ 8 光度函数（luminosity function）的校准（无法判定，由先验主导） |
| [007 · M10 GWTC-4.0 双黑洞质量](studies/007-m10-gwtc4-bbh-mass-35msun/) | O4a 事件样本复现（84/84）；完整样本按注册的规则未复现（O1–O3 按规则 59/69；事后用误报率（FAR, false alarm rate）替代规则为 69）；35 M☉ 局部峰依赖选择函数（selection function）模型（探索） |
| [008 · M3 S8：DES Y6 与 CMB](studies/008-m03-s8-des-y6-cmb-parameter-difference/) | 参数差异复现（S8 2.67σ，S8–Ωm 2.18σ）；归一化流（normalizing flow）给出的完整 6 维差异（1.70σ）只作描述（训练离散超过预注册上限，没有判定）；它主要来自 Σmν 方向（不含 Σmν 时 0.52σ）以及 Σmν 与其他 DES 参数的相关（对这一打乱比例 φ 的已知答案检验：在合成分布族上未检测到流的偏差，R6-SHUF-KA；在数据的替代分布上流把 φ 低估 0.052，R6-SHUF-KA2；两种修正下标签都成立，但两者的偏差相差 4.3 个标准误差，所以数据上的偏差没有确定；事后。保留 Σmν 边界的替代分布只使 kNN n_σ 在 D6 上勉强移向数据（R6-SHUF-KA3-KNN 为"mixed"）；事后看，边界弥合约四分之一的差距；R6-SHUF-KA3-KNN2（T-068）：在数据自身的离散性下边界只弥合 16–25%，按登记规则不做流检验，数据上的偏差仍未确定，这条线到此为止） |
| [009 · M6 银河系外区旋转曲线](studies/009-m06-mw-outer-rotation-curve-decline/) | 在 J23 的假设下复现其幂律与质量；3σ 部分来自先验，误差也不独立；在相关误差下平坦曲线在 ≥ 2σ 被拒绝（只在高 f 协方差下；在平方指数核下约 3–5σ，事后解读），开普勒式下降与较缓的下降无法区分，NFW（Navarro–Frenk–White）晕不被看好 |
| [010 · M5 由亚巨星年龄看厚盘](studies/010-m05-thick-disc-subgiant-ages/) | 复现 13 Gyr 均值（12.93 Gyr）；用一致的选择项（selection term）后，老盘序列的跨度复现（6.09 Gyr），其弥散未复现（2.55 Gyr，论文 0.82 Gyr），两者都对选择项的取法敏感（原判定"无法确定"保留）；内禀离散（intrinsic scatter）确认低于 0.82 Gyr，但不稳健；8 Gyr 分界：记录的 R1-SEL 标签"无法判定"保留；改进模拟拟合的预注册重跑（R1-SEL-FIT，T-049）给出"未复现（稳健；选择项稳健）"：五个金属丰度箱中四个可分辨，没有一个近乎分离，前提是星表给出的年龄误差与理想化的分界模型；R1-ERR（T-054）：在给出年龄误差的 1.5 倍以内稳健，从 2.0 倍起有一个箱可解释；R1-ERRCAL（T-059，误差尺度放进拟合）：2.0 倍时每个变体仍未复现，2.81 倍时主变体未复现、另两个变体复现，谷深的余量只有 0.01–0.02；R1-ERRMM（T-064）：以较小误差生成、以 2.81 倍拟合的平滑单峰零假设从未下凹到数据那样深，所以这些判决在该零假设下成立，但自助法发现两个"复现"中有一个不稳定（其离散是下限，所以另一个的稳定并不牢靠），而且 2.81 下的拟合有成分落在允许的最窄宽度（审稿，事后；判决是否依赖于此为 T-067）；R1-FLOOR（T-067 第一步）：把这个最窄宽度放宽到两倍或三倍后，两个"复现"的变体不再复现（只由数据决定；"不复现"还是"无法判定"未定），主变体仍未复现；但每个拟合都在四个成分的上限，0.1 Gyr 下限下五个成分的拟合在决定性的箱 [−0.5, −0.3) 不用下限成分也保留下凹（审稿，事后），所以拟合边界上的塌缩与真实的窄族群还没有区分开；R1-FLOOR2（T-067 第二步）：陡峭边缘的零假设无法与数据匹配，所以其"reproduces"标签说明不了什么；决定性的箱中下限问题仍未解决（用五个成分时最好拟合不需要窄老脊；四个成分的代价没有检验）；下一个箱中数据偏好允许的最窄老脊而不是 0.3 Gyr 的老脊（p = 1/51），但误差尺度设定错误同样能解释（审稿，事后；T-075）；R1-FLOOR3（T-075）：这一偏好分散在老脊核心上且对误差尺度不稳健，决定性箱中 K = 4 的判定用的是被截断的模型，K = 5 的 BIC 低约 160（审稿，事后）；宽度下限这条线结束；R1-KFREE（T-092）：允许至多六个成分时（选五个），决定性箱的下凹在给出误差的 2.81 倍时每个变体都几乎不相交，在 2.0 倍时都不是，但平滑的零假设没有校准阈值，实际是下凹在约 2.3–2.4 倍处越过阈值（审稿，事后）；R1-VFNULL（T-093）：与数据同样复杂、没有谷的零假设被拒绝（需要下凹），但用 cap 零假设校准阈值后，2.4 与 2.81 倍下两个变体都不是几乎不相交；边界附近的功效未测（审稿，事后）；R1-VFSCAN（T-097）：注入与恢复扫描在 2.4 与 2.81 倍下都排除 D ≤ 0.20，但模拟生成器不闭合（位于或紧邻数据自身 D 的潜在分布生成的模拟也从未达到数据的 d），下凹深度未定，这条线停止（审稿，事后） |
| [011 · M11 Radcliffe 波的振荡](studies/011-m11-radcliffe-wave-oscillation/) | 混合（mixed）：复现 K24 的 B = 0.84，主拟合排除了驻波，但不稳健（去掉猎户座区域或去掉核权重，偏好就消失；去掉四个来源星表中的任何一个，则降到排除阈值以下）；相位离散与不依赖模型的 b̂ 无法判定；星团拟合部分复现（6 个形状参数中 3 个），只用云的拟合与第 (6) 列未复现（16 种基线、σ 与权重约定都不能复现只用云的拟合；事后，T-056），所以各检验针对我们的实现；CO 速度不偏好行波；ω₀ 自由的引力势检验撤回（似然对 ω₀ 是病态的（ill-posed））；除数固定时 ω₀ 由先验决定（数据偏好 59 km/s/kpc，约束与 K24 的先验相当；事后，T-056）；用 K24 逐条视线的云位置时只用云的拟合部分复现（6 个中 3–4 个），s 的起点不能解释其余部分（事后，T-061）；权重对照发现权重与样本都有贡献（δ 依赖路径），但计数参数受 K24 先验影响很大（δ 与 γ 主要由先验约束），所以部分复现取决于先验宽度与总权重（审稿，事后；T-065）；R-PFREE（T-074）：不用 K24 的 δ/γ/φ 先验时，似然把 δ 放在约 563 pc（正式样本）与 1,261 pc（样本 S），而 K24 为 798 pc，所以在我们的流程中 K24 的值是先验与似然的折中，加权重会超过它；这依赖 s₀ 的先验（与 δ 简并）；事后工作线到此为止 |
| [012 · M12 贫而老的核心](studies/012-m12-poor-old-heart/) | 已结束：未复现（摘要计数：−1.5 以下 30,589 颗，对比约 18,000；−2 以下净旋转 0.125，摘要说没有）且受到挑战（−1 附近以旋转为主在 +0.1 dex 平移下翻转；远心距小于 5 kpc 的占 41%）；R22 的 2.7 kpc 复现（2.704 kpc），但该估计量从 2.7 kpc 的模拟恢复出 2.2 kpc，所以总体尺度与 5 kpc 以内的比例无法判定；审稿（事后）：我们的净旋转与 R22 自己的第 III.3 节一致，R22 的约 18,000 可能指 R_GC < 4 kpc 的子集（只得到部分支持：图 4 图注给出全样本约 20,000 颗，我们的文件也不符），a₅ 很可能由选择驱动；R22-CHK（T-070，2026-11-29）：J_φ/J_tot 曲线只与全部远心距上的中位数吻合（不是物理解释；审稿，事后），R_GC < 4 kpc 的计数由距离系统误差决定（按文件自身约定，柱坐标 S7R 计数为 18,077；视差零点不同时约 13.8k–21k；审稿，事后），两个问题都仍未解决；T2-CAL（T-069，2026-12-01）：标签为 σ 不同于 2.7 kpc、f₅ 不是大多数在 5 kpc 以内、q 无法判定（σ_q 不匹配），都是有条件的；两个后验预测检查都不通过（BP − RP 的 D ≈ 0.25），所以高斯校准没有确立 σ 或 f₅；审稿人认为最可能的解释（事后）是单一高斯是错误的模型族（T2b 更支持的幂律拟合给出 f₅ 0.885），见 T-076；R22-FWD（T-072，2026-12-03）：4 kpc 内的正向建模计数读为"不确定（密度）"（18.5k–22.1k）；在每个零点重新拟合先验时，只有零点为 0 时约为 18,000（审稿），所以"约 18,000"的子集解读既不被支持也不被否定；R22-FWD-SC（T-090）：用自洽先验时只有很扁的幂律通过 D <= 0.05 的校准约定，它只在零点为 0（柱坐标）或 0.04（三维）时达到约 18,000；计数检验到此为止；T2-POW（T-076）：幂律模拟的 σ̂ 为 2.06–2.09 kpc，低于数据的 2.71，但模拟的纬度足迹不是数据的，也没有闭合检验（审稿，事后），模型族问题未定（T-095）；T2-PC（T-095，2026-12-04，事后）：在数据的 |b| ≥ 5° 足迹上闭合没有达到（"undetermined (closure not reached)"）；单是足迹就使模拟的 σ̂ 升到 2.29 kpc，接近闭合时为 2.625 kpc，比数据的 2.695 低 0.07 kpc（2.6%）；审稿（事后）：差距与已知系统误差相当或在其之内，在这些模拟中（没有通过 PPC）幂律拟合的斜率受选择的强烈影响（输入约 2.7 时得到 4.56）；闭合检验线到此为止 |
| [013 · 零预设 Z00：总纲](studies/013-z00-zero-assumption-framework/) | 进行中（总纲 v2）：零预设系列只从直接观测、实验室定律与数学出发建构天文学；准入类别、确定性判据（k = 5，区间算术）、六部 22 个单元、14 个知识块的教学大纲、经 Lean 检查的确定性账本（certainty ledger）；v2 起每个单元分三层（写成教材一章的推导、与近五年研究的对话、越过边界的探索）；首次运行：X1 确定（最老固体 ≥ 4500 Myr，或铀衰变率不恒定，或 U–Pb 体系不封闭；保守下限 4528.7 Myr），X2（太阳 ≥ 4500 Myr）在推理边界之外 |
| [014 · 零预设 Z11：天空的几何与时间](studies/014-z11-sky-geometry-and-time/) | 已结束，由自己的数据重建（T-112）：恒星日取自全天相机帧；恒星年（364.78–365.89 d）与 ρ 取自 LASCO C3 帧；布拉德雷 1727–1747 年自己的读数给出光行差小圈 κ 14.95–25.17″；由此 18 世纪 30 年代按黄经平均的日地距离确定在 107.4–185.1 百万千米，是带点名条件（样式、参考架、时代、仪器）的析取式。宽度几乎全来自布拉德雷读数中较弱的后一半。第一版（文献 κ，148.0–151.5）保留作对照。脉冲星路线（J1730-2304）按预注册停止：不用引力的地球运动模型对到达时间的偏差最大达 3.5 个脉冲，无法计数；两个条目都是边界。探索：不用引力，2020 年地球最远与最近距离之比确定在 1.031–1.0371（SDO/HMI）；对话：DE440/DE441 判定 extended，Gaia 加速度与 Gaia-CRF3 在边界之外 |
| [015 · 零预设 Z12：太阳系的尺度与引力](studies/015-z12-solar-system-scale-and-gravity/) | 已结束：由 USNO 1977–1996 年子午环位置（修订 1；预注册配置停止并如实报告），引力中距离的幂次 q = 1.99999896–2.00000104；由光行时间得到天文单位 1.335–1.530 亿千米；太阳质量 1.41–2.13 × 10³⁰ kg；两条路线（相互拉力、卫星）得到的行星质量一致。[手册章节](https://github.com/sudoghut/astrolab/wiki/Study-015-z12-solar-system-scale-and-gravity) |

详见 [STATUS.md](STATUS.md)、待办清单（to-do list）[TODO.md](TODO.md)（完成的条目移入 [DONE.md](DONE.md)），以及 [`design/`](design/) 中的设计文献。

### 背景阅读

- [近五年天文学（2021–2026）：科普综述](https://github.com/sudoghut/astrolab/wiki/Five-Years-of-Astronomy-2021-2026#中文)
  （Wiki，中英双语）：用浅显的语言介绍近五年天文学的主要进展，重点是本项目计划复现的成果。源文件：[`docs/wiki/`](docs/wiki/)。

### 快速开始

```bash
pip install numpy scipy pandas pyarrow astropy pyvo astropy-healpix emcee platformdirs pyyaml requests pytest nsstools
python -m astrolab status          # 查看研究、结论和缓存
python -m astrolab run 001         # 重跑某个研究（第一次运行后即命中缓存）
python -m pytest                   # 运行核心库测试和各研究的结论测试
python -m astrolab serve           # 本地浏览 Atlas 与研究网页：http://127.0.0.1:8765/atlas/web/
```

### 配置

- **数据上限**写在 `astrolab/config.py` 中（单次下载、单次 TAP 查询、单次研究运行、缓存总量）。它们是有意设置的保护（AGENTS.md 第一条）；没有记录理由时不要调高，也不要用 `ASTROLAB_*` 环境变量绕过。
- **缓存**放在系统缓存目录（Windows 上为 `%LOCALAPPDATA%\astrolab\Cache`），从不放在项目目录。命令：`python -m astrolab cache [info|prune|clear]`。
- **Gaia 档案登录（可选）。** ESA Gaia 档案对匿名作业限制执行 60 秒；免费注册的 Gaia 档案账号限制宽得多。astrolab 按以下顺序寻找凭据：
  1. 环境变量 `GAIA_USERNAME` 与 `GAIA_PASSWORD`；
  2. 项目根目录下的 `.env` 文件：把 `.env.example` 复制为 `.env` 并填写两行。`.env` 不受 git 追踪；若项目目录被同步（例如 Dropbox），这个文件也会被同步，介意时请改用环境变量；
  3. 都没有时，`python -m astrolab gaia-login` 以交互方式询问（密码不回显）。

  astrolab 从不保存密码，只保存档案返回的会话 cookie，位置是 `%LOCALAPPDATA%\astrolab\gaia_session.json`（项目目录之外）。配置了凭据而还没有 cookie 时，Gaia 查询会自动登录一次。`python -m astrolab gaia-logout` 结束会话并删除 cookie。会话有效期间 cookie 相当于密码：在 Windows 上，文件继承用户配置文件夹只限本人访问的权限（`chmod` 在那里不起作用）。

### 许可证

代码采用 [MIT](LICENSE) 许可证。数据产品仍遵循其原始提供方的条款（ESA Gaia、DESI、LVK、NANOGrav 等），
本仓库只保存体积很小的派生结果。
