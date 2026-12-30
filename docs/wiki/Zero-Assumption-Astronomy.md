# Zero-Assumption Astronomy · 零预设天文学

> Bilingual in one page: each English paragraph is followed by its Chinese counterpart; English is authoritative.
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准。

This is the front page of a handbook that is written as the research is done. The series rebuilds astronomy from the ground up, using only what has been observed, what has been tested in the laboratory, and mathematics, and it marks clearly where that certainty ends. Its framework is study Z00 ([README](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md), [interactive page](https://sudoghut.github.io/astrolab/studies/013-z00-zero-assumption-framework/web/)); the work plan is [design/030](https://github.com/sudoghut/astrolab/blob/main/design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md).

这是一本边研究边写成的手册的首页。本系列从头重建天文学：只用观测到的、在实验室里检验过的东西和数学，并清楚标出这种确定性在哪里结束。它的总纲是研究 Z00（[README](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md)、[交互网页](https://sudoghut.github.io/astrolab/studies/013-z00-zero-assumption-framework/web/)）；工作计划见 [design/030](https://github.com/sudoghut/astrolab/blob/main/design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md)。

Conventions: angles are written in degrees, arcminutes and arcseconds (°, ′, ″), times in hours, minutes and seconds (h, min, s), and every number a chapter derives is shown with its arithmetic. The body text is about the sky and the measurements; how the work was done (rules fixed in advance, amendments, what an independent review found) sits in collapsible **process notes** next to the paragraph it concerns, and in full in each study's README.

约定：角度用度、角分、角秒（°、′、″），时间用小时、分钟、秒（h、min、s）；每章推出的每个数都写出算式。正文讲天空与测量；研究是怎么做的（事先定下的规则、修订、独立审稿的发现）放在相关段落旁可折叠的**过程注**里，完整记录在各研究的 README 中。

## Why "zero-assumption" · 为什么叫"零预设"

Much of current astronomy reaches its most interesting results through models with free parameters, fitted to data at a few standard deviations. Those results may well be right, but they are not certain in the sense used here. This series sets them aside for a while and asks a different question: what can be established without any untested assumption, and how far does that reach?

当前天文学的许多最有意思的结果，是通过带自由参数的模型、在几个标准差的显著性上拟合数据得到的。这些结果很可能是对的，但不是这里所说的"确定"。本系列暂时把它们放在一边，问另一个问题：不用任何未经检验的预设，能确立什么？能走多远？

"Zero-assumption" is not the statistical null hypothesis. An *assumption* here is anything accepted without having been observed or tested: an extrapolation of a law beyond where it was tested, a uniformity principle, or a hypothesised entity or model. Zero-assumption means using nothing untested, not using nothing.

"零预设"不是统计学的零假设（null hypothesis）。这里的"预设"指未经观测或检验就接受的东西：把定律用到检验过的范围之外、均匀性原理，或者假设的实体与模型。零预设的意思是不用未经检验的东西，而不是什么都不用。

## The rules in brief · 规则概要

Every input carries a class: **M** mathematics, **O** a direct observable (angles, arrival times, fluxes, line wavelengths, counts), **L** a law tested in the laboratory or the Solar System, used inside its tested domain, **E** an extrapolation, **H** a hypothesised entity or model. A conclusion is as weak as the weakest input on its chain.

每个输入都带一个类别：**M** 数学，**O** 直接观测（角度、到达时间、流量、谱线波长、计数），**L** 在实验室或太阳系中检验过、并在检验过的适用域内使用的定律，**E** 外推，**H** 假设的实体或模型。一条结论的强弱取决于其依赖链上最弱的输入。

A conclusion is **certain** when it uses only M, O, L and earlier certain conclusions; when it holds at the conservative end, with every number taken at value ± (5σ + a registered systematic floor) and propagated by interval arithmetic (σ is a number's standard uncertainty: its standard deviation, or for a fitted or averaged quantity its standard error, the spread it would show if the measurement were repeated; interval arithmetic means that each input is replaced by its two ends and every result is computed at the combination of ends least favourable to the conclusion, so the result's interval contains every value the inputs allow); when its chain is a Lean module that proves it from those inputs; and when its inputs are fetched through the project's guarded channels and can be rerun.

一条结论**确定**，需要：只用 M、O、L 与前面已确定的结论；在保守端成立，每个数取 值 ± (5σ + 登记过的系统误差下限)，用区间算术传播（σ 是一个数的标准不确定度：它的标准差，对拟合或平均得到的量则是标准误差，即重复测量时它会显示的离散；区间算术是指把每个输入换成它的两个端点，每个结果都在对结论最不利的端点组合上计算，于是结果的区间包含输入所允许的每一个值）；推理链是一个 Lean 模块，从这些输入证明它；输入经项目受守卫的通道获取，可以重跑。

Where certainty stops there is a **frontier**: a *measurement frontier* when the precision runs out, an *inference frontier* when the next step needs an E or H input. A certain conclusion may be a disjunction ("unseen mass, or gravity departing at low acceleration"); which branch holds is then beyond the frontier.

确定性停下的地方是**边界**：精度不够时是*测量边界*，下一步需要 E 或 H 输入时是*推理边界*。确定的结论可以是析取式（"存在看不见的质量，或者引力在低加速度下偏离"）；哪一支成立则在边界之外。

The series does not stop at a frontier. It tries to **resolve** the assumption standing there, in this order: derive it from certain entries; replace it by a measurement (do not assume gravity falls as 1/r², measure the exponent); or eliminate the alternatives.

本系列不在边界前止步。它尝试**消解**站在那里的预设，依次：由确定的条目推出它；把它换成一次测量（不假定引力按 1/r² 减弱，而是测出指数）；或者排除其余的可能。

<details><summary><b>Process note · 过程注</b></summary>

The elimination method is provisional and will be settled with the user in the first units that need it.

排除法是暂行的，在最先用到它的单元中与用户一起定稿。

</details>

## A first example · 第一个例子

How old are the oldest solids in the Solar System? Calcium–aluminium-rich inclusions in meteorites have a lead–lead age of 4567.30 ± 0.16 million years. Taking that age at its 5σ lower end, moving both uranium half-lives to their 5σ ends and subtracting a 10 Myr floor still leaves at least 4528.7 million years. The arithmetic: 4567.30 − 5 × 0.16 = 4566.50 million years. The age is read from the lead made by uranium decay. A half-life T½ corresponds to a decay constant λ = ln 2 / T½: for U-238, λ₂₃₈ = 0.693147 / 4.4683 = 0.155125 per billion years; for U-235, λ₂₃₅ = 0.693147 / 0.70381 = 0.984850. Since the inclusions formed, U-238 has made ²⁰⁶Pb and U-235 has made ²⁰⁷Pb, each in proportion to e^(λt) − 1, so the ratio of the two leads made by decay is ²⁰⁷Pb*/²⁰⁶Pb* = (e^(λ₂₃₅ t) − 1) / [U × (e^(λ₂₃₈ t) − 1)], with U the ²³⁸U/²³⁵U ratio measured in the inclusions, about 137.8 (the standard lead–lead age equation, quoted here). At t = 4.56650 billion years, (e^(0.984850 × 4.56650) − 1) / (e^(0.155125 × 4.56650) − 1) = (89.776 − 1) / (2.0307 − 1) = 86.132, so ²⁰⁷Pb*/²⁰⁶Pb* = 86.132 / U, about 0.625. Keep that lead ratio and read it again with the U-238 half-life at 4.4683 + 5 × 0.0024 = 4.4803 billion years and the U-235 half-life at 0.70381 − 5 × 0.00048 = 0.70141 billion years. The t that gives the same 86.132 has no closed form and is found numerically (by bisection): 4538.66 million years; U cancels, because the same measured ratio is read twice. Of the four combinations of half-life ends this is the youngest (the others give 4549.46, 4583.54 and 4594.45): a longer U-238 half-life makes λ₂₃₈ and the denominator smaller, a shorter U-235 half-life makes λ₂₃₅ and the numerator larger, and either way the same ratio is reached at a smaller t. Then 4538.66 − 10 = 4528.66, about 4528.7. The 10 Myr floor covers what this calculation does not propagate, chiefly an error in the measured uranium ratio U: 10 Myr corresponds to a 0.69% error in U, about twice the whole range found among such inclusions (about 0.35%) and about forty times the uncertainty of the weighed (gravimetric) standard against which such ratios are calibrated (0.016%). Yet the certain statement is not simply "older than 4500 Myr". The half-lives were measured over decades, and reading a lead ratio as an age assumes the inclusions stayed closed. So the certain conclusion is: *the oldest solids are at least 4500 Myr old, or uranium decay rates were not constant, or the inclusions were not closed*.

太阳系最老的固体有多老？陨石中的富钙铝包体（CAI）的铅—铅年龄是 4567.30 ± 0.16 百万年。年龄取 5σ 下端，两个铀半衰期都移到 5σ 端点，再减去 10 Myr 的下限，仍然至少有 4528.7 百万年。算式：4567.30 − 5 × 0.16 = 4566.50 百万年。年龄是从铀衰变产生的铅读出来的。半衰期 T½ 对应衰变常数 λ = ln 2 / T½：U-238 的 λ₂₃₈ = 0.693147 / 4.4683 = 每十亿年 0.155125，U-235 的 λ₂₃₅ = 0.693147 / 0.70381 = 0.984850。包体形成以来，U-238 产生 ²⁰⁶Pb，U-235 产生 ²⁰⁷Pb，各与 e^(λt) − 1 成正比，所以两种衰变产生的铅之比为 ²⁰⁷Pb*/²⁰⁶Pb* = (e^(λ₂₃₅ t) − 1) / [U × (e^(λ₂₃₈ t) − 1)]，U 是在包体中测得的 ²³⁸U/²³⁵U，约 137.8（这是标准的铅—铅年龄方程，这里引用）。t = 4.56650 十亿年时，(e^(0.984850 × 4.56650) − 1) / (e^(0.155125 × 4.56650) − 1) = (89.776 − 1) / (2.0307 − 1) = 86.132，所以 ²⁰⁷Pb*/²⁰⁶Pb* = 86.132 / U，约 0.625。保留这个铅同位素比，把 U-238 半衰期取 4.4683 + 5 × 0.0024 = 4.4803 十亿年、U-235 取 0.70381 − 5 × 0.00048 = 0.70141 十亿年，重新读出年龄。给出同一个 86.132 的 t 没有解析解，用数值方法（二分法）求得 4538.66 百万年；U 约掉了，因为读的是同一个测得的比值。在半衰期端点的四种组合中这是最年轻的（其余三种给出 4549.46、4583.54、4594.45）：U-238 半衰期变长使 λ₂₃₈ 与分母变小，U-235 半衰期变短使 λ₂₃₅ 与分子变大，两者都让同一个比值在更小的 t 处达到。然后 4538.66 − 10 = 4528.66，约 4528.7。10 Myr 的下限涵盖这个计算没有传播的部分，主要是测得的铀同位素比 U 的误差：10 Myr 相当于 U 有 0.69% 的误差，约为这类包体中发现的全部变化范围（约 0.35%）的两倍，约为校准这类比值所用的称重法（重量法）标准的不确定度（0.016%）的四十倍。但确定的陈述并不只是"比 4500 Myr 老"：半衰期是在几十年里测得的，把铅同位素比读成年龄还假定包体保持封闭。所以确定的结论是：*最老的固体至少 4500 Myr 老，或者铀的衰变率并不恒定，或者包体并不封闭*。

"The Sun is at least 4500 Myr old" goes one step further and is beyond the inference frontier. It needs both of those assumptions plus a third: that the Sun formed no later than the oldest solids. Lean proves that the statement does not follow without them. Unit [Z13](Study-016-z13-scale-of-time) measured the meteorite Erg Chech 002 from its published lead ratios: with no closure assumed, some of its lead was made by uranium at least 3104.8 Myr ago (or the decay rates were not constant, or that uranium differed from the rock's); the constancy of decay and the Sun's relation to the oldest solids remain assumptions, so the Sun's age stays on the frontier.

"太阳至少 4500 Myr 老"又往前走了一步，落在推理边界之外：它需要上面两条预设，再加上"太阳不晚于最老的固体形成"。Lean 证明没有它们这个陈述推不出来。单元 [Z13](Study-016-z13-scale-of-time) 由已发表的铅同位素比测量了陨石 Erg Chech 002：不假定封闭，其中一部分铅由铀在至少 3104.8 Myr 之前产生（或者衰变率不恒定，或者那些铀与岩石的不同）；衰变的恒定与太阳和最老固体的关系仍是预设，所以太阳的年龄停在边界上。

## The syllabus · 教学大纲

The series is organised like a textbook: six parts, 22 units, each building only on earlier ones. Laboratory laws enter as knowledge blocks, at most two per unit, each with its evidence and tested domain. Each unit also points to where current research stands just beyond its frontier.

本系列像教材一样组织：六部、22 个单元，每个单元只建立在前面的单元之上。实验室定律以知识块的形式进入，每个单元最多两个，各自带有证据与适用域。每个单元还指向其边界之外当前研究所在的位置。

| Part · 部 | Units · 单元 |
|---|---|
| 1 The sky and the Solar System · 天空与太阳系 | [Z11 sky geometry and time · 天空的几何与时间](Study-014-z11-sky-geometry-and-time) (done · 完成); [Z12 scale and gravity of the Solar System · 太阳系的尺度与引力](Study-015-z12-solar-system-scale-and-gravity) (done · 完成); [Z13 the scale of time · 时间的刻度](Study-016-z13-scale-of-time) (done · 完成); [Z14 the Sun · 太阳](Study-017-z14-the-sun) (done · 完成) |
| 2 Stars · 恒星 | [Z21 the sphere of geometric distances · 几何距离球](Study-018-z21-sphere-of-geometric-distances) (done · 完成); Z22 local census and the HR diagram · 近邻普查与赫罗图; Z23 composition and motion · 成分与运动; Z24 masses and sizes · 质量与大小; Z25 energy, lifetimes and ends · 能源、寿命与终点; Z26 exoplanets · 系外行星 |
| 3 The Milky Way · 银河系 | Z31 shape and our place · 形状与我们的位置; Z32 motion and mass · 运动与质量; Z33 history · 历史 |
| 4 Galaxies · 星系 | Z41 beyond parallax · 越出视差; Z42 redshift and expansion · 红移与膨胀; Z43 masses of galaxies · 星系的质量 |
| 5 The universe · 宇宙 | Z51 the cosmic microwave background · 宇宙微波背景; Z52 age and expansion history · 年龄与膨胀史; Z53 light elements · 轻元素; Z54 the first galaxies · 最早的星系 |
| 6 Compact objects and new windows · 极端天体与新窗口 | Z61 compact objects · 致密天体; Z62 gravitational waves · 引力波 |

## How each chapter is built · 每一章怎样写成

Since framework v2 (2026-12-12), every unit of the series is both a chapter of a textbook and a piece of research, in three layers that grow out of each other.

自总纲 v2（2026-12-12）起，本系列的每个单元既是一章教材，也是一项研究，分三层，后一层从前一层长出来。

**1. Derivation.** The chapter starts from what earlier chapters established and brings in new observations and laboratory laws. Each theorem is built step by step: the question, what is already known, the new input and its evidence, the full derivation (high-school mathematics and physics suffice), a worked example with real data, the observations that support it, and what is now established and what is still missing. Later chapters build on earlier theorems instead of repeating them.

**1. 推导。** 每一章从前面各章已经建立的结论出发，引入新的观测与实验室定律。每个定理一步一步建立：问题、已知什么、新输入及其证据、完整推导（中学数理即可读懂）、用真实数据的数字例子、支持它的观测，以及现在确立了什么、还缺什么。后面的章节在前面的定理上继续建造，不重复推导。

**2. Dialogue.** Where a theorem meets observations, the chapter talks with research of the last five years, not only studies in this repository. Each paper is introduced (its question, data, method, result and the premises it rests on, in the language the chapter has built), and the chapter says how it talks with it: comparing our conservative interval with its precise value; taking its reasoning apart with our admission classes to see which untested premises carry it; reaching the same quantity by another road; asking what its result means for our frontier and ours for it; or redoing it with its public data. Each dialogue ends with a verdict: proved, refuted, extended, or beyond the frontier. Dialogue may draw on anything in the ledger, but nothing else ever rests on a dialogue: no certain result, no frontier and no assumption being resolved may cite one. This is the one-way rule, checked entry by entry.

**2. 对话。** 在定理与观测相遇的地方，章节与近五年的研究对话，不限于本仓库的研究。每篇论文都要介绍（它的问题、数据、方法、结果和所依赖的前提，用本章已经建立的语言讲），并说明怎样与它对话：把我们的保守区间与它的精确值对照；用我们的准入类别拆开它的推理，看是哪些未经检验的前提在支撑它；从另一条路到达同一个量；问它的结果对我们的边界意味着什么，我们的结果对它又意味着什么；或者用它公开的数据重做。每次对话以一个判定结束：证明、证伪、扩展，或在边界之外。对话可以用账本中的任何条目，但其他条目都不建立在对话之上：确定的结论、边界、正在消解的预设都不得引用对话。这就是单向规则，逐条检查。

**3. Exploration.** From a tension, a gap or an untested premise that the dialogue exposes, the chapter asks at least one new question that tries to go past the current frontier. The question and its criterion are written down before it is run, and the answer is reported as found, including when nothing is found. Seen from zero assumptions, what others take for granted is exactly what has to be checked.

**3. 探索。** 从对话暴露出的张力、缺口或未经检验的前提，章节提出至少一个尝试越过当前边界的新问题。问题与判据在运行之前写下，答案如实报告，包括什么也没发现的时候。从零预设的角度看，别人视为理所当然的东西，正是需要检验的东西。

Dialogues too large for one chapter (a full reproduction of a paper, or much data) become separate dialogue studies (`zdNN`).

一章容纳不下的对话（完整复现一篇论文，或者数据较多）单独立为对话研究（`zdNN`）。

<details><summary><b>Process note · 过程注</b></summary>

Before a chapter is published, besides the code reviews, a reader with only high-school mathematics and physics reads it for gaps in derivation, definition and transition, and every paper it talks with is checked against its primary source.

每章发布之前，除代码审查外，还要请一位只有中学数理基础的读者通读，找出推导、定义与过渡上的缺口；与之对话的每篇论文都要对照原始出处核实。

</details>

## Exploring via chat · 对话探索

Ask a coding agent questions such as "how strict could k be before the first example stops being certain?" (k is the number of standard deviations σ in the rule value ± (kσ + floor); this series uses k = 5) or "which units can start now?". The entry points are in section 8 of the [Z00 README](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md).

可以向编程智能体提问，例如"k 取多大时第一个例子不再确定？"（k 是规则 值 ± (kσ + 下限) 中标准差 σ 的倍数；本系列取 k = 5）或"现在哪些单元可以开工？"。入口见 [Z00 README](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md) 第 8 节。

## Progress · 研究进展

- 2026-12-12: framework v1 published (Z00): classes, criterion, syllabus, ledger with Lean checks; worked examples X1 (certain, a disjunction) and X2 (beyond the inference frontier).
  2026-12-12：发布总纲 v1（Z00）：类别、判据、大纲、带 Lean 检查的账本；示例 X1（确定，析取式）与 X2（推理边界之外）。
- 2026-12-12: first run: framework and ledger checks pass; X1's conservative lower end is 4528.7 Myr.
  2026-12-12：首次运行：总纲与账本检查通过；X1 的保守下限为 4528.7 Myr。
- 2026-12-12: Z11 done, first version ([Study-014](Study-014-z11-sky-geometry-and-time); superseded on 2026-12-24, below): the longitude-averaged Earth–Sun distance is certain at 148.0–151.5 million km around 1900, as a three-way disjunction (or the aberration pattern fails by more than 0.1 km/s, or the star frame rotates by more than 1″, one arcsecond, per year); the AU stays on the inference frontier until Z12. The framework goal for Z11 was narrowed accordingly; knowledge blocks K01 and K02 verified.
  2026-12-12：Z11 完成，第一版（[Study-014](Study-014-z11-sky-geometry-and-time)；2026-12-24 被取代，见下）：按黄经平均的日地距离 1900 年前后确定在 148.0–151.5 百万千米，是三支析取式（或者光行差样式偏离超过 0.1 km/s，或者恒星参考架每年转动超过 1 角秒）；天文单位在 Z12 之前留在推理边界上。总纲中 Z11 的目标相应收窄；知识块 K01 与 K02 已核实。
- 2026-12-12: framework v2: every unit becomes a textbook chapter and a piece of research in three layers (derivation, dialogue with research of the last five years, exploration past the frontier); the one-way rule now applies per entry; chapters follow a textbook standard.
  2026-12-12：总纲 v2：每个单元成为一章教材和一项研究，分三层（推导、与近五年研究的对话、越过边界的探索）；单向规则改为按条目执行；各章遵守教材标准。
- 2026-12-12: the Z11 chapter rewritten to the v2 standard ([Study-014](Study-014-z11-sky-geometry-and-time)): a step-by-step derivation; dialogues with the DE440/DE441 ephemerides, Gaia's measurement of the Solar System's acceleration and the Gaia-CRF3 frame; and an exploration that finds, from the Sun's apparent size in SDO/HMI images, without gravity, that the Earth's farthest distance from the Sun exceeds its nearest by a factor of 1.031–1.0371.
  2026-12-12：Z11 一章按 v2 标准重写（[Study-014](Study-014-z11-sky-geometry-and-time)）：逐步推导；与 DE440/DE441 历表、Gaia 对太阳系加速度的测量和 Gaia-CRF3 参考架对话；一项探索由 SDO/HMI 图像中太阳的视大小，不用引力，求得地球离太阳最远与最近距离之比在 1.031–1.0371。
- 2026-12-24: Z11 rebuilt from its own data ([Study-014](Study-014-z11-sky-geometry-and-time)): the sidereal year from LASCO C3 frames and the aberration constant κ = 20.05″ (stated 14.95–25.17″) from Bradley's own readings. The current result: in the 1730s the Earth–Sun distance averaged over the Sun's longitude is certain at 107.4–185.1 million km, as a disjunction (or the Earth's motion departs from the aberration pattern by more than 0.1 km/s, or the star frame rotates by more than 1″ per year, or one of the named epoch or instrument conditions fails; Z11 section 7.5). The interval is wide because the later half of Bradley's readings is weak.
  2026-12-24：Z11 由自己的数据重建（[Study-014](Study-014-z11-sky-geometry-and-time)）：恒星年取自 LASCO C3 图像，光行差常数 κ = 20.05 角秒（陈述 14.95–25.17 角秒）取自布拉德雷自己的读数。现在的结果：18 世纪 30 年代按太阳黄经平均的日地距离确定在 107.4–185.1 百万千米，是析取式（或者地球运动偏离光行差样式超过 0.1 km/s，或者恒星参考架每年转动超过 1 角秒，或者所列的时代或仪器条件之一不成立；Z11 第 7.5 节）。区间宽，是因为布拉德雷后半部分读数较弱。
- 2026-12-25: Z12 done ([Study-015](Study-015-z12-solar-system-scale-and-gravity)): from the USNO transit-circle places of 1977–1995, the power of the distance in the law of gravitation is certain at 1.99999896–2.00000104; the astronomical unit, from the light time, at 133.4–153.0 million km; the Sun's mass at 1.41–2.13 × 10³⁰ kg (with the laboratory G); planet masses by two routes (mutual pulls, moons) that agree. Knowledge block K03 verified as a measurement; the law beyond the Solar System stays on the inference frontier.
  2026-12-25：Z12 完成（[Study-015](Study-015-z12-solar-system-scale-and-gravity)）：由 USNO 1977–1995 年的子午环位置，引力定律中距离的幂次确定在 1.99999896–2.00000104；由光行时间得到的天文单位确定在 1.334–1.530 亿千米；太阳质量（用实验室的 G）确定在 1.41–2.13 × 10³⁰ kg；两条路线（相互拉力、卫星）得到的行星质量相互一致。知识块 K03 作为测量得到核实；太阳系之外的定律留在推理边界上。
- 2026-12-26: Z12 rewritten by "construct, don't imitate" ([Study-015](Study-015-z12-solar-system-scale-and-gravity)), with its data woven into the body and an argument spine in Lean (`spine/Spine/Z12.lean`). Amendment 2: every orbit measures only the product G M, so applying the laboratory G to the Sun is an extrapolation; the Sun's mass in kilograms (1.41–2.13 × 10³⁰ kg if it holds) moves to the inference frontier, while the Sun's GM (0.94–1.42 × 10¹¹ km³ s⁻²) and the planets' mass ratios stay certain. K03 now lists classes L and E.
  2026-12-26：Z12 按"建构而非模仿"重写（[Study-015](Study-015-z12-solar-system-scale-and-gravity)），数据融入正文，并有 Lean 论证主线（`spine/Spine/Z12.lean`）。修订 2：每一条轨道都只测得乘积 G M，所以把实验室的 G 用到太阳上是外推；以千克计的太阳质量（若外推成立，为 1.41–2.13 × 10³⁰ kg）移到推理边界，太阳的 GM（0.94–1.42 × 10¹¹ km³ s⁻²）与行星的质量比仍为确定。K03 的类别改为 L 与 E。
- 2026-12-29: Z13 done ([Study-016](Study-016-z13-scale-of-time)): from the published isotope ratios of 22 Erg Chech 002 residues (Krestianinov et al. 2023) and 36 Jack Hills zircon residues (Keller et al. 2019), with the laboratory half-lives, the meteorite's lead line has intercept 0.624425–0.624797; with no closure assumed, some of that lead was made by uranium at least 3104.8 Myr ago, or the decay rates were not constant, or that uranium differed from the rock's; the meteorite formed at least 4519.1 Myr ago and a zircon fragment at least 4103.5 Myr ago, each certain as a disjunction (or the decay rates were not constant, or the system was not closed). Knowledge block K04 verified as a laboratory law; the ages of the Sun and of the Earth stay on the inference frontier. Argument spine in Lean: `spine/Spine/Z13.lean`.
  2026-12-29：Z13 完成（[Study-016](Study-016-z13-scale-of-time)）：由 22 份 Erg Chech 002 残留物（Krestianinov 等 2023）与 36 份杰克山锆石残留物（Keller 等 2019）的已发表同位素比，加上实验室半衰期，陨石的铅直线截距为 0.624425–0.624797；不假定封闭，其中一部分铅由铀在至少 3104.8 Myr 之前产生，或者衰变率不恒定，或者那些铀与岩石的不同；陨石形成于至少 4519.1 Myr 之前，一块锆石碎片至少 4103.5 Myr 之前，各自作为析取式确定（或者衰变率不恒定，或者体系不封闭）。知识块 K04 作为实验室定律核实；太阳与地球的年龄留在推理边界上。Lean 论证主线：`spine/Spine/Z13.lean`。
- 2026-12-29: Z14 done ([Study-017](Study-017-z14-the-sun)): from 8036 days of SORCE and TSIS-1 irradiance and three cited angular radii, with Z12's distance and GM, unless the Earth's orbit then was not Z12's, the irradiance at 1 au lay in 1349.3–1371.0 W m⁻² on every day of 2003–2026; part of the Sun is hotter than 933.473 K, the top of the laboratory's tested domain for Planck's law, or not all its light is thermal; its visible radius is 620 100–712 300 km and its isotropic-equivalent power 3.02–4.04 × 10²⁶ W; chemistry could last at most 224 000 years and infall from rest would need at least 1.32 × 10¹⁵ kg s⁻¹. The elimination method is settled as v1 (Z00 amendment 2, K06 widened to chemical and nuclear reaction energies); it excludes no cell yet, so "the Sun is powered by nuclear reactions" stays in resolution. Knowledge blocks K05 and K06 verified as laboratory laws. Argument spine in Lean: `spine/Spine/Z14.lean`.
  2026-12-29：Z14 完成（[Study-017](Study-017-z14-the-sun)）：由 SORCE 与 TSIS-1 的 8036 天辐照度和三个引用的角半径，加上 Z12 的距离与 GM，除非当时地球的轨道不是 Z12 的，2003–2026 年每一天 1 au 处的辐照度都在 1349.3–1371.0 W m⁻²；太阳的一部分比 933.473 K（实验室检验普朗克定律的上端）热，或者它的光并不都是热辐射；它的可见半径为 620 100–712 300 km，各向同性等效功率为 3.02–4.04 × 10²⁶ W；化学至多维持 224 000 年，从静止下落每秒至少需要 1.32 × 10¹⁵ kg。排除法定稿为 v1（Z00 修订 2，K06 放宽为化学与核反应能量）；它还没有排除任何一格，所以"太阳由核反应供能"仍在解析之中。知识块 K05 与 K06 作为实验室定律核实。Lean 论证主线：`spine/Spine/Z14.lean`。
- 2026-12-30: Z21 done ([Study-018](Study-018-z21-sphere-of-geometric-distances)): from Gaia DR4, the Earth's motion of Z11–Z12 and geometry, no new knowledge block. The offset left in Gaia's parallaxes after its own correction is at most +30.4 µas, certain, from quasars and stars of the LMC (no population has a negative mean true parallax), and at least −97.9 µas unless the quasars are on average nearer than 100 kpc (the new inference frontier `z21.quasar_parallax`). Of a random sample of 260 141 sources at least 19 861 are at finite distances (17 intervals fall wholly below zero, which geometry forbids, and are counted as failures), at least 5262 within a factor 2 and 172 within 10 % (and, for stars brighter than G = 15.5, where the offset was not measured, unless Gaia's bias correction errs there by more than 0.020 mas: added after review); the nearest star is 1.3015–1.3022 pc away and its light takes 3.787–4.343 years. The sphere of certain distances (a measurement frontier) reaches about 300 pc within 10 % for bright stars and 156 pc at G = 15–16, limited for bright stars by the offset's interval. The Hipparcos distance of the Pleiades is refuted (with the quasars' and the bright-star conditions). Z00 amendment 3: Z21's prerequisites are Z11 and Z12. Argument spine in Lean: `spine/Spine/Z21.lean`.
  2026-12-30：Z21 完成（[Study-018](Study-018-z21-sphere-of-geometric-distances)）：由 Gaia DR4、Z11–Z12 的地球运动与几何，没有新的知识块。Gaia 视差在其自身改正之后留下的偏移至多为 +30.4 µas，确定，来自类星体与 LMC 的恒星（没有哪个族群的平均真视差为负），并且至少为 −97.9 µas，除非类星体平均比 100 kpc 更近（新的推理边界 `z21.quasar_parallax`）。260 141 个源的随机样本中至少 19 861 个在有限距离上（17 个区间整个落在零之下，几何不允许，算作失败），至少 5262 个在 2 倍以内、172 个在 10 % 以内（对比 G = 15.5 更亮、偏移没有测过的星，还要除非 Gaia 的偏差改正在那里误差超过 0.020 mas：审稿后加入）；最近的恒星在 1.3015–1.3022 pc 之外，光要走 3.787–4.343 年。确定距离球（测量边界）对亮星 10 % 以内约 300 pc，G = 15–16 为 156 pc，亮星受偏移区间的限制。依巴谷的昴星团距离被证伪（附带类星体与亮星的条件）。Z00 修订 3：Z21 的前置单元为 Z11 与 Z12。Lean 论证主线：`spine/Spine/Z21.lean`。

<details><summary><b>Process note · 过程注</b></summary>

2026-12-12, first run: before the run, review turned X1 into a three-way disjunction and replaced a linear error term by a full interval propagation; the 10 Myr floor is justified by the measured range of uranium isotope ratios in CAIs and by gravimetric calibration. 2026-12-12, framework v2: the textbook standard includes a reader review and a literature check; the Z11 chapter was to be rewritten to it (T-104). 2026-12-24: the first version of Z11 gave 148.0–151.5 million km around 1900, built from the twentieth-century aberration programmes, the IERS year and an ephemeris; it is kept only for comparison.

2026-12-12 首次运行：运行之前，审查把 X1 改为三支的析取式，并把线性误差项换成完整的区间传播；10 Myr 的下限以 CAI 中实测的铀同位素比范围与重量法校准为依据。2026-12-12 总纲 v2：教材标准包括读者审查与文献核实；Z11 一章按此标准重写（T-104）。2026-12-24：Z11 第一版由 20 世纪的光行差观测计划、IERS 的年长与历表得到 1900 年前后 148.0–151.5 百万千米，只作对照保留。

</details>
