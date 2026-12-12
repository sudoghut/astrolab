# Zero-assumption Z11 · Sky geometry and time · 零预设 Z11 · 天空的几何与时间

> Bilingual in one file: each English paragraph is followed by its Chinese counterpart; English is authoritative (rule for the zero-assumption series, AGENTS.md section 2). Web page online: [https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/)
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准（零预设系列的规则，AGENTS.md 第二条）。

> First main-line unit of the zero-assumption series. Follows **framework v1** ([Z00](../013-z00-zero-assumption-framework/README.md), 2026-12-12); the admission classes, the certainty criterion C1–C4 (k = 5) and the ledger format are Z00's and are not repeated here. Sections 1–4 are the pre-registration (2026-12-12). Work plan: [design/030](../../design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md). Handbook: [wiki Study-014-z11-sky-geometry-and-time](https://github.com/sudoghut/astrolab/wiki/Study-014-z11-sky-geometry-and-time).
>
> 零预设系列的第一个主线单元。遵循**总纲 v1**（[Z00](../013-z00-zero-assumption-framework/README.md)，2026-12-12）；准入类别、确定性判据 C1–C4（k = 5）与账本格式都以 Z00 为准，这里不重复。第 1–4 节是预注册（pre-registration）（2026-12-12）。工作计划：[design/030](../../design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md)。手册：[Wiki 页面 Study-014-z11-sky-geometry-and-time](https://github.com/sudoghut/astrolab/wiki/Study-014-z11-sky-geometry-and-time)。

> **Framework v2 (2026-12-12).** Z00 moved to framework v2 (three-layer units: derivation, dialogue, exploration; T-103). This study was rerun under v2 with no change to any result; only `framework_version` in the results changed. The unit's pre-registration above stays as written under v1. Its rewrite to the v2 standard (the chapter as a textbook, a dialogue layer and an exploration layer, each pre-registered as a dated addition) is T-104.
>
> **总纲 v2（2026-12-12）。** Z00 升级为总纲 v2（单元三层：推导、对话、探索；T-103）。本研究在 v2 下重跑，结果没有任何变化，只有结果中的 `framework_version` 改变。上面按 v1 写成的预注册保持原样。按 v2 标准重写本单元（章节写成教材，增加对话层与探索层，各自以带日期的补充预注册）是 T-104。

## 1. Question · 问题

From the positions of stars, clocks and the laboratory-tested speed of light alone, without the IAU constants derived from the astronomical unit, how far is the Earth from the Sun, and which assumptions does the answer still stand on?

只用恒星的位置、时钟和实验室检验过的光速，不用由天文单位导出的 IAU 常数，地球离太阳多远？这个答案还依赖哪些假设？

The unit brings in two knowledge blocks: K01 (geometry and timekeeping: angles, the SI second) and K02 (the speed of light is finite and the same in every direction and for every source). The sky offers three motions that need no physics to see: the whole sky turns once a **sidereal day**; the Sun moves eastward among the stars and returns after a **sidereal year**; and every star traces a small yearly loop of about 20 arcseconds, the **annual aberration** found by Bradley in 1729. Aberration is the step that turns angles into a length: a star's direction shifts toward the observer's velocity by the angle v/c, so the size of the loop measures Earth's speed, and speed times the year measures the orbit.

本单元引入两个知识块（knowledge block）：K01（几何与计时：角度、SI 秒）与 K02（光速有限，且在各个方向、对各种光源都相同）。天空有三种不需要物理就能看到的运动：整个天空每个**恒星日（sidereal day）**转一圈；太阳在恒星之间向东移动，每个**恒星年（sidereal year）**回到原处；每颗恒星每年画出一个约 20 角秒的小圈，即布拉德雷（Bradley）1729 年发现的**周年光行差（annual aberration）**。光行差是把角度变成长度的那一步：恒星的方向朝观测者速度的方向偏转 v/c 的角度，所以小圈的大小量出地球的速度，速度乘以一年量出轨道。

## 2. Hypothesis and decision criteria · 假设与判据

> **Amendment 2026-12-12 (before merge, after a smoke run had been seen).** Gate-1 review round 1 of the pre-registration found that the classical aberration template, taken as exact, already contains Kepler's first two laws (the converse of Hamilton's hodograph theorem), and that ρ comes from a dynamical ephemeris. Sections 2–4 were rewritten: the template is a measured pattern with a stated tolerance whose failure is a disjunct; the rotation of the star frame is a second disjunct; ρ is pipeline-trusted `O` with a floor justified by numbers. The interval widened; the verdict rule did not change. Details in `log.md`.
>
> **Amendment 2 (2026-12-12, after the first run, from the independent referee and gate-2 review; before merge).** The referee found that a template whose amplitude was tied to the measured κ interval absorbed the κ measurement: an error in κ would only switch which disjunct held, so the certain entry could never be falsified by κ. The template is now shape-only (for some K, the pattern holds to w, and an error-free classical reduction returns K to w), and κ, as `O` at 5σ plus the floor, bounds the classical amplitude. The epochs are aligned (ρ from 1900, inside the epoch of the primary κ; the statement says "around 1900"); the frame rotation's term in the measured rate is bounded by ρ; planarity is a Lean premise. The interval widened from 148.5–151.0 to 148.0–151.5 million km; the verdict rule did not change. Details in `log.md`.
>
> **修订 2026-12-12（合并之前，已看过一次试运行的结果）。** 预注册的第 1 闸第 1 轮审查发现：经典光行差样式如果当作精确成立，本身就含有开普勒第一、第二定律（哈密顿速端曲线定理（Hamilton's hodograph theorem）的逆命题）；ρ 来自动力学历表。第 2–4 节因此改写：样式是一个带容差的测量样式，它不成立是析取式的一支；恒星参考架的转动是另一支；ρ 是信任管线的 `O`，下限用数字说明。区间变宽，判定规则不变。细节见 `log.md`。
>
> **修订 2（2026-12-12，首次运行之后，来自独立审稿与第 2 闸审查；合并之前）。** 审稿人指出：样式的幅度与测得的 κ 区间绑在一起，就把 κ 的测量吸收进了样式：κ 有误差只会改变哪一支成立，确定条目永远不会因 κ 而出错。现在样式只讲形状（存在一个 K，样式在 w 以内成立，且无误差的经典归算在 w 以内返回 K），而 κ 作为 `O`、取 5σ 加下限，界定经典幅度。时代对齐（ρ 取 1900 年，在主值 κ 的观测时代之内；陈述写明"1900 年前后"）；参考架转动在测得的角速度中的一项用 ρ 界定；平面性成为 Lean 前提。区间由 148.5–151.0 变宽为 148.0–151.5 百万千米；判定规则不变。细节见 `log.md`。

### 2.1 What the unit decides · 本单元判定什么

The run decides one certain entry and records four frontier entries (ledger format: Z00 section 2.6, plan 030 section 10). All velocities are geocentric (the published κ values are reduced for diurnal aberration, about 0.3″) and are taken relative to the frame in which the directions of the reference stars are fixed (the *star frame*).

运行判定一个确定条目，并记下四个边界条目（账本格式：Z00 第 2.6 节，计划 030 第 10 节）。所有速度都是地心的（发表的 κ 值已扣除周日光行差（diurnal aberration），约 0.3″），并相对于参考恒星方向固定的参考架（*恒星参考架*）。

- **`z11.sun_distance`** (target: `certain`). Around 1900 (the epoch of the primary aberration programme), averaged over the Sun's longitude, the Earth–Sun distance lies between `D_lo` and `D_hi`, **or** Earth's motion departs from the classical aberration pattern by more than `w = 0.1 km/s` (there is no amplitude K such that Earth's velocity relative to the Sun follows K(t̂ − ⟨t̂⟩) to within w all year and a classical reduction of error-free star positions returns K to within w), **or** the star frame rotates relative to inertial space by more than `Ω = 1″` per year. `D_lo` and `D_hi` are computed by section 4 at the conservative ends; the entry is certain if C1–C4 hold, that is if the Lean module proves `certain_sufficient` and the interval arithmetic gives a finite interval with `D_lo > 0`. If it does not (a missing input, `ρ_hi ≥ 1 + π`, `K_lo(1 − s_max²) ≤ w`, `D_lo ≤ 0`, or the Sun's largest ecliptic latitude in the Horizons series at or above 1″), the entry is recorded as a measurement frontier ("cannot determine"); so it is too if the comparison below fails.
  **`z11.sun_distance`**（目标：`certain`）。在 1900 年前后（主值光行差观测项目的时代），按太阳黄经平均的日地距离介于 `D_lo` 与 `D_hi` 之间，**或者**地球的运动偏离经典光行差样式超过 `w = 0.1 km/s`（不存在一个幅度 K，使地球相对于太阳的速度全年在 w 以内遵循 K(t̂ − ⟨t̂⟩)，且对无误差的恒星位置做经典归算返回的幅度与 K 相差不超过 w），**或者**恒星参考架相对于惯性空间每年转动超过 `Ω = 1″`。`D_lo`、`D_hi` 由第 4 节在保守端算出；C1–C4 成立（Lean 模块证明 `certain_sufficient`，区间算术给出 `D_lo > 0` 的有限区间）时条目确定。否则（缺少输入、`ρ_hi ≥ 1 + π`、`K_lo(1 − s_max²) ≤ w`、`D_lo ≤ 0`，或 Horizons 序列中太阳的最大黄纬达到或超过 1″），条目记为测量边界（"无法判定"）；下面的对照不符时也是如此。
- **`z11.velocity_template`** (frontier, inference): the first disjunct's alternative excluded, "for some amplitude K, Earth's velocity relative to the Sun follows the pattern K(t̂ − ⟨t̂⟩) to 0.1 km/s all year, and a classical reduction of error-free star positions returns K to 0.1 km/s". It is `H` here. The programmes fitted the amplitude of the pattern of Earth's velocity relative to the stars, weighted by when they observed; they did not test its shape to 0.1 km/s at every phase, and the shape includes the Sun keeping up with the Earth. The measured κ is not part of this entry: it enters `z11.sun_distance` as `O`, so an error in κ larger than 5σ plus the floor would make the certain entry wrong. Exact, the pattern is equivalent to Kepler's first two laws; excluding departures needs dynamics (Z12) or a modern test of the shape.
  **`z11.velocity_template`**（边界，推理）：第一支被排除，即"存在一个幅度 K，使一年中地球相对于太阳的速度都在 0.1 km/s 以内遵循样式 K(t̂ − ⟨t̂⟩)，且对无误差的恒星位置做经典归算返回的幅度与 K 相差不超过 0.1 km/s"。它在这里是 `H`。观测项目拟合的是地球相对于恒星的速度样式的幅度，并按观测时间加权，并没有在每个相位上把样式的形状检验到 0.1 km/s；样式中也包含太阳跟得上地球。测得的 κ 不在这个条目里：它作为 `O` 进入 `z11.sun_distance`，所以 κ 的误差若超过 5σ 加下限，确定条目就会出错。精确成立时，这个样式等价于开普勒第一、第二定律；排除偏离需要动力学（Z12）或对形状的现代检验。
- **`z11.star_frame`** (frontier, inference): the second disjunct's alternative excluded, "the star frame rotates by less than 1″ per year relative to inertial space". `H` here; it needs the extragalactic frame or a dynamical (gyroscopic) comparison (frontier exit of Z11).
  **`z11.star_frame`**（边界，推理）：第二支被排除，即"恒星参考架相对于惯性空间每年转动不到 1″"。它在这里是 `H`；需要河外参考架或动力学（陀螺）比较（Z11 的前沿出口）。
- **`z11.au`** (frontier, inference, with a Lean module proving `certain_insufficient`): the astronomical unit, the semi-major axis of Earth's orbit, lies between `D_lo` and `D_hi / sqrt(1 − s_max²)`. Beyond the distance it needs the template, the non-rotating frame, and Kepler's first and second laws (an ellipse with the Sun at a focus, swept at a constant areal rate; `H` until Z12), under which the longitude-averaged distance is the semi-minor axis and s the eccentricity.
  **`z11.au`**（边界，推理，Lean 模块证明 `certain_insufficient`）：天文单位（地球轨道的半长轴）介于 `D_lo` 与 `D_hi / sqrt(1 − s_max²)` 之间。除了距离，它还需要样式成立、参考架不转动，以及开普勒第一、第二定律（太阳位于一个焦点的椭圆，面积速度恒定；在 Z12 之前是 `H`）；在这两条定律下，按黄经平均的距离就是半短轴，s 就是偏心率。
- **`z11.distance_precision`** (frontier, measurement): the target beyond it: a narrower interval for the distance from aberration alone than the one above. Precision runs out because the classical aberration programmes disagree with each other by more than their stated errors (section 3, the floor).
  **`z11.distance_precision`**（边界，测量）：边界之外的目标：只用光行差把距离定在比上面更窄的区间内。精度不够，是因为经典的光行差观测项目彼此之间的差异大于它们自报的误差（第 3 节，系统误差下限）。

Comparison, not input: after the run the semi-minor axis implied by the IAU 2012 astronomical unit (149 597 870.7 km, a defined number that differs from Earth's semi-major axis at the 10⁻⁵ level, which does not matter here) and eccentricity 0.0167 is compared with the interval. If it falls outside, the certain entry is demoted to a measurement frontier and the cause is investigated and reported before anything else; if inside, the comparison is only reported. The IAU 1976 derived constant of aberration (20.49552″, computed from the AU) is never an input.

只作对照、不作输入：运行之后，把由 IAU 2012 天文单位（149 597 870.7 km，是一个定义值，与地球轨道半长轴相差 10⁻⁵ 量级，这里无关紧要）与偏心率 0.0167 得到的半短轴与区间对照。若在区间之外，确定条目降级为测量边界，先查明原因并报告；若在区间之内，只作报告。IAU 1976 的导出光行差常数（20.49552″，由天文单位算出）从不作为输入。

### 2.2 Elimination · 排除法

Not used in this unit. The disjunction of `z11.sun_distance` is forced by C1, not by an attempted elimination; the provisional elimination method (Z00 2.5) waits for a unit that needs it (expected Z14).

本单元不用排除法。`z11.sun_distance` 的析取式是 C1 迫使的，不是排除法的尝试；排除法的暂行工作方法（Z00 2.5）等到需要它的单元（预计 Z14）。

### 2.3 Narrowing of the framework goal · 对总纲目标的收窄

The framework's Z11 goal says aberration and the speed of light give "the astronomical unit". This unit deliberately narrows that: what is certain is the longitude-averaged distance; the AU as a semi-major axis needs the orbit's shape and stays on the inference frontier until Z12. The Z00 syllabus records the narrowing when Z11 closes.

总纲中 Z11 的目标说光行差加光速给出"天文单位"。本单元有意收窄：确定的是按黄经平均的距离；作为半长轴的天文单位需要轨道的形状，在 Z12 之前留在推理边界上。Z11 收尾时在 Z00 的大纲中记下这一收窄。

## 3. Data (with size estimate) · 数据（附大小估计）

| Input · 输入 | Class · 类别 | Source · 出处 | Value used · 取值 | Size · 大小 |
|---|---|---|---|---|
| constant of aberration κ (primary) · 光行差常数 κ（主值） | `O` | Doolittle 1912, AJ 27, 115 (1912AJ.....27..115D): Sayre and Flower Observatories, zenith telescope and Wharton instrument, 1889–1911, 22 series · 塞尔与弗劳尔天文台，天顶仪与沃顿仪，1889–1911，22 组 | 20.525″, probable error 0.0043″ → σ = 1.4826 × p.e. · 概然误差 0.0043″ → σ = 1.4826 × 概然误差 | 0 (paper value · 论文数值) |
| determinations for the floor · 用于下限的测定值 | `O` | Böhme & Fricke 1965, IAU Symp. 21, 269, Table IX (compilation, reduced to 1900); Chandler 1903, AJ 23, 1 · 汇编表，归算到 1900 | see 4.2 · 见 4.2 | 0 |
| sidereal year P · 恒星年 P | `O` (pipeline trust, mean value) · （信任管线，平均值） | IERS, Earth-orientation constants (hpiers.obspm.fr/eop-pc/models/constants.html) | 365.256 363 004 d (of 86 400 s) | 0 |
| sidereal day (reported, not used in the distance) · 恒星日（报告，不用于距离） | `O` | same page · 同上 | 86 164.090 530 832 88 s | 0 |
| the Sun's daily motion among the stars over one year · 一年中太阳在恒星间的每日移动 | `O` (pipeline trust) · （信任管线） | JPL Horizons API: Sun (10) from the geocentre (500@399), observer ecliptic longitude (quantity 31), 1900-01-01 to 1901-01-01 (inside the epoch of the primary κ), 1 d step · 地心看太阳，观测者黄经，1900 年（在主值 κ 的观测时代之内），一日一步 | ρ = max / min of the daily motion · 每日移动的最大值与最小值之比 | ~370 rows, < 60 KB · 约 370 行 |
| speed of light c · 光速 c | `L` (K02) | SI defining constant, 299 792 458 m/s exact (BIPM); its isotropy: Herrmann et al. 2009 (PRD 80, 105011, arXiv:1002.1284, Δc/c ~ 10⁻¹⁷); its independence of the laboratory's velocity: Tobar et al. 2010 (PRD 81, 022003, arXiv:0912.2803, Kennedy–Thorndike) · SI 定义常数；各向同性的检验；与实验室速度无关的检验 | exact · 精确 | 0 |
| SI second · SI 秒 | `M`/`O` (K01) | BIPM, caesium-133 hyperfine frequency 9 192 631 770 Hz exact · 铯-133 超精细频率 | — | 0 |

Total download: one Horizons query under 60 KB, through `ctx.http` (cached, provenance recorded). Literature values are registered compressed products (C4); each was read in the source named above during verification (log.md 2026-12-12).

下载总量：一次 Horizons 查询，小于 60 KB，经 `ctx.http`（有缓存与来源记录）。文献数值是登记过的压缩数据产品（C4）；核实时在上表所列出处中读过（log.md 2026-12-12）。

**On ρ and pipeline trust.** Z00's admission table says that `O` "implies trust in the instrument and its pipeline, whose known systematics enter as floors" (Z00 2.1; plan 030 section 2.1 gives the Gaia parallax pipeline as the example), while `O` is measured "without a physical model of the source". The ephemeris is used here as a pipeline that represents the observed positions of the Sun; its gravity model serves to interpolate them. Whether a dynamical ephemeris may count as such a pipeline is a framework-level question (Z00 section 7 leaves the itemising of pipeline trust open); this unit takes it so, discloses it, and asks the user to confirm at close-out. ρ is a ratio of daily angular motions, so it does not depend on the AU, and the result is weakly sensitive to it: `D_lo` moves by s_max² ≈ 10⁻³. The floor of 0.03 is about ten times the sum of the effects listed below. A frame-independent, model-free source of ρ (direct solar meridian observations) would remove the pipeline trust and is listed in section 7.

**关于 ρ 与对管线的信任。** Z00 的准入表说 `O`“隐含对仪器与管线的信任，已知的管线系统误差作为下限计入”（Z00 2.1；计划 030 第 2.1 节以 Gaia 视差管线为例），同时 `O` 是“不需要关于源的物理模型”测得的量。这里把历表当作表示观测到的太阳位置的管线来用；其中的引力模型用来在观测之间插值。动力学历表能否算作这样的管线，是总纲层面的问题（Z00 第 7 节把管线信任的逐项列出留作开放问题）；本单元按“能”处理，如实说明，并在收尾时请用户确认。ρ 是每日角运动之比，与天文单位无关，而且结果对它不敏感：`D_lo` 只移动 s_max² ≈ 10⁻³。0.03 的下限约为下列各项之和的十倍。不依赖参考架与模型的 ρ 来源（直接的太阳子午观测）可以去掉对管线的信任，列在第 7 节。

**Floors (δ_sys) and disjunct sizes, fixed here.** · **系统误差下限（δ_sys）与析取支的大小，在此固定。**

- κ: the stated errors of the classical programmes are far smaller than their disagreements (Kulikov 20.5120″ ± 0.0021″ p.e. and Morgan 20.479″ ± 0.008″ p.e. differ by 0.033″). Rule: δ_sys(κ) = the largest |κ_i − κ_primary| over the determinations listed in 4.2 (those of Böhme & Fricke's Table IX made or re-reduced in the twentieth century, plus Chandler's 1903 mean). Including a determination made by a method not yet admitted (Spencer Jones's radial-velocity value) only widens the floor, so it is included. The same floor covers star-to-star differences in κ, so the independence of c from the source's velocity is not needed beyond what the programmes' agreement shows.
  κ：经典观测项目自报的误差远小于它们之间的差异（Kulikov 20.5120″ ± 0.0021″ 与 Morgan 20.479″ ± 0.008″ 相差 0.033″，均为概然误差）。规则：δ_sys(κ) 取 4.2 所列测定值（Böhme & Fricke 表 IX 中在二十世纪测定或重新归算的值，加上 Chandler 1903 年的平均值）相对主值之差的最大绝对值。用尚未准入的方法得到的测定值（Spencer Jones 的视向速度值）只会加宽下限，所以也计入。同一个下限也覆盖不同恒星之间 κ 的差异，所以除了观测项目之间的一致性已经表明的以外，不需要再假设光速与光源速度无关。
- P: δ_sys = 0.01 d (amended at gate-1 round 3 from 0.001 d; the statement did not change). The identity needs λ to advance by exactly 2π over the interval, while the IERS value is a mean sidereal year from planetary theory (pipeline trust, as for ρ). In a particular year the geocentric Sun returns to the same star earlier or later than the mean by a few 10⁻³ d: the geocentre's monthly motion (6.4″) is up to 0.0018 d at each end, and Venus and Jupiter shift the longitude by a few arcseconds. Smaller effects, of order 10⁻⁵ d: days of UT1 versus SI seconds (length-of-day excess 1–2 ms per day, IERS/USNO, under 10⁻⁵ d per year) and the reference of "fixed stars" at different epochs.
  P：δ_sys = 0.01 d（第 1 闸第 3 轮由 0.001 d 修订；陈述不变）。恒等式要求 λ 在积分区间内恰好前进 2π，而 IERS 的值是由行星理论得到的平均恒星年（与 ρ 一样信任管线）。在具体某一年，地心看到的太阳回到同一颗恒星的时刻比平均值早或晚几个 10⁻³ d：地心的月运动（6.4″）在两端各至多 0.0018 d，金星与木星使黄经偏移几个角秒。更小的效应是 10⁻⁵ d 量级：UT1 的日与 SI 秒的日之差（日长超出 1–2 ms/日，IERS/USNO，每年不到 10⁻⁵ d），以及不同历元的"恒星"参照之差。
- ρ: δ_sys = 0.03 added to the measured ratio. Effects on the ratio: precession in longitudes of date (0.14″ per day of about 3550″, 4 × 10⁻⁵), nutation (below 2 × 10⁻⁵), the geocentre's monthly motion about the Earth–Moon barycentre (6.4″ amplitude, up to 1.5″ per day, 8 × 10⁻⁴ on the ratio), and an ephemeris error of 1″ per daily position against the observations (1.2 × 10⁻³): together below 3 × 10⁻³.
  ρ：在测得的比值上加 δ_sys = 0.03。对比值的影响：瞬时黄经中的岁差（每日 0.14″，约占 3550″ 的 4 × 10⁻⁵），章动（低于 2 × 10⁻⁵），地心绕地月质心的月运动（幅度 6.4″，每日至多 1.5″，对比值的影响 8 × 10⁻⁴），以及历表每日位置相对观测 1″ 的误差（1.2 × 10⁻³）：合计低于 3 × 10⁻³。
- w = 0.1 km/s and Ω = 1″ per year are the sizes of the excluded alternatives in the disjunction, not floors; they are fixed here. For scale only (not used): the geocentre's monthly motion is 0.013 km/s; a star-frame rotation of 1″ per year, entering in P and in the measured rate, changes the result by about 1.6 × 10⁻⁶ of itself. The referee checked the sensitivity to ρ: the bound on the distance still contains the comparison value for ρ_hi up to 1.3, three times the excess used here.
  w = 0.1 km/s 与 Ω = 每年 1″ 是析取式中被排除的那几支的大小，不是下限；在此固定。仅供参考（不使用）：地心的月运动为 0.013 km/s；恒星参考架每年 1″ 的转动在 P 与测得的角速度中各进入一次，使结果改变其自身的约 1.6 × 10⁻⁶。审稿人核查了对 ρ 的敏感度：ρ_hi 直到 1.3（这里所用超出量的三倍）时，距离的界仍包含对照值。

## 4. Method · 方法

### 4.1 The chain from zero · 从零开始的推理链

1. **Aberration (K02, `L`).** Light reaches an observer moving with velocity v from a direction displaced toward v by the angle v⊥/c (to first order; the second-order term is about 10⁻⁸ and is covered by the floor). This follows from light having the same finite speed in every direction for a moving observer; the tests are those of section 3.
   **光行差（K02，`L`）。** 以速度 v 运动的观测者看到的光，方向朝 v 偏转 v⊥/c 的角度（一阶；二阶项约 10⁻⁸，由下限覆盖）。这来自光速对运动的观测者在各个方向上都相同而有限；检验见第 3 节。
2. **What the programmes measured (`O`), and the template.** The programmes reduced their observations with the classical pattern, displacement = κ·t̂(λ) plus constants, where λ is the Sun's longitude in the star frame and t̂(λ) the unit vector in the ecliptic 90° west of the Sun (the apex of Earth's motion), and fitted its amplitude κ. So `O` gives the classical amplitude κc of the varying part of Earth's velocity relative to the star frame, as the classical reduction sees it; K is kept for the template's amplitude below. The measurement, at 5σ plus the floor, bounds the amplitude κ_cl that a classical reduction of error-free positions over the observing epoch around 1900 would return. The **template** is the statement that for some K, Earth's velocity relative to the Sun is K(t̂ − ⟨t̂⟩) to within w at every time of the year (⟨ ⟩ the time average over one sidereal year P), and |κ_cl c − K| ≤ w. It bridges two gaps that the measurement alone does not: κ concerns the velocity relative to the stars, not the Sun, and a least-squares κ is weighted by the observing epochs. So K ∈ [κ_lo c − w, κ_hi c + w], and an error in κ beyond its interval falsifies the conclusion instead of switching the disjunct. The programmes did not test the template's shape to w at every phase, and taken exactly it implies Kepler's first two laws; so it is not `O`, it is the first disjunct.
   **观测项目测到了什么（`O`），以及样式。** 观测项目用经典样式归算观测：位移 = κ·t̂(λ) 加常数，λ 是太阳在恒星参考架中的黄经，t̂(λ) 是黄道上太阳以西 90° 的单位矢量（地球运动的向点（apex））；它们拟合的是幅度 κ。所以 `O` 给出经典归算所见的、地球相对于恒星参考架的速度中变化部分的经典幅度 κc；K 留给下面样式中的幅度。测量取 5σ 加下限，界定的是对 1900 年前后观测时代的无误差位置做经典归算会返回的幅度 κ_cl。**样式**指的是：存在一个 K，使一年中每个时刻，地球相对于太阳的速度都在 w 以内等于 K(t̂ − ⟨t̂⟩)（⟨ ⟩ 是一个恒星年 P 上的时间平均），并且 |κ_cl c − K| ≤ w。它跨过测量本身跨不过的两处：κ 说的是相对于恒星而不是相对于太阳的速度，而且最小二乘的 κ 按观测时间加权。于是 K ∈ [κ_lo c − w, κ_hi c + w]；κ 的误差若超出其区间，结论就会出错，而不是换一支成立。观测项目并没有在每个相位上把样式的形状检验到 w；而且样式精确成立时就推出开普勒第一、第二定律；所以它不是 `O`，而是析取式的第一支。
3. **Kinematics (`M`).** If the template holds and the star frame does not rotate (to Ω), the component of Earth's velocity relative to the Sun along t̂ equals r·dλ/dt (r the Earth–Sun distance; the Sun's direction λ is measured, the motion lies in the ecliptic). Integrating over one year gives
   **运动学（`M`）。** 若样式成立、恒星参考架不转动（在 Ω 以内），地球相对于太阳的速度沿 t̂ 的分量等于 r·dλ/dt（r 为日地距离；太阳的方向 λ 是测量量，运动在黄道面内）。对一年积分得到

   `r̄_λ = (P / 2π) · [ K (1 − s²) + w̄ ]`, with `s = |⟨t̂⟩|` and `|w̄| ≤ w`,

   where r̄_λ is the distance averaged over the Sun's longitude. No orbit shape, gravity or Kepler law is used beyond the template's tolerance; a frame rotation of Ω enters in P (factor 1 ∓ f, f = ΩP/2π) and in the measured rate dλ/dt, where it adds at most Ω·r to v·t̂; integrated, that is at most f·2π·r̄_t with r̄_t (the time average) ≤ ρ·r̄_λ, so P is replaced by P(1 − f)/(1 + ρf) and P(1 + f)/(1 − ρf). The motion lies in the ecliptic: the Sun's ecliptic latitude stays below 1″ (`O`, from the same Horizons series, recorded in the results).
   其中 r̄_λ 是按太阳黄经平均的距离。除了样式的容差之外，没有用到轨道形状、引力或开普勒定律；参考架以 Ω 转动时，它进入 P（因子 1 ∓ f，f = ΩP/2π），也进入测得的角速度 dλ/dt，给 v·t̂ 至多加上 Ω·r；积分后至多为 f·2π·r̄_t，而时间平均 r̄_t ≤ ρ·r̄_λ，所以 P 换成 P(1 − f)/(1 + ρf) 与 P(1 + f)/(1 − ρf)。运动在黄道面内：太阳的黄纬始终小于 1″（`O`，来自同一个 Horizons 序列，记在结果中）。
4. **Bounding s (`M` with `O`).** With f = dt/dλ between 1/ω_max and 1/ω_min and ρ = ω_max/ω_min the ratio of the Sun's fastest to slowest daily motion, `s ≤ (ρ − 1)/π`. (Proof: for any unit vector n, ∫cos(λ − φ) f dλ = ∫cos(λ − φ)(f − f_min) dλ ≤ 2(f_max − f_min), and P ≥ 2π f_min.)
   **界定 s（`M` 加 `O`）。** 设 f = dt/dλ 介于 1/ω_max 与 1/ω_min 之间，ρ = ω_max/ω_min 是太阳每日移动最快与最慢之比，则 `s ≤ (ρ − 1)/π`。（证明：对任意单位矢量 n，∫cos(λ − φ) f dλ = ∫cos(λ − φ)(f − f_min) dλ ≤ 2(f_max − f_min)，且 P ≥ 2π f_min。）

### 4.2 Conservative interval · 保守区间

- κ ∈ [κ_p − (5σ + δ_κ), κ_p + (5σ + δ_κ)] with κ_p = 20.525″, σ = 1.4826 × 0.0043″, δ_κ from the rule of section 3 over: Spencer Jones (Cookson floating zenith telescope 1911–36) 20.489; Spencer Jones (radial velocities 1906–08) 20.475; Morgan (USNO transit 1908–25) 20.479; Guinot (Paris astrolabe 1956–61) 20.511; Ševarlić (Belgrade zenith telescope 1949–57) 20.528; Kulikov (Pulkovo zenith telescope 1915–29) 20.5120; Romanskaja (Pulkovo 1929–41) 20.511; Struve 1840–42 as re-reduced by Vashchilina (1950) 20.4859; Chandler 1903, mean of 43 determinations, 20.521 (all ″, reduced to 1900 where the compilation does).
  κ ∈ [κ_p − (5σ + δ_κ), κ_p + (5σ + δ_κ)]，κ_p = 20.525″，σ = 1.4826 × 0.0043″，δ_κ 按第 3 节的规则取自：Spencer Jones（库克森浮动天顶仪 1911–36）20.489；Spencer Jones（视向速度 1906–08）20.475；Morgan（美国海军天文台中星仪 1908–25）20.479；Guinot（巴黎等高仪 1956–61）20.511；Ševarlić（贝尔格莱德天顶仪 1949–57）20.528；Kulikov（普尔科沃天顶仪 1915–29）20.5120；Romanskaja（普尔科沃 1929–41）20.511；Vashchilina（1950）重新归算的 Struve 1840–42 值 20.4859；Chandler 1903 年 43 个测定的平均 20.521（单位均为角秒，汇编表归算到 1900 年的按其归算）。
- P ∈ [P_0 − δ_P, P_0 + δ_P], the ends replaced by P(1 − f)/(1 + ρ_hi f) and P(1 + f)/(1 − ρ_hi f), f = ΩP/2π; ρ_hi = ρ_measured + δ_ρ; w = 0.1 km/s; c exact.
  P ∈ [P_0 − δ_P, P_0 + δ_P]，两端换成 P(1 − f)/(1 + ρ_hi f) 与 P(1 + f)/(1 − ρ_hi f)，f = ΩP/2π；ρ_hi = ρ_测得 + δ_ρ；w = 0.1 km/s；c 为精确值。
- The identity is monotone in K, P, s and w̄, so `D_lo = (P_lo/2π)[K_lo(1 − s_max²) − w]` and `D_hi = (P_hi/2π)(K_hi + w)`, with `K_lo = κ_lo c − w`, `K_hi = κ_hi c + w` and `s_max = (ρ_hi − 1)/π` (monotone while K_lo(1 − s_max²) > w).
  恒等式对 K、P、s、w̄ 单调，所以 `D_lo = (P_lo/2π)[K_lo(1 − s_max²) − w]`，`D_hi = (P_hi/2π)(K_hi + w)`，`K_lo = κ_lo c − w`，`K_hi = κ_hi c + w`，`s_max = (ρ_hi − 1)/π`（在 K_lo(1 − s_max²) > w 时单调）。
- The Lean thresholds round each input outward (κ to 0.001″, P to 0.001 d, ρ to 0.01) and `run.py` recomputes D_lo and D_hi from the rounded thresholds; the statement's bounds round those outward to 0.1 million km.
  Lean 中的阈值把每个输入向外取整（κ 到 0.001″，P 到 0.001 d，ρ 到 0.01），`run.py` 用取整后的阈值重算 D_lo 与 D_hi；陈述中的界再向外取整到 0.1 百万千米。

### 4.3 Ledger and Lean · 账本与 Lean

`results/ledger.json` holds the five entries of 2.1. Two Lean modules in `ledger/`: `SunDistance.lean` (z11.sun_distance; premises: the κ ends, the P ends, ρ_hi and the Sun's largest ecliptic latitude as `OBS` with `NUM` bindings, the aberration law as `LAW[K02]`, the identity and its bound as `MATH` under the two atoms "template holds" and "frame steady"; conclusion "distance in range, or the template fails, or the frame rotates"; proves `certain_sufficient`) and `AuSemimajor.lean` (z11.au; premises: `DER[z11.sun_distance]`, `HYPO` template, `HYPO` steady frame, `HYPO` Kepler's first and second laws, `OBS` ρ_hi, `MATH`; proves `certain_insufficient`). **What Lean checks and what it does not.** Lean core has no real numbers (plan 030 section 4.4). The calculation from the thresholds to the distance interval, the identity of 4.1 and the bound on s are done outside Lean: in `run.py` with interval arithmetic, and checked by the conclusion tests (an independent recomputation of 4.2 from the saved inputs, and the identity on simulated orbits). They enter Lean as one `MATH` premise, so `certain_sufficient` proves that the conclusion follows from the stated premises and that every input is `OBS`, `LAW` or `MATH`, while the `NUM` bindings tie the thresholds to the results. It does not prove the numerical step itself. Z00's run is repeated in the same PR so that `ledger_all.json` includes Z11, and Z00's syllabus records Z11 as done, the narrowing of 2.3, and the K01 and K02 evidence verified.

`results/ledger.json` 收录 2.1 的五个条目。`ledger/` 中两个 Lean 模块：`SunDistance.lean`（z11.sun_distance；前提：κ 的两端、P 的两端、ρ_hi 与太阳的最大黄纬为带 `NUM` 绑定的 `OBS`，光行差定律为 `LAW[K02]`，恒等式及其界为 `MATH`，以"样式成立"与"参考架不转"两个原子为条件；结论"距离在区间内，或者样式不成立，或者参考架转动"；证明 `certain_sufficient`）与 `AuSemimajor.lean`（z11.au；前提：`DER[z11.sun_distance]`、`HYPO` 样式、`HYPO` 参考架不转、`HYPO` 开普勒第一、第二定律、`OBS` ρ_hi、`MATH`；证明 `certain_insufficient`）。**Lean 检查什么、不检查什么。** Lean 核心库没有实数（计划 030 第 4.4 节）。从阈值到距离区间的计算、4.1 的恒等式与 s 的界都在 Lean 之外完成：在 `run.py` 中用区间算术算出，由结论测试核对（按 4.2 从保存的输入独立重算，以及在模拟轨道上核对恒等式）。它们作为一条 `MATH` 前提进入 Lean，所以 `certain_sufficient` 证明的是：结论由所列前提推出，且每个输入都是 `OBS`、`LAW` 或 `MATH`；`NUM` 绑定把阈值与结果连在一起。它并不证明数值这一步本身。在同一个 PR 中重跑 Z00，使 `ledger_all.json` 收入 Z11，并在 Z00 的大纲中把 Z11 记为完成，记下 2.3 的收窄，以及 K01 与 K02 的证据已核实。

### 4.4 Checks · 核查

- Recompute the interval from the saved inputs and the preregistered floors (conclusion tests).
  由保存的输入与预注册的下限重算区间（结论测试）。
- The identity of 4.1 with the template deviation made explicit, and the bound of step 4, on simulated closed orbits (one Kepler, two non-Kepler): for each orbit K is taken as the least-squares template amplitude, w as the largest deviation, and r̄_λ must lie in (P/2π)[K(1 − s²) − w, K(1 − s²) + w]; for the Kepler orbit w is zero to numerical precision.
  在模拟的闭合轨道（一个开普勒、两个非开普勒）上核对显式写出样式偏离的 4.1 恒等式与第 4 步的界：对每条轨道，K 取样式幅度的最小二乘值，w 取最大偏离，r̄_λ 必须落在 (P/2π)[K(1 − s²) − w, K(1 − s²) + w] 之内；对开普勒轨道 w 在数值精度内为零。
- A consistency fact, reported not used: in one sidereal year Earth turns one more time relative to the stars than relative to the Sun (P / sidereal day − P / 86 400 s ≈ 1, the difference from 1 being the precession of the equinox to which the IERS sidereal day is referred).
  一个自洽事实（报告，不使用）：在一个恒星年里，地球相对于恒星比相对于太阳多转一圈（P / 恒星日 − P / 86 400 s ≈ 1，与 1 之差来自 IERS 恒星日所参照的春分点的岁差）。

## 5. Results · 结果

Run 2026-12-12, after amendment 2 ([web page](web/index.html); numbers in `results/sun_distance.json`, ledger in `results/ledger.json`).

2026-12-12 运行（修订 2 之后）（[网页](web/index.html)；数值见 `results/sun_distance.json`，账本见 `results/ledger.json`）。

| Quantity · 量 | Value · 值 |
|---|---|
| κ interval (5σ + floor) · κ 区间（5σ + 下限） | 20.4431–20.6069″ (σ = 0.0064″, floor 0.050″ from Spencer Jones's radial-velocity value · 下限 0.050″ 来自 Spencer Jones 的视向速度值) |
| K, the varying part of Earth's speed relative to the Sun (from κ_lo c − w to κ_hi c + w) · 地球相对于太阳的速度变化部分的大小（κ_lo c − w 至 κ_hi c + w） | 29.61–30.05 km/s |
| Sun's daily motion (Horizons, 1900) · 太阳每日移动 | 0.95313–1.01985 °/d, ρ = 1.0700, ρ_hi = 1.1000, s_max = 0.0318 |
| sidereal year · 恒星年 | 365.256 363 ± 0.01 d; with the frame widening 365.2457–365.2670 d · 含参考架放宽后 365.2457–365.2670 d |
| Sun's largest ecliptic latitude (planarity) · 太阳的最大黄纬（平面性） | 0.79″ (< 1″) |
| **longitude-averaged Earth–Sun distance · 按黄经平均的日地距离** | **148.08–151.44 million km (from the Lean thresholds 148.04–151.45, rounded outward); statement 148.0–151.5, around 1900 · 百万千米（由 Lean 阈值 148.04–151.45，向外取整）；陈述取 148.0–151.5，1900 年前后** |
| AU (frontier) · 天文单位（边界） | 148.0–151.6 million km · 百万千米 |

- **`z11.sun_distance` is certain** (around 1900; a three-way disjunction: the distance interval, or the aberration pattern fails by more than 0.1 km/s, or the star frame rotates by more than 1″ per year). Lean proves `certain_sufficient` (the logical structure and the classes; the numerical step is checked by the tests, see 4.3); all `NUM` bindings hold.
  **`z11.sun_distance` 确定**（1900 年前后；三支析取式：距离区间，或者光行差样式偏离超过 0.1 km/s，或者恒星参考架每年转动超过 1″）。Lean 证明了 `certain_sufficient`（逻辑结构与类别；数值这一步由测试核对，见 4.3）；所有 `NUM` 绑定成立。
- `z11.au` lies beyond the inference frontier: Lean proves `certain_insufficient` (it needs the pattern, the steady frame and Kepler's first and second laws). `z11.velocity_template` and `z11.star_frame` are the inference-frontier entries; `z11.distance_precision` is the measurement frontier: the classical programmes disagree by up to 0.050″, about eight times the primary value's σ.
  `z11.au` 在推理边界之外：Lean 证明了 `certain_insufficient`（它需要样式、参考架不转与开普勒第一、第二定律）。`z11.velocity_template` 与 `z11.star_frame` 是推理边界条目；`z11.distance_precision` 是测量边界：经典观测项目之间相差多达 0.050″，约为主值 σ 的八倍。
- Comparison (not an input): the semi-minor axis implied by the IAU astronomical unit and e = 0.0167, 149.577 million km, lies inside the certain interval; the AU itself, 149.598, lies inside the frontier interval. The IAU 1976 derived κ, 20.49552″, lies inside the κ interval.
  对照（不是输入）：由 IAU 天文单位与 e = 0.0167 得到的半短轴 149.577 百万千米在确定区间内；天文单位本身 149.598 在边界区间内。IAU 1976 的导出 κ 值 20.49552″ 在 κ 区间内。
- A lesson the floor encodes: the Kulikov value alone with its stated error (20.5120″ ± 0.0021″ p.e.) at 5σ gives 20.496–20.528″, which misses 20.4955″. Five sigma of a stated error does not protect against systematics; the disagreement between programmes does.
  下限所体现的一课：单用 Kulikov 的值与其自报误差（20.5120″ ± 0.0021″ 概然误差）取 5σ，得到 20.496–20.528″，漏掉了 20.4955″。自报误差的五倍 σ 防不住系统误差；观测项目之间的差异才能。
- Consistency fact: in one sidereal year Earth turns 1.0000388 more times relative to the stars than relative to the Sun; the excess is the precession of the equinox (50.3″ per year), to which the IERS sidereal day is referred.
  自洽事实：一个恒星年里，地球相对于恒星比相对于太阳多转 1.0000388 圈；超出的部分是春分点的岁差（每年 50.3″），IERS 的恒星日以春分点为参照。

## 6. Referee notes · 审稿意见

Independent referee, 2026-12-12 (a subagent that saw sections 1–4, the code, the Lean modules and the results, not sections 5–8 or the log). It re-derived the identity, the bound on s and the Kepler case, recomputed the interval, and found no physical effect near the margin (the comparison value lies 0.7 % above the lower end in the version it reviewed). Points and what was done:

独立审稿，2026-12-12（子智能体，看到第 1–4 节、代码、Lean 模块与结果，没有看第 5–8 节与日志）。它重推了恒等式、s 的界与开普勒情形，重算了区间，没有找到接近余量的物理效应（在它审查的版本中，对照值比下端高 0.7 %）。各点与处理：

1. **Major: the template absorbed the κ measurement.** With the amplitude tied to the measured interval inside the template, an error in κ only switched which disjunct held, so κ's 5σ and floor carried no weight in whether the entry was true. *Done* (amendment 2): the template is shape-only, κ bounds the classical amplitude as `O`, and K is within w of it. The interval widened to 148.0–151.5 million km.
   **主要：样式吸收了 κ 的测量。** 样式中幅度与测得的区间绑在一起，κ 的误差只会改变哪一支成立，κ 的 5σ 与下限对条目是否为真不起作用。*已处理*（修订 2）：样式只讲形状，κ 作为 `O` 界定经典幅度，K 在其 w 以内。区间变宽为 148.0–151.5 百万千米。
2. **Major: inputs from different epochs** (κ 1889–1911, ρ 2024, P a J2000 mean) assume the orbit did not change, a uniformity premise. *Done*: ρ is taken from 1900 (ρ = 1.0700 against 1.0694 for 2024), and the statement says "around 1900". The sidereal year changes by far less than its 0.01 d floor over a century.
   **主要：输入来自不同时代**（κ 1889–1911，ρ 2024，P 为 J2000 平均值），隐含轨道不变这一均匀性前提。*已处理*：ρ 取 1900 年（ρ = 1.0700，2024 年为 1.0694），陈述写明"1900 年前后"。恒星年在一个世纪里的变化远小于 0.01 d 的下限。
3. **Minor: the floor cannot bound a bias shared by the latitude-type programmes** (Doolittle, Ševarlić, Kulikov, Romanskaja and Guinot all lie 0.015–0.033″ above the modern value; annual refraction, the polar-motion annual term and the z-term alias with aberration). The bound covers the modern κ because Doolittle's own 5σ reaches it and the floor set includes other methods (USNO transit; radial velocities, which use Doppler, not yet an admitted block). With Kulikov as primary and a Pulkovo-only floor (Romanskaja) the κ interval only just contains 20.49552″, by 0.0001″; with Kulikov's stated error alone it misses by 0.0009″. The distance would contain the comparison in both cases. *Disclosed here*; the κ-level comparison is now a test of its own.
   **次要：下限界定不了纬度类观测项目共有的偏差**（Doolittle、Ševarlić、Kulikov、Romanskaja、Guinot 都比现代值高 0.015–0.033″；周年折射、极移的周年项与 z 项都会与光行差混叠）。界能包含现代 κ，是因为 Doolittle 自己的 5σ 已够到它，而且下限集合包含其他方法（美国海军天文台中星仪；视向速度，用到多普勒效应，尚不是已准入的知识块）。若以 Kulikov 为主值、只用普尔科沃的值（Romanskaja）作下限，κ 区间只以 0.0001″ 之差勉强包含 20.49552″；单用 Kulikov 的自报误差则以 0.0009″ 之差漏掉它。两种情况下距离都包含对照值。*在此说明*；κ 层面的对照现在是一个单独的测试。
4. **Minor: the floor set was fixed with the values in view**; nineteenth-century values (Struve's original 20.445 and others) are left out; a symmetric floor around an edge value wastes width (an envelope [min κ_i − 5σ, max κ_i + 5σ] would give a narrower upper end). Including Struve's original value gives 148.36–151.16 million km in the referee's version, still valid. *Not changed* (the rule is pre-registered); listed in section 7.
   **次要：下限集合是在看到数值的情况下定的**；十九世纪的值（Struve 原值 20.445 等）没有计入；围绕边缘值取对称下限浪费宽度（包络 [min κ_i − 5σ, max κ_i + 5σ] 的上端更窄）。在审稿人的版本中计入 Struve 原值得到 148.36–151.16 百万千米，仍然成立。*不改动*（规则已预注册）；列入第 7 节。
5. Note: the classical κ values are independent of the AU (fitted amplitudes of angular displacements); the chain is not circular. Agreed.
   注：经典 κ 值与天文单位无关（是角位移的拟合幅度）；推理链不循环。同意。
6. **Minor: ρ from Horizons is a dynamical model output** (apparent longitude of date; the ephemeris has Kepler's laws built in), so "pipeline trust" stretches `O`; but the distance is insensitive to it: any bound ρ ≤ 1.3 keeps the conclusion. *Disclosed* (section 3); the classification is put to the user at close-out, and a model-free ρ stays in section 7.
   **次要：Horizons 的 ρ 是动力学模型的输出**（瞬时视黄经；历表内含开普勒定律），说"信任管线"有些勉强；但距离对它不敏感：任何 ρ ≤ 1.3 的界都保持结论。*已说明*（第 3 节）；这一归类在收尾时交用户确认，不依赖模型的 ρ 留在第 7 节。
7. Note: the kinematics and the conservative ends are correct. Agreed.
   注：运动学与保守端都正确。同意。
8. Note: diurnal aberration, second-order terms, light deflection, parallax aliasing, the Sun's reflex, the geocentre's monthly motion, secular aberration and the year-to-year return are all far below the margin. Deflection (K11) and Doppler (K08) are not admitted blocks: their effects are covered by the floor, not used.
   注：周日光行差、二阶项、光线偏折、视差混叠、太阳的反射运动、地心的月运动、长期光行差与逐年回归的差异都远小于余量。偏折（K11）与多普勒（K08）不是已准入的知识块：它们的影响由下限覆盖，不被使用。
9. **Minor: Lean checks bookkeeping only, and planarity had no premise.** *Done*: `obs_plane` with a `NUM` binding; what Lean checks is stated in 4.3 (also raised by gate 2).
   **次要：Lean 只检查记账，平面性没有前提。** *已处理*：加入带 `NUM` 绑定的 `obs_plane`；Lean 检查什么见 4.3（第 2 闸也提出了）。
10. Note: the tests can fail; the parsing of the Horizons reply and the ρ value itself are not re-tested (ρ is reused from the results). *Partly done*: the κ comparison is tested; recomputing ρ from the cached reply is left open (the cache is outside the repository).
    注：测试可以失败；Horizons 回复的解析与 ρ 本身没有重测（ρ 取自结果）。*部分处理*：κ 的对照已测试；从缓存的回复重算 ρ 留待以后（缓存在仓库之外）。

## 7. Open questions · 开放问题

- The κ floor set (referee points 3–4): a rule fixed before seeing the values, including the nineteenth-century determinations, and an envelope floor instead of a symmetric one; and a bound on the shared annual systematic of the latitude-type programmes.
  κ 的下限集合（审稿第 3–4 点）：在看到数值之前定下的规则，计入十九世纪的测定值，用包络下限代替对称下限；以及纬度类观测项目共有的周年系统误差的界。
- A model-free source of ρ: direct solar meridian observations of the Sun's longitude over a year would remove the pipeline trust in the ephemeris (section 3).
  ρ 的不依赖模型的来源：一年中太阳黄经的直接子午观测可以去掉对历表管线的信任（第 3 节）。
- Can a modern astrometric data set (VLBI, Gaia epoch astrometry) give κ with independently bounded systematics, without the ephemeris velocity it is usually reduced with? That would push the measurement frontier of `z11.distance_precision`.
  现代天体测量数据（VLBI、Gaia 单历元天体测量）能否给出系统误差有独立界定的 κ，而不依赖通常用来归算它的历表速度？这会推进 `z11.distance_precision` 的测量边界。

## 8. Exploring via chat · 对话探索

How a coding agent answers "what if" questions about this study without touching `results/` (rules: AGENTS.md section 2). Every run reads the one Horizons file from the cache (about 23 KB); no knob fetches new data except the Horizons dates.

编程智能体怎样回答关于本研究的"如果……会怎样"，而不改动 `results/`（规则见 AGENTS.md 第二条）。每次运行都从缓存读那一个 Horizons 文件（约 23 KB）；除了 Horizons 的日期，没有哪个参数会取新数据。

| Knob (`PARAMS`) · 参数 | Meaning · 含义 | Safe range · 安全范围 | Data · 数据 |
|---|---|---|---|
| `k` | multiple of σ · σ 的倍数 | 1–10 | cache · 缓存 |
| `w_kms` | tolerance of the aberration pattern (disjunct) · 光行差样式的容差（析取支） | 0–1 | cache · 缓存 |
| `omega_arcsec_per_yr` | star-frame rotation allowed (disjunct) · 允许的恒星参考架转动（析取支） | 0–100 | cache · 缓存 |
| `year_floor_d` | floor on the sidereal year · 恒星年的下限 | 0–0.1 | cache · 缓存 |
| `rho_floor` | floor on ρ · ρ 的下限 | 0–1 | cache · 缓存 |
| `horizons_start`, `horizons_stop` | year of the daily-motion series · 每日移动序列的年份 | any year 1900–2100, one year long · 1900–2100 间任一年 | new query, about 23 KB · 新查询，约 23 KB |

- Rerun with an override: `python -m astrolab explore 014-z11-sky-geometry-and-time --tag <topic> --set w_kms=0.5` (outputs in `explore/<date>-<topic>/`, not committed; under a second).
  带覆盖值重跑：`python -m astrolab explore 014-z11-sky-geometry-and-time --tag <主题> --set w_kms=0.5`（输出在 `explore/<日期>-<主题>/`，不入库；不到一秒）。
- Analyses `run.py` does not cover: a script `explore/<name>.py` with `def main(ctx)`, run with `--script explore/<name>.py`. The functions `kappa_interval`, `distance_bounds` and `daily_motion_ratio` of `run.py` can be imported by path.
  `run.py` 没有覆盖的分析：在 `explore/<名>.py` 写带 `def main(ctx)` 的脚本，用 `--script explore/<名>.py` 运行。`run.py` 中的 `kappa_interval`、`distance_bounds`、`daily_motion_ratio` 可以按路径导入。
- Results files and keys: `results/sun_distance.json` — `kappa` (interval, floor and its source), `year`, `rho` (daily motion), `distance` (`lo_km`, `hi_km`, `from_thresholds`, statement bounds, `certain`), `thresholds` (Lean), `comparison`, `facts`; `results/ledger.json` — the five ledger entries; `results/summary.json`.
  结果文件与键：`results/sun_distance.json`——`kappa`（区间、下限及其来源）、`year`、`rho`（每日移动）、`distance`（`lo_km`、`hi_km`、`from_thresholds`、陈述的界、`certain`）、`thresholds`（Lean）、`comparison`、`facts`；`results/ledger.json`——五个账本条目；`results/summary.json`。
- Example questions: "How wide would the interval be with k = 3?" (`--set k=3`); "How tolerant of the pattern can we be before the interval loses the 1 % level?" (`--set w_kms=...`); "Is ρ different in 1950?" (`--set horizons_start=1950-01-01 horizons_stop=1951-01-01`); "What if only the Pulkovo programmes are used?" (a script that recomputes the κ interval with another floor set). The web page's "What if?" panel recomputes the interval in the browser for k, the κ floor, w and the ρ floor.
  示例问题："k = 3 时区间多宽？"（`--set k=3`）；"样式容差放到多大，区间就超出 1 % 的水平？"（`--set w_kms=...`）；"1950 年的 ρ 有没有不同？"（`--set horizons_start=1950-01-01 horizons_stop=1951-01-01`）；"只用普尔科沃的观测项目会怎样？"（写一个用别的下限集合重算 κ 区间的脚本）。网页的"如果……？"面板在浏览器中按 k、κ 下限、w 与 ρ 下限重算区间。
- Findings that change what we know go into `log.md` and the wiki page on a branch.
  改变认识的发现写进 `log.md` 与 Wiki 页面，走分支。
