# Zero-assumption Z14 · The Sun · 零预设 Z14 · 太阳

> Bilingual in one file: each English paragraph is followed by its Chinese counterpart; English is authoritative (rule for the zero-assumption series, AGENTS.md section 2). Web page online: [https://sudoghut.github.io/astrolab/studies/017-z14-the-sun/web/](https://sudoghut.github.io/astrolab/studies/017-z14-the-sun/web/)
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准（零预设系列的规则，AGENTS.md 第二条）。

> Fourth main-line unit of the zero-assumption series and the last of part 1. Follows **framework v2** ([Z00](../013-z00-zero-assumption-framework/README.md)); the admission classes, the certainty criterion C1–C4 (k = 5) and the ledger format are Z00's and are not repeated here. Prerequisites: [Z12](../015-z12-solar-system-scale-and-gravity/README.md) (the Earth's mean distance from the Sun in km, the Sun's GM), [Z13](../016-z13-scale-of-time/README.md) (the age of the oldest dated solid). New knowledge blocks: K05 (thermal radiation) and K06 (reaction energies, widened, 2.2). This is the first unit that uses elimination with a physical partition; the user settled the method on 2026-12-29 as Z00's six steps unchanged (`v1`, 2.2). Sections 1–4 are the pre-registration (2026-12-29), written before any interval, temperature or bound was computed from the real measurements; the real data seen beforehand are the format checks listed in `log.md` (column names and eight daily rows of each irradiance file, and the cited radius values while verifying them). Work item: T-119. Handbook: [wiki Study-017-z14-the-sun](https://github.com/sudoghut/astrolab/wiki/Study-017-z14-the-sun).
>
> 零预设系列的第四个主线单元，也是第一部的最后一个。遵循**总纲 v2**（[Z00](../013-z00-zero-assumption-framework/README.md)）；准入类别、确定性判据 C1–C4（k = 5）与账本格式以 Z00 为准，这里不重复。前置单元：[Z12](../015-z12-solar-system-scale-and-gravity/README.md)（以千米计的地球到太阳的平均距离、太阳的 GM）、[Z13](../016-z13-scale-of-time/README.md)（已定年的最老固体的年龄）。新知识块：K05（热辐射）与 K06（反应能量，范围放宽，见 2.2）。这是第一个用物理划分做排除法的单元；用户于 2026-12-29 把方法定稿为 Z00 的六步原样（`v1`，见 2.2）。第 1–4 节是预注册（pre-registration）（2026-12-29），写于由真实测量算出任何区间、温度或界限之前；此前看过的真实数据只有 `log.md` 中列出的格式检查（两份辐照度文件的列名与各八行日值，以及核实所引半径数值时看到的数）。待办编号：T-119。手册：[Wiki 页面 Study-017-z14-the-sun](https://github.com/sudoghut/astrolab/wiki/Study-017-z14-the-sun)。

## 1. Question · 问题

From the Sun's measured irradiance at the Earth and its measured angular size, the scale of the Solar System and the Sun's GM earned in Z11–Z12, the ages of Z13, and laboratory laws of radiation and of reaction energies, without assuming any model of the Sun: how bright, how large and how hot is the Sun, which sources of its energy can be excluded, and which assumptions does each answer still stand on?

只用在地球上测得的太阳辐照度与太阳的视大小、Z11–Z12 挣得的太阳系尺度与太阳的 GM、Z13 的年龄，以及实验室的辐射定律与反应能量，不假定任何太阳模型：太阳有多亮、多大、多热？它的能源可以排除哪些？每个答案还依赖哪些假设？

Z12 found how far away the Sun is and how strongly it pulls; Z13 found how old the oldest solids that orbit it are. This unit turns to the Sun itself. Three quantities are measured from the Earth (how much power per square metre arrives, how large the disc looks, and from these how bright each part of the disc is); three follow by geometry (its radius, its power if it shines alike in every direction, and how hot its surface must be if its light is heat radiation). Then the unit asks what keeps it shining. Z00 expected this to be decided by elimination: chemical burning and slow contraction would run out, so only something else is left. The pre-registration sets out exactly what each exclusion needs, so that the run can show which of those needs the certain entries meet.

Z12 求出了太阳有多远、引力有多强；Z13 求出了绕它运行的最老固体有多老。本单元转向太阳本身。三个量在地球上测得（每平方米接收到多少功率、圆面看起来多大，以及由二者得到的圆面每一部分有多亮）；三个量由几何推出（它的半径、如果它向各方向同样发光时的功率，以及如果它的光是热辐射，它的表面至少要多热）。然后本单元问：是什么让它一直发光？Z00 预期这要用排除法决定：化学燃烧与缓慢收缩会耗尽，于是只剩别的东西。预注册事先写清每一次排除需要什么，运行结果就能显示确定条目满足了其中哪些。

## 2. Hypothesis and decision criteria · 假设与判据

> **Amendment 1 (4.8).** After the independent review, K05's tested domain is 933.473 K (not 1357.77 K), S1 and S3 carry the escape clause "or the Earth's orbit at the epochs used was not the one Z12 measured" (the 1 au reduction is checked against Z12's orbit), S4–S7 state that assumption in the same words, and S7 is for matter falling from rest. The text below is the pre-registration as written.
>
> **修订 1（4.8）。** 独立审稿之后，K05 的检验范围为 933.473 K（不是 1357.77 K），S1 与 S3 带上出口"或者所用年代地球的轨道不是 Z12 测得的那一条"（1 au 归算与 Z12 的轨道比对），S4–S7 用同样的话陈述这一假设，S7 针对从静止落下的物质。下面的文字是预注册原文。

### 2.1 The chain of steps · 推导链

Each step is written as observation → derivation → result; each result is a ledger entry, and later steps cite it only by its id. An interval is taken at the conservative end, every input at value ± (5σ + δ<sub>sys</sub>), with interval arithmetic (Z00 C2). Where an input is a cited number without a stated uncertainty, only its δ<sub>sys</sub> applies, and that is said where it happens.

每一步都按"观测 → 推导 → 结论"写；每个结论是一个账本条目，后面的步骤只通过编号引用它。区间取保守端，每个输入取 值 ± (5σ + δ<sub>sys</sub>)，用区间算术（Z00 C2）。引用的数没有给出误差时，只加它的 δ<sub>sys</sub>，在用到的地方写明。

- **S1 `z14.tsi`** (target: `certain`, measurement). Electrical-substitution radiometers on two spacecraft in Earth orbit (SORCE TIM, 2003–2020; TSIS-1 TIM, 2018 onwards) measured, day by day, the power per unit area arriving from the Sun, the *total solar irradiance*. The providers reduce each day's value to the Earth's mean distance (column `tsi_1au`, 4.3 says what that reduction uses). The entry states: on every valid day of the record (4.1), the irradiance at the Earth's mean distance lay between `F_lo` and `F_hi` W m⁻², the lowest day at its −5σ end lowered by the floor and the highest day at its +5σ end raised by it, over `N_days` valid days spanning `span_yr` years.
  **S1 `z14.tsi`**（目标：`certain`，测量）。地球轨道上两台航天器的电替代辐射计（SORCE TIM，2003–2020；TSIS-1 TIM，2018 年起）逐日测量从太阳到达的单位面积功率，即*太阳总辐照度*（total solar irradiance）。数据提供方把每天的值归算到地球的平均距离（`tsi_1au` 列；4.3 说明这一归算用了什么）。条目陈述：在记录中每个有效日（4.1），地球平均距离处的辐照度介于 `F_lo` 与 `F_hi` W m⁻² 之间——最低的一天取其 −5σ 端再减去下限，最高的一天取其 +5σ 端再加上下限——共 `N_days` 个有效日，跨 `span_yr` 年。

- **S2 `z14.angular_radius`** (target: `certain`, measurement, cited). The angular radius of the Sun's visible disc at the Earth's mean distance, α, lies between `a_lo` and `a_hi` arcseconds. Three determinations by different methods are cited (3): 959.01″ from a drift-scan solar astrolabe, which times the passage of the two limbs across a fixed circle of altitude as the Earth turns (Penna et al. 2002); 959.63″ from heliometer measurements (Auwers 1891); 959.94″ from eclipses and transits of Venus (2015). The interval runs from the lowest to the highest, each widened by 5σ of its stated error where one is given and by a floor of 0.50″ (4.4). **Cited, not recomputed** (3 says why).
  **S2 `z14.angular_radius`**（目标：`certain`，测量，引用）。在地球的平均距离上，太阳可见圆面的角半径 α 介于 `a_lo` 与 `a_hi` 角秒之间。引用三种不同方法的测定（第 3 节）：959.01″，来自漂移扫描式太阳等高仪（solar astrolabe），它在地球转动时为两侧边缘越过一条固定高度圈计时（Penna 等 2002）；959.63″，来自量日仪（heliometer）测量（Auwers 1891）；959.94″，来自日食与金星凌日（2015）。区间从最低到最高，各按给出的误差加宽 5σ（有误差时），再加 0.50″ 的下限（4.4）。**引用、未复算**（第 3 节说明原因）。

- **S3 `z14.hotter_than_lab`** (target: `certain`, disjunction). The irradiance F arrives from the disc. If every direction inside the disc delivered an intensity (power per unit area per unit solid angle) of at most I<sub>max</sub>, the irradiance could be at most π sin²α · I<sub>max</sub> (4.2: the disc's solid angle weighted by the cosine of the angle of arrival is exactly π sin²α). So the disc's average intensity, I = F / (π sin²α), is a lower bound on the brightest part of it, and it uses no distance: both F and α are at the same distance. Knowledge block K05: anything that emits because it is hot, at a temperature T, sends at most the intensity σT⁴/π (Planck's law integrated over wavelength; tested in the laboratory up to the freezing point of copper, 1357.77 K; 2.2). The entry states: the layers the Sun's light leaves from have a part hotter than 1357.77 K, or the Sun's light is not (only) thermal emission. It is certain when I at its lower end exceeds σ (1357.77 K)⁴/π.
  **S3 `z14.hotter_than_lab`**（目标：`certain`，析取式）。辐照度 F 来自圆面。如果圆面内每个方向送来的强度（单位面积、单位立体角的功率）至多为 I<sub>max</sub>，辐照度至多为 π sin²α · I<sub>max</sub>（4.2：按到达角余弦加权的圆面立体角恰为 π sin²α）。所以圆面的平均强度 I = F / (π sin²α) 是其中最亮部分的下限，而且不用距离：F 与 α 是在同一距离上的。知识块 K05：任何因为热而发光的东西，在温度 T 下送出的强度至多为 σT⁴/π（普朗克定律对波长积分；在实验室中检验到铜的凝固点 1357.77 K；见 2.2）。条目陈述：太阳的光所离开的那些层中有一部分比 1357.77 K 更热，或者太阳的光不是（只是）热辐射。当 I 的下端超过 σ (1357.77 K)⁴/π 时它确定。

- **`z14.brightness_temperature`** (frontier, inference). The target beyond it: the temperature of a perfect thermal emitter as bright as the Sun's disc on average, T<sub>b</sub> = (π I / σ)<sup>1/4</sup> = (F / (σ sin²α))<sup>1/4</sup>, lies between `T_lo` and `T_hi` K. It needs Planck's law at temperatures above its tested domain (`E`). Reported with the interval; no Lean module.
  **`z14.brightness_temperature`**（边界，推理）。边界之外的目标：与太阳圆面平均一样亮的理想热辐射体的温度 T<sub>b</sub> = (π I / σ)<sup>1/4</sup> = (F / (σ sin²α))<sup>1/4</sup> 介于 `T_lo` 与 `T_hi` K 之间。它需要把普朗克定律用到检验过的温度之上（`E`）。随区间一起报告；没有 Lean 模块。

- **S4 `z14.radius`** (target: `certain`, disjunction). The disc's angular radius at the Earth's mean distance a, times a, is the radius of the visible disc: R = a sin α (the limb is where the line of sight grazes the Sun, perpendicular to the radius). With a from Z12 (`z12.au_km`, 1977–1995): R lies between `R_lo` and `R_hi` km, or the Earth's mean distance from the Sun at the epochs of the diameter measurements lay outside Z12's interval for 1977–1995 (the angular radius was measured in other decades; nothing in this unit shows the mean distance is the same then).
  **S4 `z14.radius`**（目标：`certain`，析取式）。圆面在地球平均距离 a 处的角半径乘以 a，就是可见圆面的半径：R = a sin α（边缘是视线擦过太阳、与半径垂直的地方）。a 取自 Z12（`z12.au_km`，1977–1995）：R 介于 `R_lo` 与 `R_hi` km 之间，或者在直径测量的那些年代，地球到太阳的平均距离落在 Z12 对 1977–1995 年给出的区间之外（角半径是在别的年代测的；本单元没有任何东西表明那时的平均距离相同）。

- **S5 `z14.luminosity_iso`** (target: `certain`, disjunction). The power crossing a sphere of radius a around the Sun is the irradiance integrated over that sphere (energy conservation and geometry, K05). The Earth samples only directions near the plane of its orbit. The *isotropic-equivalent luminosity*, L<sub>iso</sub> = 4π a² F, is the power the Sun would emit if it sent in every direction what it sends towards the Earth. The entry states: L<sub>iso</sub> lies between `Liso_lo` and `Liso_hi` W, or the Earth's mean distance from the Sun in 2003–2025 lay outside Z12's interval for 1977–1995.
  **S5 `z14.luminosity_iso`**（目标：`certain`，析取式）。穿过以太阳为心、半径为 a 的球面的功率，等于辐照度在该球面上的积分（能量守恒与几何，K05）。地球只采样到它的轨道平面附近的方向。*各向同性等效光度*（isotropic-equivalent luminosity）L<sub>iso</sub> = 4π a² F，是太阳若向每个方向都送出它送向地球的那么多时的功率。条目陈述：L<sub>iso</sub> 介于 `Liso_lo` 与 `Liso_hi` W 之间，或者 2003–2025 年地球到太阳的平均距离落在 Z12 对 1977–1995 年给出的区间之外。

- **`z14.luminosity`** (frontier, inference). The target beyond it: the Sun's total power L lies in the same interval. It needs the Sun to emit, per unit solid angle, as much in every direction as towards the plane of the Earth's orbit (`H`). From the Earth the directions sampled form one great circle, tilted 7.25° to the Sun's equator (the tilt is not used in any certain entry); exploration X1 asks what the year's swing of the Earth's position along that circle shows.
  **`z14.luminosity`**（边界，推理）。边界之外的目标：太阳的总功率 L 落在同一区间内。它需要太阳在每个方向上单位立体角的发射都与朝向地球轨道平面的一样多（`H`）。从地球上采样到的方向构成一个大圆，与太阳赤道倾斜 7.25°（这个倾角不用于任何确定条目）；探索 X1 问：地球沿这个大圆位置的周年摆动能显示什么。

- **S6 `z14.chemical_limit`** (target: `certain`, disjunction). Knowledge block K06 (chemical part): forming chemical bonds among neutral atoms releases at most ε<sub>chem</sub> = 10⁹ J per kg of the matter involved (2.2). A body of mass M can therefore supply at most ε<sub>chem</sub> M by chemistry, and at a power of at least L it lasts at most t<sub>chem</sub> = ε<sub>chem</sub> M / L. The mass in kg is not earned: Z12 measured GM, and M = GM / G with the laboratory G is an extrapolation (Z12 amendment 2). The entry states: chemistry could keep the Sun shining at its present power for at most `t_chem` years, or the laboratory G does not hold for the Sun (its mass exceeds GM<sub>hi</sub>/G<sub>lab</sub>), or the Sun's total power is below `Liso_lo` (it emits less away from the Earth's orbital plane), or the Earth's mean distance in 2003–2025 lay outside Z12's interval.
  **S6 `z14.chemical_limit`**（目标：`certain`，析取式）。知识块 K06（化学部分）：中性原子之间形成化学键，每千克参与的物质至多释放 ε<sub>chem</sub> = 10⁹ J（2.2）。所以质量为 M 的物体靠化学至多能提供 ε<sub>chem</sub> M，在至少为 L 的功率下至多维持 t<sub>chem</sub> = ε<sub>chem</sub> M / L。以千克计的质量没有挣得：Z12 测得的是 GM，用实验室的 G 求 M = GM / G 是外推（Z12 修订 2）。条目陈述：化学至多能让太阳以现在的功率发光 `t_chem` 年，或者实验室的 G 对太阳不成立（它的质量超过 GM<sub>hi</sub>/G<sub>lab</sub>），或者太阳的总功率低于 `Liso_lo`（它在离开地球轨道平面的方向上发射得更少），或者 2003–2025 年地球的平均距离落在 Z12 的区间之外。

- **S7 `z14.infall_rate`** (target: `certain`, disjunction). Matter falling onto the Sun from far away arrives at its surface with at most GM/R of kinetic energy per kg, and no more than that can be turned into light (energy conservation; GM from `z12.sun_gm`, R from S4; no G is needed). The entry states: if matter falling in from outside supplied the Sun's power, at least `mdot` kg would have to fall onto it every second, or the Sun's total power is below `Liso_lo`, or the Earth's mean distance at the epochs used lay outside Z12's interval.
  **S7 `z14.infall_rate`**（目标：`certain`，析取式）。从远处落到太阳上的物质，到达表面时每千克至多带有 GM/R 的动能，能变成光的不会更多（能量守恒；GM 取自 `z12.sun_gm`，R 取自 S4；不需要 G）。条目陈述：如果太阳的功率由从外面落进来的物质提供，每秒至少要有 `mdot` kg 落到它上面，或者太阳的总功率低于 `Liso_lo`，或者所用年代中地球的平均距离落在 Z12 的区间之外。

- **S8 `z14.energy_source`** (`in_resolution`, route `eliminate`, method `v1`; 2.2). The target A: *the Sun's emission is powered by nuclear reactions*. The partition and what excluding each cell needs are fixed in 2.2; the run reports, cell by cell, whether the certain entries exclude it.
  **S8 `z14.energy_source`**（`in_resolution`，途径 `eliminate`，方法 `v1`；2.2）。目标 A：*太阳的发射由核反应供能*。划分以及排除每个格子需要什么，在 2.2 中固定；运行逐格报告确定条目是否排除了它。

- **`z14.specific_energy`** (frontier, inference). The target beyond it: whatever powers the Sun has released at least `e_spec` J per kg of the Sun's mass, more than chemistry can (by the factor `x_chem`) and more than contraction can under a stated interior structure (by `x_grav`), and no more than the fusion of hydrogen into helium releases per kg of hydrogen (K06, 6.40 × 10¹⁴ J/kg). It needs: the Sun has shone at no less than `Liso_lo` for at least as long as Erg Chech 002 has existed (`z13.solids_age`, `E`: its age and the Sun's are tied by X2 of Z00, `z13.sun_age`), the laboratory G for the Sun (`E`), equal emission in all directions (`H`), and, for the comparison with contraction only, an interior structure (`H`, 4.6).
  **`z14.specific_energy`**（边界，推理）。边界之外的目标：给太阳供能的东西，每千克太阳质量至少已经释放 `e_spec` J，比化学能多（倍数 `x_chem`），比在指定内部结构下的收缩能多（倍数 `x_grav`），且不超过氢聚变为氦时每千克氢释放的能量（K06，6.40 × 10¹⁴ J/kg）。它需要：太阳以不低于 `Liso_lo` 的功率发光的时间至少与 Erg Chech 002 存在的时间一样长（`z13.solids_age`；`E`：它的年龄与太阳的年龄之间的联系就是 Z00 的 X2，`z13.sun_age`）、实验室的 G 对太阳成立（`E`）、各方向发射相同（`H`），以及仅在与收缩比较时需要的内部结构（`H`，4.6）。

### 2.2 Knowledge blocks and the elimination · 知识块与排除法

**K05 · Thermal radiation (`L`).** (a) Energy conservation and geometry: in empty space the power crossing any closed surface around a source is the same, so the power per unit area falls as 1/r² from a point source and the irradiance from a disc of uniform intensity I and angular radius α is π I sin²α (4.2). (b) Planck's law: matter in thermal equilibrium at temperature T emits, at each wavelength, at most the intensity of a perfect absorber (Kirchhoff), B<sub>λ</sub>(T); integrated, at most σT⁴/π, σ = 5.670374419 × 10⁻⁸ W m⁻² K⁻⁴ (exact, from h, k and c; a definition, not a test). Tested domain used here: up to 1357.77 K, the freezing point of copper, where radiometric temperatures computed from Planck's law agree with the thermodynamic temperatures fixed by gas thermometry and absolute radiometry within their uncertainties (sources in 3). Above it, the International Temperature Scale *defines* temperature through Planck's law, so the law is not tested there by that scale; we use nothing above 1357.77 K.

**K05 · 热辐射（`L`）。** (a) 能量守恒与几何：在真空中，穿过包围源的任何闭合曲面的功率都相同，所以点源的单位面积功率按 1/r² 减小，而强度均匀为 I、角半径为 α 的圆面产生的辐照度是 π I sin²α（4.2）。(b) 普朗克定律：温度为 T、处于热平衡的物质，在每个波长上发射的强度至多等于理想吸收体的强度（基尔霍夫），即 B<sub>λ</sub>(T)；对波长积分，至多为 σT⁴/π，σ = 5.670374419 × 10⁻⁸ W m⁻² K⁻⁴（由 h、k、c 精确导出；是定义，不是检验）。这里用的适用域：到铜的凝固点 1357.77 K 为止；在这一温度以下，由普朗克定律算出的辐射温度与由气体测温和绝对辐射测量定出的热力学温度在误差内一致（出处见第 3 节）。在它之上，国际温标用普朗克定律*定义*温度，所以那个温标在那里检验不了这条定律；我们不用 1357.77 K 以上的任何东西。

**K06 · Reaction energies (`L`), widened.** Z00 named K06 "mass–energy equivalence and nuclear fusion". This unit also needs the laboratory upper bound on chemical energy, and a unit may bring in at most two blocks, so K06 is widened (a dated amendment of Z00, done in the same change) to *energies released by reactions, measured in the laboratory: chemical (bond energies) and nuclear (mass defects, with E = mc²)*. (a) Chemical: of all substances whose atomization energies have been measured, molecular hydrogen releases the most per unit mass on forming, 4.478 eV per 2.016 u, i.e. 2.14 × 10⁸ J/kg; we take ε<sub>chem</sub> = 10⁹ J/kg, a factor 4.7 above it. It also bounds any reaction among neutral atoms that releases at most 10 eV per atom, since every atom has a mass of at least 1 u. Ionisation and recombination of atoms (up to 13.6 eV per u for hydrogen, more for stripping inner electrons of heavy atoms) are not chemistry in this sense; they belong to the residual cell. (b) Nuclear: 4 ¹H → ⁴He releases 0.71186 % of the initial mass as energy (atomic masses 1.00782503 u and 4.00260325 u), 6.40 × 10¹⁴ J per kg of hydrogen; the equivalence of mass and energy is tested to 4 × 10⁻⁷ (Rainville et al. 2005).

**K06 · 反应能量（`L`），范围放宽。** Z00 把 K06 定为"质能关系与核聚变"。本单元还需要化学能的实验室上限，而一个单元至多引入两个知识块，所以 K06 放宽为（Z00 的带日期修订，在同一改动中完成）*实验室中测得的反应所释放的能量：化学（键能）与核（质量亏损，配合 E = mc²）*。(a) 化学：在所有测过原子化能（atomization energy）的物质中，氢分子在形成时每单位质量释放的能量最多，每 2.016 u 释放 4.478 eV，即 2.14 × 10⁸ J/kg；我们取 ε<sub>chem</sub> = 10⁹ J/kg，比它高 4.7 倍。由于每个原子的质量至少为 1 u，它也界定了每个原子至多释放 10 eV 的任何中性原子间反应。原子的电离与复合（氢至多每 u 13.6 eV，剥去重原子内层电子更多）不算这里所说的化学；它们归入残余格子。(b) 核：4 ¹H → ⁴He 把初始质量的 0.71186 % 变成能量（原子质量 1.00782503 u 与 4.00260325 u），即每千克氢 6.40 × 10¹⁴ J；质能等价检验到 4 × 10⁻⁷（Rainville 等 2005）。

**Elimination, method v1 (settled with the user, 2026-12-29).** The user decided to settle Z00 2.5's provisional method as it stands: the six steps (state the target; partition before the data, a physical partition ending in a residual cell; exclude each cell with certain entries, each exclusion a Lean step; treat the residual by a property; status *eliminated*, *eliminated to a residual* or in resolution; gatekeeping by the reviews asking "which cell is missing?"). Entries made by elimination are tagged `method_version: v1`. Z00's README and `framework.yaml` record the decision as a dated amendment in this change.

**排除法，方法 v1（与用户一起定稿，2026-12-29）。** 用户决定把 Z00 2.5 的暂行方法原样定稿：六步（陈述目标；在看到数据之前划分，物理划分以残余格子结尾；用确定条目逐格排除，每次排除是一个 Lean 步骤；用性质处理残余格子；状态分*已排除*、*排除到残余*与消解中；把关时由审查回答"漏了哪个格子？"）。用排除法得到的条目标 `method_version: v1`。Z00 的 README 与 `framework.yaml` 在本次改动中以带日期的修订记录这一决定。

**The partition of S8 (fixed now).** Target A: the Sun's emission is powered by nuclear reactions in its own matter. The cells, by where the energy comes from:

**S8 的划分（现在固定）。** 目标 A：太阳的发射由它自身物质中的核反应供能。按能量从哪里来划分：

| Cell · 格子 | What it is · 是什么 | What excluding it needs · 排除它需要什么 |
|---|---|---|
| C1 chemical · 化学 | bonds forming among neutral atoms of the Sun's own matter (K06 a) · 太阳自身物质中中性原子之间形成化学键（K06 a） | the energy the Sun has emitted, at its lower end, exceeds ε<sub>chem</sub> M at its upper end: a certain lower bound on how long it has shone (longer than `t_chem`), a certain upper bound on M in kg, and a certain lower bound on its total power · 太阳已发出的能量（下端）超过 ε<sub>chem</sub> M（上端）：它发光时长的确定下限（长于 `t_chem`）、以千克计的 M 的确定上限，以及它总功率的确定下限 |
| C2 gravitational and stored heat · 引力与储存的热 | the Sun's own matter falling inwards (contraction), and heat it held from before, released without replenishment · 太阳自身物质向内落（收缩），以及它原先储有、未经补充而释放的热 | an upper bound on the energy contraction and stored heat can release; with no interior structure there is none (matter falling towards a smaller core releases without limit, 4.6), so it needs the interior (`H`) and then a lower bound on the Sun's age (`E`) · 收缩与储热能释放的能量的上限；不知道内部结构就没有上限（物质落向更小的核心时释放的能量没有极限，4.6），所以它需要内部结构（`H`），然后需要太阳年龄的下限（`E`） |
| C3 brought from outside · 从外面带来 | matter falling onto the Sun from outside it; radiation absorbed from outside it · 从外面落到太阳上的物质；从外面吸收的辐射 | a certain bound showing the required infall (S7) or incoming radiation does not happen · 一个确定的界限，表明所需的下落（S7）或入射辐射不存在 |
| C4 nuclear (A) · 核（A） | reactions among atomic nuclei of the Sun's own matter (K06 b) · 太阳自身物质中原子核之间的反应（K06 b） | — (the target) · ——（目标） |
| C5 residual · 残余 | anything not listed, including ionisation energy and processes unknown in the laboratory · 未列出的任何可能，包括电离能与实验室中未知的过程 | treated by a property (Z00 2.5 step 4): the energy per kg any remaining source must supply (`z14.specific_energy`) · 用性质处理（Z00 2.5 第 4 步）：任何剩余来源每千克必须提供的能量（`z14.specific_energy`） |

Status rule (pre-registered): a cell is *excluded* only by certain entries; if C1–C3 and C5 are all excluded, A is certain (*eliminated*); if C1–C3 are excluded and C5 is only characterised, the property is certain and A stays on the frontier (*eliminated to a residual*); otherwise S8 stays `in_resolution`, and the entry lists, cell by cell, which needed bound is missing and what class it has.

状态规则（预注册）：只有确定条目才能*排除*一个格子；如果 C1–C3 与 C5 都被排除，A 确定（*已排除*）；如果 C1–C3 被排除而 C5 只被刻画，性质确定而 A 留在边界上（*排除到残余*）；否则 S8 保持 `in_resolution`，条目逐格列出缺少的是哪个界限，以及它属于什么类别。

**How long has the Sun shone? (examined, as Z00 asked).** C1 needs a certain lower bound on how long the Sun has shone at about its present power. The candidates and what each needs: (i) the spacecraft record of S1 (about 23 years, certain while it lasts); (ii) ground-based pyrheliometry, 1902–1962 (Smithsonian; cited, not recomputed; its absolute scale differs from the spacecraft's by about 1 %); (iii) tree rings, a continuous yearly chronology of about 12 000 years: growth needs light, but how much sunlight reached the trees depends on the Earth's distance and the air, which are not measured then (`E`, `H`); (iv) Z13's zircon and meteorite (more than 4 Gyr): they record crystals forming, not sunlight. Only (i) and (ii) are measurements of the Sun's power. Exploration X2 sets them against `t_chem`.

**太阳发光多久了？（按 Z00 的要求检查。）** C1 需要太阳以大约现在的功率发光时长的确定下限。候选及其各自所需：(i) S1 的航天器记录（约 23 年，在其期间确定）；(ii) 地面日射测量（pyrheliometry），1902–1962（史密森学会；引用、未复算；其绝对刻度与航天器的相差约 1 %）；(iii) 树轮，连续的逐年年表约 12 000 年：生长需要光，但到达树木的阳光有多少取决于当时地球的距离与大气，那时都没有测量（`E`、`H`）；(iv) Z13 的锆石与陨石（超过 40 亿年）：它们记录的是晶体的形成，不是阳光。只有 (i) 与 (ii) 是对太阳功率的测量。探索 X2 把它们与 `t_chem` 对照。

### 2.3 Narrowing of the framework goal · 对总纲目标的收窄

The framework's Z14 goal is "luminosity, radius and surface temperature; attempt the energy budget by elimination". Here the luminosity is the isotropic-equivalent one (the total stays on an `H` frontier); the radius is that of the visible limb; the surface temperature is certain only as a disjunctive lower bound at the edge of the laboratory's tested domain, and the familiar value near 5800 K is on the inference frontier. The energy budget is attempted with the partition above.

总纲对 Z14 的目标是"光度、半径、表面温度；用排除法尝试能量账"。这里的光度是各向同性等效光度（总光度留在一条 `H` 边界上）；半径是可见边缘的半径；表面温度只作为实验室适用域边缘处、带析取支的下限确定，人们熟悉的接近 5800 K 的数值在推理边界上。能量账用上面的划分尝试。

### 2.4 Dialogue layer · 对话层

After the run, and not as input, two comparisons are made and recorded as dialogue verdicts (framework v2). Each paper is checked against its text before it enters (literature gate, `log.md`).

运行之后（不作为输入）做两项对照，记为对话判定（dialogue verdict）（总纲 v2）。每篇论文进入之前都对照原文核实（文献闸，`log.md`）。

- **D1 `z14.dlg_radio_radius`**: Marongiu et al. 2024 (A&A 684, A122; arXiv:2401.13198) measure the Sun's radius at 18–26 GHz with two single-dish radio telescopes over 2018–2023 and find values between 959″ and 994″ at 1 AU. Verdict `extended` if their range reaches above our interval for the visible limb (the Sun is larger at radio wavelengths, which our entry does not cover), `proved` if it lies inside, `refuted` if wholly below.
  **D1 `z14.dlg_radio_radius`**：Marongiu 等 2024（A&A 684, A122；arXiv:2401.13198）用两台单天线射电望远镜在 2018–2023 年间测量太阳在 18–26 GHz 的半径，得到 1 AU 处 959″ 到 994″ 之间的值。若他们的范围高出我们对可见边缘的区间，判 `extended`（太阳在射电波段更大，我们的条目不涉及）；若落在区间内，判 `proved`；若完全低于区间，判 `refuted`。
- **D2 `z14.dlg_neutrino_luminosity`**: Gonzalez-Garcia et al. 2024 (JHEP 02, 064; arXiv:2311.16226) fit the solar neutrino fluxes, including the final Borexino results, without the luminosity constraint and find the ratio of the luminosity inferred from neutrinos to that measured in photons to be 1.038 (+0.069, −0.060, 1σ), with the photon value L/(4π AU²) = 8.4984 × 10¹¹ MeV cm⁻² s⁻¹. Verdict `beyond_frontier`: neutrinos carry the signature of nuclear reactions (target A), but reading them needs weak-interaction physics, not a block here; we record whether the neutrino-inferred irradiance at 1 AU at 5σ overlaps our `z14.tsi` interval.
  **D2 `z14.dlg_neutrino_luminosity`**：Gonzalez-Garcia 等 2024（JHEP 02, 064；arXiv:2311.16226）在不加光度约束的情况下拟合太阳中微子通量（含 Borexino 的最终结果），得到由中微子推断的光度与由光子测得的光度之比为 1.038（+0.069、−0.060，1σ），光子值为 L/(4π AU²) = 8.4984 × 10¹¹ MeV cm⁻² s⁻¹。判 `beyond_frontier`：中微子带有核反应的印记（目标 A），但读懂它需要弱相互作用物理，这里还不是知识块；我们记录由中微子推断的 1 AU 处辐照度在 5σ 下是否与 `z14.tsi` 的区间重叠。

### 2.5 Exploration layer · 探索层

Reported only, no ledger entries:

只报告，不入账本：

- **X1 · Is the Sun equally bright above and below its equator?** Over a year the Earth moves from 7.25° south of the Sun's equator (early March) to 7.25° north (early September). After the slow changes with solar activity are removed (a running median over 81 days), the daily irradiance at 1 AU is fitted against sin B₀ and sin² B₀, B₀ being the Earth's heliographic latitude (computed from the Carrington elements, an `H` input, which is why this is an exploration). The fitted coefficients, with 5σ, bound how much the Sun's emission changes with latitude inside ±7.25°. What it cannot see: latitudes beyond 7.25°, and any instrumental annual cycle with the same phase.
  **X1 · 太阳在其赤道上下一样亮吗？** 一年中地球从太阳赤道以南 7.25°（三月初）移到以北 7.25°（九月初）。扣除随太阳活动的缓慢变化（81 天滑动中位数）之后，把 1 AU 处的逐日辐照度对 sin B₀ 与 sin² B₀ 拟合，B₀ 是地球的日面纬度（由卡林顿要素算出，这是 `H` 输入，所以这是探索）。拟合系数及其 5σ 界定了在 ±7.25° 以内太阳的发射随纬度变化多少。它看不到的：7.25° 之外的纬度，以及相位相同的仪器周年变化。
- **X2 · How long would the records have to be?** `t_chem`, and the contraction time scale under the structure of 4.6, are set against the lengths of the candidate records of 2.2 (spacecraft, pyrheliometry, tree rings), with what each record would still need.
  **X2 · 记录要多长才够？** 把 `t_chem` 以及 4.6 的结构下的收缩时标，与 2.2 中候选记录（航天器、日射测量、树轮）的长度对照，并写明每份记录还需要什么。

## 3. Data (with size estimate) · 数据（附大小估计）

All data are fetched through `ctx.http` and cached; together about 1.7 MB, far below the study budget of 200 MB.

所有数据都经 `ctx.http` 取得并缓存；合计约 1.7 MB，远低于每个研究 200 MB 的预算。

| Input · 输入 | Source · 来源 | Size · 大小 | Raw or processed; models used in processing; earned? · 原始还是处理产品；处理中用到的模型；是否已挣得 |
|---|---|---|---|
| SORCE TIM daily total solar irradiance (S1, X1) · SORCE TIM 逐日太阳总辐照度 | LASP LISIRD, LaTiS dataset `sorce_tsi_24hr_l3`, 2003-02-25 to 2020-02-26, CSV | about 6 200 rows, 1.0 MB | Processed: electrical-substitution radiometry, calibrated to SI watts (laboratory metrology, class `O`). (i) Degradation and pointing corrections: instrumental. (ii) Doppler correction for the spacecraft's velocity relative to the Sun (about 10⁻⁴ relative) uses the spacecraft's orbit and an ephemeris: not earned, covered by the floor. (iii) The 1 AU reduction multiplies by (r/1 au)², r the Sun–spacecraft distance from an ephemeris: not earned for 2003–2025. Its yearly shape (a 3.4 % peak-to-peak swing) is checked by Z11's earned ratio of the Earth's largest to smallest distance in 2020 (Z11 D1: DE441 agrees with it to 4 × 10⁻⁴); its scale (1 au = 149 597 870.7 km, an IAU constant derived from dynamics) cancels, because S2 is reduced to the same unit and S4–S5 put Z12's own a in its place; the 1 au constant itself is never used. Days with zero values (no data) are dropped. · 处理产品：电替代辐射测量，校准到 SI 瓦特（实验室计量，类别 `O`）。(i) 退化与指向改正：仪器性的。(ii) 航天器相对太阳速度的多普勒改正（约 10⁻⁴ 的相对量）用到航天器轨道与历表：未挣得，由下限覆盖。(iii) 归算到 1 AU 时乘以 (r/1 au)²，r 为历表给出的太阳—航天器距离：2003–2025 年未挣得。它的周年形状（峰峰 3.4 % 的摆动）由 Z11 挣得的 2020 年地球最大与最小距离之比检验（Z11 D1：DE441 与之相符到 4 × 10⁻⁴）；它的尺度（1 au = 149 597 870.7 km，由动力学导出的 IAU 常数）会抵消，因为 S2 归算到同一单位，而 S4–S5 在它的位置上放的是 Z12 自己的 a；1 au 常数本身从不使用。值为零（无数据）的日子剔除。 |
| TSIS-1 TIM daily total solar irradiance (S1, X1) · TSIS-1 TIM 逐日太阳总辐照度 | LASP LISIRD, LaTiS dataset `tsis_tsi_24hr`, 2018-01-01 to the latest day, CSV | about 2 900 rows, 0.6 MB | As above (same instrument design, on the International Space Station). Rows with `provisional_flag` = 1 are excluded from the primary record (variant V1 admits them). · 同上（同样设计的仪器，在国际空间站上）。`provisional_flag` = 1 的行不进入主记录（变体 V1 纳入）。 |
| Angular radius of the Sun at 1 AU (S2) · 1 AU 处太阳的角半径 | Penna et al. 2002, A&A 384, 650: 959.01″ ± 0.02″ (CCD solar astrolabe, Rio de Janeiro, 1999–2000; drift-scan timing by the Earth's rotation; A&A refuses automated requests, so the number was checked by hand, log.md). Sigismondi et al., arXiv:1512.08743 (abstract fetched and checked by `run.py`): 959.63″ (Auwers 1891, heliometer) and 959.94″ (2015, eclipses and Venus transits) | 1 page, 50 kB | **Cited, not recomputed.** The daily astrolabe table is in VizieR (J/A+A/384/650), which could not be reached on 2026-12-29 (the CDS servers answered "page unavailable"; to-do registered). Processing models: the astrolabe uses the Earth's rotation (earned, Z11 K01) and atmospheric refraction (a laboratory law of air), and each instrument has its own offset from its prism (the reason values from different instruments differ by up to about 1″, as arXiv:1512.08743 notes); eclipse and transit values use lunar and planetary ephemerides (not earned). The reduction to 1 au uses an ephemeris distance, as for S1. The interval takes the lowest and highest values plus a 0.50″ floor (4.4), so no single method or offset is relied on. · **引用、未复算。** 逐日的等高仪数据表在 VizieR（J/A+A/384/650），2026-12-29 无法访问（CDS 服务器返回"页面不可用"；已登记待办）。处理中的模型：等高仪用地球自转（已挣得，Z11 K01）与大气折射（空气的实验室定律），每台仪器有其棱镜造成的偏移（这正是不同仪器的值相差可达约 1″ 的原因，见 arXiv:1512.08743）；日食与凌日的值用到月球与行星历表（未挣得）。归算到 1 au 用历表距离，同 S1。区间取最低与最高值再加 0.50″ 的下限（4.4），所以不依赖任何单一方法或偏移。 |
| Earth's mean distance a, Sun's GM (S4–S7) · 地球平均距离 a、太阳 GM | `z12.au_km`: 133 463 438–152 958 584 km; `z12.sun_gm`: 9.423684 × 10¹⁰–1.418589 × 10¹¹ km³ s⁻²; `z12.sun_mass` (frontier): 1.41177–2.12569 × 10³⁰ kg if the laboratory G holds | — | Earned (Z12), read from its `results/ledger.json`. · 已挣得（Z12），从其 `results/ledger.json` 读取。 |
| Age bound (frontier only) · 年龄下限（只用于边界条目） | `z13.solids_age`: 4519.1 Myr | — | Earned (Z13) as a disjunction; used only in the frontier entry `z14.specific_energy`. · 已挣得（Z13），是析取式；只用于边界条目 `z14.specific_energy`。 |
| Laboratory constants (K05, K06) · 实验室常数 | σ (SI, exact); Cu freezing point 1357.77 K (ITS-90); radiometric thermodynamic temperatures agreeing at Ag, Au, Cu (Fischer et al. 2011, Int. J. Thermophys. 32, 12; BIPM Guide to ITS-90 ch. 6, 2018); H₂ dissociation energy 4.478 eV (NIST); atomic masses (AME2020, Wang et al. 2021, Chin. Phys. C 45, 030003); mass–energy test (Rainville et al. 2005, Nature 438, 1096) | — | **Cited, not recomputed** (laboratory records not public in a form we can reduce). · **引用、未复算**（实验室记录没有以我们能归算的形式公开）。 |
| Comparison values (dialogue only) · 对照值（只用于对话层） | Marongiu et al. 2024; Gonzalez-Garcia et al. 2024 | — | Never inputs. · 从不作为输入。 |

Format checks before this pre-registration (log.md): the column names and eight daily rows of each irradiance file (2003-02-25 to 03-04, 2020-01-01 to 01-04), and the cited radius values while verifying them. No interval, mean, temperature or bound was computed from the records.

本预注册之前的格式检查（log.md）：两份辐照度文件的列名与各若干日（2003-02-25 至 03-04、2020-01-01 至 01-04）的行，以及核实所引半径数值时看到的数。没有由记录计算任何区间、平均值、温度或界限。

## 4. Method · 方法

### 4.1 Valid days and the record · 有效日与记录

A day is valid if `tsi_1au` > 0 and its `measurement_uncertainty_1au` > 0 (and, for TSIS-1, `provisional_flag` = 0). Where the two instruments overlap (2018–2020) both are kept as separate measurements; a day counts once in `N_days`. The uncertainty columns are not labelled 1σ or 2σ; they are taken as 1σ, the wider choice (Z00 C2). `span_yr` is from the first to the last valid day, in Julian years.

`tsi_1au` > 0 且 `measurement_uncertainty_1au` > 0（对 TSIS-1 还要求 `provisional_flag` = 0）的日子为有效日。两台仪器重叠的时段（2018–2020）两者都保留为独立测量；一天在 `N_days` 中只计一次。误差列没有标明是 1σ 还是 2σ；按 1σ 处理，即较宽的选择（Z00 C2）。`span_yr` 是从第一个到最后一个有效日的儒略年数。

### 4.2 The disc and its intensity · 圆面及其强度

Seen from a distance d, a sphere of radius R fills the directions within the angle α of its centre, sin α = R/d (the line of sight to the limb is tangent to the sphere). A detector facing the centre receives from a direction at angle θ the intensity I(θ, φ) times cos θ per unit solid angle; integrated over the disc, ∫₀^α ∫₀^{2π} cos θ sin θ dφ dθ = π sin²α. So F = π sin²α · ⟨I⟩, ⟨I⟩ the cosine-weighted mean intensity, and max I ≥ ⟨I⟩ = F/(π sin²α). If the emitting matter is everywhere at most T and thermal (each layer's source function is B(T) at its own temperature; the emergent intensity is a weighted mean of source functions with weights summing to at most 1), then I ≤ σT⁴/π everywhere. Light from outside the limb (the corona, less than 10⁻⁵ of F) only adds to F and is covered by the floor. Lean: `spine/Spine/Z14.lean` proves the algebra (the integral is a standard result entered as a named hypothesis there).

从距离 d 看，半径为 R 的球占据距其中心角度 α 以内的方向，sin α = R/d（指向边缘的视线与球面相切）。正对中心的探测器从角度 θ 的方向每单位立体角接收强度 I(θ, φ) 乘以 cos θ；在圆面上积分，∫₀^α ∫₀^{2π} cos θ sin θ dφ dθ = π sin²α。所以 F = π sin²α · ⟨I⟩，⟨I⟩ 是按余弦加权的平均强度，而 max I ≥ ⟨I⟩ = F/(π sin²α)。如果发射物质处处至多为 T 且是热发射（每一层的源函数是其自身温度下的 B(T)；出射强度是各层源函数的加权平均，权重之和至多为 1），那么处处 I ≤ σT⁴/π。边缘之外的光（日冕，不到 F 的 10⁻⁵）只会增加 F，由下限覆盖。Lean：`spine/Spine/Z14.lean` 证明其中的代数（积分是标准结果，在那里作为命名的假设进入）。

### 4.3 Intervals · 区间

F: F<sub>lo</sub> = min over valid days of (`tsi_1au` − 5 u) − δ<sub>F</sub>, F<sub>hi</sub> = max of (`tsi_1au` + 5 u) + δ<sub>F</sub>, u = `measurement_uncertainty_1au`. α: α<sub>lo</sub> = min over the cited values of (value − 5σ) − 0.50″, α<sub>hi</sub> = max of (value + 5σ) + 0.50″ (σ = 0 where none is stated). Then: I<sub>lo</sub> = F<sub>lo</sub>/(π sin²α<sub>hi</sub>); T<sub>b</sub> from F<sub>lo</sub>, α<sub>hi</sub> and F<sub>hi</sub>, α<sub>lo</sub>; R = a sin α from the matching ends; L<sub>iso</sub> = 4π a² F from the matching ends; t<sub>chem</sub> = ε<sub>chem</sub> M<sub>hi</sub>/L<sub>iso,lo</sub>; ṁ = L<sub>iso,lo</sub> R<sub>lo</sub>/GM<sub>hi</sub>; e<sub>spec</sub> = L<sub>iso,lo</sub> T<sub>solid</sub>/M<sub>hi</sub>. Every number in a statement is rounded in the conservative direction.

F：F<sub>lo</sub> = 有效日中 (`tsi_1au` − 5 u) 的最小值 − δ<sub>F</sub>，F<sub>hi</sub> = (`tsi_1au` + 5 u) 的最大值 + δ<sub>F</sub>，u = `measurement_uncertainty_1au`。α：α<sub>lo</sub> = 所引值中 (值 − 5σ) 的最小值 − 0.50″，α<sub>hi</sub> = (值 + 5σ) 的最大值 + 0.50″（没有给出 σ 时 σ = 0）。然后：I<sub>lo</sub> = F<sub>lo</sub>/(π sin²α<sub>hi</sub>)；T<sub>b</sub> 由 F<sub>lo</sub>、α<sub>hi</sub> 与 F<sub>hi</sub>、α<sub>lo</sub> 算出；R = a sin α 取对应的端点；L<sub>iso</sub> = 4π a² F 取对应的端点；t<sub>chem</sub> = ε<sub>chem</sub> M<sub>hi</sub>/L<sub>iso,lo</sub>；ṁ = L<sub>iso,lo</sub> R<sub>lo</sub>/GM<sub>hi</sub>；e<sub>spec</sub> = L<sub>iso,lo</sub> T<sub>solid</sub>/M<sub>hi</sub>。陈述中的每个数都向保守方向取整。

### 4.4 Floors and variants · 下限与变体

- δ<sub>F</sub> = 5.0 W m⁻² (0.37 %): the largest disagreement between the absolute scales of spacecraft radiometers of the last decades (about 4.5 W m⁻² between TIM and earlier instruments, resolved as scattered light; Kopp & Lean 2011, GRL 38, L01706), which also covers the Doppler and ephemeris parts of the processing (below 10⁻³) and light from outside the limb.
  δ<sub>F</sub> = 5.0 W m⁻²（0.37 %）：近几十年航天器辐射计绝对刻度之间最大的分歧（TIM 与更早仪器之间约 4.5 W m⁻²，查明为杂散光；Kopp 与 Lean 2011，GRL 38, L01706），也覆盖处理中多普勒与历表的部分（低于 10⁻³）与边缘之外的光。
- δ<sub>α</sub> = 0.50″ (5 × 10⁻⁴): the order of the prism offsets between astrolabes and of the scatter between methods (arXiv:1512.08743), and the definition of the limb (inflection point of the limb profile, which differs from other definitions by a few tenths of an arcsecond).
  δ<sub>α</sub> = 0.50″（5 × 10⁻⁴）：等高仪之间棱镜偏移以及方法之间离散的量级（arXiv:1512.08743），以及边缘的定义（边缘轮廓的拐点，与其他定义相差零点几角秒）。
- **V1**: TSIS-1 provisional days admitted. **V2**: each instrument alone (SORCE only; TSIS-1 only). The largest outward widening of the F interval among the variants is added to it.
  **V1**：纳入 TSIS-1 的暂定日。**V2**：每台仪器单独使用（只用 SORCE；只用 TSIS-1）。各变体中 F 区间向外加宽的最大量加到区间上。

### 4.5 Ledger and Lean · 账本与 Lean

Each certain entry gets a Lean module in `ledger/` (template of `studies/_template_ledger`; numbers bound to `results/lean.json` in integer units): S3 is two-way, S4 and S5 two-way, S6 four-way, S7 three-way, with the `E`/`H` premises as disjuncts. The chain of 4.2 (the disc bound, the temperature bound and the comparison with the laboratory), the chemical lifetime, the infall rate and the unbounded release of contraction without a structure are written in `spine/Spine/Z14.lean` with Mathlib; its final theorem lists the remaining assumptions.

每个确定条目在 `ledger/` 中有一个 Lean 模块（模板见 `studies/_template_ledger`；数值以整数单位绑定到 `results/lean.json`）：S3 两支，S4 与 S5 两支，S6 四支，S7 三支，`E`/`H` 前提作为析取支。4.2 的推理链（圆面的界限、温度的界限以及与实验室的比较）、化学寿命、下落率，以及没有结构时收缩释放的能量没有上限，用 Mathlib 写在 `spine/Spine/Z14.lean` 中；其最终定理列出剩余的假设。

### 4.6 Contraction, with and without a structure · 有结构与无结构时的收缩

Without a structure: a shell of mass m contracting onto a core of mass M − m from radius R to r releases G(M − m)m(1/r − 1/R), which grows without limit as r → 0; nothing in the measurements so far forbids a small dense core, so C2 has no upper bound (`spine`, `contraction_unbounded`). With a structure (`H`, stated so the comparison can be made, not earned): a polytrope of index n has gravitational energy −(3/(5 − n)) GM²/R, and half of what it releases goes into heat (virial theorem for an ideal gas); n = 3 gives at most 0.75 GM/R per kg, i.e. 0.75 GM<sub>hi</sub>/R<sub>lo</sub>. That number appears only in `z14.specific_energy` and in X2.

无结构时：质量为 m 的壳层向质量为 M − m 的核心从半径 R 收缩到 r，释放 G(M − m)m(1/r − 1/R)，当 r → 0 时无限增大；到目前为止的测量都不排除一个小而致密的核心，所以 C2 没有上限（`spine`，`contraction_unbounded`）。有结构时（`H`，为了能够比较而写出，不是挣得的）：指数为 n 的多方球（polytrope）的引力能为 −(3/(5 − n)) GM²/R，释放的能量有一半变成热（理想气体的位力定理）；n = 3 给出每千克至多 0.75 GM/R，即 0.75 GM<sub>hi</sub>/R<sub>lo</sub>。这个数只出现在 `z14.specific_energy` 与 X2 中。

### 4.7 Checks · 核查

Before the real data: the disc integral π sin²α is checked numerically for α from 10⁻³ to 1 rad (relative error < 10⁻⁹); the interval functions are checked to move each bound outward when any input moves outward (monotonicity on a grid). After: the two instruments agree on their overlapping days to within the sum of their 5σ uncertainties (reported, not a gate; the floor covers scale offsets).

在真实数据之前：对 α 从 10⁻³ 到 1 rad 数值核对圆面积分 π sin²α（相对误差 < 10⁻⁹）；核对区间函数在任一输入向外移动时使每个界限向外移动（网格上的单调性）。之后：两台仪器在重叠日上的一致性在各自 5σ 误差之和以内（报告，不作门槛；刻度偏移由下限覆盖）。

### 4.8 Amendment 1 (2026-12-29, after the independent review) · 修订 1（2026-12-29，独立审稿之后）

The referee and the reader review (6) found three faults in the registered chain. Sections 2–4 above stay as registered; this section says what changed, and the results (5) and the ledger follow it.

审稿人与读者审阅（第 6 节）在预注册的推导链中发现三处问题。上面第 2–4 节保持预注册原样；本节说明改了什么，结果（第 5 节）与账本按本节执行。

1. **K05's tested domain is lowered from 1357.77 K to 933.473 K** (the freezing point of aluminium). Above the silver point (1234.93 K) ITS-90 *defines* temperature through Planck's law, and the temperatures of the gold and copper points were assigned by radiometry that uses that law; agreement there is not a test of it. An independent thermometer reaches 933 K: NIST's constant-volume gas thermometry over 505–933 K (Edsinger & Schooley 1989, Metrologia 26, 95; corrected by Harvey 2023, Metrologia 60, 065005), with which radiometric thermodynamic temperatures agree in the overlap (Fischer et al. 2011). `t_lab` = 933.473 K. S3 stays certain: the disc outshines a thermal emitter at 933.473 K by a factor 1445.
   **K05 的检验范围从 1357.77 K 降到 933.473 K**（铝的凝固点）。在银点（1234.93 K）以上，ITS-90 用普朗克定律*定义*温度，金点与铜点的温度是用这条定律的辐射测温指定的；在那里一致不是对它的检验。独立温度计到达 933 K：NIST 的定容气体测温，505–933 K（Edsinger 与 Schooley 1989，Metrologia 26, 95；Harvey 2023 修正，Metrologia 60, 065005），辐射测得的热力学温度在重叠区与之一致（Fischer 等 2011）。`t_lab` = 933.473 K。S3 仍为确定：日面比 933.473 K 的热发射体亮 1445 倍。
2. **The reduction to 1 au is checked against Z12's orbit, and S1 gains an escape clause.** The providers scale each day by (r/1 au)², r from an ephemeris that this series has not earned; the check that 3 promised was not run. Now `run.py` reads each day's distance from the ratio of the two columns, r/1 au = √(`tsi_1au` / `tsi_true_earth`), and fits it with a fixed ellipse of Z12's earned eccentricity (`z12.earth_orbit`, 0.016711–0.016713), phase and period free. The largest relative difference over 8680 rows is 1.76 × 10⁻⁴ (rms 3.7 × 10⁻⁵ with the eccentricity free; the rest is the Moon's pull on the Earth and the planets' perturbations, absent from a fixed ellipse). It is added to S1 as a relative widening of 2 × 1.76 × 10⁻⁴ = 3.5 × 10⁻⁴ on each side. Because Z12's orbit is that of 1977–1995, `z14.tsi` now carries the disjunct "or the Earth's orbit at the epochs used was not the one Z12 measured", and so does `z14.hotter_than_lab`. The same assumption, stated as one atom (`OrbitSame`) covering every epoch used, replaces "the Earth's mean distance … lay outside Z12's interval" in S4–S7; the epochs are now stated correctly (S5–S7: 2003–2026; S4: the nineteenth century to 2015).
   **归算到 1 au 的处理与 Z12 的轨道比对，S1 增加一个出口。** 提供方把每天的值乘以 (r/1 au)²，r 来自本系列没有挣得的历表；第 3 节承诺的核查没有执行。现在 `run.py` 由两列之比读出每天的距离 r/1 au = √(`tsi_1au` / `tsi_true_earth`)，用一个偏心率取 Z12 挣得值（`z12.earth_orbit`，0.016711–0.016713）、相位与周期自由的固定椭圆拟合。8680 行中最大的相对差为 1.76 × 10⁻⁴（偏心率自由时 rms 3.7 × 10⁻⁵；其余是月球对地球的拉动与行星摄动，固定椭圆里没有）。它作为两侧各 2 × 1.76 × 10⁻⁴ = 3.5 × 10⁻⁴ 的相对加宽加到 S1 上。由于 Z12 的轨道是 1977–1995 年的，`z14.tsi` 现在带析取支"或者所用年代地球的轨道不是 Z12 测得的那一条"，`z14.hotter_than_lab` 也是。同一个假设写成覆盖所用全部年代的一个原子（`OrbitSame`），在 S4–S7 中取代"地球的平均距离……落在 Z12 的区间之外"；年代现在写对了（S5–S7：2003–2026；S4：19 世纪至 2015 年）。
3. **S7 is stated for matter falling from rest and stopping at the visible surface.** GM/R per kg is the most such matter can release; matter arriving with its own speed, or sinking below the surface, releases more. The statement now says so; C3's status does not change.
   **S7 改为对从静止落下、停在可见表面的物质陈述。** 每千克 GM/R 是这样的物质能释放的最多能量；带着自身速度到来、或沉到表面之下的物质释放得更多。陈述现在照此写；C3 的状态不变。

Smaller changes in the same pass: the monotonicity check of 4.7 now runs on a grid over every output (before: two outputs at one point); the elimination's cells carry the class of their missing bound and their status is computed, not fixed; the D1 verdict is `refuted` only if the radio range lies wholly below ours (as registered); the Smithsonian record in X2 is 60 years (1902–1962), not 123; the specific-energy statement says "at least"; S3's ratio is stated from the rounded numbers (1434), so that the statement is consistent with itself.

同一轮中的较小改动：4.7 的单调性核查现在在网格上对每个输出进行（之前：一个点上的两个输出）；排除法的各格带上所缺界限的类别，状态由计算得出而不是写死；D1 只有在射电范围完全低于我们的区间时才判 `refuted`（与预注册一致）；X2 中史密森学会的记录为 60 年（1902–1962），不是 123 年；比能量的陈述写明"至少"；S3 的比值按取整后的数陈述（1434），使陈述自身一致。

## 5. Results · 结果

Official run 2026-12-29, after amendment 1 (4.8) ([web page](web/index.html); numbers in `results/sun.json`, `results/exploration.json`, `results/dialogue.json`, `results/checks.json`; ledger in `results/ledger.json`; Lean in `results/lean.json`). The ledger has no issues; every check of 4.7 and 4.8 passed.

2026-12-29 正式运行，按修订 1（4.8）执行（[网页](web/index.html)；数值见 `results/sun.json`、`results/exploration.json`、`results/dialogue.json`、`results/checks.json`；账本见 `results/ledger.json`；Lean 见 `results/lean.json`）。账本没有问题；4.7 与 4.8 的核查全部通过。

- **Checks (4.7, 4.8).** Disc integral against quadrature for α from 10⁻³ to 1 rad: largest relative error 2.2 × 10⁻¹⁶. Monotonicity on a grid of 400 input points, every output: passes. SORCE and TSIS-1 overlap on 644 days, mean difference SORCE − TSIS-1 = −0.61 W m⁻², every day within the sum of the two 5σ uncertainties. The 1 au reduction against Z12's ellipse: eccentricity fitted freely 0.016703 (rms 3.7 × 10⁻⁵); with Z12's 0.016711–0.016713, largest difference 1.76 × 10⁻⁴ in distance. Raw rows 6210 (SORCE) and 3271 (TSIS-1), none flagged provisional, so V1 is the primary set; V2 cannot widen the union by construction (the variants were vacuous in this run).
  **核查（4.7、4.8）。** 圆面积分与数值积分对比，α 从 10⁻³ 到 1 rad：最大相对误差 2.2 × 10⁻¹⁶。400 个输入点的网格上对每个输出的单调性：通过。SORCE 与 TSIS-1 重叠 644 天，平均差 SORCE − TSIS-1 = −0.61 W m⁻²，每天都在两者 5σ 误差之和以内。1 au 归算与 Z12 的椭圆比对：偏心率自由拟合为 0.016703（rms 3.7 × 10⁻⁵）；取 Z12 的 0.016711–0.016713，距离的最大差为 1.76 × 10⁻⁴。原始行数 6210（SORCE）与 3271（TSIS-1），没有标为暂定的行，所以 V1 就是主数据集；V2 按构造不会加宽并集（本次运行中变体是空的）。
- **S1, the record.** 8036 valid days, 2003-02-25 to 2026-12-21 (23.8 yr; 5882 SORCE, 2798 TSIS-1). Lowest lower end 2003-10-29 (SORCE, 1357.268 ± 0.479): 1349.87, times (1 − 3.5 × 10⁻⁴): 1349.40; highest upper end 2015-02-06 (SORCE, 1362.508 ± 0.582): 1370.42, times (1 + 3.5 × 10⁻⁴): 1370.90. V2 TSIS-1 alone 1353.62–1370.11 before the widening, inside. **Stated: 1349.3–1371.0 W m⁻², or the Earth's orbit then was not Z12's.**
  **S1，记录。** 8036 个有效日，2003-02-25 至 2026-12-21（23.8 年；SORCE 5882 天，TSIS-1 2798 天）。最低下端 2003-10-29（SORCE，1357.268 ± 0.479）：1349.87，乘以 (1 − 3.5 × 10⁻⁴)：1349.40；最高上端 2015-02-06（SORCE，1362.508 ± 0.582）：1370.42，乘以 (1 + 3.5 × 10⁻⁴)：1370.90。V2 单用 TSIS-1 在加宽前为 1353.62–1370.11，在区间内。**陈述：1349.3–1371.0 W m⁻²，或者当时地球的轨道不是 Z12 的。**
- **S2, angular radius (cited).** 959.01 ± 0.02 (Penna et al. 2002), 959.63 and 959.94 (both found in the abstract of arXiv:1512.08743). **Stated: 958.41–960.44″.**
  **S2，角半径（引用）。** 959.01 ± 0.02（Penna 等 2002），959.63 与 959.94（均在 arXiv:1512.08743 的摘要中找到）。**陈述：958.41–960.44″。**
- **S3, hotter than the laboratory.** Mean intensity at least 1.9811 × 10⁷ W m⁻² sr⁻¹ against σT<sub>lab</sub>⁴/π = 1.3705 × 10⁴ at 933.473 K: ratio 1445 (1434 from the stated, rounded numbers). Beyond the frontier, brightness temperature 5755–5785 K.
  **S3，比实验室热。** 平均强度至少 1.9811 × 10⁷ W m⁻² sr⁻¹，933.473 K 下 σT<sub>lab</sub>⁴/π = 1.3705 × 10⁴：比值 1445（按陈述中取整后的数为 1434）。边界之外，亮温度 5755–5785 K。
- **S4–S5, radius and power.** R = 620 136–712 225 km, stated 620 100–712 300 km; L<sub>iso</sub> = 3.0205–4.0305 × 10²⁶ W, stated 3.02–4.04 × 10²⁶ W.
  **S4–S5，半径与功率。** R = 620 136–712 225 km，陈述为 620 100–712 300 km；L<sub>iso</sub> = 3.0205–4.0305 × 10²⁶ W，陈述为 3.02–4.04 × 10²⁶ W。
- **S6–S7, chemistry and infall.** t<sub>chem</sub> ≤ 7.038 × 10¹² s = 223 010 yr (with hydrogen's own bond energy 47 800 yr), stated 224 000 yr; ṁ ≥ 1.3204 × 10¹⁵ kg s⁻¹ (4.16 × 10²² kg yr⁻¹) for matter falling from rest to the visible surface.
  **S6–S7，化学与下落。** t<sub>chem</sub> ≤ 7.038 × 10¹² s = 223 010 年（用氢本身的键能为 47 800 年），陈述为 224 000 年；对从静止落到可见表面的物质，ṁ ≥ 1.3204 × 10¹⁵ kg s⁻¹（每年 4.16 × 10²² kg）。
- **Elimination (2.2).** C1, C2, C3 not excluded; C5 characterised by the frontier entry `z14.specific_energy`: e ≥ 2.0264 × 10¹³ J/kg, at least 20 264 × ε<sub>chem</sub> and 118 × the n = 3 contraction yield (1.7157 × 10¹¹ J/kg; t<sub>KH</sub> 38.3 Myr), at least 3.1 % of the fusion yield (6.3978 × 10¹⁴ J/kg). **Status: in resolution.**
  **排除法（2.2）。** C1、C2、C3 未排除；C5 由边界条目 `z14.specific_energy` 刻画：e ≥ 2.0264 × 10¹³ J/kg，至少是 ε<sub>chem</sub> 的 20 264 倍、n = 3 收缩产出（1.7157 × 10¹¹ J/kg；t<sub>KH</sub> 38.3 Myr）的 118 倍，至少是聚变产出（6.3978 × 10¹⁴ J/kg）的 3.1 %。**状态：解析中。**
- **Dialogue (2.4).** D1 extended: radio radii 959–994″ reach above our visible-limb interval; their lowest lies inside. D2 beyond the frontier: neutrino-inferred irradiance at 5σ 1005–1883 W m⁻² overlaps 1349.3–1371.0; their photon value 1361.6 lies inside.
  **对话（2.4）。** D1 扩展：射电半径 959–994″ 高出我们的可见边缘区间；其最低值在区间内。D2 在边界之外：由中微子推断的辐照度在 5σ 下为 1005–1883 W m⁻²，与 1349.3–1371.0 重叠；他们的光子值 1361.6 在区间内。
- **Exploration (2.5).** X1: b₁ = −0.121 ± 0.088 (SORCE) and +0.015 ± 0.141 W m⁻² (TSIS-1), σ inflated by √5 because the residuals stay correlated for 5 days (not registered; it only widens); north–south difference at 5σ ≤ 0.14 and ≤ 0.18 W m⁻² (≈ 1 × 10⁻⁴). X2: as fractions of t<sub>chem</sub>, spacecraft 1.07 × 10⁻⁴, Smithsonian (60 yr) 2.7 × 10⁻⁴, tree rings 0.054.
  **探索（2.5）。** X1：b₁ = −0.121 ± 0.088（SORCE）与 +0.015 ± 0.141 W m⁻²（TSIS-1），因残差在 5 天内保持相关，σ 乘以 √5（预注册中没有；只会加宽）；南北差在 5σ 下 ≤ 0.14 与 ≤ 0.18 W m⁻²（≈ 1 × 10⁻⁴）。X2：占 t<sub>chem</sub> 的比例，航天器 1.07 × 10⁻⁴，史密森学会（60 年）2.7 × 10⁻⁴，树轮 0.054。

## 6. Referee notes · 审稿意见

An independent referee (a separate agent given the code, the data, the results and README sections 1–4 and 8, not our conclusions) recomputed every number of the run with its own code (F, α, I, T<sub>b</sub>, R, L<sub>iso</sub>, M<sub>hi</sub>, t<sub>chem</sub>, ṁ, e, the contraction yield; all to full precision, all rounded outward) and checked the ledger's classes. A reader review of the Wiki chapter recomputed its worked examples and checked the cited literature (Penna et al., Sigismondi et al., Marongiu et al., Gonzalez-Garcia et al., the H₂ bond and the mass defect confirmed; Kopp & Lean give 4.6, not 4.5, W m⁻²; Fischer et al. not confirmed as first worded). Their findings and what was done:

独立审稿人（另一个 agent，拿到代码、数据、结果以及 README 第 1–4 节与第 8 节，没有拿到我们的结论）用自己的代码重算了运行中的每个数（F、α、I、T<sub>b</sub>、R、L<sub>iso</sub>、M<sub>hi</sub>、t<sub>chem</sub>、ṁ、e、收缩产出；全部到完整精度，全部向外取整），并核查了账本的类别。对 Wiki 章节的读者审阅重算了其中的算例并核对了引用文献（Penna 等、Sigismondi 等、Marongiu 等、Gonzalez-Garcia 等、H₂ 键能与质量亏损得到确认；Kopp 与 Lean 给的是 4.6 而不是 4.5 W m⁻²；Fischer 等按最初的写法没有得到确认）。他们的意见与处理：

1. **Serious (both reviews): K05's tested domain.** Above the silver point ITS-90 defines temperature through Planck's law, and the gold and copper points were assigned by radiometry; agreement there does not test the law, and gas thermometry does not reach 1357.77 K. Fixed by amendment 1 (4.8): 933.473 K, the top of NIST gas thermometry. S3 stays certain (ratio 1445).
   **严重（两份审阅）：K05 的检验范围。** 银点以上 ITS-90 用普朗克定律定义温度，金点与铜点由辐射测温指定；在那里一致并不检验这条定律，而气体测温到不了 1357.77 K。由修订 1（4.8）改正：933.473 K，NIST 气体测温的上端。S3 仍为确定（比值 1445）。
2. **Serious (both reviews): S7 assumed infall from rest, stopping at the surface.** Matter arriving with its own speed or sinking deeper releases more. Fixed: the statement is now for that case (4.8); C3 stays not excluded.
   **严重（两份审阅）：S7 假定了从静止落下、停在表面。** 带着速度到来或沉得更深的物质释放更多。已改正：陈述现在针对这种情形（4.8）；C3 仍未排除。
3. **Serious (referee): the 1 au reduction was not earned, and the check 3 promised was not run.** Fixed by amendment 1: the provider's distances are checked against Z12's ellipse, the largest difference (1.76 × 10⁻⁴) widens S1, and S1 and S3 carry the escape clause on the Earth's orbit.
   **严重（审稿人）：1 au 归算没有挣得，第 3 节承诺的核查也没有执行。** 由修订 1 改正：提供方的距离与 Z12 的椭圆比对，最大差（1.76 × 10⁻⁴）加宽 S1，S1 与 S3 带上关于地球轨道的出口。
4. Minor (referee): the monotonicity check covered two outputs at one point. Now a grid over every output (4.8).
   次要（审稿人）：单调性核查只覆盖一个点上的两个输出。现在在网格上覆盖每个输出（4.8）。
5. Minor (referee): only some numbers are bound to `results/lean.json` by NUM; R, L, t<sub>chem</sub> and ṁ appear in docstrings only. Not changed here; registered as a backlog task (T-121) for all zero-assumption modules, since Z12 and Z13 follow the same pattern.
   次要（审稿人）：只有部分数值用 NUM 绑定到 `results/lean.json`；R、L、t<sub>chem</sub> 与 ṁ 只出现在说明文字中。这里不改；作为待办（T-121）登记，覆盖所有零预设模块，因为 Z12、Z13 也是同样的写法。
6. Minor (both): the epochs in S4–S7 were wrong (1891–2025; 2003–2025). Fixed (4.8).
   次要（两份）：S4–S7 中的年代写错了（1891–2025；2003–2025）。已改正（4.8）。
7. Minor (referee): one atom stood for the distance at two sets of epochs. Now `OrbitSame`, defined as the Earth's orbit at every epoch used being Z12's.
   次要（审稿人）：一个原子代表了两组年代的距离。现在是 `OrbitSame`，定义为所用的每个年代地球的轨道都是 Z12 的那一条。
8. Minor (referee): the cells' missing bounds had no class, and the status was fixed in code. Both fixed (4.8); the status, in resolution, is unchanged.
   次要（审稿人）：各格所缺界限没有类别，状态在代码中写死。两者都已改正（4.8）；状态"解析中"不变。
9. Minor (referee): the variants could not widen anything in this run. Said so in 5; raw provisional rows are now counted (none).
   次要（审稿人）：本次运行中变体不可能加宽任何东西。已在第 5 节写明；现在统计原始的暂定行数（为零）。
10. Minor (both): X2's Smithsonian record was given 123 years. Now 60 (1902–1962), with what bridging would need.
    次要（两份）：X2 中史密森学会的记录给了 123 年。现为 60 年（1902–1962），并写明衔接需要什么。
11. Minor (referee): S3 read "not thermal" where the registration says "not (only) thermal"; the specific energy lacked "at least"; S3's ratio did not follow from its own rounded numbers. All fixed.
    次要（审稿人）：S3 写的是"不是热辐射"，预注册写的是"不（只）是热辐射"；比能量缺"至少"；S3 的比值不能由它自己取整后的数推出。都已改正。
12. Note (referee): D1's verdict logic would have called a range straddling our lower end `refuted`. Fixed to the registered rule; the verdict here is unchanged (`extended`).
    注（审稿人）：D1 的判定逻辑会把跨过我们下端的范围判为 `refuted`。已改为预注册的规则；这里的结论不变（`extended`）。
13. Note (referee): X1's √5 inflation for correlated residuals was not registered. It only widens; said so in 5.
    注（审稿人）：X1 对相关残差乘 √5 不在预注册中。它只会加宽；已在第 5 节写明。
14. Note (referee): two cited radii are taken with σ = 0, and the reduction of historical radii to 1 au is not listed in 3. The 0.50″ floor (5 × 10⁻⁴) covers both; recomputing S2 from the astrolabe table is T-120.
    注（审稿人）：两个引用的半径按 σ = 0 取，历史半径归算到 1 au 的处理也没有列在第 3 节。0.50″ 的下限（5 × 10⁻⁴）覆盖两者；由等高仪表复算 S2 是 T-120。
15. Reader review, wording: "eliminated" read as "ruled out" in English (now "established by elimination"); the mass defect is 0.71186 % of four hydrogen atoms, not "4 H weigh 0.71186 % more"; the floor covers the 4.6 W m⁻² offset of the 1990s radiometers rather than "the largest disagreement there has been"; WC–C, not "W–C"; the cycle maximum was 2001, not 2003; the chapter's section numbers and its account of which steps `sun` chains. All fixed in the chapter.
    读者审阅，措辞："eliminated"在英文里读作"被排除"（现为"由排除法确立"）；质量亏损是四个氢原子质量的 0.71186 %，不是"4 个 H 重 0.71186 %"；下限覆盖的是 20 世纪 90 年代辐射计 4.6 W m⁻² 的偏差，而不是"出现过的最大分歧"；碳化钨–碳点写作 WC–C 而不是"W–C"；周期极大在 2001 年而不是 2003 年；章节号与 `sun` 串起了哪些步骤的说法。都已在章节中改正。

## 7. Open questions · 开放问题

- **The angular radius is cited, not recomputed.** The astrolabe's daily table (CDS J/A+A/384/650) could not be reached at the run; recomputing S2 from it is a backlog task. The floor δ<sub>α</sub> covers the methods' spread, but the entry is only as good as the citations.
  **角半径是引用的，不是复算的。** 运行时连不上等高仪的逐日表（CDS J/A+A/384/650）；由它复算 S2 是待办任务。下限 δ<sub>α</sub> 覆盖了方法之间的离散，但这个条目只和引用一样好。
- **The distance sets the width.** Z12's ±6.8 % on a passes into R and, squared, into L<sub>iso</sub> (±14 %); F and α add under 1 %. A narrower certain a would narrow S4–S7 at once.
  **宽度由距离决定。** Z12 的 a 的 ±6.8 % 传到 R，平方后传到 L<sub>iso</sub>（±14 %）；F 与 α 增加不到 1 %。更窄的确定 a 会同时使 S4–S7 变窄。
- **What would move the target.** C1 needs a certain mass in kg (G at astronomical scale) and a certain record 10⁴ times longer; C2 needs the interior; C3 needs a bound on infall (planetary orbits under a growing Sun are a candidate for a later unit), and of radiation absorbed from outside. Neutrino detection (D2) would be the natural knowledge block.
  **什么能推动目标。** C1 需要以千克计的确定质量（天文尺度上的 G）和长 10⁴ 倍的确定记录；C2 需要内部；C3 需要一个下落的界限（太阳变重时的行星轨道可作为后续单元的候选），以及从外面吸收的辐射的界限。中微子探测（D2）会是自然的知识块。
- **The tested domain of Planck's law stops at 933 K.** A test against an independent thermometer at higher temperatures (Johnson-noise or acoustic thermometry beyond the aluminium point) would move `z14.brightness_temperature` towards the frontier's edge; the Sun's 5755 K is six times higher.
  **普朗克定律的检验范围止于 933 K。** 在更高温度上用独立温度计（铝点以上的约翰逊噪声或声学测温）做的检验，会把 `z14.brightness_temperature` 推向边界；太阳的 5755 K 是它的六倍。
- **X1 sees only ±7.25°.** The poles are out of reach from the ecliptic; isotropy stays `H`.
  **X1 只看到 ±7.25°。** 从黄道上看不到两极；各向同性仍是 `H`。

## 8. Exploring via chat · 对话探索

`python -m astrolab explore 017 --tag <topic> --set k=3` and similar. Parameters (`PARAMS` in `run.py`): `k`, `floor_tsi` (δ<sub>F</sub>, W m⁻²), `floor_alpha` (δ<sub>α</sub>, arcsec), `t_lab` (top of K05's tested domain, K), `eps_chem` (J/kg), `polytrope_n`, `tsis_provisional` (admit provisional days). Example questions: "how far could the laboratory's tested domain go before S3 fails?" (`--set t_lab=...`); "with the chemical bound of hydrogen itself (2.14 × 10⁸ J/kg), how long would chemistry last?".

`python -m astrolab explore 017 --tag <主题> --set k=3` 等。参数（`run.py` 中的 `PARAMS`）：`k`、`floor_tsi`（δ<sub>F</sub>，W m⁻²）、`floor_alpha`（δ<sub>α</sub>，角秒）、`t_lab`（K05 适用域的上端，K）、`eps_chem`（J/kg）、`polytrope_n`、`tsis_provisional`（是否纳入暂定日）。示例问题："实验室的适用域要到多高 S3 才不再成立？"（`--set t_lab=...`）；"用氢本身的化学界限（2.14 × 10⁸ J/kg），化学能维持多久？"。

## Notation · 符号

| Symbol · 符号 | English | 中文 | Section · 节 |
|---|---|---|---|
| F | total solar irradiance at the Earth's mean distance | 地球平均距离处的太阳总辐照度 | S1 |
| α | angular radius of the visible disc at the Earth's mean distance | 地球平均距离处可见圆面的角半径 | S2 |
| ⟨I⟩, I | cosine-weighted mean intensity of the disc, F/(π sin²α) | 圆面按余弦加权的平均强度，F/(π sin²α) | S3, 4.2 |
| σ | Stefan–Boltzmann constant | 斯特藩–玻尔兹曼常数 | K05 |
| T<sub>b</sub> | brightness temperature of the disc, (F/(σ sin²α))<sup>1/4</sup> | 圆面的亮温度，(F/(σ sin²α))<sup>1/4</sup> | 2.1 |
| a | Earth's mean distance from the Sun (Z12) | 地球到太阳的平均距离（Z12） | S4 |
| R | radius of the visible disc, a sin α | 可见圆面的半径，a sin α | S4 |
| L<sub>iso</sub> | isotropic-equivalent luminosity, 4π a² F | 各向同性等效光度，4π a² F | S5 |
| ε<sub>chem</sub> | upper bound on chemical energy per kg | 每千克化学能的上限 | K06 |
| t<sub>chem</sub>, ṁ, e<sub>spec</sub> | chemical lifetime, required infall rate, specific energy | 化学寿命、所需下落率、比能量 | S6, S7, 2.1 |
| B₀ | the Earth's heliographic latitude | 地球的日面纬度 | X1 |
