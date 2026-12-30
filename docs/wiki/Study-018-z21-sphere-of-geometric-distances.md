# Z21 · The sphere of geometric distances · 零预设 Z21 · 几何距离球

> Bilingual in one page: each English paragraph is followed by its Chinese counterpart; English is authoritative. Part of the [Zero-Assumption Astronomy](Zero-Assumption-Astronomy) handbook, part 2, chapter 1.
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准。属于[零预设天文学](Zero-Assumption-Astronomy)手册第 2 部第 1 章。

Study files: [README](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/README.md), [run.py](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/run.py), [interactive page](https://sudoghut.github.io/astrolab/studies/018-z21-sphere-of-geometric-distances/web/), [log](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/log.md). How the series works: [the handbook's front page](Zero-Assumption-Astronomy).

研究文件：[README](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/README.md)、[run.py](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/run.py)、[交互网页](https://sudoghut.github.io/astrolab/studies/018-z21-sphere-of-geometric-distances/web/)、[日志](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/log.md)。本系列的做法见[手册首页](Zero-Assumption-Astronomy)。

**Contents · 目录**

1. The question · 问题
2. What we start from · 我们从什么出发
3. The data · 数据
4. How the analyses are judged · 怎样评判分析
5. The zero point of the parallaxes · 视差的零点
6. Which stars are at a finite distance · 哪些星在有限距离上
7. How far geometry reaches · 几何能到多远
8. The nearest star · 最近的恒星
9. What we now know, and what we do not · 我们现在知道什么，还不知道什么
10. Dialogue with research · 与研究的对话
11. Exploration · 探索
12. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式
13. The data of this chapter, open to explore · 本章的数据，公开供你探索

---

## 1. The question · 问题

Part 1 of this handbook stayed inside the Solar System. Z11 found that the Earth moves around the Sun, Z12 measured the size of its path in kilometres, Z14 measured the Sun. This chapter, the first of part 2, looks outward. A moving observer sees near things shift against far ones. If the stars are at finite distances, each should trace a small loop over the year, in step with where the Earth is, and the size of the loop says how far away the star is. The Gaia spacecraft measured that loop, the *parallax*, for well over a billion sources. With the Earth's motion earned in Z11–Z12 and nothing but geometry: which stars have a distance that is certain, and out to what distance, for how bright a star and in which direction, does such certainty reach? We assume nothing about what the stars are, how bright they are, or how they are spread through space.

本手册第 1 部没有走出太阳系。Z11 发现地球绕太阳运行，Z12 以千米量出它的轨道有多大，Z14 测量了太阳。本章是第 2 部的第一章，向外看。一个移动的观察者看到近处的东西相对远处的东西移动。如果恒星在有限的距离上，每颗星一年中都应该画出一个小圈，与地球所在的位置同步，圈的大小说明它有多远。Gaia 航天器为十亿以上的源测量了这个圈，即*视差*。用 Z11–Z12 挣得的地球运动，只靠几何：哪些恒星的距离是确定的？对多亮的星、在什么方向上，这种确定性能达到多远？我们不假定恒星是什么、有多亮、在空间中怎样分布。

The answers, stated with the series' rule (every input at value ± (5σ + a systematic floor), interval arithmetic at the least favourable ends). Gaia's parallaxes carry a small zero-point offset c that its own correction does not fully remove. A true parallax can never be negative, so the mean measured parallax of *any* population bounds c from above (µas is a microarcsecond, a thousandth of a mas); from 2.6 million quasars and 230 000 stars of the [Large Magellanic Cloud](https://sudoghut.github.io/astrolab/atlas/web/?view=sky&focus=Large%20Magellanic%20Cloud&study=018-z21-sphere-of-geometric-distances), **c ≤ +30.4 µas**, certain. A lower bound needs the quasars to be very far, which this chapter has not earned: **c ≥ −97.9 µas, unless the quasars are on average nearer than 100 kpc**. In a random sample of 260 141 Gaia sources, **at least 19 861 are at finite distances**: their certain parallax intervals lie wholly above zero. Seventeen lie wholly below zero, which geometry forbids; they show where the intervals fail, and every count is reduced by them. At least 5262 of the sample have a distance certain within a factor 2, and at least 172 within 10 %. The nearest star, [Proxima Centauri](https://sudoghut.github.io/astrolab/atlas/web/?view=sky&focus=Proxima%20Centauri&study=018-z21-sphere-of-geometric-distances), is **1.3015–1.3022 pc** away (the near end unless the quasars are nearer than 100 kpc), and its light takes 3.787–4.343 years to reach us (wide because Z12's astronomical unit is). The counts and Proxima carry one more condition, added after an independent review: the offset was measured only on stars and quasars fainter than G = 15.5 (G is Gaia's magnitude; larger is fainter), so for brighter stars they hold unless Gaia's own bias correction is wrong there by more than 0.020 mas. Each statement is certain in the ledger's sense: true as written, as a disjunction where it has escape clauses.

按本系列的规则陈述答案（每个输入取 值 ± (5σ + 系统误差下限)，在最不利的两端做区间算术）。Gaia 的视差带有一个小的零点偏移 c，它自己的改正没有完全去掉。真视差永远不会是负的，所以*任何*族群的平均测得视差都从上面界定 c（µas 即微角秒，千分之一 mas）；由 260 万个类星体和[大麦哲伦云](https://sudoghut.github.io/astrolab/atlas/web/?view=sky&focus=Large%20Magellanic%20Cloud&study=018-z21-sphere-of-geometric-distances)的 23 万颗恒星，**c ≤ +30.4 µas**，确定。下界需要类星体非常远，而本章没有挣得这一点：**c ≥ −97.9 µas，除非类星体平均比 100 kpc 更近**。在 260 141 个 Gaia 源的随机样本中，**至少 19 861 个在有限距离上**：它们真视差的确定区间整个在零之上。有 17 个整个在零之下，这是几何所不允许的；它们表明区间在哪里失败，每个计数都减去它们。样本中至少 5262 个的距离在 2 倍以内确定，至少 172 个在 10 % 以内确定。最近的恒星[比邻星](https://sudoghut.github.io/astrolab/atlas/web/?view=sky&focus=Proxima%20Centauri&study=018-z21-sphere-of-geometric-distances)离我们 **1.3015–1.3022 pc**（近端除非类星体比 100 kpc 更近），它的光要走 3.787–4.343 年才到我们这里（宽，是因为 Z12 的天文单位宽）。各个计数与比邻星还带一个条件，是独立审稿之后加上的：偏移只在比 G = 15.5 更暗的恒星与类星体上测过（G 是 Gaia 的星等，越大越暗），所以对更亮的星，它们成立，除非 Gaia 自己的偏差改正在那里错了 0.020 mas 以上。每一条在账本的意义上都是确定的：照写的那样成立，有出口的作为析取式成立。

The sphere of certainty itself is a measurement frontier: it moves as instruments improve. Brightness is given as Gaia's magnitude G, where a larger G means a fainter star. For a star with the typical uncertainty of its brightness, the distance is certain within 10 % out to about **300 pc** for stars brighter than G = 14 (at most 316 pc at G = 12–13), **156 pc** at G = 15–16 and **39 pc** at G = 18–19; it is at least certainly finite out to 5.6–6.6 kpc for the bright stars. At G = 15–16 the 10 % radius varies over the sky from 122 to 206 pc, following how often Gaia looked in each direction. The offset's interval and the floors put 0.168 mas into every star's interval, more than half of it for the best-measured stars, so no star can be certain within 10 % beyond about 570 pc however precise its measurement; the very brightest stars fall back because their own errors grow again. The [Pleiades](https://sudoghut.github.io/astrolab/atlas/web/?view=sky&focus=Pleiades&study=018-z21-sphere-of-geometric-distances), whose distance was disputed for twenty years, are at 133.22–136.48 pc on average (the near end unless the quasars are nearer than 100 kpc), which refutes the 120 pc of the Hipparcos reduction under the same condition and the bright-star one.

确定性球本身是一条测量边界：仪器改进了，它就移动。亮度用 Gaia 的星等 G 表示，G 越大星越暗。对于不确定度在其亮度下属于典型的星，比 G = 14 亮的星距离在 10 % 以内确定可达约 **300 pc**（G = 12–13 最远，316 pc），G = 15–16 为 **156 pc**，G = 18–19 为 **39 pc**；亮星至少在 5.6–6.6 kpc 以内确定是有限距离。在 G = 15–16，10 % 半径在天空上从 122 到 206 pc 不等，随 Gaia 在各个方向上看了多少次而变。偏移的区间与两个下限给每颗星的区间都加上 0.168 mas，对测得最好的星是一半以上，所以不管测量多精确，没有哪颗星的距离能在约 570 pc 之外仍在 10 % 以内确定；最亮的星又往回退，是因为它们自己的误差重新变大。距离争议了二十年的[昴星团](https://sudoghut.github.io/astrolab/atlas/web/?view=sky&focus=Pleiades&study=018-z21-sphere-of-geometric-distances)平均在 133.22–136.48 pc（近端除非类星体比 100 kpc 更近），在同一条件与亮星的条件下证伪了依巴谷归算得到的 120 pc。

## 2. What we start from · 我们从什么出发

From Z11 we take the geometry of the sky and clocks (K01), the speed of light (K02), and the fact that the Earth moves around the Sun once a year. From Z12 we take the shape of the Earth's orbit (`z12.earth_orbit`) and its size, a = 133 463 438 – 152 958 584 km (`z12.au_km`, from radar and light-travel times of 1977–1995). This chapter needs no new knowledge block. Its whole argument is geometry (`M`) applied to one instrument, Gaia, whose measurements we take as observations (`O`). Z00 says that trusting an instrument must be written out, not assumed silently; section 3 does that.

我们从 Z11 拿天空的几何与时钟（K01）、光速（K02），以及地球一年绕太阳一周这个事实。从 Z12 拿地球轨道的形状（`z12.earth_orbit`）与大小 a = 133 463 438 – 152 958 584 km（`z12.au_km`，来自 1977–1995 年的雷达与光行时间）。本章不需要新的知识块。它的全部论证是把几何（`M`）用到一台仪器 Gaia 上，Gaia 的测量当作观测（`O`）。Z00 说，信任一台仪器必须写明，不能默默假定；第 3 节就是写明这一点的。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z21/1-geometry.svg" width="720" alt="Two diagrams: a nearer point shifts more over the year than a farther one, and no point shifts backwards; a population's mean measured parallax equals the offset plus a non-negative mean true parallax, so it bounds the offset from above"></p>

**Figure 1** Left: an observer moving on a circle of radius A sees a point at distance d swing by an angle p = A/d to each side of its mean direction. The swing is never backwards: p is positive for every point at a finite distance. Right: the mean measured parallax Z of a population is the instrument's offset c, plus the population's mean true parallax P ≥ 0, plus noise. So Z + 5s bounds c from above for any population at all; a bound from below needs an upper bound on P, that is, a population known to be far.

**图 1** 左：在半径为 A 的圆上运动的观察者，看到距离为 d 的点在其平均方向两侧各摆动角度 p = A/d。这种摆动从不反向：对有限距离上的每个点，p 都为正。右：一个族群的平均测得视差 Z 等于仪器的偏移 c，加上该族群的平均真视差 P ≥ 0，再加上噪声。所以对任何族群，Z + 5s 都从上面界定 c；从下面界定则需要 P 的一个上界，也就是一个已知很远的族群。

**The geometry.** An observer at position **r**(t) relative to the Sun sees a source at distance d in a direction shifted by the part of **r** perpendicular to the line of sight, divided by d. The coefficient is the parallax, p = A/d, with A the unit in which **r** is measured. A parallax of one arcsecond at A = one astronomical unit defines the parsec, so a distance in parsecs is a pure ratio: d = 1000/p for p in milliarcseconds (mas). Three possibilities, each predicting something different about the parallax fitted to it: (i) the source is at a finite distance, so its true parallax is positive and the measured values pile up on the positive side; (ii) there is no displacement (everything is effectively at infinity), so the measured values scatter evenly about the instrument's offset; (iii) the instrument makes a pattern common to all sources of the same brightness, colour and place, an offset c added to every parallax. Gaia fits p as a free number that may come out negative, so the sign of the fitted values is a real test of (i) against (ii). (iii) is not an alternative to them but an addition, and section 5 measures it.

**几何。** 相对太阳位于 **r**(t) 的观察者，看到距离为 d 的源的方向移动了 **r** 垂直于视线的部分除以 d。这个系数就是视差，p = A/d，A 是量度 **r** 所用的单位。A 为一个天文单位时视差为一角秒，就定义了秒差距，所以以秒差距计的距离是一个纯粹的比值：p 以毫角秒（mas）计时 d = 1000/p。三种可能，对拟合出的视差各有不同的预言：(i) 源在有限距离上，所以真视差为正，测得值堆在正侧；(ii) 没有位移（一切实际上都在无限远），所以测得值关于仪器的偏移均匀散布；(iii) 仪器对同样亮度、颜色、位置的所有源造成一个共同的样式，即加在每个视差上的偏移 c。Gaia 把 p 当作一个可以为负的自由数来拟合，所以拟合值的符号是对 (i) 与 (ii) 的真正检验。(iii) 不是它们的替代，而是附加在它们之上，第 5 节去测量它。

The ledger sorts every input into `O` observation, `L` laboratory law, `M` mathematics, `DER` an earlier certain entry, `E` extrapolation beyond a law's tested domain, and `H` hypothesis (Z00 section 2.1). A certain entry uses only the first four; an `E` or `H` input either sends the statement beyond the inference frontier or appears in it as an escape clause, "… or this assumption fails" (section 12).

账本把每个输入归入 `O` 观测、`L` 实验室定律、`M` 数学、`DER` 先前的确定条目、`E` 超出定律检验范围的外推、`H` 假设（Z00 第 2.1 节）。确定条目只用前四类；`E` 或 `H` 输入要么把陈述送到推理边界之外，要么作为出口出现在陈述中："……或者这个假设不成立"（第 12 节）。

## 3. The data · 数据

**Gaia and what is inside its parallaxes.** Gaia, a spacecraft of the European Space Agency, scanned the whole sky from 2014 to 2020, measuring each source's position along its scan dozens of times. Data Release 4 (DR4) uses 66 months of it. A parallax in DR4 is not read off a picture: it is a coefficient in a fit, the astrometric global iterative solution, that solves at once for every source's position, motion and parallax, the spacecraft's pointing over time and the instrument's geometry. Three models are inside that fit, and each is either earned or trusted here. (a) The instrument's attitude and geometric calibration: trusted, as the instrument (the offset c of section 5 is where this trust is tested). (b) Gaia's own position, from radio tracking by ground stations (range and Doppler, earned through K02), placed relative to the Solar System's centre with an ephemeris of the Earth for 2014–2020: not earned. Only its scale matters for distances in kilometres, and it enters as the escape clause "or the Earth's orbit in 2014–2020 was not the one Z12 measured for 1977–1995", as in Z14. (c) The bending of light by the Sun's gravity, about 4 mas at right angles to the Sun, removed in the fit with general relativity: not earned. An error in it would displace sources away from the Sun, as a parallax does, so it would act much like part of the offset c that section 5 measures, and the bounds on c would take it in.

**Gaia，以及它的视差里有什么。** 欧洲空间局的 Gaia 航天器在 2014 到 2020 年间扫描全天，沿扫描方向把每个源的位置测量几十次。第 4 次数据发布（DR4）用了其中 66 个月。DR4 中的视差不是从一张图上读出来的：它是一个拟合中的系数，即天体测量全局迭代解，同时求解每个源的位置、运动与视差、航天器随时间的指向以及仪器的几何。这个拟合里有三个模型，每一个在这里要么已挣得，要么是信任。(a) 仪器的姿态与几何定标：作为仪器来信任（第 5 节的偏移 c 就是检验这种信任的地方）。(b) Gaia 自己的位置，来自地面站的无线电跟踪（测距与多普勒，经 K02 挣得），再用 2014–2020 年地球的历表放到相对太阳系中心的位置上：未挣得。对以千米计的距离只有它的尺度有关系，它作为出口"或者 2014–2020 年地球的轨道不是 Z12 对 1977–1995 年测得的那一条"进入，与 Z14 一样。(c) 太阳引力使光线弯曲，在与太阳成直角的方向上约 4 mas，拟合中用广义相对论把它去掉了：未挣得。它若有误差，会像视差一样使源背离太阳移动，所以它的作用很像第 5 节所测量的偏移 c 的一部分，c 的界限会把它包含进去。

Every Gaia source in DR4 comes with its parallax ϖ, its proper motion (how fast its position drifts across the sky), the number of parameters of its solution (five for most sources; six where the source's colour was also fitted, because it was not measured well enough to be given), the parallax's stated error σ, Gaia's own *tentative parallax bias* b, a model of the offset as a function of magnitude, colour and position on the sky, and the RUWE, a number that is near 1 when a single moving point fits the measurements well. We use ϖ − b, and measure what b leaves behind.

DR4 中的每个 Gaia 源都给出它的视差 ϖ、自行（位置在天空上漂移得多快）、解的参数个数（大多数源为五个；颜色测得不够好、无法直接给出的源，把颜色也拟合进去，为六个）、视差的给定误差 σ、Gaia 自己的*暂定视差偏差* b（偏移随星等、颜色与天空位置变化的模型），以及 RUWE，当一个运动的点能很好地拟合测量时这个数接近 1。我们用 ϖ − b，并测量 b 留下的东西。

**The populations for the offset.** Two populations whose true parallaxes are not negative, as every population's are, and are believed small. (1) The quasars of Gaia's own reference frame, Gaia-CRF4: compact sources chosen by external quasar surveys and Gaia's criteria. Nothing here uses their redshifts. All 2.57 million that pass our cuts (six-parameter solutions, RUWE < 1.4) were averaged on the archive's server, in 48 pieces of the sky, because the archive stops any anonymous job after a minute. (2) Stars in eight small fields, each 0.3° in radius, on a circle 3.5° from the centre of the Large Magellanic Cloud, selected by their proper motion (within 1 mas per year of the cloud's): 228 702 stars, point sources, in bins of 0.5 mag. The LMC's centre and motion only find the stars; they are not used for anything else. Galactic foreground stars that slip in have larger parallaxes and only raise the mean, which makes the bound wider, not wrong.

**界定偏移所用的族群。** 两个族群，它们的真视差与每个族群一样不为负，并且被认为很小。(1) Gaia 自己参考架 Gaia-CRF4 中的类星体：由外部的类星体巡天和 Gaia 的判据挑出的致密源。这里不用它们的红移。通过我们截断条件（六参数解，RUWE < 1.4）的全部 257 万个，都在档案馆的服务器上平均，分成 48 块天区，因为档案馆会在一分钟后停止任何匿名作业。(2) 八个小天区中的恒星，每个半径 0.3°，位于离大麦哲伦云中心 3.5° 的圆上，按自行挑选（与 LMC 的自行相差每年 1 mas 以内）：228 702 颗恒星，都是点源，按 0.5 星等分箱。LMC 的中心与运动只用来找到这些星，不作他用。混进来的银河系前景星视差更大，只会抬高平均值，这让界限更宽，但不会让它错。

**The random sample.** To ask how many stars have certain distances, and how far the certainty reaches, we need a fair sample of the catalogue. The sample is every five- or six-parameter source with RUWE < 1.4 in 2000 small patches of sky (HEALPix cells of level 10, about 0.0033 square degrees each) drawn at random with a fixed seed: 260 141 sources, nine in ten of them fainter than G = 17. Each source of the catalogue had the same chance, 1.59 × 10⁻⁴, of being in it. Every number in sections 6–7 is a count or a median in this fixed sample.

**随机样本。** 要问有多少星的距离是确定的、确定性能伸到多远，需要星表的一个公平样本。样本是用固定种子随机抽取的 2000 小块天空（第 10 层 HEALPix 天区，每块约 0.0033 平方度）中 RUWE < 1.4 的全部五参数或六参数源：260 141 个源，十个中有九个比 G = 17 暗。星表中每个源进入样本的机会都相同，为 1.59 × 10⁻⁴。第 6–7 节的每个数都是这个固定样本中的计数或中位值。

**The named targets.** For the nearest star, the DR4 source with parallax above 500 mas within 0.1° of its catalogued position; the position only finds it. For the dialogue of section 10, Pleiades members within 3° of the cluster's centre, with proper motion within 5 mas per year of the cluster's and parallax between 5 and 10 mas; 1166 stars. That selection is a choice, which is why the Pleiades appear only in a dialogue.

**有名字的目标。** 对最近的恒星，取其星表位置 0.1° 以内视差大于 500 mas 的 DR4 源；位置只用来找到它。对第 10 节的对话，取离星团中心 3° 以内、自行与星团相差每年 5 mas 以内、视差在 5 与 10 mas 之间的昴星团成员；1166 颗星。这种选取是一种选择，所以昴星团只出现在对话中。

## 4. How the analyses are judged · 怎样评判分析

Every test, floor and threshold below was fixed before any offset, interval, count or radius was computed from the real measurements (README sections 2–4, 2026-12-30). Only column names and code lists had been looked at. One thing changed afterwards, before any sample row was read, by a dated amendment (README 4.9): the sample was first to be the sources with the lowest `random_index`, but that column is not indexed in DR4 and even a small query needed a scan of the whole catalogue, which the archive stops after 60 seconds. Patches of sky drawn at random replace it, and give every source the same chance.

下面每项检验、下限与门槛，都是在由真实测量算出任何偏移、区间、计数或半径之前定下的（README 第 2–4 节，2026-12-30）。之前只看过列名与代码表。之后有一处改动，在读到任何样本行之前，经带日期的修订（README 4.9）：样本原定是 `random_index` 最小的那些源，但这一列在 DR4 中没有索引，连一个小的查询也要扫描整个星表，而档案馆 60 秒后就会停止。换成随机抽取的天区，每个源的机会仍然相同。

**Bins and the bounds on c.** In each bin of magnitude, the weighted mean Z of ϖ − b (weights 1/σ²), and its standard error s multiplied by the bin's own *unit-weight error*, how much the bin's scatter exceeds what the stated errors predict. C<sub>hi</sub> is the largest Z + 5s over all quasar and LMC bins; C<sub>lo</sub> the smallest Z − 5s over the quasar bins, minus q<sub>max</sub> = 0.010 mas. Taking the largest and smallest over bins gives one pair of bounds that holds in every bin, whatever b leaves behind there.

**分箱与 c 的界限。** 在每个星等箱中，取 ϖ − b 的加权平均 Z（权重 1/σ²），以及它的标准误差 s，乘以这一箱自己的*单位权误差*，即箱内的弥散超过给定误差所预言的倍数。C<sub>hi</sub> 是全部类星体箱与 LMC 箱中最大的 Z + 5s；C<sub>lo</sub> 是类星体箱中最小的 Z − 5s，再减去 q<sub>max</sub> = 0.010 mas。在各箱上取最大与最小，就得到在每一箱中都成立的一对界限，不管 b 在那里留下了什么。

**Each source's interval.** For a source with parallax ϖ, error σ and bias b, its true parallax lies in

ϖ<sub>lo</sub> = ϖ − b − C<sub>hi</sub> − 5uσ − δ<sub>c</sub> ≤ p ≤ ϖ − b − C<sub>lo</sub> + 5uσ + δ<sub>c</sub> = ϖ<sub>hi</sub>.

Here u inflates every stated error, the largest unit-weight error found in any quasar or LMC bin and at least u<sub>floor</sub> = 1.5 (the largest underestimate reported for bright stars in the previous release, El-Badry, Rix and Heintz 2021, widened); and δ<sub>c</sub> = 0.020 mas covers how far b may be wrong for a particular source's colour and place, four times the uncertainty DR4 states for b. If ϖ<sub>lo</sub> > 0, the distance has a certain far end 1000/ϖ<sub>lo</sub> pc; its near end is 1000/ϖ<sub>hi</sub>. The distance is *certain within R* if ϖ<sub>hi</sub> ≤ R ϖ<sub>lo</sub>; we use R = 2 and R = 1.1 (10 %).

**每个源的区间。** 对视差为 ϖ、误差为 σ、偏差为 b 的源，它的真视差落在

ϖ<sub>lo</sub> = ϖ − b − C<sub>hi</sub> − 5uσ − δ<sub>c</sub> ≤ p ≤ ϖ − b − C<sub>lo</sub> + 5uσ + δ<sub>c</sub> = ϖ<sub>hi</sub>。

其中 u 放大每个给定误差，取任一类星体箱或 LMC 箱中最大的单位权误差，并且至少为 u<sub>floor</sub> = 1.5（上一次数据发布中亮星误差被低估的最大倍数，El-Badry、Rix 与 Heintz 2021，再放宽）；δ<sub>c</sub> = 0.020 mas 覆盖 b 对某个源的颜色与位置可能错多少，是 DR4 对 b 给出的不确定度的四倍。若 ϖ<sub>lo</sub> > 0，距离有一个确定的远端 1000/ϖ<sub>lo</sub> pc；近端为 1000/ϖ<sub>hi</sub>。若 ϖ<sub>hi</sub> ≤ R ϖ<sub>lo</sub>，距离就*在 R 倍以内确定*；我们用 R = 2 与 R = 1.1（10 %）。

**The bright end.** The quasars are all fainter than G = 16.5 and the LMC stars than G = 15.5, so c is measured only there. For brighter stars the interval still uses C<sub>lo</sub> and C<sub>hi</sub>, which is right only if Gaia's b carries the offset to the bright end within δ<sub>c</sub>. That is not earned here, so every statement about the sample and about Proxima (G = 9.02) names it as an escape clause. This was the independent referee's main finding, and the clause was added after the run (README section 6); no number changed. Studies of the previous release found b off by about 14 µas for bright stars (Riess et al. 2021, arXiv:2012.08534), inside δ<sub>c</sub> = 20 µas.

**亮端。** 类星体都比 G = 16.5 暗，LMC 的恒星都比 G = 15.5 暗，所以 c 只在那里测过。对更亮的星，区间仍然用 C<sub>lo</sub> 与 C<sub>hi</sub>，只有当 Gaia 的 b 在 δ<sub>c</sub> 以内把偏移带到亮端时，这才是对的。这一点本章没有挣得，所以关于样本和比邻星（G = 9.02）的每条陈述都把它写成出口。这是独立审稿人的主要意见，出口是运行之后加上的（README 第 6 节）；没有任何数改变。对上一次数据发布的研究发现，b 对亮星偏了约 14 µas（Riess 等 2021，arXiv:2012.08534），在 δ<sub>c</sub> = 20 µas 以内。

**Checks.** No source may be certainly negative unless it is counted and handled (section 6). Every count must move the right way when the multiple k of each σ (5 by the series' rule) changes from 4 to 6. The offset bounds are recomputed with each solution type alone. All three were met; the last could not be a real test, because every DR4 quasar that passes the cuts has a six-parameter solution.

**核查。** 不允许有确定为负的源，除非它被计入并加以处理（第 6 节）。每个 σ 的倍数 k（按本系列规则为 5）从 4 变到 6 时，每个计数都必须朝正确的方向变。偏移界限对每种解的类型单独重算。三项都满足了；最后一项算不上真正的检验，因为通过截断条件的 DR4 类星体全都是六参数解。

## 5. The zero point of the parallaxes · 视差的零点

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z21/2-offset.svg" width="720" alt="Mean bias-corrected parallax in half-magnitude bins for CRF4 quasars, all quasar-like rows and LMC stars, with five-sigma bars; the certain upper bound at plus 30.4 microarcseconds and the conditional lower bound at minus 97.9"></p>

**Figure 2** What Gaia DR4's parallaxes keep after its own bias correction, bin by bin. Blue: the 2.57 million quasars accepted into the reference frame, within ±4 µas of zero except the faintest bin. Grey: all rows of the quasar table, including sources not accepted into the frame; some are stars, whose positive parallaxes pull the faint bins up. Red: the LMC stars, +19 to +26 µas, the cloud's own small parallax plus c. The green line is the certain upper bound C<sub>hi</sub>; the dashed line the lower bound C<sub>lo</sub>, which holds only if the quasars are farther than 100 kpc.

**图 2** Gaia DR4 的视差在它自己的偏差改正之后还留下什么，逐箱。蓝：被纳入参考架的 257 万个类星体，除最暗一箱外都在零的 ±4 µas 以内。灰：类星体表的全部行，包括没有纳入参考架的源；其中有些是恒星，它们为正的视差把暗端的箱抬高。红：LMC 恒星，+19 到 +26 µas，是 LMC 本身很小的视差加上 c。绿线是确定的上界 C<sub>hi</sub>；虚线是下界 C<sub>lo</sub>，只在类星体比 100 kpc 更远时成立。

**From above.** The mean of ϖ − b over any population is c plus the population's mean true parallax, and the latter is at least zero. So every bin of every population gives an upper bound on c, whatever those sources are. Over the ten quasar bins (G 16.5 to 21.5) the largest Z + 5s is +2.9 µas (+21.0 µas if every row of the quasar table is used, including sources not accepted into the frame). But the DR4 documentation lists a known issue: quasars with a visible host galaxy have parallaxes biased *negative*, which would make a bound from quasars alone too low for ordinary stars. The LMC stars are point sources, so they are used as well and the larger bound kept. Their bins give +19 to +26 µas, and the largest Z + 5s is +30.38 µas, at G 16.0–16.5.

**从上面。** 任何族群的 ϖ − b 平均值，都等于 c 加上该族群的平均真视差，而后者至少为零。所以每个族群的每一箱，不管这些源是什么，都给出 c 的一个上界。十个类星体箱（G 16.5 到 21.5）中最大的 Z + 5s 是 +2.9 µas（若用类星体表的每一行，包括没有纳入参考架的源，则为 +21.0 µas）。但 DR4 的文档列出一个已知问题：有可见宿主星系的类星体，视差偏*负*，这会让只由类星体得到的界限对普通恒星来说太低。LMC 恒星是点源，所以也用上它们，并保留较大的界限。它们的各箱给出 +19 到 +26 µas，最大的 Z + 5s 是 +30.38 µas，在 G 16.0–16.5。

> **Certain** (`z21.offset_upper`): the offset c that Gaia DR4 parallaxes keep after Gaia's tentative bias correction is at most **+30.4 µas**.
>
> **确定**（`z21.offset_upper`）：Gaia DR4 视差在 Gaia 暂定偏差改正之后留下的偏移 c 至多为 **+30.4 µas**。

The bound is probably loose by about 20 µas, the LMC's own parallax if it is at the distance usually quoted; this chapter cannot subtract it, since that distance has not been earned (section 9).

这个界限大概松了 20 µas 左右，即 LMC 位于通常引用的距离时它本身的视差；本章不能把它减掉，因为那个距离还没有挣得（第 9 节）。

**From below.** A lower bound needs the opposite: a population whose mean true parallax is known to be *small*. That the quasars are very far comes from their redshifts and an expansion law, which belong to part 4 of this handbook; using it here would be the circle Z00 warned against. So the lower bound is stated with its condition. The smallest Z − 5s over the quasar bins is −87.8 µas, in the faintest bin (G 21.0–21.5), whose mean is 47 µas below zero while the others are within ±4 µas. Subtracting q<sub>max</sub> = 10 µas for the condition:

**从下面。** 下界需要相反的东西：一个已知平均真视差*很小*的族群。类星体非常远，这一点来自它们的红移和膨胀定律，属于本手册第 4 部；在这里用它，就是 Z00 警告过的循环。所以下界连同它的条件一起陈述。类星体各箱中最小的 Z − 5s 是 −87.8 µas，在最暗的一箱（G 21.0–21.5），它的平均值比零低 47 µas，而其他各箱都在 ±4 µas 以内。为这个条件减去 q<sub>max</sub> = 10 µas：

> **Certain** (`z21.offset_lower`): the same offset is at least **−97.9 µas**, or the Gaia-CRF4 sources' mean true parallax exceeds 0.010 mas in some bin (they are on average nearer than 100 kpc).
>
> **确定**（`z21.offset_lower`）：同一个偏移至少为 **−97.9 µas**，或者 Gaia-CRF4 源在某一箱中的平均真视差超过 0.010 mas（它们平均比 100 kpc 更近）。

Without the faintest bin the lower bound would be −17.9 µas. Whether that bin is the known bias of quasars in galaxies or a real offset for faint sources is the first open question of this chapter (section 9). The interval [C<sub>lo</sub>, C<sub>hi</sub>] is 0.128 mas wide; with the two floors it adds 0.168 mas to the interval of every star.

没有最暗的一箱，下界会是 −17.9 µas。这一箱是有宿主星系的类星体的已知偏差，还是暗源的真实偏移，是本章的第一个开放问题（第 9 节）。区间 [C<sub>lo</sub>, C<sub>hi</sub>] 宽 0.128 mas；加上两个下限，它给每颗星的区间加上 0.168 mas。

<!-- data: offset_upper -->
**Data · 数据.** [`offset_bins`](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/viewer/offset_bins/train) (30 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/resolve/main/data/offset_bins.csv)): `population`, `g_lo`, `g_hi`, `n`, `z_uas`, `u`, `s_uas`, `hi_uas`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Take the largest `hi_uas` over all rows: +30.38 µas, `population` lmc, G 16.0–16.5 (`z_uas` 25.73, `s_uas` 0.93: 25.73 + 5 × 0.93). Round up: C<sub>hi</sub> = +30.4 µas, the bound of z21.offset_upper.<br>在所有行中取最大的 `hi_uas`：+30.38 µas，`population` 为 lmc，G 16.0–16.5（`z_uas` 25.73，`s_uas` 0.93：25.73 + 5 × 0.93）。向上取整：C<sub>hi</sub> = +30.4 µas，即 z21.offset_upper 的界限。
2. For the quasars alone (`population` quasars_in_crf4) the largest `hi_uas` is +2.94 µas (G 16.5–17.0); over all rows of gaia_crf4 (quasars_all_rows) +21.04 µas (G 21.0–21.5). The LMC sets the bound.<br>只看类星体（`population` 为 quasars_in_crf4），最大的 `hi_uas` 是 +2.94 µas（G 16.5–17.0）；gaia_crf4 的全部行（quasars_all_rows）为 +21.04 µas（G 21.0–21.5）。界限由 LMC 定下。
3. The error inflation: the largest `u` is 1.904 (lmc, G 15.5–16.0), above the floor 1.5, so every source's error is multiplied by 1.904.<br>误差放大：最大的 `u` 是 1.904（lmc，G 15.5–16.0），高于下限 1.5，所以每个源的误差都乘以 1.904。

*Explore · 探索*

- Plot `z_uas` against `g_lo` for the three populations (Figure 2). Why do the rows outside the CRF4 list rise with magnitude, and the LMC fall?<br>按三个族群把 `z_uas` 对 `g_lo` 作图（图 2）。为什么 CRF4 名单之外的行随星等升高，LMC 却下降？
- Subtract 20 µas, a parallax of the LMC from outside this series, from every lmc row: how low would C<sub>hi</sub> go?<br>从每个 lmc 行减去 20 µas（本系列之外的 LMC 视差）：C<sub>hi</sub> 会降到多低？

</details>
<!-- /data -->

<!-- data: offset_lower -->
**Data · 数据.** [`offset_bins`](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/viewer/offset_bins/train) (30 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/resolve/main/data/offset_bins.csv)): `population`, `g_lo`, `z_uas`, `s_uas`, `lo_uas`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Take the smallest `lo_uas` among the quasars_in_crf4 rows: −87.82 µas (G 21.0–21.5, `z_uas` −47.12, `s_uas` 8.14). Subtract q<sub>max</sub> = 10 µas and round down: C<sub>lo</sub> = −97.9 µas, which holds unless the quasars are nearer than 100 kpc (z21.offset_lower).<br>在 quasars_in_crf4 的行中取最小的 `lo_uas`：−87.82 µas（G 21.0–21.5，`z_uas` −47.12，`s_uas` 8.14）。减去 q<sub>max</sub> = 10 µas 并向下取整：C<sub>lo</sub> = −97.9 µas，除非类星体比 100 kpc 更近（z21.offset_lower）。

*Explore · 探索*

- Leave out the faintest bin: the smallest `lo_uas` is then −7.88 µas (G 20.5–21.0), and C<sub>lo</sub> would be −17.9 µas. How much narrower would every interval be?<br>去掉最暗的一箱：最小的 `lo_uas` 变成 −7.88 µas（G 20.5–21.0），C<sub>lo</sub> 会是 −17.9 µas。每个区间会窄多少？

</details>
<!-- /data -->

## 6. Which stars are at a finite distance · 哪些星在有限距离上

With c bounded and every error inflated by u = 1.904 (the brightest LMC bin, G 15.5–16.0, set it, above the floor 1.5), each of the 260 141 sample sources gets its interval [ϖ<sub>lo</sub>, ϖ<sub>hi</sub>]. The largest |b| in the sample is 0.080 mas, and no source lacks b. Then the test of section 2:

c 有了界限，每个误差都乘以 u = 1.904（由最亮的 LMC 一箱 G 15.5–16.0 定下，高于下限 1.5），260 141 个样本源各自得到区间 [ϖ<sub>lo</sub>, ϖ<sub>hi</sub>]。样本中最大的 |b| 是 0.080 mas，没有缺 b 的源。然后是第 2 节的检验：

- 19 878 intervals lie wholly above zero;
  19 878 个区间整个在零之上；
- 17 lie wholly below zero.
  17 个整个在零之下。

If nothing were displaced (candidate ii), the two numbers would be comparable (not exactly equal: the intervals reach 98 µas above a measured value but only 30 µas below it for the offset, so a source with no parallax clears zero upwards a little more easily). They differ by a factor of over a thousand. The sources above zero are displaced in step with the observer's position over the year, by an amount that varies from source to source and is always on the same side: what a finite distance predicts and an instrument pattern common to all sources does not.

如果什么都没有位移（候选 ii），这两个数应该相近（不完全相等：就偏移而言，区间在测得值之上伸出 98 µas，在其下只伸出 30 µas，所以没有视差的源向上越过零要稍容易一些）。它们相差一千多倍。零之上的那些源随观察者一年中的位置同步移动，移动量因源而异，而且总在同一侧：这正是有限距离所预言的，而所有源共有的仪器样式不会这样。

The 17 below zero are impossible: no true parallax is negative. Each one is a failure of its interval, a source whose error, or solution, is worse than 5u σ allowed. They are 6.5 × 10⁻⁵ of the sample. All 17 are faint (G = 19.1–21.4) and lie in crowded fields near the Galactic plane, most of them towards the Galactic centre: bad solutions where stars overlap. None of the 6701 sample stars brighter than G = 15.5 has an interval below zero. Failures could also have happened on the positive side, pushing some interval wholly above zero by mistake; we cannot see those. So the statement subtracts 17, and names what it rests on:

零之下的 17 个是不可能的：没有哪个真视差是负的。每一个都是其区间的一次失败，是误差或解比 5uσ 所允许的更差的源。它们占样本的 6.5 × 10⁻⁵。17 个全都很暗（G = 19.1–21.4），位于银道面附近的拥挤天区，大多数朝向银心：是恒星互相重叠处的坏解。样本中 6701 颗比 G = 15.5 更亮的星，没有一个区间在零之下。失败也可能发生在正侧，错误地把某个区间推到整个在零之上；那些我们看不到。所以陈述减去 17，并写明它依赖什么：

> **Certain** (`z21.finite_distances`): of 260 141 sources in a fixed random sample of Gaia DR4, at least **19 861** are at finite distances (the displacement Gaia fits for them follows the observer's position over the year), unless the intervals fail on the positive side for more than 17 sources, or Gaia's bias correction b errs by more than 0.020 mas for stars brighter than G = 15.5.
>
> **确定**（`z21.finite_distances`）：在 Gaia DR4 的一个固定随机样本的 260 141 个源中，至少 **19 861** 个在有限距离上（Gaia 为它们拟合出的位移随观察者一年中的位置而变），除非在正侧失败的区间多于 17 个，或者对比 G = 15.5 更亮的星，Gaia 的偏差改正 b 的误差超过 0.020 mas。

How precisely? A distance is certain within a factor R when the far end of its interval is at most R times the near end. The near end uses C<sub>lo</sub>, so these counts carry the quasars' condition as well. Of the 189 sample sources within 10 %, 165 are brighter than G = 15.5, so the bright-end clause matters most here:

精确到什么程度？当区间的远端至多是近端的 R 倍时，距离就在 R 倍以内确定。近端用到 C<sub>lo</sub>，所以这些计数还带着类星体的条件。样本中 189 个 10 % 以内的源有 165 个比 G = 15.5 亮，所以亮端的出口在这里最要紧：

> **Certain** (`z21.sample_counts`): of the 260 141 sample sources, at least **5262** have a distance certain within a factor 2 and at least **172** within 10 %, unless the Gaia-CRF4 sources are on average nearer than 100 kpc, or more than 17 intervals fail on the positive side, or Gaia's bias correction b errs by more than 0.020 mas for stars brighter than G = 15.5.
>
> **确定**（`z21.sample_counts`）：样本的 260 141 个源中，至少 **5262** 个的距离在 2 倍以内确定，至少 **172** 个在 10 % 以内确定，除非 Gaia-CRF4 源平均比 100 kpc 更近，或者在正侧失败的区间多于 17 个，或者对比 G = 15.5 更亮的星，Gaia 的偏差改正 b 的误差超过 0.020 mas。

One source in 13 has a certainly finite distance, one in 50 a distance within a factor 2, one in about 1400 a distance within 10 % (raw counts; the certain counts give one in 1500). Scaled to the whole catalogue (exploration, section 11): about 125 million, 33 million and 1.2 million.

13 个源中有 1 个的距离确定是有限的，50 个中有 1 个在 2 倍以内，约 1400 个中有 1 个在 10 % 以内（按原始计数；按确定计数为 1500 个中 1 个）。按比例推到整个星表（探索，第 11 节）：约 1.25 亿、3300 万与 120 万。

<!-- data: finite -->
**Data · 数据.** [`sample_intervals`](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/viewer/sample_intervals/train) (5918 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/resolve/main/data/sample_intervals.csv)): `g`, `plx`, `eplx`, `tpb`, `plx_lo`, `plx_hi`, `finite`, `within_2`, `within_1_1`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Recompute `plx_lo` for one row from the formula of the preprocessing, e.g. the first row: 0.3949 − (−0.0506) − 0.0304 − 5 × 1.904 × 0.0464 − 0.020 = −0.0467 mas: not finite.<br>按预处理中的公式重算一行的 `plx_lo`，例如第一行：0.3949 − (−0.0506) − 0.0304 − 5 × 1.904 × 0.0464 − 0.020 = −0.0467 mas：不是有限距离。
2. Count: 398 of the 5918 rows are `finite`, 117 `within_2`, 2 `within_1_1`, and none has `plx_hi` < 0. The whole sample (not published row by row) gives 19 878, 5279, 189 and 17.<br>计数：5918 行中 398 行 `finite`，117 行 `within_2`，2 行 `within_1_1`，没有 `plx_hi` < 0 的行。整个样本（未逐行发布）给出 19 878、5279、189 与 17。

*Explore · 探索*

- Recompute with k = 3 (3 × 1.904 × `eplx`) and with k = 1: how many rows become finite, and how many fall wholly below zero?<br>用 k = 3（3 × 1.904 × `eplx`）和 k = 1 重算：多少行变成有限，多少行整个落到零之下？
- Plot the fraction of `finite` rows against `g`: where does it fall below one in ten?<br>把 `finite` 行所占比例对 `g` 作图：在哪里降到十分之一以下？

</details>
<!-- /data -->

## 7. How far geometry reaches · 几何能到多远

Which stars, then, and how far? For a source whose interval has width W = ϖ<sub>hi</sub> − ϖ<sub>lo</sub>, centred on its true parallax 1/D, the lower parallax end is 1/D − W/2 (the far distance) and the upper 1/D + W/2 (the near distance). The ratio of the far distance to the near distance is at most R exactly when D ≤ D<sub>R</sub> = 2(R − 1)/((R + 1)W), and the far end stays above zero when D < D<sub>∞</sub> = 2/W (D in kpc for W in mas; both proved in Lean, section 12.1). So the width of the interval, at each brightness, draws the surface out to which distances are certain.

那么是哪些星、能到多远？对区间宽度为 W = ϖ<sub>hi</sub> − ϖ<sub>lo</sub>、以真视差 1/D 为中心的源，视差的下端为 1/D − W/2（远的距离），上端为 1/D + W/2（近的距离）。远距离与近距离之比至多为 R，恰好当 D ≤ D<sub>R</sub> = 2(R − 1)/((R + 1)W)；远端保持在零之上，当 D < D<sub>∞</sub> = 2/W（W 以 mas 计时 D 以 kpc 计；两者都在 Lean 中证明，第 12.1 节）。所以每个亮度下区间的宽度，画出了距离确定所能达到的那个面。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z21/3-sphere.svg" width="720" alt="Distance out to which a source with the median interval of its magnitude is finite, certain within a factor two and within ten percent, against G magnitude, on a logarithmic axis; the nearest star marked at 1.3 parsecs"></p>

**Figure 3** The radius of the sphere at each brightness, for a source with the median interval width of its one-magnitude bin. Grey: certainly finite; blue: within a factor 2; green: within 10 %. Below each line, a source with the typical interval of that brightness has a distance certain to that degree. The diamond is the nearest star.

**图 3** 每个亮度下球的半径，对区间宽度为其一星等箱中位值的源。灰：确定为有限；蓝：2 倍以内；绿：10 % 以内。在每条线以下，具有那个亮度典型区间的源，距离就确定到那个程度。菱形是最近的恒星。

For bright stars (G 8–14) the median width is 0.30–0.36 mas, and a distance is certain within 10 % out to 268–316 pc, within a factor 2 out to about 2 kpc, and finite out to 5.6–6.6 kpc. Fainter, the stars' own errors take over: 156 pc within 10 % at G = 15–16, 39 pc at G = 18–19, 7 pc at G = 20–21. The brightest stars do not reach farthest. Every interval contains 0.128 mas for the interval of c and 0.040 mas for the two floors δ<sub>c</sub>; at G 12–13 that is more than half of the 0.30 mas, and only the rest, 10uσ = 0.134 mas, is the stars' own. With no error at all, an interval of 0.168 mas would be certain within 10 % out to 570 pc: that is the ceiling our knowledge of the instrument's offset sets. Brighter than G = 12, the stars' own errors grow again (0.182 mas at G 8–9), and the sphere shrinks.

对亮星（G 8–14），中位宽度为 0.30–0.36 mas，距离在 10 % 以内确定可达 268–316 pc，在 2 倍以内可达约 2 kpc，有限可达 5.6–6.6 kpc。更暗的星，它们自己的误差起主导：G = 15–16 时 10 % 以内为 156 pc，G = 18–19 为 39 pc，G = 20–21 为 7 pc。最亮的星并没有伸得最远。每个区间都含有 c 的区间 0.128 mas 和两个下限 δ<sub>c</sub> 的 0.040 mas；在 G 12–13，这超过了 0.30 mas 的一半，只有剩下的 10uσ = 0.134 mas 是星自己的。即使完全没有误差，0.168 mas 的区间在 10 % 以内也只能确定到 570 pc：这是我们对仪器偏移的了解所定的天花板。比 G = 12 更亮，星自己的误差又变大（G 8–9 为 0.182 mas），球就缩小。

<!-- data: sphere -->
**Data · 数据.** [`sphere_by_magnitude`](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/viewer/sphere_by_magnitude/train) (13 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/resolve/main/data/sphere_by_magnitude.csv)): `g_lo`, `n`, `w_med_mas`, `d_finite_pc`, `d_within_2_pc`, `d_within_1_1_pc`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. At G 15–16, `w_med_mas` = 0.6112: D_1.1 = 2 × 0.1 / (2.1 × 0.6112) kpc = 155.8 pc, `d_within_1_1_pc`; D_∞ = 2 / 0.6112 kpc = 3272 pc, `d_finite_pc`.<br>在 G 15–16，`w_med_mas` = 0.6112：D_1.1 = 2 × 0.1 / (2.1 × 0.6112) kpc = 155.8 pc，即 `d_within_1_1_pc`；D_∞ = 2 / 0.6112 kpc = 3272 pc，即 `d_finite_pc`。
2. The largest `d_within_1_1_pc` is 315.6 pc at G 12–13 (`w_med_mas` 0.3017); the brightest bin, G 8–9, reaches 271.6 pc. To the nearest pc these are z21.sphere's 316 and 272 (a measurement frontier, not a certain bound).<br>最大的 `d_within_1_1_pc` 是 G 12–13 的 315.6 pc（`w_med_mas` 0.3017）；最亮的 G 8–9 一箱为 271.6 pc。取到最近的 pc，就是 z21.sphere 的 316 与 272（测量边界，不是确定的界限）。

*Explore · 探索*

- Of the 0.30 mas at G 12–13, 0.128 mas is the interval of the offset and 0.040 mas the two floors. Set both to zero: how far would the 10 % sphere reach?<br>G 12–13 的 0.30 mas 中，0.128 mas 是偏移的区间，0.040 mas 是两个下限。把两者都设为零：10 % 距离球能伸到多远？

</details>
<!-- /data -->

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z21/4-sky.svg" width="720" alt="All-sky map in Galactic coordinates of the ten-percent radius at G 15 to 16, from about 122 to 206 parsecs, larger in some bands of the sky"></p>

**Figure 4** The same radius over the sky, at G = 15–16, in HEALPix cells of about 215 square degrees (the median over the sample sources in each cell; grey where there are fewer than 5). Gaia's scanning law made it look at some directions more often than others, so there the intervals are narrower and the sphere reaches farther.

**图 4** 同一个半径在天空上的分布，G = 15–16，每格约 215 平方度的 HEALPix 天区（每格取其中样本源的中位值；少于 5 个源的为灰色）。Gaia 的扫描规律让它对某些方向看得比别的方向更多，那里的区间更窄，球伸得更远。

> **Measurement frontier** (`z21.sphere`): a source with the median interval of its magnitude has a distance certain within 10 % out to 272 pc at G = 8–9, 316 pc at G = 12–13, 156 pc at G = 15–16 and 39 pc at G = 18–19 (finite out to 5704, 6628, 3272 and 813 pc); at G = 15–16 the 10 % radius ranges over the sky from 122 to 206 pc.
>
> **测量边界**（`z21.sphere`）：区间为其星等中位值的源，距离在 10 % 以内确定，G = 8–9 可达 272 pc，G = 12–13 可达 316 pc，G = 15–16 可达 156 pc，G = 18–19 可达 39 pc（有限距离分别可达 5704、6628、3272 与 813 pc）；G = 15–16 时 10 % 半径在天空上从 122 到 206 pc。

This is a frontier, not a certain entry: it describes a typical source, and it moves when something improves. Three things would move it: smaller errors (the next data release, with ten and a half years of scanning), a narrower c (a lower bound on the quasars' distance, or a farther population of point sources), and smaller floors.

这是一条边界，不是确定条目：它描述的是一个典型的源，而且只要有东西改进它就会移动。有三样东西能让它移动：更小的误差（下一次数据发布，有十年半的扫描）、更窄的 c（类星体距离的一个下限，或者一个更远的点源族群），以及更小的下限。

<!-- data: sky -->
**Data · 数据.** [`sky_radius_g15`](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/viewer/sky_radius_g15/train) (192 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/resolve/main/data/sky_radius_g15.csv)): `l_deg`, `b_deg`, `n`, `d_within_1_1_pc`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Over the 155 cells with at least 5 sources, `d_within_1_1_pc` runs from 122.3 pc (l 101°, b −42°) to 205.8 pc (l 259°, b −19°), median 152 pc: z21.sphere's 122–206 pc.<br>在至少有 5 个源的 155 格中，`d_within_1_1_pc` 从 122.3 pc（l 101°，b −42°）到 205.8 pc（l 259°，b −19°），中位值 152 pc：即 z21.sphere 的 122–206 pc。

*Explore · 探索*

- Convert each cell to ecliptic latitude and plot the radius against it (Figure 4): does Gaia's scanning law show?<br>把每格换算到黄纬，并把半径对它作图（图 4）：看得出 Gaia 的扫描规律吗？

</details>
<!-- /data -->

## 8. The nearest star · 最近的恒星

In the direction of the nearest star there is one DR4 source with a parallax above 500 mas: source 5853498713190525696, G = 9.02, RUWE 1.007, a six-parameter solution, ϖ = 768.0238 ± 0.0102 mas, b = −0.0613 mas. Its interval is 768.0851 − 0.0304 − 0.0969 − 0.020 = 767.9378 mas (0.0969 = 5 × 1.904 × 0.01018) up to 768.0851 + 0.0979 + 0.0969 + 0.020 = 768.2999 mas: 0.36 mas wide, of which 0.128 mas is the offset's interval, 0.040 mas the floors and 0.194 mas its own error, inflated five times by u. In parsecs that is 1000/768.2999 to 1000/767.9378. To go from parsecs to kilometres takes the astronomical unit, and Z12's a is known only to ±7 %, so the interval in kilometres is that much wider.

在最近的恒星的方向上，只有一个 DR4 源的视差大于 500 mas：源 5853498713190525696，G = 9.02，RUWE 1.007，六参数解，ϖ = 768.0238 ± 0.0102 mas，b = −0.0613 mas。它的区间从 768.0851 − 0.0304 − 0.0969 − 0.020 = 767.9378 mas（0.0969 = 5 × 1.904 × 0.01018）到 768.0851 + 0.0979 + 0.0969 + 0.020 = 768.2999 mas：宽 0.36 mas，其中 0.128 mas 是偏移的区间，0.040 mas 是下限，0.194 mas 是它自己的误差，按 u 放大后取五倍。以秒差距计，就是 1000/768.2999 到 1000/767.9378。从秒差距换到千米要用天文单位；而 Z12 的 a 只知道到 ±7 %，所以以千米计的区间就宽这么多。

> **Certain** (`z21.proxima`), unless Gaia's bias correction b errs by more than 0.020 mas for this G = 9.02 source: Gaia DR4 source 5853498713190525696, in the direction of Proxima Centauri, is at most **1.3022 pc** away, and at least **1.3015 pc** unless the Gaia-CRF4 sources are on average nearer than 100 kpc. Unless that fails or the Earth's orbit in 2014–2020 was not the one Z12 measured for 1977–1995, it is 3.5827 × 10¹³ to 4.1089 × 10¹³ km away, and its light takes **3.787 to 4.343 years** to reach us.
>
> **确定**（`z21.proxima`），除非 Gaia 的偏差改正 b 对这个 G = 9.02 的源误差超过 0.020 mas：Gaia DR4 源 5853498713190525696（比邻星方向）至多在 **1.3022 pc** 之外，并且至少在 **1.3015 pc** 之外，除非 Gaia-CRF4 源平均比 100 kpc 更近。除非那一条不成立，或者 2014–2020 年地球的轨道不是 Z12 对 1977–1995 年测得的那一条，它离我们 3.5827 × 10¹³ 到 4.1089 × 10¹³ km，它的光要走 **3.787 到 4.343 年**才到我们这里。

The parsec interval is 0.05 % wide; the light-year interval about 14 % (the kilometre ends are rounded outward, and the light times computed from the unrounded ones). The difference is entirely Z12's astronomical unit, the bottleneck of every distance in kilometres in this series so far.

秒差距区间宽 0.05 %；光年区间宽约 14 %（千米的两端向外取整，光行时间由未取整的值算出）。差别完全来自 Z12 的天文单位，它是本系列迄今每个以千米计的距离的瓶颈。

<!-- data: named -->
**Data · 数据.** [`named_distances`](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/viewer/named_distances/train) (4 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances/resolve/main/data/named_distances.csv)): `object`, `plx_lo_mas`, `plx_hi_mas`, `d_lo_pc`, `d_hi_pc`, `light_years_lo`, `light_years_hi`, `published`, `published_pc`, `inside`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Proxima: `plx_lo_mas` 767.9378 and `plx_hi_mas` 768.2999 give 1000/768.2999 = 1.30158 and 1000/767.9378 = 1.30219 pc; rounded outward, 1.3015–1.3022 pc. Light time 3.787–4.343 years with Z12's astronomical unit.<br>比邻星：`plx_lo_mas` 767.9378 与 `plx_hi_mas` 768.2999 给出 1000/768.2999 = 1.30158 与 1000/767.9378 = 1.30219 pc；向外取整为 1.3015–1.3022 pc。用 Z12 的天文单位，光行时间 3.787–4.343 年。
2. Pleiades: 133.22–136.48 pc; of the three `published_pc`, 120.19 (van Leeuwen 2009) is outside, 136.20 and 135.74 inside (`inside`).<br>昴星团：133.22–136.48 pc；三个 `published_pc` 中 120.19（van Leeuwen 2009）在区间外，136.20 与 135.74 在区间内（`inside`）。

*Explore · 探索*

- How wide would Proxima's interval in km be with the IAU's astronomical unit instead of Z12's?<br>如果用 IAU 的天文单位代替 Z12 的，比邻星以 km 计的区间有多宽？

</details>
<!-- /data -->

## 9. What we now know, and what we do not · 我们现在知道什么，还不知道什么

Certain, from Gaia DR4, geometry, and Z11–Z12 (the last three items also unless Gaia's bias correction errs by more than 0.020 mas for stars brighter than G = 15.5, where c was not measured):

由 Gaia DR4、几何与 Z11–Z12，确定的有（后三条还附带：除非对比 G = 15.5 更亮、c 没有测过的星，Gaia 的偏差改正误差超过 0.020 mas）：

- the offset left in Gaia DR4's parallaxes after its own correction is at most +30.4 µas, and at least −97.9 µas unless the quasars are nearer than 100 kpc;
  Gaia DR4 视差在其自身改正之后留下的偏移至多为 +30.4 µas，并且至少为 −97.9 µas，除非类星体比 100 kpc 更近；
- many stars are at finite distances: at least 19 861 of a random sample of 260 141, with 17 failures of the intervals counted against them;
  许多恒星在有限距离上：260 141 个的随机样本中至少 19 861 个，区间的 17 次失败已从中扣除；
- at least 5262 of them have a distance certain within a factor 2 and 172 within 10 %, with the quasars' condition;
  其中至少 5262 个的距离在 2 倍以内确定，172 个在 10 % 以内确定，附带类星体的条件；
- the nearest star is 1.3015–1.3022 pc away, the near end with the quasars' condition, and its light takes 3.787–4.343 years, with Z12's orbit as well.
  最近的恒星在 1.3015–1.3022 pc 之外，近端附带类星体的条件；它的光要走 3.787–4.343 年，还附带 Z12 的轨道。

On the frontier: the sphere of certain distances, about 300 pc within 10 % for bright stars, 156 pc at G = 15–16, 39 pc at G = 18–19, varying over the sky by a factor 1.7.

在边界上：确定距离的球，亮星 10 % 以内约 300 pc，G = 15–16 为 156 pc，G = 18–19 为 39 pc，在天空上相差 1.7 倍。

Not known from this chapter: how far the quasars are (part 4), so the near ends of all distances keep their condition; the LMC's distance, which would take up to 20 µas off C<sub>hi</sub> and narrow every interval by as much (Z22, with stars whose luminosity is calibrated inside this sphere); whether the faintest quasar bin is a real offset; the offset for stars brighter than G = 15.5, which bright supergiants of the Magellanic Clouds could measure; why 17 intervals failed, beyond crowding; how bright the stars are, which needs their distances and their fluxes together (Z22).

本章不知道的：类星体有多远（第 4 部），所以所有距离的近端都保留它们的条件；LMC 的距离，它能从 C<sub>hi</sub> 中去掉至多 20 µas，使每个区间窄同样多（Z22，用在这个球里定标了光度的恒星）；最暗的类星体箱是不是真实的偏移；比 G = 15.5 更亮的星的偏移，麦哲伦云的亮超巨星可以测量它；17 个区间为什么失败，拥挤之外的原因；恒星有多亮，这需要把它们的距离与流量放在一起（Z22）。

## 10. Dialogue with research · 与研究的对话

**D1 · DR4's own zero point (the DR4 astrometry documentation, arXiv:2612.03619). Verdict: proved.** The Gaia team calibrated the tentative bias b from quasars, the LMC and resolved pairs of stars, setting the quasars' mean parallax to zero; after b, the residual offset it implies for the quasars is zero, and our interval for c, −97.9 to +30.4 µas, contains it. The team also lists Proxima's bias-corrected parallax, 768.063 ± 0.012 mas, from an epoch-level analysis; it lies inside our certain interval 767.9378–768.2999 mas. The difference between the two approaches is what each assumes: DR4 sets the quasars' parallax to zero, and our upper bound does not need that; our interval is wider in exchange.

**D1 · DR4 自己的零点（DR4 天体测量文档，arXiv:2612.03619）。结论：证明。** Gaia 团队由类星体、LMC 和可分辨的双星定标暂定偏差 b，把类星体的平均视差设为零；扣除 b 之后，它对类星体意味的剩余偏移为零，而我们对 c 的区间 −97.9 到 +30.4 µas 包含零。团队还列出比邻星由逐历元分析得到的改正后视差 768.063 ± 0.012 mas；它落在我们的确定区间 767.9378–768.2999 mas 之内。两种做法的差别在于各自假定了什么：DR4 把类星体的视差设为零，我们的上界不需要这一点；作为代价，我们的区间更宽。

**D2 · The distance of the Pleiades. Verdict: refuted (for the Hipparcos value, unless the quasars are nearer than 100 kpc or Gaia's bias correction errs by more than 0.020 mas for the members brighter than G = 15.5).** In 1997 and again in 2009 (van Leeuwen 2009) the Hipparcos satellite's parallaxes put the cluster at about 120 pc, ten percent nearer than models of stars of its age and colour predicted. The dispute lasted until radio interferometry measured the parallaxes of a few members directly (Melis et al. 2014, 136.2 pc) and Gaia's earlier releases agreed (Alfonso and García-Varela 2023, 135.74 pc from DR3). From the 1166 DR4 members of section 3, the cluster's mean parallax is certainly 7.3271–7.5061 mas, its mean distance 133.22–136.48 pc (the near end with the quasars' condition). The Hipparcos value lies below the near end, which holds unless the quasars are nearer than 100 kpc: refuted, with that condition. The other two lie inside: proved, with the same condition. Both ends also carry the bright-end clause of section 4, since many members are brighter than G = 15.5. The member selection is our choice, but a choice cannot move a mean parallax from 8.3 mas to 7.4: the window of 5–10 mas contains both disputed values, and the depth of the cluster does not enter a mean.

**D2 · 昴星团的距离。结论：证伪（对依巴谷的值，除非类星体比 100 kpc 更近，或者对比 G = 15.5 更亮的成员，Gaia 的偏差改正误差超过 0.020 mas）。** 1997 年以及 2009 年（van Leeuwen 2009），依巴谷卫星的视差把这个星团放在约 120 pc，比按其年龄与颜色的恒星模型所预言的近百分之十。争议持续到射电干涉直接测量了几个成员的视差（Melis 等 2014，136.2 pc），而 Gaia 先前的数据发布也与之相符（Alfonso 与 García-Varela 2023，由 DR3 得到 135.74 pc）。由第 3 节的 1166 个 DR4 成员，星团的平均视差确定为 7.3271–7.5061 mas，平均距离 133.22–136.48 pc（近端附带类星体的条件）。依巴谷的值低于近端，而近端除非类星体比 100 kpc 更近才成立：证伪，附带这一条件。另外两个在区间内：证明，附带同一条件。两端还都带着第 4 节亮端的出口，因为许多成员比 G = 15.5 亮。成员的选取是我们的选择，但选择不能把平均视差从 8.3 mas 移到 7.4：5–10 mas 的窗口包含两个争议的值，星团的纵深也不进入平均值。

## 11. Exploration · 探索

Reported only; nothing here enters the ledger.

只报告；这里的东西都不进入账本。

**X0 · How many in the whole catalogue?** Each source had the same chance, 1.59 × 10⁻⁴, of being in the sample, so the counts scale by its inverse: about 1.25 × 10⁸ sources of DR4 with a certainly finite distance, 3.3 × 10⁷ within a factor 2 and 1.2 × 10⁶ within 10 %. These are estimates: sources in one patch of sky are neighbours and not independent, and a whole-catalogue count cannot finish within the archive's one-minute limit for anonymous jobs.

**X0 · 整个星表中有多少？** 每个源进入样本的机会都是 1.59 × 10⁻⁴，所以计数按其倒数放大：DR4 中约 1.25 × 10⁸ 个源的距离确定为有限，3.3 × 10⁷ 个在 2 倍以内，1.2 × 10⁶ 个在 10 % 以内。这些是估计：同一块天空中的源是邻居，并不独立；而全星表的计数在档案馆对匿名作业的一分钟限制之内完成不了。

**X1 · What does the caution cost?** The same sample with less caution:

**X1 · 谨慎的代价是多少？** 同一个样本，少一些谨慎：

| k | δ<sub>c</sub>, q<sub>max</sub> | finite · 有限 | below zero · 零之下 | within 10 % · 10 % 以内 | 10 % radius, G 15–16 · 10 % 半径 |
|---|---|---|---|---|---|
| 5 | 0.020, 0.010 mas | 19 878 | 17 | 189 | 156 pc |
| 3 | 0.020, 0.010 mas | 31 860 | 143 | 355 | 229 pc |
| 3 | 0, 0 | 33 268 | 148 | 525 | 260 pc |
| 1 | 0, 0 | 91 025 | 5 018 | 1 766 | 559 pc |

Going from our rule to k = 3 without floors gains a factor 1.7 in the radius and costs nine times as many impossible intervals. At k = 1, for every eighteen intervals wholly above zero one lies wholly below. Geometry itself measures what the caution buys.

从我们的规则改为 k = 3 且不要下限，半径增加 1.7 倍，不可能的区间却多了九倍。k = 1 时，每十八个整个在零之上的区间，就有一个整个在零之下。谨慎换来了什么，由几何自己来量。

**X2 · Does the quasar offset change across the sky?** In ten bins of sin β (β the ecliptic latitude, which sets how often Gaia scanned a direction), the quasars' mean ϖ − b ranges from −1.3 to +1.2 µas, every bin consistent with every other within 5s: b has removed the scanning pattern to this level. The planned test against colour could not be made, since DR4's quasars are all six-parameter solutions, whose colour is fitted rather than measured.

**X2 · 类星体的偏移在天空上变化吗？** 在 sin β 的十个箱中（β 为黄纬，它决定 Gaia 扫描一个方向的频繁程度），类星体的平均 ϖ − b 从 −1.3 到 +1.2 µas，各箱之间在 5s 以内都一致：b 已经把扫描样式去除到这个水平。原定的颜色检验做不了，因为 DR4 的类星体全是六参数解，它们的颜色是拟合出来的，而不是测得的。

## 12. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

Kinds of input: **M** mathematics, **O** observation, **L** a laboratory law, **DER** a certain entry of the ledger, **E** extrapolation, **H** hypothesis. Each certain entry has a Lean 4 module that checks its logical structure, that every premise is needed, and that no E or H premise is. Where an assumption is needed but not earned (the quasars' distance; the Earth's orbit in 2014–2020; that no more than 17 intervals fail on the positive side; that Gaia's b is right within δ<sub>c</sub> for stars brighter than G = 15.5), it appears as a disjunct of the conclusion, "or … fails". The numbers are bound to `results/lean.json` and checked by the tests.

输入的类别：**M** 数学，**O** 观测，**L** 实验室定律，**DER** 账本中的确定条目，**E** 外推，**H** 假设。每个确定条目都有一个 Lean 4 模块，检查它的逻辑结构、每个前提都是必需的，以及不需要任何 E 或 H 前提。需要但没有挣得的假设（类星体的距离；2014–2020 年地球的轨道；在正侧失败的区间不多于 17 个；对比 G = 15.5 更亮的星，Gaia 的 b 在 δ<sub>c</sub> 以内正确），作为结论的析取支出现："……或者……不成立"。数值绑定到 `results/lean.json`，由测试核对。

| Entry · 条目 | Kind · 种类 | Section · 章节 | Lean |
|---|---|---|---|
| `z21.offset_upper` | certain · 确定 (O, M) | 5 | [OffsetUpper.lean](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/ledger/OffsetUpper.lean) |
| `z21.offset_lower` | certain · 确定 (O, M; quasars' distance as a disjunct) | 5 | [OffsetLower.lean](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/ledger/OffsetLower.lean) |
| `z21.quasar_parallax` | inference frontier · 推理边界 (DER; E) | 5 | — |
| `z21.finite_distances` | certain · 确定 (O, DER, M) | 6 | [FiniteDistances.lean](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/ledger/FiniteDistances.lean) |
| `z21.sample_counts` | certain · 确定 (O, DER, M) | 6 | [SampleCounts.lean](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/ledger/SampleCounts.lean) |
| `z21.sphere` | measurement frontier · 测量边界 (DER) | 7 | — |
| `z21.proxima` | certain · 确定 (O, DER, M) | 8 | [Proxima.lean](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/ledger/Proxima.lean) |
| `z21.dlg_dr4_bias` | dialogue: proved · 对话：证明 | 10 | — |
| `z21.dlg_pleiades` | dialogue: refuted · 对话：证伪 | 10 | — |

### 12.1 The argument spine in Lean · Lean 中的论证主线

The ledger modules above check each entry's premises and their kinds. The chain of sections 2 and 5–8 is also written out in [`spine/Spine/Z21.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z21.lean), in Lean 4 with its mathematics library, Mathlib, as for Z11–Z14. The interval arithmetic of `run.py` is not redone in Lean: its results enter as named hypotheses, and the test (`tests/test_spine.py`) checks that the formulas Lean reasons about are the ones `run.py` computes with, on the study's numbers for the nearest star.

上面的账本模块检查每个条目的前提及其类别。第 2 节与第 5–8 节的推理链还写在 [`spine/Spine/Z21.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z21.lean) 中，用 Lean 4 及其数学库 Mathlib，与 Z11–Z14 一样。`run.py` 的区间算术不在 Lean 中重做：它的结果作为有名字的假设进入；测试（`tests/test_spine.py`）在研究对最近恒星的数值上核对 Lean 所推理的公式就是 `run.py` 计算时用的公式。

**Proved in Lean.** A point at a positive distance, seen from a positive baseline, has a positive parallax (`parallax_pos`), so an interval of true parallax wholly below zero cannot hold (`no_certain_negative`). A weighted mean of non-negative values is non-negative (`weighted_mean_nonneg`); so a population's mean Z = c + P + e with P ≥ 0 and |e| ≤ E gives c ≤ Z + E (`offset_le`), while c ≥ Z − E − q needs P ≤ q (`offset_ge`). A measured parallax x = p + b + c + err with C<sub>lo</sub> ≤ c ≤ C<sub>hi</sub> and |err| ≤ ε puts p in [x − b − C<sub>hi</sub> − ε, x − b − C<sub>lo</sub> + ε] (`true_parallax_bounds`). A true parallax in [lo, hi] with lo > 0 puts d = A/p in [A/hi, A/lo] (`distance_bounds`), and hi ≤ R lo makes the far end at most R times the near end (`within_ratio`). An interval of width W centred on 1/D satisfies the tolerance R exactly out to D = 2(R − 1)/((R + 1)W) (`sphere_radius`) and stays above zero out to 2/W (`finite_radius`). The final theorem `sphere` chains these for one source.

**在 Lean 中证明了的。** 从正的基线看，正距离上的点视差为正（`parallax_pos`），所以整个在零之下的真视差区间不可能成立（`no_certain_negative`）。非负值的加权平均非负（`weighted_mean_nonneg`）；所以一个族群的平均值 Z = c + P + e，P ≥ 0，|e| ≤ E，给出 c ≤ Z + E（`offset_le`），而 c ≥ Z − E − q 需要 P ≤ q（`offset_ge`）。测得视差 x = p + b + c + err，C<sub>lo</sub> ≤ c ≤ C<sub>hi</sub>，|err| ≤ ε，就把 p 放进 [x − b − C<sub>hi</sub> − ε, x − b − C<sub>lo</sub> + ε]（`true_parallax_bounds`）。真视差在 [lo, hi] 中且 lo > 0，就把 d = A/p 放进 [A/hi, A/lo]（`distance_bounds`），而 hi ≤ R lo 使远端至多是近端的 R 倍（`within_ratio`）。以 1/D 为中心、宽度为 W 的区间，恰好在 D = 2(R − 1)/((R + 1)W) 以内满足容差 R（`sphere_radius`），在 2/W 以内保持在零之上（`finite_radius`）。最终定理 `sphere` 为一个源把这些串起来。

**What the final theorem still needs.** `sphere` has these hypotheses, and no others:
- `A`, `d`, `p`, `x`, `b`, `c`, `err`, `ε`, `Clo`, `Chi`, `R`: the baseline, the distance, the true parallax, the measured parallax and Gaia's bias, the offset and the error, the error bound, the offset's bounds and the tolerance.
- `hA`: the baseline is positive.
- `hp`: d = A/p, the geometry of section 2.
- `hx`: x = p + b + c + err, the measured parallax is the true one plus Gaia's bias, the offset and an error (the instrument trusted, section 3).
- `herr`: |err| ≤ ε, the error bound 5uσ + δ<sub>c</sub> (for stars brighter than G = 15.5 this includes the bright-end clause of section 4).
- `hClo`: C<sub>lo</sub> ≤ c (DER `z21.offset_lower`, which needs the quasars far: `z21.quasar_parallax`).
- `hChi`: c ≤ C<sub>hi</sub> (DER `z21.offset_upper`).
- `hlo`: the measured margin x − b − C<sub>hi</sub> − ε > 0 (a number in the results).
- `hRtol`: the measured tolerance x − b − C<sub>lo</sub> + ε ≤ R (x − b − C<sub>hi</sub> − ε) (a number in the results).

Then d lies in [A/(x − b − C<sub>lo</sub> + ε), A/(x − b − C<sub>hi</sub> − ε)] and is known within the factor R. No hypothesis gives a distance; 1.3015–1.3022 pc and the counts come from evaluating these formulas at the study's numbers, which the ledger modules check.

**最终定理还需要什么。** `sphere` 有下面这些假设，没有别的：
- `A`、`d`、`p`、`x`、`b`、`c`、`err`、`ε`、`Clo`、`Chi`、`R`：基线、距离、真视差、测得视差与 Gaia 的偏差、偏移与误差、误差界、偏移的界限与容差。
- `hA`：基线为正。
- `hp`：d = A/p，第 2 节的几何。
- `hx`：x = p + b + c + err，测得视差是真视差加上 Gaia 的偏差、偏移与误差（信任仪器，第 3 节）。
- `herr`：|err| ≤ ε，误差界 5uσ + δ<sub>c</sub>（对比 G = 15.5 更亮的星，这里包含第 4 节亮端的出口）。
- `hClo`：C<sub>lo</sub> ≤ c（DER `z21.offset_lower`，它需要类星体很远：`z21.quasar_parallax`）。
- `hChi`：c ≤ C<sub>hi</sub>（DER `z21.offset_upper`）。
- `hlo`：测得的余量 x − b − C<sub>hi</sub> − ε > 0（结果中的一个数）。
- `hRtol`：测得的容差 x − b − C<sub>lo</sub> + ε ≤ R (x − b − C<sub>hi</sub> − ε)（结果中的一个数）。

于是 d 落在 [A/(x − b − C<sub>lo</sub> + ε), A/(x − b − C<sub>hi</sub> − ε)] 中，并在 R 倍以内已知。没有哪个假设给出距离；1.3015–1.3022 pc 与各个计数，是在研究的数值上计算这些公式得到的，由账本模块核对。

## 13. The data of this chapter, open to explore · 本章的数据，公开供你探索

<!-- datasets:begin -->

The tables this chapter computed are published as an open dataset: **[oopus/astrolab-z21-sphere-of-geometric-distances](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances)**. Each can be previewed and downloaded there (Parquet and CSV), with the same description as below. The raw upstream files are not redistributed; the dataset's `provenance.csv` lists every request with its sha256.

本章算出的表公开为一个数据集：**[oopus/astrolab-z21-sphere-of-geometric-distances](https://huggingface.co/datasets/oopus/astrolab-z21-sphere-of-geometric-distances)**。每张表都可以在那里预览和下载（Parquet 与 CSV），说明与下面相同。上游原始文件不再分发；数据集中的 `provenance.csv` 列出每个请求及其 sha256。

### `offset_bins` · The parallax offset left after Gaia's bias correction, per magnitude bin, for quasars and the LMC · Gaia 偏差改正之后剩下的视差偏移，按星等箱，类星体与大麦哲伦云

One row per population, solution type and half-magnitude G bin with at least 1000 sources: the weighted mean of parallax − tentative_parallax_bias, the bin's unit-weight error u and the standard error s inflated by u, and the bin's 5s interval. The largest hi_uas over all rows is C<sub>hi</sub> (z21.offset_upper, certain); the smallest lo_uas of the quasar rows minus 10 µas is C<sub>lo</sub> (z21.offset_lower, unless the quasars are nearer). Figure 2 of the article. Used in sections 4 and 5 (Figure 2); 30 rows. Licence: Derived from Gaia data, which ESA distributes under CC BY-NC 3.0 IGO: these tables are shared under the same CC BY-NC 3.0 IGO terms (non-commercial, credit ESA/Gaia/DPAC and this study).

每个族群、解类型与半星等 G 箱一行（至少 1000 个源）：parallax − tentative_parallax_bias 的加权平均、该箱的单位权误差 u、用 u 放大的标准误差 s，以及该箱的 5s 区间。所有行中最大的 hi_uas 就是 C<sub>hi</sub>（z21.offset_upper，确定）；类星体各行中最小的 lo_uas 减去 10 µas 就是 C<sub>lo</sub>（z21.offset_lower，除非类星体更近）。文章图 2。用于第 4、5 节（图 2）；共 30 行。许可：由 Gaia 数据导出，ESA 以 CC BY-NC 3.0 IGO 发布 Gaia 数据：这些表按同样的 CC BY-NC 3.0 IGO 条款共享（非商业，注明 ESA/Gaia/DPAC 与本研究）。

**Source · 来源.** [Gaia DR4 (ESA/Gaia/DPAC), tables gaiadr4.gaia_source and gaiadr4.gaia_crf4, queried through the Gaia archive TAP service](https://gea.esac.esa.int/archive/) · Gaia DR4（ESA/Gaia/DPAC），gaiadr4.gaia_source 与 gaiadr4.gaia_crf4 两张表，经 Gaia 档案馆 TAP 服务查询

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Quasars: gaiadr4.gaia_crf4 joined to gaia_source on source_id, aggregated on the server in 48 source_id ranges (HEALPix level-1 cells; a range the archive stopped at 60 s was split in two). Kept: astrometric_params 31 or 95, ruwe < 1.4, tentative_parallax_bias not null, 14.0 ≤ G < 21.5. Two variants: rows with in<sub>crf4</sub> true, and all rows of the table; the wider bound is used.
2. LMC: eight 0.3° cones 3.5° from (80.894°, −69.756°) at position angles 0°–315°, stars with proper motion within 1.0 mas/yr of (1.85, 0.30) mas/yr and 13.0 ≤ G < 20.5, same quality cuts. Used for the upper bound only (their true parallax, about 0.02 mas, is ≥ 0 whatever it is).
3. Per bin, sums n, Σw, Σwx, Σwx² with w = 1/σ² and x = parallax − b; z = Σwx/Σw, u² = (Σwx² − (Σwx)²/Σw)/(n − 1), s = u/√Σw; lo, hi = z ∓ 5s.

<!-- -->

1. 类星体：gaiadr4.gaia_crf4 按 source_id 连接 gaia_source，在服务器上按 48 个 source_id 区间（HEALPix 第 1 层的格；档案馆在 60 秒处中止的区间分成两半）聚合。保留：astrometric_params 为 31 或 95，ruwe < 1.4，tentative_parallax_bias 非空，14.0 ≤ G < 21.5。两个变体：in<sub>crf4</sub> 为真的行，以及表中所有行；取较宽的界限。
2. 大麦哲伦云：距 (80.894°, −69.756°) 3.5°、方位角 0°–315° 的八个 0.3° 天区，自行在 (1.85, 0.30) mas/yr 的 1.0 mas/yr 以内、13.0 ≤ G < 20.5 的恒星，同样的质量筛选。只用于上限（不论它们的真视差是多少，大约 0.02 mas，总是 ≥ 0）。
3. 每箱求和 n、Σw、Σwx、Σwx²，w = 1/σ²，x = parallax − b；z = Σwx/Σw，u² = (Σwx² − (Σwx)²/Σw)/(n − 1)，s = u/√Σw；lo、hi = z ∓ 5s。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `population` | — | quasars_in_crf4, quasars_all_rows or lmc. | quasars_in_crf4、quasars_all_rows 或 lmc。 | 3 distinct; most common: quasars_in_crf4 (10), quasars_all_rows (10), lmc (10) |
| `solution` | — | 5p (astrometric_params 31), 6p (95), or 5p+6p for the LMC. | 5p（astrometric_params 31）、6p（95），LMC 为 5p+6p。 | 2 distinct; most common: 6p (20), 5p+6p (10) |
| `g_lo` | mag | Lower edge of the G bin. | G 箱的下边。 | 15.5 … 18.5 … 21 |
| `g_hi` | mag | Upper edge of the G bin. | G 箱的上边。 | 16 … 19 … 21.5 |
| `n` | — | Sources in the bin. | 箱中的源数。 | 1119 … 47944 … 1.61522e+06 |
| `z_uas` | µas | Weighted mean of parallax − b. Ours. | parallax − b 的加权平均。我们的。 | -47.1233 … 2.726 … 25.734 |
| `u` | — | Unit-weight error: how much the bin's scatter exceeds the stated errors. Ours. | 单位权误差：箱内弥散超过给定误差的倍数。我们的。 | 1.05579 … 1.10883 … 1.90416 |
| `s_uas` | µas | Standard error of z_uas, inflated by u. Ours. | z_uas 的标准误差，用 u 放大。我们的。 | 0.387488 … 0.70753 … 8.13926 |
| `lo_uas` | µas | z − 5s. Ours. | z − 5s。我们的。 | -87.8196 … 0.586044 … 21.0919 |
| `hi_uas` | µas | z + 5s. Ours. | z + 5s。我们的。 | -6.42701 … 5.51716 … 30.3761 |

</details>

### `sample_intervals` · A random subset of the sample, with each source's certain parallax and distance interval · 样本的一个随机子集，以及每个源的确定视差与距离区间

One row per sample source in the first 40 of the 2000 cells drawn (5918 sources, a random subset of the sample): the measured parallax, its error and Gaia's tentative bias, the source's certain interval of true parallax, the distance interval it gives, and whether the distance is finite, within a factor 2 or within 10 %. Used in sections 6 and 7; 5918 rows. Licence: Derived from Gaia data, which ESA distributes under CC BY-NC 3.0 IGO: these tables are shared under the same CC BY-NC 3.0 IGO terms (non-commercial, credit ESA/Gaia/DPAC and this study).

抽到的 2000 个天区中前 40 个天区里的每个样本源一行（5918 个源，样本的一个随机子集）：测得的视差、误差与 Gaia 的暂定偏差、该源真视差的确定区间、由它得到的距离区间，以及距离是否有限、是否在 2 倍或 10 % 以内。用于第 6、7 节；共 5918 行。许可：由 Gaia 数据导出，ESA 以 CC BY-NC 3.0 IGO 发布 Gaia 数据：这些表按同样的 CC BY-NC 3.0 IGO 条款共享（非商业，注明 ESA/Gaia/DPAC 与本研究）。

**Source · 来源.** [Gaia DR4 (ESA/Gaia/DPAC), tables gaiadr4.gaia_source and gaiadr4.gaia_crf4, queried through the Gaia archive TAP service](https://gea.esac.esa.int/archive/) · Gaia DR4（ESA/Gaia/DPAC），gaiadr4.gaia_source 与 gaiadr4.gaia_crf4 两张表，经 Gaia 档案馆 TAP 服务查询

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Sample (README 4.9, amendment 1): every gaiadr4.gaia_source row in 2000 HEALPix level-10 cells (nested) drawn uniformly without replacement with seed 21, fetched by source_id range (source_id // 2^39 is the level-10 cell), with astrometric_params 31 (five-parameter) or 95 (six-parameter) and ruwe < 1.4; 260 141 sources, 1.59 × 10⁻⁴ of the catalogue's cells.
2. Per source (README 4.3): lo = parallax − b − C<sub>hi</sub> − 5 u σ − δ<sub>c</sub> and hi = parallax − b − C<sub>lo</sub> + 5 u σ + δ<sub>c</sub>, with b = tentative_parallax_bias (when b is null: b = 0 and δ<sub>c</sub> + max|b| of the sample), u the error inflation (the largest unit-weight error over the quasar and LMC bins, at least 1.5), δ<sub>c</sub> = 0.020 mas. C<sub>lo</sub> holds only if the quasars are farther than 100 kpc on average (z21.quasar_parallax).
3. d_lo_pc = 1000/plx_hi and d_hi_pc = 1000/plx_lo (empty when that end is not positive).

<!-- -->

1. 样本（README 4.9，修订 1）：以种子 21 无放回均匀抽取的 2000 个 HEALPix 第 10 层天区（nested）中的每一行 gaiadr4.gaia_source，按 source_id 区间取得（source_id // 2^39 即第 10 层天区），astrometric_params 为 31（五参数）或 95（六参数），ruwe < 1.4；共 260 141 个源，占星表天区的 1.59 × 10⁻⁴。
2. 每个源（README 4.3）：lo = parallax − b − C<sub>hi</sub> − 5uσ − δ<sub>c</sub>，hi = parallax − b − C<sub>lo</sub> + 5uσ + δ<sub>c</sub>，其中 b = tentative_parallax_bias（b 为空时取 b = 0，并用 δ<sub>c</sub> 加样本中最大的 |b|），u 为误差放大因子（类星体与 LMC 各箱中最大的单位权误差，至少 1.5），δ<sub>c</sub> = 0.020 mas。C<sub>lo</sub> 只在类星体平均比 100 kpc 更远时成立（z21.quasar_parallax）。
3. d_lo_pc = 1000/plx_hi，d_hi_pc = 1000/plx_lo（该端不为正时为空）。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `source_id` | — | Gaia DR4 source_id. | Gaia DR4 的 source_id。 | 4.69079e+16 … 5.95824e+18 … 6.55738e+18 |
| `g` | mag | G magnitude. Observation. | G 星等。观测。 | 9.121 … 19.781 … 21.64 |
| `ap` | — | astrometric_params: 31 five-parameter, 95 six-parameter. | astrometric_params：31 为五参数，95 为六参数。 | 95 … 95 … 95 |
| `plx` | mas | Parallax. Observation (Gaia's fit). | 视差。观测（Gaia 的拟合）。 | -23.1473 … 0.2406 … 13.3503 |
| `eplx` | mas | Its stated error σ. Observation. | 给定的误差 σ。观测。 | 0.0048 … 0.3151 … 15.9453 |
| `tpb` | mas | tentative_parallax_bias b (empty if null). Gaia's model. | tentative_parallax_bias b（为空即没有）。Gaia 的模型。 | -0.0772 … -0.0336 … -0.0058 |
| `ruwe` | — | Renormalised unit weight error. Observation. | 重归一化单位权误差。观测。 | 0.497 … 1.009 … 1.396 |
| `l` | ° | Galactic longitude. | 银经。 | 26.861 … 351.577 … 351.652 |
| `b` | ° | Galactic latitude. | 银纬。 | -68.673 … -5.912 … 61.835 |
| `plx_lo` | mas | Lower end of the certain true parallax. Ours. | 确定真视差的下端。我们的。 | -161.037 … -2.75245 … 12.6856 |
| `plx_hi` | mas | Upper end. Ours. | 上端。我们的。 | 0.3197 … 3.37645 … 142.756 |
| `d_lo_pc` | pc | Near end of the distance. Ours. | 距离的近端。我们的。 | 7.00496 … 296.169 … 3127.93 |
| `d_hi_pc` | pc | Far end of the distance. Ours. | 距离的远端。我们的。 | 78.8295 … 2452.22 … 1.42857e+06 |
| `finite` | — | plx_lo > 0. | plx_lo > 0。 | 2 distinct; most common: False (5520), True (398) |
| `within_2` | — | plx_hi ≤ 2 plx_lo. | plx_hi ≤ 2 plx_lo。 | 2 distinct; most common: False (5801), True (117) |
| `within_1_1` | — | plx_hi ≤ 1.1 plx_lo. | plx_hi ≤ 1.1 plx_lo。 | 2 distinct; most common: False (5916), True (2) |

</details>

### `sphere_by_magnitude` · Radius of the certainty sphere by G magnitude · 确定性球的半径随 G 星等的变化

One row per one-magnitude G bin of the sample (at least 20 sources): the median width W of the sources' parallax intervals, and the distances out to which a source with that width, centred on its true parallax, has a finite distance (2/W), one certain within a factor 2 and one within 10 %. Figure 3 of the article; z21.sphere states four of these values. Used in section 7 (Figure 3); 13 rows. Licence: Derived from Gaia data, which ESA distributes under CC BY-NC 3.0 IGO: these tables are shared under the same CC BY-NC 3.0 IGO terms (non-commercial, credit ESA/Gaia/DPAC and this study).

样本中每个一星等宽的 G 箱一行（至少 20 个源）：源视差区间宽度的中位值 W，以及区间以真视差为中心、宽度为 W 的源在多远以内有有限距离（2/W）、2 倍以内确定的距离、10 % 以内确定的距离。文章图 3；z21.sphere 陈述其中四个值。用于第 7 节（图 3）；共 13 行。许可：由 Gaia 数据导出，ESA 以 CC BY-NC 3.0 IGO 发布 Gaia 数据：这些表按同样的 CC BY-NC 3.0 IGO 条款共享（非商业，注明 ESA/Gaia/DPAC 与本研究）。

**Source · 来源.** [Gaia DR4 (ESA/Gaia/DPAC), tables gaiadr4.gaia_source and gaiadr4.gaia_crf4, queried through the Gaia archive TAP service](https://gea.esac.esa.int/archive/) · Gaia DR4（ESA/Gaia/DPAC），gaiadr4.gaia_source 与 gaiadr4.gaia_crf4 两张表，经 Gaia 档案馆 TAP 服务查询

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Sample (README 4.9, amendment 1): every gaiadr4.gaia_source row in 2000 HEALPix level-10 cells (nested) drawn uniformly without replacement with seed 21, fetched by source_id range (source_id // 2^39 is the level-10 cell), with astrometric_params 31 (five-parameter) or 95 (six-parameter) and ruwe < 1.4; 260 141 sources, 1.59 × 10⁻⁴ of the catalogue's cells.
2. Per source (README 4.3): lo = parallax − b − C<sub>hi</sub> − 5 u σ − δ<sub>c</sub> and hi = parallax − b − C<sub>lo</sub> + 5 u σ + δ<sub>c</sub>, with b = tentative_parallax_bias (when b is null: b = 0 and δ<sub>c</sub> + max|b| of the sample), u the error inflation (the largest unit-weight error over the quasar and LMC bins, at least 1.5), δ<sub>c</sub> = 0.020 mas. C<sub>lo</sub> holds only if the quasars are farther than 100 kpc on average (z21.quasar_parallax).
3. D<sub>R</sub> = 2(R − 1)/((R + 1) W) kpc for W in mas (Spine Z21.sphere_radius); D_∞ = 2/W.

<!-- -->

1. 样本（README 4.9，修订 1）：以种子 21 无放回均匀抽取的 2000 个 HEALPix 第 10 层天区（nested）中的每一行 gaiadr4.gaia_source，按 source_id 区间取得（source_id // 2^39 即第 10 层天区），astrometric_params 为 31（五参数）或 95（六参数），ruwe < 1.4；共 260 141 个源，占星表天区的 1.59 × 10⁻⁴。
2. 每个源（README 4.3）：lo = parallax − b − C<sub>hi</sub> − 5uσ − δ<sub>c</sub>，hi = parallax − b − C<sub>lo</sub> + 5uσ + δ<sub>c</sub>，其中 b = tentative_parallax_bias（b 为空时取 b = 0，并用 δ<sub>c</sub> 加样本中最大的 |b|），u 为误差放大因子（类星体与 LMC 各箱中最大的单位权误差，至少 1.5），δ<sub>c</sub> = 0.020 mas。C<sub>lo</sub> 只在类星体平均比 100 kpc 更远时成立（z21.quasar_parallax）。
3. D<sub>R</sub> = 2(R − 1)/((R + 1) W) kpc，W 以 mas 计（Spine Z21.sphere_radius）；D_∞ = 2/W。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `g_lo` | mag | Lower edge of the G bin. | G 箱的下边。 | 8 … 14 … 20 |
| `g_hi` | mag | Upper edge. | 上边。 | 9 … 15 … 21 |
| `n` | — | Sample sources in the bin. | 箱中的样本源数。 | 26 … 2569 … 104137 |
| `w_med_mas` | mas | Median interval width plx_hi − plx_lo. Ours. | 区间宽度 plx_hi − plx_lo 的中位值。我们的。 | 0.301738 … 0.443495 … 13.0525 |
| `d_finite_pc` | pc | 2000/W: finite out to here. Ours. | 2000/W：在此以内距离有限。我们的。 | 153.227 … 4509.64 … 6628.26 |
| `d_within_2_pc` | pc | Within a factor 2 out to here. Ours. | 在此以内距离在 2 倍以内确定。我们的。 | 51.0756 … 1503.21 … 2209.42 |
| `d_within_1_1_pc` | pc | Within 10 % out to here. Ours. | 在此以内距离在 10 % 以内确定。我们的。 | 7.29652 … 214.745 … 315.631 |

</details>

### `sky_radius_g15` · The 10 % radius over the sky at G = 15–16 · G = 15–16 时 10 % 半径在天空上的分布

One row per HEALPix cell (nside 4, nested, Galactic): the number of G = 15–16 sample sources in the cell and the median of their 10 % radius 2(1.1 − 1)/((1.1 + 1) W) (empty with fewer than 5 sources). Figure 4 of the article. Used in section 7 (Figure 4); 192 rows. Licence: Derived from Gaia data, which ESA distributes under CC BY-NC 3.0 IGO: these tables are shared under the same CC BY-NC 3.0 IGO terms (non-commercial, credit ESA/Gaia/DPAC and this study).

每个 HEALPix 格一行（nside 4，嵌套编号，银道坐标）：格中 G = 15–16 的样本源数，以及它们 10 % 半径 2(1.1 − 1)/((1.1 + 1) W) 的中位值（少于 5 个源时为空）。文章图 4。用于第 7 节（图 4）；共 192 行。许可：由 Gaia 数据导出，ESA 以 CC BY-NC 3.0 IGO 发布 Gaia 数据：这些表按同样的 CC BY-NC 3.0 IGO 条款共享（非商业，注明 ESA/Gaia/DPAC 与本研究）。

**Source · 来源.** [Gaia DR4 (ESA/Gaia/DPAC), tables gaiadr4.gaia_source and gaiadr4.gaia_crf4, queried through the Gaia archive TAP service](https://gea.esac.esa.int/archive/) · Gaia DR4（ESA/Gaia/DPAC），gaiadr4.gaia_source 与 gaiadr4.gaia_crf4 两张表，经 Gaia 档案馆 TAP 服务查询

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Sample (README 4.9, amendment 1): every gaiadr4.gaia_source row in 2000 HEALPix level-10 cells (nested) drawn uniformly without replacement with seed 21, fetched by source_id range (source_id // 2^39 is the level-10 cell), with astrometric_params 31 (five-parameter) or 95 (six-parameter) and ruwe < 1.4; 260 141 sources, 1.59 × 10⁻⁴ of the catalogue's cells.
2. Per source (README 4.3): lo = parallax − b − C<sub>hi</sub> − 5 u σ − δ<sub>c</sub> and hi = parallax − b − C<sub>lo</sub> + 5 u σ + δ<sub>c</sub>, with b = tentative_parallax_bias (when b is null: b = 0 and δ<sub>c</sub> + max|b| of the sample), u the error inflation (the largest unit-weight error over the quasar and LMC bins, at least 1.5), δ<sub>c</sub> = 0.020 mas. C<sub>lo</sub> holds only if the quasars are farther than 100 kpc on average (z21.quasar_parallax).

<!-- -->

1. 样本（README 4.9，修订 1）：以种子 21 无放回均匀抽取的 2000 个 HEALPix 第 10 层天区（nested）中的每一行 gaiadr4.gaia_source，按 source_id 区间取得（source_id // 2^39 即第 10 层天区），astrometric_params 为 31（五参数）或 95（六参数），ruwe < 1.4；共 260 141 个源，占星表天区的 1.59 × 10⁻⁴。
2. 每个源（README 4.3）：lo = parallax − b − C<sub>hi</sub> − 5uσ − δ<sub>c</sub>，hi = parallax − b − C<sub>lo</sub> + 5uσ + δ<sub>c</sub>，其中 b = tentative_parallax_bias（b 为空时取 b = 0，并用 δ<sub>c</sub> 加样本中最大的 |b|），u 为误差放大因子（类星体与 LMC 各箱中最大的单位权误差，至少 1.5），δ<sub>c</sub> = 0.020 mas。C<sub>lo</sub> 只在类星体平均比 100 kpc 更远时成立（z21.quasar_parallax）。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `healpix_nested_nside4` | — | HEALPix cell index, Galactic frame. | HEALPix 格的编号，银道坐标系。 | 0 … 95.5 … 191 |
| `l_deg` | ° | Galactic longitude of the cell centre. | 格中心的银经。 | 0 … 174.375 … 348.75 |
| `b_deg` | ° | Galactic latitude of the cell centre. | 格中心的银纬。 | -78.2841 … 0 … 78.2841 |
| `n` | — | G = 15–16 sample sources in the cell. | 格中 G = 15–16 的样本源数。 | 1 … 12 … 415 |
| `d_within_1_1_pc` | pc | Median 10 % radius. Ours. | 10 % 半径的中位值。我们的。 | 122.337 … 152.278 … 205.794 |

</details>

### `named_distances` · Proxima Centauri and the Pleiades: certain distances and the published values they were compared with · 比邻星与昴星团：确定的距离，以及与之对照的已发表值

One row per comparison: the object's certain parallax and distance interval (Proxima: one source; Pleiades: the mean of the selected members) and a published distance, with whether it lies inside. Used in sections 8 and 10; 4 rows. Licence: Derived from Gaia data, which ESA distributes under CC BY-NC 3.0 IGO: these tables are shared under the same CC BY-NC 3.0 IGO terms (non-commercial, credit ESA/Gaia/DPAC and this study).

每个对照一行：天体的确定视差与距离区间（比邻星：一个源；昴星团：选出的成员的平均），以及一个已发表的距离，和它是否落在区间内。用于第 8、10 节；共 4 行。许可：由 Gaia 数据导出，ESA 以 CC BY-NC 3.0 IGO 发布 Gaia 数据：这些表按同样的 CC BY-NC 3.0 IGO 条款共享（非商业，注明 ESA/Gaia/DPAC 与本研究）。

**Source · 来源.** [Gaia DR4 (ESA/Gaia/DPAC), tables gaiadr4.gaia_source and gaiadr4.gaia_crf4, queried through the Gaia archive TAP service](https://gea.esac.esa.int/archive/); [Published distances quoted for the dialogue, not recomputed: Proxima Centauri's DR4 parallax (arXiv:2612.03619, Table 1) and the Pleiades' distance from Hipparcos (van Leeuwen 2009), VLBI (Melis et al. 2014) and Gaia (Alfonso & García-Varela 2023)](https://arxiv.org/abs/2612.03619) · Gaia DR4（ESA/Gaia/DPAC），gaiadr4.gaia_source 与 gaiadr4.gaia_crf4 两张表，经 Gaia 档案馆 TAP 服务查询；对话中引用、未复算的已发表距离：比邻星的 DR4 视差（arXiv:2612.03619 表 1）与昴星团的距离：Hipparcos（van Leeuwen 2009）、甚长基线干涉（Melis 等 2014）与 Gaia（Alfonso 与 García-Varela 2023）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Proxima: the gaia_source row with parallax > 500 mas within 0.1° of (217.4289°, −62.6795°), interval as for the sample; light-years from km = pc × 206 264.806 × a (z12.au_km, widened by 2 × 10⁻⁵) and c × 365.25 d.
2. Pleiades: members within 3° of (56.75°, 24.12°), proper motion within 5 mas/yr of (19.9, −45.4), parallax 5–10 mas, the same quality cuts (a choice, so a dialogue); weighted mean of parallax − b ± (5 u s + δ<sub>c</sub>), minus [C<sub>lo</sub>, C<sub>hi</sub>].

<!-- -->

1. 比邻星：(217.4289°, −62.6795°) 0.1° 以内视差 > 500 mas 的 gaia_source 行，区间按样本的做法；光年由 千米 = pc × 206 264.806 × a（z12.au_km，加宽 2 × 10⁻⁵）与 c × 365.25 天得到。
2. 昴星团：(56.75°, 24.12°) 3° 以内、自行在 (19.9, −45.4) 的 5 mas/yr 以内、视差 5–10 mas、同样质量筛选的成员（这是一种选择，所以属于对话）；parallax − b 的加权平均 ± (5us + δ<sub>c</sub>)，再减去 [C<sub>lo</sub>, C<sub>hi</sub>]。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `object` | — | Proxima Centauri or Pleiades (mean). | Proxima Centauri 或 Pleiades (mean)。 | 2 distinct; most common: Pleiades (mean) (3), Proxima Centauri (1) |
| `source_id` | — | Gaia DR4 source_id (Proxima only). | Gaia DR4 的 source_id（只对比邻星）。 | 2 distinct; most common:  (3), 5853498713190525696 (1) |
| `n_members` | — | Sources averaged. | 参与平均的源数。 | 1 … 1166 … 1166 |
| `plx_lo_mas` | mas | Lower end of the certain true parallax. Ours. | 确定真视差的下端。我们的。 | 7.32713 … 7.32713 … 767.938 |
| `plx_hi_mas` | mas | Upper end. Ours. | 上端。我们的。 | 7.50601 … 7.50601 … 768.3 |
| `d_lo_pc` | pc | Near end of the distance. Ours. | 距离的近端。我们的。 | 1.30158 … 133.22 … 133.22 |
| `d_hi_pc` | pc | Far end. Ours. | 远端。我们的。 | 1.30219 … 136.48 … 136.48 |
| `light_years_lo` | yr | Light travel time, near end (Proxima). Ours. | 光行时间，近端（比邻星）。我们的。 | 3.78724 … 3.78724 … 3.78724 |
| `light_years_hi` | yr | Light travel time, far end. Ours. | 光行时间，远端。我们的。 | 4.34267 … 4.34267 … 4.34267 |
| `published` | — | Who published the compared value. | 对照值的发表者。 | 4 distinct; most common: arXiv:2612.03619 (1), van Leeuwen 2009 (Hipparcos new reduction) (A&A 497, 209) (1), Melis et al. 2014 (VLBI) (Science 345, 1029) (1), Alfonso & Garcia-Varela 2023 (Gaia DR3) (A&A 677, A163) (1) |
| `published_pc` | pc | The published distance (Proxima: 1000 / its DR4 parallax). | 发表的距离（比邻星：1000 / 其 DR4 视差）。 | 1.30198 … 127.966 … 136.2 |
| `inside` | — | Whether published_pc lies in [d_lo_pc, d_hi_pc]. | published_pc 是否落在 [d_lo_pc, d_hi_pc] 中。 | 2 distinct; most common: True (3), False (1) |

</details>

<!-- datasets:end -->

## Progress · 研究进展

Changes of result only; how each came about is in the [log](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/log.md).

只记结果的变化；每项变化的来由见[日志](https://github.com/sudoghut/astrolab/blob/main/studies/018-z21-sphere-of-geometric-distances/log.md)。

- 2026-12-30: first results. From Gaia DR4, Z11–Z12 and geometry: the parallax offset after Gaia's correction is at most +30.4 µas (quasars and LMC) and at least −97.9 µas unless the quasars are nearer than 100 kpc; of a random sample of 260 141 sources at least 19 861 are at finite distances (17 failures counted), 5262 within a factor 2 and 172 within 10 %; the nearest star is 1.3015–1.3022 pc away, its light 3.787–4.343 years; the 10 % sphere reaches about 300 pc for bright stars and 156 pc at G = 15–16. The Hipparcos distance of the Pleiades is refuted, unless the quasars are nearer than 100 kpc. After the independent review, the counts, Proxima and the Pleiades verdict also carry the clause that Gaia's bias correction is right within 0.020 mas for stars brighter than G = 15.5, where the offset was not measured.
  2026-12-30：首批结果。由 Gaia DR4、Z11–Z12 与几何：Gaia 改正之后的视差偏移至多 +30.4 µas（类星体与 LMC），并且至少 −97.9 µas，除非类星体比 100 kpc 更近；260 141 个源的随机样本中至少 19 861 个在有限距离上（已计入 17 次失败），5262 个在 2 倍以内，172 个在 10 % 以内；最近的恒星在 1.3015–1.3022 pc 之外，光要走 3.787–4.343 年；10 % 距离球对亮星约 300 pc，G = 15–16 为 156 pc。依巴谷的昴星团距离被证伪（除非类星体比 100 kpc 更近）。独立审稿之后，各个计数、比邻星与昴星团的判定还带上一个出口：对比 G = 15.5 更亮、没有测过偏移的星，Gaia 的偏差改正在 0.020 mas 以内正确。
