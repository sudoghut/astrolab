# Z11 · Sky geometry and time · 零预设 Z11 · 天空的几何与时间

> Bilingual in one page: each English paragraph is followed by its Chinese counterpart; English is authoritative. Part of the [Zero-Assumption Astronomy](Zero-Assumption-Astronomy) handbook, part 1, unit 1.
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准。属于[零预设天文学](Zero-Assumption-Astronomy)手册第 1 部第 1 个单元。

Study files: [README](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md) (pre-registration and results), [run.py](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/run.py), Lean ledger [SunDistance.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/SunDistance.lean) and [AuSemimajor.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/AuSemimajor.lean), [interactive page](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/), [log](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/log.md).

研究文件：[README](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md)（预注册与结果）、[run.py](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/run.py)、Lean 账本 [SunDistance.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/SunDistance.lean) 与 [AuSemimajor.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/AuSemimajor.lean)、[交互网页](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/)、[日志](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/log.md)。

## Part 1 · Learning · 第一部分 · 学习

### Goals · 学习目标

After this unit you can explain how the size of a tiny yearly wobble of every star, about 20 arcseconds, gives the distance to the Sun in kilometres, using only clocks, angles and the speed of light; and you can say exactly which assumptions that number still needs.

学完本单元，你能解释：每颗恒星每年约 20 角秒的微小摆动，怎样只用时钟、角度和光速，就给出以千米计的太阳距离；你还能准确说出这个数字仍然需要哪些假设。

Prerequisites: none (this is the first unit). New knowledge blocks: **K01** geometry and timekeeping (angles; the SI second, defined by the caesium-133 frequency 9 192 631 770 Hz) and **K02** the speed of light (finite, 299 792 458 m/s by definition of the metre, the same in every direction to Δc/c ~ 10⁻¹⁷, Herrmann et al. 2009, arXiv:1002.1284, and independent of the laboratory's velocity, Tobar et al. 2010, arXiv:0912.2803).

前置单元：无（这是第一个单元）。新知识块：**K01** 几何与计时（角度；SI 秒，由铯-133 频率 9 192 631 770 Hz 定义）与 **K02** 光速（有限，按米的定义为 299 792 458 m/s；在各个方向上相同，Δc/c ~ 10⁻¹⁷，Herrmann 等 2009，arXiv:1002.1284；与实验室的速度无关，Tobar 等 2010，arXiv:0912.2803）。

### Three motions you can see · 三种看得见的运动

Watch the sky for a year with a clock and a protractor and you see three things without any theory. The whole sky turns once every **sidereal day** (86 164.09 s). The Sun drifts eastward among the stars, about one degree a day, and comes back to the same star after a **sidereal year** (365.256 d). Its pace is not even: about 1.02° a day in early January, 0.95° in early July. And every star, wherever it is, traces a small closed loop once a year, about 20.5″ in radius: the **annual aberration**, found by James Bradley in 1729 while he was looking for something else (parallax).

拿着时钟和量角器看一年天空，不需要任何理论就能看到三件事。整个天空每个**恒星日（sidereal day）**（86 164.09 s）转一圈。太阳在恒星之间向东漂移，每天约一度，一个**恒星年（sidereal year）**（365.256 d）后回到同一颗恒星旁。它的步子并不均匀：一月初每天约 1.02°，七月初约 0.95°。还有，每颗恒星，不论在哪里，每年都画出一个小的闭合圈，半径约 20.5″：这就是**周年光行差（annual aberration）**，詹姆斯·布拉德雷（James Bradley）1729 年在寻找别的东西（视差）时发现。

### From a wobble to a speed · 从摆动到速度

Run through vertical rain and the drops seem to come from ahead of you. Light does the same: an observer moving at speed v sees each star displaced toward the direction of motion by the angle v/c (in radians, to first order). This needs only K02: light has the same finite speed in every direction for a moving observer. So the loop's size measures Earth's speed: 20.5″ is 9.94 × 10⁻⁵ radians, and times c that is about 29.8 km/s. The loop's direction tells you which way Earth is moving at each time of year: toward the point of the ecliptic 90° west of the Sun.

在竖直落下的雨中奔跑，雨滴好像从前方斜着打来。光也一样：以速度 v 运动的观测者看到每颗恒星都朝运动方向偏转 v/c 的角度（弧度，一阶）。这只需要 K02：光速对运动的观测者在各个方向上都相同而有限。所以小圈的大小量出地球的速度：20.5″ 是 9.94 × 10⁻⁵ 弧度，乘以 c 约为 29.8 km/s。小圈的方向告诉你一年中每个时刻地球朝哪里走：朝黄道上太阳以西 90° 的那一点。

### From a speed to a distance · 从速度到距离

If Earth went round the Sun on a circle at constant speed v in one year P, the circle's radius would be r = vP/2π: about 149.7 million km. The orbit is not quite a circle, and the unit's real work is to say what the same arithmetic gives without assuming the circle, or any orbit shape at all. The answer is an identity: if Earth's velocity relative to the Sun follows the aberration pattern, the distance averaged over the Sun's longitude is

如果地球以恒定速度 v、在一年 P 里绕太阳走一个圆，圆的半径就是 r = vP/2π：约 1.497 亿千米。轨道并不完全是圆，本单元真正的工作是说明：不假设圆，也不假设任何轨道形状，同样的算术给出什么。答案是一个恒等式：如果地球相对于太阳的速度遵循光行差样式，那么按太阳黄经平均的距离是

`r̄_λ = (P / 2π) · K (1 − s²)`

where K is the pattern's amplitude (within 0.1 km/s of the classical amplitude κc, which the measured interval of κ bounds) and s measures how lopsided the Sun's yearly motion is. s is bounded by the unevenness of the Sun's daily motion: s ≤ (ρ − 1)/π, where ρ is the ratio of the fastest to the slowest daily motion (1.070 in 1900). So the uneven pace you see in January and July limits the correction to about 0.1 %. One more small correction: if the star frame itself turned, by up to Ω = 1″ a year, both the year and the Sun's measured angular rate would be off; the calculation widens the year to P(1 − f)/(1 + ρf) and P(1 + f)/(1 − ρf), with f = ΩP/2π, about 8 × 10⁻⁷.

其中 K 是样式的幅度（与经典幅度 κc 相差不超过 0.1 km/s，而经典幅度由测得的 κ 区间界定），s 衡量太阳一年中的运动有多偏。s 受太阳每日移动的不均匀程度限制：s ≤ (ρ − 1)/π，ρ 是每日移动最快与最慢之比（1900 年为 1.070）。所以你在一月和七月看到的步子不均，把修正限制在约 0.1 % 以内。还有一个小修正：如果恒星参考架自己在转（每年至多 Ω = 1″），年的长度与测得的太阳角速度都会有偏差；计算把年放宽为 P(1 − f)/(1 + ρf) 与 P(1 + f)/(1 − ρf)，f = ΩP/2π，约 8 × 10⁻⁷。

### Why "certain" is a disjunction · 为什么"确定"是一个析取式

The classical programmes fitted only the pattern's amplitude, relative to the stars; nobody checked its shape at every phase of the year to 0.1 km/s. Taken exactly, the pattern is equivalent to Kepler's first two laws (an ellipse with the Sun at a focus, equal areas in equal times), the converse of Hamilton's hodograph theorem. That is dynamics, which this unit does not have. So the certain statement keeps the escape routes open: *the distance is in the interval, or the pattern fails by more than 0.1 km/s, or the star frame rotates by more than 1″ a year*. Closing those routes is the work of later units.

经典观测项目只拟合了样式相对于恒星的幅度；没有人在一年的每个相位上把它的形状检验到 0.1 km/s。样式如果精确成立，就等价于开普勒第一、第二定律（太阳位于焦点的椭圆，相等时间扫过相等面积），这是哈密顿速端曲线定理（Hamilton's hodograph theorem）的逆命题。那是动力学，本单元还没有。所以确定的陈述把出路留着：*距离在区间内，或者样式偏离超过 0.1 km/s，或者恒星参考架每年转动超过 1″*。堵上这些出路是后面单元的工作。

### How reliable is the measured wobble? · 测得的摆动有多可靠

Between 1840 and 1961 about ten observing programmes measured the size κ of the yearly loop, with zenith telescopes, transit instruments and astrolabes. Each quotes an error of a few thousandths of an arcsecond, yet they disagree with one another by up to 0.05″, ten times more. A quoted error describes only the random scatter of a programme's own measurements. Each instrument also has systematic errors: refraction in the air changes with the seasons, the Earth's axis wobbles slightly, the instrument expands and contracts with temperature. Many of these repeat every year, just as aberration does, so averaging more nights does not remove them.

1840 年到 1961 年间，大约十个观测项目用天顶仪、中星仪与等高仪测量了年度小圈的大小 κ。每个项目给出的误差只有千分之几角秒，彼此之间却相差多达 0.05″，大十倍。给出的误差只描述该项目自己测量的随机离散。每台仪器还有系统误差：空气折射随季节变化，地轴有微小的摆动，仪器随温度伸缩。其中许多每年重复一次，和光行差一样，所以多观测几个夜晚也消不掉。

So the conservative interval for κ is not built from any one programme's quoted error but from the spread between programmes that used different instruments. The difference matters: one programme alone, taken at five times its quoted error, excludes the value accepted today; the spread between programmes contains it.

所以 κ 的保守区间不是用某一个项目给出的误差，而是用使用不同仪器的项目之间的离散来定。这个区别是实在的：单独一个项目，即使取其给出误差的五倍，也会把今天公认的值排除在外；项目之间的离散则能包含它。

### Exercises · 练习

Ask a coding agent (entry points in section 8 of the [README](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md)):

可以向编程智能体提问（入口见 [README](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md) 第 8 节）：

1. With k = 3 instead of 5, how much narrower is the interval? Is it still true that the main width comes from the disagreement between programmes?
   k 取 3 而不是 5 时，区间窄多少？主要宽度是否仍来自观测项目之间的差异？
2. How large may the pattern tolerance w be before the interval is wider than 2 %?
   样式容差 w 放到多大，区间就宽于 2 %？
3. Is ρ different in 2024 than in 1900? Why should it barely change?
   2024 年的 ρ 与 1900 年不同吗？为什么它几乎不该变？
4. Using only the Kulikov value with its stated error, does the interval contain the modern AU? What does that teach about stated errors?
   只用 Kulikov 的值及其自报误差，区间是否包含现代天文单位？这说明自报误差有什么问题？

## Part 2 · Research · 第二部分 · 研究

### Inputs · 输入

| Input · 输入 | Class · 类别 | Value · 取值 |
|---|---|---|
| constant of aberration κ (Doolittle 1912, 22 series 1889–1911) · 光行差常数 κ | `O` | 20.525″, p.e. 0.0043″ (σ = 0.0064″) |
| floor on κ: largest difference among nine classical determinations · κ 的下限：九个经典测定值的最大差 | `O` | 0.050″ (Spencer Jones, radial velocities · 视向速度) |
| sidereal year (IERS) · 恒星年 | `O` (pipeline trust · 信任管线) | 365.256 363 d (IERS mean), floor 0.01 d |
| ratio ρ of the Sun's fastest to slowest daily motion (JPL Horizons, 1900) · 太阳每日移动最快与最慢之比 | `O` (pipeline trust · 信任管线) | 1.0700, floor 0.03 |
| speed of light · 光速 | `L` (K02) | 299 792 458 m/s |

### Ledger · 账本

| Entry · 条目 | Kind · 种类 | Statement · 陈述 |
|---|---|---|
| `z11.sun_distance` | **certain · 确定** | around 1900, longitude-averaged Earth–Sun distance in 148.0–151.5 million km, or the pattern fails by > 0.1 km/s, or the star frame rotates by > 1″/yr · 1900 年前后，按黄经平均的日地距离在 148.0–151.5 百万千米之间，或者样式偏离超过 0.1 km/s，或者恒星参考架每年转动超过 1″ |
| `z11.velocity_template` | frontier, inference · 推理边界 | for some K, the aberration pattern holds to 0.1 km/s all year and the classical reduction returns K to 0.1 km/s · 存在一个 K，光行差样式全年在 0.1 km/s 内成立，且经典归算在 0.1 km/s 内返回 K |
| `z11.star_frame` | frontier, inference · 推理边界 | the star frame rotates by < 1″/yr · 恒星参考架每年转动不到 1″ |
| `z11.au` | frontier, inference · 推理边界 | AU (semi-major axis) in 148.0–151.6 million km; needs the pattern, the frame and Kepler's first and second laws · 天文单位在 148.0–151.6 百万千米之间；需要样式、参考架与开普勒第一、第二定律 |
| `z11.distance_precision` | frontier, measurement · 测量边界 | a narrower interval from aberration alone; blocked by the programmes' disagreement · 只用光行差得到更窄的区间；被观测项目之间的差异挡住 |

### Lean · Lean 拆解

`SunDistance.lean` takes the κ ends, the year ends and ρ_hi as observed integer thresholds (bound by `NUM` to `results/sun_distance.json`), the aberration law as K02 and the identity with its bound as mathematics under the atoms "template holds" and "frame steady", and proves the three-way disjunction (`certain_sufficient`). `AuSemimajor.lean` cites that conclusion and adds the template, the steady frame and Kepler's laws as `HYPO` premises; Lean proves `certain_insufficient`: the AU does not follow from certain inputs alone. Lean checks the logical structure and the classes of the inputs, not the numbers: Lean core has no real numbers, so the calculation from the thresholds to the interval enters as one mathematical premise. That calculation is done by interval arithmetic in `run.py` and checked by the conclusion tests, which recompute it independently and verify the identity on simulated orbits (one Kepler, two non-Kepler).

`SunDistance.lean` 把 κ 的两端、年的两端与 ρ_hi 作为观测的整数阈值（用 `NUM` 绑定到 `results/sun_distance.json`），光行差定律作为 K02，恒等式及其界作为数学，以"样式成立"与"参考架不转"两个原子为条件，证明三支的析取式（`certain_sufficient`）。`AuSemimajor.lean` 引用这个结论，再加上样式、参考架不转与开普勒定律作为 `HYPO` 前提；Lean 证明了 `certain_insufficient`：天文单位不能只由确定的输入推出。Lean 检查的是逻辑结构与输入的类别，不检查数值：Lean 核心库没有实数，所以从阈值到区间的计算作为一条数学前提进入。这个计算在 `run.py` 中用区间算术完成，由结论测试核对：测试独立重算区间，并在模拟轨道（一个开普勒、两个非开普勒）上核对恒等式。

### Results · 结果

- κ interval 20.4431–20.6069″; K between κ_lo·c − 0.1 and κ_hi·c + 0.1 km/s, that is 29.61–30.05 km/s; ρ_hi = 1.1000 (1900), s_max = 0.0318; the Sun's largest ecliptic latitude 0.79″ (motion in the ecliptic).
  κ 区间 20.4431–20.6069″；K 介于 κ_lo·c − 0.1 与 κ_hi·c + 0.1 km/s 之间，即 29.61–30.05 km/s；ρ_hi = 1.1000（1900 年），s_max = 0.0318；太阳最大黄纬 0.79″（运动在黄道面内）。
- **Around 1900, the longitude-averaged Earth–Sun distance is 148.08–151.44 million km, stated as 148.0–151.5: certain (as the disjunction above).** The width, about ±1.1 %, comes from the disagreement between classical programmes and from the pattern's tolerance, not from their stated errors.
  **1900 年前后，按黄经平均的日地距离为 148.08–151.44 百万千米，陈述取 148.0–151.5：确定（按上面的析取式）。** 约 ±1.1 % 的宽度来自经典观测项目之间的差异与样式的容差，而不是它们自报的误差。
- Comparison, not input: the semi-minor axis implied by the IAU astronomical unit (149.577 million km) is inside; so is the AU itself (149.598) in the frontier interval, and the IAU 1976 κ (20.49552″) in the κ interval.
  对照、不是输入：由 IAU 天文单位推出的半短轴（149.577 百万千米）在区间内；天文单位本身（149.598）在边界区间内，IAU 1976 的 κ（20.49552″）在 κ 区间内。

### Why the frontier is where it is · 边界为什么在这里

- **The pattern is an alternative, not an input.** The aberration programmes measured one number, the size of the yearly loop; they did not check the shape of Earth's velocity at every time of year to 0.1 km/s. If the shape held exactly, it would amount to Kepler's first two laws, which are dynamics and belong to Z12. So the certain statement keeps "or the pattern fails by more than 0.1 km/s" as an open alternative.
  **样式是备选的一支，不是输入。** 光行差观测项目测的是一个数，即年度小圈的大小；它们并没有在一年中的每个时刻把地球速度的形状检验到 0.1 km/s。形状若精确成立，就相当于开普勒第一、第二定律，那是动力学，属于 Z12。所以确定的陈述保留"或者样式偏离超过 0.1 km/s"这一备选。
- **The measurement keeps its own error.** The alternative concerns only the shape of the motion. The measured κ, with its interval, is an observation in its own right: if every programme had been wrong by more than that interval, the statement would be false. A certain statement must be able to fail in this way; otherwise it would say nothing about the measurement.
  **测量保留自己的误差。** 备选的一支只涉及运动的形状。测得的 κ 及其区间本身是一项观测：如果所有项目的误差都超出这个区间，陈述就是错的。确定的陈述必须能以这种方式出错，否则它对测量什么也没说。
- **One epoch.** The aberration measurements, the Sun's daily motion and the year all refer to the orbit around 1900, so the statement says "around 1900" and does not assume the orbit stayed the same.
  **同一个时代。** 光行差测量、太阳的每日移动与年的长度都指 1900 年前后的轨道，所以陈述写明"1900 年前后"，不假定轨道一直不变。
- **The daily motion.** The ratio of the Sun's fastest to slowest daily motion is read from an ephemeris, a computed table of observed positions. The conclusion barely depends on it: any value up to 1.3 gives the same result (the table gives 1.07). A table of direct meridian observations of the Sun would remove even this dependence.
  **每日移动。** 太阳每日移动最快与最慢之比读自历表，即由观测位置算出的表。结论几乎不依赖它：直到 1.3 的任何值都给出同样的结果（历表给出 1.07）。用太阳的直接子午观测表可以连这一点依赖也去掉。

## Part 3 · Beyond the frontier · 第三部分 · 边界之外与前沿出口

Elimination was not used in this unit; the disjunction is forced by the certainty criterion. Two assumptions stand at the inference frontier and one limit at the measurement frontier:

本单元没有用排除法；析取式是确定性判据迫使的。推理边界上站着两条假设，测量边界上有一个限制：

- **The velocity pattern** (`z11.velocity_template`). Resolution route: derive it in Z12 from tested gravity (Kepler's laws from planetary motion), or measure its shape directly.
  **速度样式**（`z11.velocity_template`）。消解途径：在 Z12 中由检验过的引力推出（从行星运动得出开普勒定律），或者直接测量它的形状。
- **The steady star frame** (`z11.star_frame`). Research edge: the extragalactic reference frame (ICRF, quasars by VLBI) and Gaia-CRF show the stars' frame does not rotate to far better than 1″ per year; admitting them needs the distance scale of later parts.
  **恒星参考架不转**（`z11.star_frame`）。研究前沿：河外参考架（ICRF，用甚长基线干涉测量（VLBI）观测类星体）与 Gaia-CRF 表明恒星参考架的转动远小于每年 1″；接纳它们需要后面几部的距离尺度。
- **Precision** (`z11.distance_precision`). The classical programmes disagree at 0.05″. Today the AU is fixed by radar ranging and spacecraft tracking to metres, which is Z12's route; a modern κ with independently bounded systematics from VLBI or Gaia epoch astrometry is an open question (README section 7).
  **精度**（`z11.distance_precision`）。经典观测项目之间相差 0.05″。今天天文单位由雷达测距与航天器跟踪定到米级，这是 Z12 的途径；由 VLBI 或 Gaia 单历元天体测量得到系统误差有独立界定的 κ，是一个开放问题（README 第 7 节）。

## Progress · 研究进展

- 2026-12-12: unit completed (study 014): around 1900 the longitude-averaged Earth–Sun distance is certain at 148.0–151.5 million km, as a three-way disjunction; the AU (148.0–151.6) stays on the inference frontier. The record of the reviews and amendments is in the study's [log](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/log.md) and README section 6.
  2026-12-12：单元完成（研究 014）：1900 年前后按黄经平均的日地距离确定在 148.0–151.5 百万千米，是三支析取式；天文单位（148.0–151.6）留在推理边界上。审查与修订的记录见研究的[日志](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/log.md)与 README 第 6 节。
