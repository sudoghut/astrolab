# Zero-assumption Z11 · Sky geometry and time · 零预设 Z11 · 天空的几何与时间

> Bilingual in one file: each English paragraph is followed by its Chinese counterpart; English is authoritative (rule for the zero-assumption series, AGENTS.md section 2). Web page online: [https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/)
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准（零预设系列的规则，AGENTS.md 第二条）。

> First main-line unit of the zero-assumption series. Follows **framework v1** ([Z00](../013-z00-zero-assumption-framework/README.md), 2026-12-12); the admission classes, the certainty criterion C1–C4 (k = 5) and the ledger format are Z00's and are not repeated here. Sections 1–4 are the pre-registration (2026-12-12). Work plan: [design/030](../../design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md). Handbook: [wiki Study-014-z11-sky-geometry-and-time](https://github.com/sudoghut/astrolab/wiki/Study-014-z11-sky-geometry-and-time).
>
> 零预设系列的第一个主线单元。遵循**总纲 v1**（[Z00](../013-z00-zero-assumption-framework/README.md)，2026-12-12）；准入类别、确定性判据 C1–C4（k = 5）与账本格式都以 Z00 为准，这里不重复。第 1–4 节是预注册（pre-registration）（2026-12-12）。工作计划：[design/030](../../design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md)。手册：[Wiki 页面 Study-014-z11-sky-geometry-and-time](https://github.com/sudoghut/astrolab/wiki/Study-014-z11-sky-geometry-and-time)。

## 1. Question · 问题

From the positions of stars, clocks and the laboratory-tested speed of light alone, without the IAU constants derived from the astronomical unit, how far is the Earth from the Sun, and which assumptions does the answer still stand on?

只用恒星的位置、时钟和实验室检验过的光速，不用由天文单位导出的 IAU 常数，地球离太阳多远？这个答案还依赖哪些假设？

The unit brings in two knowledge blocks: K01 (geometry and timekeeping: angles, the SI second) and K02 (the speed of light is finite and the same in every direction and for every source). The sky offers three motions that need no physics to see: the whole sky turns once a **sidereal day**; the Sun moves eastward among the stars and returns after a **sidereal year**; and every star traces a small yearly loop of about 20 arcseconds, the **annual aberration** found by Bradley in 1729. Aberration is the step that turns angles into a length: a star's direction shifts toward the observer's velocity by the angle v/c, so the size of the loop measures Earth's speed, and speed times the year measures the orbit.

本单元引入两个知识块（knowledge block）：K01（几何与计时：角度、SI 秒）与 K02（光速有限，且在各个方向、对各种光源都相同）。天空有三种不需要物理就能看到的运动：整个天空每个**恒星日（sidereal day）**转一圈；太阳在恒星之间向东移动，每个**恒星年（sidereal year）**回到原处；每颗恒星每年画出一个约 20 角秒的小圈，即布拉德雷（Bradley）1729 年发现的**周年光行差（annual aberration）**。光行差是把角度变成长度的那一步：恒星的方向朝观测者速度的方向偏转 v/c 的角度，所以小圈的大小量出地球的速度，速度乘以一年量出轨道。

## 2. Hypothesis and decision criteria · 假设与判据

### 2.1 What the unit decides · 本单元判定什么

The run decides one certain entry and records four frontier entries (ledger format: Z00 section 2.6, plan 030 section 10).

运行判定一个确定条目，并记下四个边界条目（账本格式：Z00 第 2.6 节，计划 030 第 10 节）。

- **`z11.sun_distance`** (target: `certain`). Averaged over the Sun's longitude, the Earth–Sun distance lies between `D_lo` and `D_hi`, **or** within a year the Sun's velocity relative to the stars departs from Earth's yearly-mean velocity by more than `u = 0.02 km/s`. `D_lo` and `D_hi` are computed by section 4 at the conservative ends; the entry is certain if C1–C4 hold, that is if the Lean module proves `certain_sufficient` and the interval arithmetic gives a finite interval with `D_lo > 0`. If the measured inputs cannot be bounded (a missing input, or `ρ_hi ≥ 1 + π`, which makes the bound of 4.2 empty), the entry is recorded as a measurement frontier instead.
  **`z11.sun_distance`**（目标：`certain`）。按太阳黄经平均的日地距离介于 `D_lo` 与 `D_hi` 之间，**或者**在一年之内，太阳相对于恒星的速度与地球的年平均速度之差超过 `u = 0.02 km/s`。`D_lo`、`D_hi` 由第 4 节在保守端算出；C1–C4 成立（Lean 模块证明 `certain_sufficient`，区间算术给出 `D_lo > 0` 的有限区间）时条目确定。若测量输入无法界定（缺少输入，或 `ρ_hi ≥ 1 + π` 使 4.2 的界为空），条目改记为测量边界。
- **`z11.sun_comoving`** (frontier, inference): the disjunct's alternative excluded, that is "the Sun stays with the Earth to within 0.02 km/s over a year". It is `H` here: excluding it needs dynamics (the Sun's reflex motion under gravity), which enters at Z12.
  **`z11.sun_comoving`**（边界，推理）：析取式中被排除的那一支，即"一年之内太阳与地球同行，速度差在 0.02 km/s 以内"。它在这里是 `H`：排除它需要动力学（太阳在引力下的反射运动），在 Z12 进入。
- **`z11.au`** (frontier, inference, with a Lean module proving `certain_insufficient`): the astronomical unit, the semi-major axis of Earth's orbit, lies between `D_lo` and `D_hi / sqrt(1 − s_max²)`. Beyond the distance above it needs the comoving Sun and a Kepler ellipse with the Sun at a focus (`H` until Z12 measures gravity), under which the longitude-averaged distance is the semi-minor axis.
  **`z11.au`**（边界，推理，Lean 模块证明 `certain_insufficient`）：天文单位（地球轨道的半长轴）介于 `D_lo` 与 `D_hi / sqrt(1 − s_max²)` 之间。除了上面的距离，它还需要太阳同行，以及太阳位于一个焦点上的开普勒椭圆（在 Z12 测量引力之前是 `H`）；在开普勒椭圆下，按黄经平均的距离就是半短轴。
- **`z11.star_frame`** (frontier, inference): the frame defined by the stars does not rotate. Everything in this unit is measured relative to the stars; rotation relative to inertial space needs the extragalactic frame (frontier exit of Z11).
  **`z11.star_frame`**（边界，推理）：由恒星定义的参考架不转动。本单元的一切都相对于恒星测量；相对于惯性空间的转动需要河外参考架（Z11 的前沿出口）。
- **`z11.distance_precision`** (frontier, measurement): the distance from aberration alone to better than the interval above. Precision runs out because the classical aberration programmes disagree with each other by more than their stated errors (section 3, the floor).
  **`z11.distance_precision`**（边界，测量）：只用光行差把距离定得比上面的区间更准。精度不够，是因为经典的光行差观测项目彼此之间的差异大于它们自报的误差（第 3 节，系统误差下限）。

Comparison, not input: after the run the IAU 2012 astronomical unit (149 597 870.7 km, defined) and the semi-minor axis it implies are compared with the interval. The comparison is reported; it does not change a verdict, and the IAU 1976 derived constant of aberration (20.49552″, computed from the AU) is never an input.

只作对照、不作输入：运行之后把 IAU 2012 的天文单位（149 597 870.7 km，定义值）及它所对应的半短轴与区间对照。对照结果写进报告，但不改变判定；IAU 1976 的导出光行差常数（20.49552″，由天文单位算出）从不作为输入。

### 2.2 Elimination · 排除法

Not used in this unit. The disjunction of `z11.sun_distance` is forced by C1, not by an attempted elimination; the provisional elimination method (Z00 2.5) waits for a unit that needs it (expected Z14).

本单元不用排除法。`z11.sun_distance` 的析取式是 C1 迫使的，不是排除法的尝试；排除法的暂行工作方法（Z00 2.5）等到需要它的单元（预计 Z14）。

## 3. Data (with size estimate) · 数据（附大小估计）

| Input · 输入 | Class · 类别 | Source · 出处 | Value used · 取值 | Size · 大小 |
|---|---|---|---|---|
| constant of aberration κ (primary) · 光行差常数 κ（主值） | `O` | Doolittle 1912, AJ 27, 115 (1912AJ.....27..115D): Sayre and Flower Observatories, zenith telescope and Wharton instrument, 1889–1911, 22 series · 塞尔与弗劳尔天文台，天顶仪与沃顿仪，1889–1911，22 组 | 20.525″, probable error 0.0043″ → σ = 1.4826 × p.e. · 概然误差 0.0043″ → σ = 1.4826 × 概然误差 | 0 (paper value · 论文数值) |
| determinations for the floor · 用于下限的测定值 | `O` | Böhme & Fricke 1965, IAU Symp. 21, 269, Table IX (compilation, reduced to 1900); Chandler 1903, AJ 23, 1 · 汇编表，归算到 1900 | see 4.2 · 见 4.2 | 0 |
| sidereal year P · 恒星年 P | `O` | IERS, Earth-orientation constants (hpiers.obspm.fr/eop-pc/models/constants.html) | 365.256 363 004 d (of 86 400 s) | 0 |
| sidereal day (reported, not used in the distance) · 恒星日（报告，不用于距离） | `O` | same page · 同上 | 86 164.090 530 832 88 s | 0 |
| the Sun's daily motion among the stars over one year · 一年中太阳在恒星间的每日移动 | `O` (pipeline trust) · （信任管线） | JPL Horizons API: Sun (10) from the geocentre (500@399), observer ecliptic longitude (quantity 31), 2024-01-01 to 2025-01-01, 1 d step · 地心看太阳，观测者黄经，一日一步 | ρ = max / min of the daily motion · 每日移动的最大值与最小值之比 | ~370 rows, < 60 KB · 约 370 行 |
| speed of light c · 光速 c | `L` (K02) | SI defining constant, 299 792 458 m/s exact (BIPM); its constancy and isotropy: Herrmann et al. 2009 (PRD 80, 105011, arXiv:1002.1284, Δc/c ~ 10⁻¹⁷); Tobar et al. 2010 (PRD 81, 022003, arXiv:0912.2803, Kennedy–Thorndike); independence of the source velocity: Brecher 1977 (PRL 39, 1051, \|k\| < 2 × 10⁻⁹, via Will 2005, arXiv:gr-qc/0504085) · SI 定义常数；恒定与各向同性的检验；与光源速度无关的检验 | exact · 精确 | 0 |
| SI second · SI 秒 | `M`/`O` (K01) | BIPM, caesium-133 hyperfine frequency 9 192 631 770 Hz exact · 铯-133 超精细频率 | — | 0 |

Total download: one Horizons query under 60 KB, through `ctx.http` (cached, provenance recorded). Literature values are registered compressed products (C4); each was read in the source named above during verification (log.md 2026-12-12).

下载总量：一次 Horizons 查询，小于 60 KB，经 `ctx.http`（有缓存与来源记录）。文献数值是登记过的压缩数据产品（C4）；核实时在上表所列出处中读过（log.md 2026-12-12）。

**Floors (δ_sys), fixed here.** · **系统误差下限（δ_sys），在此固定。**

- κ: the stated errors of the classical programmes are far smaller than their disagreements (Kulikov 20.5120″ ± 0.0021″ p.e. and Morgan 20.479″ ± 0.008″ p.e. differ by 0.033″). Rule: δ_sys(κ) = the largest |κ_i − κ_primary| over the twentieth-century determinations of Böhme & Fricke's Table IX plus Chandler's mean (list in 4.2). Including a determination made by a method not yet admitted (Spencer Jones's radial-velocity value) only widens the floor, so it is included.
  κ：经典观测项目自报的误差远小于它们之间的差异（Kulikov 20.5120″ ± 0.0021″ 与 Morgan 20.479″ ± 0.008″ 相差 0.033″，均为概然误差）。规则：δ_sys(κ) 取 Böhme & Fricke 表 IX 中二十世纪的测定值与 Chandler 的平均值（清单见 4.2）相对主值之差的最大绝对值。用尚未准入的方法得到的测定值（Spencer Jones 的视向速度值）只会加宽下限，所以也计入。
- P: δ_sys = 0.001 d (covers the difference between days of SI seconds and of UT1, length-of-day variations of 1–2 ms (IERS/USNO), and equinox- versus star-referenced definitions).
  P：δ_sys = 0.001 d（覆盖 SI 秒的日与 UT1 的日之差、1–2 ms 的日长变化（IERS/USNO），以及相对于春分点与相对于恒星的定义之差）。
- ρ: δ_sys = 0.03 added to the measured ratio (covers precession and nutation in longitudes of date, the apparent-place corrections, and the gap between an ephemeris and the meridian observations behind it). The ephemeris is a dynamical fit; ρ is a ratio of angular rates and does not depend on the AU.
  ρ：在测得的比值上加 δ_sys = 0.03（覆盖瞬时黄经中的岁差与章动、视位置改正，以及历表与其背后的子午观测之差）。历表是动力学拟合；ρ 是角速度之比，与天文单位无关。
- u = 0.02 km/s is the size of the excluded alternative in the disjunction, not a floor; it is fixed here.
  u = 0.02 km/s 是析取式中被排除的那一支的大小，不是下限；在此固定。

## 4. Method · 方法

### 4.1 The chain from zero · 从零开始的推理链

1. **Aberration (K02, `L`).** Light reaches an observer moving with velocity v from a direction displaced toward v by the angle v⊥/c (to first order; the second-order term is about 10⁻⁸ and is covered by the floor). This follows from light having the same finite speed in every direction, whatever the motion of the source; the tests are those of section 3. It is the same for every star, which is why aberration measures the observer and not the stars.
   **光行差（K02，`L`）。** 以速度 v 运动的观测者看到的光，方向朝 v 偏转 v⊥/c 的角度（一阶；二阶项约 10⁻⁸，由下限覆盖）。这来自光速在各个方向上都相同而有限、与光源的运动无关；检验见第 3 节。对每颗恒星都一样，所以光行差量的是观测者而不是恒星。
2. **What the programmes measured (`O`).** Over each year every star's displacement follows the classical pattern κ·t̂(λ), where λ is the Sun's longitude among the stars and t̂(λ) the unit vector 90° ahead of the Sun in the ecliptic. So the varying part of Earth's velocity relative to the stars is K·t̂(λ) with **K = κc**: it always points 90° ahead of the Sun. A constant part of the velocity is invisible to aberration (it shifts every position once and for all).
   **观测项目测到了什么（`O`）。** 每一年里，每颗恒星的位移都遵循经典的样式 κ·t̂(λ)：λ 是太阳在恒星间的黄经，t̂(λ) 是黄道上领先太阳 90° 的单位矢量。所以地球相对于恒星的速度中，变化的部分是 K·t̂(λ)，**K = κc**：它总是指向太阳前方 90°。速度中不变的部分光行差看不见（它把所有位置一次性移动了）。
3. **Kinematics (`M`).** Let the Sun keep up with the Earth: its velocity relative to the stars stays within u of Earth's yearly-mean velocity. Then Earth's velocity relative to the Sun is K(t̂ − ⟨t̂⟩) − δ(t) with |δ| ≤ u, where ⟨ ⟩ is the time average over one sidereal year P. Its component along t̂ equals r·dλ/dt (r the Earth–Sun distance; the Sun's direction λ is measured, the motion lies in the ecliptic). Integrating over one year gives the identity
   **运动学（`M`）。** 设太阳跟得上地球：它相对于恒星的速度与地球的年平均速度之差不超过 u。于是地球相对于太阳的速度是 K(t̂ − ⟨t̂⟩) − δ(t)，|δ| ≤ u，⟨ ⟩ 是一个恒星年 P 上的时间平均。它沿 t̂ 的分量等于 r·dλ/dt（r 为日地距离；太阳的方向 λ 是测量量，运动在黄道面内）。对一年积分得到恒等式

   `r̄_λ = (P / 2π) · [ K (1 − s²) − ū ]`, with `s = |⟨t̂⟩|` and `|ū| ≤ u`,

   where r̄_λ is the distance averaged over the Sun's longitude. No orbit shape, no gravity, no Kepler law is used.
   其中 r̄_λ 是按太阳黄经平均的距离。没有用到轨道形状、引力或开普勒定律。
4. **Bounding s (`M` with `O`).** With f = dt/dλ between 1/ω_max and 1/ω_min and ρ = ω_max/ω_min the ratio of the Sun's fastest to slowest daily motion, `s ≤ (ρ − 1)/π`. (Proof: for any unit vector n, ∫cos(λ − φ) f dλ = ∫cos(λ − φ)(f − f_min) dλ ≤ 2(f_max − f_min), and P ≥ 2π f_min.) A numerical check on Kepler and non-Kepler orbits is in the conclusion tests.
   **界定 s（`M` 加 `O`）。** 设 f = dt/dλ 介于 1/ω_max 与 1/ω_min 之间，ρ = ω_max/ω_min 是太阳每日移动最快与最慢之比，则 `s ≤ (ρ − 1)/π`。（证明：对任意单位矢量 n，∫cos(λ − φ) f dλ = ∫cos(λ − φ)(f − f_min) dλ ≤ 2(f_max − f_min)，且 P ≥ 2π f_min。）结论测试在开普勒与非开普勒轨道上做数值核对。

### 4.2 Conservative interval · 保守区间

- κ ∈ [κ_p − (5σ + δ_κ), κ_p + (5σ + δ_κ)] with κ_p = 20.525″, σ = 1.4826 × 0.0043″, δ_κ from the rule of section 3 over: Spencer Jones (Cookson floating zenith telescope) 20.489; Spencer Jones (radial velocities) 20.475; Morgan (USNO transit) 20.479; Guinot (Paris astrolabe) 20.511; Ševarlić (Belgrade zenith telescope) 20.528; Kulikov (Pulkovo zenith telescope 1915–1929) 20.5120; Romanskaja (Pulkovo 1929–1941) 20.511; Struve re-reduced by Vashchilina 20.4859; Chandler 1903 mean of 43 determinations 20.521 (all ″, reduced to 1900 where the compilation does).
  κ ∈ [κ_p − (5σ + δ_κ), κ_p + (5σ + δ_κ)]，κ_p = 20.525″，σ = 1.4826 × 0.0043″，δ_κ 按第 3 节的规则取自：Spencer Jones（库克森浮动天顶仪）20.489；Spencer Jones（视向速度）20.475；Morgan（美国海军天文台中星仪）20.479；Guinot（巴黎等高仪）20.511；Ševarlić（贝尔格莱德天顶仪）20.528；Kulikov（普尔科沃天顶仪 1915–1929）20.5120；Romanskaja（普尔科沃 1929–1941）20.511；Vashchilina 重新归算的 Struve 值 20.4859；Chandler 1903 年 43 个测定的平均 20.521（单位均为角秒，汇编表归算到 1900 年的按其归算）。
- P ∈ [P_0 − δ_P, P_0 + δ_P]; ρ_hi = ρ_measured + δ_ρ; u = 0.02 km/s; c exact.
  P ∈ [P_0 − δ_P, P_0 + δ_P]；ρ_hi = ρ_测得 + δ_ρ；u = 0.02 km/s；c 为精确值。
- The identity is monotone in K, P and s, so `D_lo = (P_lo/2π)[K_lo(1 − s_max²) − u]` and `D_hi = (P_hi/2π)(K_hi + u)`, with `s_max = (ρ_hi − 1)/π`.
  恒等式对 K、P、s 单调，所以 `D_lo = (P_lo/2π)[K_lo(1 − s_max²) − u]`，`D_hi = (P_hi/2π)(K_hi + u)`，`s_max = (ρ_hi − 1)/π`。
- The Lean thresholds round each input outward (κ to 0.001″, P to 0.001 d, ρ to 0.01) and `run.py` recomputes D_lo and D_hi from the rounded thresholds; the statement's bounds round those outward to 0.1 million km.
  Lean 中的阈值把每个输入向外取整（κ 到 0.001″，P 到 0.001 d，ρ 到 0.01），`run.py` 用取整后的阈值重算 D_lo 与 D_hi；陈述中的界再向外取整到 0.1 百万千米。

### 4.3 Ledger and Lean · 账本与 Lean

`results/ledger.json` holds the five entries of 2.1. Two Lean modules in `ledger/`: `SunDistance.lean` (z11.sun_distance; premises: the κ ends, the P ends and ρ_hi as `OBS` with `NUM` bindings, the aberration law as `LAW[K02]`, the identity and its bound as `MATH`; conclusion "distance in range, or the Sun does not keep up"; proves `certain_sufficient`) and `AuSemimajor.lean` (z11.au; premises: `DER[z11.sun_distance]`, `HYPO` comoving Sun, `HYPO` Kepler ellipse, `MATH`; proves `certain_insufficient`). Z00's run is repeated in the same PR so that `ledger_all.json` includes Z11, and Z00's syllabus records Z11 as done with the K01 and K02 evidence verified.

`results/ledger.json` 收录 2.1 的五个条目。`ledger/` 中两个 Lean 模块：`SunDistance.lean`（z11.sun_distance；前提：κ 的两端、P 的两端与 ρ_hi 为带 `NUM` 绑定的 `OBS`，光行差定律为 `LAW[K02]`，恒等式及其界为 `MATH`；结论"距离在区间内，或者太阳没有跟上"；证明 `certain_sufficient`）与 `AuSemimajor.lean`（z11.au；前提：`DER[z11.sun_distance]`、`HYPO` 太阳同行、`HYPO` 开普勒椭圆、`MATH`；证明 `certain_insufficient`）。在同一个 PR 中重跑 Z00，使 `ledger_all.json` 收入 Z11，并在 Z00 的大纲中把 Z11 记为完成、K01 与 K02 的证据记为已核实。

### 4.4 Checks · 核查

- Recompute the interval from the saved inputs and the preregistered floors (conclusion tests).
  由保存的输入与预注册的下限重算区间（结论测试）。
- The identity of 4.1 and the bound of 4.1 step 4 on simulated closed orbits (one Kepler, two non-Kepler), to 10⁻⁶.
  在模拟的闭合轨道（一个开普勒、两个非开普勒）上核对 4.1 的恒等式与第 4 步的界，精度 10⁻⁶。
- A consistency fact, reported not used: in one sidereal year Earth turns one more time relative to the stars than relative to the Sun (P / sidereal day − P / 86 400 s ≈ 1).
  一个自洽事实（报告，不使用）：在一个恒星年里，地球相对于恒星比相对于太阳多转一圈（P / 恒星日 − P / 86 400 s ≈ 1）。

## 5. Results · 结果

Filled after running.

运行后填写。

## 6. Referee notes · 审稿意见

Filled after the independent referee.

独立审稿后填写。

## 7. Open questions · 开放问题

- Can a modern astrometric data set (VLBI, Gaia epoch astrometry) give κ with independently bounded systematics, without the ephemeris velocity it is usually reduced with? That would push the measurement frontier of `z11.distance_precision`.
  现代天体测量数据（VLBI、Gaia 单历元天体测量）能否给出系统误差有独立界定的 κ，而不依赖通常用来归算它的历表速度？这会推进 `z11.distance_precision` 的测量边界。

## 8. Exploring via chat · 对话探索

Filled with the implementation.

随实现一起填写。
