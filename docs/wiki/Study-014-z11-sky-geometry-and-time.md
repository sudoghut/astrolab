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

The route taken here is indirect. It uses three things only: clocks, angles on the sky, and the speed of light measured in the laboratory. The key is a tiny effect: every star in the sky moves around a small loop once a year, with a radius of about 20 arcseconds. Section 4 asks what could cause it, works out what each candidate predicts, and lets Bradley's readings choose. They choose a moving observer: the ground we stand on moves among the stars, with a velocity that turns once a year. The size of the loop then tells us how fast it moves; how fast, and how long one turn takes, tell us how large its path is.

这里走的路是间接的。它只用三样东西：时钟、天空中的角度，以及在实验室里测得的光速。关键是一个微小的效应：天上每一颗恒星每年都沿一个小圈走一周，圈的半径约 20 角秒。第 4 节问：什么能造成它？先推出每个候选解释的预言，再让布拉德雷的读数来选。读数选中的是运动的观测者：我们脚下的地面在恒星之间运动，速度方向一年转一圈。于是小圈的大小告诉我们它走得多快；走得多快，加上转一圈要多久，就告诉我们它的路径有多大。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/1-route-to-the-sun.svg" width="720" alt="The chapter's route from clocks, angles and the speed of light to the Sun's distance"></p>

**Figure 1.** The route of this chapter. Two observations and one laboratory law are the only inputs; once section 4 has shown that the observer moves, mathematics turns the size of every star's yearly loop into the Earth's speed, and the speed and the year into the distance.<br>
**图 1** 本章的路线。输入只有两项观测和一条实验室定律；第 4 节说明观测者在运动之后，数学把每颗星一年小圈的大小变成地球的速度，再把速度和一年的长度变成距离。

By the end of the chapter we will have proved, from Sun images that we measure ourselves and Bradley's own micrometer readings that we reduce again ourselves, that in the 1730s the Earth–Sun distance, averaged in a sense made precise in section 6, lay between 107.4 and 185.1 million km, unless one of a few named conditions failed (section 6.3 states them). The interval is wide, and section 6.5 says exactly why. We will also see exactly what that statement still leans on. Then we will put our result next to three pieces of current research, and finally use one of them to ask a new question: can the shape of the Earth's orbit be measured without any law of gravitation? It can.

到本章结尾，我们将由自己量取的太阳图像、以及我们自己重新归算的布拉德雷测微器读数证明：18 世纪 30 年代，日地距离（按第 6 节所说的方式取平均）介于 1.074 亿与 1.851 亿千米之间，除非几个点名的条件之一不成立（第 6.3 节写出它们）。区间很宽，第 6.5 节确切地说明原因。我们还会确切地看到这个结论仍然依赖什么。然后我们把结果放在三项当前的研究旁边，最后借其中一项提出一个新问题：不用任何引力定律，能不能测出地球轨道的形状？能。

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
- **The speed of light.** Light travels at c = 299 792 458 m/s. Since 1983 this is exact by definition (it defines the metre), but what matters here is what experiments show: c is the same in every direction to about one part in 10¹⁷ (Herrmann et al. 2009, arXiv:1002.1284), and it does not depend on how the laboratory is moving (Tobar et al. 2010, arXiv:0912.2803). These experiments ran for months, on the ground, through whatever motion the ground has over a day and a year (section 4.4 finds that it does move). So the law holds for an observer standing where Bradley stood, whether that observer moves or not, which is exactly what section 4 needs.
  **光速。** 光以 c = 299 792 458 m/s 传播。自 1983 年起这是按定义精确的（它定义了米），但这里重要的是实验表明了什么：c 在各个方向上都相同，精确到约 10¹⁷ 分之一（Herrmann 等 2009，arXiv:1002.1284），并且与实验室怎样运动无关（Tobar 等 2010，arXiv:0912.2803）。这些实验在地面上进行，历时数月，经历了地面在一天、一年中的任何运动（第 4.4 节会发现地面确实在动）。所以无论站在布拉德雷位置上的观测者动不动，这条定律都成立，这正是第 4 节需要的。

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
3. *The rate, from one night.* The first and last frames are written 00:59:53 and 08:59:40 UTC by the camera's clock, 28 786.8 s (7 h 59 min 46.8 s) apart, and between them the sphere turned 120.04°. Taken at face value, one turn would take 28 786.8 s × 360° / 120.04° = 86 332 s. But the exposures grow through the night from 26 s to 83 s, and the written time sits a fixed number α of exposures away from the moment that counts (step 5). The model is: effective time = written time + α × exposure length. A negative α means the moment that counts comes before the written time; α = −0.5 would be the middle of the exposure. Fitting the period and α to the five frames together gives α = −0.81 ± 0.44 exposures. The effective span is the last frame's effective time minus the first's: (written span) + α × (last exposure − first exposure) = 28 786.8 s + (−0.81) × (82.5 s − 26.0 s) = 28 786.8 s − 0.81 × 56.5 s = 28 786.8 s − 45.8 s = 28 741 s, and 28 741 s × 360° / 120.04° ≈ 86 195 s. The fit itself, which weights each frame by its error, gives a turning period of 86 199 ± 54 s. That is close to the clock's day of 86 400 s, but one night cannot tell the two apart.
4. *Counting turns over a year.* A frame taken days later shows the sphere turned by some angle, but only modulo a whole turn: the picture cannot say how many full turns happened in between. So we go step by step. We start from the clock's own day (86 400 s); even the rough starting guess for the camera and the axis is found by a search seeded only with it. With it, night 1 predicts where the stars should be on 2024-01-12, one day later; that is close enough to fix the number of whole turns, and the measured angle sharpens the period. The sharper period then predicts 2024-01-14, then March, May and November, each time with an uncertainty far below a whole turn. No known value of the stellar day enters.
5. *Two corrections.* The camera was moved by 1–2.5° between months. The horizon (trees, roofs) is fixed to the ground, so the turning of the camera is measured from the horizon band of each frame. The stars also measure the part of that turning that is not about the sky's axis, so each frame checks the horizon. One frame (2025-01-10) failed the check by a rule fixed in advance and was dropped. From the other frames the horizon's error is estimated twice: 0.15° from that check, 0.18° from the scatter of the fit; the larger is used. Second, exposures last 4 to 83 s. The fit finds the written time is one exposure after the effective time (α = −1.02 ± 0.22 exposures), that is, it is written at the end of the exposure or later; the middle of the exposure (−0.5) is (−0.5 + 1.02) / 0.22 = 2.4σ away.

**一步一步，由此能推出什么。**

1. *图案不变，变的只是朝向。* 取同一夜的五帧。设这些光点固定在相机周围的同一个球面上，而这个球面作为刚体绕某根轴转动。那么同一组未知量就必须解释每一帧：每个点在球面上的位置、轴的方向、每一帧时球面转过的角度，以及镜头怎样把方向映成像素。最小二乘拟合对至少在两帧中出现的 129 个点找到了这样一组量。它预测的位置与测得的位置相差 0.28 像素（均方根；在图像中心附近一个像素约张 0.17°，所以约 0.05°）。这已接近这些图像中单颗星位置本身能测到的精度（约 0.23 像素），所以除了刚性转动，没有留下别的运动。哪怕某一帧只被拉伸 1 %，偏差也会升到约 0.7 像素。所以在这个精度上，**天空是一个绕固定轴转动的刚性球面**。我们把它叫作天球（celestial sphere）：这是刚刚测出的东西的名字，不是假设。
2. *轴。* 唯一不动的方向（图 3.1a）在相机像平面之上 39.67°，而像平面与水平面有一两度的倾斜。现在它只是一个测得的方向。
3. *一夜给出的转动速率。* 第一帧与最后一帧按相机时钟写为 00:59:53 与 08:59:40 UTC，相隔 28 786.8 秒（7 小时 59 分钟 46.8 秒），其间球面转过了 120.04°。按字面计算，转一圈要 28 786.8 秒 × 360° ÷ 120.04° = 86 332 秒。但这一夜的曝光从 26 秒增加到 83 秒，而写下的时刻与真正起作用的时刻相差曝光长度的一个固定倍数 α（第 5 步）。模型是：有效时刻 = 写下的时刻 + α × 曝光长度。α 为负，表示起作用的时刻早于写下的时刻；α = −0.5 就是曝光的中点。用五帧同时拟合周期与 α，得 α = −0.81 ± 0.44 个曝光长度。有效时间跨度是最后一帧的有效时刻减去第一帧的：（写下的跨度）+ α × （最后一帧的曝光 − 第一帧的曝光）= 28 786.8 秒 + (−0.81) × (82.5 秒 − 26.0 秒) = 28 786.8 秒 − 0.81 × 56.5 秒 = 28 786.8 秒 − 45.8 秒 = 28 741 秒，而 28 741 秒 × 360° ÷ 120.04° ≈ 86 195 秒。按各帧误差加权的拟合本身给出转动周期 86 199 ± 54 秒。它接近钟表的一天 86 400 秒，但一夜的数据分不清这两者。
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

**Figure 3.1b (schematic).** Looking up at the pole of the sky. The sky turns, carrying the star; the Sun turns with it but drifts east among the stars, so it comes back to the meridian (green) a little after the star does. In this sped-up year of 4 noons the sky turns 5 times against the stars. Only what is seen is drawn: nothing here says what, if anything, moves under the sky.<br>
**图 3.1b（示意）** 仰望天极。天空在转，带着恒星；太阳也随天空转，但在恒星之间往东挪，所以它回到子午线（绿色）总比恒星晚一点。在这个加速演示的、只有 4 次正午的一年里，天空相对恒星转了 5 圈。图上只画看得见的东西，不涉及天空底下有什么在动。

**Noon to noon is not the same every day.** The argument above is about the whole year: in one year the sky turns 366.24 times against the stars and 365.24 times against the Sun. Day by day, what sets the time from one noon to the next is how far the Sun moves east among the stars that day, measured along the equator (its gain in right ascension, Δα). Noon is the moment the Sun crosses the meridian, the north–south line overhead; how high the Sun stands does not change that moment. After one stellar day the sky has made one whole turn and the same stars are back on the meridian; it must turn a further Δα before the Sun is back on it (Figure 3.1d). The sky turns 360° in one stellar day. With the cited IERS value, 86 164.09 s, each degree takes 86 164.09 s ÷ 360 = 239.34 s (our own 86 164.2 s gives 239.35 s, which changes none of the numbers below by more than 0.1 s).

Δα changes through the year, for two reasons. First, the Sun's pace along its path is uneven: early in January it moves fastest among the stars, about 1.02° a day; early in July slowest, about 0.95° a day. Why it is uneven is not a question for this chapter. Section 3.2 measures this from our own frames: the ratio of the fastest to the slowest daily motion is ρ = 1.069. Second, the Sun's path is tilted 23.44° to the equator (a cited value; this chapter does not measure it). Near the equinoxes the Sun moves partly north or south, so less of its motion counts along the equator; near the solstices it moves parallel to the equator, at a point where the circles of right ascension lie closer together, so more of its motion counts. Together they make the day from noon to noon about 21 s shorter than 86 400 s in mid-September and about 30 s longer around December 22 (Figure 3.1e).

How small and how large can Δα be? Call the Sun's daily motion along its own path Δλ. Near the equinoxes that path crosses the equator at 23.44°, so only cos 23.44° = 0.917 of Δλ lies along the equator: Δα ≈ Δλ × 0.917. Near the solstices the Sun moves along a circle parallel to the equator, 23.44° from it. That circle is shorter than the equator by the factor cos 23.44°, so each degree along it spans 1 / cos 23.44° = 1.090 degrees of right ascension: Δα ≈ Δλ × 1.090. In mid-September the Sun moves about 0.98° a day along its path, and 0.98° × 0.917 ≈ 0.90°; around 22 December it moves about 1.02° a day, and 1.02° × 1.090 ≈ 1.11°. The exact extremes, 0.896° a day in mid-September and 1.110° a day around 20–22 December, combine the two causes day by day; they come from the Almanac formula used for Figure 3.1e (cited, for illustration only), which also gives the 0.98° a day of mid-September.

Every one of these days is still longer than the stellar day. Δα is never smaller than about 0.896° a day, and 0.896° × 239.34 s/° = 214.5 s. So the shortest day from noon to noon, about 86 379 s, is still more than 200 s longer than the stellar day, 86 164 s. The clock's 86 400 s is the average over the year. The daily differences of tens of seconds add up: a sundial runs up to 16.4 min ahead of the clock in early November and up to 14.2 min behind it in February. This difference is called the equation of time.

**一天从正午到正午并不总是一样长。** 上面的论证说的是整年：一年里天空相对恒星转 366.24 圈，相对太阳转 365.24 圈。具体到某一天，决定两次正午之间间隔的，是那一天太阳在恒星之间往东挪了多远，沿赤道量（即它的赤经增加量 Δα）。正午是太阳过子午线（头顶上的南北方向线）的时刻；太阳高还是低，不改变这个时刻。一个恒星日之后，天空转满一整圈，同一批恒星回到子午线上；还要再转 Δα，太阳才回到子午线上（图 3.1d）。天空一个恒星日转 360°。用引用的 IERS 值 86 164.09 秒，每转 1° 需要 86 164.09 秒 ÷ 360 = 239.34 秒（用我们自己的 86 164.2 秒得 239.35 秒，下面的数没有一个因此变化超过 0.1 秒）。

Δα 一年里在变，有两个原因。第一，太阳沿路径走的速率不均匀：一月初它在恒星间走得最快，每天约 1.02°；七月初最慢，每天约 0.95°。为什么不均匀，不是本章的问题。3.2 节用我们自己的帧测出了这一点：每天移动最快与最慢之比 ρ = 1.069。第二，太阳的路径与赤道成 23.44° 的倾角（引用值，本章没有测）。在春分、秋分附近，太阳的移动有一部分是往南或往北，沿赤道计入的就少；在夏至、冬至附近，它平行于赤道移动，而且所在之处的赤经圈彼此靠得更近，计入的就多。两个原因合起来，九月中旬一天从正午到正午比 86 400 秒短约 21 秒，12 月 22 日前后长约 30 秒（图 3.1e）。

Δα 最小和最大能到多少？把太阳每天沿它自己的路径走过的度数记作 Δλ。在春分、秋分附近，这条路径以 23.44° 的角度穿过赤道，所以 Δλ 中只有 cos 23.44° = 0.917 倍沿着赤道：Δα ≈ Δλ × 0.917。在夏至、冬至附近，太阳沿一个与赤道平行、离赤道 23.44° 的圆移动。这个圆比赤道短，比例是 cos 23.44°，所以沿它走 1 度，跨过的赤经是 1 ÷ cos 23.44° = 1.090 度：Δα ≈ Δλ × 1.090。九月中旬太阳沿路径每天走约 0.98°，0.98° × 0.917 ≈ 0.90°；12 月 22 日前后每天约 1.02°，1.02° × 1.090 ≈ 1.11°。精确的极值，即九月中旬每天 0.896° 与 12 月 20–22 日前后每天 1.110°，是把两个原因逐日合在一起的结果；它们取自图 3.1e 所用的《天文年历》公式（引用，只作图示），九月中旬每天 0.98° 也出自这个公式。

这些日子每一天都仍比恒星日长。Δα 每天从不小于约 0.896°，而 0.896° × 239.34 秒/度 = 214.5 秒。所以最短的一天从正午到正午约 86 379 秒，仍比恒星日 86 164 秒长 200 多秒。钟表的 86 400 秒是全年的平均。每天几十秒的差会累积起来：日晷在十一月初比钟表最多快 16.4 分钟，在二月最多慢 14.2 分钟。这个差叫作时差（equation of time）。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-1d-facing-south.svg" width="720" alt="Facing south at 40 degrees north on December 20: after one stellar day a star is back on the meridian while the Sun is still to the east"></p>

**Figure 3.1d.** Facing south at 40° N on December 20, with angles across the sky drawn 20 times larger. Left: one stellar day after yesterday's noon, the star that crossed the meridian with the Sun is back on it, while the Sun is still 1.110° to the east. Right: 1.110° × 239.34 s/° = 266 s later the Sun crosses the meridian. That is today's noon, 24 h 0 min 29.8 s after yesterday's.<br>
**图 3.1d** 北纬 40°、12 月 20 日面朝正南，天空中的角度放大 20 倍画。左：昨天正午之后一个恒星日，与太阳一起过子午线的那颗星已经回到子午线上，太阳却还在东边 1.110°。右：再过 1.110° × 239.34 秒/度 = 266 秒，太阳过子午线，这才是今天的正午，距昨天正午 24 小时 0 分钟 29.8 秒。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/3-1e-solar-day-length.svg" width="720" alt="The length of each day from noon to noon through a year, its two causes, and the equation of time"></p>

**Figure 3.1e.** A: how much longer than 86 400 s each day is, from noon to noon, through 2026. The two dashed curves each keep only one cause: the uneven pace or the tilt. B: the range of real days, 86 379–86 430 s, against the stellar day. C: the daily differences added up, the equation of time. The Sun's place comes from the Astronomical Almanac's low-precision formula (cited, for illustration only, not an input of the study). Its uneven-pace term gives ρ = 1.0691, the same as section 3.2's measured 1.0691.<br>
**图 3.1e** A：2026 年每一天从正午到正午比 86 400 秒长多少。两条虚线各只保留一个原因：速率不均，或倾斜。B：真实的日的范围 86 379–86 430 秒，与恒星日对照。C：每天的差累积起来，即时差。太阳位置取自《天文年历》的低精度公式（引用，只作图示，不是研究的输入）。它的速率不均项给出 ρ = 1.0691，与 3.2 节实测的 1.0691 相同。

<!-- data: sky-rotation -->
**Data · 数据.** [`masn01_frames`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/masn01_frames/train) (11 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/masn01_frames.csv)): `label`, `dt_s`, `exptime_s`, `phi_rad`, `sigma_phi_rad`, `horizon_m_rad`, `used_in_fit`; [`masn01_frames_tried`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/masn01_frames_tried/train) (25 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/masn01_frames_tried.csv)): `slot`, `outcome`, `used`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Night 1: take the five rows whose label starts with `night1`. `phi_rad` is how far the sky has turned since the first frame (negative as time grows). The last row has turned 120.04° in `dt_s` = 28 786.8 s, so at face value one turn takes 28 786.8 s × 360° / 120.04° = 86 332 s.<br>第 1 夜：取 label 以 `night1` 开头的五行。`phi_rad` 是天空自第一帧以来转过的角（时间增加时为负）。最后一行在 `dt_s` = 28 786.8 秒内转了 120.04°，按字面一圈要 28 786.8 秒 × 360° ÷ 120.04° = 86 332 秒。
2. Fit −`phi_rad` = 2π (`dt_s` + α × `exptime_s`) / T to those five rows, weighting each by 1/`sigma_phi_rad`². You should get T ≈ 86 199 ± 54 s and α ≈ −0.81 ± 0.44 exposures.<br>对这五行拟合 −`phi_rad` = 2π (`dt_s` + α × `exptime_s`) / T，每行权重 1/`sigma_phi_rad`²。应得 T ≈ 86 199 ± 54 秒，α ≈ −0.81 ± 0.44 个曝光长度。
3. All frames: keep the rows with `used_in_fit`, take the sky's own angle −(`phi_rad` − `horizon_m_rad`) (the camera's own turning, measured from the horizon, taken out; the whole turns are already counted in `phi_rad`) and fit the same line: T★ = 86 164.2 s with α = −1.02 ± 0.22.<br>全部帧：保留 `used_in_fit` 为真的行，取天空自己的角 −(`phi_rad` − `horizon_m_rad`)（去掉由地平线测得的相机自身转动；整圈数已计入 `phi_rad`），拟合同一条直线：T★ = 86 164.2 秒，α = −1.02 ± 0.22。
4. The stated interval, 86 163.11–86 165.33 s, adds to five standard errors (5 × 0.025 s) the three named bounds of section 3.1 frame by frame (0.98 s); those bounds are rules of the study, not columns.<br>陈述的区间 86 163.11–86 165.33 秒，是在五个标准误差（5 × 0.025 秒）之外，逐帧加上第 3.1 节点名的三个界（0.98 秒）；这些界是研究的规则，不是表中的列。

*Explore · 探索*

- Leave out one used frame at a time and refit. Does T★ stay inside 86 163.11–86 165.33 s?<br>每次去掉一帧再拟合。T★ 是否始终在 86 163.11–86 165.33 秒之内？
- Fix α = −0.5 (the middle of each exposure) instead of fitting it. How far does T★ move, and is the fit worse?<br>把 α 固定为 −0.5（曝光中点）而不拟合它。T★ 移动多少？拟合变差了吗？
- Drop `horizon_m_rad`. How much of T★ depends on the camera having been moved between months?<br>不用 `horizon_m_rad`。T★ 有多少取决于相机在几个月之间被挪动过？
- In `masn01_frames_tried`, which slots failed (`outcome`) and why? Would a different choice of months have changed the count of whole turns?<br>在 `masn01_frames_tried` 中，哪些时段失败了（`outcome`），为什么？换几个月份，会改变整圈数吗？

</details>
<!-- /data -->

### 3.2 The Sun drifts among the stars · 太阳在恒星之间漂移

**What we observe.** Stars cannot be seen next to the Sun from the ground, so we use a camera that blocks the Sun: LASCO C3, a coronagraph on the spacecraft SOHO, which, as its operators describe it, orbits near a point between the Earth and the Sun. A disc, the occulter, covers the Sun and a little more; around it the camera sees the faint outer glow of the Sun and the stars behind it, out to about 8° from the Sun (by the scale found in step 2). We took one frame every 4 days from 2020-01-01 to 2021-01-31, 100 frames from a public archive (Helioviewer). From each frame we use only the pixels and the time it was taken. The archive also writes where the Sun's centre should be and how the camera is rolled, computed from SOHO's orbit and attitude; we do not use those numbers in the analysis, because they already contain the answer we are after. In each frame a program finds about 300 points of light and fits a circle to the edge of the occulter's shadow; the circle's centre marks the Sun.

**我们观察到什么。** 在地面上看不到太阳旁边的恒星，所以我们用一台挡住太阳的相机：LASCO C3，SOHO 飞船上的日冕仪（coronagraph）；按其运行方的说法，SOHO 在地球与太阳之间的一点附近绕行。一块圆盘（遮光板，occulter）挡住太阳和它周围的一小圈；圆盘四周，相机看到太阳暗弱的外层光晕以及它后面的恒星，一直到离太阳约 8°（按第 2 步得到的尺度）。我们从公开档案（Helioviewer）取了 2020-01-01 到 2021-01-31 每 4 天一帧，共 100 帧。每帧只用像素和拍摄时刻。档案里还写着太阳中心应在哪里、相机怎样滚转，那是由 SOHO 的轨道与姿态算出来的；分析中我们不用这些数，因为它们已经包含了我们要找的答案。程序在每帧里找出约 300 个光点，并给遮光板阴影的边缘拟合一个圆；圆心标出太阳。

**What follows from it, step by step.**

1. *The stars move together; the Sun stays.* Take two frames four days apart (Figure 3.2a). About 40 points are found in both, and one shift with a slight turn carries the first set onto the second to 0.3–0.6 pixel: the stars move as one pattern. The occulter, and the Sun behind it, stay at the centre of the picture. So relative to the stars, the Sun has moved, about 250 pixels in four days. That is what one turn of the sky in about a year predicts: 360° ÷ 365 days = 0.986° a day, taking the year as roughly the calendar's 365 days for this check only (step 4 measures it). So 4 × 0.986° = 3.94° = 3.94 × 3600″ = 14 200″, and 14 200″ / 57.07″ per pixel (step 2) = 249.
2. *All frames at once.* Every pair of neighbouring frames, every pair eight days apart, and the frames a year apart are tied together by the stars they share: 7 500 star pairs in all. One fit finds where every frame was pointing on the sky, how the lens bends the edges of the field (one term), and how many degrees one pixel spans. It misses by 0.24 pixel (root mean square). The pixel scale comes out of the fit itself, because the frames go once around the whole sky and must close up: 57.07″ per pixel. The scale the archive writes is not used.
3. *Where the Sun is among the stars.* The occulter's centre, carried through each frame's pointing, gives the Sun's direction against the stars for all 100 frames. That centre is not perfect: from frame to frame it scatters by about 47″ around a smooth path, either because the occulter really drifts on the Sun or because its edge is hard to measure in these compressed images. We cannot tell which, so the errors below are taken from that scatter itself.
4. *The year.* The frames of late December 2020 and early January 2021 show the same stars as the first frames of January 2020. Matched directly, they show how far the Sun is from where it stood among those stars a year earlier (Figure 3.2c, top). The offset is zero after P = 365.335 days, from 22 such pairings. This is the **sidereal year**: the time the Sun takes to return to the same stars.
5. *A great circle.* The Sun's 100 positions lie close to one great circle of the sky (the **ecliptic**). Their distance from it (Figure 3.2c, bottom) is not random: it swings by ±255″ (255″ / 3600″ per degree = 0.07°) with a period near 180 days. With that half-year swing removed, no position is more than 0.034° from the great circle. The swing has a cause we can name but not yet test: according to its operators, SOHO itself circles a point between the Earth and the Sun every 178 days and also moves across that plane (quoted, not measured here), so the Sun seen from SOHO shifts back and forth. One year of data cannot tell this apart from a real half-year wobble of the Sun.
6. *The pace.* Along the great circle, the Sun's position λ (its **ecliptic longitude**) grows by 360° per year, but not evenly (Figure 3.2b): the measured four-day steps range from about 0.94° to 1.02° a day. A fit of λ(t) with one yearly term and one half-year term (period free between 150 and 200 days; it comes out at 180 days, the same swing as in step 5) leaves 47″ (root mean square). The yearly term alone is fastest in early January (1.019° a day) and slowest in early July (0.953° a day). Call the ratio of its fastest to slowest daily motion **ρ** ("rho"); the subscript in ρ₁ marks that it comes from the yearly term alone, and wherever this chapter writes ρ for the measurement it means ρ₁: ρ₁ = 1.019 / 0.953 ≈ 1.069; unrounded, ρ₁ = 1.0691 ± 0.0002.
7. *Checking the stellar day.* Two measured numbers meet here. T★ = 86 164.2 s is the stellar day of section 3.1: the time the whole sky takes to turn once relative to the stars. P is the sidereal year of step 4: the time the Sun takes to come back to the same stars, measured as 365.335 days. Section 3.1 predicted that in one year the sky turns once more relative to the stars than relative to the Sun. In a time P the sky turns P / T★ times relative to the stars and P / 86 400 s times relative to the Sun (the clock's day, from noon to noon on average). So P / T★ − P / 86 400 s = 1. Multiplying both sides by T★ × 86 400 s gives P × (86 400 s − T★) = T★ × 86 400 s, so P = T★ × 86 400 s / (86 400 s − T★). Dividing by 86 400 s per day gives P in days: P = T★ / (86 400 s − T★) = 86 164.2 s ÷ 235.8 s = 365.4 days. With the two ends of T★: 86 163.11 s ÷ 236.89 s = 363.7 days and 86 165.33 s ÷ 234.67 s = 367.2 days. The measured P = 365.335 days lies between them. The same check gives the direction, under one premise we name rather than earn: that the clock's day is the Sun's day (civil time is kept in step with the Sun; quoted, not measured here). Then the stellar day is the shorter one, so the Sun falls behind the stars; it moves among them against their daily turning, that is, **eastward**. Because of that premise, the ledger entry below does not state the direction.

**一步一步，由此能推出什么。**

1. *恒星一起移动，太阳不动。* 取相隔四天的两帧（图 3.2a）。约 40 个光点在两帧中都能找到，一个平移加上微小的转动就把第一组点送到第二组上，偏差 0.3–0.6 像素：恒星作为同一个图案移动。遮光板以及它后面的太阳，始终在画面中心。所以相对恒星，太阳动了，四天约 250 像素。这正是"约一年在天上转一圈"所预期的：360° ÷ 365 天 = 每天 0.986°，这里只为这次核对，把一年粗略取为日历的 365 天（第 4 步会测出它）。于是 4 × 0.986° = 3.94° = 3.94 × 3600″ = 14 200″，再除以每像素 57.07″（第 2 步）得 249。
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

the ratio of its fastest to slowest daily motion is **ρ₁ = 1.069**, and below **1.122** with every allowance. It is a certain entry of the ledger (`z11.sun_motion`), with the two ways it could fail named: the camera's scale or distortion changed during 2020 by more than one part in a thousand (fitted quarter by quarter, it changed by less than 3 parts in 10 000; with 5 standard deviations added, less than 6.1 in 10 000), or SOHO let the occulter drift off the Sun's centre by more than 1′ (one arcminute) between frames of the same roll state. The interval for P is wide on purpose: 365.335 ± (5 × 0.006 + 0.52) = 365.335 ± 0.55 days, rounded outward. The statistical error is only 0.006 days; most of the width (0.52 days) is the largest shift that the half-year swing could give the moment of return, because we cannot tell whether the swing belongs to the Sun or to SOHO. Here is where 0.52 comes from. The half-year term of the fit in step 6, with five standard errors added, is at most A = 891″ = 891 ÷ 206 265 = 0.00432 radian. At the two ends of the year it can stand at +A and at −A, so it can move the Sun's apparent place by up to 2A = 0.00864 radian. The Sun covers 2π radians in P days, 2π ÷ 365.335 radian a day, so that displacement moves the moment of return by up to 0.00864 × 365.335 ÷ 2π = 0.502 days; with a fixed allowance of 0.02 days set in advance, 0.52 days. The bound on ρ adds three things to the measured value: five standard errors (5 × 0.00024 = 0.0012), a margin of 0.03 for systematic error, and the swing's largest possible effect, 0.021. That last number comes from the same A: a term of amplitude A and period at least 150 days changes λ at a rate of at most A × 2π ÷ 150 radian a day. It can raise the fastest daily motion and lower the slowest by that much; measured against the mean daily motion 2π ÷ P, the ratio changes by up to 2 × A × (2π ÷ 150) ÷ (2π ÷ P) = 2 × 0.00432 × 365.335 ÷ 150 = 0.021. In all: 1.0691 + 0.0012 + 0.03 + 0.0210 = 1.1213, rounded up to 1.122. For comparison, the International Earth Rotation Service gives 365.256 days for the Earth's sidereal year, inside the interval.

**结论。** 从 SOHO 看，2020 年太阳在恒星之间沿一个大圆移动（除去横向 255″ 的半年摆动），经过

> **P = 365.335 天**回到同一批恒星旁，在 **364.78 与 365.89 天之间**；

它每日移动最快与最慢之比 **ρ₁ = 1.069**，加上全部余量后低于 **1.122**。它是账本中的一个确定条目（`z11.sun_motion`），点明了它可能失败的两种方式：相机的尺度或畸变在 2020 年内变化超过千分之一（逐季度拟合，变化不到万分之三；加上 5 倍标准差，不到万分之 6.1）；或者 SOHO 让遮光板在同一滚转状态的帧与帧之间偏离太阳中心超过 1′（1 角分）。P 的区间是有意取宽的：365.335 ± (5 × 0.006 + 0.52) = 365.335 ± 0.55 天，向外取整。统计误差只有 0.006 天；宽度的大部分（0.52 天）是半年摆动能给回归时刻造成的最大移动，因为我们分不清这个摆动属于太阳还是属于 SOHO。0.52 是这样来的。第 6 步拟合中的半年项，加上五个标准误差，至多为 A = 891″ = 891 ÷ 206 265 = 0.00432 弧度。在一年的两端，它可以分别处在 +A 与 −A，所以能把太阳的视位置移动至多 2A = 0.00864 弧度。太阳 P 天走 2π 弧度，即每天 2π ÷ 365.335 弧度，所以这一位移使回归时刻移动至多 0.00864 × 365.335 ÷ 2π = 0.502 天；再加上事先固定的余量 0.02 天，得 0.52 天。ρ 的上界在测得值上加了三项：五个标准误差（5 × 0.00024 = 0.0012）、系统误差余量 0.03，以及摆动可能造成的最大影响 0.021。最后这个数来自同一个 A：振幅为 A、周期至少 150 天的项，使 λ 变化的速率每天至多 A × 2π ÷ 150 弧度。它能把最快的每日移动提高这么多，把最慢的降低这么多；与平均每日移动 2π ÷ P 相比，比值至多改变 2 × A × (2π ÷ 150) ÷ (2π ÷ P) = 2 × 0.00432 × 365.335 ÷ 150 = 0.021。合起来：1.0691 + 0.0012 + 0.03 + 0.0210 = 1.1213，向上取整为 1.122。作为对照，国际地球自转服务给出地球的恒星年 365.256 天，在区间之内。

Two numbers from this section feed the distance in section 6: P and ρ.

本节有两个数用于第 6 节的距离：P 与 ρ。

<!-- data: sun-motion -->
**Data · 数据.** [`lasco_pairs`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/lasco_pairs/train) (218 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/lasco_pairs.csv)): `kind`, `dt_d`, `sun_step_x_px`, `sun_step_y_px`; [`lasco_year_closure`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/lasco_year_closure/train) (22 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/lasco_year_closure.csv)): `first_frame`, `u_px`, `P_d`; [`lasco_frames`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/lasco_frames/train) (100 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/lasco_frames.csv)): `t_d`, `lambda_deg`, `beta_arcsec`, `lambda_resid_arcsec`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. The Sun among the stars: for the `consecutive` rows of `lasco_pairs`, the step length √(`sun_step_x_px`² + `sun_step_y_px`²) is about 250 px in four days; divided by `dt_d` and multiplied by 57.07″ per pixel it gives 0.94° to 1.02° a day.<br>太阳在恒星之间：`lasco_pairs` 中 `consecutive` 的行，步长 √(`sun_step_x_px`² + `sun_step_y_px`²) 四天约 250 像素；除以 `dt_d`、乘以每像素 57.07″，得每天 0.94° 到 1.02°。
2. The year: the mean of `P_d` over the 22 rows of `lasco_year_closure` is 365.335 days; the error of the mean is about 0.006 days. The stated 364.78–365.89 days adds 0.52 days for the half-year swing.<br>年：`lasco_year_closure` 22 行 `P_d` 的平均是 365.335 天，平均值的误差约 0.006 天。陈述的 364.78–365.89 天另加了半年摆动的 0.52 天。
3. The great circle: fit `beta_arcsec` against `t_d` with a sine of period free in 150–200 days: about ±255″ at about 180 days; what remains is below 0.034°.<br>大圆：用周期在 150–200 天之间自由的正弦拟合 `beta_arcsec` 对 `t_d`：约 ±255″、周期约 180 天；剩下的小于 0.034°。
4. The pace ρ: fit `lambda_deg` = a + b t + a yearly sine and cosine + a half-year sine and cosine (t = `t_d`). Differentiate the straight line plus the yearly term: its fastest over its slowest rate is ρ₁ = 1.069. `lambda_resid_arcsec` is this fit's residual (47″ rms).<br>步调 ρ：拟合 `lambda_deg` = a + b t + 一年项的正弦与余弦 + 半年项的正弦与余弦（t = `t_d`）。对直线加一年项求导：最快与最慢之比 ρ₁ = 1.069。`lambda_resid_arcsec` 是这一拟合的残差（均方根 47″）。

*Explore · 探索*

- Drop the half-year term from the λ fit. How does ρ change, and why does the stated bound (1.122) allow for it?<br>λ 的拟合中去掉半年项。ρ 怎样变？陈述的界（1.122）为什么要为它留出余量？
- Fit a straight line to `lambda_deg` over the first 92 frames: how long does 360° take at that rate, against the closure value 365.335 days?<br>对前 92 帧的 `lambda_deg` 拟合直线：按这个速率走 360° 要多久？与闭合值 365.335 天比较。
- Group `P_d` by `first_frame`, or regress it on `u_px`: is any pairing pulling the year?<br>按 `first_frame` 分组看 `P_d`，或者把它对 `u_px` 回归：有没有哪个配对在拉动年的长度？

</details>
<!-- /data -->

<details><summary><b>Aside · 旁注: the Sun's sign and the constellations · 太阳星座与星座</b></summary>

"The Sun is in Aries" describes the drift measured in this section: the Sun's place among the stars along the great circle. Astrology's twelve signs, however, are 30° pieces of that circle counted from the March equinox, not from the stars. The equinox itself slides west among the stars by about 50″ a year (one degree in about 72 years, a full turn in about 25 800 years; cited values, not measured here). This slow turn is the same reason section 3.1's day counted against the equinox is 0.008 s shorter than the day against the stars. Since the signs were fixed about two thousand years ago, they have slid about 24° from the stars they were named after. So from March 21 to April 19, the sign called Aries, the Sun stands mostly in front of the stars of Pisces.

The constellations the International Astronomical Union draws are also unequal in width. Along the Sun's path the Sun spends about 45 days in Virgo but only about 7 in Scorpius, and it crosses a thirteenth constellation, Ophiuchus, from about November 29 to December 17. The signs, by contrast, are equal in angle but not in time: from the Almanac formula used for Figure 3.1e (cited), the Sun spends 29.4 days in Capricorn, around the turn of the year when the Sun moves fastest, and 31.4 days in Cancer, around early July. 31.4 days ÷ 29.4 days ≈ 1.07, the same unevenness as the ρ = 1.069 measured above. A "moon sign" uses the same twelve pieces for the Moon, which crosses all of them in about 27.3 days.

"太阳在白羊座"说的正是本节测的漂移：太阳沿那个大圆在恒星之间的位置。但占星的十二星座是把这个大圆从三月的春分点起每 30° 切一段，起点是春分点，不是恒星。春分点本身每年在恒星之间往西滑约 50″（约 72 年 1 度，约 25 800 年一整圈；引用值，这里没有测）。这个缓慢的转动，也正是 3.1 节以春分点计的日比相对恒星的日短 0.008 秒的原因。十二星座约两千年前定下，至今已相对它们得名的那些恒星滑开约 24°。所以 3 月 21 日到 4 月 19 日，即叫作白羊座的那一段，太阳大部分时间其实在双鱼座的恒星前面。

国际天文学联合会划定的星座宽窄也不一样。沿着太阳的路径，太阳在室女座约 45 天，在天蝎座只约 7 天，还要在约 11 月 29 日到 12 月 17 日穿过第十三个星座：蛇夫座。反过来，十二星座角度相等，时间却不等：按图 3.1e 所用的《天文年历》公式（引用），太阳在摩羯座 29.4 天（年初前后，太阳走得最快），在巨蟹座 31.4 天（七月初前后）。31.4 天 ÷ 29.4 天 ≈ 1.07，正是上面测得的 ρ = 1.069 那种不均匀。"月亮星座"是用同样的十二段来数月亮的位置，月亮约 27.3 天走完全部十二段。

</details>

<details><summary><b>Process note · 过程注</b></summary>

For the year and ρ, the comparison with the International Earth Rotation Service was made only after the fit. Rules written in advance did not all survive the data: the processed images had already been turned upright, so the spacecraft's roll had to be read from the occulter's support arm instead; and one great circle alone leaves 0.106°, just over the pre-set 0.1°, until the half-year swing is taken out as it already was for λ. All of this is disclosed in the [study README, section 4.7, amendment 5c](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md). The first version of section 6 used other values for these two numbers, the IERS year and ρ from an ephemeris; the values measured here agree with them, and section 6 has since been rebuilt on the values of this section.

对恒星年与 ρ，与国际地球自转服务的比较是在拟合完成之后才做的。事先写下的规则并没有全部经受住数据：处理过的图像已经被转正，所以飞船的滚转只好改由遮光板的支撑臂读出；只用一个大圆时剩下 0.106°，略超事先定的 0.1°，直到像对 λ 那样去掉半年摆动。这一切都公开披露在[研究 README 第 4.7 节，修订 5c](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md) 中。第 6 节的第一版对这两个数用的是别的值，即 IERS 的年与历表给出的 ρ；这里测得的值与它们一致，而第 6 节此后已改用本节的值重建。

</details>

### 3.3 Every star traces a small loop · 每颗恒星画出一个小圈

**What we observe.** From 1727 to 1747 James Bradley watched the stars that pass almost overhead at Wanstead, near London, with a **zenith sector**: a telescope 12½ feet long, hung so that a plumb line marks the vertical, able to look only within about 6° of the zenith. Every star crosses the meridian (the north–south line through the zenith) once a day, at its highest; these stars cross it a little north or south of the zenith, not through it, and how far from the zenith they cross is what Bradley measured. The plumb line hangs from the top of the tube down onto a graduated arc near the eyepiece, marked with a dot every 5′. Each dot is a fixed angle from the vertical: when the plumb line lies on it, the tube is tilted by exactly that angle. For each star he used the dot nearest the star's crossing. As the star crossed, he tilted the tube with a micrometer screw until the star sat on the cross-wire, and read how far the plumb line had moved off the dot. The dot never moves, so the reading changes only when the star's own crossing changes: night after night it gives the star's distance from the zenith, less a fixed angle. In 1838 Busch printed every reading with its date (Table V of his *Reduction of the observations made by Bradley at Kew and Wansted*). An earlier instrument at Kew, Samuel Molyneux's, gives γ Draconis through 1726 and 1727. We use only two of Busch's columns, the date and the micrometer reading. They come from two scans of the book, each read by its own OCR, and a third text. Every disagreement is settled on the page images and Busch's own printed corrections are applied: 2 004 rows. His other columns, which reduce each reading with an assumed constant of aberration, are his model, and their values are not used. One division of the micrometer is 0.98886″, Bradley's own calibration of 1747.

**我们观察到什么。** 1727 到 1747 年，詹姆斯·布拉德雷（James Bradley）在伦敦附近的 Wanstead 观测在天顶附近经过的恒星。他用的是**天顶扇形仪（zenith sector）**：一架 12½ 英尺长的望远镜，悬挂起来，由铅垂线标出竖直方向，只能看天顶附近约 6° 以内。每颗星每天过一次子午线（经过天顶的南北方向线），这时它最高；这些星在天顶稍北或稍南处过子午线，并不正好经过天顶，布拉德雷测的正是它们过子午线时离天顶多远。铅垂线从镜筒上端垂下，落在目镜附近一段刻了度的弧上，弧上每 5′ 有一个点。每个点离竖直方向的角度是固定的：铅垂线落在某个点上时，镜筒就恰好倾斜这个角度。每颗星用离它过子午线位置最近的那个点。星经过时，他用测微螺旋微微倾斜镜筒，直到星落在十字丝上，再读出铅垂线偏离那个点多远。点本身不动，所以读数只随星过子午线的位置而变：一夜又一夜，它给出的是星离天顶的距离减去一个固定角度。1838 年 Busch 把每一个读数连同日期印了出来（他的《布拉德雷在 Kew 与 Wansted 的观测的归算》表 V）。更早在 Kew 的一台仪器，即 Samuel Molyneux 的那台，给出 1726 与 1727 年的 γ Draconis。我们只用 Busch 的两列：日期与测微器读数。它们取自这本书的两份扫描（各有自己的 OCR）与第三份文本；每一处不一致都对着页面图像解决，并用上 Busch 自己印出的勘误，共 2 004 行。他的其余各列用一个假定的光行差常数归算每个读数，那是他的模型，其数值不用。测微器 1 格 = 0.98886″，是布拉德雷 1747 年自己的标定。

**What follows from it, step by step.**

1. *The reading has no sign.* The printed reading says how far the star passed from its dot, but not on which side (north or south of it): it is always positive. Over the year the star's crossing drifts slowly, say from north of the dot to south of it. While it is north, the reading shrinks as the star comes closer; when the star is exactly at the dot's angle the reading is 0; after that the star is south and moving away, so the reading grows again. The star moved steadily in one direction, but the unsigned reading falls to near zero and rises, as if the curve were folded over at zero. At Kew in June 1726 γ Draconis shows exactly this: its reading drops to 0.23 division and climbs again (Figure 3.3a). To undo the fold we need to know which side the star was on. Busch's last two columns, built from the reading and his model, record which side the star was on: his "reduced" value equals the reading plus or minus his correction, and the sign shows the side. We take only that sign from his arithmetic. A second, rarer break. Besides the yearly swing, each star's crossing also creeps steadily in one direction, year after year: the slow drift that step 2 below removes. (Astronomers call its cause precession, a slow turning of the Earth's axis; that explanation is cited, not earned here, and the chapter uses only the observed drift.) Once, in 1740, ζ Ursae Majoris had drifted so far from its dot that Bradley switched to the next dot on the same graduated arc (the dots are 5′ apart; it is still the same star, only the reference mark changed). From then on its readings are measured from a mark 5′ = 5 × 60″ = 300″ further along, so the series jumps by 300″ although the star did not jump. Busch's columns record this switch as well, and we add the 300″ back. With the side restored and this one switch undone, each star's series is a smooth curve.
2. *Each star swings once a year.* We use the stars within 3° of the zenith with at least 40 readings: seven stars, 880 readings. Remove from each star a slow drift (a parabola over the twenty years and one long wave, period free between 10 and 30 years), and one offset for each of Bradley's four periods between adjustments of the instrument. What remains swings once a year, by 10″ to 20″ to either side (Figure 3.3b). The size and the timing differ from star to star, and change smoothly with the star's right ascension.
3. *One law fits all.* Suppose every star is pushed by one and the same small vector, κ times a unit vector u(t) that turns once a year in some plane, and that what the sector measures is the part of that push along the star's north. Then stars in different directions see different amounts at different times, which is exactly what step 2 shows. One κ, one plane and one period are fitted to all seven stars at once (with a term for the yearly change of refraction with the temperature): κ = 20.05″ ± 0.06″, the period 365.28 ± 0.05 days, and 0.73″ left over (rms), about what one reading is worth. The plane's pole lies 23.07° from the celestial pole.
4. *Star by star.* Each star fitted alone, with the plane and period held, gives its own κ between 19.20″ and 20.45″. All agree with the common κ within their errors (Figure 3.3c).
5. *Checks.* The yearly period found in Bradley's stars, 365.28 ± 0.05 days, falls inside section 3.2's interval for P, the sidereal year (the Sun's return to the same stars), 364.78–365.89 days, measured 280 years later with a different instrument and different stars. At Kew, Molyneux's instrument gives κ = 20.19″ ± 0.21″ from γ Draconis. Synthetic readings at Bradley's dates, with κ = 20″ put in, return 19.997″ ± 0.054″. Readings dated 1 January to 24 March fit as well as the rest; counted as Old-Style years (moved a year later) they would fit eleven times worse.
6. *What the data cannot separate.* All seven stars lie within 3° of the same declination. A yearly change of the instrument itself, the same for every star, would look almost like the part of the push along the celestial pole. We checked this from the dates and positions alone, before fitting any reading: the two cannot be told apart. So the result names it as a way it could fail.

**由此一步一步得到什么。**

1. *读数没有符号。* 印出的读数只说星经过时离它的点多远，不说在点的哪一侧（北边还是南边），所以总是正的。一年里，星过子午线的位置慢慢漂移，比如从点的北边移到南边。在北边时，星越来越近，读数越来越小；星恰好在点的角度上时，读数为 0；之后星到了南边并继续远离，读数又变大。星一直朝同一个方向移动，没有回头，但不带正负号的读数却降到接近零又回升，好像曲线在零处被对折了。1726 年 6 月在 Kew 的 γ Draconis 正是这样：读数降到 0.23 格又回升（图 3.3a）。要把折痕展开，就得知道星在哪一侧。Busch 的最后两列由读数与他的模型算出，记下了星在哪一侧：他的"归算值"等于读数加或减他的改正，符号就表明了哪一侧。我们只从他的算术中取这个符号。另有一种更少见的断点。除了一年一度的摆动，每颗星过子午线的位置还年复一年地朝一个方向慢慢挪动，也就是下面第 2 步要去掉的缓慢漂移。（天文学家把它的原因称为岁差，即地球自转轴缓慢的转动；这个解释是引用的，本章没有证明它，只用观测到的漂移本身。）1740 年，大熊座 ζ 离它的点已经太远，布拉德雷改用同一段刻度弧上的下一个点（弧上的点每隔 5′ 一个；观测的仍是这颗星，换的只是参照刻度）。从此它的读数从一个挪开了 5′ = 5 × 60″ = 300″ 的刻度量起，所以序列跳了 300″，而星本身并没有跳。这样的换点只发生过这一次，Busch 的列同样记下了它，我们把这 300″ 加回去。恢复了哪一侧、消去这一次换点之后，每颗星的序列都是一条平滑的曲线。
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

It is a certain entry of the ledger (`z11.aberration_loop`), with two named ways to fail: the sector's scale is wrong by more than one part in a thousand, or the instrument had a yearly change of its own, common to all stars, larger than 0.2″. The interval is far wider than κ's own error. To guard against a drift over the twenty years, the rule refits the first and the second half separately and adds their difference to the interval. The second half has only 150 readings, mostly of three stars, and cannot fix κ by itself (24.8″ ± 5.1″, against 20.1″ for the first half). The interval is built as follows. The halves differ by 24.834″ − 20.095″ = 4.74″; 0.06″ more is allowed for the yearly nutation (a small wobble of the celestial pole) that the fit does not model, so the floor is 4.80″. Five standard errors add 5 × 0.057″ = 0.29″. That gives 20.053″ ± 5.09″, from 14.967″ to 25.139″. The scale condition, one part in a thousand, then multiplies the ends by 0.999 and 1.001: 14.967″ × 0.999 = 14.952″ and 25.139″ × 1.001 = 25.164″, rounded outward to 14.95″ and 25.17″. For comparison, Busch's own result, 20.14″, and today's IAU value, 20.4955″, are both inside. Section 4 asks what could make such a loop, the same for every star.

**结论。** 在布拉德雷的读数中，每颗星都走同一个一年的小圈，只差一个常数比例：

> **κ = 20.05″ ± 0.06″**，陈述为在 **14.95″ 与 25.17″ 之间**。

它是账本中的一个确定条目（`z11.aberration_loop`），点明了两种可能失败的方式：扇形仪的尺度误差超过千分之一，或者仪器自己有一个对所有星共同、大于 0.2″ 的周年变化。区间远宽于 κ 自己的误差。为了防范二十年里的漂移，这条规则把前后两半分开重新拟合，并把两者之差加进区间。后一半只有 150 个读数，大多来自三颗星，自己定不住 κ（24.8″ ± 5.1″，前一半是 20.1″）。区间这样构成：两半相差 24.834″ − 20.095″ = 4.74″；再为拟合中没有建模的周年章动（天极的一个微小摆动）留 0.06″，误差底限为 4.80″。五个标准误差加 5 × 0.057″ = 0.29″。于是得 20.053″ ± 5.09″，即 14.967″ 到 25.139″。尺度条件（千分之一）再把两端分别乘以 0.999 与 1.001：14.967″ × 0.999 = 14.952″，25.139″ × 1.001 = 25.164″，向外取整为 14.95″ 与 25.17″。作为对照，Busch 自己的结果 20.14″ 与今天 IAU 的值 20.4955″ 都在区间内。布拉德雷的小圈及其时间跟随地球的运动方向；第 4 节说明为什么这会给出这样形状、对每颗星都一样的小圈。

κ feeds the distance in section 6.

κ 用于第 6 节的距离。

<!-- data: aberration-loop -->
**Data · 数据.** [`bradley_readings`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/bradley_readings/train) (2004 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/bradley_readings.csv)): `star`, `site`, `date`, `t_obs_d_from_1737`, `y_south_arcsec`, `used_for_kappa`; [`bradley_stars`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/bradley_stars/train) (7 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/bradley_stars.csv)): `star`, `kappa_s_arcsec`, `sigma_kappa_s_arcsec`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. Keep the 880 rows with `used_for_kappa` (seven Wanstead stars). For one star, say γ Dra, plot `y_south_arcsec` against `t_obs_d_from_1737`: a slow drift with a yearly swing of 10″–20″ on top.<br>保留 `used_for_kappa` 为真的 880 行（Wanstead 的七颗星）。取一颗星，比如 γ Dra，画 `y_south_arcsec` 对 `t_obs_d_from_1737`：一条缓慢的漂移，上面叠着 10″–20″ 的周年摆动。
2. For each star remove a parabola in time, one long wave (period 10–30 years) and one offset for each of Bradley's four periods (1727–31, 1732–35, 1736–40, 1741–47). Fit what remains with a sine of one year: the amplitudes and phases differ from star to star.<br>每颗星去掉时间的抛物线、一个长波（周期 10–30 年），以及布拉德雷四个时期（1727–31、1732–35、1736–40、1741–47）各一个偏移。用一年的正弦拟合剩下的部分：振幅与相位因星而异。
3. The common law: one unit vector u(t), turning once a year in a plane with a free pole, times κ; at each star the sector reads its component toward the star's north (the stars' directions are in Busch, page 6). Fitting all seven stars at once gives κ = 20.05″ ± 0.06″, a period of 365.28 ± 0.05 days and 0.73″ rms. `bradley_stars` lists each star's own κ with the plane and period held.<br>共同的规律：一个在极点自由的平面内一年转一圈的单位矢量 u(t) 乘以 κ；扇形仪在每颗星处读出它朝该星北方的分量（星的方向见 Busch 第 6 页）。七颗星一起拟合，得 κ = 20.05″ ± 0.06″、周期 365.28 ± 0.05 天、均方根 0.73″。`bradley_stars` 列出平面与周期固定时每颗星自己的 κ。
4. The floor: refit the rows dated up to 1737 and those from 1738 separately: 20.095″ and 24.834″. Their difference, plus 0.06″ for nutation, is the 4.80″ floor of the stated 14.95″–25.17″.<br>下限：把 1737 年及以前与 1738 年起的行分开重新拟合：20.095″ 与 24.834″。两者之差加上章动的 0.06″，就是陈述 14.95″–25.17″ 中 4.80″ 的下限。

*Explore · 探索*

- Move the split between the halves (1735, 1740): how does the floor, and so the interval, change? Whether to change the rule is an open question of the study.<br>移动前后两半的分界（1735 年、1740 年）：下限以及区间怎样变？是否修改这条规则是研究的开放问题。
- Leave out one star at a time. Does κ stay within 5 standard errors of 20.05″?<br>每次去掉一颗星。κ 是否仍在 20.05″ 的五个标准误差之内？
- Fit the Kew series (`site` = K) alone: Molyneux's instrument gives 20.19″ ± 0.21″.<br>单独拟合 Kew 的序列（`site` = K）：Molyneux 的仪器给出 20.19″ ± 0.21″。
- Count Old-Style years (move dates from 1 January to 24 March a year later) and refit: the fit should get about eleven times worse.<br>按旧历计年（把 1 月 1 日到 3 月 24 日的日期推后一年）再拟合：拟合应变差约十一倍。

</details>
<!-- /data -->

<details><summary><b>Process note · 过程注</b></summary>

The width of κ's interval is the cost of a rule fixed in advance. 区间的宽度是事先固定规则的代价。

For κ, the rule for the interval was applied as written; whether to change it is left open in the [study README, section 4.7, amendment 5d](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md), together with everything else decided after the data were in hand. The comparison with Busch's result and today's IAU value was made only after the fit. The first version of section 6 used a literature κ (section 8.4); section 6 has since been rebuilt on the κ measured here.

对 κ，区间的规则按原文执行；是否修改，连同其他在拿到数据之后决定的事，一起留在[研究 README 第 4.7 节修订 5d](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/README.md) 中待定。与 Busch 的结果以及今天 IAU 的值的比较，是在拟合完成之后才做的。第 6 节的第一版用的是文献中的 κ（第 8.4 节）；第 6 节此后已改用这里测得的 κ 重建。

</details>

## 4. Light seen from a moving Earth · 从运动的地球上看光

### 4.1 Running through rain · 在雨中奔跑

Stand still in rain falling straight down and you hold your umbrella upright. Start running and the rain seems to come at you slanting from ahead, so you tilt the umbrella forward. Nothing about the rain changed; your motion changed the direction from which it arrives *relative to you*. Light from a star does the same thing.

站在竖直落下的雨中，你把伞竖直撑着。一跑起来，雨好像从前方斜着打过来，于是你把伞向前倾。雨本身没有变；是你的运动改变了它*相对于你*到来的方向。星光也是这样。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/4-1-running-through-rain.svg" width="720" alt="Rain seen by someone standing still and by someone running"></p>

**Figure 4.1.** The same rain, seen standing and running. Every arrow is a velocity, pointing the way something moves. For the runner the rain arrives slanting from ahead: the slanted arrow, the rain's velocity minus the runner's.<br>
**图 4.1** 同样的雨，站着看和跑着看。每支箭头都是速度，指向运动的方向。对奔跑的人，雨斜着从前方来：斜的箭头，即雨的速度减去人的速度。

Figure 4.1 shows how that direction is found. Every arrow in it is a velocity: it points the way something moves, and its length stands for the speed. Under the right panel, the arrow "your velocity" points the way you run. In the small diagram, the vertical arrow ("rain's velocity") is the rain's own velocity; the bottom arrow ("− your velocity") is your velocity reversed, so it points backward; the slanted arrow ("rain relative to you") joins the start of the first to the end of the second. It is the rain's velocity *relative to you*: the rain's own velocity minus yours. Why minus? Pick a point on the ground as the origin. The arrow from you to a raindrop is the drop's position minus yours, **r**_rain − **r**_you (the arrow from A to B is B − A). Velocity is how position changes with time, so the rain's velocity relative to you is **v**_rain − **v**_you. A check in one dimension: two cars side by side, both at 100 km/h, see each other at rest, 100 − 100 = 0; adding would give 200 km/h, which is wrong.

In two dimensions, subtract direction by direction. Take x forward (the way you run) and y up. Rain falling at speed u has velocity (0, −u); you, running at speed v, have (v, 0). Relative to you the rain moves at (0 − v, −u − 0) = (−v, −u): backward and down, which is the same as coming from ahead and above. These are the three arrows of Figure 4.1: −v is the bottom side, −u the vertical side, and (−v, −u) the slanted side. Its slant from the vertical, α, satisfies tan α = v / u: the faster you run, the more it slants. Its speed, the length of the slanted side, is √(u² + v²), larger than u. Subtracting a vector means reversing it and adding it, so the result need not be shorter; that is also why a runner's front gets wetter. For starlight what matters is the change of direction, not of speed. This rule assumes that you and the ground share the same time and the same lengths. For light that is not exactly true; section 4.2 shows that the direction still comes out right, far more precisely than we need.

图 4.1 画出了这个方向怎样求。图中每支箭头都是速度：指向运动的方向，长度代表速率。右图下方的箭头"你的速度"指向你跑的方向。小图中，竖直的箭头（"雨的速度"）是雨自己的速度；底边的箭头（"减去你的速度"）是把你的速度反过来，所以朝后；斜的箭头（"雨相对于你的速度"）从第一支的起点连到第二支的终点。它就是雨*相对于你*的速度：雨自己的速度减去你的速度。为什么是减？在地面上选一点作原点。从你指向一颗雨滴的箭头，等于雨滴的位置减去你的位置：**r**雨 − **r**你（从 A 指向 B 的箭头是 B − A）。速度是位置随时间的变化，所以雨相对于你的速度是 **v**雨 − **v**你。用一维检验一下：两辆车并排、都以 100 km/h 行驶，彼此看对方是静止的，100 − 100 = 0；若是相加，会得到 200 km/h，那显然不对。

在二维中，按方向逐个相减。取 x 轴向前（你跑的方向），y 轴向上。以速率 u 下落的雨，速度是 (0, −u)；以速率 v 奔跑的你，速度是 (v, 0)。相对于你，雨的速度是 (0 − v, −u − 0) = (−v, −u)：向后、向下，也就是从前上方来。这正是图 4.1 的三支箭头：−v 是底边，−u 是竖边，(−v, −u) 是斜边。它偏离竖直的角度 α 满足 tan α = v / u：跑得越快，雨越斜。它的速率，也就是斜边的长度，是 √(u² + v²)，比 u 大。减去一个矢量，就是把它反向后再相加，结果不一定更短；这也是奔跑的人前胸淋得更湿的原因。对星光来说，要紧的是方向的改变，而不是速率。这条规则假定你和地面用同样的时间、量出同样的长度；对光它并不严格成立，第 4.2 节说明方向仍然是对的，精度远超我们的需要。

### 4.2 The derivation · 推导

**Arrows for velocities.** A velocity has a size and a direction, so it can be drawn as an arrow: it points the way of the motion, and its length stands for the speed on some fixed scale (say 1 cm for every 100 000 km/s). Figure 4.1 already drew the rain's and the runner's velocities like this; the one arrow there that is not something's motion, "− your velocity", is a velocity reversed, as the subtraction rule of section 4.1 requires, and is labelled so. The angle between two such arrows is a real angle between directions, and the ratio of two of their lengths is the ratio of two speeds; neither depends on the scale chosen. A **unit vector** is an arrow of length 1 that only gives a direction. A number times a unit vector is that arrow stretched to that length: c **n** points along **n** and has length c.

**用箭头表示速度。** 速度有大小，也有方向，所以可以画成一支箭头：指向运动的方向，长度按某个固定比例代表速率（比如每 100 000 km/s 画 1 厘米）。图 4.1 已经这样画了雨的速度和奔跑者的速度；那里唯一不代表某物运动的箭头"减去你的速度"，是按第 4.1 节的减法规则把速度反过来，图上也这样标明。两支这样的箭头之间的夹角，就是两个方向之间真实的夹角；两支箭头的长度之比，就是两个速率之比；两者都与所选的比例无关。**单位矢量**是长度为 1、只表示方向的箭头。一个数乘以单位矢量，就是把这支箭头拉长到那个长度：c **n** 沿 **n** 的方向，长度为 c。

**A candidate.** Section 4.1 showed that for rain, the direction from which it arrives depends on how you move. Could the same be what moves Bradley's stars (section 3.3)? Work out what it would predict. Let a star lie in the direction of the unit vector **n**, in a frame in which the star's direction stays fixed (call it the **star frame**). Its light comes toward us at the speed c measured in the laboratory (section 2), so its velocity is −c **n**. Now suppose the observer moves with velocity **v** in that frame. Nothing so far says that any observer of ours does: **v** is unknown here, and may be zero, in which case nothing tilts. Relative to the observer, the light's velocity is the light's velocity minus the observer's (section 4.1): −c **n** − **v**. That is the way the light enters the eye. The observer sees the star back along the way the light comes, in the opposite direction: along c **n** + **v**.

**一个候选解释。** 第 4.1 节说明，雨从哪个方向来，取决于你怎样运动。布拉德雷的星（第 3.3 节）之所以移动，会不会也是这个原因？先算出它会预言什么。设一颗恒星在单位矢量 **n** 的方向，这是在一个恒星方向保持不变的参考系里说的（第 5.1 节称之为恒星参考系）。它的光以实验室测得的速度 c（第 2 节）朝我们传来，所以光的速度是 −c **n**。现在假设观测者在这个参考系里以速度 **v** 运动。到这里为止，没有任何东西说我们的观测者在运动：**v** 在这里是未知的，也可能是零，那样就什么都不会偏转。相对于观测者，光的速度是光的速度减去观测者的速度（第 4.1 节）：−c **n** − **v**。光就是这样射入眼睛的。观测者顺着光来的路往回看，在相反的方向上看到恒星：沿 c **n** + **v**。

**The triangle.** Figure 4.2a draws this, every arrow a velocity, head to tail as in Figure 4.1. From a point A, the arrow AP is the light's velocity, −c **n**: length c, coming from the star. From P, the arrow PO is the observer's velocity reversed, −**v**: length v. Then the arrow AO is their sum, −c **n** − **v**, the light's velocity relative to the observer, entering the eye at O. The star is seen back along OA. The line AP points back to where the star really is, so the tilt δ is the angle PAO, between AP and AO. (At O, the same angle lies between the line of sight OA and a line parallel to AP: Figure 4.2a marks it there.) Let θ be the angle between **n** and **v**, and drop a perpendicular from O onto the line AP, extended beyond P, meeting it at F. The arrow PO then splits into a part along the line AP, PF = v cos θ, and a part across it, FO = v sin θ, written v⊥ (its arrow, the part of **v** perpendicular to **n**, is **v**⊥). So AFO is a right triangle with the right angle at F, AF = c + v cos θ, FO = v sin θ, and AO its hypotenuse. By Pythagoras, AO² = (c + v cos θ)² + (v sin θ)² = c² + 2cv cos θ + v² (using cos²θ + sin²θ = 1). The angle at A is δ, and FO is the side opposite it, so

**三角形。** 图 4.2a 把它画了出来：每支箭头都是速度，像图 4.1 一样首尾相接。从点 A 出发，箭头 AP 是光的速度 −c **n**：长度为 c，从恒星射来。从 P 出发，箭头 PO 是观测者速度的反向 −**v**：长度为 v。于是箭头 AO 是两者之和 −c **n** − **v**，即光相对于观测者的速度，在 O 射入眼睛。恒星沿 OA 往回被看到。直线 AP 往回指向恒星真正所在的方向，所以偏转角 δ 就是角 PAO，即 AP 与 AO 之间的夹角。（在 O 处，同一个角位于视线 OA 与一条平行于 AP 的直线之间：图 4.2a 把它标在那里。）设 θ 是 **n** 与 **v** 的夹角，从 O 向直线 AP（延长到 P 之外）作垂线，垂足为 F。箭头 PO 于是分成沿直线 AP 的部分 PF = v cos θ 和横过它的部分 FO = v sin θ，记作 v⊥（它的箭头，即 **v** 垂直于 **n** 的部分，记作 **v**⊥）。所以 AFO 是直角三角形，直角在 F，AF = c + v cos θ，FO = v sin θ，AO 是斜边。由勾股定理，AO² = (c + v cos θ)² + (v sin θ)² = c² + 2cv cos θ + v²（用到 cos²θ + sin²θ = 1）。A 处的角是 δ，FO 是它的对边，所以

`tan δ = FO / AF = v sin θ / (c + v cos θ)`, `sin δ = FO / AO = v sin θ / √(c² + 2cv cos θ + v²)`

Nothing has been dropped: both are exact. The part of **v** along **n** only lengthens AF; only the part across it, FO, turns the direction.

这里没有舍去任何东西：两式都是精确的。**v** 沿 **n** 的部分只让 AF 变长；只有横过它的部分 FO 改变方向。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/4-2-aberration-vectors.svg" width="720" alt="The apparent direction of a star seen by a moving observer"></p>

**Figure 4.2a.** The candidate as a picture. Every arrow is a velocity, pointing the way something moves, its length the speed. AP = −c n is the light coming from the star, PO = −v the observer's velocity reversed, and AO = −c n − v the light relative to the observer, entering the eye at O. The star is seen back along OA, tilted toward v by δ. F is the foot of the perpendicular from O, so tan δ = FO / AF. Not to scale: v is drawn at 0.45 c, while the bound below allows at most 1.2 × 10⁻⁴ c, so v is drawn at least 3600 times too long and δ looks large.<br>
**图 4.2a** 候选解释的图示。每支箭头都是速度，指向运动的方向，长度是速率。AP = −c n 是从恒星射来的光，PO = −v 是观测者速度的反向，AO = −c n − v 是光相对于观测者的速度，在 O 射入眼睛。恒星沿 OA 往回被看到，向 v 偏转了 δ。F 是从 O 所作垂线的垂足，所以 tan δ = FO / AF。不按比例：v 画成 0.45 c，而下文的上限只允许它至多 1.2 × 10⁻⁴ c，所以 v 至少画长了 3600 倍，δ 也因此显得很大。

**The largest tilt.** How large can δ be for a given speed v? As the observer's velocity changes direction while keeping its size, the light's arrow AP stays where it is and O, the tip of −**v**, moves on a circle about P of radius v (Figure 4.2b). δ is the angle at A between AP and AO, and it is largest when the line AO just touches the circle: turned any further, it would miss the circle altogether. Where a line just touches a circle, it is perpendicular to the radius drawn to the touching point (the same fact as the grazing line of sight in section 9.2). So at the largest tilt the triangle APO has its right angle at O, with AP = c as its hypotenuse and PO = v as the side opposite δ:

**最大的偏转。** 对给定的速率 v，δ 最大能有多大？观测者的速度改变方向而大小不变时，光的箭头 AP 不动，−**v** 的尖端 O 在以 P 为圆心、半径为 v 的圆上移动（图 4.2b）。δ 是 A 处 AP 与 AO 之间的角；直线 AO 恰好与圆相切时它最大：再偏一点，直线就碰不到圆了。直线与圆相切时，它垂直于指向切点的半径（与第 9.2 节擦过球面的视线是同一个事实）。所以偏转最大时，三角形 APO 的直角在 O，斜边是 AP = c，δ 的对边是 PO = v：

`sin δ_max = v / c`, exactly · 精确成立

The general formula agrees. At the touching point AO = √(c² − v²) (Pythagoras in APO). The angle at P between PA and PO is 180° − θ (PA points along **n**, PO along −**v**), and in the right triangle its cosine is PO / PA = v / c, so cos θ = −v / c and sin θ = √(1 − v²/c²) = √(c² − v²) / c. The letters are those of Figure 4.2a, and so is the length: put cos θ = −v / c into Figure 4.2a's AO² = c² + 2cv cos θ + v² and it becomes c² + 2cv(−v / c) + v² = c² − 2v² + v² = c² − v², the same √(c² − v²). Figure 4.2b is Figure 4.2a at this one θ. Then sin δ = v sin θ / AO = v × [√(c² − v²) / c] ÷ √(c² − v²) = v / c. A second case is simpler still: when **v** is at right angles to **n** (θ = 90°), F coincides with P, the right angle is at P, and tan δ = PO / AP = v / c exactly.

一般公式给出同样的结果。在切点，AO = √(c² − v²)（三角形 APO 中的勾股定理）。P 处 PA 与 PO 之间的角是 180° − θ（PA 沿 **n**，PO 沿 −**v**），在这个直角三角形里它的余弦是 PO / PA = v / c，所以 cos θ = −v / c，sin θ = √(1 − v²/c²) = √(c² − v²) / c。字母与图 4.2a 相同，长度也一致：把 cos θ = −v / c 代入图 4.2a 的 AO² = c² + 2cv cos θ + v²，得 c² + 2cv(−v / c) + v² = c² − 2v² + v² = c² − v²，正是 √(c² − v²)。图 4.2b 就是图 4.2a 在这一个 θ 上的情形。于是 sin δ = v sin θ / AO = v × [√(c² − v²) / c] ÷ √(c² − v²) = v / c。还有一种情形更简单：**v** 与 **n** 垂直时（θ = 90°），F 与 P 重合，直角在 P，tan δ = PO / AP = v / c，也是精确的。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/4-2b-largest-tilt.svg" width="720" alt="The largest tilt: the apparent direction touches the circle of possible velocities"></p>

**Figure 4.2b.** Every arrow is a velocity. The light's arrow AP is fixed; as the observer's velocity turns at a given speed v, the tip O of −v can be anywhere on the circle of radius v about P. The faint lines show smaller tilts; the tilt is largest when AO touches the circle, where the angle at O is a right angle, so sin δ<sub>max</sub> = v / c. Not to scale.<br>
**图 4.2b** 每支箭头都是速度。光的箭头 AP 不变；观测者的速度以给定的速率 v 转动时，−v 的尖端 O 可以在以 P 为圆心、半径 v 的圆上任何位置。细线是较小的偏转；AO 与圆相切时偏转最大，此时 O 处是直角，所以 sin δ<sub>max</sub> = v / c。不按比例。

**Small angles.** Two facts about small angles, measured in radians, are needed next. First, sin x < x < tan x. Draw a circle of radius 1 and the angle x at its centre. The arc the angle cuts off has length x (that is what measuring an angle in radians means), so the sector it encloses has area x / 2 (the whole circle, angle 2π, has area π, and the sector is the fraction x / 2π of it). The sector contains the triangle made by the centre and the two ends of the arc, whose base is 1 and height sin x, so its area is (sin x) / 2. And the sector lies inside the right triangle with base 1 along one side of the angle and height tan x, of area (tan x) / 2. So sin x < x < tan x. Second, sin x and tan x are very close. Since sin x = tan x cos x, tan x − sin x = tan x (1 − cos x). The double-angle formula cos 2y = 1 − 2 sin²y (standard trigonometry), with y = x / 2, gives 1 − cos x = 2 sin²(x / 2), and since sin y < y this is less than 2 (x / 2)² = x² / 2. So 1 − cos x < x² / 2, and tan x − sin x < tan x × x² / 2. As x lies between them, x differs from either by less than that.

**小角。** 接下来要用到关于以弧度计的小角的两个事实。第一，sin x < x < tan x。画一个半径为 1 的圆，在圆心作角 x。这个角截出的弧长为 x（以弧度量角就是这个意思），所以它围成的扇形面积是 x / 2（整个圆对应角 2π，面积 π，扇形占其中的 x / 2π）。扇形包含由圆心和弧的两个端点构成的三角形，底为 1、高为 sin x，面积 (sin x) / 2；扇形又被包含在一个直角三角形里，它的底是角的一条边上长为 1 的一段，高为 tan x，面积 (tan x) / 2。所以 sin x < x < tan x。第二，sin x 与 tan x 非常接近。因为 sin x = tan x cos x，tan x − sin x = tan x (1 − cos x)。由倍角公式 cos 2y = 1 − 2 sin²y（三角学的标准公式），取 y = x / 2，得 1 − cos x = 2 sin²(x / 2)；又因为 sin y < y，它小于 2 (x / 2)² = x² / 2。所以 1 − cos x < x² / 2，并且 tan x − sin x < tan x × x² / 2。x 夹在两者之间，所以它与其中任何一个的差都小于这个量。

**How large can v/c be, if this is the cause?** Nothing so far gives v. But if the candidate is what moves Bradley's stars, the data bound v/c. Under the candidate each star is seen tilted toward **v** (Figure 4.2a), so the direction in which section 3.3 found the stars pushed, the unit vector u(t), is the direction of **v**. Section 3.3 found u(t) turning once a year in a plane. A direction that turns once around in a plane is at right angles to any given star's direction at least twice in the turn, and at those moments tan δ = v / c exactly (the right angle at P above). In section 3.3's description the star is then displaced by the whole push, κ, and κ is at most 25.17″, the upper end of its stated interval. So, if the candidate is the cause, v / c = tan δ is at most tan 25.17″. In radians 25.17″ is 25.17 ÷ 206 265 = 1.2203 × 10⁻⁴, and by the small-angle facts tan 25.17″ is larger than that by less than 10⁻¹²: v / c is below 1.23 × 10⁻⁴. A larger v would tilt the stars by more than anything Bradley saw. Section 4.3 tests the candidate against the loops' common plane and their timing relative to the Sun.

**如果这就是原因，v/c 能有多大？** 到这里还没有任何东西给出 v。但如果这个候选解释正是布拉德雷的星移动的原因，数据就给 v/c 定了上限。按这个候选解释，每颗星都向 **v** 偏转（图 4.2a），所以第 3.3 节发现的推动方向，即单位矢量 u(t)，就是 **v** 的方向。第 3.3 节发现 u(t) 在一个平面内一年转一圈。一个在平面内转一整圈的方向，每转一圈至少有两次与任一给定恒星的方向垂直；在这些时刻 tan δ = v / c 精确成立（上面直角在 P 的情形）。按第 3.3 节的描述，这时恒星被推动的量就是整个推动 κ，而 κ 至多是 25.17″，即它陈述区间的上端。所以，如果这个候选解释就是原因，v / c = tan δ 至多是 tan 25.17″。换成弧度，25.17″ 是 25.17 ÷ 206 265 = 1.2203 × 10⁻⁴；由上面的小角事实，tan 25.17″ 比它大不到 10⁻¹²：v / c 小于 1.23 × 10⁻⁴。更大的 v 会让恒星的偏转超过布拉德雷所见的任何量。第 4.3 节用小圈的共同平面，以及它们相对太阳的时间，来检验这个候选解释。

**Simplifying.** Back to the exact formula from the triangle (Figure 4.2a): `tan δ = v sin θ / (c + v cos θ)`. Here δ is how far the star is seen tilted toward **v**, θ is the angle between the star's direction **n** and **v**, and the formula holds for any v. Since v / c is below 1.23 × 10⁻⁴, three steps simplify it:

1. Divide the top and the bottom by c: tan δ = (v/c) sin θ / (1 + (v/c) cos θ).
2. The bottom, 1 + (v/c) cos θ, lies between 1 − 1.23 × 10⁻⁴ and 1 + 1.23 × 10⁻⁴, that is between 0.99988 and 1.00012. Replacing it by 1 changes tan δ by at most about 1.2 parts in ten thousand: tan δ ≈ (v/c) sin θ. (The paragraph after this list shows exactly what this throws away.)
3. δ is at most δ<sub>max</sub>, and sin δ<sub>max</sub> = v / c < 1.23 × 10⁻⁴, so δ is at most about 1.23 × 10⁻⁴ radian. By the small-angle facts, tan δ − δ is less than tan δ × δ² / 2, at most 1.23 × 10⁻⁴ × (1.23 × 10⁻⁴)² / 2 = 9.3 × 10⁻¹³ radian, and 9.3 × 10⁻¹³ × 206 265″ = 2 × 10⁻⁷″. So

**化简。** 回到由三角形（图 4.2a）得到的精确公式：`tan δ = v sin θ / (c + v cos θ)`。其中 δ 是恒星看起来向 **v** 偏转的角，θ 是恒星方向 **n** 与 **v** 的夹角；这个公式对任何 v 都成立。由于 v / c 小于 1.23 × 10⁻⁴，它可以分三步化简：

1. 分子分母同除以 c：tan δ = (v/c) sin θ / (1 + (v/c) cos θ)。
2. 分母 1 + (v/c) cos θ 介于 1 − 1.23 × 10⁻⁴ 与 1 + 1.23 × 10⁻⁴ 之间，即 0.99988 与 1.00012 之间。把它换成 1，tan δ 最多改变约万分之 1.2：tan δ ≈ (v/c) sin θ。（这串步骤之后的一段会写出这一步到底扔掉了什么。）
3. δ 至多为 δ<sub>max</sub>，而 sin δ<sub>max</sub> = v / c < 1.23 × 10⁻⁴，所以 δ 至多约 1.23 × 10⁻⁴ 弧度。由上面的小角事实，tan δ − δ 小于 tan δ × δ² / 2，至多 1.23 × 10⁻⁴ × (1.23 × 10⁻⁴)² / 2 = 9.3 × 10⁻¹³ 弧度，而 9.3 × 10⁻¹³ × 206 265″ = 2 × 10⁻⁷″。所以

`δ = (v / c) sin θ` (in radians) · （以弧度计）

What did replacing the bottom by 1 in step 2 throw away? Use 1 / (1 + x) ≈ 1 − x for small x (multiply out: (1 + x)(1 − x) = 1 − x², which differs from 1 only by x²). Then tan δ = (v/c) sin θ / (1 + (v/c) cos θ) ≈ (v/c) sin θ (1 − (v/c) cos θ) = (v/c) sin θ − (v/c)² sin θ cos θ. The first term contains v/c once; the second contains it twice, as (v/c)², so it is another factor of v/c, below 1.23 × 10⁻⁴, smaller (what the ≈ in 1 − x leaves out contains v/c three or more times and is smaller still). Step 2 kept the first term and dropped the second. The dropped piece, (v/c)² sin θ cos θ, is at most (v/c)²: (1.23 × 10⁻⁴)² = 1.5 × 10⁻⁸ radian, and 1.5 × 10⁻⁸ × 206 265″ = 0.003″, far below anything that matters here. A careful reader will object that adding velocities like this is pre-relativistic, and indeed it gets the light's speed wrong: |c **n** + **v**| is not c. The correct treatment is special relativity, whose foundation is that light reaches every observer at the same speed c from every direction, whichever way the observer moves; that is exactly what the experiments of section 2 test. Relativity gives the exact formula cos θ′ = (cos θ + v/c) / (1 + (v/c) cos θ), where θ′ is the apparent angle; it is quoted here, not derived. Simplify it the same way, keeping the terms with v/c once and dropping those with (v/c)², in five steps:

1. As above, 1 / (1 + (v/c) cos θ) ≈ 1 − (v/c) cos θ.
2. So the right side is (cos θ + v/c)(1 − (v/c) cos θ) = cos θ − (v/c) cos²θ + v/c − (v/c)² cos θ.
3. Drop the last term, which is of order (v/c)²: the right side is cos θ + (v/c)(1 − cos²θ) = cos θ + (v/c) sin²θ, since 1 − cos²θ = sin²θ.
4. On the left, write θ′ = θ − δ. Then cos θ′ = cos θ cos δ + sin θ sin δ, and for a small angle δ in radians cos δ ≈ 1 and sin δ ≈ δ (by the small-angle facts, 1 − cos δ < δ² / 2, below 7.6 × 10⁻⁹ here, and sin δ differs from δ by less than 9.3 × 10⁻¹³), so cos θ′ ≈ cos θ + δ sin θ.
5. Set the two sides equal: cos θ + δ sin θ = cos θ + (v/c) sin²θ, so δ sin θ = (v/c) sin²θ, and dividing by sin θ, δ = (v/c) sin θ: the same result.

第 2 步把分母换成 1，扔掉了什么？对小的 x 用 1 / (1 + x) ≈ 1 − x（乘开：(1 + x)(1 − x) = 1 − x²，与 1 只差 x²）。于是 tan δ = (v/c) sin θ / (1 + (v/c) cos θ) ≈ (v/c) sin θ (1 − (v/c) cos θ) = (v/c) sin θ − (v/c)² sin θ cos θ。第一项含一个 v/c；第二项含两个，即 (v/c)²，所以又小了一个 v/c 的因子，而 v/c 小于 1.23 × 10⁻⁴（1 − x 里那个 ≈ 略去的部分含三个或更多 v/c，更小）。第 2 步保留了第一项，舍去了第二项。舍去的那一项 (v/c)² sin θ cos θ 至多为 (v/c)²：(1.23 × 10⁻⁴)² = 1.5 × 10⁻⁸ 弧度，而 1.5 × 10⁻⁸ × 206 265″ = 0.003″，远小于这里任何要紧的量。细心的读者会反驳：这样相加速度是相对论之前的做法，而且它把光速算错了：|c **n** + **v**| 并不等于 c。正确的处理是狭义相对论，它的基础是不论观测者朝哪个方向运动，光都以同样的速度 c 从各个方向到达每个观测者；这正是第 2 节的实验所检验的。相对论给出精确公式 cos θ′ = (cos θ + v/c) / (1 + (v/c) cos θ)，θ′ 是视方向的夹角；这个公式这里直接引用，不加推导。用同样的办法化简，保留只含一个 v/c 的项，舍去含 (v/c)² 的项，分五步：

1. 同上，1 / (1 + (v/c) cos θ) ≈ 1 − (v/c) cos θ。
2. 所以右边是 (cos θ + v/c)(1 − (v/c) cos θ) = cos θ − (v/c) cos²θ + v/c − (v/c)² cos θ。
3. 舍去最后一项，它是 (v/c)² 量级：右边成为 cos θ + (v/c)(1 − cos²θ) = cos θ + (v/c) sin²θ，因为 1 − cos²θ = sin²θ。
4. 左边记 θ′ = θ − δ。则 cos θ′ = cos θ cos δ + sin θ sin δ；对以弧度计的小角 δ，cos δ ≈ 1，sin δ ≈ δ（由上面的小角事实，1 − cos δ < δ² / 2，这里小于 7.6 × 10⁻⁹；sin δ 与 δ 相差不到 9.3 × 10⁻¹³），所以 cos θ′ ≈ cos θ + δ sin θ。
5. 令两边相等：cos θ + δ sin θ = cos θ + (v/c) sin²θ，所以 δ sin θ = (v/c) sin²θ，两边除以 sin θ，得 δ = (v/c) sin θ：结果相同。

### 4.3 What a moving observer predicts · 运动的观测者预言什么

Suppose, as the candidate of section 4.2 says, that the observer's velocity **v** turns once a year in a plane. What would every star do?

假设如第 4.2 节的候选解释所说，观测者的速度 **v** 一年在一个平面内转一圈。每颗恒星会怎样？

- A star at the **pole of that plane** (90° from it) is always perpendicular to **v**: θ = 90° all year, so it moves on a **circle** of radius v/c.
  位于**这个平面的极**（离平面 90°）的恒星总与 **v** 垂直：全年 θ = 90°，所以它沿半径为 v/c 的**圆**移动。
- A star at angle β from the plane feels the full push along the plane but only sin β of it in the perpendicular direction: it moves on an **ellipse** with semi-axes v/c and (v/c) sin β.
  离平面 β 角的恒星，沿平面方向感受到全部的推动，在垂直方向只感受到其 sin β 倍：它沿半轴为 v/c 与 (v/c) sin β 的**椭圆**移动。
- A star in the plane moves back and forth on a short **line**.
  位于平面内的恒星在一条短**线段**上来回移动。

Where these shapes come from. By section 4.2 the shift has size (v/c) sin θ = v⊥/c and points along **v**⊥, the part of **v** perpendicular to the star's direction: as an arrow on the sky, the shift is **v**⊥/c. Take axes with x along a direction in the plane, y along the direction 90° further round the plane, and z toward the plane's pole. Put a star at angle β from the plane, above the x direction: **n** = (cos β, 0, sin β). The velocity turns in the plane: **v** = v (cos φ, sin φ, 0), where φ goes once around in a year. On the sky at the star, use two unit directions perpendicular to **n**: along the plane, (0, 1, 0), and away from the plane toward its pole, (−sin β, 0, cos β). Each has length 1 and zero scalar product with **n**, so the part of **v** along **n** adds nothing to either component, and the components of the shift are the scalar products of **v**/c with them: along the plane, x = (v/c) sin φ; toward the pole, y = −(v/c) sin β cos φ. Then (x / (v/c))² + (y / ((v/c) sin β))² = sin²φ + cos²φ = 1. That is an ellipse with semi-axes v/c along the plane and (v/c) sin β across it. For β = 90° the two semi-axes are equal and it is a circle of radius v/c; for β = 0 the second semi-axis is zero and the ellipse closes up into a line of half-length v/c.

这些形状从哪里来？按第 4.2 节，移动的大小是 (v/c) sin θ = v⊥/c，方向沿 **v**⊥，即 **v** 垂直于恒星方向的部分：作为天空上的一支箭头，移动就是 **v**⊥/c。取坐标轴：x 沿平面内的某个方向，y 沿平面内再转 90° 的方向，z 指向平面的极。把一颗星放在离平面 β 角、x 方向的上方：**n** = (cos β, 0, sin β)。速度在平面内转动：**v** = v (cos φ, sin φ, 0)，φ 一年转一整圈。在这颗星所在的天空上，取两个与 **n** 垂直的单位方向：沿平面的 (0, 1, 0)，以及离开平面、朝向它的极的 (−sin β, 0, cos β)。它们长度都是 1，与 **n** 的标量积都是 0，所以 **v** 沿 **n** 的部分对这两个分量没有贡献，移动的分量就是 **v**/c 与它们的标量积：沿平面 x = (v/c) sin φ，朝极 y = −(v/c) sin β cos φ。于是 (x / (v/c))² + (y / ((v/c) sin β))² = sin²φ + cos²φ = 1。这是一个椭圆，沿平面的半轴为 v/c，横过平面的半轴为 (v/c) sin β。β = 90° 时两个半轴相等，它是半径 v/c 的圆；β = 0 时第二个半轴为零，椭圆收拢成一条半长为 v/c 的线段。

The size of the effect, v/c, is the same for all stars: the star's distance appears nowhere in the derivation. So the candidate predicts what section 3.3 found in Bradley's readings: one κ for every star, and one push κ u(t), the same for every star, with u(t) turning once a year in one plane. Here the push is the same arrow **v**/c for every star, seen across that star's line of sight; the sector measures one component of it at each star, toward the north of the sky. If the candidate is the cause, the two descriptions agree term by term: u(t) is the direction of **v**, and κ, expressed in radians, is v/c. Agreeing with the loops is not yet a reason to accept the candidate. Section 4.4 asks what else could make such loops, works out what each possibility predicts, and lets the data choose.

效应的大小 v/c 对所有恒星都一样：推导中根本没有出现恒星的距离。所以这个候选解释预言的，正是第 3.3 节在布拉德雷的读数中所见：每颗星同一个 κ，每颗星受到同一个推动 κ u(t)，u(t) 在一个平面内一年转一圈。这里的推动对每颗星都是同一支箭头 **v**/c，只是从各自的视线横看过去；扇形仪在每颗星处量它的一个分量，即朝天空北方的分量。如果这个候选解释就是原因，两种描述逐项对应：u(t) 是 **v** 的方向，κ 以弧度表示就是 v/c。与小圈相符，还不是接受这个候选解释的理由。第 4.4 节问：还有什么能造成这样的小圈？推出每种可能的预言，再让数据来选。

### 4.4 Does the observer move? The data choose · 观测者在动吗？由数据来选

**What we know about the Sun.** Section 3.2 measured the Sun's direction among the stars, a unit vector **s**(t): it goes once around a great circle in a year, eastward. That is the direction from the observer to the Sun. How far away the Sun is, call it D(t), we do not know. So the Sun's position relative to the observer is D **s**. Three pictures fit this equally well:

1. **The Sun moves, the observer stays still** (in the star frame of section 4.2): the Sun goes round the observer.
2. **The observer moves, the Sun stays still**: the observer goes round the Sun. Its position, measured from the Sun, is −D **s**.
3. **Both move.** Each has its own velocity among the stars; only their difference is fixed by **s**(t) and D(t).

Section 3.2 cannot tell them apart, because they describe the same relative motion. Starlight can: what a star seems to do depends on how the observer moves among the stars, not on how the Sun moves.

**太阳的已知情况。** 第 3.2 节测量了太阳在恒星之间的方向，即单位矢量 **s**(t)：它一年沿一个大圆向东转一圈。这是从观测者指向太阳的方向。太阳有多远，记作 D(t)，我们不知道。所以太阳相对于观测者的位置是 D **s**。下面三种图像都同样符合这一点：

1. **太阳动，观测者不动**（在第 4.2 节的恒星参考系中）：太阳绕观测者转。
2. **观测者动，太阳不动**：观测者绕太阳转。从太阳量起，它的位置是 −D **s**。
3. **两者都动。** 两者在恒星之间各有各的速度；**s**(t) 与 D(t) 只确定两者之差。

第 3.2 节分不出它们，因为它们描述的是同一个相对运动。星光却能分：一颗星看起来怎样动，取决于观测者在恒星之间怎样动，而与太阳怎样动无关。

**What each picture predicts for the stars.**

- *Picture 1.* The observer neither moves nor changes its place among the stars, so there is neither the tilt of section 4.2 nor any change of viewpoint: no yearly loop at all. Bradley's readings show loops of 20″, with κ fitted to 0.06″ (section 3.3). Picture 1 is excluded, unless the loops come from the instrument (section 3.3's named alternative: the sector changing by itself through the year, the same for all stars, by more than 0.2″).
- *Picture 2* gives two effects at once (Figure 4.4a). **A changing viewpoint (parallax).** As the observer moves, a star at distance d is seen shifted against the observer's displacement, by the displacement divided by d (in radians, as in section 2). Measured from the year's average place, the observer's displacement is −D **s**, so the star's shift points along +**s**: toward the Sun's direction, an angle of 0° from the Sun. Its size, D/d, is larger for nearer stars. **A changing velocity (the tilt of section 4.2).** The observer's velocity is how its position −D **s** changes with time: −(dD/dt) **s** − D (d**s**/dt). The second part is perpendicular to **s** (a unit vector that turns keeps its length, so it changes only across itself) and points against d**s**/dt, the Sun's drift: 90° behind the Sun in the sense of its drift, which is west of the Sun. The first part, along the Sun's line, comes and goes: after a year D is back where it was, so this part averages to zero over the year. It can swing the angle a little back and forth through the year, but it cannot move its average. So the tilt pushes each star toward a direction 90° west of the Sun: an angle of −90° from the Sun. Its size, v/c, is the same for every star.
- *Picture 3.* The tilt follows the observer's whole velocity among the stars. If the Sun's own velocity among the stars changed during the year, part of each loop would follow that change instead. Section 5.3 returns to this.

So in the one picture that gives loops at all, the two effects predict directions 90° apart, and Bradley's readings can tell which of them makes the loops.

**每种图像对恒星的预言。**

- *图像 1。* 观测者在恒星之间既不动，也不改变位置，所以既没有第 4.2 节的偏转，也没有视点的改变：根本没有周年小圈。布拉德雷的读数显示 20″ 的小圈，κ 拟合到 0.06″（第 3.3 节）。图像 1 被排除，除非小圈来自仪器（第 3.3 节点名的析取支：扇形仪自己在一年中变化，对所有星一样，超过 0.2″）。
- *图像 2* 同时给出两种效应（图 4.4a）。**视点改变（视差）。** 观测者移动时，距离为 d 的星看起来朝与观测者位移相反的方向移动，大小是位移除以 d（以弧度计，如第 2 节）。从一年的平均位置量起，观测者的位移是 −D **s**，所以星的移动沿 +**s**：指向太阳的方向，与太阳相差 0°。它的大小 D/d 对近的星更大。**速度改变（第 4.2 节的偏转）。** 观测者的速度是它的位置 −D **s** 随时间的变化：−(dD/dt) **s** − D (d**s**/dt)。第二部分垂直于 **s**（转动的单位矢量长度不变，所以它只在横向变化），方向与太阳的漂移 d**s**/dt 相反：按太阳漂移的方向，落后太阳 90°，即在太阳以西。第一部分沿太阳的方向，时增时减：一年后 D 回到原值，所以这一部分在一年里平均为零。它能让这个角在一年中来回摆一点，但不能挪动它的平均值。所以偏转把每颗星推向太阳以西 90° 的方向：与太阳相差 −90°。它的大小 v/c 对每颗星都一样。
- *图像 3。* 偏转跟随观测者在恒星之间的整个速度。如果太阳自己在恒星之间的速度一年中有变化，每个小圈就会有一部分跟随那个变化。第 5.3 节回到这一点。

所以在唯一能产生小圈的图像里，两种效应预言的方向相差 90°，布拉德雷的读数能分辨小圈是哪一种造成的。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/4-4a-picture-two.svg" width="720" alt="Picture 2: a changing viewpoint versus a changing velocity"></p>

**Figure 4.4a.** What picture 2 predicts, for a star near the pole of the Sun's path. Left: the observer going round a resting Sun, seen from the star's side, and edge-on. Right: the star's yearly shift if it came from the changing viewpoint (dashed, following the observer's position, toward the Sun's direction) and if it came from the changing velocity (solid, following the observer's direction of motion). The two stay a quarter of a year apart. A prediction, not data: Figure 4.4b compares it with Bradley's readings.<br>
**图 4.4a** 图像 2 对太阳路径极附近一颗星的预言。左：观测者绕静止的太阳转，从恒星那一侧看，以及侧视。右：星的周年移动，若来自视点改变（虚线，跟随观测者的位置，指向太阳的方向），若来自速度改变（实线，跟随观测者的运动方向）。两者始终相差四分之一年。这是预言，不是数据：图 4.4b 拿它与布拉德雷的读数比较。

**The test.** Two checks come first, and both pass. The loops repeat every P<sub>Y</sub> = 365.28 ± 0.05 days (section 3.3), inside the year of section 3.2, 364.78–365.89 days. And the Sun's direction, on Bradley's dates, stays within 1.28° ± 0.51° of the loops' plane all year. So the loops and the Sun share one year and one plane, as pictures 2 and 3 require. Then the decisive measurement: on each date, the angle from the Sun's direction to the push u(t), measured around the pole of the loops' plane, positive in the sense of the Sun's drift, averaged over the year.

The Sun's direction on Bradley's dates (1727–1747) we take from two sources of very different strength:

- a cited formula for the Sun's place, the Astronomical Almanac's low-precision formula, good to about 0.01°: the angle is **−89.77° ± 0.44°**, and it varies by only 3.8° through the year (Figure 4.4b). The ± is one standard deviation, found by drawing the fitted plane, year and push 2 000 times within their errors and repeating the computation;
- no formula at all: only the date of the March equinox, when the Sun crosses the equator going north (20–21 March, the date the Gregorian calendar was set up to keep; we allow 19–22 March), and a Sun moving at an even pace along the loops' plane from the point where that plane crosses the equator. The angle is **−93.6° ± 1.4°**, and between −95.0° and −92.1° for an equinox anywhere in 19–22 March. Section 3.2's uneven pace (ρ up to 1.122) moves the even-pace Sun from the true one by up to a few degrees, which is why this cruder estimate differs from the first.

The tilt predicts −90°: both sources agree with it. The changing viewpoint predicts 0°, 203 standard deviations away: excluded. Could a part of each loop still follow the observer's position? That part would turn the angle toward 0°. The angle agrees with −90° to within five standard deviations plus the difference of the two Sun sources, 5 × 0.44° + 3.80° = 6.0°, so such a part is at most κ tan 6.0° = 20.05″ × 0.105 = 2.1″.

**检验。** 先做两项核对，都通过了。小圈每 P<sub>Y</sub> = 365.28 ± 0.05 天重复一次（第 3.3 节），在第 3.2 节的年 364.78–365.89 天之内。在布拉德雷的日期上，太阳的方向全年都在小圈平面的 1.28° ± 0.51° 之内。所以小圈与太阳共用同一个年、同一个平面，正如图像 2 与图像 3 所要求的。然后是起决定作用的测量：在每个日期，从太阳的方向到推动 u(t) 的角，绕小圈平面的极量，按太阳漂移的方向为正，再对一年求平均。

布拉德雷的日期（1727–1747 年）上太阳的方向，我们取自两个强弱很不相同的来源：

- 引用的太阳位置公式，即《天文年历》的低精度公式，精确到约 0.01°：这个角是 **−89.77° ± 0.44°**，一年中只变化 3.8°（图 4.4b）。± 是一个标准差：在误差范围内把拟合的平面、年与推动抽取 2 000 次，每次重算一遍得到；
- 完全不用公式：只用三月分点的日期，即太阳向北穿过赤道的那一天（3 月 20–21 日，格里高利历正是为保持这一点而设的；我们允许 3 月 19–22 日），再让太阳从小圈平面与赤道的交点出发，沿这个平面匀速移动。这个角是 **−93.6° ± 1.4°**；分点取 3 月 19–22 日中任何一天，它在 −95.0° 与 −92.1° 之间。第 3.2 节的速率不均（ρ 至多 1.122）会让匀速的太阳与真实的太阳相差至多几度，所以这个粗糙的估计与前一个不同。

偏转预言 −90°：两个来源都与它相符。视点改变预言 0°，相差 203 个标准差：被排除。会不会每个小圈仍有一部分跟随观测者的位置？那一部分会把这个角往 0° 拉。这个角与 −90° 相符，差在五个标准差加上两个太阳来源之差即 5 × 0.44° + 3.80° = 6.0° 之内，所以这一部分至多是 κ tan 6.0° = 20.05″ × 0.105 = 2.1″。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/4-4b-push-against-the-sun.svg" width="720" alt="The angle from the Sun to Bradley's push through the year, against the two predictions"></p>

**Figure 4.4b.** The angle from the Sun's direction to the push u(t) fitted to Bradley's readings, through the year (Sun's place from the cited Almanac formula). The changing viewpoint predicts 0°, the changing velocity −90°. The band is the year average ± (5σ + 3.80°), five standard deviations plus the difference of the two Sun sources: the rule of the test.<br>
**图 4.4b** 一年中从太阳方向到由布拉德雷读数拟合的推动 u(t) 的角（太阳位置用引用的《天文年历》公式）。视点改变预言 0°，速度改变预言 −90°。带是一年平均 ± (5σ + 3.80°)，即五个标准差加上两个太阳来源之差：检验的规则。

**What the data chose.** The readings exclude picture 1 (unless the instrument), and within picture 2 they choose the changing velocity, not the changing viewpoint. In words: *the observer moves among the stars, with a velocity that turns once a year in the plane of the Sun's path and stays 90° west of the Sun; or the sector changed by itself through the year*. Nothing was assumed about which body is at rest: the inputs were Bradley's readings, the Sun's direction, and the geometry of sections 4.1 to 4.3. What moves is the observer at Wanstead, and with it the ground it stands on; from here on we call that ground by its name, **the Earth moves**, and its velocity among the stars the Earth's velocity. Whether the Sun also moves among the stars (picture 3) is not settled here; section 5.3 says what we assume about it, and names it. The study records this test as amendment 5f, written after κ and the plane were known; with a gap of 203 standard deviations, no reasonable threshold would have changed the answer.

The direction 90° west of the Sun, toward which the Earth is heading, is called the **apex**. (West means toward smaller λ, the Sun's longitude along its great circle in section 3.2.) Section 5.2 shows, with no assumption about the shape of the path, that the velocity's component toward the apex is r λ̇.

**数据选了什么。** 读数排除了图像 1（除非是仪器），并在图像 2 中选了速度改变，而不是视点改变。用一句话说：*观测者在恒星之间运动，速度一年在太阳路径的平面内转一圈，并始终在太阳以西 90°；或者扇形仪自己在一年中有变化*。这里没有假定哪一个物体静止：输入是布拉德雷的读数、太阳的方向，以及第 4.1 到 4.3 节的几何。运动的是万斯特德的观测者，以及它脚下的地面；从这里起我们用它的名字称呼这片地面：**地球在动**，它在恒星之间的速度就是地球的速度。太阳是否也在恒星之间运动（图像 3），这里没有定下来；第 5.3 节写明我们对它作了什么假定，并点名。研究把这个检验记为修订 5f，它是在 κ 与平面已知之后写的；相差 203 个标准差，任何合理的阈值都不会改变结论。

地球正前往的、太阳以西 90° 的方向，叫**向点（apex）**。（以西指 λ 减小的方向；λ 是第 3.2 节太阳沿大圆的黄经。）第 5.2 节不对路径形状作任何假设，说明速度朝向点的分量是 r λ̇。

<!-- data: push-vs-sun -->
**Data · 数据.** [`bradley_readings`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/bradley_readings/train) (2004 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/bradley_readings.csv)): `date`, `t_obs_d_from_1737`, `y_south_arcsec`, `used_for_kappa`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. From the fit of section 3.3 take the loop's plane (its pole) and the push u(t) on every date.<br>从第 3.3 节的拟合取小圈的平面（它的极）与每个日期的推动 u(t)。
2. For the same dates compute the Sun's direction with the Astronomical Almanac's low-precision formula (cited): n = days from 2000-01-01 12h; L = 280.460° + 0.9856474° n; g = 357.528° + 0.9856003° n; λ = L + 1.915° sin g + 0.020° sin 2g; obliquity 23.439°. Turn (λ, 0) into equatorial coordinates of date.<br>对同样的日期用《天文年历》的低精度公式（引用）算太阳的方向：n = 自 2000-01-01 12 时起的天数；L = 280.460° + 0.9856474° n；g = 357.528° + 0.9856003° n；λ = L + 1.915° sin g + 0.020° sin 2g；黄赤交角 23.439°。把 (λ, 0) 换成当日的赤道坐标。
3. Project the Sun's direction into the loop's plane and measure the angle from it to u(t) about the plane's pole, positive in the sense the Sun drifts. Its average over a year is −89.77°; a changing viewpoint would give 0°, a moving observer −90°.<br>把太阳的方向投影到小圈的平面上，绕平面的极量从它到 u(t) 的角，以太阳漂移的方向为正。一年平均为 −89.77°；视点改变会给出 0°，运动的观测者给出 −90°。
4. Without any formula: let the Sun start at the plane's crossing of the equator on 20.5 March and move evenly along the plane; the average angle comes out a few degrees from −90°.<br>完全不用公式：让太阳在 3 月 20.5 日从这个平面与赤道的交点出发，沿平面匀速移动；平均角离 −90° 几度。

*Explore · 探索*

- Shift every date by 11 days (Old Style): the angle moves to about −100.6°. Which picture does that favour?<br>把每个日期挪 11 天（旧历）：角变为约 −100.6°。这更支持哪一种图像？
- Refit u(t) from the first half of the readings only (to 1737). Does the angle stay near −90°?<br>只用前一半读数（到 1737 年）重新拟合 u(t)。角仍在 −90° 附近吗？
- Add to the fit a part that follows the Sun's direction (a parallax term, one size for all stars) and fit it together with κ. How large can it be?<br>在拟合中加一项跟随太阳方向的部分（视差项，所有星一个大小），与 κ 一起拟合。它最大能有多大？

</details>
<!-- /data -->

### 4.5 A first number · 第一个数

Section 3.3 measured the loop's radius in Bradley's readings: κ = 20.05″. In radians that is 20.05″ / 206 265″ = 9.72 × 10⁻⁵ (section 2: 1 radian = 206 265″). By sections 4.3 and 4.4 this is the length, divided by c, of the turning velocity that makes the loop, so multiply by c: 9.72 × 10⁻⁵ × 299 792 km/s ≈ 29.14 km/s, about thirty times the speed of a rifle bullet (about 1 km/s). Section 5.1 works out which part of the Earth's velocity this is, and relative to what.

第 3.3 节在布拉德雷的读数中测得小圈的半径：κ = 20.05″。换成弧度是 20.05″ ÷ 206 265″ = 9.72 × 10⁻⁵（第 2 节：1 弧度 = 206 265″）。按第 4.3 与 4.4 节，这就是造成小圈的那个转动速度的长度除以 c，所以乘以 c：9.72 × 10⁻⁵ × 299 792 km/s ≈ 29.14 km/s，约为步枪子弹速度（约 1 km/s）的三十倍。第 5.1 节推出这是地球速度的哪一部分、相对于什么。

## 5. The Earth's velocity relative to the Sun · 地球相对太阳的速度

### 5.1 What the loop measures · 小圈量的是什么

By section 4.4 the loops are the tilt of section 4.2, seen by an observer who moves among the stars, and by section 4.3 every star is shifted by the same arrow, the observer's velocity **v** divided by c, seen across that star's line of sight. **v** is the velocity in the star frame, the frame in which the stars' true directions stay fixed (section 4.2). Split **v** into its average over the year and the rest. The average part shifts each star by an amount that is the same on every night of every year. Section 3.3 gave each star a constant of its own (where it crosses the sector's scale), and that constant takes up this shift together with everything else that does not change; nothing in the readings can separate the two. So the loop measures only the part of **v** that changes through the year. By section 3.3 that part, divided by c, is κ u(t): the changing part of the observer's velocity is an arrow of steady length κc whose direction u(t) turns once a year.

按第 4.4 节，小圈就是第 4.2 节的偏转，由一个在恒星之间运动的观测者看到；按第 4.3 节，每颗星都被同一支箭头推动，即观测者的速度 **v** 除以 c，从各自的视线横看过去。**v** 是恒星参考系中的速度，即恒星真方向保持不动的那个参考系（第 4.2 节）。把 **v** 分成它在一年中的平均与其余部分。平均部分把每颗星移动一个每年每夜都相同的量。第 3.3 节给每颗星一个自己的常数（它在扇形仪刻度上经过的位置），这个常数连同其他一切不变的东西一起吸收了这一移动；读数中没有任何东西能把两者分开。所以小圈量到的只是 **v** 在一年中变化的那一部分。按第 3.3 节，这一部分除以 c 就是 κ u(t)：观测者速度的变化部分是一支长度恒为 κc 的箭头，方向 u(t) 一年转一圈。

Section 4.4 also measured where u(t) points: on the year's average −89.77° ± 0.44° from the Sun, against the −90° a moving observer predicts. Write **t̂**(t) for the unit vector that lies in the plane of the Sun's path exactly 90° west of the Sun on each date; the direction it points to is the apex (section 4.4). Bradley's readings show that u(t) stays within a few degrees of **t̂** through the year (Figure 4.4b). They do not show that u(t) equals **t̂** at every moment, and section 5.3 does not assume it.

第 4.4 节还测量了 u(t) 指向哪里：一年平均与太阳相差 −89.77° ± 0.44°，运动的观测者预言 −90°。记 **t̂**(t) 为在太阳路径的平面内、每个日期都恰好在太阳以西 90° 的单位矢量；它所指的方向就是向点（第 4.4 节）。布拉德雷的读数表明，u(t) 一年中始终在 **t̂** 的几度之内（图 4.4b）。它们没有表明 u(t) 在每个时刻都等于 **t̂**，第 5.3 节也不这样假定。

### 5.2 Two parts of a velocity relative to the Sun · 相对太阳的速度的两个部分

A distance needs the Earth's velocity relative to the Sun, so first the geometry of any such velocity. Seen from the Earth, the Sun is in the direction **û**, at longitude λ along its great circle (section 3.2). So seen from the Sun, the Earth is in the opposite direction, at distance r: the Earth's position relative to the Sun is −r **û**. Both r and λ change with time t; λ̇ = dλ/dt is the rate at which λ grows (the dot means "rate of change with time"), and section 3.2 measured it every day. In the plane of the Sun's path, with x toward longitude 0° and y toward longitude 90°:

求距离需要地球相对太阳的速度，所以先看任何这样的速度的几何。从地球上看，太阳在方向 **û**，沿它的大圆位于黄经 λ（第 3.2 节）。所以从太阳上看，地球在相反的方向、距离 r：地球相对于太阳的位置是 −r **û**。r 和 λ 都随时间 t 变化；λ̇ = dλ/dt 是 λ 增长的速率（字母上的点表示"随时间的变化率"），第 3.2 节每天都测了它。在太阳路径的平面内，取 x 指向黄经 0°、y 指向黄经 90°：

1. **û** = (cos λ, sin λ). By the chain rule, d**û**/dt = λ̇ (−sin λ, cos λ). The arrow (−sin λ, cos λ) = (cos(λ + 90°), sin(λ + 90°)) has length 1 and points to longitude λ + 90°, 90° ahead of **û**.
2. **t̂** points 90° west of the Sun, to longitude λ − 90°: **t̂** = (cos(λ − 90°), sin(λ − 90°)) = (sin λ, −cos λ). That is exactly the reverse of (−sin λ, cos λ), so d**û**/dt = −λ̇ **t̂**.
3. The position is −r **û**. By the product rule its rate of change is −ṙ **û** − r d**û**/dt = −ṙ **û** − r (−λ̇ **t̂**):

<!-- -->

1. **û** = (cos λ, sin λ)。按链式法则，d**û**/dt = λ̇ (−sin λ, cos λ)。箭头 (−sin λ, cos λ) = (cos(λ + 90°), sin(λ + 90°)) 长度为 1，指向黄经 λ + 90°，即 **û** 前方 90°。
2. **t̂** 指向太阳以西 90°，即黄经 λ − 90°：**t̂** = (cos(λ − 90°), sin(λ − 90°)) = (sin λ, −cos λ)。它正好是 (−sin λ, cos λ) 的反向，所以 d**û**/dt = −λ̇ **t̂**。
3. 位置是 −r **û**。按乘积求导法则，它的变化率是 −ṙ **û** − r d**û**/dt = −ṙ **û** − r (−λ̇ **t̂**)：

`v_rel = −ṙ û + r λ̇ t̂`

The first term points along the Sun line (the Earth approaching or receding); the second points toward the apex. So **the component of the Earth's velocity relative to the Sun toward the apex is exactly r λ̇**: distance times the Sun's angular rate. Only the definition of velocity, the rate of change of position, has been used; this holds on any path in the plane.

第一项沿日地连线（地球靠近或远离）；第二项指向向点。所以**地球相对太阳的速度朝向向点的分量恰好是 r λ̇**：距离乘以太阳的角速度。这里只用了速度的定义，即位置的变化率；它在平面内的任何路径上都成立。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/7-2-velocity-components.svg" width="720" alt="The Earth's velocity split along the Sun line and toward the apex"></p>

**Figure 5.2.** On any path in a plane (here a strongly exaggerated example), the velocity relative to the Sun splits into a part along the Sun line and a part toward the apex. The second is always r λ̇: distance times the Sun's angular rate. The example path is only for illustration.<br>
**图 5.2** 在平面内的任意路径上（这里是一个大幅夸张的例子），相对太阳的速度分成沿日地连线的部分和朝向向点的部分。后者总是 r λ̇：距离乘以太阳的角速度。示例路径只用于说明。

### 5.3 From the loop to that velocity · 从小圈到这个速度

The loop gives the changing part of the Earth's velocity among the stars (section 5.1); the identity of section 6.1 needs the velocity relative to the Sun. Three things connect them, and none can be read from the loop:

小圈给出地球在恒星之间的速度的变化部分（第 5.1 节）；第 6.1 节的恒等式需要的是相对太阳的速度。连接两者要三件事，没有一件能从小圈读出：

- *The Sun.* The velocity relative to the Sun is **v** − **v**☉, where **v**☉ is the Sun's own velocity among the stars. Section 4.4 left open whether the Sun moves among the stars (picture 3). If **v**☉ changed during the year, part of each loop would follow that change instead of the Earth.
- *The direction and the length.* Section 5.1 found the changing part to be an arrow of steady length close to **t̂**; how close, the readings resolve only to a few degrees.
- *The closing.* After one sidereal year the Sun is back among the same stars (section 3.2), so the direction from the Sun to the Earth is back where it started. If the distance r is also back, the net change of the Earth's position relative to the Sun over the year is zero, and so is its average velocity relative to the Sun, which is that net change divided by the time.

- *太阳。* 相对太阳的速度是 **v** − **v**☉，**v**☉ 是太阳自己在恒星之间的速度。第 4.4 节没有定下太阳是否在恒星之间运动（图像 3）。如果 **v**☉ 在一年中有变化，每个小圈就会有一部分跟随它，而不是跟随地球。
- *方向与长度。* 第 5.1 节发现变化部分是一支长度不变、接近 **t̂** 的箭头；接近到什么程度，读数只能分辨到几度。
- *闭合。* 过一个恒星年，太阳回到同一批恒星旁（第 3.2 节），所以从太阳到地球的方向回到了出发时的方向。如果距离 r 也回到原值，地球相对太阳的位置在这一年里的净变化为零，相对太阳的平均速度（即净变化除以时间）也为零。

If all three held exactly, the velocity relative to the Sun would be K **t̂** plus a constant arrow, and the closing fixes the constant: the year's average of K **t̂** is K⟨t̂⟩, where ⟨t̂⟩ is the year's average of **t̂**, so the constant is −K⟨t̂⟩ and the average of the whole is zero:

如果三件事都精确成立，相对太阳的速度就是 K **t̂** 加一支不变的箭头，而闭合定出这支箭头：K **t̂** 的一年平均是 K⟨t̂⟩（⟨t̂⟩ 是 **t̂** 的一年平均），所以这支箭头是 −K⟨t̂⟩，整体的平均为零：

`v_rel = K (t̂ − ⟨t̂⟩)`

Drawn from one fixed point, this arrow's tip moves on a circle of radius K whose centre is the point −K⟨t̂⟩. The curve traced by the tip of a velocity arrow is called the **hodograph**; K is the radius of this one, the length of the arrow's turning part. K is not the Earth's speed relative to the Sun: that speed is the length of the whole arrow, which changes through the year as the arrow turns about the offset centre.

把这支箭头画在一个固定起点上，箭头尖沿一个半径为 K、圆心在 −K⟨t̂⟩ 的圆移动。速度箭头尖画出的曲线叫**速端曲线（hodograph）**；K 是这条曲线的半径，即箭头中转动部分的长度。K 不是地球相对太阳的速率：速率是整支箭头的长度，箭头绕偏离原点的圆心转动时，它在一年中会变化。

**Why it cannot be taken as exact.** The exact form fixes the shape of the orbit, in two steps. Write r for the Earth–Sun distance.

**为什么不能当作精确成立。** 精确的形式会定死轨道的形状，分两步。记 r 为日地距离。

1. *Equal areas.* A unit vector keeps length 1, so it can change only at right angles to itself: from **t̂** · **t̂** = 1 at all times, the product rule gives 2 **t̂** · d**t̂**/dt = 0. **t̂** lies in the plane, perpendicular to the Sun line, so the only direction in the plane at right angles to it is the Sun line itself: as **t̂** turns, it changes only along the Sun line. ⟨t̂⟩ is fixed, so the acceleration, K d**t̂**/dt, points along the Sun line. Now the area. In a short time dt the line from the Sun to the Earth turns by λ̇ dt and sweeps a thin triangle with two sides r and the angle λ̇ dt between them, of area ½ r × r λ̇ dt; so area is swept at the rate ½ r²λ̇. With the Earth's position (X, Y) relative to the Sun, its velocity (V<sub>x</sub>, V<sub>y</sub>) and its acceleration (A<sub>x</sub>, A<sub>y</sub>), r²λ̇ = X V<sub>y</sub> − Y V<sub>x</sub> (put in X = −r cos λ, Y = −r sin λ and the velocity of section 5.2 to check). By the product rule, X V<sub>y</sub> changes at the rate V<sub>x</sub> V<sub>y</sub> + X A<sub>y</sub> and Y V<sub>x</sub> at the rate V<sub>y</sub> V<sub>x</sub> + Y A<sub>x</sub>; the difference is (V<sub>x</sub> V<sub>y</sub> + X A<sub>y</sub>) − (V<sub>y</sub> V<sub>x</sub> + Y A<sub>x</sub>) = X A<sub>y</sub> − Y A<sub>x</sub>, since V<sub>x</sub> V<sub>y</sub> and V<sub>y</sub> V<sub>x</sub> are the same product and cancel. This is zero when the acceleration is parallel to (X, Y), that is, along the Sun line. So r²λ̇ is a constant, h: the line to the Sun sweeps equal areas in equal times.
2. *The shape.* By section 5.2 the component toward the apex is r λ̇ = r²λ̇ / r = h / r. The exact form's component toward the apex is its scalar product with **t̂**: K(**t̂** − ⟨t̂⟩) · **t̂** = K(**t̂** · **t̂** − ⟨t̂⟩ · **t̂**) = K(1 − ⟨t̂⟩ · **t̂**). So h / r = K(1 − ⟨t̂⟩ · **t̂**). ⟨t̂⟩ is a fixed arrow in the plane, of length s, pointing to some longitude φ, and **t̂** points to longitude λ − 90°, so their scalar product is s cos(λ − 90° − φ) = s cos(λ − λ₀), with the fixed longitude λ₀ = φ + 90°. Hence r = (h/K) / (1 − s cos(λ − λ₀)). For s < 1 this is an ellipse with the Sun at a focus (section 6.4 shows why).

<!-- -->

1. *面积相等。* 单位矢量的长度始终是 1，所以它只能朝与自己垂直的方向变化：由 **t̂** · **t̂** = 1 时时成立，按乘积求导法则得 2 **t̂** · d**t̂**/dt = 0。**t̂** 在平面内、垂直于日地连线，所以平面内与它垂直的方向只有日地连线本身：**t̂** 转动时，只沿日地连线变化。⟨t̂⟩ 固定不变，所以加速度 K d**t̂**/dt 沿日地连线。再看面积。在一小段时间 dt 内，从太阳到地球的连线转过 λ̇ dt，扫过一个细长三角形，两边长 r、夹角 λ̇ dt，面积 ½ r × r λ̇ dt；所以扫过面积的速率是 ½ r²λ̇。设地球相对太阳的位置为 (X, Y)、速度为 (V<sub>x</sub>, V<sub>y</sub>)、加速度为 (A<sub>x</sub>, A<sub>y</sub>)，则 r²λ̇ = X V<sub>y</sub> − Y V<sub>x</sub>（代入 X = −r cos λ、Y = −r sin λ 与第 5.2 节的速度即可验证）。按乘积求导法则，X V<sub>y</sub> 的变化率是 V<sub>x</sub> V<sub>y</sub> + X A<sub>y</sub>，Y V<sub>x</sub> 的变化率是 V<sub>y</sub> V<sub>x</sub> + Y A<sub>x</sub>；两者之差为 (V<sub>x</sub> V<sub>y</sub> + X A<sub>y</sub>) − (V<sub>y</sub> V<sub>x</sub> + Y A<sub>x</sub>) = X A<sub>y</sub> − Y A<sub>x</sub>，因为 V<sub>x</sub> V<sub>y</sub> 与 V<sub>y</sub> V<sub>x</sub> 是同一个乘积，相互抵消。加速度与 (X, Y) 平行、即沿日地连线时，它为零。所以 r²λ̇ 是一个常数，记为 h：到太阳的连线在相等的时间内扫过相等的面积。
2. *形状。* 按第 5.2 节，朝向向点的分量是 r λ̇ = r²λ̇ / r = h / r。精确形式朝向向点的分量是它与 **t̂** 的标量积：K(**t̂** − ⟨t̂⟩) · **t̂** = K(**t̂** · **t̂** − ⟨t̂⟩ · **t̂**) = K(1 − ⟨t̂⟩ · **t̂**)。所以 h / r = K(1 − ⟨t̂⟩ · **t̂**)。⟨t̂⟩ 是平面内一支固定的箭头，长 s，指向某个黄经 φ；**t̂** 指向黄经 λ − 90°；所以它们的标量积是 s cos(λ − 90° − φ) = s cos(λ − λ₀)，其中固定的黄经 λ₀ = φ + 90°。于是 r = (h/K) / (1 − s cos(λ − λ₀))。当 s < 1 时，这是太阳位于一个焦点的椭圆（第 6.4 节说明原因）。

These are Kepler's first and second laws of planetary motion; Hamilton showed in the 1840s that a planet pulled toward the Sun by a force falling off as the square of the distance has a circular hodograph. This chapter has established neither. So the exact form is not used. Instead the chapter uses it with a tolerance, as a named premise:

这就是开普勒的行星运动第一、第二定律；哈密顿（Hamilton）在 19 世纪 40 年代证明，受太阳吸引、引力随距离平方减弱的行星，速端曲线是一个圆。本章两者都没有确立。所以不用精确的形式，而是带容差地使用它，作为一条点名的前提：

> **Premise (the pattern).** At every moment the Earth's velocity relative to the Sun differs from K(**t̂** − ⟨t̂⟩) by at most **w = 0.1 km/s**, and the loop's size κc differs from K by at most w.
>
> **前提（样式）。** 在每个时刻，地球相对太阳的速度与 K(**t̂** − ⟨t̂⟩) 之差至多 **w = 0.1 km/s**；小圈的大小 κc 与 K 之差也至多 w。

It covers the three things above at once: a change of the Sun's own velocity, a departure of the arrow from **t̂** or from a steady length, and a path that does not close, each counts against the same 0.1 km/s. The second clause is there because κ was fitted as a steady circle (section 3.3): if the true arrow wobbles by up to w, the fitted size can differ from K by up to w. The value 0.1 km/s was chosen before the data, a third of a percent of the 29 km/s of section 4.5; Bradley's readings cannot test it, since κ's own interval is far wider (section 3.3).

这条前提一次涵盖上面三件事：太阳自身速度的变化、箭头偏离 **t̂** 或长度不稳、路径不闭合，都计入同一个 0.1 km/s。第二句是因为 κ 是按长度不变的圆拟合的（第 3.3 节）：如果真实的箭头有至多 w 的抖动，拟合出的大小与 K 也可能相差至多 w。0.1 km/s 是在看数据之前定的，是第 4.5 节 29 km/s 的三百分之一；布拉德雷的读数检验不了它，因为 κ 自己的区间宽得多（第 3.3 节）。

**What this step earns.** At right angles the tilt satisfies tan δ = v/c exactly (section 4.2), and for angles below 25″ tan δ and δ differ by less than one part in 10⁸, so κc in radians gives the loop's size as a speed. With κ between 14.95″ and 25.17″ (section 3.3) and the premise, K lies between κ<sub>lo</sub> c − w and κ<sub>hi</sub> c + w: (14.95″ / 206 265″) × 299 792 km/s − 0.1 = 21.73 − 0.10 = **21.63 km/s**, and (25.17″ / 206 265″) × 299 792 km/s + 0.1 = 36.58 + 0.10 = **36.68 km/s**.

**这一步挣得什么。** 垂直时，偏转精确满足 tan δ = v/c（第 4.2 节）；对小于 25″ 的角，tan δ 与 δ 相差不到 10⁸ 分之一，所以以弧度计的 κ 乘以 c，就把小圈的大小写成了速度。κ 在 14.95″ 与 25.17″ 之间（第 3.3 节），再加上这条前提，K 就介于 κ<sub>lo</sub> c − w 与 κ<sub>hi</sub> c + w 之间：(14.95″ ÷ 206 265″) × 299 792 km/s − 0.1 = 21.73 − 0.10 = **21.63 km/s**，(25.17″ ÷ 206 265″) × 299 792 km/s + 0.1 = 36.58 + 0.10 = **36.68 km/s**。

> **K, the radius of the Earth's hodograph relative to the Sun, lies between 21.63 and 36.68 km/s — or the pattern premise fails, or one of section 3.3's instrument conditions fails.**
>
> **K，即地球相对太阳的速端曲线的半径，介于 21.63 与 36.68 km/s 之间——或者样式前提不成立，或者第 3.3 节的某个仪器条件不成立。**

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/6-2-hodograph.svg" width="720" alt="The Earth's velocity on its orbit and the hodograph"></p>

**Figure 5.3.** Left: the Earth's velocity relative to the Sun through one year (drawn from an ephemeris's daily longitudes for 1900, for illustration only; not an input). Right: the same arrow drawn from one fixed point; its tip traces the hodograph. The exact form is the circle; the premise only requires the tip to stay inside a band of ±w, here drawn 30 times wider than it is.<br>
**图 5.3** 左：一年中地球相对太阳的速度（用一份历表 1900 年的逐日黄经画出，只作说明，不是输入）。右：把同一支箭头画在一个固定起点上，箭头尖画出速端曲线。精确的形式是那个圆；前提只要求箭头尖留在 ±w 的带内，图中带宽放大了 30 倍。

## 6. From the velocity to the distance · 从速度到距离

### 6.1 The identity · 恒等式

Take the component toward the apex on both sides: section 5.2 gives r λ̇ for the true velocity, and the premise of section 5.3 gives K(1 − ⟨t̂⟩ · **t̂**) (the scalar product worked out in step 2 there) plus a departure w(t) never larger than w:

两边都取朝向向点的分量：第 5.2 节给出真实速度的这一分量是 r λ̇；第 5.3 节的前提给出 K(1 − ⟨t̂⟩ · **t̂**)（标量积已在那里的第 2 步算出），再加一个绝对值不超过 w 的偏离 w(t)：

`r λ̇ = K (1 − ⟨t̂⟩ · t̂) + w(t)`

Integrate both sides over one sidereal year P. On the left, r λ̇ dt = r dλ, and over one year λ goes once around, so the left side is ∮ r dλ = 2π r̄_λ, where **r̄_λ is the distance averaged over the Sun's longitude**: the average of r taken at equal steps of λ, not of time. On the right, write w̄ for the average of w(t) over the year, so its integral is P w̄; and the time integral of **t̂** over the year is P⟨t̂⟩ by the definition of the average, so ∫ K(1 − ⟨t̂⟩ · **t̂**) dt = K(P − ⟨t̂⟩ · P⟨t̂⟩). Writing s for the length of ⟨t̂⟩, ⟨t̂⟩ · ⟨t̂⟩ = s², so the right side is KP(1 − s²) + P w̄. Setting 2π r̄_λ equal to it and dividing by 2π,

两边在一个恒星年 P 上积分。左边 r λ̇ dt = r dλ，一年中 λ 走一整圈，所以左边是 ∮ r dλ = 2π r̄_λ，其中 **r̄_λ 是按太阳黄经平均的距离**：按 λ 的等间隔取 r 的平均，而不是按时间。右边，记 w̄ 为 w(t) 的一年平均，它的积分就是 P w̄；**t̂** 在一年中的时间积分按平均的定义是 P⟨t̂⟩，所以 ∫ K(1 − ⟨t̂⟩ · **t̂**) dt = K(P − ⟨t̂⟩ · P⟨t̂⟩)。记 s 为 ⟨t̂⟩ 的长度，则 ⟨t̂⟩ · ⟨t̂⟩ = s²，右边是 KP(1 − s²) + P w̄。令 2π r̄_λ 等于它并除以 2π，

`r̄_λ = (P / 2π) · [ K (1 − s²) + w̄ ]`, with · 其中 `|w̄| ≤ w`

No shape of the orbit has been assumed. If the Sun moved at an even pace (s = 0) and the premise held exactly (w̄ = 0), this would be r = KP / 2π, the radius of a circle of circumference KP. The factor (1 − s²) carries the uneven pace, and w̄ the tolerance.

这里没有假定轨道的任何形状。如果太阳走得均匀（s = 0）、前提精确成立（w̄ = 0），这就是 r = KP / 2π，即周长为 KP 的圆的半径。因子 (1 − s²) 反映走得不均匀，w̄ 反映容差。

### 6.2 How large can s be? · s 能有多大？

s is the length of the year's average of a unit vector that turns once in a year. If the Sun moved at an even pace, **t̂** would spend equal time pointing every way and the average would be zero. The unevenness makes it linger on one side. How much? Write the time average as an average over longitude: ⟨t̂⟩ = (1/P) ∮ **t̂** f dλ, where f = dt/dλ is the time the Sun takes per unit of longitude, between f<sub>min</sub> = 1/(fastest daily motion) and f<sub>max</sub> = 1/(slowest). Project ⟨t̂⟩ on any direction; the projection of **t̂** is cos(λ − φ) for some angle φ. Because ∮ cos(λ − φ) dλ = 0, we may subtract f<sub>min</sub> inside the integral:

s 是一个一年转一圈的单位矢量的一年平均的长度。如果太阳走得均匀，**t̂** 指向各个方向的时间相等，平均为零。不均匀使它在某一侧停留得久一些。久多少？把时间平均写成对黄经的平均：⟨t̂⟩ = (1/P) ∮ **t̂** f dλ，其中 f = dt/dλ 是太阳走过单位黄经所用的时间，介于 f<sub>min</sub> = 1/(最快的每日移动) 与 f<sub>max</sub> = 1/(最慢的) 之间。把 ⟨t̂⟩ 投影到任一方向；**t̂** 的投影是 cos(λ − φ)，φ 是某个角度。由于 ∮ cos(λ − φ) dλ = 0，可以在积分中减去 f<sub>min</sub>：

`∮ cos(λ − φ) f dλ = ∮ cos(λ − φ) (f − f_min) dλ ≤ (f_max − f_min) × 2`

The bound comes from keeping only the part of the circle where the cosine is positive. In detail: f − f<sub>min</sub> is never negative and never more than f<sub>max</sub> − f<sub>min</sub>. Where cos(λ − φ) < 0, the integrand is ≤ 0, so leaving that part out can only make the integral larger. Where cos(λ − φ) > 0, the integrand is at most (f<sub>max</sub> − f<sub>min</sub>) cos(λ − φ). That half circle runs from λ − φ = −π/2 to π/2, and the integral of cos over it is sin(π/2) − sin(−π/2) = 2. Also P = ∮ f dλ ≥ 2π f<sub>min</sub>. Dividing gives a bound on the projection of ⟨t̂⟩ on any direction. Choose φ along ⟨t̂⟩ itself: then the projection is the full length s, so the same bound holds for s:

这个界来自只保留余弦为正的那半圈。具体地说：f − f<sub>min</sub> 从不为负，也从不超过 f<sub>max</sub> − f<sub>min</sub>。在 cos(λ − φ) < 0 的地方，被积函数 ≤ 0，去掉这一部分只会让积分变大。在 cos(λ − φ) > 0 的地方，被积函数至多为 (f<sub>max</sub> − f<sub>min</sub>) cos(λ − φ)。这半圈从 λ − φ = −π/2 到 π/2，cos 在其上的积分是 sin(π/2) − sin(−π/2) = 2。另外 P = ∮ f dλ ≥ 2π f<sub>min</sub>。相除，就得到 ⟨t̂⟩ 在任一方向上投影的上界。把 φ 取在 ⟨t̂⟩ 自己的方向上，投影就是它的全长 s，所以同一个界对 s 成立：

`s ≤ 2 (f_max − f_min) / (2π f_min) = (ρ − 1) / π`

Here ρ is the ratio of the Sun's fastest to slowest daily motion (section 3.2). f is the inverse of the daily motion, so f<sub>max</sub> / f<sub>min</sub> = ρ, and 2 (f<sub>max</sub> − f<sub>min</sub>) / (2π f<sub>min</sub>) = (f<sub>max</sub> / f<sub>min</sub> − 1) / π = (ρ − 1) / π. Section 3.2 measured ρ = 1.069 from the LASCO frames, so s ≤ (1.069 − 1) / π = 0.069 / 3.1416 = 0.022 and s² ≤ 0.022² = 0.0005. The calculation uses the safe end, ρ below 1.122 (section 3.2, including the half-year term that one year of SOHO data cannot separate from SOHO's own orbit), plus 0.1 because ρ was measured in 2020 and the distance is wanted in the 1730s (section 6.3). Then s ≤ (1.122 + 0.1 − 1) / π = 0.222 / 3.1416 = 0.0707 and s² ≤ 0.0707² = 0.005: the uneven pace changes the distance by at most half a percent.

这里 ρ 是太阳每日移动最快与最慢之比（第 3.2 节）。f 是每日移动的倒数，所以 f<sub>max</sub> ÷ f<sub>min</sub> = ρ，而 2 (f<sub>max</sub> − f<sub>min</sub>) / (2π f<sub>min</sub>) = (f<sub>max</sub> / f<sub>min</sub> − 1) / π = (ρ − 1) / π。第 3.2 节由 LASCO 帧测得 ρ = 1.069，所以 s ≤ (1.069 − 1) ÷ π = 0.069 ÷ 3.1416 = 0.022，s² ≤ 0.022² = 0.0005。计算中取稳妥的一端：ρ 低于 1.122（第 3.2 节，含一年的 SOHO 数据无法与 SOHO 自身轨道分开的半年项），再加 0.1，因为 ρ 是在 2020 年测的，而要的是 18 世纪 30 年代的距离（第 6.3 节）。这时 s ≤ (1.122 + 0.1 − 1) ÷ π = 0.222 ÷ 3.1416 = 0.0707，s² ≤ 0.0707² = 0.005：走得不均匀对距离的影响至多百分之零点五。

### 6.3 The result · 结果

Three conditions remain before the numbers go in. First, section 5.2 needs the motion to lie in one plane. Section 3.2 found the Sun's path to be a great circle to within 0.04°, apart from a half-year wobble of 255″ that one year of SOHO data cannot tell from SOHO's own orbit. Even if all of that were the Earth leaving the plane, the departure is at most 0.04° + 255″ = 0.04° + 0.071° = 0.111°, below 0.2°, and it changes the distance by less than one part in 10⁵ (1 − cos 0.2° = 6 × 10⁻⁶): the speed toward the apex is r λ̇ times the cosine of that small angle. Second, if the star frame itself turned slowly, by up to Ω = 1″ per year, both the year and the Sun's measured angular rate would be off by about a part in a million (the Sun moves 360° × 3600″ per degree = 1 296 000″ in a year, and 1″ / 1 296 000″ = 8 × 10⁻⁷); P is widened accordingly. Third, the inputs come from two epochs: κ from Bradley's readings of the 1730s, P and ρ from the LASCO frames of 2020. One epoch's data cannot test whether the year and ρ were the same then, so P is widened by 0.05 day and ρ by 0.1, and the statement names the alternative. Bradley's own readings give a partial test: the period fitted freely to them, 365.28 ± 0.05 days (section 3.3), lies inside the widened interval for P.

代入数字之前还有三个条件。第一，第 5.2 节要求运动在一个平面内。第 3.2 节发现太阳的路径在 0.04° 以内是一个大圆，只有一个 255″ 的半年摆动，一年的 SOHO 数据无法把它与 SOHO 自身的轨道分开。即使这些全都是地球离开了平面，偏离至多为 0.04° + 255″ = 0.04° + 0.071° = 0.111°，小于 0.2°，对距离的影响小于 10⁵ 分之一（1 − cos 0.2° = 6 × 10⁻⁶）：朝向向点的速度是 r λ̇ 乘以这个小角的余弦。第二，如果恒星参考架本身缓慢转动，每年至多 Ω = 1″，年的长度与测得的太阳角速度都会偏差百万分之一量级（太阳一年走 360° × 每度 3600″ = 1 296 000″，而 1″ ÷ 1 296 000″ = 8 × 10⁻⁷）；P 相应放宽。第三，输入来自两个时代：κ 来自布拉德雷 18 世纪 30 年代的读数，P 与 ρ 来自 2020 年的 LASCO 帧。一个时代的数据检验不了那时的年与 ρ 是否相同，所以 P 放宽 0.05 天，ρ 加 0.1，陈述中点名这一选项。布拉德雷自己的读数给出部分检验：从读数中自由拟合出的周期 365.28 ± 0.05 天（第 3.3 节），落在放宽后的 P 区间之内。

Now put the least favourable values into the identity of section 6.1. For the lower end: the smallest K, 21.63 km/s (section 5.3); the largest s, so 1 − s² ≥ 1 − 0.0707² = 0.995 (section 6.2); the shortest P, 364.78 − 0.05 = 364.73 days = 31 512 672 s (section 3.2, widened); and w̄ = −0.1 km/s. So r̄_λ = (31 512 672 s / 2π) × (21.63 × 0.995 − 0.1) km/s = 5 015 398 s × 21.42 km/s = 107.4 million km. For the upper end: the largest K, 36.68 km/s; s = 0 (s enters as 1 − s², so any s > 0 only lowers the result); the longest P, 365.89 + 0.05 = 365.94 days = 31 617 216 s; and w̄ = +0.1 km/s. So r̄_λ = (31 617 216 s / 2π) × (36.68 + 0.1) km/s = 5 032 036 s × 36.78 km/s = 185.1 million km. (The frame's rotation changes these by less than 0.001 %.)

现在把最不利的值代入第 6.1 节的恒等式。下端：最小的 K，21.63 km/s（第 5.3 节）；最大的 s，所以 1 − s² ≥ 1 − 0.0707² = 0.995（第 6.2 节）；最短的 P，364.78 − 0.05 = 364.73 天 = 31 512 672 秒（第 3.2 节，已放宽）；w̄ = −0.1 km/s。所以 r̄_λ = (31 512 672 秒 ÷ 2π) × (21.63 × 0.995 − 0.1) km/s = 5 015 398 秒 × 21.42 km/s = 1.074 亿千米。上端：最大的 K，36.68 km/s；s = 0（s 以 1 − s² 的形式进入，任何 s > 0 只会让结果变小）；最长的 P，365.89 + 0.05 = 365.94 天 = 31 617 216 秒；w̄ = +0.1 km/s。所以 r̄_λ = (31 617 216 秒 ÷ 2π) × (36.68 + 0.1) km/s = 5 032 036 秒 × 36.78 km/s = 1.851 亿千米。（参考架的转动对它们的影响小于 0.001 %。）

> **In the 1730s, the Earth–Sun distance averaged over the Sun's longitude lay between 107.4 and 185.1 million km — or the Earth's velocity relative to the Sun departed from the pattern by more than 0.1 km/s, or the star frame rotated by more than 1″ per year, or the year changed by more than 0.05 day or ρ (the ratio of the Sun's fastest to slowest daily motion among the stars) by more than 0.1 between the 1730s and 2020, or one of the instrument conditions of sections 3.2 and 3.3 failed (Bradley's sector scale or steadiness, the LASCO geometry or pointing).**
>
> **18 世纪 30 年代，按太阳黄经平均的日地距离介于 1.074 亿与 1.851 亿千米之间——或者地球相对太阳的速度偏离样式超过 0.1 km/s，或者恒星参考架每年转动超过 1″，或者从 18 世纪 30 年代到 2020 年，年的长度变化超过 0.05 天或 ρ（太阳在恒星间每日移动最快与最慢之比）变化超过 0.1，或者第 3.2、3.3 节的某个仪器条件不成立（布拉德雷扇形仪的尺度或稳定，LASCO 的成像几何或指向）。**

This is the chapter's certain entry `z11.sun_distance`. Its inputs are our own measurements of sections 3.2 and 3.3, the test of section 4.4, the laboratory law of the speed of light, and mathematics, each taken at its safe end; every condition it cannot check is one of its alternatives. For comparison only, not an input: today's astronomical unit and orbital eccentricity imply 149.58 million km for this average (a √(1 − e²) = 149.598 × √(1 − 0.0167²) = 149.598 × 0.99986 = 149.577 million km, section 6.4 says why this is the right comparison), inside the interval.

这是本章的确定条目 `z11.sun_distance`。它的输入是第 3.2、3.3 节我们自己的测量、第 4.4 节的检验、光速的实验室定律与数学，每一项都取在稳妥的一端；凡是它无法核对的条件，都是它的一个选项。仅作对照，不是输入：由今天的天文单位与轨道偏心率推出的这一平均值是 1.4958 亿千米（a √(1 − e²) = 1.49598 × √(1 − 0.0167²) = 1.49598 × 0.99986 = 1.49577 亿千米，第 6.4 节说明为什么该拿它对照），在区间之内。

<details><summary><b>Process note · 过程注</b></summary>

By the rule of section 2.1 of the README, a comparison value outside the interval would demote the statement. The first version of this chapter, built from the twentieth-century aberration programmes (now section 8.4), the IERS year and an ephemeris, gave 148.0–151.5 million km around 1900, also inside.

按 README 第 2.1 节的规则，对照值若落在区间之外，这个陈述就会降级。本章第一版由二十世纪的光行差观测项目（现在的第 8.4 节）、IERS 的年与历表得到 1900 年前后 1.480–1.515 亿千米，也在区间之内。

</details>

### 6.4 What the average is, and what it is not · 这个平均是什么，不是什么

The identity gives the distance averaged over longitude, not the astronomical unit. If the orbit is an ellipse (which we have not shown), this average equals the ellipse's **semi-minor axis** b. To see it, write the ellipse as r = p / (1 + e cos(λ − λ₀)), with 0 ≤ e < 1, where λ₀ is the longitude of the nearest point and e, the **eccentricity**, says how far the ellipse is from a circle (0 is a circle). First, why this is an ellipse with the Sun at a focus. Put the Sun at the origin, turn the axes so that λ₀ = 0, and write x = r cos λ, y = r sin λ. Multiplying out, r + e r cos λ = p, so r = p − e x. Squaring, x² + y² = p² − 2pe x + e²x², that is (1 − e²) x² + 2pe x + y² = p². Write a = p / (1 − e²), so that 2pe = 2(1 − e²) ae. Completing the square, (1 − e²)(x + ae)² + y² = p² + (1 − e²) a²e² = (1 − e²) a² [(1 − e²) + e²] = (1 − e²) a². Dividing by (1 − e²) a²: (x + ae)² / a² + y² / b² = 1, with b² = (1 − e²) a². This is an ellipse centred at (−ae, 0), with **semi-major axis** a (half the long axis) and semi-minor axis b = a √(1 − e²). For an ellipse, the distance from the centre to each focus is √(a² − b²) = √(a²e²) = ae, so the Sun, at the origin, sits at a focus. As a check, the nearest distance is p/(1 + e) and the farthest p/(1 − e), and p/(1 + e) + p/(1 − e) = p[(1 − e) + (1 + e)] / (1 − e²) = 2p / (1 − e²) = 2a, the long axis; so p = a(1 − e²). Now the average: ∮ dλ / (1 + e cos λ) = 2π / √(1 − e²), a standard integral, quoted here (the shift λ₀ does not change an integral over a full turn). So r̄_λ = (1/2π) ∮ r dλ = p / √(1 − e²) = a(1 − e²) / √(1 − e²) = a √(1 − e²) = b.

恒等式给出的是按黄经平均的距离，不是天文单位。如果轨道是椭圆（我们并没有证明），这个平均就等于椭圆的**半短轴** b。验证：把椭圆写成 r = p / (1 + e cos(λ − λ₀))，0 ≤ e < 1，λ₀ 是最近点的黄经，e 是**偏心率**，表示椭圆偏离圆的程度（0 就是圆）。先说明为什么这是太阳位于一个焦点的椭圆。把太阳放在原点，转动坐标轴使 λ₀ = 0，记 x = r cos λ，y = r sin λ。乘开得 r + e r cos λ = p，所以 r = p − e x。两边平方，x² + y² = p² − 2pe x + e²x²，即 (1 − e²) x² + 2pe x + y² = p²。记 a = p / (1 − e²)，则 2pe = 2(1 − e²) ae。配方：(1 − e²)(x + ae)² + y² = p² + (1 − e²) a²e² = (1 − e²) a² [(1 − e²) + e²] = (1 − e²) a²。两边除以 (1 − e²) a²：(x + ae)² / a² + y² / b² = 1，其中 b² = (1 − e²) a²。这是一个中心在 (−ae, 0) 的椭圆，**半长轴**为 a（长轴的一半），半短轴 b = a √(1 − e²)。椭圆中心到每个焦点的距离是 √(a² − b²) = √(a²e²) = ae，所以位于原点的太阳正在一个焦点上。核对一下：最近距离是 p/(1 + e)，最远是 p/(1 − e)，p/(1 + e) + p/(1 − e) = p[(1 − e) + (1 + e)] / (1 − e²) = 2p / (1 − e²) = 2a，正是长轴；所以 p = a(1 − e²)。再求平均：∮ dλ / (1 + e cos λ) = 2π / √(1 − e²)，这是一个标准积分，这里直接引用（整圈积分不受平移 λ₀ 影响）。所以 r̄_λ = (1/2π) ∮ r dλ = p / √(1 − e²) = a(1 − e²) / √(1 − e²) = a √(1 − e²) = b。

The astronomical unit is (essentially) a. Getting from b to a needs the shape, so the astronomical unit stays outside what this chapter can make certain (`z11.au`, an inference frontier). *If* the orbit obeys Kepler's first two laws, step 2 of section 5.3 shows that r = (h/K) / (1 − s cos(λ − λ₀)), which is the ellipse above with p = h/K and e = s (λ₀ shifted by 180°). So e ≤ 0.071 (section 6.2) and a = b / √(1 − e²) ≤ 185.09 / √(1 − 0.071²) = 185.09 / 0.9975 = 185.56 million km (185.09 is the unrounded upper end of section 6.3), rounded outward to 185.6; and a ≥ b keeps the lower end at 107.4.

天文单位（基本上）就是 a。从 b 到 a 需要知道形状，所以天文单位留在本章能确定的范围之外（`z11.au`，推理边界）。*如果*轨道遵守开普勒第一、第二定律，第 5.3 节的第 2 步表明 r = (h/K) / (1 − s cos(λ − λ₀))，这就是上面的椭圆，其中 p = h/K、e = s（λ₀ 移动 180°）。所以 e ≤ 0.071（第 6.2 节），a = b / √(1 − e²) ≤ 1.8509 / √(1 − 0.071²) = 1.8509 / 0.9975 = 1.8556 亿千米（1.8509 亿千米是第 6.3 节未取整的上端），向外取整为 1.856 亿千米；a ≥ b 使下端仍为 1.074。

### 6.5 Where the width comes from · 宽度从哪里来

The interval is about ±27 % wide (half-width (185.1 − 107.4) / 2 = 38.9 million km, centre (185.1 + 107.4) / 2 = 146.3 million km, and 38.9 / 146.3 = 27 %), and almost all of it is κ. The distance is proportional to K = κc, so a share of κ becomes the same share of the distance, about 146.3 million km at the centre. Section 3.3's floor is the largest share: 4.80″ ÷ 20.05″ = 24 % of κ, and 24 % of 146.3 is ±35 million km. Its main term is the difference between the two halves of Bradley's readings, and most of that difference is the later half's own noise: 150 readings, mostly of three stars. Next comes κ's five standard deviations with the sector's scale, ±2.2 million km: 5 × 0.057″ = 0.285″, and 0.285″ ÷ 20.05″ = 1.42 %, plus the scale's 0.1 %, makes 1.52 %, and 1.52 % of 146.3 is 2.2. Then the tolerance w on the pattern, ±1.0 million km: it enters twice, once in K and once as w̄, so it moves each end by 2w × P/2π = 0.2 km/s × 5.02 million s = 1.0 million km. The year, widened for the epoch, moves the ends by −0.2 and +0.3 million km: each end of P lies 0.605 days from 365.335 days (365.335 − 364.73 = 365.94 − 365.335 = 0.605), 0.605 ÷ 365.335 = 0.17 %, and 0.17 % of 107.4 is 0.2, of 185.1 is 0.3. The uneven pace, also widened for the epoch, lowers the lower end by 0.5 million km: the factor 1 − s² ≥ 0.995 takes off up to 0.5 % of 107.4. The frame's rotation moves them by much less. So doing better needs, first, aberration readings whose systematic errors the data themselves can bound: a longer or denser series, or a rule for the halves that separates noise from systematics, fixed before the data are seen. That is a **measurement frontier**: what is missing is precision. After that, the pattern's shape, which needs gravity (the next chapter, Z12).

区间的宽度约为 ±27 %（半宽 (1.851 − 1.074) ÷ 2 = 0.3885 亿千米，中点 (1.851 + 1.074) ÷ 2 = 1.4625 亿千米，0.3885 ÷ 1.4625 = 27 %），几乎全部来自 κ。距离与 K = κc 成正比，所以 κ 中占多少比例，距离中也占同样的比例，而中点约为 1.463 亿千米。最大的一份是第 3.3 节的误差底限：4.80″ ÷ 20.05″ = κ 的 24 %，1.463 亿的 24 % 是 ±3 500 万千米。它的主要一项是布拉德雷读数前后两半之差，而这个差的大部分是后一半自己的噪声：150 个读数，主要来自三颗星。其次是 κ 的五个标准差与扇形仪的尺度，±220 万千米：5 × 0.057″ = 0.285″，0.285″ ÷ 20.05″ = 1.42 %，加上尺度的 0.1 % 得 1.52 %，1.463 亿的 1.52 % 是 220 万。然后是样式的容差 w，±100 万千米：它进入两次，一次在 K 中，一次作为 w̄，所以每端移动 2w × P/2π = 0.2 km/s × 502 万秒 = 100 万千米。按时代放宽后的年，使两端移动 −20 万与 +30 万千米：P 的每一端离 365.335 天 0.605 天（365.335 − 364.73 = 365.94 − 365.335 = 0.605），0.605 ÷ 365.335 = 0.17 %，1.074 亿的 0.17 % 是 20 万，1.851 亿的 0.17 % 是 30 万。同样按时代放宽的不均匀性，使下端降低 50 万千米：因子 1 − s² ≥ 0.995，至多去掉 1.074 亿的 0.5 %。参考架的转动影响小得多。所以要做得更好，首先需要系统误差能由数据本身界定的光行差读数：更长或更密的序列，或者在看数据之前定下能把噪声与系统误差分开的两半规则。这是一个**测量边界（measurement frontier）**：缺的是精度。其次才是样式的形状，那需要引力（下一章 Z12）。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/7-5-distance-own-data.svg" width="720" alt="The Earth-Sun distance interval from our own data and where its width comes from"></p>

**Figure 6.5.** Top: the certain interval for the longitude-averaged distance in the 1730s from Bradley's κ and LASCO's year and ρ, with the semi-major axis if Kepler's first two laws hold (dashed). Below it, for comparison only: the interval from the programmes around 1900 (section 8.4), the single number from κ = 20.05″ with s = 0 and w̄ = 0 in the identity of section 6.1, and today's value. Bottom: how far each input moves each end.<br>
**图 6.5** 上：由布拉德雷的 κ 与 LASCO 的年和 ρ 得到的 18 世纪 30 年代经度平均日地距离的确定区间；虚线是开普勒前两定律成立时的半长轴。其下仅作对照：由 1900 年前后的观测项目得到的区间（第 8.4 节）、在第 6.1 节的恒等式中用 κ = 20.05″ 并令 s = 0、w̄ = 0 得到的一个数，以及今天的值。下：每项输入把两端各推多远。

### 6.6 A second route: timing a pulsar · 第二条路线：给脉冲星计时

The interval of section 6.3 is wide because Bradley's later readings are weak. A route that does not use angles at all would test it. The millisecond pulsar J1730-2304 lies about 0.2° from the plane of the Earth's path (catalogue value, quoted) and has no companion. Its pulses come every 8.12 ms. In a year their arrival times swing by twice the light time of the Earth–Sun distance, which by section 6.3 is between 2 × 358 s and 2 × 617 s (107.4 million km / 299 792 km/s = 358 s; 185.1 million km / 299 792 km/s = 617 s): when the Earth is on the pulsar's side of the Sun, the pulses arrive early. So the swing is the width of the Earth's path along the pulsar's direction, in light-seconds. No aberration, no κ and no Bradley enter.

第 6.3 节的区间宽，是因为布拉德雷后期的读数弱。一条完全不用角度的路线可以检验它。毫秒脉冲星 J1730-2304 离地球路径的平面约 0.2°（星表值，引用），而且没有伴星。它的脉冲每 8.12 ms 一个。一年中到达时间摆动日地距离光行时的两倍，按第 6.3 节在 2 × 358 s 与 2 × 617 s 之间（1.074 亿千米 ÷ 299 792 km/s = 358 s；1.851 亿千米 ÷ 299 792 km/s = 617 s）：地球在太阳靠脉冲星的一侧时，脉冲早到。所以这个摆动就是地球路径沿脉冲星方向的宽度，以光秒计。光行差、κ 与布拉德雷都不进入。

The catch is counting. An arrival time says where in its 8 ms cycle a pulse arrived, not which pulse it was. Over twenty years there are about 20 × 3.156 × 10⁷ s / 0.00812 s = 8 × 10¹⁰ pulses. To know the swing to a second, every arrival time must be assigned the right pulse number, and that needs a model of the Earth's motion good to well under 8 ms (0.008 s × 299 792 km/s = 2 400 km of light travel) at every observation. We pre-registered such a model before fitting (README 2.7, 4.8). It has a yearly part of free shape, a monthly part (the Earth swings around its common centre with the Moon), slow terms, and other periods found in the data. It has no law of gravitation.

难处在于计数。一个到达时间只说明脉冲落在它 8 ms 周期的哪个位置，不说明它是第几个脉冲。二十年里大约有 20 × 3.156 × 10⁷ s ÷ 0.00812 s = 8 × 10¹⁰ 个脉冲。要把摆动知道到一秒，就要给每个到达时间配上正确的脉冲编号，而这需要一个在每次观测时都准到远小于 8 ms（光走 0.008 s × 299 792 km/s = 2 400 km）的地球运动模型。拟合之前，我们预注册了这样一个模型（README 2.7、4.8）。它有一个形状自由的周年部分、一个月部分（地球绕它与月球的共同中心摆动）、缓慢项，以及在数据中找到的其他周期。它不用引力定律。

It does not reach that accuracy. After the pre-registered fit the arrival times still miss by 2.6 ms rms and by up to 28 ms, about three and a half pulses (28 ms / 8.12 ms = 3.45); 14 % miss by more than a quarter pulse (8.12 ms / 4 = 2.03 ms). One 5σ clip would remove 2.3 % of them, above the 2 % the rules allow, so the fit stopped. Both entries are frontiers. The reason is now known, from the ephemeris used only for diagnosis: along the pulsar's direction, the Sun itself moves about the centre of the solar system by several light-seconds over these twenty years, pulled mainly by Jupiter and Saturn. The Earth's path also carries ripples of a few milliseconds, at periods near 400 and 220 days. A gravity-free model has to discover each of these terms from about 600 arrival times. Fed JPL's own noise-free Earth at the same times, with the same weights, the pre-registered model stops in the same way, so the stop is not in the data. After the stop we tried other settings, and they are reported, not used. They give a swing between 976.2 and 998.0 s, and none brings every arrival time within a quarter pulse.

它达不到这个精度。按预注册的方式拟合之后，到达时间的残差仍有 2.6 ms rms，最大 28 ms，约三个半脉冲（28 ms ÷ 8.12 ms = 3.45）；14 % 的残差超过四分之一脉冲（8.12 ms ÷ 4 = 2.03 ms）。做一次 5σ 剔除会删去其中 2.3 %，超过规则允许的 2 %，所以拟合停止。两个条目都是边界。原因现在知道了（由只用于诊断的历表得知）：沿脉冲星方向，太阳自己在这二十年里绕太阳系中心移动好几个光秒，主要是木星与土星的拉动。地球的路径上还有几毫秒的起伏，周期在 400 天与 220 天附近。一个不用引力的模型，要从大约 600 个到达时间里把这些项一项项找出来。把 JPL 自己的无噪声地球放在同样的时刻、用同样的权重喂给预注册的模型，它以同样的方式停止，所以停止不在数据。停止之后我们试了其他设置，结果只报告，不使用。它们给出的摆动在 976.2 与 998.0 s 之间，没有一种能让每个到达时间都落在四分之一脉冲以内。

The published timing solution, which uses a gravitational ephemeris of the solar system, puts every one of these arrival times within 0.11 pulse (69 µs rms). That ephemeris is not ours yet. We used it only to number the pulses at the start. So this route is open once the law of gravitation is earned (Z12), or with denser timing than these 30 arrival times a year.

已发表的计时解用的是太阳系的引力历表，它把这些到达时间每一个都放在 0.11 个脉冲以内（69 µs rms）。那个历表还不是我们的。我们只用它在开始时给脉冲编号。所以，等引力定律挣得之后（Z12），或者有比每年 30 个到达时间更密的计时，这条路线就会打开。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/7-7-0-pulsar-raw-data.svg" width="720" alt="One IPTA arrival-time line with its fields labelled, all 648 arrival times, and the timing-solution lines"></p>

**Figure 6.6-0.** Where the numbers of this section come from. A: one arrival time as written in the IPTA file, with each field marked used or not used, and the conversion of its date (MJD) into a clock time written out. B: all 648 arrival times in the ten files by telescope and receiver; the 35 near the yearly passage behind the Sun (pink) are dropped before any fit. C: the published timing solution; its position, spin and dispersion are used once, only to start counting pulses, and its parallax, planetary ephemeris and offsets are not used.<br>
**图 6.6-0** 本节数字从哪里来。A：IPTA 文件中一个到达时间的原文，每个字段标出用或不用，并写出把日期（MJD）换成时钟时刻的算式。B：十个文件中全部 648 个到达时间，按望远镜与接收机分行；每年从太阳背后经过前后的 35 个（粉）在任何拟合之前剔除。C：已发表的计时解；它的位置、自转与色散只用一次，作为数脉冲的起点，它的视差、行星历表与偏移不用。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/7-7-pulsar-frontier.svg" width="720" alt="Timing residuals of J1730-2304 under a gravity-free model, and the yearly swing under several model choices"></p>

**Figure 6.6.** Top: the arrival times of J1730-2304, 1994–2014, minus the pre-registered gravity-free model, against a quarter pulse (band) and half a pulse (dotted). Bottom: the yearly swing under the pre-registered setting and the settings tried after the stop (reported, not used).
**图 6.6** 上：J1730-2304 在 1994–2014 年的到达时间减去预注册的、不用引力的模型，与四分之一脉冲（带）和半个脉冲（虚线）对照。下：预注册设置以及停止之后所试各设置下的周年摆动（只报告，不使用）。

<!-- data: pulsar -->
**Data · 数据.** [`pulsar_residuals`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/pulsar_residuals/train) (613 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/pulsar_residuals.csv)): `mjd_tt`, `resid_ms`, `resid_pulse_periods`, `beyond_quarter_pulse`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. The rms of `resid_ms` is 2.6 ms and the largest |`resid_ms`| is 28 ms, 3.45 pulses (`resid_pulse_periods`).<br>`resid_ms` 的均方根是 2.6 ms，最大的 |`resid_ms`| 是 28 ms，即 3.45 个脉冲（`resid_pulse_periods`）。
2. The share of rows with `beyond_quarter_pulse` is 14 %. Count the rows beyond five times the rms: 2.3 %, above the 2 % the rules allow, which is why the fit stopped.<br>`beyond_quarter_pulse` 为真的行占 14 %。数一数超过五倍均方根的行：2.3 %，超过规则允许的 2 %，所以拟合停止。

*Explore · 探索*

- Compute a periodogram of `resid_ms` against `mjd_tt`. Is there power left near 400 or 220 days, the ripples a gravity-free model has to discover?<br>对 `resid_ms`（以 `mjd_tt` 为时间）算周期图。400 天或 220 天附近还有功率吗？那是不用引力的模型要自己找出的起伏。
- Plot `resid_ms` against time: are the large residuals at the ends of the span, or where timing is sparse?<br>画 `resid_ms` 对时间：大残差在时间跨度的两端，还是在计时稀疏的地方？

</details>
<!-- /data -->

## 7. What we now know, and what we do not · 我们现在知道什么，还不知道什么

**Established in this chapter, in order, each from the steps before it:**

**本章依次确立的，每一步都由它之前的步骤推出：**

| Step · 步骤 | What is certain · 确定的是什么 | Section · 章节 |
|---|---|---|
| The sky turns · 天空在转 | once in a sidereal day · 每个恒星日一圈 | 3.1 |
| The Sun among the stars · 太阳在恒星之间 | back to the same stars after 364.78–365.89 days; fastest to slowest daily motion ρ = 1.069, below 1.122 · 经过 364.78–365.89 天回到同一批恒星旁；每日移动最快与最慢之比 ρ = 1.069，低于 1.122 | 3.2 |
| The loops · 小圈 | every star near the zenith traces the same yearly loop, κ = 14.95–25.17″ · 天顶附近每颗星画出同样的周年小圈，κ = 14.95–25.17″ | 3.3 |
| What makes them · 小圈从哪里来 | the observer moves among the stars, its velocity 90° west of the Sun (−89.77° ± 0.44°); the changing viewpoint is excluded · 观测者在恒星之间运动，速度在太阳以西 90°（−89.77° ± 0.44°）；视点改变被排除 | 4.4 |
| The velocity · 速度 | the radius K of the Earth's hodograph relative to the Sun, 21.63–36.68 km/s, if the pattern holds to 0.1 km/s · 地球相对太阳的速端曲线半径 K = 21.63–36.68 km/s，前提是样式成立到 0.1 km/s 以内 | 5.3 |
| **The distance · 距离** | **in the 1730s, averaged over the Sun's longitude, 107.4–185.1 million km, as the disjunction of section 6.3 · 18 世纪 30 年代，按太阳黄经平均，1.074–1.851 亿千米，以第 6.3 节的析取式成立** | 6.3 |
| The orbit's distance ratio · 轨道的距离比 | over 2020, largest to smallest 1.031–1.0371 · 2020 年最大与最小之比 1.031–1.0371 | 9.4 |

Every step except the first three also carries the instrument conditions of the steps it rests on.

除前三步外，每一步都带着它所依据的各步的仪器条件。

**Not yet established, and what each needs:**

**尚未确立的，以及各自需要什么：**

- *The pattern to 0.1 km/s* (section 5.3). Exactly, it is Kepler's first two laws; excluding departures needs the law of gravitation (Z12) or a direct test of the hodograph's shape.
  *样式成立到 0.1 km/s 以内*（第 5.3 节）。精确成立时它就是开普勒第一、第二定律；排除偏离需要引力定律（Z12），或者对速端曲线形状的直接检验。
- *A star frame that rotates by less than 1″ per year* (section 6.3). Needs a frame tied to very distant objects, or gyroscopes; section 8.3 shows how modern astronomy does it and what it assumes.
  *恒星参考架每年转动小于 1″*（第 6.3 节）。需要系在极远天体上的参考架，或陀螺仪；第 8.3 节说明现代天文学怎样做到，以及它假定了什么。
- *The same year and ρ in the 1730s as in 2020* (section 6.3). Needs a second epoch measured the same way.
  *18 世纪 30 年代的年与 ρ 和 2020 年相同*（第 6.3 节）。需要用同样方法测量的第二个时代。
- *The astronomical unit* (section 6.4). Needs the orbit's shape; section 9 measures part of it without gravity, for 2020.
  *天文单位*（第 6.4 节）。需要轨道的形状；第 9 节不用引力测出了 2020 年形状的一部分。
- *A narrower distance* (section 6.5). Needs aberration readings whose systematic errors the data themselves bound.
  *更窄的距离*（第 6.5 节）。需要系统误差能由数据本身界定的光行差读数。
- *An angle-free distance from pulsar timing* (section 6.6). Needs a model of the Earth's motion good to a few hundred km at every observation: the law of gravitation (Z12) or denser timing.
  *由脉冲星计时得到的、不用角度的距离*（第 6.6 节）。需要一个在每次观测时都准到几百千米的地球运动模型：引力定律（Z12）或更密的计时。

## 8. Dialogue with research of the last five years · 与近五年研究的对话

Our theorem now meets current research. We chose three papers that touch exactly the places where this chapter's reasoning meets observations: the ephemeris behind our ρ, the aberration of the whole Solar System, and the reference frame of the sky. For each we first say what the paper does, then how we talk with it, and what the dialogue concludes. A dialogue can confirm, but it can also expose a premise, approach the same quantity by another road, or raise a question in either direction. Nothing certain in this chapter depends on these dialogues. Section 8.4 adds an older comparison, kept apart from them: the aberration programmes around 1900.

我们的定理现在与当前研究相遇。我们选了三篇论文，它们恰好触及本章推理与观测相遇的地方：我们的 ρ 背后的历表、整个太阳系的光行差，以及天空的参考架。对每一篇，我们先说明论文做了什么，再说明我们怎样与它对话，以及对话得出什么。对话可以是印证，也可以是揭示前提、从另一条路到达同一个量，或者双向地提出问题。本章确定的结论都不依赖这些对话。第 8.4 节另加一个较早的对照，与对话分开：1900 年前后的光行差观测项目。

The verdict of each dialogue is one of four, and the rule for choosing it was decided before the comparison was made, so that the outcome could not steer the verdict: **proved** (their claim follows from what we have made certain), **refuted** (it contradicts it), **extended** (neither, but we have reached part of it by our own route, or resolved a premise it rests on), or **beyond the frontier** (it rests on premises we have not established, which we name).

每次对话的判定是四种之一，选择的规则在比较之前就定好，使结果无法左右判定：**证明**（他们的结论由我们已经确定的东西推出）、**证伪**（与之矛盾）、**扩展**（两者都不是，但我们用自己的路线到达了其中一部分，或消解了它依赖的一条前提），或**在边界之外**（它依赖我们尚未确立的前提，我们把前提点名写出）。

### 8.1 How modern astronomy knows the Earth's orbit · 现代天文学怎样知道地球的轨道

**The paper.** Park, Folkner, Williams and Boggs (2021), *The JPL Planetary and Lunar Ephemerides DE440 and DE441*, The Astronomical Journal 161, 105. An **ephemeris** is a table of where the Sun, Moon and planets are at each moment. DE440 is the one most of the world uses now. It is built by computing the motions of the planets, the Moon and 343 asteroids under general relativity, and adjusting their starting positions and masses until the computed motions match the measurements: radio ranging to spacecraft orbiting Mercury, Venus, Mars, Jupiter and Saturn (the round-trip time of a radio signal, which with c gives a distance to metres), positions of those spacecraft measured against quasars (very distant galaxies, see section 8.2) by combining radio telescopes far apart, which measures angles very finely, laser ranging to reflectors on the Moon, and optical observations. The inner planets' orbits are tied to the quasar frame to about 0.2 milliarcsecond (0.0002″). DE441 is a companion fitted to the same data and extended over a longer time span.

**论文。** Park、Folkner、Williams 与 Boggs（2021），《JPL 行星与月球历表 DE440 和 DE441》，《天文学杂志》161, 105。**历表**（ephemeris）是太阳、月球与行星在每一时刻位置的表。DE440 是当今世界上用得最多的一份。它的做法是：在广义相对论下计算行星、月球与 343 颗小行星的运动，调整它们的初始位置与质量，直到算出的运动与测量相符；测量包括对环绕水星、金星、火星、木星与土星运行的航天器的无线电测距（无线电信号往返的时间，乘以 c 给出精确到米的距离）、把相距很远的射电望远镜组合起来、以类星体（极远的星系，见第 8.2 节）为参照精细测得的这些航天器的位置、对月面反射器的激光测距，以及光学观测。内行星轨道与类星体参考架的对准精度约为万分之二角秒（0.2 毫角秒）。DE441 是拟合同一组数据、时间跨度更长的配套版本。

**Newer versions, and the date of this comparison.** JPL issues a new DE when new data arrive or a mission needs one, and the number goes up. DE442 was integrated on 13 May 2024 and posted with NASA's SPICE files on 6 February 2025 ([its notes](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de442_tech-comments.txt)). It is an update of DE440, made mainly to improve the orbit of Uranus and its moons' centre of mass for a new ephemeris of those moons; it adds timings of stars hidden by Uranus, more radio ranging to Mars orbiters and four more years of ranging to Juno, and covers the same years as DE440, 1550–2650. It has no paper of its own: its notes refer to the DE440/DE441 paper above. When we checked (28 December 2026), Horizons still served DE441 and JPL's [export page](https://ssd.jpl.nasa.gov/planets/eph_export.html) still described DE440 and DE441 as the ephemerides for general use. Successive versions differ for the Earth's orbit by amounts far below our intervals, the narrowest of which is a few parts in a thousand wide; DE442's mass of the Sun (as GM☉), for example, differs from DE440's by 2 parts in 10¹³. So no comparison in this chapter changes. More versions will come, since every mission that ranges to a planet adds data; when Horizons moves to a newer one, the comparisons here can be redone with it and this paragraph updated.

**更新的版本与本对照的日期。** 有了新数据或某次任务需要时，JPL 就发布新的 DE，编号随之增加。DE442 于 2024 年 5 月 13 日积分完成，2025 年 2 月 6 日随 NASA 的 SPICE 文件发布（[说明文件](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/de442_tech-comments.txt)）。它是 DE440 的更新，主要为了给天王星卫星的新历表改进天王星及其卫星系统质心的轨道；它加入了天王星掩星的计时、更多对火星轨道器的无线电测距，以及多四年的对朱诺号的测距，覆盖年份与 DE440 相同，为 1550–2650 年。它没有单独的论文：说明文件引用的是上面的 DE440/DE441 论文。我们核查时（2026 年 12 月 28 日），Horizons 提供的仍是 DE441，JPL 的[发布说明页](https://ssd.jpl.nasa.gov/planets/eph_export.html)仍把 DE440 和 DE441 列为通用历表。相继版本之间地球轨道的差别远小于我们的区间（最窄的区间宽约千分之几）；例如 DE442 的太阳质量（以 GM☉ 计）与 DE440 只差 10¹³ 分之 2。所以本章的对照一个也不变。以后还会有新版本，因为每次对行星测距的任务都会增加数据；Horizons 换用更新的版本时，这里的对照可以用它重做，本段也会随之更新。

**How we talk with it.** *Exposing a premise of our own.* ρ, the ratio of the Sun's fastest to slowest daily motion, could be read from the Horizons service, which serves DE441; then one of our inputs would be the output of a gravitational fit. Section 3.2 measures ρ from the LASCO frames instead, 1.069, against DE441's 1.07, with no law of motion. *Comparison.* From DE441's daily distances and longitudes for 1900 we computed its longitude-averaged distance in exactly the sense of section 6: 149.577 million km, inside our 107.4–185.1. It equals the semi-minor axis implied by today's astronomical unit and eccentricity, as section 6.4 says it should for an ellipse. *A question.* DE441 knows the shape of the orbit because it assumes gravity. Could the shape be measured without it? That question became our exploration (section 9), where DE441 serves once more as the comparison.

**我们怎样与它对话。** *揭示我们自己的一条前提。* ρ（太阳每日移动最快与最慢之比）可以从 Horizons 服务读取，而它提供的是 DE441；那样我们的一个输入就是一次引力拟合的输出。第 3.2 节改由 LASCO 帧测得 ρ = 1.069（DE441 给出 1.07），不用任何运动定律。*对照。* 由 DE441 在 1900 年的每日距离与黄经，我们严格按第 6 节的意义算出它按黄经平均的距离：1.49577 亿千米，在我们的 1.074–1.851 亿千米之内。它等于由今天的天文单位与偏心率推出的半短轴，正如第 6.4 节所说的椭圆应有的那样。*一个问题。* DE441 知道轨道的形状，因为它假定了引力。不用引力能不能测出形状？这个问题成为我们的探索（第 9 节），DE441 在那里再次作为对照。

<details><summary><b>Process note · 过程注</b></summary>

In the first version ρ came from Horizons (DE441), so one input was the output of a gravitational fit; section 3.2 now measures it and that premise is gone. DE441's 149.577 million km is also inside the first version's 148.0–151.5.

第一版中 ρ 取自 Horizons（DE441），一个输入是引力拟合的输出；现在第 3.2 节自己测量它，这条前提已经去掉。DE441 的 1.49577 亿千米也在第一版的 1.480–1.515 亿千米之内。

</details>

**Verdict: extended.** Both of DE441's numbers we compared fall inside our intervals, and we reach them, at our precision, without the law of gravitation (apart from our ρ, whose small role we have just measured). DE441's own precision, millions of times better, rests on gravity and stays beyond this chapter's frontier. The verdict is modest: our intervals are so much wider than DE441's errors that agreement was expected, and the 2020 comparison doubles as a check of our own exploration (section 9).

**判定：扩展。** 我们比较的两个 DE441 数值都落在我们的区间之内，而我们在自己的精度上不用引力定律就到达了它们（除了我们的 ρ，它的作用很小，刚才已经量过）。DE441 自身高出几百万倍的精度依赖引力，留在本章的边界之外。这个判定分量不重：我们的区间比 DE441 的误差宽得多，相符在意料之中；而且 2020 年的对照同时也是对我们自己探索的检查（第 9 节）。

### 8.2 Aberration on the scale of the Galaxy · 银河尺度上的光行差

**The paper.** Gaia Collaboration, Klioner et al. (2021), *Gaia Early Data Release 3: Acceleration of the Solar System from Gaia astrometry*, Astronomy & Astrophysics 649, A9. The Gaia spacecraft measures the positions of more than a billion objects. Among them are about 1.6 million **quasars**, very distant galaxies with brilliant cores, so far away that their own motions across the sky should be undetectable. Yet in Gaia's data their positions drift, all together, in a pattern that converges on one point of the sky, at about 5.05 microarcseconds (0.000 005 05″) per year. The authors explain this as aberration again: the Solar System is moving around the centre of the Galaxy, so its velocity slowly changes direction, and the aberration of every distant source changes with it. From the drift they infer an acceleration of the Solar System of (2.32 ± 0.16) × 10⁻¹⁰ m/s², pointing close to the Galactic centre, in good agreement with what the Galaxy's gravity predicts.

**论文。** Gaia 合作组，Klioner 等（2021），《Gaia 早期第三次数据发布：由 Gaia 天体测量得到的太阳系加速度》，《天文学与天体物理》649, A9。Gaia 航天器测量了十亿以上天体的位置。其中约有 160 万个**类星体（quasar）**：核心极亮的遥远星系，远到它们自身在天空中的运动应当无法察觉。然而在 Gaia 的数据中，它们的位置一起漂移，汇聚向天空中的一点，每年约 5.05 微角秒（1 微角秒 = 百万分之一角秒 = 0.000 001″）。作者把这解释为又一种光行差：太阳系绕银河系中心运动，它的速度方向在缓慢改变，每个遥远源的光行差也随之改变。由这一漂移，他们推出太阳系的加速度为 (2.32 ± 0.16) × 10⁻¹⁰ m/s²，指向接近银心，与银河系引力的预期很好地相符。

**How we talk with it.** *A complementary method.* This is the law of section 4, applied to a velocity that turns once in about 200 million years instead of once a year. Section 5.1 said that the Sun's own velocity shifts every star by a constant amount that cannot be seen; the paper recounts that astronomers already noted this in the nineteenth century, and shows that what *can* be seen is the slow change of that shift. *Exposing premises.* Reading the drift as an acceleration requires that the quasars, on average, have no motion of their own across the sky: an assumption about the distant Universe, not an observation. Gaia's processing also takes the Earth's velocity from a planetary ephemeris (INPOP10e). *A question to us.* Our result is for the 1730s. Does the slowly changing velocity of the Solar System matter? From the 1730s to 2020 the velocity changes by 2.32 × 10⁻¹⁰ m/s² × 290 × 3.156 × 10⁷ s = 2.1 m/s, against a tolerance w of 100 m/s (section 5.3's w = 0.1 km/s); and over Bradley's twenty years the drift changes the aberration by 20 × 5.05 µas = 101 µas = 0.000 10″, far below the floor on κ, 4.80″. It does not matter. (Strictly, a slowly changing aberration is absorbed into the stars' catalogued motions and does not alter the yearly loop at all; these numbers are upper bounds.)

**我们怎样与它对话。** *方法互补。* 这是第 4 节的定律，只是用在一个两亿年才变化一圈、而不是一年变化一圈的速度上。第 5.1 节说，太阳自身的速度把每颗恒星移动一个看不出来的固定量；论文回顾说，十九世纪的天文学家就已经注意到这一点，并表明*能*看出来的，是这一移动的缓慢变化。*揭示前提。* 把漂移读成加速度，要求类星体平均而言没有自身在天空中的运动：这是关于遥远宇宙的一条假设，不是观测。Gaia 的处理还从一份行星历表（INPOP10e）中取地球的速度。*向我们提出的问题。* 我们的结果针对 18 世纪 30 年代。太阳系速度的缓慢变化有影响吗？从 18 世纪 30 年代到 2020 年，速度变化 2.32 × 10⁻¹⁰ m/s² × 290 × 3.156 × 10⁷ 秒 = 2.1 m/s，而容差 w 是 100 m/s（第 5.3 节的 w = 0.1 km/s）；在布拉德雷的二十年里，漂移使光行差变化 20 × 5.05 微角秒 = 101 微角秒 = 0.000 10″，远小于 κ 的误差底限 4.80″。没有影响。（严格说，缓慢变化的光行差会并入星表中恒星的自行，根本不改变周年小圈；这些数都是上界。）

<details><summary><b>Process note · 过程注</b></summary>

The first version's result said "around 1900", so we computed it for that version too: over Doolittle's 22 years the drift changes the aberration by 22 × 5.05 µas = 111 µas = 0.11 milliarcsecond, forty-five times below a tenth of that version's floor on κ (0.050″ / 10 = 0.005″ = 5 milliarcseconds, and 5 / 0.11 = 45); over 120 years the Solar System's velocity changes by 2.32 × 10⁻¹⁰ m/s² × 120 × 3.156 × 10⁷ s = 0.88 m/s. The present floor, 4.80″, is 4.80″ / 0.050″ = 96 times the first version's.

第一版的结果说"1900 年前后"，所以我们也按那一版算了：在 Doolittle 的 22 年里，漂移使光行差变化 22 × 5.05 微角秒 = 111 微角秒 = 0.11 毫角秒，比那一版 κ 误差底限的十分之一（0.050″ ÷ 10 = 0.005″ = 5 毫角秒）还小四十五倍（5 ÷ 0.11 = 45）；120 年里太阳系速度变化 2.32 × 10⁻¹⁰ m/s² × 120 × 3.156 × 10⁷ 秒 = 0.88 m/s。现在的底限 4.80″ 是第一版的 4.80″ ÷ 0.050″ = 96 倍。

</details>

**Verdict: beyond the frontier.** Their measurement is, in our terms, almost all mathematics, observation and the law of aberration; what separates it from certainty is one premise about the quasars and the trust placed in Gaia's processing.

**判定：在边界之外。** 按我们的说法，他们的测量几乎全部由数学、观测与光行差定律构成；把它与"确定"隔开的，是关于类星体的一条前提，以及对 Gaia 处理流程的信任。

### 8.3 What "the stars do not rotate" means · "恒星不转"是什么意思

**The paper.** Gaia Collaboration, Klioner et al. (2022), *Gaia Early Data Release 3: The celestial reference frame (Gaia-CRF3)*, Astronomy & Astrophysics 667, A148. A catalogue of positions can be turned as a whole, slowly and steadily, without changing any observation: the measurements fix the stars relative to each other, not relative to absolute space. Gaia fixes this freedom with its 1.6 million quasars, requiring that on average they do not rotate. After this, the remaining rotation is below 1 microarcsecond (0.000 001″) per year for the quasars; the bright stars, which Gaia measures in a different mode, turned out to rotate relative to the faint ones by up to 80 microarcseconds (0.000 08″) per year until corrected. That was found by Cantat-Gaudin and Brandt (2021), who compared the motions of bright and faint stars in the same regions of the sky, and of bright stars with their positions measured by the Hipparcos satellite 25 years earlier. The paper is explicit that the no-rotation of distant objects is an assumption: in Newton's terms it means no rotation relative to absolute space, and Gaia's observations cannot prove or disprove the deeper principle behind it.

**论文。** Gaia 合作组，Klioner 等（2022），《Gaia 早期第三次数据发布：天球参考架（Gaia-CRF3）》，《天文学与天体物理》667, A148。一份位置星表可以整体缓慢而均匀地转动，而不改变任何观测：测量确定的是恒星彼此之间的位置，而不是相对于绝对空间的位置。Gaia 用它的 160 万个类星体固定这一自由度，要求它们平均而言不转动。这样处理之后，类星体剩余的转动低于每年 1 微角秒（0.000 001″）；Gaia 用另一种模式测量的亮星，在改正之前相对暗星转动最多每年 80 微角秒。这是 Cantat-Gaudin 与 Brandt（2021）发现的：他们比较了同一天区中亮星与暗星的运动，以及亮星与 25 年前依巴谷（Hipparcos）卫星测得的位置。论文明确说明，遥远天体不转动是一条假设：按牛顿的说法，它指相对于绝对空间不转动，而 Gaia 的观测既不能证明也不能否定其背后更深的原理。

**How we talk with it.** *Comparison.* Our final statement keeps open the alternative that the star frame rotates faster than 1″ per year. The stars of the classical programmes are bright stars; even before that correction, Gaia's bright-star frame was tied to the quasars to 80 microarcseconds per year; we use this uncorrected figure because it is the larger, safer one, and it is still 1″ / 0.000 08″ = 12 500 times tighter than 1″ per year. *Exposing premises.* That tie rests on the same premise as section 8.2, the quasars as a whole being at rest, plus Gaia's calibration of bright stars. One more caution: Gaia's frame is today's; the programmes around 1900 used the star catalogues of their own time, whose rotation would have to be bounded on its own terms.

**我们怎样与它对话。** *对照。* 我们最后的陈述保留了恒星参考架每年转动快于 1″ 这一选项。经典观测项目用的是亮星；即使在那次改正之前，Gaia 的亮星参考架与类星体的联系也精确到每年 80 微角秒；我们用这个未改正的数，因为它更大、更稳妥，而它仍比每年 1″ 紧 1″ ÷ 0.000 08″ = 12 500 倍。*揭示前提。* 这一联系依赖与第 8.2 节相同的前提，即类星体整体静止，再加上 Gaia 对亮星的定标。还要提醒一点：Gaia 的参考架是今天的；1900 年前后的观测项目用的是当时的星表，其转动要另行界定。

**Verdict: beyond the frontier.** If we admitted that premise and Gaia's calibration, one alternative of our disjunction would be excluded with a huge margin. We do not admit them here.

**判定：在边界之外。** 如果我们接受那条前提与 Gaia 的定标，我们析取式中的一个选项就会以巨大的余量被排除。这里我们不接受它们。

### 8.4 An older comparison: the aberration programmes around 1900 · 一个较早的对照：1900 年前后的光行差观测项目

This is a comparison, not one of the dialogues above: it is older than five years, has no verdict and no ledger entry, and none of its numbers is an input.

这是一个对照，不是上面那样的对话：它早于近五年，没有判定，也没有账本条目，它的数字都不是输入。

**The measurements.** Around 1900 several observatories measured κ with great care, mostly with **zenith telescopes**: instruments that measure, night after night, the angles of stars passing nearly overhead, to follow small changes of the observatory's latitude. Aberration shows up in these angles as a yearly term. The programmes fitted the steady circle of section 5.3 (the classical **reduction**: each star's displacement is κ times a unit vector toward the apex, plus constants) and reported the best-fitting κ. C. L. Doolittle combined 22 series of observations made at the Sayre and Flower observatories between 1889 and 1911 (Astronomical Journal, 1912): **κ = 20.525″ with a probable error of 0.0043″**. Old papers quote the **probable error**: the true value lies within it with 50 % probability; for a normal distribution half the values lie within 0.6745 standard deviations, so the standard deviation σ is 1 / 0.6745 = 1.4826 times the probable error, and Doolittle's σ is 1.4826 × 0.0043″ = 0.0064″. Nine other determinations, as compiled by Böhme and Fricke (1965) and by Chandler (1903):

**测量。** 1900 年前后，几座天文台非常仔细地测量了 κ，大多用**天顶仪（zenith telescope）**：一种逐夜测量在天顶附近经过的恒星角度的仪器，用来跟踪天文台纬度的微小变化。光行差在这些角度中表现为一个周年项。观测项目拟合第 5.3 节那个长度不变的圆（经典的**归算（reduction）**：每颗星的位移等于 κ 乘以指向向点的单位矢量，再加常数），报告最佳拟合的 κ。C. L. Doolittle 合并了 1889 至 1911 年在塞尔天文台与弗劳尔天文台所做的 22 组观测（《天文学杂志》，1912）：**κ = 20.525″，概然误差 0.0043″**。老论文给出的是**概然误差（probable error）**：真值以 50 % 的概率落在其中；对正态分布，一半的值落在 0.6745 个标准差之内，所以标准差 σ 是概然误差的 1 ÷ 0.6745 = 1.4826 倍，Doolittle 的 σ 是 1.4826 × 0.0043″ = 0.0064″。另外九个测定值，取自 Böhme 与 Fricke（1965）以及 Chandler（1903）的汇编：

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

One is different in kind: Spencer Jones measured the **Doppler shift** of starlight, the small change of wavelength when a source and observer approach or recede; its yearly amplitude gives the Earth's speed, hence κ, without measuring any angle.

其中一项性质不同：Spencer Jones 测的是星光的**多普勒频移（Doppler shift）**，即光源与观测者相互接近或远离时波长的微小变化；它的周年振幅给出地球的速度，从而给出 κ，完全不量角度。

**How we talk with it.** *Comparison.* All ten values, 20.475″ to 20.528″, lie inside our 14.95″–25.17″ from Bradley's readings (section 3.3). *Exposing a premise.* The ten spread over 20.528 − 20.475 = 0.053″, eight times Doolittle's σ (0.053 / 0.0064 = 8.3), and each programme's own stated error is much smaller than that: Kulikov quoted ±0.0021″, yet his value and Morgan's differ by 20.512 − 20.479 = 0.033″. A stated error describes a programme's scatter, not the errors that shift all its measurements the same way (**systematic errors**: a temperature effect in the instrument, a slightly wrong model of refraction). Kulikov's value at five times its stated error (a probable error, so five times 1.4826 × 0.0021″ = 0.016″) is 20.496 to 20.528″, and today's value falls just outside it. Today's value comes from two numbers this chapter has not earned, quoted only to judge the old measurements: the astronomical unit a = 149 597 870.7 km and the eccentricity e = 0.0167. For an ellipse the identity of section 6.1 reads b = (P/2π) K (1 − e²) with b = a√(1 − e²) (sections 6.2 and 6.4: s = e), so K = 2πa / (P √(1 − e²)) and κ = K/c. In numbers, with today's sidereal year P = 365.25636 days = 31 558 150 s (cited): 2πa / P = 939 951 143 km / 31 558 150 s = 29.785 km/s; dividing by √(1 − 0.0167²) = 0.99986 gives K = 29.789 km/s; κ = 29.789 / 299 792 = 9.9365 × 10⁻⁵ radian, × 206 265″ = 20.4955″, just below 20.496. A floor taken from the spread between independent programmes covers it: the largest difference from Doolittle's value, 20.525 − 20.475 = 0.050″, gives κ = 20.525 ± (5 × 0.0064 + 0.050) = 20.443 to 20.607″. Section 3.3's floor, from the two halves of Bradley's own readings, plays the same role there. *A question.* With 20.443–20.607″ in place of Bradley's κ, the IERS year and ρ from an ephemeris, section 6.3's identity gives 148.0–151.5 million km around 1900 (`results/sun_distance.json`), 77.7 / 3.5 = 22 times narrower than ours. What it would take to earn that width from readings is the measurement frontier of section 6.5.

**我们怎样与它对话。** *对照。* 十个值 20.475″ 至 20.528″ 都落在我们由布拉德雷读数得到的 14.95″–25.17″ 之内（第 3.3 节）。*揭示前提。* 十个值分散 20.528 − 20.475 = 0.053″，是 Doolittle 的 σ 的八倍（0.053 ÷ 0.0064 = 8.3），而每个项目自报的误差都小得多：Kulikov 给出 ±0.0021″，他的值与 Morgan 的却相差 20.512 − 20.479 = 0.033″。自报误差描述的是一个项目的散布，不包括让它的所有测量朝同一方向偏移的误差（**系统误差（systematic error）**：仪器的温度效应、稍有偏差的折射模型）。Kulikov 的值取五倍自报误差（那是概然误差，所以是 5 × 1.4826 × 0.0021″ = 0.016″），是 20.496 至 20.528″，今天的值恰好落在它外面。今天的值由本章尚未挣得的两个数算出，引用它们只为评判老的测量：天文单位 a = 149 597 870.7 km 与偏心率 e = 0.0167。对椭圆，第 6.1 节的恒等式成为 b = (P/2π) K (1 − e²)，而 b = a√(1 − e²)（第 6.2、6.4 节：s = e），所以 K = 2πa / (P √(1 − e²))，κ = K/c。代入今天的恒星年 P = 365.25636 天 = 31 558 150 秒（引用）：2πa ÷ P = 939 951 143 km ÷ 31 558 150 秒 = 29.785 km/s；除以 √(1 − 0.0167²) = 0.99986，得 K = 29.789 km/s；κ = 29.789 ÷ 299 792 = 9.9365 × 10⁻⁵ 弧度，乘以 206 265″ 得 20.4955″，比 20.496 略小。由相互独立的项目之间的分散取一个下限，就能盖住它：与 Doolittle 的值的最大差 20.525 − 20.475 = 0.050″，给出 κ = 20.525 ± (5 × 0.0064 + 0.050) = 20.443 至 20.607″。第 3.3 节由布拉德雷自己读数的前后两半取的下限，在那里起同样的作用。*一个问题。* 用 20.443–20.607″ 代替布拉德雷的 κ，再用 IERS 的年与历表的 ρ，第 6.3 节的恒等式给出 1900 年前后 1.480–1.515 亿千米（`results/sun_distance.json`），比我们的窄 77.7 ÷ 3.5 = 22 倍。要由读数挣得这样的宽度需要什么，就是第 6.5 节的测量边界。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/5-3-kappa-determinations.svg" width="720" alt="Ten determinations of the constant of aberration and the interval with a floor"></p>

**Figure 8.4.** The ten values of κ. Doolittle's five standard deviations (green bar) alone would be far too narrow for the spread; adding the floor gives the interval of the green band. Kulikov's value with five times its own stated error (dashed) misses today's value, which the floored interval contains.<br>
**图 8.4** κ 的十个测定值。单看 Doolittle 的 5 倍标准差（绿条）远远盖不住各项目之间的分散；加上下限得到绿色带的区间。Kulikov 的值加上 5 倍自报误差（虚线）漏掉了今天的值，而加了下限的区间包含它。

## 9. Exploration: the shape of the orbit without gravity · 探索：不用引力看轨道的形状

### 9.1 The question · 问题

Section 8.1 left a question. DE441 knows the shape of the Earth's orbit because it fits the law of gravitation; we could not say anything certain about the shape. Is there a way to see the shape with geometry alone? There is a simple one: the Sun's apparent size. A ball of fixed size looks smaller when it is farther away. If we can measure the Sun's apparent radius precisely through the year, the ratio of its largest to its smallest value is the ratio of the largest to the smallest distance.

第 8.1 节留下了一个问题。DE441 知道地球轨道的形状，是因为它拟合了引力定律；而我们对形状说不出任何确定的东西。有没有办法只用几何看见形状？有一个简单的办法：太阳的视大小。大小不变的球，离得越远看起来越小。如果能在一年中精确地测出太阳的视半径，它最大值与最小值之比，就是最大与最小距离之比。

<details><summary><b>Process note · 过程注</b></summary>

The method and the criteria of this exploration were fixed before looking at the data, so that the data could not steer them.

这项探索的方法与判据是在看数据之前定下的，使数据无法左右它们。

</details>

### 9.2 The geometry · 几何

A sphere of radius a seen from distance d has angular radius θ with sin θ = a / d. The line of sight that just grazes the sphere touches it at one point, and there it meets the radius drawn to that point at a right angle. So the eye, the sphere's centre and that point form a right triangle with hypotenuse d (eye to centre) and the side a (the radius) opposite the angle θ at the eye. A camera whose pixels each cover an angle p records the radius as R = θ / p pixels. So d = a / sin(pR), and for two days

半径为 a 的球，从距离 d 处看，角半径 θ 满足 sin θ = a / d。恰好擦过球面的视线与球只在一点相切，在那一点它与指向该点的半径成直角。所以眼睛、球心与切点构成一个直角三角形：斜边是 d（眼睛到球心），与眼睛处的角 θ 相对的直角边是 a（半径）。每个像素覆盖角度 p 的相机，把半径记为 R = θ / p 个像素。所以 d = a / sin(pR)，对两天而言

`d₁ / d₂ = sin(p R₂) / sin(p R₁) ≈ R₂ / R₁`

The approximation is good to about one part in 10⁵ for the Sun, whose radius is only a quarter of a degree. Section 4.2 showed that sin x < x < tan x for an angle x in radians; dividing x < tan x = sin x / cos x by x and multiplying by cos x gives sin x / x > cos x, so sin x / x lies between cos x and 1. It showed too that 1 − cos x < x² / 2. With x = 0.27° = 0.27 × π / 180 = 0.0047 radian, x² / 2 = 1.1 × 10⁻⁵, so on each day sin(pR) / (pR) lies between 1 − 1.1 × 10⁻⁵ and 1, and the ratio of two such factors differs from 1 by at most 1.1 × 10⁻⁵. Neither a nor p needs to be known, only that their ratio a / p stays the same through the year. If on every day it stays within a fraction ε of one fixed value, the distance ratio is known to within about ±2ε (one ε from each of the two days).

对太阳来说，这个近似好到约 10⁵ 分之一，因为它的半径只有四分之一度。第 4.2 节说明了对以弧度计的角 x 有 sin x < x < tan x；把 x < tan x = sin x / cos x 两边除以 x、乘以 cos x，得 sin x / x > cos x，所以 sin x / x 在 cos x 与 1 之间。那里还说明了 1 − cos x < x² / 2。取 x = 0.27° = 0.27 × π / 180 = 0.0047 弧度，x² / 2 = 1.1 × 10⁻⁵，所以每天的 sin(pR) / (pR) 都在 1 − 1.1 × 10⁻⁵ 与 1 之间，两个这样的因子之比与 1 相差至多 1.1 × 10⁻⁵。a 与 p 都不必知道，只要它们的比值 a / p 一年中不变。若它每天都保持在某一固定值的 ε 倍以内，距离比就精确到约 ±2ε（两天各贡献一个 ε）。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/10-2-apparent-size.svg" width="720" alt="The Sun's apparent size at its nearest and farthest"></p>

**Figure 9.2.** The same Sun looks larger when nearer, so the ratio of distances is the inverse ratio of the radii measured in pixels. The difference is exaggerated; the real ratio is 1.034.<br>
**图 9.2** 同一个太阳离得近时看起来更大，所以距离之比等于以像素计的半径之比的倒数。差别做了放大；实际比值约 1.034。

### 9.3 The data · 数据

The Helioseismic and Magnetic Imager (HMI) on NASA's Solar Dynamics Observatory (SDO) has photographed the Sun every 45 seconds since 2010 on a 4096 × 4096 camera, each pixel spanning about 0.5″ (half an arcsecond). Its processing fits the edge of the Sun in every image and records the result. We did not download any image: a query to the data centre at Stanford returned, for one image a day through 2020, the radius in pixels (about 30 kilobytes in all). Two days had no valid record; 364 days remained.

NASA 太阳动力学天文台（SDO, Solar Dynamics Observatory）上的日震与磁成像仪（HMI, Helioseismic and Magnetic Imager）自 2010 年起每 45 秒用一台 4096 × 4096 的相机给太阳拍一张照片，每个像素约张 0.5″（半角秒）。它的处理流程在每幅图像中拟合太阳的边缘并记录结果。我们没有下载任何图像：向斯坦福的数据中心查询，得到 2020 年每天一幅图像的像素半径（总共约 30 千字节）。有两天没有有效记录；剩下 364 天。

The Sun's radius was largest on 5 January, **1936.68 pixels**, and smallest on 5 July, **1872.88 pixels**: a ratio of 1936.68 / 1872.88 = **1.03407**. Call the true ratio of the Earth's largest to smallest distance from the Sun over the year **Q**; the measured ratio of radii estimates it. The day-to-day scatter of the fitted radius is only 0.004 pixels, 0.004 / 1900 = two parts in a million.

太阳半径在 1 月 5 日最大，**1936.68 像素**；在 7 月 5 日最小，**1872.88 像素**：比值 1936.68 ÷ 1872.88 = **1.03407**。把一年中地球离太阳最大与最小距离的真实比值记作 **Q**；测得的半径比是它的估计。拟合半径的逐日离散只有 0.004 像素，0.004 ÷ 1900 = 百万分之二。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/10-3-0-hmi-raw-data.svg" width="720" alt="Two SDO/HMI pictures of the Sun in January and July 2020, their edges, and the JSOC records the study reads"></p>

**Figure 9.3-0.** Where the numbers of this section come from. A: the Sun in SDO/HMI continuum light on the nearest and farthest days of 2020, at the same scale, with January's edge drawn on both. B: brightness against distance from the centre, averaged around the disc; our own check of the edge on these pictures gives a ratio of 1.0340 (not used by the study). C: the two JSOC records the study does read, as written, and the arithmetic that turns each into a radius in pixels (RSUN_OBS ÷ CDELT1) and the two into a ratio, 1.03407.<br>
**图 9.3-0** 本节数字从哪里来。A：2020 年最近与最远两天 SDO/HMI 连续谱中的太阳，比例相同，两幅都画上一月的边缘。B：亮度随离中心距离的变化（绕日面一周平均）；我们在这些图上自己核对边缘，得到比值 1.0340（研究不用它）。C：研究实际读取的两条 JSOC 记录原文，以及把每条变成以像素计的半径（RSUN_OBS ÷ CDELT1）、再把两者变成比值 1.03407 的算式。

<p align="center"><img src="https://raw.githubusercontent.com/sudoghut/astrolab/main/docs/wiki/figures/z11/10-3-hmi-radius-2020.svg" width="720" alt="The Sun's radius in SDO/HMI images through 2020 and the interval for Q"></p>

**Figure 9.3.** Top: the Sun's radius in HMI pixels, one image a day through 2020. Bottom: the certain interval for Q that section 9.4 builds from it, with DE441's value inside (comparison only).<br>
**图 9.3** 上：2020 年每天一幅 HMI 图像中太阳的半径（像素）。下：第 9.4 节由它得到的 Q 的确定区间，DE441 的值在区间内（仅作对照）。

<!-- data: orbit-shape -->
**Data · 数据.** [`hmi_daily_radius`](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/viewer/hmi_daily_radius/train) (364 rows · 行; [CSV](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time/resolve/main/data/hmi_daily_radius.csv)): `date`, `r_px`.

<details><summary><b>Reproduce and explore · 复现与探索</b></summary>

*Reproduce · 复现*

1. The largest `r_px` is 1936.68 px on 2020-01-05 and the smallest 1872.88 px on 2020-07-05; their ratio is 1936.68 / 1872.88 = 1.03407.<br>最大的 `r_px` 是 2020-01-05 的 1936.68 像素，最小的是 2020-07-05 的 1872.88 像素；比值 1936.68 ÷ 1872.88 = 1.03407。
2. Take second differences of `r_px` from day to day: their rms gives the scatter of the limb fit, about 0.004 px.<br>取 `r_px` 逐日的二阶差分：其均方根给出边缘拟合的散布，约 0.004 像素。
3. Multiply 1.03407 by 1 ∓ 0.00290 (the allowances of section 9.4) for the interval 1.031–1.0371, and e = (Q − 1)/(Q + 1) for 0.0153–0.0182.<br>把 1.03407 乘以 1 ∓ 0.00290（第 9.4 节的余量）得区间 1.031–1.0371，再由 e = (Q − 1)/(Q + 1) 得 0.0153–0.0182。

*Explore · 探索*

- Fit `r_px` with a constant plus a sine and cosine of 365.25 days: the relative amplitude is close to e.<br>用常数加 365.25 天的正弦与余弦拟合 `r_px`：相对振幅接近 e。
- Change ε, the allowed drift of the fitted size, to 10⁻⁴: how narrow does Q become?<br>把 ε（拟合大小允许的漂移）改为 10⁻⁴：Q 会变得多窄？

</details>
<!-- /data -->

### 9.4 The safe interval · 稳妥的区间

Five allowances widen the measured ratio. The day-to-day scatter, taken at five times its size (it is measured from how unevenly the radius changes from day to day, which also picks up the orbit's own curvature, so it errs on the safe side). The chance that the true extreme fell between two daily images (measured from how much the radius changed from one day to the next around each extreme: under one part in 10⁵). SDO's position: it orbits the Earth at up to 42 200 km from the Earth's centre, so its distance to the Sun can differ from the Earth's by up to 42 200 km; dividing by a generous lower bound of 100 million km on the Sun's distance gives an allowance of 4.2 parts in 10⁴ for each of the two distances. SDO's own speed, about 3 km/s, which through aberration (section 4: light from the two opposite edges of the Sun is tilted by slightly different amounts) changes the Sun's apparent size by up to 1.1 parts in 10⁵. To see the size of this: by section 4.2 a direction at angle θ from SDO's velocity is seen at θ′ = θ − (v/c) sin θ. Take the two opposite edges at θ and θ + Δθ. The difference of sin over the small step Δθ is about cos θ × Δθ, so the angle between them becomes Δθ − (v/c) cos θ × Δθ = Δθ (1 − (v/c) cos θ). The apparent size changes by the fraction (v/c) cos θ, at most v/c. SDO's orbital speed is at most 3.07 km/s (quoted from its orbit, not measured here), and 3.07 ÷ 299 792 = 1.02 × 10⁻⁵, taken as 1.1 × 10⁻⁵ with a margin. And the largest allowance, the one we cannot measure without an independent calibration: that the radius HMI's processing fits to the Sun's edge, compared with the Sun's true size over the camera's pixel scale, stays constant to ε = 10⁻³ over the year. This one condition covers three things at once: the Sun's size, the camera's scale, and any slow drift in how the edge is fitted, which day-to-day scatter cannot reveal. Added up, the allowances are 2 × 10⁻³ (ε, once for each of the two days) + 2 × 4.2 × 10⁻⁴ (SDO's position) + 3.5 × 10⁻⁵ (five times the scatter plus the sampling allowance, both days) + 1.1 × 10⁻⁵ (SDO's speed) + 1 × 10⁻⁵ (for the approximation of section 9.2 and rounding) = 2.90 × 10⁻³ of the ratio. So Q lies between about 1.03407 × (1 − 0.00290) = 1.03107 and 1.03407 × (1 + 0.00290) = 1.03707 (the program multiplies the factors rather than adding them, which gives the same digits), rounded outward to 1.031 and 1.0371. As in section 6.3, that last condition becomes an alternative in the statement rather than a hidden assumption:

五项余量加宽测得的比值。逐日离散，取其五倍（它由半径逐日变化的不均匀程度测得，其中也包含轨道本身的弯曲，所以偏于稳妥）。真正的极值落在相邻两幅每日图像之间的可能（由每个极值前后半径逐日变化的大小测得：不到 10⁵ 分之一）。SDO 的位置：它绕地球运行，离地心至多 42 200 km，所以它到太阳的距离与地球的距离至多相差 42 200 km；除以太阳距离的一个宽裕下限 1 亿千米，两个距离各有万分之 4.2 的余量。SDO 自身约 3 km/s 的速度，它通过光行差（第 4 节：来自太阳两侧相对边缘的光被倾斜的量略有不同）使太阳的视大小改变至多 10⁵ 分之 1.1。这个大小这样估计：按第 4.2 节，与 SDO 速度成 θ 角的方向，看起来在 θ′ = θ − (v/c) sin θ。取两侧相对的边缘分别在 θ 与 θ + Δθ。sin 在小步长 Δθ 上的差约为 cos θ × Δθ，所以两者之间的角变成 Δθ − (v/c) cos θ × Δθ = Δθ (1 − (v/c) cos θ)。视大小改变的比例是 (v/c) cos θ，至多为 v/c。SDO 的轨道速度至多 3.07 km/s（由其轨道引用，不是这里测得的），3.07 ÷ 299 792 = 1.02 × 10⁻⁵，留出余量取为 1.1 × 10⁻⁵。以及最大的一项，也是不借助独立定标就无法测量的一项：HMI 的处理流程对太阳边缘拟合出的半径，与“太阳的真实大小除以相机像元角尺度”相比，在一年中稳定到 ε = 10⁻³ 以内。这一个条件同时覆盖三件事：太阳的大小、相机的尺度，以及边缘拟合方式的任何缓慢漂移，后者是逐日离散看不出来的。加起来，余量是 2 × 10⁻³（ε，两天各一次）+ 2 × 4.2 × 10⁻⁴（SDO 的位置）+ 3.5 × 10⁻⁵（五倍离散加抽样余量，两天合计）+ 1.1 × 10⁻⁵（SDO 的速度）+ 1 × 10⁻⁵（第 9.2 节的近似与取整）= 比值的 2.90 × 10⁻³。所以 Q 约在 1.03407 × (1 − 0.00290) = 1.03107 与 1.03407 × (1 + 0.00290) = 1.03707 之间（程序把各因子相乘而不是相加，结果的位数相同），向外取整为 1.031 与 1.0371。和第 6.3 节一样，最后这个条件在陈述中成为一个选项，而不是一个隐藏的假设：

> **Over 2020, measured once a day at the same moment, the Earth's largest distance from the Sun was between 1.031 and 1.0371 times its smallest — or HMI's fitted size of the Sun, relative to its true size over the pixel scale, changed by more than one part in a thousand during the year.**
>
> **在 2020 年，每天在同一时刻测一次，地球离太阳的最大距离是最小距离的 1.031 至 1.0371 倍——或者 HMI 拟合出的太阳大小，相对于其真实大小与像元尺度之比，在一年中的变化超过千分之一。**

No law of gravitation was used: only geometry, the camera and the Sun. This is certain in the sense of this series. Note the words "once a day": between two images nothing we measured forbids the distance from wandering briefly and coming back. For a smooth orbit such as an ellipse, the true nearest and farthest points lie within the sampling allowance, so the eccentricity below, which assumes an ellipse anyway, covers them. (The two ends are rounded outward, which is why they have different numbers of digits.) If the orbit is an ellipse, with a its semi-major axis (section 6.4; not the Sun's radius of section 9.2) and e its eccentricity (section 6.4), its largest and smallest distances are a(1 + e) and a(1 − e), so Q = (1 + e)/(1 − e). Multiplying out, Q − Qe = 1 + e, so Q − 1 = e(Q + 1) and e = (Q − 1)/(Q + 1). With the unrounded ends, 0.03107 / 2.03107 = 0.0153 and 0.03707 / 2.03707 = 0.0182, so e lies between 0.0153 and 0.0182.

没有用任何引力定律：只用了几何、相机和太阳。按本系列的意义，它是确定的。注意“每天一次”这几个字：在两幅图像之间，我们测到的东西并不禁止距离短暂偏离再回来。对于椭圆这样平滑的轨道，真正的最近点与最远点落在抽样余量之内，所以下面的偏心率（本来就假定了椭圆）覆盖了它们。（两端都向外取整，所以位数不同。）如果轨道是椭圆，记 a 为它的半长轴（第 6.4 节；不是第 9.2 节的太阳半径）、e 为偏心率（第 6.4 节），最大与最小距离是 a(1 + e) 与 a(1 − e)，所以 Q = (1 + e)/(1 − e)。展开得 Q − Qe = 1 + e，所以 Q − 1 = e(Q + 1)，e = (Q − 1)/(Q + 1)。用未取整的两端，0.03107 ÷ 2.03107 = 0.0153，0.03707 ÷ 2.03707 = 0.0182，所以 e 介于 0.0153 与 0.0182 之间。

### 9.5 Back to the dialogue · 回到对话

DE441's ratio for 2020 is 1.03402, inside our interval. Now turn the comparison around. If we accept DE441's distances for a moment, as a ruler, we can test the very condition our statement left open: multiply each day's HMI radius by DE441's distance of SDO from the Sun. For a Sun of constant size and a camera of constant scale this product is constant. Over 2020 it varied by **4.6 parts in 10⁵** from highest to lowest, 10⁻³ / (4.6 × 10⁻⁵) = 22 times less than the ε we allowed; what variation there is consists of a smooth yearly term of 1.3 parts in 10⁵, which may come from a small correction the processing applies to the fitted radius using the spacecraft's velocity, and a drift of about 1 part in 10⁵ per year, perhaps from refocusing of the camera. So, according to the gravitational ephemeris, the alternative our statement kept open did not happen, and HMI plus the Sun are stable at a level that a future gravity-free calibration could exploit: with ε = 10⁻⁴ our interval would shrink about 2.6 times (the total allowance would fall from 2.90 × 10⁻³ to 2 × 10⁻⁴ + 8.4 × 10⁻⁴ + 5.6 × 10⁻⁵ = 1.10 × 10⁻³, the last term being 3.5 × 10⁻⁵ + 1.1 × 10⁻⁵ + 1 × 10⁻⁵ from section 9.4, and 2.90 ÷ 1.10 = 2.6), after which SDO's offset from the Earth's centre would dominate.

DE441 给出的 2020 年比值是 1.03402，在我们的区间之内。现在把比较反过来。如果暂时接受 DE441 的距离作为尺子，就可以检验我们的陈述留下的那个条件：把每天的 HMI 半径乘以 DE441 给出的 SDO 到太阳的距离。对于大小不变的太阳和尺度不变的相机，这个乘积不变。2020 年中它从最高到最低变化了 **10⁵ 分之 4.6**，比我们允许的 ε 小 10⁻³ ÷ (4.6 × 10⁻⁵) = 22 倍；仅有的变化是一个 10⁵ 分之 1.3 的平滑周年项，可能来自处理流程用航天器速度对拟合半径所做的小改正，以及每年约 10⁵ 分之一的漂移，也许来自相机的重新调焦。所以按引力历表，我们的陈述留下的那个选项没有发生；HMI 加上太阳的稳定程度，是将来一次不用引力的定标可以利用的：若 ε = 10⁻⁴，我们的区间约缩小 2.6 倍（总余量由 2.90 × 10⁻³ 降到 2 × 10⁻⁴ + 8.4 × 10⁻⁴ + 5.6 × 10⁻⁵ = 1.10 × 10⁻³，最后一项是第 9.4 节的 3.5 × 10⁻⁵ + 1.1 × 10⁻⁵ + 1 × 10⁻⁵，而 2.90 ÷ 1.10 = 2.6），之后 SDO 偏离地心的余量将成为主导。

One more comparison, offered with a warning. Kepler's second law (a planet sweeps equal areas in equal times) means r² × (angular rate) stays constant, so the angular rate is proportional to 1/r², and the ratio ρ of the fastest to slowest angular rate would equal (largest r ÷ smallest r)² = Q². DE441's ρ for 2020, 1.06968, exceeds its own Q², 1.03402² = 1.06920, by 4.5 parts in 10⁴ (1.06968 / 1.06920 = 1.00045), mostly because the Earth's centre swings around the centre of mass of the Earth and Moon each month, which changes the Sun's daily motion, about 3550″ per day (on average 360° ÷ 365.25 days = 0.986° a day, × 3600″ per degree), by up to 1.5″ per day. Since both numbers come from the same gravitational fit, the agreement only shows that DE441 is self-consistent; it is not a test of Kepler's law. A real test would need a gravity-free ρ.

再作一个比较，但要先提醒。开普勒第二定律（行星在相等时间内扫过相等面积）意味着 r² ×（角速度）不变，所以角速度与 1/r² 成正比，最快与最慢角速度之比 ρ 应当等于（最大 r ÷ 最小 r）² = Q²。DE441 在 2020 年的 ρ（1.06968）比它自己的 Q²（1.03402² = 1.06920）大万分之 4.5（1.06968 ÷ 1.06920 = 1.00045），主要是因为地心每月绕地月系统的质心摆动，使太阳的每日移动（约每天 3550″：平均每天 360° ÷ 365.25 天 = 0.986°，乘以每度 3600″）改变最多每天 1.5″。由于两个数来自同一次引力拟合，相符只说明 DE441 自洽；这不是对开普勒定律的检验。真正的检验需要一个不用引力的 ρ。

### 9.6 What this reached, and what it did not · 到达了什么，没有到达什么

It did not go beyond what astronomy knows about the Earth's orbit: DE441 knows it to metres. It went beyond this chapter's own frontier: the orbit's distance ratio is now certain, without any law of motion. It does not yet move the astronomical unit of section 6.4 off the frontier, because that is about 1900, and the shape of 2020 says nothing about 1900 unless we assume the orbit did not change. Measurements of the Sun's diameter made with heliometers (telescopes with a lens split in two, built to measure small angles) around 1900 could close that gap, if their systematic errors can be bounded; that is an open question.

它没有超出天文学对地球轨道的认识：DE441 把它定到米的量级。它越过了本章自己的边界：轨道的距离比现在不借助任何运动定律就是确定的。它还没有把第 6.4 节的天文单位移出边界，因为那是关于 1900 年的，而 2020 年的形状，不假定轨道没有变化，就说明不了 1900 年。1900 年前后用量日仪（heliometer，物镜一分为二、专门测量小角度的望远镜）测得的太阳直径，如果其系统误差可以界定，就能填上这个缺口；这是一个开放问题。

## 10. Where this leads, and exercises · 通往哪里，以及练习

**Next chapters.** The next chapter (Z12) brings in gravity, measured from the planets' motions; with it the pattern of section 5.3 and Kepler's laws can be tested instead of left open, and the astronomical unit can follow. The one after (Z13) takes up time and decay (the age of the oldest solids).

**下一章。** 下一章（Z12）引入由行星运动测得的引力；有了它，第 5.3 节的样式与开普勒定律就可以检验而不是留作选项，天文单位也随之可得。再下一章（Z13）讨论时间与衰变（最古老固体的年龄）。

**Open questions** (each could become a study): a second epoch for the year and ρ (the Sun among the stars measured the same way at another time), to test the epoch condition of section 6.3; a rule for Bradley's two halves that separates noise from systematics, fixed before the data are seen; an independent calibration of HMI's pixel scale (star fields, planetary transits) to bound ε without an ephemeris; heliometer diameters of the Sun around 1900, for the shape at that epoch; a modern measurement of κ whose systematic errors are bounded independently, from radio interferometry or Gaia's own observations.

**开放问题**（每一个都可以成为一项研究）：年与 ρ 的第二个时代（在另一个时间用同样方法测量太阳在恒星间的位置），用来检验第 6.3 节的时代条件；在看数据之前定下、能把噪声与系统误差分开的布拉德雷两半规则；HMI 像元尺度的独立定标（星场、行星凌日），以便不用历表界定 ε；1900 年前后量日仪测得的太阳直径，用于那个时代的形状；系统误差能独立界定的现代 κ 测量，来自射电干涉或 Gaia 自身的观测。

**Exercises.** Each step of this chapter that uses data ends with a *Reproduce and explore* block that names the table and columns on Hugging Face and lists the computation step by step; start there. Exercises 4 and 5 use the table `hmi_daily_radius` (section 9.3). The study's code (linked at the top) can rerun any calculation with other choices, and the [interactive page](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/) lets you vary the first version's allowances (section 8.4).

**练习。** 本章每一个用到数据的步骤，末尾都有一个*复现与探索*块，写明 Hugging Face 上的表与列，并逐步列出计算；从那里开始。练习 4 与 5 用表 `hmi_daily_radius`（第 9.3 节）。研究的代码（链接在开头）可以换一种选择重跑任何计算，[交互网页](https://sudoghut.github.io/astrolab/studies/014-z11-sky-geometry-and-time/web/)可以调整第一版的余量（第 8.4 节）。

1. Put s = 0 and w̄ = 0 in the identity of section 6.1 and compute the distance at the two ends of section 3.3's κ, 14.95″ and 25.17″, with P = 365.335 days (section 3.2). How does this width compare with the interval of section 6.3, 107.4–185.1 million km? What adds the rest (section 6.5)?
   在第 6.1 节的恒等式中令 s = 0、w̄ = 0，用第 3.3 节 κ 的两端 14.95″ 与 25.17″ 以及 P = 365.335 天（第 3.2 节）算出距离。这个宽度与第 6.3 节的区间 1.074–1.851 亿千米相比如何？其余的宽度从哪里来（第 6.5 节）？
2. Using only the Kulikov value with its stated error (section 8.4), is today's κ inside? Why does this argue for a floor?
   只用 Kulikov 的值及其自报误差（第 8.4 节），今天的 κ 在区间内吗？这为什么说明需要误差底限？
3. Show that for a circle traversed at constant speed, s = 0 (s: the length of the year-average of the unit vector toward the apex, section 6.1). For what kind of motion would s reach (ρ − 1)/π (section 6.2)?
   证明匀速走圆时 s = 0（s：指向向点的单位矢量一年平均的长度，第 6.1 节）。什么样的运动会使 s 达到 (ρ − 1)/π（第 6.2 节）？
4. Is the orbit's shape the same in 2015 as in 2020? Say what you expect and why, then repeat section 9.3's ratio for 2015 with the study's code and compare it with the 2020 rows of `hmi_daily_radius`.
   2015 年轨道的形状与 2020 年一样吗？先说出你的预期和理由，再用研究的代码对 2015 年重复第 9.3 节的比值，与 `hmi_daily_radius` 中 2020 年的各行比较。
5. If HMI's fitted size of the Sun were stable to 10⁻⁴, how narrow would the interval for Q, the ratio of the largest to the smallest Earth–Sun distance, be (section 9.4)?
   如果 HMI 拟合出的太阳大小稳定到 10⁻⁴，Q（日地距离最大值与最小值之比）的区间会有多窄（第 9.4 节）？
6. How many years of drift at 5 microarcseconds per year (section 8.2) would it take to reach a tenth of the floor on κ, for the first version's floor (0.050″, section 8.4) and for Bradley's (4.80″, section 3.3)?
   以每年 5 微角秒的漂移（第 8.2 节），要多少年才会达到 κ 误差底限的十分之一？分别按第一版的误差底限（0.050″，第 8.4 节）与布拉德雷的（4.80″，第 3.3 节）计算。

## 11. Appendix: this chapter in the certainty ledger · 附录：本章在确定性账本中的形式

Every result of the series is recorded as an entry in a ledger, with the kind of each input: **M** mathematics, **O** observation, **L** a law tested in the laboratory (here block **K02**, the speed of light; **K01** is angles and time), **E** an extrapolation, **H** a hypothesis. An entry is certain only if its inputs are M, O, L or other certain entries, and a Lean 4 module checks that its conclusion follows from its premises and that no E or H premise is needed. Lean checks the logical structure and the kinds of the inputs; the arithmetic is done in `run.py` by interval arithmetic and checked by the study's tests. The full rules are in [Z00](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md).

本系列的每个结果都作为一个条目记在账本里，并标明每个输入的类别：**M** 数学，**O** 观测，**L** 在实验室检验过的定律（这里是知识块 **K02**，光速；**K01** 是角度与时间），**E** 外推，**H** 假设。只有当输入都是 M、O、L 或其他确定条目时，条目才是确定的；一个 Lean 4 模块检查结论由前提推出，且不需要任何 E 或 H 前提。Lean 检查逻辑结构与输入的类别；算术在 `run.py` 中用区间算术完成，由研究的测试核对。完整规则见 [Z00](https://github.com/sudoghut/astrolab/blob/main/studies/013-z00-zero-assumption-framework/README.md)。

| Entry · 条目 | Kind · 种类 | Section · 章节 | Lean |
|---|---|---|---|
| `z11.sun_distance` | certain · 确定 (DER: aberration_loop, sun_motion; L, M) | 6.3 | [SunDistance.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/SunDistance.lean) |
| `z11.orbit_shape` | certain · 确定 (O, M) | 9.4 | [OrbitShape.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/OrbitShape.lean) |
| `z11.sky_rotation` | certain · 确定 (O, M) | 3.1 | [SkyRotation.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/SkyRotation.lean) |
| `z11.sun_motion` | certain · 确定 (O, M) | 3.2 | [SunMotion.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/SunMotion.lean) |
| `z11.aberration_loop` | certain · 确定 (O, M) | 3.3 | [AberrationLoop.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/AberrationLoop.lean) |
| `z11.velocity_template` | inference frontier · 推理边界 (H) | 5.3, 7 | — |
| `z11.star_frame` | inference frontier · 推理边界 (H) | 6.3, 7 | — |
| `z11.au` | inference frontier · 推理边界 (DER; H: Kepler I, II) | 6.4 | [AuSemimajor.lean](https://github.com/sudoghut/astrolab/blob/main/studies/014-z11-sky-geometry-and-time/ledger/AuSemimajor.lean) (proves that certainty fails · 证明不能确定) |
| `z11.distance_precision` | measurement frontier · 测量边界 | 6.5 | — |
| `z11.roemer_chord` | measurement frontier · 测量边界 (O) | 6.6 | — |
| `z11.roemer_distance` | inference frontier · 推理边界 (DER; H: ellipse) | 6.6 | — |
| `z11.dlg_de440` | dialogue: extended · 对话：扩展 | 8.1 | — |
| `z11.dlg_gaia_acceleration` | dialogue: beyond the frontier · 对话：在边界之外 | 8.2 | — |
| `z11.dlg_gaia_crf3` | dialogue: beyond the frontier · 对话：在边界之外 | 8.3 | — |

Inputs and their kinds: Bradley's readings (O; Busch 1838, Table V), LASCO C3 frames (O; Helioviewer), all-sky camera frames (O; MASN01), the speed of light (L, K02), HMI radii (O; JSOC), SDO's orbit (O; Pesnell et al. 2012). The distance cites the aberration loop and the Sun's motion as certain entries (DER). The first version's literature inputs (κ from Doolittle 1912, Böhme & Fricke 1965 and Chandler 1903; the IERS year; ρ from DE441 through Horizons) are kept in `results/sun_distance.json` as a comparison and no longer enter the ledger. Dialogue entries are never cited by certain or frontier entries. Data downloaded in all: about 0.12 MB. The study's README records how the study was planned and checked.

输入及其类别：布拉德雷的读数（O；Busch 1838 表 V），LASCO C3 帧（O；Helioviewer），全天相机帧（O；MASN01），光速（L，K02），HMI 半径（O；JSOC），SDO 的轨道（O；Pesnell 等 2012）。距离把光行差小圈与太阳的运动作为确定条目引用（DER）。第一版的文献输入（κ 取自 Doolittle 1912、Böhme 与 Fricke 1965、Chandler 1903；IERS 的年；经 Horizons 取自 DE441 的 ρ）保留在 `results/sun_distance.json` 中作为对照，不再进入账本。对话条目从不被确定条目或边界条目引用。下载的数据总计约 0.12 MB。研究的 README 记录了研究是怎样计划与检查的。

### 11.1 The argument spine in Lean · Lean 中的论证主线

The ledger modules above check each entry's premises and their kinds; they take every mathematical step as a single premise of kind M. The chapter's chain of reasoning is also written out, step by step and in the chapter's order, in [`spine/Spine/Z11.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z11.lean), in Lean 4 with its mathematics library, Mathlib. Lean lets a step use only what was declared before it, so a result used before it is derived does not compile; and the final theorem lists every hypothesis it still needs, so a premise the prose leaves unstated shows up in the list. A test (`tests/test_spine.py`) builds the spine and checks that every one of its declarations uses only Lean's three standard axioms: nothing is left unproved with `sorry`, and nothing is assumed with `axiom`.

上面的账本模块检查每个条目的前提及其类别；每个数学步骤都只作为一个 M 类前提出现。本章的推理链还按本章的顺序逐步写在 [`spine/Spine/Z11.lean`](https://github.com/sudoghut/astrolab/blob/main/spine/Spine/Z11.lean) 中，用 Lean 4 及其数学库 Mathlib。Lean 只允许一步使用在它之前声明过的东西，所以在推出之前就使用某个结果，是编译不过的；而最终定理列出它仍然需要的全部假设，所以正文没有写出的前提，会出现在这张清单上。测试（`tests/test_spine.py`）构建这条主线，并检查其中每个声明都只用 Lean 的三条标准公理：没有用 `sorry` 留下未证明的步骤，也没有用 `axiom` 假定任何东西。

**Proved in Lean.** Section 4.2: AO² = c² + 2cv cos θ + v² (`AO2_eq`); the largest tilt, sin δ ≤ v/c, with the gap v² AO² − c² FO² written out as v²(c cos θ + v)² (`largest_tilt`, `sin_tilt_le`) and equality exactly at the touching point (`sin_tilt_eq_iff`); tan δ = v/c at right angles (`tilt_right_angle`); the small-angle facts sin x < x < tan x and tan x − x ≤ tan x · x²/2 (`sin_lt_lt_tan`, `tan_sub_le`); v/c < 1.23 × 10⁻⁴ (`v_over_c_lt`). Section 4.4: the changing viewpoint shifts a star along the Sun's direction (`viewpoint_shift`); the velocity of an observer going round a resting Sun is the Sun's direction turned by −90° (`observer_velocity`, `velocity_west_of_sun`); the part along the Sun's line integrates to zero over a year (`radial_part_averages_out`); and the data choose (`data_choose`). Sections 5 and 6: the speed interval (`speed_interval`) and the distance (`sun_distance`), with all the arithmetic, using π between 3.14159265358979323846 and 3.14159265358979323847.

**在 Lean 中证明了的。** 第 4.2 节：AO² = c² + 2cv cos θ + v²（`AO2_eq`）；最大偏转 sin δ ≤ v/c，差额 v² AO² − c² FO² 写成 v²(c cos θ + v)²（`largest_tilt`、`sin_tilt_le`），且恰在切点取等（`sin_tilt_eq_iff`）；垂直时 tan δ = v/c（`tilt_right_angle`）；小角事实 sin x < x < tan x 与 tan x − x ≤ tan x · x²/2（`sin_lt_lt_tan`、`tan_sub_le`）；v/c < 1.23 × 10⁻⁴（`v_over_c_lt`）。第 4.4 节：视点改变使星沿太阳方向移动（`viewpoint_shift`）；绕静止太阳转的观测者，速度是太阳方向转过 −90°（`observer_velocity`、`velocity_west_of_sun`）；沿太阳方向的部分在一年里积分为零（`radial_part_averages_out`）；以及数据的选择（`data_choose`）。第 5、6 节：速度区间（`speed_interval`）与距离（`sun_distance`），包括全部算术，所用的 π 在 3.14159265358979323846 与 3.14159265358979323847 之间。

**What the final theorem still needs.** `sun_distance` has these hypotheses, and no others:
- `ScaleGood`, `InstrumentSteady`, `hscale`, `hinst`: the sector's scale is right to 10⁻³, and the sector had no yearly change of its own above 0.2″. Named premises: the ledger statement keeps both as alternatives.
- `L`, `P`: the loop's radius κ between 14.95″ and 25.17″ (DER `z11.aberration_loop`), and the angle from the Sun to the push with its error and floor (amendment 5f); their bounds are checked against `results/` by the test.
- `v`, `K`, `Pyr`, `s`, `D`: the quantities themselves (the observer's speed, the size of the pattern, the year in seconds, the size s of section 6.1, the distance).
- `hrel`: once section 4.4 has chosen the tilt, the loop's radius is the tilt at right angles, tan κ = v/c (section 4.3; its geometry is `tilt_right_angle`). Lean makes the order visible: this hypothesis is a function of `ObserverMoves`, so it cannot be used before `data_choose` has produced it.
- `hK`: the Earth's velocity relative to the Sun follows the pattern to within w = 0.1 km/s, with the Sun steady among the stars (section 5.3): a named premise, the alternative "the pattern fails by more than 0.1 km/s".
- `hP`, `hρ`: the year, 364.73–365.94 days, and s ≤ (ρ<sub>hi</sub> − 1)/π with ρ<sub>hi</sub> = 1.222 (DER `z11.sun_motion`, widened for the epoch).
- `hid`: the identity of section 6.1 with the bound of section 6.2. It is proved in the prose but **not yet in Lean**; it is the one mathematical step of the chain still taken on trust.

**最终定理还需要什么。** `sun_distance` 有下面这些假设，没有别的：
- `ScaleGood`、`InstrumentSteady`、`hscale`、`hinst`：扇形仪的尺度准到 10⁻³，扇形仪自己没有超过 0.2″ 的周年变化。点名的前提：账本陈述把两者都保留为析取支。
- `L`、`P`：小圈半径 κ 在 14.95″ 与 25.17″ 之间（DER `z11.aberration_loop`），以及从太阳到推动的角及其误差与下限（修订 5f）；它们的界限由测试与 `results/` 核对。
- `v`、`K`、`Pyr`、`s`、`D`：量本身（观测者的速率、样式的大小、以秒计的年、第 6.1 节的 s、距离）。
- `hrel`：第 4.4 节选定偏转之后，小圈的半径就是垂直时的偏转，tan κ = v/c（第 4.3 节；几何见 `tilt_right_angle`）。Lean 把顺序摆在明处：这个假设是 `ObserverMoves` 的函数，所以在 `data_choose` 给出它之前无法使用。
- `hK`：地球相对太阳的速度在 w = 0.1 km/s 以内遵循样式，且太阳在恒星之间稳定（第 5.3 节）：点名的前提，即析取支"样式偏离超过 0.1 km/s"。
- `hP`、`hρ`：年 364.73–365.94 天，以及 s ≤ (ρ<sub>hi</sub> − 1)/π，ρ<sub>hi</sub> = 1.222（DER `z11.sun_motion`，按时代加宽）。
- `hid`：第 6.1 节的恒等式与第 6.2 节的界。它在正文中有证明，但**还没有在 Lean 中证明**；它是这条链上唯一仍凭信任接受的数学步骤。

The spine is built outside the project folder (Mathlib's compiled files take about 7.6 GB), in `~/.cache/astrolab/spine`; the test copies the sources there and never downloads anything.

主线在项目文件夹之外构建（Mathlib 的编译文件约占 7.6 GB），位置是 `~/.cache/astrolab/spine`；测试把源文件复制过去，从不下载任何东西。

<details><summary><b>Process note · 过程注</b></summary>

**What writing the spine found.** Two things, both now in the text.
1. The ledger turns κ into a speed with the law K02, "aberration of light for a moving observer". That law is true, but using it on Bradley's loops already assumes that the loops *are* such aberration, which is to say that the observer moves. In the spine, `speed_interval` needs a `TiltReading`, which needs `ObserverMoves`, which only `data_choose` provides. That is why section 4.4 exists: the test of the push against the Sun was added (amendment 5f) so that the step is earned rather than assumed. The ledger entry itself is unchanged; its L premise is now preceded by that test.
2. The distance's lower end has little room. With K rounded to 21.62 km/s the lower end comes out at 107.39 million km, below the stated 107.4; it needs K ≥ 21.6288 and s ≤ 0.0706652, which the exact numbers give (21.6288 and 0.070665).

**写主线时发现了什么。** 两件事，都已写进正文。
1. 账本用定律 K02（"运动观测者看到的光行差"）把 κ 变成速度。这条定律是对的，但把它用在布拉德雷的小圈上，就已经假定了小圈*就是*这种光行差，也就是假定了观测者在动。在主线中，`speed_interval` 需要 `TiltReading`，它需要 `ObserverMoves`，而只有 `data_choose` 能给出它。第 4.4 节正是为此而写：加上推动对太阳的检验（修订 5f），让这一步是挣来的，而不是假定的。账本条目本身没有改变；它的 L 前提之前现在有了这个检验。
2. 距离的下端余地很小。K 取整到 21.62 km/s 时，下端是 1.0739 亿千米，低于陈述的 1.074 亿；它需要 K ≥ 21.6288 与 s ≤ 0.0706652，精确的数给出了这些（21.6288 与 0.070665）。

</details>

## 12. The data of this chapter, open to explore · 本章的数据，公开供你探索

<!-- datasets:begin -->

The tables this chapter computed are published as an open dataset: **[oopus/astrolab-z11-sky-geometry-and-time](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time)**. Each can be previewed and downloaded there (Parquet and CSV), with the same description as below. The raw upstream files are not redistributed; the dataset's `provenance.csv` lists every request with its sha256.

本章算出的表公开为一个数据集：**[oopus/astrolab-z11-sky-geometry-and-time](https://huggingface.co/datasets/oopus/astrolab-z11-sky-geometry-and-time)**。每张表都可以在那里预览和下载（Parquet 与 CSV），说明与下面相同。上游原始文件不再分发；数据集中的 `provenance.csv` 列出每个请求及其 sha256。

### `bradley_readings` · Bradley's zenith-sector readings, 1726–1747 (transcribed) · 布拉德雷的天顶扇形仪读数，1726–1747（转录）

Every reading of Table V of Busch's 1838 reduction of Bradley's observations: 1 941 readings of 23 stars near the zenith made with Bradley's sector at Wanstead (1727–1747) and 63 readings of γ Draconis made at Kew (1726–1727). Each row is one night's micrometer reading of one star, with the date, the signed southward offset from the arc dot at which the sector was set, the time of the star's culmination, and how the row was read. The yearly loop of about ±20″ in y_south_arcsec is the aberration of light. Used in sections 3.3 and 4.4; 2004 rows.

Busch 1838 年对布拉德雷观测的归算中表 V 的全部读数：布拉德雷在 Wanstead 用扇形仪对天顶附近 23 颗星的 1 941 个读数（1727–1747），以及在 Kew 对天龙座 γ 的 63 个读数（1726–1727）。每行是某一夜对某颗星的一次测微器读数，附日期、相对扇形仪所对准的弧上刻点的带符号向南偏移、该星上中天的时刻，以及这一行是怎样读出的。y_south_arcsec 中约 ±20″ 的周年小圈就是光行差。用于第 3.3、4.4 节；共 2004 行。

**Source · 来源.** [Busch 1838, Reduction of the Observations made by Bradley at Kew and Wansted (Oxford), Table V: two Internet Archive scans of the same edition (University of California copy reductionofobser00buscrich, Oxford copy reductionobserv00buscgoog) with their OCR, and the distantreader.org text of the HathiTrust scan (uc2 ark:/13960/t7dr2r44m)](https://archive.org/details/reductionofobser00buscrich) · Busch 1838，《布拉德雷在 Kew 与 Wansted 的观测的归算》（牛津），表 V：Internet Archive 上同一版本的两份扫描（加州大学藏本 reductionofobser00buscrich、牛津藏本 reductionobserv00buscgoog）及其 OCR，以及 HathiTrust 扫描本的 distantreader.org 文本（uc2 ark:/13960/t7dr2r44m）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Raw and derived. The raw measurements are Bradley's: the date and the micrometer reading in divisions (dates New Style, as Busch states). Busch's 'Seconds' column is his own conversion of the division and serves only as a checksum. His other columns (precession, nutation, aberration, 'Sum', 'Reduced to 1730': corrections computed from the theory of his day) are his model; their values are never used as data. The page images from HathiTrust were refused (HTTP 403), so the two Internet Archive scans replaced them.
2. Parsing. In each scan's OCR word file (_djvu.xml) the rows of Table V are read from the heading of the Wanstead reduction to the 'CORRECTIONS' page; each heading 'Assuming P = …' starts the next star (23 Wanstead stars in Busch's order, then γ Draconis at Kew). From each row only the date and the first two numbers (division, seconds) are taken. Common OCR confusions (l→1, O→0, S→5, B→8 and similar) are tried as variants, and a (division, seconds) pair is accepted only if |division × scale − seconds| ≤ 0.025″, with scale = 0.98886″ per division at Wanstead (Bradley's calibration) and 0.992226″ at Kew (from screw pitch and focal length, Busch p. 2).
3. Merging and voting. The rows of the two scans are aligned by sequence matching on (day, division). A row found in only one copy is kept and marked (ocr_copy = 'uc' or 'ox'); an Oxford-only row is kept only if its pair passes the check. Year and month are carried forward within each star's table. Each row's (division, seconds) is the pair most often given by three sources: the UC OCR, the Oxford OCR, and the distantreader text (where a pair counts if it appears as two consecutive numbers passing the same check); 'votes' is that count.
4. Corrections and checks on the page images. Busch's printed corrections (p. 56) that touch the date, division or seconds are applied (seven: five to division or seconds, two to dates). Twenty-seven rows flagged by the checks were read on the UC page images: one division the OCR could not read was set (its seconds are then division × scale), 13 rows printed with a division and seconds that disagree, with no correction by Busch, were left out, and 13 were confirmed as printed. Rows with votes = 0 are the six whose pair was set by a correction or on the image. The result, 2 004 rows, gives every star Busch's own count of observations (his p. 11–12, column m) or one more (four stars).
5. Side of the arc dot. The printed division is unsigned: it is the star's distance from the 5′ dot of the arc at which the sector was set. The signs are taken from Busch's own arithmetic, 'Reduced to 1730' = s1 × seconds + 300″ × k + s2 × Sum: s2 (one per star) is the sign under which most rows close; for each row, (s1, k) with s1 = ±1 and k from −3 to 3 is the one choice that closes the addition within 0.02″ (side_from = 'exact', 1 968 rows); otherwise the best choice within 2″ with every other choice more than 15″ off ('loose', 24 rows); 12 rows whose last two columns neither OCR read were read on the images and accepted if the best choice missed by at most 25″ and every other by more than 4 times that plus 15″ ('image'). A dot step k ≠ 0 is allowed only where the star's exact rows show one: ζ UMa alone, 15 rows from 1740 on. The values of Busch's Sum decide only the signs; they never enter y_south_arcsec.
6. Offset. y_south_arcsec = s2 × (s1 × division × scale + 300″ × dot_step), rounded to 0.001″. The common sign is set by Busch's example on p. 3: γ Draconis, with s2 = s1 = +1, is south of its dot by the reading.
7. Time of the reading (a model). t_obs_d_from_1737 is the time of the star's culmination in days from 1737-01-01 0h. The Sun's right ascension is taken as λ₀ + 360° t / P, a uniform turn, with P = 365.3351 d from this study's LASCO closure (table lasco_year_closure) and λ₀ = 202.72° estimated from the dates alone (the stars were observed at night, so on average a culmination fell near midnight); the star's right ascension for 1730 is Busch's (p. 6; the Kew rows use γ Draconis). The astronomers' day (noon to noon) is used, because it gives the smaller χ² in the fit (879.97 against 880.67 for the civil day). Moving P by one day moves κ by at most 0.005″. Two dates printed with a half day carry the suffix '.5' and add 0.5 d.
8. used_for_kappa marks the 880 Wanstead readings of the seven stars that enter the fit of the constant of aberration κ (table bradley_stars): stars whose heading declination (90° minus Busch's assumed polar distance P) lies within 3° of the zenith declination estimated from the data, φ̂ = 51.779°, with at least 40 usable readings: τ Per, α Per, γ Per, 35 Cam, η UMa, β Dra and γ Dra. None of the 880 was clipped in the fit.

<!-- -->

1. 原始与派生。原始测量是布拉德雷的：日期与以格计的测微器读数（Busch 说明日期为新历）。Busch 的“Seconds”一栏是他自己对格数的换算，只用作校验。他的其他各栏（岁差、章动、光行差、“Sum”、“Reduced to 1730”，即按他那个时代的理论算出的改正）是他的模型，其数值从不作为数据使用。HathiTrust 拒绝提供页面图像（HTTP 403），因此改用 Internet Archive 的两份扫描。
2. 解析。在每份扫描的 OCR 文字文件（_djvu.xml）中，从 Wanstead 归算的标题读到“CORRECTIONS”一页为止；每个“Assuming P = …”标题开始下一颗星（先是按 Busch 顺序的 23 颗 Wanstead 星，再是 Kew 的天龙座 γ）。每行只取日期和前两个数（格数、角秒）。常见的 OCR 混淆（l→1、O→0、S→5、B→8 等）作为候选逐一尝试；只有满足 |格数 × 尺度 − 角秒| ≤ 0.025″ 的（格数，角秒）对才被接受，尺度在 Wanstead 为每格 0.98886″（布拉德雷的标定），在 Kew 为每格 0.992226″（由螺距与焦距得出，Busch 第 2 页）。
3. 合并与投票。两份扫描的行按（日，格数）做序列比对对齐。只在一份扫描中出现的行保留并标记（ocr_copy = “uc”或“ox”）；只见于牛津本的行，只有其数对通过校验才保留。年与月在每颗星的表内向下沿用。每行的（格数，角秒）取三个来源中出现最多的一对：加州本 OCR、牛津本 OCR、distantreader 文本（在该文本中，一对数作为相邻两个数出现并通过同一校验才算）；“votes”就是这个次数。
4. 勘误与对照页面图像的核查。应用 Busch 印出的勘误（第 56 页）中涉及日期、格数或角秒的七条（五条改格数或角秒，两条改日期）。核查标出的 27 行在加州本页面图像上逐一查看：一行 OCR 读不出的格数据图像补上（其角秒取格数 × 尺度）；13 行印出的格数与角秒互相矛盾且 Busch 没有更正，予以剔除；13 行确认与印刷一致。votes = 0 的六行就是数对由勘误或图像确定的行。结果为 2 004 行，每颗星的行数等于 Busch 自己给出的观测次数（他的第 11–12 页 m 栏），或多一行（四颗星）。
5. 刻点的哪一侧。印出的格数不带符号：它是星到扇形仪所对准的弧上 5′ 刻点的距离。符号取自 Busch 自己的算术，“Reduced to 1730” = s1 × 角秒 + 300″ × k + s2 × Sum：s2（每颗星一个）取使多数行算式闭合的符号；对每一行，在 s1 = ±1、k 从 −3 到 3 中，取唯一使加法在 0.02″ 内闭合的（s1, k）（side_from = “exact”，1 968 行）；否则取2″ 以内的最佳选择，且其他每种选择都偏离 15″ 以上（“loose”，24 行）；两份 OCR 都没读出最后两栏的 12 行在图像上读取，最佳选择偏离不超过 25″、其他每种都超过其 4 倍加 15″ 时接受（“image”）。只有在该星的 exact 行显示换点时才允许 k ≠ 0：只有大熊座 ζ，1740 年起 15 行。Busch 的 Sum 数值只决定符号，从不进入 y_south_arcsec。
6. 偏移。y_south_arcsec = s2 × (s1 × 格数 × 尺度 + 300″ × dot_step)，取到 0.001″。共同的符号按 Busch 第 3 页的例子确定：天龙座 γ 的 s2 = s1 = +1，按读数位于其刻点以南。
7. 读数的时刻（一个模型）。t_obs_d_from_1737 是该星上中天的时刻，以从 1737-01-01 0 时起的天数计。太阳赤经取为 λ₀ + 360° t / P（匀速转动），其中 P = 365.3351 天，来自本研究的 LASCO 闭合（表 lasco_year_closure），λ₀ = 202.72° 只由日期估计（这些星都在夜间观测，平均而言上中天落在午夜附近）；星的赤经取 Busch 给出的 1730 年值（第 6 页；Kew 的行用天龙座 γ 的）。采用天文日（正午到正午），因为它在拟合中给出较小的 χ²（879.97，民用日为 880.67）。P 改变一天，κ 至多改变 0.005″。两个印成半日的日期带后缀“.5”，并加 0.5 天。
8. used_for_kappa 标出进入光行差常数 κ 拟合（表 bradley_stars）的七颗星在 Wanstead 的 880 个读数：标题赤纬（90° 减 Busch 假定的极距 P）离由数据估计的天顶赤纬 φ̂ = 51.779° 在 3° 以内，且可用读数至少 40 个的星：英仙座 τ、英仙座 α、英仙座 γ、鹿豹座 35、大熊座 η、天龙座 β 与天龙座 γ。拟合中这 880 个读数无一被剔除。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `star` | — | Star, as named in Busch's Table V (Bayer or Flamsteed designation with the constellation abbreviated, e.g. 'gamma Dra'); 'Kew gamma Dra' is the Kew series. | 星名，按 Busch 表 V（拜耳或弗兰斯蒂德命名，星座缩写，如“gamma Dra”）；“Kew gamma Dra”是 Kew 的系列。 | 24 distinct; most common: gamma Dra (288), beta Dra (240), alpha Aur (201), eta UMa (147) |
| `site` | — | W = Wanstead (Bradley's sector); K = Kew (Molyneux's instrument). | W = Wanstead（布拉德雷的扇形仪）；K = Kew（莫利纽克斯的仪器）。 | 2 distinct; most common: W (1941), K (63) |
| `uc_scan_page` | — | Page index (leaf) of the University of California scan on the Internet Archive where the row is. | 该行在 Internet Archive 加州大学藏本扫描中的页序号（叶）。 | 47 … 68 … 89 |
| `printed_page` | — | Busch's printed page number (uc_scan_page − 33). | Busch 原书的印刷页码（uc_scan_page − 33）。 | 14 … 35 … 56 |
| `date` | — | Date of observation, New Style, as YYYY-MM-DD; the suffix '.5' marks a date printed with a half day (2 rows). | 观测日期，新历，格式 YYYY-MM-DD；后缀“.5”表示印成半日的日期（2 行）。 | 689 distinct; most common: 1728-01-27 (16), 1728-01-09 (15), 1727-11-25 (13), 1727-12-24 (12) |
| `division` | division | Micrometer reading as printed (after Busch's corrections), unsigned, in divisions of the screw. | 印出的测微器读数（已按 Busch 勘误改正），不带符号，以螺旋的格数计。 | 0 … 106.3 … 513.8 |
| `seconds_arcsec` | arcsec | Busch's 'Seconds' column: the division converted with the instrument's scale (Wanstead 0.98886″, Kew 0.992226″ per division); our checksum of the transcription. | Busch 的“Seconds”栏：用仪器尺度把格数换成角秒（Wanstead 每格 0.98886″，Kew 每格 0.992226″）；我们用作转录的校验。 | 0 … 105.115 … 508.08 |
| `s1` | — | +1 or −1 per row: which side of the arc dot the star was on (−1 where the reading folds back through zero). | 每行 +1 或 −1：星在刻点的哪一侧（读数穿过零而折回处为 −1）。 | -1 … 1 … 1 |
| `dot_step` | — | k: the number of 5′ (300″) arc dots between the dot used that night and the table's reference dot; non-zero only for ζ UMa from 1740. | k：当夜所用刻点与该表参考刻点之间相隔的 5′（300″）刻点数；只有大熊座 ζ 自 1740 年起不为零。 | 0 … 0 … 1 |
| `s2` | — | +1 or −1 per star: Busch's sign for the star's table. | 每颗星 +1 或 −1：Busch 对该星之表的符号。 | -1 … 1 … 1 |
| `side_from` | — | How s1 and dot_step were decided: 'exact' (Busch's addition closes within 0.02″), 'loose' (within 2″, all others beyond 15″), 'image' (his last two columns read on the page image). | s1 与 dot_step 怎样确定：“exact”（Busch 的加法在 0.02″ 内闭合）、“loose”（2″ 以内，其他都超过 15″）、“image”（他的最后两栏在页面图像上读取）。 | 3 distinct; most common: exact (1968), loose (24), image (12) |
| `y_south_arcsec` | arcsec | Southward offset of the star from the table's reference dot: s2 × (s1 × division × scale + 300″ × dot_step). The quantity fitted for κ. | 星相对该表参考刻点的向南偏移：s2 × (s1 × 格数 × 尺度 + 300″ × dot_step)。拟合 κ 时用的量。 | -428.671 … 64.3255 … 508.076 |
| `t_obs_d_from_1737` | d | Time of the star's culmination in days from 1737-01-01 0h (astronomers' day; see preprocessing for the model of the Sun's right ascension used to place it within the day). | 该星上中天的时刻，以从 1737-01-01 0 时起的天数计（天文日；把它放进一天之内所用的太阳赤经模型见预处理）。 | -4017.32 … -2852.52 … 3908.81 |
| `ocr_copy` | — | Which scan contained the row: 'both', 'uc' (University of California copy only) or 'ox' (Oxford copy only). | 哪份扫描中有这一行：“both”（两份都有）、“uc”（只有加州大学藏本）或“ox”（只有牛津藏本）。 | 3 distinct; most common: both (1915), uc (80), ox (9) |
| `votes` | — | How many of the three sources (UC OCR, Oxford OCR, distantreader text) gave the accepted (division, seconds) pair; 0 where it was set by Busch's corrections or on the page image. | 三个来源（加州本 OCR、牛津本 OCR、distantreader 文本）中给出被接受的（格数，角秒）对的个数；由 Busch 勘误或页面图像确定的为 0。 | 0 … 3 … 3 |
| `used_for_kappa` | — | True for the 880 Wanstead readings of the seven stars used in the fit of κ. | 进入 κ 拟合的七颗星在 Wanstead 的 880 个读数为 True。 | 2 distinct; most common: False (1124), True (880) |

</details>

### `bradley_stars` · Each star's own constant of aberration κ<sub>s</sub> (Wanstead) · 每颗星自己的光行差常数 κ<sub>s</sub>（Wanstead）

For the seven Wanstead stars of the κ fit, the radius of the yearly aberration loop fitted to that star alone (κ<sub>s</sub>), with the common law held at the joint fit of all 880 readings (κ = 20.053″ ± 0.057″). The test that one law fits every star is that each κ<sub>s</sub> lies within its limit 5σ_s + δ<sub>κ</sub> of κ. Used in section 3.3; 7 rows.

对进入 κ 拟合的七颗 Wanstead 星，只用该星拟合得到的周年光行差小圈半径（κ<sub>s</sub>），共同规律固定在全部 880 个读数的联合拟合（κ = 20.053″ ± 0.057″）。“同一个规律适用于每颗星”的检验是：每个 κ<sub>s</sub> 离 κ 不超过其界限 5σ_s + δ<sub>κ</sub>。用于第 3.3 节；共 7 行。

**Source · 来源.** [Busch 1838, Reduction of the Observations made by Bradley at Kew and Wansted (Oxford), Table V: two Internet Archive scans of the same edition (University of California copy reductionofobser00buscrich, Oxford copy reductionobserv00buscgoog) with their OCR, and the distantreader.org text of the HathiTrust scan (uc2 ark:/13960/t7dr2r44m)](https://archive.org/details/reductionofobser00buscrich) · Busch 1838，《布拉德雷在 Kew 与 Wansted 的观测的归算》（牛津），表 V：Internet Archive 上同一版本的两份扫描（加州大学藏本 reductionofobser00buscrich、牛津藏本 reductionobserv00buscgoog）及其 OCR，以及 HathiTrust 扫描本的 distantreader.org 文本（uc2 ark:/13960/t7dr2r44m）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Input: the 880 rows of bradley_readings with used_for_kappa = True (y_south_arcsec against t_obs_d_from_1737). Every number in this table is our fit, not a measurement.
2. Common fit (model, README 4.7 S3 with amendment 5d). For star s: y = c<sub>s</sub> + Δ<sub>p</sub> + a<sub>s</sub> t + b<sub>s</sub> t² + N<sub>s</sub>(t) + H<sub>s</sub>(t) + κ ê<sub>s</sub>·u(t) + τ<sub>s</sub> J(t). Δ<sub>p</sub> is one collimation offset per Busch period (1727–1731, 1732–1735, 1736–1740, 1741–1747; the first is 0); N<sub>s</sub> is a long-period sinusoid with one period common to all stars, free between 10 and 30 years (fitted 5 915.6 d); H<sub>s</sub> a free half-year sinusoid; u(t) a unit circle of free period P<sub>Y</sub> in a plane whose pole is free (two angles); ê<sub>s</sub> the northward unit vector at the star from its 1730 position (Busch p. 6); τ<sub>s</sub> = tan z<sub>s</sub> and J(t) a yearly sinusoid of free amplitude and phase (refraction). A yearly instrument term common to all stars was dropped before any reading was fitted, because the identifiability test on the dates alone failed (worst σ(κ) = 0.261″ > 0.2″ and |corr| = 0.931 > 0.9).
3. Weights and clipping: an unweighted fit, weights from each period's scatter, a refit, one clip of points beyond 5 × 1.4826 × the median absolute deviation (none clipped), weights again, final fit. Result: κ = 20.053″ ± 0.057″, P<sub>Y</sub> = 365.278 ± 0.051 d, χ²<sub>ν</sub> = 1.07.
4. Per star: κ<sub>s</sub> is fitted with that star's own terms (mean, a, b, the long-period and half-year sine and cosine) refitted and every common parameter (pole, P<sub>Y</sub>, long period, collimation offsets, refraction) held at the common fit. σ<sub>s</sub> is from the covariance, scaled by √χ²<sub>ν</sub> when χ²<sub>ν</sub> > 1.
5. Limit: 5σ_s + δ<sub>κ</sub> with the floor δ<sub>κ</sub> = 4.798″ (the difference of the two halves 1727–1737 and 1738–1747, 4.738″, plus 0.06″ for annual nutation not modelled; the star-to-star scatter and the right-ascension shift terms are zero). passes = |κ<sub>s</sub> − κ| ≤ limit.

<!-- -->

1. 输入：bradley_readings 中 used_for_kappa = True 的 880 行（y_south_arcsec 对 t_obs_d_from_1737）。本表每个数都是我们的拟合结果，不是测量值。
2. 共同拟合（模型，README 4.7 S3 与修订 5d）。对星 s：y = c<sub>s</sub> + Δ<sub>p</sub> + a<sub>s</sub> t + b<sub>s</sub> t² + N<sub>s</sub>(t) + H<sub>s</sub>(t) + κ ê<sub>s</sub>·u(t) + τ<sub>s</sub> J(t)。Δ<sub>p</sub> 是按 Busch 时期（1727–1731、1732–1735、1736–1740、1741–1747；第一期为 0）各一个的准直偏移；N<sub>s</sub> 是长周期正弦，周期为各星共用、在 10 到 30 年之间自由（拟合得 5 915.6 天）；H<sub>s</sub> 是自由的半年正弦；u(t) 是周期 P<sub>Y</sub> 自由的单位圆，所在平面的极自由（两个角）；ê<sub>s</sub> 是由星的 1730 年位置（Busch 第 6 页）得到的向北单位矢量；τ<sub>s</sub> = tan z<sub>s</sub>，J(t) 是振幅与相位自由的周年正弦（大气折射）。所有星共有的周年仪器项在拟合任何读数之前就去掉了，因为只用日期做的可辨识性检验未通过（最坏 σ(κ) = 0.261″ > 0.2″，|相关| = 0.931 > 0.9）。
3. 权重与剔除：先做不加权拟合，再由每个时期的离散定权、重拟合，剔除一次超过 5 × 1.4826 × 中位绝对偏差的点（无一被剔除），再次定权，最终拟合。结果：κ = 20.053″ ± 0.057″，P<sub>Y</sub> = 365.278 ± 0.051 天，χ²<sub>ν</sub> = 1.07。
4. 逐星：拟合 κ<sub>s</sub> 时重新拟合该星自己的各项（均值、a、b、长周期与半年项的正弦和余弦），所有共同参数（极、P<sub>Y</sub>、长周期、准直偏移、折射）固定在共同拟合的值。σ<sub>s</sub> 取自协方差，χ²<sub>ν</sub> > 1 时乘以 √χ²<sub>ν</sub>。
5. 界限：5σ_s + δ<sub>κ</sub>，下限 δ<sub>κ</sub> = 4.798″（前后两半 1727–1737 与 1738–1747 之差 4.738″，加上未建模的周年章动 0.06″；星与星之间的散布项与赤经平移项都为零）。passes = |κ<sub>s</sub> − κ| ≤ 界限。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `star` | — | Star name, as in bradley_readings. | 星名，与 bradley_readings 相同。 | 7 distinct; most common: tau Per (1), alpha Per (1), gamma Per (1), 35 Cam (1) |
| `busch_table_index` | — | Position of the star's table in Busch's Table V, counted from 0. | 该星之表在 Busch 表 V 中的位置，从 0 数起。 | 2 … 10 … 21 |
| `n_readings` | — | Number of readings of the star in the fit. | 该星进入拟合的读数个数。 | 40 … 64 … 288 |
| `kappa_s_arcsec` | arcsec | κ<sub>s</sub>: the star's own constant of aberration (fit). | κ<sub>s</sub>：该星自己的光行差常数（拟合值）。 | 19.1966 … 20.0254 … 20.4469 |
| `sigma_kappa_s_arcsec` | arcsec | 1σ uncertainty of κ<sub>s</sub>. | κ<sub>s</sub> 的 1σ 不确定度。 | 0.0728609 … 0.204288 … 0.630472 |
| `chi2_nu` | — | Reduced χ² of the star's own fit. | 该星自身拟合的约化 χ²。 | 0.909025 … 1.12288 … 1.44011 |
| `kappa_s_minus_kappa_arcsec` | arcsec | κ<sub>s</sub> minus the common κ = 20.053″. | κ<sub>s</sub> 减去共同的 κ = 20.053″。 | -0.856369 … -0.0276271 … 0.393943 |
| `limit_arcsec` | arcsec | Allowed distance from κ: 5σ_s + δ<sub>κ</sub> (δ<sub>κ</sub> = 4.798″). | 允许离 κ 的距离：5σ_s + δ<sub>κ</sub>（δ<sub>κ</sub> = 4.798″）。 | 5.16278 … 5.81992 … 7.95083 |
| `passes` | — | True if \|κ<sub>s</sub> − κ\| ≤ limit. | \|κ<sub>s</sub> − κ\| ≤ 界限时为 True。 | 1 distinct; most common: True (7) |

</details>

### `lasco_frames` · The Sun among the stars: one row per LASCO C3 frame, 2020–2021 · 太阳在恒星之间：每幅 LASCO C3 图像一行，2020–2021

One hundred SOHO/LASCO C3 frames, one every four days from 2020-01-01 to 2021-01-31. For each frame: the time, the occulter's centre and radius measured in the image (our stand-in for the Sun's centre), the number of point sources found, the roll state read from the occulter pylon, and the Sun's position along and across its yearly path among the stars (λ, β) after all frames were tied together through their common stars. λ advances by 360° in one sidereal year. Used in section 3.2; 100 rows.

100 幅 SOHO/LASCO C3 图像，2020-01-01 至 2021-01-31 每四天一幅。每幅给出：时刻；在图像中测得的遮光板中心与半径（我们用它代表太阳中心）；找到的点源个数；由遮光板支架读出的滚转状态；以及所有图像通过共同的恒星连在一起之后，太阳沿其周年路径与垂直于路径的位置（λ、β）。一个恒星年里 λ 前进 360°。用于第 3.2 节；共 100 行。

**Source · 来源.** [SOHO/LASCO C3 white-light coronagraph frames, as served by Helioviewer in JPEG2000 (quicklook)](https://api.helioviewer.org/jp2/LASCO-C3/) · SOHO/LASCO C3 白光日冕仪图像，由 Helioviewer 以 JPEG2000 提供（快视图像）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Frames. For 100 dates every 4 days from 2020-01-01, the Helioviewer directory of that day is listed and the frame nearest 12:00 UTC is taken; if none is within 12 h, the next day is tried, up to 3 days (2020-06-25 became 2020-06-27). All 100 are clear-filter frames. They are quicklook (level 0.5) images that Helioviewer has rescaled, compressed to JPEG2000 and turned so that solar north is up, using the roll in the header; that turning is a model inside the processed data. The header's WCS (CRPIX, CROTA, CDELT) is not used; CROTA is kept only as an audit column.
2. Occulter (raw image measurement). The dark disc (pixels ≤ 0.5) around the image centre, within 140 px of (512, 512), is labelled; a circle is fitted to its edge pixels, four times, keeping edge pixels within 2 px of the circle (this also drops the pylon). The centre is our proxy for the Sun's centre; occulter_fit_rms_px is the rms of the kept edge pixels about the circle.
3. Point sources. Background = median in a 15 px box; noise = 1.4826 × the median absolute deviation in the same box. Local peaks at least 8σ above it are kept if they are at least 12 px inside the non-zero area, outside 1.25 × the occulter radius, not on bright corona (background at most 3σ above the radial median profile), and unsaturated (< 255); the brightest 300 are centred by a 2-D Gaussian fit in a 7 × 7 box and kept if the width is below 2.5 px. n_sources counts them (most frames reach the cap of 300).
4. Roll state. pylon_deg is the direction of the occulter's pylon (the zero-valued arm that turns with the spacecraft): the peak of the angular histogram (72 bins) of pixels ≤ 2 between 1.3 × the occulter radius and 400 px, refined by a circular mean. flipped = the pylon differs from frame 0's by more than 90°.
5. Tying frames together (our fit). Stars are matched between frames (table lasco_pairs). Then the attitudes of all 100 frames, one radial distortion (centre and k₁) and the pixel scale are fitted in one bundle adjustment to 7 501 matched star pairs (75 clipped at 5σ; rms 0.236 px): a star's direction in frame a, turned by the two attitudes, must land on the same star in frame b (gnomonic projection). Frame 0 fixes the gauge; the scale, 57.0685″ per px, is fixed by the path closing on itself after a year, not by the header.
6. λ and β (our fit). The occulter centre of each frame is carried through the fitted distortion and scale and turned by the frame's attitude. One great circle is fitted (least squares on the latitudes) to frames 0–91 (one turn); beta_arcsec is each frame's latitude from it, before any half-year term; lambda_deg is the longitude along it from frame 0, unwrapped and signed so that it increases.
7. Residual (our fit). lambda_resid_arcsec is the residual of λ(t) = λ₀ + 2π t / P + a₁ cos(2π t / P) + b₁ sin(2π t / P) + A sin(2π t / P<sub>sa</sub> + φ) fitted to all 100 frames with P free (365.280 ± 0.016 d) and P<sub>sa</sub> free between 150 and 200 d (179.6 d; this term stands for both the Sun's own half-year term and SOHO's halo orbit, which one year cannot separate); rms 47″. geometry_group is the quarter of 2020 (t_d ÷ 91.5 d, the last 8 frames of 2021 forming group 4) used in the test that the scale and distortion stay steady.

<!-- -->

1. 图像。从 2020-01-01 起每 4 天一个日期，共 100 个；列出 Helioviewer 当天的目录，取最接近 12:00 UTC 的一幅；12 小时内没有就试下一天，至多 3 天（2020-06-25 改为 2020-06-27）。100 幅都是 clear 滤光片图像。它们是快视（0.5 级）图像，Helioviewer 已重新缩放、压缩为 JPEG2000，并按头部的滚转角转到太阳北向上；这种转动是处理后数据中自带的模型。头部的 WCS（CRPIX、CROTA、CDELT）不使用；CROTA 只作为审计列保留。
2. 遮光板（原始图像测量）。标记图像中心附近、离 (512, 512) 140 像素以内的暗盘（像素值 ≤ 0.5）；对其边缘像素拟合圆，共四次，每次只保留离圆 2 像素以内的边缘像素（这同时去掉了支架）。圆心是我们对太阳中心的代用量；occulter_fit_rms_px 是保留的边缘像素相对圆的均方根。
3. 点源。背景为 15 像素方框内的中位数；噪声为同一方框内 1.4826 × 中位绝对偏差。高出背景至少 8σ 的局部峰值，若离非零区域边缘至少 12 像素、在遮光板半径的 1.25 倍以外、不在明亮的日冕结构上（背景不超过径向中位轮廓 3σ）且未饱和（< 255），则保留；最亮的 300 个用 7 × 7 方框内的二维高斯拟合定中心，宽度小于 2.5 像素才保留。n_sources 是其个数（多数图像达到 300 的上限）。
4. 滚转状态。pylon_deg 是遮光板支架（随航天器转动、像素值为零的臂）的方向：在遮光板半径的 1.3 倍到 400 像素之间，像素值 ≤ 2 的像素的角度直方图（72 格）的峰，再用圆周平均细化。flipped 表示支架方向与第 0 帧相差超过 90°。
5. 把各帧连在一起（我们的拟合）。在帧与帧之间匹配恒星（表 lasco_pairs）。然后在一次整体平差中，对 7 501 个匹配的星对（5σ 剔除 75 个；均方根 0.236 像素）同时拟合 100 幅图像的姿态、一个径向畸变（中心与 k₁）和像元角尺度：一颗星在 a 帧中的方向，经两帧的姿态转换后，必须落在 b 帧中同一颗星上（心射投影）。第 0 帧固定规范；尺度每像素 57.0685″ 由路径在一年后自行闭合来确定，而不是取自头部。
6. λ 与 β（我们的拟合）。每帧的遮光板中心经拟合的畸变与尺度换成方向，再按该帧的姿态转动。对第 0–91 帧（一圈）拟合一个大圆（对纬度做最小二乘）；beta_arcsec 是每帧离这个大圆的纬度，未扣除任何半年项；lambda_deg 是沿大圆从第 0 帧起的经度，已展开，并取使其增加的符号。
7. 残差（我们的拟合）。lambda_resid_arcsec 是 λ(t) = λ₀ + 2π t / P + a₁ cos(2π t / P) + b₁ sin(2π t / P) + A sin(2π t / P<sub>sa</sub> + φ) 对全部 100 帧拟合的残差，P 自由（365.280 ± 0.016 天），P<sub>sa</sub> 在 150 到 200 天之间自由（179.6 天；这一项同时代表太阳自身的半年项与 SOHO 的晕轨道，一年的数据无法把两者分开）；均方根 47″。geometry_group 是 2020 年的季度（t_d ÷ 91.5 天，2021 年最后 8 帧为第 4 组），用于检验尺度与畸变是否稳定。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `frame` | — | Frame index, 0–99, in time order. | 帧序号，0–99，按时间顺序。 | 0 … 49.5 … 99 |
| `date_scheduled` | — | Scheduled date (every 4 days from 2020-01-01). | 计划日期（从 2020-01-01 起每 4 天）。 | 2020-01-01 … 2021-01-31 |
| `date_used` | — | Date of the frame actually used (differs once: 2020-06-25 → 2020-06-27). | 实际所用图像的日期（只有一次不同：2020-06-25 → 2020-06-27）。 | 2020-01-01 … 2021-01-31 |
| `file_name` | — | Helioviewer JPEG2000 file name. | Helioviewer JPEG2000 文件名。 | 100 distinct; most common: 2020_01_01__11_54_07_595__SOHO_LASCO_C3_white-light.jp2 (1), 2020_01_05__11_54_09_085__SOHO_LASCO_C3_white-light.jp2 (1), 2020_01_09__11_54_07_620__SOHO_LASCO_C3_white-light.jp2 (1), 2020_01_13__11_54_08_028__SOHO_LASCO_C3_white-light.jp2 (1) |
| `time_utc` | — | Observation time from the file name (UTC). | 由文件名得到的观测时刻（UTC）。 | 2020-01-01 11:54:07.595 … 2021-01-31 11:54:07.557 |
| `t_d` | d | Days since frame 0 (2020-01-01 11:54:07.595 UTC). | 自第 0 帧（2020-01-01 11:54:07.595 UTC）起的天数。 | 0 … 198.003 … 396 |
| `occulter_x_px` | px | x of the occulter centre in the image. | 遮光板中心在图像中的 x。 | 516.42 … 519.244 … 522.141 |
| `occulter_y_px` | px | y of the occulter centre in the image. | 遮光板中心在图像中的 y。 | 487.574 … 489.806 … 492.133 |
| `occulter_r_px` | px | Radius of the occulter's shadow. | 遮光板阴影的半径。 | 72.0232 … 74.1289 … 75.8457 |
| `occulter_fit_rms_px` | px | rms of the edge pixels about the fitted circle. | 边缘像素相对拟合圆的均方根。 | 1.02037 … 1.14643 … 1.23537 |
| `n_sources` | — | Point sources kept in the frame (at most 300). | 该帧保留的点源数（至多 300）。 | 291 … 298 … 300 |
| `pylon_deg` | deg | Direction of the occulter pylon in the image, from +x towards +y. | 遮光板支架在图像中的方向，从 +x 量向 +y。 | -51.2355 … 127.213 … 141.914 |
| `flipped` | — | Roll state: True if the pylon points more than 90° away from frame 0's. | 滚转状态：支架方向与第 0 帧相差超过 90° 时为 True。 | 2 distinct; most common: False (52), True (48) |
| `crota_header_deg` | deg | The header's CROTA roll angle; audit only, not used. | 头部的 CROTA 滚转角；只作审计，未使用。 | -179.86 … -5.58944 … 179.655 |
| `filter` | — | Filter from the header (all 'Clear'). | 头部记录的滤光片（全部为“Clear”）。 | 1 distinct; most common: Clear (100) |
| `lambda_deg` | deg | The Sun's longitude along its fitted great circle, from frame 0, unwrapped. | 太阳沿拟合大圆的经度，从第 0 帧起，已展开。 | -7.46685e-20 … 194.7 … 390.98 |
| `beta_arcsec` | arcsec | The Sun's latitude from the fitted great circle (no half-year term removed). | 太阳离拟合大圆的纬度（未扣除半年项）。 | -382.01 … -43.4505 … 269.818 |
| `lambda_resid_arcsec` | arcsec | Residual of the λ(t) fit described in the preprocessing. | 预处理中所述 λ(t) 拟合的残差。 | -156.043 … 2.08841 … 110.797 |
| `geometry_group` | — | Quarter group used in the image-geometry test (0–4). | 成像几何检验所用的季度分组（0–4）。 | 0 … 2 … 4 |

</details>

### `lasco_pairs` · LASCO C3 frame pairs matched on their common stars · 按共同恒星匹配的 LASCO C3 图像对

Every pair of LASCO C3 frames whose star fields were matched: all 99 neighbours (4 days apart), 97 pairs 8 days apart, and 22 pairs about a year apart. For each pair: how many stars matched, the fitted similarity transform (rotation and scale), its rms, and for neighbours the Sun's step among the stars in pixels. These pairs are what the bundle adjustment of lasco_frames was fitted to. Used in section 3.2; 218 rows.

所有星场被匹配的 LASCO C3 图像对：全部 99 对相邻帧（相隔 4 天）、97 对相隔 8 天的帧，以及 22 对相隔约一年的帧。每对给出：匹配了多少颗星、拟合的相似变换（转角与尺度）及其均方根，以及对相邻帧给出太阳在恒星之间移动的一步（像素）。lasco_frames 的整体平差就是对这些帧对拟合的。用于第 3.2 节；共 218 行。

**Source · 来源.** [SOHO/LASCO C3 white-light coronagraph frames, as served by Helioviewer in JPEG2000 (quicklook)](https://api.helioviewer.org/jp2/LASCO-C3/) · SOHO/LASCO C3 白光日冕仪图像，由 Helioviewer 以 JPEG2000 提供（快视图像）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Input: the point sources of each frame (lasco_frames, step 'Point sources'). All values here are our fits on star pixel positions.
2. Matching by vote. For two frames, every star pair is compared over rotations about (512, 512) from −3° to +3° in 0.25° steps (and the same about a half turn), with shifts binned at 8 px (two bin offsets). The winning cell, if it has at least 8 votes, seeds a similarity transform (shift, rotation, common scale) refined on nearest neighbours with tolerances 8, 6 and 2 px; then one clip of stars beyond 5 × 1.4826 × the median absolute deviation on either axis, and a final fit.
3. Distortion at the similarity level: one radial term q → q (1 + k₁ |q|² / 512²) about a fitted centre, common to all frames, fitted to the neighbour matches (centre (518.15, 490.99) px, k₁ = −0.0287, rms 0.60 px over 3 809 star pairs). All pairs in this table are then matched again on the corrected positions with 6 px bins and 1.5 px tolerance, and kept only with at least 10 matched stars.
4. Kinds. 'consecutive': frames k and k+1. 'two_apart': k and k+2, seeded by the product of the two consecutive transforms. 'year_apart': one of frames 0–7 (2020-01-01 to 01-29) against a frame 330–400 days later, both in the same (not flipped) roll state, matched directly (see lasco_year_closure).
5. Sun step (consecutive pairs only): the occulter centre of frame b mapped back into frame a's corrected pixels through the inverse similarity, minus frame a's occulter centre: the Sun's motion relative to the stars in those days, in pixels.

<!-- -->

1. 输入：每帧的点源（lasco_frames 的“点源”一步）。这里的所有数值都是我们对恒星像素位置的拟合。
2. 投票匹配。对两帧，把所有星对放在绕 (512, 512) 从 −3° 到 +3°、步长 0.25° 的转角上比较（绕半圈附近也一样），平移按 8 像素分格（两种格偏移）。得票最多的格若至少 8 票，就作为相似变换（平移、转角、共同尺度）的起点，依次以 8、6、2 像素的容差在最近邻上细化；然后在任一轴上剔除一次超过 5 × 1.4826 × 中位绝对偏差的星，再做最终拟合。
3. 相似变换层面的畸变：绕一个拟合中心的单个径向项 q → q (1 + k₁ |q|² / 512²)，所有帧共用，对相邻帧的匹配拟合（中心 (518.15, 490.99) 像素，k₁ = −0.0287，3 809 个星对上均方根 0.60 像素）。之后本表所有帧对都在改正后的位置上以 6 像素分格、1.5 像素容差重新匹配，匹配星数至少 10 颗才保留。
4. 类别。“consecutive”：第 k 与 k+1 帧。“two_apart”：第 k 与 k+2 帧，以两个相邻变换之积为起点。“year_apart”：第 0–7 帧之一（2020-01-01 至 01-29）与 330–400 天之后的一帧，两者处于同一（未翻转）滚转状态，直接匹配（见 lasco_year_closure）。
5. 太阳的一步（只对相邻帧）：b 帧的遮光板中心经相似变换的逆变换回到 a 帧改正后的像素，减去 a 帧的遮光板中心：这几天里太阳相对恒星的移动，以像素计。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `frame_a` | — | Earlier frame (index into lasco_frames). | 较早的一帧（lasco_frames 中的序号）。 | 0 … 43 … 98 |
| `frame_b` | — | Later frame. | 较晚的一帧。 | 1 … 55.5 … 99 |
| `kind` | — | 'consecutive', 'two_apart' or 'year_apart'. | “consecutive”、“two_apart”或“year_apart”。 | 3 distinct; most common: consecutive (99), two_apart (97), year_apart (22) |
| `date_a` | — | Date of frame a. | a 帧的日期。 | 2020-01-01 … 2021-01-27 |
| `date_b` | — | Date of frame b. | b 帧的日期。 | 2020-01-05 … 2021-01-31 |
| `dt_d` | d | Time between the two frames. | 两帧之间的时间。 | 2.00001 … 7.9979 … 372 |
| `n_matched` | — | Stars matched after the clip. | 剔除后匹配的星数。 | 10 … 32 … 99 |
| `n_clipped` | — | Stars removed by the 5σ clip. | 被 5σ 剔除的星数。 | 0 … 0 … 3 |
| `rms_px` | px | rms distance of matched stars after the similarity fit. | 相似变换拟合后匹配星的均方根距离。 | 0.207537 … 0.539274 … 0.990778 |
| `rot_deg` | deg | Rotation of the similarity transform from a to b. | 从 a 到 b 的相似变换的转角。 | -1.14129 … -0.0209778 … 1.00556 |
| `scale` | — | Scale factor of the similarity transform. | 相似变换的尺度因子。 | 0.997921 … 0.999945 … 1.00102 |
| `sun_step_x_px` | px | x of the Sun's step among the stars from a to b, in frame a's pixels (consecutive pairs only; empty otherwise). | 从 a 到 b 太阳在恒星之间一步的 x 分量，以 a 帧像素计（只对相邻帧；其他为空）。 | -354.644 … -249.856 … -118.751 |
| `sun_step_y_px` | px | y of the same step (consecutive pairs only). | 同一步的 y 分量（只对相邻帧）。 | -34.0342 … -3.45628 … 44.6484 |

</details>

### `lasco_year_closure` · When the Sun returns to the same stars: 22 year-apart pairings · 太阳何时回到同一批恒星旁：22 个相隔一年的配对

Frames from January 2020 matched directly with frames about a year later on the same stars. Each pairing gives how far the Sun still is from its first place among those stars, and from that the time it took to return: one estimate of the sidereal year P. Their mean, 365.3351 d (σ 0.0060 d), is the value of P used in the study. Used in section 3.2; 22 rows.

2020 年 1 月的图像与约一年后的图像在同一批恒星上直接匹配。每个配对给出太阳离它在这些星之间的初始位置还差多远，并由此得到它回到原处所用的时间：恒星年 P 的一个估计。它们的平均 365.3351 天（σ 0.0060 天）就是本研究所用的 P。用于第 3.2 节；共 22 行。

**Source · 来源.** [SOHO/LASCO C3 white-light coronagraph frames, as served by Helioviewer in JPEG2000 (quicklook)](https://api.helioviewer.org/jp2/LASCO-C3/) · SOHO/LASCO C3 白光日冕仪图像，由 Helioviewer 以 JPEG2000 提供（快视图像）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. First frames E: frames 0–7 (2020-01-01 to 2020-01-29) that are not flipped. Later frames L: frames 330 to 400 days after frame 0 that are not flipped. Each (E, L) is matched directly on the distortion-corrected star positions (6 px bins, 1.5 px tolerance) and kept with at least 10 stars.
2. Offset: the Sun of L (its occulter centre) is mapped into E's star frame; its offset from E's Sun is resolved along the direction of the Sun's step from E to E+1 (u_px) and across it (cross_px).
3. P_d = t<sub>L</sub> − u / v − t<sub>E</sub>, with v the Sun's speed in the step E → E+1 (px per day): the Sun was at E's place u / v days before t<sub>L</sub>. Pairings with |u| / v > 8 d are dropped. P = mean of the 22 values; σ = their standard deviation ÷ √7, the number of distinct first frames.
4. These values use the similarity-level distortion (k₁ = −0.0287), not the bundle's. The interval stated for P (364.78–365.89 d) adds a floor of 0.52 d for the half-year term; it is not in this table.

<!-- -->

1. 首批帧 E：第 0–7 帧（2020-01-01 至 2020-01-29）中未翻转的。后来帧 L：第 0 帧之后 330 到 400 天、未翻转的帧。每个（E, L）在畸变改正后的恒星位置上直接匹配（6 像素分格，1.5 像素容差），至少 10 颗星才保留。
2. 偏移：把 L 帧的太阳（遮光板中心）映射到 E 帧的星场中；它相对 E 帧太阳的偏移分解为沿太阳从 E 到 E+1 那一步的方向（u_px）与垂直于它的方向（cross_px）。
3. P_d = t<sub>L</sub> − u / v − t<sub>E</sub>，v 是太阳在 E → E+1 那一步中的速度（像素/天）：太阳在 t<sub>L</sub> 之前 u / v 天位于 E 帧的位置。|u| / v > 8 天的配对舍去。P = 22 个值的平均；σ = 它们的标准差 ÷ √7（不同首批帧的个数）。
4. 这些值用的是相似变换层面的畸变（k₁ = −0.0287），不是整体平差的。P 的陈述区间（364.78–365.89 天）另加了半年项的下限 0.52 天，不在本表中。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `first_frame` | — | Frame E from January 2020 (index into lasco_frames). | 2020 年 1 月的 E 帧（lasco_frames 中的序号）。 | 0 … 2 … 6 |
| `later_frame` | — | Frame L about a year later. | 约一年后的 L 帧。 | 90 … 94 … 96 |
| `date_first` | — | Date of frame E. | E 帧的日期。 | 2020-01-01 … 2020-01-25 |
| `date_later` | — | Date of frame L. | L 帧的日期。 | 2020-12-26 … 2021-01-19 |
| `n_matched` | — | Stars matched between E and L. | E 与 L 之间匹配的星数。 | 25 … 48.5 … 99 |
| `rms_px` | px | rms of the match. | 匹配的均方根。 | 0.207537 … 0.489497 … 0.778609 |
| `u_px` | px | Offset of L's Sun from E's, along the Sun's path. | L 帧太阳相对 E 帧太阳的偏移，沿太阳路径方向。 | -368.769 … -84.5204 … 423.658 |
| `cross_px` | px | The same offset across the path. | 同一偏移，垂直于路径方向。 | -3.34041 … -0.892698 … 2.67103 |
| `P_d` | d | This pairing's estimate of the sidereal year. | 这一配对对恒星年的估计。 | 365.31 … 365.334 … 365.365 |

</details>

### `masn01_frames` · The turning sky: rotation angle of each MASN01 all-sky frame used for the stellar day · 转动的天空：用于恒星日的每幅 MASN01 全天图像的转角

The eleven all-sky frames (five on the night of 2024-01-10/11, six on later dates to January 2025) that gave the sky's rotation angle about the celestial pole. The fit of angle against time over 305 turns gives the stellar day T★ = 86 164.219 s (interval 86 163.11–86 165.33 s). One frame (2025-01-10) was dropped by the horizon check. Used in section 3.1; 11 rows. Licence: The MASN01 images are © University of Maryland (all rights reserved) and are not included. The values in this table are our own measurements read off those images; we claim no copyright in them and do not license them under CC BY 4.0. Use them with credit to MASN01, University of Maryland Astronomy Observatory, and to this study.

给出天空绕天极转角的 11 幅全天图像（2024-01-10/11 夜 5 幅，此后至 2025 年 1 月的日子 6 幅）。对 305 圈的转角与时间做拟合，得到恒星日 T★ = 86 164.219 秒（区间 86 163.11–86 165.33 秒）。其中一幅（2025-01-10）被地平线检验剔除。用于第 3.1 节；共 11 行。许可：MASN01 图像版权属马里兰大学（保留所有权利），本数据集不含这些图像。本表的数值是我们从这些图像上读出的测量值；我们不对其主张版权，也不以 CC BY 4.0 许可它们。使用时请注明 MASN01（马里兰大学天文台）与本研究。

**Source · 来源.** [MASN01 all-sky camera archive, University of Maryland (16-bit FITS frames)](https://mdallsky.astro.umd.edu/masn01-archive/) · MASN01 全天相机存档，马里兰大学（16 位 FITS 图像）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Raw input: the 16-bit pixels of MASN01 all-sky frames and two header keywords, DATE-OBS (the camera computer's UTC time at the start of the exposure) and EXPTIME. The header's CRVAL1/CRVAL2 (computed by the capture software from a sidereal-time formula) are never read.
2. Frame choice. Night 1: folder 2024-01-11, the frames nearest 01:00, 03:00, 05:00, 07:00 and 09:00 UTC. Pre-registered later slots: the frame nearest 05:00 UTC on 2024-01-12, 2024-01-14, 2024-02-10, 2024-04-10, 2024-07-10, 2024-10-10 and 2025-01-10; a missing folder or fewer than 30 matched stars moves to the next day (up to 3 tries). Amendment 5a, written before those frames were fetched: one frame in each of 2024-03, 05, 06, 08, 09 and 11, the first day from the 10th to the 20th whose frame nearest 05:00 UTC is followed by the next frame at least 30 s later (a long automatic exposure, i.e. a dark sky), with no replacement. At most 20 frames were fetched.
3. Stars in each frame: local median background and 1.4826 × median absolute deviation in a 15 px box; peaks at least 8σ above it, centred by a 2-D Gaussian fit; saturated sources (≥ 98 % of the frame's maximum) and sources within 20 px of the image edge dropped; at most 400 kept; then only those within 70° of the zenith. n_sources counts these.
4. Night 1 (our fit; the sky as a rigid sphere). A grid search seeded only by the clock's day, 86 400 s, finds a rough start (zenith pixel within 20 px of the image centre, focal length 0.91, 0.95 or 1 × the value for a 180° field across the short side, pole 10–80° from the optical axis; 48 matches). The five frames are then fitted together: camera model (zenith pixel, focal length, radial lens terms), the rotation axis (two angles), one rotation angle per frame (frame 0 = 0) and each star's position on the sphere: 129 stars, rms 0.28 px. phi_rad of the night-1 rows comes from this fit.
5. Later frames (our fit). With the camera model, the axis and the star positions of night 1 held, the rotation angle and a small camera tilt are searched in a window of ±(5σ of the prediction + 3°) around the angle predicted from all earlier frames, then refined with one 5σ clip (n_matched, n_clipped, rms_px). A frame is accepted only if the prediction's 5σ is below 0.2 turns (so the whole number of turns is certain) and at least 30 stars match. phi_rad is the accumulated angle (it does not wrap at 2π).
6. The camera's own turning (measured from the horizon). Strong edges in the horizon band (78–92° from the zenith) of night 1's first frame are registered in 3-D against each later frame. The component of that rotation along the pole axis gives horizon_m_rad (= −along, the correction to φ); the component across the axis is compared with what the stars show (horizon_across_deg). A frame whose across-axis disagreement exceeds 5 × the median (0.93°) is dropped: 2025-01-10 (1.22°).
7. Fit of the stellar day (our fit). φ = −2π (dt + α (E − E₁)) / T + 2π n + m, with E the exposure time and E₁ that of the first frame; T and α by weighted least squares, n the nearest whole number of turns. Each later frame's σ is √(σ<sub>φ</sub>² + σ<sub>m</sub>²), σ<sub>m</sub> = 0.178° (the larger of two estimates of the horizon's error along the axis). Result: T★ = 86 164.219 s, α = −1.02 ± 0.22, χ² = 8 for 8 degrees of freedom. norm_resid = (φ − model) / σ.

<!-- -->

1. 原始输入：MASN01 全天相机图像的 16 位像素，以及头部的两个关键字 DATE-OBS（相机电脑记录的曝光开始时刻，UTC）与 EXPTIME。头部的 CRVAL1/CRVAL2（采集软件用恒星时公式算出）从不读取。
2. 帧的选择。第 1 夜：2024-01-11 文件夹中最接近 01:00、03:00、05:00、07:00、09:00 UTC 的帧。预注册的后来时段：2024-01-12、2024-01-14、2024-02-10、2024-04-10、2024-07-10、2024-10-10 与 2025-01-10 最接近 05:00 UTC 的帧；文件夹缺失或匹配到的星少于 30 颗时改用下一天（最多 3 次）。修订 5a（在取得这些帧之前写下）：在 2024 年 3、5、6、8、9、11 月各取一帧，取每月 10 日到 20 日中第一个这样的日子：最接近 05:00 UTC 的帧之后的下一帧至少相隔 30 秒（自动长曝光，即天空已暗），不替补。总共至多取 20 帧。
3. 每帧的星：15 像素方框内的局部中位背景与 1.4826 × 中位绝对偏差；高出背景至少 8σ 的峰，用二维高斯拟合定中心；去掉饱和源（≥ 该帧最大值的 98 %）与离图像边缘 20 像素以内的源；至多保留 400 个；再只取离天顶 70° 以内的。n_sources 是其个数。
4. 第 1 夜（我们的拟合；把天空当作刚性球）。只以钟表的一天 86 400 秒为起点的网格搜索给出粗略起点（天顶像素离图像中心 20 像素以内，焦距为横跨短边 180° 视场之值的 0.91、0.95 或 1 倍，天极离光轴 10–80°；48 个匹配）。然后五帧一起拟合：相机模型（天顶像素、焦距、径向镜头项）、转轴（两个角）、每帧一个转角（第 0 帧为 0）以及每颗星在球面上的位置：129 颗星，均方根 0.28 像素。第 1 夜各行的 phi_rad 来自这个拟合。
5. 后来的帧（我们的拟合）。固定第 1 夜的相机模型、转轴与恒星位置，在由此前所有帧预测的转角附近 ±（预测的 5σ + 3°）的窗口内搜索转角与相机的小倾斜，再剔除一次 5σ 后细化（n_matched、n_clipped、rms_px）。只有预测的 5σ 小于 0.2 圈（整圈数因而确定）且匹配星至少 30 颗时才接受该帧。phi_rad 是累计转角（不在 2π 处折回）。
6. 相机自身的转动（由地平线测得）。把第 1 夜第一帧地平线带（离天顶 78–92°）中的强边缘与每个后来的帧做三维配准。这个转动沿极轴的分量给出 horizon_m_rad（= −沿轴分量，对 φ 的改正）；垂直于极轴的分量与恒星所示的比较（horizon_across_deg）。垂直方向的不一致超过其中位数 5 倍（0.93°）的帧被剔除：2025-01-10（1.22°）。
7. 恒星日的拟合（我们的拟合）。φ = −2π (dt + α (E − E₁)) / T + 2π n + m，E 为曝光时间，E₁ 为第一帧的曝光时间；T 与 α 用加权最小二乘，n 取最近的整圈数。每个后来帧的 σ 为 √(σ<sub>φ</sub>² + σ<sub>m</sub>²)，σ<sub>m</sub> = 0.178°（地平线沿轴误差两种估计中较大的）。结果：T★ = 86 164.219 秒，α = −1.02 ± 0.22，自由度 8 时 χ² = 8。norm_resid = (φ − 模型) / σ。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `label` | — | 'night1-0' … 'night1-4' for night 1, otherwise the date of the frame. | 第 1 夜为“night1-0”…“night1-4”，其他为该帧的日期。 | 11 distinct; most common: night1-0 (1), night1-1 (1), night1-2 (1), night1-3 (1) |
| `file_name` | — | MASN01 FITS file name. | MASN01 FITS 文件名。 | 11 distinct; most common: MASN01-2024-01-11T00-59-53-217Z.fits (1), MASN01-2024-01-11T03-00-05-165Z.fits (1), MASN01-2024-01-11T05-00-10-827Z.fits (1), MASN01-2024-01-11T07-00-14-424Z.fits (1) |
| `date_obs_utc` | — | DATE-OBS from the header (start of exposure, UTC). | 头部的 DATE-OBS（曝光开始，UTC）。 | 2024-01-11 00:59:53.217 … 2025-01-10 04:59:59.368 |
| `selection` | — | Why the frame was taken: 'night 1', 'pre-registered' or 'amendment 5a'. | 取这一帧的依据：“night 1”、“pre-registered”或“amendment 5a”。 | 3 distinct; most common: night 1 (5), pre-registered (3), amendment 5a (3) |
| `exptime_s` | s | Exposure time (EXPTIME). | 曝光时间（EXPTIME）。 | 15.274 … 41.979 … 82.976 |
| `dt_s` | s | DATE-OBS minus that of the first night-1 frame. | DATE-OBS 减去第 1 夜第一帧的 DATE-OBS。 | 0 … 100791 … 3.15504e+07 |
| `phi_rad` | rad | Accumulated rotation angle of the sky about the pole relative to the first frame (negative as time increases). | 天空绕天极相对第一帧的累计转角（随时间增加为负）。 | -2300.68 … -7.35216 … 0 |
| `sigma_phi_rad` | rad | 1σ of phi_rad from the star fit (10⁻⁹ for the reference frame). | 由恒星拟合得到的 phi_rad 的 1σ（参考帧为 10⁻⁹）。 | 1e-09 … 0.000557449 … 0.00129731 |
| `horizon_m_rad` | rad | Correction for the camera's own turning about the pole axis, from the horizon (0 on night 1). | 由地平线测得的相机绕极轴自身转动的改正（第 1 夜为 0）。 | -0.0084972 … 0 … 0.0085353 |
| `n_sources` | — | Point sources within 70° of the zenith. | 离天顶 70° 以内的点源数。 | 32 … 210 … 274 |
| `n_matched` | — | Stars matched to night 1's catalogue (later frames only). | 与第 1 夜星表匹配的星数（只对后来的帧）。 | 33 … 87.5 … 115 |
| `n_clipped` | — | Stars removed by the 5σ clip (later frames only). | 被 5σ 剔除的星数（只对后来的帧）。 | 0 … 1.5 … 2 |
| `rms_px` | px | rms of matched stars after the angle fit (later frames only). | 转角拟合后匹配星的均方根（只对后来的帧）。 | 0.227817 … 0.309559 … 0.732052 |
| `horizon_across_deg` | deg | Disagreement between stars and horizon in the camera's turning across the pole axis (later frames only). | 恒星与地平线在相机垂直于极轴的转动上的不一致（只对后来的帧）。 | 0.124568 … 0.186051 … 1.22163 |
| `horizon_along_deg` | deg | The horizon's measure of the camera's turning along the pole axis (later frames only). | 地平线测得的相机沿极轴的转动（只对后来的帧）。 | -0.489037 … -0.100578 … 0.486854 |
| `used_in_fit` | — | False for the frame dropped by the horizon check. | 被地平线检验剔除的帧为 False。 | 2 distinct; most common: True (10), False (1) |
| `norm_resid` | — | Normalised residual of the final fit (empty if not used). | 最终拟合的归一化残差（未使用的帧为空）。 | -1.02367 … 0.020852 … 2.50431 |

</details>

### `masn01_frames_tried` · Every later MASN01 frame tried, and what happened to it · 尝试过的每一个后来 MASN01 帧，以及它的结果

The log of frame selection after night 1: for each slot and candidate day, whether the archive folder existed, whether the frame met the dark-sky rule, how many stars it matched, and whether it was used. Six of the 25 attempts were used (one of them later dropped by the horizon check; see masn01_frames). Used in section 3.1; 25 rows. Licence: The MASN01 images are © University of Maryland (all rights reserved) and are not included. The values in this table are our own measurements read off those images; we claim no copyright in them and do not license them under CC BY 4.0. Use them with credit to MASN01, University of Maryland Astronomy Observatory, and to this study.

第 1 夜之后选帧的记录：对每个时段与候选日，存档文件夹是否存在、该帧是否满足暗天规则、匹配了多少颗星、是否被采用。25 次尝试中有 6 次被采用（其中一帧后来被地平线检验剔除；见 masn01_frames）。用于第 3.1 节；共 25 行。许可：MASN01 图像版权属马里兰大学（保留所有权利），本数据集不含这些图像。本表的数值是我们从这些图像上读出的测量值；我们不对其主张版权，也不以 CC BY 4.0 许可它们。使用时请注明 MASN01（马里兰大学天文台）与本研究。

**Source · 来源.** [MASN01 all-sky camera archive, University of Maryland (16-bit FITS frames)](https://mdallsky.astro.umd.edu/masn01-archive/) · MASN01 全天相机存档，马里兰大学（16 位 FITS 图像）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Raw input: the 16-bit pixels of MASN01 all-sky frames and two header keywords, DATE-OBS (the camera computer's UTC time at the start of the exposure) and EXPTIME. The header's CRVAL1/CRVAL2 (computed by the capture software from a sidereal-time formula) are never read.
2. Frame choice. Night 1: folder 2024-01-11, the frames nearest 01:00, 03:00, 05:00, 07:00 and 09:00 UTC. Pre-registered later slots: the frame nearest 05:00 UTC on 2024-01-12, 2024-01-14, 2024-02-10, 2024-04-10, 2024-07-10, 2024-10-10 and 2025-01-10; a missing folder or fewer than 30 matched stars moves to the next day (up to 3 tries). Amendment 5a, written before those frames were fetched: one frame in each of 2024-03, 05, 06, 08, 09 and 11, the first day from the 10th to the 20th whose frame nearest 05:00 UTC is followed by the next frame at least 30 s later (a long automatic exposure, i.e. a dark sky), with no replacement. At most 20 frames were fetched.
3. Outcomes as recorded by the run: 'archive folder missing'; 'gap … s < 30.0 s (not fetched)' (amendment 5a's dark-sky rule failed, frame not downloaded); 'N matched stars < 30' (fetched, too few stars matched night 1's catalogue; n_sources and exptime_s are given for these); 'used'. The 2024-10-10 frame (25 stars) was not replaced because the cap of 20 frames had been reached.

<!-- -->

1. 原始输入：MASN01 全天相机图像的 16 位像素，以及头部的两个关键字 DATE-OBS（相机电脑记录的曝光开始时刻，UTC）与 EXPTIME。头部的 CRVAL1/CRVAL2（采集软件用恒星时公式算出）从不读取。
2. 帧的选择。第 1 夜：2024-01-11 文件夹中最接近 01:00、03:00、05:00、07:00、09:00 UTC 的帧。预注册的后来时段：2024-01-12、2024-01-14、2024-02-10、2024-04-10、2024-07-10、2024-10-10 与 2025-01-10 最接近 05:00 UTC 的帧；文件夹缺失或匹配到的星少于 30 颗时改用下一天（最多 3 次）。修订 5a（在取得这些帧之前写下）：在 2024 年 3、5、6、8、9、11 月各取一帧，取每月 10 日到 20 日中第一个这样的日子：最接近 05:00 UTC 的帧之后的下一帧至少相隔 30 秒（自动长曝光，即天空已暗），不替补。总共至多取 20 帧。
3. 运行记录的结果：“archive folder missing”（存档文件夹缺失）；“gap … s < 30.0 s (not fetched)”（不满足修订 5a 的暗天规则，未下载）；“N matched stars < 30”（已下载，但与第 1 夜星表匹配的星太少；这些行给出 n_sources 与 exptime_s）；“used”（采用）。2024-10-10 的帧（25 颗星）没有替补，因为已达 20 帧的上限。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `slot` | — | The slot the attempt belongs to (its nominal date). | 该次尝试所属的时段（名义日期）。 | 2024-01-12 … 2025-01-10 |
| `day` | — | Archive folder (day) tried. | 尝试的存档文件夹（日期）。 | 2024-01-12 … 2025-01-10 |
| `file_name` | — | Frame nearest 05:00 UTC, if one was examined. | 若检查过帧，则为最接近 05:00 UTC 的帧。 | 15 distinct; most common: MASN01-2024-01-12T04-59-44-123Z.fits (1), MASN01-2024-01-14T05-00-37-276Z.fits (1), MASN01-2024-03-11T04-59-38-308Z.fits (1), MASN01-2024-04-10T05-00-03-719Z.fits (1) |
| `outcome` | — | What happened, as logged by the run. | 运行记录的结果。 | 14 distinct; most common: used (6), archive folder missing (4), 2 matched stars < 30 (3), 0 matched stars < 30 (2) |
| `used` | — | True if the frame entered the stellar-day fit. | 该帧进入恒星日拟合时为 True。 | 2 distinct; most common: False (19), True (6) |
| `n_sources` | — | Point sources within 70° of the zenith (rejected fetched frames only). | 离天顶 70° 以内的点源数（只对下载后未采用的帧）。 | 18 … 50 … 272 |
| `exptime_s` | s | Exposure time (rejected fetched frames only). | 曝光时间（只对下载后未采用的帧）。 | 3.755 … 13.711 … 40.485 |

</details>

### `hmi_daily_radius` · The Sun's radius in SDO/HMI pixels, daily over 2020 · 2020 年每天 SDO/HMI 图像中以像素计的太阳半径

The Sun's measured radius in pixels in one SDO/HMI continuum image a day (00:00 TAI) over 2020. Its largest value (early January) over its smallest (early July), 1.0341, is the ratio of the Sun's largest to smallest distance, without any ephemeris. Used in section 9; 364 rows.

2020 年每天一幅 SDO/HMI 连续谱图像（00:00 TAI）中测得的以像素计的太阳半径。最大值（1 月初）与最小值（7 月初）之比 1.0341，就是太阳最远与最近距离之比，不用任何历表。用于第 9 节；共 364 行。

**Source · 来源.** [SDO/HMI image keywords from the Joint Science Operations Center (JSOC), series hmi.Ic_720s](http://jsoc.stanford.edu/) · 联合科学运行中心（JSOC）提供的 SDO/HMI 图像关键字，序列 hmi.Ic_720s

<details><summary><b>Preprocessing · 预处理</b></summary>

1. One JSOC keyword query (jsoc_info, op=rs_list) for series hmi.Ic_720s, 2020.01.01_00:00:00_TAI, 366 records at one per day, keys T_REC, RSUN_OBS, CDELT1, DSUN_OBS, QUALITY. No image is downloaded.
2. Records with QUALITY ≠ 0, or with a missing, non-finite or non-positive RSUN_OBS, CDELT1 or DSUN_OBS, are dropped: 364 days remain.
3. r_px = RSUN_OBS / CDELT1, rounded to 10⁻⁵ px. By the JSOC keyword documentation, for HMI CDELT1 is computed from R_SUN (the limb fit on each image), DSUN_OBS and RSUN_REF, and RSUN_OBS = arcsin(RSUN_REF / DSUN_OBS), so the ratio equals R_SUN, the radius measured by HMI's limb fit, and the ephemeris distance cancels. The value is therefore a pipeline product (HMI's limb fit), not our own measurement.
4. Kept raw: the study uses the largest and smallest daily values (1936.683 px on 2020-01-05, 1872.883 px on 2020-07-05), with floors for daily sampling, limb-fit scatter and SDO's offset from the geocentre, to bound the ratio: 1.0310–1.0371.

<!-- -->

1. 一次 JSOC 关键字查询（jsoc_info，op=rs_list）：序列 hmi.Ic_720s，从 2020.01.01_00:00:00_TAI 起每天一条，共 366 条，关键字 T_REC、RSUN_OBS、CDELT1、DSUN_OBS、QUALITY。不下载任何图像。
2. 剔除 QUALITY ≠ 0，或 RSUN_OBS、CDELT1、DSUN_OBS 缺失、非有限或非正的记录：剩 364 天。
3. r_px = RSUN_OBS / CDELT1，取到 10⁻⁵ 像素。按 JSOC 关键字文档，HMI 的 CDELT1 由 R_SUN（对每幅图像的边缘拟合）、DSUN_OBS 与 RSUN_REF 算出，而 RSUN_OBS = arcsin(RSUN_REF / DSUN_OBS)，所以这个比值等于 R_SUN，即 HMI 边缘拟合测得的半径，历表距离相互抵消。因此这个值是管线产品（HMI 的边缘拟合），不是我们自己的测量。
4. 保留原值：研究用每日值中的最大与最小（2020-01-05 的 1936.683 像素、2020-07-05 的 1872.883 像素），加上每日抽样、边缘拟合离散与 SDO 偏离地心的下限，给出比值的范围：1.0310–1.0371。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `t_rec` | — | JSOC record time T_REC (TAI), as returned. | JSOC 记录时刻 T_REC（TAI），原样。 | 364 distinct; most common: 2020.01.01_00:00:00_TAI (1), 2020.01.02_00:00:00_TAI (1), 2020.01.03_00:00:00_TAI (1), 2020.01.04_00:00:00_TAI (1) |
| `date` | — | Date of the record. | 记录的日期。 | 2020-01-01 … 2020-12-31 |
| `r_px` | px | The Sun's radius in HMI pixels, RSUN_OBS / CDELT1 (= HMI's limb-fit R_SUN). | 以 HMI 像素计的太阳半径，RSUN_OBS / CDELT1（= HMI 边缘拟合的 R_SUN）。 | 1872.88 … 1903.35 … 1936.68 |

</details>

### `pulsar_residuals` · PSR J1730−2304: arrival-time residuals of the gravity-free model (the run that stopped) · PSR J1730−2304：不含引力模型的到达时间残差（停止了的那次运行）

Residuals of 613 pulse arrival times of the millisecond pulsar J1730−2304 (IPTA DR2, 1994–2014) after the pre-registered fit in which the Earth's path enters only as free yearly, monthly and slow terms, with no law of motion. The residuals are 2.57 ms rms and up to 28.2 ms (3.5 pulse periods), so this route stopped: a single 5σ clip would remove 2.28 % of the points, above the 2 % limit. The table shows what such a model leaves at this sampling. Used in section 6.6; 613 rows.

毫秒脉冲星 J1730−2304 的 613 个脉冲到达时间（IPTA DR2，1994–2014）在预注册拟合之后的残差。这个拟合中地球的路径只以自由的周年、月与缓慢项进入，不含任何运动定律。残差均方根 2.57 毫秒，最大 28.2 毫秒（3.5 个脉冲周期），因此这条路线停止了：一次 5σ 剔除会去掉 2.28 % 的点，超过 2 % 的上限。这张表展示了这样的模型在这种抽样下留下了什么。用于第 6.6 节；共 613 行。

**Source · 来源.** [International Pulsar Timing Array Data Release 2 (IPTA DR2), VersionA, PSR J1730−2304: arrival-time files (.tim) and the timing solution (.par, search start only)](https://gitlab.com/IPTA/DR2); [tempo2 observatory file observatories.dat (ITRF positions of the radio telescopes) and its aliases](https://bitbucket.org/psrsoft/tempo2); [IERS Bulletin C leap-second table Leap_Second.dat (TAI − UTC)](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat); [JPL Horizons: the Earth's position relative to the solar-system barycentre (used only to number the pulses at the start of the pulsar fit)](https://ssd.jpl.nasa.gov/horizons/) · 国际脉冲星计时阵列第二次数据发布（IPTA DR2），VersionA，PSR J1730−2304：到达时间文件（.tim）与计时解（.par，只作搜索起点）；tempo2 的台站文件 observatories.dat（射电望远镜的 ITRF 位置）及其别名表；IERS C 公报闰秒表 Leap_Second.dat（TAI − UTC）；JPL Horizons：地球相对太阳系质心的位置（只在脉冲星拟合开始时用来给脉冲编号）

<details><summary><b>Preprocessing · 预处理</b></summary>

1. Arrival times: all ten .tim files of IPTA DR2 VersionA for J1730−2304 (Effelsberg ×3, Jodrell Bank ×2, Nançay ×3, the Parkes PPTA legacy file and the dr1dr2 file): 648 TOAs in 18 systems. Lines whose first word is C or CC are comments; TIME offsets are added and -padd flags kept, as tempo2 does. A TOA is a product of each observatory's template matching, in the station's UTC, with an error. tempo2's station clock corrections (microseconds) are not applied.
2. Time scale: TT = UTC + (TAI − UTC) + 32.184 s, with TAI − UTC from the IERS leap-second table. mjd_tt is this TT as a Modified Julian Date.
3. Pulse numbering (search start only). With the DR2 timing solution (.TDB.par: spin frequency, its derivative, dispersion measure, position) and JPL Horizons' Earth positions relative to the solar-system barycentre, each TOA's predicted phase is computed, each system's offset removed by a circular mean, and the pulse number N set to the nearest integer (all within 0.11 pulse, rms 0.0084). This is the only use of the .par file and of JPL.
4. The model (no law of motion; README 4.8). With N fixed, the arrival time minus the emission time of pulse N under the nominal spin is fitted by least squares as: a phase offset and spin terms; Legendre polynomials of degree 3–10 over the span (slow motion); harmonics 1–6 of a free yearly period, each with a linear slope in time; harmonics 1–2 of a free monthly period; the daily term −(site · n̂)/c, with station positions from tempo2's observatories.dat turned by the Earth rotation angle (UT1 ≈ UTC) and n̂ the .par direction corrected by two fitted angles and their slopes; a dispersion term D/f²; one offset per system after the first; and further sinusoids found in the residuals (periodogram 20 d to 4 yr, added while the amplitude exceeds 5σ, at most 20; 13 were found).
5. The Sun's passage is placed from the data (day 348.1 of the year, where the yearly delay is largest); the 35 TOAs within ±15 d of it each year are dropped (solar wind), leaving 613. Weights are 1/σ², each system's errors scaled once so that its χ²/dof = 1; the frequencies are refined and the model refitted.
6. resid_ms = observed arrival time minus the fitted model, before any clipping; positive means late. The route stops here: a single 5σ clip (1.4826 × median absolute deviation of the normalised residuals) would remove 2.28 % > 2 %, and 13.5 % of residuals exceed a quarter of the pulse period. A test with JPL's noise-free Earth in place of the arrival times gave the same stop, so it is a property of this model at about 30 arrival times a year, not of the data. The system label of each TOA was not saved, so it is not in this table.
7. resid_pulse_periods = resid_ms divided by the pulse period 8.12280 ms (1/F0 from the .par file); beyond_quarter_pulse = |resid_pulse_periods| > 0.25.

<!-- -->

1. 到达时间：IPTA DR2 VersionA 中 J1730−2304 的全部十个 .tim 文件（Effelsberg 3 个、Jodrell Bank 2 个、Nançay 3 个、Parkes 的 PPTA 旧文件与 dr1dr2 文件）：648 个到达时间，18 个系统。首词为 C 或 CC 的行是注释；TIME 偏移相加，-padd 标记保留，与 tempo2 的做法相同。到达时间是各台站模板匹配的产品，以台站的 UTC 计，附误差。不应用 tempo2 的台站时钟改正（微秒级）。
2. 时间尺度：TT = UTC + (TAI − UTC) + 32.184 秒，TAI − UTC 取自 IERS 闰秒表。mjd_tt 是以简化儒略日表示的这个 TT。
3. 脉冲编号（只作搜索起点）。用 DR2 的计时解（.TDB.par：自转频率及其导数、色散量、位置）和 JPL Horizons 给出的地球相对太阳系质心的位置，计算每个到达时间的预测相位，用圆周平均去掉每个系统的偏移，脉冲号 N 取最近的整数（全部在 0.11 个脉冲以内，均方根 0.0084）。这是 .par 文件与 JPL 唯一的用处。
4. 模型（不含运动定律；README 4.8）。N 固定后，用最小二乘拟合“到达时间减去名义自转下第 N 个脉冲的发射时间”，模型为：相位偏移与自转项；跨整个时段的 3–10 阶勒让德多项式（缓慢运动）；自由周年周期的 1–6 次谐波，每个都带随时间的线性斜率；自由月周期的 1–2 次谐波；周日项 −(台站矢量 · n̂)/c，台站位置取自 tempo2 的 observatories.dat，按地球自转角转动（UT1 ≈ UTC），n̂ 为 .par 中的方向加上两个拟合角及其斜率的改正；色散项 D/f²；第一个系统之外每个系统一个偏移；以及在残差中找到的其他正弦项（周期图 20 天到 4 年，振幅超过 5σ 就加入，至多 20 个；找到 13 个）。
5. 太阳经过的日子由数据确定（一年中第 348.1 天，此时周年延迟最大）；每年在其前后 ±15 天内的 35 个到达时间被剔除（太阳风），剩 613 个。权重为 1/σ²，每个系统的误差缩放一次使其 χ²/dof = 1；细化各频率后重新拟合。
6. resid_ms = 观测到达时间减去拟合模型，未做任何剔除；正值表示偏晚。路线在此停止：一次 5σ 剔除（归一化残差的 1.4826 × 中位绝对偏差）会去掉 2.28 % > 2 %，且 13.5 % 的残差超过四分之一个脉冲周期。用 JPL 的无噪声地球代替到达时间所做的检验得到同样的停止，所以这是该模型在每年约 30 个到达时间下的性质，而不是数据的性质。每个到达时间的系统标签没有保存，所以不在本表中。
7. resid_pulse_periods = resid_ms 除以脉冲周期 8.12280 毫秒（.par 文件中的 1/F0）；beyond_quarter_pulse = |resid_pulse_periods| > 0.25。

</details>

<details><summary><b>Columns · 字段</b></summary>

| column · 列 | unit · 单位 | meaning | 含义 | range or values · 范围或取值 |
|---|---|---|---|---|
| `mjd_tt` | d | Arrival time as a Modified Julian Date in TT. | 到达时间，以 TT 的简化儒略日表示。 | 49421.9 … 54588.1 … 56830.9 |
| `resid_ms` | ms | Arrival time minus the fitted gravity-free model. | 到达时间减去拟合的不含引力模型。 | -14.1257 … -0.0691861 … 28.2083 |
| `resid_pulse_periods` | — | The residual in units of the pulse period (8.12280 ms). | 以脉冲周期（8.12280 毫秒）为单位的残差。 | -1.73902 … -0.00851752 … 3.47273 |
| `beyond_quarter_pulse` | — | True if the residual exceeds a quarter of the pulse period. | 残差超过四分之一个脉冲周期时为 True。 | 2 distinct; most common: False (530), True (83) |

</details>

<!-- datasets:end -->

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
