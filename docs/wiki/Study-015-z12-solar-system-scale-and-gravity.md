# Z12 · Scale and gravity of the Solar System · 零预设 Z12 · 太阳系的尺度与引力

> Bilingual in one page: each English paragraph is followed by its Chinese counterpart; English is authoritative. Part of the [Zero-Assumption Astronomy](Zero-Assumption-Astronomy) handbook, part 1, chapter 2.
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准。属于[零预设天文学](Zero-Assumption-Astronomy)手册第 1 部第 2 章。

Study files: [README](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/README.md), [run.py](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/run.py), [s12_orbits.py](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/s12_orbits.py), [interactive page](https://sudoghut.github.io/astrolab/studies/015-z12-solar-system-scale-and-gravity/web/), [log](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/log.md). How the series works: [the handbook's front page](Zero-Assumption-Astronomy).

研究文件：[README](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/README.md)、[run.py](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/run.py)、[s12_orbits.py](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/s12_orbits.py)、[交互网页](https://sudoghut.github.io/astrolab/studies/015-z12-solar-system-scale-and-gravity/web/)、[日志](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/log.md)。本系列的做法见[手册首页](Zero-Assumption-Astronomy)。

**Contents · 目录**

1. The question · 问题
2. What we start from · 我们从什么出发
3. The data · 数据
4. A family of motions, and what a place on the sky is · 运动的模型族，以及天空中的一个位置是什么
5. How the fit is judged · 怎样评判拟合
6. The power of the distance · 距离的幂次
7. Earth's orbit · 地球的轨道
8. Light time and the astronomical unit · 光行时间与天文单位
9. The Sun's GM and mass · 太阳的 GM 与质量
10. The planets' masses, by two routes · 行星的质量，两条路线
11. Where the widths come from, and what stopped · 宽度从哪里来，以及什么停下了
12. What we now know, and what we do not · 我们现在知道什么，还不知道什么
13. Dialogue with research · 与研究的对话
14. Exploration · 探索
15. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

---

## 1. The question · 问题

Z11 ended with the Earth–Sun distance, averaged over the Sun's longitude, known only to within a factor of 185.1 / 107.4 = 1.72 (107.4–185.1 million km in the 1730s, from Bradley's aberration readings; Z11 section 7.5), and with the astronomical unit, as a semi-major axis, left on the inference frontier because it needs Kepler's first and second laws. This chapter asks what the motions of the planets themselves can add. Three questions, in order: does the pull between bodies fall off as the square of the distance, and how exactly can we say so from twenty years of positions? With that law measured rather than assumed, how large is the Earth's orbit in kilometres? And how massive are the Sun and the planets?

Z11 结束时，按太阳黄经平均的日地距离只知道到 185.1 / 107.4 = 1.72 倍以内（由布拉德雷的光行差读数得到，18 世纪 30 年代为 107.4–185.1 百万千米；Z11 第 7.5 节），而作为半长轴的天文单位留在推理边界上，因为它需要开普勒第一、第二定律。本章问行星自己的运动还能告诉我们什么。按顺序有三个问题：天体之间的拉力是否随距离的平方减小，根据二十年的位置能说得多准？把这条定律作为测量结果、而不是假定来用，地球轨道以千米计有多大？太阳和行星有多重？

The answers, stated with the series' rule (value ± 5σ, plus the largest shift any pre-registered variant of the analysis produces, at the least favourable end): the power of the distance is q = 1.99999896–2.00000104; the astronomical unit lies between 133.4 and 153.0 million km; the Sun's mass lies between 1.41 and 2.13 × 10³⁰ kg; Jupiter's mass ratio to the Sun is 9.5386–9.5519 × 10⁻⁴ from its moons. Each is certain in the ledger's sense. The most precise number is the law; the least precise is the scale, and section 8 says why.

按本系列的规则陈述答案（值 ± 5σ，再加上预注册的各种分析变体中最大的移动，取最不利的一端）：距离的幂次 q = 1.99999896–2.00000104；天文单位介于 1.334 亿与 1.530 亿千米之间；太阳质量介于 1.41 与 2.13 × 10³⁰ kg 之间；由卫星得到的木星与太阳质量之比为 9.5386–9.5519 × 10⁻⁴。每一项在账本的意义上都是确定的。最精确的是定律，最不精确的是尺度，第 8 节说明原因。

## 2. What we start from · 我们从什么出发

From Z11 we take two laboratory laws and nothing else: angles and time (K01) and the finite, constant speed of light, c = 299 792 458 m/s (K02). Z11's distance (the longitude-averaged Earth–Sun distance of the 1730s from Bradley's aberration readings, 107.4–185.1 million km) is used only as a comparison (section 8), never as an input.

我们从 Z11 只拿两条实验室定律，别的不拿：角度与时间（K01），以及有限而恒定的光速 c = 299 792 458 m/s（K02）。Z11 的距离（由布拉德雷光行差读数得到的 18 世纪 30 年代按黄经平均的日地距离，107.4–185.1 百万千米）只作对照（第 8 节），从不作为输入。

Units. Angles are in degrees (°), arcminutes (′, 1/60 of a degree) and arcseconds (″, 1/3600 of a degree); mas is a milliarcsecond, 0.001″. Times are in days (d), hours (h), minutes (min) and seconds (s). Right ascension is never given here in hours, minutes and seconds of time: a residual in right ascension is the angle on the sky, (α_obs − α) cos δ, in arcseconds like declination. A rate of turning is written "″ per year".

单位。角度用度（°）、角分（′，一度的 1/60）、角秒（″，一度的 1/3600）；mas 是毫角秒，即 0.001″。时间用天、小时、分钟、秒。赤经在这里从不用时、分、秒表示：赤经残差是天空上的角度 (α_obs − α) cos δ，和赤纬一样以角秒计。转动速率写作"每年 … 角秒"。

The new knowledge block is K03, the law of gravitation, and it enters as a measurement. We do not assume Newton's inverse square. We let every body pull every other with an acceleration proportional to a constant of the pulling body and to the distance to the power −q, and we let the data decide q along with everything else. The only laboratory number used is the constant of gravitation G (CODATA 2022: (6.67430 ± 0.00015) × 10⁻¹¹ m³ kg⁻¹ s⁻²), measured with torsion balances, and only at the last step, to turn the Sun's gravitational parameter into kilograms.

新的知识块是 K03，引力定律，它以测量的方式引入。我们不假定牛顿的平方反比。我们让每个天体以一个加速度拉其他每个天体，加速度与施力天体的一个常数成正比、与距离的 −q 次方成正比，让数据连同其他一切一起决定 q。唯一用到的实验室数值是引力常数 G（CODATA 2022：(6.67430 ± 0.00015) × 10⁻¹¹ m³ kg⁻¹ s⁻²），由扭秤测得，并且只在最后一步用来把太阳的引力参数变成千克。

The length unit of the fit, U, is defined by the Sun's constant: μ☉ = (2π/365.25)² U³ d⁻². This is a choice of unit, not a claim: it says how many U a body circling the Sun once in 365.25 days would be away if q were 2. Nothing in this chapter assumes that U equals the astronomical unit or any number of kilometres. Kilometres enter only through light.

拟合的长度单位 U 由太阳的常数定义：μ☉ = (2π/365.25)² U³ d⁻²。这是单位的选择，不是断言：它说的是，如果 q 是 2，一个 365.25 天绕太阳一圈的天体离太阳多少个 U。本章没有任何地方假定 U 等于天文单位或任何千米数。千米只通过光进入。

## 3. The data · 数据

**Planets and the Sun.** The US Naval Observatory measured the Sun and the planets with transit circles from 1977 to 1996, and the catalogues W1J00 (Washington six-inch, 1977–1982) and W2J00 (Washington six-inch and the Black Birch seven-inch in New Zealand, 1985–1996) give each observation as a right ascension and declination of date with its time (Rafferty, Holdenried & Urban 2016, CDS I/334). 8251 observations, 15 804 coordinates. These are processed products: USNO rotated the reference stars to the equator of date, applied aberration to them, and reduced limb observations to the centre. The study undoes or bounds each step (README section 3); none of these steps is about the force law, the light time or the masses.

**行星与太阳。** 美国海军天文台在 1977–1996 年用子午环测量太阳与行星，星表 W1J00（华盛顿六英寸，1977–1982）与 W2J00（华盛顿六英寸与新西兰黑桦七英寸，1985–1996）给出每次观测的当日赤经、赤纬与时刻（Rafferty、Holdenried 与 Urban 2016，CDS I/334）。共 8251 次观测、15 804 个坐标。这些是处理过的产品：USNO 把参考星转到当日赤道、对参考星施加了光行差，并把边缘观测归算到中心。本研究对每一步要么撤销、要么界定（README 第 3 节）；这些步骤都与力的规律、光行时间或质量无关。

**Moons.** The Carlsberg Meridian Catalogue (CMC 1–11, CDS I/256) measured the moons of Jupiter, Saturn and Uranus as separate points. We use Callisto and Ganymede, Titan and Iapetus, and Oberon: 1436 positions.

**卫星。** 卡尔斯伯格子午环星表（CMC 1–11，CDS I/256）把木星、土星、天王星的卫星作为单独的点测量。我们用木卫四与木卫三、土卫六与土卫八，以及天卫四：共 1436 个位置。

**Earth's rotation.** UT1 from IERS EOP 20 C04 and the leap-second table, to turn the clock times into the angle of the Earth.

**地球自转。** UT1 取自 IERS EOP 20 C04 与闰秒表，用来把时钟时刻变成地球的转角。

JPL Horizons appears in one place only: start states for the thirteen minor planets of the exploration, as search starts, never as data.

JPL Horizons 只出现在一处：探索中十三颗小行星的初始状态，只作搜索起点，从不作为数据。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/0-catalogue-records.svg" width="720" alt="One USNO W1J00 record of Mars with its fields labelled, how it becomes a direction and a time, W2J00 and CMC records, and the counts kept"></p>

**Figure 0.** What the data are, and how one record becomes a measurement. A: one place of Mars as written in W1J00, each field marked used or not used, with byte positions and meanings from the catalogue's ReadMe. B: that record turned into a direction and a time, every step written out: right ascension from hours of time to degrees, declination from degrees, arcminutes and arcseconds, the clock time UT1 to terrestrial time with the two IERS lines it needs, the undoing of the turn to the equator of date, and why a residual in right ascension is multiplied by cos δ. C: W2J00 records, showing which telescope, observations that give only one coordinate, a ring measurement, and one CMC moon record. D: what is kept: every record of the Sun and the seven planets (8251 records, 15 804 coordinates), nothing sampled away, and when they were taken.<br>
**图 0** 数据是什么，一条记录怎样变成一次测量。A：W1J00 中火星一个位置的原文，每个字段标出用或不用，字节位置与含义取自星表的 ReadMe。B：把这条记录变成一个方向和一个时刻，每一步都写出来：赤经从时间单位的时换成度，赤纬从度、角分、角秒换成度，时钟时刻 UT1 换成地球时（附上所需的两份 IERS 原行），撤销到当日赤道的旋转，以及为什么赤经残差要乘以 cos δ。C：W2J00 的记录，显示哪架望远镜、只给一个坐标的观测、测光环的观测，以及 CMC 的一条卫星记录。D：保留了什么：太阳与七颗行星的全部记录（8251 条，15 804 个坐标），没有抽样丢弃，以及它们的观测时间。

## 4. A family of motions, and what a place on the sky is · 运动的模型族，以及天空中的一个位置是什么

**The motions.** Put the Sun at the origin. Each planet i moves under

**运动。** 把太阳放在原点。每颗行星 i 的运动满足

  r̈ᵢ = −(μ☉ + μᵢ) rᵢ / |rᵢ|^(q+1) − Σⱼ≠ᵢ μⱼ [ (rᵢ − rⱼ)/|rᵢ − rⱼ|^(q+1) + rⱼ/|rⱼ|^(q+1) ].

Here rᵢ is the position of planet i relative to the Sun, in U; |rᵢ| is its distance from the Sun; r̈ᵢ is its acceleration (rᵢ differentiated twice with respect to time, in U per day per day); μ☉ and μᵢ are the constants of the Sun and of planet i (section 2); and q is the power of the distance, the quantity to be measured. The first term is the Sun's pull, with the planet's own pull on the Sun added because the origin moves with the Sun. The sum is the pull of every other planet, minus the pull that planet exerts on the Sun (the frame is accelerated). With q = 2 this is Newton's law in heliocentric form; we leave q free. Eight bodies are integrated (Mercury to Neptune, with the Earth and Moon as one body, EMB), with their 48 starting positions and velocities (8 bodies × 3 position and 3 velocity components), 8 constants μᵢ and q all fitted. Each μᵢ is fitted as its ratio μᵢ/μ☉; μ☉ itself is not fitted, because the choice of U fixes it (section 2). The integrator is an eighth-order Runge–Kutta method with a one-day step, checked against an independent barycentric integration to 10⁻¹¹ U.

这里 rᵢ 是行星 i 相对于太阳的位置，以 U 计；|rᵢ| 是它到太阳的距离；r̈ᵢ 是它的加速度（rᵢ 对时间求两次导数，以 U/天² 计）；μ☉ 与 μᵢ 是太阳与行星 i 的常数（第 2 节）；q 是距离的幂次，即要测量的量。第一项是太阳的拉力，加上行星自己对太阳的拉力，因为原点随太阳运动。求和项是其他每颗行星的拉力，减去那颗行星对太阳的拉力（坐标系在加速）。q = 2 时这就是日心形式的牛顿定律；我们让 q 自由。积分八个天体（水星到海王星，地球与月球合为一个天体 EMB），拟合它们的 48 个初始位置与速度（8 个天体 × 3 个位置分量与 3 个速度分量）、8 个常数 μᵢ 以及 q。每个 μᵢ 以比值 μᵢ/μ☉ 拟合；μ☉ 本身不拟合，因为 U 的选择已经把它定下（第 2 节）。积分器是步长一天的八阶龙格–库塔方法，并与一个独立的质心系积分比对到 10⁻¹¹ U。

**The observer.** Transit circles sit on the Earth, not at the Earth–Moon barycentre. The geocentre is EMB plus a small monthly wobble. Rather than take the Moon's orbit from a theory, the study searches the data for its periods: the sidereal month (27.3172 d) and the draconic month (27.2116 d) come out uniquely; the anomalistic month does not and is not used.

**观测者。** 子午环在地球上，不在地月质心。地心等于 EMB 加上一个小的逐月晃动。本研究不从理论取月球轨道，而是在数据中搜索它的周期：恒星月（27.3172 天）与交点月（27.2116 天）唯一地找到；近点月找不唯一，不用。

**A place on the sky.** A planet is seen where it was when the light left it. Write r⊕(t) for the position of the geocentre at time t (the letter G is kept for the constant of gravitation) and r(t) for the planet's position. The place observed at time t is the direction from r⊕(t) to r(t′), where t′ is the earlier time at which the light left the planet. The delay t − t′ is the distance the light travelled times τ, where τ, in days per U, is the time light takes to cross one unit of length: t′ = t − τ |r(t′) − r⊕(t)|. Since t′ appears on both sides, it is found by iteration: start with t′ = t, put the result back into the right-hand side, and repeat (three rounds suffice). This is the only place where light time enters, and τ is a free parameter: the delay grows with distance, so the data measure it. The direction is then turned by a possible slow rotation of the star frame, ω (t − t₀), with ω a free three-vector (an axis and a rate of turning) and t₀ the epoch of the starting values, 1987 January 23 (JD 2 446 800.5), and the disk bodies receive constant offsets per instrument (Uranus and Neptune, nearly points, have none and anchor the frame). The aberration USNO put into its reference stars is fitted as a separate nuisance term τ_ab and never used.

**天空中的一个位置。** 看到的行星是光离开它时的位置。把时刻 t 地心的位置记作 r⊕(t)（字母 G 留给引力常数），行星的位置记作 r(t)。时刻 t 观测到的位置是从 r⊕(t) 指向 r(t′) 的方向，t′ 是光离开行星的较早时刻。延迟 t − t′ 等于光走过的距离乘以 τ，τ 以天/U 计，是光走过一个长度单位所需的时间：t′ = t − τ |r(t′) − r⊕(t)|。t′ 出现在等式两边，所以用迭代求出：先取 t′ = t，把结果代回右边，重复（三轮就够）。光行时间只在这里进入，τ 是自由参数：延迟随距离增大，所以数据能测出它。然后这个方向按恒星参考架可能的缓慢转动 ω (t − t₀) 旋转，ω 是自由的三维向量（一个轴与一个转动速率），t₀ 是初始值的历元，1987 年 1 月 23 日（JD 2 446 800.5）；有圆面的天体每台仪器加一个常数偏移（天王星与海王星几乎是点，没有偏移，作为参考架的锚）。USNO 放进参考星的光行差作为单独的冗余参数 τ_ab 拟合，从不使用。

Altogether 102 free parameters are fitted to 15 804 coordinates by least squares: 48 starting values + 8 μᵢ + q + τ + τ_ab + 3 components of ω + 14 terms of the Moon's wobble (two frequencies and 6 + 6 coefficients) + 24 disk offsets + 2 epoch offsets (section 5) = 102.

总共 102 个自由参数，用最小二乘拟合 15 804 个坐标：48 个初始值 + 8 个 μᵢ + q + τ + τ_ab + ω 的 3 个分量 + 月球晃动的 14 项（两个频率与 6 + 6 个系数）+ 24 个圆面偏移 + 2 个历元偏移（第 5 节）= 102。

## 5. How the fit is judged · 怎样评判拟合

The rules for when a fit may give entries are these: each group of observations (instrument × body × coordinate) gets its own error scale from its median absolute residual; points beyond 5σ are clipped; the fit stops at one of four gates: (a) if more than 2% of all coordinates, or 5% of any group, are clipped; (b) if any group's scatter exceeds 1.5″ (arcseconds); (c) if it fails to converge; (d) if the Moon's periods are not found, or if three further fits from different starting values (q₀ = 2.002, 1.998, 2.002) do not reach the same answer. Eight variants of the analysis, labelled V0–V7 (V0 step size, V1 precession model, V2 time scale, V3 phase terms, V4 offsets, V5 single-limb observations, V6 three massive minor planets, V7 clipping level), must each pass the same gates, and the largest shift they produce widens every interval.

拟合何时可以给出条目，规则如下：每组观测（仪器 × 天体 × 坐标）由残差的中位绝对偏差得到自己的误差尺度；超过 5σ 的点剔除；拟合在四道检验之一停止：(a) 剔除超过全部坐标的 2% 或任一组的 5%；(b) 任一组的离散超过 1.5 角秒（″）；(c) 不收敛；(d) 找不到月球的周期，或者从另外三个起点（q₀ = 2.002、1.998、2.002）出发的拟合不能到达同一个答案。八个分析变体，记为 V0–V7（V0 步长、V1 岁差模型、V2 时间尺度、V3 位相项、V4 偏移、V5 单边缘观测、V6 三颗有质量的小行星、V7 剔除水平），都必须通过同样的检验，它们产生的最大移动加宽每个区间。

The pre-registered configuration stopped at gate (b): the Black Birch Mars right ascensions scatter by 2.62″ (an angle on the sky), above the 1.5″ limit. The cause is a time offset common to the whole group: one constant shift of the observation times, about two minutes of time, removes it (the fitted shift is −0.0014039 d × 86 400 s/d = −121 s). The fit therefore needs one more parameter per W2J00 instrument: an epoch offset, added to the time of every place of that group, with W1J00 as the time reference. Writing dt for the epoch offset, B7 for the W2J00 group of the Black Birch seven-inch and W6 for the W2J00 group of the Washington six-inch, the two offsets come out as dt(B7) = −0.0014039 d × 86 400 s/d = −121 s and dt(W6) = +0.0004534 d × 86 400 s/d = +39 s (section 11). With them the fit passes every gate: 5 of 15 804 coordinates (0.03%) clipped, largest group scatter 0.88″, every variant and every start in agreement, and a known-answer test (simulated data with the fit's own scatter, fitted from a perturbed start) recovering every parameter within 1.35σ.

预注册配置停在检验 (b)：黑桦的火星赤经离散为 2.62 角秒（天空上的角度），超过 1.5 角秒的上限。原因是整组共有的时间偏移：观测时刻整体移动一个常数、约两分钟，就消除了它（拟合出的移动为 −0.0014039 天 × 86 400 秒/天 = −121 秒）。因此拟合需要为 W2J00 的每台仪器多加一个参数：历元偏移，加到该组每个位置的时刻上，以 W1J00 为时间参照。把历元偏移记作 dt，W2J00 中黑桦七英寸的组记作 B7、华盛顿六英寸的组记作 W6，两个偏移为 dt(B7) = −0.0014039 天 × 86 400 秒/天 = −121 秒与 dt(W6) = +0.0004534 天 × 86 400 秒/天 = +39 秒（第 11 节）。加上它们，拟合通过全部检验：剔除 15 804 个坐标中的 5 个（0.03%），最大的组离散 0.88″，每个变体、每个起点都一致；已知答案检验（用拟合自身的离散生成模拟数据，从扰动的起点拟合）把每个参数恢复到 1.35σ 以内。

<details><summary><b>Process note · 过程注</b></summary>

The gates and the eight variants above were fixed before any result was seen (README section 4.4). The time offset common to the Black Birch group was found during development. Amendment 1, committed before the official run, freed one epoch offset for each W2J00 instrument (README section 4.9). The pre-registered configuration, without these offsets, is still run and reported, and its stop stands; the entries in this chapter come from the amended configuration.

上述检验与八个变体都是在看到任何结果之前规定的（README 第 4.4 节）。黑桦组共有的时间偏移是在开发中发现的。修订 1 在正式运行之前提交，为 W2J00 的每台仪器放开一个历元偏移（README 第 4.9 节）。不含这些偏移的预注册配置照常运行并报告，它的停止仍然成立；本章的条目来自修订后的配置。

</details>

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/1-residuals.svg" width="720" alt="Residuals of every place, by body and instrument, 1977-1996"></p>

**Figure 1.** Every observed place minus the fitted motion. The Sun, Mercury and Venus were observed only in 1977–1982; the outer planets show the near-yearly gaps of conjunction. The rms ranges from 0.31″ (Uranus, Neptune) to 0.88″ (Venus).<br>
**图 1** 每个观测位置减去拟合的运动。太阳、水星、金星只在 1977–1982 年观测；外行星显示出接近每年一次的合日空缺。均方根从 0.31″（天王星、海王星）到 0.88″（金星）。

## 6. The power of the distance · 距离的幂次

**Result.** q = 1.9999999992 ± 1.6 × 10⁻⁷; with 5σ and the largest variant shift (2.2 × 10⁻⁷, from V4, the variant without per-body offsets; section 5) the stated interval is **1.99999896–2.00000104**. The arithmetic: 5σ = 5 × 1.63 × 10⁻⁷ = 8.14 × 10⁻⁷; adding 2.22 × 10⁻⁷ gives 1.036 × 10⁻⁶; 1.9999999992 − 1.036 × 10⁻⁶ = 1.9999989632 and 1.9999999992 + 1.036 × 10⁻⁶ = 2.0000010352, rounded outward.

**结果。** q = 1.9999999992 ± 1.6 × 10⁻⁷；取 5σ 再加最大的变体移动（2.2 × 10⁻⁷，来自 V4，即去掉每个天体偏移的变体；第 5 节），陈述的区间为 **1.99999896–2.00000104**。算式：5σ = 5 × 1.63 × 10⁻⁷ = 8.14 × 10⁻⁷；加上 2.22 × 10⁻⁷ 得 1.036 × 10⁻⁶；1.9999999992 − 1.036 × 10⁻⁶ = 1.9999989632，1.9999999992 + 1.036 × 10⁻⁶ = 2.0000010352，向外取整。

Why so tight from positions good to a third of an arcsecond? Because q is set by how the orbital periods scale with size. Take a near-circular orbit of radius a (in U) about the Sun, with μ = μ☉ the Sun's constant (section 2) and n the planet's mean motion, the angle it turns through per day (n = 2π / period). Keeping a body on a circle of radius a at angular rate n needs an acceleration n² a towards the centre, and the pull supplies μ a^(−q). Setting the two equal, n² a = μ a^(−q); dividing by a gives n² = μ a^(−q−1) = μ a^(−(q+1)), so n² ∝ a^(−(q+1)). The period is 2π / n, and n ∝ a^(−(q+1)/2), so the period ∝ a^((q+1)/2). Mercury's and Neptune's distances differ by a factor 30.07 / 0.387 = 77.7; with q = 2, n² ∝ a⁻³ and the period ∝ a^(3/2), so their years differ by 77.7^(3/2) = 685; over twenty years, each planet's mean motion is measured to a part in 10⁷ or better. The ratio of the two periods is 77.7^((q+1)/2), so its logarithm is ((q + 1)/2) × ln 77.7, and a change of q by 10⁻⁶ changes that logarithm, which is the ratio's relative change, by ½ × ln 77.7 × 10⁻⁶ = ½ × 4.35 × 10⁻⁶ = 2.2 × 10⁻⁶. It would also make every orbit's perihelion turn: an orbit closes on itself only for q = 2 (and for a spring-like force).

为什么由三分之一角秒精度的位置能得到这么紧的结果？因为 q 由轨道周期随大小的变化决定。取一条绕太阳、半径为 a（以 U 计）的近圆轨道，μ = μ☉ 是太阳的常数（第 2 节），n 是行星的平均运动，即每天转过的角度（n = 2π / 周期）。让天体以角速率 n 沿半径 a 的圆运动，需要指向中心的加速度 n² a，拉力提供 μ a^(−q)。两者相等：n² a = μ a^(−q)；两边除以 a 得 n² = μ a^(−q−1) = μ a^(−(q+1))，所以 n² ∝ a^(−(q+1))。周期为 2π / n，而 n ∝ a^(−(q+1)/2)，所以周期 ∝ a^((q+1)/2)。水星与海王星的距离相差 30.07 / 0.387 = 77.7 倍；q = 2 时 n² ∝ a⁻³、周期 ∝ a^(3/2)，所以它们的年相差 77.7^(3/2) = 685 倍；二十年里，每颗行星的平均运动测到 10⁷ 分之一或更好。两个周期之比为 77.7^((q+1)/2)，它的对数是 ((q + 1)/2) × ln 77.7，所以 q 改变 10⁻⁶ 会使这个对数，也就是周期比的相对变化，改变 ½ × ln 77.7 × 10⁻⁶ = ½ × 4.35 × 10⁻⁶ = 2.2 × 10⁻⁶。它还会使每条轨道的近日点转动：只有 q = 2（以及类似弹簧的力）时轨道才首尾闭合。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/3-gravity-index.svg" width="720" alt="The interval for q minus 2 and the relativistic shift"></p>

**Figure 2.** q − 2 in units of 10⁻⁷: 5σ is 5 × 1.63 = 8.1 and the variants add 2.2, so each side is 10.4. Relativity's effect on Mercury, mimicked by a power law, is a shift of 1.6 (section 13) and lies inside.<br>
**图 2** q − 2，以 10⁻⁷ 为单位。5σ 为 5 × 1.63 = 8.1，变体再加 2.2，每边共 10.4。相对论对水星的效应若用幂律模仿，是 1.6 的移动（第 13 节），落在区间之内。

What the statement covers: the motions of eight bodies between 0.39 and 30 times the Earth's distance, over 1977–1996, within the family of pairwise power laws. A pull of a different form (for example one that depends on velocity) is not excluded by this fit; it would show as residuals the family cannot absorb, and none appear above the gates. The same law beyond Neptune or outside the Solar System is an extrapolation and is recorded as the inference frontier `z12.law_beyond`.

这条陈述覆盖的是：在两两幂律的模型族之内，1977–1996 年间、距太阳 0.39 到 30 倍地球距离的八个天体的运动。形式不同的拉力（例如依赖于速度的）并没有被这次拟合排除；它会表现为模型族吸收不了的残差，而高于检验门槛的残差没有出现。同一定律在海王星以外或太阳系之外成立，是外推，记为推理边界 `z12.law_beyond`。

The same fit bounds the rotation of the star frame in which the places are given: less than **0.527″ per year** about any axis, 0.49″ per year about each equatorial axis (`z12.star_frame`). These come from ω, the fitted rotation of the star frame of section 4, split into its components about the three equatorial axes: x and y in the plane of the equator (x towards the equinox) and z towards the celestial pole. With 5σ and the variants, the component about x lies in −0.0320 to +0.0203″ per year, about y in −0.0779 to +0.1896, and about z in −0.4898 to +0.1546. The larger end in size is 0.03199 for x, 0.18959 for y and 0.48977 for z; the largest of the three, z's 0.48977, gives the per-axis bound 0.49. A rotation about an oblique axis can combine all three, so the bound about any axis is the length of the vector of the three largest ends, √(0.03199² + 0.18959² + 0.48977²) = 0.5262″ per year, rounded up to 0.527. Z11 had to assume a non-rotating frame within 1″ per year; Z12 measures it from the planets.

同一次拟合给出了位置所在的恒星参考架转动的上限：绕任何轴每年小于 **0.527 角秒**，绕每个赤道坐标轴每年小于 0.49 角秒（`z12.star_frame`）。它们来自 ω，即第 4 节拟合的恒星参考架转动，把它分解为绕三个赤道坐标轴的分量：x 与 y 在赤道面内（x 指向春分点），z 指向天极。取 5σ 加变体后，绕 x 的分量在每年 −0.0320 到 +0.0203 角秒之间，绕 y 在 −0.0779 到 +0.1896 之间，绕 z 在 −0.4898 到 +0.1546 之间。绝对值较大的一端：x 为 0.03199，y 为 0.18959，z 为 0.48977；三者中最大的是 z 的 0.48977，给出逐轴上限 0.49。绕斜轴的转动可以把三者合在一起，所以绕任何轴的上限是三个最大端组成的向量的长度，√(0.03199² + 0.18959² + 0.48977²) = 每年 0.5262 角秒，向上取整为 0.527。Z11 必须假定参考架每年转动不超过 1 角秒；Z12 由行星测出了它。

## 7. Earth's orbit · 地球的轨道

From the fitted motion we take the path of the Earth–Moon barycentre, one point a day for nineteen years, and fit one ellipse with the Sun at a focus. The path never leaves that ellipse by more than **7820 km** (the stated bound, 5σ plus variants); the rate at which it sweeps area about the Sun is constant to **2.52 × 10⁻⁵** of itself; the semi-major axis is **a_E = 1.00001299–1.00001383 U** and the eccentricity **e = 0.016711–0.016713**. The 7820 km comes from the largest departure, 4.8565 × 10⁻⁵ U: adding 5σ (5 × 0.02196 × 10⁻⁵ = 0.1098 × 10⁻⁵ U) and the largest variant shift (0.1447 × 10⁻⁵ U) gives 5.1110 × 10⁻⁵ U. One U is the distance light crosses in τ days, τ being the light-time constant of section 4 (days per U), so one U is c × τ × 86 400 s/d in km. At the upper end of τ, 0.00590518357 d per U (found in section 8, where it is written to nine decimals as 0.005905184; both are 0.005905183566 rounded), a U has its largest possible length, 299 792.458 km/s × 0.00590518357 d × 86 400 s/d = 152 956 468 km, and the departure is 5.1110 × 10⁻⁵ × 152 956 468 km = 7818 km, stated as 7820 km.

我们从拟合的运动取地月质心的路径，十九年间每天一个点，拟合一个以太阳为焦点的椭圆。路径离开这个椭圆从不超过 **7820 km**（陈述的上限，5σ 加变体）；它绕太阳扫过面积的速率恒定到自身的 **2.52 × 10⁻⁵**；半长轴 **a_E = 1.00001299–1.00001383 U**，偏心率 **e = 0.016711–0.016713**。7820 km 来自最大的偏离 4.8565 × 10⁻⁵ U：加上 5σ（5 × 0.02196 × 10⁻⁵ = 0.1098 × 10⁻⁵ U）与最大的变体移动（0.1447 × 10⁻⁵ U），得 5.1110 × 10⁻⁵ U。一个 U 是光在 τ 天内走过的距离，τ 是第 4 节的光行时间常数（天/U），所以一个 U 以千米计为 c × τ × 86 400 秒/天。取 τ 的上端 0.00590518357 天/U（在第 8 节求出，那里保留九位小数写作 0.005905184；两者都是 0.005905183566 的舍入），U 最长，为 299 792.458 km/s × 0.00590518357 天 × 86 400 秒/天 = 152 956 468 km，所以偏离是 5.1110 × 10⁻⁵ × 152 956 468 km = 7818 km，陈述为 7820 km。

These are Kepler's first and second laws, now as measured facts about this orbit over these years and with their tolerance stated, not as premises. The departures are real: they are the pulls of Venus, Jupiter and the other planets, which the fitted motion contains and a fixed ellipse cannot. This is what Z11 lacked to turn a longitude-averaged distance into a semi-major axis.

这就是开普勒第一、第二定律，现在作为关于这条轨道、这些年份的测量事实，并写明了容差，而不是作为前提。偏离是真实的：它们是金星、木星与其他行星的拉力，拟合的运动里有它们，一个固定的椭圆里没有。Z11 要把按黄经平均的距离变成半长轴，缺的正是这一点。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/2-earth-orbit.svg" width="720" alt="Earth's distance from the Sun and its departure from one ellipse, 1977-1996"></p>

**Figure 3.** Top: the Earth–Moon barycentre's distance from the Sun. Bottom: its departure from the single best ellipse, in the orbital plane and out of it.<br>
**图 3** 上：地月质心到太阳的距离。下：它偏离唯一的最佳椭圆的量，分面内与面外。

## 8. Light time and the astronomical unit · 光行时间与天文单位

**Light time.** τ, the time light takes to cross one length unit U (section 4), comes out as τ = 0.005529 ± 0.000042 days per U. The Earth's semi-major axis is a_E = 1.00001299–1.00001383 U (section 7), so the time light takes to cross it is T = τ × a_E × 86 400 s per day, and with the least favourable ends: **T = 445.186–510.215 s** (445.186 s ÷ 60 s/min = 7.42 min and 510.215 s ÷ 60 s/min = 8.50 min). The arithmetic, with more digits: τ = 0.005528867 ± 0.000041574; 5σ = 0.000207871, and the largest variant shift (V5, without single-limb observations) is 0.000168446, so τ lies in 0.005528867 ± 0.000376317 = 0.005152550–0.005905184 days per U. Low end, with the lower ends of τ and a_E: 0.005152550 × 1.00001299 × 86 400 s = 445.186 s. High end, with the upper ends: 0.005905184 × 1.00001383 × 86 400 s = 510.215 s.

**光行时间。** τ 是光走过一个长度单位 U 所需的时间（第 4 节），结果为 τ = 0.005529 ± 0.000042 天/U。地球的半长轴 a_E = 1.00001299–1.00001383 U（第 7 节），所以光走过它所需的时间 T = τ × a_E × 86 400 秒/天，取最不利的两端：**T = 445.186–510.215 秒**（445.186 秒 ÷ 60 秒/分钟 = 7.42 分钟，510.215 秒 ÷ 60 秒/分钟 = 8.50 分钟）。多取几位的算式：τ = 0.005528867 ± 0.000041574；5σ = 0.000207871，最大的变体移动（V5，去掉单边缘观测）为 0.000168446，所以 τ 在 0.005528867 ± 0.000376317 = 0.005152550–0.005905184 天/U 之内。下端取 τ 与 a_E 的下端：0.005152550 × 1.00001299 × 86 400 秒 = 445.186 秒。上端取两者的上端：0.005905184 × 1.00001383 × 86 400 秒 = 510.215 秒。

**The astronomical unit.** The astronomical unit (AU) is the Earth's semi-major axis in kilometres, the distance light covers in the time T just found. With the SI speed of light, AU = c T: **133 463 438–152 958 584 km**. That is 299 792.458 km/s × 445.1861110 s = 133 463 438 km and 299 792.458 km/s × 510.2149153 s = 152 958 584 km (last digit rounded outward). The comparison with Z11 needs one more step. Z11's distance is the Earth–Sun distance of the 1730s averaged over the Sun's longitude, 107.4–185.1 million km from Bradley's aberration readings, and for an ellipse that average equals the semi-minor axis b = a √(1 − e²), not the semi-major axis a (Z11 section 7.5). Here a is the AU and e the eccentricity of the Earth's orbit, e = 0.016711–0.016713 (section 7). Taking the larger e with the lower AU and the smaller e with the upper AU: 133 463 438 km × √(1 − 0.016713²) = 133.44 million km and 152 958 584 km × √(1 − 0.016711²) = 152.94 million km. This semi-minor axis, 133.44–152.94 million km, lies inside Z11's 107.4–185.1, as it must if both are right. The new interval is 152.94 − 133.44 = 19.5 million km wide against Z11's 185.1 − 107.4 = 77.7, so it is 77.7 / 19.5 = 4.0 times narrower.

**天文单位。** 天文单位（AU）是以千米计的地球半长轴，即光在刚求出的时间 T 内走过的距离。用 SI 光速，AU = c T：**133 463 438–152 958 584 km**。即 299 792.458 km/s × 445.1861110 秒 = 133 463 438 km，299 792.458 km/s × 510.2149153 秒 = 152 958 584 km（末位向外取整）。与 Z11 对照还要多一步。Z11 的距离是由布拉德雷光行差读数得到的 18 世纪 30 年代按太阳黄经平均的日地距离，107.4–185.1 百万千米；对椭圆来说，这个平均等于半短轴 b = a √(1 − e²)，而不是半长轴 a（Z11 第 7.5 节）。这里 a 是天文单位，e 是地球轨道的偏心率，e = 0.016711–0.016713（第 7 节）。较大的 e 配天文单位的下端，较小的 e 配上端：133 463 438 km × √(1 − 0.016713²) = 133.44 百万千米，152 958 584 km × √(1 − 0.016711²) = 152.94 百万千米。这个半短轴 133.44–152.94 百万千米落在 Z11 的 107.4–185.1 之内，两者都对时就应当如此。新区间宽 152.94 − 133.44 = 19.5 百万千米，Z11 的宽 185.1 − 107.4 = 77.7，77.7 / 19.5 = 4.0，窄了四倍。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/4-scale.svg" width="720" alt="The astronomical unit from light time compared with Z11 and the IAU value"></p>

**Figure 4.** The size of the Earth's orbit by the two routes. The IAU value is drawn for comparison only.<br>
**图 4** 两条路线给出的地球轨道大小。IAU 的值只作对照画出。

Why is the scale so much weaker than the law? Angles fix the shape of the Solar System in units of U to parts in 10⁸; they fix the size only through light time, which shows as a delay of light from 2 minutes (Venus at its closest, 2.1 min) to 4 hours (Neptune, up to 241 min ÷ 60 min/h = 4.0 h), growing with distance. Over a synodic cycle the lag looks almost like a small shift of the planet along its orbit, which the starting state absorbs; what separates them is the varying distance, and the effect left over is a fraction of an arcsecond. τ, the light-time constant of section 4, comes out 4.3% below the value the IAU unit implies, 5.9 (about 6) times its own statistical error σ, and V5, the variant that drops single-limb observations, moves it by 4.1σ. The arithmetic: light crosses the IAU unit, 149 597 870.7 km, in 149 597 870.7 km / 299 792.458 km/s = 499.005 s, and 499.005 s ÷ 86 400 s/d = 0.0057755 d. That is per AU. Per U it is 0.0057755 / a_E, because one AU is a_E = 1.0000134 U (section 7); U and the AU thus differ by a_E − 1 = 1.3 × 10⁻⁵, which turns 0.0057755 into 0.0057754 and does not matter at this precision. From above, τ = 0.005528867 and σ = 0.000041574 days per U, rounded here to 0.0055289 and 0.0000416. Then 0.0057755 − 0.0055289 = 0.0002466; 0.0002466 / 0.0057755 = 4.3%; 0.0002466 / 0.0000416 = 5.9σ; and the V5 shift, 0.000168446 (above), gives 0.000168446 / 0.000041574 = 4.05, that is 4.1σ (with the rounded numbers, 0.000168 / 0.0000416 = 4.04 would round to 4.0; the unrounded value is the one stated). The cause of that shift: the reduction of a disk to its centre uses a semi-diameter that also scales with 1/distance. The interval contains the IAU value only because that variant is part of the rule. This is a measured weakness, and it is why astronomy since the 1960s fixes the scale by radar echoes from the planets, not by angles.

为什么尺度比定律弱这么多？角度以 U 为单位把太阳系的形状定到 10⁸ 分之一；它们只能通过光行时间确定大小，而光行时间表现为随距离增大的滞后，从 2 分钟（最近时的金星，2.1 分钟）到 4 小时（海王星，至多 241 分钟 ÷ 60 分钟/小时 = 4.0 小时）。在一个会合周期里，这个滞后看上去几乎就是行星沿轨道的一个小位移，被初始状态吸收；把两者分开的是变化着的距离，剩下的效应只有零点几角秒。τ 是第 4 节的光行时间常数，它比 IAU 单位对应的值低 4.3%，是其自身统计误差 σ 的 5.9 倍（约 6 倍）；V5，即去掉单边缘观测的变体，使它移动 4.1σ。算式：光走过 IAU 单位 149 597 870.7 km 需要 149 597 870.7 km / 299 792.458 km/s = 499.005 秒，499.005 秒 ÷ 86 400 秒/天 = 0.0057755 天。这是每个天文单位的值。每个 U 的值是 0.0057755 / a_E，因为一个天文单位等于 a_E = 1.0000134 U（第 7 节）；所以 U 与天文单位相差 a_E − 1 = 1.3 × 10⁻⁵，这使 0.0057755 变成 0.0057754，在这里的精度下无关紧要。由上文，τ = 0.005528867，σ = 0.000041574 天/U，这里取整为 0.0055289 与 0.0000416。于是 0.0057755 − 0.0055289 = 0.0002466；0.0002466 / 0.0057755 = 4.3%；0.0002466 / 0.0000416 = 5.9σ；V5 的移动为上文的 0.000168446，0.000168446 / 0.000041574 = 4.05，即 4.1σ（若用取整后的数，0.000168 / 0.0000416 = 4.04，会舍成 4.0；这里陈述的是未取整的值）。这个移动的原因：把圆面归算到中心时用的视半径也随 1/距离变化。区间之所以包含 IAU 值，只是因为这个变体属于规则的一部分。这是一个测出来的弱点，也正是 1960 年代以来天文学用行星的雷达回波、而不是角度来定尺度的原因。

The aberration term τ_ab (section 4: a separate nuisance term, in days per U like τ, that absorbs the aberration USNO put into its reference stars), by contrast, came out as 0.0057727 ± 0.0000078 days per U, and (0.0057755 − 0.0057727) / 0.0000078 = 0.36, within 0.4σ of the IAU-implied value. That is not a measurement: USNO put the aberration in with an ephemeris velocity, and the fit found it again. It shows the reduction was undone consistently; the term is not used.

相比之下，光行差项 τ_ab（第 4 节：单独的冗余参数，与 τ 一样以天/U 计，吸收 USNO 放进参考星的光行差）为 0.0057727 ± 0.0000078 天/U，(0.0057755 − 0.0057727) / 0.0000078 = 0.36，与 IAU 对应的值相差不到 0.4σ。这不是测量：USNO 用历表速度放进了光行差，拟合把它找了回来。它说明归算被一致地撤销了；这一项不使用。

<details><summary><b>Process note · 过程注</b></summary>

That τ_ab, the aberration nuisance term, is fitted but never used was fixed in the pre-registration.

光行差冗余项 τ_ab 只拟合、从不使用，这是在预注册时规定的。

</details>

## 9. The Sun's GM and mass · 太阳的 GM 与质量

The Sun's gravitational parameter, GM☉ (G the constant of gravitation, M☉ the Sun's mass), is its acceleration at a distance r times r². In the fit the Sun's acceleration at r is μ☉ r^(−q), where μ☉ = (2π/365.25)² U³ d⁻² is the Sun's constant that defines U (section 2) and q = 1.99999896–2.00000104 is the measured power (section 6); times r² this is μ☉ r^(2−q). With q ≠ 2 that depends on r, so it is stated at r = a_E, the Earth's semi-major axis, 1.00001299–1.00001383 U (section 7): GM = μ☉ a_E^(2−q) in U³ d⁻². To turn U into km: one AU (section 8: 133 463 438–152 958 584 km) is a_E U, so one U is AU / a_E km, and U³ becomes (AU / a_E)³ km³. To turn days into seconds: d⁻² = (86 400 s)⁻², so divide by 86 400². Together, GM = μ☉ a_E^(2−q) × (AU / a_E)³ / 86 400² km³ s⁻², each end of the AU taken with the end of a_E that widens the result. GM scales as the cube of the length scale: **GM☉ = 9.423684 × 10¹⁰–1.418589 × 10¹¹ km³ s⁻²**. The arithmetic: μ☉ = (2π/365.25)² = 0.017202424² = 2.9592339 × 10⁻⁴ U³ d⁻². The factor a_E^(2−q) is 1 to within 2 × 10⁻¹¹: its logarithm is (2 − q) × ln a_E, with |2 − q| at most 1.04 × 10⁻⁶ and ln a_E at most ln 1.00001383 = 1.383 × 10⁻⁵, so |a_E^(2−q) − 1| ≤ 1.04 × 10⁻⁶ × 1.383 × 10⁻⁵ = 1.44 × 10⁻¹¹ < 2 × 10⁻¹¹, and it is left out below. Low end: 133 463 438 km / 1.00001383 = 133 461 592 km per U, and 2.9592339 × 10⁻⁴ × 133 461 592³ / 86 400² = 9.423684 × 10¹⁰ km³ s⁻². High end: 152 958 584 km / 1.00001299 = 152 956 597 km per U, and 2.9592339 × 10⁻⁴ × 152 956 597³ / 86 400² = 1.418589 × 10¹¹ km³ s⁻². The AU's ends differ by a factor 152 958 584 / 133 463 438 = 1.146, and 1.146³ = 1.505, the ratio of GM's ends. Since GM☉ = G × M☉, the Sun's mass follows by dividing by G at its CODATA value ± 5σ (section 2): **M☉ = 1.41177 × 10³⁰–2.12569 × 10³⁰ kg**. G is 6.67430 ± 5 × 0.00015 = 6.67355–6.67505 × 10⁻¹¹ m³ kg⁻¹ s⁻², and 1 km³ = 10⁹ m³, so 9.423684 × 10¹⁹ / 6.67505 × 10⁻¹¹ = 1.41177 × 10³⁰ kg and 1.418589 × 10²⁰ / 6.67355 × 10⁻¹¹ = 2.12569 × 10³⁰ kg.

太阳的引力参数 GM☉（G 为引力常数，M☉ 为太阳质量）是它在距离 r 处的加速度乘以 r²。拟合中太阳在 r 处的加速度为 μ☉ r^(−q)，μ☉ = (2π/365.25)² U³ d⁻² 是定义 U 的太阳常数（第 2 节），q = 1.99999896–2.00000104 是测得的幂次（第 6 节）；乘以 r² 得 μ☉ r^(2−q)。q ≠ 2 时这与 r 有关，所以在 r = a_E 处陈述，a_E 是地球半长轴，1.00001299–1.00001383 U（第 7 节）：GM = μ☉ a_E^(2−q)，以 U³ d⁻² 计。把 U 换成千米：一个天文单位（第 8 节：133 463 438–152 958 584 km）等于 a_E 个 U，所以一个 U 是 AU / a_E 千米，U³ 变成 (AU / a_E)³ km³。把天换成秒：d⁻² = (86 400 s)⁻²，所以除以 86 400²。合起来，GM = μ☉ a_E^(2−q) × (AU / a_E)³ / 86 400² km³ s⁻²，天文单位的每一端都配上使结果更宽的 a_E 端。GM 随长度尺度的立方变化：**GM☉ = 9.423684 × 10¹⁰–1.418589 × 10¹¹ km³ s⁻²**。算式：μ☉ = (2π/365.25)² = 0.017202424² = 2.9592339 × 10⁻⁴ U³ d⁻²。因子 a_E^(2−q) 与 1 相差不到 2 × 10⁻¹¹：它的对数是 (2 − q) × ln a_E，|2 − q| 至多 1.04 × 10⁻⁶，ln a_E 至多 ln 1.00001383 = 1.383 × 10⁻⁵，所以 |a_E^(2−q) − 1| ≤ 1.04 × 10⁻⁶ × 1.383 × 10⁻⁵ = 1.44 × 10⁻¹¹ < 2 × 10⁻¹¹，下面略去。下端：133 463 438 km / 1.00001383 = 133 461 592 km/U，2.9592339 × 10⁻⁴ × 133 461 592³ / 86 400² = 9.423684 × 10¹⁰ km³ s⁻²。上端：152 958 584 km / 1.00001299 = 152 956 597 km/U，2.9592339 × 10⁻⁴ × 152 956 597³ / 86 400² = 1.418589 × 10¹¹ km³ s⁻²。天文单位两端之比 152 958 584 / 133 463 438 = 1.146，1.146³ = 1.505，正是 GM 两端之比。由于 GM☉ = G × M☉，除以取 CODATA 值 ± 5σ 的 G（第 2 节）就得到太阳质量：**M☉ = 1.41177 × 10³⁰–2.12569 × 10³⁰ kg**。G 为 6.67430 ± 5 × 0.00015 = 6.67355–6.67505 × 10⁻¹¹ m³ kg⁻¹ s⁻²，1 km³ = 10⁹ m³，所以 9.423684 × 10¹⁹ / 6.67505 × 10⁻¹¹ = 1.41177 × 10³⁰ kg，1.418589 × 10²⁰ / 6.67355 × 10⁻¹¹ = 2.12569 × 10³⁰ kg。

## 10. The planets' masses, by two routes · 行星的质量，两条路线

**Route (a): the planets' pulls on one another.** The fit's μᵢ are the planets' constants as ratios to the Sun's; they are measured because each planet slightly bends the paths of the others. Jupiter and Saturn, which pull hardest, are best: 9.5103–9.5660 × 10⁻⁴ and 2.8538–2.8634 × 10⁻⁴. Mars and the Earth–Moon pair are measured from small effects and are sensitive to the minor planets (section 11). Mercury's interval contains zero and is not stated.

**路线 (a)：行星之间的拉力。** 拟合中的 μᵢ 是各行星的常数与太阳之比；它们能测出来，是因为每颗行星都会稍稍弯曲其他行星的路径。拉得最用力的木星与土星测得最好：9.5103–9.5660 × 10⁻⁴ 与 2.8538–2.8634 × 10⁻⁴。火星与地月由小效应测得，对小行星很敏感（第 11 节）。水星的区间包含零，不作陈述。

**Route (b): moons.** A moon circling its planet obeys the same law as a planet circling the Sun (section 6), with the planet's constant μ_planet in place of μ☉: n² a^(q+1) = μ_planet, where now n is the moon's mean motion about the planet (angle per day) and a the semi-major axis of the moon's orbit (in U). We fit each moon's apparent offset from its planet with a Kepler ellipse projected on the sky, in the same units of U and days, so μ_planet comes out in the same units as μ☉; since μ☉ = (2π/365.25)² U³ d⁻² is fixed by the definition of U (section 2), dividing by it gives the ratio μ_planet/μ☉ directly, with no kilometres involved. Each moon fits to 0.19–0.31″. Where a planet has two moons, the intervals are intersected: Jupiter **9.53861–9.55182 × 10⁻⁴** (Callisto and Ganymede), Saturn **2.85518–2.86052 × 10⁻⁴** (Titan and Iapetus), Uranus **4.19667–4.54028 × 10⁻⁵** (Oberon). The moons' σ is inflated for time-correlated errors in the same way as the planets': each moon's residuals are averaged in 10-day bins, χ²_bin is the scatter of those bin averages divided by the scatter independent errors would give, and σ is multiplied by F = √χ²_bin (or by 1 if χ²_bin < 1); F comes out 1.11–1.35 per moon (README sections 4.5 and 5).

**路线 (b)：卫星。** 绕行星运动的卫星遵守与绕太阳的行星相同的定律（第 6 节），只是把 μ☉ 换成行星的常数 μ_行星：n² a^(q+1) = μ_行星，这里 n 是卫星绕行星的平均运动（每天转过的角度），a 是卫星轨道的半长轴（以 U 计）。我们用投影到天空上的开普勒椭圆拟合每颗卫星相对于其行星的视偏移，单位同样是 U 与天，所以 μ_行星 与 μ☉ 单位相同；μ☉ = (2π/365.25)² U³ d⁻² 由 U 的定义确定（第 2 节），除以它就直接得到比值 μ_行星/μ☉，不涉及千米。每颗卫星的残差为 0.19–0.31″。一颗行星有两颗卫星时取区间的交集：木星 **9.53861–9.55182 × 10⁻⁴**（木卫四与木卫三），土星 **2.85518–2.86052 × 10⁻⁴**（土卫六与土卫八），天王星 **4.19667–4.54028 × 10⁻⁵**（天卫四）。卫星的 σ 与行星一样针对时间相关误差放大：每颗卫星的残差按 10 天分箱平均，χ²_bin 是这些箱平均值的离散除以独立误差应有的离散，σ 乘以 F = √χ²_bin（χ²_bin < 1 时乘以 1）；每颗卫星的 F 为 1.11–1.35（README 第 4.5 节与第 5 节）。

The two routes are independent observations of the same constants, and they overlap for all three planets. (Strictly, route (b) measures the planet together with any moons inside the orbit, route (a) the planet with all its moons; at this width the difference does not show.) With the Sun's mass, the masses in kilograms follow: M_planet = (μ_planet/μ☉) × M☉, with M☉ = 1.41177–2.12569 × 10³⁰ kg (section 9) and the lower end of each factor taken together, then the upper ends (Jupiter 1.342–2.034 × 10²⁷ kg). The width of each mass is the product of the two factors' widths. The Sun's mass spans a factor 2.12569 ÷ 1.41177 = 1.506. For Jupiter and Saturn the ratio adds almost nothing (route (a): 9.5660 ÷ 9.5103 = 1.006 and 2.8634 ÷ 2.8538 = 1.003), so their width is nearly all the Sun's; for Venus and the Earth–Moon pair the ratio adds about 6% (2.5235 ÷ 2.3891 = 1.056 and 3.1797 ÷ 2.9968 = 1.061). For Uranus, Mars and Neptune the ratio's own width is comparable to the Sun's or larger (route (a): 5.6056 ÷ 3.8508 = 1.456, 3.7017 ÷ 1.2902 = 2.869 and 6.6687 ÷ 1.9294 = 3.456), so their masses in kilograms span factors of 1.506 × 1.456 = 2.19, 1.506 × 2.869 = 4.32 and 1.506 × 3.456 = 5.20. For Jupiter, from route (a): 9.5103 × 10⁻⁴ × 1.41177 × 10³⁰ kg = 1.342 × 10²⁷ kg and 9.5660 × 10⁻⁴ × 2.12569 × 10³⁰ kg = 2.034 × 10²⁷ kg.

两条路线是对同一组常数的独立观测，三颗行星的结果都相互重叠。（严格说，路线 (b) 测的是行星连同轨道以内的卫星，路线 (a) 测的是行星连同它所有的卫星；在现在的宽度下看不出差别。）乘以太阳质量就得到以千克计的质量：M_行星 = (μ_行星/μ☉) × M☉，M☉ = 1.41177–2.12569 × 10³⁰ kg（第 9 节），两个因子的下端相乘、上端相乘（木星 1.342–2.034 × 10²⁷ kg）。每个质量的宽度是两个因子宽度的乘积。太阳质量两端相差 2.12569 ÷ 1.41177 = 1.506 倍。木星与土星的比值几乎不增加宽度（路线 (a)：9.5660 ÷ 9.5103 = 1.006，2.8634 ÷ 2.8538 = 1.003），所以它们的宽度几乎全部来自太阳质量；金星与地月的比值增加约 6%（2.5235 ÷ 2.3891 = 1.056，3.1797 ÷ 2.9968 = 1.061）。天王星、火星与海王星的比值自身的宽度与太阳质量相当或更大（路线 (a)：5.6056 ÷ 3.8508 = 1.456，3.7017 ÷ 1.2902 = 2.869，6.6687 ÷ 1.9294 = 3.456），所以它们以千克计的质量两端分别相差 1.506 × 1.456 = 2.19、1.506 × 2.869 = 4.32 与 1.506 × 3.456 = 5.20 倍。木星按路线 (a)：9.5103 × 10⁻⁴ × 1.41177 × 10³⁰ kg = 1.342 × 10²⁷ kg，9.5660 × 10⁻⁴ × 2.12569 × 10³⁰ kg = 2.034 × 10²⁷ kg。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/5-planet-masses.svg" width="720" alt="Planet mass ratios by two routes relative to IAU 2009"></p>

**Figure 5.** Mass ratios to the Sun by route (a) and route (b), divided by the IAU 2009 values (comparison only), on a logarithmic axis.<br>
**图 5** 路线 (a) 与路线 (b) 得到的与太阳之比，除以 IAU 2009 的值（只作对照），对数坐标。

## 11. Where the widths come from, and what stopped · 宽度从哪里来，以及什么停下了

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/6-variant-shifts.svg" width="720" alt="How far each pre-registered variant moves each result"></p>

**Figure 6.** Each variant's shift of each result, in units of the primary fit's σ.<br>
**图 6** 每个变体对每个结果的移动，以主拟合的 σ 为单位。

Two variants dominate (the labels V0–V7 are listed in section 5). V5, without single-limb observations, moves τ, the light-time constant, by 4.1σ (section 8). V6 adds Ceres, Pallas and Vesta as massive bodies and moves the mass ratio μ/μ☉ of Mars from 2.496 to 3.208 × 10⁻⁷ (a shift of 3.208 − 2.496 = 0.712 × 10⁻⁷; Mars's σ = 0.099 × 10⁻⁷, so 0.712 / 0.099 = 7.2σ) and that of the Earth–Moon pair from 3.0882 to 3.0399 × 10⁻⁶ (a shift of 3.0882 − 3.0399 = 0.0483 × 10⁻⁶; the Earth–Moon ratio's σ = 0.0086 × 10⁻⁶, so 0.0483 / 0.0086 = 5.6σ), onto the IAU values (3.227 × 10⁻⁷ and 3.0404 × 10⁻⁶), while the minor planets' own fitted masses are not physical (Ceres comes out negative). The minor planets pull on Mars and the Earth, and in the primary fit Mars's and the Earth's constants absorb that pull. The rule of taking the largest variant is what keeps the stated intervals honest.

两个变体起主要作用（V0–V7 的含义见第 5 节）。V5 去掉单边缘观测，使光行时间常数 τ 移动 4.1σ（第 8 节）。V6 把谷神星、智神星、灶神星作为有质量的天体，使火星的质量比 μ/μ☉ 从 2.496 移到 3.208 × 10⁻⁷（移动 3.208 − 2.496 = 0.712 × 10⁻⁷；火星的 σ = 0.099 × 10⁻⁷，0.712 / 0.099 = 7.2σ），地月的从 3.0882 移到 3.0399 × 10⁻⁶（移动 3.0882 − 3.0399 = 0.0483 × 10⁻⁶；地月质量比的 σ = 0.0086 × 10⁻⁶，0.0483 / 0.0086 = 5.6σ），落到 IAU 值上（3.227 × 10⁻⁷ 与 3.0404 × 10⁻⁶），而小行星自己拟合出的质量不是物理的（谷神星为负）。小行星拉动火星与地球，主拟合中火星与地球的常数吸收了这份拉力。正是取最大变体这条规则让陈述的区间保持诚实。

What stopped: the pre-registered configuration (section 5), and with it nothing else. The epoch offset it lacked, the constant shift dt added to the times of each W2J00 group (section 5), is large: for the Black Birch seven-inch group dt(B7) = −0.0014039 d × 86 400 s/d = −121 s, and for the Washington six-inch group dt(W6) = +0.0004534 d × 86 400 s/d = +39 s, far larger than any clock error of the period. Whether this is a time-scale convention or a reduction effect in the catalogue we do not know.

停下的是预注册配置（第 5 节），别的都没有停。它缺的历元偏移，即加到 W2J00 每组时刻上的常数移动 dt（第 5 节），很大：黑桦七英寸组 dt(B7) = −0.0014039 天 × 86 400 秒/天 = −121 秒，华盛顿六英寸组 dt(W6) = +0.0004534 天 × 86 400 秒/天 = +39 秒，远大于那个年代任何时钟的误差。这是时间尺度的约定还是星表中的归算效应，我们不知道。

## 12. What we now know, and what we do not · 我们现在知道什么，还不知道什么

Certain, from the places of 1977–1996 with light and the laboratory G:

由 1977–1996 年的位置、光和实验室的 G，确定的有：

- the pull between the Sun and planets falls off as the distance to a power between 1.99999896 and 2.00000104;
  太阳与行星之间的拉力随距离的幂次减小，幂次在 1.99999896 与 2.00000104 之间；
- the star frame of these catalogues turns by less than 0.527″ per year;
  这些星表的恒星参考架每年转动小于 0.527 角秒；
- the Earth's orbit is one ellipse to within 7820 km, with a constant areal rate to 2.52 × 10⁻⁵;
  地球轨道是一个椭圆，误差不超过 7820 km，面积速度恒定到 2.52 × 10⁻⁵；
- light crosses its semi-major axis in 445.186–510.215 s (7.42–8.50 minutes), which is 133.4–153.0 million km;
  光走过它的半长轴需要 445.186–510.215 秒（7.42–8.50 分钟），即 1.334–1.530 亿千米；
- the Sun's GM is 0.94–1.42 × 10¹¹ km³ s⁻² and its mass 1.41–2.13 × 10³⁰ kg;
  太阳的 GM 为 0.94–1.42 × 10¹¹ km³ s⁻²，质量为 1.41–2.13 × 10³⁰ kg；
- the planets' masses as stated in section 10, by two routes that agree.
  行星质量如第 10 节所述，两条路线相互一致。

Not known from this chapter: whether the same law holds beyond Neptune or outside the Solar System (inference frontier, `z12.law_beyond`); q to better than 10⁻⁶ (measurement frontier, `z12.index_precision`: 5σ alone is 8.1 × 10⁻⁷, so more angles of the same kind will not do it); the scale to better than 7%, which needs ranging rather than angles (the AU's interval, 133 463 438–152 958 584 km, has its middle at 143.21 million km and a half-width of (152.96 − 133.46) / 2 = 9.75 million km, and 9.75 / 143.21 = 6.8%, about ±7%).

本章不知道的：同一定律在海王星以外或太阳系之外是否成立（推理边界，`z12.law_beyond`）；比 10⁻⁶ 更好的 q（测量边界，`z12.index_precision`：单是 5σ 就有 8.1 × 10⁻⁷，同类角度测量再多也不够）；比 7% 更好的尺度，那需要测距而不是角度（天文单位的区间 133 463 438–152 958 584 km 中点为 1.4321 亿千米，半宽为 (152.96 − 133.46) / 2 = 9.75 百万千米，9.75 / 143.21 = 6.8%，约 ±7%）。

## 13. Dialogue with research · 与研究的对话

**D1 · Modern ephemerides (Park et al. 2021, DE440; IAU 2012 B2; IAU 2009 mass ratios). Verdict: proved.** Modern ephemerides fit relativistic dynamics to radar and spacecraft ranging, VLBI and lunar laser ranging, and give the AU as 149 597 870.7 km (now a defined constant) and GM☉ = 1.32712440041 × 10¹¹ km³ s⁻². Every one of these values, and the IAU 2009 mass ratios of all eight planets by both routes, lies inside our intervals. Our intervals are wide; theirs rest on ranging and relativity, which this chapter does not use.

**D1 · 现代历表（Park 等 2021，DE440；IAU 2012 B2；IAU 2009 质量比）。结论：证明。** 现代历表把相对论动力学拟合到雷达与航天器测距、VLBI 与月球激光测距上，给出天文单位 149 597 870.7 km（现在是定义常数）与 GM☉ = 1.32712440041 × 10¹¹ km³ s⁻²。这些值，以及两条路线下八颗行星的 IAU 2009 质量比，全部落在我们的区间内。我们的区间宽；它们的区间依靠测距与相对论，而本章两者都不用。

**D2 · The Hipparcos frame (Kovalevsky et al. 1997). Verdict: extended.** Hipparcos tied its star frame to quasars to 0.25 mas (0.000 25″) per year in rotation. W1J00 and W2J00 are referred to Hipparcos; our dynamical bound, 0.527″ per year (0.5262″ before rounding up), is 0.5262″ / 0.000 25″ = 2105 times looser but reaches the same property of the frame from the planets alone, with no quasars and no assumption that distant galaxies do not turn.

**D2 · 依巴谷参考架（Kovalevsky 等 1997）。结论：扩展。** 依巴谷把它的恒星参考架与类星体相连，转动精度为每年 0.25 毫角秒（0.000 25 角秒）。W1J00 与 W2J00 以依巴谷为参照；我们的动力学上限每年 0.527 角秒（向上取整前为 0.5262 角秒），0.5262 / 0.000 25 = 2105，宽 2105 倍，但只用行星就到达了参考架的同一个性质，不用类星体，也不需要假定遥远的星系不转。

**D3 · Mercury's perihelion. Verdict: beyond the frontier.** General relativity advances Mercury's perihelion by 43″ per century beyond Newton. Mimicked by a power law, that is a shift of q by about 1.6 × 10⁻⁷. Our interval is 2.00000104 − 1.99999896 = 2.08 × 10⁻⁶ wide, and 2.08 × 10⁻⁶ / 1.6 × 10⁻⁷ = 13 times larger: these data cannot see relativity. Where the 1.6 × 10⁻⁷ comes from: one radian is 360° / (2π) = 57.2958°, and 57.2958° × 3600″/° = 206 265″, so 43″ = 43 / 206 265 rad = 2.085 × 10⁻⁴ rad. Mercury goes round 36 525 d / 87.97 d = 415.2 times a century, so that is 2.085 × 10⁻⁴ / 415.2 = 5.02 × 10⁻⁷ rad per orbit. Under a pull ∝ distance^(−q) the perihelion advances by about π (q − 2) radians per orbit. The reason: on a near-circular orbit the angle from perihelion to aphelion is π / √(3 − q), so from one perihelion to the next the planet turns 2π / √(3 − q), which exceeds a full turn by 2π (1/√(3 − q) − 1); with q = 2 + (q − 2), 1/√(3 − q) = 1/√(1 − (q − 2)) ≈ 1 + (q − 2)/2 when q − 2 is small, so the excess is ≈ 2π × (q − 2)/2 = π (q − 2). Hence q − 2 = 5.02 × 10⁻⁷ / π = 1.6 × 10⁻⁷.

**D3 · 水星近日点。结论：在边界之外。** 广义相对论使水星近日点比牛顿理论多进动每世纪 43 角秒。若用幂律模仿，相当于 q 移动约 1.6 × 10⁻⁷。我们的区间宽 2.00000104 − 1.99999896 = 2.08 × 10⁻⁶，2.08 × 10⁻⁶ / 1.6 × 10⁻⁷ = 13，大十三倍：这些数据看不到相对论。1.6 × 10⁻⁷ 的来由：一弧度 = 360° / (2π) = 57.2958°，57.2958° × 3600″/° = 206 265″，所以 43″ = 43 / 206 265 弧度 = 2.085 × 10⁻⁴ 弧度。水星每世纪绕太阳 36 525 天 / 87.97 天 = 415.2 圈，所以每圈 2.085 × 10⁻⁴ / 415.2 = 5.02 × 10⁻⁷ 弧度。拉力 ∝ 距离^(−q) 时，近日点每圈约前进 π (q − 2) 弧度。理由：在近圆轨道上，从近日点到远日点转过的角度是 π / √(3 − q)，所以从一次近日点到下一次，行星转过 2π / √(3 − q)，比一整圈多 2π (1/√(3 − q) − 1)；写 q = 2 + (q − 2)，q − 2 很小时 1/√(3 − q) = 1/√(1 − (q − 2)) ≈ 1 + (q − 2)/2，所以多出的角度 ≈ 2π × (q − 2)/2 = π (q − 2)。因此 q − 2 = 5.02 × 10⁻⁷ / π = 1.6 × 10⁻⁷。

## 14. Exploration · 探索

**X1 · Thirteen minor planets.** Holding the law and the planets fixed as fitted, we fit only the starting states of thirteen minor planets (Ceres, Pallas, Vesta, Juno, Hebe, Iris, Flora, Metis, Hygiea, Eunomia, Melpomene, Amphitrite, Nemausa) to their own W1J00 and W2J00 places. In W2J00 they fit to 0.28–0.48″ in declination and 0.34–0.91″ in right ascension, close to the planets' level: the law measured on eight large bodies also moves these small ones. In W1J00 the right ascensions reach 8.4″ (shorter arcs); this is exploration and changes no entry.

**X1 · 十三颗小行星。** 把定律与行星固定在拟合值上，只拟合十三颗小行星（谷神星、智神星、灶神星、婚神星、韶神星、虹神星、花神星、颖神星、健神星、司法星、司曲星、海女星、山林女神星）的初始状态，用它们自己在 W1J00 与 W2J00 中的位置。在 W2J00 中赤纬残差 0.28–0.48″、赤经 0.34–0.91″，接近行星的水平：在八个大天体上测得的定律也推动着这些小天体。在 W1J00 中赤经达 8.4″（弧段较短）；这是探索，不改变任何条目。

**X2 · Z11's gravity-free orbit shape.** Z11 measured, from the Sun's apparent size in 2020 and with no law of gravitation, that the Earth's largest distance from the Sun exceeds its smallest by a factor 1.031–1.0371. Our fitted orbit gives 1.0339910–1.0339940. For an ellipse of semi-major axis a and eccentricity e the largest distance is a(1 + e) and the smallest a(1 − e), so the ratio is (1 + e)/(1 − e); with e = 0.0167115–0.0167129 from section 7 (unrounded), (1 + 0.0167115)/(1 − 0.0167115) = 1.0339910 and (1 + 0.0167129)/(1 − 0.0167129) = 1.0339939, stated outward as 1.0339940. The two agree, and the second is about 2000 times narrower: the widths are 1.0371 − 1.031 = 0.0061 and 1.0339940 − 1.0339910 = 0.0000030, and 0.0061 / 0.0000030 = 2033.

**X2 · Z11 不用引力的轨道形状。** Z11 由 2020 年太阳的视大小、不用任何引力定律测得：地球离太阳的最大距离是最小距离的 1.031–1.0371 倍。我们拟合的轨道给出 1.0339910–1.0339940。半长轴为 a、偏心率为 e 的椭圆，最大距离为 a(1 + e)，最小距离为 a(1 − e)，所以比值为 (1 + e)/(1 − e)；取第 7 节未取整的 e = 0.0167115–0.0167129，(1 + 0.0167115)/(1 − 0.0167115) = 1.0339910，(1 + 0.0167129)/(1 − 0.0167129) = 1.0339939，向外写作 1.0339940。两者一致，后者窄约两千倍：两者的宽度分别为 1.0371 − 1.031 = 0.0061 与 1.0339940 − 1.0339910 = 0.0000030，0.0061 / 0.0000030 = 2033。

## 15. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

Kinds of input: **M** mathematics, **O** observation, **L** a laboratory law (K02 the speed of light; K03 the constant of gravitation, cited), **DER** a certain entry of the ledger, **E** extrapolation, **H** hypothesis. Each certain entry has a Lean 4 module that checks its logical structure and that no E or H premise is needed; the arithmetic is checked by `test_conclusions.py`, and each Lean threshold is bound to the saved results by a `NUM[...]` tag.

输入的类别：**M** 数学，**O** 观测，**L** 实验室定律（K02 光速；K03 引力常数，引用），**DER** 账本中的确定条目，**E** 外推，**H** 假设。每个确定条目都有一个 Lean 4 模块，检查它的逻辑结构以及不需要任何 E 或 H 前提；算术由 `test_conclusions.py` 核对，每个 Lean 阈值由 `NUM[...]` 标签绑定到保存的结果。

| Entry · 条目 | Kind · 种类 | Section · 章节 | Lean |
|---|---|---|---|
| `z12.gravity_index` | certain · 确定 (O, L, M) | 6 | [GravityIndex.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/GravityIndex.lean) |
| `z12.star_frame` | certain · 确定 (O, L, M) | 6 | [StarFrameSpin.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/StarFrameSpin.lean) |
| `z12.earth_orbit` | certain · 确定 (DER, M) | 7 | [EarthOrbit.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/EarthOrbit.lean) |
| `z12.light_time` | certain · 确定 (DER, L, M) | 8 | [LightTime.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/LightTime.lean) |
| `z12.au_km` | certain · 确定 (DER, L, M) | 8 | [AuKm.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/AuKm.lean) |
| `z12.sun_gm` | certain · 确定 (DER, M) | 9 | [SunGm.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/SunGm.lean) |
| `z12.sun_mass` | certain · 确定 (DER, L, M) | 9 | [SunMass.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/SunMass.lean) |
| `z12.planet_masses` | certain · 确定 (DER, O, M) | 10 | [PlanetMasses.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/PlanetMasses.lean) |
| `z12.law_beyond` | inference frontier · 推理边界 (DER; H) | 6, 12 | — |
| `z12.index_precision` | measurement frontier · 测量边界 | 12 | — |
| `z12.dlg_de440` | dialogue: proved · 对话：证明 | 13 | — |
| `z12.dlg_frame_spin` | dialogue: extended · 对话：扩展 | 13 | — |
| `z12.dlg_perihelion` | dialogue: beyond the frontier · 对话：在边界之外 | 13 | — |

## Progress · 研究进展

Changes of result only; how each came about is in the [log](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/log.md).

只记结果的变化；每项变化的来由见[日志](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/log.md)。

- 2026-12-25: first results. From the USNO transit-circle places of 1977–1996 and the CMC places of five moons, with amendment 1: q = 1.99999896–2.00000104; the AU 133.4–153.0 million km; the Sun's mass 1.41–2.13 × 10³⁰ kg; planet masses by two routes that agree. The pre-registered configuration stopped at gate (b), the 1.5″ limit on a group's scatter (section 5), and is reported. Knowledge block K03 verified as a measurement.
  2026-12-25：首批结果。由 USNO 1977–1996 年的子午环位置与 CMC 中五颗卫星的位置，含修订 1：q = 1.99999896–2.00000104；天文单位 1.334–1.530 亿千米；太阳质量 1.41–2.13 × 10³⁰ kg；两条路线相互一致的行星质量。预注册配置停在检验 (b)，即每组离散不超过 1.5 角秒的上限（第 5 节），如实报告。知识块 K03 作为测量得到核实。
