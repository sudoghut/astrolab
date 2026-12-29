# Zero-assumption Z13 · The scale of time · 零预设 Z13 · 时间的刻度

> Bilingual in one file: each English paragraph is followed by its Chinese counterpart; English is authoritative (rule for the zero-assumption series, AGENTS.md section 2). Web page online: [https://sudoghut.github.io/astrolab/studies/016-z13-scale-of-time/web/](https://sudoghut.github.io/astrolab/studies/016-z13-scale-of-time/web/)
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准（零预设系列的规则，AGENTS.md 第二条）。

> Third main-line unit of the zero-assumption series. Follows **framework v2** ([Z00](../013-z00-zero-assumption-framework/README.md)); the admission classes, the certainty criterion C1–C4 (k = 5) and the ledger format are Z00's and are not repeated here. Prerequisite: [Z11](../014-z11-sky-geometry-and-time/README.md) (knowledge blocks K01, K02). New knowledge block: K04 (radioactive decay). Sections 1–4 are the pre-registration (2026-12-29), written before any isochron, age or concordance was computed from the real measurements; the only real data seen beforehand are the format checks listed in `log.md` (column layout, number of rows, and the per-fraction dates printed by the authors in their own tables). Work item: T-118. Handbook: [wiki Study-016-z13-scale-of-time](https://github.com/sudoghut/astrolab/wiki/Study-016-z13-scale-of-time).
>
> 零预设系列的第三个主线单元。遵循**总纲 v2**（[Z00](../013-z00-zero-assumption-framework/README.md)）；准入类别、确定性判据 C1–C4（k = 5）与账本格式以 Z00 为准，这里不重复。前置单元：[Z11](../014-z11-sky-geometry-and-time/README.md)（知识块 K01、K02）。新知识块：K04（放射性衰变）。第 1–4 节是预注册（pre-registration）（2026-12-29），写于由真实测量算出任何等时线（isochron）、年龄或谐和性（concordance）之前；此前看过的真实数据只有 `log.md` 中列出的格式检查（列的布局、行数，以及作者在自己表中印出的逐份日期）。待办编号：T-118。手册：[Wiki 页面 Study-016-z13-scale-of-time](https://github.com/sudoghut/astrolab/wiki/Study-016-z13-scale-of-time)。

## 1. Question · 问题

From measured isotope ratios of uranium and lead in crystals found on Earth and in a meteorite, and the laboratory law of radioactive decay, without assuming any age, any model of the Earth or of the Solar System, and without assuming that decay rates never changed: how long ago did the oldest of these solids form, and which assumptions does each answer still stand on?

只用地球上与一块陨石中的晶体测得的铀、铅同位素比，以及实验室的放射性衰变定律，不假定任何年龄、任何地球或太阳系的模型，也不假定衰变率从未变过：这些固体中最老的形成于多久以前？每个答案还依赖哪些假设？

Z11 and Z12 measured space and motion with clocks that tick in days and years. This unit asks for a clock that has been running for much longer than any record kept by people. Z00 sketched the answer as a worked example (X1: the oldest solids formed at least 4500 Myr ago, or the uranium decay rates were not constant, or the U–Pb system of the dated inclusions was not closed), from a published age taken as given. Here the age is rebuilt from the measured ratios, and the two assumptions that X1 could only name are examined with the data: closure (Z00 marked it `H`) by what the measurements themselves can show, and the constancy of decay rates (`E`) by asking what can be said without it.

Z11 与 Z12 用以天和年计的时钟测量空间与运动。本单元要找一只走得比人类任何记录都久得多的钟。Z00 以示例的形式勾画过答案（X1：最老的固体形成于至少 4500 Myr 之前，或者铀的衰变率并不恒定，或者所测包体的 U–Pb 体系并不封闭），用的是一个直接拿来的已发表年龄。这里由测得的比值重建年龄，并用数据检视 X1 只能点名的两条假设：封闭性（closure；Z00 标为 `H`），看测量本身能显示什么；衰变率恒定（`E`），问没有它还能说什么。

## 2. Hypothesis and decision criteria · 假设与判据

### 2.1 The chain of steps · 推导链

Each step is written as observation → derivation → result (plan 032 section 1); each result is a ledger entry, and later steps cite it only by its id. Ages are in Myr (10⁶ years of 365.25 days of 86 400 SI seconds; the laboratory half-lives are given in the same years). A lower bound is the least favourable end of the value at 5σ, with each decay constant at its own ±5σ end (the worst of the four corners), lowered further by the systematic floor δ<sub>sys</sub> and by the largest shift any pre-registered variant produces (section 4.5). A statement is certain only if it holds at that end.

每一步都按"观测 → 推导 → 结论"写（计划 032 第 1 节）；每个结论是一个账本条目，后面的步骤只通过编号引用它。年龄以 Myr 计（10⁶ 年，每年 365.25 天，每天 86 400 SI 秒；实验室半衰期也用同样的年）。下限取值在 5σ 处最不利的一端，两个衰变常数各取自己 ±5σ 的端点（四个角中最坏的一个），再减去系统误差下限 δ<sub>sys</sub> 与预注册的各个变体中最大的移动（第 4.5 节）。陈述只有在这一端仍成立时才算确定。

- **S1 · Decay, measured in the laboratory (knowledge block K04).** A sample of a radioactive kind of atom loses the same fraction of its atoms in every equal interval of time; for a large number of atoms this makes N(t) = N(0) e^{−λt}, with λ the decay constant. Uranium-238 decays through a chain of short-lived daughters to lead-206, uranium-235 to lead-207; lead-204 is made by no decay. The half-lives (ln 2 / λ) were measured by counting alpha particles from weighed uranium: 4468.3 ± 2.4 Myr for ²³⁸U and 703.81 ± 0.48 Myr for ²³⁵U (1σ; Jaffey et al. 1971, cited, not recomputed: the counting records are not public in a form we can reduce). The tested domain is laboratory time, decades; using λ over billions of years is the extrapolation that Z00 classed `E`. No ledger entry; K04 enters as `L` with that `E` attached wherever it is extrapolated.
  **S1 · 在实验室中测得的衰变（知识块 K04）。** 一种放射性原子的样品，在每段相等的时间里失去同样比例的原子；原子很多时，这给出 N(t) = N(0) e^{−λt}，λ 为衰变常数（decay constant）。铀-238 经一串短寿命的子体衰变为铅-206，铀-235 衰变为铅-207；铅-204 不由任何衰变产生。半衰期（ln 2 / λ）是用称过重量的铀计数 α 粒子测得的：²³⁸U 为 4468.3 ± 2.4 Myr，²³⁵U 为 703.81 ± 0.48 Myr（1σ；Jaffey 等 1971，引用、未复算：计数记录没有以我们能归算的形式公开）。检验过的适用域是实验室时间，几十年；把 λ 用到数十亿年上，就是 Z00 归为 `E` 的外推。本步没有账本条目；K04 以 `L` 进入，凡被外推之处都附上那条 `E`。

- **S2 `z13.zircon_age`** (target: `certain`, disjunction). Zircon is a crystal that takes uranium into its lattice and rejects lead when it grows. Keller et al. (2019) dissolved fragments of zircon grains from a metasedimentary rock of the Jack Hills, Western Australia, step by step, and measured in each residue the ratios of radiogenic lead to uranium, ²⁰⁶Pb\*/²³⁸U and ²⁰⁷Pb\*/²³⁵U (\* marks lead made by decay, after subtraction of the measured laboratory blank). In a crystal that has neither gained nor lost uranium or lead since it grew, each ratio is a clock: ²⁰⁶Pb\*/²³⁸U = e^{λ238 t} − 1 and ²⁰⁷Pb\*/²³⁵U = e^{λ235 t} − 1 (derived in 4.2), and the two clocks must read the same t. A residue whose two clocks agree within 5σ is called *concordant* (4.3). Its ratio ²⁰⁷Pb\*/²⁰⁶Pb\* gives a third reading, t₇₆, that does not change if the crystal later lost lead or uranium of any isotopic composition in bulk, nor if it lost some of the lead it had made (that only makes t₇₆ younger; 4.2). The entry states: a fragment of zircon now in the Jack Hills formed (its U–Pb system closed) at least `T_zircon` Myr ago, or the uranium decay rates were not constant over that time, or its U–Pb system was not closed. `T_zircon` is the largest lower end of t₇₆ among concordant residues.
  **S2 `z13.zircon_age`**（目标：`certain`，析取式）。锆石（zircon）是一种生长时把铀纳入晶格、把铅排斥在外的晶体。Keller 等（2019）把西澳大利亚杰克山（Jack Hills）一块变质沉积岩中锆石颗粒的碎片一步一步溶解，在每份残留物（residue）中测量放射成因铅与铀之比 ²⁰⁶Pb\*/²³⁸U 与 ²⁰⁷Pb\*/²³⁵U（\* 表示由衰变产生的铅，已扣除测得的实验室本底 blank）。对一块自生长以来既没有得到也没有失去铀或铅的晶体，每个比值都是一只钟：²⁰⁶Pb\*/²³⁸U = e^{λ238 t} − 1，²⁰⁷Pb\*/²³⁵U = e^{λ235 t} − 1（推导见 4.2），而且两只钟必须读出同一个 t。两只钟在 5σ 以内一致的残留物称为*谐和的*（concordant）（4.3）。它的比值 ²⁰⁷Pb\*/²⁰⁶Pb\* 给出第三个读数 t₇₆：若晶体后来整体失去任何同位素组成的铅或铀，t₇₆ 不变；若它失去了自己产生的一部分铅，t₇₆ 只会变年轻（4.2）。条目陈述：现在位于杰克山的一个锆石碎片形成（其 U–Pb 体系封闭）于至少 `T_zircon` Myr 之前，或者铀的衰变率在这段时间里并不恒定，或者它的 U–Pb 体系并不封闭。`T_zircon` 是谐和残留物中 t₇₆ 下端的最大值。

- **S3 `z13.ec002_line`** (target: `certain`, measurement). Erg Chech 002 is a meteorite found in the Sahara in 2020, an igneous rock (a cooled melt). Krestianinov et al. (2023) dissolved its fractions in acid step by step and measured, in each step, ²⁰⁴Pb/²⁰⁶Pb and ²⁰⁷Pb/²⁰⁶Pb with their correlated errors. The acid also separated uranium from lead, so the U–Pb clocks of S2 cannot be read here (4.3); only lead is used. The entry states that the residues (the last, most resistant fractions, 22 analyses in three laboratory sessions) lie on one straight line in the plane x = ²⁰⁴Pb/²⁰⁶Pb, y = ²⁰⁷Pb/²⁰⁶Pb within their errors (MSWD below the gate of 4.4), and that the line's intercept at x = 0, the ²⁰⁷Pb/²⁰⁶Pb of lead that contains no ²⁰⁴Pb, lies between `r_lo` and `r_hi`. This is a statement about measurements only; no decay is used.
  **S3 `z13.ec002_line`**（目标：`certain`，测量）。Erg Chech 002 是 2020 年在撒哈拉发现的陨石，一块火成岩（冷却的熔体）。Krestianinov 等（2023）用酸把它的各个组分一步一步溶解，每一步测量 ²⁰⁴Pb/²⁰⁶Pb 与 ²⁰⁷Pb/²⁰⁶Pb 及其相关误差。酸同时把铀与铅分开了，所以 S2 的 U–Pb 钟在这里读不出来（4.3）；只用铅。条目陈述：残留物（最后溶解、最难溶的组分，三个实验时段中的 22 次分析）在 x = ²⁰⁴Pb/²⁰⁶Pb、y = ²⁰⁷Pb/²⁰⁶Pb 的平面上落在一条直线上，偏离在误差以内（MSWD 低于 4.4 的门槛），而且直线在 x = 0 处的截距，即不含 ²⁰⁴Pb 的铅的 ²⁰⁷Pb/²⁰⁶Pb，介于 `r_lo` 与 `r_hi` 之间。这是只关于测量的陈述；没有用到衰变。

- **S4 `z13.lead_made_before`** (target: `certain`, disjunction, **no closure assumed**). Lead with no ²⁰⁴Pb is lead made by decay (S1: ²⁰⁴Pb is made by none, and among the decays measured in the laboratory only uranium makes ²⁰⁶Pb and ²⁰⁷Pb in amounts that matter here; 4.2). Uranium with today's isotope ratio U = ²³⁸U/²³⁵U, decaying at the laboratory rates, makes ²⁰⁷Pb and ²⁰⁶Pb at the ratio (λ235/λ238) e^{(λ235 − λ238) s} / U at a time s ago. Whatever the history (made in one place or many, at one time or over any span, mixed, moved, partly lost), lead made only by such uranium has a ²⁰⁷Pb/²⁰⁶Pb no larger than that production ratio at the earliest time any of it was made (proved in 4.2 and in Lean, `spine/Spine/Z13.lean`). So S3's intercept forces: some of the lead in Erg Chech 002 was made by uranium decay at least `T_free` Myr ago, or the decay rates were not constant. The uranium ratio is Erg Chech 002's own measured ²³⁸U/²³⁵U (cited, 3).
  **S4 `z13.lead_made_before`**（目标：`certain`，析取式，**不假定封闭**）。不含 ²⁰⁴Pb 的铅是由衰变产生的铅（S1：²⁰⁴Pb 不由任何衰变产生；在实验室测过的衰变中，只有铀能以在这里有影响的数量产生 ²⁰⁶Pb 与 ²⁰⁷Pb；4.2）。同位素比为今天的 U = ²³⁸U/²³⁵U、按实验室速率衰变的铀，在 s 以前以 (λ235/λ238) e^{(λ235 − λ238) s} / U 的比例产生 ²⁰⁷Pb 与 ²⁰⁶Pb。不论历史如何（在一处或多处产生、在一刻或任意一段时间里产生、混合、迁移、部分丢失），只由这样的铀产生的铅，其 ²⁰⁷Pb/²⁰⁶Pb 不超过其中最早一部分产生时刻的产生比（4.2 中证明，Lean 中见 `spine/Spine/Z13.lean`）。所以 S3 的截距迫使：Erg Chech 002 中的一部分铅由铀衰变产生于至少 `T_free` Myr 之前，或者衰变率并不恒定。铀的同位素比用 Erg Chech 002 自己测得的 ²³⁸U/²³⁵U（引用，第 3 节）。

- **S5 `z13.solids_age`** (target: `certain`, disjunction). If, in addition, Erg Chech 002 stayed closed to uranium and lead since it last melted, all of its radiogenic lead was made since then and the ratio is (e^{λ235 t} − 1)/(e^{λ238 t} − 1)/U (4.2), which grows with t. The entry states: Erg Chech 002 formed (its U–Pb system closed) at least `T_solid` Myr ago, or the uranium decay rates were not constant, or its U–Pb system was not closed. This redoes Z00's X1 with our own fit to measured ratios instead of a published age; X1 itself is not changed.
  **S5 `z13.solids_age`**（目标：`certain`，析取式）。如果另外 Erg Chech 002 自上次熔融以来对铀和铅保持封闭，它的放射成因铅就全部产生于那以后，比值为 (e^{λ235 t} − 1)/(e^{λ238 t} − 1)/U（4.2），随 t 增大。条目陈述：Erg Chech 002 形成（其 U–Pb 体系封闭）于至少 `T_solid` Myr 之前，或者铀的衰变率并不恒定，或者它的 U–Pb 体系并不封闭。这是用我们自己对测得比值的拟合、而不是一个已发表的年龄，重做 Z00 的 X1；X1 本身不改动。

- **`z13.age_plain`** (frontier, inference). The target beyond it: Erg Chech 002 formed at least `T_solid` Myr ago, with neither disjunct. It needs the decay rates to have been constant over 4.5 billion years (`E`) and the meteorite to have stayed closed (`H`; 4.3 says what the data can and cannot show about it).
  **`z13.age_plain`**（边界，推理）。边界之外的目标：Erg Chech 002 形成于至少 `T_solid` Myr 之前，不带析取支。它需要衰变率在 45 亿年间保持不变（`E`），以及陨石保持封闭（`H`；4.3 说明数据对此能显示什么、不能显示什么）。

- **`z13.sun_age`** (frontier, inference). The target beyond it: the Sun is at least as old. It needs `z13.age_plain` and, in addition, that the Sun formed no later than the oldest solids that orbit it (`E`). This is Z00's X2, which this unit does not move inside the frontier.
  **`z13.sun_age`**（边界，推理）。边界之外的目标：太阳至少一样老。它需要 `z13.age_plain`，另外还需要太阳不晚于绕它运行的最老固体形成（`E`）。这就是 Z00 的 X2，本单元没有把它移进边界之内。

- **`z13.earth_crust_age`** (frontier, inference). The target beyond it: the Earth had solid crust at least `T_zircon` Myr ago. It needs `z13.zircon_age` without disjuncts and that the zircon grew in the Earth's crust (`H`: it is found in a sedimentary rock on Earth; where it grew is an inference from its chemistry, not measured here).
  **`z13.earth_crust_age`**（边界，推理）。边界之外的目标：地球至少在 `T_zircon` Myr 之前已经有固态地壳。它需要不带析取支的 `z13.zircon_age`，以及这颗锆石生长于地壳之中（`H`：它是在地球上的一块沉积岩里找到的；它在哪里生长是由它的化学成分推断的，这里没有测量）。

Comparison with Z00 (pre-registered): Z00's X1 bound, 4528.66 Myr for CAIs (calcium–aluminium-rich inclusions) of Connelly et al. 2012, is a different object; Erg Chech 002 formed after the CAIs according to its authors, so no containment is required. Both are reported side by side; if `T_solid` came out above Connelly's published 4567.30 Myr, that would be investigated before anything else, because no method in this unit can make a lower bound older than the object it bounds.

与 Z00 的对照（预注册）：Z00 的 X1 下限 4528.66 Myr 针对的是 Connelly 等 2012 的 CAI（富钙铝包体，calcium–aluminium-rich inclusions），是另一个对象；按其作者的说法 Erg Chech 002 形成于 CAI 之后，所以不要求包含关系。两者并列报告；如果 `T_solid` 高于 Connelly 发表的 4567.30 Myr，先查明原因，因为本单元的方法不会使下限比它所限定的对象更老。

### 2.2 Elimination · 排除法

Used once, in S4, as a mathematical division with no residual cell: every history of lead made by uranium at the laboratory rates gives a ²⁰⁷Pb/²⁰⁶Pb no larger than the production ratio at its earliest moment. The division is over all histories (any distribution of production times), so its exhaustiveness is a theorem, not a list (Z00 2.5, `provisional-v1`: a mathematical division needs no residual cell). What remains outside it is named in the disjunct (non-constant rates) and in S4's premise that no other source makes ²⁰⁶Pb and ²⁰⁷Pb in amounts that matter (4.2 bounds the other known sources).

只在 S4 中使用一次，形式是不留残余格子的数学划分：按实验室速率由铀产生的铅，不论历史如何，其 ²⁰⁷Pb/²⁰⁶Pb 都不超过其最早时刻的产生比。划分覆盖所有历史（产生时刻的任意分布），所以穷尽性是定理，不是清单（Z00 2.5，`provisional-v1`：数学划分不需要残余格子）。留在划分之外的，在析取支（速率不恒定）中点名，并写进 S4 的前提：没有别的来源以有影响的数量产生 ²⁰⁶Pb 与 ²⁰⁷Pb（4.2 界定了其他已知来源）。

### 2.3 Narrowing of the framework goal · 对总纲目标的收窄

The framework's Z13 goal is "radiometric ages of meteorites and terrestrial rocks; a lower bound on the age of the Solar System". Here one meteorite and one terrestrial mineral are dated, each from the published measured ratios of a single study, because these are the open, machine-readable tables of step-dissolution measurements we found with errors and error correlations (search recorded in `log.md`). "The age of the Solar System" is kept on the inference frontier (`z13.age_plain`, `z13.sun_age`): a lower bound on when one meteorite formed is what the measurements give. The terrestrial mineral is a crystal, not a rock; the age of the rock that now holds it is younger and not studied.

总纲对 Z13 的目标是"陨石与地球岩石的放射性年龄；太阳系年龄的下限"。这里各测一块陨石与一种地球矿物，各自用一项研究发表的测量比值，因为这是我们找到的公开、可机读、带误差与误差相关系数的分步溶解测量表（搜索过程记在 `log.md`）。"太阳系的年龄"留在推理边界上（`z13.age_plain`、`z13.sun_age`）：测量给出的是一块陨石形成时间的下限。地球的那种矿物是一颗晶体，不是岩石；现在包含它的岩石更年轻，不在研究之列。

### 2.4 Dialogue layer · 对话层

After the run, and not as input, three comparisons are made and recorded as dialogue verdicts (framework v2). Each paper is checked against its full text before it enters (literature gate, `log.md`).

运行之后（不作为输入）做三项对照，记为对话判定（dialogue verdict）（总纲 v2）。每篇论文进入之前都对照全文核实（文献闸，`log.md`）。

- **D1 `z13.dlg_ec002_age`**: Krestianinov et al. 2023 (Nat. Commun. 14, 4940) give Erg Chech 002 a Pb–Pb age of 4565.56 ± 0.12 Ma from 25 final leachates and residues. Verdict `proved` if their age lies inside our interval for the same rock under the same decay constants (S5 before the floor and variants, i.e. at 5σ), `refuted` (and investigated) if not.
  **D1 `z13.dlg_ec002_age`**：Krestianinov 等 2023（Nat. Commun. 14, 4940）由 25 份最终淋滤液与残留物给出 Erg Chech 002 的 Pb–Pb 年龄 4565.56 ± 0.12 Ma。在相同衰变常数下，若他们的年龄落在我们对同一块岩石的区间内（S5 在加下限与变体之前，即 5σ 处），判 `proved`；否则判 `refuted`（并查明原因）。
- **D2 `z13.dlg_leaching`**: Amelin et al. 2025 (GCA 392, 52) report that acid leaching can fractionate radiogenic lead isotopes, biasing ages by 1–2 Myr between leachates and residues, and irregularly between the leaching steps of Erg Chech 002. Our variant V1 (residues plus final leachates) against the primary (residues only) measures the same effect in the same data. Verdict `extended` if our floor δ<sub>sys</sub> covers the shift we measure, `refuted` if it does not.
  **D2 `z13.dlg_leaching`**：Amelin 等 2025（GCA 392, 52）报告酸淋滤会使放射成因铅同位素分馏，使淋滤液与残留物之间的年龄偏差 1–2 Myr，在 Erg Chech 002 的各淋滤步之间则不规则。我们的变体 V1（残留物加最终淋滤液）相对主分析（只用残留物），在同一份数据里测量同一效应。若我们的下限 δ<sub>sys</sub> 覆盖我们测得的移动，判 `extended`；否则判 `refuted`。
- **D3 `z13.dlg_time_zero`**: Desch et al. 2023 (Icarus 402, 115607; arXiv:2212.00390) argue that the Solar System's oldest solids formed 4568.7 Myr ago, older than the CAI Pb–Pb ages, by tying Pb–Pb ages of achondrites to the decay of aluminium-26 under the assumption that ²⁶Al was spread evenly. Verdict `beyond_frontier`: their time zero needs a short-lived chronometer and its homogeneity (`H`), and the Sun's formation, neither earned here; we only record whether it lies above our lower bounds, as it must if both are right.
  **D3 `z13.dlg_time_zero`**：Desch 等 2023（Icarus 402, 115607；arXiv:2212.00390）主张太阳系最老的固体形成于 4568.7 Myr 之前，比 CAI 的 Pb–Pb 年龄更老；做法是在 ²⁶Al 分布均匀的假定下，用铝-26 的衰变把无球粒陨石的 Pb–Pb 年龄连接起来。判 `beyond_frontier`：他们的时间零点需要一个短寿命计时器及其均匀性（`H`），还需要太阳的形成，这里都没有挣得；我们只记录它是否高于我们的下限，两者都对的话它必然如此。

### 2.5 Exploration layer · 探索层

Reported only, no ledger entries:

只报告，不入账本：

- **X1 · Do the two uranium clocks keep the same rate?** For every concordant zircon residue, the difference of its two clock readings, t₂₃₅ − t₂₃₈, divided by its age, bounds how differently the two decay rates could have behaved over four billion years (4.6), assuming nothing disturbed the crystal (an `H`, which is why this is an exploration).
  **X1 · 两只铀钟走得一样快吗？** 对每个谐和的锆石残留物，两只钟读数之差 t₂₃₅ − t₂₃₈ 除以它的年龄，界定了两个衰变率在四十亿年里的表现最多能有多不同（4.6），前提是没有任何东西扰动过晶体（一条 `H`，所以这是探索）。
- **X2 · The first line.** Patterson (1956) measured lead in five meteorites, and his ratios lie near one line; with S1's half-lives and today's uranium ratio (137.818), what age does his line give, and how far does a line through five points of unstated error carry? His five rows are transcribed from the scanned table (3).
  **X2 · 第一条直线。** Patterson（1956）测量了五块陨石中的铅，他的比值落在一条直线附近；用 S1 的半衰期与今天的铀同位素比（137.818），他的直线给出什么年龄？五个误差未注明的点连成的直线能说明多少？他的五行数据从扫描的表格转录（第 3 节）。

## 3. Data (with size estimate) · 数据（附大小估计）

All data are fetched through `ctx.http` and cached; together about 0.8 MB, far below the study budget of 200 MB.

所有数据都经 `ctx.http` 取得并缓存；合计约 0.8 MB，远低于每个研究 200 MB 的预算。

| Input · 输入 | Source · 来源 | Size · 大小 | Raw or processed; models used in processing; earned? · 原始还是处理产品；处理中用到的模型；是否已挣得 |
|---|---|---|---|
| Jack Hills zircon U–Pb isotope ratios (S2, X1) · 杰克山锆石 U–Pb 同位素比 | Keller et al. 2019, Geochronology 1, 85: table "Jack Hills TIMS ReportTable.csv" in GitHub brenhinkeller/JackHillsTIMS-TEA (MIT licence), pinned to a commit | 129 fractions, 74 kB | Processed: isotope-dilution thermal-ionization mass spectrometry (ID-TIMS). (i) A tracer of known ²⁰⁵Pb, ²³³U and ²³⁵U (EARTHTIME ET535/ET2535, calibrated gravimetrically, Condon et al. 2015) turns measured ratios into amounts; its calibration adds < 0.03 % (95 %) to ²⁰⁶Pb/²³⁸U, inside our floor. (ii) Instrumental mass fractionation corrected with the double spike or a measured factor. (iii) Laboratory blank lead subtracted (all common lead assigned to blank). (iv) ²³⁸U/²³⁵U assumed 137.818 ± 0.045 (2σ, Hiess et al. 2012) to obtain ²³⁵U: enters ²⁰⁷Pb\*/²³⁵U and t₇₆; we carry it at its ±5σ ends. (v) The authors' dates use Jaffey's constants; we use only their ratios and compute every date ourselves. None of these models is about the age or the decay law's constancy; each is laboratory metrology (class `O` trusts calibrated instruments, Z00 2.1). · 处理产品：同位素稀释热电离质谱（ID-TIMS）。(i) 已知 ²⁰⁵Pb、²³³U、²³⁵U 含量的稀释剂（EARTHTIME ET535/ET2535，重量法校准，Condon 等 2015）把测得的比值换成数量；其校准对 ²⁰⁶Pb/²³⁸U 的贡献 < 0.03 %（95 %），在我们的下限以内。(ii) 仪器质量分馏用双稀释剂或测得的因子改正。(iii) 扣除实验室本底铅（全部普通铅归为本底）。(iv) 求 ²³⁵U 时假定 ²³⁸U/²³⁵U = 137.818 ± 0.045（2σ，Hiess 等 2012）：进入 ²⁰⁷Pb\*/²³⁵U 与 t₇₆；我们取其 ±5σ 端点。(v) 作者的日期用 Jaffey 常数；我们只用他们的比值，所有日期都自己算。这些模型都与年龄或衰变定律的恒定无关；每一项都是实验室计量（类别 `O` 信任校准过的仪器，Z00 2.1）。 |
| Erg Chech 002 Pb isotope ratios (S3, D1, D2) · Erg Chech 002 铅同位素比 | Krestianinov et al. 2023, Nat. Commun. 14, 4940, Supplementary Data "U-Pb data table" (CC BY 4.0), PMC open-access bucket | 55 fractions, 24 kB | Processed: TIMS with ²⁰²Pb–²⁰⁵Pb double spike for mass fractionation; procedure blank (1.2–1.6 pg for residues) subtracted. ²⁰⁴Pb/²⁰⁶Pb and ²⁰⁷Pb/²⁰⁶Pb with 2σ % errors and their correlation. No age, no decay constant and no model of initial lead enters these ratios; the intercept of S3 is fitted by us. The table's age and U–Pb columns are not used. · 处理产品：TIMS，用 ²⁰²Pb–²⁰⁵Pb 双稀释剂改正质量分馏；扣除流程本底（残留物为 1.2–1.6 pg）。²⁰⁴Pb/²⁰⁶Pb 与 ²⁰⁷Pb/²⁰⁶Pb，附 2σ 百分误差与相关系数。这些比值中没有年龄、衰变常数或初始铅模型；S3 的截距由我们拟合。表中的年龄与 U–Pb 列不用。 |
| ²³⁸U/²³⁵U of Erg Chech 002 (S4, S5) · Erg Chech 002 的 ²³⁸U/²³⁵U | Krestianinov et al. 2023, main text: 137.8288 ± 0.0054 (2σ, n = 5, acid-leached whole rock); the open-access text is fetched and the number is checked in it by `run.py` | 1 number | Measured (MC-ICPMS with a ²³³U–²³⁶U double spike, gravimetric calibration). **Cited, not recomputed**: the raw uranium runs are in a PDF supplement we cannot parse into ratios. · 测量值（MC-ICPMS，²³³U–²³⁶U 双稀释剂，重量法校准）。**引用、未复算**：铀的原始测量在一份我们无法解析成比值的 PDF 附录中。 |
| Half-lives of ²³⁸U and ²³⁵U · ²³⁸U 与 ²³⁵U 的半衰期 | Jaffey et al. 1971, Phys. Rev. C 4, 1889: 4.4683 ± 0.0024 Gyr, 0.70381 ± 0.00048 Gyr (1σ) | 2 numbers | Laboratory alpha counting (K04, `L` over decades). **Cited, not recomputed** (counting records not public). · 实验室 α 计数（K04，在几十年上是 `L`）。**引用、未复算**（计数记录未公开）。 |
| Patterson 1956 Table 1 (X2) · Patterson 1956 表 1 | Patterson 1956, GCA 10, 230: scanned PDF at meteorites.asu.edu, fetched for provenance; five rows of ²⁰⁶Pb/²⁰⁴Pb, ²⁰⁷Pb/²⁰⁴Pb typed into `run.py` from the page image (the PDF's OCR text layer misreads one cell, 3) | 0.64 MB | Measured lead isotope ratios of 1956 (no errors given). Exploration only. · 1956 年测得的铅同位素比（未给误差）。只用于探索。 |
| Comparison values (dialogue only) · 对照值（只用于对话层） | Krestianinov et al. 2023; Amelin et al. 2025, GCA 392, 52; Desch et al. 2023, Icarus 402, 115607; Connelly et al. 2012, Science 338, 651 (via Z00) | — | Never inputs. · 从不作为输入。 |

Format checks before this pre-registration (log.md): the column layout and row count of both tables, the uranium ratio string in the paper's text, and Patterson's table read from the page image. The authors' own per-fraction dates are printed in both tables and were seen while checking the layout; no isochron, intercept, concordance or bound was computed.

本预注册之前的格式检查（log.md）：两张表的列布局与行数、论文正文中的铀同位素比字符串，以及从页面图像读出的 Patterson 表格。两张表都印有作者自己的逐份日期，检查布局时看到过；没有计算任何等时线、截距、谐和性或下限。

## 4. Method · 方法

### 4.1 The chain from Z11 · 从 Z11 出发的推理链

Z11 gave clocks and the SI second (K01). Nothing else from Z11 or Z12 is used: no distance, no orbit, no constant of gravitation. The year of the half-lives is the Julian year of 365.25 days of 86 400 s, a unit, not Z11's measured sidereal year.

Z11 给出时钟与 SI 秒（K01）。Z11 与 Z12 的其他东西都不用：没有距离、没有轨道、没有引力常数。半衰期的"年"是 365.25 天、每天 86 400 秒的儒略年，是一个单位，不是 Z11 测得的恒星年。

### 4.2 From the decay law to the clocks · 由衰变定律到时钟

Let a crystal hold N₂₃₈(t) atoms of ²³⁸U today and none of the radiogenic lead at the moment it closed, a time t ago. Each decayed ²³⁸U atom became one ²⁰⁶Pb atom (the intermediate daughters live at most 0.25 Myr, negligible against t and checked by the secular-equilibrium bound in 4.5). Since N₂₃₈(then) = N₂₃₈(now) e^{λ238 t}, the lead made is N₂₃₈(now)(e^{λ238 t} − 1), so ²⁰⁶Pb\*/²³⁸U = e^{λ238 t} − 1; likewise ²⁰⁷Pb\*/²³⁵U = e^{λ235 t} − 1. Dividing the two and writing U = ²³⁸U/²³⁵U today gives R(t) = ²⁰⁷Pb\*/²⁰⁶Pb\* = (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1)), which grows with t because λ235 > λ238 (Lean, `spine/Spine/Z13.lean`, `clock_strictMono`; editorial note 2026-12-29: named `ratio_mono` before the run). Each clock is inverted numerically (bisection to 10⁻⁶ Myr).

设一块晶体今天含 N₂₃₈(t) 个 ²³⁸U 原子，而在 t 以前它封闭时不含放射成因铅。每个衰变掉的 ²³⁸U 原子变成一个 ²⁰⁶Pb 原子（中间子体最长寿命 0.25 Myr，相对 t 可以忽略，并由 4.5 的长期平衡界限核对）。由于 N₂₃₈(当时) = N₂₃₈(现在) e^{λ238 t}，产生的铅是 N₂₃₈(现在)(e^{λ238 t} − 1)，所以 ²⁰⁶Pb\*/²³⁸U = e^{λ238 t} − 1；同理 ²⁰⁷Pb\*/²³⁵U = e^{λ235 t} − 1。两者相除并记 U = 今天的 ²³⁸U/²³⁵U，得 R(t) = ²⁰⁷Pb\*/²⁰⁶Pb\* = (e^{λ235 t} − 1)/(U (e^{λ238 t} − 1))，因为 λ235 > λ238，它随 t 增大（Lean，`spine/Spine/Z13.lean`，`clock_strictMono`；编辑注 2026-12-29：运行前名为 `ratio_mono`）。每只钟用数值方法反解（二分法，精确到 10⁻⁶ Myr）。

What disturbances do to the readings (used in S2 and 4.3). (a) Loss of a fraction of the crystal's lead at some later time, without isotope preference, lowers both ²⁰⁶Pb\*/²³⁸U and ²⁰⁷Pb\*/²³⁵U and leaves R unchanged if the loss is recent; if it is ancient, the lead made afterwards has the lower ratio of later times, so R and t₇₆ fall. Either way t₇₆ is not raised. (b) Loss of uranium, or gain of lead with the crystal's own radiogenic composition, scales both ratios by the same factor and leaves R unchanged. (c) Gain of radiogenic lead with a higher ²⁰⁷Pb/²⁰⁶Pb than the crystal's own would raise t₇₆; it needs lead made earlier still somewhere else, and it is what concordance (4.3) and the residue selection are there to catch. (d) Common lead (with ²⁰⁴Pb) is removed by the blank subtraction; in Erg Chech 002 it is removed by the intercept of S3, which needs no assumption about its composition.

扰动对读数的影响（用于 S2 与 4.3）。(a) 晶体后来在某个时刻失去一部分铅，且对同位素没有偏好：²⁰⁶Pb\*/²³⁸U 与 ²⁰⁷Pb\*/²³⁵U 都降低；若丢失发生在最近，R 不变；若发生在很久以前，之后产生的铅具有较晚时刻较低的比值，所以 R 与 t₇₆ 下降。两种情形 t₇₆ 都不会升高。(b) 失去铀，或得到与晶体自身放射成因组成相同的铅：两个比值按同一因子缩放，R 不变。(c) 得到 ²⁰⁷Pb/²⁰⁶Pb 比晶体自身更高的放射成因铅会使 t₇₆ 升高；这需要在别处更早产生的铅，谐和性（4.3）与只用残留物正是为了发现它。(d) 普通铅（含 ²⁰⁴Pb）由本底扣除去掉；在 Erg Chech 002 中由 S3 的截距去掉，不需要假定它的组成。

S4's bound. At a time s ago, uranium of today's ratio U had ²³⁵U/²³⁸U = e^{(λ235 − λ238) s}/U and made ²⁰⁷Pb and ²⁰⁶Pb at the rate ratio p(s) = (λ235/λ238) e^{(λ235 − λ238) s}/U, which grows with s. Lead made between s₁ and s₂ ago (s₁ < s₂) has ratio (e^{λ235 s₂} − e^{λ235 s₁})/(U (e^{λ238 s₂} − e^{λ238 s₁})) ≤ p(s₂) (`spine/Spine/Z13.lean`, `newer_poorer` and `made_before`; editorial note: named `interval_ratio_le` before the run); a mixture of lead made in several intervals has a ratio between the smallest and largest of theirs (a weighted mean of ratios with positive weights). So if lead with no ²⁰⁴Pb has ²⁰⁷Pb/²⁰⁶Pb = r, some of it was made at least s\* = ln(r U λ238/λ235)/(λ235 − λ238) ago. This uses no closure: lead may have been made elsewhere, moved, mixed or partly lost. It uses that no source other than uranium made ²⁰⁶Pb or ²⁰⁷Pb in amounts that matter (thorium makes ²⁰⁸Pb, not these; the extinct ²⁴⁷Cm → ²³⁵U route only adds to ²³⁵U, and in Erg Chech 002 that shows up in U, which is measured) and that today's uranium ratio in the rock is the ratio of the uranium that made its lead (the floor of 4.5 covers 0.69 % in U, twice the whole spread found among CAIs).

S4 的界限。在 s 以前，今天比值为 U 的铀，其 ²³⁵U/²³⁸U = e^{(λ235 − λ238) s}/U，以速率比 p(s) = (λ235/λ238) e^{(λ235 − λ238) s}/U 产生 ²⁰⁷Pb 与 ²⁰⁶Pb，p(s) 随 s 增大。在 s₁ 与 s₂ 以前（s₁ < s₂）之间产生的铅，比值为 (e^{λ235 s₂} − e^{λ235 s₁})/(U (e^{λ238 s₂} − e^{λ238 s₁})) ≤ p(s₂)（`spine/Spine/Z13.lean`，`newer_poorer` 与 `made_before`；编辑注：运行前名为 `interval_ratio_le`）；在几段时间里产生的铅混合后，比值介于各段比值的最小与最大之间（正权重的加权平均）。所以，如果不含 ²⁰⁴Pb 的铅有 ²⁰⁷Pb/²⁰⁶Pb = r，它的一部分产生于至少 s\* = ln(r U λ238/λ235)/(λ235 − λ238) 以前。这里没有用封闭性：铅可以在别处产生、被迁移、混合或部分丢失。用到的是：除铀之外没有别的来源以有影响的数量产生 ²⁰⁶Pb 或 ²⁰⁷Pb（钍产生 ²⁰⁸Pb，不是这两种；已灭绝的 ²⁴⁷Cm → ²³⁵U 途径只增加 ²³⁵U，在 Erg Chech 002 中会体现在测得的 U 里），以及岩石中今天的铀同位素比就是产生其中铅的那些铀的比值（4.5 的下限覆盖 U 的 0.69 %，是 CAI 中全部离散的两倍）。

### 4.3 Concordance, selection and what closure can and cannot be checked · 谐和性、选择，以及封闭性能检验什么、不能检验什么

Zircon (S2). Only residues are used: fractions whose label has no leachate suffix (L1, L2, L3), the material left after chemical abrasion has removed the damaged, lead-losing parts (Keller et al. 2019 section 2). For each residue, x = ²⁰⁷Pb\*/²³⁵U and y = ²⁰⁶Pb\*/²³⁸U with their 2σ % errors (halved to 1σ) and correlation ρ give t₂₃₅ and t₂₃₈ and the covariance of the two by linear propagation. The residue is concordant if |t₂₃₅ − t₂₃₈| ≤ 5 σ<sub>Δ</sub>, where σ<sub>Δ</sub>² is the variance of the difference from the ratio errors plus the two decay constants' 1σ terms (t σ<sub>λ</sub>/λ for each). t₇₆ is computed from R = ²⁰⁷Pb\*/²⁰⁶Pb\* (its own 2σ % error) with U = 137.818. Lower end of t₇₆: R at −5σ, U at its −5σ end (137.818 − 5 × 0.0225), λ238 and λ235 at the worst of their four ±5σ corners, then R lowered by the floor (4.5) before inversion. `T_zircon` is the largest such lower end over concordant residues. What this checks: a gain of foreign radiogenic lead (4.2 (c)) or a change in only one decay rate would separate the two clocks; what it cannot check: a loss of uranium or gain of lead of the crystal's own composition (4.2 (b)) moves the point along a direction that at 4.1 Gyr is close to concordia, and an equal fractional change of both decay rates moves no point off concordia at all. Neither raises t₇₆ ((b) leaves it unchanged); the second is the `E` disjunct.

锆石（S2）。只用残留物：标签没有淋滤液后缀（L1、L2、L3）的组分，即化学研磨（chemical abrasion）去掉受损、会丢铅的部分之后剩下的物质（Keller 等 2019 第 2 节）。对每份残留物，x = ²⁰⁷Pb\*/²³⁵U 与 y = ²⁰⁶Pb\*/²³⁸U 及其 2σ 百分误差（减半为 1σ）与相关系数 ρ，给出 t₂₃₅ 与 t₂₃₈，并用线性传播得到两者的协方差。若 |t₂₃₅ − t₂₃₈| ≤ 5 σ<sub>Δ</sub>，残留物为谐和的；σ<sub>Δ</sub>² 是由比值误差得到的差的方差，加上两个衰变常数的 1σ 项（各为 t σ<sub>λ</sub>/λ）。t₇₆ 由 R = ²⁰⁷Pb\*/²⁰⁶Pb\*（它自己的 2σ 百分误差）与 U = 137.818 算出。t₇₆ 的下端：R 取 −5σ，U 取它的 −5σ 端（137.818 − 5 × 0.0225），λ238 与 λ235 取四个 ±5σ 角中最坏的一个，并在反解之前把 R 按下限（4.5）降低。`T_zircon` 是谐和残留物中这种下端的最大值。这能检验什么：得到外来的放射成因铅（4.2 (c)）或只有一个衰变率改变，会使两只钟分开；不能检验什么：失去铀或得到与晶体自身组成相同的铅（4.2 (b)）使点沿一个在 41 亿年处接近谐和曲线的方向移动，而两个衰变率按相同比例改变则根本不会使任何点离开谐和曲线。两者都不会使 t₇₆ 升高（(b) 使它不变）；后者就是 `E` 析取支。

Erg Chech 002 (S3). Primary selection: residues only (fractions whose label ends in R: 5 from session A167, 13 from A170, 4 from the UC Davis set; 22 analyses). The acid steps separate uranium from lead (the table's U–Pb discordance runs from −2 % in residues to +97 % in leachates), so no U–Pb clock is read; isochron linearity is the only closure check, and it detects mixing of more than two leads or a change of the radiogenic ratio between fractions, not a uniform disturbance of the whole rock.

Erg Chech 002（S3）。主选择：只用残留物（标签以 R 结尾的组分：A167 时段 5 份、A170 时段 13 份、加州大学戴维斯分校一组 4 份；共 22 次分析）。酸处理把铀与铅分开（表中 U–Pb 不谐和度从残留物的 −2 % 到淋滤液的 +97 %），所以不读 U–Pb 钟；等时线的线性是唯一的封闭性检验，它能发现两种以上铅的混合或各组分之间放射成因比值的变化，发现不了整块岩石均匀的扰动。

### 4.4 The fit and the gate · 拟合与门槛

S3's line is fitted by the York regression with correlated errors (York et al. 2004, the unified equations; implemented in `run.py` and checked against simulated data with known line). σ of the intercept is the York σ multiplied by √MSWD when MSWD > 1. Gate: the line is accepted if MSWD ≤ 1 + 4√(2/ν), ν = n − 2 (about four standard deviations of the MSWD distribution); if not, `z13.ec002_line`, `z13.lead_made_before` and `z13.solids_age` become measurement frontiers, the result is reported as it is, and no fraction is removed after the fact.

S3 的直线用考虑相关误差的 York 回归拟合（York 等 2004 的统一方程；在 `run.py` 中实现，并用已知直线的模拟数据核对）。MSWD > 1 时，截距的 σ 取 York σ 乘以 √MSWD。门槛：MSWD ≤ 1 + 4√(2/ν)（ν = n − 2，约为 MSWD 分布的四个标准差）时接受这条直线；否则 `z13.ec002_line`、`z13.lead_made_before` 与 `z13.solids_age` 改为测量边界，结果如实报告，事后不删除任何组分。

### 4.5 Intervals: σ, floor and variants · 区间：σ、下限与变体

k = 5 (Z00 C1). The systematic floor δ<sub>sys</sub> is a relative lowering of the radiogenic ratio by 0.69 % before inversion, the same floor as Z00's X1 (there expressed as 10 Myr at 4567 Myr, where 0.69 % of R is 10 Myr). It covers what is not propagated: the residual error and spread of U (the whole range among CAIs is 0.35 %), Pb mass-fractionation and blank corrections (each below 0.05 % in these tables), tracer calibration (< 0.03 %), acid-leaching fractionation of radiogenic lead (1–2 Myr, Amelin et al. 2025, i.e. 0.07–0.14 % in R), and the intermediate daughters (< 0.01 %). Variants, each run in full; the largest downward shift of a bound among them is subtracted in addition:

k = 5（Z00 C1）。系统误差下限 δ<sub>sys</sub> 是反解之前把放射成因比值相对降低 0.69 %，与 Z00 的 X1 相同（在那里表示为 4567 Myr 处的 10 Myr，R 的 0.69 % 在那里对应 10 Myr）。它涵盖没有传播的部分：U 的残余误差与离散（CAI 中全部范围为 0.35 %）、Pb 质量分馏与本底改正（在这些表中各小于 0.05 %）、稀释剂校准（< 0.03 %）、酸淋滤造成的放射成因铅分馏（1–2 Myr，Amelin 等 2025，即 R 的 0.07–0.14 %），以及中间子体（< 0.01 %）。变体，每个都完整运行；它们对下限向下的最大移动再额外减去：

- **V1** (Erg Chech 002): residues plus the final leachates (labels W2b), 41 analyses (amended after the run, see log.md). · 残留物加最终淋滤液（标签 W2b），41 次分析（运行后改正，见 log.md）。
- **V2** (Erg Chech 002): one session at a time (A167, A170, UC Davis); the lowest bound counts. · 一次只用一个时段（A167、A170、加州大学戴维斯分校）；取最低的下限。
- **V3** (Erg Chech 002): U = 137.786 ± 0.013 (the bulk Solar System value of Connelly et al. 2012) instead of the rock's own. · U 取 137.786 ± 0.013（Connelly 等 2012 的太阳系整体值），而不是岩石自己的值。
- **V4** (zircon): the concordance test at 3σ instead of 5σ (fewer residues pass). · 谐和性检验用 3σ 而不是 5σ（通过的残留物更少）。
- **V5** (zircon): leachates L2 and L3 admitted when concordant. · 谐和的 L2、L3 淋滤液也纳入。

### 4.6 Exploration X1: the ratio of the two clocks · 探索 X1：两只钟之比

If the decay rates varied, a crystal closed t ago reads t₂₃₈ = ∫λ238 ds / λ238,lab and t₂₃₅ = ∫λ235 ds / λ235,lab (integrals over the past t). For each concordant residue, (t₂₃₅ − t₂₃₈)/t₂₃₈ with its σ (ratio errors and the laboratory decay constants' σ) is reported, and their weighted mean. Recent lead loss makes t₂₃₅ − t₂₃₈ positive, so a positive mean is expected from lead loss alone; the exploration reports what the numbers allow, not a ledger entry.

如果衰变率变过，t 以前封闭的晶体读出 t₂₃₈ = ∫λ238 ds / λ238,lab 与 t₂₃₅ = ∫λ235 ds / λ235,lab（对过去 t 时间积分）。对每个谐和的残留物，报告 (t₂₃₅ − t₂₃₈)/t₂₃₈ 及其 σ（比值误差与实验室衰变常数的 σ），以及它们的加权平均。最近的铅丢失使 t₂₃₅ − t₂₃₈ 为正，所以单凭铅丢失就预期平均值为正；探索只报告这些数允许什么，不入账本。

### 4.7 Ledger and Lean · 账本与 Lean

Each certain entry gets a Lean module in `ledger/` (template of `studies/_template_ledger`): S2 and S5 are three-way disjunctions whose decay-constancy and closure premises are `E` and `H` and therefore appear as disjuncts in the conclusion (Z00 X1's form); S4 is two-way. The chain of 4.2 (`clock_strictMono`, `newer_poorer`, `made_before`, the bound s\*; names as written after the run) is written in `spine/Spine/Z13.lean` with Mathlib; its final theorem lists the remaining assumptions.

每个确定的条目在 `ledger/` 中有一个 Lean 模块（模板见 `studies/_template_ledger`）：S2 与 S5 是三支的析取式，其衰变率恒定与封闭性前提为 `E` 与 `H`，因此作为析取支出现在结论中（Z00 X1 的形式）；S4 是两支。4.2 的推理链（`clock_strictMono`、`newer_poorer`、`made_before`、界限 s\*；名称按运行后所写）用 Mathlib 写在 `spine/Spine/Z13.lean` 中；其最终定理列出剩余的假设。

### 4.8 Checks · 核查

Before the real data: the York fit recovers a known line from 500 simulated sets of 22 points with the real error pattern (mean intercept bias < 0.1σ, MSWD mean within 0.1 of 1); the clock inversions return t to 10⁻⁶ Myr for t from 1 to 4600 Myr; the bound s\* is checked against direct evaluation of interval ratios on a grid. After: our per-fraction dates match the authors' printed dates to within 0.1 Myr where both use Jaffey's constants (a check of our reading of the columns, not of the ages).

在真实数据之前：York 拟合在 500 组 22 点、误差模式与真实数据相同的模拟数据上找回已知直线（截距平均偏差 < 0.1σ，MSWD 平均值与 1 相差不到 0.1）；对 1 到 4600 Myr 的 t，时钟反解精确到 10⁻⁶ Myr；界限 s\* 在网格上与直接计算的区间比值核对。之后：在双方都用 Jaffey 常数的地方，我们逐份算出的日期与作者印出的日期相差不到 0.1 Myr（这是对我们读列方式的检查，不是对年龄的检查）。

### 4.9 Amendment 1 (after the run, from the independent review) · 修订 1（运行之后，来自独立审稿）

S4 as pre-registered (4.2) used, besides the line and constant rates, that the uranium which made the lead had today's ratio U of the rock, and treated that as covered by the 0.69 % floor. With no closure assumed, the lead may have been made by other uranium, and the floor rests on the spread measured in other objects (CAIs): evidence, not proof, for this lead. Under the framework's rule this premise is H and goes into the conclusion as a disjunct. `z13.lead_made_before` is now three-way: at least T_free ago, or the rates were not constant, or the uranium that made that lead had a ²³⁸U/²³⁵U today more than 0.69 % below the rock's measured value. Its number is unchanged. The other source of ²⁰⁶Pb and ²⁰⁷Pb (none besides the uranium chains, in amounts that matter) is a laboratory law (K04) and is now written in the M input. No data, fit or number changed.

预注册的 S4（4.2）除了直线与衰变率恒定之外，还用到产生这些铅的铀今天的比值就是岩石的 U，并把它当作由 0.69 % 的下限覆盖。既然不假定封闭，铅可能由别的铀产生，而下限依据的是在别的对象（CAI）中测得的离散：对这些铅只是证据，不是证明。按总纲的规则，这个前提是 H，进入结论作为析取支。`z13.lead_made_before` 现在是三支：至少在 T_free 以前，或者衰变率不恒定，或者产生这些铅的铀今天的 ²³⁸U/²³⁵U 比岩石的测量值低 0.69 % 以上。数值不变。²⁰⁶Pb 与 ²⁰⁷Pb 的其他来源（除铀的衰变链外，没有以有影响的数量产生它们的）是实验室定律（K04），现在写进 M 输入。数据、拟合与数值都没有改变。

## 5. Results · 结果

Official run 2026-12-29 ([web page](web/index.html); numbers in `results/ec002.json`, `results/zircon.json`, `results/exploration.json`, `results/dialogue.json`, `results/checks.json`; ledger in `results/ledger.json`; Lean in `results/lean.json`). The ledger has no issues; every check of 4.8 passed.

2026-12-29 正式运行（[网页](web/index.html)；数值见 `results/ec002.json`、`results/zircon.json`、`results/exploration.json`、`results/dialogue.json`、`results/checks.json`；账本见 `results/ledger.json`；Lean 见 `results/lean.json`）。账本没有问题；4.8 的核查全部通过。

- **Checks (4.8).** York fit on 500 simulated sets: mean intercept pull 0.058, mean MSWD 0.996 (pass); the pulls have standard deviation 1.12, so York's σ is about 12 % small for this error pattern, far inside the 5σ margin, noted and not changed. Clock inversions to 2.9 × 10⁻⁷ Myr. The bound s\* holds on 20 000 random intervals (largest interval ratio over p(s₂) 0.99993). Our per-fraction zircon dates match the authors' printed dates to within 0.1 Myr.
  **核查（4.8）。** York 拟合在 500 组模拟数据上：截距 pull 平均 0.058，MSWD 平均 0.996（通过）；pull 的标准差 1.12，即在这种误差模式下 York σ 约小 12 %，远在 5σ 的余量之内，记下、不改。时钟反解精确到 2.9 × 10⁻⁷ Myr。界限 s\* 在 20 000 个随机区间上成立（区间比值与 p(s₂) 之比最大 0.99993）。我们逐份算出的锆石日期与作者印出的日期相差不到 0.1 Myr。
- **Erg Chech 002, primary line (S3).** 22 residues; intercept a = 0.6246108, York σ 3.04 × 10⁻⁵, inflated by √MSWD to 3.72 × 10⁻⁵; MSWD 1.49 against the gate 2.26 (ν = 20). Interval at 5σ with the 0.69 % floor applied in S4–S5, not here: 0.624425–0.624797. Age under Jaffey's constants and U = 137.8288: 4565.79 Myr (5σ: 4565.21–4566.36).
  **Erg Chech 002 主直线（S3）。** 22 份残留物；截距 a = 0.6246108，York σ 3.04 × 10⁻⁵，乘以 √MSWD 后为 3.72 × 10⁻⁵；MSWD 1.49，门槛 2.26（ν = 20）。5σ 区间（0.69 % 的下限在 S4–S5 中加，不在这里）：0.624425–0.624797。在 Jaffey 常数与 U = 137.8288 下的年龄：4565.79 Myr（5σ：4565.21–4566.36）。
- **Variants (4.5).** V1 (residues plus the 19 final leachates, 41 analyses) fails the gate (MSWD 3.48 against 1.91); as pre-registered, the shift is the largest over all variants, and V1's (0.12 Myr for the solids, 0.10 for the lead) is far below the largest. V2 per session: A167 (5) 4565.72, A170 (13) 4564.14, UCD (4) 4565.40 Myr nominal; all pass. V3 (Solar System average U = 137.786) 4565.34 Myr. The largest downward shift of each bound comes from V2 A170: 8.3 Myr for the solids and 6.9 Myr for the lead.
  **变体（4.5）。** V1（残留物加 19 份最终淋滤液，41 次分析）不过门槛（MSWD 3.48，门槛 1.91）；按预注册，移动取所有变体中的最大者，V1 的移动（固体 0.12 Myr，铅 0.10 Myr）远小于最大者。V2 按时段：A167（5 份）4565.72、A170（13 份）4564.14、UCD（4 份）4565.40 Myr（标称）；全部通过。V3（太阳系平均 U = 137.786）4565.34 Myr。每个下限向下的最大移动来自 V2 A170：固体 8.3 Myr，铅 6.9 Myr。
- **Jack Hills zircons (S2).** 36 residues; 12 concordant within 5σ of the difference of the two uranium clocks. The oldest lower bound comes from RSES58 z6.10d: t₂₃₈ 4141.06, t₂₃₅ 4141.92, t₇₆ 4142.33 Myr; t₂₃₅ − t₂₃₈ = 0.85 ± 3.68 Myr (0.23σ). No variant moves it.
  **杰克山锆石（S2）。** 36 份残留物；12 份在两只铀钟之差的 5σ 内谐和。最老的下限来自 RSES58 z6.10d：t₂₃₈ 4141.06、t₂₃₅ 4141.92、t₇₆ 4142.33 Myr；t₂₃₅ − t₂₃₈ = 0.85 ± 3.68 Myr（0.23σ）。没有变体移动它。

| Bound · 下限 | central · 中心 | 5σ of the line / of U · 直线与 U 的 5σ | 0.69 % floor · 下限 | half-lives at 5σ · 半衰期 5σ | variant · 变体 | **stated · 陈述** |
|---|---|---|---|---|---|---|
| Erg Chech 002 formed (S5) · 形成 | 4565.8 | −0.6 | −10.0 → 4555.2 | −27.8 → 4527.4 | −8.3 (V2 A170) | **≥ 4519.1 Myr** |
| its lead made by uranium (S4) · 铀产生铅 | 3142.2 | −0.5 | −8.3 → 3133.3 | −21.5 → 3111.8 | −6.9 (V2 A170) | **≥ 3104.8 Myr** (one-step 3104.92; Lean subtracts the two rounded parts, 3104.8 · 一次算出 3104.92；Lean 把两段分别取整后相减，3104.8) |
| zircon z6.10d formed (S2) · 形成 | 4142.3 (t₇₆) | | → 4129.8 | −26.3 | none · 无 | **≥ 4103.5 Myr** |

- **Ledger.** `z13.ec002_line` (certain: the line and its intercept); `z13.lead_made_before` (certain, three-way after amendment 1: ≥ 3104.8 Myr, or decay rates not constant, or the uranium that made the lead not the rock's to 0.69 %); `z13.solids_age` (certain, three-way: ≥ 4519.1 Myr, or rates not constant, or Erg Chech 002 not closed); `z13.zircon_age` (certain, three-way, ≥ 4103.5 Myr); `z13.age_plain`, `z13.sun_age`, `z13.earth_crust_age` on the inference frontier. Knowledge block K04 (radioactive decay law with Jaffey's half-lives) verified as a laboratory law. Each certain entry compiles in Lean (`ledger/`), and the chain of 4.2 is proved in `spine/Spine/Z13.lean` (`scale_of_time`).
  **账本。** `z13.ec002_line`（确定：直线及其截距）；`z13.lead_made_before`（确定，修订 1 后为三支：≥ 3104.8 Myr，或衰变率不恒定，或产生铅的铀在 0.69 % 内不是岩石的铀）；`z13.solids_age`（确定，三支：≥ 4519.1 Myr，或衰变率不恒定，或 Erg Chech 002 不封闭）；`z13.zircon_age`（确定，三支，≥ 4103.5 Myr）；`z13.age_plain`、`z13.sun_age`、`z13.earth_crust_age` 在推理边界上。知识块 K04（放射性衰变定律与 Jaffey 半衰期）作为实验室定律核实。每个确定条目在 Lean 中编译通过（`ledger/`），4.2 的推理链在 `spine/Spine/Z13.lean` 中证明（`scale_of_time`）。
- **Dialogue (2.4).** D1 proved: Krestianinov et al.'s 4565.56 ± 0.12 Ma lies inside our 4565.21–4566.36. D2 extended: adding the final leachates moves the age by 0.17 Myr, inside the 10.0 Myr floor. D3 beyond the frontier: their time zero 4568.7 Myr lies above our 4519.1, as it must; it rests on ²⁶Al homogeneity, not earned here.
  **对话（2.4）。** D1 证明：Krestianinov 等的 4565.56 ± 0.12 Ma 在我们的 4565.21–4566.36 之内。D2 扩展：加入最终淋滤液使年龄移动 0.17 Myr，在 10.0 Myr 的下限之内。D3 超出边界：他们的时间零点 4568.7 Myr 在我们的 4519.1 之上，理应如此；它依赖 ²⁶Al 的均匀性，本章没有得到。
- **Exploration (2.5).** X1: in the 12 concordant zircons, (t₂₃₅ − t₂₃₈)/t₂₃₈ has weighted mean 0.00195, range 0.0002–0.0039, against 0.00087 from the half-lives alone; z6.10d gives 0.00021 ± 0.00089. So z6.10d's two clocks agree to 0.45 % (5σ) over 4.1 Gyr; this bounds the ratio of the two decay rates only if that crystal was undisturbed (H), recent lead loss alone makes the value positive, and an equal change of both rates is invisible to it. X2: Patterson's five meteorites (1956) give slope 0.6026 ± 0.0090 and age 4513.5 Myr (2σ: 4469–4556), consistent with S5.
  **探索（2.5）。** X1：在 12 份谐和锆石中，(t₂₃₅ − t₂₃₈)/t₂₃₈ 的加权平均为 0.00195，范围 0.0002–0.0039，单由半衰期给出的为 0.00087；z6.10d 给出 0.00021 ± 0.00089。所以 z6.10d 的两只钟在 41 亿年里相等到 0.45 %（5σ）；只有在那颗晶体未受扰动（H）时，这才界定两个衰变率之比；仅近期的铅丢失就使这个值为正；两个衰变率按相同比例的变化它看不到。X2：Patterson（1956）的五块陨石给出斜率 0.6026 ± 0.0090、年龄 4513.5 Myr（2σ：4469–4556），与 S5 一致。

## 6. Referee notes · 审稿意见

An independent referee (a separate agent given the code, the data, the results and README sections 1–4 and 8, not our conclusions) refitted every line with its own code (intercept, σ, MSWD and gate to 8 digits; all variant gates), recomputed the three bounds (T_solid 4519.10709, 2 × 10⁻⁷ Myr from ours; T_free 3104.9247 and T_zircon 4103.5575, identical) and the Lean splits, and confirmed the counts, the conservative direction of every rounding and of U's low end, and that S2 and S5 carry decay constancy and closure as disjuncts.

独立审稿人（另一个 agent，拿到代码、数据、结果以及 README 第 1–4 节与第 8 节，没有拿到我们的结论）用自己的代码重新拟合了每条直线（截距、σ、MSWD 与门槛到 8 位数字；所有变体的门槛），重算了三个下限（T_solid 4519.10709，与我们的相差 2 × 10⁻⁷ Myr；T_free 3104.9247 与 T_zircon 4103.5575，完全相同）与 Lean 的分段，并确认了计数、每次取整以及 U 低端的保守方向，以及 S2 与 S5 把衰变率恒定与封闭性作为析取支。

1. **Serious: the Lean docstring of `z13.lead_made_before` said "the uranium … was made"**, not "some of the lead was made by uranium". Fixed in `ledger/LeadMadeBefore.lean`.
   **严重：`z13.lead_made_before` 的 Lean 说明写的是"铀……产生于"**，而不是"一部分铅由铀产生"。已在 `ledger/LeadMadeBefore.lean` 中改正。
2. **Serious: S4 relied on an H premise that was not a disjunct**: that the uranium which made the lead had the rock's measured ratio (ds\*/d ln U = 1/(λ235 − λ238) ≈ 1205 Myr, so 0.69 % ≈ 8.3 Myr). Fixed by amendment 1 (4.9): the entry is three-way; the number is unchanged. The other premise named, that no other source made ²⁰⁶Pb or ²⁰⁷Pb, is a laboratory law (K04) and is now written in the M input.
   **严重：S4 依赖一个不是析取支的 H 前提**：产生这些铅的铀具有岩石测得的比值（ds\*/d ln U = 1/(λ235 − λ238) ≈ 1205 Myr，所以 0.69 % ≈ 8.3 Myr）。由修订 1（4.9）改正：条目为三支；数值不变。提到的另一个前提，即没有别的来源产生 ²⁰⁶Pb 或 ²⁰⁷Pb，是实验室定律（K04），现在写进 M 输入。
3. Minor: the variant shift is taken over all variants, including V1, which fails the gate; that is the pre-registration read literally, and V1's shifts are small. Section 5 now says so. D2 takes its leaching shift from V1 as an estimate of the effect, not a fit used for any bound.
   次要：变体移动取自所有变体，包括不过门槛的 V1；这是预注册的字面读法，V1 的移动很小。第 5 节现在照此写。D2 用 V1 估计淋滤的效应，不是用于任何下限的拟合。
4. Minor: S4 also uses that the intercept is the composition of a lead that exists (true for two-component mixing; a chance collinear three-component array could extrapolate past all, but the residues reach at most 0.001 in ²⁰⁴Pb/²⁰⁶Pb, so by at most about 0.06 %, inside the floor). Now argued in the chapter (section 8).
   次要：S4 还用到截距是确实存在的铅的成分（两组分混合时成立；碰巧共线的三组分阵列可以外推到超出全部组分，但残留物的 ²⁰⁴Pb/²⁰⁶Pb 至多 0.001，所以至多约 0.06 %，在下限之内）。现已在本章第 8 节论证。
5. Minor: `scale_of_time` proves one production window; mixtures and losses follow by the weighted-mean step, in prose, and U enters as an exact real. The chapter's section 15.1 now says so.
   次要：`scale_of_time` 证明的是一个产生窗口；混合与丢失由加权平均一步推出，用文字写出；U 作为精确实数进入。本章第 15.1 节现在照此写。
6. Minor: the concordance σ includes the assumed U's error (0.16 Myr against σ<sub>Δ</sub> ≈ 3.7), named in the ledger input but not in 4.3. Recorded here; no result changes.
   次要：谐和性的 σ 包含假定 U 的误差（0.16 Myr，σ<sub>Δ</sub> ≈ 3.7），账本输入中写明，4.3 中没有。记录在此；结果不变。
7. Minor wording: `SolidsAge.lean` described the rock as forming "its first solids" with "residues" not closed; now as in the ledger. `Ec002Line.lean` cited 4.3 for the gate (4.4). Fixed.
   次要措辞：`SolidsAge.lean` 写的是"形成其最早的固体"与"残留物"不封闭；现在与账本一致。`Ec002Line.lean` 的门槛引了 4.3（应为 4.4）。已改。
8. Note: both bounds' variant shift comes from session A170 alone (section 7).
   注：两个下限的变体移动都只来自 A170 时段（第 7 节）。
9. Reader review of the chapter (2026-12-29, after the expansion): 4.2's list of disturbances says loss of uranium leaves R unchanged. That holds only for recent loss: uranium lost long ago underweights the later, ²⁰⁷Pb-poor lead, so R rises and t₇₆ reads too old, and long regrowth afterwards can leave a zircon near concordance. No stated number depends on it, because closure is an escape clause of every closed-system entry and S4 assumes no closure; the chapter (sections 4.3, 5 and 9) now says so. The pre-registered text is left as it was.
   读者审阅（2026-12-29，扩写之后）：4.2 的扰动清单说失去铀不改变 R。这只对最近的丢失成立：很久以前丢失铀，会使后来产生的、²⁰⁷Pb 较少的铅权重偏低，于是 R 升高、t₇₆ 读数偏老；之后长期再生长还可能使锆石接近谐和。没有任何陈述的数值依赖它，因为封闭性是每个封闭体系条目的出口，而 S4 不假定封闭；本章（第 4.3、5、9 节）现已照此写。预注册文本保持原样。

## 7. Open questions · 开放问题

- **Session lines differ in slope.** A170 alone has slope 9.0 against 3.96 for all residues, and an intercept 16 times less precise; each session passes its own gate. The variant shift is a session effect, and both bounds carry it in full.
  **各时段直线的斜率不同。** 单独的 A170 斜率为 9.0，全部残留物为 3.96，截距精度差 16 倍；每个时段都通过自己的门槛。变体移动是时段效应，两个下限都完整地带上了它。
- **The half-lives set the width.** Of the 46.7 Myr between the central age of Erg Chech 002 and the stated bound, 28 Myr come from moving the two laboratory half-lives to their 5σ ends and 10.0 Myr from the floor and 8.3 Myr from one session (V2 A170); the line itself contributes 0.6 Myr. A narrower certain age needs better laboratory half-lives first (section 11 of the chapter), especially of ²³⁵U.
  **宽度由半衰期决定。** Erg Chech 002 的中心年龄与陈述下限之间的 46.7 Myr 中，28 Myr 来自把两个实验室半衰期移到 5σ 端点，10.0 Myr 来自下限，8.3 Myr 来自一个时段（V2 A170）；直线本身只贡献 0.6 Myr。要得到更窄的确定年龄，首先需要更好的实验室半衰期（本章第 11 节），尤其是 ²³⁵U 的。
- **Session A170 sits low.** V2 A170 gives 4564.14 Myr, 1.3–1.6 Myr below the other two sessions, and sets the variant shift of both bounds. Whether that is a calibration of the session or a real difference between fragments is not known to us.
  **A170 时段偏低。** V2 A170 给出 4564.14 Myr，比另外两个时段低 1.3–1.6 Myr，并决定了两个下限的变体移动。这是该时段的校准问题还是碎片之间真实的差别，我们不知道。
- **Two checks deferred from Z00 stay open.** Z00 X1 dates Connelly et al.'s CAIs and asked Z13 whether their uranium ratios trace to a gravimetric standard and whether their ages use Jaffey's constants. Z13 dated Erg Chech 002 from its own table instead, so these checks of Connelly's numbers were not made; Z00 X1 keeps them as stated there.
  **Z00 交给本单元的两项核查仍然开放。** Z00 X1 用的是 Connelly 等的 CAI，要求 Z13 核实他们的铀同位素比能否追溯到重量法标准、他们的年龄是否用 Jaffey 常数。Z13 改为由 Erg Chech 002 自己的表定年，所以对 Connelly 数值的这两项核查没有做；Z00 X1 维持原样。
- **The closure of Erg Chech 002 and the Sun.** Closure (H) and the Sun's relation to the oldest solids stay assumptions; a lower bound that needs neither is S4's 3104.8 Myr, which still needs constant decay rates (E) and that the uranium which made the lead had the rock's ratio (H, amendment 1). Testing constancy over billions of years from inside the Solar System needs a second, independent clock (for example ¹⁸⁷Re–¹⁸⁷Os or ¹⁴⁷Sm–¹⁴³Nd) on the same rock.
  **Erg Chech 002 的封闭性与太阳。** 封闭性（H）以及太阳与最老固体的关系仍是预设；两者都不需要的下限是 S4 的 3104.8 Myr，它仍需要衰变率恒定（E），以及产生铅的铀具有岩石的比值（H，修订 1）。在太阳系内部检验数十亿年间的恒定，需要在同一块岩石上用第二只独立的钟（例如 ¹⁸⁷Re–¹⁸⁷Os 或 ¹⁴⁷Sm–¹⁴³Nd）。
- **Better data that we could not fetch.** The richer step-dissolution tables (Bollard et al. 2017; the EarthChem Jack Hills set; Amelin et al. 2025) were behind a 403, a POST form with a disclaimer, or an unconfirmed licence (log.md). Any of them would make a natural variant.
  **我们没能取得的更好数据。** 更丰富的分步溶解表（Bollard 等 2017；EarthChem 的杰克山数据集；Amelin 等 2025）要么返回 403，要么需要带免责声明的 POST 表单，要么许可未能确认（log.md）。任何一份都可以作为自然的变体。

## 8. Exploring via chat · 对话探索

`python -m astrolab explore 016 --tag <topic> --set k=3` and similar. Parameters (`PARAMS` in `run.py`): `k`, `floor_rel` (δ<sub>sys</sub> as a fraction of R), `conc_k` (σ multiple of the concordance test), `ec002_select` (`residues`, `final`), `u_ec002`, `u_zircon`.

`python -m astrolab explore 016 --tag <主题> --set k=3` 等。参数（`run.py` 中的 `PARAMS`）：`k`、`floor_rel`（δ<sub>sys</sub>，R 的相对量）、`conc_k`（谐和性检验的 σ 倍数）、`ec002_select`（`residues`、`final`）、`u_ec002`、`u_zircon`。

## Notation · 符号

| Symbol · 符号 | English | 中文 | Section · 节 |
|---|---|---|---|
| λ238, λ235 | decay constants of ²³⁸U and ²³⁵U (ln 2 / half-life) | ²³⁸U 与 ²³⁵U 的衰变常数（ln 2 / 半衰期） | S1, 4.2 |
| U | today's ²³⁸U/²³⁵U | 今天的 ²³⁸U/²³⁵U | 4.2 |
| R(t) | ²⁰⁷Pb\*/²⁰⁶Pb\* of lead made in a closed system since t | 自 t 以来在封闭体系中产生的铅的 ²⁰⁷Pb\*/²⁰⁶Pb\* | 4.2 |
| p(s) | the ratio at which uranium of today's U was making ²⁰⁷Pb and ²⁰⁶Pb s ago | s 以前今天比值为 U 的铀产生 ²⁰⁷Pb 与 ²⁰⁶Pb 的比 | 4.2 |
| t₂₃₈, t₂₃₅, t₇₆ | the three clock readings of a zircon | 锆石的三个时钟读数 | S2, 4.3 |
| MSWD | mean square weighted deviation, χ²/ν of the line | 加权偏差平方的平均，直线的 χ²/ν | 4.4 |
| δ<sub>sys</sub> | relative floor on R, 0.69 % | R 的相对下限，0.69 % | 4.5 |
