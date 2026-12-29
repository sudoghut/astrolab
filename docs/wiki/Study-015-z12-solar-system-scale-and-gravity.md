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

Z11 ended with the Earth–Sun distance, averaged over the Sun's longitude, known only to within a factor of 185.1 / 107.4 = 1.72 (107.4–185.1 million km in the 1730s, from Bradley's aberration readings; Z11 section 6.3), and with the astronomical unit, as a semi-major axis, left on the inference frontier because it needs Kepler's first and second laws. This chapter asks what the motions of the planets themselves can add. Three questions, in order: does the pull between bodies fall off as the square of the distance, and how exactly can we say so from twenty years of positions? With that law measured rather than assumed, how large is the Earth's orbit in kilometres? And how massive are the Sun and the planets?

Z11 结束时，按太阳黄经平均的日地距离只知道到 185.1 / 107.4 = 1.72 倍以内（由布拉德雷的光行差读数得到，18 世纪 30 年代为 107.4–185.1 百万千米；Z11 第 6.3 节），而作为半长轴的天文单位留在推理边界上，因为它需要开普勒第一、第二定律。本章问行星自己的运动还能告诉我们什么。按顺序有三个问题：天体之间的拉力是否随距离的平方减小，根据二十年的位置能说得多准？把这条定律作为测量结果、而不是假定来用，地球轨道以千米计有多大？太阳和行星有多重？

The answers, stated with the series' rule (value ± 5σ, plus the largest shift any pre-registered variant of the analysis produces, at the least favourable end): the power of the distance is q = 1.99999896–2.00000104; the astronomical unit lies between 133.4 and 153.0 million km; the Sun's GM lies between 0.94 and 1.42 × 10¹¹ km³ s⁻²; Jupiter's mass ratio to the Sun is 9.5386–9.5519 × 10⁻⁴ from its moons. Each is certain in the ledger's sense. The masses in kilograms are not: the orbits measure only the product G M, and splitting it needs the laboratory G applied to the Sun, an extrapolation; the Sun's mass, 1.41–2.13 × 10³⁰ kg if it holds, stays on the inference frontier (section 9). The most precise number is the law; the least precise is the scale, and section 8 says why.

按本系列的规则陈述答案（值 ± 5σ，再加上预注册的各种分析变体中最大的移动，取最不利的一端）：距离的幂次 q = 1.99999896–2.00000104；天文单位介于 1.334 亿与 1.530 亿千米之间；太阳的 GM 介于 0.94 与 1.42 × 10¹¹ km³ s⁻² 之间；由卫星得到的木星与太阳质量之比为 9.5386–9.5519 × 10⁻⁴。每一项在账本的意义上都是确定的。以千克计的质量则不是：轨道只测得乘积 G M，要把它拆开，就得把实验室的 G 用到太阳上，这是外推；若外推成立，太阳质量为 1.41–2.13 × 10³⁰ kg，它留在推理边界上（第 9 节）。最精确的是定律，最不精确的是尺度，第 8 节说明原因。

## 2. What we start from · 我们从什么出发

From Z11 we take two laboratory laws and nothing else: angles and time (K01) and the finite, constant speed of light, c = 299 792 458 m/s (K02). Z11's distance (the longitude-averaged Earth–Sun distance of the 1730s from Bradley's aberration readings, 107.4–185.1 million km) is used only as a comparison (section 8), never as an input.

我们从 Z11 只拿两条实验室定律，别的不拿：角度与时间（K01），以及有限而恒定的光速 c = 299 792 458 m/s（K02）。Z11 的距离（由布拉德雷光行差读数得到的 18 世纪 30 年代按黄经平均的日地距离，107.4–185.1 百万千米）只作对照（第 8 节），从不作为输入。

Units. Angles are in degrees (°), arcminutes (′, 1/60 of a degree) and arcseconds (″, 1/3600 of a degree); mas is a milliarcsecond, 0.001″. Times are in days (d), hours (h), minutes (min) and seconds (s). Right ascension is never given here in hours, minutes and seconds of time: a residual in right ascension is the angle on the sky, (α<sub>obs</sub> − α) cos δ, in arcseconds like declination. The factor cos δ is there because circles of equal declination shrink towards the pole: at declination δ such a circle has cos δ times the radius of the equator, so a difference Δα along it spans an arc Δα cos δ on the sky. A rate of turning is written "″ per year".

单位。角度用度（°）、角分（′，一度的 1/60）、角秒（″，一度的 1/3600）；mas 是毫角秒，即 0.001″。时间用天、小时、分钟、秒。赤经在这里从不用时、分、秒表示：赤经残差是天空上的角度 (α<sub>obs</sub> − α) cos δ，和赤纬一样以角秒计。乘以 cos δ 是因为等赤纬圈越靠近天极越小：赤纬 δ 处的等赤纬圈半径是赤道的 cos δ 倍，所以沿它相差 Δα，在天空上对应的弧长是 Δα cos δ。转动速率写作"每年 … 角秒"。

The new knowledge block is K03, the law of gravitation, and it enters as a measurement. We do not assume Newton's inverse square. We let every body pull every other with an acceleration proportional to a constant of the pulling body and to the distance to the power −q, and we let the data decide q along with everything else. K03 also holds a laboratory number, the constant of gravitation G (CODATA 2022: (6.67430 ± 0.00015) × 10⁻¹¹ m³ kg⁻¹ s⁻²), measured with torsion balances between masses of a few kilograms. No certain result of this chapter uses it. Applying it to the Sun would be an extrapolation, so the one step that needs it, the masses in kilograms, ends on the inference frontier (section 9).

新的知识块是 K03，引力定律，它以测量的方式引入。我们不假定牛顿的平方反比。我们让每个天体以一个加速度拉其他每个天体，加速度与施力天体的一个常数成正比、与距离的 −q 次方成正比，让数据连同其他一切一起决定 q。K03 还含有一个实验室数值，引力常数 G（CODATA 2022：(6.67430 ± 0.00015) × 10⁻¹¹ m³ kg⁻¹ s⁻²），由扭秤在几千克的质量之间测得。本章没有哪个确定的结果用到它。把它用到太阳上是外推，所以唯一需要它的一步，即以千克计的质量，停在推理边界上（第 9 节）。

The length unit of the fit, U, is defined by the Sun's constant: μ☉ = (2π/365.25)² U³ d⁻². This is a choice of unit, not a claim: it says how many U a body circling the Sun once in 365.25 days would be away if q were 2. A body's constant μ is defined by its pull: at distance r it gives any other body an acceleration μ / r^q towards itself (section 4). A body on a circle of radius a, turning at n radians per day, needs an acceleration n² a towards the centre (section 6). With q = 2 the two are equal when n² a = μ☉ / a², that is a³ = μ☉ / n². A body that circles once in 365.25 days has n = 2π/365.25 per day, so n² = (2π/365.25)² = μ☉, a³ = 1 and a = 1 U. Nothing in this chapter assumes that U equals the astronomical unit or any number of kilometres. Kilometres enter only through light.

拟合的长度单位 U 由太阳的常数定义：μ☉ = (2π/365.25)² U³ d⁻²。这是单位的选择，不是断言：它说的是，如果 q 是 2，一个 365.25 天绕太阳一圈的天体离太阳多少个 U。天体的常数 μ 由它的拉力定义：在距离 r 处，它给任何其他天体一个指向自己的加速度 μ / r^q（第 4 节）。沿半径 a 的圆、每天转 n 弧度的天体，需要指向圆心的加速度 n² a（第 6 节）。q = 2 时两者相等的条件是 n² a = μ☉ / a²，即 a³ = μ☉ / n²。365.25 天绕一圈的天体 n = 2π/365.25 每天，所以 n² = (2π/365.25)² = μ☉，a³ = 1，a = 1 U。本章没有任何地方假定 U 等于天文单位或任何千米数。千米只通过光进入。

## 3. The data · 数据

**Planets and the Sun.** The US Naval Observatory measured the Sun and the planets with transit circles from 1977 to 1996, and the catalogues W1J00 (Washington six-inch, 1977–1982) and W2J00 (Washington six-inch and the Black Birch seven-inch in New Zealand, 1985–1996) give each observation as a right ascension and declination of date with its time (Rafferty, Holdenried & Urban 2016, CDS I/334). The catalogues run to 1996-02, but their last rows after 1995-10-21 are minor planets only; the Sun and planet places used here run from 1977-09-30 to 1995-10-21. 8251 observations, 15 804 coordinates. These are processed products: USNO rotated the reference stars to the equator of date, applied aberration to them, and reduced limb observations to the centre. The study undoes or bounds each step (README section 3); none of these steps is about the force law, the light time or the masses.

**行星与太阳。** 美国海军天文台在 1977–1996 年用子午环测量太阳与行星，星表 W1J00（华盛顿六英寸，1977–1982）与 W2J00（华盛顿六英寸与新西兰黑桦七英寸，1985–1996）给出每次观测的当日赤经、赤纬与时刻（Rafferty、Holdenried 与 Urban 2016，CDS I/334）。星表延续到 1996-02，但 1995-10-21 之后的最后几行全是小行星；这里用到的太阳与行星位置从 1977-09-30 到 1995-10-21。共 8251 次观测、15 804 个坐标。这些是处理过的产品：USNO 把参考星转到当日赤道、对参考星施加了光行差，并把边缘观测归算到中心。本研究对每一步要么撤销、要么界定（README 第 3 节）；这些步骤都与力的规律、光行时间或质量无关。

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

Where the formula comes from. The vector r/|r|^(q+1) equals (r/|r|) × |r|^(−q): r/|r| has length 1 and points along r, and |r|^(−q) is the size of the pull at that distance. So every term is a pull of size μ × distance^(−q) along the line joining two bodies. In a fixed (non-accelerating) frame, write Rᵢ for the position of planet i and R☉ for the Sun's. Planet i is pulled by the Sun and by every other planet j:

  R̈ᵢ = −μ☉ (Rᵢ − R☉)/|Rᵢ − R☉|^(q+1) − Σⱼ≠ᵢ μⱼ (Rᵢ − Rⱼ)/|Rᵢ − Rⱼ|^(q+1),

and the Sun is pulled by every planet k. Since R☉ − Rₖ = −rₖ,

  R̈☉ = −Σₖ μₖ (R☉ − Rₖ)/|R☉ − Rₖ|^(q+1) = +Σₖ μₖ rₖ/|rₖ|^(q+1).

The position relative to the Sun is rᵢ = Rᵢ − R☉, so r̈ᵢ = R̈ᵢ − R̈☉; also Rᵢ − R☉ = rᵢ and Rᵢ − Rⱼ = rᵢ − rⱼ. Subtracting R̈☉ adds −Σₖ μₖ rₖ/|rₖ|^(q+1). Its term with k = i, −μᵢ rᵢ/|rᵢ|^(q+1), joins the Sun's pull to give −(μ☉ + μᵢ) rᵢ/|rᵢ|^(q+1); its terms with k = j ≠ i, −μⱼ rⱼ/|rⱼ|^(q+1), join the sum over j as the second term in the brackets. That is the equation above.

公式从哪里来。向量 r/|r|^(q+1) 等于 (r/|r|) × |r|^(−q)：r/|r| 长度为 1、沿 r 的方向，|r|^(−q) 是该距离上拉力的大小。所以每一项都是沿两个天体连线、大小为 μ × 距离^(−q) 的拉力。在一个固定（不加速）的坐标系中，把行星 i 的位置记作 Rᵢ，太阳的记作 R☉。行星 i 受太阳和其他每颗行星 j 的拉力：

  R̈ᵢ = −μ☉ (Rᵢ − R☉)/|Rᵢ − R☉|^(q+1) − Σⱼ≠ᵢ μⱼ (Rᵢ − Rⱼ)/|Rᵢ − Rⱼ|^(q+1)，

太阳受每颗行星 k 的拉力。由于 R☉ − Rₖ = −rₖ，

  R̈☉ = −Σₖ μₖ (R☉ − Rₖ)/|R☉ − Rₖ|^(q+1) = +Σₖ μₖ rₖ/|rₖ|^(q+1)。

相对于太阳的位置是 rᵢ = Rᵢ − R☉，所以 r̈ᵢ = R̈ᵢ − R̈☉；并且 Rᵢ − R☉ = rᵢ，Rᵢ − Rⱼ = rᵢ − rⱼ。减去 R̈☉ 就多出 −Σₖ μₖ rₖ/|rₖ|^(q+1)。其中 k = i 的一项 −μᵢ rᵢ/|rᵢ|^(q+1) 与太阳的拉力合并，得到 −(μ☉ + μᵢ) rᵢ/|rᵢ|^(q+1)；k = j ≠ i 的各项 −μⱼ rⱼ/|rⱼ|^(q+1) 并入对 j 的求和，成为方括号里的第二项。这就是上面的方程。

**The observer.** Transit circles sit on the Earth, not at the Earth–Moon barycentre. The geocentre is EMB plus a small monthly wobble. Rather than take the Moon's orbit from a theory, the study searches the data for its periods: the sidereal month (27.3172 d) and the draconic month (27.2116 d) come out uniquely; the anomalistic month does not and is not used.

**观测者。** 子午环在地球上，不在地月质心。地心等于 EMB 加上一个小的逐月晃动。本研究不从理论取月球轨道，而是在数据中搜索它的周期：恒星月（27.3172 天）与交点月（27.2116 天）唯一地找到；近点月找不唯一，不用。

**A place on the sky.** A planet is seen where it was when the light left it. Write r⊕(t) for the position of the geocentre at time t (the letter G is kept for the constant of gravitation) and r(t) for the planet's position. The place observed at time t is the direction from r⊕(t) to r(t′), where t′ is the earlier time at which the light left the planet. The delay t − t′ is the distance the light travelled times τ, where τ, in days per U, is the time light takes to cross one unit of length: t′ = t − τ |r(t′) − r⊕(t)|. Since t′ appears on both sides, it is found by iteration: start with t′ = t, put the result back into the right-hand side, and repeat (three rounds suffice). This is the only place where light time enters, and τ is a free parameter: the delay grows with distance, so the data measure it. The direction is then turned by a possible slow rotation of the star frame, ω (t − t₀), with ω a free three-vector (an axis and a rate of turning) and t₀ the epoch of the starting values, 1987 January 23 (JD 2 446 800.5), and the disk bodies receive constant offsets per instrument (Uranus and Neptune, nearly points, have none and anchor the frame). The aberration USNO put into its reference stars is fitted as a separate nuisance term τ<sub>ab</sub> and never used.

**天空中的一个位置。** 看到的行星是光离开它时的位置。把时刻 t 地心的位置记作 r⊕(t)（字母 G 留给引力常数），行星的位置记作 r(t)。时刻 t 观测到的位置是从 r⊕(t) 指向 r(t′) 的方向，t′ 是光离开行星的较早时刻。延迟 t − t′ 等于光走过的距离乘以 τ，τ 以天/U 计，是光走过一个长度单位所需的时间：t′ = t − τ |r(t′) − r⊕(t)|。t′ 出现在等式两边，所以用迭代求出：先取 t′ = t，把结果代回右边，重复（三轮就够）。光行时间只在这里进入，τ 是自由参数：延迟随距离增大，所以数据能测出它。然后这个方向按恒星参考架可能的缓慢转动 ω (t − t₀) 旋转，ω 是自由的三维向量（一个轴与一个转动速率），t₀ 是初始值的历元，1987 年 1 月 23 日（JD 2 446 800.5）；有圆面的天体每台仪器加一个常数偏移（天王星与海王星几乎是点，没有偏移，作为参考架的锚）。USNO 放进参考星的光行差作为单独的冗余参数 τ<sub>ab</sub> 拟合，从不使用。

Altogether 102 free parameters are fitted to 15 804 coordinates by least squares: 48 starting values + 8 μᵢ + q + τ + τ<sub>ab</sub> + 3 components of ω + 14 terms of the Moon's wobble (two frequencies and 6 + 6 coefficients: for each frequency, a cosine and a sine coefficient on each of the 3 axes, 3 × 2 = 6) + 24 disk offsets + 2 epoch offsets (section 5) = 102.

总共 102 个自由参数，用最小二乘拟合 15 804 个坐标：48 个初始值 + 8 个 μᵢ + q + τ + τ<sub>ab</sub> + ω 的 3 个分量 + 月球晃动的 14 项（两个频率与 6 + 6 个系数：每个频率在 3 个轴上各有一个余弦系数和一个正弦系数，3 × 2 = 6）+ 24 个圆面偏移 + 2 个历元偏移（第 5 节）= 102。

## 5. How the fit is judged · 怎样评判拟合

The rules for when a fit may give entries are these: each group of observations (instrument × body × coordinate) gets its own error scale from its median absolute residual, σ = 1.4826 × the median of the absolute residuals (for errors with a normal, bell-shaped distribution, half of them lie within 0.6745σ of zero, and 1/0.6745 = 1.4826; the median is used because a few wild points barely move it); points beyond 5σ are clipped; the fit stops at one of four gates: (a) if more than 2% of all coordinates, or 5% of any group, are clipped; (b) if any group's scatter exceeds 1.5″ (arcseconds); (c) if it fails to converge; (d) if the Moon's periods are not found, or if three further fits, started from positions and velocities perturbed with three different random seeds and from q₀ = 2.002, 1.998 and 2.002, do not reach the same answer. Eight variants of the analysis, labelled V0–V7 (V0 step size, V1 precession model (the model used to undo USNO's rotation to the equator of date; precession and nutation, the slow turning and nodding of the Earth's axis, are cited, not earned in this series), V2 time scale, V3 phase terms, V4 offsets, V5 single-limb observations, V6 three massive minor planets, V7 clipping level), must each pass the same gates, and the largest shift they produce widens every interval.

拟合何时可以给出条目，规则如下：每组观测（仪器 × 天体 × 坐标）由残差的中位绝对偏差得到自己的误差尺度，σ = 1.4826 × 残差绝对值的中位数（误差服从正态即钟形分布时，一半误差落在零两侧 0.6745σ 以内，1/0.6745 = 1.4826；用中位数是因为少数离群点几乎移不动它）；超过 5σ 的点剔除；拟合在四道检验之一停止：(a) 剔除超过全部坐标的 2% 或任一组的 5%；(b) 任一组的离散超过 1.5 角秒（″）；(c) 不收敛；(d) 找不到月球的周期，或者另外三次拟合不能到达同一个答案；这三次的起点是用三个不同随机种子扰动过的位置与速度，q₀ 分别取 2.002、1.998、2.002。八个分析变体，记为 V0–V7（V0 步长、V1 岁差模型（用来撤销 USNO 转到当日赤道那次旋转的模型；岁差与章动，即地球自转轴缓慢的转动与点头，是引用的，本系列没有证明）、V2 时间尺度、V3 位相项、V4 偏移、V5 单边缘观测、V6 三颗有质量的小行星、V7 剔除水平），都必须通过同样的检验，它们产生的最大移动加宽每个区间。

The pre-registered configuration stopped at gate (b): the Black Birch Mars right ascensions scatter by 2.62″ (an angle on the sky), above the 1.5″ limit. The cause is a time offset common to the whole group: one constant shift of the observation times, about two minutes of time, removes it (the fitted shift is −0.0014039 d × 86 400 s/d = −121 s). The fit therefore needs one more parameter per W2J00 instrument: an epoch offset, added to the time of every place of that group, with W1J00 as the time reference. Writing dt for the epoch offset, B7 for the W2J00 group of the Black Birch seven-inch and W6 for the W2J00 group of the Washington six-inch, the two offsets come out as dt(B7) = −0.0014039 d × 86 400 s/d = −121 s and dt(W6) = +0.0004534 d × 86 400 s/d = +39 s (section 11). With them the fit passes every gate: 5 of 15 804 coordinates (0.03%) clipped, largest group scatter 0.88″, every variant and every start in agreement, and a known-answer test (simulated data with the fit's own scatter, fitted from a perturbed start) recovering every parameter within 1.35σ.

预注册配置停在检验 (b)：黑桦的火星赤经离散为 2.62 角秒（天空上的角度），超过 1.5 角秒的上限。原因是整组共有的时间偏移：观测时刻整体移动一个常数、约两分钟，就消除了它（拟合出的移动为 −0.0014039 天 × 86 400 秒/天 = −121 秒）。因此拟合需要为 W2J00 的每台仪器多加一个参数：历元偏移，加到该组每个位置的时刻上，以 W1J00 为时间参照。把历元偏移记作 dt，W2J00 中黑桦七英寸的组记作 B7、华盛顿六英寸的组记作 W6，两个偏移为 dt(B7) = −0.0014039 天 × 86 400 秒/天 = −121 秒与 dt(W6) = +0.0004534 天 × 86 400 秒/天 = +39 秒（第 11 节）。加上它们，拟合通过全部检验：剔除 15 804 个坐标中的 5 个（0.03%），最大的组离散 0.88″，每个变体、每个起点都一致；已知答案检验（用拟合自身的离散生成模拟数据，从扰动的起点拟合）把每个参数恢复到 1.35σ 以内。

<details><summary><b>Process note · 过程注</b></summary>

The gates and the eight variants above were fixed before any result was seen (README section 4.4). The time offset common to the Black Birch group was found during development. Amendment 1, committed before the official run, freed one epoch offset for each W2J00 instrument (README section 4.9). The pre-registered configuration, without these offsets, is still run and reported, and its stop stands; the entries in this chapter come from the amended configuration.

上述检验与八个变体都是在看到任何结果之前规定的（README 第 4.4 节）。黑桦组共有的时间偏移是在开发中发现的。修订 1 在正式运行之前提交，为 W2J00 的每台仪器放开一个历元偏移（README 第 4.9 节）。不含这些偏移的预注册配置照常运行并报告，它的停止仍然成立；本章的条目来自修订后的配置。

</details>

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/1-residuals.svg" width="720" alt="Residuals of every place, by body and instrument, 1977-1995"></p>

**Figure 1.** Every observed place minus the fitted motion. The Sun, Mercury and Venus were observed only in 1977–1982; the outer planets show the near-yearly gaps of conjunction. The rms ranges from 0.31″ (Uranus, Neptune) to 0.88″ (Venus).<br>
**图 1** 每个观测位置减去拟合的运动。太阳、水星、金星只在 1977–1982 年观测；外行星显示出接近每年一次的合日空缺。均方根从 0.31″（天王星、海王星）到 0.88″（金星）。

<!-- data: fit-judged -->
**Data · 数据.** [`transit_circle_residuals`](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/viewer/transit_circle_residuals/train) (8251 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/resolve/main/data/transit_circle_residuals.csv)): `body`, `telescope`, `t_tt_d`, `resid_ra_arcsec`, `resid_dec_arcsec`, `status_ra`, `status_dec`; [`gate_scatter`](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/viewer/gate_scatter/train) (72 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/resolve/main/data/gate_scatter.csv)): `configuration`, `set_name`, `sigma_g_arcsec`, `clipped_fraction`, `passes_set_gate`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Group `transit_circle_residuals` by `body`, `telescope` and coordinate, keep the rows whose `status_ra` (or `status_dec`) is `used`, and take σ = 1.4826 × the median of the absolute residuals. Compare with `sigma_g_arcsec` of `gate_scatter` for `configuration` = `amend1`.<br>把 `transit_circle_residuals` 按 `body`、`telescope` 与坐标分组，保留 `status_ra`（或 `status_dec`）为 `used` 的行，取 σ = 1.4826 × 残差绝对值的中位数。与 `gate_scatter` 中 `configuration` = `amend1` 的 `sigma_g_arcsec` 比较。
2. Count the clipped coordinates: 5 of 15 804 (0.03 %) in the amended configuration; every set has `passes_set_gate` true and the largest σ is 0.88″.<br>数被剔除的坐标：修订后的配置中 15 804 个里有 5 个（0.03%）；每个集合的 `passes_set_gate` 都为真，最大的 σ 是 0.88″。
3. Now take `configuration` = `prereg`: the Black Birch Mars right ascensions have σ = 2.62″, above the 1.5″ gate. That is the stop of section 5.<br>再看 `configuration` = `prereg`：Black Birch 火星赤经的 σ = 2.62″，超过 1.5″ 的闸门。这就是第 5 节的停止。

*Explore · 探索*

- Plot the Black Birch right-ascension residuals against `t_tt_d`. Is the pattern a constant offset in time, as amendment 1 assumes, or does it drift?<br>把 Black Birch 赤经残差对 `t_tt_d` 作图。图形是时间上的常数偏移（修订 1 的假定），还是在漂移？
- Compute each body's rms in 10-day bins. Where are the residuals correlated in time, and by how much does that inflate σ (the factor F of section 12)?<br>按 10 天分箱计算每个天体的均方根。残差在哪里随时间相关，它使 σ 放大多少（第 12 节的因子 F）？

</details>
<!-- /data -->

## 6. The power of the distance · 距离的幂次

**Result.** q = 1.9999999992 ± 1.6 × 10⁻⁷; with 5σ and the largest variant shift (2.2 × 10⁻⁷, from V4, the variant without per-body offsets; section 5) the stated interval is **1.99999896–2.00000104**. The arithmetic: σ is 1.6287 × 10⁻⁷ before rounding, so 5σ = 5 × 1.6287 × 10⁻⁷ = 8.14 × 10⁻⁷; adding 2.22 × 10⁻⁷ gives 1.036 × 10⁻⁶; 1.9999999992 − 1.036 × 10⁻⁶ = 1.9999989632 and 1.9999999992 + 1.036 × 10⁻⁶ = 2.0000010352, rounded outward.

**结果。** q = 1.9999999992 ± 1.6 × 10⁻⁷；取 5σ 再加最大的变体移动（2.2 × 10⁻⁷，来自 V4，即去掉每个天体偏移的变体；第 5 节），陈述的区间为 **1.99999896–2.00000104**。算式：σ 取整前为 1.6287 × 10⁻⁷，所以 5σ = 5 × 1.6287 × 10⁻⁷ = 8.14 × 10⁻⁷；加上 2.22 × 10⁻⁷ 得 1.036 × 10⁻⁶；1.9999999992 − 1.036 × 10⁻⁶ = 1.9999989632，1.9999999992 + 1.036 × 10⁻⁶ = 2.0000010352，向外取整。

Why so tight from positions good to a third of an arcsecond? Because q is set by how the orbital periods scale with size. Take a near-circular orbit of radius a (in U) about the Sun, with μ = μ☉ the Sun's constant (section 2) and n the planet's mean motion, the angle it turns through per day (n = 2π / period). A body on a circle of radius a turning at angular rate n is at a (cos nt, sin nt); differentiating twice gives a (−n² cos nt, −n² sin nt), which is −n² times the position: an acceleration n² a towards the centre (the same as v²/a with the speed v = n a). The pull supplies μ a^(−q). Setting the two equal, n² a = μ a^(−q); dividing by a gives n² = μ a^(−q−1) = μ a^(−(q+1)), so n² ∝ a^(−(q+1)). The period is 2π / n, and n ∝ a^(−(q+1)/2), so the period ∝ a^((q+1)/2). Mercury's and Neptune's distances differ by a factor 30.07 / 0.387 = 77.7; with q = 2, n² ∝ a⁻³ and the period ∝ a^(3/2), so their years differ by 77.7^(3/2) = 685; over twenty years, each planet's mean motion is measured to about a part in 10⁷ or better (worked out below). The ratio of the two periods is 77.7^((q+1)/2), so its logarithm is ((q + 1)/2) × ln 77.7, and a change of q by 10⁻⁶ changes that logarithm, which is the ratio's relative change, by ½ × ln 77.7 × 10⁻⁶ = ½ × 4.35 × 10⁻⁶ = 2.2 × 10⁻⁶. Turned around, q + 1 = 2 ln(period ratio) / ln(size ratio); differentiating, with q + 1 ≈ 3, an error in either ratio moves q by δq ≈ [2 × (relative error of the period ratio) + 3 × (relative error of the size ratio)] / ln 77.7 (the relative error of a ratio is the error of its logarithm). Both ratios come from angles. A mean motion is fixed to about (angular error of a place) ÷ (angle swept), improved by √N for N independent places. Neptune, the slowest, moves 360° × 18.06 / 164.8 = 39.4° = 142 000″ in the 18.06 years of data; one pair of places good to 0.31″ gives 0.31″ / 142 000″ = 2.2 × 10⁻⁶; its 2697 measured coordinates divide this by √2697 = 51.9, to 4.2 × 10⁻⁸; a straight-line fit through places spread evenly in time is √12 = 3.5 times less precise than that, 1.5 × 10⁻⁷. Mercury sweeps far more angle, so the period ratio is uncertain by about 1.5 × 10⁻⁷. The sizes: an outer planet's yearly loop on the sky is the Earth's orbit seen from the planet, about 1 U / distance radians across, for Neptune 206 265″ / 30.07 = 6860″, so 0.31″ / (51.9 × 6860″) = 8.7 × 10⁻⁷ is the relative error of Neptune's distance in U. Mercury's distance comes from its greatest elongation from the Sun, about 22.8°: sin(elongation) = a_Mercury / a<sub>Earth</sub>, so its relative error is the angular error ÷ tan(elongation); with 0.76″ / √636 = 0.030″, that is 0.030″ / (0.420 × 206 265″) = 3.5 × 10⁻⁷. The size ratio is then uncertain by √(8.7² + 3.5²) × 10⁻⁷ = 9.4 × 10⁻⁷, and this one pair gives δq ≈ (2 × 1.5 × 10⁻⁷ + 3 × 9.4 × 10⁻⁷) / 4.35 = 7 × 10⁻⁷, mostly from the sizes. The fit uses all eight bodies at once. Jupiter alone, with a loop of 206 265″ / 5.20 = 39 600″ and 2438 coordinates at 0.34″, has a distance error of 0.34″ / (49.4 × 39 600″) = 1.7 × 10⁻⁷ and gives δq ≈ 3 × 1.7 × 10⁻⁷ / ln 5.20 = 3 × 10⁻⁷ against the Earth, whose own distance is fixed by its year. Combining the bodies brings it lower still, to the order of 10⁻⁷, the order of the fitted σ = 1.6 × 10⁻⁷. This is an order-of-magnitude check of where the precision comes from, not a recomputation of σ. A change of q would also make every orbit's perihelion turn: an orbit closes on itself only for q = 2 (and for a spring-like force). This is Bertrand's theorem (1873), quoted here; section 13 works out the turning for a near-circular orbit.

为什么由三分之一角秒精度的位置能得到这么紧的结果？因为 q 由轨道周期随大小的变化决定。取一条绕太阳、半径为 a（以 U 计）的近圆轨道，μ = μ☉ 是太阳的常数（第 2 节），n 是行星的平均运动，即每天转过的角度（n = 2π / 周期）。以角速率 n 沿半径 a 的圆运动的天体位于 a (cos nt, sin nt)；对时间求两次导数得 a (−n² cos nt, −n² sin nt)，即位置的 −n² 倍：指向中心、大小为 n² a 的加速度（与 v²/a 相同，速度 v = n a）。拉力提供 μ a^(−q)。两者相等：n² a = μ a^(−q)；两边除以 a 得 n² = μ a^(−q−1) = μ a^(−(q+1))，所以 n² ∝ a^(−(q+1))。周期为 2π / n，而 n ∝ a^(−(q+1)/2)，所以周期 ∝ a^((q+1)/2)。水星与海王星的距离相差 30.07 / 0.387 = 77.7 倍；q = 2 时 n² ∝ a⁻³、周期 ∝ a^(3/2)，所以它们的年相差 77.7^(3/2) = 685 倍；二十年里，每颗行星的平均运动测到约 10⁷ 分之一或更好（下面算出）。两个周期之比为 77.7^((q+1)/2)，它的对数是 ((q + 1)/2) × ln 77.7，所以 q 改变 10⁻⁶ 会使这个对数，也就是周期比的相对变化，改变 ½ × ln 77.7 × 10⁻⁶ = ½ × 4.35 × 10⁻⁶ = 2.2 × 10⁻⁶。反过来看，q + 1 = 2 ln(周期比) / ln(大小比)；求导并取 q + 1 ≈ 3，任一比值的误差使 q 移动 δq ≈ [2 × (周期比的相对误差) + 3 × (大小比的相对误差)] / ln 77.7（比值的相对误差就是其对数的误差）。两个比值都来自角度。平均运动的精度约为（一个位置的角度误差）÷（扫过的角度），N 个独立位置再提高 √N 倍。最慢的海王星在 18.06 年的数据里移动 360° × 18.06 / 164.8 = 39.4° = 142 000″；一对精度 0.31″ 的位置给出 0.31″ / 142 000″ = 2.2 × 10⁻⁶；它有 2697 个测得的坐标，除以 √2697 = 51.9，得 4.2 × 10⁻⁸；对时间上均匀分布的位置做直线拟合，精度比这差 √12 = 3.5 倍，为 1.5 × 10⁻⁷。水星扫过的角度大得多，所以周期比的不确定度约为 1.5 × 10⁻⁷。再看大小：外行星每年在天空上画的圈，是从行星看地球轨道，宽约 1 U / 距离 弧度，海王星为 206 265″ / 30.07 = 6860″，所以 0.31″ / (51.9 × 6860″) = 8.7 × 10⁻⁷ 是海王星以 U 计的距离的相对误差。水星的距离来自它离太阳的最大距角，约 22.8°：sin(距角) = a_水星 / a_地球，所以相对误差为角度误差 ÷ tan(距角)；0.76″ / √636 = 0.030″，得 0.030″ / (0.420 × 206 265″) = 3.5 × 10⁻⁷。于是大小比的不确定度为 √(8.7² + 3.5²) × 10⁻⁷ = 9.4 × 10⁻⁷，这一对行星给出 δq ≈ (2 × 1.5 × 10⁻⁷ + 3 × 9.4 × 10⁻⁷) / 4.35 = 7 × 10⁻⁷，主要来自大小。拟合同时用八个天体。单看木星：它的圈宽 206 265″ / 5.20 = 39 600″，有 2438 个精度 0.34″ 的坐标，距离误差为 0.34″ / (49.4 × 39 600″) = 1.7 × 10⁻⁷，相对于地球（地球的距离由它的年确定）给出 δq ≈ 3 × 1.7 × 10⁻⁷ / ln 5.20 = 3 × 10⁻⁷。把各天体合起来还会更小，达到 10⁻⁷ 的量级，与拟合的 σ = 1.6 × 10⁻⁷ 同一量级。这是对精度来源的量级核对，不是重新计算 σ。q 的改变还会使每条轨道的近日点转动：只有 q = 2（以及类似弹簧的力）时轨道才首尾闭合。这是伯特兰定理（1873），这里引用；第 13 节算出近圆轨道的转动。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/3-gravity-index.svg" width="720" alt="The interval for q minus 2 and the relativistic shift"></p>

**Figure 2.** q − 2 in units of 10⁻⁷: 5σ is 5 × 1.6287 = 8.1 and the variants add 2.2, so each side is 10.4. Relativity's effect on Mercury, mimicked by a power law, is a shift of 1.6 (section 13) and lies inside.<br>
**图 2** q − 2，以 10⁻⁷ 为单位。5σ 为 5 × 1.6287 = 8.1，变体再加 2.2，每边共 10.4。相对论对水星的效应若用幂律模仿，是 1.6 的移动（第 13 节），落在区间之内。

What the statement covers: the motions of eight bodies between 0.39 and 30 times the Earth's distance, over 1977–1995, within the family of pairwise power laws. A pull of a different form (for example one that depends on velocity) is not excluded by this fit; it would show as residuals the family cannot absorb, and none appear above the gates. The same law beyond Neptune or outside the Solar System is an extrapolation and is recorded as the inference frontier `z12.law_beyond`.

这条陈述覆盖的是：在两两幂律的模型族之内，1977–1995 年间、距太阳 0.39 到 30 倍地球距离的八个天体的运动。形式不同的拉力（例如依赖于速度的）并没有被这次拟合排除；它会表现为模型族吸收不了的残差，而高于检验门槛的残差没有出现。同一定律在海王星以外或太阳系之外成立，是外推，记为推理边界 `z12.law_beyond`。

The same fit bounds the rotation of the star frame in which the places are given: less than **0.527″ per year** about any axis, 0.49″ per year about each equatorial axis (`z12.star_frame`). These come from ω, the fitted rotation of the star frame of section 4, split into its components about the three equatorial axes: x and y in the plane of the equator (x towards the equinox) and z towards the celestial pole. With 5σ and the variants, the component about x lies in −0.0320 to +0.0203″ per year, about y in −0.0779 to +0.1896, and about z in −0.4898 to +0.1546. Each is value ± (5σ + δ), with δ the largest variant shift. For x, the fitted rate −7.733 × 10⁻¹¹ radians per day, times 206 264.8″ per radian and 365.25 days per year, is −0.005826″ per year, with σ = 0.003430 and δ = 0.009015 (V4); 5σ + δ = 0.017148 + 0.009015 = 0.026163, and −0.005826 ∓ 0.026163 gives −0.031989 to +0.020337. The larger end in size is 0.03199 for x, 0.18959 for y and 0.48977 for z; the largest of the three, z's 0.48977, gives the per-axis bound 0.49. A rotation about an oblique axis can combine all three. The rate of turning about an axis with unit vector n̂ is the component ω·n̂ = |ω| cos(angle between ω and n̂), never more than the length |ω| = √(ω<sub>x</sub>² + ω<sub>y</sub>² + ω<sub>z</sub>²); and each component is at most its larger end in size. So the bound about any axis is the length of the vector of the three largest ends, √(0.03199² + 0.18959² + 0.48977²) = 0.5262″ per year, rounded up to 0.527. Z11 had to assume a non-rotating frame within 1″ per year; Z12 measures it from the planets.

同一次拟合给出了位置所在的恒星参考架转动的上限：绕任何轴每年小于 **0.527 角秒**，绕每个赤道坐标轴每年小于 0.49 角秒（`z12.star_frame`）。它们来自 ω，即第 4 节拟合的恒星参考架转动，把它分解为绕三个赤道坐标轴的分量：x 与 y 在赤道面内（x 指向春分点），z 指向天极。取 5σ 加变体后，绕 x 的分量在每年 −0.0320 到 +0.0203 角秒之间，绕 y 在 −0.0779 到 +0.1896 之间，绕 z 在 −0.4898 到 +0.1546 之间。每个都是 值 ± (5σ + δ)，δ 为最大的变体移动。以 x 为例：拟合的转动速率为每天 −7.733 × 10⁻¹¹ 弧度，乘以每弧度 206 264.8 角秒和每年 365.25 天，得每年 −0.005826 角秒，σ = 0.003430，δ = 0.009015（V4）；5σ + δ = 0.017148 + 0.009015 = 0.026163，−0.005826 ∓ 0.026163 给出 −0.031989 到 +0.020337。绝对值较大的一端：x 为 0.03199，y 为 0.18959，z 为 0.48977；三者中最大的是 z 的 0.48977，给出逐轴上限 0.49。绕斜轴的转动可以把三者合在一起。绕单位向量为 n̂ 的轴的转动速率是分量 ω·n̂ = |ω| cos(ω 与 n̂ 的夹角)，不会超过长度 |ω| = √(ω<sub>x</sub>² + ω<sub>y</sub>² + ω<sub>z</sub>²)；而每个分量的大小至多是它绝对值较大的一端。所以绕任何轴的上限是三个最大端组成的向量的长度，√(0.03199² + 0.18959² + 0.48977²) = 每年 0.5262 角秒，向上取整为 0.527。Z11 必须假定参考架每年转动不超过 1 角秒；Z12 由行星测出了它。

<!-- data: power -->
**Data · 数据.** [`fit_parameters`](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/viewer/fit_parameters/train) (115 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/resolve/main/data/fit_parameters.csv)): `name`, `value`, `sigma`, `delta`, `delta_variant`, `interval_lo`, `interval_hi`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Take the row with `name` = `q`: `value` = 1.9999999992, `sigma` = 1.6287 × 10⁻⁷, `delta` = 2.22 × 10⁻⁷ from `delta_variant` V4.<br>取 `name` = `q` 的行：`value` = 1.9999999992，`sigma` = 1.6287 × 10⁻⁷，`delta` = 2.22 × 10⁻⁷，来自 `delta_variant` V4。
2. The interval is value ± (5 × sigma + delta) = 1.9999999992 ± 1.036 × 10⁻⁶, rounded outward to 1.99999896–2.00000104; compare with `interval_lo` and `interval_hi`.<br>区间是 value ± (5 × sigma + delta) = 1.9999999992 ± 1.036 × 10⁻⁶，向外取整为 1.99999896–2.00000104；与 `interval_lo`、`interval_hi` 比较。
3. The star frame's turning: the rows `rot.x`, `rot.y`, `rot.z` (radians per day) times 206 264.8″ per radian and 365.25 days per year, each ± (5 sigma + delta), give the three components of section 6.<br>恒星参考架的转动：`rot.x`、`rot.y`、`rot.z` 三行（弧度每天）乘以每弧度 206 264.8″ 与每年 365.25 天，各取 ± (5 sigma + delta)，得到第 6 节的三个分量。

*Explore · 探索*

- Use the fitted starting states (rows `Mercury.x` … `Neptune.vz`) to compute each planet's semi-major axis and period, and fit log(period) against log(a). Is the slope (q + 1)/2 = 1.5?<br>用拟合出的初始状态（`Mercury.x` … `Neptune.vz` 各行）算出每颗行星的半长轴与周期，对 log(周期) 与 log(a) 作直线拟合。斜率是否等于 (q + 1)/2 = 1.5？
- How much of q's width is σ and how much the variants? What would halving σ buy (section 12)?<br>q 的宽度中有多少来自 σ，多少来自变体？把 σ 减半能换来什么（第 12 节）？

</details>
<!-- /data -->

## 7. Earth's orbit · 地球的轨道

From the fitted motion we take the path of the Earth–Moon barycentre, one point a day for eighteen years (1977-10-01 to 1995-10-21), and fit one ellipse with the Sun at a focus. The path never leaves that ellipse by more than **7820 km** (the stated bound, 5σ plus variants); the rate at which it sweeps area about the Sun is constant to **2.52 × 10⁻⁵** of itself; the semi-major axis is **a<sub>E</sub> = 1.00001299–1.00001383 U** and the eccentricity **e = 0.016711–0.016713**. The 7820 km comes from the largest departure, 4.8565 × 10⁻⁵ U: adding 5σ (5 × 0.02196 × 10⁻⁵ = 0.1098 × 10⁻⁵ U) and the largest variant shift (0.1447 × 10⁻⁵ U) gives 5.1110 × 10⁻⁵ U. One U is the distance light crosses in τ days, τ being the light-time constant of section 4 (days per U), so one U is c × τ × 86 400 s/d in km. At the upper end of τ, 0.00590518357 d per U (found in section 8, where it is written to nine decimals as 0.005905184; both are 0.005905183566 rounded), a U has its largest possible length, 299 792.458 km/s × 0.00590518357 d × 86 400 s/d = 152 956 468 km, and the departure is 5.1110 × 10⁻⁵ × 152 956 468 km = 7818 km, stated as 7820 km. The rate of sweeping area is ½ |r × v|, with r the position from the Sun and v the velocity: in a short time dt the line from the Sun sweeps a thin triangle with sides r and v dt, whose area is ½ |r × v| dt. It is computed for every day of the path; its largest value minus its smallest, divided by its mean, is 2.3819 × 10⁻⁵, and adding 5σ (5 × 0.020313 × 10⁻⁵ = 0.10156 × 10⁻⁵) and the largest variant shift (0.02834 × 10⁻⁵) gives 2.5118 × 10⁻⁵, stated upward as 2.52 × 10⁻⁵. The semi-major axis is half the sum of the largest and smallest distance from the Sun in each year, averaged over the years, and the eccentricity is (largest − smallest) / (largest + smallest). The same rule gives a<sub>E</sub> = 1.00001341 ± (5 × 0.00000003 + 0.00000027) = 1.00001341 ± 0.00000042, that is 1.00001299–1.00001383, and e = 0.016712192 ± (5 × 0.000000115 + 0.000000133) = 0.016712192 ± 0.000000706, that is 0.016711486–0.016712898, written outward as 0.016711–0.016713.

我们从拟合的运动取地月质心的路径，十八年间（1977-10-01 至 1995-10-21）每天一个点，拟合一个以太阳为焦点的椭圆。路径离开这个椭圆从不超过 **7820 km**（陈述的上限，5σ 加变体）；它绕太阳扫过面积的速率恒定到自身的 **2.52 × 10⁻⁵**；半长轴 **a<sub>E</sub> = 1.00001299–1.00001383 U**，偏心率 **e = 0.016711–0.016713**。7820 km 来自最大的偏离 4.8565 × 10⁻⁵ U：加上 5σ（5 × 0.02196 × 10⁻⁵ = 0.1098 × 10⁻⁵ U）与最大的变体移动（0.1447 × 10⁻⁵ U），得 5.1110 × 10⁻⁵ U。一个 U 是光在 τ 天内走过的距离，τ 是第 4 节的光行时间常数（天/U），所以一个 U 以千米计为 c × τ × 86 400 秒/天。取 τ 的上端 0.00590518357 天/U（在第 8 节求出，那里保留九位小数写作 0.005905184；两者都是 0.005905183566 的舍入），U 最长，为 299 792.458 km/s × 0.00590518357 天 × 86 400 秒/天 = 152 956 468 km，所以偏离是 5.1110 × 10⁻⁵ × 152 956 468 km = 7818 km，陈述为 7820 km。扫过面积的速率为 ½ |r × v|，r 是从太阳起算的位置，v 是速度：在很短的时间 dt 内，从太阳出发的连线扫过一个两边为 r 与 v dt 的细三角形，面积为 ½ |r × v| dt。对路径上的每一天都算出这个速率；最大值减最小值、再除以平均值，得 2.3819 × 10⁻⁵，加上 5σ（5 × 0.020313 × 10⁻⁵ = 0.10156 × 10⁻⁵）与最大的变体移动（0.02834 × 10⁻⁵）得 2.5118 × 10⁻⁵，向上写作 2.52 × 10⁻⁵。半长轴取每年离太阳最大与最小距离之和的一半，再对各年平均；偏心率为（最大 − 最小）/（最大 + 最小）。按同一规则，a<sub>E</sub> = 1.00001341 ± (5 × 0.00000003 + 0.00000027) = 1.00001341 ± 0.00000042，即 1.00001299–1.00001383；e = 0.016712192 ± (5 × 0.000000115 + 0.000000133) = 0.016712192 ± 0.000000706，即 0.016711486–0.016712898，向外写作 0.016711–0.016713。

These are Kepler's first and second laws, now as measured facts about this orbit over these years and with their tolerance stated, not as premises. The departures are real: they are the pulls of Venus, Jupiter and the other planets, which the fitted motion contains and a fixed ellipse cannot. This is what Z11 lacked to turn a longitude-averaged distance into a semi-major axis.

这就是开普勒第一、第二定律，现在作为关于这条轨道、这些年份的测量事实，并写明了容差，而不是作为前提。偏离是真实的：它们是金星、木星与其他行星的拉力，拟合的运动里有它们，一个固定的椭圆里没有。Z11 要把按黄经平均的距离变成半长轴，缺的正是这一点。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/2-earth-orbit.svg" width="720" alt="Earth's distance from the Sun and its departure from one ellipse, 1977-1995"></p>

**Figure 3.** Top: the Earth–Moon barycentre's distance from the Sun. Bottom: its departure from the single best ellipse, in the orbital plane and out of it.<br>
**图 3** 上：地月质心到太阳的距离。下：它偏离唯一的最佳椭圆的量，分面内与面外。

<!-- data: earth-orbit -->
**Data · 数据.** [`earth_path`](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/viewer/earth_path/train) (1319 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/resolve/main/data/earth_path.csv)): `t_tt_d`, `x_u`, `y_u`, `z_u`, `r_u`, `h_u2_per_d`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. For each year take the largest and smallest `r_u`; a is half their sum, averaged over the years (1.00001341 U), and e is (largest − smallest) / (largest + smallest) (0.016712192).<br>每年取 `r_u` 的最大值与最小值；a 是两者和的一半，再对各年平均（1.00001341 U）；e = (最大 − 最小) ÷ (最大 + 最小)（0.016712192）。
2. `h_u2_per_d` is |r × v|, twice the rate of sweeping area. Its (largest − smallest) / mean is 2.3819 × 10⁻⁵: Kepler's second law, measured.<br>`h_u2_per_d` 是 |r × v|，即扫面积速率的两倍。它的 (最大 − 最小) ÷ 平均 = 2.3819 × 10⁻⁵：开普勒第二定律，测得。
3. Fit one ellipse with the Sun at a focus to (`x_u`, `y_u`, `z_u`) and take the largest distance of the path from it: 4.8565 × 10⁻⁵ U, the 7820 km of section 7 after 5σ, the variants and the length of U.<br>对 (`x_u`, `y_u`, `z_u`) 拟合一个以太阳为焦点的椭圆，取路径偏离它的最大距离：4.8565 × 10⁻⁵ U，加上 5σ、变体并换成 U 的长度后就是第 7 节的 7820 千米。

*Explore · 探索*

- Plot the departure from the ellipse against time and look for Venus's synodic period (584 d) and Jupiter's (399 d). Which planet bends the Earth's path most?<br>把偏离椭圆的量对时间作图，找金星的会合周期（584 天）与木星的会合周期（399 天）。哪颗行星使地球路径弯得最多？
- Compute (1 + e)/(1 − e) and compare with Z11's gravity-free 1.031–1.0371 from the Sun's apparent size.<br>计算 (1 + e)/(1 − e)，与 Z11 由太阳视大小、不用引力得到的 1.031–1.0371 比较。

</details>
<!-- /data -->

## 8. Light time and the astronomical unit · 光行时间与天文单位

**Light time.** τ, the time light takes to cross one length unit U (section 4), comes out as τ = 0.005529 ± 0.000042 days per U. The Earth's semi-major axis is a<sub>E</sub> = 1.00001299–1.00001383 U (section 7), so the time light takes to cross it is T = τ × a<sub>E</sub> × 86 400 s per day, and with the least favourable ends: **T = 445.186–510.215 s** (445.186 s ÷ 60 s/min = 7.42 min and 510.215 s ÷ 60 s/min = 8.50 min). The arithmetic, with more digits: τ = 0.005528867 ± 0.000041574; 5σ = 0.000207871, and the largest variant shift (V5, without single-limb observations) is 0.000168446, so τ lies in 0.005528867 ± 0.000376317 = 0.005152550–0.005905184 days per U. Low end, with the lower ends of τ and a<sub>E</sub>: 0.005152550 × 1.00001299 × 86 400 s = 445.186 s. High end, with the upper ends: 0.005905184 × 1.00001383 × 86 400 s = 510.215 s.

**光行时间。** τ 是光走过一个长度单位 U 所需的时间（第 4 节），结果为 τ = 0.005529 ± 0.000042 天/U。地球的半长轴 a<sub>E</sub> = 1.00001299–1.00001383 U（第 7 节），所以光走过它所需的时间 T = τ × a<sub>E</sub> × 86 400 秒/天，取最不利的两端：**T = 445.186–510.215 秒**（445.186 秒 ÷ 60 秒/分钟 = 7.42 分钟，510.215 秒 ÷ 60 秒/分钟 = 8.50 分钟）。多取几位的算式：τ = 0.005528867 ± 0.000041574；5σ = 0.000207871，最大的变体移动（V5，去掉单边缘观测）为 0.000168446，所以 τ 在 0.005528867 ± 0.000376317 = 0.005152550–0.005905184 天/U 之内。下端取 τ 与 a<sub>E</sub> 的下端：0.005152550 × 1.00001299 × 86 400 秒 = 445.186 秒。上端取两者的上端：0.005905184 × 1.00001383 × 86 400 秒 = 510.215 秒。

**The astronomical unit.** The astronomical unit (AU) is the Earth's semi-major axis in kilometres, the distance light covers in the time T just found. With the SI speed of light, AU = c T: **133 463 438–152 958 584 km**. That is 299 792.458 km/s × 445.1861110 s = 133 463 438 km and 299 792.458 km/s × 510.2149153 s = 152 958 584 km (last digit rounded outward). The comparison with Z11 needs one more step. Z11's distance is the Earth–Sun distance of the 1730s averaged over the Sun's longitude, 107.4–185.1 million km from Bradley's aberration readings, and for an ellipse that average equals the semi-minor axis b = a √(1 − e²), not the semi-major axis a (Z11 section 6.4). Here a is the AU and e the eccentricity of the Earth's orbit, e = 0.016711–0.016713 (section 7). Taking the larger e with the lower AU and the smaller e with the upper AU: 133 463 438 km × √(1 − 0.016713²) = 133.44 million km and 152 958 584 km × √(1 − 0.016711²) = 152.94 million km. This semi-minor axis, 133.44–152.94 million km, lies inside Z11's 107.4–185.1, as it must if both are right. The new interval is 152.94 − 133.44 = 19.5 million km wide against Z11's 185.1 − 107.4 = 77.7, so it is 77.7 / 19.5 = 4.0 times narrower.

**天文单位。** 天文单位（AU）是以千米计的地球半长轴，即光在刚求出的时间 T 内走过的距离。用 SI 光速，AU = c T：**133 463 438–152 958 584 km**。即 299 792.458 km/s × 445.1861110 秒 = 133 463 438 km，299 792.458 km/s × 510.2149153 秒 = 152 958 584 km（末位向外取整）。与 Z11 对照还要多一步。Z11 的距离是由布拉德雷光行差读数得到的 18 世纪 30 年代按太阳黄经平均的日地距离，107.4–185.1 百万千米；对椭圆来说，这个平均等于半短轴 b = a √(1 − e²)，而不是半长轴 a（Z11 第 6.4 节）。这里 a 是天文单位，e 是地球轨道的偏心率，e = 0.016711–0.016713（第 7 节）。较大的 e 配天文单位的下端，较小的 e 配上端：133 463 438 km × √(1 − 0.016713²) = 133.44 百万千米，152 958 584 km × √(1 − 0.016711²) = 152.94 百万千米。这个半短轴 133.44–152.94 百万千米落在 Z11 的 107.4–185.1 之内，两者都对时就应当如此。新区间宽 152.94 − 133.44 = 19.5 百万千米，Z11 的宽 185.1 − 107.4 = 77.7，77.7 / 19.5 = 4.0，窄了四倍。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/4-scale.svg" width="720" alt="The astronomical unit from light time compared with Z11 and the IAU value"></p>

**Figure 4.** The size of the Earth's orbit by the two routes. The IAU value is drawn for comparison only.<br>
**图 4** 两条路线给出的地球轨道大小。IAU 的值只作对照画出。

Why is the scale so much weaker than the law? Angles fix the shape of the Solar System in units of U very finely: the Earth's semi-major axis, for example, has a statistical error σ = 3.0 × 10⁻⁸ U (section 7), a few parts in 10⁸. They fix the size only through light time, which shows as a delay of light growing with distance. The delay is τ × distance: from 0.0055289 d/U × 0.2692 U × 1440 min/d = 2.1 min (Venus at its closest among the observations, 0.2692 U) to 0.0055289 × 30.253 × 1440 = 241 min, and 241 min ÷ 60 min/h = 4.0 h (Neptune at its farthest among them, 30.253 U, when the Earth was on the far side of its orbit from Neptune). A delay Δt shows the planet where it was Δt earlier. In that time the planet moves v Δt along its orbit, v being its speed; since Δt = τ × distance, the displacement v τ × distance, seen from that same distance, subtends at most v τ radians, whatever the distance. For Mars, v = 2π × 1.5237 U / 687.0 d = 0.01394 U/d, so v τ = 0.01394 × 0.0055289 = 7.71 × 10⁻⁵ rad = 15.9″. Mars was observed between 0.393 and 2.017 U, so its delay ran from 3.1 to 16.1 min, yet the shift stayed near 16″. A nearly constant shift looks like the planet being slightly behind on its orbit, and a small change in the starting state absorbs it; only the part that varies, as the angle between the planet's motion and the line of sight changes over the synodic cycle, measures τ. In a simplified model (the Earth and one planet on Kepler orbits in one plane, sampled daily over 1977–1995, a check outside the study's run), the shift for Mars runs from 10.8″ to 16.9″; after removing what changes of the two orbits and of the aberration term can absorb, 0.7″ (rms) is left. For Jupiter the shift is about 8–9″ and what is left is 0.07″. The effect left over is thus a fraction of an arcsecond, no larger than the scatter of single places (0.31–0.88″, Figure 1). τ, the light-time constant of section 4, comes out 4.3% below the value the IAU unit implies, 5.9 (about 6) times its own statistical error σ, and V5, the variant that drops single-limb observations, moves it by 4.1σ. The arithmetic: light crosses the IAU unit, 149 597 870.7 km, in 149 597 870.7 km / 299 792.458 km/s = 499.005 s, and 499.005 s ÷ 86 400 s/d = 0.0057755 d. That is per AU. Per U it is 0.0057755 / a<sub>E</sub>, because one AU is a<sub>E</sub> = 1.0000134 U (section 7); U and the AU thus differ by a<sub>E</sub> − 1 = 1.3 × 10⁻⁵, which turns 0.0057755 into 0.0057754 and does not matter at this precision. From above, τ = 0.005528867 and σ = 0.000041574 days per U, rounded here to 0.0055289 and 0.0000416. Then 0.0057755 − 0.0055289 = 0.0002466; 0.0002466 / 0.0057755 = 4.3%; 0.0002466 / 0.0000416 = 5.9σ; and the V5 shift, 0.000168446 (above), gives 0.000168446 / 0.000041574 = 4.05, that is 4.1σ (with the rounded numbers, 0.000168 / 0.0000416 = 4.04 would round to 4.0; the unrounded value is the one stated). The cause of that shift: the reduction of a disk to its centre uses a semi-diameter that also scales with 1/distance. The interval contains the IAU value only because that variant is part of the rule. This is a measured weakness, and it is why astronomy since the 1960s fixes the scale by radar echoes from the planets, not by angles.

为什么尺度比定律弱这么多？角度以 U 为单位把太阳系的形状定得很细：例如地球半长轴的统计误差 σ = 3.0 × 10⁻⁸ U（第 7 节），即 10⁸ 分之几。它们只能通过光行时间确定大小，而光行时间表现为随距离增大的光的滞后。滞后等于 τ × 距离：从 0.0055289 天/U × 0.2692 U × 1440 分钟/天 = 2.1 分钟（观测中最近时的金星，0.2692 U），到 0.0055289 × 30.253 × 1440 = 241 分钟，241 分钟 ÷ 60 分钟/小时 = 4.0 小时（观测中最远时的海王星，30.253 U，当时地球位于其轨道上远离海王星的一侧）。滞后 Δt 让我们看到行星在 Δt 之前的位置。这段时间里行星沿轨道移动 v Δt，v 是它的速度；由于 Δt = τ × 距离，位移 v τ × 距离 从同一距离看去张开的角度至多为 v τ 弧度，与距离无关。火星 v = 2π × 1.5237 U / 687.0 天 = 0.01394 U/天，所以 v τ = 0.01394 × 0.0055289 = 7.71 × 10⁻⁵ 弧度 = 15.9″。火星的观测距离在 0.393 与 2.017 U 之间，滞后从 3.1 分钟变到 16.1 分钟，位移却始终在 16″ 左右。几乎不变的位移看上去就像行星在轨道上稍稍落后，初始状态的一个小改变就能吸收它；只有随会合周期变化的部分（行星运动方向与视线的夹角在变）才能测出 τ。在一个简化模型中（地球与一颗行星在同一平面的开普勒轨道上，1977–1995 年每天取样；这是研究运行之外的一个核对），火星的位移在 10.8″ 到 16.9″ 之间；去掉两条轨道与光行差项的改变所能吸收的部分后，剩下 0.7″（均方根）。木星的位移约为 8–9″，剩下 0.07″。所以剩下的效应只有零点几角秒，不大于单个位置的离散（0.31–0.88″，图 1）。τ 是第 4 节的光行时间常数，它比 IAU 单位对应的值低 4.3%，是其自身统计误差 σ 的 5.9 倍（约 6 倍）；V5，即去掉单边缘观测的变体，使它移动 4.1σ。算式：光走过 IAU 单位 149 597 870.7 km 需要 149 597 870.7 km / 299 792.458 km/s = 499.005 秒，499.005 秒 ÷ 86 400 秒/天 = 0.0057755 天。这是每个天文单位的值。每个 U 的值是 0.0057755 / a<sub>E</sub>，因为一个天文单位等于 a<sub>E</sub> = 1.0000134 U（第 7 节）；所以 U 与天文单位相差 a<sub>E</sub> − 1 = 1.3 × 10⁻⁵，这使 0.0057755 变成 0.0057754，在这里的精度下无关紧要。由上文，τ = 0.005528867，σ = 0.000041574 天/U，这里取整为 0.0055289 与 0.0000416。于是 0.0057755 − 0.0055289 = 0.0002466；0.0002466 / 0.0057755 = 4.3%；0.0002466 / 0.0000416 = 5.9σ；V5 的移动为上文的 0.000168446，0.000168446 / 0.000041574 = 4.05，即 4.1σ（若用取整后的数，0.000168 / 0.0000416 = 4.04，会舍成 4.0；这里陈述的是未取整的值）。这个移动的原因：把圆面归算到中心时用的视半径也随 1/距离变化。区间之所以包含 IAU 值，只是因为这个变体属于规则的一部分。这是一个测出来的弱点，也正是 1960 年代以来天文学用行星的雷达回波、而不是角度来定尺度的原因。

The aberration term τ<sub>ab</sub> (section 4: a separate nuisance term, in days per U like τ, that absorbs the aberration USNO put into its reference stars), by contrast, came out as 0.0057727 ± 0.0000078 days per U. An observer moving at speed v across the line of sight sees the light turned by v/c radians (aberration, Z11). With v in U per day, 1/c is the light time per U, so the angle is v × τ<sub>ab</sub>; for the Earth's mean speed, 2π/365.25 = 0.017202 U per day, it is 0.017202 × 0.0057727 = 9.930 × 10⁻⁵ rad = 20.48″. USNO computed this turn with the true speed of light, so τ<sub>ab</sub> should come back near the light time per U implied by the IAU unit, 0.0057755 days (above), and it does: (0.0057755 − 0.0057727) / 0.0000078 = 0.36, within 0.4σ of the IAU-implied value. That is not a measurement: USNO put the aberration in with an ephemeris velocity, and the fit found it again. It shows the reduction was undone consistently; the term is not used.

相比之下，光行差项 τ<sub>ab</sub>（第 4 节：单独的冗余参数，与 τ 一样以天/U 计，吸收 USNO 放进参考星的光行差）为 0.0057727 ± 0.0000078 天/U。以速度 v 横越视线运动的观测者，看到的光偏转 v/c 弧度（光行差，Z11）。v 以 U/天计时，1/c 就是每 U 的光行时间，所以偏转角为 v × τ<sub>ab</sub>；取地球的平均速度 2π/365.25 = 0.017202 U/天，得 0.017202 × 0.0057727 = 9.930 × 10⁻⁵ 弧度 = 20.48″。USNO 用真实的光速算这个偏转，所以 τ<sub>ab</sub> 应当回到 IAU 单位对应的每 U 光行时间 0.0057755 天（上文）附近，结果确实如此：(0.0057755 − 0.0057727) / 0.0000078 = 0.36，与 IAU 对应的值相差不到 0.4σ。这不是测量：USNO 用历表速度放进了光行差，拟合把它找了回来。它说明归算被一致地撤销了；这一项不使用。

<details><summary><b>Process note · 过程注</b></summary>

That τ<sub>ab</sub>, the aberration nuisance term, is fitted but never used was fixed in the pre-registration.

光行差冗余项 τ<sub>ab</sub> 只拟合、从不使用，这是在预注册时规定的。

</details>

<!-- data: light-time -->
**Data · 数据.** [`fit_parameters`](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/viewer/fit_parameters/train) (115 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/resolve/main/data/fit_parameters.csv)): `name`, `value`, `sigma`, `delta`, `delta_variant`; [`transit_circle_residuals`](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/viewer/transit_circle_residuals/train) (8251 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/resolve/main/data/transit_circle_residuals.csv)): `body`, `geocentric_distance_u`, `light_time_min`, `resid_ra_arcsec`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Take the row `name` = `tau`: 0.005528867 ± 0.000041574 days per U, `delta` 0.000168446 from V5. Its interval is 0.005152550–0.005905184.<br>取 `name` = `tau` 的行：每 U 0.005528867 ± 0.000041574 天，`delta` 为 0.000168446，来自 V5。区间 0.005152550–0.005905184。
2. Multiply by the Earth's semi-major axis (1.00001299–1.00001383 U, section 7) and 86 400 s: T = 445.186–510.215 s; times c = 299 792.458 km/s, AU = 133.46–152.96 million km.<br>乘以地球半长轴（1.00001299–1.00001383 U，第 7 节）与 86 400 秒：T = 445.186–510.215 秒；乘以 c = 299 792.458 km/s，天文单位 = 1.3346–1.5296 亿千米。
3. `light_time_min` is τ × `geocentric_distance_u` × 1440: from 2.1 min (Venus) to 4.0 h (Neptune), and 7.8–8.1 min for the Sun.<br>`light_time_min` 是 τ × `geocentric_distance_u` × 1440：从 2.1 分钟（金星）到 4.0 小时（海王星），太阳为 7.8–8.1 分钟。

*Explore · 探索*

- For Mars, plot `resid_ra_arcsec` against `geocentric_distance_u`. Is any trend left that a different τ would remove? How large is it compared with the 0.7″ that section 8's simplified model leaves after the orbits absorb what they can?<br>对火星，把 `resid_ra_arcsec` 对 `geocentric_distance_u` 作图。还剩下换一个 τ 就能去掉的趋势吗？它与第 8 节简化模型在轨道吸收之后剩下的 0.7″ 相比有多大？
- Drop the single-limb observations (variant V5) and see how τ moves; why does this one choice matter most?<br>去掉单边缘观测（变体 V5），看 τ 怎样移动；为什么偏偏这个选择影响最大？

</details>
<!-- /data -->

## 9. The Sun's GM, and why its mass stays a frontier · 太阳的 GM，以及它的质量为什么停在边界上

The Sun's constant μ☉ is its acceleration at a distance r times r^q (section 4). The fit fixes it in U³ d⁻²; section 8 has given the length of U in kilometres, so it can now be stated in km³ s⁻². By custom this number is written GM☉, for a reason the next paragraph examines; nothing in this paragraph uses G or a mass. In the fit the Sun's acceleration at r is μ☉ r^(−q), where μ☉ = (2π/365.25)² U³ d⁻² is the Sun's constant that defines U (section 2) and q = 1.99999896–2.00000104 is the measured power (section 6); times r² this is μ☉ r^(2−q). With q ≠ 2 that depends on r, so it is stated at r = a<sub>E</sub>, the Earth's semi-major axis, 1.00001299–1.00001383 U (section 7): GM = μ☉ a<sub>E</sub>^(2−q) in U³ d⁻². To turn U into km: one AU (section 8: 133 463 438–152 958 584 km) is a<sub>E</sub> U, so one U is AU / a<sub>E</sub> km, and U³ becomes (AU / a<sub>E</sub>)³ km³. To turn days into seconds: d⁻² = (86 400 s)⁻², so divide by 86 400². Together, GM = μ☉ a<sub>E</sub>^(2−q) × (AU / a<sub>E</sub>)³ / 86 400² km³ s⁻², each end of the AU taken with the end of a<sub>E</sub> that widens the result. GM scales as the cube of the length scale: **GM☉ = 9.423684 × 10¹⁰–1.418589 × 10¹¹ km³ s⁻²**. The arithmetic: μ☉ = (2π/365.25)² = 0.017202424² = 2.9592339 × 10⁻⁴ U³ d⁻². The factor a<sub>E</sub>^(2−q) is 1 to within 2 × 10⁻¹¹: its logarithm is (2 − q) × ln a<sub>E</sub>, with |2 − q| at most 1.04 × 10⁻⁶ and ln a<sub>E</sub> at most ln 1.00001383 = 1.383 × 10⁻⁵, so |a<sub>E</sub>^(2−q) − 1| ≤ 1.04 × 10⁻⁶ × 1.383 × 10⁻⁵ = 1.44 × 10⁻¹¹ < 2 × 10⁻¹¹, and it is left out below. Low end: 133 463 438 km / 1.00001383 = 133 461 592 km per U, and 2.9592339 × 10⁻⁴ × 133 461 592³ / 86 400² = 9.423684 × 10¹⁰ km³ s⁻². High end: 152 958 584 km / 1.00001299 = 152 956 597 km per U, and 2.9592339 × 10⁻⁴ × 152 956 597³ / 86 400² = 1.418589 × 10¹¹ km³ s⁻². The AU's ends differ by a factor 152 958 584 / 133 463 438 = 1.146, and 1.146³ = 1.505, the ratio of GM's ends.

**The mass in kilograms.** Turning GM☉ into a mass needs two steps the orbits do not give. First, a link between a body's pull and its mass. Newton's law of gravitation, F = G M m / r² (cited), with Newton's second law F = m a, gives a body of mass m at distance r from a mass M the acceleration a = F / m = G M / r², the same for every m; compared with the fit's μ r^(−q) at q = 2, μ = G M. Second, the value of G. It is measured in the laboratory, between masses of a few kilograms (section 2). Using it for the Sun carries it across some thirty powers of ten in mass, and nothing in these data tests that step: every orbit, a planet's about the Sun or a moon's about its planet, measures only the product G M, never G and M apart. That makes it an extrapolation (E), the same kind of step as K04 makes when it uses laboratory half-lives over billions of years. If it holds, dividing by G at its CODATA value ± 5σ gives M☉ = 1.41177 × 10³⁰–2.12569 × 10³⁰ kg: G is 6.67430 ± 5 × 0.00015 = 6.67355–6.67505 × 10⁻¹¹ m³ kg⁻¹ s⁻², and 1 km³ = 10⁹ m³, so 9.423684 × 10¹⁹ / 6.67505 × 10⁻¹¹ = 1.41177 × 10³⁰ kg and 1.418589 × 10²⁰ / 6.67355 × 10⁻¹¹ = 2.12569 × 10³⁰ kg. The ledger keeps this as `z12.sun_mass` on the inference frontier (amendment 2). Crossing it needs an observation that separates G from M for a body of astronomical mass.

太阳的常数 μ☉ 是它在距离 r 处的加速度乘以 r^q（第 4 节）。拟合把它定在 U³ d⁻² 中；第 8 节已经给出 U 以千米计的长度，所以现在可以用 km³ s⁻² 陈述它。按惯例这个数写作 GM☉，原因下一段讨论；这一段没有用到 G，也没有用到质量。拟合中太阳在 r 处的加速度为 μ☉ r^(−q)，μ☉ = (2π/365.25)² U³ d⁻² 是定义 U 的太阳常数（第 2 节），q = 1.99999896–2.00000104 是测得的幂次（第 6 节）；乘以 r² 得 μ☉ r^(2−q)。q ≠ 2 时这与 r 有关，所以在 r = a<sub>E</sub> 处陈述，a<sub>E</sub> 是地球半长轴，1.00001299–1.00001383 U（第 7 节）：GM = μ☉ a<sub>E</sub>^(2−q)，以 U³ d⁻² 计。把 U 换成千米：一个天文单位（第 8 节：133 463 438–152 958 584 km）等于 a<sub>E</sub> 个 U，所以一个 U 是 AU / a<sub>E</sub> 千米，U³ 变成 (AU / a<sub>E</sub>)³ km³。把天换成秒：d⁻² = (86 400 s)⁻²，所以除以 86 400²。合起来，GM = μ☉ a<sub>E</sub>^(2−q) × (AU / a<sub>E</sub>)³ / 86 400² km³ s⁻²，天文单位的每一端都配上使结果更宽的 a<sub>E</sub> 端。GM 随长度尺度的立方变化：**GM☉ = 9.423684 × 10¹⁰–1.418589 × 10¹¹ km³ s⁻²**。算式：μ☉ = (2π/365.25)² = 0.017202424² = 2.9592339 × 10⁻⁴ U³ d⁻²。因子 a<sub>E</sub>^(2−q) 与 1 相差不到 2 × 10⁻¹¹：它的对数是 (2 − q) × ln a<sub>E</sub>，|2 − q| 至多 1.04 × 10⁻⁶，ln a<sub>E</sub> 至多 ln 1.00001383 = 1.383 × 10⁻⁵，所以 |a<sub>E</sub>^(2−q) − 1| ≤ 1.04 × 10⁻⁶ × 1.383 × 10⁻⁵ = 1.44 × 10⁻¹¹ < 2 × 10⁻¹¹，下面略去。下端：133 463 438 km / 1.00001383 = 133 461 592 km/U，2.9592339 × 10⁻⁴ × 133 461 592³ / 86 400² = 9.423684 × 10¹⁰ km³ s⁻²。上端：152 958 584 km / 1.00001299 = 152 956 597 km/U，2.9592339 × 10⁻⁴ × 152 956 597³ / 86 400² = 1.418589 × 10¹¹ km³ s⁻²。天文单位两端之比 152 958 584 / 133 463 438 = 1.146，1.146³ = 1.505，正是 GM 两端之比。

**以千克计的质量。** 把 GM☉ 变成质量需要两步，轨道都给不了。第一，天体的拉力与它的质量之间的联系。牛顿万有引力定律 F = G M m / r²（引用）与牛顿第二定律 F = m a 合起来，给离质量 M 距离为 r、质量为 m 的物体加速度 a = F / m = G M / r²，对任何 m 都一样；与拟合中 q = 2 时的 μ r^(−q) 比较，μ = G M。第二，G 的值。它是在实验室里、几千克的质量之间测得的（第 2 节）。把它用于太阳，要跨过质量上大约三十个数量级，而这些数据里没有任何东西检验这一步：每一条轨道，无论行星绕太阳还是卫星绕行星，测到的都只是乘积 G M，从来不能把 G 和 M 分开。所以这是外推（E），与 K04 把实验室半衰期用到数十亿年上的那一步同类。若外推成立，除以取 CODATA 值 ± 5σ 的 G 得 M☉ = 1.41177 × 10³⁰–2.12569 × 10³⁰ kg：G 为 6.67430 ± 5 × 0.00015 = 6.67355–6.67505 × 10⁻¹¹ m³ kg⁻¹ s⁻²，1 km³ = 10⁹ m³，所以 9.423684 × 10¹⁹ / 6.67505 × 10⁻¹¹ = 1.41177 × 10³⁰ kg，1.418589 × 10²⁰ / 6.67355 × 10⁻¹¹ = 2.12569 × 10³⁰ kg。账本把它记作 `z12.sun_mass`，放在推理边界上（修订 2）。要越过它，需要一项能对天文质量的天体把 G 与 M 分开的观测。

## 10. The planets' masses, by two routes · 行星的质量，两条路线

**Route (a): the planets' pulls on one another.** The fit's μᵢ are the planets' constants as ratios to the Sun's; they are measured because each planet slightly bends the paths of the others. Jupiter and Saturn, which pull hardest, are best: 9.5103–9.5660 × 10⁻⁴ and 2.8538–2.8634 × 10⁻⁴. Mars and the Earth–Moon pair are measured from small effects and are sensitive to the minor planets (section 11). Mercury's interval contains zero and is not stated.

**路线 (a)：行星之间的拉力。** 拟合中的 μᵢ 是各行星的常数与太阳之比；它们能测出来，是因为每颗行星都会稍稍弯曲其他行星的路径。拉得最用力的木星与土星测得最好：9.5103–9.5660 × 10⁻⁴ 与 2.8538–2.8634 × 10⁻⁴。火星与地月由小效应测得，对小行星很敏感（第 11 节）。水星的区间包含零，不作陈述。

**Route (b): moons.** A moon circling its planet obeys the same law as a planet circling the Sun (section 6), with the planet's constant μ_planet in place of μ☉: n² a^(q+1) = μ_planet, where now n is the moon's mean motion about the planet (angle per day) and a the semi-major axis of the moon's orbit (in U). This is Kepler's third law with the semi-major axis of an ellipse in place of the radius of a circle: section 6 derived it for circles, and the form for ellipses is quoted. The moon's offset from its planet is measured as an angle; the planet's distance from the Earth in U is known from the fit of section 4, and an angle in radians times that distance gives the offset in U. (The fit does this in three dimensions: it adds the moon's ellipse, in U, to the planet's fitted position and compares the resulting direction with the observed one.) Near opposition Jupiter is about 4.2 U away, so Callisto's orbit, a = 0.012585 U, reaches 0.012585 / 4.2 = 0.0030 rad = 618″ = 10.3′ from Jupiter. The mean motion is n = 2π / period in radians per day, and q is the value fitted in section 6, 1.9999999992; a^(q+1) then differs from a³ by less than 10⁻⁸ of itself. For Callisto, with a period of 16.69051 d and a = 0.01258485 U, n = 2π / 16.69051 = 0.3764526 rad/d and μ_Jupiter = n² a^(q+1) = 0.3764526² × 0.01258485³ = 2.82465 × 10⁻⁷ U³ d⁻², and 2.82465 × 10⁻⁷ / 2.9592339 × 10⁻⁴ = 9.5452 × 10⁻⁴. A moon and its planet pull each other, so, like μ☉ + μᵢ in section 4, a moon's orbit strictly gives μ_planet + μ<sub>moon</sub>. Each moon's interval is therefore value ± (5σ + δ + 10⁻⁴ × value), the last term a floor for the moon's own mass and the planet's flattening; for Callisto, 9.5452 × 10⁻⁴ ± (4.794 + 0.854 + 0.955) × 10⁻⁷ = 9.53861–9.55182 × 10⁻⁴, which lies inside Ganymede's interval and is therefore also Jupiter's. Titan is 2.4 × 10⁻⁴ of Saturn (a cited value), more than the floor, but Saturn's route-(b) interval is 2.86052 / 2.85518 = 1.0019 wide, that is 1.9 × 10⁻³ of itself, eight times more. We fit each moon's apparent offset from its planet with a Kepler ellipse projected on the sky, in the same units of U and days, so μ_planet comes out in the same units as μ☉; since μ☉ = (2π/365.25)² U³ d⁻² is fixed by the definition of U (section 2), dividing by it gives the ratio μ_planet/μ☉ directly, with no kilometres involved. Each moon fits to 0.19–0.31″. Where a planet has two moons, the intervals are intersected: Jupiter **9.53861–9.55182 × 10⁻⁴** (Callisto and Ganymede), Saturn **2.85518–2.86052 × 10⁻⁴** (Titan and Iapetus), Uranus **4.19667–4.54028 × 10⁻⁵** (Oberon). The moons' σ is inflated for time-correlated errors in the same way as the planets': each moon's residuals are averaged in 10-day bins, χ²<sub>bin</sub> is the scatter of those bin averages divided by the scatter independent errors would give, and σ is multiplied by F = √χ²<sub>bin</sub> (or by 1 if χ²<sub>bin</sub> < 1); F comes out 1.11–1.35 per moon (README sections 4.5 and 5).

**路线 (b)：卫星。** 绕行星运动的卫星遵守与绕太阳的行星相同的定律（第 6 节），只是把 μ☉ 换成行星的常数 μ_行星：n² a^(q+1) = μ_行星，这里 n 是卫星绕行星的平均运动（每天转过的角度），a 是卫星轨道的半长轴（以 U 计）。这是开普勒第三定律，用椭圆的半长轴代替圆的半径：第 6 节对圆推出了它，椭圆的形式这里引用。卫星相对于行星的偏移是以角度测得的；行星离地球的距离（以 U 计）由第 4 节的拟合得知，以弧度计的角度乘以这个距离就是以 U 计的偏移。（拟合是在三维中做这件事的：把以 U 计的卫星椭圆加到拟合出的行星位置上，再把得到的方向与观测方向比较。）冲日附近木星离我们约 4.2 U，木卫四的轨道 a = 0.012585 U，离木星最远可达 0.012585 / 4.2 = 0.0030 弧度 = 618″ = 10.3′。平均运动 n = 2π / 周期，以弧度/天计；q 取第 6 节的拟合值 1.9999999992，此时 a^(q+1) 与 a³ 相差不到自身的 10⁻⁸。以木卫四为例，周期 16.69051 天，a = 0.01258485 U，n = 2π / 16.69051 = 0.3764526 弧度/天，μ_木星 = n² a^(q+1) = 0.3764526² × 0.01258485³ = 2.82465 × 10⁻⁷ U³ d⁻²，2.82465 × 10⁻⁷ / 2.9592339 × 10⁻⁴ = 9.5452 × 10⁻⁴。卫星与行星相互吸引，所以与第 4 节的 μ☉ + μᵢ 一样，严格说卫星的轨道给出的是 μ_行星 + μ_卫星。因此每颗卫星的区间为 值 ± (5σ + δ + 10⁻⁴ × 值)，最后一项是为卫星自身质量与行星扁率设的下限；木卫四为 9.5452 × 10⁻⁴ ± (4.794 + 0.854 + 0.955) × 10⁻⁷ = 9.53861–9.55182 × 10⁻⁴，它落在木卫三的区间之内，因此也就是木星的区间。土卫六是土星的 2.4 × 10⁻⁴（引用值），大于这个下限，但土星路线 (b) 的区间宽 2.86052 / 2.85518 = 1.0019，即自身的 1.9 × 10⁻³，是它的八倍。我们用投影到天空上的开普勒椭圆拟合每颗卫星相对于其行星的视偏移，单位同样是 U 与天，所以 μ_行星 与 μ☉ 单位相同；μ☉ = (2π/365.25)² U³ d⁻² 由 U 的定义确定（第 2 节），除以它就直接得到比值 μ_行星/μ☉，不涉及千米。每颗卫星的残差为 0.19–0.31″。一颗行星有两颗卫星时取区间的交集：木星 **9.53861–9.55182 × 10⁻⁴**（木卫四与木卫三），土星 **2.85518–2.86052 × 10⁻⁴**（土卫六与土卫八），天王星 **4.19667–4.54028 × 10⁻⁵**（天卫四）。卫星的 σ 与行星一样针对时间相关误差放大：每颗卫星的残差按 10 天分箱平均，χ²<sub>bin</sub> 是这些箱平均值的离散除以独立误差应有的离散，σ 乘以 F = √χ²<sub>bin</sub>（χ²<sub>bin</sub> < 1 时乘以 1）；每颗卫星的 F 为 1.11–1.35（README 第 4.5 节与第 5 节）。

The two routes are independent observations of the same constants, and they overlap for all three planets. (Strictly, route (b) measures the planet together with any moons inside the orbit, route (a) the planet with all its moons; at this width the difference does not show.) These ratios are certain. The masses in kilograms are not: they follow only if the Sun's mass in kilograms is granted, and section 9 left that on the inference frontier. Granting it, they follow: M_planet = (μ_planet/μ☉) × M☉ (since μ = G M for every body, μ_planet/μ☉ = G M_planet / (G M☉) = M_planet / M☉: G cancels), with M☉ = 1.41177–2.12569 × 10³⁰ kg (section 9) and the lower end of each factor taken together, then the upper ends (Jupiter 1.342–2.034 × 10²⁷ kg). Here the width of an interval is its upper end divided by its lower end, and the width of each mass is the product of the two factors' widths. The Sun's mass spans a factor 2.12569 ÷ 1.41177 = 1.506. For Jupiter and Saturn the ratio adds almost nothing (route (a): 9.5660 ÷ 9.5103 = 1.006 and 2.8634 ÷ 2.8538 = 1.003), so their width is nearly all the Sun's; for Venus and the Earth–Moon pair the ratio adds about 6% (2.5235 ÷ 2.3891 = 1.056 and 3.1797 ÷ 2.9968 = 1.061). For Uranus, Mars and Neptune the ratio's own width is comparable to the Sun's or larger (route (a): 5.6056 ÷ 3.8508 = 1.456, 3.7017 ÷ 1.2902 = 2.869 and 6.6687 ÷ 1.9294 = 3.456), so their masses in kilograms span factors of 1.506 × 1.456 = 2.19, 1.506 × 2.869 = 4.32 and 1.506 × 3.456 = 5.20. For Jupiter, from route (a): 9.5103 × 10⁻⁴ × 1.41177 × 10³⁰ kg = 1.342 × 10²⁷ kg and 9.5660 × 10⁻⁴ × 2.12569 × 10³⁰ kg = 2.034 × 10²⁷ kg.

两条路线是对同一组常数的独立观测，三颗行星的结果都相互重叠。（严格说，路线 (b) 测的是行星连同轨道以内的卫星，路线 (a) 测的是行星连同它所有的卫星；在现在的宽度下看不出差别。）这些比值是确定的。以千克计的质量则不是：只有承认以千克计的太阳质量，它们才成立，而第 9 节把太阳质量留在了推理边界上。承认它，乘以太阳质量就得到以千克计的质量：M_行星 = (μ_行星/μ☉) × M☉（每个天体都有 μ = G M，所以 μ_行星/μ☉ = G M_行星 / (G M☉) = M_行星 / M☉：G 约掉了），M☉ = 1.41177–2.12569 × 10³⁰ kg（第 9 节），两个因子的下端相乘、上端相乘（木星 1.342–2.034 × 10²⁷ kg）。这里区间的宽度指上端除以下端，每个质量的宽度是两个因子宽度的乘积。太阳质量两端相差 2.12569 ÷ 1.41177 = 1.506 倍。木星与土星的比值几乎不增加宽度（路线 (a)：9.5660 ÷ 9.5103 = 1.006，2.8634 ÷ 2.8538 = 1.003），所以它们的宽度几乎全部来自太阳质量；金星与地月的比值增加约 6%（2.5235 ÷ 2.3891 = 1.056，3.1797 ÷ 2.9968 = 1.061）。天王星、火星与海王星的比值自身的宽度与太阳质量相当或更大（路线 (a)：5.6056 ÷ 3.8508 = 1.456，3.7017 ÷ 1.2902 = 2.869，6.6687 ÷ 1.9294 = 3.456），所以它们以千克计的质量两端分别相差 1.506 × 1.456 = 2.19、1.506 × 2.869 = 4.32 与 1.506 × 3.456 = 5.20 倍。木星按路线 (a)：9.5103 × 10⁻⁴ × 1.41177 × 10³⁰ kg = 1.342 × 10²⁷ kg，9.5660 × 10⁻⁴ × 2.12569 × 10³⁰ kg = 2.034 × 10²⁷ kg。

All stated intervals: the ratio μ/μ☉ by route (a) and by route (b), and, if section 9's extrapolation holds, the mass in kilograms from route (a) (lower ends multiplied together, then upper ends, rounded outward). Mercury's interval contains zero and is not stated.

全部陈述的区间：路线 (a) 与路线 (b) 的比值 μ/μ☉，以及若第 9 节的外推成立、由路线 (a) 得到的以千克计的质量（下端相乘、上端相乘，向外取整）。水星的区间包含零，不陈述。

| Planet · 行星 | μ/μ☉, route (a) · 路线 (a) | μ/μ☉, route (b) · 路线 (b) | Mass (kg), if section 9's extrapolation holds · 质量（kg），若第 9 节的外推成立 |
|---|---|---|---|
| Venus · 金星 | 2.3891–2.5235 × 10⁻⁶ | – | 3.372–5.365 × 10²⁴ |
| Earth–Moon · 地月 | 2.9968–3.1797 × 10⁻⁶ | – | 4.230–6.759 × 10²⁴ |
| Mars · 火星 | 1.2902–3.7017 × 10⁻⁷ | – | 1.821–7.869 × 10²³ |
| Jupiter · 木星 | 9.5103–9.5660 × 10⁻⁴ | 9.53861–9.55182 × 10⁻⁴ | 1.342–2.034 × 10²⁷ |
| Saturn · 土星 | 2.8538–2.8634 × 10⁻⁴ | 2.85518–2.86052 × 10⁻⁴ | 4.028–6.087 × 10²⁶ |
| Uranus · 天王星 | 3.8508–5.6056 × 10⁻⁵ | 4.19667–4.54028 × 10⁻⁵ | 5.436–11.92 × 10²⁵ |
| Neptune · 海王星 | 1.9294–6.6687 × 10⁻⁵ | – | 2.723–14.18 × 10²⁵ |

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/5-planet-masses.svg" width="720" alt="Planet mass ratios by two routes relative to IAU 2009"></p>

**Figure 5.** Mass ratios to the Sun by route (a) and route (b), divided by the IAU 2009 values (comparison only), on a logarithmic axis.<br>
**图 5** 路线 (a) 与路线 (b) 得到的与太阳之比，除以 IAU 2009 的值（只作对照），对数坐标。

<!-- data: moons -->
**Data · 数据.** [`moon_fits`](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/viewer/moon_fits/train) (5 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/resolve/main/data/moon_fits.csv)): `moon`, `planet`, `period_d`, `a_u`, `mu_ratio`, `mu_ratio_sigma`, `delta_variants`, `floor`, `interval_lo`, `interval_hi`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Callisto: `period_d` = 16.69051, `a_u` = 0.01258485. n = 2π / 16.69051 = 0.3764526 rad/d, and n² a³ = 2.82465 × 10⁻⁷ U³ d⁻²; divide by μ☉ = (2π/365.25)² = 2.9592339 × 10⁻⁴ to get `mu_ratio` = 9.5452 × 10⁻⁴.<br>木卫四：`period_d` = 16.69051，`a_u` = 0.01258485。n = 2π ÷ 16.69051 = 0.3764526 弧度/天，n² a³ = 2.82465 × 10⁻⁷ U³ d⁻²；除以 μ☉ = (2π/365.25)² = 2.9592339 × 10⁻⁴ 得 `mu_ratio` = 9.5452 × 10⁻⁴。
2. The interval is `mu_ratio` ± (5 × `mu_ratio_sigma` + `delta_variants` + `floor`), with the floor 10⁻⁴ of the value: 9.53861–9.55182 × 10⁻⁴ for Callisto. Where a planet has two moons, the planet's interval is the overlap.<br>区间是 `mu_ratio` ± (5 × `mu_ratio_sigma` + `delta_variants` + `floor`)，floor 为值的 10⁻⁴：木卫四为 9.53861–9.55182 × 10⁻⁴。一颗行星有两颗卫星时，行星的区间取两者的重叠。

*Explore · 探索*

- Compare each moon's n² a³ with its planet's route-(a) ratio in `fit_parameters` (rows `mu.Jupiter`, `mu.Saturn`, `mu.Uranus`). Which route is narrower, and why?<br>把每颗卫星的 n² a³ 与 `fit_parameters` 中该行星的路线 (a) 比值（`mu.Jupiter`、`mu.Saturn`、`mu.Uranus` 各行）比较。哪条路线更窄，为什么？
- Kepler's third law with two moons of one planet: does (period ratio)² equal (a ratio)³ to within the errors?<br>用同一颗行星的两颗卫星检验开普勒第三定律：(周期之比)² 是否在误差内等于 (a 之比)³？

</details>
<!-- /data -->

## 11. Where the widths come from, and what stopped · 宽度从哪里来，以及什么停下了

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z12/6-variant-shifts.svg" width="720" alt="How far each pre-registered variant moves each result"></p>

**Figure 6.** Each variant's shift of each result, in units of the primary fit's σ.<br>
**图 6** 每个变体对每个结果的移动，以主拟合的 σ 为单位。

Two variants dominate (the labels V0–V7 are listed in section 5). V5, without single-limb observations, moves τ, the light-time constant, by 4.1σ (section 8). V6 adds Ceres, Pallas and Vesta as massive bodies and moves the mass ratio μ/μ☉ of Mars from 2.496 to 3.208 × 10⁻⁷ (a shift of 3.208 − 2.496 = 0.712 × 10⁻⁷; Mars's σ = 0.099 × 10⁻⁷, so 0.712 / 0.099 = 7.2σ) and that of the Earth–Moon pair from 3.0882 to 3.0399 × 10⁻⁶ (a shift of 3.0882 − 3.0399 = 0.0483 × 10⁻⁶; the Earth–Moon ratio's σ = 0.0086 × 10⁻⁶, so 0.0483 / 0.0086 = 5.6σ), onto the IAU values (3.227 × 10⁻⁷ and 3.0404 × 10⁻⁶), while the minor planets' own fitted masses are not physical (Ceres comes out negative). The minor planets pull on Mars and the Earth, and in the primary fit Mars's and the Earth's constants absorb that pull. V6 also moves Neptune's mass ratio by +4.1σ and the frame rotation about z by +5.6σ and about y by −5.2σ. The largest shift of all is V5's on Mercury's mass ratio, from 0.575 to 7.465 × 10⁻⁷ (a shift of 7.465 − 0.575 = 6.890 × 10⁻⁷; Mercury's σ = 0.595 × 10⁻⁷, so 6.890 / 0.595 = 11.6σ): Mercury's interval contains zero and is not stated (section 10).

两个变体起主要作用（V0–V7 的含义见第 5 节）。V5 去掉单边缘观测，使光行时间常数 τ 移动 4.1σ（第 8 节）。V6 把谷神星、智神星、灶神星作为有质量的天体，使火星的质量比 μ/μ☉ 从 2.496 移到 3.208 × 10⁻⁷（移动 3.208 − 2.496 = 0.712 × 10⁻⁷；火星的 σ = 0.099 × 10⁻⁷，0.712 / 0.099 = 7.2σ），地月的从 3.0882 移到 3.0399 × 10⁻⁶（移动 3.0882 − 3.0399 = 0.0483 × 10⁻⁶；地月质量比的 σ = 0.0086 × 10⁻⁶，0.0483 / 0.0086 = 5.6σ），落到 IAU 值上（3.227 × 10⁻⁷ 与 3.0404 × 10⁻⁶），而小行星自己拟合出的质量不是物理的（谷神星为负）。小行星拉动火星与地球，主拟合中火星与地球的常数吸收了这份拉力。V6 还使海王星质量比移动 +4.1σ，使绕 z 轴的参考架转动移动 +5.6σ、绕 y 轴移动 −5.2σ。所有移动中最大的是 V5 对水星质量比的移动：从 0.575 移到 7.465 × 10⁻⁷（移动 7.465 − 0.575 = 6.890 × 10⁻⁷；水星的 σ = 0.595 × 10⁻⁷，6.890 / 0.595 = 11.6σ）；水星的区间包含零，不陈述（第 10 节）。

<details><summary><b>Process note · 过程注</b></summary>

The rule of taking the largest variant is what keeps the stated intervals honest.

正是取最大变体这条规则让陈述的区间保持诚实。

</details>

What stopped: the pre-registered configuration (section 5), and with it nothing else. The epoch offset it lacked, the constant shift dt added to the times of each W2J00 group (section 5), is large: for the Black Birch seven-inch group dt(B7) = −0.0014039 d × 86 400 s/d = −121 s, and for the Washington six-inch group dt(W6) = +0.0004534 d × 86 400 s/d = +39 s, far larger than any clock error of the period. Whether this is a time-scale convention or a reduction effect in the catalogue we do not know.

停下的是预注册配置（第 5 节），别的都没有停。它缺的历元偏移，即加到 W2J00 每组时刻上的常数移动 dt（第 5 节），很大：黑桦七英寸组 dt(B7) = −0.0014039 天 × 86 400 秒/天 = −121 秒，华盛顿六英寸组 dt(W6) = +0.0004534 天 × 86 400 秒/天 = +39 秒，远大于那个年代任何时钟的误差。这是时间尺度的约定还是星表中的归算效应，我们不知道。

<!-- data: widths -->
**Data · 数据.** [`variant_shifts`](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/viewer/variant_shifts/train) (128 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity/resolve/main/data/variant_shifts.csv)): `variant`, `change`, `parameter`, `shift_sigma`, `variant_passes`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Sort the rows by |`shift_sigma`|. The largest are V5 on Mercury's mass ratio (11.6σ), V6 on Mars's (7.2σ) and the Earth–Moon pair's (5.6σ), and V5 on τ (4.1σ).<br>按 |`shift_sigma`| 排序。最大的是 V5 对水星质量比（11.6σ）、V6 对火星（7.2σ）与地月（5.6σ），以及 V5 对 τ（4.1σ）。
2. For each `parameter` the largest |shift| over the variants is the δ added to 5σ in every stated interval.<br>对每个 `parameter`，各变体中最大的 |shift| 就是每个陈述区间在 5σ 之外再加的 δ。

*Explore · 探索*

- Which parameters are limited by σ and which by a variant? Make the list, and say what new data would narrow each.<br>哪些参数受 σ 限制，哪些受某个变体限制？列出来，并说明什么新数据能使每一个变窄。
- V6 moves Mars and the Earth–Moon pair onto the IAU values while Ceres's own fitted mass is negative. What does that say about what the primary fit's μ for Mars contains?<br>V6 把火星与地月移到 IAU 值上，而谷神星自己的拟合质量是负的。这说明主拟合中火星的 μ 包含了什么？

</details>
<!-- /data -->

## 12. What we now know, and what we do not · 我们现在知道什么，还不知道什么

Certain, from the places of 1977–1995 and the speed of light:

由 1977–1995 年的位置与光速，确定的有：

- the pull between the Sun and planets falls off as the distance to a power between 1.99999896 and 2.00000104;
  太阳与行星之间的拉力随距离的幂次减小，幂次在 1.99999896 与 2.00000104 之间；
- the star frame of these catalogues turns by less than 0.527″ per year;
  这些星表的恒星参考架每年转动小于 0.527 角秒；
- the Earth's orbit is one ellipse to within 7820 km, with a constant areal rate to 2.52 × 10⁻⁵;
  地球轨道是一个椭圆，误差不超过 7820 km，面积速度恒定到 2.52 × 10⁻⁵；
- light crosses its semi-major axis in 445.186–510.215 s (7.42–8.50 minutes), which is 133.4–153.0 million km;
  光走过它的半长轴需要 445.186–510.215 秒（7.42–8.50 分钟），即 1.334–1.530 亿千米；
- the Sun's GM is 0.94–1.42 × 10¹¹ km³ s⁻²;
  太阳的 GM 为 0.94–1.42 × 10¹¹ km³ s⁻²；
- the planets' mass ratios to the Sun as stated in section 10, by two routes that agree.
  行星与太阳的质量比如第 10 节所述，两条路线相互一致。

Not known from this chapter: the masses in kilograms, which need the laboratory G applied to the Sun (inference frontier, `z12.sun_mass`; 1.41–2.13 × 10³⁰ kg for the Sun if it holds); whether the same law holds beyond Neptune or outside the Solar System (inference frontier, `z12.law_beyond`); q to better than 10⁻⁶ (measurement frontier, `z12.index_precision`: 5σ alone is 8.1 × 10⁻⁷, and the variants add 2.2 × 10⁻⁷. More angles of the same kind gain slowly: σ falls only as 1/√N, and only for independent errors, whereas these are partly correlated in time (σ already carries a factor F = 1.4756 for that, found from 10-day bins as for the moons in section 10); the variant part does not fall at all. Halving the half-width, from 1.04 to 0.52 × 10⁻⁶, would need 5σ = 0.52 − 0.22 = 0.30 × 10⁻⁶, a σ smaller by 8.14 / 2.96 = 2.75, and so 2.75² = 7.6 times as many independent places); the scale to better than 7%, which needs ranging rather than angles (the AU's interval, 133 463 438–152 958 584 km, has its middle at 143.21 million km and a half-width of (152.96 − 133.46) / 2 = 9.75 million km, and 9.75 / 143.21 = 6.8%, about ±7%).

本章不知道的：以千克计的质量，它需要把实验室的 G 用到太阳上（推理边界，`z12.sun_mass`；若成立，太阳为 1.41–2.13 × 10³⁰ kg）；同一定律在海王星以外或太阳系之外是否成立（推理边界，`z12.law_beyond`）；比 10⁻⁶ 更好的 q（测量边界，`z12.index_precision`：单是 5σ 就有 8.1 × 10⁻⁷，变体再加 2.2 × 10⁻⁷。同类角度测量增加得再多，收效也很慢：σ 只按 1/√N 减小，而且只对独立的误差如此，这里的误差部分地随时间相关（σ 已为此乘了因子 F = 1.4756，与第 10 节的卫星一样由 10 天分箱求得）；变体那部分则完全不会减小。要把半宽从 1.04 × 10⁻⁶ 减半到 0.52 × 10⁻⁶，需要 5σ = 0.52 − 0.22 = 0.30 × 10⁻⁶，即 σ 缩小 8.14 / 2.96 = 2.75 倍，独立位置的数目要增加到 2.75² = 7.6 倍）；比 7% 更好的尺度，那需要测距而不是角度（天文单位的区间 133 463 438–152 958 584 km 中点为 1.4321 亿千米，半宽为 (152.96 − 133.46) / 2 = 9.75 百万千米，9.75 / 143.21 = 6.8%，约 ±7%）。

## 13. Dialogue with research · 与研究的对话

**D1 · Modern ephemerides (Park et al. 2021, DE440; IAU 2012 B2; IAU 2009 mass ratios). Verdict: proved.** Modern ephemerides fit relativistic dynamics to radar and spacecraft ranging, VLBI and lunar laser ranging, and give the AU as 149 597 870.7 km (now a defined constant) and GM☉ = 1.32712440041 × 10¹¹ km³ s⁻² (DE442, the 2024 update described in [Z11 section 8.1](Study-014-z11-sky-geometry-and-time), gives the same digits). Every one of these values, and the IAU 2009 mass ratios of all eight planets by both routes, lies inside our intervals. Our intervals are wide; theirs rest on ranging and relativity, which this chapter does not use.

**D1 · 现代历表（Park 等 2021，DE440；IAU 2012 B2；IAU 2009 质量比）。结论：证明。** 现代历表把相对论动力学拟合到雷达与航天器测距、VLBI 与月球激光测距上，给出天文单位 149 597 870.7 km（现在是定义常数）与 GM☉ = 1.32712440041 × 10¹¹ km³ s⁻²（2024 年的更新版 DE442 给出相同的各位数字，见 [Z11 第 8.1 节](Study-014-z11-sky-geometry-and-time)）。这些值，以及两条路线下八颗行星的 IAU 2009 质量比，全部落在我们的区间内。我们的区间宽；它们的区间依靠测距与相对论，而本章两者都不用。

**D2 · The Hipparcos frame (Kovalevsky et al. 1997). Verdict: extended.** Hipparcos tied its star frame to quasars to 0.25 mas (0.000 25″) per year in rotation. W1J00 and W2J00 are referred to Hipparcos; our dynamical bound, 0.527″ per year (0.5262″ before rounding up), is 0.5262″ / 0.000 25″ = 2105 times looser but reaches the same property of the frame from the planets alone, with no quasars and no assumption that distant galaxies do not turn.

**D2 · 依巴谷参考架（Kovalevsky 等 1997）。结论：扩展。** 依巴谷把它的恒星参考架与类星体相连，转动精度为每年 0.25 毫角秒（0.000 25 角秒）。W1J00 与 W2J00 以依巴谷为参照；我们的动力学上限每年 0.527 角秒（向上取整前为 0.5262 角秒），0.5262 / 0.000 25 = 2105，宽 2105 倍，但只用行星就到达了参考架的同一个性质，不用类星体，也不需要假定遥远的星系不转。

**D3 · Mercury's perihelion. Verdict: beyond the frontier.** General relativity advances Mercury's perihelion by 43″ per century beyond Newton. Mimicked by a power law, that is a shift of q by about 1.6 × 10⁻⁷. Our interval is 2.00000104 − 1.99999896 = 2.08 × 10⁻⁶ wide, and 2.08 × 10⁻⁶ / 1.6 × 10⁻⁷ = 13 times larger: these data cannot see relativity. Where the 1.6 × 10⁻⁷ comes from: one radian is 360° / (2π) = 57.2958°, and 57.2958° × 3600″/° = 206 265″, so 43″ = 43 / 206 265 rad = 2.085 × 10⁻⁴ rad. Mercury goes round 36 525 d / 87.97 d = 415.2 times a century, so that is 2.085 × 10⁻⁴ / 415.2 = 5.02 × 10⁻⁷ rad per orbit. Under a pull ∝ distance^(−q) the perihelion advances by about π (q − 2) radians per orbit. The reason, worked out for a near-circular orbit. Describe the planet by its distance r from the Sun and its angle θ around it, with dots for rates of change in time. The pull points at the Sun, so r × v does not change: its rate of change is v × v + r × r̈ = 0, because v × v = 0 and r̈ is along r. Its size is h = r² θ̇, which therefore stays constant (this is the constant areal rate of section 7). Along the radius the acceleration in these coordinates is r̈ − r θ̇² (a standard result of plane kinematics, quoted), and it equals the pull, −μ r^(−q). With θ̇ = h / r², this gives r̈ = h²/r³ − μ r^(−q). On a circle of radius a, r̈ = 0, so h²/a³ = μ a^(−q), that is h² = μ a^(3−q); the angular rate there is n = h / a², so n² = h²/a⁴ = μ a^(−q−1), as in section 6. Now let the distance differ slightly from a: r = a + x = a (1 + ε), with ε = x / a small. For small ε, (1 + ε)^k ≈ 1 + k ε (the binomial approximation, keeping only the first-order term). Then h²/r³ = (h²/a³)(1 + ε)^(−3) ≈ (h²/a³)(1 − 3ε) and μ r^(−q) = μ a^(−q)(1 + ε)^(−q) ≈ μ a^(−q)(1 − q ε). Both h²/a³ and μ a^(−q) equal n² a, so r̈ = ẍ ≈ n² a [(1 − 3ε) − (1 − q ε)] = −(3 − q) n² a ε = −(3 − q) n² x. An equation ẍ = −ω² x describes an oscillation at angular frequency ω (x = A cos ωt satisfies it), so r swings about a at angular frequency n √(3 − q). From perihelion (smallest r) to aphelion (largest r) is half a swing, a time π / (n √(3 − q)), during which the planet turns at very nearly n: an angle π / √(3 − q). For q = 2 this is exactly π, and the orbit closes. From one perihelion to the next the planet turns 2π / √(3 − q), which exceeds a full turn by 2π (1/√(3 − q) − 1); with q = 2 + (q − 2), 1/√(3 − q) = 1/√(1 − (q − 2)) = (1 − (q − 2))^(−1/2) ≈ 1 + (q − 2)/2 when q − 2 is small (the same binomial approximation, with k = −½ and ε = −(q − 2)), so the excess is ≈ 2π × (q − 2)/2 = π (q − 2). Hence q − 2 = 5.02 × 10⁻⁷ / π = 1.6 × 10⁻⁷.

**D3 · 水星近日点。结论：在边界之外。** 广义相对论使水星近日点比牛顿理论多进动每世纪 43 角秒。若用幂律模仿，相当于 q 移动约 1.6 × 10⁻⁷。我们的区间宽 2.00000104 − 1.99999896 = 2.08 × 10⁻⁶，2.08 × 10⁻⁶ / 1.6 × 10⁻⁷ = 13，大十三倍：这些数据看不到相对论。1.6 × 10⁻⁷ 的来由：一弧度 = 360° / (2π) = 57.2958°，57.2958° × 3600″/° = 206 265″，所以 43″ = 43 / 206 265 弧度 = 2.085 × 10⁻⁴ 弧度。水星每世纪绕太阳 36 525 天 / 87.97 天 = 415.2 圈，所以每圈 2.085 × 10⁻⁴ / 415.2 = 5.02 × 10⁻⁷ 弧度。拉力 ∝ 距离^(−q) 时，近日点每圈约前进 π (q − 2) 弧度。理由，对近圆轨道推导如下。用行星到太阳的距离 r 与绕太阳的角度 θ 描述它，字母上的点表示对时间的变化率。拉力指向太阳，所以 r × v 不变：它的变化率是 v × v + r × r̈ = 0，因为 v × v = 0，而 r̈ 沿着 r。它的大小是 h = r² θ̇，因此保持不变（这就是第 7 节恒定的面积速率）。在这种坐标下，沿半径方向的加速度是 r̈ − r θ̇²（平面运动学的标准结果，这里引用），它等于拉力 −μ r^(−q)。代入 θ̇ = h / r²，得 r̈ = h²/r³ − μ r^(−q)。在半径为 a 的圆上 r̈ = 0，所以 h²/a³ = μ a^(−q)，即 h² = μ a^(3−q)；那里的角速率 n = h / a²，所以 n² = h²/a⁴ = μ a^(−q−1)，与第 6 节相同。现在让距离稍稍偏离 a：r = a + x = a (1 + ε)，ε = x / a 很小。ε 很小时 (1 + ε)^k ≈ 1 + k ε（二项式近似，只保留一阶项）。于是 h²/r³ = (h²/a³)(1 + ε)^(−3) ≈ (h²/a³)(1 − 3ε)，μ r^(−q) = μ a^(−q)(1 + ε)^(−q) ≈ μ a^(−q)(1 − q ε)。h²/a³ 与 μ a^(−q) 都等于 n² a，所以 r̈ = ẍ ≈ n² a [(1 − 3ε) − (1 − q ε)] = −(3 − q) n² a ε = −(3 − q) n² x。方程 ẍ = −ω² x 描述角频率为 ω 的振荡（x = A cos ωt 满足它），所以 r 以角频率 n √(3 − q) 围绕 a 摆动。从近日点（r 最小）到远日点（r 最大）是半次摆动，用时 π / (n √(3 − q))，这段时间里行星以非常接近 n 的速率转动，转过 π / √(3 − q)。q = 2 时恰为 π，轨道闭合。从一次近日点到下一次，行星转过 2π / √(3 − q)，比一整圈多 2π (1/√(3 − q) − 1)；写 q = 2 + (q − 2)，q − 2 很小时 1/√(3 − q) = 1/√(1 − (q − 2)) = (1 − (q − 2))^(−1/2) ≈ 1 + (q − 2)/2（同样的二项式近似，k = −½，ε = −(q − 2)），所以多出的角度 ≈ 2π × (q − 2)/2 = π (q − 2)。因此 q − 2 = 5.02 × 10⁻⁷ / π = 1.6 × 10⁻⁷。

## 14. Exploration · 探索

**X1 · Thirteen minor planets.** Holding the law and the planets fixed as fitted, we fit only the starting states of thirteen minor planets (Ceres, Pallas, Vesta, Juno, Hebe, Iris, Flora, Metis, Hygiea, Eunomia, Melpomene, Amphitrite, Nemausa) to their own W1J00 and W2J00 places. In W2J00 they fit to 0.28–0.48″ in declination and 0.34–0.91″ in right ascension, close to the planets' level: the law measured on eight large bodies also moves these small ones. In W1J00 the right ascensions reach 8.4″ (shorter arcs); this is exploration and changes no entry.

**X1 · 十三颗小行星。** 把定律与行星固定在拟合值上，只拟合十三颗小行星（谷神星、智神星、灶神星、婚神星、韶神星、虹神星、花神星、颖神星、健神星、司法星、司曲星、海女星、山林女神星）的初始状态，用它们自己在 W1J00 与 W2J00 中的位置。在 W2J00 中赤纬残差 0.28–0.48″、赤经 0.34–0.91″，接近行星的水平：在八个大天体上测得的定律也推动着这些小天体。在 W1J00 中赤经达 8.4″（弧段较短）；这是探索，不改变任何条目。

**X2 · Z11's gravity-free orbit shape.** Z11 measured, from the Sun's apparent size in 2020 and with no law of gravitation, that the Earth's largest distance from the Sun exceeds its smallest by a factor 1.031–1.0371. Our fitted orbit gives 1.0339910–1.0339940. For an ellipse of semi-major axis a and eccentricity e the largest distance is a(1 + e) and the smallest a(1 − e), so the ratio is (1 + e)/(1 − e); with e = 0.0167115–0.0167129 from section 7 (unrounded), (1 + 0.0167115)/(1 − 0.0167115) = 1.0339910 and (1 + 0.0167129)/(1 − 0.0167129) = 1.0339939, stated outward as 1.0339940. The two agree, and the second is about 2000 times narrower: the widths are 1.0371 − 1.031 = 0.0061 and 1.0339940 − 1.0339910 = 0.0000030, and 0.0061 / 0.0000030 = 2033.

**X2 · Z11 不用引力的轨道形状。** Z11 由 2020 年太阳的视大小、不用任何引力定律测得：地球离太阳的最大距离是最小距离的 1.031–1.0371 倍。我们拟合的轨道给出 1.0339910–1.0339940。半长轴为 a、偏心率为 e 的椭圆，最大距离为 a(1 + e)，最小距离为 a(1 − e)，所以比值为 (1 + e)/(1 − e)；取第 7 节未取整的 e = 0.0167115–0.0167129，(1 + 0.0167115)/(1 − 0.0167115) = 1.0339910，(1 + 0.0167129)/(1 − 0.0167129) = 1.0339939，向外写作 1.0339940。两者一致，后者窄约两千倍：两者的宽度分别为 1.0371 − 1.031 = 0.0061 与 1.0339940 − 1.0339910 = 0.0000030，0.0061 / 0.0000030 = 2033。

**X3 · One power inside and outside (amendment 2).** Section 6 fitted one power q for every pair of bodies. That is itself a choice, so we let the data choose between it and the alternative that the outer planets feel a different law: every pull on Jupiter, Saturn, Uranus and Neptune gets the power q + dq, with dq a new free parameter, and everything else is refitted from the amended primary fit. The fit passes every gate of section 5. It gives q = 1.99999999037 ± 1.77 × 10⁻⁷ for the inner bodies and dq = +1.51 × 10⁻⁷ ± 1.05 × 10⁻⁶, so q + dq = 2.00000014 for the outer ones. dq is 1.51 / 10.48 = 0.14σ from zero, and |dq| / 5σ = 1.51 × 10⁻⁷ / (5 × 1.048 × 10⁻⁶ = 5.24 × 10⁻⁶) = 0.029: one power serves both, and the outer planets alone pin their power six times less tightly than the whole fit pins q (1.05 × 10⁻⁶ / 1.77 × 10⁻⁷ = 5.9). This is reported only; q of section 6 is unchanged.

**X3 · 内外是同一个幂次吗（修订 2）。** 第 6 节对每一对天体拟合同一个幂次 q。这本身也是一种选择，所以让数据在它与另一种可能之间挑：外行星受的是另一条定律。木星、土星、天王星、海王星所受的每一个拉力都用幂次 q + dq，dq 是新的自由参数，其余一切从修订后的主拟合出发重新拟合。这个拟合通过第 5 节的全部检验。它给出内侧天体 q = 1.99999999037 ± 1.77 × 10⁻⁷，dq = +1.51 × 10⁻⁷ ± 1.05 × 10⁻⁶，所以外侧天体 q + dq = 2.00000014。dq 离零 1.51 / 10.48 = 0.14σ，|dq| / 5σ = 1.51 × 10⁻⁷ / (5 × 1.048 × 10⁻⁶ = 5.24 × 10⁻⁶) = 0.029：一个幂次对两者都成立；只靠外行星，幂次的限定比整个拟合对 q 的限定松六倍（1.05 × 10⁻⁶ / 1.77 × 10⁻⁷ = 5.9）。只报告；第 6 节的 q 不变。

## 15. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

Kinds of input: **M** mathematics, **O** observation, **L** a laboratory law (K02 the speed of light; K03 the constant of gravitation, cited, used only in the frontier entry `z12.sun_mass`), **DER** a certain entry of the ledger, **E** extrapolation, **H** hypothesis. Each certain entry has a Lean 4 module that checks its logical structure and that no E or H premise is needed, and `SunMass.lean` checks the opposite for the Sun's mass: without the E premise the conclusion does not follow; the arithmetic is checked by `test_conclusions.py`, and each Lean threshold is bound to the saved results by a `NUM[...]` tag.

输入的类别：**M** 数学，**O** 观测，**L** 实验室定律（K02 光速；K03 引力常数，引用，只用于边界条目 `z12.sun_mass`），**DER** 账本中的确定条目，**E** 外推，**H** 假设。每个确定条目都有一个 Lean 4 模块，检查它的逻辑结构以及不需要任何 E 或 H 前提；`SunMass.lean` 对太阳质量检查的是反面：没有那个 E 前提，结论推不出来；算术由 `test_conclusions.py` 核对，每个 Lean 阈值由 `NUM[...]` 标签绑定到保存的结果。

| Entry · 条目 | Kind · 种类 | Section · 章节 | Lean |
|---|---|---|---|
| `z12.gravity_index` | certain · 确定 (O, L, M) | 6 | [GravityIndex.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/GravityIndex.lean) |
| `z12.star_frame` | certain · 确定 (O, L, M) | 6 | [StarFrameSpin.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/StarFrameSpin.lean) |
| `z12.earth_orbit` | certain · 确定 (DER, M) | 7 | [EarthOrbit.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/EarthOrbit.lean) |
| `z12.light_time` | certain · 确定 (DER, L, M) | 8 | [LightTime.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/LightTime.lean) |
| `z12.au_km` | certain · 确定 (DER, L, M) | 8 | [AuKm.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/AuKm.lean) |
| `z12.sun_gm` | certain · 确定 (DER, M) | 9 | [SunGm.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/SunGm.lean) |
| `z12.sun_mass` | inference frontier · 推理边界 (DER, L, M; E) | 9 | [SunMass.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/SunMass.lean) |
| `z12.planet_masses` | certain · 确定 (DER, O, M) | 10 | [PlanetMasses.lean](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/ledger/PlanetMasses.lean) |
| `z12.law_beyond` | inference frontier · 推理边界 (DER; H) | 6, 12 | — |
| `z12.index_precision` | measurement frontier · 测量边界 | 12 | — |
| `z12.dlg_de440` | dialogue: proved · 对话：证明 | 13 | — |
| `z12.dlg_frame_spin` | dialogue: extended · 对话：扩展 | 13 | — |
| `z12.dlg_perihelion` | dialogue: beyond the frontier · 对话：在边界之外 | 13 | — |

### 15.1 The argument spine in Lean · Lean 中的论证主线

The ledger modules above check each entry's premises and their kinds. The steps from the fitted motion to the scale of the Solar System are also written out, in the chapter's order, in [`spine/Spine/Z12.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z12.lean), in Lean 4 with its mathematics library, Mathlib, as for Z11 (Z11 section 11.1). The fit itself (sections 4–7) is numerical and is not re-done in Lean: its results enter as hypotheses, named after the entries they come from, and the test (`tests/test_spine.py`) checks each assumed interval against `results/orbits.json`.

上面的账本模块检查每个条目的前提及其类别。从拟合出的运动到太阳系尺度的各步，还按本章的顺序写在 [`spine/Spine/Z12.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z12.lean) 中，用 Lean 4 及其数学库 Mathlib，与 Z11 一样（Z11 第 11.1 节）。拟合本身（第 4–7 节）是数值计算，不在 Lean 中重做：它的结果作为假设进入，按所来自的条目命名；测试（`tests/test_spine.py`）把每个假设的区间与 `results/orbits.json` 核对。

**Proved in Lean.** Section 6: equal pull and turning on a circle give n² = μ a^(−(q+1)) (`circular_rate`), so two such bodies satisfy (n₁/n₂)² = (a₂/a₁)^(q+1), and q enters only through the ratio of the radii (`rate_ratio`). Section 8: T = τ a<sub>E</sub> × 86 400 s lies in 445.186–510.216 s (`light_time`); AU = c T lies in 133.4–153.0 million km (`au_interval`); the semi-minor axis b = AU √(1 − e²) lies inside Z11's 107.4–185.1 million km (`inside_z11`). Section 9: GM = μ☉ (AU / a<sub>E</sub>)³ / 86 400² lies in 9.4 × 10¹⁰–1.42 × 10¹¹ km³ s⁻² (`sun_gm`; π is bounded by Mathlib's 3.141592 < π < 3.141593, and the factor a<sub>E</sub>^(2−q), within 2 × 10⁻¹¹ of 1, is left out as in section 9). The final theorem `scale` joins these.

**在 Lean 中证明了的。** 第 6 节：圆周上拉力与转动相等给出 n² = μ a^(−(q+1))（`circular_rate`），所以两个这样的天体满足 (n₁/n₂)² = (a₂/a₁)^(q+1)，q 只通过半径之比进入（`rate_ratio`）。第 8 节：T = τ a<sub>E</sub> × 86 400 秒落在 445.186–510.216 秒（`light_time`）；AU = c T 落在 1.334–1.530 亿千米（`au_interval`）；半短轴 b = AU √(1 − e²) 落在 Z11 的 107.4–185.1 百万千米之内（`inside_z11`）。第 9 节：GM = μ☉ (AU / a<sub>E</sub>)³ / 86 400² 落在 9.4 × 10¹⁰–1.42 × 10¹¹ km³ s⁻²（`sun_gm`；π 用 Mathlib 的 3.141592 < π < 3.141593 限定，与 1 相差不到 2 × 10⁻¹¹ 的因子 a<sub>E</sub>^(2−q) 与第 9 节一样略去）。最终定理 `scale` 把它们连起来。

**What the final theorem still needs.** `scale` has these hypotheses, and no others:
- `τ`, `aE`, `e`, `T`, `AU`, `b`, `GM`: the quantities themselves.
- `hτ`: τ = 0.005152550–0.005905184 days per U (DER `z12.light_time`, section 8).
- `haE`, `he`: a<sub>E</sub> = 1.00001299–1.00001383 U and e = 0.016711–0.016713 (DER `z12.earth_orbit`, section 7).
- `hT`, `hAU`, `hb`, `hGM`: the definitions of T, the AU, the semi-minor axis and GM, as written in sections 8 and 9.

No hypothesis is a laboratory G or a mass: the spine stops at GM, where the certain chain stops.

**最终定理还需要什么。** `scale` 有下面这些假设，没有别的：
- `τ`、`aE`、`e`、`T`、`AU`、`b`、`GM`：量本身。
- `hτ`：τ = 0.005152550–0.005905184 天/U（DER `z12.light_time`，第 8 节）。
- `haE`、`he`：a<sub>E</sub> = 1.00001299–1.00001383 U，e = 0.016711–0.016713（DER `z12.earth_orbit`，第 7 节）。
- `hT`、`hAU`、`hb`、`hGM`：T、天文单位、半短轴与 GM 的定义，如第 8、9 节所写。

没有哪个假设是实验室的 G 或质量：主线停在 GM，确定的推理链也停在那里。

## 16. The data of this chapter, open to explore · 本章的数据，公开供你探索

<!-- datasets:begin -->

The tables this chapter computed are published as an open dataset: **[oopus/astrolab-z12-solar-system-scale-and-gravity](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity)**. Each can be previewed and downloaded there (Parquet and CSV), with the same description as below. The raw upstream files are not redistributed; the dataset's `provenance.csv` lists every request with its sha256.

本章算出的表公开为一个数据集：**[oopus/astrolab-z12-solar-system-scale-and-gravity](https://huggingface.co/datasets/oopus/astrolab-z12-solar-system-scale-and-gravity)**。每张表都可以在那里预览和下载（Parquet 与 CSV），说明与下面相同。上游原始文件不再分发；数据集中的 `provenance.csv` 列出每个请求及其 sha256。

### `transit_circle_residuals` · Every observed place minus the fitted motion · 每个观测位置减去拟合的运动

One row per transit-circle observation of the Sun or a planet (8251 rows, 1977-09-30 to 1995-10-21): when it was taken, which body and which telescope, the residual in right ascension and declination after the final fit, whether each coordinate was used, clipped or not observed, and the body's distance from the geocentre in the fitted model. This is the table behind Figure 1 of the article. Used in sections 3, 5 and 6 (Figures 0 and 1); 8251 rows.

每次子午环对太阳或行星的观测一行（8251 行，1977-09-30 至 1995-10-21）：观测时刻、哪个天体、哪架望远镜、最终拟合后的赤经与赤纬残差、每个坐标是被使用、被剔除还是没有观测，以及拟合模型中该天体到地心的距离。文章图 1 就是由这张表画出的。用于第 3、5、6 节（图 0、图 1）；共 8251 行。

**Source · 来源.** [USNO transit-circle catalogues W1J00 and W2J00, solar-system places (Rafferty, Holdenried & Urban 2016; CDS I/334)](https://cdsarc.cds.unistra.fr/viz-bin/cat/I/334); [IERS Earth orientation parameters EOP 20 C04 (daily UT1−UTC)](https://hpiers.obspm.fr/iers/eop/eopc04/); [IERS leap-second table Leap_Second.dat (TAI−UTC)](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat) · 美国海军天文台子午环星表 W1J00 与 W2J00 的太阳系天体位置（Rafferty、Holdenried 与 Urban 2016；CDS I/334）；IERS 地球定向参数 EOP 20 C04（每日 UT1−UTC）；IERS 闰秒表 Leap_Second.dat（TAI−UTC）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Read the USNO files w1j00sol.dat and w2j00sol.dat (CDS I/334) by the byte columns of the catalogue's ReadMe: object name, right ascension (hours, minutes, seconds of time → degrees), declination (degrees, ′, ″), the epoch as a Julian date, and the limb codes of each coordinate. In W2J00 the telescope is read from bytes 62–63: a code starting with "6" is the Washington six-inch (group W6), any other is the Black Birch seven-inch (group B7); every W1J00 row is the Washington six-inch (group W1). A coordinate whose seconds field is blank was not observed and is kept as missing.
2. Keep every record of the Sun, Mercury, Venus, Mars, Jupiter, Saturn, Uranus and Neptune, with no sampling and no time cut: 8251 places (W1 3203, W6 3305, B7 1743), 15 804 observed coordinates. The minor planets in the same files are not in this fit (they enter only variant V6 and exploration X1).
3. Turn the catalogue epochs, which are Julian dates in UT1, into TT: TT − UT1 = (TAI − UTC) − (UT1 − UTC) + 32.184 s, with UT1 − UTC from the daily IERS EOP 20 C04 series and TAI − UTC from the IERS leap-second table; TAI − UT1 is interpolated linearly between the daily values (it is smooth across leap seconds, unlike UT1 − UTC). Then t = JD(TT) − 2 446 800.5, days from t₀ = 1987-01-23 00:00 TT. TDB is not used. Variant V2 skips this step and uses UT1 directly.
4. The fit (README 4.2–4.4, amended configuration of 4.9): the Sun at the origin and eight bodies (Mercury, Venus, the Earth–Moon barycentre EMB, Mars, Jupiter, Saturn, Uranus, Neptune) moving under pairwise attractions μ<sub>j</sub> d^−q with one free power q; the unit of length U is fixed by the convention μ☉ = (2π/365.25)² U³ d⁻²; integration by a fixed-step 8th-order Runge–Kutta (Dormand–Prince 8(5,3) coefficients), step 1 day, forward and backward from t₀, with quintic Hermite interpolation between steps. The observer is the geocentre = EMB + a monthly wobble whose periods are searched in the data (sidereal 27.3172 d and draconic 27.2116 d found; the anomalistic month was not unique and is held out). A place is the direction to the body at the retarded time t − τ|r − G| (three iterations, τ free, in days per U), plus a free aberration nuisance term τ<sub>ab</sub>, turned by a free star-frame rotation ω (t − t₀). Amendment 1: for the W6 and B7 groups the time used is the catalogue epoch plus one free offset per group, dt(W6) and dt(B7); W1 is the time reference. 102 free parameters, Levenberg–Marquardt with forward-difference Jacobian, converged when χ² changes by less than 10⁻⁴ of itself.
5. Residuals are formed in the frame of date, where the catalogue gives its places: the model direction is turned to the true equator and equinox of date by the IAU 1976/1980 precession-nutation matrix (ERFA pnm80 at the TT epoch), the same rotation USNO applied to its reference stars; this is the same as undoing that rotation on the places. resid_ra = (α<sub>obs</sub> − α<sub>model</sub>) × cos δ<sub>model</sub>, with the RA difference wrapped to ±180°, and resid_dec = δ<sub>obs</sub> − δ<sub>model</sub>, both in arcseconds; then the fitted constant offset of that body × group × coordinate is subtracted for the disk bodies (Sun, Mercury, Venus, Mars, Jupiter, Saturn; Uranus and Neptune have none and anchor the frame). Rounded to 0.001″.
6. Weights and clipping (README 4.4): the 36 sets are group × body × coordinate. Each set's scatter is σ<sub>g</sub> = 1.4826 × median |residual| over its coordinates still in use, and each coordinate is weighted by 1/σ_g. Residuals beyond 5σ_g are clipped; σ<sub>g</sub>, weights and clipping are re-estimated and the fit repeated until the clipped set no longer changes (at most five rounds; the amended fit needed two). 5 of the 15 804 coordinates were clipped (4 in right ascension, 1 in declination).
7. Columns added for convenience: datetime_tt is t converted to a calendar date-time in TT (rounded to the second; TT runs ahead of UTC by 48.184 s in 1977 to 61.184 s in 1995); epoch_offset_s is the amendment-1 offset of the row's group in seconds (dt × 86 400: W1 0, W6 +39.18 s, B7 −121.29 s), which the model added to t (t_tt_d itself does not include it); geocentric_distance_u is the model's distance from the geocentre to the body at the retarded time (for the Sun, the geocentre's distance from the Sun), rounded to 10⁻⁵ U; light_time_min = geocentric_distance_u × τ × 1440 min/d with the fitted τ = 0.0055289 d/U.
8. What is observation and what is ours: the places and epochs are USNO's observations, already processed by USNO (rotation to the equator and equinox of date with IAU 1976 precession and IAU 1980 nutation, annual aberration from an ephemeris Earth velocity, diurnal parallax and aberration, limb and phase reductions to the centre); the study undoes the rotation, fits the aberration freely as τ<sub>ab</sub>, and bounds the rest by variants V1, V3 and V5. Everything else in this table comes from our fit. The start values of the orbits (Standish's approximate J2000 elements, typed into s12_orbits.py) served only as a search start.

<!-- -->

1. 按星表 ReadMe 的字节位置读取 USNO 文件 w1j00sol.dat 与 w2j00sol.dat（CDS I/334）：天体名、赤经（时、分、秒 → 度）、赤纬（度、′、″）、以儒略日表示的历元，以及每个坐标的边缘代码。W2J00 中的望远镜从第 62–63 字节读出：以“6”开头的是华盛顿六英寸（组 W6），其他的是 Black Birch 七英寸（组 B7）；W1J00 的每一行都是华盛顿六英寸（组 W1）。秒字段为空的坐标没有观测，记为缺失。
2. 保留太阳、水星、金星、火星、木星、土星、天王星、海王星的每一条记录，不抽样、不截取时间：共 8251 个位置（W1 3203、W6 3305、B7 1743），15 804 个观测坐标。同一文件中的小行星不进入本拟合（只用于变体 V6 与探索 X1）。
3. 把以 UT1 儒略日给出的星表历元换成 TT：TT − UT1 = (TAI − UTC) − (UT1 − UTC) + 32.184 秒，UT1 − UTC 取自 IERS EOP 20 C04 每日序列，TAI − UTC 取自 IERS 闰秒表；TAI − UT1 在每日值之间线性插值（它在闰秒处是平滑的，UT1 − UTC 则不是）。然后 t = JD(TT) − 2 446 800.5，即从 t₀ = 1987-01-23 00:00 TT 起的天数。不使用 TDB。变体 V2 跳过这一步，直接用 UT1。
4. 拟合（README 4.2–4.4，4.9 的修订配置）：太阳在原点，八个天体（水星、金星、地月质心 EMB、火星、木星、土星、天王星、海王星）在成对吸引 μ<sub>j</sub> d^−q 下运动，所有成对作用共用一个自由的幂次 q；长度单位 U 由约定 μ☉ = (2π/365.25)² U³ d⁻² 定义；用定步长八阶龙格–库塔法（Dormand–Prince 8(5,3) 系数）积分，步长 1 天，从 t₀ 向前、向后，步间用五次埃尔米特插值。观测者在地心 = EMB + 一个逐月晃动，其周期从数据中搜索（找到恒星月 27.3172 天与交点月 27.2116 天；近点月不唯一，不放进模型）。一个位置是指向天体在推迟时刻 t − τ|r − G| 的方向（迭代三次，τ 自由，以天/U 计），加上自由的光行差冗余项 τ<sub>ab</sub>，再按自由的恒星参考架转动 ω (t − t₀) 旋转。修订 1：W6 与 B7 两组使用的时刻是星表历元加上每组一个自由偏移 dt(W6)、dt(B7)；W1 是时间参照。共 102 个自由参数，用列文伯格–马夸特法拟合，雅可比矩阵用前向差分，χ² 的相对变化小于 10⁻⁴ 即收敛。
5. 残差在当日坐标系中形成，星表的位置就给在那里：用 IAU 1976/1980 岁差章动矩阵（ERFA pnm80，取 TT 历元）把模型方向转到当日真赤道与春分点，这正是 USNO 施加在参考星上的旋转；这等同于在位置上撤销这个旋转。resid_ra = (α<sub>obs</sub> − α<sub>model</sub>) × cos δ<sub>model</sub>（赤经差折算到 ±180° 内），resid_dec = δ<sub>obs</sub> − δ<sub>model</sub>，都以角秒计；然后对有圆面的天体（太阳、水星、金星、火星、木星、土星）减去该“天体 × 组 × 坐标”拟合出的常数偏移（天王星与海王星没有偏移，作为参考架的锚）。取整到 0.001″。
6. 权重与剔除（README 4.4）：36 个集合 = 组 × 天体 × 坐标。每个集合的离散 σ<sub>g</sub> = 1.4826 × 仍在使用的坐标残差绝对值的中位数，每个坐标的权重为 1/σ_g。超过 5σ_g 的残差剔除；重新估计 σ<sub>g</sub>、权重与剔除并重新拟合，直到被剔除的集合不再变化（最多五轮；修订拟合用了两轮）。15 804 个坐标中剔除了 5 个（赤经 4 个、赤纬 1 个）。
7. 为方便加上的列：datetime_tt 是把 t 换成以 TT 计的日历日期时间（取整到秒；TT 比 UTC 快 48.184 秒（1977 年）到 61.184 秒（1995 年））；epoch_offset_s 是该行所属组在修订 1 中的偏移，以秒计（dt × 86 400：W1 为 0，W6 为 +39.18 秒，B7 为 −121.29 秒），模型把它加到 t 上（t_tt_d 本身不含它）；geocentric_distance_u 是模型中地心到天体在推迟时刻的距离（对太阳是地心到太阳的距离），取整到 10⁻⁵ U；light_time_min = geocentric_distance_u × τ × 1440 分钟/天，τ 为拟合值 0.0055289 天/U。
8. 哪些是观测、哪些是我们的：位置与历元是 USNO 的观测，已经过 USNO 的处理（用 IAU 1976 岁差与 IAU 1980 章动转到当日赤道与春分点、用历表地球速度加周年光行差、周日视差与周日光行差、把边缘与位相观测归算到中心）；本研究撤销那个旋转，把光行差作为 τ<sub>ab</sub> 自由拟合，其余由变体 V1、V3、V5 界定。本表其余内容都来自我们的拟合。轨道的初值（Standish 的 J2000 近似根数，写在 s12_orbits.py 中）只作搜索起点。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `obs_id` | — | Row number in the order of the fit (W1J00 file order, then W2J00 file order). | 拟合中的行号（先按 W1J00 文件顺序，再按 W2J00 文件顺序）。 | 0 … 4125 … 8250 |
| `t_tt_d` | d | Catalogue epoch converted to TT, in days from t₀ = JD 2 446 800.5 = 1987-01-23 00:00 TT (negative before t₀). Observation (converted). | 换成 TT 的星表历元，从 t₀ = JD 2 446 800.5 = 1987-01-23 00:00 TT 起的天数（t₀ 之前为负）。观测（经换算）。 | -3401.37 … 222.388 … 3193.32 |
| `datetime_tt` | TT | The same instant as a calendar date-time in TT (not UTC), rounded to the second. | 同一时刻的日历日期时间，以 TT 计（不是 UTC），取整到秒。 | 1977-09-30 15:04:45 … 1995-10-21 07:36:49 |
| `body` | — | Observed body: Sun, Mercury, Venus, Mars, Jupiter, Saturn, Uranus or Neptune. | 被观测天体：Sun（太阳）、Mercury（水星）、Venus（金星）、Mars（火星）、Jupiter（木星）、Saturn（土星）、Uranus（天王星）或 Neptune（海王星）。 | 8 distinct; most common: Uranus (1578), Neptune (1384), Jupiter (1279), Saturn (1202) |
| `group` | — | Instrument group: W1 = W1J00 Washington six-inch (1977–1982); W6 = W2J00 Washington six-inch; B7 = W2J00 Black Birch seven-inch, New Zealand (1985–1995 for the Sun and planets). | 仪器组：W1 = W1J00 华盛顿六英寸（1977–1982）；W6 = W2J00 华盛顿六英寸；B7 = W2J00 新西兰 Black Birch 七英寸（太阳与行星为 1985–1995）。 | 3 distinct; most common: W6 (3305), W1 (3203), B7 (1743) |
| `catalogue` | — | Source catalogue file: W1J00 or W2J00 (CDS I/334). | 来源星表：W1J00 或 W2J00（CDS I/334）。 | 2 distinct; most common: W2J00 (5048), W1J00 (3203) |
| `telescope` | — | The transit circle that took the observation. | 进行这次观测的子午环。 | 2 distinct; most common: Washington six-inch transit circle (6508), Black Birch seven-inch transit circle (New Zealand) (1743) |
| `resid_ra_arcsec` | ″ | Residual in right ascension, (α<sub>obs</sub> − α<sub>model</sub>) × cos δ, an angle on the sky, after subtracting the fitted offset; missing if RA was not observed. Our fit. | 赤经残差 (α<sub>obs</sub> − α<sub>model</sub>) × cos δ，是天空上的角度，已减去拟合的偏移；赤经没有观测时缺失。我们的拟合。 | -3.631 … 0.002 … 2.71 |
| `resid_dec_arcsec` | ″ | Residual in declination, δ<sub>obs</sub> − δ<sub>model</sub>, after subtracting the fitted offset; missing if Dec was not observed. Our fit. | 赤纬残差 δ<sub>obs</sub> − δ<sub>model</sub>，已减去拟合的偏移；赤纬没有观测时缺失。我们的拟合。 | -2.962 … 0.002 … 3.319 |
| `status_ra` | — | used = in the final weighted fit; clipped = beyond 5σ_g and given zero weight; not_observed = the catalogue has no RA. | used = 用于最终加权拟合；clipped = 超过 5σ_g，权重为零；not_observed = 星表没有赤经。 | 3 distinct; most common: used (7929), not_observed (318), clipped (4) |
| `status_dec` | — | Same as status_ra, for declination. | 同 status_ra，对赤纬。 | 3 distinct; most common: used (7870), not_observed (380), clipped (1) |
| `geocentric_distance_u` | U | Model distance from the geocentre to the body at the retarded time, in U (≈ astronomical units). Our fit. | 模型中地心到天体在推迟时刻的距离，以 U 计（约等于天文单位）。我们的拟合。 | 0.26919 … 8.45719 … 30.2527 |
| `light_time_min` | min | Light travel time over that distance, distance × τ × 1440, with the fitted τ. Our fit. | 光走过这段距离的时间，距离 × τ × 1440，τ 为拟合值。我们的拟合。 | 2.1432 … 67.3325 … 240.859 |
| `epoch_offset_s` | s | Amendment-1 time offset of the group added to t in the model: 0 for W1, +39.18 s for W6, −121.29 s for B7. Our fit. | 修订 1 中该组加到 t 上的时间偏移：W1 为 0，W6 为 +39.18 秒，B7 为 −121.29 秒。我们的拟合。 | -121.29 … 0 … 39.18 |

</details>

### `earth_path` · The fitted path of the Earth–Moon barycentre, 1977–1995 · 拟合出的地月质心路径，1977–1995

The heliocentric position of the Earth–Moon barycentre (EMB) from the fitted motion, every fifth day over the span of the observations (1319 rows), with its distance from the Sun and the specific angular momentum |r × v|. From these the study states that the path stays within 7820 km of one ellipse with the Sun at a focus and that the areal rate is constant to 2.5 × 10⁻⁵ (Kepler's first and second laws as measured facts). Figure 3 of the article. Used in section 7 (Figure 3); 1319 rows.

由拟合出的运动得到的地月质心（EMB）日心位置，在观测时间范围内每五天一点（1319 行），附到太阳的距离与比角动量 |r × v|。研究由此得出：路径与一个以太阳为焦点的椭圆相差不超过 7820 km，面积速率恒定到 2.5 × 10⁻⁵（开普勒第一、第二定律作为测得的事实）。文章图 3。用于第 7 节（图 3）；共 1319 行。

**Source · 来源.** [USNO transit-circle catalogues W1J00 and W2J00, solar-system places (Rafferty, Holdenried & Urban 2016; CDS I/334)](https://cdsarc.cds.unistra.fr/viz-bin/cat/I/334); [IERS Earth orientation parameters EOP 20 C04 (daily UT1−UTC)](https://hpiers.obspm.fr/iers/eop/eopc04/); [IERS leap-second table Leap_Second.dat (TAI−UTC)](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat) · 美国海军天文台子午环星表 W1J00 与 W2J00 的太阳系天体位置（Rafferty、Holdenried 与 Urban 2016；CDS I/334）；IERS 地球定向参数 EOP 20 C04（每日 UT1−UTC）；IERS 闰秒表 Leap_Second.dat（TAI−UTC）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Inputs are the same transit-circle places, time conversion and fit as the table transit_circle_residuals (USNO W1J00/W2J00 read by byte columns; UT1 → TT with IERS C04 and leap seconds; 8251 places of the Sun and seven planets; σ<sub>g</sub> weights and 5σ_g clipping).
2. The fit (README 4.2–4.4, amended configuration of 4.9): the Sun at the origin and eight bodies (Mercury, Venus, the Earth–Moon barycentre EMB, Mars, Jupiter, Saturn, Uranus, Neptune) moving under pairwise attractions μ<sub>j</sub> d^−q with one free power q; the unit of length U is fixed by the convention μ☉ = (2π/365.25)² U³ d⁻²; integration by a fixed-step 8th-order Runge–Kutta (Dormand–Prince 8(5,3) coefficients), step 1 day, forward and backward from t₀, with quintic Hermite interpolation between steps. The observer is the geocentre = EMB + a monthly wobble whose periods are searched in the data (sidereal 27.3172 d and draconic 27.2116 d found; the anomalistic month was not unique and is held out). A place is the direction to the body at the retarded time t − τ|r − G| (three iterations, τ free, in days per U), plus a free aberration nuisance term τ<sub>ab</sub>, turned by a free star-frame rotation ω (t − t₀). Amendment 1: for the W6 and B7 groups the time used is the catalogue epoch plus one free offset per group, dt(W6) and dt(B7); W1 is the time reference. 102 free parameters, Levenberg–Marquardt with forward-difference Jacobian, converged when χ² changes by less than 10⁻⁴ of itself.
3. With the fitted parameters, integrate once more and take the EMB's heliocentric position and velocity on a daily grid of TT from t = −3401 d (1977-10-01) to +3193 d (1995-10-21), the whole days inside the span of the observations, by the same quintic Hermite interpolation; keep every fifth day (1319 rows; the last kept sample is 1995-10-17). The full daily path is what the study fits its ellipse to.
4. Frame: heliocentric, with the axes of the catalogue star frame at t₀ (equatorial: x toward the equinox, z toward the celestial pole); the fitted frame rotation ω turns observed directions only, not the integration. Positions rounded to 10⁻⁷ U, r = |position| to 10⁻⁸ U, h = |r × v| to 10⁻¹⁰ U²/d (h/2 is the areal rate).
5. Everything in this table is a model output of our fit, not an observation. It is the barycentre of the Earth and Moon, not the Earth's centre (the geocentre adds the fitted monthly wobble). The best-fit ellipse itself (results/earth_path.json, key 'ellipse') is a single row of five numbers and is not tabulated here.

<!-- -->

1. 输入与 transit_circle_residuals 表相同的子午环位置、时间换算与拟合（按字节读取 USNO W1J00/W2J00；用 IERS C04 与闰秒表把 UT1 换成 TT；太阳与七颗行星的 8251 个位置；σ<sub>g</sub> 权重与 5σ_g 剔除）。
2. 拟合（README 4.2–4.4，4.9 的修订配置）：太阳在原点，八个天体（水星、金星、地月质心 EMB、火星、木星、土星、天王星、海王星）在成对吸引 μ<sub>j</sub> d^−q 下运动，所有成对作用共用一个自由的幂次 q；长度单位 U 由约定 μ☉ = (2π/365.25)² U³ d⁻² 定义；用定步长八阶龙格–库塔法（Dormand–Prince 8(5,3) 系数）积分，步长 1 天，从 t₀ 向前、向后，步间用五次埃尔米特插值。观测者在地心 = EMB + 一个逐月晃动，其周期从数据中搜索（找到恒星月 27.3172 天与交点月 27.2116 天；近点月不唯一，不放进模型）。一个位置是指向天体在推迟时刻 t − τ|r − G| 的方向（迭代三次，τ 自由，以天/U 计），加上自由的光行差冗余项 τ<sub>ab</sub>，再按自由的恒星参考架转动 ω (t − t₀) 旋转。修订 1：W6 与 B7 两组使用的时刻是星表历元加上每组一个自由偏移 dt(W6)、dt(B7)；W1 是时间参照。共 102 个自由参数，用列文伯格–马夸特法拟合，雅可比矩阵用前向差分，χ² 的相对变化小于 10⁻⁴ 即收敛。
3. 用拟合出的参数再积分一次，在 TT 的逐日网格（t = −3401 天（1977-10-01）到 +3193 天（1995-10-21），即观测时间范围内的整天）上，用同样的五次埃尔米特插值取 EMB 的日心位置与速度；每五天保留一点（1319 行；最后一点是 1995-10-17）。研究拟合椭圆用的是完整的逐日路径。
4. 坐标系：日心，轴为 t₀ 时星表的恒星参考架（赤道坐标：x 指向春分点，z 指向天极）；拟合出的参考架转动 ω 只作用于观测方向，不作用于积分。位置取整到 10⁻⁷ U，r = |位置| 取整到 10⁻⁸ U，h = |r × v| 取整到 10⁻¹⁰ U²/天（h/2 为面积速率）。
5. 本表全部是我们拟合的模型输出，不是观测。它是地月质心，不是地心（地心还要加上拟合出的逐月晃动）。最佳椭圆本身（results/earth_path.json 的 'ellipse'）只有一行五个数，这里不列表。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `t_tt_d` | d | Time in days of TT from t₀ = 1987-01-23 00:00 TT. | 从 t₀ = 1987-01-23 00:00 TT 起的 TT 天数。 | -3401 … -106 … 3189 |
| `datetime_tt` | TT | The same instant as a calendar date-time in TT. | 同一时刻的日历日期时间，以 TT 计。 | 1977-10-01 … 1995-10-17 |
| `x_u` | U | Heliocentric x of the EMB (toward the equinox), in U. | EMB 的日心 x 坐标（指向春分点），以 U 计。 | -0.996162 … 0.0126154 … 1.0036 |
| `y_u` | U | Heliocentric y of the EMB (in the equator, 90° east of x), in U. | EMB 的日心 y 坐标（在赤道面内，x 以东 90°），以 U 计。 | -0.932431 … -0.0313253 … 0.902522 |
| `z_u` | U | Heliocentric z of the EMB (toward the north celestial pole), in U. | EMB 的日心 z 坐标（指向北天极），以 U 计。 | -0.404278 … -0.0135815 … 0.39134 |
| `r_u` | U | Distance of the EMB from the Sun, \|r\|, in U. | EMB 到太阳的距离 \|r\|，以 U 计。 | 0.98326 … 1.00032 … 1.01675 |
| `h_u2_per_d` | U²/d | Specific angular momentum \|r × v\| (twice the areal rate), in U² per day. | 比角动量 \|r × v\|（面积速率的两倍），以 U²/天计。 | 0.0172 … 0.0172002 … 0.0172004 |

</details>

### `fit_parameters` · All 115 parameters of the fitted motion, with σ and intervals · 拟合运动的全部 115 个参数，附 σ 与区间

Every parameter of the amended primary fit: starting positions and velocities of the eight bodies at t₀, the power of the distance q, eight mass ratios μᵢ/μ☉, the light time τ, the aberration nuisance τ<sub>ab</sub>, the star-frame rotation ω, the Moon terms, the per-group offsets of the disk bodies and the two epoch offsets of amendment 1. For the 16 headline parameters the final interval value ± (5σ + δ) is given. Used in sections 4, 6, 8, 10 and 11; 115 rows.

修订后主拟合的每一个参数：八个天体在 t₀ 的初始位置与速度、距离的幂次 q、八个质量比 μᵢ/μ☉、光行时间 τ、光行差冗余项 τ<sub>ab</sub>、恒星参考架转动 ω、月球项、有圆面天体每组的偏移，以及修订 1 的两个历元偏移。对 16 个主要参数给出最终区间：值 ±（5σ + δ）。用于第 4、6、8、10、11 节；共 115 行。

**Source · 来源.** [USNO transit-circle catalogues W1J00 and W2J00, solar-system places (Rafferty, Holdenried & Urban 2016; CDS I/334)](https://cdsarc.cds.unistra.fr/viz-bin/cat/I/334); [IERS Earth orientation parameters EOP 20 C04 (daily UT1−UTC)](https://hpiers.obspm.fr/iers/eop/eopc04/); [IERS leap-second table Leap_Second.dat (TAI−UTC)](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat) · 美国海军天文台子午环星表 W1J00 与 W2J00 的太阳系天体位置（Rafferty、Holdenried 与 Urban 2016；CDS I/334）；IERS 地球定向参数 EOP 20 C04（每日 UT1−UTC）；IERS 闰秒表 Leap_Second.dat（TAI−UTC）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Inputs and data handling as in transit_circle_residuals: USNO W1J00/W2J00 places read by byte columns, UT1 → TT with IERS C04 and leap seconds, 8251 places of the Sun and seven planets, residuals in the frame of date (IAU 1976/1980 rotation undone).
2. The fit (README 4.2–4.4, amended configuration of 4.9): the Sun at the origin and eight bodies (Mercury, Venus, the Earth–Moon barycentre EMB, Mars, Jupiter, Saturn, Uranus, Neptune) moving under pairwise attractions μ<sub>j</sub> d^−q with one free power q; the unit of length U is fixed by the convention μ☉ = (2π/365.25)² U³ d⁻²; integration by a fixed-step 8th-order Runge–Kutta (Dormand–Prince 8(5,3) coefficients), step 1 day, forward and backward from t₀, with quintic Hermite interpolation between steps. The observer is the geocentre = EMB + a monthly wobble whose periods are searched in the data (sidereal 27.3172 d and draconic 27.2116 d found; the anomalistic month was not unique and is held out). A place is the direction to the body at the retarded time t − τ|r − G| (three iterations, τ free, in days per U), plus a free aberration nuisance term τ<sub>ab</sub>, turned by a free star-frame rotation ω (t − t₀). Amendment 1: for the W6 and B7 groups the time used is the catalogue epoch plus one free offset per group, dt(W6) and dt(B7); W1 is the time reference. 102 free parameters, Levenberg–Marquardt with forward-difference Jacobian, converged when χ² changes by less than 10⁻⁴ of itself.
3. Start (README 4.3): approximate J2000 elements (search start only), μᵢ = 0, τ = τ<sub>ab</sub> = 0, ω = 0, q = 2, offsets and Moon amplitudes 0. First an unweighted fit and two fits weighted by σ<sub>g</sub>, then a 5σ_g pre-clip, then the Moon search (periods 5–60 d on a frequency grid of step 0.1/span; a minimum is accepted if the next local minimum is higher by Δχ² ≥ 100), then the weighted, clipped fit.
4. Weights and clipping (README 4.4): the 36 sets are group × body × coordinate. Each set's scatter is σ<sub>g</sub> = 1.4826 × median |residual| over its coordinates still in use, and each coordinate is weighted by 1/σ_g. Residuals beyond 5σ_g are clipped; σ<sub>g</sub>, weights and clipping are re-estimated and the fit repeated until the clipped set no longer changes (at most five rounds; the amended fit needed two). 5 of the 15 804 coordinates were clipped (4 in right ascension, 1 in declination).
5. σ of every parameter is its standard error from the weighted fit's covariance multiplied by the inflation factor F = 1.4756 for errors correlated in time (README 4.5): in each set, residuals are averaged in 10-day bins, χ²<sub>bin</sub> = Σ n<sub>b</sub> m<sub>b</sub>² / (σ<sub>g</sub>² N<sub>bins</sub>), and F is the largest √max(1, χ²<sub>bin</sub>) over sets with at least 10 bins (here set by the W1 Sun declinations, χ²<sub>bin</sub> = 2.18). The σ in this dataset already includes F.
6. Held parameters: the anomalistic-month frequency moon.w_a and the 12 amplitudes of the terms at ω<sub>s</sub> ± ω<sub>a</sub> (moon.p.*, moon.m.*) were not fitted, because that frequency was not unique in the data; they are 0 with σ = 0 (held = true). 115 − 13 = 102 free parameters.
7. Intervals (README 4.5), for q, τ, τ<sub>ab</sub>, ω, dt and the eight μᵢ only: value ± (5σ + δ), where δ is the largest |x<sub>V</sub> − x| over the eight variants V0–V7 (each a complete refit from this solution; see variant_shifts) and delta_variant names the variant that sets it. Other rows leave these columns empty.
8. All values here are our fit, not observations. The kind, body, group, component and unit columns are decoded from the parameter names in results/orbits.json.

<!-- -->

1. 输入与数据处理同 transit_circle_residuals：按字节读取 USNO W1J00/W2J00 位置，用 IERS C04 与闰秒表把 UT1 换成 TT，太阳与七颗行星的 8251 个位置，在当日坐标系中形成残差（撤销 IAU 1976/1980 旋转）。
2. 拟合（README 4.2–4.4，4.9 的修订配置）：太阳在原点，八个天体（水星、金星、地月质心 EMB、火星、木星、土星、天王星、海王星）在成对吸引 μ<sub>j</sub> d^−q 下运动，所有成对作用共用一个自由的幂次 q；长度单位 U 由约定 μ☉ = (2π/365.25)² U³ d⁻² 定义；用定步长八阶龙格–库塔法（Dormand–Prince 8(5,3) 系数）积分，步长 1 天，从 t₀ 向前、向后，步间用五次埃尔米特插值。观测者在地心 = EMB + 一个逐月晃动，其周期从数据中搜索（找到恒星月 27.3172 天与交点月 27.2116 天；近点月不唯一，不放进模型）。一个位置是指向天体在推迟时刻 t − τ|r − G| 的方向（迭代三次，τ 自由，以天/U 计），加上自由的光行差冗余项 τ<sub>ab</sub>，再按自由的恒星参考架转动 ω (t − t₀) 旋转。修订 1：W6 与 B7 两组使用的时刻是星表历元加上每组一个自由偏移 dt(W6)、dt(B7)；W1 是时间参照。共 102 个自由参数，用列文伯格–马夸特法拟合，雅可比矩阵用前向差分，χ² 的相对变化小于 10⁻⁴ 即收敛。
3. 起点（README 4.3）：J2000 近似根数（只作搜索起点），μᵢ = 0，τ = τ<sub>ab</sub> = 0，ω = 0，q = 2，偏移与月球幅度为 0。先做一次不加权拟合与两次按 σ<sub>g</sub> 加权的拟合，再按 5σ_g 预剔除，然后搜索月球（周期 5–60 天，频率网格步长 0.1/时间跨度；次低局部极小比最小值高 Δχ² ≥ 100 才接受），最后做加权、剔除的拟合。
4. 权重与剔除（README 4.4）：36 个集合 = 组 × 天体 × 坐标。每个集合的离散 σ<sub>g</sub> = 1.4826 × 仍在使用的坐标残差绝对值的中位数，每个坐标的权重为 1/σ_g。超过 5σ_g 的残差剔除；重新估计 σ<sub>g</sub>、权重与剔除并重新拟合，直到被剔除的集合不再变化（最多五轮；修订拟合用了两轮）。15 804 个坐标中剔除了 5 个（赤经 4 个、赤纬 1 个）。
5. 每个参数的 σ 是加权拟合协方差给出的标准误差乘以针对时间相关误差的放大因子 F = 1.4756（README 4.5）：在每个集合中把残差按 10 天分箱平均，χ²<sub>bin</sub> = Σ n<sub>b</sub> m<sub>b</sub>² / (σ<sub>g</sub>² N<sub>bins</sub>)，F 取所有至少有 10 个箱的集合中 √max(1, χ²<sub>bin</sub>) 的最大值（这里由 W1 太阳赤纬决定，χ²<sub>bin</sub> = 2.18）。本数据集中的 σ 已经包含 F。
6. 固定的参数：近点月频率 moon.w_a 与 ω<sub>s</sub> ± ω<sub>a</sub> 处各项的 12 个幅度（moon.p.*、moon.m.*）没有拟合，因为该频率在数据中不唯一；它们为 0，σ = 0（held = true）。115 − 13 = 102 个自由参数。
7. 区间（README 4.5），只对 q、τ、τ<sub>ab</sub>、ω、dt 与八个 μᵢ：值 ±（5σ + δ），δ 是八个变体 V0–V7（每个都是从本解出发的完整重拟合；见 variant_shifts）中 |x<sub>V</sub> − x| 的最大值，delta_variant 是决定它的变体。其他行这几列为空。
8. 这里的值全部是我们的拟合，不是观测。kind、body、group、component 与 unit 列由 results/orbits.json 中的参数名解码。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `name` | — | Parameter name as in the code, e.g. Mars.vx, mu.Jupiter, off.Sun.W1.ra, dt.B7. | 代码中的参数名，如 Mars.vx、mu.Jupiter、off.Sun.W1.ra、dt.B7。 | 115 distinct; most common: Mercury.x (1), Mercury.y (1), Mercury.z (1), Mercury.vx (1) |
| `kind` | — | initial_position, initial_velocity (at t₀, heliocentric, star-frame axes), gravity_index (q), mass_ratio (μᵢ/μ☉), light_time (τ), aberration_nuisance (τ<sub>ab</sub>), frame_rotation (ω), moon_frequency, moon_amplitude, offset, epoch_offset. | initial_position、initial_velocity（t₀ 时刻，日心，恒星参考架的轴）、gravity_index（q）、mass_ratio（μᵢ/μ☉）、light_time（τ）、aberration_nuisance（τ<sub>ab</sub>）、frame_rotation（ω）、moon_frequency（月球频率）、moon_amplitude（月球幅度）、offset（偏移）、epoch_offset（历元偏移）。 | 11 distinct; most common: initial_position (24), initial_velocity (24), moon_amplitude (24), offset (24) |
| `body` | — | Body the parameter belongs to (EMB = Earth–Moon barycentre); empty if none. | 参数所属天体（EMB = 地月质心）；没有则为空。 | 9 distinct; most common: Mars (13), Jupiter (13), Saturn (13), Mercury (9) |
| `group` | — | Instrument group W1, W6 or B7 for offsets and epoch offsets; empty otherwise. | 偏移与历元偏移所属的仪器组 W1、W6 或 B7；其他为空。 | 3 distinct; most common: W1 (12), B7 (7), W6 (7) |
| `component` | — | x, y, z, vx, vy, vz; ra or dec for offsets; w<sub>s</sub> / w<sub>d</sub> / w<sub>a</sub> (sidereal, draconic, anomalistic) for Moon frequencies; term.cx … term.sz (cosine/sine amplitude vectors of terms s, d, p = ω<sub>s</sub> + ω<sub>a</sub>, m = ω<sub>s</sub> − ω<sub>a</sub>) for Moon amplitudes. | x、y、z、vx、vy、vz；偏移为 ra 或 dec；月球频率为 w<sub>s</sub> / w<sub>d</sub> / w<sub>a</sub>（恒星月、交点月、近点月）；月球幅度为 term.cx … term.sz（项 s、d、p = ω<sub>s</sub> + ω<sub>a</sub>、m = ω<sub>s</sub> − ω<sub>a</sub> 的余弦/正弦幅度向量）。 | 35 distinct; most common: ra (12), dec (12), x (9), y (9) |
| `unit` | — | Unit of value and sigma: U, U/d, d/U, rad/d, ″ (arcsec), d, or — for ratios. | value 与 sigma 的单位：U、U/d、d/U、rad/d、″（角秒）、d，比值为 —。 | 7 distinct; most common: U (48), U/d (24), ″ (24), — (9) |
| `value` | see unit | Fitted value. To convert: rot.* × 365.25 × 206 264.8 gives ″ per year; dt.* × 86 400 gives seconds; 2π / moon.w_* gives the period in days. | 拟合值。换算：rot.* × 365.25 × 206 264.8 得每年角秒；dt.* × 86 400 得秒；2π / moon.w_* 得以天计的周期。 | -27.8182 … 0 … 4.95979 |
| `sigma` | see unit | Standard error, already multiplied by F = 1.4756; 0 for held parameters. | 标准误差，已乘以 F = 1.4756；固定参数为 0。 | 0 … 1.61651e-07 … 0.496003 |
| `held` | — | True if the parameter was held at 0 (not fitted). | 参数固定为 0（未拟合）时为 True。 | 2 distinct; most common: False (102), True (13) |
| `interval_lo` | see unit | Lower end of value − (5σ + δ); headline parameters only. | 值 −（5σ + δ）的下端；只对主要参数。 | -0.00198319 … 9.84895e-06 … 2 |
| `interval_hi` | see unit | Upper end of value + (5σ + δ); headline parameters only. | 值 +（5σ + δ）的上端；只对主要参数。 | -0.000824528 … 2.96175e-05 … 2 |
| `delta` | see unit | δ, the largest shift of this parameter over the variants V0–V7. | δ，该参数在变体 V0–V7 上的最大移动。 | 1.19657e-10 … 4.55547e-07 … 0.000169116 |
| `delta_variant` | — | The variant that sets δ. | 决定 δ 的变体。 | 3 distinct; most common: V6 (10), V4 (4), V5 (2) |

</details>

### `variant_shifts` · How the eight analysis variants move each headline parameter · 八个分析变体对每个主要参数的移动

Each variant V0–V7 changes one analysis choice (step size, precession model, time scale, phase terms, offsets, single-limb data, minor-planet masses, clipping level) and refits everything from the primary solution. This table gives, per variant and headline parameter, the refitted value and its shift, also in units of the primary σ. The largest shift per parameter is δ, added to 5σ in every interval. Figure 6 of the article. Used in section 11 (Figure 6); 128 rows.

每个变体 V0–V7 改变一项分析选择（步长、岁差模型、时间尺度、位相项、偏移、单边缘数据、小行星质量、剔除水平），并从主解出发重拟合全部参数。本表按变体与主要参数给出重拟合的值及其移动，也以主拟合的 σ 为单位给出。每个参数的最大移动就是 δ，加在每个区间的 5σ 之外。文章图 6。用于第 11 节（图 6）；共 128 行。

**Source · 来源.** [USNO transit-circle catalogues W1J00 and W2J00, solar-system places (Rafferty, Holdenried & Urban 2016; CDS I/334)](https://cdsarc.cds.unistra.fr/viz-bin/cat/I/334); [IERS Earth orientation parameters EOP 20 C04 (daily UT1−UTC)](https://hpiers.obspm.fr/iers/eop/eopc04/); [IERS leap-second table Leap_Second.dat (TAI−UTC)](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat); [JPL Horizons: start states of Ceres, Pallas, Vesta and ten other minor planets at t₀ (search start only, never data)](https://ssd.jpl.nasa.gov/horizons/) · 美国海军天文台子午环星表 W1J00 与 W2J00 的太阳系天体位置（Rafferty、Holdenried 与 Urban 2016；CDS I/334）；IERS 地球定向参数 EOP 20 C04（每日 UT1−UTC）；IERS 闰秒表 Leap_Second.dat（TAI−UTC）；JPL Horizons：谷神星、智神星、灶神星及另外十颗小行星在 t₀ 的初始状态（只作搜索起点，从不作为数据）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. The primary solution is the amended fit described for transit_circle_residuals and fit_parameters (USNO W1J00/W2J00 places, UT1 → TT with IERS, power-law N-body model, σ<sub>g</sub> weights, 5σ_g clipping).
2. Each variant rebuilds the observations with one change (README 4.5): V0 step 0.5 d; V1 the IAU 2006/2000A precession-nutation (ERFA pnm06a) instead of IAU 1976/1980; V2 no UT1 → TT conversion; V3 a free phase term ∝ (1 − cos i)/Δ per disk planet toward the Sun's direction plus one common term ∝ cot(E/2); V4 offsets for the Sun only; V5 Venus single-limb (P, F, N, S) and Saturn-ring (R) coordinates dropped; V6 Ceres, Pallas and Vesta added as massive bodies, started from JPL Horizons states at t₀ (search start only) and first fitted alone to their own W1J00/W2J00 places; V7 clipping at 4σ_g.
3. Each variant is a complete weighted, clipped refit started from the primary solution, judged by the same gates; all eight converged and passed. shift = variant value − primary value; shift_sigma = shift / σ of the primary (σ includes F = 1.4756).
4. All numbers are our fits. Only the 16 headline parameters were stored per variant; the variants' other parameters (orbits, Moon, offsets, V3's phase terms, V6's minor-planet masses) are not tabulated.

<!-- -->

1. 主解是 transit_circle_residuals 与 fit_parameters 中描述的修订拟合（USNO W1J00/W2J00 位置，用 IERS 把 UT1 换成 TT，幂律 N 体模型，σ<sub>g</sub> 权重，5σ_g 剔除）。
2. 每个变体只改一处并重新构建观测（README 4.5）：V0 步长 0.5 天；V1 用 IAU 2006/2000A 岁差章动（ERFA pnm06a）而不是 IAU 1976/1980；V2 不做 UT1 → TT 换算；V3 每颗有圆面的行星加一个朝太阳方向、∝ (1 − cos i)/Δ 的自由位相项，再加一个 ∝ cot(E/2) 的共同项；V4 只保留太阳的偏移；V5 去掉金星单边缘（P、F、N、S）与土星光环（R）坐标；V6 把谷神星、智神星、灶神星作为有质量天体加入，初值取 JPL Horizons 在 t₀ 的状态（只作搜索起点），先单独用它们自己的 W1J00/W2J00 位置拟合；V7 按 4σ_g 剔除。
3. 每个变体都是从主解出发的完整加权、剔除重拟合，按同样的检验评判；八个全部收敛并通过。shift = 变体值 − 主值；shift_sigma = shift / 主拟合的 σ（σ 含 F = 1.4756）。
4. 所有数字都是我们的拟合。每个变体只保存了 16 个主要参数；变体的其他参数（轨道、月球、偏移、V3 的位相项、V6 的小行星质量）不列表。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `variant` | — | Variant label V0–V7. | 变体标签 V0–V7。 | 8 distinct; most common: V0 (16), V1 (16), V2 (16), V3 (16) |
| `change` | — | What the variant changes (English). | 该变体改动了什么（英文）。 | 8 distinct; most common: integration step 0.5 day instead of 1 day (16), undo IAU 2006/2000A precession-nutation instead of IAU 1976/1980 (16), UT1 used as the time argument (no UT1→TT conversion) (16), free phase term per disk planet and one common deflection term (16) |
| `change_zh` | — | What the variant changes (Chinese). | 该变体改动了什么（中文）。 | 8 distinct; most common: 积分步长 0.5 天而不是 1 天 (16), 撤销 IAU 2006/2000A 岁差章动而不是 IAU 1976/1980 (16), 以 UT1 作为时间（不做 UT1→TT 换算） (16), 每颗有圆面的行星一个自由位相项，加一个共同的偏折项 (16) |
| `parameter` | — | Headline parameter: q, tau, tau_ab, rot.x/y/z, dt.W6, dt.B7, mu.<body> (names as in fit_parameters). | 主要参数：q、tau、tau_ab、rot.x/y/z、dt.W6、dt.B7、mu.<天体>（名称同 fit_parameters）。 | 16 distinct; most common: q (8), tau (8), tau_ab (8), rot.x (8) |
| `unit` | — | Unit of primary_value, variant_value and shift (— for ratios). | primary_value、variant_value 与 shift 的单位（比值为 —）。 | 4 distinct; most common: — (72), rad/d (24), d/U (16), d (16) |
| `primary_value` | see unit | Value in the primary (amended) fit. | 主（修订）拟合中的值。 | -0.00140386 … 2.30393e-05 … 2 |
| `variant_value` | see unit | Value after the variant's refit. | 变体重拟合后的值。 | -0.00157297 … 2.24683e-05 … 2 |
| `shift` | see unit | variant_value − primary_value. | variant_value − primary_value。 | -0.000169116 … -4.66499e-11 … 7.45075e-05 |
| `shift_sigma` | σ | Shift in units of the primary fit's σ of that parameter. | 以主拟合中该参数的 σ 为单位的移动。 | -5.60999 … -0.00878858 … 11.5884 |
| `sets_delta` | — | True if this variant gives the largest \|shift\| for the parameter, i.e. sets δ. | 该变体对该参数的 \|shift\| 最大（即决定 δ）时为 True。 | 2 distinct; most common: False (112), True (16) |
| `variant_passes` | — | True if the variant's refit converged and passed all gates. | 变体重拟合收敛并通过全部检验时为 True。 | 1 distinct; most common: True (128) |

</details>

### `moon_fits` · Five moon orbits and the planet masses they give (route b) · 五颗卫星的轨道及其给出的行星质量（路线 b）

One row per moon (Callisto, Ganymede, Titan, Iapetus, Oberon) observed by the Carlsberg Meridian Circle: the fitted orbit about its planet, the scatter of the fit, and the planet's mass ratio μ<sub>p</sub>/μ☉ with its interval. A planet's route-(b) mass is the intersection of its moons' intervals; it is compared with route (a), the mass from the planets' mutual pulls in fit_parameters. Used in section 10 (Figure 5); 5 rows.

卡尔斯伯格子午环观测的每颗卫星（木卫四、木卫三、土卫六、土卫八、天卫四）一行：拟合出的绕行星轨道、拟合的离散，以及行星质量比 μ<sub>p</sub>/μ☉ 及其区间。一颗行星路线 (b) 的质量是其各卫星区间的交集；它与路线 (a)（fit_parameters 中由行星相互牵引得到的质量）比较。用于第 10 节（图 5）；共 5 行。

**Source · 来源.** [Carlsberg Meridian Catalogues 1–11, solar-system places (CDS I/256)](https://cdsarc.cds.unistra.fr/viz-bin/cat/I/256); [USNO transit-circle catalogues W1J00 and W2J00, solar-system places (Rafferty, Holdenried & Urban 2016; CDS I/334)](https://cdsarc.cds.unistra.fr/viz-bin/cat/I/334); [IERS Earth orientation parameters EOP 20 C04 (daily UT1−UTC)](https://hpiers.obspm.fr/iers/eop/eopc04/); [IERS leap-second table Leap_Second.dat (TAI−UTC)](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat); [JPL Horizons: start states of Ceres, Pallas, Vesta and ten other minor planets at t₀ (search start only, never data)](https://ssd.jpl.nasa.gov/horizons/) · 卡尔斯伯格子午环星表 1–11 的太阳系天体位置（CDS I/256）；美国海军天文台子午环星表 W1J00 与 W2J00 的太阳系天体位置（Rafferty、Holdenried 与 Urban 2016；CDS I/334）；IERS 地球定向参数 EOP 20 C04（每日 UT1−UTC）；IERS 闰秒表 Leap_Second.dat（TAI−UTC）；JPL Horizons：谷神星、智神星、灶神星及另外十颗小行星在 t₀ 的初始状态（只作搜索起点，从不作为数据）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Read CDS I/256 planet.dat (Carlsberg Meridian Catalogues 1–11) by byte columns: object name (bytes 19–30), epoch as a Julian date in TT (bytes 33–46), RA (51–62) and Dec (65–76). Keep the rows of Callisto, Ganymede, Titan, Iapetus and Oberon whose epoch lies within the span of the planet fit (t = −3401.37 to +3193.32 d from t₀). No time-scale conversion is needed (TT already); no epoch offset is applied.
2. The planet comes from our own S2 solution (fit_parameters), not an ephemeris: the planet's position at the retarded time (three light-time iterations with the fitted τ), the geocentre with the fitted Moon terms, and the fitted aberration term τ<sub>ab</sub> and frame rotation ω are all held. The moon's place = planet + the moon's planetocentric position, turned to the frame of date with IAU 1976/1980 (ERFA pnm80) like the planets; residuals (α<sub>obs</sub> − α) cos δ and δ<sub>obs</sub> − δ in arcsec.
3. Moon model (README 4.6 S6 b): a Kepler ellipse about the planet with 11 free parameters — mean motion n, semi-major axis a, eccentricity e, inclination, node, argument of pericentre, mean anomaly at t₀, linear drifts of node and pericentre, and a constant offset per coordinate — with the planet's constant μ<sub>p</sub> = n² a^(q+1) using the fitted q. Start from the data: a circular-orbit period scan over 2–120 d, then both reflections of the orbit plane tried, the one with the smaller scatter kept.
4. Fit by nonlinear least squares with σ = 1.4826 × median |residual| and 5σ clipping, repeated until the clipped set is stable (at most 6 rounds); no moon had any coordinate clipped. The σ of μ<sub>p</sub>/μ☉ from the covariance is multiplied by a per-moon inflation factor F for time-correlated errors (10-day bins, one set per coordinate, as in README 4.5).
5. Interval: μ<sub>p</sub>/μ☉ ± (5σ + δ + floor), where δ is the largest change of μ<sub>p</sub>/μ☉ when the planet comes from each S2 variant V0–V7 instead of the primary, and floor = 10⁻⁴ × μ<sub>p</sub>/μ☉ for the moon's own mass and the planet's flattening.
6. The CMC places and epochs are observations (Carlsberg's own reductions: apparent geocentric places in the IAU 1976 system); everything else in this table is our fit.

<!-- -->

1. 按字节位置读取 CDS I/256 planet.dat（卡尔斯伯格子午环星表 1–11）：天体名（第 19–30 字节）、以 TT 儒略日表示的历元（33–46）、赤经（51–62）与赤纬（65–76）。保留木卫四、木卫三、土卫六、土卫八与天卫四中历元落在行星拟合时间范围内（从 t₀ 起 t = −3401.37 到 +3193.32 天）的行。不需要时间尺度换算（已是 TT）；不加历元偏移。
2. 行星取自我们自己的 S2 解（fit_parameters），不是历表：行星在推迟时刻的位置（用拟合的 τ 迭代三次）、带拟合月球项的地心、拟合的光行差项 τ<sub>ab</sub> 与参考架转动 ω 都固定。卫星位置 = 行星 + 卫星的行星心位置，像行星一样用 IAU 1976/1980（ERFA pnm80）转到当日坐标系；残差为 (α<sub>obs</sub> − α) cos δ 与 δ<sub>obs</sub> − δ，以角秒计。
3. 卫星模型（README 4.6 S6 b）：绕行星的开普勒椭圆，11 个自由参数——平均运动 n、半长轴 a、偏心率 e、倾角、交点、近心点幅角、t₀ 的平近点角、交点与近心点的线性漂移，以及每个坐标一个常数偏移——行星常数 μ<sub>p</sub> = n² a^(q+1)，q 取拟合值。起点来自数据：在 2–120 天范围内按圆轨道扫描周期，再试轨道面的两种反射，保留离散较小的一个。
4. 用非线性最小二乘拟合，σ = 1.4826 × 残差绝对值的中位数，按 5σ 剔除，重复到被剔除的集合稳定（最多 6 轮）；没有卫星有坐标被剔除。由协方差得到的 μ<sub>p</sub>/μ☉ 的 σ 再乘以每颗卫星的放大因子 F（10 天分箱，每个坐标一个集合，同 README 4.5）。
5. 区间：μ<sub>p</sub>/μ☉ ±（5σ + δ + floor），δ 是行星改由 S2 各变体 V0–V7 给出时 μ<sub>p</sub>/μ☉ 的最大变化，floor = 10⁻⁴ × μ<sub>p</sub>/μ☉，代表卫星自身质量与行星扁率。
6. CMC 的位置与历元是观测（卡尔斯伯格自己的归算：IAU 1976 体系下的视地心位置）；本表其余内容都是我们的拟合。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `moon` | — | Moon: Callisto, Ganymede, Titan, Iapetus or Oberon. | 卫星：Callisto（木卫四）、Ganymede（木卫三）、Titan（土卫六）、Iapetus（土卫八）或 Oberon（天卫四）。 | 5 distinct; most common: Callisto (1), Ganymede (1), Titan (1), Iapetus (1) |
| `planet` | — | The planet it orbits. | 它绕转的行星。 | 3 distinct; most common: Jupiter (2), Saturn (2), Uranus (1) |
| `n_coords` | — | Number of observed coordinates in the fit (RA and Dec counted separately). | 拟合中的观测坐标数（赤经、赤纬分别计数）。 | 178 … 340 … 704 |
| `period_d` | d | Orbital period 2π/n. | 轨道周期 2π/n。 | 7.15674 … 15.9465 … 79.3462 |
| `a_u` | U | Semi-major axis about the planet, in U. | 绕行星的半长轴，以 U 计。 | 0.00389625 … 0.00816499 … 0.0238033 |
| `e` | — | Fitted eccentricity parameter (unconstrained in sign; a small negative value means a near-circular orbit). | 拟合出的偏心率参数（不限定正负；很小的负值表示近圆轨道）。 | -0.00105113 … 0.00740506 … 0.0286393 |
| `sigma_arcsec` | ″ | Scatter of the moon's residuals, 1.4826 × median \|residual\|. | 卫星残差的离散，1.4826 × 残差绝对值的中位数。 | 0.187857 … 0.200797 … 0.308108 |
| `clipped_fraction` | — | Fraction of coordinates clipped at 5σ. | 按 5σ 剔除的坐标比例。 | 0 … 0 … 0 |
| `inflation_f` | — | Per-moon inflation factor F for time-correlated errors. | 每颗卫星针对时间相关误差的放大因子 F。 | 1.1126 … 1.24375 … 1.34933 |
| `mu_ratio` | — | The planet's constant over the Sun's, μ<sub>p</sub>/μ☉ (the planet-to-Sun mass ratio). | 行星常数与太阳常数之比 μ<sub>p</sub>/μ☉（行星与太阳的质量比）。 | 4.36847e-05 … 0.000285785 … 0.000954522 |
| `mu_ratio_sigma` | — | σ of mu_ratio, including inflation_f. | mu_ratio 的 σ，含 inflation_f。 | 4.32427e-08 … 9.63945e-08 … 6.06624e-07 |
| `delta_variants` | — | δ: largest change of mu_ratio over the planet from S2 variants V0–V7. | δ：行星取自 S2 变体 V0–V7 时 mu_ratio 的最大变化。 | 1.63504e-08 … 8.54485e-08 … 7.05045e-07 |
| `floor` | — | 10⁻⁴ × mu_ratio, for the moon's own mass and the planet's flattening. | 10⁻⁴ × mu_ratio，代表卫星自身质量与行星扁率。 | 4.36847e-09 … 2.85785e-08 … 9.54522e-08 |
| `interval_lo` | — | mu_ratio − (5σ + δ + floor). | mu_ratio −（5σ + δ + floor）。 | 4.19667e-05 … 0.000285518 … 0.000953861 |
| `interval_hi` | — | mu_ratio + (5σ + δ + floor). | mu_ratio +（5σ + δ + floor）。 | 4.54027e-05 … 0.000286099 … 0.000958131 |
| `converged` | — | True if the least-squares fit converged. | 最小二乘拟合收敛时为 True。 | 1 distinct; most common: True (5) |
| `stopped` | — | True if a stop rule fired (clipped > 5%, σ > 1.5″ or not converged); such a moon gives no interval. | 触发停止规则（剔除 > 5%、σ > 1.5″ 或不收敛）时为 True；这样的卫星不给区间。 | 1 distinct; most common: False (5) |

</details>

### `gate_scatter` · Scatter and clipping of every instrument × body × coordinate set, before and after amendment 1 · 每个“仪器 × 天体 × 坐标”集合的离散与剔除，修订 1 前后

The fit judges itself set by set: each of the 36 instrument × body × coordinate sets gets its own scatter σ<sub>g</sub>, and a set fails if σ<sub>g</sub> > 1.5″ or more than 5% of it is clipped. This table lists every set for the pre-registered configuration (which stopped: Black Birch Mars right ascensions, σ<sub>g</sub> = 2.62″) and for the amended one with the two epoch offsets (which passed), plus the rms and the 10-day binned χ² behind the inflation factor F. Used in sections 5 and 11; 72 rows.

拟合逐个集合评判自己：36 个“仪器 × 天体 × 坐标”集合各有自己的离散 σ<sub>g</sub>，σ<sub>g</sub> > 1.5″ 或剔除超过 5% 的集合不通过。本表列出预注册配置（停止了：Black Birch 火星赤经 σ<sub>g</sub> = 2.62″）与加了两个历元偏移的修订配置（通过了）中的每个集合，并给出修订配置的均方根，以及放大因子 F 背后的 10 天分箱 χ²。用于第 5、11 节；共 72 行。

**Source · 来源.** [USNO transit-circle catalogues W1J00 and W2J00, solar-system places (Rafferty, Holdenried & Urban 2016; CDS I/334)](https://cdsarc.cds.unistra.fr/viz-bin/cat/I/334); [IERS Earth orientation parameters EOP 20 C04 (daily UT1−UTC)](https://hpiers.obspm.fr/iers/eop/eopc04/); [IERS leap-second table Leap_Second.dat (TAI−UTC)](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat) · 美国海军天文台子午环星表 W1J00 与 W2J00 的太阳系天体位置（Rafferty、Holdenried 与 Urban 2016；CDS I/334）；IERS 地球定向参数 EOP 20 C04（每日 UT1−UTC）；IERS 闰秒表 Leap_Second.dat（TAI−UTC）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Both configurations use the same inputs as transit_circle_residuals (USNO W1J00/W2J00 places read by byte columns, UT1 → TT with IERS C04 and leap seconds, 8251 places) and the same model and fitting, fitted in the same run from the same start; prereg has no epoch offsets, amend1 adds dt(W6) and dt(B7) (README 4.9).
2. Weights and clipping (README 4.4): the 36 sets are group × body × coordinate. Each set's scatter is σ<sub>g</sub> = 1.4826 × median |residual| over its coordinates still in use, and each coordinate is weighted by 1/σ_g. Residuals beyond 5σ_g are clipped; σ<sub>g</sub>, weights and clipping are re-estimated and the fit repeated until the clipped set no longer changes (at most five rounds; the amended fit needed two). 5 of the 15 804 coordinates were clipped (4 in right ascension, 1 in declination).
3. Per set, from the final fit: n_coords = observed coordinates (clipped included); clipped_fraction = share beyond 5σ_g; sigma_g_arcsec = 1.4826 × median |residual| of the coordinates in use. Gate per set (README 4.4 a–b): a set with at least 20 coordinates fails if clipped_fraction > 0.05 or σ<sub>g</sub> > 1.5″. passes_set_gate is recomputed here from these numbers and the thresholds in results/orbits.json; it agrees with the run's own list of failing sets (only prereg B7.Mars.ra).
4. For amend1 only: rms_arcsec = root mean square of the used residuals; binned_chi2_10d = Σ n<sub>b</sub> m<sub>b</sub>² / (σ<sub>g</sub>² N<sub>bins</sub>) with residuals averaged in 10-day bins (sets with at least 10 bins); F = max over sets of √max(1, binned_chi2_10d) = 1.4756. These were not stored for prereg and are left empty there.
5. All numbers are our fit's diagnostics, computed from the USNO observations.

<!-- -->

1. 两种配置使用与 transit_circle_residuals 相同的输入（按字节读取 USNO W1J00/W2J00 位置，用 IERS C04 与闰秒表把 UT1 换成 TT，8251 个位置）以及相同的模型与拟合方法，在同一次运行中从同一个起点拟合；prereg 没有历元偏移，amend1 加上 dt(W6) 与 dt(B7)（README 4.9）。
2. 权重与剔除（README 4.4）：36 个集合 = 组 × 天体 × 坐标。每个集合的离散 σ<sub>g</sub> = 1.4826 × 仍在使用的坐标残差绝对值的中位数，每个坐标的权重为 1/σ_g。超过 5σ_g 的残差剔除；重新估计 σ<sub>g</sub>、权重与剔除并重新拟合，直到被剔除的集合不再变化（最多五轮；修订拟合用了两轮）。15 804 个坐标中剔除了 5 个（赤经 4 个、赤纬 1 个）。
3. 每个集合取自最终拟合：n_coords = 观测坐标数（含被剔除的）；clipped_fraction = 超过 5σ_g 的比例；sigma_g_arcsec = 仍在使用坐标的 1.4826 × 残差绝对值中位数。每个集合的检验（README 4.4 a–b）：至少有 20 个坐标的集合若 clipped_fraction > 0.05 或 σ<sub>g</sub> > 1.5″ 则不通过。passes_set_gate 由这里的数字与 results/orbits.json 中的阈值重新算出，与运行自己记录的不通过集合一致（只有 prereg 的 B7.Mars.ra）。
4. 只对 amend1：rms_arcsec = 被使用残差的均方根；binned_chi2_10d = Σ n<sub>b</sub> m<sub>b</sub>² / (σ<sub>g</sub>² N<sub>bins</sub>)，残差按 10 天分箱平均（至少有 10 个箱的集合）；F = 各集合 √max(1, binned_chi2_10d) 的最大值 = 1.4756。prereg 没有保存这些量，留空。
5. 所有数字都是我们拟合的诊断量，由 USNO 的观测算出。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `configuration` | — | prereg = the pre-registered configuration (no epoch offsets; stopped at gate b); amend1 = amendment 1 with dt(W6), dt(B7) (used for all results). | prereg = 预注册配置（没有历元偏移；停在检验 b）；amend1 = 带 dt(W6)、dt(B7) 的修订 1（所有结果都用它）。 | 2 distinct; most common: prereg (36), amend1 (36) |
| `set_name` | — | Set key as in results/orbits.json: group.body.coordinate (de = declination). | results/orbits.json 中的集合键：组.天体.坐标（de = 赤纬）。 | 36 distinct; most common: B7.Jupiter.ra (2), B7.Jupiter.de (2), B7.Mars.ra (2), B7.Mars.de (2) |
| `group` | — | W1, W6 or B7 (see transit_circle_residuals). | W1、W6 或 B7（见 transit_circle_residuals）。 | 3 distinct; most common: W1 (32), B7 (20), W6 (20) |
| `body` | — | Observed body. | 被观测天体。 | 8 distinct; most common: Jupiter (12), Mars (12), Neptune (12), Saturn (12) |
| `coordinate` | — | ra (right ascension, as (α<sub>obs</sub> − α) cos δ) or dec (declination). | ra（赤经，按 (α<sub>obs</sub> − α) cos δ）或 dec（赤纬）。 | 2 distinct; most common: ra (36), dec (36) |
| `n_coords` | — | Observed coordinates in the set. | 集合中的观测坐标数。 | 148 … 421.5 … 832 |
| `clipped_fraction` | — | Fraction clipped beyond 5σ_g. | 超过 5σ_g 被剔除的比例。 | 0 … 0 … 0.00625 |
| `sigma_g_arcsec` | ″ | σ<sub>g</sub> = 1.4826 × median \|residual\| of the used coordinates. | σ<sub>g</sub> = 1.4826 × 被使用坐标残差绝对值的中位数。 | 0.195912 … 0.349413 … 2.62391 |
| `rms_arcsec` | ″ | Root mean square of the used residuals (amend1 only). | 被使用残差的均方根（只对 amend1）。 | 0.207343 … 0.377258 … 0.91345 |
| `binned_chi2_10d` | — | χ² per bin of the 10-day mean residuals in units of σ<sub>g</sub> (amend1 only); above 1 means errors correlated in time. | 以 σ<sub>g</sub> 为单位、10 天平均残差的每箱 χ²（只对 amend1）；大于 1 表示误差在时间上相关。 | 0.483825 … 1.46722 … 2.17754 |
| `passes_set_gate` | — | True if the set passes gates (a) per set and (b): fewer than 20 coordinates, or clipped ≤ 5% and σ<sub>g</sub> ≤ 1.5″. | 集合通过逐集合检验 (a) 与 (b) 时为 True：少于 20 个坐标，或剔除 ≤ 5% 且 σ<sub>g</sub> ≤ 1.5″。 | 2 distinct; most common: True (71), False (1) |

</details>

<!-- datasets:end -->

## Progress · 研究进展

Changes of result only; how each came about is in the [log](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/log.md).

只记结果的变化；每项变化的来由见[日志](https://github.com/sudoghut/astrolab/blob/main/studies/015-z12-solar-system-scale-and-gravity/log.md)。

- 2026-12-25: first results. From the USNO transit-circle places of 1977–1995 and the CMC places of five moons, with amendment 1: q = 1.99999896–2.00000104; the AU 133.4–153.0 million km; the Sun's mass 1.41–2.13 × 10³⁰ kg; planet masses by two routes that agree. The pre-registered configuration stopped at gate (b), the 1.5″ limit on a group's scatter (section 5), and is reported. Knowledge block K03 verified as a measurement.
  2026-12-25：首批结果。由 USNO 1977–1995 年的子午环位置与 CMC 中五颗卫星的位置，含修订 1：q = 1.99999896–2.00000104；天文单位 1.334–1.530 亿千米；太阳质量 1.41–2.13 × 10³⁰ kg；两条路线相互一致的行星质量。预注册配置停在检验 (b)，即每组离散不超过 1.5 角秒的上限（第 5 节），如实报告。知识块 K03 作为测量得到核实。
- 2026-12-26: amendment 2. The orbits measure only G M, so the laboratory G applied to the Sun is an extrapolation: the Sun's mass in kilograms (1.41–2.13 × 10³⁰ kg if it holds) and the planets' masses in kilograms move to the inference frontier; the Sun's GM and the planets' mass ratios stay certain. Exploration X3 (one power inside and outside) added.
  2026-12-26：修订 2。轨道只测得 G M，所以把实验室的 G 用到太阳上是外推：以千克计的太阳质量（若成立，为 1.41–2.13 × 10³⁰ kg）与行星质量移到推理边界；太阳的 GM 与行星质量比仍为确定。新增探索 X3（内外是同一个幂次吗）。
