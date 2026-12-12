# Zero-Assumption Astronomy · 零预设天文学

> Bilingual in one page: each English paragraph is followed by its Chinese counterpart; English is authoritative.
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准。

This is the front page of a handbook that is written as the research is done. The series rebuilds astronomy from the ground up, using only what has been observed, what has been tested in the laboratory, and mathematics, and it marks clearly where that certainty ends. Its framework is study Z00 ([README](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md), [interactive page](https://sudoghut.github.io/astrolab/studies/013-z00-zero-assumption-framework/web/)); the work plan is [design/030](https://github.com/sudoghut/astrolab/blob/main/design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md).

这是一本边研究边写成的手册的首页。本系列从头重建天文学：只用观测到的、在实验室里检验过的东西和数学，并清楚标出这种确定性在哪里结束。它的总纲是研究 Z00（[README](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md)、[交互网页](https://sudoghut.github.io/astrolab/studies/013-z00-zero-assumption-framework/web/)）；工作计划见 [design/030](https://github.com/sudoghut/astrolab/blob/main/design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md)。

## Why "zero-assumption" · 为什么叫"零预设"

Much of current astronomy reaches its most interesting results through models with free parameters, fitted to data at a few standard deviations. Those results may well be right, but they are not certain in the sense used here. This series sets them aside for a while and asks a different question: what can be established without any untested assumption, and how far does that reach?

当前天文学的许多最有意思的结果，是通过带自由参数的模型、在几个标准差的显著性上拟合数据得到的。这些结果很可能是对的，但不是这里所说的"确定"。本系列暂时把它们放在一边，问另一个问题：不用任何未经检验的预设，能确立什么？能走多远？

"Zero-assumption" is not the statistical null hypothesis. An *assumption* here is anything accepted without having been observed or tested: an extrapolation of a law beyond where it was tested, a uniformity principle, or a hypothesised entity or model. Zero-assumption means using nothing untested, not using nothing.

"零预设"不是统计学的零假设（null hypothesis）。这里的"预设"指未经观测或检验就接受的东西：把定律用到检验过的范围之外、均匀性原理，或者假设的实体与模型。零预设的意思是不用未经检验的东西，而不是什么都不用。

## The rules in brief · 规则概要

Every input carries a class: **M** mathematics, **O** a direct observable (angles, arrival times, fluxes, line wavelengths, counts), **L** a law tested in the laboratory or the Solar System, used inside its tested domain, **E** an extrapolation, **H** a hypothesised entity or model. A conclusion is as weak as the weakest input on its chain.

每个输入都带一个类别：**M** 数学，**O** 直接观测（角度、到达时间、流量、谱线波长、计数），**L** 在实验室或太阳系中检验过、并在检验过的适用域内使用的定律，**E** 外推，**H** 假设的实体或模型。一条结论的强弱取决于其依赖链上最弱的输入。

A conclusion is **certain** when it uses only M, O, L and earlier certain conclusions; when it holds at the conservative end, with every number taken at value ± (5σ + a registered systematic floor) and propagated by interval arithmetic; when its chain is a Lean module that proves it from those inputs; and when its inputs are fetched through the project's guarded channels and can be rerun.

一条结论**确定**，需要：只用 M、O、L 与前面已确定的结论；在保守端成立，每个数取 值 ± (5σ + 登记过的系统误差下限)，用区间算术传播；推理链是一个 Lean 模块，从这些输入证明它；输入经项目受守卫的通道获取，可以重跑。

Where certainty stops there is a **frontier**: a *measurement frontier* when the precision runs out, an *inference frontier* when the next step needs an E or H input. A certain conclusion may be a disjunction ("unseen mass, or gravity departing at low acceleration"); which branch holds is then beyond the frontier.

确定性停下的地方是**边界**：精度不够时是*测量边界*，下一步需要 E 或 H 输入时是*推理边界*。确定的结论可以是析取式（"存在看不见的质量，或者引力在低加速度下偏离"）；哪一支成立则在边界之外。

The series does not stop at a frontier. It tries to **resolve** the assumption standing there, in this order: derive it from certain entries; replace it by a measurement (do not assume gravity falls as 1/r², measure the exponent); or eliminate the alternatives. The elimination method is provisional and will be settled with the user in the first units that need it.

本系列不在边界前止步。它尝试**消解**站在那里的预设，依次：由确定的条目推出它；把它换成一次测量（不假定引力按 1/r² 减弱，而是测出指数）；或者排除其余的可能。排除法是暂行的，在最先用到它的单元中与用户一起定稿。

## A first example · 第一个例子

How old are the oldest solids in the Solar System? Calcium–aluminium-rich inclusions in meteorites have a lead–lead age of 4567.30 ± 0.16 million years. Taking that age at its 5σ lower end, moving both uranium half-lives to their 5σ ends and subtracting a 10 Myr floor still leaves at least 4528.7 million years. Yet the certain statement is not simply "older than 4500 Myr". The half-lives were measured over decades, and reading a lead ratio as an age assumes the inclusions stayed closed. So the certain conclusion is: *the oldest solids are at least 4500 Myr old, or uranium decay rates were not constant, or the inclusions were not closed*.

太阳系最老的固体有多老？陨石中的富钙铝包体（CAI）的铅—铅年龄是 4567.30 ± 0.16 百万年。年龄取 5σ 下端，两个铀半衰期都移到 5σ 端点，再减去 10 Myr 的下限，仍然至少有 4528.7 百万年。但确定的陈述并不只是"比 4500 Myr 老"：半衰期是在几十年里测得的，把铅同位素比读成年龄还假定包体保持封闭。所以确定的结论是：*最老的固体至少 4500 Myr 老，或者铀的衰变率并不恒定，或者包体并不封闭*。

"The Sun is at least 4500 Myr old" goes one step further and is beyond the inference frontier. It needs both of those assumptions plus a third: that the Sun formed no later than the oldest solids. Lean proves that the statement does not follow without them. Unit Z13 will try to resolve these assumptions.

"太阳至少 4500 Myr 老"又往前走了一步，落在推理边界之外：它需要上面两条预设，再加上"太阳不晚于最老的固体形成"。Lean 证明没有它们这个陈述推不出来。单元 Z13 将尝试消解这些预设。

## The syllabus · 教学大纲

The series is organised like a textbook: six parts, 22 units, each building only on earlier ones. Laboratory laws enter as knowledge blocks, at most two per unit, each with its evidence and tested domain. Each unit also points to where current research stands just beyond its frontier.

本系列像教材一样组织：六部、22 个单元，每个单元只建立在前面的单元之上。实验室定律以知识块的形式进入，每个单元最多两个，各自带有证据与适用域。每个单元还指向其边界之外当前研究所在的位置。

| Part · 部 | Units · 单元 |
|---|---|
| 1 The sky and the Solar System · 天空与太阳系 | [Z11 sky geometry and time · 天空的几何与时间](Study-014-z11-sky-geometry-and-time) (done · 完成); Z12 scale and gravity of the Solar System · 太阳系的尺度与引力; Z13 the scale of time · 时间的刻度; Z14 the Sun · 太阳 |
| 2 Stars · 恒星 | Z21 geometric distances · 几何距离球; Z22 local census and the HR diagram · 近邻普查与赫罗图; Z23 composition and motion · 成分与运动; Z24 masses and sizes · 质量与大小; Z25 energy, lifetimes and ends · 能源、寿命与终点; Z26 exoplanets · 系外行星 |
| 3 The Milky Way · 银河系 | Z31 shape and our place · 形状与我们的位置; Z32 motion and mass · 运动与质量; Z33 history · 历史 |
| 4 Galaxies · 星系 | Z41 beyond parallax · 越出视差; Z42 redshift and expansion · 红移与膨胀; Z43 masses of galaxies · 星系的质量 |
| 5 The universe · 宇宙 | Z51 the cosmic microwave background · 宇宙微波背景; Z52 age and expansion history · 年龄与膨胀史; Z53 light elements · 轻元素; Z54 the first galaxies · 最早的星系 |
| 6 Compact objects and new windows · 极端天体与新窗口 | Z61 compact objects · 致密天体; Z62 gravitational waves · 引力波 |

## Dialogue with current research · 与当前研究的对话

Alongside the main line, dialogue studies (`zdNN`) confront results of the last five years, inside this repository and in the top journals, with the certain ledger. Each gets one verdict: proved, refuted, extended, or beyond the frontier (with the assumptions that separate it from what is certain). Dialogue may cite the main line, never the reverse.

在主线之外，对话研究（`zdNN`）把近五年的研究结果（本仓库内与顶级期刊上的）与确定账本对照。每项得到一个判定：证明、证伪、扩展，或在边界之外（并写明它与确定结论之间隔着哪些预设）。对话可以引用主线，反过来不行。

## Exploring via chat · 对话探索

Ask a coding agent questions such as "how strict could k be before the first example stops being certain?" or "which units can start now?". The entry points are in section 8 of the [Z00 README](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md).

可以向编程智能体提问，例如"k 取多大时第一个例子不再确定？"或"现在哪些单元可以开工？"。入口见 [Z00 README](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md) 第 8 节。

## Progress · 研究进展

- 2026-12-12: framework v1 published (Z00): classes, criterion, syllabus, ledger with Lean checks; worked examples X1 (certain, a disjunction) and X2 (beyond the inference frontier).
  2026-12-12：发布总纲 v1（Z00）：类别、判据、大纲、带 Lean 检查的账本；示例 X1（确定，析取式）与 X2（推理边界之外）。
- 2026-12-12: first run: framework and ledger checks pass; X1's conservative lower end is 4528.7 Myr. Before the run, review turned X1 into a three-way disjunction and replaced a linear error term by a full interval propagation; the 10 Myr floor is justified by the measured range of uranium isotope ratios in CAIs and by gravimetric calibration.
  2026-12-12：首次运行：总纲与账本检查通过；X1 的保守下限为 4528.7 Myr。运行之前，审查把 X1 改为三支的析取式，并把线性误差项换成完整的区间传播；10 Myr 的下限以 CAI 中实测的铀同位素比范围与重量法校准为依据。
- 2026-12-12: Z11 done ([Study-014](Study-014-z11-sky-geometry-and-time)): the longitude-averaged Earth–Sun distance is certain at 148.0–151.5 million km around 1900, as a three-way disjunction (or the aberration pattern fails by more than 0.1 km/s, or the star frame rotates by more than 1″ a year); the AU stays on the inference frontier until Z12. The framework goal for Z11 was narrowed accordingly; knowledge blocks K01 and K02 verified.
  2026-12-12：Z11 完成（[Study-014](Study-014-z11-sky-geometry-and-time)）：按黄经平均的日地距离1900 年前后确定在 148.0–151.5 百万千米，是三支析取式（或者光行差样式偏离超过 0.1 km/s，或者恒星参考架每年转动超过 1″）；天文单位在 Z12 之前留在推理边界上。总纲中 Z11 的目标相应收窄；知识块 K01 与 K02 已核实。
