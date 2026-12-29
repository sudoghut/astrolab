# Z14 · The Sun · 零预设 Z14 · 太阳

> Bilingual in one page: each English paragraph is followed by its Chinese counterpart; English is authoritative. Part of the [Zero-Assumption Astronomy](Zero-Assumption-Astronomy) handbook, part 1, chapter 4.
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准。属于[零预设天文学](Zero-Assumption-Astronomy)手册第 1 部第 4 章。

Study files: [README](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/README.md), [run.py](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/run.py), [interactive page](https://sudoghut.github.io/astrolab/studies/017-z14-the-sun/web/), [log](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/log.md). How the series works: [the handbook's front page](Zero-Assumption-Astronomy).

研究文件：[README](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/README.md)、[run.py](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/run.py)、[交互网页](https://sudoghut.github.io/astrolab/studies/017-z14-the-sun/web/)、[日志](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/log.md)。本系列的做法见[手册首页](Zero-Assumption-Astronomy)。

**Contents · 目录**

1. The question · 问题
2. What we start from · 我们从什么出发
3. The data · 数据
4. How the analyses are judged · 怎样评判分析
5. Sunlight, day by day · 逐日的阳光
6. How bright the disc is, with no distance · 不用距离，日面有多亮
7. How big the Sun is · 太阳有多大
8. How much power it sends · 它发出多少功率
9. What could keep it shining: the partition · 什么能让它一直发光：划分
10. Chemistry, infall, contraction · 化学、下落、收缩
11. What the Sun has needed, and where the elimination stands · 太阳需要了多少，排除法走到了哪里
12. What we now know, and what we do not · 我们现在知道什么，还不知道什么
13. Dialogue with research · 与研究的对话
14. Exploration · 探索
15. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式
16. The data of this chapter, open to explore · 本章的数据，公开供你探索

---

## 1. The question · 问题

Z12 found how far away the Sun is and how strongly it pulls; Z13 found how old the oldest solids that orbit it are. This chapter turns to the Sun itself. From the power per square metre that arrives from it, measured day by day by radiometers in orbit, and from how large its disc looks, with the distance and the GM earned in Z12 and laboratory laws of radiation and of reaction energies: how bright, how large and how hot is the Sun, how much power does it send, and what can keep it shining? We assume no model of the Sun: not what it is made of, not how it is built inside, not how old it is, not what powers it. Each answer says which assumptions it still stands on.

Z12 找到了太阳有多远、引力有多强；Z13 找到了绕它运行的最老固体有多老。本章转向太阳本身。由轨道上的辐射计逐日测得的、从太阳来到每平方米上的功率，由它的圆面看起来有多大，再加上 Z12 挣得的距离与 GM，以及实验室关于辐射与反应能量的定律：太阳有多亮、多大、多热，它发出多少功率，什么能让它一直发光？我们不假定任何太阳模型：不假定它由什么组成，不假定它内部怎样构成，不假定它多老，也不假定什么给它供能。每个答案都说明它还依赖哪些假设。

The answers, stated with the series' rule (every input at value ± (5σ + a systematic floor), interval arithmetic at the least favourable ends). Every one of them also holds "or the Earth's orbit in the years of these measurements was not the one Z12 measured for 1977–1995"; that clause is left out of this summary and written in full below. On each of 8036 valid days from 2003-02-25 to 2026-12-21 the irradiance at the Earth's mean distance lay between **1349.3 and 1371.0 W m⁻²**. The visible disc has angular radius **958.41–960.44″** (cited). Its parts send on average at least **1.98 × 10⁷ W m⁻² sr⁻¹**, over 1400 times what a thermal emitter can send at the highest temperature where the laboratory has tested the law of thermal emission against an independent thermometer, so part of the Sun is **hotter than 933.473 K**, or not all of its light is thermal emission. Its visible radius is **620 100–712 300 km**, and the power it would send if it shone alike in every direction is **3.02–4.04 × 10²⁶ W**. Chemistry among neutral atoms could keep that power up for at most **224 000 years**, unless the laboratory G fails for the Sun or its total power is lower; matter falling in from rest would need at least **1.32 × 10¹⁵ kg every second**. Each statement is certain in the ledger's sense: true as written, as a disjunction where it has escape clauses.

按本系列的规则陈述答案（每个输入取 值 ± (5σ + 系统误差下限)，在最不利的两端做区间算术）。每一条还都附带"或者这些测量那些年里地球的轨道不是 Z12 对 1977–1995 年测得的那一条"；这个出口在这段概述里省略，下文完整写出。从 2003-02-25 到 2026-12-21 的 8036 个有效日中的每一天，地球平均距离处的辐照度都在 **1349.3 与 1371.0 W m⁻²** 之间。可见日面的角半径为 **958.41–960.44″**（引用）。它的各部分平均每球面度至少发出 **1.98 × 10⁷ W m⁻² sr⁻¹**，是实验室用独立温度计检验过热辐射定律的最高温度下热发射体所能发出的 1400 多倍，所以太阳的一部分**比 933.473 K 热**，或者它的光并不都是热辐射。它的可见半径为 **620 100–712 300 km**；如果它在每个方向上都一样亮，它发出的功率为 **3.02–4.04 × 10²⁶ W**。中性原子之间的化学反应至多能把这个功率维持 **224 000 年**，除非实验室的 G 对太阳不成立，或者它的总功率更低；从静止落下来的物质供能，每秒至少要落下 **1.32 × 10¹⁵ kg**。每一条在账本的意义上都是确定的：照写的那样成立，有出口的作为析取式成立。

What stays open is the question Z00 expected this chapter to settle. The target "the Sun is powered by nuclear reactions" was to be reached by elimination: list everything that could feed the Sun, exclude all but one with certain entries. The list was fixed before the data (section 9). The run excludes none of the other cells. Chemistry would need a certain record of the Sun's power 10⁴ times longer than the 23.8 years we have, and a certain mass in kilograms, which needs the laboratory G applied to the Sun. Contraction has no upper bound at all without a model of the interior. Infall would need a certain bound on what falls in. So the target stays *in resolution*, and section 11 says exactly what each cell still needs. What can be said, beyond the frontier, is that whatever powers the Sun has released at least 2.02 × 10¹³ J per kilogram of it, at least 20 000 times what chemistry can and 118 times what contraction can in a standard model, and at least 3.1 % of what fusing all of it from hydrogen into helium would release.

留下的是 Z00 期望本章解决的问题。"太阳由核反应供能"这一目标原定用排除法达到：列出所有可能给太阳供能的东西，用确定条目排除只剩一个。清单在数据之前就定下了（第 9 节）。运行结果是其他各格一个也没排除。化学需要一份比我们现有的 23.8 年长 10⁴ 倍的、确定的太阳功率记录，以及一个以千克计的确定质量，而后者需要把实验室的 G 用到太阳上。没有内部模型，收缩根本没有上限。下落需要一个确定的界限说明落进来的东西有多少。所以这一目标仍在*解析之中*，第 11 节逐格说明还缺什么。在边界之外能说的是：给太阳供能的东西每千克太阳质量至少已经释放了 2.02 × 10¹³ J，至少是化学能的 20 000 倍、标准模型下收缩能的 118 倍，至少是把它全部由氢聚变为氦所能释放的 3.1 %。

## 2. What we start from · 我们从什么出发

From Z11 we take clocks and the SI second (K01). From Z12 we take two certain entries: the Earth's mean distance from the Sun, a = 133 463 438 – 152 958 584 km (`z12.au_km`, from radar and light-travel times of 1977–1995), and the Sun's GM = 9.423684 × 10¹⁰ – 1.418589 × 10¹¹ km³ s⁻² (`z12.sun_gm`). Z12 also gives the Sun's mass in kilograms, 1.41177–2.12569 × 10³⁰ kg, but only beyond the frontier (`z12.sun_mass`): GM is what orbits measure, and dividing by the G measured with torsion balances on laboratory masses uses that G far outside its tested domain (`E`). From Z13 we take the age bound of the meteorite Erg Chech 002, at least 4519.1 Myr, and only in one frontier entry (section 11).

我们从 Z11 拿时钟与国际单位制的秒（K01）。从 Z12 拿两个确定条目：地球与太阳的平均距离 a = 133 463 438 – 152 958 584 km（`z12.au_km`，来自 1977–1995 年的雷达与光行时间），以及太阳的 GM = 9.423684 × 10¹⁰ – 1.418589 × 10¹¹ km³ s⁻²（`z12.sun_gm`）。Z12 还给出以千克计的太阳质量 1.41177–2.12569 × 10³⁰ kg，但只在边界之外（`z12.sun_mass`）：轨道测得的是 GM，用扭秤在实验室质量上测得的 G 去除，是把那个 G 用到了远在其检验范围之外的地方（`E`）。从 Z13 拿陨石 Erg Chech 002 的年龄下限，至少 4519.1 Myr，而且只用在一个边界条目中（第 11 节）。

Two knowledge blocks are new. **K05, thermal radiation** (laboratory law, `L`): (a) in empty space the power crossing any closed surface around a source is the same, so radiation from a point source thins as 1/r², and a disc of angular radius α whose every direction delivers an intensity I gives an irradiance π I sin²α (section 6); (b) matter in thermal equilibrium at temperature T sends, at each wavelength, at most what a perfect absorber at T sends (Kirchhoff), and integrated over wavelength at most σT⁴/π per steradian (Planck), with σ = 5.670374419 × 10⁻⁸ W m⁻² K⁻⁴, exact from the SI constants. Its tested domain, as used here, ends at **933.473 K**, the freezing point of aluminium. A test of Planck's law needs a temperature measured some other way, and the highest such thermometer is the constant-volume gas thermometer of NIST, which measured thermodynamic temperatures from 505 to 933 K (Edsinger and Schooley 1989, corrected by Harvey 2023); temperatures computed from Planck's law agree with it where both exist (Fischer et al. 2011). Above the freezing point of silver, 1234.93 K, the International Temperature Scale *defines* temperature through Planck's law, and the temperatures of the gold and copper points were assigned by radiometry that uses it, so they cannot test it; we use nothing above 933.473 K as certain. (This chapter first set the limit at the copper point, 1357.77 K; its independent review showed that was circular, and the limit was lowered. Section 6 shows the conclusion does not need it.)

新的知识块有两个。**K05，热辐射**（实验室定律，`L`）：(a) 在真空中穿过包围辐射源的任何闭合面的功率都相同，所以点源的辐射按 1/r² 变稀；一个角半径为 α、每个方向送来强度 I 的圆面产生的辐照度为 π I sin²α（第 6 节）；(b) 温度为 T 的处于热平衡的物质，在每个波长上发出的至多是温度为 T 的完全吸收体发出的（基尔霍夫），对波长积分，每球面度至多 σT⁴/π（普朗克），σ = 5.670374419 × 10⁻⁸ W m⁻² K⁻⁴，由国际单位制常数精确给出。这里用到的检验范围止于 **933.473 K**，铝的凝固点。检验普朗克定律需要用别的方法测得的温度，而这样的温度计中最高的是 NIST 的定容气体温度计，它测量了 505 到 933 K 的热力学温度（Edsinger 与 Schooley 1989，Harvey 2023 修正）；在两者都有的地方，用普朗克定律算出的温度与它一致（Fischer 等 2011）。在银的凝固点 1234.93 K 以上，国际温标用普朗克定律来*定义*温度，金点与铜点的温度是用这条定律的辐射测温指定的，所以它们检验不了这条定律；933.473 K 以上的东西我们都不当作确定的来用。（本章起初把界限定在铜点 1357.77 K；独立审稿指出那是循环论证，界限因此下调。第 6 节说明结论并不需要它。）

**K06, reaction energies** (laboratory law, `L`). Z00 named it "mass–energy equivalence and nuclear fusion"; this chapter also needs the most energy chemistry can release, and a chapter may bring at most two new blocks, so K06 is widened, by a dated amendment of Z00 made with this chapter, to energies released by reactions as measured in the laboratory. (a) Chemical: of all substances whose bond energies have been measured, molecular hydrogen releases the most per kilogram on forming, 4.478 eV per molecule of 2.016 u, i.e. 2.14 × 10⁸ J/kg (NIST); we take ε<sub>chem</sub> = 10⁹ J/kg, 4.7 times more, as the ceiling for any reaction among neutral atoms: bond energies are a few eV per atom, and no atom is lighter than hydrogen. It is not a ceiling for every atomic process: an electron and a proton recombining into hydrogen release 1.3 × 10⁹ J/kg, and such processes belong to the residual cell of section 9. (b) Nuclear: one helium-4 atom weighs 0.71186 % less than the four hydrogen atoms it is made from (atomic masses, AME2020), and E = mc² has been tested to about 4 × 10⁻⁷ (1σ; Rainville et al. 2005); so fusing hydrogen into helium releases 6.40 × 10¹⁴ J per kilogram of hydrogen.

**K06，反应能量**（实验室定律，`L`）。Z00 把它命名为"质能等价与核聚变"；本章还需要化学能释放的上限，而一章至多引入两个新知识块，所以 K06 被扩大（与本章一起对 Z00 作出的有日期的修订）为实验室测得的反应所释放的能量。(a) 化学：在所有测过键能的物质中，分子氢形成时每千克释放的最多，每个 2.016 u 的分子 4.478 eV，即 2.14 × 10⁸ J/kg（NIST）；我们取 ε<sub>chem</sub> = 10⁹ J/kg，高 4.7 倍，作为中性原子之间任何反应的上限：键能是每个原子几个 eV，而没有比氢更轻的原子。它不是一切原子过程的上限：电子与质子复合为氢释放 1.3 × 10⁹ J/kg，这类过程归入第 9 节的残余格。(b) 核：一个氦-4 原子比组成它的四个氢原子轻 0.71186 %（原子质量，AME2020），E = mc² 已检验到约 4 × 10⁻⁷（1σ；Rainville 等 2005）；所以把氢聚变为氦，每千克氢释放 6.40 × 10¹⁴ J。

The ledger sorts every input into `O` observation, `L` laboratory law, `M` mathematics, `DER` an earlier certain entry, `E` extrapolation beyond a law's tested domain, and `H` hypothesis (Z00 section 2.1). A certain entry uses only the first four; an `E` or `H` input either sends the statement beyond the inference frontier, or appears in it as an escape clause, "… or this assumption fails" (section 15).

账本把每个输入归入 `O` 观测、`L` 实验室定律、`M` 数学、`DER` 先前的确定条目、`E` 超出定律检验范围的外推、`H` 假设（Z00 第 2.1 节）。确定条目只用前四类；`E` 或 `H` 输入要么把陈述送到推理边界之外，要么作为出口出现在陈述中："……或者这个假设不成立"（第 15 节）。

## 3. The data · 数据

**The irradiance.** Two radiometers of the same design, the Total Irradiance Monitor (TIM), measured the Sun's power per unit area from orbit: on the SORCE spacecraft from 2003 to 2020, and on TSIS-1, on the International Space Station, from 2018 onwards. A TIM is an *electrical-substitution* radiometer: sunlight enters through a precision aperture and is absorbed in a blackened cavity; a shutter opens and closes, and the electrical power needed to keep the cavity at the same temperature when the shutter is closed is the radiant power that entered when it was open. The measurement is thereby tied to SI watts and to the aperture's area, laboratory metrology, class `O`. The instrument team publishes daily averages through LASP's LISIRD service (SORCE version 20, TSIS-1 version 5); `run.py` fetches them through the project's guarded channel.

**辐照度。** 两台同样设计的辐射计，总辐照度监测器（TIM），在轨道上测量太阳每单位面积的功率：2003 到 2020 年在 SORCE 航天器上，2018 年起在国际空间站上的 TSIS-1 上。TIM 是*电替代*辐射计：阳光穿过精密光阑，被涂黑的腔体吸收；快门开开合合，快门关闭时为了保持腔体温度不变所需的电功率，就是快门打开时进入的辐射功率。这样测量就与国际单位制的瓦特和光阑的面积联系在一起，是实验室计量，`O` 类。仪器组经 LASP 的 LISIRD 服务发布日平均值（SORCE 第 20 版，TSIS-1 第 5 版）；`run.py` 经本项目受守卫的通道取得它们。

What the team has already applied to each day's value, and whether it is earned here (README section 3): corrections for the instrument's ageing and pointing (instrumental); a Doppler correction for the spacecraft's velocity, about 10⁻⁴, from an ephemeris (not earned, covered by the floor of section 4); and a reduction to the Earth's mean distance, multiplying by (r / 1 au)² with r the Sun–spacecraft distance from an ephemeris (not earned). That reduction is what makes days of different seasons comparable: through the year the factor swings by ±3.4 %. Since the published files give the value both at 1 au and at the Earth's true distance, their ratio gives the distance the team used for each day, and we check it against the Earth's orbit as Z12 measured it: an ellipse of eccentricity 0.016711–0.016713, with its timing fitted. The two agree to 1.76 × 10⁻⁴ of the distance on every one of the 8680 rows (the rest is the Moon's pull on the Earth and the planets' small tugs, which a fixed ellipse leaves out), and that difference, doubled because irradiance goes as the square of distance, is added to every interval. What the reduction cannot be checked against is any orbit other than Z12's, for 1977–1995; so every result that uses it carries the clause "or the Earth's orbit in the years used was not Z12's". Its scale needs no check: sections 7–8 need only the ratio of each day's distance to the mean distance, and put Z12's own mean distance a in place of the unit.

仪器组已经对每天的值做了什么，以及这些在这里是否已挣得（README 第 3 节）：仪器老化与指向的改正（仪器性的）；航天器速度的多普勒改正，约 10⁻⁴，用到历表（未挣得，由第 4 节的下限覆盖）；以及归算到地球平均距离，乘以 (r / 1 au)²，r 是历表给出的太阳—航天器距离（未挣得）。这个归算使不同季节的日子可以相比：一年中这个因子摆动 ±3.4 %。发布的文件同时给出 1 au 处与地球实际距离处的值，两者之比就是仪器组每天用的距离，我们把它与 Z12 测得的地球轨道比对：一个偏心率为 0.016711–0.016713 的椭圆，时间相位拟合得到。在全部 8680 行上两者都相符到距离的 1.76 × 10⁻⁴（其余是月球对地球的拉动和行星的小扰动，固定椭圆里没有），这个差值乘以 2（辐照度随距离的平方变化）加到每个区间上。这个归算无法与 Z12 的 1977–1995 年轨道之外的任何轨道比对；所以用到它的每个结果都带着"或者所用年代地球的轨道不是 Z12 的"这一出口。它的尺度不需要核对：第 7–8 节只需要每天的距离与平均距离之比，并用 Z12 自己的平均距离 a 代替那个单位。

**The angular radius.** How large the Sun's disc looks, measured where its edge, the limb, is (the inflection point of the brightness profile), reduced to the Earth's mean distance. Three determinations by different methods are cited, not recomputed: 959.01 ± 0.02″ from a CCD solar astrolabe in Rio de Janeiro, 1999–2000, which times the passage of the two limbs across a fixed circle of altitude as the Earth turns (Penna et al. 2002); 959.63″ from the heliometer measurements of Auwers (1891); and 959.94″ from eclipses and transits of Venus (2015), the last two as summarised by Sigismondi et al. (arXiv:1512.08743; `run.py` fetches the abstract and checks both numbers are in it). The astrolabe's daily table is in the CDS archive, which could not be reached when this chapter was made; recomputing from it is a registered to-do.

**角半径。** 太阳圆面看起来有多大，量到它的边缘（日面边缘，亮度轮廓的拐点）为止，并归算到地球平均距离。引用、未复算三种不同方法的测定：里约热内卢的 CCD 太阳等高仪在 1999–2000 年测得 959.01 ± 0.02″，它随地球自转计时两侧边缘穿过一个固定高度圈的时刻（Penna 等 2002）；Auwers（1891）用量日仪测得 959.63″；2015 年由日食与金星凌日测得 959.94″，后两个取自 Sigismondi 等的汇总（arXiv:1512.08743；`run.py` 取得摘要并核对两个数都在其中）。等高仪的逐日表在 CDS 档案中，本章制作时无法连接；由它复算已登记为待办。

## 4. How the analyses are judged · 怎样评判分析

Every test and number below was fixed before the irradiance records were used (README sections 2–4, 2026-12-29). Only the column names and eight rows of each file had been looked at, to check the format. Three things were changed after the independent review, by a dated amendment (README 4.8): the top of the tested domain (section 2), the check of the reduction to 1 au (section 3), and the wording of the infall bound (section 10).

下面每项检验与数值都是在使用辐照度记录之前定下的（README 第 2–4 节，2026-12-29）。之前只看过各文件的列名与八行，用来核对格式。独立审稿之后，有三处经带日期的修订改动（README 4.8）：检验范围的上端（第 2 节）、1 au 归算的核查（第 3 节）以及下落界限的措辞（第 10 节）。

**Valid days.** A day counts if its irradiance at 1 au and its uncertainty are both positive (TSIS-1 days flagged provisional would be kept out; none were present at the run). The uncertainty columns do not say whether they are 1σ or 2σ; we take them as 1σ, which gives the wider interval. Where the two instruments overlap (644 days, 2018–2020), both measurements are kept and the day counts once.

**有效日。** 1 au 处辐照度与其误差都为正的日子计入（标为暂定的 TSIS-1 日子不计入；运行时没有这样的日子）。误差列没有说明是 1σ 还是 2σ；我们按 1σ，这给出更宽的区间。两台仪器重叠的日子（644 天，2018–2020）两个测量都保留，这一天只算一次。

**Intervals and floors.** k = 5. The irradiance interval runs from the lowest day's value − 5σ to the highest day's value + 5σ, each moved outward by a floor δ<sub>F</sub> = 5.0 W m⁻² (0.37 %): it covers the 4.6 W m⁻² by which the TIM read lower than the radiometers of the 1990s, traced to scattered light entering those instruments (Kopp and Lean 2011), and the Doppler part of the processing and light from outside the limb. The interval is then widened by 3.5 × 10⁻⁴ for the check of the reduction to 1 au (section 3). The angular radius runs from the lowest cited value − 5σ to the highest + 5σ (σ = 0 where none is stated), each moved by δ<sub>α</sub> = 0.50″: the size of the offsets between astrolabes and between methods, and of the differences between definitions of the limb. Every derived quantity takes its inputs at the ends that make it least favourable to the statement.

**区间与下限。** k = 5。辐照度区间从最低那天的值 − 5σ 到最高那天的值 + 5σ，两端各再向外移动一个下限 δ<sub>F</sub> = 5.0 W m⁻²（0.37 %）：它覆盖 TIM 比 20 世纪 90 年代辐射计读数低的 4.6 W m⁻²，查明为杂散光进入了那些仪器（Kopp 与 Lean 2011），也覆盖处理中多普勒的部分以及边缘之外的光。之后区间再按 1 au 归算的核查加宽 3.5 × 10⁻⁴（第 3 节）。角半径从最低的引用值 − 5σ 到最高的 + 5σ（没有给出 σ 的取 0），两端各移动 δ<sub>α</sub> = 0.50″：这是等高仪之间、方法之间偏移的大小，也是边缘不同定义之间差别的大小。每个导出量都把输入取在对陈述最不利的一端。

**Variants.** V1 admits provisional TSIS-1 days; V2 uses each instrument alone. The largest outward widening of the irradiance interval among them is added to it. None widened it: the day with the lowest lower end and the day with the highest upper end are both SORCE days, and no provisional days existed, so in this run the variants could not change anything.

**变体。** V1 纳入暂定的 TSIS-1 日子；V2 每台仪器单独使用。各变体中辐照度区间向外加宽的最大量加到区间上。没有一个使它加宽：下端最低的一天和上端最高的一天都是 SORCE 的日子，也没有暂定日，所以本次运行中变体不可能改变任何东西。

**Checks.** Before the real data, the disc integral of section 6 was checked numerically for α from 10⁻³ to 1 rad (largest relative error 2 × 10⁻¹⁶), and every interval function was checked, on a grid of inputs, to move each bound outward when any input moves outward. After: on their 644 common days the two instruments differ by −0.61 W m⁻² on average (SORCE lower), and every day's difference is within the sum of their 5σ uncertainties.

**核查。** 在用真实数据之前，第 6 节的圆面积分对 α 从 10⁻³ 到 1 rad 作了数值核对（最大相对误差 2 × 10⁻¹⁶），并在输入的网格上核对了每个区间函数在任一输入向外移动时都使每个界限向外移动。之后：在 644 个共同日上，两台仪器平均相差 −0.61 W m⁻²（SORCE 较低），每一天的差都在两者 5σ 误差之和以内。

## 5. Sunlight, day by day · 逐日的阳光

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z14/1-tsi-series.svg" width="720" alt="Daily total solar irradiance at one astronomical unit from SORCE and TSIS-1, 2003 to 2026, about 1361 watts per square metre, inside the certain band"></p>

**Figure 1** Daily irradiance at the Earth's mean distance from the two radiometers, 2003–2026. The Sun's output changes by about 0.1 % over its eleven-year activity cycle (high in 2003, on the way down from the maximum of 2001, and near the maxima of 2014 and 2024; lower at the minima of 2008–2009 and 2019–2020) and drops for days at a time when large sunspot groups cross the disc. The band is the certain interval; its width is mostly the floor for the radiometers' absolute scale.

**图 1** 两台辐射计在地球平均距离处的逐日辐照度，2003–2026。太阳的输出在 11 年活动周期中变化约 0.1 %（2003 年仍在 2001 年极大之后的下降段上，较高；2014、2024 年的极大附近也较高；在 2008–2009、2019–2020 年的极小较低），大黑子群经过日面时会连续几天下降。阴影带是确定区间；它的宽度大多是辐射计绝对刻度的下限。

Over 8036 valid days, from 2003-02-25 to 2026-12-21 (23.8 years; 5882 SORCE days and 2798 TSIS-1 days), the lowest value is that of 2003-10-29, 1357.268 W m⁻² with uncertainty 0.479 (SORCE). That week the largest sunspot groups of the cycle crossed the disc, and the Sun was 0.3 % dimmer than a few weeks before. Its lower end is 1357.268 − 5 × 0.479 − 5.0 = 1349.87 W m⁻², and with the reduction check, 1349.87 × (1 − 3.5 × 10⁻⁴) = 1349.40. The highest upper end is that of 2015-02-06 (SORCE), 1362.508 + 5 × 0.582 + 5.0 = 1370.42 W m⁻², and with the check 1370.90. (The highest single value is a TSIS-1 day of 2024, 1363.7 W m⁻², but its smaller uncertainty gives it a lower upper end.) Rounded outward:

在 2003-02-25 到 2026-12-21 的 8036 个有效日中（23.8 年；SORCE 5882 天，TSIS-1 2798 天），最低值是 2003-10-29 的 1357.268 W m⁻²，误差 0.479（SORCE）。那一周本周期最大的黑子群经过日面，太阳比几周前暗了 0.3 %。它的下端为 1357.268 − 5 × 0.479 − 5.0 = 1349.87 W m⁻²，加上归算核查后为 1349.87 × (1 − 3.5 × 10⁻⁴) = 1349.40。上端最高的是 2015-02-06（SORCE），1362.508 + 5 × 0.582 + 5.0 = 1370.42 W m⁻²，加上核查后为 1370.90。（单个值最高的是 2024 年 TSIS-1 的一天，1363.7 W m⁻²，但它的误差较小，上端反而较低。）向外取整：

> **`z14.tsi` (certain).** On each of 8036 valid days from 2003-02-25 to 2026-12-21 (23.8 years), the total solar irradiance at the Earth's mean distance lay between 1349.3 and 1371.0 W m⁻², or the Earth's orbit in those years was not the one Z12 measured for 1977–1995.
>
> **`z14.tsi`（确定）。** 在 2003-02-25 到 2026-12-21（23.8 年）的 8036 个有效日中的每一天，地球平均距离处的太阳总辐照度都在 1349.3 与 1371.0 W m⁻² 之间，或者那些年地球的轨道不是 Z12 对 1977–1995 年测得的那一条。

The statement is about every day of the record and about nothing outside it: not about 1990, not about the Sun a thousand years ago. Section 11 needs that limit.

这条陈述针对记录中的每一天，不涉及记录之外：不涉及 1990 年，也不涉及一千年前的太阳。第 11 节需要这条界线。

<!-- data: tsi -->
**Data · 数据.** [`tsi_daily`](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/viewer/tsi_daily/train) (8680 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/resolve/main/data/tsi_daily.csv)): `date`, `instrument`, `tsi_1au_wm2`, `u_1au_wm2`, `lo_wm2`, `hi_wm2`, `provisional`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Take the smallest `lo_wm2` over all rows with `provisional` false: 1349.40 W m⁻², on 2003-10-29 (SORCE, `tsi_1au_wm2` 1357.268, `u_1au_wm2` 0.479: (1357.268 − 5 × 0.479 − 5.0)(1 − 3.5 × 10⁻⁴)). Round down: 1349.3.<br>在 `provisional` 为假的所有行中取最小的 `lo_wm2`：1349.40 W m⁻²，2003-10-29（SORCE，`tsi_1au_wm2` 1357.268，`u_1au_wm2` 0.479：(1357.268 − 5 × 0.479 − 5.0)(1 − 3.5 × 10⁻⁴)）。向下取整：1349.3。
2. Take the largest `hi_wm2`: 1370.90 W m⁻², on 2015-02-06; round up: 1371.0. That is z14.tsi over 8036 days.<br>取最大的 `hi_wm2`：1370.90 W m⁻²，2015-02-06；向上取整：1371.0。这就是 8036 天上的 z14.tsi。

*Explore · 探索*

- Use one `instrument` at a time (variant V2). Does either alone widen the interval?<br>每次只用一台 `instrument`（变体 V2）。单用哪一台会使区间变宽吗？
- Drop the floor and the reduction check. How much of the interval is the floor and how much is the Sun's variation?<br>去掉下限（`lo_wm2` + 5.0）。区间里有多少是下限、多少是太阳自己的变化？
- Plot `tsi_1au_wm2` by `date` (Figure 1): find the two solar minima and the drop of October 2003.<br>按 `date` 画出 `tsi_1au_wm2`（图 1）：找出两个太阳活动极小期和 2003 年 10 月的下降。

</details>
<!-- /data -->

## 6. How bright the disc is, with no distance · 不用距离，日面有多亮

**The disc integral.** Seen from a distance d, a sphere of radius R fills the directions within an angle α of its centre, with sin α = R/d: the line of sight to the edge grazes the sphere, at right angles to its radius. A flat detector facing the centre receives from a direction at angle θ off the centre the intensity I (power per unit area per unit solid angle) times cos θ, because it presents a smaller area to light arriving obliquely. The solid angle of a ring between θ and θ + dθ is 2π sin θ dθ. So the irradiance is

**圆面积分。** 从距离 d 看，半径为 R 的球占据离其中心角度 α 以内的方向，sin α = R/d：到边缘的视线擦过球面，与它的半径成直角。正对中心的平板探测器，从偏离中心 θ 角的方向接收到的是强度 I（每单位面积、每单位立体角的功率）乘以 cos θ，因为斜着来的光看到的探测器面积更小。θ 与 θ + dθ 之间的环所张的立体角是 2π sin θ dθ。所以辐照度为

F = ∫₀^α I(θ) cos θ · 2π sin θ dθ ≤ I<sub>max</sub> ∫₀^α 2π sin θ cos θ dθ = I<sub>max</sub> · π sin²α,

since 2π sin θ cos θ is the derivative of π sin²θ (proved in Lean, `disc_integral`, section 15.1). Turned round: the brightest part of the disc sends at least the mean intensity I = F / (π sin²α). F and α are both measured from the Earth, at the same distance; **no distance enters I**. This is the one property of the Sun this chapter can find before knowing how far away it is or how big it is.

因为 2π sin θ cos θ 是 π sin²θ 的导数（在 Lean 中证明，`disc_integral`，第 15.1 节）。反过来说：日面最亮的部分至少发出平均强度 I = F / (π sin²α)。F 与 α 都是在地球上、在同一距离处测得的；**I 中不出现距离**。这是本章在知道太阳多远、多大之前就能求出的太阳的唯一性质。

**In numbers.** With the least favourable ends, F<sub>lo</sub> = 1349.40 W m⁻² and α<sub>hi</sub> = 960.44″ = 4.6563 × 10⁻³ rad: sin α<sub>hi</sub> = 4.65633 × 10⁻³, π sin²α<sub>hi</sub> = 6.8114 × 10⁻⁵ sr (the disc fills about one 185 000th of the sky), and

**用数字看。** 取最不利的两端，F<sub>lo</sub> = 1349.40 W m⁻²，α<sub>hi</sub> = 960.44″ = 4.6563 × 10⁻³ rad：sin α<sub>hi</sub> = 4.65633 × 10⁻³，π sin²α<sub>hi</sub> = 6.8114 × 10⁻⁵ sr（日面约占整个天空的十八万五千分之一），于是

I ≥ 1349.40 / 6.8114 × 10⁻⁵ = 1.981 × 10⁷ W m⁻² sr⁻¹.

**Against the laboratory.** A thermal emitter at the top of K05's tested domain, 933.473 K, sends at most σT⁴/π = 5.6704 × 10⁻⁸ × 933.473⁴ / π = 1.370 × 10⁴ W m⁻² sr⁻¹. The Sun's disc sends 1445 times more. If the light leaving the Sun's brightest layer is thermal emission (it sends at most what a perfect absorber at its own temperature would), then that layer is hotter than 933.473 K: an emitter no hotter than that could not reach the mean, let alone the brightest part (`hotter`, proved in Lean). If not all the light is thermal, nothing about temperature follows; that is the escape clause. The margin is so large that the limit hardly matters: even a thermal emitter at the copper point, 1357.77 K, falls short 323 times.

**与实验室比较。** 在 K05 检验范围上端 933.473 K 的热发射体，至多发出 σT⁴/π = 5.6704 × 10⁻⁸ × 933.473⁴ / π = 1.370 × 10⁴ W m⁻² sr⁻¹。太阳圆面发出的是它的 1445 倍。如果离开太阳最亮那一层的光是热辐射（它发出的至多是同温度完全吸收体所发出的），那么这一层比 933.473 K 热：一个不比那更热的发射体连平均值都达不到，更不用说最亮的部分（`hotter`，在 Lean 中证明）。如果光并不都是热辐射，关于温度就推不出任何东西；这就是出口。余量大到界限几乎无关紧要：即便铜点 1357.77 K 的热发射体也差 323 倍。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z14/2-disc.svg" width="720" alt="Left, a detector sees the Sun's disc within angular radius alpha; right, on a log scale, the disc's mean intensity is 1445 times that of a thermal emitter at 933.473 kelvin"></p>

**Figure 2** Left: the disc integral, F ≤ I<sub>max</sub> π sin²α. Right: the disc's mean intensity against what thermal emitters can send at the aluminium point (933.473 K, the top of the tested domain used here), at the copper point (1357.77 K) and at the tungsten carbide–carbon point (3021 K); the temperatures of the last two were assigned by radiometry using Planck's law. Even the hottest is 13 times short.

**图 2** 左：圆面积分，F ≤ I<sub>max</sub> π sin²α。右：日面的平均强度，对比热发射体在铝点（933.473 K，这里用到的检验范围上端）、铜点（1357.77 K）与碳化钨–碳点（3021 K）所能发出的；后两者的温度是用普朗克定律的辐射测温指定的。即便最热的那个也差 13 倍。

> **`z14.hotter_than_lab` (certain).** The Sun's visible disc sends on average at least 1.98 × 10⁷ W m⁻² sr⁻¹, 1434 times the most a thermal emitter at 933.473 K can send (1.38 × 10⁴ W m⁻² sr⁻¹); so part of the layers the Sun's light leaves from is hotter than 933.473 K, the top of the laboratory's tested domain, or not all of the Sun's light is thermal emission, or the Earth's orbit in the years used was not the one Z12 measured.
>
> **`z14.hotter_than_lab`（确定）。** 太阳的可见日面平均每球面度至少发出 1.98 × 10⁷ W m⁻² sr⁻¹，是 933.473 K 的热发射体所能发出的最大值（1.38 × 10⁴ W m⁻² sr⁻¹）的 1434 倍；所以太阳的光离开的那些层中有一部分比 933.473 K（实验室检验范围的上端）热，或者太阳的光并不都是热辐射，或者所用年代地球的轨道不是 Z12 测得的那一条。

**How hot, beyond the frontier.** If Planck's law also holds above 933.473 K, the temperature of a perfect emitter as bright as the disc's mean is T<sub>b</sub> = (π I / σ)<sup>1/4</sup> = (F / (σ sin²α))<sup>1/4</sup>, between **5755 and 5785 K** at the two ends. This is the familiar "surface temperature of the Sun". It is not certain here, for one reason only: the law is used at six times its tested temperature (`E`). The laboratory does reach such temperatures (tungsten filaments, carbon arcs), but the scale that assigns them temperatures defines temperature through Planck's law, so they cannot test it. The entry `z14.brightness_temperature` stays on the inference frontier.

**有多热，在边界之外。** 如果普朗克定律在 933.473 K 以上也成立，与日面平均值一样亮的完全发射体的温度为 T<sub>b</sub> = (π I / σ)<sup>1/4</sup> = (F / (σ sin²α))<sup>1/4</sup>，两端之间为 **5755 到 5785 K**。这就是人们熟悉的"太阳表面温度"。它在这里不确定，原因只有一个：这条定律被用在它检验温度的六倍处（`E`）。实验室确实能达到这样的温度（钨丝、碳弧），但给它们指定温度的温标是用普朗克定律来定义温度的，所以它们检验不了这条定律。条目 `z14.brightness_temperature` 停在推理边界上。

<!-- data: brightness -->
**Data · 数据.** [`sun_quantities`](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/viewer/sun_quantities/train) (14 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/resolve/main/data/sun_quantities.csv)): `symbol`, `entry`, `status`, `lo`, `hi`, `unit`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. With F<sub>lo</sub> = 1349.40 W m⁻² (row `F`) and α<sub>hi</sub> = 960.44″ (row `α`): sin α<sub>hi</sub> = 4.6563 × 10⁻³, and the mean intensity F<sub>lo</sub> / (π sin²α_hi) = 1.981 × 10⁷ W m⁻² sr⁻¹ (row `I_mean`).<br>取 F<sub>lo</sub> = 1349.40 W m⁻²（`F` 行）与 α<sub>hi</sub> = 960.44″（`α` 行）：sin α<sub>hi</sub> = 4.6563 × 10⁻³，平均强度 F<sub>lo</sub> / (π sin²α_hi) = 1.981 × 10⁷ W m⁻² sr⁻¹（`I_mean` 行）。
2. σ (933.473 K)⁴ / π = 1.370 × 10⁴ W m⁻² sr⁻¹ (row `I_lab`); the ratio is 1445 (1434 from the rounded numbers).<br>σ (933.473 K)⁴ / π = 1.370 × 10⁴ W m⁻² sr⁻¹（`I_lab` 行）；比值为 1445（按取整后的数为 1434）。

*Explore · 探索*

- How hot would the laboratory's tested domain have to reach before `I_lab` passes `I_mean`? That temperature is the `T_b` row's lower end, 5755 K.<br>实验室的检验范围要高到多少，`I_lab` 才会超过 `I_mean`？这个温度就是 `T_b` 行的下端 5755 K。
- Use the copper point, 1357.77 K, or the tungsten carbide–carbon point, 3021 K (both assigned by radiometry with Planck's law), as T<sub>lab</sub> instead. Does the conclusion change?<br>改用铜点 1357.77 K 或碳化钨–碳点 3021 K（两者的温度都由辐射测温用普朗克定律指定）作为 T<sub>lab</sub>。结论会变吗？

</details>
<!-- /data -->

## 7. How big the Sun is · 太阳有多大

The limb is where the line of sight grazes the Sun, at right angles to its radius, so R = a sin α, with a the distance at which α was measured. α is reduced to the Earth's mean distance; Z12 measured that mean distance, a = 133 463 438 – 152 958 584 km. At the least favourable ends:

日面边缘是视线擦过太阳、与其半径成直角的地方，所以 R = a sin α，a 是测量 α 时的距离。α 归算到地球的平均距离；Z12 测得了这个平均距离，a = 133 463 438 – 152 958 584 km。取最不利的两端：

R<sub>lo</sub> = 1.33463 × 10¹¹ m × sin 958.41″ = 6.2014 × 10⁸ m,  R<sub>hi</sub> = 1.52959 × 10¹¹ m × sin 960.44″ = 7.1223 × 10⁸ m.

One escape clause remains. Z12's distance is for 1977–1995, from radar and light-travel times; the angular radii come from the nineteenth century (Auwers' heliometer, published 1891), 1999–2000 and the eclipses and transits summarised in 2015. Nothing in this series shows that the Earth's orbit was the same in those years. It is very plausible: Z12 found the orbit's period and shape stable over the records it used. But plausible is not certain, so the entry carries it:

还剩一个出口。Z12 的距离是 1977–1995 年的，来自雷达与光行时间；角半径来自 19 世纪（Auwers 的量日仪，1891 年发表）、1999–2000 年，以及 2015 年汇总的日食与凌日。本系列中没有任何东西表明那些年里地球的轨道是一样的。这非常可信：Z12 发现在它用到的记录上，轨道的周期与形状都很稳定。但可信不等于确定，所以条目带着它：

> **`z14.radius` (certain).** The radius of the Sun's visible disc lies between 620 100 and 712 300 km, or the Earth's orbit at the epochs of the angular radii (the nineteenth century to 2015) was not the one Z12 measured for 1977–1995.
>
> **`z14.radius`（确定）。** 太阳可见圆面的半径在 620 100 与 712 300 km 之间，或者在这些角半径的年代（19 世纪至 2015 年）地球的轨道不是 Z12 对 1977–1995 年测得的那一条。

"Visible" matters. The limb is where the Sun becomes transparent to visible light; at other wavelengths the edge lies elsewhere. Section 13 (D1) meets a radio radius up to 3.6 % larger.

"可见"很重要。日面边缘是太阳对可见光变得透明的地方；在其他波长上，边缘在别处。第 13 节（D1）会遇到一个大到 3.6 % 的射电半径。

## 8. How much power it sends · 它发出多少功率

Energy is conserved and nothing absorbs sunlight between the Sun and the Earth's orbit to the precision that matters here (K05 a). So the power the Sun sends through a sphere of radius a around it, *in the directions the Earth samples*, is the irradiance times the sphere's area. Call the power it would send if every direction were like the Earth's the **isotropic-equivalent luminosity**, L<sub>iso</sub> = 4π a² F:

能量守恒，在这里关心的精度上，太阳与地球轨道之间没有东西吸收阳光（K05 a）。所以太阳*在地球所处的那些方向上*穿过以它为中心、半径为 a 的球面的功率，就是辐照度乘以球面积。把"假如每个方向都像地球所在的方向一样"时它发出的功率称为**各向同性等效光度**，L<sub>iso</sub> = 4π a² F：

L<sub>iso,lo</sub> = 4π (1.33463 × 10¹¹)² × 1349.40 = 3.0205 × 10²⁶ W,  L<sub>iso,hi</sub> = 4π (1.52959 × 10¹¹)² × 1370.90 = 4.0305 × 10²⁶ W.

> **`z14.luminosity_iso` (certain).** The Sun's isotropic-equivalent luminosity 4π a² F lies between 3.02 × 10²⁶ and 4.04 × 10²⁶ W, or the Earth's orbit in 2003–2026 was not the one Z12 measured for 1977–1995.
>
> **`z14.luminosity_iso`（确定）。** 太阳的各向同性等效光度 4π a² F 在 3.02 × 10²⁶ 与 4.04 × 10²⁶ W 之间，或者 2003–2026 年地球的轨道不是 Z12 对 1977–1995 年测得的那一条。

**Why not the total power?** The Earth sees the Sun only from directions near the plane of its orbit, which is tilted 7.25° to the Sun's equator. Nothing measured from here says the Sun sends as much towards its poles. To call L<sub>iso</sub> the Sun's total power L is the hypothesis of isotropy (`H`), and `z14.luminosity` stays beyond the frontier. Exploration X1 (section 14) asks what the Earth's yearly swing between 7.25° north and south of the solar equator shows: the Sun is equally bright from both to about one part in 10⁴. That narrows the hypothesis but does not earn it.

**为什么不是总功率？** 地球只从它轨道平面附近的方向看太阳，这个平面与太阳赤道成 7.25°。从这里测得的东西都不能说明太阳朝它的两极发出的同样多。把 L<sub>iso</sub> 叫作太阳的总功率 L，就是各向同性假设（`H`），`z14.luminosity` 停在边界之外。探索 X1（第 14 节）问：地球每年在太阳赤道南北 7.25° 之间的摆动显示了什么：从两边看，太阳一样亮，到约万分之一。这使假设变窄，但没有挣得它。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z14/3-size-power.svg" width="720" alt="Relative widths: distance plus or minus seven percent, angular radius and irradiance under one percent, radius about seven percent, power about fourteen percent"></p>

**Figure 3** Where the widths come from. The distance's ±6.8 % passes into the radius, and squared into the power (±14 %); the irradiance (±0.80 %) and the angular radius (±0.11 %) add little. A better certain distance is the one thing that would narrow both.

**图 3** 宽度从哪里来。距离的 ±6.8 % 传到半径，平方后传到功率（±14 %）；辐照度（±0.80 %）与角半径（±0.11 %）增加得很少。只有更好的确定距离能同时让两者变窄。

<!-- data: size-power -->
**Data · 数据.** [`sun_quantities`](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/viewer/sun_quantities/train) (14 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/resolve/main/data/sun_quantities.csv)): `symbol`, `lo`, `hi`, `unit`, `how`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. R<sub>lo</sub> = a<sub>lo</sub> sin α<sub>lo</sub> = 1.33463 × 10¹¹ m × sin 958.41″ = 6.2014 × 10⁸ m; R<sub>hi</sub> = a<sub>hi</sub> sin α<sub>hi</sub> = 7.1223 × 10⁸ m (row `R`).<br>R<sub>lo</sub> = a<sub>lo</sub> sin α<sub>lo</sub> = 1.33463 × 10¹¹ m × sin 958.41″ = 6.2014 × 10⁸ m；R<sub>hi</sub> = a<sub>hi</sub> sin α<sub>hi</sub> = 7.1223 × 10⁸ m（`R` 行）。
2. L_iso = 4π a² F: 4π (1.33463 × 10¹¹)² × 1349.40 = 3.0205 × 10²⁶ W and 4π (1.52959 × 10¹¹)² × 1370.90 = 4.0305 × 10²⁶ W (row `L_iso`).<br>L_iso = 4π a² F：4π (1.33463 × 10¹¹)² × 1349.40 = 3.0205 × 10²⁶ W，4π (1.52959 × 10¹¹)² × 1370.90 = 4.0305 × 10²⁶ W（`L_iso` 行）。

*Explore · 探索*

- Most of the width of `R` and `L_iso` comes from Z12's distance. Replace `a` by the IAU's 1.495978707 × 10¹¹ m (an input this series has not earned): how narrow do they become?<br>`R` 与 `L_iso` 的宽度大多来自 Z12 的距离。把 `a` 换成 IAU 的 1.495978707 × 10¹¹ m（本系列尚未挣得的输入）：它们会变窄多少？
- Divide `L_iso` by 4π R² to get the power per square metre of the surface. Compare with σ T⁴ at the `T_b` row.<br>用 `L_iso` 除以 4π R² 得到表面每平方米的功率。与 `T_b` 行处的 σ T⁴ 比较。

</details>
<!-- /data -->

## 9. What could keep it shining: the partition · 什么能让它一直发光：划分

The Sun sends out at least 3 × 10²⁶ W towards the Earth's directions (unless the Earth's orbit then was not Z12's), and the record shows it doing so for 23.8 years with changes of 0.1 %. What supplies it? Z00 set this chapter the target **A: the Sun's emission is powered by nuclear reactions in its own matter**, to be reached, if at all, by elimination. The project settled the method on 2026-12-29 as it stood in Z00 (method v1): state the target; before the data, divide every possibility into cells by a physical criterion, ending with a residual cell for anything not listed; exclude each cell with certain entries only; treat the residual by a property every remaining source must have; and report the status cell by cell.

太阳朝地球所在的方向至少发出 3 × 10²⁶ W（除非当时地球的轨道不是 Z12 的），记录显示它这样持续了 23.8 年，变化 0.1 %。是什么在供应它？Z00 给本章定的目标是 **A：太阳的辐射由它自身物质中的核反应供能**，如果能达到，就用排除法达到。项目在 2026-12-29 把方法按 Z00 的原样定下来（方法 v1）：陈述目标；在数据之前，按一条物理判据把所有可能分成格子，最后一格是包含一切未列出者的残余格；只用确定条目排除每一格；用每个剩余来源都必须具有的一个性质处理残余格；逐格报告状态。

The criterion is *where the energy comes from*. Fixed in the pre-registration:

判据是*能量从哪里来*。预注册中定下的是：

| Cell · 格 | What it is · 是什么 | What excluding it needs · 排除它需要什么 |
|---|---|---|
| C1 chemical · 化学 | bonds forming among neutral atoms of the Sun's own matter (K06 a) · 太阳自身物质中中性原子之间形成化学键（K06 a） | the energy the Sun has emitted exceeds ε<sub>chem</sub> M: a certain record of its power longer than the chemical lifetime, a certain upper bound on M in kg, and a certain lower bound on its total power · 太阳已发出的能量超过 ε<sub>chem</sub> M：一份比化学寿命更长的确定功率记录、以千克计的 M 的确定上限，以及它总功率的确定下限 |
| C2 gravitational and stored heat · 引力与储存的热 | the Sun's own matter falling inwards, and heat held from before · 太阳自身物质向内落，以及原先储存的热 | an upper bound on what contraction and stored heat can release; without an interior structure there is none (section 10), so it needs the interior (`H`) and then the Sun's age (`E`) · 收缩与储热能释放的能量的上限；没有内部结构就没有上限（第 10 节），所以它需要内部（`H`），然后需要太阳的年龄（`E`） |
| C3 brought from outside · 从外面带来 | matter falling onto the Sun; radiation absorbed from outside · 落到太阳上的物质；从外面吸收的辐射 | a certain bound showing the required infall or incoming radiation does not happen · 一个确定的界限，表明所需的下落或入射辐射不存在 |
| C4 nuclear (A) · 核（A） | reactions among atomic nuclei of the Sun's own matter (K06 b) · 太阳自身物质中原子核之间的反应（K06 b） | — (the target) · ——（目标） |
| C5 residual · 残余 | anything not listed, including ionisation energy and processes unknown in the laboratory · 未列出的任何东西，包括电离能与实验室中未知的过程 | treated by a property: the energy per kilogram any remaining source must have supplied · 用性质处理：任何剩余来源每千克必须已经提供的能量 |

The status rule, also fixed before the data: A is *established by elimination* (certain) if C1, C2, C3 and C5 are all excluded; *established up to a residual* if C1–C3 are excluded and C5 is only characterised; otherwise *in resolution*, with the missing bound of each cell named. Why the list is complete: an energy source is either inside the Sun or outside it; inside, energy is stored in the arrangement of matter (bonds between atoms: C1; positions in the Sun's own gravity: C2; nuclei: C4), or as heat (C2), or in some form not listed (C5); outside, it arrives as matter (C3) or radiation (C3). The reviews asked "which cell is missing?" and found none.

状态规则也是在数据之前定的：若 C1、C2、C3、C5 都被排除，A 就*由排除法确立*（确定）；若 C1–C3 被排除而 C5 只被刻画，就*确立到一个残余*；否则*在解析之中*，并写明每格缺的是哪个界限。为什么清单是完整的：能源要么在太阳里，要么在太阳外；在里面，能量储存在物质的排列中（原子之间的键：C1；在太阳自身引力中的位置：C2；原子核：C4），或者是热（C2），或者是没有列出的某种形式（C5）；在外面，它以物质（C3）或辐射（C3）的形式到来。审稿问"缺了哪一格？"，没有找到。

## 10. Chemistry, infall, contraction · 化学、下落、收缩

**Chemistry (C1).** A body of mass M can release at most ε<sub>chem</sub> M by chemistry; spending it at a power of at least L, it lasts at most ε<sub>chem</sub> M / L (`store_lifetime`, Lean). We need M in kilograms. Z12 measured GM, and M = GM / G with the laboratory G gives at most 2.12569 × 10³⁰ kg, if that G holds for the Sun. In numbers, with the lowest power:

**化学（C1）。** 质量为 M 的物体通过化学至多能释放 ε<sub>chem</sub> M；以至少 L 的功率消耗，它至多维持 ε<sub>chem</sub> M / L（`store_lifetime`，Lean）。我们需要以千克计的 M。Z12 测得的是 GM，用实验室的 G 得到 M = GM / G 至多 2.12569 × 10³⁰ kg，前提是那个 G 对太阳成立。用数字，取最低的功率：

t<sub>chem</sub> ≤ 10⁹ J/kg × 2.12569 × 10³⁰ kg / 3.0205 × 10²⁶ W = 7.038 × 10¹² s = 223 010 years.

With hydrogen's own bond, 2.14 × 10⁸ J/kg, it would be 47 800 years. The entry is a disjunction with four branches, each the failure of something it needs:

若用氢自身的键能 2.14 × 10⁸ J/kg，会是 47 800 年。条目是有四个分支的析取式，每个分支是它所需要的某样东西不成立：

> **`z14.chemical_limit` (certain).** Chemistry among neutral atoms could keep the Sun shining at 3.02 × 10²⁶ W for at most 224 000 years, or the laboratory G does not hold for the Sun (its mass exceeds 2.12569 × 10³⁰ kg), or the Sun's total power is below 3.02 × 10²⁶ W, or the Earth's orbit at the epochs used was not the one Z12 measured.
>
> **`z14.chemical_limit`（确定）。** 中性原子之间的化学反应至多能让太阳以 3.02 × 10²⁶ W 发光 224 000 年，或者实验室的 G 对太阳不成立（它的质量超过 2.12569 × 10³⁰ kg），或者太阳的总功率低于 3.02 × 10²⁶ W，或者所用年代地球的轨道不是 Z12 测得的那一条。

**Infall (C3).** A kilogram falling from rest far away onto the visible surface gains GM (1/R − 1/r) ≤ GM/R of kinetic energy (`infall_release_le`), and if it stops there, no more than that can become light. To supply L, at least L R / GM kilograms must arrive each second (`infall_rate`). This needs no G at all, only GM. Matter that arrives already moving brings its own kinetic energy too, and matter that sinks below the visible surface releases more on the way down, so the entry is stated for the plain case, and only for that:

**下落（C3）。** 一千克物质从远处静止落到可见表面，获得的动能为 GM (1/R − 1/r) ≤ GM/R（`infall_release_le`），如果它停在那里，能变成光的不会更多。为了供应 L，每秒至少要落下 L R / GM 千克（`infall_rate`）。这完全不需要 G，只需要 GM。到来时已经在运动的物质还带着自己的动能，沉到可见表面以下的物质在下沉途中释放得更多，所以条目只针对最简单的情形陈述：

ṁ ≥ 3.0205 × 10²⁶ × 6.2014 × 10⁸ / 1.418589 × 10²⁰ = 1.32 × 10¹⁵ kg s⁻¹, about 4.2 × 10²² kg a year.

> **`z14.infall_rate` (certain).** If matter falling from rest far away and stopping at the visible surface supplied the Sun's power, at least 1.32 × 10¹⁵ kg would have to fall onto it every second (4.16 × 10²² kg a year), or the Sun's total power is below 3.02 × 10²⁶ W, or the Earth's orbit at the epochs used was not the one Z12 measured.
>
> **`z14.infall_rate`（确定）。** 如果从远处静止落下、停在可见表面的物质供应太阳的功率，每秒至少要有 1.32 × 10¹⁵ kg 落到它上面（每年 4.16 × 10²² kg），或者太阳的总功率低于 3.02 × 10²⁶ W，或者所用年代地球的轨道不是 Z12 测得的那一条。

That is a lot: with the laboratory G, the mass of the Earth every 140 years. But "a lot" is not "excluded". To exclude it we would need a certain bound on how much matter falls on the Sun, and nothing in the series yet measures that. (The planets' orbits, which would be disturbed by a growing Sun, are the obvious place to look; Z12 did not ask that question.) The other half of C3, radiation absorbed from outside, is open for the same reason: nothing in the series yet measures how much light falls on the Sun.

这很多：用实验室的 G，相当于每 140 年落下一个地球的质量。但"很多"不等于"被排除"。要排除它，我们需要一个关于落到太阳上的物质有多少的确定界限，而本系列还没有测量这个。（太阳变重会扰动行星的轨道，那是显然该去看的地方；Z12 没有问这个问题。）C3 的另一半，从外面吸收的辐射，出于同样的原因也开着：本系列还没有测量有多少光落到太阳上。

**Contraction (C2).** Here the answer is sharper: without a model of the interior, contraction has no upper bound. A shell of mass m falling from radius R onto a core of mass M − m at radius r releases G(M − m) m (1/r − 1/R), and for any bound B some r between 0 and R releases more than B (`contraction_unbounded`, Lean). Nothing measured so far forbids the Sun from having a small, dense core. So C2 cannot be excluded until the interior is known (`H`). For comparison only, if the Sun were a standard polytrope of index 3 (a model of a star's interior; `H`), contraction would release at most 0.75 GM/R per kilogram, i.e. 0.75 × 1.418589 × 10²⁰ / 6.2014 × 10⁸ = 1.72 × 10¹¹ J/kg, enough for 38 million years at the present power. That number appears only in the frontier entry of section 11.

**收缩（C2）。** 这里的答案更尖锐：没有内部模型，收缩没有上限。质量为 m 的壳层从半径 R 落到半径 r 处质量为 M − m 的核心上，释放 G(M − m) m (1/r − 1/R)，对任何界限 B，0 与 R 之间总有某个 r 释放得比 B 多（`contraction_unbounded`，Lean）。到目前为止测得的东西都不禁止太阳有一个小而致密的核心。所以在知道内部之前，C2 无法排除（`H`）。只作对比：如果太阳是指数为 3 的标准多方球（一种恒星内部模型；`H`），收缩每千克至多释放 0.75 GM/R，即 0.75 × 1.418589 × 10²⁰ / 6.2014 × 10⁸ = 1.72 × 10¹¹ J/kg，以现在的功率够用 3800 万年。这个数只出现在第 11 节的边界条目中。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z14/4-energy.svg" width="720" alt="Joules per kilogram from chemistry, contraction, infall and fusion on a log scale, with the energy needed since the oldest solids reached only by fusion"></p>

**Figure 4** Joules per kilogram on a log scale: what each candidate can give, and (dashed) what the Sun has needed since the oldest solids formed, a frontier number (section 11). Chemistry falls short by a factor of at least 20 000, contraction in the standard model by 118; fusion has 30 times more than needed. The figure does not exclude anything: every bar except fusion's stands for a cell that is not excluded.

**图 4** 对数刻度上的每千克焦耳数：每个候选能给多少，以及（虚线）自最老的固体形成以来太阳需要了多少，这是一个边界之外的数（第 11 节）。化学至少差 20 000 倍，标准模型下的收缩差 118 倍；聚变比所需的多 30 倍。这幅图没有排除任何东西：除聚变外的每一条，都代表一个没被排除的格子。

<!-- data: energy -->
**Data · 数据.** [`energy_sources`](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/viewer/energy_sources/train) (5 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/resolve/main/data/energy_sources.csv)): `cell`, `mechanism`, `per_kg_j`, `lifetime_yr`, `share_of_needed`, `status`, `why_not_excluded`; [`sun_quantities`](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/viewer/sun_quantities/train) (14 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/resolve/main/data/sun_quantities.csv)): `symbol`, `lo`, `hi`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Chemistry: 10⁹ J/kg × 2.12569 × 10³⁰ kg / 3.0205 × 10²⁶ W = 7.038 × 10¹² s = 223 010 years; stated as at most 224 000 years (row `t_chem`, first row of `energy_sources`).<br>化学：10⁹ J/kg × 2.12569 × 10³⁰ kg / 3.0205 × 10²⁶ W = 7.038 × 10¹² s = 223 010 年；陈述为至多 224 000 年（`t_chem` 行，`energy_sources` 第一行）。
2. Infall: L<sub>lo</sub> R<sub>lo</sub> / GM<sub>hi</sub> = 3.0205 × 10²⁶ × 6.2014 × 10⁸ / 1.418589 × 10²⁰ = 1.32 × 10¹⁵ kg s⁻¹ (row `ṁ`), for matter falling from rest and stopping at the visible surface.<br>下落：L<sub>lo</sub> R<sub>lo</sub> / GM<sub>hi</sub> = 3.0205 × 10²⁶ × 6.2014 × 10⁸ / 1.418589 × 10²⁰ = 1.32 × 10¹⁵ kg s⁻¹（`ṁ` 行），对从静止落下、停在可见表面的物质。
3. Needed per kilogram since the oldest solids: L<sub>lo</sub> × 4519.1 Myr / M<sub>hi</sub> = 2.02 × 10¹³ J/kg (row `e`); only fusion's `share_of_needed` exceeds 1.<br>自最老的固体以来每千克所需：L<sub>lo</sub> × 4519.1 Myr / M<sub>hi</sub> = 2.02 × 10¹³ J/kg（`e` 行）；只有聚变的 `share_of_needed` 超过 1。

*Explore · 探索*

- Read `why_not_excluded` for C1. Which single certain measurement would exclude chemistry?<br>读 C1 的 `why_not_excluded`。哪一个确定的测量能排除化学能？
- Change the polytrope index from 3 to 1.5 (`--set polytrope_n=1.5`): how does contraction's lifetime change?<br>把多方指数从 3 改成 1.5（`--set polytrope_n=1.5`）：收缩能维持的时间怎样变？

</details>
<!-- /data -->

## 11. What the Sun has needed, and where the elimination stands · 太阳需要了多少，排除法走到了哪里

**The residual, by a property.** Whatever powers the Sun has supplied, per kilogram of the Sun, at least the energy it has emitted divided by its mass. If it has shone at no less than L<sub>iso,lo</sub> for at least as long as Erg Chech 002 has existed (4519.1 Myr; Z13's bound, tied to the Sun's age only beyond the frontier, `E`), in every direction (`H`), with the mass from the laboratory G (`E`):

**残余格，用性质处理。** 给太阳供能的东西，每千克太阳质量至少已经提供了它发出的能量除以它的质量。如果它以不少于 L<sub>iso,lo</sub> 的功率、在每个方向上（`H`）至少发光了 Erg Chech 002 存在的那么久（4519.1 Myr；Z13 的下限，只在边界之外与太阳的年龄联系起来，`E`），质量取自实验室的 G（`E`）：

e ≥ 3.0205 × 10²⁶ W × 4519.1 Myr / 2.12569 × 10³⁰ kg = 2.03 × 10¹³ J/kg, stated as at least 2.02 × 10¹³.

> **`z14.specific_energy` (frontier).** Whatever powers the Sun has released at least 2.02 × 10¹³ J per kg of its mass, at least 20 264 times what chemistry can and 118 times what contraction of a polytrope of index 3 can, and at least 3.1 % of what fusing all of it from hydrogen into helium would release.
>
> **`z14.specific_energy`（边界）。** 给太阳供能的东西每千克太阳质量至少已经释放了 2.02 × 10¹³ J，至少是化学能的 20 264 倍、指数为 3 的多方球收缩所能释放的 118 倍，至少是把它全部由氢聚变为氦所能释放的 3.1 %。

Read this the way the textbooks do and it decides the question: only nuclear energy suffices. Read it the way this series must and it rests on three assumptions: the Sun's age, its mass in kilograms, and isotropy. The first two are also the reasons chemistry and contraction stay open.

像教科书那样读，它就解决了问题：只有核能够用。按本系列必须的方式读，它建立在三个假设上：太阳的年龄、以千克计的质量与各向同性。前两个也正是化学与收缩两格还开着的原因。

**Where the elimination stands.**

**排除法走到了哪里。**

- **C1 chemical: not excluded.** It needs the mass in kilograms, which rests on the laboratory G applied to the Sun (`E`, `z12.sun_mass`), and a certain record of the Sun's power longer than 224 000 years. The certain record is 23.8 years, 10⁴ times too short. Exploration X2 (section 14) asks whether a longer record exists.
  **C1 化学：未排除。** 它需要以千克计的质量，而这要把实验室的 G 用到太阳上（`E`，`z12.sun_mass`），还需要一份比 224 000 年更长的确定的太阳功率记录。确定的记录是 23.8 年，短了 10⁴ 倍。探索 X2（第 14 节）问有没有更长的记录。
- **C2 gravitational and stored heat: not excluded.** Without the interior (`H`) its yield has no upper bound; with a structure assumed it would still need the Sun's age (`E`).
  **C2 引力与储存的热：未排除。** 没有内部（`H`），它的产出没有上限；假定了结构，也还需要太阳的年龄（`E`）。
- **C3 brought from outside: not excluded.** At least 1.32 × 10¹⁵ kg s⁻¹ would have to fall in, and no certain entry bounds that.
  **C3 从外面带来：未排除。** 每秒至少要落进 1.32 × 10¹⁵ kg，没有确定条目给这个设限。
- **C5 residual: characterised only beyond the frontier,** by `z14.specific_energy`.
  **C5 残余：只在边界之外被** `z14.specific_energy` **刻画。**

> **`z14.energy_source` (in resolution, method v1).** Target: the Sun's emission is powered by nuclear reactions in its own matter. C1, C2 and C3 are not excluded; C5 is characterised only by a frontier entry. Status: in resolution.
>
> **`z14.energy_source`（解析中，方法 v1）。** 目标：太阳的辐射由它自身物质中的核反应供能。C1、C2、C3 未排除；C5 只被一个边界条目刻画。状态：解析中。

This is not a failure of the method. It is the method reporting honestly what the measurements so far can carry. The three things that would move the target forward are named: a certain mass (a test of G at astronomical scale, or a measurement of the Sun's mass that does not go through G), a certain long record of the Sun's power, and a certain look at the interior. The last is where the neutrinos of section 13 come in.

这不是方法的失败。这是方法如实报告到目前为止的测量能承载什么。能使目标向前推进的三样东西都点了名：一个确定的质量（在天文尺度上检验 G，或者不经过 G 测量太阳的质量）、一份确定的长期太阳功率记录，以及对内部的一次确定的观察。最后一样，正是第 13 节中微子出场的地方。

## 12. What we now know, and what we do not · 我们现在知道什么，还不知道什么

Certain, from two spacecraft radiometers, three cited measurements of the disc, Z12's distance, orbit and GM, and laboratory laws (each of the first five unless the Earth's orbit then was not Z12's):

由两台航天器辐射计、三个引用的日面测量、Z12 的距离、轨道与 GM，以及实验室定律，确定的有（前五条都附带"除非当时地球的轨道不是 Z12 的"）：

- on every one of 8036 days in 23.8 years, the irradiance at the Earth's mean distance lay between 1349.3 and 1371.0 W m⁻²;
  23.8 年中 8036 天的每一天，地球平均距离处的辐照度都在 1349.3 与 1371.0 W m⁻² 之间；
- the disc's angular radius is 958.41–960.44″ (cited);
  日面的角半径为 958.41–960.44″（引用）；
- part of the Sun is hotter than anything the laboratory has tested Planck's law on, or not all its light is thermal;
  太阳的一部分比实验室检验普朗克定律所用的任何东西都热，或者它的光并不都是热辐射；
- its visible radius is 620 100–712 300 km, and its isotropic-equivalent power 3.02–4.04 × 10²⁶ W;
  它的可见半径为 620 100–712 300 km，各向同性等效功率为 3.02–4.04 × 10²⁶ W；
- chemistry could supply that power for at most 224 000 years, and infall from rest would need at least 1.32 × 10¹⁵ kg s⁻¹, each with its other escape clauses.
  化学至多能供应这个功率 224 000 年，从静止下落每秒至少需要 1.32 × 10¹⁵ kg，各带各的其他出口。

Not known from this chapter: the Sun's temperature as a number (5755–5785 K, beyond the frontier: Planck's law above its tested domain); its total power (isotropy); what powers it (in resolution: no cell excluded); how long it has shone.

本章不知道的：作为一个数的太阳温度（5755–5785 K，在边界之外：普朗克定律用在其检验范围之上）；它的总功率（各向同性）；什么给它供能（解析中：没有一格被排除）；它发光了多久。

## 13. Dialogue with research · 与研究的对话

**D1 · The radio radius (Marongiu et al. 2024). Verdict: extended.** Marongiu and colleagues mapped the Sun at 18–26 GHz (wavelengths around 1.3 cm) with the Medicina and Sardinia radio telescopes from 2018 to 2023, and found its radius at 1 AU between 959″ and 994″, depending on frequency, on the phase of the activity cycle and on how the edge is defined (half power or inflection; mean, equatorial or polar). Their range reaches above our interval for the visible limb, 958.41–960.44″: at 1.3 cm the Sun's edge is where the hot, thin layers above the visible surface become transparent to radio waves, up to 25 000 km higher. Their lowest value lies inside our interval. The comparison extends our entry to a quantity it does not cover; it does not test it.

**D1 · 射电半径（Marongiu 等 2024）。结论：扩展。** Marongiu 等在 2018 到 2023 年间用 Medicina 与撒丁岛射电望远镜在 18–26 GHz（波长约 1.3 cm）对太阳成图，发现它在 1 AU 处的半径在 959″ 与 994″ 之间，随频率、活动周期的相位以及边缘的定义（半功率或拐点；平均、赤道或极区）而变。他们的范围高出我们对可见边缘的区间 958.41–960.44″：在 1.3 cm 波长，太阳的边缘在可见表面之上那些又热又稀的层对射电波变得透明的地方，最高可达 25 000 km。他们的最低值在我们的区间之内。这一对照把我们的条目扩展到它不涉及的量上；它没有检验这个条目。

**D2 · The Sun's power from its neutrinos (Gonzalez-Garcia et al. 2024). Verdict: beyond the frontier.** Nuclear reactions in the Sun's core, if that is what powers it, send out neutrinos, particles that cross the Sun and the Earth almost without interacting. Each chain of reactions that turns four protons into helium emits a known number of neutrinos per unit of energy released. Gonzalez-Garcia and colleagues fit all the measured solar neutrino fluxes, including Borexino's final results, without assuming the photon luminosity, and find that the power the neutrinos imply is 1.038 (+0.069, −0.060) times the power measured in light. With their photon value, 8.4984 × 10¹¹ MeV cm⁻² s⁻¹ = 1361.6 W m⁻² at 1 AU, the neutrino-implied irradiance at 5σ is 1005–1883 W m⁻², and it overlaps our certain 1349.3–1371.0. Their photon value lies inside our interval.

**D2 · 由中微子得出的太阳功率（Gonzalez-Garcia 等 2024）。结论：在边界之外。** 太阳核心的核反应（如果是它在供能）会发出中微子，这种粒子几乎不发生作用地穿过太阳与地球。把四个质子变成氦的每条反应链，每释放一单位能量发出的中微子数是已知的。Gonzalez-Garcia 等拟合了所有测得的太阳中微子通量，包括 Borexino 的最终结果，不假定光子光度，得到中微子所意味的功率是光中测得功率的 1.038（+0.069，−0.060）倍。用他们的光子值 8.4984 × 10¹¹ MeV cm⁻² s⁻¹ = 1 AU 处 1361.6 W m⁻²，中微子所意味的辐照度在 5σ 下为 1005–1883 W m⁻²，与我们确定的 1349.3–1371.0 重叠。他们的光子值在我们的区间之内。

This is the closest thing to a direct look at what powers the Sun: the energy now leaving the surface as light was released inside long ago (how long ago depends on a model of the interior), but neutrinos come straight from the core in about two seconds and say that nuclear reactions are happening there now, at the rate the light requires. It stays beyond the frontier for this series because reading neutrinos as power needs weak-interaction physics and a model of the reaction network, neither of which is a knowledge block here. It is also exactly the "certain look at the interior" section 11 names; a future block on neutrino detection would be the way to move C2 and the target.

这是最接近于直接看到什么在给太阳供能的东西：现在以光的形式离开表面的能量，是很久以前在内部释放的（多久以前取决于内部模型），而中微子约两秒就直接从核心出来，说明那里现在正在进行核反应，速率正是光所要求的。它在本系列中停在边界之外，因为把中微子读成功率需要弱相互作用物理与反应网络的模型，这两样在这里都不是知识块。它也正是第 11 节所说的"对内部的一次确定的观察"；将来关于中微子探测的知识块，会是推动 C2 与目标的途径。

## 14. Exploration · 探索

**X1 · Is the Sun as bright from its north as from its south?** Over a year the Earth swings from 7.25° south of the Sun's equator (early March) to 7.25° north (early September), so it sees the Sun from slightly different latitudes. If the Sun were brighter towards one pole, the irradiance at 1 AU would rise and fall with the Earth's heliographic latitude B₀. We remove the slow changes of the activity cycle with a running median over 81 days (three solar rotations) and fit what remains against sin B₀ and sin²B₀, for each instrument. B₀ comes from the orientation of the solar equator, an `H` input, which is why this is an exploration and not a ledger entry. Daily residuals stay correlated for about five days (measured from their autocorrelation, as the solar activity on the visible side changes), so the fitted σ are multiplied by √5; this step was added at the run, not registered, and only widens the result.

**X1 · 从太阳的北边看和从南边看一样亮吗？** 一年中地球从太阳赤道以南 7.25°（三月初）摆到以北 7.25°（九月初），所以它从略有不同的纬度看太阳。如果太阳朝一个极更亮，1 AU 处的辐照度就会随地球的日面纬度 B₀ 起落。我们用 81 天（三个太阳自转周期）的滑动中位数去掉活动周期的慢变化，对每台仪器把剩下的部分对 sin B₀ 与 sin²B₀ 拟合。B₀ 来自太阳赤道的取向，是 `H` 输入，所以这是探索而不是账本条目。逐日残差在约五天内保持相关（由残差的自相关测得，随可见一面太阳活动的变化），所以拟合的 σ 乘以 √5；这一步是运行时加的，不在预注册中，只会使结果变宽。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z14/5-isotropy.svg" width="720" alt="Binned residual irradiance against sine of B0 for SORCE and TSIS-1; both slopes consistent with zero"></p>

**Figure 5** Irradiance minus its running median, in bins of sin B₀, with the fitted curves. SORCE: b₁ = −0.12 ± 0.09 W m⁻²; TSIS-1: b₁ = +0.01 ± 0.14 W m⁻². Neither departs from zero by more than 1.4σ.

**图 5** 辐照度减去滑动中位数，按 sin B₀ 分箱，附拟合曲线。SORCE：b₁ = −0.12 ± 0.09 W m⁻²；TSIS-1：b₁ = +0.01 ± 0.14 W m⁻²。两者偏离零都不超过 1.4σ。

At 5σ the difference between the Sun seen from 7.25° north and from 7.25° south is at most 0.14 W m⁻² (SORCE) and 0.18 W m⁻² (TSIS-1), about one part in 10⁴. Within that band of latitudes the Sun shines alike to that precision. What X1 cannot see: latitudes beyond ±7.25°, where the poles are, and any instrumental yearly cycle with the same phase. Isotropy stays an `H`.

在 5σ 下，从北纬 7.25° 与南纬 7.25° 看太阳的差至多 0.14 W m⁻²（SORCE）与 0.18 W m⁻²（TSIS-1），约万分之一。在这条纬度带内，太阳到这个精度是一样亮的。X1 看不到的：±7.25° 以外的纬度，也就是两极所在之处，以及相位相同的仪器年周期。各向同性仍是 `H`。

<!-- data: isotropy -->
**Data · 数据.** [`tsi_daily`](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/viewer/tsi_daily/train) (8680 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun/resolve/main/data/tsi_daily.csv)): `jd`, `instrument`, `tsi_1au_wm2`, `sin_b0`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. For each `instrument`, subtract from `tsi_1au_wm2` its running median over ±40 days, then fit a + b₁ `sin_b0` + b₂ `sin_b0`²: SORCE b₁ = −0.12 ± 0.09, TSIS-1 b₁ = 0.01 ± 0.14 W m⁻² (σ inflated by √5 for the day-to-day correlation).<br>对每台 `instrument`，从 `tsi_1au_wm2` 中减去 ±40 天的滑动中位数，再拟合 a + b₁ `sin_b0` + b₂ `sin_b0`²：SORCE b₁ = −0.12 ± 0.09，TSIS-1 b₁ = 0.01 ± 0.14 W m⁻²（σ 按逐日相关乘以 √5）。
2. At 5σ the north–south difference over B₀ = ±7.25° is at most 0.14 (SORCE) and 0.18 (TSIS-1) W m⁻², about 10⁻⁴ of the irradiance.<br>在 5σ 下，B₀ = ±7.25° 范围内的南北差至多 0.14（SORCE）与 0.18（TSIS-1）W m⁻²，约为辐照度的 10⁻⁴。

*Explore · 探索*

- Use a 27-day window instead of 81 days. Does the solar rotation leak into b₁?<br>用 27 天的窗口代替 81 天。太阳自转会漏进 b₁ 吗？
- Why can this test say nothing about the directions far from the ecliptic, and what would?<br>为什么这个检验对远离黄道的方向什么也说不了？什么能说？

</details>
<!-- /data -->

**X2 · How long would the records have to be?** C1 needs a certain record of the Sun's power longer than 224 000 years. The candidates, set against that number:

**X2 · 记录要多长？** C1 需要一份比 224 000 年更长的确定的太阳功率记录。各候选与这个数相比：

| Record · 记录 | Years · 年 | Fraction of 224 000 yr · 占 224 000 年 | What it would still need · 还需要什么 |
|---|---|---|---|
| spacecraft radiometers (this chapter) · 航天器辐射计（本章） | 23.8 | 1.1 × 10⁻⁴ | nothing, while it lasts · 在其期间什么都不需要 |
| ground-based pyrheliometry, Smithsonian, 1902–1962 (cited) · 地面日射测量，史密森学会（引用） | 60 | 2.7 × 10⁻⁴ | its absolute scale (about 1 % from the spacecraft's); bridged across 1962–2003 to the spacecraft it would span 124 years · 其绝对刻度（与航天器的相差约 1 %）；跨过 1962–2003 衔接到航天器，也只有 124 年 |
| tree rings, continuous yearly chronology (cited) · 树轮，连续的逐年年表（引用） | about 12 000 · 约 12 000 | 0.054 | how much sunlight reached the trees: the Earth's distance then (`E`) and the air's transparency (`H`) · 到达树木的阳光有多少：当时地球的距离（`E`）与大气的透明度（`H`） |

Even the longest continuous record of anything that grows by sunlight covers 5 % of the chemical lifetime, and it measures growth, not watts. Z13's crystals are older than 4 billion years, but they record crystals forming, not the Sun shining. Against the 38 million years of contraction in the standard model the gap is wider still. No record now in hand can exclude C1 directly; the way forward is the mass and the interior (section 11).

即便任何靠阳光生长的东西的最长连续记录，也只覆盖化学寿命的 5 %，而且它测的是生长，不是瓦特。Z13 的晶体比 40 亿年还老，但它们记录的是晶体形成，不是太阳发光。与标准模型下收缩的 3800 万年相比，差距更大。现有的记录没有一份能直接排除 C1；前进的路是质量与内部（第 11 节）。

**Try it yourself.** The [interactive page](https://sudoghut.github.io/astrolab/studies/017-z14-the-sun/web/) lets you move F, α, the top of the tested domain and the energy store per kilogram, and see which conclusions survive. Or ask a coding agent to run `python -m astrolab explore 017 --tag <topic> --set t_lab=3021` (what if the tungsten–carbon point counted as tested?) or `--set polytrope_n=1.5`.

**自己试试。** [交互网页](https://sudoghut.github.io/astrolab/studies/017-z14-the-sun/web/) 让你移动 F、α、检验范围的上端与每千克储能，看哪些结论还成立。或者请编程智能体运行 `python -m astrolab explore 017 --tag <主题> --set t_lab=3021`（如果钨–碳点算作检验过呢？）或 `--set polytrope_n=1.5`。

## 15. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

Kinds of input: **M** mathematics, **O** observation, **L** a laboratory law (K05, K06, and K03 for G), **DER** a certain entry of the ledger, **E** extrapolation, **H** hypothesis. Each certain entry has a Lean 4 module that checks its logical structure, that every premise is needed, and that no E or H premise is. Where an assumption is needed but not earned (the Earth's orbit in other years; the laboratory G for the Sun; isotropy; thermal emission), it appears as a disjunct of the conclusion, "or … fails". The numbers are bound to `results/lean.json` and checked by the tests.

输入的类别：**M** 数学，**O** 观测，**L** 实验室定律（K05、K06，以及 G 用的 K03），**DER** 账本中的确定条目，**E** 外推，**H** 假设。每个确定条目都有一个 Lean 4 模块，检查它的逻辑结构、每个前提都是必需的，以及不需要任何 E 或 H 前提。需要但没有挣得的假设（其他年份地球的轨道；实验室的 G 对太阳成立；各向同性；热辐射），作为结论的析取支出现："……或者……不成立"。数值绑定到 `results/lean.json`，由测试核对。

| Entry · 条目 | Kind · 种类 | Section · 章节 | Lean |
|---|---|---|---|
| `z14.tsi` | certain · 确定 (O, DER, M) | 3, 5 | [Tsi.lean](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/ledger/Tsi.lean) |
| `z14.angular_radius` | certain · 确定 (O, M; cited) | 3 | [AngularRadius.lean](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/ledger/AngularRadius.lean) |
| `z14.hotter_than_lab` | certain · 确定 (DER, L, M) | 6 | [HotterThanLab.lean](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/ledger/HotterThanLab.lean) |
| `z14.brightness_temperature` | inference frontier · 推理边界 (DER, L; E) | 6 | — |
| `z14.radius` | certain · 确定 (DER, M) | 7 | [Radius.lean](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/ledger/Radius.lean) |
| `z14.luminosity_iso` | certain · 确定 (DER, L, M) | 8 | [LuminosityIso.lean](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/ledger/LuminosityIso.lean) |
| `z14.luminosity` | inference frontier · 推理边界 (DER; H) | 8 | — |
| `z14.chemical_limit` | certain · 确定 (DER, L, M) | 10 | [ChemicalLimit.lean](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/ledger/ChemicalLimit.lean) |
| `z14.infall_rate` | certain · 确定 (DER, M; from rest) | 10 | [InfallRate.lean](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/ledger/InfallRate.lean) |
| `z14.energy_source` | in resolution · 解析中 (eliminate, v1) | 11 | — |
| `z14.specific_energy` | inference frontier · 推理边界 (DER, L; E, H) | 11 | — |
| `z14.dlg_radio_radius` | dialogue: extended · 对话：扩展 | 13 | — |
| `z14.dlg_neutrino_luminosity` | dialogue: beyond the frontier · 对话：在边界之外 | 13 | — |

### 15.1 The argument spine in Lean · Lean 中的论证主线

The ledger modules above check each entry's premises and their kinds. The chain of sections 6, 10 and 11 is also written out in [`spine/Spine/Z14.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z14.lean), in Lean 4 with its mathematics library, Mathlib, as for Z11–Z13. The interval arithmetic of `run.py` is not redone in Lean: its results enter as named hypotheses, and the test (`tests/test_spine.py`) checks that the formulas Lean reasons about are the ones `run.py` computes with and that the measured gap holds for the study's numbers.

上面的账本模块检查每个条目的前提及其类别。第 6、10、11 节的推理链还写在 [`spine/Spine/Z14.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z14.lean) 中，用 Lean 4 及其数学库 Mathlib，与 Z11–Z13 一样。`run.py` 的区间算术不在 Lean 中重做：它的结果作为有名字的假设进入；测试（`tests/test_spine.py`）核对 Lean 所推理的公式就是 `run.py` 计算时用的公式，并核对测得的差距对研究的数值成立。

**Proved in Lean.** The disc integral ∫₀^α 2π sin θ cos θ dθ = π sin²α (`disc_integral`). If the flux is at most I<sub>max</sub> π sin²α, the brightest part sends at least the mean F/(π sin²α) (`mean_le_max`). The measured lower ends of F and the upper end of sin α bound that mean from below, with no distance in it (`mean_lower`). An emitter that sends more than a thermal emitter at T<sub>lab</sub> can, and is itself thermal at T, has T > T<sub>lab</sub> (`hotter`). A store of at most ε M spent at a power of at least L<sub>lo</sub> lasts at most ε M / L<sub>lo</sub> (`store_lifetime`). Infall from any r ≥ R releases at most GM/R per kilogram (`infall_release_le`), so a power L fed by infall needs at least L R / GM kilograms per second (`infall_rate`). Without a structure, contraction releases more than any bound (`contraction_unbounded`). The final theorem `sun` chains `mean_le_max`, `mean_lower` and `hotter` for the temperature, `store_lifetime` for chemistry and `infall_rate` for infall; it takes the disc bound (`hdisc`) and the infall release (`hfeed`) as hypotheses, which `disc_integral` and `infall_release_le` justify outside it.

**在 Lean 中证明了的。** 圆面积分 ∫₀^α 2π sin θ cos θ dθ = π sin²α（`disc_integral`）。若通量至多为 I<sub>max</sub> π sin²α，最亮的部分至少发出平均值 F/(π sin²α)（`mean_le_max`）。测得的 F 的下端与 sin α 的上端从下方界定这个平均值，其中没有距离（`mean_lower`）。一个发射体发出的比 T<sub>lab</sub> 的热发射体能发出的更多，而它本身是温度为 T 的热发射体，则 T > T<sub>lab</sub>（`hotter`）。至多 ε M 的储能，以至少 L<sub>lo</sub> 的功率消耗，至多维持 ε M / L<sub>lo</sub>（`store_lifetime`）。从任何 r ≥ R 下落，每千克至多释放 GM/R（`infall_release_le`），所以由下落供应的功率 L 每秒至少需要 L R / GM 千克（`infall_rate`）。没有结构时，收缩释放的能量超过任何界限（`contraction_unbounded`）。最终定理 `sun` 用 `mean_le_max`、`mean_lower` 与 `hotter` 得到温度，用 `store_lifetime` 得到化学，用 `infall_rate` 得到下落；圆面界限（`hdisc`）与下落释放（`hfeed`）作为假设进入，在它之外由 `disc_integral` 与 `infall_release_le` 说明。

**What the final theorem still needs.** `sun` has these hypotheses, and no others:
- `F`, `Flo`, `α`, `shi`, `Imax`, `σ`, `T`, `Tlab`, `ε`, `M`, `Mhi`, `L`, `Llo`, `E`, `t`, `GM`, `GMhi`, `R`, `Rlo`, `mdot`: the quantities of sections 6–10 and their measured ends.
- `hpos`: the signs (Flo, sin α, σ, L<sub>lo</sub>, GM, R<sub>lo</sub> positive; T, ε, t not negative).
- `hF`, `hshi`: F ≥ F<sub>lo</sub> and sin α ≤ shi (DER `z14.tsi`, `z14.angular_radius`).
- `hL`, `hR`: L ≥ L<sub>lo</sub> and R ≥ R<sub>lo</sub> (DER `z14.luminosity_iso`, `z14.radius`; L as the total power is where isotropy enters).
- `hGM`: GM ≤ GM<sub>hi</sub> (DER `z12.sun_gm`).
- `hM`: M ≤ M<sub>hi</sub>, the mass from the laboratory G; only the second conclusion uses it.
- `hdisc`: the flux is at most I<sub>max</sub> π sin²α (the geometry of section 6).
- `hthermal`: the brightest layer is a thermal emitter at T (the escape clause of `z14.hotter_than_lab`).
- `hgap`: the measured mean intensity exceeds σT<sub>lab</sub>⁴/π (a number in the results).
- `hstore`: the energy spent in time t came from a store of at most ε M (K06 a).
- `hfeed`: the power is fed by infall releasing at most GM/R per kilogram (matter from rest, stopping at the surface).

Then T > T<sub>lab</sub>, a chemical store lasts at most ε M<sub>hi</sub> / L<sub>lo</sub>, and infall needs at least L<sub>lo</sub> R<sub>lo</sub> / GM<sub>hi</sub> kilograms per second. No hypothesis gives a lifetime or a rate; 224 000 years and 1.32 × 10¹⁵ kg s⁻¹ come from evaluating these formulas at the study's numbers, which the ledger modules check. T<sub>lab</sub> = 933.473 K is an input, the top of K05's tested domain.

**最终定理还需要什么。** `sun` 有下面这些假设，没有别的：
- `F`、`Flo`、`α`、`shi`、`Imax`、`σ`、`T`、`Tlab`、`ε`、`M`、`Mhi`、`L`、`Llo`、`E`、`t`、`GM`、`GMhi`、`R`、`Rlo`、`mdot`：第 6–10 节的量及其测得的端点。
- `hpos`：符号（Flo、sin α、σ、L<sub>lo</sub>、GM、R<sub>lo</sub> 为正；T、ε、t 不为负）。
- `hF`、`hshi`：F ≥ F<sub>lo</sub>，sin α ≤ shi（DER `z14.tsi`、`z14.angular_radius`）。
- `hL`、`hR`：L ≥ L<sub>lo</sub>，R ≥ R<sub>lo</sub>（DER `z14.luminosity_iso`、`z14.radius`；把 L 当作总功率，就是各向同性进入的地方）。
- `hGM`：GM ≤ GM<sub>hi</sub>（DER `z12.sun_gm`）。
- `hM`：M ≤ M<sub>hi</sub>，用实验室 G 得到的质量；只有第二个结论用到它。
- `hdisc`：通量至多为 I<sub>max</sub> π sin²α（第 6 节的几何）。
- `hthermal`：最亮的层是温度为 T 的热发射体（`z14.hotter_than_lab` 的出口）。
- `hgap`：测得的平均强度超过 σT<sub>lab</sub>⁴/π（结果中的一个数）。
- `hstore`：在时间 t 中消耗的能量来自至多 ε M 的储能（K06 a）。
- `hfeed`：功率由每千克至多释放 GM/R 的下落供应（从静止落下、停在表面的物质）。

于是 T > T<sub>lab</sub>，化学储能至多维持 ε M<sub>hi</sub> / L<sub>lo</sub>，下落每秒至少需要 L<sub>lo</sub> R<sub>lo</sub> / GM<sub>hi</sub> 千克。没有哪个假设给出寿命或速率；224 000 年与 1.32 × 10¹⁵ kg s⁻¹ 这些数，是在研究的数值上计算这些公式得到的，由账本模块核对。T<sub>lab</sub> = 933.473 K 是输入，即 K05 检验范围的上端。

## 16. The data of this chapter, open to explore · 本章的数据，公开供你探索

<!-- datasets:begin -->

The tables this chapter computed are published as an open dataset: **[oopus/astrolab-z14-the-sun](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun)**. Each can be previewed and downloaded there (Parquet and CSV), with the same description as below. The raw upstream files are not redistributed; the dataset's `provenance.csv` lists every request with its sha256.

本章算出的表公开为一个数据集：**[oopus/astrolab-z14-the-sun](https://huggingface.co/datasets/oopus/astrolab-z14-the-sun)**。每张表都可以在那里预览和下载（Parquet 与 CSV），说明与下面相同。上游原始文件不再分发；数据集中的 `provenance.csv` 列出每个请求及其 sha256。

### `tsi_daily` · Daily total solar irradiance at 1 au, SORCE TIM and TSIS-1 TIM, 2003–2026 · 1 au 处的逐日太阳总辐照度，SORCE TIM 与 TSIS-1 TIM，2003–2026

One row per valid day per instrument: the irradiance at the Earth's mean distance with its 1σ uncertainty, the day's interval at 5σ plus the 5.0 W m⁻² floor (and the reduction check), the value at the Earth's true distance, and sin B₀ (the Earth's heliographic latitude) for the isotropy exploration X1. The lowest lo_wm2 and highest hi_wm2 over all rows are the stated interval of z14.tsi. Figure 1 of the article. Used in sections 4, 5 and 14 (Figures 1 and 5); 8680 rows.

每台仪器每个有效日一行：地球平均距离处的辐照度及其 1σ 误差、该日在 5σ 加 5.0 W m⁻² 下限（及归算核查）时的区间、地球实际距离处的值，以及供各向同性探索 X1 用的 sin B₀（地球的日面纬度）。所有行中最小的 lo_wm2 与最大的 hi_wm2 就是 z14.tsi 陈述的区间。文章图 1。用于第 4、5、14 节（图 1、图 5）；共 8680 行。

**Source · 来源.** [SORCE TIM total solar irradiance, daily average, Level 3, version 20 (LASP LISIRD sorce_tsi_24hr_l3)](https://lasp.colorado.edu/lisird/data/sorce_tsi_24hr_l3); [TSIS-1 TIM total solar irradiance, daily average, Level 3, version 5 (LASP LISIRD tsis_tsi_24hr)](https://lasp.colorado.edu/lisird/data/tsis_tsi_24hr) · SORCE TIM 太阳总辐照度，日平均，3 级，第 20 版（LASP LISIRD sorce_tsi_24hr_l3）；TSIS-1 TIM 太阳总辐照度，日平均，3 级，第 5 版（LASP LISIRD tsis_tsi_24hr）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Read the LISIRD daily files (CSV through the LaTiS API: sorce_tsi_24hr_l3 and tsis_tsi_24hr). Keep a day if the irradiance at 1 au and its uncertainty are both present and positive (fill values −99 and 0 dropped); TSIS-1 days flagged provisional are kept out of the primary interval (none were present at the run). The uncertainty column is taken as 1σ.
2. What the instrument team already applied: the irradiance is reduced to 1 au with an ephemeris distance and corrected for the spacecraft's Doppler velocity (about 10⁻⁴, covered by the 5.0 W m⁻² floor). tsi_true_earth is their value at the Earth's actual distance; the ratio of the two columns gives their daily Earth–Sun distance, which the study checks against Z12's earned orbit (README 4.8): the largest difference, 1.76 × 10⁻⁴ in distance, widens every interval by 3.5 × 10⁻⁴.
3. lo_wm2 = (tsi_1au_wm2 − 5 u_1au_wm2 − 5.0)(1 − 3.5 × 10⁻⁴) and hi_wm2 = (tsi_1au_wm2 + 5 u_1au_wm2 + 5.0)(1 + 3.5 × 10⁻⁴) (README 4.3–4.4, 4.8). The floor covers the 4.6 W m⁻² offset between the TIM and the radiometers of the 1990s, traced to scattered light (Kopp & Lean 2011).
4. sin_b0: B₀ from the low-precision formula of Meeus (ch. 29) with the solar equator inclined 7.25° to the ecliptic; an input of the exploration only (H), not of any ledger entry.

<!-- -->

1. 读取 LISIRD 的逐日文件（经 LaTiS 接口取 CSV：sorce_tsi_24hr_l3 与 tsis_tsi_24hr）。1 au 处辐照度与其误差都存在且为正的日子保留（填充值 −99 与 0 去掉）；TSIS-1 标为暂定的日子不进入主区间（运行时没有这样的日子）。误差列按 1σ。
2. 仪器组已经做的处理：辐照度用历表距离归算到 1 au，并改正航天器的多普勒速度（约 10⁻⁴，由 5.0 W m⁻² 的下限覆盖）。tsi_true_earth 是他们给出的地球实际距离处的值；两列之比给出他们的逐日日地距离，本研究把它与 Z12 挣得的轨道比对（README 4.8）：最大差值为距离的 1.76 × 10⁻⁴，使每个区间加宽 3.5 × 10⁻⁴。
3. lo_wm2 = (tsi_1au_wm2 − 5 u_1au_wm2 − 5.0)(1 − 3.5 × 10⁻⁴)，hi_wm2 = (tsi_1au_wm2 + 5 u_1au_wm2 + 5.0)(1 + 3.5 × 10⁻⁴)（README 4.3–4.4、4.8）。下限覆盖 TIM 与 20 世纪 90 年代辐射计之间 4.6 W m⁻² 的偏差，查明为杂散光（Kopp 与 Lean 2011）。
4. sin_b0：B₀ 用 Meeus（第 29 章）的低精度公式，太阳赤道与黄道成 7.25°；只是探索的输入（H），不是任何账本条目的输入。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `date` | — | UTC date of the daily average. | 日平均的 UTC 日期。 | 2003-02-25 … 2026-12-21 |
| `jd` | d | Julian date of the day's middle, as in the file. | 该日中点的儒略日，与文件一致。 | 2452696 … 2.45733e+06 … 2461396 |
| `instrument` | — | SORCE or TSIS-1. | SORCE 或 TSIS-1。 | 2 distinct; most common: SORCE (5882), TSIS-1 (2798) |
| `tsi_1au_wm2` | W m⁻² | Irradiance at 1 au. Observation (processed by the team). | 1 au 处的辐照度。观测（仪器组处理过）。 | 1357.27 … 1361.33 … 1363.69 |
| `u_1au_wm2` | W m⁻² | Its uncertainty, taken as 1σ. Observation. | 它的误差，按 1σ。观测。 | 0.1558 … 0.4833 … 0.7271 |
| `tsi_true_earth_wm2` | W m⁻² | Irradiance at the Earth's actual distance. Observation, for comparison only. | 地球实际距离处的辐照度。观测，只作对照。 | 1316.11 … 1359.46 … 1409.56 |
| `lo_wm2` | W m⁻² | tsi − 5σ − 5.0. Ours. | tsi − 5σ − 5.0。我们的。 | 1349.4 … 1353.27 … 1356.8 |
| `hi_wm2` | W m⁻² | tsi + 5σ + 5.0. Ours. | tsi + 5σ + 5.0。我们的。 | 1365.14 … 1369.14 … 1370.9 |
| `sin_b0` | — | Sine of the Earth's heliographic latitude B₀. Ours (Meeus formula). | 地球日面纬度 B₀ 的正弦。我们的（Meeus 公式）。 | -0.1262 … 0.003055 … 0.1262 |
| `provisional` | — | True for a TSIS-1 day flagged provisional (kept out of the primary interval). | TSIS-1 标为暂定的日子为真（不进入主区间）。 | 1 distinct; most common: False (8680) |

</details>

### `sun_quantities` · Every interval the study computed for the Sun, with its ledger entry and status · 研究为太阳算出的每个区间，及其账本条目与地位

One row per quantity: its symbol, the ledger entry that states it, whether it is certain or beyond the inference frontier, its lower and upper ends (one may be empty for a one-sided bound), its unit, and how it is computed from the others. Z12's distance, GM and mass are repeated for convenience. Used in sections 5–11; 14 rows.

每个量一行：符号、陈述它的账本条目、它是确定的还是在推理边界之外、它的下端与上端（单边界限只有一端）、单位，以及怎样由别的量算出。为方便起见，重复列出 Z12 的距离、GM 与质量。用于第 5–11 节；共 14 行。

**Source · 来源.** [SORCE TIM total solar irradiance, daily average, Level 3, version 20 (LASP LISIRD sorce_tsi_24hr_l3)](https://lasp.colorado.edu/lisird/data/sorce_tsi_24hr_l3); [TSIS-1 TIM total solar irradiance, daily average, Level 3, version 5 (LASP LISIRD tsis_tsi_24hr)](https://lasp.colorado.edu/lisird/data/tsis_tsi_24hr); [The Sun's angular radius at 1 au, cited and not recomputed: Penna et al. 2002, A&A 384, 650 (astrolabe); Sigismondi et al., arXiv:1512.08743 (heliometer of Auwers 1891; eclipses and transits)](https://arxiv.org/abs/1512.08743) · SORCE TIM 太阳总辐照度，日平均，3 级，第 20 版（LASP LISIRD sorce_tsi_24hr_l3）；TSIS-1 TIM 太阳总辐照度，日平均，3 级，第 5 版（LASP LISIRD tsis_tsi_24hr）；1 au 处太阳的角半径，引用、未复算：Penna 等 2002，A&A 384, 650（等高仪）；Sigismondi 等，arXiv:1512.08743（Auwers 1891 的量日仪；日食与凌日）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Copied from results/sun.json (run.py); the ends are the unrounded values the ledger statements round outward. Status follows the ledger: certain entries use only O, L, M and certain DER inputs; frontier entries need an E or H input.

<!-- -->

1. 抄自 results/sun.json（run.py）；两端是账本陈述向外取整之前的值。地位按账本：确定条目只用 O、L、M 与确定的 DER 输入；边界条目需要 E 或 H 输入。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `symbol` | — | Symbol used in the article. | 文章中用的符号。 | 14 distinct; most common: F (1), α (1), I<sub>mean</sub> (1), I<sub>lab</sub> (1) |
| `quantity` | — | Name of the quantity. | 量的名称。 | 14 distinct; most common: tsi (1), angular_radius (1), mean_disc_intensity (1), lab_thermal_ceiling (1) |
| `entry` | — | Ledger entry id. | 账本条目编号。 | 13 distinct; most common: z14.hotter_than_lab (2), z14.tsi (1), z14.angular_radius (1), z14.brightness_temperature (1) |
| `status` | — | certain or frontier. | certain（确定）或 frontier（边界之外）。 | 2 distinct; most common: certain (10), frontier (4) |
| `lo` | unit | Lower end (empty for an upper bound). | 下端（上界时为空）。 | 958.41 … 1.01989e+13 … 1.41177e+30 |
| `hi` | unit | Upper end (empty for a lower bound). | 上端（下界时为空）。 | 960.44 … 7.12225e+08 … 2.12569e+30 |
| `unit` | — | Unit of lo and hi. | lo 与 hi 的单位。 | 11 distinct; most common: W m^-2 sr^-1 (2), m (2), W (2), W m^-2 (1) |
| `how` | — | How it is computed, in English. | 怎样算出（英文）。 | 14 distinct; most common: lowest day − 5σ − 5.0 W m⁻² to highest day + 5σ + 5.0 W m⁻², each widened by 3.5 × 10⁻⁴ (the 1 au reduction check) (1), the three cited values, lowest − 5σ − 0.50″ to highest + 5σ + 0.50″ (1), F<sub>lo</sub> / (π sin²α_hi); no distance (1), σ T<sub>lab</sub>⁴ / π at T<sub>lab</sub> = 933.473 K (K05's tested domain, the aluminium point) (1) |
| `how_zh` | — | The same in Chinese. | 同上（中文）。 | 14 distinct; most common: 最低日 − 5σ − 5.0 W m⁻² 至最高日 + 5σ + 5.0 W m⁻²，各再加宽 3.5 × 10⁻⁴（1 au 归算核查） (1), 三个引用值，最低 − 5σ − 0.50″ 至最高 + 5σ + 0.50″ (1), F<sub>lo</sub> / (π sin²α_hi)；不需要距离 (1), σ T<sub>lab</sub>⁴ / π，T<sub>lab</sub> = 933.473 K（K05 的检验范围，铝点） (1) |

</details>

### `energy_sources` · The energy account: what each candidate source yields per kilogram and how long it could last · 能量账：每个候选能源每千克给出多少、能维持多久

One row per candidate source of the Sun's power (the elimination cells of README 2.2): the energy it releases per kilogram of the Sun, how long that would keep the Sun shining at L<sub>lo</sub> with M<sub>hi</sub>, its share of what the Sun has needed since the oldest meteorite solids formed (z14.specific_energy), and whether elimination v1 excludes it, with the reason when it does not. Used in sections 9–12 (Figure 4); 5 rows.

太阳功率的每个候选来源一行（README 2.2 的排除格）：每千克太阳质量释放的能量、以 L<sub>lo</sub> 与 M<sub>hi</sub> 计能让太阳发光多久、占自最老的陨石固体形成以来太阳所需能量（z14.specific_energy）的比例，以及排除法 v1 是否排除了它，没排除时写明原因。用于第 9–12 节（图 4）；共 5 行。

**Source · 来源.** [SORCE TIM total solar irradiance, daily average, Level 3, version 20 (LASP LISIRD sorce_tsi_24hr_l3)](https://lasp.colorado.edu/lisird/data/sorce_tsi_24hr_l3); [TSIS-1 TIM total solar irradiance, daily average, Level 3, version 5 (LASP LISIRD tsis_tsi_24hr)](https://lasp.colorado.edu/lisird/data/tsis_tsi_24hr); [The Sun's angular radius at 1 au, cited and not recomputed: Penna et al. 2002, A&A 384, 650 (astrolabe); Sigismondi et al., arXiv:1512.08743 (heliometer of Auwers 1891; eclipses and transits)](https://arxiv.org/abs/1512.08743) · SORCE TIM 太阳总辐照度，日平均，3 级，第 20 版（LASP LISIRD sorce_tsi_24hr_l3）；TSIS-1 TIM 太阳总辐照度，日平均，3 级，第 5 版（LASP LISIRD tsis_tsi_24hr）；1 au 处太阳的角半径，引用、未复算：Penna 等 2002，A&A 384, 650（等高仪）；Sigismondi 等，arXiv:1512.08743（Auwers 1891 的量日仪；日食与凌日）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. per_kg_j from results/sun.json: K06's chemical ceiling 10⁹ J/kg and H₂'s 2.14 × 10⁸ J/kg; contraction 0.75 GM<sub>hi</sub>/R<sub>lo</sub> (polytrope n = 3, half of the released energy radiated); infall GM<sub>hi</sub>/R<sub>lo</sub>; fusion 0.71186 % of c². lifetime_yr = per_kg_j × M<sub>hi</sub> / L<sub>lo</sub>; share_of_needed = per_kg_j / e with e = L<sub>lo</sub> × T<sub>solid</sub> / M<sub>hi</sub> = 2.02 × 10¹³ J/kg. M uses the laboratory G (E), so lifetime_yr and share_of_needed are frontier numbers; the status column is the ledger's.

<!-- -->

1. per_kg_j 取自 results/sun.json：K06 的化学上限 10⁹ J/kg 与 H₂ 的 2.14 × 10⁸ J/kg；收缩 0.75 GM<sub>hi</sub>/R<sub>lo</sub>（多方指数 n = 3，释放能量的一半辐射出去）；下落 GM<sub>hi</sub>/R<sub>lo</sub>；聚变为 c² 的 0.71186 %。lifetime_yr = per_kg_j × M<sub>hi</sub> / L<sub>lo</sub>；share_of_needed = per_kg_j / e，e = L<sub>lo</sub> × T<sub>solid</sub> / M<sub>hi</sub> = 2.02 × 10¹³ J/kg。M 用了实验室的 G（E），所以 lifetime_yr 与 share_of_needed 是边界之外的数；status 一列取自账本。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `cell` | — | Elimination cell: C1 chemical, C2 gravitational and stored heat, C3 from outside, C4 nuclear (the target). | 排除格：C1 化学、C2 引力与储存的热、C3 来自外部、C4 核（目标）。 | 4 distinct; most common: C1 (2), C2 (1), C3 (1), C4 (1) |
| `mechanism` | — | The mechanism, in English. | 机制（英文）。 | 5 distinct; most common: chemical (bonds among neutral atoms) (1), chemical, hydrogen's own bond (H₂) (1), contraction of a polytrope of index 3 (1), infall onto the surface (1) |
| `mechanism_zh` | — | The same in Chinese. | 同上（中文）。 | 5 distinct; most common: 化学（中性原子之间的键） (1), 化学，氢自身的键（H₂） (1), 指数为 3 的多方球的收缩 (1), 落到表面上 (1) |
| `per_kg_j` | J kg⁻¹ | Energy released per kilogram. Ours from cited constants. | 每千克释放的能量。我们由引用的常数算出。 | 2.14329e+08 … 1.71566e+11 … 6.3978e+14 |
| `basis` | — | Where the per-kilogram number comes from. | 每千克的数从哪里来（英文）。 | 5 distinct; most common: K06 ceiling 10⁹ J/kg (1), 4.478 eV per H₂ (NIST) (1), 0.75 GM<sub>hi</sub> / R<sub>lo</sub>, a structure assumed (H) (1), GM<sub>hi</sub> / R<sub>lo</sub> per kg fallen (1) |
| `basis_zh` | — | The same in Chinese. | 同上（中文）。 | 5 distinct; most common: K06 上限 10⁹ J/kg (1), 每个 H₂ 4.478 eV（NIST） (1), 0.75 GM<sub>hi</sub> / R<sub>lo</sub>，假定了结构（H） (1), 每落下一千克 GM<sub>hi</sub> / R<sub>lo</sub> (1) |
| `lifetime_yr` | yr | per_kg_j × M<sub>hi</sub> / L<sub>lo</sub>; empty for infall, whose kilograms are brought in. Ours (frontier: uses the laboratory G). | per_kg_j × M<sub>hi</sub> / L<sub>lo</sub>；下落的千克是外来的，这一格为空。我们的（边界之外：用了实验室的 G）。 | 47797.2 … 1.92418e+07 … 1.42676e+11 |
| `share_of_needed` | — | per_kg_j / e. Ours (frontier). | per_kg_j / e。我们的（边界之外）。 | 1.05767e-05 … 0.00425789 … 31.5719 |
| `status` | — | excluded, not excluded or target, from elimination v1. | 排除法 v1 的结果：excluded（已排除）、not excluded（未排除）或 target（目标）。 | 2 distinct; most common: not excluded (4), target (1) |
| `why_not_excluded` | — | What a certain exclusion would still need (from the ledger). | 确定地排除还缺什么（取自账本，英文）。 | 4 distinct; most common: the chemical capacity needs the mass in kg, which rests on the laboratory G applied to the Sun (E, z12.sun_mass); and the certain record of the Sun's power (8036 days) is 1.0e+04 times shorter than the chemical lifetime (2), no upper bound without an interior structure (H): contraction onto a small dense core releases without limit (1), no certain bound on infall (at least 1.32e+15 kg/s needed) or on radiation absorbed from outside: a measurement not yet made in the series (O) (1),  (1) |

</details>

<!-- datasets:end -->

## Progress · 研究进展

Changes of result only; how each came about is in the [log](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/log.md).

只记结果的变化；每项变化的来由见[日志](https://github.com/sudoghut/astrolab/blob/main/studies/017-z14-the-sun/log.md)。

- 2026-12-29: first results, after the independent review and amendment 1 (tested domain lowered from the copper to the aluminium point; the 1 au reduction checked against Z12's orbit, which every entry now names as an escape clause; infall stated for matter from rest). From 8036 days of SORCE and TSIS-1 irradiance and three cited angular radii, with Z12's distance, orbit and GM: the irradiance at 1 au lay in 1349.3–1371.0 W m⁻² on every day; part of the Sun is hotter than 933.473 K or not all its light is thermal; radius 620 100–712 300 km and isotropic-equivalent power 3.02–4.04 × 10²⁶ W; chemistry could last at most 224 000 years; infall from rest would need at least 1.32 × 10¹⁵ kg s⁻¹. The elimination of the Sun's energy source (method v1, settled with this chapter) excludes no cell yet: in resolution. Knowledge blocks K05 and K06 (widened) verified as laboratory laws.
  2026-12-29：首批结果，经独立审稿与修订 1（检验范围由铜点降到铝点；1 au 归算与 Z12 的轨道比对，每个条目都把它写成出口；下落限定为从静止落下的物质）。由 SORCE 与 TSIS-1 的 8036 天辐照度和三个引用的角半径，加上 Z12 的距离、轨道与 GM：1 au 处辐照度每一天都在 1349.3–1371.0 W m⁻²；太阳的一部分比 933.473 K 热，或者它的光并不都是热辐射；半径 620 100–712 300 km，各向同性等效功率 3.02–4.04 × 10²⁶ W；化学至多维持 224 000 年；从静止下落每秒至少需要 1.32 × 10¹⁵ kg。对太阳能源的排除（方法 v1，随本章定稿）还没有排除任何一格：解析中。知识块 K05 与 K06（扩大后）作为实验室定律得到核实。
