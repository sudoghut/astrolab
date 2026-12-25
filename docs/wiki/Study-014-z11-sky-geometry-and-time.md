# Z11 · Sky geometry and time · 零预设 Z11 · 天空的几何与时间

> Bilingual in one page: each English paragraph is followed by its Chinese counterpart; English is authoritative. Part of the [Zero-Assumption Astronomy](Zero-Assumption-Astronomy) handbook, part 1, chapter 1.
>
> 中英合写：每段英文之后紧跟对应的中文，以英文为准。属于[零预设天文学](Zero-Assumption-Astronomy)手册第 1 部第 1 章。

Study files: [README](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md), [run.py](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/run.py), [interactive page](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/), [log](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/log.md). How the series works: [the handbook's front page](Zero-Assumption-Astronomy).

研究文件：[README](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md)、[run.py](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/run.py)、[交互网页](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/)、[日志](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/log.md)。本系列的做法见[手册首页](Zero-Assumption-Astronomy)。

**Contents · 目录**

1. How far away is the Sun? · 太阳有多远？
2. What we start from · 我们从什么出发
3. Three motions in the sky · 天空中的三种运动
4. Light seen from a moving Earth · 从运动的地球上看光
5. What the observers measured, and how well · 观测者测到了什么，测得多准
6. From the loop to Earth's speed · 从小圈到地球的速度
7. From speed to distance · 从速度到距离
8. What we now know, and what we do not · 我们现在知道什么，还不知道什么
9. Dialogue with research of the last five years · 与近五年研究的对话
10. Exploration: the shape of the orbit without gravity · 探索：不用引力看轨道的形状
11. Where this leads, and exercises · 通往哪里，以及练习
12. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

---

## 1. How far away is the Sun? · 太阳有多远？

Everyone knows the answer is "about 150 million kilometres". This chapter asks a harder question: how could you find that number yourself, and how sure could you be? You cannot stretch a tape measure to the Sun. You cannot yet bounce a radio signal off it with the tools of this chapter. Triangulating from two places on Earth needs a baseline of thousands of kilometres to measure an angle of a few arcseconds, and the Sun has no sharp point to aim at. For most of history the distance to the Sun was uncertain by a factor of two or more.

人人都知道答案是"大约一亿五千万千米"。本章问一个更难的问题：你自己怎样才能得到这个数？又能有多大把握？你没法把卷尺拉到太阳。用本章的工具，你也还不能向它发射无线电信号再接收回波。从地球上两个地点做三角测量，需要几千千米的基线去测几角秒的角度，而太阳上又没有一个清晰的点可以瞄准。在历史的大部分时间里，太阳距离的不确定程度是两倍甚至更多。

The route taken here is indirect and, at first sight, surprising. It uses three things only: clocks, angles on the sky, and the speed of light measured in the laboratory. The key is a tiny effect: every star in the sky moves around a small loop once a year, with a radius of about 20 arcseconds, because the Earth is moving and light takes time to arrive. The size of that loop tells us how fast the Earth moves. How fast it moves, and how long it takes to go round once, tell us how big its path is.

这里走的路是间接的，乍看还有些出人意料。它只用三样东西：时钟、天空中的角度，以及在实验室里测得的光速。关键是一个微小的效应：天上每一颗恒星每年都沿一个小圈走一周，圈的半径约 20 角秒，原因是地球在运动，而光需要时间才能到达。这个小圈的大小告诉我们地球走得多快。走得多快，加上走一圈要多久，就告诉我们它的路径有多大。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/1-route-to-the-sun.svg" width="720" alt="The chapter's route from clocks, angles and the speed of light to the Sun's distance"></p>

**Figure 1.** The route of this chapter. Two observations and one laboratory law are the only inputs; mathematics turns the size of every star's yearly loop into the Earth's speed, and the speed and the year into the distance.<br>
**图 1** 本章的路线。输入只有两项观测和一条实验室定律；数学把每颗星一年小圈的大小变成地球的速度，再把速度和一年的长度变成距离。

By the end of the chapter we will have proved, from Sun images that we measure ourselves and Bradley's own micrometer readings that we reduce again ourselves, that in the 1730s the Earth–Sun distance, averaged in a sense made precise in section 7, lay between 107.4 and 185.1 million km, unless one of a few named conditions failed (section 7.5 states them). The interval is wide, and section 7.6 says exactly why. We will also see exactly what that statement still leans on, which is the more interesting part. Then we will put our result next to three pieces of current research, and finally use one of them to ask a new question: can the shape of the Earth's orbit be measured without any law of gravitation? It can.

到本章结尾，我们将由自己量取的太阳图像、以及我们自己重新归算的布拉德雷测微器读数证明：18 世纪 30 年代，日地距离（按第 7 节所说的方式取平均）介于 1.074 亿与 1.851 亿千米之间，除非几个点名的条件之一不成立（第 7.5 节写出它们）。区间很宽，第 7.6 节确切地说明原因。我们还会确切地看到这个结论仍然依赖什么，这一部分更有意思。然后我们把结果放在三项当前的研究旁边，最后借其中一项提出一个新问题：不用任何引力定律，能不能测出地球轨道的形状？能。

## 2. What we start from · 我们从什么出发

This is the first chapter, so nothing has been established yet. We allow ourselves only three kinds of input, and we say for each number which kind it is.

这是第一章，所以还没有任何已经确立的结论。我们只允许自己用三种输入，并对每个数说明它属于哪一种。

- **Mathematics**: geometry, algebra, the arithmetic of intervals. True by proof.
  **数学**：几何、代数、区间的算术。由证明而真。
- **Direct observations**: angles, times, counts, read from instruments. We trust the instruments and their standard processing, and where observers disagree with each other we let the disagreement widen our error bars.
  **直接观测**：从仪器上读出的角度、时间、计数。我们信任仪器及其标准处理流程；观测者之间有分歧时，就让分歧加宽我们的误差范围。
- **Laws tested in the laboratory**, used only within the range where they were tested.
  **在实验室里检验过的定律**，只在检验过的范围内使用。

Anything else, such as a law used beyond where it was tested or a model of how the Sun or the planets behave, is an *assumption*. Assumptions are not forbidden, but a result that needs one is not called certain; we name the assumption instead. The rules for "certain" are on the [handbook's front page](Zero-Assumption-Astronomy); in short, every measured number is taken at its value plus or minus five standard deviations plus an allowance for known disagreements, and the conclusion must hold at the least favourable end.

除此之外的东西，例如超出检验范围使用的定律，或者关于太阳、行星怎样运动的模型，都是*假设*。假设不是禁止的，但需要假设的结果不叫"确定"；我们改为把这条假设点名写出来。"确定"的规则见[手册首页](Zero-Assumption-Astronomy)；简单地说，每个测得的数都取它的值加减五个标准差，再加上已知分歧的余量，结论必须在最不利的一端仍然成立。

Two pieces of knowledge enter in this chapter:

本章引入两块知识：

- **Angles and time.** An angle is measured in degrees (°), arcminutes (′, 1/60 of a degree, so 1° = 60′) and arcseconds (″, 1/60 of an arcminute, so 1° = 60 × 60″ = 3600″), or in radians: a full turn is both 360° and 2π radians, so 1 radian = 360° / (2π) = 57.2958°, and 57.2958° × 3600″ per degree = 206 265″. For small angles, an angle in radians is the length of a short arc divided by its distance. The second is defined by an atomic clock: 9 192 631 770 oscillations of caesium-133. Angles and time both use the words "minute" and "second". To keep them apart, this chapter writes angles only with the symbols °, ′ and ″ (arcminute, arcsecond; a milliarcsecond, mas, is 0.001″ and a microarcsecond, µas, is 0.000 001″), and time only as h, min and s. A rate of turning is written "″ per year".
  **角度与时间。** 角度用度（°）、角分（′，一度的 1/60，所以 1° = 60′）、角秒（″，一角分的 1/60，所以 1° = 60 × 60″ = 3600″）计，或者用弧度：一整圈既是 360° 又是 2π 弧度，所以 1 弧度 = 360° ÷ (2π) = 57.2958°，而 57.2958° × 每度 3600″ = 206 265″。对于小角度，以弧度计的角度等于一段短弧的长度除以它的距离。秒由原子钟定义：铯-133 振荡 9 192 631 770 次。角度和时间都用"分""秒"两个字。为了不混淆，本章角度只写符号 °、′、″，文字写"角分""角秒"（毫角秒 mas = 0.001″，微角秒 µas = 0.000 001″）；时间只写 h、min、s，文字写"小时""分钟""秒"。本章不单用"分""秒"指角度。角度的变化率写成"每年 … 角秒"。
- **The speed of light.** Light travels at c = 299 792 458 m/s. Since 1983 this is exact by definition (it defines the metre), but what matters here is what experiments show: c is the same in every direction to about one part in 10¹⁷ (Herrmann et al. 2009, arXiv:1002.1284), and it does not depend on how the laboratory is moving (Tobar et al. 2010, arXiv:0912.2803). The Earth moves at about 30 km/s while these experiments run, so they test exactly the situation we need.
  **光速。** 光以 c = 299 792 458 m/s 传播。自 1983 年起这是按定义精确的（它定义了米），但这里重要的是实验表明了什么：c 在各个方向上都相同，精确到约 10¹⁷ 分之一（Herrmann 等 2009，arXiv:1002.1284），并且与实验室怎样运动无关（Tobar 等 2010，arXiv:0912.2803）。做这些实验时地球正以约 30 km/s 的速度运动，所以它们检验的正是我们需要的情形。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/2-angles-and-radians.svg" width="720" alt="An angle in radians is arc length divided by distance"></p>

**Figure 2.** An angle in radians is the arc it spans divided by the distance. The loop of section 3.3, κ = 20.05″, is 20.05″ / 206 265″ = 9.72 × 10⁻⁵ radian, about a ten-thousandth of a radian.<br>
**图 2** 以弧度计的角度等于它所张的弧长除以距离。第 3.3 节的小圈 κ = 20.05″，即 20.05″ ÷ 206 265″ = 9.72 × 10⁻⁵ 弧度，约为万分之一弧度。

## 3. Three motions in the sky · 天空中的三种运动

Before any theory, here is what a patient observer with a clock and a protractor sees over a year. We will need all three motions.

在任何理论之前，先看一个有耐心的观测者带着时钟和量角器，一年里看到什么。三种运动我们都要用到。

### 3.1 The whole sky turns · 整个天空在转

**What we observe.** We use our own pictures, not a star chart. The Maryland All-Sky Network camera MASN01 photographs the whole sky through a fisheye lens every minute or so and puts every raw frame in a public archive. From each frame we use only the pixels and two numbers the camera writes: the time the frame was taken (`DATE-OBS`, UTC) and the exposure length. We use 20 frames. Five of them are from one night, 2024-01-10/11, two hours apart. In each frame a program finds the points of light that stand well above the background: up to 400 per clear frame, a few dozen when clouds cover part of the sky.

**我们观察到什么。** 我们用自己取得的照片，不用星图。马里兰全天网（Maryland All-Sky Network）的相机 MASN01 每隔一分钟左右用鱼眼镜头拍一张全天照片，每一帧原始数据都放在公开的档案里。每一帧我们只用像素和相机写下的两个数：拍摄时刻（`DATE-OBS`，UTC）与曝光长度。我们取了 20 帧。其中 5 帧来自同一个夜晚（2024-01-10/11），相隔两小时。程序在每帧里找出明显高于背景的光点：晴朗的帧中最多 400 个，云遮住部分天空时只有几十个。

<details><summary><b>Process note · 过程注</b></summary>

The number of frames, 20, is the number agreed for this project.

帧数 20 是本项目约定的数目。

</details>

**What follows from it, step by step.**

1. *The pattern does not change; only its orientation does.* Take the five frames of one night. Suppose the points are fixed on one sphere around the camera, and the sphere turns, as a rigid body, about some axis. Then a single set of unknowns must explain every frame: where each point sits on the sphere, where the axis points, how far the sphere has turned at each frame, and how the lens maps directions to pixels. A least-squares fit finds such a set for 129 points seen in at least two frames. The positions it predicts miss the measured ones by 0.28 pixel (root mean square; near the centre of the image one pixel spans about 0.17°, so this is about 0.05°). That is close to how well a single star's position can be measured in these images (about 0.23 pixel), so nothing is left for the sky to do besides turning rigidly. If one frame were stretched by only 1 %, the miss would rise to about 0.7 pixel. So, to this precision, **the sky is a rigid sphere turning about a fixed axis**. We will call it the celestial sphere: a name for what we just measured, not an assumption.
2. *The axis.* The one direction that does not move (Figure 3.1a) stands 39.67° above the camera's image plane, which is tilted from the horizontal by a degree or two. For now it is just a measured direction.
3. *The rate, from one night.* The first and last frames are written 00:59:53 and 08:59:40 UTC by the camera's clock, 28 786.8 s (7 h 59 min 46.8 s) apart, and between them the sphere turned 120.04°. Taken at face value, one turn would take 28 786.8 s × 360° / 120.04° = 86 332 s. But the exposures grow through the night from 26 s to 83 s, and the written time sits a fixed number α of exposures away from the moment that counts (step 5). Fitting the period and α to the five frames together gives α = −0.81 ± 0.44 exposures. The effective span is then 28 786.8 s − 0.81 × (82.5 s − 26.0 s) = 28 741 s, and 28 741 s × 360° / 120.04° ≈ 86 195 s. The fit itself, which weights each frame by its error, gives a turning period of 86 199 ± 54 s. That is close to the clock's day of 86 400 s, but one night cannot tell the two apart.
4. *Counting turns over a year.* A frame taken days later shows the sphere turned by some angle, but only modulo a whole turn: the picture cannot say how many full turns happened in between. So we go step by step. We start from the clock's own day (86 400 s); even the rough starting guess for the camera and the axis is found by a search seeded only with it. With it, night 1 predicts where the stars should be on 2024-01-12, one day later; that is close enough to fix the number of whole turns, and the measured angle sharpens the period. The sharper period then predicts 2024-01-14, then March, May and November, each time with an uncertainty far below a whole turn. No known value of the stellar day enters.
5. *Two corrections.* The camera was moved by 1–2.5° between months. The horizon (trees, roofs) is fixed to the ground, so the turning of the camera is measured from the horizon band of each frame. The stars also measure the part of that turning that is not about the sky's axis, so each frame checks the horizon. One frame (2025-01-10) failed the check by a rule fixed in advance and was dropped. From the other frames the horizon's error is estimated twice: 0.15° from that check, 0.18° from the scatter of the fit; the larger is used. Second, exposures last 4 to 83 s. The fit finds the written time is one exposure after the effective time (α = −1.02 ± 0.22 exposures), that is, it is written at the end of the exposure or later; the middle of the exposure (−0.5) is (−0.5 + 1.02) / 0.22 = 2.4σ away.

**一步一步，由此能推出什么。**

1. *图案不变，变的只是朝向。* 取同一夜的五帧。设这些光点固定在相机周围的同一个球面上，而这个球面作为刚体绕某根轴转动。那么同一组未知量就必须解释每一帧：每个点在球面上的位置、轴的方向、每一帧时球面转过的角度，以及镜头怎样把方向映成像素。最小二乘拟合对至少在两帧中出现的 129 个点找到了这样一组量。它预测的位置与测得的位置相差 0.28 像素（均方根；在图像中心附近一个像素约张 0.17°，所以约 0.05°）。这已接近这些图像中单颗星位置本身能测到的精度（约 0.23 像素），所以除了刚性转动，没有留下别的运动。哪怕某一帧只被拉伸 1 %，偏差也会升到约 0.7 像素。所以在这个精度上，**天空是一个绕固定轴转动的刚性球面**。我们把它叫作天球（celestial sphere）：这是刚刚测出的东西的名字，不是假设。
2. *轴。* 唯一不动的方向（图 3.1a）在相机像平面之上 39.67°，而像平面与水平面有一两度的倾斜。现在它只是一个测得的方向。
3. *一夜给出的转动速率。* 第一帧与最后一帧按相机时钟写为 00:59:53 与 08:59:40 UTC，相隔 28 786.8 秒（7 小时 59 分钟 46.8 秒），其间球面转过了 120.04°。按字面计算，转一圈要 28 786.8 秒 × 360° ÷ 120.04° = 86 332 秒。但这一夜的曝光从 26 秒增加到 83 秒，而写下的时刻与真正起作用的时刻相差曝光长度的一个固定倍数 α（第 5 步）。用五帧同时拟合周期与 α，得 α = −0.81 ± 0.44 个曝光长度。有效时间跨度于是为 28 786.8 秒 − 0.81 × (82.5 秒 − 26.0 秒) = 28 741 秒，而 28 741 秒 × 360° ÷ 120.04° ≈ 86 195 秒。按各帧误差加权的拟合本身给出转动周期 86 199 ± 54 秒。它接近钟表的一天 86 400 秒，但一夜的数据分不清这两者。
4. *一年里数圈数。* 几天后拍的一帧显示球面转过了某个角度，但只能确定到整圈以内：照片说不出中间转了多少个整圈。所以一步一步来。先从钟表自己的一天（86 400 秒）出发；连相机与轴的粗略初值，也是由只用这一天做种子的搜索找到的。用它，第 1 夜就能预测一天后 2024-01-12 星的位置；这已足够定下整圈数，测得的角度又使周期更准。更准的周期再去预测 2024-01-14，然后是 3 月、5 月、11 月，每一次的不确定度都远小于一整圈。恒星日的已知值没有进入任何一步。
5. *两个修正。* 几个月之间相机被挪动过 1–2.5°。地平线（树、屋顶）固定在地面上，所以相机的转动由每帧的地平线带测出。星点也能测出这一转动中不绕天轴的那部分，于是每一帧都能检验地平线。按事先定好的规则，有一帧（2025-01-10）没有通过检验，被剔除。由其余各帧，地平线的误差有两个估计：由这一检验得 0.15°，由拟合的离散得 0.18°；取较大的。其次，曝光长 4 到 83 秒。拟合发现，写下的时刻比有效时刻晚一个曝光长度（α = −1.02 ± 0.22 个曝光长度），也就是写在曝光结束时或更晚；曝光中点（−0.5）相差 (−0.5 + 1.02) ÷ 0.22 = 2.4σ。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-1-0-masn01-raw-frames.svg" width="720" alt="A raw MASN01 frame, how stars are found in it, its header, and five frames of one night"></p>

**Figure 3.1-0.** Where the numbers of this section come from. A: one raw frame of the MASN01 all-sky camera (2024-01-11 00:59:53 UTC), stretched for display, and beside it what the star finder sees (each pixel's excess over the local background, in units of the noise); the points it found, those within 70° of the zenith that are used, and the horizon band that measures the camera's turn. B: one star at full resolution, with the boxes for the background, the peak and the fitted centre, and the arithmetic step by step. C: the frame's header as written; only the time and the exposure are used, not the camera's own pointing or site values. D: the five frames of the night, with three stars followed around the fixed point.<br>
**图 3.1-0** 本节数字从哪里来。A：MASN01 全天相机的一帧原始图像（2024-01-11 00:59:53 UTC，为显示做了拉伸），旁边是找星程序看到的样子（每个像素超出局部背景多少，以噪声为单位）；找到的点、离天顶 70° 以内实际使用的点，以及用来测相机转动的地平线带。B：一颗星的原始像素，标出背景框、峰值框与拟合中心框，并逐步写出算式。C：这一帧的文件头原文；只用时间与曝光时长，不用相机自带的指向和站点数值。D：这一夜的五帧，跟踪三颗星绕不动点转动。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-1a-masn01-night.svg" width="720" alt="One night of stars from the MASN01 camera, fitted by one rigid rotation"></p>

**Figure 3.1a.** Our data. Open circles: the stars found in the five frames of 2024-01-11 (01:00 to 09:00 UTC), in the camera's pixels. Green: one rigid sphere turning about one point, fitted to all of them, with its motion through the night sped up to 16 s. Only the point marked with a cross does not move.<br>
**图 3.1a** 我们的数据。空心圆：2024-01-11（01:00 至 09:00 UTC）五帧中找到的星，按相机的像素位置画出。绿色：拟合所有这些点的同一个刚性球面绕一点转动，整夜的运动加速为 16 秒。只有十字标出的那一点不动。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-1c-counting-turns.svg" width="720" alt="The stars run ahead of the clock by about one degree a day"></p>

**Figure 3.1c.** Our data. For each frame: how many degrees the stars have turned beyond one turn per 86 400 s of clock time. If the sky turned once per clock day, every point would lie on the dashed line. Instead they climb by about 0.985° a day: 360° × 235.8 s / 86 164.2 s = 0.985° (235.8 s is how much shorter the stellar day is; see the result below). Below: what is left after the straight-line fit; the hollow point is the frame dropped by the horizon check.<br>
**图 3.1c** 我们的数据。对每一帧：在每 86 400 秒钟表时间转一圈之外，恒星还多转了多少度。若天空每个钟表日转一圈，所有点都会落在虚线上；实际上它们每天上升约 0.985°：360° × 235.8 秒 ÷ 86 164.2 秒 = 0.985°（235.8 秒是恒星日比钟表日短的量，见下面的结论）。下图：直线拟合之后剩下的部分；空心点是被地平线检验剔除的那一帧。

**Result.** The sky turns once every

> **T★ = 86 164.2 s**, between **86 163.11 and 86 165.33 s**,

shorter than the clock's day by 86 400 s − 86 164.2 s = 235.8 s, that is 3 min 55.8 s. We call this the **stellar day** (*sidereal day*). It is a certain entry of the ledger (`z11.sky_rotation`), with the three ways it could fail named: the camera's clock is wrong by more than 2 s at a frame; the horizon misjudges the camera's turning by more than five times its measured error at a frame; or the stars move on the sphere by more than 40″ within the year (section 3.3 will show they do move, by about half that). The interval is not just "five standard deviations": it adds the worst case of all three bounds, frame by frame. Most of its width comes from the horizon: the half-width is 5 × 0.025 s (statistical) + 0.98 s (the three bounds) = 1.11 s, and 0.95 s of that is the horizon (the full width is 86 165.33 − 86 163.11 = 2.22 s), so a better measurement of the camera's turning is the way to a narrower day. Leaving out any one frame keeps the value inside. For comparison, the International Earth Rotation Service gives 86 164.09 s, a day counted against the equinox, which is 0.008 s shorter than the day against the stars. It lies inside.

**结论。** 天空每隔

> **T★ = 86 164.2 秒**转一圈，在 **86 163.11 与 86 165.33 秒之间**，

比钟表的一天短 86 400 秒 − 86 164.2 秒 = 235.8 秒，即 3 分钟 55.8 秒。我们把它叫作**恒星日**（sidereal day）。它是账本中的一个确定条目（`z11.sky_rotation`），并点明了它可能失败的三种方式：相机时钟在某一帧上误差超过 2 秒；地平线在某一帧上对相机转动的测量误差超过其实测误差的五倍；或者一年之内恒星在球面上移动超过 40″（3.3 节会表明它们确实在动，幅度约为它的一半）。这个区间不只是"五倍标准差"：它还逐帧加上了三个界限的最坏情形。区间的宽度大部分来自地平线：半宽 = 5 × 0.025 秒（统计）+ 0.98 秒（三个界限）= 1.11 秒，其中 0.95 秒来自地平线（全宽是 86 165.33 − 86 163.11 = 2.22 秒），所以要让恒星日更窄，出路是更好地测量相机的转动。逐一去掉任何一帧，值都仍在区间内。作为对照，国际地球自转服务（IERS）给出 86 164.09 秒，这是以春分点计的日，比相对恒星的日短 0.008 秒。它在区间之内。

<details><summary><b>Process note · 过程注</b></summary>

For the stellar day, the comparison with the International Earth Rotation Service was made only after the fit. Two rules written in advance did not survive contact with the data: "every residual below 0.1°" (0.1° / 0.17° per pixel = 0.6 pixel) and a 0.02° allowance for the camera's mount. An independent review then found that the first replacement did not fully hold together. All of this is disclosed in the [study README, section 4.7, amendments 5a and 5b](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md).

对恒星日，与国际地球自转服务（IERS）的比较是在拟合完成之后才做的。事先写下的两条规则在数据面前没有站住："每个残差都小于 0.1°"（0.1° ÷ 每像素 0.17° = 0.6 像素），以及给相机支架留的 0.02° 余量。随后的独立审稿又发现，第一次替换的做法并不完全自洽。这一切都公开披露在[研究 README 第 4.7 节，修订 5a 与 5b](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md) 中。

</details>

Why is it shorter than the clock's day? The clock's day is set by the Sun: noon to noon. If the Sun stayed among the same stars, the two days would be equal. They differ because the Sun drifts among the stars, which section 3.2 measures. If the Sun goes once around the sky in a year, the sky must turn once more per year relative to the stars than relative to the Sun. That is a prediction: section 3.2 will measure the year and check it against T★.

为什么它比钟表的一天短？钟表的一天由太阳决定：从正午到正午。如果太阳一直停在同一些恒星之间，两种日就一样长。它们不同，是因为太阳在恒星之间漂移，这在 3.2 节测量。如果太阳一年在天上绕一整圈，那么天空一年里相对恒星就必然比相对太阳多转一圈。这是一个预言：3.2 节会测出一年的长度，并用 T★ 来检验它。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-1b-sidereal-vs-solar-day.svg" width="720" alt="Why a sidereal day is shorter than a solar day"></p>

**Figure 3.1b (schematic).** Seen from above, the Earth spins while it goes round the Sun. Watch the green marker: it faces the distant star again (grey) a little before it faces the Sun again (gold). In this sped-up year of 4 solar days the Earth turns 5 times against the stars.<br>
**图 3.1b（示意）** 从上方看，地球一边自转一边绕太阳公转。看绿色标记：它重新对准远方恒星（灰色）总比重新对准太阳（金色）早一点。在这个加速演示的、只有 4 个太阳日的一年里，地球相对恒星转了 5 圈。

**Noon to noon is not the same every day.** The argument above is about the whole year: in one year the sky turns 366.24 times against the stars and 365.24 times against the Sun. Day by day, what sets the time from one noon to the next is how far the Sun moves east among the stars that day, measured along the equator (its gain in right ascension, Δα). Noon is the moment the Sun crosses the meridian, the north–south line overhead; how high the Sun stands does not change that moment. After one stellar day the Earth faces the same stars again, and it must turn a further Δα before the Sun is back on the meridian (Figure 3.1d). The Earth turns 360° in 86 164.09 s, so each degree takes 86 164.09 s ÷ 360 = 239.34 s.

Δα changes through the year, for two reasons. First, the Earth's path is an ellipse: early in January the Earth is nearest the Sun and the Sun moves fastest among the stars, about 1.02° a day; early in July it moves slowest, about 0.95° a day. Section 3.2 measures this from our own frames: the ratio of the fastest to the slowest daily motion is ρ = 1.069. Second, the Sun's path is tilted 23.44° to the equator (a cited value; this chapter does not measure it). Near the equinoxes the Sun moves partly north or south, so less of its motion counts along the equator; near the solstices it moves parallel to the equator, at a point where the circles of right ascension lie closer together, so more of its motion counts. Together they make the day from noon to noon about 21 s shorter than 86 400 s in mid-September and about 30 s longer around December 22 (Figure 3.1e).

Every one of these days is still longer than the stellar day. Δα is never smaller than about 0.896° a day, and 0.896° × 239.34 s/° = 214.5 s. So the shortest day from noon to noon, about 86 379 s, is still more than 200 s longer than the stellar day, 86 164 s. The clock's 86 400 s is the average over the year. The daily differences of tens of seconds add up: a sundial runs up to 16.4 min ahead of the clock in early November and up to 14.2 min behind it in February. This difference is called the equation of time.

**一天从正午到正午并不总是一样长。** 上面的论证说的是整年：一年里天空相对恒星转 366.24 圈，相对太阳转 365.24 圈。具体到某一天，决定两次正午之间间隔的，是那一天太阳在恒星之间往东挪了多远，沿赤道量（即它的赤经增加量 Δα）。正午是太阳过子午线（头顶上的南北方向线）的时刻；太阳高还是低，不改变这个时刻。一个恒星日之后，地球重新对准同一批恒星，还要再转 Δα，太阳才回到子午线上（图 3.1d）。地球 86 164.09 秒转 360°，所以每转 1° 需要 86 164.09 秒 ÷ 360 = 239.34 秒。

Δα 一年里在变，有两个原因。第一，地球的路径是椭圆：一月初地球离太阳最近，太阳在恒星间走得最快，每天约 1.02°；七月初走得最慢，每天约 0.95°。3.2 节用我们自己的帧测出了这一点：每天移动最快与最慢之比 ρ = 1.069。第二，太阳的路径与赤道成 23.44° 的倾角（引用值，本章没有测）。在春分、秋分附近，太阳的移动有一部分是往南或往北，沿赤道计入的就少；在夏至、冬至附近，它平行于赤道移动，而且所在之处的赤经圈彼此靠得更近，计入的就多。两个原因合起来，九月中旬一天从正午到正午比 86 400 秒短约 21 秒，12 月 22 日前后长约 30 秒（图 3.1e）。

这些日子每一天都仍比恒星日长。Δα 每天从不小于约 0.896°，而 0.896° × 239.34 秒/度 = 214.5 秒。所以最短的一天从正午到正午约 86 379 秒，仍比恒星日 86 164 秒长 200 多秒。钟表的 86 400 秒是全年的平均。每天几十秒的差会累积起来：日晷在十一月初比钟表最多快 16.4 分钟，在二月最多慢 14.2 分钟。这个差叫作时差（equation of time）。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-1d-facing-south.svg" width="720" alt="Facing south at 40 degrees north on December 20: after one stellar day a star is back on the meridian while the Sun is still to the east"></p>

**Figure 3.1d.** Facing south at 40° N on December 20, with angles across the sky drawn 20 times larger. Left: one stellar day after yesterday's noon, the star that crossed the meridian with the Sun is back on it, while the Sun is still 1.110° to the east. Right: 1.110° × 239.34 s/° = 266 s later the Sun crosses the meridian. That is today's noon, 24 h 0 min 29.8 s after yesterday's.<br>
**图 3.1d** 北纬 40°、12 月 20 日面朝正南，天空中的角度放大 20 倍画。左：昨天正午之后一个恒星日，与太阳一起过子午线的那颗星已经回到子午线上，太阳却还在东边 1.110°。右：再过 1.110° × 239.34 秒/度 = 266 秒，太阳过子午线，这才是今天的正午，距昨天正午 24 小时 0 分钟 29.8 秒。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-1e-solar-day-length.svg" width="720" alt="The length of each day from noon to noon through a year, its two causes, and the equation of time"></p>

**Figure 3.1e.** A: how much longer than 86 400 s each day is, from noon to noon, through 2026. The two dashed curves each keep only one cause: the ellipse or the tilt. B: the range of real days, 86 379–86 430 s, against the stellar day. C: the daily differences added up, the equation of time. The Sun's place comes from the Astronomical Almanac's low-precision formula (cited, for illustration only, not an input of the study). Its ellipse term gives ρ = 1.0691, the same as section 3.2's measured 1.0691.<br>
**图 3.1e** A：2026 年每一天从正午到正午比 86 400 秒长多少。两条虚线各只保留一个原因：椭圆，或倾斜。B：真实的日的范围 86 379–86 430 秒，与恒星日对照。C：每天的差累积起来，即时差。太阳位置取自《天文年历》的低精度公式（引用，只作图示，不是研究的输入）。它的椭圆项给出 ρ = 1.0691，与 3.2 节实测的 1.0691 相同。

### 3.2 The Sun drifts among the stars · 太阳在恒星之间漂移

**What we observe.** Stars cannot be seen next to the Sun from the ground, so we use a camera that blocks the Sun: LASCO C3, a coronagraph on the spacecraft SOHO, which, as its operators describe it, orbits near a point between the Earth and the Sun. A disc, the occulter, covers the Sun and a little more; around it the camera sees the faint outer glow of the Sun and the stars behind it, out to about 8° from the Sun (by the scale found in step 2). We took one frame every 4 days from 2020-01-01 to 2021-01-31, 100 frames from a public archive (Helioviewer). From each frame we use only the pixels and the time it was taken. The archive also writes where the Sun's centre should be and how the camera is rolled, computed from SOHO's orbit and attitude; we do not use those numbers in the analysis, because they already contain the answer we are after. In each frame a program finds about 300 points of light and fits a circle to the edge of the occulter's shadow; the circle's centre marks the Sun.

**我们观察到什么。** 在地面上看不到太阳旁边的恒星，所以我们用一台挡住太阳的相机：LASCO C3，SOHO 飞船上的日冕仪（coronagraph）；按其运行方的说法，SOHO 在地球与太阳之间的一点附近绕行。一块圆盘（遮光板，occulter）挡住太阳和它周围的一小圈；圆盘四周，相机看到太阳暗弱的外层光晕以及它后面的恒星，一直到离太阳约 8°（按第 2 步得到的尺度）。我们从公开档案（Helioviewer）取了 2020-01-01 到 2021-01-31 每 4 天一帧，共 100 帧。每帧只用像素和拍摄时刻。档案里还写着太阳中心应在哪里、相机怎样滚转，那是由 SOHO 的轨道与姿态算出来的；分析中我们不用这些数，因为它们已经包含了我们要找的答案。程序在每帧里找出约 300 个光点，并给遮光板阴影的边缘拟合一个圆；圆心标出太阳。

**What follows from it, step by step.**

1. *The stars move together; the Sun stays.* Take two frames four days apart (Figure 3.2a). About 40 points are found in both, and one shift with a slight turn carries the first set onto the second to 0.3–0.6 pixel: the stars move as one pattern. The occulter, and the Sun behind it, stay at the centre of the picture. So relative to the stars, the Sun has moved, about 250 pixels in four days (4 × 0.986° = 3.94° = 3.94 × 3600″ = 14 200″, and 14 200″ / 57.07″ per pixel (step 2) = 249).
2. *All frames at once.* Every pair of neighbouring frames, every pair eight days apart, and the frames a year apart are tied together by the stars they share: 7 500 star pairs in all. One fit finds where every frame was pointing on the sky, how the lens bends the edges of the field (one term), and how many degrees one pixel spans. It misses by 0.24 pixel (root mean square). The pixel scale comes out of the fit itself, because the frames go once around the whole sky and must close up: 57.07″ per pixel. The scale the archive writes is not used.
3. *Where the Sun is among the stars.* The occulter's centre, carried through each frame's pointing, gives the Sun's direction against the stars for all 100 frames. That centre is not perfect: from frame to frame it scatters by about 47″ around a smooth path, either because the occulter really drifts on the Sun or because its edge is hard to measure in these compressed images. We cannot tell which, so the errors below are taken from that scatter itself.
4. *The year.* The frames of late December 2020 and early January 2021 show the same stars as the first frames of January 2020. Matched directly, they show how far the Sun is from where it stood among those stars a year earlier (Figure 3.2c, top). The offset is zero after P = 365.335 days, from 22 such pairings. This is the **sidereal year**: the time the Sun takes to return to the same stars.
5. *A great circle.* The Sun's 100 positions lie close to one great circle of the sky (the **ecliptic**). Their distance from it (Figure 3.2c, bottom) is not random: it swings by ±255″ (255″ / 3600″ per degree = 0.07°) with a period near 180 days. With that half-year swing removed, no position is more than 0.034° from the great circle. The swing has a cause we can name but not yet test: according to its operators, SOHO itself circles a point between the Earth and the Sun every 178 days and also moves across that plane (quoted, not measured here), so the Sun seen from SOHO shifts back and forth. One year of data cannot tell this apart from a real half-year wobble of the Sun.
6. *The pace.* Along the great circle, the Sun's position λ (its **ecliptic longitude**) grows by 360° per year, but not evenly (Figure 3.2b): the measured four-day steps range from about 0.94° to 1.02° a day. A fit of λ(t) with one yearly term and one half-year term (period free between 150 and 200 days; it comes out at 180 days, the same swing as in step 5) leaves 47″ (root mean square). The yearly term alone is fastest in early January (1.019° a day) and slowest in early July (0.953° a day). Call the ratio of its fastest to slowest daily motion **ρ** ("rho"); the subscript in ρ₁ marks that it comes from the yearly term alone, and wherever this chapter writes ρ for the measurement it means ρ₁: ρ₁ = 1.019 / 0.953 ≈ 1.069; unrounded, ρ₁ = 1.0691 ± 0.0002.
7. *Checking the stellar day.* Two measured numbers meet here. T★ = 86 164.2 s is the stellar day of section 3.1: the time the whole sky takes to turn once relative to the stars. P is the sidereal year of step 4: the time the Sun takes to come back to the same stars, measured as 365.335 days. Section 3.1 predicted that in one year the sky turns once more relative to the stars than relative to the Sun. In a time P the sky turns P / T★ times relative to the stars and P / 86 400 s times relative to the Sun (the clock's day, from noon to noon on average). So P / T★ − P / 86 400 s = 1. Multiplying both sides by T★ × 86 400 s gives P × (86 400 s − T★) = T★ × 86 400 s, so P = T★ × 86 400 s / (86 400 s − T★). Dividing by 86 400 s per day gives P in days: P = T★ / (86 400 s − T★) = 86 164.2 s ÷ 235.8 s = 365.4 days. With the two ends of T★: 86 163.11 s ÷ 236.89 s = 363.7 days and 86 165.33 s ÷ 234.67 s = 367.2 days. The measured P = 365.335 days lies between them. The same check gives the direction, under one premise we name rather than earn: that the clock's day is the Sun's day (civil time is kept in step with the Sun; quoted, not measured here). Then the stellar day is the shorter one, so the Sun falls behind the stars; it moves among them against their daily turning, that is, **eastward**. Because of that premise, the ledger entry below does not state the direction.

**一步一步，由此能推出什么。**

1. *恒星一起移动，太阳不动。* 取相隔四天的两帧（图 3.2a）。约 40 个光点在两帧中都能找到，一个平移加上微小的转动就把第一组点送到第二组上，偏差 0.3–0.6 像素：恒星作为同一个图案移动。遮光板以及它后面的太阳，始终在画面中心。所以相对恒星，太阳动了，四天约 250 像素（4 × 0.986° = 3.94° = 3.94 × 3600″ = 14 200″，再除以每像素 57.07″（第 2 步）得 249）。
2. *所有帧一起拟合。* 每一对相邻帧、每一对相隔八天的帧，以及相隔一年的帧，由它们共有的星连在一起：共 7 500 个星对。一次拟合求出每帧在天空中指向哪里、镜头怎样弯曲视场边缘（一项），以及一个像素张多少度。偏差为 0.24 像素（均方根）。像素尺度由拟合本身给出，因为这些帧绕整个天空一圈，必须首尾闭合：每像素 57.07″。档案写下的尺度没有用。
3. *太阳在恒星之间的位置。* 遮光板中心经每帧的指向转出，给出 100 帧中太阳相对恒星的方向。这个中心并不完美：它在帧与帧之间围绕一条光滑路径散布约 47″，可能是遮光板真的在太阳上漂移，也可能是在这些压缩图像中它的边缘难以测准。我们分不清是哪一种，所以下面的误差就取自这一散布本身。
4. *一年。* 2020 年 12 月底与 2021 年 1 月初的帧，显示的是 2020 年 1 月最初几帧中的同一批恒星。直接匹配，就看出太阳离一年前它在这些恒星之间站的位置有多远（图 3.2c 上）。22 个这样的配对表明，经过 P = 365.335 天，偏移为零。这就是**恒星年**（sidereal year）：太阳回到同一批恒星旁所需的时间。
5. *一个大圆。* 太阳的 100 个位置靠近天空中的同一个大圆（**黄道**，ecliptic）。它们离这个大圆的距离（图 3.2c 下）不是随机的：以接近 180 天的周期摆动 ±255″（255″ ÷ 每度 3600″ = 0.07°）。去掉这个半年摆动后，没有一个位置离大圆超过 0.034°。这一摆动有一个我们能点名、但还不能检验的原因：据其运行方的说法，SOHO 自己每 178 天绕地球与太阳之间的一点转一圈，并在那个平面两侧来回（引用，不是这里测得的），所以从 SOHO 看，太阳来回移动。一年的数据分不清这一点与太阳自己真正的半年摆动。
6. *步调。* 沿着这个大圆，太阳的位置 λ（**黄经**，ecliptic longitude）一年增加 360°，但并不均匀（图 3.2b）：测得的四天步长从每天约 0.94° 到 1.02° 不等。用一个一年项与一个半年项（周期在 150 到 200 天之间自由，拟合得 180 天，正是第 5 步的摆动）拟合 λ(t)，剩下 47″（均方根）。只看一年项，一月初最快（每天 1.019°），七月初最慢（每天 0.953°）。把它每日移动最快与最慢之比记作 **ρ**；ρ₁ 的下标表示它只取一年项，本章凡写 ρ 指这次测量时，都是 ρ₁：ρ₁ = 1.019 ÷ 0.953 ≈ 1.069；不取整为 ρ₁ = 1.0691 ± 0.0002。
7. *检验恒星日。* 这里要把两个测得的数放在一起。T★ = 86 164.2 秒是 3.1 节的恒星日：整个天空相对恒星转一圈所需的时间。P 是第 4 步的恒星年：太阳回到同一批恒星旁所需的时间，测得 365.335 天。3.1 节预言：一年里天空相对恒星比相对太阳多转一圈。在时间 P 内，天空相对恒星转 P / T★ 圈，相对太阳转 P / 86 400 秒 圈（钟表的一天，即平均的正午到正午）。所以 P / T★ − P / 86 400 秒 = 1。两边乘以 T★ × 86 400 秒，得 P × (86 400 秒 − T★) = T★ × 86 400 秒，所以 P = T★ × 86 400 秒 / (86 400 秒 − T★)。再除以每天 86 400 秒，得到以天计的 P：P = T★ / (86 400 秒 − T★) = 86 164.2 秒 ÷ 235.8 秒 = 365.4 天。取 T★ 的两端：86 163.11 秒 ÷ 236.89 秒 = 363.7 天，86 165.33 秒 ÷ 234.67 秒 = 367.2 天。测得的 P = 365.335 天落在两者之间。同一个检验还给出方向，但要用一个我们点名而非挣得的前提：钟表的一天就是太阳的一天（民用时与太阳保持一致；引用，不是这里测得的）。这样，恒星日是较短的那个，所以太阳落在恒星后面；它在恒星之间逆着恒星的周日转动而行，也就是**向东**。由于这个前提，下面的账本条目不陈述方向。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-2-0-lasco-raw-frames.svg" width="720" alt="A raw LASCO C3 frame, the stars found in it, the occulter fit, its header, and the hundred frames used"></p>

**Figure 3.2-0.** Where the numbers of this section come from. A: one raw LASCO C3 frame (2020-01-01 11:54:07), stretched for display, and the star finder's view with the occulter, the region kept clear around it and the pylon. B: the circle fitted to the occulter's edge, which fixes where the Sun is in every frame, with the edge pixels used and cut. C: one star at full resolution. D: the header as written; only the date and time are used, not the pipeline's own pointing (CRPIX, CROTA, CDELT). E: when the hundred frames were taken, and four of them.<br>
**图 3.2-0** 本节数字从哪里来。A：LASCO C3 的一帧原始图像（2020-01-01 11:54:07，为显示做了拉伸），以及找星程序看到的样子：遮挡盘、它周围留空的区域和支架。B：拟合遮挡盘边缘的圆，它确定每一帧中太阳的位置；标出使用与剔除的边缘像素。C：一颗星的原始像素。D：文件头原文；只用日期与时刻，不用管线自己的指向（CRPIX、CROTA、CDELT）。E：一百帧的拍摄时间，以及其中四帧。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-2a-lasco-four-days.svg" width="720" alt="Four days of LASCO C3: the stars slide past the occulted Sun"></p>

**Figure 3.2a.** Our data. Two LASCO C3 frames four days apart (2020-01-01 and 01-05). Green: the stars found in both, sliding from their first to their second positions (sped up to 4 s). The dark disc is the occulter; the gold ring marks its centre, where the Sun is. Relative to the stars, the Sun moves the other way.<br>
**图 3.2a** 我们的数据。相隔四天的两帧 LASCO C3（2020-01-01 与 01-05）。绿色：两帧都找到的星，从第一帧的位置滑到第二帧的位置（加速为 4 秒）。黑色圆盘是遮光板；金色圆圈标出它的中心，即太阳所在。相对恒星，太阳朝相反方向移动。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-2b-sun-speed-2020.svg" width="720" alt="The Sun's daily motion among the stars through 2020"></p>

**Figure 3.2b.** Our data. Dots: how far the Sun moved per day between neighbouring frames. Green: the fitted law. Dashed: its yearly term alone, whose fastest and slowest values give ρ.<br>
**图 3.2b** 我们的数据。点：相邻两帧之间太阳每天移动的度数。绿色：拟合出的规律。虚线：只取其中的一年项，它的最快与最慢之比给出 ρ。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-2c-year-and-great-circle.svg" width="720" alt="The year from the stars, and the great circle"></p>

**Figure 3.2c.** Our data. Top: for frames a year apart, the Sun's offset from its place among the same stars, against the days between the two frames; it is zero after the sidereal year. The shaded band is the interval. Bottom: the Sun's distance from one great circle through 2020, and the half-year swing.<br>
**图 3.2c** 我们的数据。上：相隔一年的帧中，太阳相对它在同一批恒星之间位置的偏移，对两帧相隔的天数作图；经过一个恒星年偏移为零。阴影带是区间。下：2020 年太阳离同一个大圆的距离，以及半年摆动。

**Result.** Seen from SOHO in 2020, the Sun moves among the stars along a great circle, apart from a half-year swing of 255″ across it, and comes back to the same stars after

> **P = 365.335 days**, between **364.78 and 365.89 days**;

the ratio of its fastest to slowest daily motion is **ρ₁ = 1.069**, and below **1.122** with every allowance. It is a certain entry of the ledger (`z11.sun_motion`), with the two ways it could fail named: the camera's scale or distortion changed during 2020 by more than one part in a thousand (fitted quarter by quarter, it changed by less than 3 parts in 10 000; with 5 standard deviations added, less than 6.1 in 10 000), or SOHO let the occulter drift off the Sun's centre by more than 1′ (one arcminute) between frames of the same roll state. The interval for P is wide on purpose: 365.335 ± (5 × 0.006 + 0.52) = 365.335 ± 0.55 days, rounded outward. The statistical error is only 0.006 days; most of the width (0.52 days) is the largest shift that the half-year swing could give the moment of return, because we cannot tell whether the swing belongs to the Sun or to SOHO. The bound on ρ adds three things to the measured value: five standard errors (5 × 0.00024 = 0.0012), a margin of 0.03 for systematic error, and the swing's largest possible effect, 0.021: 1.0691 + 0.0012 + 0.03 + 0.0210 = 1.1213, rounded up to 1.122. For comparison, the International Earth Rotation Service gives 365.256 days for the Earth's sidereal year, inside the interval.

**结论。** 从 SOHO 看，2020 年太阳在恒星之间沿一个大圆移动（除去横向 255″ 的半年摆动），经过

> **P = 365.335 天**回到同一批恒星旁，在 **364.78 与 365.89 天之间**；

它每日移动最快与最慢之比 **ρ₁ = 1.069**，加上全部余量后低于 **1.122**。它是账本中的一个确定条目（`z11.sun_motion`），点明了它可能失败的两种方式：相机的尺度或畸变在 2020 年内变化超过千分之一（逐季度拟合，变化不到万分之三；加上 5 倍标准差，不到万分之 6.1）；或者 SOHO 让遮光板在同一滚转状态的帧与帧之间偏离太阳中心超过 1′（1 角分）。P 的区间是有意取宽的：365.335 ± (5 × 0.006 + 0.52) = 365.335 ± 0.55 天，向外取整。统计误差只有 0.006 天；宽度的大部分（0.52 天）是半年摆动能给回归时刻造成的最大移动，因为我们分不清这个摆动属于太阳还是属于 SOHO。ρ 的上界在测得值上加了三项：五个标准误差（5 × 0.00024 = 0.0012）、系统误差余量 0.03，以及摆动可能造成的最大影响 0.021：1.0691 + 0.0012 + 0.03 + 0.0210 = 1.1213，向上取整为 1.122。作为对照，国际地球自转服务给出地球的恒星年 365.256 天，在区间之内。

Two numbers from this section feed the distance in section 7: P and ρ.

本节有两个数用于第 7 节的距离：P 与 ρ。

<details><summary><b>Aside · 旁注: the Sun's sign and the constellations · 太阳星座与星座</b></summary>

"The Sun is in Aries" describes the drift measured in this section: the Sun's place among the stars along the great circle. Astrology's twelve signs, however, are 30° pieces of that circle counted from the March equinox, not from the stars. The equinox itself slides west among the stars by about 50″ a year (one degree in about 72 years, a full turn in about 25 800 years; cited values, not measured here). This slow turn is the same reason section 3.1's day counted against the equinox is 0.008 s shorter than the day against the stars. Since the signs were fixed about two thousand years ago, they have slid about 24° from the stars they were named after. So from March 21 to April 19, the sign called Aries, the Sun stands mostly in front of the stars of Pisces.

The constellations the International Astronomical Union draws are also unequal in width. Along the Sun's path the Sun spends about 45 days in Virgo but only about 7 in Scorpius, and it crosses a thirteenth constellation, Ophiuchus, from about November 29 to December 17. The signs, by contrast, are equal in angle but not in time: from the Almanac formula used for Figure 3.1e (cited), the Sun spends 29.4 days in Capricorn, around the turn of the year when the Earth is nearest the Sun, and 31.4 days in Cancer, around early July. 31.4 days ÷ 29.4 days ≈ 1.07, the same unevenness as the ρ = 1.069 measured above. A "moon sign" uses the same twelve pieces for the Moon, which crosses all of them in about 27.3 days.

"太阳在白羊座"说的正是本节测的漂移：太阳沿那个大圆在恒星之间的位置。但占星的十二星座是把这个大圆从三月的春分点起每 30° 切一段，起点是春分点，不是恒星。春分点本身每年在恒星之间往西滑约 50″（约 72 年 1 度，约 25 800 年一整圈；引用值，这里没有测）。这个缓慢的转动，也正是 3.1 节以春分点计的日比相对恒星的日短 0.008 秒的原因。十二星座约两千年前定下，至今已相对它们得名的那些恒星滑开约 24°。所以 3 月 21 日到 4 月 19 日，即叫作白羊座的那一段，太阳大部分时间其实在双鱼座的恒星前面。

国际天文学联合会划定的星座宽窄也不一样。沿着太阳的路径，太阳在室女座约 45 天，在天蝎座只约 7 天，还要在约 11 月 29 日到 12 月 17 日穿过第十三个星座：蛇夫座。反过来，十二星座角度相等，时间却不等：按图 3.1e 所用的《天文年历》公式（引用），太阳在摩羯座 29.4 天（年初前后，地球离太阳最近），在巨蟹座 31.4 天（七月初前后）。31.4 天 ÷ 29.4 天 ≈ 1.07，正是上面测得的 ρ = 1.069 那种不均匀。"月亮星座"是用同样的十二段来数月亮的位置，月亮约 27.3 天走完全部十二段。

</details>

<details><summary><b>Process note · 过程注</b></summary>

For the year and ρ, the comparison with the International Earth Rotation Service was made only after the fit. Rules written in advance did not all survive the data: the processed images had already been turned upright, so the spacecraft's roll had to be read from the occulter's support arm instead; and one great circle alone leaves 0.106°, just over the pre-set 0.1°, until the half-year swing is taken out as it already was for λ. All of this is disclosed in the [study README, section 4.7, amendment 5c](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md). The first version of section 7 used other values for these two numbers, the IERS year and ρ from an ephemeris; the values measured here agree with them, and section 7 has since been rebuilt on the values of this section.

对恒星年与 ρ，与国际地球自转服务的比较是在拟合完成之后才做的。事先写下的规则并没有全部经受住数据：处理过的图像已经被转正，所以飞船的滚转只好改由遮光板的支撑臂读出；只用一个大圆时剩下 0.106°，略超事先定的 0.1°，直到像对 λ 那样去掉半年摆动。这一切都公开披露在[研究 README 第 4.7 节，修订 5c](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md) 中。第 7 节的第一版对这两个数用的是别的值，即 IERS 的年与历表给出的 ρ；这里测得的值与它们一致，而第 7 节此后已改用本节的值重建。

</details>

### 3.3 Every star traces a small loop · 每颗恒星画出一个小圈

**What we observe.** From 1727 to 1747 James Bradley watched the stars that pass almost overhead at Wanstead, near London, with a **zenith sector**: a telescope 12½ feet long, hung so that a plumb line marks the vertical, able to look only within about 6° of the zenith. Each night a star crossed the meridian, he set the telescope to a dot on its graduated arc and read with a micrometer screw how far the star stood from that dot. In 1838 Busch printed every reading with its date (Table V of his *Reduction of the observations made by Bradley at Kew and Wansted*). An earlier instrument at Kew, Samuel Molyneux's, gives γ Draconis through 1726 and 1727. We use only two of Busch's columns, the date and the micrometer reading. They come from two scans of the book, each read by its own OCR, and a third text. Every disagreement is settled on the page images and Busch's own printed corrections are applied: 2 004 rows. His other columns, which reduce each reading with an assumed constant of aberration, are his model, and their values are not used. One division of the micrometer is 0.98886″, Bradley's own calibration of 1747.

**我们观察到什么。** 1727 到 1747 年，詹姆斯·布拉德雷（James Bradley）在伦敦附近的 Wanstead 观察几乎从头顶经过的恒星。他用的是**天顶扇形仪（zenith sector）**：一架 12½ 英尺长的望远镜，悬挂起来，由铅垂线标出竖直方向，只能看天顶附近约 6° 以内。一颗星每晚过子午线时，他把望远镜对准弧上的一个点，用测微螺旋读出星离这个点多远。1838 年 Busch 把每一个读数连同日期印了出来（他的《布拉德雷在 Kew 与 Wansted 的观测的归算》表 V）。更早在 Kew 的一台仪器，即 Samuel Molyneux 的那台，给出 1726 与 1727 年的 γ Draconis。我们只用 Busch 的两列：日期与测微器读数。它们取自这本书的两份扫描（各有自己的 OCR）与第三份文本；每一处不一致都对着页面图像解决，并用上 Busch 自己印出的勘误，共 2 004 行。他的其余各列用一个假定的光行差常数归算每个读数，那是他的模型，其数值不用。测微器 1 格 = 0.98886″，是布拉德雷 1747 年自己的标定。

**What follows from it, step by step.**

1. *The reading has no sign.* The printed reading is a distance from the dot, always positive. At Kew in June 1726 γ Draconis drifts down to 0.23 division and climbs again (Figure 3.3a): the star crossed its dot and the reading folded. Busch's last two columns, built from the reading and his model, record which side the star was on: his "reduced" value equals the reading plus or minus his correction, and the sign shows the side. We take only that sign from his arithmetic. Where a precessing star moved past one 5′ dot, Bradley set the sector at the next one; this happens once (ζ Ursae Majoris, 1740), and Busch's columns record the 300″ step too (5′ = 5 × 60″ = 300″). With the side restored, each series is smooth.
2. *Each star swings once a year.* We use the stars within 3° of the zenith with at least 40 readings: seven stars, 880 readings. Remove from each star a slow drift (a parabola over the twenty years and one long wave, period free between 10 and 30 years), and one offset for each of Bradley's four periods between adjustments of the instrument. What remains swings once a year, by 10″ to 20″ to either side (Figure 3.3b). The size and the timing differ from star to star, and change smoothly with the star's right ascension.
3. *One law fits all.* Suppose every star is pushed by one and the same small vector, κ times a unit vector u(t) that turns once a year in some plane, and that what the sector measures is the part of that push along the star's north. Then stars in different directions see different amounts at different times, which is exactly what step 2 shows. One κ, one plane and one period are fitted to all seven stars at once (with a term for the yearly change of refraction with the temperature): κ = 20.05″ ± 0.06″, the period 365.28 ± 0.05 days, and 0.73″ left over (rms), about what one reading is worth. The plane's pole lies 23.07° from the celestial pole.
4. *Star by star.* Each star fitted alone, with the plane and period held, gives its own κ between 19.20″ and 20.45″. All agree with the common κ within their errors (Figure 3.3c).
5. *Checks.* The yearly period found in Bradley's stars, 365.28 ± 0.05 days, falls inside section 3.2's interval for P, the sidereal year (the Sun's return to the same stars), 364.78–365.89 days, measured 280 years later with a different instrument and different stars. At Kew, Molyneux's instrument gives κ = 20.19″ ± 0.21″ from γ Draconis. Synthetic readings at Bradley's dates, with κ = 20″ put in, return 19.997″ ± 0.054″. Readings dated 1 January to 24 March fit as well as the rest; counted as Old-Style years (moved a year later) they would fit eleven times worse.
6. *What the data cannot separate.* All seven stars lie within 3° of the same declination. A yearly change of the instrument itself, the same for every star, would look almost like the part of the push along the celestial pole. We checked this from the dates and positions alone, before fitting any reading: the two cannot be told apart. So the result names it as a way it could fail.

**由此一步一步得到什么。**

1. *读数没有符号。* 印出的读数是到那个点的距离，总是正的。1726 年 6 月在 Kew，γ Draconis 的读数降到 0.23 格又回升（图 3.3a）：星越过了它的点，读数折了回来。Busch 的最后两列由读数与他的模型算出，记下了星在哪一侧：他的"归算值"等于读数加或减他的改正，符号就表明了哪一侧。我们只从他的算术中取这个符号。岁差带着一颗星越过一个 5′（5 角分）的点时，布拉德雷改对准下一个点；这只发生过一次（大熊座 ζ，1740 年），Busch 的列同样记下了这 300″ 的一步（5′ = 5 × 60″ = 300″）。恢复了哪一侧之后，每个序列都是平滑的。
2. *每颗星一年摆动一次。* 我们用离天顶 3° 以内、至少有 40 个读数的星：七颗星，880 个读数。从每颗星去掉缓慢的漂移（二十年里的一条抛物线，加一个周期在 10 到 30 年之间自由的长波），再给布拉德雷调整仪器之间的四个时期各一个偏移。剩下的部分一年摆动一次，两侧各 10″ 到 20″（图 3.3b）。大小与时间因星而异，随恒星的赤经平滑变化。
3. *一条规律拟合全部。* 假设每颗星都被同一个小矢量推动：κ 乘以一个在某个平面内一年转一圈的单位矢量 u(t)；扇形仪量到的，是这一推动沿这颗星的北向的分量。那么不同方向的星，在不同时刻看到不同的大小，正是第 2 步所见。对七颗星同时拟合一个 κ、一个平面与一个周期（再加一项折射随温度的周年变化）：κ = 20.05″ ± 0.06″，周期 365.28 ± 0.05 天，剩下 0.73″（均方根），大约就是一个读数的精度。平面的极离天极 23.07°。
4. *逐颗星。* 平面与周期固定，每颗星单独拟合，得到自己的 κ，在 19.20″ 与 20.45″ 之间。它们都在误差之内与共同的 κ 一致（图 3.3c）。
5. *核对。* 布拉德雷的星给出的一年周期 365.28 ± 0.05 天，落在第 3.2 节恒星年 P（太阳回到同一批恒星）的区间 364.78–365.89 天之内；那是 280 年后用另一台仪器、另一批恒星测的。Kew 的 Molyneux 仪器由 γ Draconis 得到 κ = 20.19″ ± 0.21″。在布拉德雷的观测日期上放入 κ = 20″ 的模拟读数，拟合返回 19.997″ ± 0.054″。日期在 1 月 1 日到 3 月 24 日之间的读数与其余的一样合；若按旧历计年（推后一年），它们的拟合会差十一倍。
6. *数据分不开的东西。* 七颗星都在同一赤纬 3° 以内。仪器本身的周年变化，对每颗星都一样，看起来几乎就是推动中沿天极的那一部分。我们在拟合任何读数之前，只用日期与位置检查过：两者分不开。所以结论把它点名为一种可能失败的方式。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-3-0-busch-page.svg" width="720" alt="Busch's 1838 printed page of Bradley's Kew readings, how it was read, and how the side was restored"></p>

**Figure 3.3-0.** Where the numbers of this section come from. A: page 55 of Busch (1838), the Kew table of γ Draconis, with the columns we read (green) and Busch's own model columns, which we do not use (pink, dashed). B: the rows for 17–25 June 1726. C: the same rows in three independent transcriptions, and how a disputed reading is settled by checking it against the printed seconds. D: how the side of each reading is restored from Busch's sum and reduced columns, with the arithmetic. E: how many rows were read, by how many transcriptions they agree, and the misprints found.<br>
**图 3.3-0** 本节数字从哪里来。A：Busch（1838）第 55 页，天龙座 γ 的邱园表；标出我们读取的列（绿）和我们不用的、Busch 自己的模型列（粉，虚线）。B：1726 年 6 月 17–25 日的各行。C：同样几行在三份独立转录中的样子，以及有争议的读数如何用印出的秒数核对来裁定。D：每个读数的方向如何由 Busch 的“和”与“归算”两列恢复，并写出算式。E：一共读了多少行、几份转录一致、发现了哪些印刷错误。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-3a-kew-fold.svg" width="720" alt="Kew readings of gamma Draconis, as printed and with their side restored"></p>

**Figure 3.3a.** Bradley's data. γ Draconis at Kew, 1726–1727. Grey: the reading as printed, a distance with no sign; it folds back at zero in June 1726. Green: the same readings with the side of the dot restored, one smooth swing of about 40″ through the year.<br>
**图 3.3a** 布拉德雷的数据。Kew 的 γ Draconis，1726–1727 年。灰色：印出的读数，一个没有符号的距离；它在 1726 年 6 月于零处折回。绿色：恢复了点的哪一侧之后的同一批读数，一年里一个约 40″ 的平滑摆动。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-3b-one-law.svg" width="720" alt="One yearly law fits every star in Bradley's Wanstead readings"></p>

**Figure 3.3b.** Bradley's data. The seven Wanstead stars, ordered by right ascension. Dots: each reading's northward displacement after the star's slow terms are removed, against the time of year. Green: the one common law, with the same κ, plane and year for all seven; it changes from star to star only through the star's direction.<br>
**图 3.3b** 布拉德雷的数据。Wanstead 的七颗星，按赤经排列。点：去掉这颗星的缓慢项之后，每个读数向北的位移，对一年中的时间作图。绿色：同一条共同规律，七颗星的 κ、平面与年都相同；它因星而异，只是因为星的方向不同。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-3c-kappa-per-star.svg" width="720" alt="Bradley's kappa star by star, and the stated interval"></p>

**Figure 3.3c.** Each star's own κ with five standard errors either side, the common κ (green line), the stated interval (green band), and Kew (dashed, reported only). Busch's value and today's IAU value are marked below as comparisons, not inputs.<br>
**图 3.3c** 每颗星自己的 κ（两侧各五个标准误差）、共同的 κ（绿线）、陈述的区间（绿色带），以及 Kew（虚线，只报告）。Busch 的值与今天 IAU 的值标在下方作对照，不是输入。

**Result.** In Bradley's readings every star moves through the same yearly loop, scaled by one constant

> **κ = 20.05″ ± 0.06″**, stated as between **14.95″ and 25.17″**.

It is a certain entry of the ledger (`z11.aberration_loop`), with two named ways to fail: the sector's scale is wrong by more than one part in a thousand, or the instrument had a yearly change of its own, common to all stars, larger than 0.2″. The interval is far wider than κ's own error, and that is the cost of a rule fixed in advance. To guard against a drift over the twenty years, the rule refits the first and the second half separately and adds their difference to the interval. The second half has only 150 readings, mostly of three stars, and cannot fix κ by itself (24.8″ ± 5.1″, against 20.1″ for the first half). The interval is built as follows. The halves differ by 24.834″ − 20.095″ = 4.74″; 0.06″ more is allowed for the yearly nutation (a small wobble of the celestial pole) that the fit does not model, so the floor is 4.80″. Five standard errors add 5 × 0.057″ = 0.29″. That gives 20.053″ ± 5.09″, from 14.967″ to 25.139″. The scale condition, one part in a thousand, then multiplies the ends by 0.999 and 1.001: 14.967″ × 0.999 = 14.952″ and 25.139″ × 1.001 = 25.164″, rounded outward to 14.95″ and 25.17″. For comparison, Busch's own result, 20.14″, and today's IAU value, 20.4955″, are both inside. Bradley's loop and its timing follow the Earth's direction of motion; section 4 shows why that gives a loop of this shape, the same for every star.

**结论。** 在布拉德雷的读数中，每颗星都走同一个一年的小圈，只差一个常数比例：

> **κ = 20.05″ ± 0.06″**，陈述为在 **14.95″ 与 25.17″ 之间**。

它是账本中的一个确定条目（`z11.aberration_loop`），点明了两种可能失败的方式：扇形仪的尺度误差超过千分之一，或者仪器自己有一个对所有星共同、大于 0.2″ 的周年变化。区间远宽于 κ 自己的误差，这是事先固定规则的代价。为了防范二十年里的漂移，这条规则把前后两半分开重新拟合，并把两者之差加进区间。后一半只有 150 个读数，大多来自三颗星，自己定不住 κ（24.8″ ± 5.1″，前一半是 20.1″）。区间这样构成：两半相差 24.834″ − 20.095″ = 4.74″；再为拟合中没有建模的周年章动（天极的一个微小摆动）留 0.06″，误差底限为 4.80″。五个标准误差加 5 × 0.057″ = 0.29″。于是得 20.053″ ± 5.09″，即 14.967″ 到 25.139″。尺度条件（千分之一）再把两端分别乘以 0.999 与 1.001：14.967″ × 0.999 = 14.952″，25.139″ × 1.001 = 25.164″，向外取整为 14.95″ 与 25.17″。作为对照，Busch 自己的结果 20.14″ 与今天 IAU 的值 20.4955″ 都在区间内。布拉德雷的小圈及其时间跟随地球的运动方向；第 4 节说明为什么这会给出这样形状、对每颗星都一样的小圈。

κ feeds the distance in section 7.

κ 用于第 7 节的距离。

<details><summary><b>Process note · 过程注</b></summary>

For κ, the rule for the interval was applied as written; whether to change it is left open in the [study README, section 4.7, amendment 5d](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md), together with everything else decided after the data were in hand. The comparison with Busch's result and today's IAU value was made only after the fit. The first version of section 7 used a literature κ (section 5); section 7 has since been rebuilt on the κ measured here.

对 κ，区间的规则按原文执行；是否修改，连同其他在拿到数据之后决定的事，一起留在[研究 README 第 4.7 节修订 5d](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md) 中待定。与 Busch 的结果以及今天 IAU 的值的比较，是在拟合完成之后才做的。第 7 节的第一版用的是文献中的 κ（第 5 节）；第 7 节此后已改用这里测得的 κ 重建。

</details>

## 4. Light seen from a moving Earth · 从运动的地球上看光

### 4.1 Running through rain · 在雨中奔跑

Stand still in rain falling straight down and you hold your umbrella upright. Start running and the rain seems to come at you slanting from ahead, so you tilt the umbrella forward. Nothing about the rain changed; your motion changed the direction from which it arrives *relative to you*. Light from a star does the same thing.

站在竖直落下的雨中，你把伞竖直撑着。一跑起来，雨好像从前方斜着打过来，于是你把伞向前倾。雨本身没有变；是你的运动改变了它*相对于你*到来的方向。星光也是这样。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/4-1-running-through-rain.svg" width="720" alt="Rain seen by someone standing still and by someone running"></p>

**Figure 4.1.** The same rain, seen standing and running. For the runner it arrives slanting from ahead: its velocity minus the runner's.<br>
**图 4.1** 同样的雨，站着看和跑着看。对奔跑的人，雨斜着从前方来：雨的速度减去人的速度。

### 4.2 The derivation · 推导

Let a star lie in the direction of the unit vector **n** (a unit vector is an arrow of length 1 that only gives a direction). Its light travels toward us, so in the frame where the Sun is at rest, the light's velocity is −c **n**. Now let the observer move with velocity **v**. Relative to the observer, the light's velocity is the light's velocity minus the observer's: −c **n** − **v**. The observer sees the star in the direction opposite to that, that is along c **n** + **v**.

设一颗恒星在单位矢量 **n** 的方向（单位矢量是长度为 1、只表示方向的箭头）。它的光朝我们传来，所以在太阳静止的参考系里，光的速度是 −c **n**。现在让观测者以速度 **v** 运动。相对于观测者，光的速度是光的速度减去观测者的速度：−c **n** − **v**。观测者在与之相反的方向看到这颗星，也就是沿 c **n** + **v** 的方向。

So the apparent direction is the true direction tilted toward **v**. How much? Split **v** into a part along **n** and a part perpendicular to it, v⊥ = v sin θ, where θ is the angle between the star's direction and the motion. The part along **n** only changes the length of c **n** + **v**, not its direction. The perpendicular part turns it by an angle δ with tan δ = v⊥ / (c + v cos θ). Since v/c is about 10⁻⁴, to first order

所以视方向是真方向朝 **v** 倾斜。倾斜多少？把 **v** 分成沿 **n** 的部分和垂直于它的部分 v⊥ = v sin θ，θ 是恒星方向与运动方向的夹角。沿 **n** 的部分只改变 c **n** + **v** 的长度，不改变方向。垂直部分把它转过一个角度 δ，tan δ = v⊥ / (c + v cos θ)。由于 v/c 约为 10⁻⁴，取一阶

`δ = (v / c) sin θ` (in radians) · （以弧度计）

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/4-2-aberration-vectors.svg" width="720" alt="The apparent direction of a star seen by a moving observer"></p>

**Figure 4.2.** The derivation as a picture: the star is seen along c n + v, tilted toward the observer's velocity by δ ≈ (v/c) sin θ. Only the part of v perpendicular to n, v⊥, turns the direction. v/c is exaggerated about 4500 times.<br>
**图 4.2** 推导的图示：星看起来在 c n + v 方向，向观测者速度偏转 δ ≈ (v/c) sin θ。只有 v 垂直于 n 的部分 v⊥ 改变方向。v/c 放大了约 4500 倍。

The neglected terms are of order (v/c)²: (10⁻⁴)² = 10⁻⁸ radian, and 10⁻⁸ × 206 265″ = 0.002″, far below anything that matters here. A careful reader will object that adding velocities like this is pre-relativistic, and indeed it gets the light's speed wrong: |c **n** + **v**| is not c. The correct treatment is special relativity, whose foundation is that light reaches every observer at the same speed c from every direction, whichever way the observer moves; that is exactly what the experiments of section 2 test. Relativity gives the exact formula cos θ′ = (cos θ + v/c) / (1 + (v/c) cos θ), where θ′ is the apparent angle. To first order in v/c the right side is cos θ + (v/c) sin²θ, and writing θ′ = θ − δ, cos θ′ ≈ cos θ + δ sin θ, so δ = (v/c) sin θ: the same result. The simple picture is wrong about the speed but right about the direction, to the precision we need.

忽略的项是 (v/c)² 量级：(10⁻⁴)² = 10⁻⁸ 弧度，而 10⁻⁸ × 206 265″ = 0.002″，远小于这里任何要紧的量。细心的读者会反驳：这样相加速度是相对论之前的做法，而且它把光速算错了：|c **n** + **v**| 并不等于 c。正确的处理是狭义相对论，它的基础是不论观测者朝哪个方向运动，光都以同样的速度 c 从各个方向到达每个观测者；这正是第 2 节的实验所检验的。相对论给出精确公式 cos θ′ = (cos θ + v/c) / (1 + (v/c) cos θ)，θ′ 是视方向的夹角。取 v/c 的一阶，右边是 cos θ + (v/c) sin²θ；记 θ′ = θ − δ，cos θ′ ≈ cos θ + δ sin θ，所以 δ = (v/c) sin θ：结果相同。简单的图像在速度上错了，在方向上却对，对我们需要的精度而言已经足够。

### 4.3 Why a loop, and why the same for every star · 为什么是小圈，为什么对每颗星都一样

The Earth's velocity changes direction through the year, turning once around in the plane of the ecliptic. So each star's apparent position is pushed, at each moment, a little toward wherever the Earth is heading, and over a year it traces a closed curve.

地球的速度方向一年中在不断改变，在黄道面内转一整圈。所以每颗恒星的视位置在每一时刻都被稍微推向地球正前往的方向，一年下来画出一条闭合曲线。

- A star at the **pole of the ecliptic** (90° from the ecliptic plane) is always perpendicular to the Earth's velocity: θ = 90° all year, so it moves on a **circle** of radius v/c.
  位于**黄极**（离黄道面 90°）的恒星总与地球速度垂直：全年 θ = 90°，所以它沿半径为 v/c 的**圆**移动。
- A star at ecliptic latitude β (its angle above the ecliptic) feels the full push along the ecliptic but only sin β of it in the perpendicular direction: it moves on an **ellipse** with semi-axes v/c and (v/c) sin β.
  黄纬为 β（离黄道面的角度）的恒星，沿黄道方向感受到全部的推动，在垂直方向只感受到其 sin β 倍：它沿半轴为 v/c 与 (v/c) sin β 的**椭圆**移动。
- A star on the ecliptic moves back and forth on a short **line**.
  位于黄道上的恒星在一条短**线段**上来回移动。

The size of the effect, v/c, is the same for all stars: the star's distance does not appear anywhere in the derivation. That is what section 3.3 found in Bradley's readings: one κ for every star (steps 3 and 4). And the push points toward the Earth's direction of motion, which (for a nearly circular path) is 90° away from the direction to the Sun, a quarter of a year out of step with the Earth's position. A shift that followed the Earth's position (a **parallax**, which would be larger for nearer stars) would be a quarter of a year out of step with what Bradley saw. The direction the Earth is heading toward is called the **apex**; it lies on the ecliptic 90° west of the Sun (west meaning toward smaller λ, the Sun's ecliptic longitude of section 3.2: its position along the great circle).

效应的大小 v/c 对所有恒星都一样：推导中根本没有出现恒星的距离。这正是第 3.3 节在布拉德雷的读数中所见：每颗星同一个 κ（第 3、4 步）。而推动指向地球的运动方向，对于近乎圆形的路径，它与太阳方向相差 90°，与地球的位置相差四分之一年。跟随地球位置的移动（**视差**，parallax，近的星更大）会与布拉德雷所见相差四分之一年。地球正前往的方向叫**向点（apex）**；它在黄道上太阳以西 90° 处（以西指 λ 减小的方向；λ 是第 3.2 节太阳的黄经，即它沿黄道大圆的位置）。

### 4.4 A first number · 第一个数

Section 3.3 measured the loop's radius in Bradley's readings: κ = 20.05″. In radians that is 20.05″ / 206 265″ = 9.72 × 10⁻⁵ (section 2: 1 radian = 206 265″). Multiply by c: v ≈ 9.72 × 10⁻⁵ × 299 792 km/s ≈ 29.14 km/s. The Earth moves at about 30 kilometres every second, about thirty times faster than a rifle bullet (about 1 km/s), and we have found this with a telescope and a clock.

第 3.3 节在布拉德雷的读数中测得小圈的半径：κ = 20.05″。换成弧度是 20.05″ ÷ 206 265″ = 9.72 × 10⁻⁵（第 2 节：1 弧度 = 206 265″）。乘以 c：v ≈ 9.72 × 10⁻⁵ × 299 792 km/s ≈ 29.14 km/s。地球每秒走约 30 千米，比步枪子弹（约 1 km/s）快约三十倍，而我们用望远镜和时钟就发现了这一点。

## 5. What the observers measured, and how well · 观测者测到了什么，测得多准

### 5.1 The aberration programmes · 光行差观测项目

This section is the first version's route, with κ from the programmes of around 1900. Section 7 takes κ from Bradley's readings (section 3.3); the programmes below stay as a comparison (they would give 148.0–151.5 million km around 1900, but their values are quoted, not recomputed from readings). Section 6 holds for either.

本节是第一版的路线，κ 取自 1900 年前后的观测项目。第 7 节的 κ 取自布拉德雷的读数（第 3.3 节）；下面的项目留作对照（它们会给出 1900 年前后 1.480–1.515 亿千米，但其数值是引用的，不是由读数复算的）。第 6 节对两者都成立。

<details><summary><b>Process note · 过程注</b></summary>

κ has come from Bradley's readings since amendment 5 of the study; before that, the programmes of this section supplied it.

κ 从研究的修订 5 起改取自布拉德雷的读数；在此之前由本节的观测项目提供。

</details>

Around 1900 several observatories measured κ with great care, mostly with **zenith telescopes**: instruments that measure, night after night, the angles of stars passing nearly overhead, to follow small changes of the observatory's latitude. Aberration shows up in these angles as a yearly term. The programmes fitted a fixed pattern (the classical **reduction**: the star's displacement is κ times a unit vector pointing toward the apex, plus constants) and reported the best-fitting κ.

1900 年前后，几座天文台非常仔细地测量了 κ，大多用**天顶仪（zenith telescope）**：一种逐夜测量几乎从头顶经过的恒星角度的仪器，用来跟踪天文台纬度的微小变化。光行差在这些角度中表现为一个周年项。观测项目拟合一个固定的样式（经典的**归算（reduction）**：恒星的位移等于 κ 乘以指向向点的单位矢量，再加常数），报告最佳拟合的 κ。

Our main value is from C. L. Doolittle, who combined 22 series of observations made at the Sayre and Flower observatories between 1889 and 1911 (Astronomical Journal, 1912): **κ = 20.525″ with a probable error of 0.0043″**.

我们的主值来自 C. L. Doolittle，他合并了 1889 至 1911 年在塞尔天文台与弗劳尔天文台所做的 22 组观测（《天文学杂志》，1912）：**κ = 20.525″，概然误差 0.0043″**。

### 5.2 Two kinds of error · 两种误差

A measurement can go wrong in two ways. **Random errors** scatter repeated measurements around the true value; averaging many of them shrinks this error, and a statistical error bar describes it. Old papers quote the **probable error**: the true value lies within it with 50 % probability; for a normal distribution half the values lie within 0.6745 standard deviations, so the **standard deviation** σ is 1 / 0.6745 = 1.4826 times the probable error, and Doolittle's σ is 1.4826 × 0.0043″ = 0.0064″. **Systematic errors** shift every measurement of a programme the same way: a temperature effect in the instrument, a slightly wrong model of the atmosphere's refraction. Averaging does not reduce them, and a programme's own error bar does not include them.

测量会以两种方式出错。**随机误差（random error）**使重复测量散布在真值周围；多次平均可以减小它，统计误差范围描述的就是它。老论文给出的是**概然误差（probable error）**：真值以 50 % 的概率落在其中；对正态分布，一半的值落在 0.6745 个标准差以内，所以**标准差** σ 是概然误差的 1 ÷ 0.6745 = 1.4826 倍，Doolittle 的 σ 是 1.4826 × 0.0043″ = 0.0064″。**系统误差**（systematic error）把同一项目的每次测量都朝同一方向推：仪器的温度效应、略有偏差的大气折射模型。平均不能减小它，项目自报的误差范围也不包含它。

How can we see systematic errors? By comparing programmes that used different instruments, places and methods. Here are nine other determinations, as compiled by Böhme and Fricke (1965) and by Chandler (1903):

怎样看见系统误差？比较使用不同仪器、地点与方法的项目。下面是另外九个测定值，取自 Böhme 与 Fricke（1965）以及 Chandler（1903）的汇编：

| Programme · 项目 | κ (″) |
|---|---|
| Spencer Jones, Cookson floating zenith telescope 1911–36 · 库克森浮动天顶仪 | 20.489 |
| Spencer Jones, stellar radial velocities 1906–08 · 恒星视向速度 | 20.475 |
| Morgan, US Naval Observatory transit circle 1908–25 · 美国海军天文台子午环 | 20.479 |
| Guinot, Paris astrolabe 1956–61 · 巴黎等高仪 | 20.511 |
| Ševarlić, Belgrade zenith telescope 1949–57 · 贝尔格莱德天顶仪 | 20.528 |
| Kulikov, Pulkovo zenith telescope 1915–29 · 普尔科沃天顶仪 | 20.5120 |
| Romanskaja, Pulkovo 1929–41 · 普尔科沃 | 20.511 |
| Struve 1840–42, re-reduced by Vashchilina 1950 · Vashchilina 重新归算 | 20.4859 |
| Chandler 1903, mean of 43 determinations · 43 个测定的平均 | 20.521 |

Most are zenith-telescope or similar angle measurements; the Paris **astrolabe** times the moments when stars cross a fixed altitude. One is different in kind: Spencer Jones measured the **Doppler shift** of starlight, the small change of wavelength when a source and observer approach or recede; it changes over the year as the Earth moves toward and then away from a star, and its amplitude gives the Earth's speed, hence κ, without measuring any angle. They spread from 20.475″ to 20.528″, a range of 20.528 − 20.475 = 0.053″, eight times Doolittle's σ (0.053 / 0.0064 = 8.3). Each programme's own error was much smaller than that: Kulikov quoted ±0.0021″, yet his value and Morgan's differ by 20.512 − 20.479 = 0.033″. So the programmes' own errors cannot be the whole story.

大多数是天顶仪或类似的角度测量；巴黎的**等高仪（astrolabe）**记录恒星经过固定高度的时刻。有一项性质不同：Spencer Jones 测的是星光的**多普勒频移（Doppler shift）**，即光源与观测者相互接近或远离时波长的微小变化；地球一年中先朝一颗星运动再远离它，频移随之变化，其幅度给出地球的速度，从而给出 κ，完全不用测角度。它们从 20.475″ 散布到 20.528″，范围是 20.528 − 20.475 = 0.053″，为 Doolittle 的 σ 的八倍（0.053 ÷ 0.0064 = 8.3）。每个项目自报的误差都比这小得多：Kulikov 给出 ±0.0021″，可他的值与 Morgan 的相差 20.512 − 20.479 = 0.033″。所以项目自报的误差说明不了全部情况。

### 5.3 A safe interval · 一个稳妥的区间

We therefore build the interval in two parts. Five standard deviations cover the random error generously (a 5σ fluctuation happens less than once in a million tries). To that we add a **floor** for systematic error: the largest difference between Doolittle's value and any of the nine others, 20.525 − 20.475 = 0.050″. The interval for κ is

所以我们分两部分构建区间。五个标准差足够宽裕地覆盖随机误差（5σ 的涨落在一百万次尝试中出现不到一次）。再加上系统误差的**误差底限（floor）**：Doolittle 的值与其余九个值的最大差，20.525 − 20.475 = 0.050″。κ 的区间是

`κ = 20.525 ± (5 × 0.0064 + 0.050) = 20.525 ± (0.032 + 0.050) = 20.525 ± 0.082 = 20.443 to 20.607″` · `κ = 20.525 ± (5 × 0.0064 + 0.050) = 20.525 ± (0.032 + 0.050) = 20.525 ± 0.082 = 20.443 至 20.607″`

Is the floor really needed? Try without it. Kulikov's value alone, at five times his own stated error (a probable error, so five times 1.4826 × 0.0021″ = 0.016″), gives 20.512 ± 0.016 = 20.496 to 20.528″. Today's value can be computed from two numbers we have not yet earned, quoted here only to judge the old measurements: the **astronomical unit** a = 149 597 870.7 km (the size of the Earth's orbit, strictly half the long axis of the ellipse it traces) and the **eccentricity** e = 0.0167 (how far that ellipse is from a circle; 0 is a circle). Through κ = 2πa / (c P √(1 − e²)), where P is here today's sidereal year, 365.25636 days (cited, not our measured 365.335 days), which sections 7.3–7.5 justify (for an ellipse, with K the size of the Earth's velocity pattern of section 6.2 and b the semi-minor axis, half the ellipse's short axis, the identity of 7.3 reads b = (P/2π) K (1 − e²) with b = a√(1 − e²), so K = 2πa / (P √(1 − e²)) and κ = K/c), they give 20.4955″, just below 20.496, so just outside. In numbers: P = 365.25636 days = 31 558 150 s; 2πa / P = 939 951 143 km / 31 558 150 s = 29.785 km/s; dividing by √(1 − 0.0167²) = 0.99986 gives K = 29.789 km/s; and κ = K / c = 29.789 / 299 792 = 9.9365 × 10⁻⁵ radian, × 206 265″ = 20.4955″. Five times a stated error did not protect against systematic error; comparing independent programmes did. This lesson returns in every later chapter.

误差底限真的需要吗？去掉它试试。单用 Kulikov 的值，取其自报误差的五倍（那是概然误差，所以是 5 × 1.4826 × 0.0021″ = 0.016″），得到 20.512 ± 0.016 = 20.496 至 20.528″。今天的值可以由两个我们尚未挣得的数算出，这里引用它们只为评判老的测量：**天文单位** a = 149 597 870.7 km（地球轨道的大小，严格说是它所画椭圆长轴的一半）与**偏心率** e = 0.0167（椭圆偏离圆的程度；0 就是圆）。按 κ = 2πa / (c P √(1 − e²))（这里 P 取今天的恒星年 365.25636 天，引用值，不是我们测得的 365.335 天；第 7.3–7.5 节给出依据：对椭圆，记 K 为第 6.2 节地球速度样式的大小、b 为半短轴即椭圆短轴的一半，7.3 的恒等式成为 b = (P/2π) K (1 − e²)，而 b = a√(1 − e²)，所以 K = 2πa / (P √(1 − e²))，κ = K/c），得到 20.4955″，比 20.496 略小，恰好在外面。具体算法：P = 365.25636 天 = 31 558 150 秒；2πa ÷ P = 939 951 143 km ÷ 31 558 150 秒 = 29.785 km/s；除以 √(1 − 0.0167²) = 0.99986，得 K = 29.789 km/s；κ = K ÷ c = 29.789 ÷ 299 792 = 9.9365 × 10⁻⁵ 弧度，乘以 206 265″ 得 20.4955″。自报误差的五倍没有防住系统误差；比较相互独立的项目才防住了。这一课在以后的每一章都会再出现。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/5-3-kappa-determinations.svg" width="720" alt="Ten determinations of the constant of aberration and the safe interval"></p>

**Figure 5.3.** The ten values of κ. Doolittle's five standard deviations (green bar) alone would be far too narrow for the spread; adding the floor gives the safe interval (green band). Kulikov's value with five times its own stated error (dashed) misses today's value, which the safe interval contains.<br>
**图 5.3** κ 的十个测定值。单看 Doolittle 的 5 倍标准差（绿条）远远盖不住各项目之间的分散；加上误差底限才得到稳妥区间（绿色带）。Kulikov 的值加上 5 倍自报误差（虚线）漏掉了今天的值，而稳妥区间包含它。

## 6. From the loop to Earth's speed · 从小圈到地球的速度

### 6.1 Speed relative to what? · 相对于什么的速度？

Aberration responds to the observer's velocity relative to the frame in which the stars' true directions are fixed (call it the **star frame**). That velocity is the Earth's velocity relative to the Sun plus the Sun's own velocity relative to the stars. The Sun's own velocity is, over a year, practically constant, so it shifts every star by a fixed amount that never changes: it is simply absorbed into the catalogued positions and cannot be seen (section 9.2 returns to it). What the yearly loop measures is the part of the Earth's velocity that changes over the year.

光行差响应的是观测者相对于恒星真方向固定的那个参考系（叫它**恒星参考架（star frame）**）的速度。这个速度等于地球相对于太阳的速度，加上太阳自身相对于恒星的速度。太阳自身的速度在一年中几乎不变，所以它把每颗恒星都移动一个固定不变的量：这个量直接并入了星表中的位置，看不出来（第 9.2 节会回到这一点）。周年小圈测到的，是地球速度中一年里变化的那一部分。

### 6.2 The pattern, and why we cannot simply assume it · 样式，以及为什么不能直接假定它

The classical reduction assumes that the changing part of the Earth's velocity always points toward the apex with the same size. Write **t̂** for the unit vector toward the apex (in the ecliptic, 90° west of the Sun). The pattern says: the Earth's velocity relative to the Sun is

经典归算假定：地球速度的变化部分始终指向向点、大小不变。记 **t̂** 为指向向点的单位矢量（在黄道上、太阳以西 90°）。样式是说：地球相对于太阳的速度是

`v = K (t̂ − ⟨t̂⟩)`

where K is the size of the pattern and ⟨t̂⟩ is the average of **t̂** over the year (it is subtracted because a velocity relative to the Sun averages to zero over a closed orbit). The programmes measured K, divided by c, as κ.

其中 K 是样式的大小，⟨t̂⟩ 是 **t̂** 在一年中的平均（减去它，是因为在闭合轨道上，相对于太阳的速度一年平均为零）。观测项目测得的 κ，就是 K 除以 c。

Could we simply take the pattern as true? There is a catch. If the Earth's velocity really traces such a pattern exactly, the velocity vector, drawn from a fixed point, moves on a circle. The curve traced by a velocity vector is called the **hodograph**, and Hamilton showed in the 1840s that for a planet attracted by the Sun with a force that falls off as the square of the distance (the law of gravitation, which this chapter has not established) the hodograph is a circle. The pattern also implies the orbit's shape, in two steps. First, **t̂** is perpendicular to the Sun's direction and turns with it, so as it turns it changes only along the Sun line; hence the Earth's acceleration K d**t̂**/dt points along the Sun line, and a motion whose acceleration always points along the line to a fixed point sweeps out area at a constant rate (the sideways push that would change that rate is zero). Second, write r for the Earth–Sun distance and λ̇ = dλ/dt for the rate at which the Sun's longitude λ grows; sweeping out area at a constant rate means r²λ̇ is a constant, h. The pattern's component toward the apex is r λ̇ = r²λ̇ / r = h / r, so h / r = K(1 − ⟨t̂⟩ · t̂). Writing ⟨t̂⟩ · t̂ = s cos(λ − λ₀), with s the length of ⟨t̂⟩ and λ₀ a fixed longitude, gives r = (h/K) / (1 − s cos(λ − λ₀)), which for s < 1 is the equation of an ellipse with the Sun at a focus. Those are Kepler's first and second laws. So assuming the pattern exactly would smuggle in two laws of planetary motion that this chapter has not established.

能不能直接把样式当成真的？有一个陷阱。如果地球的速度确实精确地遵循这样的样式，那么从一个固定点画出的速度矢量就在一个圆上移动。速度矢量画出的曲线叫**速端曲线（hodograph）**，哈密顿（Hamilton）在 19 世纪 40 年代证明：受太阳吸引、引力随距离平方减弱（即引力定律，本章尚未确立）的行星，速端曲线是一个圆。样式也蕴含轨道的形状，分两步。第一，**t̂** 与太阳方向垂直并随之转动，所以它转动时只沿日地连线变化；因此地球的加速度 K d**t̂**/dt 沿日地连线，而加速度始终指向一个固定点连线方向的运动，扫过面积的速率不变（能改变这一速率的侧向推动为零）。第二，记 r 为日地距离，λ̇ = dλ/dt 为太阳黄经 λ 增长的速率；扫过面积的速率不变，意味着 r²λ̇ 是一个常数，记为 h。样式指向向点的分量是 r λ̇ = r²λ̇ / r = h / r，所以 h / r = K(1 − ⟨t̂⟩ · t̂)。把 ⟨t̂⟩ · t̂ 写成 s cos(λ − λ₀)（s 为 ⟨t̂⟩ 的长度，λ₀ 为一个固定的黄经），得 r = (h/K) / (1 − s cos(λ − λ₀))；当 s < 1 时，这正是太阳位于一个焦点的椭圆方程。这就是开普勒第一、第二定律。所以精确地假定样式，就等于偷偷带进了本章尚未确立的两条行星运动定律。

Nor did the programmes test the shape at every phase of the year: they fitted the size of the pattern, weighted by when they happened to observe. So we do something more honest. We allow the true velocity to depart from the pattern by up to **w = 0.1 km/s** at any time (a third of a percent of 30 km/s), and we allow the classical fit to differ from the true K by up to w as well. Then, if the measured κ is right within its interval, K lies between κ_lo c − w and κ_hi c + w (κ_lo and κ_hi are the lower and upper ends of κ's interval). With section 3.3's κ, 14.95″ to 25.17″: (14.95″ / 206 265″) × 299 792 km/s − 0.1 = 21.73 − 0.10 = **21.63 km/s**, and (25.17″ / 206 265″) × 299 792 km/s + 0.1 = 36.58 + 0.10 = **36.68 km/s**. (The first version's κ, 20.443″ to 20.607″, gave 29.61 to 30.05 km/s.) And if the pattern fails by more than w, we will not pretend otherwise: our final statement will say so as one of its alternatives (section 7.5).

观测项目也没有在一年的每个相位上检验样式的形状：它们拟合的是样式的大小，并按恰好观测的时间加权。所以我们做得更老实一些。我们允许真实速度在任何时刻偏离样式至多 **w = 0.1 km/s**（30 km/s 的三百分之一），也允许经典拟合与真实 K 相差至多 w。于是，只要测得的 κ 在其区间内正确，K 就介于 κ_lo c − w 与 κ_hi c + w 之间（κ_lo、κ_hi 是 κ 区间的下端与上端）。用第 3.3 节的 κ（14.95″ 至 25.17″）：(14.95″ ÷ 206 265″) × 299 792 km/s − 0.1 = 21.73 − 0.10 = **21.63 km/s**，(25.17″ ÷ 206 265″) × 299 792 km/s + 0.1 = 36.58 + 0.10 = **36.68 km/s**。（第一版的 κ，20.443″ 至 20.607″，给出 29.61 至 30.05 km/s。）而如果样式偏离超过 w，我们不假装没有：最后的陈述会把这种情况列为它的一个选项（第 7.5 节）。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/6-2-hodograph.svg" width="720" alt="The Earth's velocity on its orbit and the hodograph"></p>

**Figure 6.2.** Left: the Earth's velocity through 1900 (driven by the Sun's daily longitudes). Right: the same arrow drawn from one fixed point; its tip traces the hodograph. The classical pattern is the circle; we only require the tip to stay inside a band of ±w, here drawn 30 times wider than it is.<br>
**图 6.2** 左：1900 年地球的速度（由太阳的逐日黄经驱动）。右：把同一支箭头画在一个固定起点上，箭头尖画出速度图（hodograph）。经典样式是那个圆；我们只要求箭头尖留在 ±w 的带内，图中带宽放大了 30 倍。

## 7. From speed to distance · 从速度到距离

### 7.1 If the path were a circle · 如果路径是圆

Suppose the Earth went round the Sun on a circle of radius r at constant speed v, taking one sidereal year P. The circumference is 2πr, so v = 2πr / P and

假设地球以恒定速度 v 沿半径为 r 的圆绕太阳运动，用时一个恒星年 P。周长是 2πr，所以 v = 2πr / P，

`r = v P / 2π`

Take our own numbers: v = κc = 29.14 km/s from Bradley's κ = 20.05″ (section 4.4) and P = 365.335 days from the Sun's return to the same stars in the LASCO frames (section 3.2), that is 365.335 × 86 400 s = 31 564 944 s. Then r = 29.14 km/s × 31 564 944 s / (2π = 6.2832) ≈ 146.4 million km. But we have not shown that the path is a circle; we know from section 3.2 that the Sun's pace is uneven, so it is not. And one number is not a statement: section 3.3 gave κ an interval, not a value. The rest of this section shows what the same idea gives with no assumption about the shape of the path, and with every input taken at its safe end.

用我们自己的数：由布拉德雷的 κ = 20.05″ 得 v = κc = 29.14 km/s（第 4.4 节），由 LASCO 帧中太阳回到同一批恒星得 P = 365.335 天（第 3.2 节），即 365.335 × 86 400 秒 = 31 564 944 秒。于是 r = 29.14 km/s × 31 564 944 秒 ÷ (2π = 6.2832) ≈ 1.464 亿千米。但我们并没有证明路径是圆；从第 3.2 节知道太阳走得不均匀，所以它不是圆。而且一个数不是一个陈述：第 3.3 节给 κ 的是一个区间，不是一个值。本节余下的部分说明：对路径的形状不作任何假设、每个输入都取在稳妥的一端时，同样的想法给出什么。

### 7.2 Setting up · 准备

Seen from the Earth, the Sun is in the direction **û**, at ecliptic longitude λ. So seen from the Sun, the Earth is in the opposite direction, at distance r: the Earth's position relative to the Sun is −r **û**. Both r and λ change with time t. As λ grows, **û** turns, and the rate at which it turns is λ̇ = dλ/dt (the dot means "rate of change with time"). A unit vector that turns at rate λ̇ changes at speed λ̇ in the direction 90° ahead of it; for the Sun's direction that direction is opposite to the apex. Differentiating the position,

从地球上看，太阳在方向 **û**、黄经 λ。所以从太阳上看，地球在相反的方向、距离 r：地球相对于太阳的位置是 −r **û**。r 和 λ 都随时间 t 变化。λ 增大时 **û** 在转动，转动的速率是 λ̇ = dλ/dt（字母上的点表示"随时间的变化率"）。以速率 λ̇ 转动的单位矢量，以速率 λ̇ 朝它前方 90° 的方向变化；对太阳的方向而言，这个方向与向点相反。对位置求导，

`v = −ṙ û + r λ̇ t̂`

The first term points along the Sun line (the Earth approaching or receding); the second points toward the apex. So **the component of the Earth's velocity toward the apex is exactly r λ̇**: distance times the Sun's angular rate. This is pure geometry; nothing about forces has entered.

第一项沿日地连线（地球靠近或远离）；第二项指向向点。所以**地球速度指向向点的分量恰好是 r λ̇**：距离乘以太阳的角速度。这完全是几何；没有涉及任何力。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/7-2-velocity-components.svg" width="720" alt="The Earth's velocity split along the Sun line and toward the apex"></p>

**Figure 7.2.** On any path in a plane (here a strongly exaggerated example), the velocity splits into a part along the Sun line and a part toward the apex. The second is always r λ̇: distance times the Sun's angular rate. No law of motion is used; the example path is only for illustration.<br>
**图 7.2** 在平面内的任意路径上（这里是一个大幅夸张的例子），速度分成沿日地连线的部分和朝向向点的部分。后者总是 r λ̇：距离乘以太阳的角速度。没有用到任何运动定律；示例路径只用于说明。

### 7.3 The identity · 恒等式

Recall from section 6.2: K is the size of the Earth's velocity pattern (κ times c), **t̂** is the unit vector toward the apex (90° west of the Sun), ⟨t̂⟩ is its average over the year, and w = 0.1 km/s is the tolerance on the pattern. Now take the component toward the apex of the pattern, allowing the departure w(t), never larger than w:

先回顾第 6.2 节：K 是地球速度样式的大小（κ 乘以 c），**t̂** 是指向向点（太阳以西 90°）的单位矢量，⟨t̂⟩ 是它的一年平均，w = 0.1 km/s 是样式的容差。现在取样式指向向点的分量，允许偏离 w(t)，其绝对值不超过 w：

`r λ̇ = K (1 − ⟨t̂⟩ · t̂) + w(t)`

(The dot between two vectors is the scalar product: t̂ · t̂ = 1.) Integrate both sides over one sidereal year. On the left, r λ̇ dt = r dλ, and over one year λ goes once around, so the left side is ∮ r dλ = 2π r̄_λ, where **r̄_λ is the distance averaged over the Sun's longitude**: the average of r taken at equal steps of λ, not of time. On the right, write w̄ for the average of w(t) over the year, so its integral is P w̄; and the time integral of **t̂** over the year is P⟨t̂⟩ by definition of the average, so ∫ K(1 − ⟨t̂⟩ · t̂) dt = K(P − ⟨t̂⟩ · P⟨t̂⟩). Writing s for the length of ⟨t̂⟩, ⟨t̂⟩ · ⟨t̂⟩ = s², so the right side is KP(1 − s²) + P w̄. Setting 2π r̄_λ equal to it and dividing by 2π,

（两个矢量之间的点表示标量积：t̂ · t̂ = 1。）两边在一个恒星年上积分。左边 r λ̇ dt = r dλ，一年中 λ 走一整圈，所以左边是 ∮ r dλ = 2π r̄_λ，其中 **r̄_λ 是按太阳黄经平均的距离**：按 λ 的等间隔取 r 的平均，而不是按时间。右边，记 w̄ 为 w(t) 的一年平均，它的积分就是 P w̄；**t̂** 在一年中的时间积分按平均的定义是 P⟨t̂⟩，所以 ∫ K(1 − ⟨t̂⟩ · t̂) dt = K(P − ⟨t̂⟩ · P⟨t̂⟩)。记 s 为 ⟨t̂⟩ 的长度，则 ⟨t̂⟩ · ⟨t̂⟩ = s²，右边是 KP(1 − s²) + P w̄。令 2π r̄_λ 等于它并除以 2π，

`r̄_λ = (P / 2π) · [ K (1 − s²) + w̄ ]`, with · 其中 `|w̄| ≤ w`

Compare with the circle of section 7.1: it is the same formula, with two corrections. The first, (1 − s²), accounts for the uneven pace of the Sun. The second, w̄, is the tolerance on the pattern. We have assumed nothing about the shape of the orbit.

与第 7.1 节的圆比较：这是同一个公式，带两项修正。第一项 (1 − s²) 反映太阳走得不均匀。第二项 w̄ 是样式的容差。我们对轨道的形状没有作任何假设。

### 7.4 How large can s be? · s 能有多大？

s is the length of the average of a unit vector that turns once in a year. If the Sun moved at an even pace, **t̂** would spend equal time pointing every way and the average would be zero. The unevenness makes it linger on one side. How much? Write the time average as an average over longitude: ⟨t̂⟩ = (1/P) ∮ t̂ f dλ, where f = dt/dλ is the time the Sun takes per unit of longitude, between f_min = 1/(fastest daily motion) and f_max = 1/(slowest). Project ⟨t̂⟩ on any direction; the projection of **t̂** is cos(λ − φ) for some angle φ. Because ∮ cos(λ − φ) dλ = 0, we may subtract f_min inside the integral:

s 是一个一年转一圈的单位矢量的平均的长度。如果太阳走得均匀，**t̂** 指向各个方向的时间相等，平均为零。不均匀使它在某一侧停留得久一些。久多少？把时间平均写成对黄经的平均：⟨t̂⟩ = (1/P) ∮ t̂ f dλ，其中 f = dt/dλ 是太阳走过单位黄经所用的时间，介于 f_min = 1/(最快的每日移动) 与 f_max = 1/(最慢的) 之间。把 ⟨t̂⟩ 投影到任一方向；**t̂** 的投影是 cos(λ − φ)，φ 是某个角度。由于 ∮ cos(λ − φ) dλ = 0，可以在积分中减去 f_min：

`∮ cos(λ − φ) f dλ = ∮ cos(λ − φ) (f − f_min) dλ ≤ (f_max − f_min) × 2`

The bound comes from keeping only the part of the circle where the cosine is positive, where its integral is 2. Also P = ∮ f dλ ≥ 2π f_min. Dividing, and since the direction was arbitrary,

这个界来自只保留余弦为正的那半圈，在那里余弦的积分是 2。另外 P = ∮ f dλ ≥ 2π f_min。相除，又因为方向是任取的，

`s ≤ 2 (f_max − f_min) / (2π f_min) = (ρ − 1) / π`

Here ρ is the ratio of the Sun's fastest to slowest daily motion (section 3.2). f is the inverse of the daily motion, so f_max / f_min = ρ, and 2 (f_max − f_min) / (2π f_min) = (f_max / f_min − 1) / π = (ρ − 1) / π. Section 3.2 measured ρ = 1.069 from the LASCO frames, so s ≤ (1.069 − 1) / π = 0.069 / 3.1416 = 0.022 and s² ≤ 0.022² = 0.0005: the uneven pace of the Sun changes the answer by at most 0.05 %. The calculation uses the safe end, ρ below 1.122 (section 3.2, including the half-year term that one year of SOHO data cannot separate from SOHO's own orbit), plus 0.1 because ρ was measured in 2020 and the distance is wanted in the 1730s (section 7.5). Then s ≤ (1.122 + 0.1 − 1) / π = 0.222 / 3.1416 = 0.0707 and s² ≤ 0.0707² = 0.005: still only half a percent. This is the payoff of watching the Sun's daily motion in section 3.2.

这里 ρ 是太阳每日移动最快与最慢之比（第 3.2 节）。f 是每日移动的倒数，所以 f_max ÷ f_min = ρ，而 2 (f_max − f_min) / (2π f_min) = (f_max / f_min − 1) / π = (ρ − 1) / π。第 3.2 节由 LASCO 帧测得 ρ = 1.069，所以 s ≤ (1.069 − 1) ÷ π = 0.069 ÷ 3.1416 = 0.022，s² ≤ 0.022² = 0.0005：太阳走得不均匀，对答案的影响至多 0.05 %。计算中取稳妥的一端：ρ 低于 1.122（第 3.2 节，含一年的 SOHO 数据无法与 SOHO 自身轨道分开的半年项），再加 0.1，因为 ρ 是在 2020 年测的，而要的是 18 世纪 30 年代的距离（第 7.5 节）。这时 s ≤ (1.122 + 0.1 − 1) ÷ π = 0.222 ÷ 3.1416 = 0.0707，s² ≤ 0.0707² = 0.005：仍只有百分之零点五。这就是第 3.2 节观察太阳每日移动的回报。

### 7.5 The result · 结果

Three small matters remain. First, the motion must lie in one plane for section 7.2 to hold. Section 3.2 found the Sun's path to be a great circle to within 0.04°, apart from a half-year wobble of 255″ that one year of SOHO data cannot tell from SOHO's own orbit. Even if all of that were the Earth leaving the plane, the departure is below 0.2°, and it changes the distance by less than one part in 10⁵ (1 − cos 0.2° = 6 × 10⁻⁶): the speed toward the apex is r λ̇ times the cosine of that small angle. Second, if the star frame itself turned slowly, by up to Ω = 1″ per year, both the year and the Sun's measured angular rate would be off by about a part in a million (the Sun moves 360° × 3600″ per degree = 1 296 000″ in a year, and 1″ / 1 296 000″ = 8 × 10⁻⁷); we widen P accordingly. Third, the inputs come from two epochs. κ is from Bradley's readings of the 1730s, but P and ρ are from the LASCO frames of 2020. The statement can only be about the 1730s if the year and ρ were nearly the same then. The data of one epoch cannot test that, so it is named, not assumed: we widen P by 0.05 day and ρ by 0.1, and the statement says "or they changed by more". Bradley's own stars give a partial test. The period fitted freely to his readings, 365.28 ± 0.05 days (section 3.3), lies inside the widened interval for P.

还剩三件小事。第一，第 7.2 节要求运动在一个平面内。第 3.2 节发现太阳的路径在 0.04° 以内是一个大圆，只有一个 255″ 的半年摆动，一年的 SOHO 数据无法把它与 SOHO 自身的轨道分开。即使这些全都是地球离开了平面，偏离也小于 0.2°，对距离的影响小于 10⁵ 分之一（1 − cos 0.2° = 6 × 10⁻⁶）：朝向向点的速度是 r λ̇ 乘以这个小角的余弦。第二，如果恒星参考架本身缓慢转动，每年至多 Ω = 1″，年的长度与测得的太阳角速度都会偏差百万分之一量级（太阳一年走 360° × 每度 3600″ = 1 296 000″，而 1″ ÷ 1 296 000″ = 8 × 10⁻⁷）；我们相应地放宽 P。第三，输入来自两个时代。κ 来自布拉德雷 18 世纪 30 年代的读数，P 与 ρ 却来自 2020 年的 LASCO 帧。只有当那时的年与 ρ 和现在差不多时，陈述才能说的是 18 世纪 30 年代。一个时代的数据检验不了这一点，所以把它点名写出，而不是假定：P 放宽 0.05 天，ρ 加 0.1，陈述里写上"或者它们变化得更多"。布拉德雷自己的星给出部分检验：从他的读数中自由拟合出的周期 365.28 ± 0.05 天（第 3.3 节），落在放宽后的 P 区间之内。

Now put the least favourable values into the identity: the smallest K, the largest s (s ≤ 0.0707, section 7.4), the shortest P (the sidereal year of section 3.2) and w̄ = −w for the lower end (w = 0.1 km/s, the tolerance on the pattern from section 6.2); the largest K, s = 0, the longest P and w̄ = +w for the upper end (s enters as 1 − s², so a larger s only lowers the result). K is κc with κ anywhere in section 3.3's interval, 14.95–25.17″, give or take w. Lower end: K = 21.63 km/s (section 6.2); 1 − s² ≥ 1 − 0.0707² = 0.995; P = 364.78 − 0.05 = 364.73 days = 31 512 672 s; so r̄_λ = (31 512 672 s / 2π) × (21.63 × 0.995 + (−0.1)) km/s = 5 015 398 s × 21.42 km/s = 107.4 million km. Upper end: K = 36.68 km/s, s = 0, P = 365.89 + 0.05 = 365.94 days = 31 617 216 s; so r̄_λ = (31 617 216 s / 2π) × (36.68 + 0.1) km/s = 5 032 036 s × 36.78 km/s = 185.1 million km. (The frame's rotation changes these by less than 0.001 %.) The result:

现在把最不利的值代入恒等式：下端取最小的 K、最大的 s（第 7.4 节，s ≤ 0.0707）、最短的 P（第 3.2 节的恒星年）与 w̄ = −w（w = 0.1 km/s，第 6.2 节对样式的容差）；上端取最大的 K、s = 0、最长的 P 与 w̄ = +w（s 以 1 − s² 的形式进入，s 越大结果只会越小）。K 是 κc，κ 可以在第 3.3 节的区间 14.95–25.17″ 中任取，再加减 w。下端：K = 21.63 km/s（第 6.2 节）；1 − s² ≥ 1 − 0.0707² = 0.995；P = 364.78 − 0.05 = 364.73 天 = 31 512 672 秒；所以 r̄_λ = (31 512 672 秒 ÷ 2π) × (21.63 × 0.995 + (−0.1)) km/s = 5 015 398 秒 × 21.42 km/s = 1.074 亿千米。上端：K = 36.68 km/s，s = 0，P = 365.89 + 0.05 = 365.94 天 = 31 617 216 秒；所以 r̄_λ = (31 617 216 秒 ÷ 2π) × (36.68 + 0.1) km/s = 5 032 036 秒 × 36.78 km/s = 1.851 亿千米。（参考架的转动对它们的影响小于 0.001 %。）结果：

> **In the 1730s, the Earth–Sun distance averaged over the Sun's longitude lay between 107.4 and 185.1 million km — or the Earth's motion departed from the aberration pattern by more than 0.1 km/s, or the star frame rotated by more than 1″ per year, or the year changed by more than 0.05 day or ρ (the ratio of the Sun's fastest to slowest daily motion among the stars) by more than 0.1 between the 1730s and 2020, or one of the instrument conditions of sections 3.2 and 3.3 failed (Bradley's sector scale or steadiness, the LASCO geometry or pointing).**
>
> **18 世纪 30 年代，按太阳黄经平均的日地距离介于 1.074 亿与 1.851 亿千米之间——或者地球的运动偏离光行差样式超过 0.1 km/s，或者恒星参考架每年转动超过 1″，或者从 18 世纪 30 年代到 2020 年，年的长度变化超过 0.05 天或 ρ（太阳在恒星间每日移动最快与最慢之比）变化超过 0.1，或者第 3.2、3.3 节的某个仪器条件不成立（布拉德雷扇形仪的尺度或稳定，LASCO 的成像几何或指向）。**

This "or" statement is certain in the sense of this series. Its inputs are our own measurements of sections 3.2 and 3.3, the laboratory law of the speed of light, and mathematics, each at its safe end. It is a **disjunction**: a statement of the form "A or B or C". It does not claim that the pattern holds or that the frame is steady. It claims that if they do, and if the instruments and the epoch behaved as named, the distance is in the interval. The instrument conditions are carried over from the two steps it rests on: a result is never more certain than its inputs. Disjunctions like this are how the series stays honest about what it has not yet established. For comparison only (none of these is an input; by the rule of section 2.1 of the README, a value outside the interval would demote the statement): today's astronomical unit and orbital eccentricity imply 149.58 million km for this average (a √(1 − e²) = 149.598 × √(1 − 0.0167²) = 149.598 × 0.99986 = 149.577 million km), inside the interval. The first version of this chapter, built from the twentieth-century aberration programmes, the IERS year and an ephemeris, gave 148.0–151.5 million km around 1900, also inside.

这个带"或者"的陈述按本系列的意义是确定的。它的输入是第 3.2、3.3 节我们自己的测量、光速的实验室定律与数学，每一项都取在稳妥的一端。它是一个**析取式（disjunction）**：形如"A 或 B 或 C"的陈述。它并不声称样式成立或参考架不转；它声称如果它们成立、仪器与时代也如所写的那样，距离就在区间之内。仪器条件是从它所依据的两步继承来的：一个结果绝不会比它的输入更确定。本系列正是用这样的析取式，老老实实地交代自己还没有确立什么。仅作对照（都不是输入；按 README 第 2.1 节的规则，若落在区间之外，这个陈述就会降级）：由今天的天文单位与轨道偏心率推出的这一平均值是 1.4958 亿千米（a √(1 − e²) = 1.49598 × √(1 − 0.0167²) = 1.49598 × 0.99986 = 1.49577 亿千米），在区间之内。本章第一版由二十世纪的光行差观测项目、IERS 的年与历表得到 1900 年前后 1.480–1.515 亿千米，也在区间之内。

Why "averaged over longitude"? Because that is what the identity gives. If the orbit is an ellipse (which we have not shown), this average equals the ellipse's **semi-minor axis** b. To see it, write the ellipse as r = p / (1 + e cos(λ − λ₀)), where λ₀ is the longitude of the nearest point (the shift does not change an integral over a full turn); then ∮ dλ / (1 + e cos λ) = 2π / √(1 − e²), so r̄_λ = p / √(1 − e²); for an ellipse the constant p equals a(1 − e²), where a is the semi-major axis (half the long axis): the nearest distance is p/(1 + e) and the farthest p/(1 − e), and these two add up to the long axis 2a, so r̄_λ = a √(1 − e²) = b. The astronomical unit is (essentially) a. Getting from b to a needs the shape, which is why the astronomical unit itself stays outside what this chapter can make certain. *If* the orbit obeys Kepler's first two laws, the length s of section 7.4 (the length of ⟨t̂⟩) equals the eccentricity e of section 5.3 (how far the ellipse is from a circle): section 6.2 showed that the exact pattern gives r = (h/K) / (1 − s cos(λ − λ₀)), which is the ellipse above with p = h/K and e = s (λ₀ shifted by 180°). So e ≤ 0.071 and a = b / √(1 − e²) ≤ 185.09 / √(1 − 0.071²) = 185.09 / 0.9975 = 185.56 million km (185.09 is the unrounded upper end of the interval above), rounded outward to 185.6; and a ≥ b keeps the lower end at 107.4.

为什么是"按黄经平均"？因为恒等式给出的就是它。如果轨道是椭圆（我们并没有证明），这个平均就等于椭圆的**半短轴** b。验证：把椭圆写成 r = p / (1 + e cos(λ − λ₀))，λ₀ 是最近点的黄经（整圈积分不受这一平移影响）；则 ∮ dλ / (1 + e cos λ) = 2π / √(1 − e²)，所以 r̄_λ = p / √(1 − e²)；对椭圆，常数 p 等于 a(1 − e²)，a 是半长轴（长轴的一半）：最近距离是 p/(1 + e)，最远是 p/(1 − e)，两者之和就是长轴 2a，所以 r̄_λ = a √(1 − e²) = b。天文单位（基本上）就是 a。从 b 到 a 需要知道形状，所以天文单位本身留在本章能确定的范围之外。*如果*轨道遵守开普勒第一、第二定律，第 7.4 节的长度 s（⟨t̂⟩ 的长度）就等于第 5.3 节的偏心率 e（椭圆偏离圆的程度）：第 6.2 节表明，精确的样式给出 r = (h/K) / (1 − s cos(λ − λ₀))，这就是上面的椭圆，其中 p = h/K、e = s（λ₀ 移动 180°）。所以 e ≤ 0.071，a = b / √(1 − e²) ≤ 1.8509 / √(1 − 0.071²) = 1.8509 / 0.9975 = 1.8556 亿千米（1.8509 亿千米是上面区间未取整的上端），向外取整为 1.856 亿千米；a ≥ b 使下端仍为 1.074。

### 7.6 Where the width comes from · 宽度从哪里来

The interval is about ±27 % wide (half-width (185.1 − 107.4) / 2 = 38.9 million km, centre (185.1 + 107.4) / 2 = 146.3 million km, and 38.9 / 146.3 = 27 %), and almost all of it is κ. Section 3.3's floor is the largest share, ±35 million km. Its main term is the difference between the two halves of Bradley's readings, and most of that difference is the later half's own noise: 150 readings, mostly of three stars. Next comes κ's five standard deviations with the sector's scale, ±2.2 million km. Then the tolerance w on the pattern, ±1.0 million km: it enters twice, once in K and once as w̄. The year, widened for the epoch, moves the ends by −0.2 and +0.3 million km. The uneven pace, also widened for the epoch, lowers the lower end by 0.5 million km. The frame's rotation moves them by much less. So doing better needs, first, aberration readings whose systematic errors the data themselves can bound: a longer or denser series, or a rule for the halves that separates noise from systematics, fixed before the data are seen. That is a **measurement frontier**: we know what is missing, and it is precision, not a principle. After that, the pattern's shape, which needs gravity (the next chapter, Z12).

区间的宽度约为 ±27 %（半宽 (1.851 − 1.074) ÷ 2 = 0.3885 亿千米，中点 (1.851 + 1.074) ÷ 2 = 1.4625 亿千米，0.3885 ÷ 1.4625 = 27 %），几乎全部来自 κ。最大的一份是第 3.3 节的误差底限，±3 500 万千米。它的主要一项是布拉德雷读数前后两半之差，而这个差的大部分是后一半自己的噪声：150 个读数，主要来自三颗星。其次是 κ 的五个标准差与扇形仪的尺度，±220 万千米。然后是样式的容差 w，±100 万千米：它进入两次，一次在 K 中，一次作为 w̄。按时代放宽后的年，使两端移动 −20 万与 +30 万千米。同样按时代放宽的不均匀性，使下端降低 50 万千米。参考架的转动影响小得多。所以要做得更好，首先需要系统误差能由数据本身界定的光行差读数：更长或更密的序列，或者在看数据之前定下能把噪声与系统误差分开的两半规则。这是一个**测量边界（measurement frontier）**：我们知道缺的是什么，缺的是精度，而不是原理。其次才是样式的形状，那需要引力（下一章 Z12）。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/7-5-distance-own-data.svg" width="720" alt="The Earth-Sun distance interval from our own data and where its width comes from"></p>

**Figure 7.5.** Top: the certain interval for the longitude-averaged distance in the 1730s from Bradley's κ and LASCO's year and ρ, with the semi-major axis if Kepler's first two laws hold (dashed). Below it, for comparison only: the first version's narrower interval from literature values, the single number κ alone gives through the circle of section 7.1, and today's value. Bottom: how far each input moves each end.<br>
**图 7.5** 上：由布拉德雷的 κ 与 LASCO 的年和 ρ 得到的 18 世纪 30 年代经度平均日地距离的确定区间；虚线是开普勒前两定律成立时的半长轴。其下仅作对照：第一版由文献值得到的较窄区间、只用 κ 经第 7.1 节的圆得到的一个数，以及今天的值。下：每项输入把两端各推多远。

### 7.7 A second route: timing a pulsar · 第二条路线：给脉冲星计时

The interval of section 7.5 is wide because Bradley's later readings are weak. A route that does not use angles at all would test it. The millisecond pulsar J1730-2304 lies about 0.2° from the plane of the Earth's path (catalogue value, quoted) and has no companion. Its pulses come every 8.12 ms. In a year their arrival times swing by about 2 × 499 s (light crosses the quoted astronomical unit, 149 600 000 km, in 149 600 000 km / 299 792 km/s = 499 s): when the Earth is on the pulsar's side of the Sun, the pulses arrive early. So the swing is the width of the Earth's path along the pulsar's direction, in light-seconds. No aberration, no κ and no Bradley enter.

第 7.5 节的区间宽，是因为布拉德雷后期的读数弱。一条完全不用角度的路线可以检验它。毫秒脉冲星 J1730-2304 离地球路径的平面约 0.2°（星表值，引用），而且没有伴星。它的脉冲每 8.12 ms 一个。一年中到达时间摆动约 2 × 499 s（光走过引用的天文单位 149 600 000 km 要 149 600 000 km ÷ 299 792 km/s = 499 s）：地球在太阳靠脉冲星的一侧时，脉冲早到。所以这个摆动就是地球路径沿脉冲星方向的宽度，以光秒计。光行差、κ 与布拉德雷都不进入。

The catch is counting. An arrival time says where in its 8 ms cycle a pulse arrived, not which pulse it was. Over twenty years there are about 20 × 3.156 × 10⁷ s / 0.00812 s = 8 × 10¹⁰ pulses. To know the swing to a second, every arrival time must be assigned the right pulse number, and that needs a model of the Earth's motion good to well under 8 ms (0.008 s × 299 792 km/s = 2 400 km of light travel) at every observation. We pre-registered such a model before fitting (README 2.7, 4.8). It has a yearly part of free shape, a monthly part (the Earth swings around its common centre with the Moon), slow terms, and other periods found in the data. It has no law of gravitation.

难处在于计数。一个到达时间只说明脉冲落在它 8 ms 周期的哪个位置，不说明它是第几个脉冲。二十年里大约有 20 × 3.156 × 10⁷ s ÷ 0.00812 s = 8 × 10¹⁰ 个脉冲。要把摆动知道到一秒，就要给每个到达时间配上正确的脉冲编号，而这需要一个在每次观测时都准到远小于 8 ms（光走 0.008 s × 299 792 km/s = 2 400 km）的地球运动模型。拟合之前，我们预注册了这样一个模型（README 2.7、4.8）。它有一个形状自由的周年部分、一个月部分（地球绕它与月球的共同中心摆动）、缓慢项，以及在数据中找到的其他周期。它不用引力定律。

It does not reach that accuracy. After the pre-registered fit the arrival times still miss by 2.6 ms rms and by up to 28 ms, about three and a half pulses (28 ms / 8.12 ms = 3.45); 14 % miss by more than a quarter pulse (8.12 ms / 4 = 2.03 ms). One 5σ clip would remove 2.3 % of them, above the 2 % the rules allow, so the fit stopped. Both entries are frontiers. The reason is now known, from the ephemeris used only for diagnosis: along the pulsar's direction, the Sun itself moves about the centre of the solar system by several light-seconds over these twenty years, pulled mainly by Jupiter and Saturn. The Earth's path also carries ripples of a few milliseconds, at periods near 400 and 220 days. A gravity-free model has to discover each of these terms from about 600 arrival times. Fed JPL's own noise-free Earth at the same times, with the same weights, the pre-registered model stops in the same way, so the stop is not in the data. After the stop we tried other settings, and they are reported, not used. They give a swing between 976.2 and 998.0 s, and none brings every arrival time within a quarter pulse.

它达不到这个精度。按预注册的方式拟合之后，到达时间的残差仍有 2.6 ms rms，最大 28 ms，约三个半脉冲（28 ms ÷ 8.12 ms = 3.45）；14 % 的残差超过四分之一脉冲（8.12 ms ÷ 4 = 2.03 ms）。做一次 5σ 剔除会删去其中 2.3 %，超过规则允许的 2 %，所以拟合停止。两个条目都是边界。原因现在知道了（由只用于诊断的历表得知）：沿脉冲星方向，太阳自己在这二十年里绕太阳系中心移动好几个光秒，主要是木星与土星的拉动。地球的路径上还有几毫秒的起伏，周期在 400 天与 220 天附近。一个不用引力的模型，要从大约 600 个到达时间里把这些项一项项找出来。把 JPL 自己的无噪声地球放在同样的时刻、用同样的权重喂给预注册的模型，它以同样的方式停止，所以停止不在数据。停止之后我们试了其他设置，结果只报告，不使用。它们给出的摆动在 976.2 与 998.0 s 之间，没有一种能让每个到达时间都落在四分之一脉冲以内。

The published timing solution, which uses a gravitational ephemeris of the solar system, puts every one of these arrival times within 0.11 pulse (69 µs rms). That ephemeris is not ours yet. We used it only to number the pulses at the start. So this route is open once the law of gravitation is earned (Z12), or with denser timing than these 30 arrival times a year.

已发表的计时解用的是太阳系的引力历表，它把这些到达时间每一个都放在 0.11 个脉冲以内（69 µs rms）。那个历表还不是我们的。我们只用它在开始时给脉冲编号。所以，等引力定律挣得之后（Z12），或者有比每年 30 个到达时间更密的计时，这条路线就会打开。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/7-7-0-pulsar-raw-data.svg" width="720" alt="One IPTA arrival-time line with its fields labelled, all 648 arrival times, and the timing-solution lines"></p>

**Figure 7.7-0.** Where the numbers of this section come from. A: one arrival time as written in the IPTA file, with each field marked used or not used, and the conversion of its date (MJD) into a clock time written out. B: all 648 arrival times in the ten files by telescope and receiver; the 35 near the yearly passage behind the Sun (pink) are dropped before any fit. C: the published timing solution; its position, spin and dispersion are used once, only to start counting pulses, and its parallax, planetary ephemeris and offsets are not used.<br>
**图 7.7-0** 本节数字从哪里来。A：IPTA 文件中一个到达时间的原文，每个字段标出用或不用，并写出把日期（MJD）换成时钟时刻的算式。B：十个文件中全部 648 个到达时间，按望远镜与接收机分行；每年从太阳背后经过前后的 35 个（粉）在任何拟合之前剔除。C：已发表的计时解；它的位置、自转与色散只用一次，作为数脉冲的起点，它的视差、行星历表与偏移不用。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/7-7-pulsar-frontier.svg" width="720" alt="Timing residuals of J1730-2304 under a gravity-free model, and the yearly swing under several model choices"></p>

**Figure 7.7.** Top: the arrival times of J1730-2304, 1994–2014, minus the pre-registered gravity-free model, against a quarter pulse (band) and half a pulse (dotted). Bottom: the yearly swing under the pre-registered setting and the settings tried after the stop (reported, not used).
**图 7.7** 上：J1730-2304 在 1994–2014 年的到达时间减去预注册的、不用引力的模型，与四分之一脉冲（带）和半个脉冲（虚线）对照。下：预注册设置以及停止之后所试各设置下的周年摆动（只报告，不使用）。

## 8. What we now know, and what we do not · 我们现在知道什么，还不知道什么

**Established in this chapter (certain), from our own measurements:** the sky turns once in a sidereal day (section 3.1); the Sun returns to the same stars after 364.78–365.89 days (section 3.2); every star near the zenith traces the same yearly loop, κ between 14.95″ and 25.17″ (section 3.3), so the Earth moves at 21.6–36.7 km/s relative to the Sun if the pattern holds (section 6.2); in the 1730s the longitude-averaged Earth–Sun distance was 107.4–185.1 million km, as the disjunction of section 7.5.

**本章由我们自己的测量确立的（确定）：** 天空每个恒星日转一圈（第 3.1 节）；太阳经过 364.78–365.89 天回到同一批恒星旁（第 3.2 节）；天顶附近的每颗星都画出同样的周年小圈，κ 在 14.95″ 与 25.17″ 之间（第 3.3 节），所以若样式成立，地球相对太阳以 21.6–36.7 km/s 运动（第 6.2 节）；18 世纪 30 年代，按黄经平均的日地距离为 1.074–1.851 亿千米，以第 7.5 节的析取式成立。

**Not yet established, and what each needs:**

**尚未确立的，以及各自需要什么：**

- *A second, angle-free distance from pulsar timing.* Needs a model of the Earth's motion good to a few hundred km at every observation, which means the law of gravitation (Z12) or denser timing (section 7.7).
  *由脉冲星计时得到的第二个、不用角度的距离。* 需要一个在每次观测时都准到几百千米的地球运动模型，也就是需要引力定律（Z12）或更密的计时（第 7.7 节）。
- *That the Earth's velocity follows the pattern to 0.1 km/s.* Exactly, the pattern is Kepler's first two laws; excluding departures needs the law of gravitation (the next chapter, Z12) or a direct test of the pattern's shape.
  *地球的速度在 0.1 km/s 以内遵循样式。* 精确成立时，样式就是开普勒第一、第二定律；排除偏离需要引力定律（下一章 Z12），或者对样式形状的直接检验。
- *That the star frame does not rotate by more than 1″ per year.* This needs either a frame tied to very distant objects or a comparison with gyroscopes. Section 9.3 shows how modern astronomy does it, and what it assumes.
  *恒星参考架每年转动不超过 1″。* 这需要一个系在极远天体上的参考架，或者与陀螺仪比较。第 9.3 节说明现代天文学怎样做到，以及它假定了什么。
- *The astronomical unit (the semi-major axis).* Needs the orbit's shape (Kepler's first two laws). Section 10 measures part of that shape without gravity, for 2020.
  *天文单位（半长轴）。* 需要轨道的形状（开普勒第一、第二定律）。第 10 节不用引力测出了 2020 年形状的一部分。
- *A narrower distance from our own aberration readings.* Needs readings whose systematics the data themselves bound (section 7.6). Section 5 shows how much narrower the twentieth-century programmes' published values would make it (148.0–151.5 million km around 1900), but those are quoted, not recomputed from readings.
  *只用我们自己的光行差读数得到更窄的距离。* 需要系统误差能由数据本身界定的读数（第 7.6 节）。第 5 节说明二十世纪观测项目发表的值能把它收窄到什么程度（1900 年前后 1.480–1.515 亿千米），但那些是引用的值，不是由读数复算的。
- *That the year and ρ were the same in the 1730s as in 2020, to 0.05 day and 0.1.* Needs a second epoch measured the same way (a second LASCO-like series is not available for the 1730s; Bradley's own period is a partial test).
  *18 世纪 30 年代的年与 ρ 与 2020 年相同，到 0.05 天与 0.1 以内。* 需要用同样方法测量的第二个时代（18 世纪 30 年代没有类似 LASCO 的序列；布拉德雷自己的周期是部分检验）。

## 9. Dialogue with research of the last five years · 与近五年研究的对话

Our theorem now meets current research. We chose three papers that touch exactly the places where this chapter's reasoning meets observations: the ephemeris behind our ρ, the aberration of the whole Solar System, and the reference frame of the sky. For each we first say what the paper does, then how we talk with it, and what the dialogue concludes. A dialogue can confirm, but it can also expose a premise, approach the same quantity by another road, or raise a question in either direction. Nothing certain in this chapter depends on these dialogues; they are where it meets the research frontier.

我们的定理现在与当前研究相遇。我们选了三篇论文，它们恰好触及本章推理与观测相遇的地方：我们的 ρ 背后的历表、整个太阳系的光行差，以及天空的参考架。对每一篇，我们先说明论文做了什么，再说明我们怎样与它对话，以及对话得出什么。对话可以是印证，也可以是揭示前提、从另一条路到达同一个量，或者双向地提出问题。本章确定的结论都不依赖这些对话；它们是本章与研究前沿相遇的地方。

The verdict of each dialogue is one of four, and the rule for choosing it was decided before the comparison was made, so that the outcome could not steer the verdict: **proved** (their claim follows from what we have made certain), **refuted** (it contradicts it), **extended** (neither, but we have reached part of it by our own route, or resolved a premise it rests on), or **beyond the frontier** (it rests on premises we have not established, which we name).

每次对话的判定是四种之一，选择的规则在比较之前就定好，使结果无法左右判定：**证明**（他们的结论由我们已经确定的东西推出）、**证伪**（与之矛盾）、**扩展**（两者都不是，但我们用自己的路线到达了其中一部分，或消解了它依赖的一条前提），或**在边界之外**（它依赖我们尚未确立的前提，我们把前提点名写出）。

### 9.1 How modern astronomy knows the Earth's orbit · 现代天文学怎样知道地球的轨道

**The paper.** Park, Folkner, Williams and Boggs (2021), *The JPL Planetary and Lunar Ephemerides DE440 and DE441*, The Astronomical Journal 161, 105. An **ephemeris** is a table of where the Sun, Moon and planets are at each moment. DE440 is the one most of the world uses now. It is built by computing the motions of the planets, the Moon and 343 asteroids under general relativity, and adjusting their starting positions and masses until the computed motions match the measurements: radio ranging to spacecraft orbiting Mercury, Venus, Mars, Jupiter and Saturn (the round-trip time of a radio signal, which with c gives a distance to metres), positions of those spacecraft measured against quasars (very distant galaxies, see section 9.2) by combining radio telescopes far apart, which measures angles very finely, laser ranging to reflectors on the Moon, and optical observations. The inner planets' orbits are tied to the quasar frame to about 0.2 milliarcsecond (0.0002″). DE441 is a companion fitted to the same data and extended over a longer time span.

**论文。** Park、Folkner、Williams 与 Boggs（2021），《JPL 行星与月球历表 DE440 和 DE441》，《天文学杂志》161, 105。**历表**（ephemeris）是太阳、月球与行星在每一时刻位置的表。DE440 是当今世界上用得最多的一份。它的做法是：在广义相对论下计算行星、月球与 343 颗小行星的运动，调整它们的初始位置与质量，直到算出的运动与测量相符；测量包括对环绕水星、金星、火星、木星与土星运行的航天器的无线电测距（无线电信号往返的时间，乘以 c 给出精确到米的距离）、把相距很远的射电望远镜组合起来、以类星体（极远的星系，见第 9.2 节）为参照精细测得的这些航天器的位置、对月面反射器的激光测距，以及光学观测。内行星轨道与类星体参考架的对准精度约为万分之二角秒（0.2 毫角秒）。DE441 是拟合同一组数据、时间跨度更长的配套版本。

**How we talk with it.** *Exposing a premise of our own.* In the first version our ρ, the ratio of the Sun's fastest to slowest daily motion, came from the Horizons service, which serves DE441: one of our inputs was the output of a gravitational fit. Section 3.2 now measures ρ from the LASCO frames, 1.069, against DE441's 1.07, with no law of motion; the premise is gone. *Comparison.* From DE441's daily distances and longitudes for 1900 we computed its longitude-averaged distance in exactly the sense of section 7: 149.577 million km, inside our 107.4–185.1 (and inside the first version's 148.0–151.5). It equals the semi-minor axis implied by today's astronomical unit and eccentricity, as section 7.5 says it should for an ellipse. *A question.* DE441 knows the shape of the orbit because it assumes gravity. Could the shape be measured without it? That question became our exploration (section 10), where DE441 serves once more as the comparison.

**我们怎样与它对话。** *揭示我们自己的一条前提。* 第一版中，我们的 ρ（太阳每日移动最快与最慢之比）取自 Horizons 服务，而它提供的是 DE441：我们的一个输入是一次引力拟合的输出。现在第 3.2 节由 LASCO 帧测得 ρ = 1.069（DE441 给出 1.07），不用任何运动定律；这条前提已经去掉。*对照。* 由 DE441 在 1900 年的每日距离与黄经，我们严格按第 7 节的意义算出它按黄经平均的距离：1.49577 亿千米，在我们的 1.074–1.851 亿千米之内（也在第一版的 1.480–1.515 亿千米之内）。它等于由今天的天文单位与偏心率推出的半短轴，正如第 7.5 节所说的椭圆应有的那样。*一个问题。* DE441 知道轨道的形状，因为它假定了引力。不用引力能不能测出形状？这个问题成为我们的探索（第 10 节），DE441 在那里再次作为对照。

**Verdict: extended.** Both of DE441's numbers we compared fall inside our intervals, and we reach them, at our precision, without the law of gravitation (apart from our ρ, whose small role we have just measured). DE441's own precision, millions of times better, rests on gravity and stays beyond this chapter's frontier. The verdict is modest: our intervals are so much wider than DE441's errors that agreement was expected, and the 2020 comparison doubles as a check of our own exploration (section 10).

**判定：扩展。** 我们比较的两个 DE441 数值都落在我们的区间之内，而我们在自己的精度上不用引力定律就到达了它们（除了我们的 ρ，它的作用很小，刚才已经量过）。DE441 自身高出几百万倍的精度依赖引力，留在本章的边界之外。这个判定分量不重：我们的区间比 DE441 的误差宽得多，相符在意料之中；而且 2020 年的对照同时也是对我们自己探索的检查（第 10 节）。

### 9.2 Aberration on the scale of the Galaxy · 银河尺度上的光行差

**The paper.** Gaia Collaboration, Klioner et al. (2021), *Gaia Early Data Release 3: Acceleration of the Solar System from Gaia astrometry*, Astronomy & Astrophysics 649, A9. The Gaia spacecraft measures the positions of more than a billion objects. Among them are about 1.6 million **quasars**, very distant galaxies with brilliant cores, so far away that their own motions across the sky should be undetectable. Yet in Gaia's data their positions drift, all together, in a pattern that converges on one point of the sky, at about 5.05 microarcseconds (0.000 005 05″) per year. The authors explain this as aberration again: the Solar System is moving around the centre of the Galaxy, so its velocity slowly changes direction, and the aberration of every distant source changes with it. From the drift they infer an acceleration of the Solar System of (2.32 ± 0.16) × 10⁻¹⁰ m/s², pointing close to the Galactic centre, in good agreement with what the Galaxy's gravity predicts.

**论文。** Gaia 合作组，Klioner 等（2021），《Gaia 早期第三次数据发布：由 Gaia 天体测量得到的太阳系加速度》，《天文学与天体物理》649, A9。Gaia 航天器测量了十亿以上天体的位置。其中约有 160 万个**类星体（quasar）**：核心极亮的遥远星系，远到它们自身在天空中的运动应当无法察觉。然而在 Gaia 的数据中，它们的位置一起漂移，汇聚向天空中的一点，每年约 5.05 微角秒（1 微角秒 = 百万分之一角秒 = 0.000 001″）。作者把这解释为又一种光行差：太阳系绕银河系中心运动，它的速度方向在缓慢改变，每个遥远源的光行差也随之改变。由这一漂移，他们推出太阳系的加速度为 (2.32 ± 0.16) × 10⁻¹⁰ m/s²，指向接近银心，与银河系引力的预期很好地相符。

**How we talk with it.** *A complementary method.* This is the law of section 4, applied to a velocity that turns once in about 200 million years instead of once a year. Section 6.1 said that the Sun's own velocity shifts every star by a constant amount that cannot be seen; the paper recounts that astronomers already noted this in the nineteenth century, and shows that what *can* be seen is the slow change of that shift. *Exposing premises.* Reading the drift as an acceleration requires that the quasars, on average, have no motion of their own across the sky: an assumption about the distant Universe, not an observation. Gaia's processing also takes the Earth's velocity from a planetary ephemeris (INPOP10e). *A question to us.* The first version's result said "around 1900". Does the slowly changing velocity of the Solar System matter? We computed it for that version: over Doolittle's 22 years the drift changes the aberration by 22 × 5.05 µas = 111 µas = 0.11 milliarcsecond (0.000 11″), forty-five times below a tenth of that version's floor on κ (0.050″ / 10 = 0.005″ = 5 milliarcseconds, and 5 / 0.11 = 45); over 120 years the Solar System's velocity changes by 2.32 × 10⁻¹⁰ m/s² × 120 × 3.156 × 10⁷ s = 0.88 m/s, against a tolerance w of 100 m/s (section 6.2's w = 0.1 km/s). It does not matter. For the present result (Bradley, the 1730s) the margins are wider: the floor on κ is 4.80″, 4.80″ / 0.050″ = 96 times the first version's, and from the 1730s to 2020 the velocity changes by 2.32 × 10⁻¹⁰ m/s² × 290 × 3.156 × 10⁷ s = 2.1 m/s. (Strictly, a slowly changing aberration is absorbed into the stars' catalogued motions and does not alter the yearly loop at all; the 0.11 is an upper bound.)

**我们怎样与它对话。** *方法互补。* 这是第 4 节的定律，只是用在一个两亿年才变化一圈、而不是一年变化一圈的速度上。第 6.1 节说，太阳自身的速度把每颗恒星移动一个看不出来的固定量；论文回顾说，十九世纪的天文学家就已经注意到这一点，并表明*能*看出来的，是这一移动的缓慢变化。*揭示前提。* 把漂移读成加速度，要求类星体平均而言没有自身在天空中的运动：这是关于遥远宇宙的一条假设，不是观测。Gaia 的处理还从一份行星历表（INPOP10e）中取地球的速度。*向我们提出的问题。* 第一版的结果说"1900 年前后"。太阳系速度的缓慢变化有影响吗？我们按那一版算了：在 Doolittle 的 22 年里，漂移使光行差变化 22 × 5.05 微角秒 = 111 微角秒 = 0.11 毫角秒（0.000 11″），比那一版 κ 误差底限的十分之一（0.050″ ÷ 10 = 0.005″ = 5 毫角秒）还小四十五倍（5 ÷ 0.11 = 45）；120 年里太阳系速度变化 2.32 × 10⁻¹⁰ m/s² × 120 × 3.156 × 10⁷ 秒 = 0.88 m/s，而容差 w 是 100 m/s（第 6.2 节的 w = 0.1 km/s）。没有影响。对本版的结果（布拉德雷，18 世纪 30 年代），余量更大：κ 的误差底限是 4.80″，是第一版的 4.80″ ÷ 0.050″ = 96 倍；从 18 世纪 30 年代到 2020 年，速度变化 2.32 × 10⁻¹⁰ m/s² × 290 × 3.156 × 10⁷ 秒 = 2.1 m/s。（严格说，缓慢变化的光行差会并入星表中恒星的自行，根本不改变周年小圈；0.11 是一个上界。）

**Verdict: beyond the frontier.** Their measurement is, in our terms, almost all mathematics, observation and the law of aberration; what separates it from certainty is one premise about the quasars and the trust placed in Gaia's processing.

**判定：在边界之外。** 按我们的说法，他们的测量几乎全部由数学、观测与光行差定律构成；把它与"确定"隔开的，是关于类星体的一条前提，以及对 Gaia 处理流程的信任。

### 9.3 What "the stars do not rotate" means · "恒星不转"是什么意思

**The paper.** Gaia Collaboration, Klioner et al. (2022), *Gaia Early Data Release 3: The celestial reference frame (Gaia-CRF3)*, Astronomy & Astrophysics 667, A148. A catalogue of positions can be turned as a whole, slowly and steadily, without changing any observation: the measurements fix the stars relative to each other, not relative to absolute space. Gaia fixes this freedom with its 1.6 million quasars, requiring that on average they do not rotate. After this, the remaining rotation is below 1 microarcsecond (0.000 001″) per year for the quasars; the bright stars, which Gaia measures in a different mode, turned out to rotate relative to the faint ones by up to 80 microarcseconds (0.000 08″) per year until corrected. That was found by Cantat-Gaudin and Brandt (2021), who compared the motions of bright and faint stars in the same regions of the sky, and of bright stars with their positions measured by the Hipparcos satellite 25 years earlier. The paper is explicit that the no-rotation of distant objects is an assumption: in Newton's terms it means no rotation relative to absolute space, and Gaia's observations cannot prove or disprove the deeper principle behind it.

**论文。** Gaia 合作组，Klioner 等（2022），《Gaia 早期第三次数据发布：天球参考架（Gaia-CRF3）》，《天文学与天体物理》667, A148。一份位置星表可以整体缓慢而均匀地转动，而不改变任何观测：测量确定的是恒星彼此之间的位置，而不是相对于绝对空间的位置。Gaia 用它的 160 万个类星体固定这一自由度，要求它们平均而言不转动。这样处理之后，类星体剩余的转动低于每年 1 微角秒（0.000 001″）；Gaia 用另一种模式测量的亮星，在改正之前相对暗星转动最多每年 80 微角秒。这是 Cantat-Gaudin 与 Brandt（2021）发现的：他们比较了同一天区中亮星与暗星的运动，以及亮星与 25 年前依巴谷（Hipparcos）卫星测得的位置。论文明确说明，遥远天体不转动是一条假设：按牛顿的说法，它指相对于绝对空间不转动，而 Gaia 的观测既不能证明也不能否定其背后更深的原理。

**How we talk with it.** *Comparison.* Our final statement keeps open the alternative that the star frame rotates faster than 1″ per year. The stars of the classical programmes are bright stars; even before that correction, Gaia's bright-star frame was tied to the quasars to 80 microarcseconds per year; we use this uncorrected figure because it is the larger, safer one, and it is still 1″ / 0.000 08″ = 12 500 times tighter than 1″ per year. *Exposing premises.* That tie rests on the same premise as section 9.2, the quasars as a whole being at rest, plus Gaia's calibration of bright stars. So the most precise modern answer to "does the star frame rotate?" is itself built on an assumption, stated openly. One more caution: Gaia's frame is today's; the programmes around 1900 used the star catalogues of their own time, whose rotation would have to be bounded on its own terms.

**我们怎样与它对话。** *对照。* 我们最后的陈述保留了恒星参考架每年转动快于 1″ 这一选项。经典观测项目用的是亮星；即使在那次改正之前，Gaia 的亮星参考架与类星体的联系也精确到每年 80 微角秒；我们用这个未改正的数，因为它更大、更稳妥，而它仍比每年 1″ 紧 1″ ÷ 0.000 08″ = 12 500 倍。*揭示前提。* 这一联系依赖与第 9.2 节相同的前提，即类星体整体静止，再加上 Gaia 对亮星的定标。所以对"恒星参考架转不转"最精确的现代回答，本身也建立在一条公开说明的假设之上。还要提醒一点：Gaia 的参考架是今天的；1900 年前后的观测项目用的是当时的星表，其转动要另行界定。

**Verdict: beyond the frontier.** If we admitted that premise and Gaia's calibration, one alternative of our disjunction would be excluded with a huge margin. We do not admit them here; the result shows exactly what admitting them would buy.

**判定：在边界之外。** 如果我们接受那条前提与 Gaia 的定标，我们析取式中的一个选项就会以巨大的余量被排除。这里我们不接受它们；结果确切地显示了接受它们能换来什么。

## 10. Exploration: the shape of the orbit without gravity · 探索：不用引力看轨道的形状

### 10.1 The question · 问题

Section 9.1 left a question. DE441 knows the shape of the Earth's orbit because it fits the law of gravitation; we could not say anything certain about the shape. Is there a way to see the shape with geometry alone? There is a simple one: the Sun's apparent size. A ball of fixed size looks smaller when it is farther away. If we can measure the Sun's apparent radius precisely through the year, the ratio of its largest to its smallest value is the ratio of the largest to the smallest distance.

第 9.1 节留下了一个问题。DE441 知道地球轨道的形状，是因为它拟合了引力定律；而我们对形状说不出任何确定的东西。有没有办法只用几何看见形状？有一个简单的办法：太阳的视大小。大小不变的球，离得越远看起来越小。如果能在一年中精确地测出太阳的视半径，它最大值与最小值之比，就是最大与最小距离之比。

<details><summary><b>Process note · 过程注</b></summary>

The method and the criteria of this exploration were fixed before looking at the data, so that the data could not steer them.

这项探索的方法与判据是在看数据之前定下的，使数据无法左右它们。

</details>

### 10.2 The geometry · 几何

A sphere of radius a seen from distance d has angular radius θ with sin θ = a / d. A camera whose pixels each cover an angle p records the radius as R = θ / p pixels. So d = a / sin(pR), and for two days

半径为 a 的球，从距离 d 处看，角半径 θ 满足 sin θ = a / d。每个像素覆盖角度 p 的相机，把半径记为 R = θ / p 个像素。所以 d = a / sin(pR)，对两天而言

`d₁ / d₂ = sin(p R₂) / sin(p R₁) ≈ R₂ / R₁`

The approximation is good to better than one part in 10⁵ for the Sun, whose radius is only a quarter of a degree: sin x ≈ x (1 − x²/6), and with x = 0.27° = 0.0047 radian, x²/6 = 4 × 10⁻⁶. Neither a nor p needs to be known, only that their ratio a / p stays the same through the year. If on every day it stays within a fraction ε of one fixed value, the distance ratio is known to within about ±2ε (one ε from each of the two days).

对太阳来说，这个近似好于 10⁵ 分之一，因为它的半径只有四分之一度：sin x ≈ x (1 − x²/6)，取 x = 0.27° = 0.0047 弧度，x²/6 = 4 × 10⁻⁶。a 与 p 都不必知道，只要它们的比值 a / p 一年中不变。若它每天都保持在某一固定值的 ε 倍以内，距离比就精确到约 ±2ε（两天各贡献一个 ε）。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/10-2-apparent-size.svg" width="720" alt="The Sun's apparent size at its nearest and farthest"></p>

**Figure 10.2.** The same Sun looks larger when nearer, so the ratio of distances is the inverse ratio of the radii measured in pixels. The difference is exaggerated; the real ratio is 1.034.<br>
**图 10.2** 同一个太阳离得近时看起来更大，所以距离之比等于以像素计的半径之比的倒数。差别做了放大；实际比值约 1.034。

### 10.3 The data · 数据

The Helioseismic and Magnetic Imager (HMI) on NASA's Solar Dynamics Observatory (SDO) has photographed the Sun every 45 seconds since 2010 on a 4096 × 4096 camera, each pixel spanning about 0.5″ (half an arcsecond). Its processing fits the edge of the Sun in every image and records the result. We did not download any image: a query to the data centre at Stanford returned, for one image a day through 2020, the radius in pixels (about 30 kilobytes in all). Two days had no valid record; 364 days remained.

NASA 太阳动力学天文台（SDO, Solar Dynamics Observatory）上的日震与磁成像仪（HMI, Helioseismic and Magnetic Imager）自 2010 年起每 45 秒用一台 4096 × 4096 的相机给太阳拍一张照片，每个像素约张 0.5″（半角秒）。它的处理流程在每幅图像中拟合太阳的边缘并记录结果。我们没有下载任何图像：向斯坦福的数据中心查询，得到 2020 年每天一幅图像的像素半径（总共约 30 千字节）。有两天没有有效记录；剩下 364 天。

The Sun's radius was largest on 5 January, **1936.68 pixels**, and smallest on 5 July, **1872.88 pixels**: a ratio of 1936.68 / 1872.88 = **1.03407**. Call the true ratio of the Earth's largest to smallest distance from the Sun over the year **Q**; the measured ratio of radii estimates it. The day-to-day scatter of the fitted radius is only 0.004 pixels, 0.004 / 1900 = two parts in a million.

太阳半径在 1 月 5 日最大，**1936.68 像素**；在 7 月 5 日最小，**1872.88 像素**：比值 1936.68 ÷ 1872.88 = **1.03407**。把一年中地球离太阳最大与最小距离的真实比值记作 **Q**；测得的半径比是它的估计。拟合半径的逐日离散只有 0.004 像素，0.004 ÷ 1900 = 百万分之二。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/10-3-0-hmi-raw-data.svg" width="720" alt="Two SDO/HMI pictures of the Sun in January and July 2020, their edges, and the JSOC records the study reads"></p>

**Figure 10.3-0.** Where the numbers of this section come from. A: the Sun in SDO/HMI continuum light on the nearest and farthest days of 2020, at the same scale, with January's edge drawn on both. B: brightness against distance from the centre, averaged around the disc; our own check of the edge on these pictures gives a ratio of 1.0340 (not used by the study). C: the two JSOC records the study does read, as written, and the arithmetic that turns each into a radius in pixels (RSUN_OBS ÷ CDELT1) and the two into a ratio, 1.03407.<br>
**图 10.3-0** 本节数字从哪里来。A：2020 年最近与最远两天 SDO/HMI 连续谱中的太阳，比例相同，两幅都画上一月的边缘。B：亮度随离中心距离的变化（绕日面一周平均）；我们在这些图上自己核对边缘，得到比值 1.0340（研究不用它）。C：研究实际读取的两条 JSOC 记录原文，以及把每条变成以像素计的半径（RSUN_OBS ÷ CDELT1）、再把两者变成比值 1.03407 的算式。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/10-3-hmi-radius-2020.svg" width="720" alt="The Sun's radius in SDO/HMI images through 2020 and the interval for Q"></p>

**Figure 10.3.** Top: the Sun's radius in HMI pixels, one image a day through 2020. Bottom: the certain interval for Q that section 10.4 builds from it, with DE441's value inside (comparison only).<br>
**图 10.3** 上：2020 年每天一幅 HMI 图像中太阳的半径（像素）。下：第 10.4 节由它得到的 Q 的确定区间，DE441 的值在区间内（仅作对照）。

### 10.4 The safe interval · 稳妥的区间

Five allowances widen the measured ratio. The day-to-day scatter, taken at five times its size (it is measured from how unevenly the radius changes from day to day, which also picks up the orbit's own curvature, so it errs on the safe side). The chance that the true extreme fell between two daily images (measured from how much the radius changed from one day to the next around each extreme: under one part in 10⁵). SDO's position: it orbits the Earth at up to 42 200 km from the Earth's centre, so its distance to the Sun can differ from the Earth's by up to 42 200 km; dividing by a generous lower bound of 100 million km on the Sun's distance gives an allowance of 4.2 parts in 10⁴ for each of the two distances. SDO's own speed, about 3 km/s, which through aberration (section 4: light from the two opposite edges of the Sun is tilted by slightly different amounts) changes the Sun's apparent size by up to 1.1 parts in 10⁵. And the largest allowance, the one we cannot measure without an independent calibration: that the radius HMI's processing fits to the Sun's edge, compared with the Sun's true size over the camera's pixel scale, stays constant to ε = 10⁻³ over the year. This one condition covers three things at once: the Sun's size, the camera's scale, and any slow drift in how the edge is fitted, which day-to-day scatter cannot reveal. Added up, the allowances are 2 × 10⁻³ (ε, once for each of the two days) + 2 × 4.2 × 10⁻⁴ (SDO's position) + 3.5 × 10⁻⁵ (five times the scatter plus the sampling allowance, both days) + 1.1 × 10⁻⁵ (SDO's speed) + 1 × 10⁻⁵ (for the approximation of section 10.2 and rounding) = 2.90 × 10⁻³ of the ratio. So Q lies between about 1.03407 × (1 − 0.00290) = 1.03107 and 1.03407 × (1 + 0.00290) = 1.03707 (the program multiplies the factors rather than adding them, which gives the same digits), rounded outward to 1.031 and 1.0371. As in section 7.5, that last condition becomes an alternative in the statement rather than a hidden assumption:

五项余量加宽测得的比值。逐日离散，取其五倍（它由半径逐日变化的不均匀程度测得，其中也包含轨道本身的弯曲，所以偏于稳妥）。真正的极值落在相邻两幅每日图像之间的可能（由每个极值前后半径逐日变化的大小测得：不到 10⁵ 分之一）。SDO 的位置：它绕地球运行，离地心至多 42 200 km，所以它到太阳的距离与地球的距离至多相差 42 200 km；除以太阳距离的一个宽裕下限 1 亿千米，两个距离各有万分之 4.2 的余量。SDO 自身约 3 km/s 的速度，它通过光行差（第 4 节：来自太阳两侧相对边缘的光被倾斜的量略有不同）使太阳的视大小改变至多 10⁵ 分之 1.1。以及最大的一项，也是不借助独立定标就无法测量的一项：HMI 的处理流程对太阳边缘拟合出的半径，与“太阳的真实大小除以相机像元角尺度”相比，在一年中稳定到 ε = 10⁻³ 以内。这一个条件同时覆盖三件事：太阳的大小、相机的尺度，以及边缘拟合方式的任何缓慢漂移，后者是逐日离散看不出来的。加起来，余量是 2 × 10⁻³（ε，两天各一次）+ 2 × 4.2 × 10⁻⁴（SDO 的位置）+ 3.5 × 10⁻⁵（五倍离散加抽样余量，两天合计）+ 1.1 × 10⁻⁵（SDO 的速度）+ 1 × 10⁻⁵（第 10.2 节的近似与取整）= 比值的 2.90 × 10⁻³。所以 Q 约在 1.03407 × (1 − 0.00290) = 1.03107 与 1.03407 × (1 + 0.00290) = 1.03707 之间（程序把各因子相乘而不是相加，结果的位数相同），向外取整为 1.031 与 1.0371。和第 7.5 节一样，最后这个条件在陈述中成为一个选项，而不是一个隐藏的假设：

> **Over 2020, measured once a day at the same moment, the Earth's largest distance from the Sun was between 1.031 and 1.0371 times its smallest — or HMI's fitted size of the Sun, relative to its true size over the pixel scale, changed by more than one part in a thousand during the year.**
>
> **在 2020 年，每天在同一时刻测一次，地球离太阳的最大距离是最小距离的 1.031 至 1.0371 倍——或者 HMI 拟合出的太阳大小，相对于其真实大小与像元尺度之比，在一年中的变化超过千分之一。**

No law of gravitation was used: only geometry, the camera and the Sun. This is certain in the sense of this series. Note the words "once a day": between two images nothing we measured forbids the distance from wandering briefly and coming back. For a smooth orbit such as an ellipse, the true nearest and farthest points lie within the sampling allowance, so the eccentricity below, which assumes an ellipse anyway, covers them. (The two ends are rounded outward, which is why they have different numbers of digits.) If the orbit is an ellipse, with a its semi-major axis (section 7.5; not the Sun's radius of section 10.2) and e its eccentricity (section 5.3), its largest and smallest distances are a(1 + e) and a(1 − e), so Q = (1 + e)/(1 − e). Multiplying out, Q − Qe = 1 + e, so Q − 1 = e(Q + 1) and e = (Q − 1)/(Q + 1). With the unrounded ends, 0.03107 / 2.03107 = 0.0153 and 0.03707 / 2.03707 = 0.0182, so e lies between 0.0153 and 0.0182.

没有用任何引力定律：只用了几何、相机和太阳。按本系列的意义，它是确定的。注意“每天一次”这几个字：在两幅图像之间，我们测到的东西并不禁止距离短暂偏离再回来。对于椭圆这样平滑的轨道，真正的最近点与最远点落在抽样余量之内，所以下面的偏心率（本来就假定了椭圆）覆盖了它们。（两端都向外取整，所以位数不同。）如果轨道是椭圆，记 a 为它的半长轴（第 7.5 节；不是第 10.2 节的太阳半径）、e 为偏心率（第 5.3 节），最大与最小距离是 a(1 + e) 与 a(1 − e)，所以 Q = (1 + e)/(1 − e)。展开得 Q − Qe = 1 + e，所以 Q − 1 = e(Q + 1)，e = (Q − 1)/(Q + 1)。用未取整的两端，0.03107 ÷ 2.03107 = 0.0153，0.03707 ÷ 2.03707 = 0.0182，所以 e 介于 0.0153 与 0.0182 之间。

### 10.5 Back to the dialogue · 回到对话

DE441's ratio for 2020 is 1.03402, inside our interval. Now turn the comparison around. If we accept DE441's distances for a moment, as a ruler, we can test the very condition our statement left open: multiply each day's HMI radius by DE441's distance of SDO from the Sun. For a Sun of constant size and a camera of constant scale this product is constant. Over 2020 it varied by **4.6 parts in 10⁵** from highest to lowest, 10⁻³ / (4.6 × 10⁻⁵) = 22 times less than the ε we allowed; what variation there is consists of a smooth yearly term of 1.3 parts in 10⁵, which may come from a small correction the processing applies to the fitted radius using the spacecraft's velocity, and a drift of about 1 part in 10⁵ per year, perhaps from refocusing of the camera. So, according to the gravitational ephemeris, the alternative our statement kept open did not happen, and HMI plus the Sun are stable at a level that a future gravity-free calibration could exploit: with ε = 10⁻⁴ our interval would shrink about 2.6 times (the total allowance would fall from 2.90 × 10⁻³ to 2 × 10⁻⁴ + 8.4 × 10⁻⁴ + 5.6 × 10⁻⁵ = 1.10 × 10⁻³, the last term being 3.5 × 10⁻⁵ + 1.1 × 10⁻⁵ + 1 × 10⁻⁵ from section 10.4, and 2.90 ÷ 1.10 = 2.6), after which SDO's offset from the Earth's centre would dominate.

DE441 给出的 2020 年比值是 1.03402，在我们的区间之内。现在把比较反过来。如果暂时接受 DE441 的距离作为尺子，就可以检验我们的陈述留下的那个条件：把每天的 HMI 半径乘以 DE441 给出的 SDO 到太阳的距离。对于大小不变的太阳和尺度不变的相机，这个乘积不变。2020 年中它从最高到最低变化了 **10⁵ 分之 4.6**，比我们允许的 ε 小 10⁻³ ÷ (4.6 × 10⁻⁵) = 22 倍；仅有的变化是一个 10⁵ 分之 1.3 的平滑周年项，可能来自处理流程用航天器速度对拟合半径所做的小改正，以及每年约 10⁵ 分之一的漂移，也许来自相机的重新调焦。所以按引力历表，我们的陈述留下的那个选项没有发生；HMI 加上太阳的稳定程度，是将来一次不用引力的定标可以利用的：若 ε = 10⁻⁴，我们的区间约缩小 2.6 倍（总余量由 2.90 × 10⁻³ 降到 2 × 10⁻⁴ + 8.4 × 10⁻⁴ + 5.6 × 10⁻⁵ = 1.10 × 10⁻³，最后一项是第 10.4 节的 3.5 × 10⁻⁵ + 1.1 × 10⁻⁵ + 1 × 10⁻⁵，而 2.90 ÷ 1.10 = 2.6），之后 SDO 偏离地心的余量将成为主导。

One more comparison, offered with a warning. Kepler's second law (a planet sweeps equal areas in equal times) means r² × (angular rate) stays constant, so the angular rate is proportional to 1/r², and the ratio ρ of the fastest to slowest angular rate would equal (largest r ÷ smallest r)² = Q². DE441's ρ for 2020, 1.06968, exceeds its own Q², 1.03402² = 1.06920, by 4.5 parts in 10⁴ (1.06968 / 1.06920 = 1.00045), mostly because the Earth's centre swings around the centre of mass of the Earth and Moon each month, which changes the Sun's daily motion, about 3550″ per day (on average 360° ÷ 365.25 days = 0.986° a day, × 3600″ per degree), by up to 1.5″ per day. Since both numbers come from the same gravitational fit, the agreement only shows that DE441 is self-consistent; it is not a test of Kepler's law. A real test would need a gravity-free ρ.

再作一个比较，但要先提醒。开普勒第二定律（行星在相等时间内扫过相等面积）意味着 r² ×（角速度）不变，所以角速度与 1/r² 成正比，最快与最慢角速度之比 ρ 应当等于（最大 r ÷ 最小 r）² = Q²。DE441 在 2020 年的 ρ（1.06968）比它自己的 Q²（1.03402² = 1.06920）大万分之 4.5（1.06968 ÷ 1.06920 = 1.00045），主要是因为地心每月绕地月系统的质心摆动，使太阳的每日移动（约每天 3550″：平均每天 360° ÷ 365.25 天 = 0.986°，乘以每度 3600″）改变最多每天 1.5″。由于两个数来自同一次引力拟合，相符只说明 DE441 自洽；这不是对开普勒定律的检验。真正的检验需要一个不用引力的 ρ。

### 10.6 What this reached, and what it did not · 到达了什么，没有到达什么

It did not go beyond what astronomy knows about the Earth's orbit: DE441 knows it to metres. It went beyond this chapter's own frontier by a route modern astronomy does not need: the orbit's distance ratio is now certain, without any law of motion. It does not yet move the astronomical unit of section 7.5 off the frontier, because that is about 1900, and the shape of 2020 says nothing about 1900 unless we assume the orbit did not change. Measurements of the Sun's diameter made with heliometers (telescopes with a lens split in two, built to measure small angles) around 1900 could close that gap, if their systematic errors can be bounded; that is an open question.

它没有超出天文学对地球轨道的认识：DE441 把它定到米的量级。它用一条现代天文学并不需要的路线，越过了本章自己的边界：轨道的距离比现在不借助任何运动定律就是确定的。它还没有把第 7.5 节的天文单位移出边界，因为那是关于 1900 年的，而 2020 年的形状，不假定轨道没有变化，就说明不了 1900 年。1900 年前后用量日仪（heliometer，物镜一分为二、专门测量小角度的望远镜）测得的太阳直径，如果其系统误差可以界定，就能填上这个缺口；这是一个开放问题。

## 11. Where this leads, and exercises · 通往哪里，以及练习

**Next chapters.** The next chapter (Z12) brings in gravity, measured from the planets' motions; with it the pattern of section 6 and Kepler's laws can be tested instead of left open, and the astronomical unit can follow. The one after (Z13) takes up time and decay (the age of the oldest solids).

**下一章。** 下一章（Z12）引入由行星运动测得的引力；有了它，第 6 节的样式与开普勒定律就可以检验而不是留作选项，天文单位也随之可得。再下一章（Z13）讨论时间与衰变（最古老固体的年龄）。

**Open questions** (each could become a study): a second epoch for the year and ρ (the Sun among the stars measured the same way at another time), to test the epoch condition of section 7.5; a rule for Bradley's two halves that separates noise from systematics, fixed before the data are seen; an independent calibration of HMI's pixel scale (star fields, planetary transits) to bound ε without an ephemeris; heliometer diameters of the Sun around 1900, for the shape at that epoch; a modern measurement of κ whose systematic errors are bounded independently, from radio interferometry or Gaia's own observations.

**开放问题**（每一个都可以成为一项研究）：年与 ρ 的第二个时代（在另一个时间用同样方法测量太阳在恒星间的位置），用来检验第 7.5 节的时代条件；在看数据之前定下、能把噪声与系统误差分开的布拉德雷两半规则；HMI 像元尺度的独立定标（星场、行星凌日），以便不用历表界定 ε；1900 年前后量日仪测得的太阳直径，用于那个时代的形状；系统误差能独立界定的现代 κ 测量，来自射电干涉或 Gaia 自身的观测。

**Exercises.** Exercises 4 and 5 need the data; the study's code (linked at the top) can rerun the calculation for another year or another ε, and the [interactive page](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/) lets you vary the allowances of section 5.

**练习。** 练习 4 与 5 需要数据；研究的代码（链接在开头）可以对另一年或另一个 ε 重算，[交互网页](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/)可以调整第 5 节的余量。

1. Redo the circle estimate of section 7.1 with the two ends of section 3.3's interval for Bradley's κ, 14.95″ and 25.17″, and then with the first version's literature interval of section 5.3, 20.443″ and 20.607″. How does each width compare with the full interval of section 7.5? What adds the rest?
   用第 3.3 节布拉德雷 κ 区间的两端 14.95″ 与 25.17″ 重做第 7.1 节的圆的估算，再用第 5.3 节第一版的文献区间 20.443″ 与 20.607″ 重做。两个宽度各与第 7.5 节的完整区间相比如何？其余的宽度从哪里来？
2. Using only the Kulikov value with its stated error, is the modern κ inside? Why does this argue for a floor?
   只用 Kulikov 的值及其自报误差，现代的 κ 在区间内吗？这为什么说明需要误差底限？
3. Show that for a circle traversed at constant speed, s = 0 (s: the length of the year-average of the unit vector toward the apex, section 7.4). For what kind of motion would s reach (ρ − 1)/π (ρ: the ratio of the Sun's fastest to slowest daily motion, section 3.2)?
   证明匀速走圆时 s = 0（s：指向向点的单位矢量一年平均的长度，第 7.4 节）。什么样的运动会使 s 达到 (ρ − 1)/π（ρ：太阳每日移动最快与最慢之比，第 3.2 节）？
4. Is the orbit's shape the same in 2015 as in 2020? What would you expect, and why?
   2015 年轨道的形状与 2020 年一样吗？你预期如何，为什么？
5. If HMI's fitted size of the Sun were stable to 10⁻⁴, how narrow would Q be?
   如果 HMI 拟合出的太阳大小稳定到 10⁻⁴，Q 有多窄？
6. How many years of drift at 5 microarcseconds per year (section 9.2) would it take to reach a tenth of the floor on κ, for the first version's floor (0.050″) and for Bradley's (4.80″)?
   以每年 5 微角秒的漂移（第 9.2 节），要多少年才会达到 κ 误差底限的十分之一？分别按第一版的误差底限（0.050″）与布拉德雷的（4.80″）计算。

## 12. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

Every result of the series is recorded as an entry in a ledger, with the kind of each input: **M** mathematics, **O** observation, **L** a law tested in the laboratory (here block **K02**, the speed of light; **K01** is angles and time), **E** an extrapolation, **H** a hypothesis. An entry is certain only if its inputs are M, O, L or other certain entries, and a Lean 4 module checks that its conclusion follows from its premises and that no E or H premise is needed. Lean checks the logical structure and the kinds of the inputs; the arithmetic is done in `run.py` by interval arithmetic and checked by the study's tests. The full rules are in [Z00](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md).

本系列的每个结果都作为一个条目记在账本里，并标明每个输入的类别：**M** 数学，**O** 观测，**L** 在实验室检验过的定律（这里是知识块 **K02**，光速；**K01** 是角度与时间），**E** 外推，**H** 假设。只有当输入都是 M、O、L 或其他确定条目时，条目才是确定的；一个 Lean 4 模块检查结论由前提推出，且不需要任何 E 或 H 前提。Lean 检查逻辑结构与输入的类别；算术在 `run.py` 中用区间算术完成，由研究的测试核对。完整规则见 [Z00](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md)。

| Entry · 条目 | Kind · 种类 | Section · 章节 | Lean |
|---|---|---|---|
| `z11.sun_distance` | certain · 确定 (DER: aberration_loop, sun_motion; L, M) | 7.5 | [SunDistance.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/SunDistance.lean) |
| `z11.orbit_shape` | certain · 确定 (O, M) | 10.4 | [OrbitShape.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/OrbitShape.lean) |
| `z11.sky_rotation` | certain · 确定 (O, M) | 3.1 | [SkyRotation.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/SkyRotation.lean) |
| `z11.sun_motion` | certain · 确定 (O, M) | 3.2 | [SunMotion.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/SunMotion.lean) |
| `z11.aberration_loop` | certain · 确定 (O, M) | 3.3 | [AberrationLoop.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/AberrationLoop.lean) |
| `z11.velocity_template` | inference frontier · 推理边界 (H) | 6.2, 8 | — |
| `z11.star_frame` | inference frontier · 推理边界 (H) | 7.5, 8 | — |
| `z11.au` | inference frontier · 推理边界 (DER; H: Kepler I, II) | 7.5 | [AuSemimajor.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/AuSemimajor.lean) (proves that certainty fails · 证明不能确定) |
| `z11.distance_precision` | measurement frontier · 测量边界 | 7.6 | — |
| `z11.roemer_chord` | measurement frontier · 测量边界 (O) | 7.7 | — |
| `z11.roemer_distance` | inference frontier · 推理边界 (DER; H: ellipse) | 7.7 | — |
| `z11.dlg_de440` | dialogue: extended · 对话：扩展 | 9.1 | — |
| `z11.dlg_gaia_acceleration` | dialogue: beyond the frontier · 对话：在边界之外 | 9.2 | — |
| `z11.dlg_gaia_crf3` | dialogue: beyond the frontier · 对话：在边界之外 | 9.3 | — |

Inputs and their kinds: Bradley's readings (O; Busch 1838, Table V), LASCO C3 frames (O; Helioviewer), all-sky camera frames (O; MASN01), the speed of light (L, K02), HMI radii (O; JSOC), SDO's orbit (O; Pesnell et al. 2012). The distance cites the aberration loop and the Sun's motion as certain entries (DER). The first version's literature inputs (κ from Doolittle 1912, Böhme & Fricke 1965 and Chandler 1903; the IERS year; ρ from DE441 through Horizons) are kept in `results/sun_distance.json` as a comparison and no longer enter the ledger. Dialogue entries are never cited by certain or frontier entries. Data downloaded in all: about 0.12 MB. The study's README records how the study was planned and checked.

输入及其类别：布拉德雷的读数（O；Busch 1838 表 V），LASCO C3 帧（O；Helioviewer），全天相机帧（O；MASN01），光速（L，K02），HMI 半径（O；JSOC），SDO 的轨道（O；Pesnell 等 2012）。距离把光行差小圈与太阳的运动作为确定条目引用（DER）。第一版的文献输入（κ 取自 Doolittle 1912、Böhme 与 Fricke 1965、Chandler 1903；IERS 的年；经 Horizons 取自 DE441 的 ρ）保留在 `results/sun_distance.json` 中作为对照，不再进入账本。对话条目从不被确定条目或边界条目引用。下载的数据总计约 0.12 MB。研究的 README 记录了研究是怎样计划与检查的。

## Progress · 研究进展

Changes of result only; how each came about is in the [log](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/log.md).

只记结果的变化；每项变化的来由见[日志](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/log.md)。

- 2026-12-12: the longitude-averaged Earth–Sun distance around 1900 is certain at 148.0–151.5 million km, as a three-way disjunction; the astronomical unit (148.0–151.6) remains conditional on Kepler's first two laws.
  2026-12-12：1900 年前后按黄经平均的日地距离以三支析取式确定在 1.480–1.515 亿千米；天文单位（1.480–1.516 亿千米）仍以开普勒第一、第二定律为条件。
- 2026-12-12: added a dialogue with three papers (DE440/DE441: extended; Gaia acceleration and Gaia-CRF3: beyond the frontier) and an exploration: the ratio of the Earth's largest to smallest distance from the Sun over 2020, measured once a day, is certain at 1.031–1.0371 without any law of gravitation.
  2026-12-12：加入与三篇论文的对话（DE440/DE441：扩展；Gaia 加速度与 Gaia-CRF3：在边界之外）与一项探索：不用任何引力定律，2020 年每天测一次，地球离太阳最大与最小距离之比确定在 1.031–1.0371。
- 2026-12-24: rebuilt from our own data (plan 032). The stellar day from all-sky camera frames, the sidereal year and ρ from LASCO C3 frames, κ = 20.05″ (stated 14.95–25.17″) from Bradley's own readings; the longitude-averaged distance in the 1730s is certain at 107.4–185.1 million km. The interval is wide because the later half of Bradley's readings is weak; the first version's 148.0–151.5 (literature inputs) is kept as a comparison.
  2026-12-24：由我们自己的数据重建（计划 032）。恒星日取自全天相机帧，恒星年与 ρ 取自 LASCO C3 帧，κ = 20.05″（陈述 14.95–25.17″）取自布拉德雷自己的读数；18 世纪 30 年代按黄经平均的日地距离确定在 1.074–1.851 亿千米。区间宽，是因为布拉德雷读数的后一半很弱；第一版的 1.480–1.515 亿千米（文献输入）保留作对照。
- 2026-12-24: the pulsar route (J1730-2304, IPTA DR2) stopped as pre-registered. The pre-registered model of the Earth's motion, which uses no gravity, leaves 2.6 ms rms in the arrival times, up to 3.5 pulse periods, so it cannot count the pulses. `z11.roemer_chord` and `z11.roemer_distance` are frontiers.
  2026-12-24：脉冲星路线（J1730-2304，IPTA DR2）按预注册停止。预注册的、不用引力的地球运动模型在到达时间上留下 2.6 ms rms 的残差，最大达 3.5 个脉冲周期，所以它无法给脉冲计数。`z11.roemer_chord` 与 `z11.roemer_distance` 都是边界。
