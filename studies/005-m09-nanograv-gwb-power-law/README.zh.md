# M9 NANOGrav 15 年引力波背景：由 KDE 自由谱拟合幂律振幅与谱指数

> English: [README.md](README.md)。以英文 `README.md` 为准（预注册与判据的权威文本）；本文件是它的中文译本，节号与表格一一对应，英文改动时在同一个 PR 中同步修改。网页在线版：[https://sudoghut.github.io/astrolab/studies/005-m09-nanograv-gwb-power-law/web/](https://sudoghut.github.io/astrolab/studies/005-m09-nanograv-gwb-power-law/web/)。

> 第 1–4 节写于 2026-11-14，在 run.py 之前、获取任何数据之前
> （预注册（pre-registration）；由 Wiki 文章
> [Study-005](https://github.com/sudoghut/astrolab/blob/main/docs/wiki/Study-005-nanograv-gwb-power-law.md)
> 第三部分与设计计划 014 导出）。之后对它们的修改必须附带日期说明。

## 1. 问题

Agazie 等人 2023（NANOGrav，ApJL 951, L8，arXiv:2306.16213；"L8"）报告了
引力波背景（GWB, gravitational-wave background）在 γ = 13/3 时的振幅 A = 2.4 (+0.7/−0.6) × 10⁻¹⁵（中位数，90%
可信区间（credible interval）），以及 γ 自由时 A = 6.4 (+4.2/−2.7) × 10⁻¹⁵、γ = 3.2 ± 0.6（中位数，5–95%），
并称 γ = 13/3 "included in the 99% credible region"。他们说这些振幅 "are compatible
with astrophysical expectations"，即与超大质量黑洞双星（SMBHB, supermassive black-hole binaries）产生的 GWB 的预期相容，
并指向配套论文 L37（arXiv:2306.16220）。利用公开的 KDE（核密度估计，kernel density estimation）自由谱（free spectrum）
表示（Lamb、Taylor & van Haasteren 2023，arXiv:2303.15442），只用 numpy：

1. **R1.** 我们在 γ = 13/3 时得到的 log10 A 后验（posterior）与 L8 的区间是否相容？
2. **R2（在近似似然下的比较，不是复现）.** γ 自由时，最小的二维 HPD（最高后验密度，highest posterior density）区域在
   什么可信水平 q 上触及 γ = 13/3？
3. **R2b（重叠汇总，不是相容性检验）.** L37 表 A1 中有多少条文献
   预言与我们 A 的 90% 可信区间重叠（这是 Lean 的 `NUM` 前提
   `num_overlap`），又有多少条包含我们的中位数？
4. **R3（描述性）.** R1 与 R2 在 2026 年的数据产品 v2.0.0
   （修复了采样器（sampler）缺陷）与 2023 年的 v1.1.0 之间变化多少？
5. **R4（描述性）.** 带低频转折（turnover）的幂律相对于
   γ = 13/3 幂律的贝叶斯因子（Bayes factor）。

Lean 论证（`argument/`）针对的是 L8 关于振幅的那句话。本研究检验其 `NUM`
前提（路径 1），并通过 R1 检验振幅输入（`stat_amp`）；不检验两个缺口
（`gap_overlap`、`gap_repr`），也不检验路径 2（holodeck 星族）。

## 2. 假设与判据

容差在此固定，看到结果后不再更改。每条判据都报告
判决、数值，以及我们对任何失败的解释。

**有效性（先于任何判据）。** 对一个数据产品，第 4 节第 1 步的结构检查（文件齐全、
数组形状一致、第一个频率在 1% 以内等于 1/T（T = 16.03 yr）、网格
均匀）必须通过，并且每个后验都必须有限且可归一化。
边缘规则适用于 R1 中的 log10 A、R2 中的 log10 A 与 γ，R3 同样，R4 中只适用于 log10 A：
在这些参数各自先验范围最外侧的 1% 内，后验质量必须少于 1%
（否则结果是由网格或先验边界驱动的）。在 R4 中，κ
与 f<sub>b</sub> 先验边界处出现质量是预期之中的（κ → 0 以及 f<sub>b</sub> 低于 f₁ 会使转折失效），只作报告，不作为
"不可评估"的理由。如果某项检查失败，所有依赖它的判据
都报告为 **not evaluable**（不可评估），并说明原因。

振幅：Ã、A₅ 与 A₉₅ 分别是 x = log10 A 的中位数与 5/95% 分位数的 10^x。

**R1（振幅，γ = 13/3；v2.0.0，14 个频率）。** x = log10 A 的参考分布 q(x)：
以中位数固定的两段半正态分布（two-piece half-normal），m = log10(2.4e-15)，
σ<sub>lo</sub> = (m − log10(1.8e-15))/1.645，σ<sub>hi</sub> = (log10(3.1e-15) − m)/1.645，密度在 x < m 时为
φ((x − m)/σ<sub>lo</sub>)/σ<sub>lo</sub>，在 x ≥ m 时为 φ((x − m)/σ<sub>hi</sub>)/σ<sub>hi</sub>（每侧概率各为
0.5，因此其 5/50/95% 分位数按构造就是 L8 的）。在 R1 网格上计算我们的后验 p 与 q 之间的
Hellinger 距离 H = sqrt(1 − ∫ sqrt(p q) dx)（两者都在网格上归一化）。若 H < 0.15 则为 **consistent with L8's interval**（与 L8 的区间相容）；否则为 **differs**（不同）。该阈值是
获取数据之前的选择（计划 014：Lamb+2023 在 NG12.5 上用自由谱重新拟合得到 H = 0.13，
一维 log10 A 边缘分布为 0.06，100 次模拟的二维 H 中位数为 0.26）。我们的中位数
与 5/95% 分位数相对于 2.4/1.8/3.1 × 10⁻¹⁵ 的比较是描述性的。

**R2（谱指数；v2.0.0，14 个频率）。** q = 二维密度超过其沿直线 γ = 13/3 的最大值的区域
的后验质量（第 4 节第 4 步）。结果就是 q 本身。
描述性分类（项目约定，始终如此标注）：q 在 [0.95, 0.997] 内为 "same
order as L8's stated tension"（与 L8 所述张力同量级）；q < 0.95 为 "weaker"（更弱）；q > 0.997 为 "stronger"（更强）。描述性内容：A 与 γ 边缘分布的中位数和
5–95% 分位数，与 L8 的 6.4 (+4.2/−2.7) × 10⁻¹⁵ 和 3.2 ± 0.6 比较；
γ = 13/3 的一维 HPD 水平；以及用 "≥" 代替 ">" 计算的 q（与 p* 相等的格点；
似然是直方图查表，因此可能出现完全相等）。

**R2b（表 A1 重叠汇总；除 Lean 绑定外均为描述性）。** 用我们 R1 的中位数 Ã
与 90% 区间 [A₅, A₉₅]：对表 A1 中第 16/84 百分位为 [P16, P84] 的每一行
（闭区间），若 A₅ ≤ P84 且 P16 ≤ A₉₅ 则为重叠；若 P16 ≤ Ã ≤ P84 则为包含中位数。
各行按所列计数（24 行；完全相同的 Rasskazov & Merritt 与 Dvorkin &
Barausse 两行分别计数），并同时报告合并相同行之后的计数。
受 Lean `NUM` 前提约束：`n_models_overlap_ci90 >= 1`。如果不成立，则 Lean `NUM`
绑定失败并予以报告；此时论证的路径 1 在我们的数据上不成立。

**R3（数据版本；描述性）。** 在 v1.1.0 上重复 R1 与 R2；报告中位数、
分位数与 q 的变化，以及两个 R1 后验之间的 Hellinger 距离。

**R4（谱形；描述性）。** 转折模型（第 4 节第 6 步）相对于
γ = 13/3 幂律的 ln 贝叶斯因子，两者都在各自先验上做网格积分。依赖先验
（L11 有此提醒）；不作判决。

## 3. 数据（附大小估计）

| 输入 | 来源（服务 / URL） | 选择 | 预估行数 / 大小 |
|---|---|---|---|
| NANOGrav 15 年 KDE 自由谱 v2.0.0（主） | Zenodo 记录 21844115，`ceffyl_data.zip`，通过 `ctx.http` | HD 相关的 30 频率自由谱（`30f_fs{hd}_ceffyl`：`freqs.npy`、`log10rhogrid.npy`、`density.npy`） | 3.0 MB zip；数组约 30 × （网格 ≲ 10³）个浮点数 |
| NANOGrav 15 年 KDE 自由谱 v1.1.0（仅用于 R3） | Zenodo 记录 10344086，`NANOGrav15yr_KDE-FreeSpectra_v1.1.0.zip`，通过 `ctx.http` | 相同目录 | 5.3 MB zip |
| L37 表 A1（A<sub>yr</sub> 的第 16/84 百分位） | arXiv:2306.16220 附录 A，人工转录到 `table_a1.py`（见下） | 全部 24 行 | 约 1 KB |

总计不到 9 MB，已缓存；用 `zipfile` 与 `numpy.load(..., allow_pickle=False)` 在内存中读取
（压缩包视为不可信数据）；不向项目文件夹解压任何内容。
不安装 ENTERPRISE、ceffyl 或 PTArcade。

**L37 表 A1**（2026-11-14 从 arXiv v2 HTML 与 ar5iv 转录，读了两遍；单位为
A<sub>yr</sub>）。2026 年的勘误（ApJL 1006, L67）修正了 L37 自身星族分析中的一个星系质量函数错误、一个采样器错误和
一处笔误；其全文无法读取，因此没有核查它是否涉及
表 A1（文献值）；转录来源是 arXiv v2。

| # | 模型（参考文献年份取自 L37 的列表） | A<sub>yr</sub> 第 16 百分位 | A<sub>yr</sub> 第 84 百分位 |
|---|---|---|---|
| 1 | Rajagopal & Romani 1995 | 9.32e-17 | 2.41e-16 |
| 2 | Jaffe & Backer 2003 | 8.10e-17 | 1.50e-16 |
| 3 | Wyithe & Loeb 2003 | 4.77e-16 | 8.84e-16 |
| 4 | Enoki et al. 2004 | 4.70e-16 | 1.25e-15 |
| 5 | Sesana et al. 2008 | 1.15e-16 | 2.88e-15 |
| 6 | Sesana et al. 2009a | 2.79e-16 | 8.21e-16 |
| 7 | Sesana 2013b | 3.50e-16 | 1.50e-15 |
| 8 | McWilliams et al. 2014 | 1.07e-15 | 1.51e-14 |
| 9 | Ravi et al. 2014 | 6.51e-16 | 2.10e-15 |
| 10 | Kulier et al. 2015 | 1.58e-15 | 2.51e-15 |
| 11 | Ravi et al. 2015 | 5.10e-16 | 2.40e-15 |
| 12 | Rosado et al. 2015 | 1.91e-16 | 2.01e-15 |
| 13 | Roebber et al. 2016 | 4.00e-16 | 7.23e-16 |
| 14 | Sesana et al. 2016 | 2.15e-16 | 7.08e-16 |
| 15 | Rasskazov & Merritt 2017 | 8.74e-17 | 6.57e-16 |
| 16 | Dvorkin & Barausse 2017 | 8.74e-17 | 6.57e-16 |
| 17 | Kelley et al. 2017b | 1.00e-16 | 6.00e-16 |
| 18 | Ryu et al. 2018 | 5.30e-16 | 7.00e-16 |
| 19 | Bonetti et al. 2018b | 5.83e-16 | 1.01e-15 |
| 20 | Zhu et al. 2019 | 6.10e-17 | 2.40e-15 |
| 21 | Chen et al. 2019 | 1.04e-16 | 1.05e-15 |
| 22 | Chen et al. 2020 | 6.10e-17 | 5.40e-16 |
| 23 | Siwek et al. 2020 | 2.50e-16 | 1.00e-15 |
| 24 | Simon 2023 | 1.46e-15 | 2.26e-15 |

第 15 与 16 行在全部四个印出的列中完全相同（A<sub>10yr</sub> 列也相同），很可能是 L37 的抄录错误；它们按所列计数，同时报告合并后的计数（第 2 节）。表 A1 还列出了 A<sub>10yr</sub> 百分位，本研究不使用。相同的数字写入 `table_a1.py`；一个测试将该文件与本表核对。

## 4. 方法

1. **载入与检查**（逐个数据产品）。从缓存打开 zip，找到名称
   包含 `30f_fs{hd}` 的目录（恰好一个；否则不可评估）。读取 `freqs.npy`
   （30 个值）、`log10rhogrid.npy`（G 个值，均匀间距 db，按 10⁻⁶ 相对精度检查）和
   `density.npy`（对数密度，形状 (1, 30, G) 或 (30, G)，长度为 30 的频率轴
   在网格轴之前；任何其他形状都使该数据产品不可评估）。NaN 密度
   像 ceffyl 一样设为 −36。进行第 2 节"有效性"中的检查。zip 不可信：每个
   成员都用 50 MB + 1 字节的有界读取读入，若更长则拒绝（不信任声明的
   `file_size`）；只读取所需的三个成员（总计至多 150 MB），
   列出超过 10,000 个成员的压缩包被拒绝；名称中含
   ".." 或以 "/" 开头的成员被拒绝。
2. **似然（likelihood）**（Lamb+2023 式 8–11；ceffyl `ln_likelihood`）。对模型功率谱密度（PSD, power spectral density）S(f)，ρ<sub>k</sub>² =
   S(f<sub>k</sub>)/T，T = 1/f₁ 取自文件（秒），log10 ρ<sub>k</sub> = ½ log10 ρ<sub>k</sub>²。分箱索引
   idx_k = searchsorted(binedges, log10 ρ<sub>k</sub>, side="left") − 1，其中 binedges = grid − db/2 再加上一个
   等于 grid[G−1] 的顶边（与 ceffyl 相同，因此最顶格是半宽，任何高于
   grid[G−1] 的值都给出 −∞）；idx < 0 时设为 0（低于网格：取最底格的密度）；
   idx ≥ G 时 ln L = −∞。
   ln L = Σ_{k < K} density[k, idx_k]（略去常数 K·ln db）。K = 14。
   幂律：S(f) = A²/(12π²) f<sub>yr</sub>⁻³ (f/f_yr)^(−γ)，f<sub>yr</sub> = 1/(365.25 × 86400 s)。
3. **R1.** 网格 x = log10 A 取 [−18, −14]，4001 个点（步长 0.001）；均匀先验；后验
   p ∝ exp(ln L − max)；用梯形法则归一化。中位数与 5/95% 分位数由累积
   梯形积分加线性插值得到。参考分布 q 如第 2 节，在
   同一网格上求值并在该网格上重新归一化；H 用梯形法则计算。
4. **R2.** 网格 log10 A 取 [−18, −11]（1401 个点，步长 0.005）× γ 取 [0, 7]（1401 个点，
   步长 0.005）；均匀先验（L8 附录 B）。在网格上计算后验，节点质量 w<sub>ij</sub> =
   p<sub>ij</sub> t<sub>i</sub> t<sub>j</sub> ΔxΔγ 归一化为 1，梯形权重 t 在每个轴的首尾节点为 ½，
   其余为 1（归一化、q 与边缘分布都用相同的权重）。直线密度：沿 γ = 13/3 的 p 直接在
   log10 A 网格点上求值，使用与 p<sub>ij</sub> 相同的归一化常数；p* = 其最大值。
   q = 对 p<sub>ij</sub> > p* 的格点求 Σ w<sub>ij</sub>（严格不等号，按原意；"≥" 作为描述性内容报告）。
   沿 γ 轴分块计算（内存原因）。边缘分布通过
   求和得到；中位数/分位数如第 3 步；13/3 的一维 HPD 水平：γ 边缘分布中
   超过其在 13/3 处取值的部分的质量（线性插值）。
5. **R2b.** 按第 2 节的规则，使用 R1 的 A₅、Ã、A₉₅。
6. **R4.** 转折模型（Sampson、Cornish & McWilliams 2015，arXiv:1503.02662）：
   S(f) = S<sub>PL</sub>(f; A, 13/3) / (1 + (f<sub>b</sub>/f)^κ)。先验：log10 A ~ U(−18, −11)，log10 f<sub>b</sub> ~
   U(−9.0, −7.5) [Hz]，κ ~ U(0, 7)；网格 701 × 61 × 71（步长 0.01、0.025、0.1），先验
   密度 1/7、1/1.5、1/7。证据（evidence）Z = ∫ L π 用梯形法则计算，以
   log-sum-exp 求值，沿 κ 分块，两个模型都略去相同的常数（K ln db）；
   ln BF = ln Z<sub>turn</sub> − ln Z<sub>PL</sub>，其中 Z<sub>PL</sub> 是 γ = 13/3 幂律在 log10 A ~
   U(−18, −11)（先验密度 1/7）上、以步长 0.01 的网格积分，与转折模型的 A 轴一致。
7. **R3.** 在 v1.1.0 上执行第 1–4 步。

敏感性（可探索，见第 8 节；不属于任何判据）：低于网格时也取 ln L = −∞；
K = 30 个频率；R1/R2 网格步长减半（旋钮）；R4 网格步长（旋钮 `r4_steps`）；R4 先验
（一个探索脚本）。

需要留意的系统误差：因子化的似然忽略了频率之间的协方差，且
只在 NG12.5 上验证过；参考分布 q 由三个分位数构建，而不是
L8 的后验；KDE 是用 L8 的噪声模型和脉冲星集合构建的，我们无法改变。

## 5. 结果

2026-11-15 的运行（`python -m astrolab run 005`：首次运行含下载 12 s，缓存后 4.9 s；输入为来自 Zenodo 的 3.0 MB + 5.3 MB，已缓存；
网页：[`web/index.html`](web/index.html)）。v2.0.0 产品：目录 `ceffyl_data/30f_fs{hd}_ceffyl`，
log10 ρ 网格 −9.00 … −4.00（10,000 个点），T = 16.03 yr 取自文件。

| 判据 | 结果（v2.0.0，14 个频率） | L8 | 判决 |
|---|---|---|---|
| R1 振幅，γ = 13/3 | A = 2.31 [1.82, 2.92] × 10⁻¹⁵（中位数，5–95%）；H = 0.099 | 2.4 [1.8, 3.1] × 10⁻¹⁵ | **consistent with L8's interval**（与 L8 的区间相容）（H < 0.15） |
| R2 γ = 13/3 的 HPD 水平 | q = 0.979（用 "≥" 相同） | "included in the 99% credible region" | 与 L8 所述张力同量级（描述性分类） |
| R2 自由拟合（描述性） | A = 6.33 [3.46, 10.79] × 10⁻¹⁵；γ = 3.25 [2.65, 3.89]；13/3 的一维 HPD 水平 = 0.993 | A = 6.4 [3.7, 10.6] × 10⁻¹⁵；γ = 3.2 [2.6, 3.8] | – |
| R2b 表 A1（Lean `NUM`） | 24 行中有 8 行与我们的 90% 区间重叠（合并相同行后为 23 行中 8 行）；5 行包含我们的中位数 | "within the range of some of these model predictions" | 绑定 `n_models_overlap_ci90 >= 1` **成立** |
| R3 v1.1.0 对 v2.0.0 | 按预注册规则 **not evaluable**（不可评估）：v1.1.0 压缩包中有两个包含 `30f_fs{hd}` 的目录（`30f_fs{hd}_ceffyl` 与 `30f_fs{hd}_100fDMGP_ceffyl`） | – | – |
| R4 转折对 γ = 13/3 幂律 | ln BF = 2.37（ln Z<sub>turn</sub> = −4.93，ln Z<sub>PL</sub> = −7.30）；边缘质量 f<sub>b</sub> 0.008，κ 0.004 | – | 描述性（依赖先验） |

所有边缘质量都可以忽略（log10 A 与 γ 低于 10⁻¹⁰）。重叠的表 A1 行：Sesana
et al. 2008、McWilliams et al. 2014、Ravi et al. 2014、Kulier et al. 2015、Ravi et al. 2015、Rosado et
al. 2015、Zhu et al. 2019、Simon 2023（中位数在区间内的：Sesana 2008、McWilliams、Kulier、Ravi 2015、
Zhu）。

**事后探索（post hoc）（不是预注册结果；2026-11-15）。** 使用精确的目录名
（`--set dir_key=30f_fs{hd}_ceffyl`，标签 `v1-exact-dir`），v1.1.0 给出 R1 A = 2.52 [1.91, 3.11] × 10⁻¹⁵，
相对 L8 参考分布 H = 0.143（刚好低于 0.15），以及 R2 q = 0.992、γ = 3.08 [2.52, 3.71]、
A = 7.61 × 10⁻¹⁵。v1.1.0 与 v2.0.0 的 R1 后验之间的 Hellinger 距离为 0.195：
2026 年的采样器修复使 γ = 13/3 的振幅降低约 8%，使 γ 升高约 0.17，使
重新拟合离 L8 发表的中位数稍远一些，但所有陈述在定性上都
不变。注意 v1.1.0 的网格范围为 −15.1 … −0.9，v2.0.0 的网格为 −9.0 … −4.0。

解读：在这一压缩数据产品上，使用 L8 的基准（fiducial）DMX 噪声模型（见第 6 节），重新拟合
落在 L8 的数字上（振幅在预注册的保真度之内，自由 γ 的中位数在 γ 上相差 0.05 以内、
在 A 上相差约 1%），谱指数的张力
同量级（这里 q ≈ 0.98，对比 "within 99%"），并且 Lean 论证的路径 1 在我们的数据上
成立。这些数字不触及三个缺口（`gap_overlap`、`gap_holo`、`gap_repr`；`gap_holo` 是在
审稿之后重新标注的），路径 2 没有检验。

**审稿之后的探索（事后；输出在 `explore/`，不入库；2026-11-15）。**
DMGP 噪声模型（v1.1.0 `30f_fs{hd}_100fDMGP_ceffyl`，标签 `dmgp`）：R1 A = 2.19 [1.69, 2.60] × 10⁻¹⁵，
H = 0.312（将会是 "differs"）；R2 q = 0.621，γ = 3.75 [3.13, 4.43]；R4 ln BF = 0.99。
K = 30（标签 `k30`）：H = 0.093，q = 0.993，γ = 3.04，ln BF 2.63。K = 5（标签 `k5`）：H = 0.243，q = 0.917。
`explore/r4_gamma_free.py`：自由 γ 幂律对 γ = 13/3 的 ln BF = 1.76；转折对自由 γ = 0.61。

## 6. 审稿意见

独立审稿人（2026-11-15；一个子智能体（subagent），给了它代码、预注册与结果，没有给我们的
解读）。它没有发现代码缺陷，并从缓存的输入复现了每一个数字。分拣：

1. **噪声模型主导 R1 与 R2（作为局限接受）。** 在 DMGP 自由谱上，R1
   判决翻转为 "differs"（H = 0.312），q 降到 0.62（γ = 3.75）；L8 §V.1 也提到 γ 同样
   向 13/3 移动。我们选择的产品（`30f_fs{hd}`，DMX）与 L8 的基准模型一致，因此
   预注册结果成立，但它们以该噪声模型为条件。已记录在此处、
   Wiki 与结论条目中。
2. **同类比较的版本（接受）。** L8 的数字来自 2023 年的链；v1.1.0 是
   同期的产品，给出 H = 0.143（事后）。相对 L8 的近似误差
   更应从这个值读出，而不是从 v2.0.0 的 0.099。
3. **R3 不可评估（按此处理）。** 由于 DMGP 目录，目录规则在 v1.1.0 上失败；
   v1.1.0 的数字保持为事后结果，不写入 `r3.json`。v2.0.0 的
   目录名带有一个尾随空格（`30f_fs{hd}_ceffyl `），将来的精确名称规则
   必须考虑这一点。
4. **R4 主要是对 γ 的偏好（接受，已核实）。** 自由 γ 对 13/3：ln BF 1.76；转折对
   自由 γ：0.61（`explore/r4_gamma_free.py`）。L8 附录 E：CURN 下转折的 BF 为 1.46，"inconclusive"。
   f<sub>b</sub> 的边缘质量（0.008）接近 0.01（不是判据）。
5. **网格范围与网格外规则（无影响）。** 把 v1.1.0 截断到 v2.0.0 的网格范围，或在
   网格下方取 −∞，只在第 3–4 位小数上改变 R1、R2、R4；R2 步长 0.0025 给出 q = 0.9787。
6. **频率数目（已在上文报告）。** K = 14 遵循 L8。
7. **代码（已修复）。** `provenance.json` 把 v1.1.0 列了两次（在
   不可评估的路径上多了一次 `ctx.http`；已修复，重跑结果相同）；计划 014 中一处过时的 "< 0.1" 已更正。
   一维 HPD 水平是节点求和（影响可忽略）。
8. **预注册已遵守（已确认）。** 0.1 → 0.15 的阈值改动在提交
   ed8a634（2026-11-14 23:22 EST）中，早于第一次获取数据（按缓存为 2026-11-15 04:59 UTC）。
9. **Lean（接受）。** `mod_holo` 重新标注为 GAP `gap_holo`（把 L37 用其
   自身谱所做的比较套用到 L8 的 γ = 13/3 振幅上，是我们的解读）；`num_overlap` 现在注明引文
   针对的是 L37 自己推断的振幅（5 个分箱的拟合，约 2.1 × 10⁻¹⁵），而绑定使用的是我们的
   14 分箱区间。在尝试过的每个变体下（DMX/DMGP、v1/v2、K = 5–30）绑定都成立。

## 7. 开放问题

- 当两个可用的噪声模型在 γ 上分歧如此之大时（DMX q = 0.98–0.99，DMGP q = 0.62），
  对 L8 的"复现"应该用哪一个？原计划对两者做预注册比较
  （T-024），但它无法盲化（2026-11-16）：v2.0.0 产品中没有 DMGP 自由谱（其
  30 频率目录为 `30f_fs{cp}_ceffyl`、`30f_fs{hd+mp+dp+cp}_ceffyl_hd-only` 与
  `30f_fs{hd}_ceffyl`，名称已去掉末尾空格），而唯一的 DMGP 产品 v1.1.0 `30f_fs{hd}_100fDMGP_ceffyl` 已在
  审稿之后分析过（第 5 节）。该比较仍然是第 5 节中的事后比较；盲化
  检验需要新的 DMGP 自由谱（例如将来的 NANOGrav 发布）。
- NG15 的谱指数跑动（running spectral index）分析（Agazie 等人 2024，arXiv:2408.10166，未核实）：它是否
  改变对 R4 的解读？

## 8. 对话探索

编程智能体如何在不触碰 `results/` 的情况下回答关于本研究的"如果……会怎样"问题
（规则：AGENTS.md 第二条）。

| 旋钮（`PARAMS`） | 含义 | 安全范围 | 仅用缓存，还是需要新数据（大小）？ |
|---|---|---|---|
| `n_freq` | 似然中使用的最低频率个数 K | 5–30 | 仅用缓存 |
| `below_grid` | `"clip"`（最底格密度，ceffyl）或 `"neg_inf"` | 任一 | 仅用缓存 |
| `r1_step`, `r2_step` | R1（log10 A）与 R2（两个轴）的网格步长 | 0.0005–0.01 | 仅用缓存（步长越小越慢） |
| `gamma_fixed` | R1 的 γ | 2–6 | 仅用缓存 |
| `r4_steps` | R4 网格步长（log10 A、log10 f<sub>b</sub>、κ） | (0.005–0.02, 0.0125–0.05, 0.05–0.2) | 仅用缓存（最小步长：数分钟） |
| `versions` | 要分析的数据产品 | `["v2.0.0"]`, `["v2.0.0", "v1.1.0"]` | 首次运行后用缓存（v1.1.0 为 5.3 MB） |

- 带覆盖值重新运行：`python -m astrolab explore 005-m09-nanograv-gwb-power-law --tag <topic> --set KEY=VALUE`
  （输出在 `explore/<date>-<topic>/`，不入库；从缓存运行只需数秒）。
- `run.py` 不涵盖的分析：写一个带 `def main(ctx)` 的脚本 `explore/<name>.py`，用
  `python -m astrolab explore 005-m09-nanograv-gwb-power-law --tag <topic> --script explore/<name>.py` 运行。
- 结果文件与键（计划中的）：`results/r1.json`（`median_A`、`q05_A`、`q95_A`、`hellinger`、
  `verdict`）；`results/r2.json`（`q_hpd_13_3`、`q_hpd_13_3_ge`、`category`、`gamma_median`、
  `gamma_q05`、`gamma_q95`、`gamma_hpd1d_13_3`、`A_median`、`A_q05`、`A_q95`）；
  `results/r2b.json`（`n_models_overlap_ci90`、`n_models_contain_median`、
  `n_models_overlap_ci90_merged`、`n_models_contain_median_merged`、逐行表格）；
  `results/r3.json`（`delta_median_A`、`delta_q`、`hellinger_v1_v2`，以及 v1.1.0 的 R1/R2
  数字）；`results/r4.json`（`ln_Z_pl`、`ln_Z_turn`、`ln_bf_turnover_vs_pl`、边缘质量）。
- 示例问题："如果用全部 30 个频率会怎样？" → `--set n_freq=30`；"网格外规则
  有影响吗？" → `--set below_grid=neg_inf`；"γ = 4 时 A 如何变化？" →
  `--set gamma_fixed=4`。
- 改变我们认识的发现，在分支上写进 `log.md`（论文研究还要写进 Wiki 文章）。
