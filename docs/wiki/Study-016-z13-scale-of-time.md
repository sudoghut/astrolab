# Z13 · The scale of time · 零预设 Z13 · 时间的刻度

> Bilingual in one page: each English paragraph is followed by its Chinese counterpart; English is authoritative. Part of the [Zero-Assumption Astronomy](Zero-Assumption-Astronomy) handbook, part 1, chapter 3.
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准。属于[零预设天文学](Zero-Assumption-Astronomy)手册第 1 部第 3 章。

Study files: [README](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/README.md), [run.py](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/run.py), [z13_clocks.py](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/z13_clocks.py), [interactive page](https://sudoghut.github.io/astrolab/studies/016-z13-scale-of-time/web/), [log](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/log.md). How the series works: [the handbook's front page](Zero-Assumption-Astronomy).

研究文件：[README](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/README.md)、[run.py](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/run.py)、[z13_clocks.py](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/z13_clocks.py)、[交互网页](https://sudoghut.github.io/astrolab/studies/016-z13-scale-of-time/web/)、[日志](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/log.md)。本系列的做法见[手册首页](Zero-Assumption-Astronomy)。

**Contents · 目录**

1. The question · 问题
2. What we start from · 我们从什么出发
3. The data · 数据
4. Clocks made of atoms · 用原子做的钟
5. How the analyses are judged · 怎样评判分析
6. One crystal from the early Earth · 早期地球的一颗晶体
7. A meteorite's lead on one line · 一块陨石的铅落在一条直线上
8. When the uranium made the lead, with no assumption about the rock · 铀在多久以前产生了这些铅：不对岩石作任何假设
9. When the rock formed · 这块岩石何时形成
10. The age of the Earth and of the Sun stay on the frontier · 地球与太阳的年龄停在边界上
11. Where the widths come from · 宽度从哪里来
12. What we now know, and what we do not · 我们现在知道什么，还不知道什么
13. Dialogue with research · 与研究的对话
14. Exploration · 探索
15. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

---

## 1. The question · 问题

Z11 and Z12 measured space and motion with clocks that tick in days and years, over a few centuries of records. This chapter asks for a clock that has been running far longer than anyone has kept records: from isotope ratios of uranium and lead measured in crystals found on Earth and in a meteorite, and the laboratory law of radioactive decay, how long ago did the oldest of these solids form? We assume no age, no model of the Earth or of the Solar System, and not even that decay rates stayed the same over billions of years. Each answer says which assumptions it still stands on.

Z11 与 Z12 用以天和年计的时钟测量空间与运动，用到的是几百年的记录。本章要找一只走得比任何人类记录都久得多的钟：由地球上与陨石中晶体里测得的铀、铅同位素比，以及实验室测得的放射性衰变定律，这些固体中最老的形成于多久以前？我们不假定任何年龄，不假定任何地球或太阳系的模型，甚至不假定衰变率在几十亿年里保持不变。每个答案都说明它还依赖哪些假设。

The answers, stated with the series' rule (value at its least favourable 5σ end, each decay constant at its own least favourable 5σ end, lowered by a systematic floor and by the largest shift any pre-registered variant produces). Lead in the meteorite Erg Chech 002 was made by uranium at least **3104.8 Myr ago**, or the decay rates were not constant, or that uranium had a ²³⁸U/²³⁵U more than 0.69 % below the rock's; this needs nothing about the rock's history. If the rock also stayed closed since it last melted, it formed at least **4519.1 Myr ago** (or the rates were not constant, or it was not closed). A fragment of a zircon crystal now in the Jack Hills of Western Australia formed at least **4103.5 Myr ago**, with the same two escape clauses, and its two uranium clocks agree within 0.24σ. Each statement is certain in the ledger's sense: true as a disjunction. The plain statements without the escape clauses, and the ages of the Earth and of the Sun, stay on the inference frontier (section 10).

按本系列的规则陈述答案（值取 5σ 时最不利的一端，每个衰变常数也取它自己最不利的 5σ 端，再减去系统误差下限与预注册的各种变体中最大的移动）。陨石 Erg Chech 002 中的铅由铀在**至少 3104.8 Myr 之前**产生，或者衰变率并不恒定，或者那些铀的 ²³⁸U/²³⁵U 比岩石的低 0.69 % 以上；这不需要关于这块岩石历史的任何假设。如果这块岩石自上一次熔融以来还一直封闭，那么它形成于**至少 4519.1 Myr 之前**（或者衰变率不恒定，或者它不封闭）。如今在西澳大利亚杰克山的一颗锆石晶体的一块碎片形成于**至少 4103.5 Myr 之前**，带同样两个出口，它的两只铀钟在 0.24σ 内一致。每一条在账本的意义上都是确定的：作为析取式成立。去掉出口的直白陈述，以及地球与太阳的年龄，留在推理边界上（第 10 节）。

## 2. What we start from · 我们从什么出发

From Z11 we take only clocks and the SI second (K01). Nothing else from Z11 or Z12 enters: no distance, no orbit, no constant of gravitation. Ages are in Myr, millions of years, and the year is a unit (365.25 days of 86 400 SI seconds), not Z11's measured year.

我们从 Z11 只拿时钟与国际单位制的秒（K01）。Z11 与 Z12 的其他东西都不进入：没有距离、没有轨道、没有引力常数。年龄以 Myr（百万年）计，这里的年是一个单位（365.25 天，每天 86 400 个国际单位制秒），不是 Z11 测得的年。

The new knowledge block is K04, radioactive decay, measured in the laboratory. A sample of one kind of radioactive atom loses the same fraction of its atoms in every equal interval of time. If N(t) atoms remain after a time t, then in a short time dt it loses λ N dt of them, where λ is the decay constant; the solution is N(t) = N(0) e^{−λt}, and the half-life, the time to lose half, is ln 2 / λ. Uranium-238 decays through a chain of short-lived daughters to lead-206, uranium-235 to lead-207. Lead-204 is made by no decay. The half-lives were measured by counting the alpha particles that weighed uranium gives off: 4468.3 ± 2.4 Myr for ²³⁸U and 703.81 ± 0.48 Myr for ²³⁵U (1σ; Jaffey et al. 1971, cited, not recomputed, because the counting records are not public in a form we can reduce).

新的知识块是 K04，实验室测得的放射性衰变。一种放射性原子的样品在每段相等的时间里失去其原子的相同比例。若经过时间 t 剩下 N(t) 个原子，那么在一小段时间 dt 里它失去 λ N dt 个，λ 是衰变常数；解为 N(t) = N(0) e^{−λt}，半衰期（失去一半所需的时间）为 ln 2 / λ。铀-238 经过一串短寿命的子体衰变为铅-206，铀-235 衰变为铅-207。铅-204 不由任何衰变产生。半衰期是对称重过的铀数它放出的 α 粒子测得的：²³⁸U 为 4468.3 ± 2.4 Myr，²³⁵U 为 703.81 ± 0.48 Myr（1σ；Jaffey 等 1971，引用、未复算，因为计数记录没有以我们能处理的形式公开）。

The tested domain of these numbers is laboratory time, a few decades. Using them over billions of years is an extrapolation, class `E` in the ledger (Z00 section 2.1; the ledger sorts every input into `O` observation, `L` laboratory law, `M` mathematics, `E` extrapolation beyond the tested domain, `H` hypothesis, and `DER` an earlier certain entry; section 15). We do not assume it holds. Every certain statement of this chapter carries "or the decay rates were not constant" as a disjunct, and section 14 asks what the data themselves say about it.

这些数值经过检验的范围是实验室时间，几十年。把它们用到几十亿年上是外推，账本中的 `E` 类（Z00 第 2.1 节；账本把每个输入归入 `O` 观测、`L` 实验室定律、`M` 数学、`E` 超出检验范围的外推、`H` 假设，以及 `DER` 先前的确定条目；第 15 节）。我们不假定它成立。本章每个确定的陈述都带着"或者衰变率并不恒定"这一析取支，第 14 节问数据本身对此能说什么。

## 3. The data · 数据

**Jack Hills zircons.** Zircon is a crystal that takes uranium into its lattice when it grows and rejects lead. Keller et al. (2019) took fragments of zircon grains from a metasedimentary rock of the Jack Hills, Western Australia, dissolved each in acid in steps (chemical abrasion: the first steps remove the parts damaged by radiation, which lose lead most easily), and measured in what remained, the residue, the ratios ²⁰⁶Pb\*/²³⁸U, ²⁰⁷Pb\*/²³⁵U and ²⁰⁷Pb\*/²⁰⁶Pb\* by isotope-dilution thermal-ionization mass spectrometry. The star marks lead made by decay, after subtracting the measured laboratory blank. Their table is in the authors' GitHub repository under the MIT licence; we pin it to one commit. 129 fractions, 36 of them residues.

**杰克山锆石。** 锆石是一种晶体，生长时把铀纳入晶格而排斥铅。Keller 等（2019）从西澳大利亚杰克山的一块变质沉积岩中取出锆石颗粒的碎片，把每块碎片分步溶于酸（化学研磨：最初几步去掉受辐射损伤、最容易丢铅的部分），在剩下的部分（残留物）中用同位素稀释热电离质谱测量 ²⁰⁶Pb\*/²³⁸U、²⁰⁷Pb\*/²³⁵U 与 ²⁰⁷Pb\*/²⁰⁶Pb\*。星号表示衰变产生的铅，已扣除测得的实验室本底。他们的表格在作者的 GitHub 仓库中，MIT 许可；我们固定到一个提交。共 129 份组分，其中 36 份是残留物。

**Erg Chech 002.** A meteorite found in the Sahara in 2020, an igneous rock (a cooled melt). Krestianinov et al. (2023) dissolved its fractions in acid in steps (the solution taken off at each step is a leachate; what is left at the end is the residue) and measured in each step ²⁰⁴Pb/²⁰⁶Pb and ²⁰⁷Pb/²⁰⁶Pb with their errors and the correlation of the errors; their supplementary table is open (CC BY 4.0). 55 fractions in three laboratory sessions (A167, A170, and one at UC Davis), 22 of them residues. In the paper's text they give the rock's own uranium ratio, ²³⁸U/²³⁵U = 137.8288 ± 0.0054 (2σ); `run.py` fetches the open text and checks that the number is there. We call this ratio U.

**Erg Chech 002。** 2020 年在撒哈拉发现的一块陨石，是火成岩（熔体冷却而成）。Krestianinov 等（2023）把它的组分分步溶于酸（每一步取出的溶液叫淋滤液，最后剩下的是残留物），在每一步测量 ²⁰⁴Pb/²⁰⁶Pb 与 ²⁰⁷Pb/²⁰⁶Pb 及其误差和误差的相关系数；他们的补充表格是开放的（CC BY 4.0）。共 55 份组分，分属三个测量时段（A167、A170 与加州大学戴维斯分校的一个），其中 22 份是残留物。论文正文给出这块岩石自己的铀同位素比 ²³⁸U/²³⁵U = 137.8288 ± 0.0054（2σ）；`run.py` 取得开放的正文并核对这个数在其中。我们把这个比记作 U。

Both tables are processed products: the laboratories corrected for mass fractionation in the instrument, subtracted their blank lead, and (for the zircons) turned measured ratios into amounts with a tracer of known composition, whose calibration adds less than 0.03 % (95 %). None of these steps involves an age or a decay constant; each is laboratory metrology, which the ledger's class `O` trusts (README section 3 lists each step). The authors' own dates are printed in both tables; we use only their ratios and compute every date ourselves.

两张表都是处理过的产品：实验室改正了仪器中的质量分馏，扣除了本底铅，并且（对锆石）用已知成分的稀释剂把测得的比值换成数量，其校准的贡献小于 0.03 %（95 %）。这些步骤都不涉及年龄或衰变常数；每一步都是实验室计量，账本的 `O` 类信任它（README 第 3 节逐项列出）。两张表都印有作者自己的日期；我们只用他们的比值，所有日期都自己算。

## 4. Clocks made of atoms · 用原子做的钟

**4.1 One parent, one clock.** Let a crystal hold N₂₃₈ atoms of ²³⁸U today, and suppose it held none of the lead its uranium makes at the moment it closed, a time t ago. "Closed" means that since then no uranium or lead came in or went out. Each ²³⁸U atom that decayed became one ²⁰⁶Pb atom; the daughters in between have half-lives of at most 0.25 Myr (²³⁴U), short against t. A time t ago there were N₂₃₈ e^{λ238 t} atoms of ²³⁸U (run the decay law backwards), so the lead made since is N₂₃₈ (e^{λ238 t} − 1), and

**4.1 一个母体，一只钟。** 设一颗晶体今天含有 N₂₃₈ 个 ²³⁸U 原子，并设在它封闭的时刻（t 以前）它不含它的铀所产生的铅。"封闭"指从那以后没有铀或铅进出。每个衰变掉的 ²³⁸U 原子变成一个 ²⁰⁶Pb 原子；中间子体的半衰期至多 0.25 Myr（²³⁴U），比 t 短得多。t 以前有 N₂₃₈ e^{λ238 t} 个 ²³⁸U 原子（把衰变定律倒过来），所以此后产生的铅为 N₂₃₈ (e^{λ238 t} − 1)，于是

²⁰⁶Pb\*/²³⁸U = e^{λ238 t} − 1,  ²⁰⁷Pb\*/²³⁵U = e^{λ235 t} − 1.

Each ratio is a clock, read by t = ln(1 + ratio)/λ. We call the two readings t₂₃₈ and t₂₃₅.

每个比值都是一只钟，读法是 t = ln(1 + 比值)/λ。我们把两个读数记作 t₂₃₈ 与 t₂₃₅。

**4.2 Two parents, one lead clock.** Dividing the two and writing U = ²³⁸U/²³⁵U today gives a third clock that needs no uranium measurement in the crystal, only lead:

**4.2 两个母体，一只铅钟。** 把两式相除，记今天的 U = ²³⁸U/²³⁵U，就得到第三只钟，它不需要测晶体中的铀，只要铅：

R(t) = ²⁰⁷Pb\*/²⁰⁶Pb\* = (e^{λ235 t} − 1) / (U (e^{λ238 t} − 1)).

R grows with t because ²³⁵U decays faster: the older the lead, the more of it came from the ²³⁵U that has since mostly gone. Section 9 needs that R grows strictly; it is proved in Lean (section 15.1). Its reading, t₇₆, is found by bisection.

R 随 t 增大，因为 ²³⁵U 衰变得更快：铅越老，其中来自 ²³⁵U 的部分越多，而那些 ²³⁵U 如今大多已经没有了。第 9 节需要 R 严格增大；这在 Lean 中证明了（第 15.1 节）。它的读数 t₇₆ 用二分法求出。

**4.3 What disturbances do to the readings.** (a) A crystal that later loses some of its lead, without preference between isotopes, reads lower on both U–Pb clocks. If the loss is recent, R is unchanged; if it is ancient, the lead made afterwards is poorer in ²⁰⁷Pb, so R falls. Either way t₇₆ is not raised. (b) A recent loss of uranium, or a recent gain of lead with the crystal's own composition, scales both U–Pb ratios by one factor and leaves R unchanged. If the uranium was lost long ago, it is different: only the lead made afterwards, which is poorer in ²⁰⁷Pb, is reduced, so R rises and t₇₆ reads too old. (c) Gain of radiogenic lead richer in ²⁰⁷Pb than the crystal's own would also raise t₇₆. Such lead comes from a reservoir with a different uranium–lead history (older, or separated from its uranium early). Recent disturbances of these kinds, and gains of foreign lead, pull the two U–Pb clocks apart; the concordance test (section 5) and the residue selection are there to catch them. An ancient loss of uranium followed by long regrowth can leave a crystal close to concordant, and that is one reason closure stays an escape clause. (d) Common lead, which carries ²⁰⁴Pb, is subtracted as blank in the zircons; in Erg Chech 002 it is removed by the line of section 7, with no assumption about its composition.

**4.3 扰动对读数的影响。** (a) 晶体后来失去一部分铅、对同位素没有偏好时，两只 U–Pb 钟的读数都变低。若是最近失去的，R 不变；若是很久以前失去的，此后产生的铅 ²⁰⁷Pb 较少，所以 R 变小。无论哪种，t₇₆ 都不会升高。(b) 最近失去铀，或最近得到与晶体自身成分相同的铅，使两个 U–Pb 比按同一个因子缩放，R 不变。若铀是很久以前失去的，情况就不同：只有此后产生的、²⁰⁷Pb 较少的铅减少了，所以 R 升高，t₇₆ 读数偏老。(c) 得到比晶体自身更富 ²⁰⁷Pb 的放射成因铅，也会使 t₇₆ 升高。这样的铅来自铀—铅历史不同的储库（更老，或很早就与其铀分开）。这几类最近的扰动以及得到外来铅，会把两只 U–Pb 钟拉开；谐和性检验（第 5 节）与只用残留物就是为了抓住它们。很久以前失去铀、之后长期再生长，可能使晶体接近谐和，这是封闭性仍作为出口保留的原因之一。(d) 普通铅含 ²⁰⁴Pb，在锆石中作为本底扣除；在 Erg Chech 002 中由第 7 节的直线去掉，不需要对它的成分作任何假设。

**4.4 Lead made at one moment.** At a time s ago, uranium that today has ratio U had ²³⁵U/²³⁸U = e^{(λ235 − λ238) s}/U, and it was making ²⁰⁷Pb and ²⁰⁶Pb at the rates λ235 N₂₃₅ and λ238 N₂₃₈. So the lead being made then had

**4.4 某一时刻产生的铅。** 在 s 以前，今天比值为 U 的铀那时的 ²³⁵U/²³⁸U = e^{(λ235 − λ238) s}/U，它以 λ235 N₂₃₅ 与 λ238 N₂₃₈ 的速率产生 ²⁰⁷Pb 与 ²⁰⁶Pb。所以那时正在产生的铅的比值为

p(s) = (λ235/λ238) e^{(λ235 − λ238) s} / U,

the production ratio, which grows with s. Section 8 turns this into a bound that needs no closure.

即产生比，它随 s 增大。第 8 节把它变成一个不需要封闭性的界限。

**4.5 The clocks in numbers.** With the half-lives of section 2, λ238 = 0.693147 / 4468.3 = 1.551255 × 10⁻⁴ per Myr and λ235 = 0.693147 / 703.81 = 9.848499 × 10⁻⁴ per Myr, 6.35 times faster. The table gives the two U–Pb ratios, the lead clock R(t) and the production ratio p(s) at a few times, with U = 137.8288:

**4.5 用数字看这些钟。** 用第 2 节的半衰期，λ238 = 0.693147 / 4468.3 = 每 Myr 1.551255 × 10⁻⁴，λ235 = 0.693147 / 703.81 = 每 Myr 9.848499 × 10⁻⁴，快 6.35 倍。下表给出几个时刻的两个 U–Pb 比、铅钟 R(t) 与产生比 p(s)，U = 137.8288：

| t or s (Myr) · 时间（百万年） | ²⁰⁶Pb\*/²³⁸U = e^{λ238 t} − 1 | ²⁰⁷Pb\*/²³⁵U = e^{λ235 t} − 1 | R(t) | p(s) |
|---|---|---|---|---|
| 500 | 0.0807 | 0.636 | 0.0572 | 0.0697 |
| 1000 | 0.1678 | 1.677 | 0.0725 | 0.1056 |
| 2000 | 0.3638 | 6.169 | 0.1230 | 0.2421 |
| 3000 | 0.5926 | 18.19 | 0.2227 | 0.5551 |
| 4000 | 0.8599 | 50.39 | 0.4252 | 1.2727 |
| 4565.79 | 1.0305 | 88.71 | 0.6246 | 2.0352 |

Read across a row: in 4566 Myr a little more than half of the ²³⁸U present at the start has decayed (1.0305 lead atoms per remaining uranium atom, so 1.0305/2.0305 = 51 % of the original), while 88.7/89.7 = 98.9 % of the ²³⁵U is gone. Read down the R column: in the first 1000 Myr R rises from 0.046 (its value for the newest lead, λ235/(λ238 U)) to 0.073; between 4000 and 4566 Myr it rises by 0.20. The clock is steepest where this chapter needs it. At 4566 Myr a change of R by one part in 10⁴ moves t by 0.145 Myr, so the 5σ of the meteorite's line intercept (section 7), three parts in 10⁴, is worth 0.4 Myr. Every R(t) lies below p(t): lead accumulated since t is always poorer in ²⁰⁷Pb than the lead being made at t (section 8). At 4565.79 Myr, R = 0.6246; the same value of p is reached already at 3142 Myr. That gap, 1424 Myr, is what closure buys (section 9).

横着读一行：4566 Myr 里，起初的 ²³⁸U 衰变了一半多一点（每个剩下的铀原子对应 1.0305 个铅原子，即原有的 1.0305/2.0305 = 51 %），而 ²³⁵U 已消失 88.7/89.7 = 98.9 %。竖着读 R 一列：最初 1000 Myr 里 R 从 0.046（最新的铅的值，λ235/(λ238 U)）升到 0.073；在 4000 与 4566 Myr 之间升高 0.20。这只钟恰好在本章需要的地方最陡。在 4566 Myr，R 改变万分之一使 t 移动 0.145 Myr，所以陨石直线截距（第 7 节）的 5σ（万分之三）值 0.4 Myr。每个 R(t) 都低于 p(t)：自 t 以来累积的铅，总比 t 时刻正在产生的铅更贫 ²⁰⁷Pb（第 8 节）。在 4565.79 Myr，R = 0.6246；p 早在 3142 Myr 就达到同一个值。这 1424 Myr 的差，就是封闭性换来的（第 9 节）。

## 5. How the analyses are judged · 怎样评判分析

Every test and number below was fixed before the real ratios were used (README sections 2–4, 2026-12-29); two counting slips in the pre-registration are corrected in the log and change no rule.

下面每项检验与数值都是在用真实比值之前定下的（README 第 2–4 节，2026-12-29）；预注册中两处计数笔误在日志中改正，不改变任何规则。

**Concordance (zircons).** For each residue, the two U–Pb ratios with their errors and correlation give t₂₃₈, t₂₃₅ and the variance of their difference; to that variance we add each decay constant's own 1σ term (t σ<sub>λ</sub>/λ for each). The residue is concordant if |t₂₃₅ − t₂₃₈| ≤ 5σ_Δ. What this catches: a gain of foreign radiogenic lead, or a change in only one of the two decay rates, would pull the clocks apart. A recent loss of uranium moves the point outward along the same line through the origin that recent lead loss moves it inward, so it shows as discordance too. What it cannot catch: an equal fractional change of both decay rates moves no point off the curve at all, and an ancient loss of uranium followed by long regrowth can leave a point close to it (section 4.3 (b)); the latter would raise t₇₆, and it is covered only by the escape clause of closure. (A pull, used below, is an estimate's error in units of its own σ.)

**谐和性（锆石）。** 对每份残留物，两个 U–Pb 比及其误差与相关系数给出 t₂₃₈、t₂₃₅ 以及两者之差的方差；再在方差上加上每个衰变常数自己的 1σ 项（各为 t σ<sub>λ</sub>/λ）。若 |t₂₃₅ − t₂₃₈| ≤ 5σ_Δ，残留物为谐和的。它能抓住的：得到外来的放射成因铅，或只有一个衰变率改变，会把两只钟拉开。最近失去铀，使点沿与最近丢铅相同的过原点直线向外移动（丢铅是向内），所以同样表现为不谐和。它抓不住的：两个衰变率按相同比例改变，根本不使任何点离开曲线；很久以前失去铀、之后长期再生长，可能使点仍靠近曲线（第 4.3 节 (b)）；后者会使 t₇₆ 升高，只由封闭性这个出口覆盖。（下文的 pull 指一个估计值的误差以它自己的 σ 为单位。）

**The line (Erg Chech 002).** The straight line through the residues is fitted by the York (2004) method, which uses the errors of both ratios and their correlation. The fit's MSWD (mean square of weighted deviates) is about 1 if the points scatter only as much as their errors say. The line is accepted if MSWD ≤ 1 + 4√(2/ν), ν = n − 2 degrees of freedom, about four standard deviations of the MSWD's spread; when MSWD > 1, σ of the intercept is multiplied by √MSWD. If the gate failed, the line and everything after it would become measurement frontiers; no fraction is removed after the fact. Before the real data, the fit was run on 500 simulated sets of 22 points with the real error pattern and a known line: the intercept's pull averages 0.058 and the MSWD 0.996. The spread of the pulls is 1.12, so the York σ is about 12 % small for this error pattern; the 5σ margin is far larger, and this is recorded, not corrected.

**直线（Erg Chech 002）。** 过残留物的直线用 York（2004）方法拟合，它用到两个比值的误差及其相关系数。若点的离散只像误差所说的那么大，拟合的 MSWD（加权偏差的均方）约为 1。若 MSWD ≤ 1 + 4√(2/ν)（ν = n − 2 为自由度，约为 MSWD 分布的四个标准差），就接受这条直线；MSWD > 1 时截距的 σ 乘以 √MSWD。若没有通过门槛，这条直线及其后的一切都会成为测量边界；事后不去掉任何组分。在用真实数据之前，拟合在 500 组按真实误差模式生成、直线已知的 22 点模拟数据上跑过：截距的 pull 平均 0.058，MSWD 平均 0.996。pull 的标准差为 1.12，即在这种误差模式下 York σ 约小 12 %；5σ 的余量远大于此，记下而不改正。

**Intervals.** k = 5. Each lower bound takes the measured ratio and U at their −5σ ends, the two half-lives at the worst of their four ±5σ corners, and a systematic floor δ<sub>sys</sub> that lowers the ratio by 0.69 % before inversion (the same floor as Z00's X1, where it is 10 Myr at 4567 Myr). The floor covers what is not propagated: the spread of U (0.35 % across meteorite inclusions), fractionation and blank corrections (each below 0.05 %), the tracer calibration (below 0.03 %), the fractionation of lead isotopes by acid leaching (1–2 Myr, about 0.1 % in R; section 13), and the intermediate daughters (below 0.01 %). Then the largest downward shift of the bound among the pre-registered variants is subtracted: V1 adds the final leachates to the Erg Chech 002 residues; V2 uses one session at a time; V3 uses the Solar System average U = 137.786 ± 0.013 (2σ) instead of the rock's own; V4 tightens the zircon concordance test to 3σ; V5 admits concordant zircon leachates.

**区间。** k = 5。每个下限把测得的比值与 U 取到它们的 −5σ 端，两个半衰期取 ±5σ 四个角中最坏的一个，再在反解之前用系统误差下限 δ<sub>sys</sub> 把比值降低 0.69 %（与 Z00 X1 的下限相同，在那里它是 4567 Myr 处的 10 Myr）。下限覆盖没有传播的部分：U 的离散（陨石包体之间 0.35 %）、分馏与本底改正（各小于 0.05 %）、稀释剂校准（小于 0.03 %）、酸淋滤造成的铅同位素分馏（1–2 Myr，R 中约 0.1 %；第 13 节），以及中间子体（小于 0.01 %）。然后再减去预注册变体中下限向下移动最大的量：V1 在 Erg Chech 002 的残留物之外加入最终淋滤液；V2 一次只用一个时段；V3 用太阳系平均的 U = 137.786 ± 0.013（2σ）代替岩石自己的值；V4 把锆石的谐和判据收紧到 3σ；V5 纳入谐和的锆石淋滤液。

## 6. One crystal from the early Earth · 早期地球的一颗晶体

Of the 36 residues, 12 are concordant (Figure 1). Every one of the 36 has t₂₃₅ above t₂₃₈, the sign that recent lead loss gives (section 4.3 (a)): residues are cleaner than the fragments they came from, not perfect. The oldest concordant residue is RSES58 z6.10d: t₂₃₈ = 4141.06 Myr and t₂₃₅ = 4141.92 Myr, a difference of 0.85 ± 3.68 Myr, 0.23σ. Its lead clock reads t₇₆ = 4142.33 Myr. Our readings match the authors' printed dates to 0.013 Myr; that checks our reading of the columns, not the ages.

36 份残留物中 12 份是谐和的（图 1）。36 份全部是 t₂₃₅ 高于 t₂₃₈，这正是最近丢铅造成的符号（第 4.3 节 (a)）：残留物比它们所来自的碎片干净，但并不完美。最老的谐和残留物是 RSES58 z6.10d：t₂₃₈ = 4141.06 Myr，t₂₃₅ = 4141.92 Myr，相差 0.85 ± 3.68 Myr，即 0.23σ。它的铅钟读数 t₇₆ = 4142.33 Myr。我们的读数与作者印出的日期相差不超过 0.013 Myr；这核对的是我们对各列的读取，不是年龄。

**Reading one crystal, step by step.** For z6.10d the table gives ²⁰⁶Pb\*/²³⁸U = 0.901009 and ²⁰⁷Pb\*/²³⁵U = 58.0961. The first clock: ln(1 + 0.901009) = 0.642385, divided by λ238 = 1.551255 × 10⁻⁴ per Myr, t₂₃₈ = 4141.06 Myr. The second: ln(1 + 58.0961) = 4.079166, divided by λ235 = 9.848499 × 10⁻⁴, t₂₃₅ = 4141.92 Myr. Two clocks built from different isotopes, decaying at rates 6.35 times apart, read the same time to 0.85 Myr, two parts in 10⁴. The lead clock needs only the ratio ²⁰⁷Pb\*/²⁰⁶Pb\* = 0.4678563 and U = 137.818 (the zircon's uranium is not measured; 137.818 ± 0.045 (2σ) is the mean of zircons measured by others, which the laboratory used in its reduction; the floor of section 5 covers its spread): R U = 64.4790, and the t at which (e^{λ235 t} − 1)/(e^{λ238 t} − 1) = 64.4790 is found by bisection, t₇₆ = 4142.33 Myr (check: (e^{4.07957} − 1)/(e^{0.64258} − 1) = 58.1202/0.9014 = 64.479).

**逐步读一颗晶体。** 对 z6.10d，表中给出 ²⁰⁶Pb\*/²³⁸U = 0.901009，²⁰⁷Pb\*/²³⁵U = 58.0961。第一只钟：ln(1 + 0.901009) = 0.642385，除以 λ238 = 每 Myr 1.551255 × 10⁻⁴，t₂₃₈ = 4141.06 Myr。第二只：ln(1 + 58.0961) = 4.079166，除以 λ235 = 9.848499 × 10⁻⁴，t₂₃₅ = 4141.92 Myr。由不同同位素构成、衰变快慢相差 6.35 倍的两只钟，读出的时间相差 0.85 Myr，即万分之二。铅钟只需要比值 ²⁰⁷Pb\*/²⁰⁶Pb\* = 0.4678563 与 U = 137.818（锆石的铀没有测；137.818 ± 0.045（2σ）是别人测得的锆石平均值，实验室在归算中用了它，其离散由下限覆盖）：R U = 64.4790，使 (e^{λ235 t} − 1)/(e^{λ238 t} − 1) = 64.4790 的 t 用二分法求出，t₇₆ = 4142.33 Myr（核对：(e^{4.07957} − 1)/(e^{0.64258} − 1) = 58.1202/0.9014 = 64.479）。

**Is the agreement within errors?** The difference t₂₃₅ − t₂₃₈ = 0.85 Myr has σ = 3.68 Myr: from the errors of the two ratios (0.036 % and 0.042 % at 1σ, correlated with ρ = 0.86, which largely cancels in the difference) and from each decay constant's own 1σ (t × σ<sub>λ</sub>/λ: 4141 × 2.4/4468.3 = 2.2 Myr for ²³⁸U and 4141 × 0.48/703.81 = 2.8 Myr for ²³⁵U). The difference is 0.23σ. For contrast, z1.11d from another grain reads t₂₃₈ = 3908.5, t₂₃₅ = 3970.3 and t₇₆ = 4001.7 Myr: the difference is 61.8 ± 3.6 Myr, 17σ, and the order t₂₃₈ < t₂₃₅ < t₇₆ is the pattern of lead lost long after the crystal formed (section 4.3 (a)). Its lead clock, 4001.7, is still a lower bound on when its lead began to grow, but the test of section 5 sets it aside, because a crystal whose clocks disagree may also have gained lead.

**一致是否在误差之内？** 差 t₂₃₅ − t₂₃₈ = 0.85 Myr 的 σ = 3.68 Myr：来自两个比值的误差（1σ 为 0.036 % 与 0.042 %，相关系数 ρ = 0.86，在差中大部分抵消），以及每个衰变常数自己的 1σ（t × σ<sub>λ</sub>/λ：²³⁸U 为 4141 × 2.4/4468.3 = 2.2 Myr，²³⁵U 为 4141 × 0.48/703.81 = 2.8 Myr）。差为 0.23σ。作为对照，另一颗颗粒的 z1.11d 读数为 t₂₃₈ = 3908.5、t₂₃₅ = 3970.3、t₇₆ = 4001.7 Myr：差为 61.8 ± 3.6 Myr，17σ，而 t₂₃₈ < t₂₃₅ < t₇₆ 的顺序正是晶体形成很久以后丢铅的样式（第 4.3 节 (a)）。它的铅钟 4001.7 仍是其铅开始生长时间的下限，但第 5 节的检验把它放在一边，因为两只钟不一致的晶体也可能得到过铅。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z13/1-two-clocks.svg" width="720" alt="For each of 36 zircon residues the difference of its two uranium clocks with a five-sigma bar; twelve bars reach zero"></p>

**Figure 1.** The two uranium clocks of each Jack Hills zircon residue. A green point's 5σ bar reaches zero: its clocks agree. All 36 points lie above zero, as lead loss makes them. The arrow marks RSES58 z6.10d, the oldest concordant residue.<br>
**图 1** 每份杰克山锆石残留物的两只铀钟。绿点的 5σ 误差棒碰到零：两只钟一致。36 个点全部在零以上，丢铅就会使它们如此。箭头指向最老的谐和残留物 RSES58 z6.10d。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z13/5-concordia.svg" width="720" alt="The 36 zircon residues in the plane of the two uranium-lead ratios with the curve of equal clocks"></p>

**Figure 5.** The same 36 residues in the plane of the two U–Pb ratios. On the grey curve both clocks read the same age; it is marked every 200 Myr. A crystal that lost part of its lead recently moves along a straight line toward the origin, below and to the left of the curve, which is where the discordant residues sit.<br>
**图 5** 同样 36 份残留物，画在两个 U–Pb 比构成的平面上。在灰色曲线上两只钟读数相同，每 200 Myr 标一次。最近丢失部分铅的晶体沿直线向原点移动，落到曲线的左下方，不谐和的残留物正在那里。

**Result.** The lower end of z6.10d's lead clock: R at −5σ, U at 137.818 − 5 × 0.0225, the 0.69 % floor, central half-lives: 4129.8 Myr; the worst corner of the half-lives lowers it by 26.3 Myr to 4103.6 Myr. No variant lowers it (V4 keeps 8 concordant residues, V5 22 of 88 rows; z6.10d stays the oldest in both). In the ledger's integer arithmetic, rounded in the unfavourable direction, the entry `z13.zircon_age` states: the fragment's two clocks agree within 5σ, and it formed at least **4103.5 Myr** ago, or the decay rates were not constant over that time, or its U–Pb system was not closed.

**结果。** z6.10d 铅钟的下端：R 取 −5σ，U 取 137.818 − 5 × 0.0225，加 0.69 % 下限，中心半衰期：4129.8 Myr；半衰期最坏的角再使它降低 26.3 Myr，到 4103.6 Myr。没有变体使它更低（V4 留下 8 份谐和残留物，V5 在 88 行中有 22 份谐和；两者中 z6.10d 都仍是最老的）。在账本按不利方向取整的整数算术中，条目 `z13.zircon_age` 陈述：这块碎片的两只钟在 5σ 内一致，它形成于**至少 4103.5 Myr 之前**，或者那段时间里衰变率不恒定，或者它的 U–Pb 体系不封闭。

**Why the lead clock, and why the lower end.** For a concordant crystal the three clocks agree, and the bound could be built on any of them. The lead clock is used because the most common disturbance, lead loss, does not raise it (section 4.3 (a)), while it lowers both U–Pb clocks. The lower end goes step by step: R at −5σ, 0.4678563 − 5 × 0.0000642 = 0.4675353; the floor, × (1 − 0.0069) = 0.4643093; U at −5σ, 137.818 − 5 × 0.0225 = 137.7055; R U = 63.9380, which central half-lives read as 4129.83 Myr. The four corners of the half-lives at ±5σ give 4156.2, 4114.3, 4145.4 and 4103.56 Myr; the last, with the ²³⁸U half-life long (4480.3) and the ²³⁵U half-life short (701.41), is the worst.

**为什么用铅钟，为什么取下端。** 对谐和的晶体，三只钟一致，下限用哪一只都可以。用铅钟，是因为最常见的扰动——丢铅——不会使它升高（第 4.3 节 (a)），却会使两只 U–Pb 钟都变低。下端一步步得到：R 取 −5σ，0.4678563 − 5 × 0.0000642 = 0.4675353；下限，× (1 − 0.0069) = 0.4643093；U 取 −5σ，137.818 − 5 × 0.0225 = 137.7055；R U = 63.9380，在中心半衰期下读为 4129.83 Myr。半衰期 ±5σ 的四个角给出 4156.2、4114.3、4145.4 与 4103.56 Myr；最后一个（²³⁸U 半衰期取长端 4480.3，²³⁵U 取短端 701.41）最坏。

**What the fragment is.** The fragment is a piece of one grain, found in a metasedimentary rock that is itself much younger: the grain was eroded from an older rock, carried, and buried. What the entry dates is the moment the fragment's U–Pb system closed, which for zircon is when it crystallized or was last reset. That it crystallized in the Earth's crust is an inference (section 10).

**这块碎片是什么。** 这块碎片是一颗颗粒的一部分，发现于一块本身年轻得多的变质沉积岩中：这颗颗粒从更老的岩石中被剥蚀、搬运、埋藏。条目所定年的，是这块碎片的 U–Pb 体系封闭的时刻；对锆石来说，就是它结晶或最后一次被重置的时候。它结晶于地球的地壳，这是推断（第 10 节）。

<!-- data: clocks -->
**Data · 数据.** [`jack_hills_zircon_clocks`](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/viewer/jack_hills_zircon_clocks/train) (36 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/resolve/main/data/jack_hills_zircon_clocks.csv)): `fraction`, `pb206_u238`, `pb207_u235`, `t238_myr`, `t235_myr`, `delta_myr`, `sigma_delta_myr`, `concordant`, `t76_myr`, `t76_lower_myr`, `is_best`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. For RSES58 z6.10d: t₂₃₈ = ln(1 + `pb206_u238`) / (ln 2 / 4468.3) = 4141.06 Myr and t₂₃₅ = ln(1 + `pb207_u235`) / (ln 2 / 703.81) = 4141.92 Myr; `delta_myr` = 0.85 with `sigma_delta_myr` = 3.68, so the two clocks agree to 0.23σ.<br>对 RSES58 z6.10d：t₂₃₈ = ln(1 + `pb206_u238`) / (ln 2 / 4468.3) = 4141.06 Myr，t₂₃₅ = ln(1 + `pb207_u235`) / (ln 2 / 703.81) = 4141.92 Myr；`delta_myr` = 0.85，`sigma_delta_myr` = 3.68，所以两只钟相差 0.23σ。
2. Keep the rows with `concordant` true (12) and take the largest `t76_lower_myr`: 4103.56 Myr from the row with `is_best` true. The ledger states it as 4103.5 (section 6).<br>保留 `concordant` 为真的行（12 行），取最大的 `t76_lower_myr`：`is_best` 为真的那行给出 4103.56 Myr。账本写作 4103.5（第 6 节）。

*Explore · 探索*

- Change the concordance cut from 5σ to 3σ (variant V4 of the study). Which residue now sets the bound?<br>把谐和判据从 5σ 改成 3σ（研究的变体 V4）。现在由哪份残留物决定下限？
- Plot `delta_myr` / `t238_myr` for the concordant rows: that is exploration X1, the test of whether the two decay rates kept their ratio.<br>对谐和的行画出 `delta_myr` / `t238_myr`：这就是探索 X1，检验两个衰变率是否保持了它们的比。
- Plot `pb206_u238` against `pb207_u235` with the curve (e^{λ235 t} − 1, e^{λ238 t} − 1) (Figure 5). For the discordant rows, is it always t₂₃₈ < t₂₃₅ < t₇₆, the order lead loss gives?<br>以 `pb207_u235` 为横轴、`pb206_u238` 为纵轴作图，并画上曲线 (e^{λ235 t} − 1, e^{λ238 t} − 1)（图 5）。对不谐和的行，是不是总有 t₂₃₈ < t₂₃₅ < t₇₆，即丢铅给出的顺序？

</details>
<!-- /data -->

## 7. A meteorite's lead on one line · 一块陨石的铅落在一条直线上

The acid that cleans Erg Chech 002 also separates uranium from lead, so its U–Pb clocks cannot be read: the table's own U–Pb discordance runs from −2 % in residues to +97 % in leachates. Only lead is used. Lead in a fraction is a mixture of common lead, which contains ²⁰⁴Pb, and radiogenic lead, which contains none. In the plane x = ²⁰⁴Pb/²⁰⁶Pb, y = ²⁰⁷Pb/²⁰⁶Pb, every mixture of two leads lies on the straight line through them (both coordinates are ratios to the same isotope, ²⁰⁶Pb, so they mix linearly in proportion to each lead's ²⁰⁶Pb). If all fractions hold the same radiogenic lead mixed with one common lead in different proportions, they fall on one line, and its intercept at x = 0 is the ²⁰⁷Pb/²⁰⁶Pb of the radiogenic lead alone, whatever the common lead was.

清洗 Erg Chech 002 的酸也把铀与铅分开了，所以它的 U–Pb 钟读不出来：表中自己的 U–Pb 不谐和度从残留物的 −2 % 到淋滤液的 +97 %。这里只用铅。一份组分中的铅是普通铅（含 ²⁰⁴Pb）与放射成因铅（不含 ²⁰⁴Pb）的混合物。在 x = ²⁰⁴Pb/²⁰⁶Pb、y = ²⁰⁷Pb/²⁰⁶Pb 的平面上，两种铅的任何混合物都落在过它们的直线上（两个坐标都是对同一个同位素 ²⁰⁶Pb 的比，所以按每种铅中 ²⁰⁶Pb 的比例线性混合）。若所有组分含有同样的放射成因铅、以不同比例混有同一种普通铅，它们就落在一条直线上，直线在 x = 0 处的截距就是放射成因铅自身的 ²⁰⁷Pb/²⁰⁶Pb，不管普通铅是什么。

**Why the line is so short a reach.** The residues are almost pure radiogenic lead. Their ²⁰⁴Pb/²⁰⁶Pb runs from 1.24 × 10⁻⁵ (A170 14R) to 1.02 × 10⁻³ (A167 06R), against up to 0.034 in the first leachates, which carry most of the common lead. So the line is extended only a short way to x = 0: at the slope 3.96, the most radiogenic residue sits only 3.96 × 1.24 × 10⁻⁵ = 4.9 × 10⁻⁵ above the intercept, less than its own 2σ (1.6 × 10⁻³ for that small sample). The line's work is to subtract the little common lead that remains, using all 22 residues at once.

**为什么直线只需外推很短。** 残留物几乎是纯的放射成因铅。它们的 ²⁰⁴Pb/²⁰⁶Pb 从 1.24 × 10⁻⁵（A170 14R）到 1.02 × 10⁻³（A167 06R），而最早的淋滤液高达 0.034，大部分普通铅在那里。所以直线只需向 x = 0 外推很短一段：斜率 3.96 时，放射成因最高的残留物只比截距高 3.96 × 1.24 × 10⁻⁵ = 4.9 × 10⁻⁵，小于它自己的 2σ（这份小样品为 1.6 × 10⁻³）。直线的作用是用全部 22 份残留物一起，减去剩下的少量普通铅。

**What the York fit does.** Each point has an error in x and in y, and the two errors are correlated, because both ratios share ²⁰⁶Pb in the denominator. The York method finds the line that minimizes the sum, over the points, of the squared distance from point to line measured in units of that point's error ellipse. That sum divided by ν = 22 − 2 = 20 is the MSWD. If the errors are right and the points lie on one line, MSWD scatters around 1 with standard deviation √(2/ν) = 0.316, so the gate 1 + 4 × 0.316 = 2.265 is four standard deviations up. The fit gives 1.49: the points scatter √1.49 = 1.22 times as much as their stated errors, and the intercept's σ is multiplied by that factor.

**York 拟合做什么。** 每个点在 x 与 y 上都有误差，两者相关，因为两个比值的分母都是 ²⁰⁶Pb。York 方法找这样一条直线：各点到直线的距离（以该点误差椭圆为单位）的平方和最小。这个和除以 ν = 22 − 2 = 20 就是 MSWD。若误差正确且各点在一条直线上，MSWD 在 1 附近离散，标准差为 √(2/ν) = 0.316，所以门槛 1 + 4 × 0.316 = 2.265 是往上四个标准差。拟合给出 1.49：各点的离散是所给误差的 √1.49 = 1.22 倍，截距的 σ 就乘以这个因子。

**What the slope says, in passing.** Write the line as y = a + b x, with a the intercept and b the slope. The slope is set by the common lead the line removes: for a common lead with ²⁰⁶Pb/²⁰⁴Pb = A and ²⁰⁷Pb/²⁰⁴Pb = B the line through it and the intercept has slope (B/A − a) A = B − a A. Two cited compositions, not used for any result: the primordial lead of the Canyon Diablo troilite (A = 9.307, B = 10.294) would give 10.294 − 0.6246 × 9.307 = 4.48; present-day terrestrial lead (A ≈ 18.70, B ≈ 15.63) gives 15.63 − 0.6246 × 18.70 = 3.95. The fit's 3.96 ± 0.22 matches the second. The common lead left in the residues looks like lead of today's Earth, picked up in the desert or in the laboratory, not lead from the meteorite's birth. The line removes either kind without knowing which.

**顺便看看斜率说明什么。** 把直线写成 y = a + b x，a 是截距，b 是斜率。斜率由直线去掉的普通铅决定：若普通铅的 ²⁰⁶Pb/²⁰⁴Pb = A、²⁰⁷Pb/²⁰⁴Pb = B，过它与截距的直线斜率为 (B/A − a) A = B − a A。引用两个成分，不用于任何结果：Canyon Diablo 陨硫铁的原始铅（A = 9.307，B = 10.294）会给出 10.294 − 0.6246 × 9.307 = 4.48；今天地球上的铅（A ≈ 18.70，B ≈ 15.63）给出 15.63 − 0.6246 × 18.70 = 3.95。拟合的 3.96 ± 0.22 与后者相符。残留物里剩下的普通铅看起来是今天地球上的铅，在沙漠里或实验室里沾上的，而不是陨石诞生时的铅。直线不需要知道是哪一种，都能去掉。

**Result.** The 22 residues lie on one line: MSWD 1.49 against the gate 2.26 (Figure 2). The intercept is 0.6246108; its York σ, 3.04 × 10⁻⁵, times √1.49 is 3.72 × 10⁻⁵, and ±5σ gives **0.624425–0.624797**. This is the entry `z13.ec002_line`, a statement about measurements only; no decay enters it. Linearity is the only check of closure here, and it catches a mixture of more than two leads or a radiogenic ratio that differs between fractions; it cannot catch a disturbance that affected the whole rock alike.

**结果。** 22 份残留物落在一条直线上：MSWD 1.49，门槛 2.26（图 2）。截距为 0.6246108；它的 York σ 为 3.04 × 10⁻⁵，乘以 √1.49 得 3.72 × 10⁻⁵，±5σ 给出 **0.624425–0.624797**。这就是条目 `z13.ec002_line`，只是关于测量的陈述，不涉及衰变。直线性是这里唯一的封闭性检验，它能抓住两种以上铅的混合，或各组分之间不同的放射成因比；抓不住对整块岩石一样的扰动。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z13/2-isochron.svg" width="720" alt="All 55 Erg Chech 002 fractions on the lead plane with the residues' line, and the 22 residues enlarged with the intercept interval"></p>

**Figure 2.** Left: all 55 fractions of Erg Chech 002; the early leachates carry common lead and lie far up the line. Right: the 22 residues enlarged, with 2σ bars, and the line's 5σ intercept at x = 0 in gold.<br>
**图 2** 左：Erg Chech 002 全部 55 份组分；较早的淋滤液带着普通铅，位于直线远处。右：22 份残留物放大，附 2σ 误差棒；金色为直线在 x = 0 处截距的 5σ 区间。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z13/6-sessions.svg" width="720" alt="The Erg Chech 002 residues by laboratory session with each session's line and intercept"></p>

**Figure 6.** The residues by laboratory session. Each session's own line passes its own gate, but A170's is much steeper (9.0 ± 4.1 against 3.96 for all 22), and so its intercept falls lowest, 0.62390, with a 5σ range of ±0.0030. The variant V2 (one session at a time) is how this enters the bounds (section 11).<br>
**图 6** 按测量时段区分的残留物。每个时段自己的直线都通过自己的门槛，但 A170 的陡得多（9.0 ± 4.1，全部 22 份为 3.96），所以它的截距最低，0.62390，5σ 范围 ±0.0030。变体 V2（一次只用一个时段）就是这一效应进入下限的方式（第 11 节）。

<!-- data: line -->
**Data · 数据.** [`erg_chech_002_fractions`](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/viewer/erg_chech_002_fractions/train) (55 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/resolve/main/data/erg_chech_002_fractions.csv)): `fraction`, `session`, `pb204_pb206`, `pb207_pb206`, `rho`, `in_primary_fit`, `line_pull`; [`erg_chech_002_line_fits`](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/viewer/erg_chech_002_line_fits/train) (6 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/resolve/main/data/erg_chech_002_line_fits.csv)): `fit`, `n`, `intercept`, `intercept_sigma`, `mswd`, `gate`, `intercept_lo`, `intercept_hi`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Fit a York line to the 22 rows with `in_primary_fit` true (errors are 2σ percent: divide by 200 and multiply by the ratio). The intercept is 0.6246108 with σ 3.04 × 10⁻⁵, MSWD 1.49 against the gate 1 + 4√(2/20) = 2.26.<br>对 `in_primary_fit` 为真的 22 行拟合 York 直线（误差是 2σ 百分数：除以 200 再乘以比值）。截距 0.6246108，σ 3.04 × 10⁻⁵，MSWD 1.49，门槛 1 + 4√(2/20) = 2.26。
2. σ × √1.49 = 3.72 × 10⁻⁵; ± 5σ gives `intercept_lo` 0.624425 and `intercept_hi` 0.624797 in the `primary` row.<br>σ × √1.49 = 3.72 × 10⁻⁵；± 5σ 得到 `primary` 行的 `intercept_lo` 0.624425 与 `intercept_hi` 0.624797。

*Explore · 探索*

- Add the final leachates (`in_v1_fit`): the MSWD rises to 3.48 and the line fails its gate. Which session's leachates pull it?<br>加入最终淋滤液（`in_v1_fit`）：MSWD 升到 3.48，直线没有通过门槛。是哪个时段的淋滤液把它拉开？
- Drop the one residue with the largest ²⁰⁴Pb/²⁰⁶Pb. How much does the intercept move?<br>去掉 ²⁰⁴Pb/²⁰⁶Pb 最大的那份残留物。截距移动多少？
- Fit each `session` alone (rows `V2_A167`, `V2_A170`, `V2_UCD`; Figure 6). Why is A170's intercept the lowest and the least precise, though its residues look like the others?<br>对每个 `session` 单独拟合（`V2_A167`、`V2_A170`、`V2_UCD` 行；图 6）。A170 的残留物看起来和别的一样，为什么它的截距最低、精度最差？

</details>
<!-- /data -->

## 8. When the uranium made the lead, with no assumption about the rock · 铀在多久以前产生了这些铅：不对岩石作任何假设

Lead with no ²⁰⁴Pb is lead made by decay, and among the decays measured in the laboratory only uranium makes ²⁰⁶Pb and ²⁰⁷Pb in amounts that matter here (thorium makes ²⁰⁸Pb; the extinct curium-247 only adds to ²³⁵U, and that shows in U, which is measured). Now take any history at all: the lead made in one place or many, over one span or several, moved, mixed, partly lost. Lead made between s₁ and s₂ ago (s₁ < s₂) has

不含 ²⁰⁴Pb 的铅是衰变产生的铅；在实验室测过的衰变中，只有铀能以这里要紧的量产生 ²⁰⁶Pb 与 ²⁰⁷Pb（钍产生 ²⁰⁸Pb；已灭绝的锔-247 只增加 ²³⁵U，而这会反映在测得的 U 中）。现在取任何历史：铅在一处或多处、在一段或几段时间里产生，被搬动、混合、部分丢失。在 s₁ 与 s₂ 以前之间（s₁ < s₂）产生的铅，其比值为

²⁰⁷Pb/²⁰⁶Pb = (e^{λ235 s₂} − e^{λ235 s₁}) / (U (e^{λ238 s₂} − e^{λ238 s₁})) < p(s₂):

lead made in a window is poorer in ²⁰⁷Pb than the lead being made at the window's older end. Why: dividing both sides by e^{λ235 s₂} and writing u = s₂ − s₁ turns the inequality into λ238 (1 − e^{−λ235 u}) < λ235 (1 − e^{−λ238 u}), that is, (1 − e^{−x})/x falls as x grows, which holds because e^{−x} is convex and falling (its chords from 0 get shallower as they reach further). A mixture of lead from several windows has a ratio between theirs (a weighted mean with positive weights), so it too is below p at its oldest moment. Lost lead removes some of a window's lead and leaves the rest. So if lead with no ²⁰⁴Pb has ²⁰⁷Pb/²⁰⁶Pb = r, some of it was made at least

一段时间窗口中产生的铅，比窗口较老一端那一刻正在产生的铅更贫 ²⁰⁷Pb。理由：两边除以 e^{λ235 s₂}，记 u = s₂ − s₁，不等式就变成 λ238 (1 − e^{−λ235 u}) < λ235 (1 − e^{−λ238 u})，即 (1 − e^{−x})/x 随 x 增大而减小，这成立是因为 e^{−x} 是递减的凸函数（从 0 出发的弦伸得越远越平缓）。几个窗口的铅混合，比值介于它们之间（权重为正的加权平均），所以也低于它最老时刻的 p。丢失的铅只是去掉一个窗口中的一部分铅，剩下的不变。所以若不含 ²⁰⁴Pb 的铅的 ²⁰⁷Pb/²⁰⁶Pb = r，其中有一部分产生于至少

s\* = ln(r U λ238 / λ235) / (λ235 − λ238)

ago. This is proved in Lean (`made_before`, section 15.1) for one window; the step to mixtures and losses is the weighted-mean argument above. The only facts about the rock it uses are its lead line and its uranium ratio. It also uses that the uranium which made the lead had, today, the ratio U measured in the rock. If the rock stayed closed that is the same uranium; but this bound assumes no closure, and lead made elsewhere may have come from other uranium. The floor covers 0.69 % in U, twice the whole spread found among meteorite inclusions, yet that spread is measured in other objects, so it is evidence, not proof, for the uranium that made this lead. The ledger therefore keeps it as a third escape clause (amendment 1 after review; see the [log](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/log.md)). One more step is used: that the intercept is the composition of lead that exists. For a mixture of common lead and one radiogenic lead that is so. Three leads that happen to fall on one line could extrapolate past all of them, but the most radiogenic residue has ²⁰⁴Pb/²⁰⁶Pb = 1.24 × 10⁻⁵, so the line reaches beyond it by only 3.96 × 1.24 × 10⁻⁵ = 4.9 × 10⁻⁵ in ²⁰⁷Pb/²⁰⁶Pb (0.008 %), far inside the floor.

以前。这在 Lean 中对一个窗口证明了（`made_before`，第 15.1 节）；推广到混合与丢失，用的是上面的加权平均论证。它对这块岩石只用到两件事：它的铅直线与它的铀比。它还用到：产生这些铅的铀，今天的比值就是在岩石中测得的 U。岩石若封闭，那就是同一批铀；但这个界限不假定封闭，在别处产生的铅可能来自别的铀。下限覆盖 U 中 0.69 %，是陨石包体之间全部离散的两倍，但那个离散是在别的对象中测得的，对产生这些铅的铀只是证据，不是证明。所以账本把它保留为第三个出口（审稿后的修订 1，见[日志](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/log.md)）。还用到一步：截距是确实存在的铅的成分。对普通铅与一种放射成因铅的混合，这成立。碰巧落在一条直线上的三种铅可以外推到超出它们全部，但放射成因最高的残留物 ²⁰⁴Pb/²⁰⁶Pb = 1.24 × 10⁻⁵，直线超出它只有 3.96 × 1.24 × 10⁻⁵ = 4.9 × 10⁻⁵（²⁰⁷Pb/²⁰⁶Pb 的 0.008 %），远在下限之内。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z13/3-production-ratio.svg" width="720" alt="Production ratio and closed-system lead ratio against time, read at the Erg Chech 002 intercept"></p>

**Figure 3.** Gold: the ²⁰⁷Pb/²⁰⁶Pb of lead being made s ago. Green: of all lead made since t ago in a closed system. The intercept r meets the gold curve at s\* ≈ 3142 Myr and the green one at t ≈ 4566 Myr (central values; the bounds use the low ends). Any history of the lead lies at or below gold, so the gold reading needs no closure; the green one does.<br>
**图 3** 金色：s 以前正在产生的铅的 ²⁰⁷Pb/²⁰⁶Pb。绿色：封闭体系中自 t 以前起产生的全部铅的比值。截距 r 在 s\* ≈ 3142 Myr 处与金色曲线相交，在 t ≈ 4566 Myr 处与绿色曲线相交（中心值；下限用低端）。铅的任何历史都在金色曲线上或其下方，所以金色的读数不需要封闭性；绿色的需要。

**Result.** With the central values s\* = 3142.2 Myr. The intercept at −5σ and U at −5σ lower it by 0.5 Myr, the floor by 8.3 Myr (to 3133.3), the worst corner of the half-lives by 21.5 Myr (to 3111.8), and the largest variant (session A170 alone, section 11) by 6.9 Myr, to 3104.9 Myr; the ledger's integer arithmetic, rounding against us, states 3104.8. The entry `z13.lead_made_before` states: some of the lead in Erg Chech 002 was made by uranium at least **3104.8 Myr** ago, or the uranium decay rates were not constant, or the uranium that made that lead had a ²³⁸U/²³⁵U today more than 0.69 % below the rock's. No closure, no model of the rock, no model of where the lead came from.

**结果。** 取中心值，s\* = 3142.2 Myr。截距与 U 取 −5σ 使它降低 0.5 Myr，下限再降 8.3 Myr（到 3133.3），半衰期最坏的角降 21.5 Myr（到 3111.8），最大的变体（只用 A170 时段，第 11 节）降 6.9 Myr，到 3104.9 Myr；账本的整数算术按不利方向取整，写作 3104.8。条目 `z13.lead_made_before` 陈述：Erg Chech 002 中的一部分铅由铀在**至少 3104.8 Myr 之前**产生，或者铀的衰变率不恒定，或者产生这些铅的铀今天的 ²³⁸U/²³⁵U 比岩石的低 0.69 % 以上。不需要封闭性，不需要岩石的模型，也不需要铅从哪里来的模型。

<!-- data: made-before -->
**Data · 数据.** [`erg_chech_002_line_fits`](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/viewer/erg_chech_002_line_fits/train) (6 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/resolve/main/data/erg_chech_002_line_fits.csv)): `fit`, `intercept_lo`, `u238_u235`, `u238_u235_sigma`, `free_lower_myr`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. s* = ln(r U λ238 / λ235) / (λ235 − λ238). With r = `intercept_lo` × (1 − 0.0069) = 0.620117, U = 137.8288 − 5 × 0.0027 = 137.8153 and the central half-lives, s* = 3133.3 Myr; the worst corner of the half-lives gives `free_lower_myr` = 3111.8 in the `primary` row.<br>s* = ln(r U λ238 / λ235) / (λ235 − λ238)。取 r = `intercept_lo` × (1 − 0.0069) = 0.620117，U = 137.8288 − 5 × 0.0027 = 137.8153，中心半衰期，s* = 3133.3 Myr；半衰期取最坏的角，得到 `primary` 行的 `free_lower_myr` = 3111.8。
2. The smallest `free_lower_myr` over the rows is 3104.9 (V2_A170); in the ledger's integer arithmetic it is stated as 3104.8 (section 8).<br>各行中最小的 `free_lower_myr` 是 3104.9（V2_A170）；在账本的整数算术中写作 3104.8（第 8 节）。

*Explore · 探索*

- How large would the intercept have to be for s* to reach 4568 Myr? Is any lead on Earth or in a meteorite that rich in ²⁰⁷Pb?<br>截距要多大，s* 才能达到 4568 Myr？地球上或陨石里有没有那么富 ²⁰⁷Pb 的铅？
- Compute the ratio of all lead made from 4565.79 Myr ago to now, (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1)), and the production ratio p(s) at s = 3142.2 Myr. Why are they equal, and what does the gap between the two times mean?<br>计算从 4565.79 Myr 以前到现在产生的全部铅的比值 (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1))，以及 s = 3142.2 Myr 处的产生比 p(s)。它们为什么相等？两个时间之差意味着什么？

</details>
<!-- /data -->

## 9. When the rock formed · 这块岩石何时形成

If in addition Erg Chech 002 stayed closed since it last melted, a time t ago, then all its radiogenic lead was made in the one window from t ago to now, and r U = (e^{λ235 t} − 1)/(e^{λ238 t} − 1), the clock of section 4.2. Because that clock grows strictly with t (it is the window bound of section 8 applied twice: the newer lead is poorer than p at the dividing moment, the older lead richer, so adding older lead raises the ratio), a lower end of r gives a lower end of t.

如果 Erg Chech 002 还自上一次熔融（t 以前）以来一直封闭，那么它全部的放射成因铅都在从 t 以前到现在这一个窗口中产生，r U = (e^{λ235 t} − 1)/(e^{λ238 t} − 1)，即第 4.2 节的钟。因为这只钟随 t 严格增大（这是第 8 节的窗口界限用了两次：较新的铅比分界时刻的 p 贫，较老的铅比它富，所以加入较老的铅会使比值升高），r 的下端就给出 t 的下端。

**The reading, step by step.** Central values: a U = 0.6246108 × 137.8288 = 86.0894, and the t at which (e^{λ235 t} − 1)/(e^{λ238 t} − 1) = 86.0894 is 4565.79 Myr (check: 88.713/1.0305 = 86.09). The low end: the intercept at −5σ, 0.6244251; the floor, × (1 − 0.0069) = 0.6201165; U at −5σ, 137.8288 − 5 × 0.0027 = 137.8153; the product 85.4616 reads as 4555.18 Myr with central half-lives. Figure 7 shows the half-life corners at this fixed ratio.

**逐步读数。** 中心值：a U = 0.6246108 × 137.8288 = 86.0894，使 (e^{λ235 t} − 1)/(e^{λ238 t} − 1) = 86.0894 的 t 是 4565.79 Myr（核对：88.713/1.0305 = 86.09）。下端：截距取 −5σ，0.6244251；下限，× (1 − 0.0069) = 0.6201165；U 取 −5σ，137.8288 − 5 × 0.0027 = 137.8153；乘积 85.4616 在中心半衰期下读为 4555.18 Myr。图 7 给出这个固定比值下半衰期的各个角。

**What closure buys, and what can break it.** The same intercept read without closure gave 3142 Myr (section 8); read with it, 4566. Closure says the lead was made in one window, from the rock's formation to now; without it, the lead could have been made in any windows at all, and the bound must take the least favourable. Which failures of closure matter? Loss of lead at any time, and recent loss of uranium, do not raise R (section 4.3), so they make the reading too young or leave it as it was, and the bound stays true. Two failures would make it too old: uranium lost long ago (the lead made afterwards is then underweighted), and a gain of radiogenic lead from a reservoir with a different uranium–lead history (inherited lead). Linearity does not exclude either if it affected the whole rock alike. In both cases the lead is still lead made by uranium at least s\* ago, which is why section 8 keeps that weaker bound separately.

**封闭性换来了什么，又可能怎样被打破。** 同一个截距不假定封闭时读出 3142 Myr（第 8 节）；假定封闭时读出 4566。封闭性是说，铅在一个窗口里产生，从岩石形成到现在；没有它，铅可以在任何窗口里产生，下限只能取最不利的情形。哪些不封闭的情形要紧？任何时候丢铅，以及最近丢铀，都不会使 R 升高（第 4.3 节），读数偏年轻或不变，下限仍然成立。有两种情形会使读数偏老：很久以前丢铀（此后产生的铅于是权重偏低），以及得到来自铀—铅历史不同的储库的放射成因铅（继承铅）。若它们对整块岩石一样，直线性都排除不了。两种情形下，那些铅仍是由铀在至少 s\* 以前产生的铅，这正是第 8 节单独保留那个较弱下限的原因。

**Result.** Central age 4565.79 Myr; at 5σ with central half-lives, 4565.21–4566.36 Myr. The steps to the bound are in Figure 4: the intercept and U at −5σ (−0.6 Myr), the floor (−10.0), the worst corner of the half-lives (−27.8), and the largest variant (A170, −8.3). The entry `z13.solids_age` states: Erg Chech 002 formed at least **4519.1 Myr** ago, or the decay rates were not constant, or its U–Pb system was not closed. This redoes Z00's worked example X1 (4528.66 Myr for the calcium–aluminium-rich inclusions of Connelly et al. 2012, from a published age taken as given) with our own fit to measured ratios. The two bound different objects; Erg Chech 002 formed after those inclusions according to its authors, so no containment is required, and the pre-registered alarm (a bound above Connelly's 4567.30 Myr) did not ring.

**结果。** 中心年龄 4565.79 Myr；5σ、中心半衰期时为 4565.21–4566.36 Myr。到下限的各步见图 4：截距与 U 取 −5σ（−0.6 Myr）、下限（−10.0）、半衰期最坏的角（−27.8）、最大的变体（A170，−8.3）。条目 `z13.solids_age` 陈述：Erg Chech 002 形成于**至少 4519.1 Myr 之前**，或者衰变率不恒定，或者它的 U–Pb 体系不封闭。这用我们自己对测得比值的拟合，重做了 Z00 的示例 X1（由直接拿来的已发表年龄，对 Connelly 等 2012 的富钙铝包体得到 4528.66 Myr）。两者界定的是不同的对象；据作者，Erg Chech 002 形成于那些包体之后，所以不要求包含关系；预注册的警报（下限高于 Connelly 的 4567.30 Myr）没有响。

<!-- data: solid-age -->
**Data · 数据.** [`erg_chech_002_line_fits`](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/viewer/erg_chech_002_line_fits/train) (6 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time/resolve/main/data/erg_chech_002_line_fits.csv)): `fit`, `age_nominal_myr`, `solid_lower_myr`, `passes_gate`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. The `primary` row: `age_nominal_myr` = 4565.79 and `solid_lower_myr` = 4527.38. The smallest `solid_lower_myr` over the rows is 4519.11 (V2_A170); that is T<sub>solid</sub> = 4519.1 (section 9).<br>`primary` 行：`age_nominal_myr` = 4565.79，`solid_lower_myr` = 4527.38。各行中最小的 `solid_lower_myr` 是 4519.11（V2_A170）；这就是 T<sub>solid</sub> = 4519.1（第 9 节）。

*Explore · 探索*

- Replace U with the Solar System average of Connelly et al. 2012 (row `V3`): the age moves by 0.45 Myr. How large is that next to the half-lives' 27.8 Myr?<br>把 U 换成 Connelly 等 2012 的太阳系平均值（`V3` 行）：年龄移动 0.45 Myr。与半衰期的 27.8 Myr 相比有多大？
- Keep the `primary` low end and move only the ²³⁵U half-life to 701.41 Myr, then only the ²³⁸U half-life to 4480.3 Myr (Figure 7). Which costs more, and why?<br>保留 `primary` 的下端，只把 ²³⁵U 半衰期移到 701.41 Myr，再只把 ²³⁸U 半衰期移到 4480.3 Myr（图 7）。哪个代价更大？为什么？

</details>
<!-- /data -->

## 10. The age of the Earth and of the Sun stay on the frontier · 地球与太阳的年龄停在边界上

Three statements one would like to make need more than the data give, and they stay on the inference frontier with the premise that blocks each named:

人们想说的三句话需要比数据所给更多的东西，它们留在推理边界上，并写明各自卡在哪个前提上：

- `z13.age_plain`: Erg Chech 002 formed at least 4519.1 Myr ago, with neither escape clause. It needs the decay rates constant over 4.5 billion years (`E`) and the rock closed (`H`; section 7 says what linearity can and cannot show).
  `z13.age_plain`：Erg Chech 002 形成于至少 4519.1 Myr 之前，不带任何出口。它需要衰变率在 45 亿年里恒定（`E`）以及岩石封闭（`H`；第 7 节说明直线性能显示什么、不能显示什么）。
- `z13.sun_age`: the Sun is at least that old. It needs `z13.age_plain` and that the Sun formed no later than the solids that orbit it (`E`). This is Z00's X2, which this chapter does not move inside.
  `z13.sun_age`：太阳至少一样老。它需要 `z13.age_plain`，还需要太阳不晚于绕它运行的固体形成（`E`）。这是 Z00 的 X2，本章没有把它移入边界之内。
- `z13.earth_crust_age`: the Earth had solid crust at least 4103.5 Myr ago. It needs `z13.zircon_age` without escape clauses, and that the zircon grew in the Earth's crust (`H`: it is found in a sedimentary rock on Earth; where it grew is inferred from its chemistry, not measured here). The rock that now holds it is younger and is not dated here.
  `z13.earth_crust_age`：地球至少在 4103.5 Myr 之前就有固体地壳。它需要不带出口的 `z13.zircon_age`，还需要这颗锆石生长在地壳中（`H`：它出现在地球上的一块沉积岩中；它在哪里生长是由化学成分推断的，这里没有测量）。如今容纳它的岩石更年轻，这里没有定年。

**What would move each one inside.** These are not gaps in the arithmetic; each names a kind of evidence that a later unit could bring in.

**怎样才能把它们移入边界之内。** 这些不是算术上的缺口；每一条都对应一种证据，后面的单元可以引入。

- *Constant decay rates.* The test must not itself assume constancy. Section 14's X1 compares the two uranium clocks and cannot see a change of both by the same fraction. A stronger route compares clocks with different decay modes, alpha decay (uranium) against beta decay (rubidium-87, lutetium-176, rhenium-187), on the same old objects, each with a half-life counted in the laboratory. Some of those half-lives are themselves calibrated against U–Pb ages, which would make the test circular, so only the directly counted ones count. Research also uses evidence from far away: the light of distant supernovae fades at the rate of cobalt-56 decay measured in the laboratory. None of this is used here.
  *衰变率恒定。* 检验本身不能预设恒定。第 14 节的 X1 比较两只铀钟，看不到两者按同一比例的变化。更强的途径是在同样古老的对象上，比较不同衰变方式的钟：α 衰变（铀）对 β 衰变（铷-87、镥-176、铼-187），各用在实验室里计数得到的半衰期。其中一些半衰期本身是用 U–Pb 年龄校准的，那样检验就成了循环论证，所以只有直接计数得到的才算。研究还用远处的证据：遥远超新星的光按实验室测得的钴-56 衰变率变暗。这些在这里都没有用。
- *A closed meteorite.* Two independent clocks on the same rock, each with its own failure modes, that agree. For Erg Chech 002, short-lived chronometers (aluminium–magnesium) have also been measured, but those give ages only relative to another object, and the anchor brings its own assumptions (D3, section 13).
  *陨石封闭。* 在同一块岩石上，用两只各有其失效方式的独立的钟，并且它们一致。对 Erg Chech 002，也有人测了短寿命计时器（铝–镁），但它们只给出相对于另一个对象的年龄，而那个锚点带着它自己的假设（D3，第 13 节）。
- *The Sun and the solids.* That the Sun formed no later than the solids orbiting it is a statement about how the Solar System formed. Evidence for it comes from comparing the composition of the most primitive meteorites with the Sun's spectrum, and from the Sun's own structure. Z14, the Sun, is where that is taken up.
  *太阳与固体。* 太阳不晚于绕它运行的固体形成，这是关于太阳系如何形成的陈述。证据来自把最原始的陨石成分与太阳光谱对比，以及太阳自身的结构。这在 Z14（太阳）中讨论。
- *The Earth's crust.* That the Jack Hills grains grew in continental crust is read from their chemistry (trace elements, inclusions, oxygen isotopes), not measured here. Older grains from the same hills, near 4400 Myr, have been reported with other methods. The classical argument for the age of the Earth as a whole is Patterson's: lead from today's ocean sediments lies on the meteorites' line. It needs the Earth to have formed from the same lead at the same time, a further assumption.
  *地球的地壳。* 杰克山的颗粒生长在大陆地壳中，这是从它们的化学（微量元素、包裹体、氧同位素）读出的，这里没有测量。用其他方法测过的同一地区的颗粒更老，接近 4400 Myr。关于整个地球年龄的经典论证来自 Patterson：今天海洋沉积物中的铅落在陨石的直线上。这需要地球由同样的铅在同一时间形成，又是一个假设。

## 11. Where the widths come from · 宽度从哪里来

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z13/4-widths.svg" width="720" alt="Waterfall from the central age of Erg Chech 002 to the stated bound, step by step"></p>

**Figure 4.** From the central age of Erg Chech 002 to the stated bound, one step at a time. The measurement itself (intercept and U at 5σ) costs 0.6 Myr; the decay constants cost 27.8 Myr, the floor 10.0 and one session 8.3.<br>
**图 4** 从 Erg Chech 002 的中心年龄到陈述的下限，一步一步。测量本身（截距与 U 取 5σ）只占 0.6 Myr；衰变常数占 27.8 Myr，下限 10.0，一个时段 8.3。

The measurement is not what limits these bounds. The intercept is known to 6 parts in 10⁵ (3.72 × 10⁻⁵ / 0.6246), worth 0.4 Myr at 5σ. The half-lives are known to 5 and 7 parts in 10⁴ (2.4/4468.3 and 0.48/703.81), and at 5σ their worst corner costs 27.8 Myr. Of the variants, session A170 alone (13 residues) gives an intercept of 0.62390 ± 0.00061, 16 times less precise than all three sessions together, and its low end sets the variant shift (8.3 Myr for the age, 6.9 for s\*). The final leachates (V1) and the other U (V3) move the central age by only 0.17 and 0.45 Myr. To narrow the bounds, the laboratory half-lives would have to improve first; more meteorite lead of the same kind would change little.

限制这些下限的不是测量。截距的精度是 10⁵ 分之 6（3.72 × 10⁻⁵ / 0.6246），5σ 时相当于 0.4 Myr。半衰期的精度是 10⁴ 分之 5 与 7（2.4/4468.3 与 0.48/703.81），5σ 时它们最坏的角占 27.8 Myr。变体中，单独的 A170 时段（13 份残留物）给出截距 0.62390 ± 0.00061，比三个时段合在一起差 16 倍，它的低端决定了变体移动（年龄 8.3 Myr，s\* 6.9 Myr）。最终淋滤液（V1）与另一个 U（V3）只使中心年龄移动 0.17 与 0.45 Myr。要使下限变窄，首先要改进实验室的半衰期；再多同类的陨石铅帮助不大。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z13/7-corners.svg" width="720" alt="Grid of ages read from Erg Chech 002's low-end ratio with each half-life at its central value or five-sigma ends"></p>

**Figure 7.** The age read from one fixed ratio (the low end of Erg Chech 002, with the floor) as each half-life moves to its 5σ ends. Moving the ²³⁸U half-life alone changes the age by 5.4 Myr; moving the ²³⁵U half-life alone, by 22.4 Myr.<br>
**图 7** 由同一个固定比值（Erg Chech 002 的下端，含下限）读出的年龄，随每个半衰期移到其 5σ 两端而变化。单独移动 ²³⁸U 的半衰期，年龄变化 5.4 Myr；单独移动 ²³⁵U 的，变化 22.4 Myr。

**Why the ²³⁵U half-life matters most.** Its relative error is larger (0.48/703.81 = 0.068 % against 2.4/4468.3 = 0.054 %), and it enters more strongly: after 4566 Myr nearly all of the ²³⁵U has decayed, so the ²⁰⁷Pb\* in the numerator grows almost as e^{λ235 t}, while ²³⁸U is only half decayed, so its term is damped by the −1 in e^{λ238 t} − 1. Per unit of fractional error, the ²³⁵U half-life moves the age about 3.3 times as far as the ²³⁸U one; with its larger error, 22.4 against 5.4 Myr. A better laboratory measurement of the ²³⁵U half-life is the one improvement that would narrow every bound of this chapter. Research has refined the ratio of the two decay constants by assuming that concordant zircons stayed closed; that is the `H` this chapter keeps as an escape clause, and X1 (section 14) is the same comparison run the other way.

**为什么 ²³⁵U 的半衰期最要紧。** 它的相对误差更大（0.48/703.81 = 0.068 %，对 2.4/4468.3 = 0.054 %），而且影响更强：4566 Myr 以后 ²³⁵U 几乎全部衰变，分子中的 ²⁰⁷Pb\* 几乎按 e^{λ235 t} 增长；而 ²³⁸U 只衰变了一半，它的项被 e^{λ238 t} − 1 中的 −1 削弱。按单位相对误差计，²³⁵U 半衰期使年龄移动的量约为 ²³⁸U 的 3.3 倍；再加上它的误差更大，就是 22.4 对 5.4 Myr。更好的 ²³⁵U 半衰期实验室测量，是能让本章每个下限变窄的那一项改进。研究中曾在"谐和锆石保持封闭"的假定下改进两个衰变常数之比；那正是本章作为出口保留的 `H`，而 X1（第 14 节）就是反过来做的同一种比较。

## 12. What we now know, and what we do not · 我们现在知道什么，还不知道什么

Certain, from the published isotope ratios and the laboratory law of decay:

由已发表的同位素比与实验室的衰变定律，确定的有：

- the 22 residues of Erg Chech 002 lie on one lead line, with intercept 0.624425–0.624797;
  Erg Chech 002 的 22 份残留物落在一条铅直线上，截距 0.624425–0.624797；
- some of that lead was made by uranium at least 3104.8 Myr ago, or the decay rates were not constant, or that uranium had a ²³⁸U/²³⁵U more than 0.69 % below the rock's;
  其中一部分铅由铀在至少 3104.8 Myr 之前产生，或者衰变率不恒定，或者那些铀的 ²³⁸U/²³⁵U 比岩石的低 0.69 % 以上；
- Erg Chech 002 formed at least 4519.1 Myr ago, or the decay rates were not constant, or it was not closed;
  Erg Chech 002 形成于至少 4519.1 Myr 之前，或者衰变率不恒定，或者它不封闭；
- a Jack Hills zircon fragment, whose two uranium clocks agree, formed at least 4103.5 Myr ago, with the same two escape clauses.
  一块两只铀钟一致的杰克山锆石碎片形成于至少 4103.5 Myr 之前，带同样两个出口。

Not known from this chapter: the same ages without the escape clauses (`z13.age_plain`); the age of the Sun (`z13.sun_age`) or of the Earth's crust (`z13.earth_crust_age`); bounds narrower than about 30 Myr, which need better laboratory half-lives before anything else (section 11).

本章不知道的：去掉出口的同样年龄（`z13.age_plain`）；太阳的年龄（`z13.sun_age`）或地壳的年龄（`z13.earth_crust_age`）；比约 30 Myr 更窄的下限，这首先需要更好的实验室半衰期（第 11 节）。

## 13. Dialogue with research · 与研究的对话

**D1 · The meteorite's age as published (Krestianinov et al. 2023). Verdict: proved.** From 25 final leachates and residues the authors give Erg Chech 002 a Pb–Pb age of 4565.56 ± 0.12 Ma (Ma, mega-annum: millions of years before present, the same unit as our Myr ago). Under the same decay constants our fit of the residues gives 4565.79 Myr, with 5σ interval 4565.21–4566.36 Myr; their age lies inside it. Their interval is narrower because they quote 2σ and use more fractions; ours is 5σ.

**D1 · 论文给出的陨石年龄（Krestianinov 等 2023）。结论：证明。** 作者由 25 份最终淋滤液与残留物给出 Erg Chech 002 的 Pb–Pb 年龄 4565.56 ± 0.12 Ma（Ma 即百万年前，与我们的 Myr 以前同一单位）。在相同的衰变常数下，我们对残留物的拟合给出 4565.79 Myr，5σ 区间 4565.21–4566.36 Myr；他们的年龄在区间之内。他们的区间更窄，因为他们给的是 2σ，并用了更多组分；我们的是 5σ。

Where the 0.23 Myr between the two central values comes from: the authors' 25 analyses include final leachates, and our variant V1, which adds the final leachates to the residues, moves our central value down by 0.17 Myr, to 4565.62. The choice of fractions accounts for most of the difference; the rest is well inside either error.

两个中心值之间的 0.23 Myr 从哪里来：作者的 25 次分析包括最终淋滤液，而我们的变体 V1 在残留物之外加入最终淋滤液，使我们的中心值降低 0.17 Myr，到 4565.62。组分的选择解释了大部分差别；剩下的部分远在两边的误差之内。

**D2 · Leaching bias (Amelin et al. 2025). Verdict: extended.** Amelin et al. report that acid leaching can fractionate radiogenic lead isotopes, biasing ages by 1–2 Myr between leachates and residues, and irregularly between the leaching steps of Erg Chech 002. Our variant V1 measures the same effect in the same data: adding the final leachates to the residues moves the central age by 0.17 Myr and raises MSWD from 1.49 to 3.48, so the leachates do not share the residues' line. The floor, 10.0 Myr at this age, covers the shift.

**D2 · 淋滤偏差（Amelin 等 2025）。结论：扩展。** Amelin 等报告酸淋滤会使放射成因铅同位素分馏，使淋滤液与残留物之间的年龄偏差 1–2 Myr，在 Erg Chech 002 的各淋滤步骤之间则不规则。我们的变体 V1 在同一份数据中测量同一效应：在残留物之外加入最终淋滤液，使中心年龄移动 0.17 Myr，MSWD 由 1.49 升到 3.48，所以淋滤液不在残留物的直线上。在这个年龄处 10.0 Myr 的下限覆盖了这一移动。

**D3 · Time zero (Desch et al. 2023). Verdict: beyond the frontier.** Desch et al. argue that the Solar System's oldest solids formed 4568.7 Myr ago, older than the Pb–Pb ages of calcium–aluminium-rich inclusions, by tying Pb–Pb ages of igneous meteorites to the decay of aluminium-26 under the assumption that ²⁶Al was spread evenly. Their time zero lies above our lower bound, 4519.1 Myr, as it must if both are right. It rests on a short-lived chronometer, its homogeneity (`H`) and the dating of the first solids, none of which is earned here.

**D3 · 时间零点（Desch 等 2023）。结论：在边界之外。** Desch 等认为太阳系最老的固体形成于 4568.7 Myr 之前，比富钙铝包体的 Pb–Pb 年龄更老；他们在铝-26 分布均匀的假设下，把火成陨石的 Pb–Pb 年龄与 ²⁶Al 的衰变联系起来。他们的时间零点高于我们的下限 4519.1 Myr，两者都对的话必然如此。它依赖一种短寿命计时器、它的均匀性（`H`）以及对最初固体的定年，这些这里都没有挣得。

How the ²⁶Al route works, in brief. Aluminium-26 decays to magnesium-26 with a half-life of about 0.7 Myr, so it was alive only in the first few million years. A rock that formed while it was alive keeps excess ²⁶Mg in proportion to its aluminium, and the size of that excess gives the time since the inclusions formed, if every place started with the same ²⁶Al/²⁷Al. Pairing such relative ages with Pb–Pb ages of the same igneous meteorites (Erg Chech 002 among them) transfers an absolute age back to the inclusions. Each step carries an assumption this chapter has not earned, so D3 stays beyond the frontier, and its only contact with our bound is that 4568.7 lies above 4519.1.

²⁶Al 路线的简要原理。铝-26 以约 0.7 Myr 的半衰期衰变为镁-26，所以它只在最初几百万年里存在。在它还存在时形成的岩石，保留与其铝含量成比例的过剩 ²⁶Mg；若各处起初的 ²⁶Al/²⁷Al 相同，这个过剩的大小就给出自包体形成以来的时间。把这种相对年龄与同一批火成陨石（包括 Erg Chech 002）的 Pb–Pb 年龄配对，就能把绝对年龄传回包体。每一步都带着本章没有得到的假设，所以 D3 停在边界之外；它与我们下限的唯一联系是 4568.7 高于 4519.1。

**Context: other ages of the first solids.** The oldest Pb–Pb ages measured are those of calcium–aluminium-rich inclusions, 4567.30 ± 0.16 Myr (Connelly et al. 2012, the starting point of Z00's example X1) and 4568.2 Myr in another inclusion measured with an assumed uranium ratio (Bouvier and Wadhwa 2010). Their difference, about 1 Myr, comes largely from the uranium ratio used, which shows why this chapter measures U in the same rock or covers it with a floor. All of these lie above this chapter's bound, 4519.1 Myr, as they must if the inclusions formed no later than Erg Chech 002. The bound is 46.7 Myr below the central age, and section 11 shows where those 46.7 Myr come from.

**背景：最初固体的其他年龄。** 测得的最老 Pb–Pb 年龄属于富钙铝包体：4567.30 ± 0.16 Myr（Connelly 等 2012，Z00 示例 X1 的出发点），另一份用假定铀同位素比测得的包体为 4568.2 Myr（Bouvier 与 Wadhwa 2010）。两者相差约 1 Myr，主要来自所用的铀同位素比，这说明了为什么本章在同一块岩石里测 U，或者用下限覆盖它。这些年龄都高于本章的下限 4519.1 Myr；如果那些包体不晚于 Erg Chech 002 形成，必然如此。下限比中心年龄低 46.7 Myr，这 46.7 Myr 从哪里来见第 11 节。

## 14. Exploration · 探索

**X1 · Do the two uranium clocks keep the same rate?** If the decay rates varied over time, a crystal closed t ago would read t₂₃₈ = (∫ λ238 ds)/λ238,lab and t₂₃₅ = (∫ λ235 ds)/λ235,lab, integrals over the past t. So (t₂₃₅ − t₂₃₈)/t₂₃₈ in a crystal that nothing disturbed measures how far the two rates, averaged over four billion years, departed from their laboratory ratio. Over the 12 concordant residues the value ranges from 0.0002 to 0.0039, weighted mean +0.00195; the laboratory decay constants alone allow σ = 0.00087. All are positive, which recent lead loss explains (section 4.3 (a)); the residue closest to zero, z6.10d, gives 0.00021 ± 0.00089. If z6.10d was undisturbed, the two rates kept their laboratory ratio over 4.1 billion years to within 5 × 0.00089 = 0.45 %. That "if" is an `H`, which is why this is exploration and changes no entry. It is also why the escape clause "or the rates were not constant" cannot be removed by this test: a change of both rates by the same fraction leaves the ratio, and every point, where it was.

**X1 · 两只铀钟的快慢一样吗？** 若衰变率随时间变化，t 以前封闭的晶体读数为 t₂₃₈ = (∫ λ238 ds)/λ238,实验室 与 t₂₃₅ = (∫ λ235 ds)/λ235,实验室，积分取过去 t 的时间。所以在未受扰动的晶体中，(t₂₃₅ − t₂₃₈)/t₂₃₈ 衡量两个衰变率在四十亿年平均下偏离实验室比值多少。12 份谐和残留物的值在 0.0002 到 0.0039 之间，加权平均 +0.00195；单是实验室衰变常数就允许 σ = 0.00087。全部为正，最近的丢铅可以解释（第 4.3 节 (a)）；最接近零的 z6.10d 给出 0.00021 ± 0.00089。如果 z6.10d 没有受过扰动，两个衰变率在 41 亿年里保持实验室比值，误差在 5 × 0.00089 = 0.45 % 以内。这个"如果"是 `H`，所以这是探索，不改变任何条目。这也是这个检验不能去掉"或者衰变率不恒定"这一出口的原因：两个衰变率按相同比例改变，比值不变，每个点也都留在原处。

**X2 · The first line (Patterson 1956).** Patterson measured lead in five meteorites, three stony and two iron, and found their ²⁰⁷Pb/²⁰⁴Pb and ²⁰⁶Pb/²⁰⁴Pb on one line. Transcribed from his scanned table and fitted with equal weights (he gave no errors), the slope is 0.6026 ± 0.0090; with today's half-lives and U = 137.818 the slope gives 4513.5 Myr, and its 2σ range is 4469–4556 Myr. Five points without stated errors carry a 2σ range of about 90 Myr; one meteorite measured today carries a 5σ range of 1.2 Myr. Patterson's own number was 4.55 ± 0.07 Gyr.

**X2 · 第一条直线（Patterson 1956）。** Patterson 测量了五块陨石（三块石陨石、两块铁陨石）中的铅，发现它们的 ²⁰⁷Pb/²⁰⁴Pb 与 ²⁰⁶Pb/²⁰⁴Pb 落在一条直线上。从他的扫描表格中录入、等权拟合（他没有给出误差），斜率为 0.6026 ± 0.0090；用今天的半衰期与 U = 137.818，这个斜率给出 4513.5 Myr，2σ 范围 4469–4556 Myr。五个没有标明误差的点带来约 90 Myr 的 2σ 范围；今天测量的一块陨石带来的 5σ 范围是 1.2 Myr。Patterson 自己的数是 4.55 ± 0.07 Gyr。

How a slope of 207/204 against 206/204 becomes an age: in that plane every lead is a mixture of one primordial lead and radiogenic lead, and the slope of the meteorites' line is ΔPb207/ΔPb206, the radiogenic ²⁰⁷Pb/²⁰⁶Pb itself, the same R(t) as section 7's intercept in the other plane. Patterson's 0.6026 against our 0.6246 is a difference of 3.7 %, 2.4 times his σ; with the clock of section 4 it is 52 Myr. Our line is one meteorite and 22 measured residues; his was five meteorites of different kinds, which also assumes they all formed at one time from one lead, an assumption the single-rock line of section 7 does not need.

207/204 对 206/204 的斜率怎样变成年龄：在那个平面上，每份铅都是一种原始铅与放射成因铅的混合，陨石直线的斜率是 ΔPb207/ΔPb206，即放射成因的 ²⁰⁷Pb/²⁰⁶Pb 本身，与第 7 节另一平面上的截距是同一个 R(t)。Patterson 的 0.6026 对我们的 0.6246，相差 3.7 %，是他 σ 的 2.4 倍；用第 4 节的钟换算为 52 Myr。我们的直线是一块陨石、22 份测得的残留物；他的是五块不同种类的陨石，这还假定它们都在同一时间由同一种铅形成，而第 7 节单块岩石的直线不需要这个假设。

## 15. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

Kinds of input: **M** mathematics, **O** observation, **L** a laboratory law (K04, the half-lives), **DER** a certain entry of the ledger, **E** extrapolation, **H** hypothesis. Each certain entry has a Lean 4 module that checks its logical structure and that no E or H premise is needed. For the three dated entries the E premise (constant rates) and the H premises (closure; for `z13.lead_made_before`, that the uranium which made the lead had the rock's ratio) appear as disjuncts of the conclusion, as in Z00's X1. Each module splits the bound into the lower end under central decay constants and the largest shift the half-lives' ±5σ corners produce, in tenths of a Myr; each Lean threshold is bound to the saved results by a `NUM[...]` tag, and the arithmetic is checked by `test_conclusions.py`.

输入的类别：**M** 数学，**O** 观测，**L** 实验室定律（K04，半衰期），**DER** 账本中的确定条目，**E** 外推，**H** 假设。每个确定条目都有一个 Lean 4 模块，检查它的逻辑结构以及不需要任何 E 或 H 前提。对三个定年的条目，E 前提（衰变率恒定）与 H 前提（封闭性；对 `z13.lead_made_before` 是产生铅的铀具有岩石的比值）作为结论的析取支出现，与 Z00 的 X1 一样。每个模块把下限拆成中心衰变常数下的下端与半衰期 ±5σ 各角造成的最大移动，以 0.1 Myr 为单位；每个 Lean 阈值由 `NUM[...]` 标签绑定到保存的结果，算术由 `test_conclusions.py` 核对。

| Entry · 条目 | Kind · 种类 | Section · 章节 | Lean |
|---|---|---|---|
| `z13.zircon_age` | certain · 确定 (O, L, M) | 6 | [ZirconAge.lean](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/ledger/ZirconAge.lean) |
| `z13.ec002_line` | certain · 确定 (O, M) | 7 | [Ec002Line.lean](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/ledger/Ec002Line.lean) |
| `z13.lead_made_before` | certain · 确定 (DER, O, L, M) | 8 | [LeadMadeBefore.lean](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/ledger/LeadMadeBefore.lean) |
| `z13.solids_age` | certain · 确定 (DER, O, L, M) | 9 | [SolidsAge.lean](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/ledger/SolidsAge.lean) |
| `z13.age_plain` | inference frontier · 推理边界 (DER; E, H) | 10 | — |
| `z13.sun_age` | inference frontier · 推理边界 (DER; E) | 10 | — |
| `z13.earth_crust_age` | inference frontier · 推理边界 (DER; H) | 10 | — |
| `z13.dlg_ec002_age` | dialogue: proved · 对话：证明 | 13 | — |
| `z13.dlg_leaching` | dialogue: extended · 对话：扩展 | 13 | — |
| `z13.dlg_time_zero` | dialogue: beyond the frontier · 对话：在边界之外 | 13 | — |

### 15.1 The argument spine in Lean · Lean 中的论证主线

The ledger modules above check each entry's premises and their kinds. The two steps of sections 8 and 9, from a lead ratio to a time, are also written out in [`spine/Spine/Z13.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z13.lean), in Lean 4 with its mathematics library, Mathlib, as for Z11 and Z12. The fits (sections 6 and 7) are numerical and are not redone in Lean: their results enter as named hypotheses, and the test (`tests/test_spine.py`) checks that the formulas Lean reasons about are the ones `run.py` computes with.

上面的账本模块检查每个条目的前提及其类别。第 8、9 节的两步，从铅的比值到时间，还写在 [`spine/Spine/Z13.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z13.lean) 中，用 Lean 4 及其数学库 Mathlib，与 Z11、Z12 一样。拟合（第 6、7 节）是数值计算，不在 Lean 中重做：它们的结果作为有名字的假设进入；测试（`tests/test_spine.py`）核对 Lean 所推理的公式就是 `run.py` 计算时用的公式。

**Proved in Lean.** The convexity of the exponential gives, for 0 < b < a and u > 0, a (e^{bu} − 1) < b (e^{au} − 1) (`slope_up`) and b (1 − e^{−au}) < a (1 − e^{−bu}) (`slope_down`). From these: lead made in a window is poorer in ²⁰⁷Pb than the production ratio at its older end (`newer_poorer`) and richer than that at its newer end (`older_richer`). The first gives section 8's bound s\* (`made_before`). Both together show that the closed-system clock (`clock`) grows strictly with age (`clock_strictMono`), so a closed rock whose clock reads at least the clock of t₀ is at least t₀ old (`age_from_clock`). The final theorem `scale_of_time` joins them.

**在 Lean 中证明了的。** 指数函数的凸性给出：对 0 < b < a 与 u > 0，a (e^{bu} − 1) < b (e^{au} − 1)（`slope_up`），b (1 − e^{−au}) < a (1 − e^{−bu})（`slope_down`）。由此：一个窗口中产生的铅，比它较老一端的产生比更贫 ²⁰⁷Pb（`newer_poorer`），比较新一端的更富（`older_richer`）。前者给出第 8 节的界限 s\*（`made_before`）。两者合起来说明封闭体系的钟（`clock`）随年龄严格增大（`clock_strictMono`），所以钟的读数至少为 t₀ 的钟的封闭岩石至少 t₀ 老（`age_from_clock`）。最终定理 `scale_of_time` 把它们连起来。

**What the final theorem still needs.** `scale_of_time` has these hypotheses, and no others:
- `a`, `b`, `U`, `r`, `rlo`, `s₁`, `s₂`, `t`, `t₀`: the decay rates of ²³⁵U and ²³⁸U, today's ²³⁸U/²³⁵U, the line's intercept and its low end, the window of section 8, the age and the reading of section 9.
- `hb`, `hab`: 0 < b < a, the two rates positive and ²³⁵U faster (K04). Constancy of the rates is in the very form of the clocks: a and b are single numbers.
- `hU`, `hrlo`, `hlo`: U > 0, the low end positive and at most the intercept (DER `z13.ec002_line`, section 7).
- `hfree`: the lead of the intercept was made by uranium of today's ratio U in the window from s₂ ago to s₁ ago (section 8). One window: mixtures and losses follow by the weighted-mean step of section 8, written in prose. That U is the rock's own (to the 0.69 % floor) is the third escape clause of `z13.lead_made_before`.
- `hclosed`: the rock stayed closed since t ago, so that window is from t ago to now (section 9). Only the second conclusion uses it.
- `ht₀`: t₀ is where the clock reads the low end, r<sub>lo</sub> U, or less.

Then the uranium made lead at least log(r<sub>lo</sub> U b/a)/(a − b) ago, and the rock is at least t₀ old. No hypothesis gives an age; the numbers 3104.8 and 4519.1 come from evaluating these formulas at the study's numbers, which the ledger modules check.

**最终定理还需要什么。** `scale_of_time` 有下面这些假设，没有别的：
- `a`、`b`、`U`、`r`、`rlo`、`s₁`、`s₂`、`t`、`t₀`：²³⁵U 与 ²³⁸U 的衰变率、今天的 ²³⁸U/²³⁵U、直线的截距及其低端、第 8 节的窗口、第 9 节的年龄与读数。
- `hb`、`hab`：0 < b < a，两个衰变率为正且 ²³⁵U 更快（K04）。衰变率恒定体现在钟的形式本身中：a 与 b 是单个的数。
- `hU`、`hrlo`、`hlo`：U > 0，低端为正且不超过截距（DER `z13.ec002_line`，第 7 节）。
- `hfree`：截距所代表的铅由今天比值为 U 的铀在从 s₂ 以前到 s₁ 以前的窗口中产生（第 8 节）。这里是一个窗口：混合与丢失由第 8 节的加权平均一步推出，用文字写出。U 就是岩石自己的（到 0.69 % 下限为止），是 `z13.lead_made_before` 的第三个出口。
- `hclosed`：岩石自 t 以前起一直封闭，所以那个窗口是从 t 以前到现在（第 9 节）。只有第二个结论用到它。
- `ht₀`：t₀ 处钟的读数不超过低端 r<sub>lo</sub> U。

于是铀至少在 log(r<sub>lo</sub> U b/a)/(a − b) 以前产生了铅，岩石至少 t₀ 老。没有哪个假设给出年龄；3104.8 与 4519.1 这两个数，是在研究的数值上计算这些公式得到的，由账本模块核对。

## 16. The data of this chapter, open to explore · 本章的数据，公开供你探索

<!-- datasets:begin -->

The tables this chapter computed are published as an open dataset: **[oopus/astrolab-z13-scale-of-time](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time)**. Each can be previewed and downloaded there (Parquet and CSV), with the same description as below. The raw upstream files are not redistributed; the dataset's `provenance.csv` lists every request with its sha256.

本章算出的表公开为一个数据集：**[oopus/astrolab-z13-scale-of-time](https://huggingface.co/datasets/oopus/astrolab-z13-scale-of-time)**。每张表都可以在那里预览和下载（Parquet 与 CSV），说明与下面相同。上游原始文件不再分发；数据集中的 `provenance.csv` 列出每个请求及其 sha256。

### `jack_hills_zircon_clocks` · Two uranium clocks and the lead clock of 36 Jack Hills zircon residues · 36 份杰克山锆石残留物的两只铀钟与铅钟

One row per acid-cleaned zircon residue measured by Keller et al. (2019): its measured ratios with their errors and correlation, and every reading the study computed from them: the two uranium clocks t₂₃₈ and t₂₃₅, their difference and its σ, whether they agree within 5σ, the lead clock t₇₆ and its lower end, and the authors' own dates for comparison. The oldest concordant residue, RSES58 z6.10d, gives T_zircon = 4103.5 Myr. Figure 1 of the article. Used in sections 6 and 14 (Figure 1); 36 rows.

Keller 等（2019）测量的每份经酸清洗的锆石残留物一行：测得的比值及其误差与相关系数，以及研究由它们算出的每个读数：两只铀钟 t₂₃₈ 与 t₂₃₅、它们的差及其 σ、两者是否在 5σ 内一致、铅钟 t₇₆ 及其下端，以及作者自己的日期供对照。最老的谐和残留物 RSES58 z6.10d 给出 T_zircon = 4103.5 Myr。文章图 1。用于第 6、14 节（图 1）；共 36 行。

**Source · 来源.** [Keller et al. 2019, Geochronology 1, 85: CA-ID-TIMS table 'Jack Hills TIMS ReportTable.csv' (GitHub brenhinkeller/JackHillsTIMS-TEA)](https://github.com/brenhinkeller/JackHillsTIMS-TEA/tree/61a38039f17896cb84bee54b368526f2a8e37cca) · Keller 等 2019，Geochronology 1, 85：CA-ID-TIMS 表“Jack Hills TIMS ReportTable.csv”（GitHub brenhinkeller/JackHillsTIMS-TEA）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Read 'Jack Hills TIMS ReportTable.csv' at commit 61a38039 of brenhinkeller/JackHillsTIMS-TEA: a row with an empty second column names the grain set (RSES58, RSES59, RSES60, RSES100); each other row is one fraction, with columns 19 (²⁰⁶Pb/²⁰⁴Pb), 20–21 (²⁰⁶Pb*/²³⁸U and its 2σ %), 22–23 (²⁰⁷Pb*/²³⁵U), 24–25 (²⁰⁷Pb*/²⁰⁶Pb*) and 32 (the correlation ρ of the two U–Pb ratios); columns 1, 5 and 9 are the authors' own dates, kept only to check our reading (largest difference 0.013 Myr).
2. Keep the residues: fractions whose label has no leachate suffix (L1, L2, L3), 36 of them. A residue is what remains of a fragment after the acid has removed the damaged parts that lose lead.
3. Clocks (README 4.2): t₂₃₈ = ln(1 + ²⁰⁶Pb*/²³⁸U)/λ238, t₂₃₅ = ln(1 + ²⁰⁷Pb*/²³⁵U)/λ235, and t₇₆ solves ²⁰⁷Pb*/²⁰⁶Pb* = (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1)) with U = 137.818, by bisection; λ = ln 2 / half-life, half-lives 4468.3 ± 2.4 and 703.81 ± 0.48 Myr (Jaffey et al. 1971). Concordant: |t₂₃₅ − t₂₃₈| ≤ 5 σ<sub>Δ</sub>, σ<sub>Δ</sub> from the two ratios' errors with ρ and both decay constants' 1σ.
4. Lower ends (README 4.5): the ratio at −5σ, U at its −5σ end, the ratio lowered by the floor 0.69 %, and the worst of the four corners of the two half-lives at ±5σ. free_lower is the bound s* that needs no closure (section 8 of the article) for the same ratio.
5. What is observation and what is ours: the ratios are the authors' measurements (ID-TIMS with the EARTHTIME tracer, blank subtracted, U = 137.818 assumed for ²³⁵U); every age, difference and bound is computed by the study.

<!-- -->

1. 读取 brenhinkeller/JackHillsTIMS-TEA 在提交 61a38039 时的“Jack Hills TIMS ReportTable.csv”：第二列为空的行给出颗粒组（RSES58、RSES59、RSES60、RSES100）；其余每行是一份组分，第 19 列（²⁰⁶Pb/²⁰⁴Pb）、20–21 列（²⁰⁶Pb*/²³⁸U 及其 2σ 百分误差）、22–23 列（²⁰⁷Pb*/²³⁵U）、24–25 列（²⁰⁷Pb*/²⁰⁶Pb*）与第 32 列（两个 U–Pb 比的相关系数 ρ）；第 1、5、9 列是作者自己的日期，只用来核对我们的读取（最大差 0.013 Myr）。
2. 保留残留物：标签没有淋滤液后缀（L1、L2、L3）的组分，共 36 份。残留物是酸去掉会丢铅的受损部分之后，碎片剩下的部分。
3. 时钟（README 4.2）：t₂₃₈ = ln(1 + ²⁰⁶Pb*/²³⁸U)/λ238，t₂₃₅ = ln(1 + ²⁰⁷Pb*/²³⁵U)/λ235，t₇₆ 用二分法解 ²⁰⁷Pb*/²⁰⁶Pb* = (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1))，U = 137.818；λ = ln 2 / 半衰期，半衰期 4468.3 ± 2.4 与 703.81 ± 0.48 Myr（Jaffey 等 1971）。谐和：|t₂₃₅ − t₂₃₈| ≤ 5 σ<sub>Δ</sub>，σ<sub>Δ</sub> 由两个比值的误差（含 ρ）与两个衰变常数的 1σ 得到。
4. 下端（README 4.5）：比值取 −5σ，U 取它的 −5σ 端，比值再按 0.69 % 的下限降低，两个半衰期取 ±5σ 四个角中最坏的一个。free_lower 是对同一比值不需要封闭性的界限 s*（文章第 8 节）。
5. 哪些是观测、哪些是我们的：比值是作者的测量（ID-TIMS，EARTHTIME 稀释剂，扣除本底，求 ²³⁵U 时假定 U = 137.818）；每个年龄、差与下限都由本研究算出。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `grain_set` | — | Grain set of the sample (RSES58, RSES59, RSES60, RSES100). | 样品的颗粒组（RSES58、RSES59、RSES60、RSES100）。 | 4 distinct; most common: RSES100 (15), RSES58 (10), RSES60 (8), RSES59 (3) |
| `fraction` | — | Fraction label: grain, fragment and step (e.g. z6.10d). | 组分标签：颗粒、碎片与步骤（如 z6.10d）。 | 36 distinct; most common: z1.11b (1), z1.11d (1), z1.18 (1), z2.18 (1) |
| `pb206_u238` | — | Radiogenic ²⁰⁶Pb*/²³⁸U. Observation. | 放射成因 ²⁰⁶Pb*/²³⁸U。观测。 | 0.661677 … 0.854258 … 0.901009 |
| `pb206_u238_err_pct_2s` | % | Its 2σ error in percent. Observation. | 它的 2σ 百分误差。观测。 | 0.032406 … 0.0600655 … 0.420592 |
| `pb207_u235` | — | Radiogenic ²⁰⁷Pb*/²³⁵U. Observation. | 放射成因 ²⁰⁷Pb*/²³⁵U。观测。 | 24.6961 … 50.4971 … 59.3265 |
| `pb207_u235_err_pct_2s` | % | Its 2σ error in percent. Observation. | 它的 2σ 百分误差。观测。 | 0.0479907 … 0.0740884 … 0.442758 |
| `rho` | — | Correlation of the errors of the two U–Pb ratios. Observation. | 两个 U–Pb 比误差的相关系数。观测。 | 0.690464 … 0.845101 … 0.992312 |
| `pb207_pb206` | — | Radiogenic ²⁰⁷Pb*/²⁰⁶Pb*. Observation. | 放射成因 ²⁰⁷Pb*/²⁰⁶Pb*。观测。 | 0.270817 … 0.428398 … 0.478223 |
| `pb207_pb206_err_pct_2s` | % | Its 2σ error in percent. Observation. | 它的 2σ 百分误差。观测。 | 0.00892923 … 0.0231878 … 0.0897613 |
| `pb206_pb204` | — | Measured ²⁰⁶Pb/²⁰⁴Pb: how little common lead the fraction holds. Observation. | 测得的 ²⁰⁶Pb/²⁰⁴Pb：组分中普通铅有多少。观测。 | 1217.69 … 7238.68 … 98975.6 |
| `t238_myr` | Myr | The ²⁰⁶Pb*/²³⁸U clock. Ours. | ²⁰⁶Pb*/²³⁸U 钟。我们的。 | 3273.66 … 3980.55 … 4141.06 |
| `t235_myr` | Myr | The ²⁰⁷Pb*/²³⁵U clock. Ours. | ²⁰⁷Pb*/²³⁵U 钟。我们的。 | 3296.28 … 4002.16 … 4162.84 |
| `t76_myr` | Myr | The ²⁰⁷Pb*/²⁰⁶Pb* clock with U = 137.818. Ours. | U = 137.818 时的 ²⁰⁷Pb*/²⁰⁶Pb* 钟。我们的。 | 3310.06 … 4011.21 … 4174.79 |
| `delta_myr` | Myr | t₂₃₅ − t₂₃₈. Ours. | t₂₃₅ − t₂₃₈。我们的。 | 0.852 … 22.4575 … 63.234 |
| `sigma_delta_myr` | Myr | 1σ of that difference, decay constants included. Ours. | 该差的 1σ，含衰变常数。我们的。 | 2.877 … 3.549 … 5.383 |
| `z_delta` | σ | delta_myr / sigma_delta_myr. Ours. | delta_myr / sigma_delta_myr。我们的。 | 0.232 … 6.4435 … 17.121 |
| `concordant` | — | True if \|z_delta\| ≤ 5. Ours. | \|z_delta\| ≤ 5 时为真。我们的。 | 2 distinct; most common: False (24), True (12) |
| `t76_lower_myr` | Myr | Lower end of t₇₆ (ratio and U at −5σ, floor, worst corner of the half-lives). Ours. | t₇₆ 的下端（比值与 U 取 −5σ、下限、半衰期最坏的角）。我们的。 | 3273.28 … 3973.07 … 4136 |
| `free_lower_myr` | Myr | Bound s* from the same ratio with no closure assumed. Ours. | 同一比值、不假定封闭时的界限 s*。我们的。 | 2107.65 … 2658.2 … 2790.04 |
| `author_t238_myr` | Myr | The authors' ²⁰⁶Pb/²³⁸U date. Observation (theirs), for comparison only. | 作者的 ²⁰⁶Pb/²³⁸U 日期。作者的，只作对照。 | 3273.67 … 3980.56 … 4141.08 |
| `author_t235_myr` | Myr | The authors' ²⁰⁷Pb/²³⁵U date, for comparison only. | 作者的 ²⁰⁷Pb/²³⁵U 日期，只作对照。 | 3296.28 … 4002.16 … 4162.84 |
| `author_t76_myr` | Myr | The authors' ²⁰⁷Pb/²⁰⁶Pb date, for comparison only. | 作者的 ²⁰⁷Pb/²⁰⁶Pb 日期，只作对照。 | 3310.06 … 4011.2 … 4174.78 |
| `is_best` | — | True for the concordant residue with the largest t76_lower_myr (it sets T_zircon). | t76_lower_myr 最大的谐和残留物为真（它决定 T_zircon）。 | 2 distinct; most common: False (35), True (1) |

</details>

### `erg_chech_002_fractions` · Lead isotope ratios of the 55 acid-leached fractions of Erg Chech 002 · Erg Chech 002 的 55 份酸淋滤组分的铅同位素比

One row per fraction of the meteorite Erg Chech 002 measured by Krestianinov et al. (2023): session, leaching step, ²⁰⁴Pb/²⁰⁶Pb and ²⁰⁷Pb/²⁰⁶Pb with their errors and correlation, which fit uses it, and its distance from the primary line in absolute terms and in σ. The 22 residues define the line whose intercept every bound of the chapter starts from. Figure 2 of the article. Used in sections 7, 8, 9 and 11 (Figures 2 and 3); 55 rows.

Krestianinov 等（2023）测量的陨石 Erg Chech 002 的每份组分一行：测量时段、淋滤步骤、²⁰⁴Pb/²⁰⁶Pb 与 ²⁰⁷Pb/²⁰⁶Pb 及其误差与相关系数、哪个拟合用它，以及它离主直线的距离（绝对值与以 σ 计）。22 份残留物定出那条直线，本章的每个下限都从它的截距出发。文章图 2。用于第 7、8、9、11 节（图 2、图 3）；共 55 行。

**Source · 来源.** [Krestianinov et al. 2023, Nat. Commun. 14, 4940: Supplementary Data, sheet 'U-Pb data table' (Erg Chech 002)](https://doi.org/10.1038/s41467-023-40026-6) · Krestianinov 等 2023，Nat. Commun. 14, 4940：补充数据“U-Pb data table”表（Erg Chech 002）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Read the sheet 'U-Pb data table' of the Supplementary Data xlsx (PMC open-access copy of PMC10465487) from row 4: a row with no ratio names the session (A167, A170, UCD); each other row is one fraction with columns 6–7 (²⁰⁴Pb/²⁰⁶Pb and 2σ %), 8–9 (²⁰⁷Pb/²⁰⁶Pb and 2σ %) and 10 (ρ). The table's age and U–Pb columns are not used. 55 fractions.
2. Selection: residue = label ending in R (22: A167 five, A170 thirteen, UCD four); final leachate = label containing W2b (19). The primary fit uses the residues; variant V1 adds the final leachates (41).
3. York (2004) straight line with correlated errors through the selected fractions; when MSWD > 1 the intercept's σ is multiplied by √MSWD; the gate is MSWD ≤ 1 + 4 √(2/ν), ν = n − 2. The intercept at ²⁰⁴Pb/²⁰⁶Pb = 0 is the ²⁰⁷Pb/²⁰⁶Pb of lead with no ²⁰⁴Pb.
4. line_residual = ²⁰⁷Pb/²⁰⁶Pb − (a + b · ²⁰⁴Pb/²⁰⁶Pb) for the primary line (a, b); line_pull divides it by √(σ<sub>y</sub>² + b² σ<sub>x</sub>² − 2 b ρ σ<sub>x</sub> σ<sub>y</sub>) with the 1σ errors.

<!-- -->

1. 从第 4 行读取补充数据 xlsx（PMC10465487 的 PMC 开放获取副本）中的“U-Pb data table”表：没有比值的行给出测量时段（A167、A170、UCD）；其余每行是一份组分，第 6–7 列（²⁰⁴Pb/²⁰⁶Pb 及 2σ 百分误差）、8–9 列（²⁰⁷Pb/²⁰⁶Pb 及 2σ 百分误差）与第 10 列（ρ）。表中的年龄与 U–Pb 列不用。共 55 份。
2. 选择：残留物 = 标签以 R 结尾（22 份：A167 五份、A170 十三份、UCD 四份）；最终淋滤液 = 标签含 W2b（19 份）。主拟合用残留物；变体 V1 再加最终淋滤液（41 份）。
3. 用 York（2004）含相关误差的直线拟合所选组分；MSWD > 1 时截距的 σ 乘以 √MSWD；门槛为 MSWD ≤ 1 + 4 √(2/ν)，ν = n − 2。²⁰⁴Pb/²⁰⁶Pb = 0 处的截距是不含 ²⁰⁴Pb 的铅的 ²⁰⁷Pb/²⁰⁶Pb。
4. line_residual = ²⁰⁷Pb/²⁰⁶Pb − (a + b · ²⁰⁴Pb/²⁰⁶Pb)，(a, b) 为主直线；line_pull 再除以 √(σ<sub>y</sub>² + b² σ<sub>x</sub>² − 2 b ρ σ<sub>x</sub> σ<sub>y</sub>)，用 1σ 误差。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `fraction` | — | Fraction label from the table (session, aliquot and step: W1a, W1b, W2a, W2b leachates, R residue). | 表中的组分标签（时段、分样与步骤：W1a、W1b、W2a、W2b 为淋滤液，R 为残留物）。 | 55 distinct; most common: A167 01 W1a (1), A167 02 W1a (1), A167 01 W1b (1), A167 02 W1b (1) |
| `session` | — | Laboratory session: A167 or A170 (the authors' session codes) or UCD (University of California, Davis). | 测量时段：A167 或 A170（作者的时段代码），或 UCD（加州大学戴维斯分校）。 | 3 distinct; most common: A170 (26), A167 (25), UCD (4) |
| `phase` | — | The table's phase code for the fraction. | 表中该组分的物相代码。 | 4 distinct; most common: Px (28), WR (19), cPx (4), Plag (4) |
| `pb204_pb206` | — | Measured ²⁰⁴Pb/²⁰⁶Pb. Observation. | 测得的 ²⁰⁴Pb/²⁰⁶Pb。观测。 | 1.23608e-05 … 0.000725213 … 0.0339655 |
| `pb204_pb206_err_pct_2s` | % | Its 2σ error in percent. Observation. | 它的 2σ 百分误差。观测。 | 0.0876694 … 50.44 … 2733.15 |
| `pb207_pb206` | — | Measured ²⁰⁷Pb/²⁰⁶Pb. Observation. | 测得的 ²⁰⁷Pb/²⁰⁶Pb。观测。 | 0.62456 … 0.62804 … 0.765418 |
| `pb207_pb206_err_pct_2s` | % | Its 2σ error in percent. Observation. | 它的 2σ 百分误差。观测。 | 0.0342342 … 0.150728 … 2.6966 |
| `rho` | — | Correlation of the two ratios' errors. Observation. | 两个比值误差的相关系数。观测。 | 0.357588 … 0.966634 … 0.998766 |
| `residue` | — | True for a residue (label ends in R). | 残留物（标签以 R 结尾）为真。 | 2 distinct; most common: False (33), True (22) |
| `final_leachate` | — | True for a final leachate (W2b). | 最终淋滤液（W2b）为真。 | 2 distinct; most common: False (36), True (19) |
| `in_primary_fit` | — | Used in the primary line (the residues). | 用于主直线（残留物）。 | 2 distinct; most common: False (33), True (22) |
| `in_v1_fit` | — | Used in variant V1 (residues and final leachates). | 用于变体 V1（残留物与最终淋滤液）。 | 2 distinct; most common: True (41), False (14) |
| `line_residual` | — | Distance in ²⁰⁷Pb/²⁰⁶Pb from the primary line. Ours. | 以 ²⁰⁷Pb/²⁰⁶Pb 计离主直线的距离。我们的。 | -0.00116928 … 0.00018241 … 0.0075552 |
| `line_pull` | σ | That distance in units of the fraction's own σ. Ours. | 以该组分自身 σ 计的距离。我们的。 | -2.02181 … 0.990034 … 38.7825 |

</details>

### `erg_chech_002_line_fits` · The primary line and five variant lines of Erg Chech 002, with the bounds each gives · Erg Chech 002 的主直线与五条变体直线，以及各自给出的下限

One row per straight-line fit: the pre-registered primary fit and the variants V1 (final leachates added), V2 (one session at a time) and V3 (the Solar System average uranium ratio). Each row gives the intercept with its σ before and after the MSWD inflation, the slope, MSWD and its gate, the 5σ interval of the intercept, the uranium ratio used, the central age and the two lower bounds. The largest drop of a variant bound below the primary one is the variant part of every stated bound (Figure 4). Used in sections 7, 9, 11 and 13 (Figure 4); 6 rows.

每个直线拟合一行：预注册的主拟合，以及变体 V1（加最终淋滤液）、V2（逐个时段）与 V3（太阳系平均的铀比）。每行给出截距及其在MSWD 放大前后的 σ、斜率、MSWD 及其门槛、截距的 5σ 区间、所用的铀比、中心年龄与两个下限。变体下限比主下限低得最多的量，就是每个陈述下限中的变体部分（图 4）。用于第 7、9、11、13 节（图 4）；共 6 行。

**Source · 来源.** [Krestianinov et al. 2023, Nat. Commun. 14, 4940: Supplementary Data, sheet 'U-Pb data table' (Erg Chech 002)](https://doi.org/10.1038/s41467-023-40026-6) · Krestianinov 等 2023，Nat. Commun. 14, 4940：补充数据“U-Pb data table”表（Erg Chech 002）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. York (2004) straight line with correlated errors through the selected fractions; when MSWD > 1 the intercept's σ is multiplied by √MSWD; the gate is MSWD ≤ 1 + 4 √(2/ν), ν = n − 2. The intercept at ²⁰⁴Pb/²⁰⁶Pb = 0 is the ²⁰⁷Pb/²⁰⁶Pb of lead with no ²⁰⁴Pb.
2. age_nominal_myr inverts the intercept with central U and half-lives. solid_lower_myr and free_lower_myr take the intercept and U at −5σ, the floor 0.69 % and the worst corner of the half-lives at ±5σ (README 4.5); solid_lower assumes closure, free_lower does not (article sections 8–9).

<!-- -->

1. 用 York（2004）含相关误差的直线拟合所选组分；MSWD > 1 时截距的 σ 乘以 √MSWD；门槛为 MSWD ≤ 1 + 4 √(2/ν)，ν = n − 2。²⁰⁴Pb/²⁰⁶Pb = 0 处的截距是不含 ²⁰⁴Pb 的铅的 ²⁰⁷Pb/²⁰⁶Pb。
2. age_nominal_myr 用中心的 U 与半衰期反解截距。solid_lower_myr 与 free_lower_myr 把截距与 U 取 −5σ，加 0.69 % 的下限，半衰期取 ±5σ 中最坏的角（README 4.5）；solid_lower 假定封闭，free_lower 不假定（文章第 8–9 节）。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `fit` | — | primary, V1, V2_A167, V2_A170, V2_UCD or V3. | primary、V1、V2_A167、V2_A170、V2_UCD 或 V3。 | 6 distinct; most common: primary (1), V1 (1), V3 (1), V2_A167 (1) |
| `change` | — | What the fit changes, in English. | 拟合改变了什么（英文）。 | 6 distinct; most common: residues only, all three sessions, U = 137.8288 (pre-registered) (1), residues plus the final leachates (W2b) (1), U = 137.786 ± 0.013 (2σ), the Solar System average of Connelly et al. 2012, instead of the rock's own (1), residues of session A167 only (1) |
| `change_zh` | — | The same in Chinese. | 同上（中文）。 | 6 distinct; most common: 只用残留物，三个时段，U = 137.8288（预注册） (1), 残留物加最终淋滤液（W2b） (1), U 取 Connelly 等 2012 的太阳系平均值 137.786 ± 0.013（2σ），而不是这块岩石自己的 (1), 只用 A167 时段的残留物 (1) |
| `n` | — | Number of fractions in the fit. | 拟合中的组分数。 | 4 … 17.5 … 41 |
| `intercept` | — | ²⁰⁷Pb/²⁰⁶Pb at ²⁰⁴Pb/²⁰⁶Pb = 0. Ours. | ²⁰⁴Pb/²⁰⁶Pb = 0 处的 ²⁰⁷Pb/²⁰⁶Pb。我们的。 | 0.6239 … 0.624559 … 0.624611 |
| `intercept_sigma_york` | — | Its 1σ from the York fit. | York 拟合给出的 1σ。 | 1.78618e-05 … 4.34479e-05 … 0.000479125 |
| `intercept_sigma` | — | Its 1σ after multiplying by √MSWD when MSWD > 1. | MSWD > 1 时乘以 √MSWD 之后的 1σ。 | 3.32973e-05 … 4.68085e-05 … 0.000608503 |
| `slope` | — | Slope of the line. | 直线的斜率。 | 3.93304 … 4.26369 … 9.01351 |
| `mswd` | — | Mean square of weighted deviates. | 加权偏差的均方（MSWD）。 | 0.0155248 … 1.49045 … 3.47511 |
| `gate` | — | 1 + 4 √(2/(n − 2)). | 1 + 4 √(2/(n − 2))。 | 1.90582 … 2.48526 … 5 |
| `passes_gate` | — | mswd ≤ gate. | mswd ≤ gate。 | 2 distinct; most common: True (5), False (1) |
| `intercept_lo` | — | intercept − 5 intercept_sigma. | intercept − 5 intercept_sigma。 | 0.620858 … 0.624335 … 0.624425 |
| `intercept_hi` | — | intercept + 5 intercept_sigma. | intercept + 5 intercept_sigma。 | 0.624704 … 0.624829 … 0.626943 |
| `u238_u235` | — | ²³⁸U/²³⁵U used. | 所用的 ²³⁸U/²³⁵U。 | 137.786 … 137.829 … 137.829 |
| `u238_u235_sigma` | — | Its 1σ. | 它的 1σ。 | 0.0027 … 0.0027 … 0.0065 |
| `age_nominal_myr` | Myr | Central closed-system age. | 封闭体系的中心年龄。 | 4564.14 … 4565.51 … 4565.79 |
| `solid_lower_myr` | Myr | Lower bound assuming closure, before the variant shift. | 假定封闭的下限，未减变体移动。 | 4519.11 … 4526.91 … 4527.38 |
| `free_lower_myr` | Myr | Bound s* with no closure, before the variant shift. | 不假定封闭的界限 s*，未减变体移动。 | 3104.92 … 3111.41 … 3111.8 |

</details>

<!-- datasets:end -->

## Progress · 研究进展

Changes of result only; how each came about is in the [log](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/log.md).

只记结果的变化；每项变化的来由见[日志](https://github.com/sudoghut/astrolab/blob/main/studies/016-z13-scale-of-time/log.md)。

- 2026-12-29: first results. From the published isotope ratios of 36 Jack Hills zircon residues (Keller et al. 2019) and 22 Erg Chech 002 residues (Krestianinov et al. 2023), with the laboratory half-lives: the meteorite's lead was made by uranium at least 3104.8 Myr ago with no closure assumed; the meteorite formed at least 4519.1 Myr ago and the zircon fragment at least 4103.5 Myr ago, each certain as a disjunction (or the decay rates were not constant, or the system was not closed). Knowledge block K04 verified as a laboratory law.
  2026-12-29：首批结果。由 36 份杰克山锆石残留物（Keller 等 2019）与 22 份 Erg Chech 002 残留物（Krestianinov 等 2023）的已发表同位素比，加上实验室半衰期：陨石中的铅由铀在至少 3104.8 Myr 之前产生，不假定封闭性；陨石形成于至少 4519.1 Myr 之前，锆石碎片形成于至少 4103.5 Myr 之前，各自作为析取式确定（或者衰变率不恒定，或者体系不封闭）。知识块 K04 作为实验室定律得到核实。
- 2026-12-29, amendment 1 after independent review: the no-closure bound (section 8) also assumes that the uranium which made the lead had the rock's isotope ratio; that is now its third escape clause. The number, 3104.8 Myr, is unchanged.
  2026-12-29，独立审稿后的修订 1：不假定封闭的界限（第 8 节）还假定产生铅的铀具有岩石的同位素比；这现在是它的第三个出口。数值 3104.8 Myr 不变。
- 2026-12-29: chapter expanded with worked numbers, three more figures (concordia, session lines, half-life corners) and the context of each frontier; after a reader review, sections 4.3, 5 and 9 now say that uranium lost long ago raises the lead clock (covered by the closure escape clause). No result changed.
  2026-12-29：本章扩写，加入算例、另外三幅图（谐和图、各时段直线、半衰期各角）以及每条边界的背景；读者审阅后，第 4.3、5、9 节现在说明很久以前丢失的铀会使铅钟升高（由封闭性这一出口覆盖）。结果没有改变。
