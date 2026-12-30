# Zero-assumption Z21 · The sphere of geometric distances · 零预设 Z21 · 几何距离球

> Bilingual in one file: each English paragraph is followed by its Chinese counterpart; English is authoritative (rule for the zero-assumption series, AGENTS.md section 2). Web page online: [https://sudoghut.github.io/astrolab/studies/018-z21-sphere-of-geometric-distances/web/](https://sudoghut.github.io/astrolab/studies/018-z21-sphere-of-geometric-distances/web/)
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准（零预设系列的规则，AGENTS.md 第二条）。

> First main-line unit of part 2 (stars). Follows **framework v2** ([Z00](../013-z00-zero-assumption-framework/README.md)); the admission classes, the certainty criterion C1–C4 (k = 5) and the ledger format are Z00's and are not repeated here. Prerequisites: [Z11](../014-z11-sky-geometry-and-time/README.md) (the Earth moves around the Sun: the aberration loop; K01 geometry and time, K02 the speed of light) and [Z12](../015-z12-solar-system-scale-and-gravity/README.md) (the shape of the Earth's orbit and its size in km). Z00 listed Z11 only; converting parsecs to km needs Z12's a, so Z12 is added as a prerequisite (Z00 amendment 3, in this change). No new knowledge block: the unit is geometry (K01) applied to an instrument we trust, and Z00 2.1 says that trust must be written out; section 3 does so. Sections 1–4 are the pre-registration (2026-12-30), written before any offset, interval, count or radius was computed from the real measurements; the real data seen beforehand are the format checks listed in `log.md` (column names, the solution-type codes of one million sources, the categories of the quasar table). Work item: T-122. Handbook: [wiki Study-018-z21-sphere-of-geometric-distances](https://github.com/sudoghut/astrolab/wiki/Study-018-z21-sphere-of-geometric-distances).
>
> 第二部（恒星）的第一个主线单元。遵循**总纲 v2**（[Z00](../013-z00-zero-assumption-framework/README.md)）；准入类别、确定性判据 C1–C4（k = 5）与账本格式以 Z00 为准，这里不重复。前置单元：[Z11](../014-z11-sky-geometry-and-time/README.md)（地球绕太阳运动：光行差环；K01 几何与计时、K02 光速）与 [Z12](../015-z12-solar-system-scale-and-gravity/README.md)（地球轨道的形状及其以千米计的大小）。Z00 只列了 Z11；把秒差距换成千米需要 Z12 的 a，所以把 Z12 加为前置（Z00 修订 3，在本次改动中完成）。没有新知识块：本单元是把几何（K01）用到一台我们信任的仪器上，而 Z00 2.1 要求把这种信任写出来；第 3 节照做。第 1–4 节是预注册（pre-registration）（2026-12-30），写于由真实测量算出任何偏移、区间、计数或半径之前；此前看过的真实数据只有 `log.md` 中列出的格式检查（列名、一百万个源的解类型代码、类星体表的类别）。待办编号：T-122。手册：[Wiki 页面 Study-018-z21-sphere-of-geometric-distances](https://github.com/sudoghut/astrolab/wiki/Study-018-z21-sphere-of-geometric-distances)。

## 1. Question · 问题

Using only the positions of sources measured by the Gaia spacecraft over 66 months (Data Release 4), the Earth's motion around the Sun earned in Z11–Z12, and geometry: how far away are the stars, which of them have a distance that is certain, and out to what distance, for how bright a star and in which direction, does such certainty reach?

只用 Gaia 航天器在 66 个月中测得的源的位置（第 4 次数据发布，DR4）、Z11–Z12 挣得的地球绕太阳的运动，以及几何：恒星有多远？哪些恒星的距离是确定的？对多亮的星、在什么方向上，这种确定性能达到多远？

Z11 found that the Earth moves around the Sun and Z12 measured the size and shape of its path. A moving observer sees nearby things shift against distant ones; if the stars are at finite distances, each should trace a small yearly loop in step with where the observer is, its size inversely proportional to its distance. This unit asks whether the data show that, turns the loops into distances, and draws the surface beyond which the distances stop being certain: the *measurement frontier* of Z00 2.3, which Z00 expected to be "a surface that can be drawn, varying with direction and brightness".

Z11 发现地球绕太阳运动，Z12 测出了它的路径的大小与形状。运动的观察者会看到近处的东西相对远处的东西移动；如果恒星在有限的距离上，每颗星应该随观察者的位置描出一个小的周年环，环的大小与距离成反比。本单元问数据是否显示出这一点，把这些环变成距离，并画出距离不再确定的那个面：Z00 2.3 的*测量边界*（measurement frontier），Z00 预计它是"一个可以画出来的面，随方向、亮度而变"。

## 2. Hypothesis and decision criteria · 假设与判据

### 2.1 The geometry, and what could make a yearly shift · 几何，以及什么能造成周年移动

**Parallax as a candidate, not an assumption.** An observer at position **r**(t) relative to the Sun's centre sees a source at distance d in a direction shifted by **r**(t)⊥/d (the component of **r** perpendicular to the line of sight, divided by d; exact for the direction of a point in space, linear in 1/d). The coefficient is the *parallax*, ϖ = A/d, where A is the unit in which **r** is measured; a parallax of 1″ at A = one astronomical unit defines one parsec (pc), so a distance in parsecs is a pure ratio, d/A = 1/ϖ(rad). Three candidates could give a yearly shift in a source's position, and each predicts something different about the parallax fitted to it:

**视差是候选，不是预设。** 位于相对太阳中心 **r**(t) 处的观察者看距离为 d 的源，其方向移动 **r**(t)⊥/d（**r** 垂直于视线的分量除以 d；对空间中一点的方向是精确的，对 1/d 是线性的）。这个系数就是*视差*（parallax），ϖ = A/d，A 是度量 **r** 所用的单位；A 为一个天文单位时 1″ 的视差定义一秒差距（pc），所以以秒差距计的距离是一个纯比值，d/A = 1/ϖ（弧度）。三种候选都可能造成源位置的周年移动，每一种对拟合出的视差预言的东西不同：

| Candidate · 候选 | Fitted parallax ϖ · 拟合视差 ϖ | Test · 检验 |
|---|---|---|
| (i) finite distance · 有限距离 | true ϖ<sub>t</sub> = A/d ≥ 0 for every source (d > 0): measured values pile up on the positive side, without limit in size · 每个源的真视差 ϖ<sub>t</sub> = A/d ≥ 0（d > 0）：测得值堆在正侧，大小没有上限 | many sources certainly positive, none certainly negative · 许多源确定为正，没有确定为负的 |
| (ii) no displacement (all sources effectively at infinity) · 没有位移（所有源实际上在无限远） | measured values scatter symmetrically about the instrument's offset · 测得值关于仪器偏移对称地散布 | as many certainly above the offset as below · 确定高于偏移与确定低于偏移的一样多 |
| (iii) the instrument · 仪器 | a pattern common to all sources of the same brightness, colour and place, whatever their distance · 同样亮度、颜色、位置的所有源共有的样式，与距离无关 | the same offset for every population, including the most distant one we can pick · 对每个族群（包括我们能挑出的最远的族群）偏移都相同 |

Gaia fits ϖ as a free parameter that may come out negative, so the sign of the fitted values is a real test of (i) against (ii). Candidate (iii) is not exclusive: it is an additive offset c, and the next steps measure it. Geometry alone (M) gives the key fact: a true parallax is never negative, for any source whatever it is.

Gaia 把 ϖ 作为可以取负值的自由参数拟合，所以拟合值的符号是 (i) 对 (ii) 的真正检验。候选 (iii) 不与之互斥：它是一个加性偏移 c，后面的步骤测量它。仅凭几何（M）就有关键的事实：任何源的真视差都不会为负，不论它是什么。

### 2.2 The chain of steps · 推导链

Each step is written as observation → derivation → result; each result is a ledger entry, and later steps cite it only by its id. Every input is taken at value ± (5σ + δ<sub>sys</sub>), with interval arithmetic (Z00 C2). For one source, with `parallax` ϖ, its standard error σ, Gaia's own tentative bias correction b (`tentative_parallax_bias`, 3) and the residual offset c that b leaves:

每一步都按"观测 → 推导 → 结论"写；每个结论是一个账本条目，后面的步骤只通过编号引用它。每个输入取 值 ± (5σ + δ<sub>sys</sub>)，用区间算术（Z00 C2）。对一个源，`parallax` 为 ϖ，其标准误差为 σ，Gaia 自己的暂定偏差改正为 b（`tentative_parallax_bias`，第 3 节），b 留下的剩余偏移为 c：

ϖ<sub>t</sub> ∈ [ϖ − b − C<sub>hi</sub> − 5uσ − δ<sub>c</sub>, ϖ − b − C<sub>lo</sub> + 5uσ + δ<sub>c</sub>] = [ϖ<sub>lo</sub>, ϖ<sub>hi</sub>] (the certain interval · 确定区间),

where u inflates the formal errors and [C<sub>lo</sub>, C<sub>hi</sub>] bounds c (S2, S3; floors in 4.4). If ϖ<sub>lo</sub> > 0 the distance has a certain upper end d<sub>hi</sub> = 1/ϖ<sub>lo</sub>; its lower end is d<sub>lo</sub> = 1/ϖ<sub>hi</sub>.

其中 u 放大形式误差，[C<sub>lo</sub>, C<sub>hi</sub>] 界定 c（S2、S3；下限见 4.4）。若 ϖ<sub>lo</sub> > 0，距离有确定的上端 d<sub>hi</sub> = 1/ϖ<sub>lo</sub>；其下端为 d<sub>lo</sub> = 1/ϖ<sub>hi</sub>。

- **S2 `z21.offset_upper`** (target: `certain`, measurement). Pick any population and average its measured ϖ − b: the average is c plus the population's mean true parallax, which is ≥ 0 by geometry. So *every* population gives an upper bound on c, with no assumption about its distance; the most distant population gives the tightest bound. The bound holds only if the population has no offset of its own beyond the c that stars share: Gaia DR4 lists as a known issue that quasars with a visible host galaxy have parallaxes biased negative by 0.1 mas or more (`log.md`), which would make a quasar bound too low for point-like stars. So two populations are used and the *larger* bound is kept: the sources of the Gaia-CRF4 list (3), and stars in eight small fields of the outer disc of the Large Magellanic Cloud (LMC) selected by proper motion (3), point sources on the sky. In each bin of magnitude (and, for the quasars, solution type): the weighted mean Z<sub>bin</sub> of ϖ − b, with its standard error s<sub>bin</sub> inflated by that bin's measured unit-weight error. Foreground stars of our own Galaxy that pass the LMC selection only raise its Z (wider). The entry states: c ≤ C<sub>hi</sub> = max over all bins of both populations of (Z<sub>bin</sub> + 5 s<sub>bin</sub>), and c ≤ C<sub>hi</sub> + δ<sub>c</sub> for any source (4.3).
  **S2 `z21.offset_upper`**（目标：`certain`，测量）。任取一个族群，平均其测得的 ϖ − b：平均值是 c 加上族群的平均真视差，而后者由几何知道 ≥ 0。所以*每个*族群都给出 c 的上限，不需要关于它距离的任何预设；最远的族群给出最紧的界限。这只在族群除了恒星共有的 c 之外没有自己的偏移时成立：Gaia DR4 把"有可见宿主星系的类星体视差偏负 0.1 mas 或更多"列为已知问题（`log.md`），这会使类星体给出的界限对点状的恒星偏低。所以用两个族群并保留*较大*的界限：Gaia-CRF4 列表中的源（第 3 节），以及按自行选出的大麦哲伦云（LMC）外盘八个小天区中的恒星（第 3 节），它们在天空上是点源。在每个星等箱中（类星体还按解类型）：ϖ − b 的加权平均 Z<sub>bin</sub>，其标准误差 s<sub>bin</sub> 用该箱实测的单位权误差放大。通过 LMC 选取的银河系前景星只会使其 Z 变大（更宽）。条目陈述：c ≤ C<sub>hi</sub> = 两个族群所有箱的 (Z<sub>bin</sub> + 5 s<sub>bin</sub>) 的最大值；对任何源，c ≤ C<sub>hi</sub> + δ<sub>c</sub>（4.3）。

- **S3 `z21.offset_lower`** (target: `certain`, disjunction). The lower bound on c needs an *upper* bound on the population's true parallax, and nothing in this unit gives one: that the CRF4 sources are very far comes from their redshifts and a cosmology (Z42 and later), and using it here would be the circle Z00 warned of ("quasars are far"). So the entry states: c ≥ C<sub>lo</sub> = min over the quasar bins of (Z<sub>bin</sub> − 5 s<sub>bin</sub>) − q<sub>max</sub> (an extra negative bias of some quasars only lowers it), or the mean true parallax of the CRF4 sources in some bin exceeds q<sub>max</sub> = 0.010 mas (they are on average nearer than 100 kpc). The second branch is the frontier entry `z21.quasar_parallax` (inference).
  **S3 `z21.offset_lower`**（目标：`certain`，析取式）。c 的下限需要族群真视差的*上限*，而本单元没有任何东西能给出它：CRF4 源非常远，这来自它们的红移与宇宙学（Z42 及以后），在这里用它就是 Z00 警告过的循环（"类星体很远"）。所以条目陈述：c ≥ C<sub>lo</sub> = 类星体各箱 (Z<sub>bin</sub> − 5 s<sub>bin</sub>) 的最小值 − q<sub>max</sub>（部分类星体额外的负偏差只会使它更低），或者在某一箱中 CRF4 源的平均真视差超过 q<sub>max</sub> = 0.010 mas（它们平均比 100 kpc 更近）。第二支是边界条目 `z21.quasar_parallax`（推理）。

- **S1 `z21.finite_distances`** (target: `certain`). In a fixed random sample of Gaia DR4 (3), count the sources whose interval lies wholly above zero (ϖ<sub>lo</sub> > 0: *certainly positive*) and those whose interval lies wholly below zero (ϖ<sub>hi</sub> < 0: *certainly negative*). Candidate (i) predicts many of the first and none of the second; (ii) predicts as many of each. A certainly negative source is impossible by geometry, so each one shows that the interval failed for that source (its errors, or its solution, are worse than the floors allow); their number n<sub>neg</sub> is a direct measure of failures. The entry states: n<sub>pos</sub> sources of the sample have a parallax that is certainly positive, so they are at finite distances (the displacement Gaia fits for them follows the observer's position over the year), and n<sub>neg</sub> show a failure of the interval. If n<sub>neg</sub> > 0 the entry adds: or the intervals fail on the positive side for more sources than n<sub>neg</sub> (that is, failures are not at least as frequent on the negative side as on the positive side).
  **S1 `z21.finite_distances`**（目标：`certain`）。在 Gaia DR4 的一个固定随机样本（第 3 节）中，数出区间整个在零之上的源（ϖ<sub>lo</sub> > 0：*确定为正*）与区间整个在零之下的源（ϖ<sub>hi</sub> < 0：*确定为负*）。候选 (i) 预言前者很多、后者没有；(ii) 预言两者一样多。由几何，确定为负的源是不可能的，所以每一个都表明区间对那个源失败了（它的误差或它的解比下限所允许的更差）；它们的个数 n<sub>neg</sub> 直接度量失败。条目陈述：样本中有 n<sub>pos</sub> 个源的视差确定为正，所以它们在有限距离上（Gaia 为它们拟合的位移随观察者在一年中的位置而变），有 n<sub>neg</sub> 个源显示区间失败。若 n<sub>neg</sub> > 0，条目加上：或者在正侧失败的源多于 n<sub>neg</sub>（即失败在负侧不比在正侧少）。

- **S4 `z21.proxima`** (target: `certain`, disjunction). The nearest source in the sky region of Proxima Centauri (3) with a certain interval: its distance lies between d<sub>lo</sub> and d<sub>hi</sub> pc, the far end certain outright and the near end unless `z21.quasar_parallax` fails; in km it lies between d<sub>lo</sub> a<sub>lo</sub> and d<sub>hi</sub> a<sub>hi</sub> (a from `z12.au_km`), and light from it takes between t<sub>lo</sub> and t<sub>hi</sub> years to arrive (K02), or the Earth's orbit in 2014–2020 was not the one Z12 measured for 1977–1995 (the disjunct of Z14, 3).
  **S4 `z21.proxima`**（目标：`certain`，析取式）。比邻星（Proxima Centauri）所在天区（第 3 节）中有确定区间的最近的源：它的距离介于 d<sub>lo</sub> 与 d<sub>hi</sub> pc 之间，远端无条件确定，近端除非 `z21.quasar_parallax` 不成立；以千米计介于 d<sub>lo</sub> a<sub>lo</sub> 与 d<sub>hi</sub> a<sub>hi</sub> 之间（a 取自 `z12.au_km`），它的光要走 t<sub>lo</sub> 到 t<sub>hi</sub> 年才到达（K02）；或者 2014–2020 年地球的轨道不是 Z12 对 1977–1995 年测得的那一条（Z14 的析取支，第 3 节）。

- **S5 `z21.sample_counts`** (target: `certain`, disjunction). For the tolerances R = 2 and R = 1.1 a source's distance is *certain within R* if d<sub>hi</sub>/d<sub>lo</sub> = ϖ<sub>hi</sub>/ϖ<sub>lo</sub> ≤ R. The entry states, for the random sample: of N sources, n<sub>fin</sub> have a certain finite distance (= n<sub>pos</sub>), n<sub>2</sub> a distance certain within a factor 2 and n<sub>1.1</sub> within 10 %; the last two unless `z21.quasar_parallax` fails (they use C<sub>lo</sub>); with S1's failure disjunct if n<sub>neg</sub> > 0.
  **S5 `z21.sample_counts`**（目标：`certain`，析取式）。对容差 R = 2 与 R = 1.1，若 d<sub>hi</sub>/d<sub>lo</sub> = ϖ<sub>hi</sub>/ϖ<sub>lo</sub> ≤ R，称一个源的距离*在 R 以内确定*。条目对随机样本陈述：N 个源中，n<sub>fin</sub> 个有确定的有限距离（= n<sub>pos</sub>），n<sub>2</sub> 个的距离在 2 倍以内确定，n<sub>1.1</sub> 个在 10 % 以内确定；后两者除非 `z21.quasar_parallax` 不成立（它们用到 C<sub>lo</sub>）；若 n<sub>neg</sub> > 0，带上 S1 的失败析取支。

- **`z21.sphere`** (frontier, measurement). For a source whose interval has width W = ϖ<sub>hi</sub> − ϖ<sub>lo</sub>, centred on its true parallax, the distance is certain within R out to D<sub>R</sub> = 2(R − 1)/((R + 1) W) (`spine`), and has a certain finite upper end out to D<sub>∞</sub> = 2/W. The entry reports, from the sample, the median D<sub>∞</sub>, D<sub>2</sub>, D<sub>1.1</sub> in bins of G magnitude, and the sky map of D<sub>1.1</sub> at G = 15–16 on HEALPix level 2: the drawn surface. What would move it: smaller errors (Gaia DR5, 10.5 years), a smaller floor δ<sub>c</sub>, and an upper bound on the quasars' parallax.
  **`z21.sphere`**（边界，测量）。对区间宽度为 W = ϖ<sub>hi</sub> − ϖ<sub>lo</sub>、以真视差为中心的源，距离在 R 以内确定可达 D<sub>R</sub> = 2(R − 1)/((R + 1) W)（`spine`），有确定的有限上端可达 D<sub>∞</sub> = 2/W。条目由样本报告各 G 星等箱中 D<sub>∞</sub>、D<sub>2</sub>、D<sub>1.1</sub> 的中位数，以及 G = 15–16 时 D<sub>1.1</sub> 在 HEALPix 2 级网格上的天图：画出来的面。什么能推动它：更小的误差（Gaia DR5，10.5 年）、更小的下限 δ<sub>c</sub>，以及类星体视差的上限。

- **`z21.quasar_parallax`** (frontier, inference). Target beyond it: the Gaia-CRF4 sources have on average a parallax below q<sub>max</sub> = 0.010 mas in every bin. It needs their distances from something other than parallax: redshift and an expansion law (Z42), not earned. Lean (S3) shows the lower bound on c does not follow without it.
  **`z21.quasar_parallax`**（边界，推理）。边界之外的目标：Gaia-CRF4 源在每一箱中的平均视差都低于 q<sub>max</sub> = 0.010 mas。它需要不靠视差得到的距离：红移与膨胀定律（Z42），尚未挣得。Lean（S3）表明没有它推不出 c 的下限。

### 2.3 Narrowing of the framework goal · 对总纲目标的收窄

Z00's goal for Z21 is "purely geometric distances from parallaxes; the radius of the certainty sphere as a function of brightness and direction". Here the distances are geometric in parsecs (a ratio to the astronomical unit as Gaia's pipeline realises it) and in km only through Z12's a, which is 7 % wide; the sphere is drawn for three tolerances; and its near side (the lower distance bounds) rests on the named inference frontier `z21.quasar_parallax`, while the far side (the upper bounds, and whether a source is at a finite distance at all) does not.

Z00 对 Z21 的目标是"视差给出的纯几何距离；确定性球的半径随亮度与方向的分布"。这里的距离以秒差距计是几何的（是对 Gaia 管线所实现的天文单位的比值），以千米计只经过 Z12 的 a，而 a 的宽度为 7 %；球按三种容差画出；它的近侧（距离下限）依赖点名的推理边界 `z21.quasar_parallax`，而远侧（距离上限，以及一个源是否在有限距离上）不依赖。

### 2.4 Dialogue layer · 对话层

After the run, and not as input, two comparisons are recorded as dialogue verdicts (framework v2). Each source is checked against its text before it enters (literature gate, `log.md`).

运行之后（不作为输入），两项对照记为对话判定（框架 v2）。每个出处进入之前都对照原文核实（文献闸，`log.md`）。

- **D1 `z21.dlg_dr4_bias`**: the Gaia DR4 documentation's treatment of the parallax bias (how `tentative_parallax_bias` was calibrated and the quasar level it assumes; text in `log.md`). Verdict `proved` if the level the DR4 calibration sets for the quasars lies in our [C<sub>lo</sub>, C<sub>hi</sub>] after its own correction is applied, i.e. if the residual offset it implies is consistent with our bounds; `refuted` if outside; with the note that the DR4 calibration assumes the quasars' parallax is zero, which our C<sub>lo</sub> does not.
  **D1 `z21.dlg_dr4_bias`**：Gaia DR4 文档对视差偏差的处理（`tentative_parallax_bias` 如何标定、它为类星体设定的水平；原文见 `log.md`）。若应用 DR4 自己的改正后，它为类星体设定的水平落在我们的 [C<sub>lo</sub>, C<sub>hi</sub>] 中，即它所隐含的剩余偏移与我们的界限一致，判 `proved`；落在外面判 `refuted`；并注明 DR4 的标定假定类星体视差为零，而我们的 C<sub>lo</sub> 不假定。
- **D2 `z21.dlg_pleiades`**: the distance of the Pleiades, long disputed between the Hipparcos reduction (about 120 pc) and VLBI and later Gaia values (about 135–136 pc); values and sources verified in `log.md`. We form the certain interval for the mean parallax of DR4 members selected by position, proper motion and a wide parallax window (4.7) and record, for each published value, whether it lies inside (`proved` for that value) or outside (`refuted`). The member selection is a choice, not earned; this is why it is a dialogue.
  **D2 `z21.dlg_pleiades`**：昴星团的距离：长期在依巴谷（Hipparcos）新归算（约 120 pc）与甚长基线干涉（VLBI）及后来 Gaia 的值（约 135–136 pc）之间有争议；数值与出处在 `log.md` 中核实。我们为按位置、自行与宽视差窗口选出的 DR4 成员的平均视差求确定区间（4.7），对每个已发表值记录它在区间内（对该值判 `proved`）还是外（`refuted`）。成员的选取是一种选择，不是挣得的；所以这是对话。

### 2.5 Exploration layer · 探索层

Reported only, no ledger entries:

只报告，不入账本：

- **X0 · How many in the whole catalogue?** The sample counts of S5 scaled by the sample's fraction of the catalogue, reported as an estimate (a whole-catalogue count on the server cannot finish within the archive's limit for anonymous jobs, about a minute; `log.md`).
  **X0 · 全星表中有多少？** 把 S5 的样本计数按样本占星表的比例放大，作为估计报告（在服务器上对全星表计数在档案对匿名作业约一分钟的限制内完成不了；`log.md`）。
- **X1 · What does the caution cost?** The sphere radii of `z21.sphere` recomputed with k = 3 and with k = 1, with and without the floors δ<sub>c</sub> and q<sub>max</sub>, to show how much of the frontier is the instrument and how much is our rule.
  **X1 · 谨慎的代价是多少？** 用 k = 3 与 k = 1、有无下限 δ<sub>c</sub> 与 q<sub>max</sub> 重算 `z21.sphere` 的球半径，显示边界中有多少来自仪器、多少来自我们的规则。
- **X2 · Does the quasar offset depend on where and what?** The CRF4 means of ϖ − b in bins of ecliptic latitude and of the effective wavenumber used in the astrometry (a colour), with 5 s<sub>bin</sub>: if b has captured Gaia's systematics, they should be flat. This is the frontier exit "parallax systematics of Gaia DR4".
  **X2 · 类星体偏移是否随位置与颜色而变？** 按黄纬与天体测量所用的有效波数（一种颜色）分箱的 CRF4 的 ϖ − b 平均值，附 5 s<sub>bin</sub>：如果 b 已经刻画了 Gaia 的系统误差，它们应当是平的。这就是前沿出口"Gaia DR4 的视差系统误差"。

## 3. Data (with size estimate) · 数据（附大小估计）

All data are fetched by ADQL through `ctx.tap` from the Gaia archive (anonymous) and cached; together about 25 MB, below the study budget of 200 MB.

所有数据都经 `ctx.tap` 用 ADQL 从 Gaia 档案（匿名）取得并缓存；合计约 25 MB，低于每个研究 200 MB 的预算。

| Input · 输入 | Source and selection · 来源与选取 | Size · 大小 | Raw or processed; models used in processing; earned? · 原始还是处理产品；处理中用到的模型；是否已挣得 |
|---|---|---|---|
| Random sample (S1, S5, `z21.sphere`, X1) · 随机样本 | `gaiadr4.gaia_source`, `random_index < 200000`, `astrometric_params` 31 or 95 (five- and six-parameter solutions), `ruwe < 1.4`; columns `source_id`, `phot_g_mean_mag`, `nu_eff_used_in_astrometry`, `pseudocolour`, `astrometric_params`, `parallax`, `parallax_error`, `tentative_parallax_bias`, `ruwe`, `l`, `b` | about 180 000 rows, about 18 MB | **Processed** (Gaia's astrometric global iterative solution, AGIS). The parallax is a fitted coefficient of the observer's barycentric position; trusted as an instrument (Z00 2.1). Models inside: (a) attitude and geometric calibration of the instrument (trust); (b) Gaia's barycentric orbit, from ESOC radio tracking (range and Doppler, K02, earned) plus an ephemeris of the Earth and the Solar System barycentre for 2014–2020 (*not earned*: only its scale matters for distances in km, and our km use Z12's a with the OrbitSame disjunct, 2.2 S4; in parsecs the unit is the pipeline's astronomical unit, whose ratio to the Earth's semi-major axis is fixed by the ephemeris's shape, earned by Z12 to 5 × 10⁻⁵ for 1977–1995); (c) aberration, removed using the ephemeris velocity (K02 earned in Z11; the velocity scale is the ephemeris's, as in (b)); (d) light deflection by the Sun and planets (general relativity, K11, *not earned*: enters at Z43). The known net systematic of (a)–(d) on parallaxes is the zero point; it is not taken from Gaia but measured here as c (S2, S3), and an error in (d) acts mainly as a global shift of parallaxes (correlation 0.91 with the parallax effect at Gaia's 45° solar aspect angle, Butkevich et al. 2022), as do the basic-angle variations that the data cannot calibrate (Butkevich et al. 2017), so they are part of what S2–S3 measure (`log.md`). Observations used: 2014-10-11 to 2020-01-20. `tentative_parallax_bias` b: Gaia's own model of how the zero point varies with magnitude, colour and position; used as a processed input whose level is not trusted (c is measured on top of it), and whose variation is trusted only within δ<sub>c</sub> (4.4). · **处理产品**（Gaia 的天体测量全局迭代解，AGIS）。视差是观察者质心位置的拟合系数；作为仪器而信任（Z00 2.1）。其中的模型：(a) 仪器的姿态与几何定标（信任）；(b) Gaia 的质心轨道，来自 ESOC 的无线电跟踪（测距与多普勒，K02，已挣得）加上 2014–2020 年地球与太阳系质心的历表（*未挣得*：对以千米计的距离只有它的尺度要紧，而我们的千米用 Z12 的 a 并带 OrbitSame 析取支，见 2.2 S4；以秒差距计时，单位是管线的天文单位，它与地球轨道半长轴之比由历表的形状确定，Z12 对 1977–1995 年挣得到 5 × 10⁻⁵）；(c) 光行差，用历表速度扣除（K02 在 Z11 挣得；速度尺度来自历表，同 (b)）；(d) 太阳与行星的光线偏折（广义相对论，K11，*未挣得*：在 Z43 进入）。(a)–(d) 对视差已知的净系统误差是零点；它不取自 Gaia，而在这里作为 c 测量（S2、S3）；(d) 的误差主要表现为视差的整体平移（在 Gaia 45° 的太阳方位角下与视差效应的相关为 0.91，Butkevich 等 2022），数据无法定标的基角变化也是如此（Butkevich 等 2017），所以它们包含在 S2–S3 所测的东西里（`log.md`）。所用观测：2014-10-11 至 2020-01-20。`tentative_parallax_bias` b：Gaia 自己关于零点如何随星等、颜色与位置变化的模型；作为处理过的输入使用，但不信任它的水平（c 在它之上测量），只在 δ<sub>c</sub> 以内信任它的变化（4.4）。 |
| Quasar list, aggregated (S2, S3, X2) · 类星体列表，聚合 | `gaiadr4.gaia_crf4` with `in_crf4` true, joined to `gaia_source` on `source_id`, `astrometric_params` 31 or 95, `ruwe < 1.4`, b not null; in 48 chunks of `source_id` (one per HEALPix level-1 pixel), because the archive cancels anonymous jobs after about a minute, the sums added afterwards; aggregated on the server in bins of G (0.5 mag) × solution type, and (X2) of ecliptic latitude and of `nu_eff_used_in_astrometry` / `pseudocolour`: counts, Σw, Σw x, Σw x², x = ϖ − b, w = σ⁻² | about 2.8 million sources → a few hundred rows, under 0.1 MB | As above. The list is chosen by external catalogues (spectroscopic and photometric quasar surveys) and Gaia's own criteria (`log.md`); nothing here uses its redshifts: S2 needs only that true parallaxes are ≥ 0 (M), so any selection gives a valid upper bound. If the CRF4 criteria cut on the measured parallax, the mean of the accepted sources is biased; variant V1 uses all rows of the table, accepted or not, and the wider bounds are kept (4.4). · 同上。列表由外部星表（光谱与测光类星体巡天）与 Gaia 自己的判据选出（`log.md`）；这里不用它们的红移：S2 只需要真视差 ≥ 0（M），所以任何选法都给出有效的上限。如果 CRF4 的判据对测得视差有截断，被接受的源的平均值有偏；变体 V1 用表中所有行（接受与否），取较宽的界限（4.4）。 |
| Proxima Centauri region (S4) · 比邻星天区 | `gaia_source` within 0.1° of (217.4289°, −62.6795°) with `parallax > 500` mas; the position is used only to find the source | a few rows | As the sample. · 同样本。 |
| LMC fields, aggregated (S2) · LMC 天区，聚合 | `gaia_source` in eight cones of radius 0.3° on a circle of radius 3.5° about (80.894°, −69.756°), at position angles 0°, 45°, …, 315°; proper motion within 1.0 mas yr⁻¹ of (1.85, 0.30); 31 or 95, `ruwe < 1.4`, b not null; aggregated per cone in bins of G (0.5 mag), 13.0 ≤ G < 20.5: counts, Σw, Σw x, Σw x² | about 100 000 stars → under 300 rows | As the sample. No parallax cut; the centre and the proper motion only locate the cloud (not earned, not needed: any population gives a valid upper bound). · 同样本。没有视差截断；中心与自行只用来找到这个星云（未挣得，也不需要：任何族群都给出有效的上限）。 |
| Pleiades region (D2 only) · 昴星团天区（只用于 D2） | `gaia_source` within 3° of (56.75°, 24.12°), proper motion within 5 mas yr⁻¹ of (19.9, −45.4), parallax 5–10 mas, `ruwe < 1.4`, 31 or 95 | about 1 000 rows, 0.1 MB | As the sample; the selection is a choice (dialogue only). · 同样本；选取是一种选择（只用于对话）。 |
| Earth's semi-major axis (S4) · 地球轨道半长轴 | `z12.au_km`: 133 463 438–152 958 584 km; `z12.earth_orbit` (shape) | — | Earned (Z12), read from its `results/ledger.json`. · 已挣得（Z12），从其 `results/ledger.json` 读取。 |
| Speed of light, year (S4) · 光速、年 | SI c (K02, Z11); Julian year 365.25 d (K01) | — | Earned (Z11). · 已挣得（Z11）。 |

Format checks before this pre-registration (log.md): the column names of `gaia_source`, `gaia_crf4` and `nearest_stars_dynamics`; the counts of `astrometric_params` codes among the first million of `random_index`; the counts of `in_crf4` × `source_category` in `gaia_crf4`. No parallax, mean, offset, interval or radius was computed from the data.

本预注册之前的格式检查（log.md）：`gaia_source`、`gaia_crf4` 与 `nearest_stars_dynamics` 的列名；`random_index` 前一百万个源中 `astrometric_params` 各代码的个数；`gaia_crf4` 中 `in_crf4` × `source_category` 的个数。没有由数据计算任何视差、平均值、偏移、区间或半径。

## 4. Method · 方法

### 4.1 The quasar bins · 类星体分箱

For each bin j (G in 0.5-mag steps from 14.0 to 21.5, × solution type 31/95) with N<sub>j</sub> ≥ 1000 sources: x = ϖ − b, w = σ⁻²; Z<sub>j</sub> = Σw x / Σw; the unit-weight error u<sub>j</sub> = √(Σw (x − Z<sub>j</sub>)² / (N<sub>j</sub> − 1)); s<sub>j</sub> = u<sub>j</sub>/√Σw. Sources with b null are left out of the bins (ADQL here has no conditional expressions). The LMC bins (13.0 ≤ G < 20.5, both solution types together, the eight cones summed) are formed the same way. C<sub>hi</sub> = max over quasar and LMC bins of (Z<sub>j</sub> + 5 s<sub>j</sub>); C<sub>lo</sub> = min over quasar bins of (Z<sub>j</sub> − 5 s<sub>j</sub>) − q<sub>max</sub>. Taking the maximum and minimum over bins makes one pair of bounds that holds in every bin, whatever b leaves behind there. The bins' domain is 14.0 ≤ G < 21.5 for both solution types.

对每箱 j（G 从 14.0 到 21.5 每 0.5 星等，× 解类型 31/95），源数 N<sub>j</sub> ≥ 1000 的：x = ϖ − b，w = σ⁻²；Z<sub>j</sub> = Σw x / Σw；单位权误差 u<sub>j</sub> = √(Σw (x − Z<sub>j</sub>)² / (N<sub>j</sub> − 1))；s<sub>j</sub> = u<sub>j</sub>/√Σw。b 为空的源不进入分箱（这里的 ADQL 没有条件表达式）。LMC 分箱（13.0 ≤ G < 20.5，两种解类型合并，八个锥形相加）用同样方法。C<sub>hi</sub> = 类星体与 LMC 各箱 (Z<sub>j</sub> + 5 s<sub>j</sub>) 的最大值；C<sub>lo</sub> = 类星体各箱 (Z<sub>j</sub> − 5 s<sub>j</sub>) 的最小值 − q<sub>max</sub>。对各箱取最大与最小，得到在每一箱都成立的一对界限，不论 b 在那里留下什么。箱的覆盖范围是两种解类型的 14.0 ≤ G < 21.5。

### 4.2 Error inflation · 误差放大

u = max(u<sub>Q</sub>, u<sub>floor</sub>), u<sub>Q</sub> = max<sub>j</sub> u<sub>j</sub> over the quasar and LMC bins, u<sub>floor</sub> = 1.5. A spread of true parallaxes among the quasars would only raise u<sub>j</sub>, so u<sub>Q</sub> errs on the wide side. Brighter than G = 14 there are no quasar bins; u<sub>floor</sub> covers the largest underestimate of the formal parallax errors reported for Gaia EDR3 at bright magnitudes (about 1.3 at G ≈ 11–13, El-Badry, Rix & Heintz 2021, verified in `log.md`), widened. Sources with a companion within about 4″ can be underestimated by up to about 1.8 (same paper); they are not removed, and S1's count n<sub>neg</sub> shows how often the interval fails.

u = max(u<sub>Q</sub>, u<sub>floor</sub>)，u<sub>Q</sub> 为类星体与 LMC 各箱 u<sub>j</sub> 的最大值，u<sub>floor</sub> = 1.5。类星体之间真视差的离散只会使 u<sub>j</sub> 变大，所以 u<sub>Q</sub> 偏宽。G = 14 以亮没有类星体箱；u<sub>floor</sub> 覆盖 Gaia EDR3 在亮星端报告的形式视差误差的最大低估（G ≈ 11–13 时约 1.3，El-Badry、Rix 与 Heintz 2021，`log.md` 中核实），并加宽。4″ 以内有伴星的源可能被低估到约 1.8 倍（同一文献）；它们没有被去掉，S1 的计数 n<sub>neg</sub> 显示区间失败的频率。

### 4.3 Per-source intervals and tolerances · 每个源的区间与容差

ϖ<sub>lo</sub>, ϖ<sub>hi</sub> as in 2.2, with δ<sub>c</sub> applied to every source (inside the quasar domain as well: b's variation across colour and position is not fully probed by the quasars). Sources with b null: b = 0 and δ<sub>c</sub> + max|b| over the sample. Certainly positive: ϖ<sub>lo</sub> > 0; certainly negative: ϖ<sub>hi</sub> < 0; certain within R: ϖ<sub>lo</sub> > 0 and ϖ<sub>hi</sub> ≤ R ϖ<sub>lo</sub>. Distances d = 1000/ϖ pc with ϖ in mas (definition of the parsec); km: d × 206 264.806 × a; light time: d × 206 264.806 × a / c in Julian years. Every number in a statement is rounded in the conservative direction.

ϖ<sub>lo</sub>、ϖ<sub>hi</sub> 同 2.2，δ<sub>c</sub> 用于每个源（类星体覆盖范围之内也用：b 随颜色与位置的变化没有被类星体完全探到）。b 为空的源：b = 0，下限取 δ<sub>c</sub> + 样本中 |b| 的最大值。确定为正：ϖ<sub>lo</sub> > 0；确定为负：ϖ<sub>hi</sub> < 0；在 R 以内确定：ϖ<sub>lo</sub> > 0 且 ϖ<sub>hi</sub> ≤ R ϖ<sub>lo</sub>。距离 d = 1000/ϖ pc，ϖ 以 mas 计（秒差距的定义）；千米：d × 206 264.806 × a；光行时间：d × 206 264.806 × a / c，以儒略年计。陈述中的每个数都向保守方向取整。

### 4.4 Floors and variants · 下限与变体

- k = 5 (Z00): the multiple of each σ.
  k = 5（Z00）：每个 σ 的倍数。
- δ<sub>c</sub> = 0.020 mas: how far Gaia's own bias model b may be wrong in its variation with magnitude, colour and position for any source. Basis (verified in `log.md`): the EDR3 corrections of Lindegren et al. 2021 for five-parameter solutions range from −94 to +36 µas; b models that variation for DR4 (the recipe of Lindegren et al. 2026, from quasars, the LMC and resolved pairs), and its stated uncertainty is 2–4.8 µas depending on ecliptic latitude (arXiv:2612.03619 §2.1); 0.020 mas is four times the largest of these.
  δ<sub>c</sub> = 0.020 mas：Gaia 自己的偏差模型 b 在随星等、颜色与位置的变化上对任何源可能错多少。依据（`log.md` 中核实）：Lindegren 等 2021 对 EDR3 五参数解的改正范围是 −94 到 +36 µas；b 为 DR4 刻画这种变化（Lindegren 等 2026 的方法，来自类星体、LMC 与分辨开的双星），其给出的误差随黄纬为 2–4.8 µas（arXiv:2612.03619 §2.1）；0.020 mas 是其中最大者的四倍。
- q<sub>max</sub> = 0.010 mas: the threshold of the named disjunct of S3, not a floor of a measurement.
  q<sub>max</sub> = 0.010 mas：S3 中点名析取支的阈值，不是测量的下限。
- u<sub>floor</sub> = 1.5 (4.2): the floor of the error inflation.
  u<sub>floor</sub> = 1.5（4.2）：误差放大的下限。
- **V1**: the quasar bins from all rows of `gaia_crf4` (accepted into CRF4 or not). The pair of bounds is widened to cover both (C<sub>hi</sub> the larger, C<sub>lo</sub> the smaller).
  **V1**：用 `gaia_crf4` 的所有行（是否被 CRF4 接受）做类星体分箱。两对界限中取较宽者（C<sub>hi</sub> 取较大、C<sub>lo</sub> 取较小）。

### 4.5 Ledger and Lean · 账本与 Lean

Each certain entry gets a Lean module in `ledger/` (template `studies/_template_ledger`; numbers bound to `results/lean.json` in integer units). The geometry (the parallax of a point is A/d ≥ 0; a population's mean bounds the offset from above; the interval of a source; the tolerance condition and the sphere radius D<sub>R</sub>; the conversion to km and to light time) is written with Mathlib in `spine/Spine/Z21.lean`; its final theorem lists the remaining assumptions.

每个确定条目在 `ledger/` 中有一个 Lean 模块（模板见 `studies/_template_ledger`；数值以整数单位绑定到 `results/lean.json`）。几何（一点的视差为 A/d ≥ 0；族群的平均值从上方界定偏移；一个源的区间；容差条件与球半径 D<sub>R</sub>；换成千米与光行时间）用 Mathlib 写在 `spine/Spine/Z21.lean` 中；其最终定理列出剩余的假设。

### 4.6 The whole-catalogue count (dropped before the run) · 全星表计数（运行之前删去）

A whole-catalogue COUNT on the archive was planned as entry S6. Test queries on 2026-12-30 (with empty selections, so no data were seen) showed that the archive cancels anonymous jobs after about 55 s, and a scan of all DR4 sources cannot finish in that time; no Gaia login is configured. S6 is therefore dropped before the run, and the scaled sample count is reported only as the estimate X0.

原计划把档案上的全星表 COUNT 作为条目 S6。2026-12-30 的测试查询（选择为空，所以没有看到数据）显示档案约 55 秒就取消匿名作业，而扫描 DR4 全部源在这一时间内完成不了；本机没有配置 Gaia 登录。所以 S6 在运行之前删去，按比例放大的样本计数只作为估计 X0 报告。

### 4.7 Pleiades (D2) · 昴星团（D2）

Members: the D2 selection of 3. The certain interval of the cluster's mean parallax: the weighted mean of ϖ − b over members, ± (5 u s + δ<sub>c</sub>), minus [C<sub>lo</sub>, C<sub>hi</sub>]; distance 1000/ϖ. The cluster's depth does not enter a mean parallax; the selection window (5–10 mas, 100–200 pc) contains both disputed values.

成员：第 3 节 D2 的选取。星团平均视差的确定区间：成员 ϖ − b 的加权平均 ± (5 u s + δ<sub>c</sub>)，再减去 [C<sub>lo</sub>, C<sub>hi</sub>]；距离 1000/ϖ。星团的纵深不进入平均视差；选取窗口（5–10 mas，100–200 pc）包含两个有争议的值。

### 4.8 Checks · 核查

- The geometry check: no source in the sample may be certainly negative unless it is counted in n<sub>neg</sub> and handled as in S1.
  几何核查：样本中任何源都不得确定为负，除非它计入 n<sub>neg</sub> 并按 S1 处理。
- The interval of every certain entry is monotone in k and in the floors (recomputed at k = 4 and 6).
  每个确定条目的区间随 k 与下限单调（在 k = 4 与 6 处重算）。
- S2 and S3 are recomputed with each solution type alone; the reported bounds must contain both.
  S2 与 S3 用每种解类型单独重算；报告的界限必须包含两者。

### 4.9 Amendment 1: the sample (2026-12-30, before any sample row was read) · 修订 1：样本（2026-12-30，读到任何样本行之前）

The sample of section 3 (`random_index < 200000`) cannot be fetched: `random_index` is not indexed in DR4, so even 2 500 rows need a scan of the whole table, which the archive stops at 60 s for anonymous jobs (`log.md`). The sample is now every five- or six-parameter source with `ruwe < 1.4` in 2 000 HEALPix level-10 cells (nested, about 0.0034 deg² each) drawn uniformly without replacement with seed 21, fetched by `source_id` range (indexed; `source_id` / 2<sup>39</sup> is the level-10 cell). Drawing cells uniformly gives every source of the catalogue the same chance, 2 000 / (12 × 4<sup>10</sup>) = 1.59 × 10<sup>−4</sup>, of being in the sample, so counts scale to the catalogue by that exact fraction (X0, no `MAX(random_index)` query); sources in one cell are correlated (neighbours), which affects only the scatter of X0 and of the sky map, not any certain entry, since S1 and S5 state counts in this fixed sample. Columns `nu_eff_used_in_astrometry`, `pseudocolour` and `ecl_lat` were never used and are dropped. Row-level results are kept for the sources of the first 40 cells drawn (results files stay under 1 MB). Nothing else changes.

第 3 节的样本（`random_index < 200000`）取不到：DR4 中 `random_index` 没有索引，所以哪怕 2 500 行也要扫描整张表，而档案馆对匿名作业在 60 秒处中止（`log.md`）。样本改为：用种子 21 均匀、不放回地抽取 2 000 个 HEALPix 第 10 层天区（嵌套编号，每个约 0.0034 平方度），取其中全部 `ruwe < 1.4` 的五参数或六参数源，按 `source_id` 区间取（有索引；`source_id` / 2<sup>39</sup> 就是第 10 层天区编号）。均匀抽取天区使目录中每个源进入样本的机会都相同，为 2 000 / (12 × 4<sup>10</sup>) = 1.59 × 10<sup>−4</sup>，所以计数按这个精确比例换算到整个目录（X0，不再查询 `MAX(random_index)`）；同一天区中的源彼此相关（是邻居），这只影响 X0 与天图的弥散，不影响任何确定条目，因为 S1 与 S5 陈述的是这个固定样本中的计数。从未用到的 `nu_eff_used_in_astrometry`、`pseudocolour` 与 `ecl_lat` 列去掉。逐源的结果保留最先抽到的 40 个天区中的源。其余不变。

## 5. Results · 结果

Official run 2026-12-30, after amendment 1 (4.9) ([web page](web/index.html); numbers in `results/offset.json`, `results/sample.json`, `results/proxima.json`, `results/pleiades.json`, `results/exploration.json`, `results/checks.json`; ledger in `results/ledger.json`; Lean in `results/lean.json`). The ledger has no issues; every check of 4.8 passed.

2026-12-30 正式运行，按修订 1（4.9）执行（[网页](web/index.html)；数值见 `results/offset.json`、`results/sample.json`、`results/proxima.json`、`results/pleiades.json`、`results/exploration.json`、`results/checks.json`；账本见 `results/ledger.json`；Lean 见 `results/lean.json`）。账本没有问题；4.8 的核查全部通过。

- **Checks (4.8).** 17 sample sources are certainly negative (handled as in S1). Recomputed at k = 4 and 6: n<sub>pos</sub> = 24 382 and 16 847 around 19 878, monotone. Solution types: every Gaia-CRF4 source that passes the cuts is a six-parameter solution (3 679 193 of type 95, none of type 31), so S2–S3 "with each type alone" is the type-95 computation itself and contains trivially; the pre-registered test cannot separate the types in DR4 (7).
  **核查（4.8）。** 样本中 17 个源确定为负（按 S1 处理）。在 k = 4 与 6 重算：n<sub>pos</sub> = 24 382 与 16 847，夹住 19 878，单调。解类型：通过筛选的 Gaia-CRF4 源全是六参数解（类型 95 共 3 679 193 个，类型 31 一个也没有），所以"每种类型单独"的 S2–S3 就是类型 95 本身的计算，包含关系自然成立；预注册的这项检验在 DR4 中分不开两种类型（第 7 节）。
- **S2, the upper bound on the offset.** Quasars, `in_crf4` rows: 10 bins from G = 16.5 to 21.5, 2 571 415 sources, means within −3.6 to +0.7 µas except the faintest bin (G 21.0–21.5: −47.1 ± 8.1 µas), u = 1.06–1.09; largest upper end +2.9 µas. All rows of `gaia_crf4` (3 679 193): means rise to +9.3 µas at G 20.5–21 (the rows outside the frame include stars, whose true parallax is positive), largest upper end +21.0 µas. LMC: 10 bins from G = 15.5 to 20.5, 228 702 stars, means +19.1 to +25.7 µas (the cloud's own parallax, about 20 µas, plus c), u = 1.14–1.90; largest upper end +30.4 µas (G 16.0–16.5). **Stated: c ≤ +30.4 µas.** The upper bound is set by the LMC, as 2.2 required; the quasars alone would give +21.0 µas.
  **S2，偏移的上限。** 类星体，`in_crf4` 行：G = 16.5 到 21.5 共 10 箱，2 571 415 个源，平均值在 −3.6 到 +0.7 µas 之间，只有最暗一箱（G 21.0–21.5：−47.1 ± 8.1 µas）例外，u = 1.06–1.09；最大上端 +2.9 µas。`gaia_crf4` 的全部行（3 679 193）：平均值在 G 20.5–21 升到 +9.3 µas（参考架之外的行包括恒星，它们的真视差为正），最大上端 +21.0 µas。LMC：G = 15.5 到 20.5 共 10 箱，228 702 颗恒星，平均值 +19.1 到 +25.7 µas（这个星云自己的视差约 20 µas，加上 c），u = 1.14–1.90；最大上端 +30.4 µas（G 16.0–16.5）。**陈述：c ≤ +30.4 µas。** 上限由 LMC 决定，这是 2.2 的规定；只用类星体是 +21.0 µas。
- **S3, the lower bound.** Smallest lower end over the quasar bins: −87.8 µas (`in_crf4`, G 21.0–21.5); minus q<sub>max</sub> = 10 µas: **stated c ≥ −97.9 µas, unless `z21.quasar_parallax` fails.** Without the faintest bin the lower end would be −17.9 µas (G 20.5–21: −7.9 − 10).
  **S3，下限。** 类星体各箱的最小下端：−87.8 µas（`in_crf4`，G 21.0–21.5）；减去 q<sub>max</sub> = 10 µas：**陈述 c ≥ −97.9 µas，除非 `z21.quasar_parallax` 不成立。** 去掉最暗一箱，下端将是 −17.9 µas（G 20.5–21：−7.9 − 10）。
- **Error inflation (4.2).** u<sub>Q</sub> = 1.904 (LMC, G 15.5–16.0, the most crowded bin), above the floor 1.5: u = 1.904 for every source.
  **误差放大（4.2）。** u<sub>Q</sub> = 1.904（LMC，G 15.5–16.0，最拥挤的一箱），高于下限 1.5：每个源都取 u = 1.904。
- **S1, finite distances.** 260 141 sample sources (2 000 cells); max |b| = 0.080 mas, no null b. 19 878 intervals lie wholly above zero, 17 wholly below. **Stated: at least 19 861 sources of the sample are at finite distances, unless more than 17 intervals fail on the positive side, or Gaia's bias correction b errs by more than 0.020 mas for sources brighter than G = 15.5 (added after review, 6).**
  **S1，有限距离。** 样本 260 141 个源（2 000 个天区）；最大 |b| = 0.080 mas，没有空的 b。19 878 个区间整个在零之上，17 个整个在零之下。**陈述：样本中至少 19 861 个源在有限距离上，除非在正侧失败的区间多于 17 个，或者对比 G = 15.5 更亮的源，Gaia 的偏差改正 b 的误差超过 0.020 mas（审稿后加入，第 6 节）。**
- **S5, tolerances.** 5 279 intervals with ϖ<sub>hi</sub> ≤ 2 ϖ<sub>lo</sub> and 189 with ϖ<sub>hi</sub> ≤ 1.1 ϖ<sub>lo</sub>. **Stated: at least 5 262 within a factor 2 and at least 172 within 10 %, unless the quasars are nearer than 100 kpc, or more than 17 intervals fail on the positive side, or Gaia's bias correction b errs by more than 0.020 mas for sources brighter than G = 15.5 (added after review, 6).**
  **S5，容差。** 5 279 个区间满足 ϖ<sub>hi</sub> ≤ 2 ϖ<sub>lo</sub>，189 个满足 ϖ<sub>hi</sub> ≤ 1.1 ϖ<sub>lo</sub>。**陈述：至少 5 262 个在 2 倍以内、至少 172 个在 10 % 以内，除非类星体比 100 kpc 更近，或在正侧失败的区间多于 17 个，或者对比 G = 15.5 更亮的源，Gaia 的偏差改正 b 的误差超过 0.020 mas（审稿后加入，第 6 节）。**
- **S4, Proxima Centauri.** Source 5853498713190525696 (G = 9.02, RUWE 1.007, six-parameter): ϖ = 768.0238 ± 0.0102 mas, b = −0.0613 mas; true parallax 767.9378–768.2999 mas. **Stated, unless Gaia's bias correction b errs by more than 0.020 mas for this G = 9.02 source (added after review, 6): at most 1.3022 pc, at least 1.3015 pc unless the quasars are nearer; 3.5827 × 10¹³ to 4.1089 × 10¹³ km and 3.787 to 4.343 years of light travel, unless that fails or the Earth's orbit in 2014–2020 was not Z12's.** The kilometre and light-year interval is ±7 % because Z12's astronomical unit is; in parsecs it is ±0.03 %. The interval is 0.362 mas wide: 0.128 mas the interval of c, 0.040 mas the floors, 0.194 mas the source's own error × 5u.
  **S4，比邻星。** 源 5853498713190525696（G = 9.02，RUWE 1.007，六参数解）：ϖ = 768.0238 ± 0.0102 mas，b = −0.0613 mas；真视差 767.9378–768.2999 mas。**陈述，除非 Gaia 的偏差改正 b 对这个 G = 9.02 的源误差超过 0.020 mas（审稿后加入，第 6 节）：至多 1.3022 pc，除非类星体更近，至少 1.3015 pc；3.5827 × 10¹³ 到 4.1089 × 10¹³ km，光走 3.787 到 4.343 年，除非那一条不成立，或者 2014–2020 年地球的轨道不是 Z12 的。** 千米与光年的区间是 ±7 %，因为 Z12 的天文单位就是这样；以秒差距计只有 ±0.03 %。区间宽 0.362 mas：0.128 mas 是 c 的区间，0.040 mas 是下限，0.194 mas 是该源自己的误差 × 5u。
- **`z21.sphere`, the frontier.** Median interval width W: 0.30–0.36 mas for G = 8–14, 0.61 at G = 15–16, 2.46 at 18–19, 13.1 at 20–21. Within 10 % out to 272 pc (G 8–9), 316 pc (12–13, the largest), 156 pc (15–16), 39 pc (18–19); finite out to 5 704, 6 628, 3 272 and 813 pc. At G = 15–16 the 10 % radius ranges over the sky from 122 to 206 pc. Of the bright width, 0.128 mas is c's interval and 0.040 mas the two floors δ<sub>c</sub>; the rest is 10 u σ.
  **`z21.sphere`，边界。** 区间宽度中位值 W：G = 8–14 为 0.30–0.36 mas，G = 15–16 为 0.61，18–19 为 2.46，20–21 为 13.1。10 % 以内可达 272 pc（G 8–9）、316 pc（12–13，最大）、156 pc（15–16）、39 pc（18–19）；有限距离可达 5 704、6 628、3 272 与 813 pc。G = 15–16 时 10 % 半径在天空上从 122 到 206 pc。亮星的宽度中，0.128 mas 是 c 的区间，0.040 mas 是两个下限 δ<sub>c</sub>；其余是 10uσ。
- **Dialogue (2.4).** D1 `proved`: 0 lies in [−97.9, +30.4] µas, and DR4's own Proxima parallax 768.063 mas lies in our certain interval. D2 `refuted` for the Hipparcos value: 1 166 members, mean ϖ − b = 7.3828 mas, certain mean parallax 7.3271–7.5060 mas, distance 133.22–136.48 pc; van Leeuwen 2009 (120.2 pc) lies outside; Melis et al. 2014 (136.2 pc) and Alfonso & García-Varela 2023 (135.74 pc) lie inside.
  **对话（2.4）。** D1 `proved`：0 落在 [−97.9, +30.4] µas 中，DR4 自己的比邻星视差 768.063 mas 落在我们的确定区间里。D2 对 Hipparcos 的值判 `refuted`：1 166 个成员，ϖ − b 平均 7.3828 mas，确定的平均视差 7.3271–7.5060 mas，距离 133.22–136.48 pc；van Leeuwen 2009（120.2 pc）在区间外；Melis 等 2014（136.2 pc）与 Alfonso 与 García-Varela 2023（135.74 pc）在区间内。
- **Exploration (2.5).** X0: the sample is 1.59 × 10⁻⁴ of the catalogue's sky cells, so about 1.25 × 10⁸ DR4 sources have a certain finite distance, 3.3 × 10⁷ within a factor 2 and 1.2 × 10⁶ within 10 % (estimates; cells are correlated). X1: at k = 3 with the floors, n<sub>pos</sub> = 31 860 and the 10 % radius at G = 15–16 is 229 pc; without floors 33 268 and 260 pc; at k = 1 without floors 91 025, but 5 018 sources are then "certainly negative" — k = 5 with the floors against k = 3 without them costs a factor 1.7 in the radius (156 against 260 pc), and keeps the failure rate at 17 in 260 141 (6.5 × 10⁻⁵, against 148 at k = 3). X2: the quasar offset in bins of width 0.2 in sin β (β the ecliptic latitude) ranges from −1.3 to +1.2 µas, every bin consistent with every other at 5s: no trend with the scanning law; the trend with ν<sub>eff</sub> could not be tested (no five-parameter quasars).
  **探索（2.5）。** X0：样本占目录天区的 1.59 × 10⁻⁴，所以约 1.25 × 10⁸ 个 DR4 源有确定的有限距离，3.3 × 10⁷ 个在 2 倍以内，1.2 × 10⁶ 个在 10 % 以内（估计；天区内相关）。X1：k = 3 且有下限时 n<sub>pos</sub> = 31 860，G = 15–16 的 10 % 半径为 229 pc；没有下限时 33 268 与 260 pc；k = 1 且没有下限时 91 025，但这时有 5 018 个源"确定为负"——k = 5 加下限与不加下限的 k = 3 相比，半径少了 1.7 倍（156 对 260 pc），失败率保持在 260 141 中 17 个（6.5 × 10⁻⁵，k = 3 时为 148 个）。X2：类星体偏移按 sin β（β 为黄纬）分箱，箱宽 0.2，从 −1.3 到 +1.2 µas，各箱在 5s 下彼此一致：与扫描规律无关；与 ν<sub>eff</sub> 的关系无法检验（没有五参数类星体）。

## 6. Referee notes · 审稿意见

An independent referee (a separate agent given the code, the cached data, the results and README sections 1–4 and 8, not our conclusions) checked the method against the literature and the ledger's classes, and a reader review of the Wiki chapter checked its explanations and worked numbers (its points were applied to the chapter). The referee's findings and what was done:

独立审稿人（另一个 agent，拿到代码、缓存的数据、结果以及 README 第 1–4 节与第 8 节，没有拿到我们的结论）对照文献核查了方法与账本的类别；对 Wiki 章节的读者审阅核查了其中的解释与算例（意见已改进章节）。审稿人的意见与处理：

1. **Serious: the offset c is measured only for G ≥ 15.5.** The quasar bins start at G = 16.5 and the LMC bins at 15.5, but S1, S5 and S4 use b and C for sources of any brightness, and Gaia's bias model is least certain for bright stars (the EDR3 correction was off by about 14 µas there: Riess et al. 2021, arXiv:2012.08534; Zinn 2021, arXiv:2101.07252). Of the 189 intervals within 10 %, 165 are brighter than G = 15.5; Proxima is at G = 9.02. Accepted and fixed: S1, S5 and S4 (and the Pleiades verdict) now carry the clause "or Gaia's bias correction b errs by more than 0.020 mas for sources brighter than G = 15.5, where neither population measures c", as a Vocab assumption `BiasBright` in the Lean ledger. The clause was added after the run, from the review (log.md, decision 7); no number changed. The literature offsets for bright stars (about 14 µas) lie inside δ<sub>c</sub>, so the clause is expected to hold, but it is not earned here.
   **严重：偏移 c 只在 G ≥ 15.5 测量过。** 类星体的箱从 G = 16.5 开始，LMC 从 15.5 开始，而 S1、S5 与 S4 对任何亮度的源都用了 b 与 C，Gaia 的偏差模型恰恰对亮星最不确定（EDR3 的改正在那里偏了约 14 µas：Riess 等 2021，arXiv:2012.08534；Zinn 2021，arXiv:2101.07252）。189 个 10 % 以内的区间中有 165 个比 G = 15.5 更亮；比邻星的 G = 9.02。接受并改正：S1、S5 与 S4（以及昴星团的判定）现在都带上出口"或者对比 G = 15.5 更亮、两个族群都没有测量 c 的源，Gaia 的偏差改正 b 的误差超过 0.020 mas"，在 Lean 账本中是 Vocab 假定 `BiasBright`。这个出口是运行之后根据审稿加入的（log.md，决定 7）；没有任何数改变。文献给出的亮星偏移（约 14 µas）在 δ<sub>c</sub> 之内，所以预计这个出口成立，但本研究没有挣得它。
2. **Serious: the seventeen failures do not inform bright failures.** S1's "unless more than 17 intervals fail" uses the observed failures as a rate, but all 17 are faint crowded sources. Accepted: the failures are now described (`results/sample.json` diagnostics, section 7), and the bright-star clause of point 1 covers the bright end; no bright interval lies wholly below zero (0 of 6 701).
   **严重：十七次失败说明不了亮星的失败。** S1 的"除非失败的区间多于 17 个"把观测到的失败当作比率，但 17 个都是暗而拥挤的源。接受：失败的源已经描述（`results/sample.json` 的 diagnostics，第 7 节），亮端由第 1 点的亮星出口覆盖；亮星中没有一个区间整个在零之下（6 701 中 0 个）。
3. Minor: the colour test of X2 is empty (no five-parameter quasars). Accepted as a limitation; already stated in section 5.
   次要：X2 的颜色检验是空的（没有五参数类星体）。作为局限接受；第 5 节已经写明。
4. Minor: the solution-type check of 4.8 is vacuous in DR4, and the domain written in 4.1 does not match the bins (quasars start at G = 16.5, the LMC at 15.5). Accepted; recorded here and in section 5; the bright end is handled by point 1.
   次要：4.8 的解类型核查在 DR4 中是空的，4.1 写的范围与实际的箱不符（类星体从 G = 16.5、LMC 从 15.5 开始）。接受；记录在这里和第 5 节；亮端由第 1 点处理。
5. Minor: the kilometre widening. The referee read the 2 × 10⁻⁵ widening in `run.py` against the 5 × 10⁻⁵ in the README. Rejected: the two numbers are about different things. The 5 × 10⁻⁵ (section 3) is how well Z12 earned the shape of the ephemeris that fixes the pipeline's astronomical unit; the 2 × 10⁻⁵ in `run.py` is a rounding margin on the conversion of parsecs to kilometres through Z12's a, applied outward. The kilometre interval (±7 %) is dominated by a either way.
   次要：千米的加宽。审稿人把 `run.py` 中 2 × 10⁻⁵ 的加宽与 README 中的 5 × 10⁻⁵ 对照。不接受：两个数说的是不同的事。5 × 10⁻⁵（第 3 节）是 Z12 对决定管线天文单位的历表形状挣得的精度；`run.py` 中的 2 × 10⁻⁵ 是经 Z12 的 a 把秒差距换成千米时的取整余量，向外应用。无论如何，千米区间（±7 %）由 a 主导。
6. Minor: D1 is a weak test. 0 in [−97.9, +30.4] µas and DR4's own Proxima value in our interval are consistency checks, not tests that could easily have failed. Accepted; the verdict stands as written, with this note.
   次要：D1 是弱检验。0 落在 [−97.9, +30.4] µas 中、DR4 自己的比邻星值落在我们的区间中，是一致性核查，不是容易失败的检验。接受；判定照写，附上这条说明。
7. Minor: Proxima's perspective acceleration and colour. At 1.3 pc and G = 9 Proxima is outside every calibration population; covered by the bright-star clause of point 1 (its parallax changes by far less than δ<sub>c</sub> over the mission).
   次要：比邻星的透视加速度与颜色。在 1.3 pc、G = 9 处，比邻星不属于任何定标族群；由第 1 点的亮星出口覆盖（它的视差在任务期间的变化远小于 δ<sub>c</sub>）。
8. Suggestion: measure c at the bright end with bright LMC and SMC supergiants (G 11–15.5). Recorded as an open question (section 7).
   建议：用 LMC 与 SMC 的亮超巨星（G 11–15.5）在亮端测量 c。记为开放问题（第 7 节）。

The Pleiades literature was checked: van Leeuwen 2009 (arXiv:0902.1039, 120.2 pc) and Melis et al. 2014 (arXiv:1408.6544, 136.2 pc) confirmed; the LMC distance of Pietrzyński et al. 2019 (arXiv:1903.08096, 49.59 kpc, about 20.2 µas) confirmed; the 135.74 pc of Alfonso & García-Varela 2023 was not confirmed by the referee and is quoted only as a comparison.

昴星团的文献已核对：van Leeuwen 2009（arXiv:0902.1039，120.2 pc）与 Melis 等 2014（arXiv:1408.6544，136.2 pc）得到确认；Pietrzyński 等 2019 的 LMC 距离（arXiv:1903.08096，49.59 kpc，约 20.2 µas）得到确认；Alfonso 与 García-Varela 2023 的 135.74 pc 审稿人没有确认，只作为比较引用。

## 7. Open questions · 开放问题

- **The faintest quasars set the lower bound.** One bin, G = 21.0–21.5, is 47 µas below the others and alone moves C<sub>lo</sub> from about −18 to −98 µas. Whether it is the known negative bias of quasars in host galaxies (DR4 known issues) or a real offset for faint sources matters for every faint star; a morphological cut (point-like quasars only) is the obvious next test.
  **最暗的类星体决定了下限。** G = 21.0–21.5 这一箱比其他箱低 47 µas，单独把 C<sub>lo</sub> 从约 −18 推到 −98 µas。它是已知的宿主星系中类星体的负偏差（DR4 已知问题），还是暗源真实的偏移，对每颗暗星都要紧；按形态筛选（只用点状类星体）是显然的下一步检验。
- **The LMC sets the upper bound, and its own parallax is in it.** The cloud's 20 µas is counted as offset; a population farther away with enough point sources (the SMC, dwarf galaxies) or an earned bound on the LMC's distance (Cepheids, eclipsing binaries: Z22) would lower C<sub>hi</sub> to near the quasars' +3 µas, and every interval would narrow by about 0.03 mas.
  **LMC 决定了上限，而它自己的视差也算在里面。** 星云的 20 µas 被算成了偏移；一个更远且点源足够多的族群（SMC、矮星系），或者挣得的 LMC 距离界限（造父变星、食双星：Z22），会把 C<sub>hi</sub> 降到接近类星体的 +3 µas，每个区间约窄 0.03 mas。
- **Five- and six-parameter solutions.** Every quasar that passes the cuts, and every one of the 260 141 sample sources, has `astrometric_params` = 95; none has 31, although 4 % of the first million rows by `random_index` did (log.md). Whether code 31 sources differ, and why none fell in the sample, is open; the statements cover what was selected.
  **五参数与六参数解。** 通过截断条件的每个类星体、样本的全部 260 141 个源，`astrometric_params` 都是 95；没有一个是 31，尽管按 `random_index` 的前一百万行中有 4 % 是（log.md）。代码为 31 的源是否不同、为什么样本中一个也没有，仍是开放问题；陈述只覆盖所选的源。
- **Seventeen failures.** All 17 certainly negative sources are faint (G = 19.1–21.4) and lie in crowded fields within 10° of the Galactic plane, 15 of them within 22° of the Galactic centre, several in the same cell (`results/sample.json` diagnostics), with parallaxes down to −56 mas: bad solutions in crowding. They say little about failures among bright stars, which is why the bright-star clause was added (6).
  **十七次失败。** 17 个确定为负的源全都很暗（G = 19.1–21.4），位于银道面 10° 以内的拥挤天区，其中 15 个在银心 22° 以内，有几个在同一个天区里（`results/sample.json` 的 diagnostics），视差低到 −56 mas：是拥挤处的坏解。它们对亮星中的失败说明不了多少，所以加入了亮星的出口（第 6 节）。
- **The bright end of the offset.** c is measured only for G ≥ 15.5; brighter sources rest on Gaia's b being right within δ<sub>c</sub> (6, point 1). Bright supergiants of the LMC and SMC (G 11–15.5), whose parallaxes are known to be about 20 and 16 µas, would measure c there and could turn the bright-star clause into an earned bound.
  **偏移的亮端。** c 只在 G ≥ 15.5 测量过；更亮的源依赖 Gaia 的 b 在 δ<sub>c</sub> 以内正确（第 6 节第 1 点）。LMC 与 SMC 的亮超巨星（G 11–15.5）视差已知约为 20 与 16 µas，可以在那里测量 c，把亮星的出口变成挣得的界限。
- **Kilometres need a better astronomical unit.** Proxima in parsecs is known to 0.03 %, in kilometres to 7 %: Z12's a is the bottleneck (as it was for Z14).
  **千米需要更好的天文单位。** 比邻星以秒差距计精确到 0.03 %，以千米计只到 7 %：瓶颈是 Z12 的 a（Z14 也是如此）。

## 8. Exploring via chat · 对话探索

`python -m astrolab explore 018 --tag <topic> --set k=3` and similar. Parameters (`PARAMS` in `run.py`): `k`, `delta_c` (δ<sub>c</sub>, mas), `q_max` (mas), `u_floor`, `ruwe_max`, `min_bin`, `tolerances`, `sample_cells`. Example questions: "how far does the 10 % sphere reach if the quasars' faintest bin is dropped?" (`--set min_bin=...` does not do it; edit the G range); "what if δ<sub>c</sub> were 0.005 mas?" (`--set delta_c=0.005`).

`python -m astrolab explore 018 --tag <主题> --set k=3` 等。参数（`run.py` 中的 `PARAMS`）：`k`、`delta_c`（δ<sub>c</sub>，mas）、`q_max`（mas）、`u_floor`、`ruwe_max`、`min_bin`、`tolerances`、`sample_cells`。示例问题："去掉类星体最暗一箱，10 % 球能伸多远？"（`--set min_bin=...` 做不到；要改 G 的范围）；"如果 δ<sub>c</sub> 是 0.005 mas 呢？"（`--set delta_c=0.005`）。

## Notation · 符号

| Symbol · 符号 | English | 中文 | Section · 节 |
|---|---|---|---|
| ϖ | measured parallax (Gaia's fit) | 测得的视差（Gaia 的拟合） | 2.1 |
| p | true parallax, A/d | 真视差，A/d | 2.1 |
| b | Gaia's tentative parallax bias | Gaia 的暂定视差偏差 | 3 |
| c | offset left after b | 扣除 b 之后剩下的偏移 | S2, S3 |
| C<sub>lo</sub>, C<sub>hi</sub> | certain bounds on c | c 的确定界限 | S2, S3 |
| Z, s, u | a bin's weighted mean of ϖ − b, its standard error, its unit-weight error | 一箱 ϖ − b 的加权平均、标准误差、单位权误差 | 4.1, 4.2 |
| q<sub>max</sub> | threshold on the quasars' mean true parallax | 类星体平均真视差的门槛 | S3 |
| δ<sub>c</sub> | floor for b's variation | b 的变化的下限 | 4.4 |
| ϖ<sub>lo</sub>, ϖ<sub>hi</sub>, W | ends and width of a source's certain parallax interval | 一个源确定视差区间的两端与宽度 | 4.3 |
| R, D<sub>R</sub>, D<sub>∞</sub> | tolerance factor; sphere radius within R; radius of finite distances | 容差倍数；R 以内的球半径；有限距离的半径 | `z21.sphere` |
| n<sub>pos</sub>, n<sub>neg</sub>, n<sub>2</sub>, n<sub>1.1</sub> | sample counts (above zero, below zero, within ×2, within 10 %) | 样本计数（在零之上、零之下、2 倍以内、10 % 以内） | S1, S5 |
