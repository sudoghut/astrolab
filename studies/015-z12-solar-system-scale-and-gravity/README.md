# Zero-assumption Z12 · Scale and gravity of the Solar System · 零预设 Z12 · 太阳系的尺度与引力

> Bilingual in one file: each English paragraph is followed by its Chinese counterpart; English is authoritative (rule for the zero-assumption series, AGENTS.md section 2). Web page online: [https://sudoghut.github.io/astrolab/studies/015-z12-solar-system-scale-and-gravity/web/](https://sudoghut.github.io/astrolab/studies/015-z12-solar-system-scale-and-gravity/web/)
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准（零预设系列的规则，AGENTS.md 第二条）。

> Second main-line unit of the zero-assumption series. Follows **framework v2** ([Z00](../013-z00-zero-assumption-framework/README.md)); the admission classes, the certainty criterion C1–C4 (k = 5) and the ledger format are Z00's and are not repeated here. Prerequisite: [Z11](../014-z11-sky-geometry-and-time/README.md) (knowledge blocks K01, K02). Sections 1–4 are the pre-registration (2026-12-25), written before any fit to the real observations; the only real data seen beforehand are the format checks listed in `log.md` (record counts per object and the first lines of each file). The method was tried on simulated observations first (section 4.8); those trials used no real positions. Work item: T-114. Handbook: [wiki Study-015-z12-solar-system-scale-and-gravity](https://github.com/sudoghut/astrolab/wiki/Study-015-z12-solar-system-scale-and-gravity).
>
> 零预设系列的第二个主线单元。遵循**总纲 v2**（[Z00](../013-z00-zero-assumption-framework/README.md)）；准入类别、确定性判据 C1–C4（k = 5）与账本格式以 Z00 为准，这里不重复。前置单元：[Z11](../014-z11-sky-geometry-and-time/README.md)（知识块 K01、K02）。第 1–4 节是预注册（pre-registration）（2026-12-25），写于对真实观测做任何拟合之前；此前看过的真实数据只有 `log.md` 中列出的格式检查（每个天体的记录数与各文件的前几行）。方法先在模拟观测上试过（第 4.8 节），模拟中没有用任何真实位置。待办编号：T-114。手册：[Wiki 页面 Study-015-z12-solar-system-scale-and-gravity](https://github.com/sudoghut/astrolab/wiki/Study-015-z12-solar-system-scale-and-gravity)。

## 1. Question · 问题

From the measured places of the Sun and the planets among the stars, clocks, and what Z11 earned, without any ephemeris, without the constants of the IAU system and without assuming the law of gravitation: what force moves the planets, how far apart are they in kilometres, how massive are the Sun and the planets, and which assumptions does each answer still stand on?

只用太阳与行星在恒星之间测得的位置、时钟以及 Z11 挣得的东西，不用任何历表（ephemeris），不用 IAU 系统的常数，也不假定引力定律：是什么力推动行星？它们之间以千米计相距多远？太阳和行星有多重？每个答案还依赖哪些假设？

The unit brings in knowledge block K03 (the law of gravitation), **as a measurement**: the power-law index of the force is first measured from the planets' own motions, and only then used. Z11 left four things open that this unit can reach: the astronomical unit as the semi-major axis of Earth's orbit needs the shape of the orbit (Kepler's first and second laws, `z11.au`); the star frame might rotate (`z11.star_frame`); the Earth-Sun distance in kilometres from aberration is wide (107–185 million km, `z11.sun_distance`); and the pulsar route stopped because a gravity-free model of Earth's motion could not follow the arrival times (`z11.roemer_chord`, T-113).

本单元引入知识块 K03（引力定律），**以测量的方式**：先由行星自身的运动测出力的幂律指数（power-law index），然后才使用它。Z11 留下了四件本单元能够触及的事：作为地球轨道半长轴（semi-major axis）的天文单位需要轨道的形状（开普勒第一、第二定律，`z11.au`）；恒星参考架可能在转动（`z11.star_frame`）；由光行差得到的日地距离以千米计很宽（1.07–1.85 亿千米，`z11.sun_distance`）；脉冲星路线停下来，是因为不用引力的地球运动模型跟不上到达时间（`z11.roemer_chord`，T-113）。

## 2. Hypothesis and decision criteria · 假设与判据

### 2.1 The chain of steps · 推导链

Each step is written as observation → derivation → result (plan 032 section 1); each result is a ledger entry, and later steps cite it only by its id. An interval is the measured value ± (5σ + δ<sub>sys</sub>), with σ and δ<sub>sys</sub> defined in section 4.5; a statement is certain only if it holds at the least favourable end.

每一步都按"观测 → 推导 → 结论"写（计划 032 第 1 节）；每个结论是一个账本条目，后面的步骤只通过编号引用它。区间是测量值 ±（5σ + δ<sub>sys</sub>），σ 与 δ<sub>sys</sub> 的定义见第 4.5 节；陈述只有在最不利的一端仍成立时才算确定。

- **S1 · The wanderers among the stars (data).** The United States Naval Observatory transit circles measured the places of the Sun and the planets night after night, 1977–1996, against the same reference stars (catalogues W1J00 and W2J00). We undo the rotation that took the reference stars to the equator and equinox of the date, so that every place is a direction in the frame of the reference stars (the *star frame*), and attach to each a time in terrestrial time. No ledger entry; the audit of what the catalogues' reductions put into the places is section 3.
  **S1 · 恒星之间的漫游者（数据）。** 美国海军天文台（United States Naval Observatory）的子午环（transit circle）在 1977–1996 年间一夜又一夜地对照同一批参考星，测量太阳与行星的位置（星表 W1J00 与 W2J00）。我们撤销把参考星转到当日赤道与春分点（equator and equinox of the date）的那次旋转，使每个位置都成为参考星参考架（*恒星参考架*）中的一个方向，并给每个位置配上地球时（terrestrial time）。本步没有账本条目；星表的归算往位置里放进了什么，审计见第 3 节。

- **S2 `z12.gravity_index`** (target: `certain`, measurement). Over 1977–1996, the places of the Sun and the seven planets are fitted by motions in which every body attracts every other with an acceleration proportional to a constant of the attracting body and to the distance to the power −q (the family of section 4.2); within this family q lies between `q_lo` and `q_hi`. The statement also gives the residual rms of every group of observations, so that "fitted" is a measured fact, not a claim. Certain if the fit passes the gates of section 4.4.
  **S2 `z12.gravity_index`**（目标：`certain`，测量）。1977–1996 年间，太阳与七颗行星的位置可以用这样一族运动来拟合：每个天体都吸引其他每个天体，加速度正比于吸引者的一个常数，并正比于距离的 −q 次方（第 4.2 节的模型族）；在这一族中 q 介于 `q_lo` 与 `q_hi` 之间。陈述同时给出每组观测的残差均方根（rms），使"拟合得上"成为测得的事实，而不是一个说法。拟合通过第 4.4 节的各项检验时条目确定。

- **S2 `z12.star_frame`** (target: `certain`, measurement). Over 1977–1996, the star frame of these places turns, relative to the frame in which the fitted motions need no rotation, by less than `Ω_max` arcsec per year about any axis. This is Z11's frontier exit for `z11.star_frame` ("a dynamical comparison"), for the frame of these catalogues and this epoch; Z11's entry itself (about the frames of the 1730s and 1900) is not changed. Certain under the same gates.
  **S2 `z12.star_frame`**（目标：`certain`，测量）。1977–1996 年间，这些位置的恒星参考架相对于"拟合出的运动不需要任何转动"的那个参考架，绕任何轴每年转动小于 `Ω_max` 角秒。这就是 Z11 为 `z11.star_frame` 写下的出口（"动力学比较"），只针对这些星表的参考架与这个时代；Z11 自己的条目（关于 18 世纪 30 年代与 1900 年前后的参考架）不改动。检验同上，通过时确定。

- **S3 `z12.earth_orbit`** (target: `certain`, derivation from S2). The fitted path of the Earth-Moon barycentre over 1977–1996 stays within `D_max` km of one fixed ellipse with the Sun at a focus, its rate of sweeping area about the Sun stays constant to within `ε_area`, and its semi-major axis a<sub>E</sub> (in the unit U of section 4.2) and eccentricity e<sub>E</sub> lie in stated intervals. Kepler's first two laws for Earth's orbit are thereby measured, to a stated tolerance, for this epoch; Z11's `z11.au` needed them as `H`.
  **S3 `z12.earth_orbit`**（目标：`certain`，由 S2 推出）。1977–1996 年间拟合出的地月质心（Earth-Moon barycentre）路径与一个太阳位于焦点的固定椭圆之差不超过 `D_max` 千米，绕太阳扫过面积的速率在 `ε_area` 以内保持不变，半长轴 a<sub>E</sub>（以第 4.2 节的单位 U 计）与偏心率 e<sub>E</sub> 落在给定区间内。这样开普勒第一、第二定律对地球轨道就在给定的容差内、对这个时代被测出来了；Z11 的 `z11.au` 需要它们作为 `H`。

- **S4 `z12.light_time`** (target: `certain`, measurement). The places show the delay of light from each planet: a planet is seen where it was when the light left it. Fitting that delay as one constant (the time light takes per unit of distance) gives the time light takes to cross Earth's semi-major axis, between `T_lo` and `T_hi` seconds. This is Rømer's method applied to every planet at once.
  **S4 `z12.light_time`**（目标：`certain`，测量）。这些位置显示出来自每颗行星的光的延迟：看到的行星位于光离开它时它所在的地方。把这个延迟当作一个常数（光走过单位距离所需的时间）来拟合，就得到光走过地球轨道半长轴所需的时间，介于 `T_lo` 与 `T_hi` 秒之间。这就是罗默（Rømer）的方法，一次用到所有行星上。

- **S4 `z12.au_km`** (target: `certain`, derivation). With the speed of light (K02, the SI value), the astronomical unit, Earth's semi-major axis over 1977–1996, lies between `AU_lo` and `AU_hi` km.
  **S4 `z12.au_km`**（目标：`certain`，推导）。用光速（K02，SI 值），1977–1996 年地球轨道的半长轴即天文单位介于 `AU_lo` 与 `AU_hi` 千米之间。

- **S5 `z12.sun_gm`** (target: `certain`, derivation). The Sun's gravitational parameter, defined as its acceleration at Earth's semi-major axis times the square of that distance, lies between `GM_lo` and `GM_hi` km³ s⁻². **`z12.sun_mass`** (target: `certain`): with the constant of gravitation G measured in laboratories (K03, CODATA 2022, cited and not recomputed, section 3), the Sun's mass lies between `M_lo` and `M_hi` kg.
  **S5 `z12.sun_gm`**（目标：`certain`，推导）。太阳的引力参数（gravitational parameter）定义为它在地球轨道半长轴处产生的加速度乘以该距离的平方，介于 `GM_lo` 与 `GM_hi` km³ s⁻² 之间。**`z12.sun_mass`**（目标：`certain`）：用实验室测得的引力常数 G（K03，CODATA 2022，引用、未复算，见第 3 节），太阳质量介于 `M_lo` 与 `M_hi` 千克之间。

- **S6 `z12.planet_masses`** (target: `certain`). Two independent routes to the planets' constants: (a) from the planets' pulls on one another in the S2 fit, the ratio of each planet's constant to the Sun's; (b) from the orbits of moons around Jupiter (Callisto, Ganymede), Saturn (Titan, Iapetus) and Uranus (Oberon), measured by the Carlsberg Meridian Circle (CMC), the same ratio for those three planets. For a planet with both, the two intervals must overlap; the entry states route (a) for every planet whose lower end is above zero, and route (b) where it exists, and gives masses in kg with G.
  **S6 `z12.planet_masses`**（目标：`certain`）。得到行星常数的两条独立路线：(a) 由 S2 拟合中行星之间的相互牵引，得到每颗行星的常数与太阳常数之比；(b) 由卡尔斯伯格子午环（Carlsberg Meridian Circle, CMC）测得的木星卫星（木卫四 Callisto、木卫三 Ganymede）、土星卫星（土卫六 Titan、土卫八 Iapetus）与天王星卫星（天卫四 Oberon）的轨道，得到这三颗行星的同一个比值。两条路线都有的行星，两个区间必须重叠；条目对下端大于零的每颗行星写出路线 (a)，有路线 (b) 时一并写出，并用 G 给出以千克计的质量。

- **`z12.law_beyond`** (frontier, inference). The target beyond it: the same law, with q in the S2 interval, governs bodies beyond Neptune's distance and outside the Solar System. `H` here; it needs orbits measured at those distances (the frontier of the framework's Z12: "gravity beyond the Solar System").
  **`z12.law_beyond`**（边界，推理）。边界之外的目标：同样的定律（q 在 S2 的区间内）也支配海王星距离以外以及太阳系以外的天体。它在这里是 `H`；需要在那些距离上测得的轨道（总纲 Z12 的边界："太阳系之外的引力"）。

- **`z12.index_precision`** (frontier, measurement). The target beyond it: an interval for q narrower than S2's. What limits it is named from the run: the statistical part or the largest variant of section 4.5.
  **`z12.index_precision`**（边界，测量）。边界之外的目标：比 S2 更窄的 q 区间。限制它的是什么由运行给出：统计部分，或第 4.5 节中影响最大的变体。

Comparison with Z11 (pre-registered): Z11's certain longitude-averaged distance for the 1730s, 107.4–185.1 million km, must contain the semi-minor axis implied by `z12.au_km` and e<sub>E</sub> (a√(1−e²), at both ends of our interval). If it does not, both are reported and the cause is investigated before anything else; `z12.au_km` is then demoted to a measurement frontier until the cause is known.

与 Z11 的对照（预注册）：Z11 确定的 18 世纪 30 年代按黄经平均的距离 1.074–1.851 亿千米，必须包含由 `z12.au_km` 与 e<sub>E</sub> 推出的半短轴（a√(1−e²)，取我们区间的两端）。若不包含，两者都报告，并先查明原因；在原因查明之前，`z12.au_km` 降级为测量边界。

### 2.2 Elimination · 排除法

Not used. The family of forces is not chosen by eliminating alternatives: its index is measured, and how well the family fits is reported.

不使用。力的模型族不是靠排除其他可能选出来的：它的指数是测出来的，模型族拟合得多好也如实报告。

### 2.3 Narrowing of the framework goal · 对总纲目标的收窄

The framework's Z12 goal lists "light travel times". This unit measures one: the light time across Earth's semi-major axis (S4). The light times to the other planets follow from it and their distances in U and are reported, not entered. The framework's goal "planet masses from their moons" is route (b) of S6; route (a), from mutual pulls, is added because the same fit yields it.

总纲 Z12 的目标列出"光行时间"。本单元测其中一个：光走过地球轨道半长轴的时间（S4）。到其他行星的光行时间由它与这些行星以 U 计的距离得出，只报告，不入账本。总纲目标"由卫星测行星质量"就是 S6 的路线 (b)；路线 (a)（由相互牵引得到）是同一个拟合顺带给出的，所以一并加上。

### 2.4 Dialogue layer · 对话层

After the run, and not as input, three comparisons are made and recorded as dialogue verdicts (framework v2):

运行之后（不作为输入）做三项对照，记为对话判定（dialogue verdict）（总纲 v2）：

- **D1 `z12.dlg_de440`**: the astronomical unit of the IAU (149 597 870.7 km, a defined number since 2012), the Sun's GM of the JPL ephemeris DE440 (132 712 440 041.279 km³ s⁻²), and the planetary mass ratios of the IAU 2009 system, against our intervals. Verdict `proved` if every one lies inside, `refuted` (and investigated) if any lies outside.
  **D1 `z12.dlg_de440`**：IAU 的天文单位（149 597 870.7 km，2012 年起是定义值）、JPL 历表 DE440 的太阳 GM（132 712 440 041.279 km³ s⁻²）与 IAU 2009 系统的行星质量比，对照我们的区间。全部在区间内判 `proved`；任何一个在区间外判 `refuted`（并查明原因）。
- **D2 `z12.dlg_frame_spin`**: the Hipparcos catalogue's frame was tied to the extragalactic frame to ±0.25 mas per year (Kovalevsky et al. 1997); our dynamical bound on the star frame's rotation is compared with it. Verdict `extended` (two independent routes to the same frame property).
  **D2 `z12.dlg_frame_spin`**：依巴谷（Hipparcos）星表的参考架与河外参考架的连接精度为每年 ±0.25 mas（Kovalevsky 等 1997）；把我们由动力学得到的恒星参考架转动上限与它比较。判 `extended`（同一参考架性质的两条独立路线）。
- **D3 `z12.dlg_perihelion`**: general relativity (K11, not earned until Z43) advances Mercury's perihelion by about 43″ per century, which a power-law force would mimic with q − 2 ≈ 1.6 × 10⁻⁷. Verdict `beyond_frontier` if our q interval is wider than that, otherwise `extended`.
  **D3 `z12.dlg_perihelion`**：广义相对论（K11，要到 Z43 才挣得）使水星近日点每世纪前进约 43″，幂律力要用 q − 2 ≈ 1.6 × 10⁻⁷ 才能模仿。如果我们的 q 区间比这更宽，判 `beyond_frontier`，否则判 `extended`。

### 2.5 Exploration layer · 探索层

Reported only, no ledger entries:

只报告，不入账本：

- **X1 · The asteroids obey the same law.** The thirteen minor planets in W1J00/W2J00 (Ceres, Pallas, Vesta and ten others), as massless bodies in the field of the S2 fit with every S2 parameter held, each fitted for its own initial position and velocity only; their residual rms is compared with that of the planets.
  **X1 · 小行星服从同一定律。** W1J00/W2J00 中的十三颗小行星（谷神星 Ceres、智神星 Pallas、灶神星 Vesta 等），作为无质量天体放进 S2 拟合出的引力场中，S2 的参数全部固定，每颗只拟合自己的初始位置与速度；把它们的残差均方根与行星的比较。
- **X2 · Earth's orbit against Z11's Sun-size measurement.** The ratio of the largest to the smallest Earth-Sun distance over a year from our orbit, against Z11's `z11.orbit_shape` (1.031–1.0371, from the Sun's apparent size in 2020).
  **X2 · 地球轨道对照 Z11 的太阳视大小测量。** 由我们的轨道得到一年中最大与最小日地距离之比，对照 Z11 的 `z11.orbit_shape`（1.031–1.0371，由 2020 年太阳的视大小得到）。

## 3. Data (with size estimate) · 数据（附大小估计）

All data are fetched through `ctx.http` and cached; together about 13 MB, well below the study budget of 200 MB.

所有数据都经 `ctx.http` 取得并缓存；合计约 13 MB，远低于每个研究 200 MB 的预算。

| Input · 输入 | Source · 来源 | Size · 大小 | Raw or processed; models used in processing; earned? · 原始还是处理产品；处理中用到的模型；是否已挣得 |
|---|---|---|---|
| W1J00 solar-system places (Sun, Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune; 1977-09 to 1982-08) · W1J00 太阳系天体位置 | CDS I/334 `w1j00sol.dat` (Rafferty, Holdenried & Urban 2016) | 4383 rows, 307 kB | Processed: transit-circle readings reduced to apparent places of date, made consistent with Hipparcos. (i) The rotation to the equator and equinox of date (IAU 1976 precession, IAU 1980 nutation) was applied to the reference stars; we undo it, so it cancels (variant V1 bounds the case that USNO used IAU 2006/2000A). (ii) Annual aberration and light deflection of the reference stars were computed by USNO with an ephemeris Earth velocity; they reach the planets' places through the calibration, so we fit the aberration as a nuisance parameter (τ<sub>ab</sub>) whose value is never used; deflection is bounded by variant V3. (iii) Diurnal parallax and aberration were removed with the planet's ephemeris distance and Earth's radius (geocentric places): at most about 25″ for Mars at its closest, a function of 1/Δ that does not mimic the light-time signal; not modelled, bounded through V3 and V5. (iv) Limb and centre-of-light measurements were reduced to the centre with semi-diameters and phases computed from an ephemeris: variant V5 drops the single-limb observations, V3 adds free phase terms. Light-time, orbital motion and the planets' positions themselves are observed, not computed. None of these processing models is earned; none is about the force law, the light time or the masses, and each is either undone, fitted freely, or bounded by a variant. · 处理产品：子午环读数归算为当日视位置，并与依巴谷一致。(i) 转到当日赤道与春分点的旋转（IAU 1976 岁差、IAU 1980 章动）施加在参考星上，我们把它撤销，因此相互抵消（变体 V1 界定 USNO 若用了 IAU 2006/2000A 的情形）。(ii) 参考星的周年光行差与光线偏折由 USNO 用历表的地球速度算出，通过定标进入行星位置，所以我们把光行差作为冗余参数（nuisance parameter）τ<sub>ab</sub> 自由拟合，其值从不使用；偏折由变体 V3 界定。(iii) 周日视差与周日光行差用行星的历表距离与地球半径扣除（地心位置）：火星最近时至多约 25″，是 1/Δ 的函数，与光行时间的信号形状不同；不建模，由 V3、V5 界定。(iv) 测边缘与测光心的观测用历表算出的视半径与位相归算到中心：变体 V5 去掉单边缘观测，V3 加上自由的位相项。光行时间、轨道运动以及行星位置本身是观测到的，不是算出来的。这些处理模型都没有挣得；它们都与力的规律、光行时间或质量无关，而且每一个要么被撤销，要么被自由拟合，要么由变体界定。 |
| W2J00 solar-system places (Mars, Jupiter, Saturn, Uranus, Neptune; 1985-04 to 1996-02; Washington six-inch and Black Birch seven-inch) · W2J00 太阳系天体位置 | CDS I/334 `w2j00sol.dat` | 11 566 rows (5048 planets), 740 kB | As W1J00. · 同 W1J00。 |
| CMC solar-system places (Callisto, Ganymede, Titan, Iapetus, Oberon; S6b) · CMC 太阳系天体位置 | CDS I/256 `planet.dat.gz` (Carlsberg Meridian Catalogues 1–11) | 25 848 rows (moons 1436), 0.6 MB gzip | As W1J00 ("apparent geocentric, 1976 IAU reference system"); times in TT. The moon's place minus the planet's is formed against our own planet model from S2, not an ephemeris. · 同 W1J00（"当日视地心位置，IAU 1976 参考系统"）；时间为地球时。卫星位置减去行星位置时，行星用的是我们 S2 自己的模型，不是历表。 |
| UT1 − UTC, daily · 每日 UT1 − UTC | IERS EOP 20 C04 `eopc04.1962-now` | 23 710 rows, 5.2 MB | Earth rotation measured against stars and, from the 1980s, quasars (VLBI); K01 timekeeping, pipeline trust. Used only to turn UT1 into TT; variant V2 drops it. · 相对恒星、20 世纪 80 年代起相对类星体（甚长基线干涉 VLBI）测得的地球自转；K01 计时，信任管线。只用来把 UT1 换成 TT；变体 V2 不用它。 |
| Leap seconds · 闰秒 | IERS `Leap_Second.dat` | 2 kB | Clock bookkeeping (K01). · 时钟记录（K01）。 |
| Start values of the orbits · 轨道的初值 | Approximate J2000 mean elements (Standish, "Keplerian elements for approximate positions of the major planets", JPL SSD), typed into `s12_orbits.py` | 8 × 6 numbers | **Search start only** (AGENTS.md section 2): the start is perturbed by about 1000 times the final uncertainty and the result must not change (section 4.3). Masses, light time, aberration and frame rotation start at zero; q starts at 2. · **只作搜索起点**（AGENTS.md 第二条）：起点被扰动约为最终不确定度的 1000 倍，结果必须不变（第 4.3 节）。质量、光行时间、光行差与参考架转动从零开始；q 从 2 开始。 |
| Constant of gravitation G · 引力常数 G | CODATA 2022: 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻² | 1 number | **Cited, not recomputed**: torsion-balance raw data are not public in a form we can reduce; K03 (L). Only S5's mass and S6's masses in kg use it. · **引用、未复算**：扭秤（torsion balance）的原始数据没有以我们能归算的形式公开；K03（L）。只有 S5 的质量与 S6 以千克计的质量用到它。 |
| Speed of light · 光速 | SI defining constant, 299 792 458 m/s; K02 as earned in Z11 | 1 number | Definition. · 定义值。 |
| Comparison values (dialogue only) · 对照值（只用于对话层） | IAU 2012 B2 (AU); Park et al. 2021, AJ 161, 105 (DE440 GM☉); IAU 2009 system (Luzum et al. 2011, CeMDA 110, 293); Kovalevsky et al. 1997, A&A 323, 620 | — | Never inputs. · 从不作为输入。 |

Format checks before this pre-registration (log.md): record counts per object in all three catalogues, the byte layout of the first lines, and the first lines of the C04 file. No position was fitted or plotted.

本预注册之前的格式检查（log.md）：三个星表中每个天体的记录数、前几行的字节格式，以及 C04 文件的前几行。没有拟合或画出任何位置。

## 4. Method · 方法

### 4.1 The chain from Z11 · 从 Z11 出发的推理链

Z11 gave angles and clocks (K01), the finite and isotropic speed of light (K02), the star frame as a working reference (`z11.star_frame`, `H` there), and the sidereal year. This unit needs no number from Z11: the unit of length U is fixed by a convention (4.2), the kilometre scale comes from the light time (S4), and Z11's distance is used only as the comparison of 2.1.

Z11 给出了角度与时钟（K01）、有限且各向同性的光速（K02）、作为工作参照的恒星参考架（`z11.star_frame`，在那里是 `H`）以及恒星年。本单元不需要 Z11 的任何数字：长度单位 U 由一个约定确定（4.2），千米尺度来自光行时间（S4），Z11 的距离只用于第 2.1 节的对照。

### 4.2 The family of motions and the observation model · 运动的模型族与观测模型

Bodies: the Sun and eight bodies, Mercury, Venus, the Earth-Moon barycentre (EMB), Mars, Jupiter, Saturn, Uranus and Neptune, with positions r<sub>i</sub> relative to the Sun. Each body has a constant μ<sub>i</sub> ≥ 0 (written as the ratio μ<sub>i</sub>/μ☉), and the acceleration of body i is

天体：太阳与八个天体——水星、金星、地月质心（EMB）、火星、木星、土星、天王星、海王星，位置 r<sub>i</sub> 相对于太阳。每个天体有一个常数 μ<sub>i</sub> ≥ 0（写成比值 μ<sub>i</sub>/μ☉），天体 i 的加速度为

  r̈<sub>i</sub> = −(μ☉ + μ<sub>i</sub>) r<sub>i</sub> |r<sub>i</sub>|^−(q+1) + Σ_{j≠i} μ<sub>j</sub> [ (r<sub>j</sub> − r<sub>i</sub>) |r<sub>j</sub> − r<sub>i</sub>|^−(q+1) − r<sub>j</sub> |r<sub>j</sub>|^−(q+1) ],
the heliocentric form of pairwise attractions μ<sub>j</sub> d^−q (the last term is the Sun's own acceleration toward body j). One q for all pairs. Angles alone cannot fix a length, so the unit U is defined by the convention μ☉ = (2π/365.25)² U³ d⁻² (if q were exactly 2, a circular orbit of radius 1 U around the Sun alone would take 365.25 days); every reported length is a ratio to U, and kilometres come only from S4. Time is TT in days from t₀ = JD 2 446 800.5 (1987 January 23).

这是成对吸引 μ<sub>j</sub> d^−q 的日心形式（最后一项是太阳自身被天体 j 吸引的加速度）。所有成对作用用同一个 q。只用角度定不了长度，所以长度单位 U 由约定 μ☉ = (2π/365.25)² U³ d⁻² 定义（若 q 恰为 2，只绕太阳的半径 1 U 的圆轨道周期为 365.25 天）；报告的每个长度都是与 U 的比，千米只来自 S4。时间为 TT，从 t₀ = JD 2 446 800.5（1987 年 1 月 23 日）起以天计。

Integration: fixed-step eighth-order Runge–Kutta (the coefficients of Dormand–Prince 8(5,3)), step 1 day, forward and backward from t₀; positions between steps by quintic Hermite interpolation. On a two-body orbit of Mercury this reproduces Kepler's solution to 3 × 10⁻¹⁰ over 3400 days (section 4.8).

积分：定步长八阶龙格–库塔（Runge–Kutta）法（Dormand–Prince 8(5,3) 的系数），步长 1 天，从 t₀ 向前、向后积分；步与步之间用五次埃尔米特（Hermite）插值。对水星的二体轨道，在 3400 天内与开普勒解相差 3 × 10⁻¹⁰（第 4.8 节）。

The observer is the geocentre G(t) = EMB(t) + δ(t). The geocentre's offset from the barycentre, δ, is the Moon's pull, modelled with free amplitudes and frequencies found from the data (4.3): three-dimensional cosine and sine vectors at four frequencies, ω<sub>s</sub> (the month), ω<sub>d</sub> (a second month for the tilt of the Moon's path), ω<sub>s</sub> + ω<sub>a</sub> and ω<sub>s</sub> − ω<sub>a</sub> (the ellipse of the Moon's path); 24 amplitudes and 3 frequencies.

观测者在地心 G(t) = EMB(t) + δ(t)。地心相对于质心的偏移 δ 是月球的牵引，用自由的幅度与由数据找出的频率建模（4.3）：在四个频率上的三维余弦、正弦向量——ω<sub>s</sub>（一个月）、ω<sub>d</sub>（第二个"月"，对应月球路径的倾斜）、ω<sub>s</sub> + ω<sub>a</sub> 与 ω<sub>s</sub> − ω<sub>a</sub>（月球路径的椭圆）；共 24 个幅度与 3 个频率。

A place at time t is the direction from G(t) to the body at the retarded time t − τ |r<sub>b</sub>(t − τ…) − G(t)| (three iterations; τ, in days per U, is the light-time constant of S4; for the Sun r = 0). It is then displaced by the aberration nuisance term τ<sub>ab</sub> (V<sub>G</sub> − (u·V<sub>G</sub>) u), with V<sub>G</sub> the geocentre's velocity, and turned by the star frame's rotation ω (t − t₀), a free three-vector. Residuals are (α<sub>obs</sub> − α) cos δ and δ<sub>obs</sub> − δ in arcsec, minus a free constant offset per body, group and coordinate for the bodies with disks (Sun, Mercury, Venus, Mars, Jupiter, Saturn); Uranus and Neptune have none and anchor the frame. Groups: W1J00 (six-inch, Washington), W2J00 six-inch (Washington), W2J00 seven-inch (Black Birch). An observation that gives only one coordinate contributes only that one.

时刻 t 的位置是从 G(t) 指向天体在推迟时刻 t − τ |r<sub>b</sub>(t − τ…) − G(t)| 的方向（迭代三次；τ 以天/U 计，是 S4 的光行时间常数；太阳 r = 0）。然后加上光行差冗余项 τ<sub>ab</sub> (V<sub>G</sub> − (u·V<sub>G</sub>) u)（V<sub>G</sub> 为地心速度），再按恒星参考架的转动 ω (t − t₀) 旋转，ω 是一个自由的三维向量。残差为 (α<sub>obs</sub> − α) cos δ 与 δ<sub>obs</sub> − δ，以角秒计，再减去有圆面的天体（太阳、水星、金星、火星、木星、土星）每个天体、每组、每个坐标一个自由常数偏移；天王星与海王星没有偏移，作为参考架的锚。分组：W1J00（华盛顿六英寸）、W2J00 六英寸（华盛顿）、W2J00 七英寸（Black Birch）。只给出一个坐标的观测只贡献那一个。

Free parameters: 48 initial positions and velocities at t₀, q, 8 mass ratios, τ, τ<sub>ab</sub>, ω (3), the Moon (27), and the offsets (24). The light-time constant τ and the aberration term τ<sub>ab</sub> are separate parameters on purpose: the aberration in the places is put in by the reductions (section 3) and its value is never used; the light time is observed.

自由参数：t₀ 时刻的 48 个位置与速度、q、8 个质量比、τ、τ<sub>ab</sub>、ω（3 个）、月球项（27 个）以及偏移（24 个）。光行时间常数 τ 与光行差项 τ<sub>ab</sub> 有意分成两个参数：位置中的光行差是归算放进去的（第 3 节），它的值从不使用；光行时间是观测到的。

### 4.3 Fitting, start and uniqueness · 拟合、起点与唯一性

1. **Fit**: Levenberg–Marquardt on the weighted residuals; the Jacobian by forward differences, all parameters at once in one batched integration. Converged when χ² changes by less than 10⁻⁴ of itself; at most 40 iterations.
   **拟合**：对加权残差做列文伯格–马夸特（Levenberg–Marquardt）迭代；雅可比矩阵（Jacobian）用前向差分，所有参数在一次成批积分中同时计算。χ² 的相对变化小于 10⁻⁴ 即收敛；最多 40 次迭代。
2. **Start**: the approximate elements of section 3 (search start only), μ<sub>i</sub> = 0, τ = τ<sub>ab</sub> = 0, ω = 0, q = 2, offsets 0, Moon amplitudes 0. First fit without the Moon terms.
   **起点**：第 3 节的近似根数（只作搜索起点），μ<sub>i</sub> = 0，τ = τ<sub>ab</sub> = 0，ω = 0，q = 2，偏移为 0，月球幅度为 0。第一次拟合不带月球项。
3. **The Moon from the data**: with the orbits held, the frequency ω<sub>s</sub> is searched over periods 5–60 days on a grid of step 0.1/span in frequency, refitting the six amplitudes at each grid point by linear least squares; the minimum is taken if the next-lowest local minimum is higher by Δχ² ≥ 100 (else the run stops, frontier). Then ω<sub>d</sub> with its six amplitudes, over periods 0.9–1.1 times 2π/ω_s, and then ω<sub>a</sub> (the two terms ω<sub>s</sub> ± ω<sub>a</sub> together) over the same window; a term whose minimum is not unique by the same rule is left out and reported. Then everything is refined together.
   **由数据找月球**：固定轨道，在周期 5–60 天范围内、按频率步长 0.1/时间跨度的网格搜索 ω<sub>s</sub>，每个网格点用线性最小二乘重新拟合六个幅度；若次低的局部极小比最小值高 Δχ² ≥ 100，就取这个最小值（否则运行停止，记为边界）。然后在 2π/ω_s 的 0.9–1.1 倍周期范围内搜索 ω<sub>d</sub> 及其六个幅度，再在同一范围内搜索 ω<sub>a</sub>（ω<sub>s</sub> ± ω<sub>a</sub> 两项一起）；按同一规则不唯一的项不放进模型，并如实报告。然后所有参数一起细化。
4. **Uniqueness of the solution**: three more starts, with every initial position and velocity multiplied by (1 + 3 × 10⁻⁴ g), g standard normal (seeds 1, 2, 3; about 60″ in direction, a thousand times the expected final uncertainty) and q started at 2 ± 0.002 (+, −, +), each fitted through steps 1–3. Pass: at least two of the three reach a χ² within 0.1% of the primary's and agree with it in q, τ and every mass ratio to within 0.2σ, and none reaches a χ² lower by more than 0.1%. Otherwise the run stops (frontier).
   **解的唯一性**：另取三个起点，把每个初始位置与速度乘以 (1 + 3 × 10⁻⁴ g)，g 为标准正态（种子 1、2、3；方向上约 60″，是预期最终不确定度的一千倍），q 从 2 ± 0.002（+、−、+）开始，每个都走一遍第 1–3 步。通过条件：三个中至少两个的 χ² 与主拟合相差不超过 0.1%，并且 q、τ 与每个质量比与主拟合相差不超过 0.2σ；没有一个的 χ² 比主拟合低 0.1% 以上。否则运行停止（边界）。

### 4.4 Weights, clipping and stop rules · 权重、剔除与停止规则

Each group-body-coordinate set g has its own σ<sub>g</sub> = 1.4826 × median absolute residual. Residuals beyond 5σ_g are clipped; weights and clipping are re-estimated and the fit repeated until the clipped set does not change (at most five rounds). The run **stops** (all S2–S6 entries become measurement frontiers, with diagnostics reported) if: (a) more than 2% of all coordinates are clipped, or more than 5% in any set with at least 20 coordinates; (b) any such set has σ<sub>g</sub> > 1.5″; (c) the fit does not converge; (d) the Moon search or uniqueness of 4.3 fails.

每个"组—天体—坐标"集合 g 有自己的 σ<sub>g</sub> = 1.4826 × 残差绝对值的中位数。超过 5σ_g 的残差剔除；重新估计权重与剔除并重新拟合，直到被剔除的集合不再变化（最多五轮）。出现以下情况时运行**停止**（S2–S6 的所有条目都成为测量边界，并报告诊断）：(a) 被剔除的坐标超过全部的 2%，或在任何至少有 20 个坐标的集合中超过 5%；(b) 任何这样的集合 σ<sub>g</sub> > 1.5″；(c) 拟合不收敛；(d) 4.3 的月球搜索或唯一性检验不通过。

### 4.5 Intervals: σ, variants and floors · 区间：σ、变体与下限

σ of a parameter is its standard error from the weighted fit's covariance, multiplied by an inflation factor F for errors correlated in time: for each set g, residuals are averaged in 10-day bins, χ²<sub>bin</sub> = Σ<sub>b</sub> n<sub>b</sub> m<sub>b</sub>² / (σ<sub>g</sub>² N<sub>bins</sub>); F = max over sets with at least 10 bins of √max(1, χ²<sub>bin</sub>). The interval of every quantity x is x ± (5σ_x + δ<sub>x</sub>), where δ<sub>x</sub> is the largest |x<sub>V</sub> − x| over the variants below, each a complete refit started from the primary solution:

参数的 σ 是加权拟合协方差给出的标准误差，再乘以一个针对时间相关误差的放大因子 F：对每个集合 g，把残差按 10 天分箱平均，χ²<sub>bin</sub> = Σ<sub>b</sub> n<sub>b</sub> m<sub>b</sub>² / (σ<sub>g</sub>² N<sub>bins</sub>)；F 取所有至少有 10 个箱的集合中 √max(1, χ²<sub>bin</sub>) 的最大值。每个量 x 的区间为 x ±（5σ_x + δ<sub>x</sub>），δ<sub>x</sub> 是下列各变体中 |x<sub>V</sub> − x| 的最大值，每个变体都是从主解出发的完整重拟合：

| Variant · 变体 | What it changes · 改动 | Bounds · 界定什么 |
|---|---|---|
| V0 | step 0.5 day · 步长 0.5 天 | numerical integration · 数值积分 |
| V1 | undo IAU 2006/2000A instead of IAU 1976/1980 · 撤销 IAU 2006/2000A 而不是 IAU 1976/1980 | which precession-nutation USNO used · USNO 用了哪种岁差章动 |
| V2 | UT1 as the time argument (no ΔT) · 以 UT1 为时间（不加 ΔT） | the time scale · 时间尺度 |
| V3 | free phase term per disk planet (displacement toward the Sun's direction, ∝ (1 − cos i)/Δ) and one common term ∝ cot(E/2) along the direction from the Sun · 每颗有圆面的行星一个自由位相项（朝太阳方向的位移，∝ (1 − cos i)/Δ），以及一个共同项 ∝ cot(E/2)，沿背离太阳的方向 | disk reductions, deflection · 圆面归算、偏折 |
| V4 | no per-body offsets (only the Sun's) · 去掉每个天体的偏移（只保留太阳的） | the offsets themselves · 偏移本身 |
| V5 | drop single-limb Venus (P, F, N, S) and Saturn ring (R) observations · 去掉金星的单边缘观测（P、F、N、S）与土星光环观测（R） | semi-diameter reductions · 视半径归算 |
| V6 | add Ceres, Pallas and Vesta as massive bodies with free constants, fitted to their own W1J00/W2J00 places · 把谷神星、智神星、灶神星作为有质量的天体加入，常数自由，并用它们自己的 W1J00/W2J00 位置拟合 | the asteroids' pull · 小行星的牵引 |
| V7 | clip at 4σ_g instead of 5σ_g · 按 4σ_g 而不是 5σ_g 剔除 | the clipping rule · 剔除规则 |

δ<sub>x</sub> and the variant that sets it are reported for every quantity. The variants do not change the stop rules: a variant that fails 4.4 (a)–(c) is reported and its δ is taken as infinite, which makes every interval unbounded and the entries measurement frontiers.

每个量都报告 δ<sub>x</sub> 以及决定它的那个变体。变体不改变停止规则：某个变体不满足 4.4 的 (a)–(c) 时如实报告，它的 δ 取无穷大，这使所有区间无界，条目成为测量边界。

### 4.6 From the fit to the entries · 由拟合到条目

- **S2**: q_lo, q_hi from 4.5. Ω_max = the largest over the three axes of max(|ω<sub>lo</sub>|, |ω<sub>hi</sub>|), in arcsec per year.
  **S2**：q_lo、q_hi 由 4.5 得出。Ω_max = 三个轴中 max(|ω<sub>lo</sub>|, |ω<sub>hi</sub>|) 的最大值，以角秒/年计。
- **S3**: from the fitted EMB path sampled daily over 1977-09 to 1996-02: the ellipse with the Sun at a focus that best fits the path in the least-squares sense (five parameters plus the plane); D_max = the largest distance of the path from it, in U, converted to km with the upper end of AU; ε_area = (max − min)/mean of the areal rate |r × v|; a<sub>E</sub> = (r<sub>max</sub> + r<sub>min</sub>)/2 and e<sub>E</sub> = (r<sub>max</sub> − r<sub>min</sub>)/(r<sub>max</sub> + r<sub>min</sub>) with r<sub>max</sub>, r<sub>min</sub> the mean over years of each year's largest and smallest Sun-EMB distance. Intervals: value ± (5σ + δ) with σ by propagating the covariance through these functions (finite differences over the parameters) and δ over the variants.
  **S3**：在 1977-09 至 1996-02 期间逐日取样拟合出的 EMB 路径：以最小二乘意义最贴合路径、太阳位于焦点的椭圆（五个参数加上轨道平面）；D_max = 路径与它的最大距离，以 U 计，用 AU 的上端换算为千米；ε_area = 面积速率 |r × v| 的（最大 − 最小）/平均；a<sub>E</sub> = (r<sub>max</sub> + r<sub>min</sub>)/2，e<sub>E</sub> = (r<sub>max</sub> − r<sub>min</sub>)/(r<sub>max</sub> + r<sub>min</sub>)，其中 r<sub>max</sub>、r<sub>min</sub> 为每年最大与最小日–EMB 距离在各年上的平均。区间：值 ±（5σ + δ），σ 通过这些函数传播协方差（对参数做有限差分），δ 取各变体。
- **S4**: T = τ a<sub>E</sub> × 86 400 s; interval from τ's and a<sub>E</sub>'s intervals (monotone). AU = c T.
  **S4**：T = τ a<sub>E</sub> × 86 400 s；区间由 τ 与 a<sub>E</sub> 的区间得出（单调）。AU = c T。
- **S5**: GM☉ = μ☉ a<sub>E</sub>^(2−q) (AU_km/a_E)³ / 86 400² km³ s⁻², at the least favourable ends of AU, a<sub>E</sub> and q. M☉ = GM☉/G with G at CODATA 2022 ± 5σ.
  **S5**：GM☉ = μ☉ a<sub>E</sub>^(2−q) (AU_km/a_E)³ / 86 400² km³ s⁻²，取 AU、a<sub>E</sub> 与 q 的最不利端。M☉ = GM☉/G，G 取 CODATA 2022 ± 5σ。
- **S6 (a)**: μ<sub>i</sub>/μ☉ intervals from 4.5. **(b)**: for each moon, observations within the span of the S2 fit, their places undone to the star frame as in S1, minus the planet's place from the S2 solution at the same retarded time (so the planet's light time and the aberration term cancel to first order); the offset fitted by a Kepler ellipse about the planet with free elements, free constant μ<sub>p</sub> of the planet, free linear drifts of the pericentre and node, and a free constant offset per coordinate; weights, clipping and stop rules as in 4.4 per moon. μ<sub>p</sub>/μ☉ for each moon is value ± (5σ + δ), δ being the largest change when the planet comes from each S2 variant instead of the primary, plus 10⁻⁴ of itself for the moon's own mass and the planet's flattening (Ganymede, the heaviest moon, is 7.8 × 10⁻⁵ of Jupiter; the flattening's effect on the mean motion is (3/2) J₂ (R/a)² ≈ 3 × 10⁻⁵ for Callisto: cited sizes for the floor only, dialogue-level). A planet's route-(b) interval is the intersection of its moons' intervals; if empty, route (b) for that planet is a measurement frontier. Masses in kg = (μ<sub>p</sub>/μ☉) M☉ at the least favourable ends.
  **S6 (a)**：μ<sub>i</sub>/μ☉ 的区间由 4.5 得出。**(b)**：对每颗卫星，取 S2 拟合时间范围内的观测，像 S1 一样把位置撤销到恒星参考架，减去 S2 解中行星在同一推迟时刻的位置（这样行星的光行时间与光行差项在一阶上抵消）；偏移用绕行星的开普勒椭圆拟合，根数自由、行星常数 μ<sub>p</sub> 自由、近心点与交点的线性漂移自由，每个坐标一个自由常数偏移；权重、剔除与停止规则按 4.4 对每颗卫星分别执行。每颗卫星的 μ<sub>p</sub>/μ☉ 为值 ±（5σ + δ），δ 是行星改由各个 S2 变体给出时的最大变化，再加上自身的 10⁻⁴，代表卫星自身质量与行星扁率（木卫三是最重的卫星，为木星的 7.8 × 10⁻⁵；扁率对木卫四平均运动的影响为 (3/2) J₂ (R/a)² ≈ 3 × 10⁻⁵：这些量级只用来定下限，属于对话层）。一颗行星路线 (b) 的区间是它各卫星区间的交集；交集为空时，该行星的路线 (b) 为测量边界。以千克计的质量 = (μ<sub>p</sub>/μ☉) M☉，取最不利端。
- **Cross-check of S6**: for Jupiter, Saturn and Uranus, routes (a) and (b) must overlap; if not, both are reported and that planet's mass becomes a measurement frontier until the cause is known.
  **S6 的交叉检验**：木星、土星、天王星的路线 (a) 与 (b) 必须重叠；不重叠时两者都报告，在原因查明之前该行星的质量成为测量边界。

### 4.7 Ledger and Lean · 账本与 Lean

Every certain entry has a Lean module in `ledger/` in the form of Z11's (fixed blocks of `_template_ledger`; premises `OBS`/`LAW`/`DER`/`MATH`, numbers bound to `results/` by `NUM[...]`); the arithmetic is done in Python and checked by `test_conclusions.py`. Inputs: `O` for the catalogue places (pipeline trust of the reductions, with the audit of section 3) and for C04; `L` K02 for the light time (one finite speed of light along every path) and the SI value of c; `L` K03 for G; `M` for the fit and integration; `DER` for later steps. `z12.law_beyond` carries an `H` input and is an inference frontier.

每个确定条目在 `ledger/` 中有一个 Lean 模块，形式与 Z11 相同（`_template_ledger` 的固定代码块；前提为 `OBS`/`LAW`/`DER`/`MATH`，数字通过 `NUM[...]` 绑定到 `results/`）；算术在 Python 中完成，由 `test_conclusions.py` 检查。输入：星表位置（信任各项归算，附第 3 节的审计）与 C04 为 `O`；光行时间（每条路径上同一个有限光速）与 c 的 SI 值为 `L` K02；G 为 `L` K03；拟合与积分为 `M`；后面的步骤用 `DER`。`z12.law_beyond` 带一个 `H` 输入，是推理边界。

### 4.8 Checks · 核查

- **Known answer (done before this pre-registration)**: observations simulated at the real times and bodies from approximate elements and standard mass ratios, with Gaussian noise of 0.25″ and a circular Moon term, fitted from a perturbed start (positions and velocities ×(1 + 10⁻⁴ g), masses ×1.05, light time ×1.03): every parameter recovered within 0.6σ; σ(q) = 2.0 × 10⁻⁷, σ(τ)/τ = 0.6%, σ of Jupiter's and Saturn's mass ratios 0.07% and 0.05%; with the frame rotation free, σ(ω) = 6, 27 and 62 mas per year about x, y and z, and σ(q) unchanged. The run repeats this test at the end with the fitted parameters as the truth and the fitted σ<sub>g</sub> as noise, and reports the pulls (|pull| > 5 for q, τ or a mass flags the fit).
  **已知答案（本预注册之前已做）**：在真实的观测时刻与天体上，由近似根数与标准质量比模拟观测，加 0.25″ 高斯噪声与一个圆形的月球项，从扰动过的起点（位置与速度 ×(1 + 10⁻⁴ g)，质量 ×1.05，光行时间 ×1.03）拟合：每个参数都在 0.6σ 以内恢复；σ(q) = 2.0 × 10⁻⁷，σ(τ)/τ = 0.6%，木星与土星质量比的 σ 为 0.07% 与 0.05%；参考架转动自由时，绕 x、y、z 的 σ(ω) 为每年 6、27、62 mas，σ(q) 不变。运行最后以拟合出的参数为真值、拟合出的 σ<sub>g</sub> 为噪声重复这项检验并报告拉偏（pull）（q、τ 或某个质量的 |pull| > 5 时标记拟合）。
- **Residuals plotted**: residuals against time and against the Earth-planet distance for every body (S2, S4), so that the light-time signal and any leftover pattern are visible.
  **画出残差**：每个天体的残差对时间、对地球与行星距离的图（S2、S4），使光行时间的信号与任何剩余的样式都看得见。
- **Comparisons**: 2.1 (Z11's distance), 2.4 (dialogue), 2.5 (exploration).
  **对照**：2.1（Z11 的距离）、2.4（对话层）、2.5（探索层）。

### 4.9 Amendment 1 (2026-12-25, before the official run): epoch offsets of the W2J00 groups · 修订 1（2026-12-25，正式运行之前）：W2J00 各组的历元偏移

Written after a development run and before the official run; the pre-registered configuration is still run and reported as written.

在一次开发运行之后、正式运行之前写下；预注册的配置仍按原样运行并报告。

- **What the development run showed.** After a code error was fixed (log.md, the double-counted indirect term), the primary configuration of 4.2–4.4 passed every gate except (b): the Black Birch seven-inch set of Mars right ascensions has σ<sub>g</sub> = 2.62″ (limit 1.5″). Its residuals follow Mars's apparent rate on the sky: positive near opposition, when Mars moves backward, negative far from it. A single time offset fitted to each Black Birch set gives −151 to −164 s for Mars (RA and Dec), Jupiter (RA) and Saturn (RA), and brings Mars's RA scatter to 0.44″; the Washington six-inch sets give offsets within ±60 s that do not reduce their scatter. The light-time constant τ, also a delay, came out about 5% below what the IAU astronomical unit implies (a dialogue-level comparison, noted only because a time offset and a light delay are correlated).
  **开发运行显示了什么。** 修正一个代码错误之后（见 log.md：间接项算了两次），4.2–4.4 的主配置通过了除 (b) 以外的所有检验：Black Birch 七英寸的火星赤经集合 σ<sub>g</sub> = 2.62″（上限 1.5″）。它的残差跟随火星在天空中的视运动速率：在火星逆行的冲日附近为正，远离冲日时为负。对每个 Black Birch 集合拟合一个时间偏移，火星（赤经与赤纬）、木星（赤经）、土星（赤经）都得到 −151 到 −164 s，火星赤经的离散降到 0.44″；华盛顿六英寸的集合给出 ±60 s 以内、不能减小离散的偏移。光行时间常数 τ 也是一种延迟，它比 IAU 天文单位所隐含的值低约 5%（这是对话层的对照，写在这里只因为时间偏移与光的延迟相关）。
- **The change.** One free epoch offset Δt<sub>g</sub> per W2J00 group, for the Washington six-inch (W6) and the Black Birch seven-inch (B7), added to the catalogue epoch of every place of that group (both coordinates, all bodies). W1J00 is the time reference: an offset common to all groups is the same as moving the epoch t₀ of the orbits and cannot be fitted. Nothing else changes: the same gates (4.4), uniqueness test (4.3), variants and intervals (4.5); Δt<sub>g</sub> start at 0. We do not assume what caused the offset; Δt<sub>B7</sub> is reported with its interval.
  **改动。** 每个 W2J00 组加一个自由的历元偏移 Δt<sub>g</sub>：华盛顿六英寸（W6）与 Black Birch 七英寸（B7），加到该组每个位置的星表历元上（两个坐标、所有天体）。W1J00 是时间参照：所有组共同的偏移等于移动轨道的历元 t₀，无法拟合。其余都不变：同样的检验（4.4）、唯一性检验（4.3）、变体与区间（4.5）；Δt<sub>g</sub> 从 0 开始。我们不假定偏移的原因；Δt<sub>B7</sub> 连同区间一并报告。
- **Reporting.** The official run fits both configurations from the same start. The pre-registered one is reported in section 5 with its gates; if it stops, that is stated, and the entries come from the amended configuration only if it passes every gate, each statement naming amendment 1. If the amended configuration also stops, every S2–S6 entry is a measurement frontier.
  **报告方式。** 正式运行从同一个起点拟合两种配置。预注册的配置及其检验结果在第 5 节报告；若它停止，如实写明；条目只有在修订后的配置通过全部检验时才取自修订配置，每条陈述都注明修订 1。若修订后的配置也停止，S2–S6 的所有条目都是测量边界。
- **Start values of the minor planets (disclosure).** Variant V6 and exploration X1 need start states of Ceres, Pallas, Vesta and ten other minor planets; they are taken from JPL Horizons at t₀ as **search starts only** (the same role as the planets' approximate elements in section 3), and each body is first fitted alone to its own places. They were omitted from the table of section 3.
  **小行星的起始值（披露）。** 变体 V6 与探索 X1 需要谷神星、智神星、灶神星及另外十颗小行星的起始状态；取自 JPL Horizons 在 t₀ 的状态，**只作搜索起点**（与第 3 节中行星近似根数的作用相同），每个天体先单独拟合自己的位置。第 3 节的表中漏列了这一项。

### 4.10 Amendment 2 (2026-12-26, after the official run): the laboratory G is an extrapolation; exploration X3 · 修订 2（2026-12-26，正式运行之后）：实验室的 G 是外推；探索 X3

Written after the entries were known. It changes no fit and no stated interval; it changes the kind of one entry and adds one exploration.

在条目已知之后写下。它不改任何拟合、任何陈述的区间；它改变一个条目的种类，并增加一项探索。

- **(a) `z12.sun_mass` becomes an inference frontier.** S5 pre-registered the Sun's mass as certain, with G cited as a laboratory law (K03, L). But G is measured between masses of a few kilograms, and every orbit in this study, a planet's about the Sun or a moon's about its planet, measures only the product G M, never G and M apart. Using the laboratory G for the Sun therefore carries a law outside its tested domain, by some thirty powers of ten in mass, and nothing in these data checks that step: by the framework's own classes it is E, the same kind of step as K04 makes when it uses laboratory half-lives over billions of years. The statement and its interval (1.41177–2.12569 × 10³⁰ kg) are kept; the entry's inputs now name the extrapolation, and its Lean module proves that the conclusion does not follow without it (`certain_insufficient`). S6 keeps the mass ratios, which need no G, as certain; the masses in kg move into the statement of `z12.sun_mass`. K03 in `framework.yaml` now lists classes L and E. `z12.sun_gm` is unchanged and stays certain: it uses no G.
  **(a) `z12.sun_mass` 改为推理边界。** S5 预注册时把太阳质量列为确定，G 作为实验室定律引用（K03，L）。但 G 是在几千克的质量之间测得的，而本研究中的每一条轨道，无论行星绕太阳还是卫星绕行星，测到的都只是乘积 G M，从来不能把 G 和 M 分开。所以把实验室的 G 用于太阳，是把一条定律带到它检验过的范围之外，在质量上跨过大约三十个数量级，而这些数据里没有任何东西检验这一步：按总纲自己的类别，它是 E，与 K04 把实验室半衰期用到数十亿年上的那一步同类。陈述与区间（1.41177–2.12569 × 10³⁰ kg）保留；条目的输入现在写出这个外推，它的 Lean 模块证明没有它结论推不出来（`certain_insufficient`）。S6 保留不需要 G 的质量比，仍为确定；以千克计的质量移入 `z12.sun_mass` 的陈述。`framework.yaml` 中 K03 的类别改为 L 与 E。`z12.sun_gm` 不变，仍为确定：它不用 G。
- **(b) Exploration X3 · one power inside and outside.** S2 fits one power q for every pair of bodies. X3 lets the pulls on the four outer planets (Jupiter, Saturn, Uranus, Neptune) have their own power q + dq_out, with everything else as in the amended primary fit, started from it; it reports dq_out ± σ and whether |dq_out| < 5σ. Reported only: no entry, and q of S2 is unchanged whatever X3 gives.
  **(b) 探索 X3 · 内外是同一个幂次吗。** S2 对每一对天体拟合同一个幂次 q。X3 让四颗外行星（木星、土星、天王星、海王星）所受的拉力有自己的幂次 q + dq_out，其余与修订后的主拟合相同，并从它出发；报告 dq_out ± σ，以及 |dq_out| 是否小于 5σ。只报告：没有条目，无论 X3 得到什么，S2 的 q 都不变。

## 5. Results · 结果

Official run 2026-12-25 with amendment 1 (section 4.9: one free epoch offset per W2J00 group) ([web page](web/index.html); numbers in `results/orbits.json`, `results/exploration.json`, `results/dialogue.json`; ledger in `results/ledger.json`). Both configurations were fitted from the same data in the same run. Rerun 2026-12-26 with amendment 2 (4.10): every fit and every stated interval reproduced exactly; only the kind of `z12.sun_mass` and the new X3 changed.

2026-12-25 正式运行，含修订 1（第 4.9 节：每个 W2J00 组一个自由的历元偏移）（[网页](web/index.html)；数值见 `results/orbits.json`、`results/exploration.json`、`results/dialogue.json`；账本见 `results/ledger.json`）。两种配置在同一次运行中、用同样的数据拟合。2026-12-26 按修订 2（4.10）重跑：每个拟合、每个陈述的区间都完全复现；改变的只有 `z12.sun_mass` 的种类与新增的 X3。

- **The pre-registered configuration converges but stops at gate (b)** (section 4.4: no group-body-coordinate set may have σ<sub>g</sub>, its scatter 1.4826 × median |residual|, above 1.5″): the Black Birch seven-inch set of Mars right ascensions has σ<sub>g</sub> = 2.62″, above the 1.5″ limit; every other set passes. As fixed in 4.9, it yields no entries. Its values, for the record: q (power of the distance) = 1.99999979, τ (light time per U, in days) = 0.0054683.
  **预注册配置收敛，但停在检验 (b)**（第 4.4 节：任何“组—天体—坐标”集合的 σ<sub>g</sub>，即 1.4826 × 残差绝对值的中位数，不得超过 1.5″）：Black Birch 七英寸火星赤经集合 σ<sub>g</sub> = 2.62″，超过 1.5″ 的上限；其他集合全部通过。按 4.9 的规定，它不给出任何条目。作为记录，它的值为：q（距离的幂次）= 1.99999979，τ（每 U 的光行时间，以天计）= 0.0054683。
- **The amended configuration passes every gate**: 8251 observations, 15 804 coordinates, 102 free parameters; χ² = 18 176; 0.03% of coordinates clipped (limit 2%); largest set σ<sub>g</sub> 0.88″, W1J00 Venus declinations (limit 1.5″); inflation F = 1.476 (4.5: the factor on every σ for errors correlated in time). Epoch offsets (Δt<sub>g</sub> of 4.9, for the Washington six-inch group W6 and the Black Birch seven-inch group B7): dt(W6) = +0.00045 ± 0.00006 d (+39 s), dt(B7) = −0.00140 ± 0.00008 d (−121 s). Uniqueness: three further starts (starting q, q₀ = 2.002, 1.998, 2.002) reach χ² within 1 × 10⁻⁶ of the primary and every parameter within 0.12σ. Moon terms: sidereal and draconic months found uniquely (27.3172 d and 27.2116 d); the anomalistic month is not unique and, as pre-registered, is not used. Known-answer test: largest pull 1.35 (limit 5).
  **修订配置通过全部检验**：8251 次观测，15 804 个坐标，102 个自由参数；χ² = 18 176；剔除 0.03% 的坐标（上限 2%）；最大的集合 σ<sub>g</sub> 为 0.88″，W1J00 金星赤纬（上限 1.5″）；膨胀因子 F = 1.476（4.5：针对时间相关误差乘在每个 σ 上的因子）。历元偏移（4.9 的 Δt<sub>g</sub>，华盛顿六英寸组 W6 与 Black Birch 七英寸组 B7）：dt(W6) = +0.00045 ± 0.00006 天（+39 秒），dt(B7) = −0.00140 ± 0.00008 天（−121 秒）。唯一性：另外三个起点（q 的起始值 q₀ = 2.002、1.998、2.002）到达的 χ² 与主解相差不到 1 × 10⁻⁶，每个参数相差不到 0.12σ。月球项：恒星月与交点月唯一地找到（27.3172 天与 27.2116 天）；近点月不唯一，按预注册不用。已知答案检验：最大偏差 1.35（上限 5）。
- **Span of the data.** W1J00 and W2J00 run to 1996-02, as section 3 says, but the W2J00 rows after 1995-10-21 are minor planets only. The Sun and planet places in the fit run from 1977-09-30 to 1995-10-21, so the results are stated for 1977–1995, and the EMB path of S3 is sampled over 1977-10-01 to 1995-10-21 (the whole days inside the fit's span; 4.6 named 1977-09 to 1996-02, the catalogue span).
  **数据的时间范围。** 如第 3 节所说，W1J00 与 W2J00 延续到 1996-02，但 W2J00 在 1995-10-21 之后的行全是小行星。拟合中的太阳与行星位置从 1977-09-30 到 1995-10-21，因此结果按 1977–1995 陈述；S3 的地月质心路径在 1977-10-01 至 1995-10-21 取样（拟合时间范围内的整天；4.6 写的 1977-09 至 1996-02 是星表的时间范围）。
- **All eight variants converge and pass the gates.** The largest shifts (every shift of 4σ or more, plus the one that sets q's δ): V5 (no single-limb observations) moves Mercury's mass ratio by +11.6σ (Mercury's interval contains zero and is not stated) and τ by −4.1σ; V6 (Ceres, Pallas and Vesta as massive bodies) moves the mass ratios of Mars by +7.2σ, of the Earth–Moon pair by −5.6σ and of Neptune by +4.1σ, and the frame rotation about z by +5.6σ and about y by −5.2σ; V4 (offsets for the Sun only) moves q by −1.4σ (each shift in units of that quantity's own σ; the full list is the variant_shifts table of the open dataset). These shifts set δ, the largest variant shift added to 5σ in every interval (4.5), and so most of the widths below.
  **八个变体全部收敛并通过检验。** 最大的移动（所有不小于 4σ 的移动，以及决定 q 的 δ 的那一个）：V5（去掉单边缘观测）使水星质量比移动 +11.6σ（水星的区间包含零，不陈述）、τ 移动 −4.1σ；V6（谷神星、智神星、灶神星作为有质量的天体）使火星质量比移动 +7.2σ、地月质量比移动 −5.6σ、海王星质量比移动 +4.1σ，绕 z 轴的参考架转动移动 +5.6σ、绕 y 轴移动 −5.2σ；V4（只给太阳偏移）使 q 移动 −1.4σ（每个移动都以该量自己的 σ 为单位；完整列表见公开数据集的 variant_shifts 表）。这些移动决定了 δ（4.5：每个区间在 5σ 之外再加上的最大变体移动），从而决定了下表大部分区间的宽度。

| Quantity · 量 | Value · 值 |
|---|---|
| **q, the power of the distance in the pull (5σ + δ) · 引力中距离的幂次 q（5σ + δ）** | **1.99999896–2.00000104** (q = 1.9999999992, σ = 1.6 × 10⁻⁷, δ = 2.2 × 10⁻⁷ from V4) |
| rms residual by body · 各天体的残差均方根 | Sun 0.71″, Mercury 0.76″, Venus 0.88″, Mars 0.41″, Jupiter 0.34″, Saturn 0.36″, Uranus 0.31″, Neptune 0.31″ · 太阳、水星、金星、火星、木星、土星、天王星、海王星 |
| **rotation of the star frame · 恒星参考架的转动** | **below 0.527″ per year about any axis · 绕任何轴每年小于 0.527″** (0.49″ about each equatorial axis separately; largest about z: −0.168 ± 0.031″/yr, δ from V6 · 绕每个赤道坐标轴分别小于 0.49″；绕 z 轴最大） |
| **Earth's orbit (EMB), 1977–1995 · 地球轨道（地月质心）** | **within 7820 km of one ellipse with the Sun at a focus; areal rate constant to 2.51 × 10⁻⁵; a<sub>E</sub> = 1.00001299–1.00001383 U; e<sub>E</sub> = 0.016711–0.016713 · 与一个以太阳为焦点的椭圆相差不超过 7820 km；面积速度恒定到 2.51 × 10⁻⁵；a<sub>E</sub> = 1.00001299–1.00001383 U；e<sub>E</sub> = 0.016711–0.016713** (a<sub>E</sub> semi-major axis, e<sub>E</sub> eccentricity; U is the fit's unit of length, fixed by μ☉ = (2π/365.25)² U³ d⁻², 4.2 · a<sub>E</sub> 为半长轴，e<sub>E</sub> 为偏心率；U 是拟合的长度单位，由 μ☉ = (2π/365.25)² U³ d⁻² 定义，见 4.2) |
| **light time across a<sub>E</sub> · 光走过 a<sub>E</sub> 的时间** | **445.186–510.215 s** (τ = 0.005529 d per U, σ = 4.2 × 10⁻⁵, δ = 1.7 × 10⁻⁴ from V5; τ interval 0.00515255–0.00590518 d per U. T = τ × a<sub>E</sub> × 86 400 s per day: 0.00515255 × 1.00001299 × 86 400 = 445.186 s; 0.00590518 × 1.00001383 × 86 400 = 510.215 s · τ 区间 0.00515255–0.00590518 天/U；T = τ × a<sub>E</sub> × 86 400 秒/天，计算同左) |
| **astronomical unit · 天文单位** | **133 463 438–152 958 584 km** (AU = c T, c = 299 792.458 km/s: 299 792.458 × 445.1861 = 133 463 438 km; 299 792.458 × 510.2149 = 152 958 584 km · 天文单位 = c T，计算同左) |
| **GM of the Sun · 太阳的 GM** | **9.423684 × 10¹⁰–1.418589 × 10¹¹ km³ s⁻²** (GM = acceleration at a<sub>E</sub> × a<sub>E</sub>² = μ☉ a<sub>E</sub>^(−q) × a<sub>E</sub>² = μ☉ a<sub>E</sub>^(2−q) U³ d⁻², with μ☉ = (2π/365.25)² = 2.959234 × 10⁻⁴; 1 U = AU / a<sub>E</sub> km and 1 d = 86 400 s. a<sub>E</sub>^(2−q) differs from 1 by less than 10⁻¹⁰. Lower end: 2.959234 × 10⁻⁴ × (133 463 438 / 1.00001383)³ ÷ 86 400² = 9.423684 × 10¹⁰; upper end: 2.959234 × 10⁻⁴ × (152 958 584 / 1.00001299)³ ÷ 86 400² = 1.418589 × 10¹¹. GM ∝ AU³, so the ratio of the ends, 152.96 / 133.46 = 1.146, becomes 1.146³ = 1.505 · GM = a<sub>E</sub> 处的加速度 × a<sub>E</sub>²，计算同左) |
| mass of the Sun, if the laboratory G holds for it (inference frontier, amendment 2) · 太阳质量，若实验室的 G 对它成立（推理边界，修订 2） | **1.41177 × 10³⁰–2.12569 × 10³⁰ kg** (M = GM / G, km³ → m³ × 10⁹, G at CODATA ± 5σ: 9.423684 × 10¹⁹ ÷ 6.67505 × 10⁻¹¹ = 1.41177 × 10³⁰ kg; 1.418589 × 10²⁰ ÷ 6.67355 × 10⁻¹¹ = 2.12569 × 10³⁰ kg · 计算同左) |
| comparison with Z11 · 与 Z11 对照 | the semi-minor axis a√(1 − e<sub>E</sub>²), 133.44–152.94 million km (133.4634 × √(1 − 0.016713²) = 133.4448; 152.9586 × √(1 − 0.016711²) = 152.9372), lies inside Z11's 107.4–185.1 · 半短轴 a√(1 − e<sub>E</sub>²) 133.44–152.94 百万千米（计算同左），在 Z11 的 107.4–185.1 之内 |

**Planet masses (z12.planet_masses), ratio to the Sun · 行星质量（z12.planet_masses），与太阳之比**

| Planet · 行星 | Route (a): mutual pulls · 路线 (a)：相互的拉力 | Route (b): moons · 路线 (b)：卫星 | Mass (kg), if G holds (frontier) · 质量（kg），若 G 成立（边界） |
|---|---|---|---|
| Venus · 金星 | 2.3891–2.5235 × 10⁻⁶ | – | 3.372–5.365 × 10²⁴ |
| Earth + Moon · 地球 + 月球 | 2.9968–3.1797 × 10⁻⁶ | – | 4.230–6.759 × 10²⁴ |
| Mars · 火星 | 1.2902–3.7017 × 10⁻⁷ | – | 1.821–7.869 × 10²³ |
| Jupiter · 木星 | 9.5103–9.5660 × 10⁻⁴ | 9.53861–9.55182 × 10⁻⁴ (Callisto ∩ Ganymede · 木卫四 ∩ 木卫三) | 1.342–2.034 × 10²⁷ |
| Saturn · 土星 | 2.8538–2.8634 × 10⁻⁴ | 2.85518–2.86052 × 10⁻⁴ (Titan ∩ Iapetus · 土卫六 ∩ 土卫八) | 4.028–6.087 × 10²⁶ |
| Uranus · 天王星 | 3.8508–5.6056 × 10⁻⁵ | 4.19667–4.54028 × 10⁻⁵ (Oberon · 天卫四) | 5.436–11.92 × 10²⁵ |
| Neptune · 海王星 | 1.9294–6.6687 × 10⁻⁵ | – | 2.723–14.18 × 10²⁵ |

Mercury's route (a) interval contains zero and is not stated. The two routes overlap for Jupiter, Saturn and Uranus. The moons' fits have residuals of 0.19–0.31″ (CMC places within the arc of the fit); their σ is inflated for time-correlated errors as in 4.5 (inflation factor F = 1.11–1.35 per moon), after the referee's finding (section 6).

水星的路线 (a) 区间包含零，不作陈述。木星、土星、天王星的两条路线相互重叠。卫星拟合的残差为 0.19–0.31″（拟合弧段内的 CMC 位置）；按审稿意见（第 6 节），它们的 σ 像 4.5 一样针对时间相关误差放大（每颗卫星的放大因子 F = 1.11–1.35）。

- **Ledger.** Seven certain entries, each with a Lean module: `z12.gravity_index`, `z12.star_frame`, `z12.earth_orbit`, `z12.light_time`, `z12.au_km`, `z12.sun_gm`, `z12.planet_masses` (mass ratios). `z12.sun_mass` (the Sun's and planets' masses in kg) is an inference frontier (E: the laboratory G applied to the Sun; amendment 2), with a Lean module that shows the E premise is needed. `z12.law_beyond` (the same law beyond Neptune and outside the Solar System) is an inference frontier (H); `z12.index_precision` (q narrower than stated) is a measurement frontier. The `NUM` bindings hold against the results, and every module builds with `lake build --wfail` (`tests/test_lean_ledger.py`). The steps from the fit to the scale are also in the argument spine, `spine/Spine/Z12.lean` (wiki section 15.1).
  **账本。** 七个确定条目，各有一个 Lean 模块：`z12.gravity_index`、`z12.star_frame`、`z12.earth_orbit`、`z12.light_time`、`z12.au_km`、`z12.sun_gm`、`z12.planet_masses`（质量比）。`z12.sun_mass`（太阳与行星以千克计的质量）是推理边界（E：把实验室的 G 用于太阳；修订 2），它的 Lean 模块说明那个 E 前提是必需的。`z12.law_beyond`（同一定律在海王星以外与太阳系之外成立）是推理边界（H）；`z12.index_precision`（q 比所述更窄）是测量边界。`NUM` 绑定对结果成立，每个模块都能用 `lake build --wfail` 构建（`tests/test_lean_ledger.py`）。从拟合到尺度的各步也写在论证主线 `spine/Spine/Z12.lean` 中（wiki 第 15.1 节）。
- **The aberration nuisance τ<sub>ab</sub>** came out 0.0057727 ± 0.0000078 d per U, within 0.4σ of the value the IAU astronomical unit implies (0.0057755). This is expected and is not a measurement: USNO put the aberration into the places with an ephemeris velocity (section 3 (ii)). It confirms that the reduction was undone consistently; as pre-registered, its value is not used.
  **光行差冗余参数 τ<sub>ab</sub>** 为 0.0057727 ± 0.0000078 天/U，与 IAU 天文单位对应的值（0.0057755）相差 0.4σ。这在预料之中，不是测量：USNO 用历表速度把光行差放进了位置（第 3 节 (ii)）。它说明归算被一致地撤销了；按预注册，它的值不使用。

### 5.1 Dialogue and exploration · 对话与探索

| Item · 项 | Result · 结果 |
|---|---|
| D1 · DE440 and IAU constants · DE440 与 IAU 常数 | **proved · 证明**: the IAU AU (149 597 870.7 km), DE440's GM of the Sun and the IAU 2009 mass ratios of all eight planets, by route (a) and, for Jupiter, Saturn and Uranus, by route (b), lie inside our intervals · IAU 天文单位、DE440 的太阳 GM 与 IAU 2009 八颗行星的质量比（路线 (a)，以及木星、土星、天王星的路线 (b)）全部落在我们的区间内 |
| D2 · Hipparcos frame tie · 依巴谷参考架连接 | **extended · 扩展**: our dynamical bound, 0.527″ per year, is 2105 times the Hipparcos tie (0.25 mas per year) · 我们的动力学上限每年 0.527″，是依巴谷连接精度的 2105 倍 |
| D3 · relativistic perihelion · 相对论近日点 | **beyond the frontier · 在边界之外**: our q interval is 2.00000104 − 1.99999896 = 2.08 × 10⁻⁶ wide (2.07 × 10⁻⁶ between the unrounded ends), wider than the 1.6 × 10⁻⁷ that would mimic the relativistic advance of Mercury's perihelion · 我们的 q 区间宽 2.00000104 − 1.99999896 = 2.08 × 10⁻⁶（未取整的两端相差 2.07 × 10⁻⁶），比模仿水星近日点相对论进动所需的 1.6 × 10⁻⁷ 更宽 |
| X1 · thirteen minor planets · 十三颗小行星 | the law with our q and masses fits them with the S2 fit (the planets' orbits, q and masses) held fixed: σ<sub>g</sub> 0.28–0.48″ in declination and 0.34–0.91″ in right ascension for the W2J00 sets; the W1J00 sets reach 8.4″ in right ascension (shorter arcs, start states only) · 固定 S2 拟合（行星轨道、q 与质量），用我们的 q 与质量拟合：W2J00 各集合赤纬 σ<sub>g</sub> 0.28–0.48″、赤经 0.34–0.91″；W1J00 各集合赤经达 8.4″（弧段较短，只拟合初始状态） |
| X2 · Z11's gravity-free orbit shape · Z11 不用引力的轨道形状 | largest/smallest distance 1.0339910–1.0339939, inside Z11's 1.031–1.0371 · 最大/最小距离 1.0339910–1.0339939，在 Z11 的 1.031–1.0371 之内 |
| X3 · one power inside and outside (amendment 2) · 内外同一个幂次吗（修订 2） | outer planets' power q + dq: dq = +1.51 × 10⁻⁷ ± 1.05 × 10⁻⁶, 0.029 of 5σ, fit passes every gate; one power serves both (inner q = 1.99999999037 ± 1.77 × 10⁻⁷) · 外行星幂次 q + dq：dq = +1.51 × 10⁻⁷ ± 1.05 × 10⁻⁶，为 5σ 的 0.029，拟合通过全部检验；一个幂次对两者都成立（内侧 q = 1.99999999037 ± 1.77 × 10⁻⁷） |

Light time to the planets over the arc (comparison, from τ, the light time per U, times each planet's distance from the geocentre in U): Mercury 5.2–11.5 min, Venus 2.1–13.7, Mars 3.1–16.1, Jupiter 31.5–44.7, Saturn 65.6–80.8, Uranus 140–158, Neptune 232–241 min.

弧段内到各行星的光行时间（对照，由每 U 的光行时间 τ 乘以各行星到地心以 U 计的距离算出）：水星 5.2–11.5 分钟，金星 2.1–13.7，火星 3.1–16.1，木星 31.5–44.7，土星 65.6–80.8，天王星 140–158，海王星 232–241 分钟。

## 6. Referee notes · 审稿意见

An independent referee (a separate agent given the code, the data, the results and README sections 1–4 and 8, not our conclusions) recomputed T (light time across a<sub>E</sub>), AU, GM, M (the Sun's mass) and the masses in kg at the least favourable ends and agreed with the results to 10⁻¹²; reran the five moon fits and got identical ratios; and confirmed the acceleration, the light-time model, the moon model μ = n² a^(q+1) (μ the planet's constant, n the moon's mean motion in radians per day, a its semi-major axis about the planet in U), the rounding of every statement and the dialogue verdicts. Findings and what was done:

独立审稿人（另一个 agent，拿到代码、数据、结果以及 README 第 1–4 节与第 8 节，没有拿到我们的结论）在最不利的两端重算了 T（光走过 a<sub>E</sub> 的时间）、AU、GM、M（太阳质量）与以千克计的质量，与结果相符到 10⁻¹²；重跑五颗卫星的拟合，得到相同的比值；并确认了加速度、光行时间模型、卫星模型 μ = n² a^(q+1)（μ 为行星的常数，n 为卫星的平均运动，以弧度/天计，a 为卫星绕行星轨道以 U 计的半长轴）、每个陈述的取整以及对话结论。意见与处理如下：

1. **Serious: route (b) σ was not inflated by F** (the factor for time-correlated errors) as 4.5 requires. Fixed: each moon's σ is inflated by its own F (1.11–1.35, binned as in 4.5); Jupiter's route (b) widened from 9.53946–9.55097 to 9.53861–9.55182 × 10⁻⁴, Saturn's and Uranus's likewise. The overlaps and D1 are unchanged.
   **严重：路线 (b) 的 σ 没有按 4.5 乘以 F（针对时间相关误差的放大因子）。** 已改：每颗卫星的 σ 乘以它自己的 F（1.11–1.35，按 4.5 分箱）；木星的路线 (b) 由 9.53946–9.55097 放宽到 9.53861–9.55182 × 10⁻⁴，土星、天王星同样放宽。重叠与 D1 不变。
2. **Serious: "about any axis" was stated with a per-axis bound** (the largest end of the three components, 0.49″/yr, as written in 4.6; a rotation about an oblique axis can reach their norm). Fixed: `z12.star_frame` now states 0.527″/yr about any axis (the norm) and 0.49″/yr about each equatorial axis; D2 becomes 2105 times the Hipparcos tie. The inconsistency was in the pre-registration (2.1 against 4.6) and is resolved toward the weaker, correct statement.
   **严重："绕任何轴"用的是逐轴的上限**（三个分量的最大端 0.49″/年，按 4.6 所写；绕斜轴的转动可以达到它们的模）。已改：`z12.star_frame` 现在陈述绕任何轴 0.527″/年（模），绕每个赤道坐标轴 0.49″/年；D2 变为依巴谷连接精度的 2105 倍。这个不一致来自预注册（2.1 与 4.6 之间），按更弱而正确的说法解决。
3. Minor: statements did not name amendment 1 (4.9 requires it). Fixed in every entry from the fit.
   次要：陈述没有写明修订 1（4.9 要求写明）。来自拟合的每个条目都已补上。
4. Minor: τ's interval contains the IAU-implied value only through V5's δ (the shift when single-limb observations are dropped); 5σ alone would exclude it. Reported in section 5 and 7.
   次要：τ 的区间只是靠 V5 的 δ（去掉单边缘观测时的移动）才包含 IAU 对应值；只用 5σ 会把它排除。已在第 5、7 节报告。
5. Minor: the Lean chain did not carry τ or the route (a) masses as observations. Fixed: `LightTime.lean` has OBS premises for τ with `NUM` bindings, `PlanetMasses.lean` an OBS premise for route (a); both entries list the places as an O input.
   次要：Lean 链条没有把 τ 与路线 (a) 的质量作为观测带上。已改：`LightTime.lean` 有带 `NUM` 绑定的 τ 的 OBS 前提，`PlanetMasses.lean` 有路线 (a) 的 OBS 前提；两个条目都把位置列为 O 输入。
6. Minor: the known-answer test was not part of certainty. Fixed: a failed or flagged known-answer test now makes every entry from the fit a frontier (it passed: largest pull 1.35).
   次要：已知答案检验不属于确定性的条件。已改：已知答案检验失败或被标记时，来自拟合的每个条目都成为边界（本次通过：最大偏差 1.35）。
7. Minor: the cited sizes behind the 10⁻⁴ moon floor in 4.6 are wrong: Titan is 2.4 × 10⁻⁴ of Saturn, and for Ganymede the flattening term is about 1 × 10⁻⁴ with Callisto outside its orbit. Route (b) measures the planet together with the moons inside the orbit, as route (a) measures the planet with all its moons; the floor is kept as pre-registered, and no stated number depends on it at this width (Ganymede's interval is 3.4 × 10⁻³ of itself).
   次要：4.6 中 10⁻⁴ 卫星下限所引的大小有误：土卫六是土星的 2.4 × 10⁻⁴；木卫三的扁率项约 1 × 10⁻⁴，且木卫四在它的轨道之外。路线 (b) 测的是行星连同轨道以内的卫星，正如路线 (a) 测的是行星连同它所有的卫星；下限按预注册保留，在现在的宽度下没有陈述的数值依赖它（木卫三区间的宽度为自身的 3.4 × 10⁻³）。
8. Minor: D1 checked only the stated route (a) ratios. Fixed: Mercury and route (b) are included; all lie inside.
   次要：D1 只检查了陈述的路线 (a) 比值。已改：水星与路线 (b) 也纳入；全部在区间内。
9. Minor: 2.1 asks for the rms of every group; the statement gave it per body. The per-group rms is now saved (`results/orbits.json`, `S2.rms_by_set_arcsec`); the ledger statement keeps the per-body summary.
   次要：2.1 要求给出每组的均方根，陈述给的是每个天体的。每组的均方根现已保存（`results/orbits.json` 的 `S2.rms_by_set_arcsec`）；账本陈述保留按天体的汇总。
10. Minor: D_max (the largest distance of Earth's fitted path from the ellipse, S3) in km used AU_hi (upper end of the AU) instead of AU_hi/a_E (km per U) (the exact bound is 7817.6 km; the statement, 7820 km, is unchanged and now computed correctly); a field named `chi2_alt` held the other start's σ and is renamed; the covariance is not scaled by χ²/dof = 1.16, as pre-registered (the inflation F = 1.476 is larger); the 4383 W1J00 rows in section 3 include minor planets.
    次要：以千米计的 D_max（S3 中地球拟合路径与椭圆的最大距离）用了 AU_hi（天文单位的上端）而不是 AU_hi/a_E（每 U 的千米数）（精确上限 7817.6 km；陈述的 7820 km 不变，现在算法正确）；名为 `chi2_alt` 的字段存的是另一个起点的 σ，已改名；协方差没有乘以 χ²/dof = 1.16，按预注册如此（膨胀因子 F = 1.476 更大）；第 3 节 W1J00 的 4383 行包括小行星。

## 7. Open questions · 开放问题

- **The light time is the weak link.** τ (the light time per U) sits 4.3% below the value the IAU AU implies, about 6σ of its own statistical error, and the variant without single-limb observations (V5) moves it by 4.1σ. Light time shows only as a lag that grows with distance; the reductions of disk planets to their centres use semi-diameters that also scale with 1/distance. Planetary radar ranging (1960s onwards), not angles, is what fixes the AU to metres; a study built on radar echo delays would replace τ.
  **光行时间是薄弱的一环。** τ（每 U 的光行时间）比 IAU 天文单位对应的值低 4.3%，约为其自身统计误差的 6σ，去掉单边缘观测的变体（V5）使它移动 4.1σ。光行时间只表现为随距离增大的滞后；把有圆面的行星归算到中心时用的视半径也随 1/距离变化。把天文单位定到米的是行星雷达测距（1960 年代起），不是角度；以雷达回波延迟为基础的研究可以取代 τ。
- **Minor planets pull on Mars and the Earth.** V6 (Ceres, Pallas and Vesta as massive bodies) moves the mass ratios of Mars and of the Earth–Moon pair by 7.2σ and 5.6σ, onto the IAU values (3.21 × 10⁻⁷ against 3.227 × 10⁻⁷; 3.0399 × 10⁻⁶ against 3.0404 × 10⁻⁶), while the fitted masses of the three minor planets themselves are not physical (Ceres negative). A fit with many minor planets and their own observations is the next step for the inner masses.
  **小行星拉动火星与地球。** V6（谷神星、智神星、灶神星作为有质量的天体）使火星与地月的质量比分别移动 7.2σ 与 5.6σ，落到 IAU 值上（3.21 × 10⁻⁷ 对 3.227 × 10⁻⁷；3.0399 × 10⁻⁶ 对 3.0404 × 10⁻⁶），而三颗小行星自己拟合出的质量不是物理的（谷神星为负）。对内行星质量，下一步是带上许多小行星及其自身观测的拟合。
- **Epoch offsets of the W2J00 groups.** Amendment 1 (4.9) freed them; dt(B7), the offset of the Black Birch seven-inch group, = −121 s is far larger than any clock error of the 1980s–1990s. Whether it is a time-scale or a reduction effect in the catalogue is not known to us.
  **W2J00 各组的历元偏移。** 修订 1（4.9）让它们自由；Black Birch 七英寸组的偏移 dt(B7) = −121 秒，远大于 1980–1990 年代任何时钟误差。它是星表中的时间尺度问题还是归算问题，我们不知道。
- **q is limited by systematics, not by the number of observations**: 5σ is 8.1 × 10⁻⁷ and the largest variant (V4) adds 2.2 × 10⁻⁷. Reaching the relativistic 1.6 × 10⁻⁷ needs a model with relativity and data with smaller time-correlated errors (radar, spacecraft), the route of modern ephemerides.
  **q 受系统误差而不是观测数目的限制**：5σ 为 8.1 × 10⁻⁷，最大的变体（V4）再加 2.2 × 10⁻⁷。要达到相对论的 1.6 × 10⁻⁷，需要带相对论的模型，以及时间相关误差更小的数据（雷达、航天器），这是现代历表的路线。

## 8. Exploring via chat · 对话探索

`python -m astrolab explore 015-z12-solar-system-scale-and-gravity --tag <topic> --set KEY=VALUE` overrides `PARAMS` in memory (for example `--set k=3`, k being the multiple of σ in every interval, 5 in the official run; `--set step_d=0.5`, `--set workers=4`); outputs go to `explore/<date>-<topic>/` and never touch `results/`.

`python -m astrolab explore 015-z12-solar-system-scale-and-gravity --tag <主题> --set 键=值` 在内存中覆盖 `PARAMS`（例如 `--set k=3`，k 是每个区间中 σ 的倍数，正式运行为 5；`--set step_d=0.5`、`--set workers=4`）；输出写到 `explore/<日期>-<主题>/`，不碰 `results/`。

## Notation · 符号

Added on 2026-12-25 for readability; it changes no criterion, number or result. It lists the symbols and labels of this README that are used far from where they are defined, or whose meaning changes.

2026-12-25 为便于阅读而加；不改变任何判据、数字或结果。这里列出本 README 中远离定义处使用、或含义有变化的符号与标签。

| Symbol · 符号 | Meaning · 含义（EN） | 含义（ZH） | Defined · 定义处 |
|---|---|---|---|
| S1–S6 | the steps of the chain (S1 data, S2 the fit: q and frame rotation, S3 Earth's orbit, S4 light time and AU, S5 the Sun's GM and mass, S6 planet masses) | 推导链的各步（S1 数据；S2 拟合：q 与参考架转动；S3 地球轨道；S4 光行时间与天文单位；S5 太阳的 GM 与质量；S6 行星质量） | 2.1 |
| C1–C4, k = 5 | Z00's four conditions for a certain entry; k is the multiple of σ in every interval | Z00 中确定条目的四个条件；k 是每个区间中 σ 的倍数 | Z00 |
| `M`, `O`, `L`, `E`, `H`, `DER` | admission classes of inputs: mathematics, direct observable, laboratory-tested law, extrapolation, hypothesised entity or model, entry derived earlier | 输入的准入类别：数学、直接观测、实验室定律、外推、假设的实体或模型、前面推出的条目 | Z00 |
| K01, K02, K03, K11 | knowledge blocks: angles and clocks; finite, isotropic speed of light; the law of gravitation (here its index is measured) and the laboratory G; general relativity (not earned until Z43) | 知识块：角度与时钟；有限且各向同性的光速；引力定律（本单元测出其指数）与实验室的 G；广义相对论（要到 Z43 才挣得） | Z00, Z11 |
| q; q_lo, q_hi | power of the distance in the pull (acceleration ∝ distance^−q); the ends of its interval | 引力中距离的幂次（加速度 ∝ 距离^−q）；其区间的两端 | 2.1 S2, 4.2 |
| U | the fit's unit of length, fixed by μ☉ = (2π/365.25)² U³ d⁻²; not assumed to be any number of km | 拟合的长度单位，由 μ☉ = (2π/365.25)² U³ d⁻² 定义；不假定等于任何千米数 | 4.2 |
| μ☉, μᵢ, μᵢ/μ☉, μ<sub>p</sub> | constants of the Sun and of body i (acceleration × distance^q); μᵢ is fitted as the ratio μᵢ/μ☉; μ<sub>p</sub> a planet's constant from its moons | 太阳与天体 i 的常数（加速度 × 距离^q）；μᵢ 以比值 μᵢ/μ☉ 拟合；μ<sub>p</sub> 为由卫星得到的行星常数 | 4.2, 4.6 |
| t₀ | epoch of the fitted orbits, JD 2 446 800.5 (1987 January 23), TT | 拟合轨道的历元，JD 2 446 800.5（1987 年 1 月 23 日），地球时 | 4.2 |
| EMB; r<sub>i</sub>, r<sub>b</sub> | Earth-Moon barycentre; position of body i (or of the observed body b) relative to the Sun, in U | 地月质心；天体 i（或被观测天体 b）相对太阳的位置，以 U 计 | 4.2 |
| G(t), δ(t) | the geocentre (the observer) and its offset from the EMB due to the Moon; G(t) is not the constant of gravitation G | 地心（观测者）及其因月球而相对地月质心的偏移；G(t) 不是引力常数 G | 4.2 |
| G | the constant of gravitation, CODATA 2022, cited | 引力常数，CODATA 2022，引用 | 3, 2.1 S5 |
| ω | rotation rate of the star frame, a free three-vector (rotation ω (t − t₀)) | 恒星参考架的转动速率，一个自由的三维向量（转角 ω (t − t₀)） | 4.2 |
| ω<sub>s</sub>, ω<sub>d</sub>, ω<sub>a</sub> | the Moon's frequencies in δ(t): sidereal month, draconic month (tilt of the Moon's path), anomalistic combination ω<sub>s</sub> ± ω<sub>a</sub> (ellipse); not the frame rotation ω | δ(t) 中月球的频率：恒星月、交点月（月球路径的倾斜）、近点月组合 ω<sub>s</sub> ± ω<sub>a</sub>（椭圆）；不是参考架转动 ω | 4.2 |
| Ω_max | bound on the star frame's rotation about any axis, arcsec per year | 恒星参考架绕任何轴转动的上限，角秒/年 | 2.1 S2, 4.6 |
| τ | light-time constant: days of light travel per U | 光行时间常数：光每走 1 U 需要的天数 | 4.2 (S4) |
| τ<sub>ab</sub> | aberration nuisance term (days per U), fitted freely and never used | 光行差冗余项（天/U），自由拟合，其值从不使用 | 3 (ii), 4.2 |
| V<sub>G</sub>, u | velocity of the geocentre; unit vector from the geocentre toward the body | 地心的速度；由地心指向天体的单位向量 | 4.2 |
| α, δ | right ascension and declination of a place (δ here is not δ(t), δ<sub>x</sub> or δ<sub>sys</sub>) | 位置的赤经与赤纬（这里的 δ 不是 δ(t)、δ<sub>x</sub> 或 δ<sub>sys</sub>） | 4.2 |
| Δ, i, E | Earth-planet distance; phase angle at the planet (Sun–planet–Earth); elongation from the Sun (Sun–Earth–planet) | 地球到行星的距离；行星处的位相角（太阳—行星—地球）；离太阳的角距（太阳—地球—行星） | 3 (iii), 4.5 V3 |
| a<sub>E</sub>, e<sub>E</sub> | semi-major axis (in U) and eccentricity of the EMB orbit, from the yearly largest and smallest Sun-EMB distances | 地月质心轨道的半长轴（以 U 计）与偏心率，由每年最大、最小日–地月质心距离得到 | 2.1 S3, 4.6 |
| D_max, ε_area | largest distance of the fitted EMB path from the best ellipse (km); (max − min)/mean of the areal rate | 拟合的地月质心路径与最佳椭圆的最大距离（千米）；面积速率的（最大 − 最小）/平均 | 2.1 S3, 4.6 |
| T; T_lo, T_hi | light time across a<sub>E</sub> in seconds, T = τ × a<sub>E</sub> × 86 400 s; its ends | 光走过 a<sub>E</sub> 的时间（秒），T = τ × a<sub>E</sub> × 86 400 s；其两端 | 2.1 S4, 4.6 |
| c | speed of light, 299 792.458 km/s (SI) | 光速，299 792.458 km/s（SI） | 3 |
| AU; AU_lo, AU_hi (AU_km) | astronomical unit = Earth's semi-major axis in km, AU = c T; the ends of its interval | 天文单位 = 以千米计的地球轨道半长轴，AU = c T；其区间两端 | 2.1 S4, 4.6 |
| GM☉; GM_lo, GM_hi | the Sun's gravitational parameter: its acceleration at a<sub>E</sub>, μ☉ a<sub>E</sub>^−q U d⁻², times a<sub>E</sub>², gives μ☉ a<sub>E</sub>^(2−q) U³ d⁻²; with 1 U = AU_km / a<sub>E</sub> km and 1 d = 86 400 s this is μ☉ a<sub>E</sub>^(2−q) (AU_km/a_E)³ / 86 400² km³ s⁻² | 太阳的引力参数：它在 a<sub>E</sub> 处的加速度 μ☉ a<sub>E</sub>^−q U d⁻² 乘以 a<sub>E</sub>²，得 μ☉ a<sub>E</sub>^(2−q) U³ d⁻²；用 1 U = AU_km / a<sub>E</sub> 千米、1 天 = 86 400 秒，即 μ☉ a<sub>E</sub>^(2−q) (AU_km/a_E)³ / 86 400² km³ s⁻² | 2.1 S5, 4.6 |
| M☉; M_lo, M_hi | the Sun's mass, GM☉ / G; its ends | 太阳质量 GM☉ / G；其两端 | 2.1 S5, 4.6 |
| n, a (moons) | a moon's mean motion (radians per day) and semi-major axis about its planet (U), with μ<sub>p</sub> = n² a^(q+1) | 卫星的平均运动（弧度/天）与绕行星的半长轴（U），μ<sub>p</sub> = n² a^(q+1) | 4.6, 6 |
| J₂, R | the planet's flattening coefficient and equatorial radius (moon floor only) | 行星的扁率系数与赤道半径（只用于卫星下限） | 4.6 |
| σ | a parameter's standard error from the fit's covariance, multiplied by F | 由拟合协方差得到的参数标准误差，乘以 F | 4.5 |
| σ<sub>g</sub>; g (in 4.4) | scatter of one group-body-coordinate set g, 1.4826 × median absolute residual | 一个“组—天体—坐标”集合 g 的离散，1.4826 × 残差绝对值的中位数 | 4.4 |
| g (in 4.3) | a standard normal random number used to perturb the starts; not the set index of 4.4 | 用来扰动起点的标准正态随机数；不是 4.4 中的集合编号 | 4.3 |
| F; χ²<sub>bin</sub>, n<sub>b</sub>, m<sub>b</sub>, N<sub>bins</sub> | inflation factor for errors correlated in time, the largest √max(1, χ²<sub>bin</sub>) over sets; n<sub>b</sub> number of residuals in 10-day bin b, m<sub>b</sub> their mean, N<sub>bins</sub> number of bins | 针对时间相关误差的放大因子，各集合 √max(1, χ²<sub>bin</sub>) 的最大值；n<sub>b</sub> 为 10 天箱 b 中的残差个数，m<sub>b</sub> 为它们的平均，N<sub>bins</sub> 为箱数 | 4.5 |
| δ<sub>x</sub>, δ<sub>sys</sub>, δ | the largest shift \|x<sub>V</sub> − x\| of a quantity over the variants V0–V7; δ<sub>sys</sub> in 2.1 and δ in "5σ + δ" are the same quantity | 一个量在变体 V0–V7 上的最大移动 \|x<sub>V</sub> − x\|；2.1 中的 δ<sub>sys</sub> 与"5σ + δ"中的 δ 是同一个量 | 4.5 |
| V0–V7 | the variants: V0 step 0.5 day; V1 IAU 2006/2000A undone; V2 UT1 as time; V3 free phase and deflection terms; V4 offsets for the Sun only; V5 no single-limb Venus or Saturn-ring observations; V6 Ceres, Pallas, Vesta massive; V7 clip at 4σ_g | 变体：V0 步长 0.5 天；V1 撤销 IAU 2006/2000A；V2 以 UT1 为时间；V3 自由位相与偏折项；V4 只保留太阳的偏移；V5 去掉金星单边缘与土星光环观测；V6 谷神星、智神星、灶神星有质量；V7 按 4σ_g 剔除 | 4.5 (V1, V3, V5 already used in 3) |
| gates (a)–(d) | stop rules: (a) clipped fraction ≤ 2% overall and ≤ 5% per set of ≥ 20; (b) every such set σ<sub>g</sub> ≤ 1.5″; (c) the fit converges; (d) the Moon search and uniqueness test pass | 停止规则：(a) 总剔除 ≤ 2%、每个至少 20 个坐标的集合 ≤ 5%；(b) 每个这样的集合 σ<sub>g</sub> ≤ 1.5″；(c) 拟合收敛；(d) 月球搜索与唯一性检验通过 | 4.4 |
| W1J00, W2J00, CMC | the USNO catalogues 1977–1982 and 1985–1996, and the Carlsberg Meridian Catalogues (moons, S6 (b)) | USNO 星表 1977–1982 与 1985–1996，以及卡尔斯伯格子午环星表（卫星，S6 (b)） | 3 |
| W6, B7 | the W2J00 groups: Washington six-inch and Black Birch seven-inch transit circles | W2J00 的两组：华盛顿六英寸与 Black Birch 七英寸子午环 | 4.9 |
| amendment 1; Δt<sub>g</sub>, Δt<sub>B7</sub>; dt(W6), dt(B7) | the change of 4.9: one free epoch offset Δt<sub>g</sub> per W2J00 group, added to the catalogue time; section 5 writes them dt(W6), dt(B7) | 4.9 的改动：每个 W2J00 组一个自由历元偏移 Δt<sub>g</sub>，加到星表时间上；第 5 节写作 dt(W6)、dt(B7) | 4.9 |
| q₀ | the starting value of q in the uniqueness test | 唯一性检验中 q 的起始值 | 4.3 |
| D1–D3; X1, X2 | dialogue comparisons (DE440/IAU constants, Hipparcos frame tie, Mercury's perihelion); explorations (minor planets, Z11's orbit shape) | 对话对照（DE440/IAU 常数、依巴谷参考架连接、水星近日点）；探索（小行星、Z11 的轨道形状） | 2.4, 2.5 |
| routes (a), (b) | planet constants from the planets' mutual pulls in the S2 fit; from their moons' orbits | 由 S2 拟合中行星的相互牵引得到行星常数；由卫星轨道得到 | 2.1 S6 |
