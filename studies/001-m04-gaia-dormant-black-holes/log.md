# 研究日志（research log）· M4：Gaia 休眠黑洞

按时间倒序追加。

## 2026-12-03

### persists 的 M1 与 a1 的事后检查：审稿与收尾（T-079）

独立审稿（README 第 6h 节）没有发现代码错误，rho 可逐一复现。

接受的意见：
- DR4 的 AstroSpectroSB1 模型中 K1 与 a0 分别拟合，所以 rho 不绑定。运行前的预期写错了，DR4 附录中"同一个量"的说法在 DR4 上也不成立。
- FLAME 的 16/84% 界只是模型内部的范围，不是稳健性检验。
- 改正后 rho 的上包络约为 1，单向偏低：这是发光伴星或三体的特征，也独立地支持了偏差改正。
- 没有一个 persist 是暗伴星候选。

后续登记 T-082：用完整协方差做 rho 与不依赖视差的 M2 的蒙特卡罗，以 BH3 为已知答案。

### persists 的 M1 与 a1 的事后检查：运行（T-079）

`python -m astrolab run 001`（44 秒；取 82 个源的 FLAME 标志、81 行 FLAME-spec）。`summary.dr4` 与其他事后读数都与已提交的运行相同。

(a) 9 个 persists（均用偏差改正后视差）：
- 用 FLAME 中值、16% 与 84% 界作 M1，M2 > 3 M☉ 的都是 4 个，结果对 FLAME 范围不敏感；
- 9 个都有有限的 FLAME 界，没有回退到 DR3 的 M1；
- 9 个中 8 个有 FLAME-spec 质量，用它作 M1 时只剩 1 个 M2 > 3：5296919570584886016，M1 1.90、M2 3.41 M☉；
- M2 > M1：用 FLAME 为 3 个，用 FLAME-spec 为 2 个。

(b) AstroSpectroSB1：
- 33 个幸存候选的 rho_raw 都有限，没有绑定（0 个在 0.1% 内），中位数 1.050、范围 0.78–1.27、5% 内 10 个；改正后视差的 rho 中位数 0.945、范围 0.68–1.06、5% 内 14 个。
- 解读："not tied"，即 a1 比值是独立的检查。这与预期（绑定）不符。
- BH3：rho_raw 1.021，改正后 0.993。

### persists 的 M1 与 a1 的事后检查：计划与双闸审查（T-079）

在 README 第 2 节写下事后计划（中英文，运行之前）：
- (a) 用 FLAME 的 16/84% 界与 `ap_rvs.mass_flame_spec` 作 M1；
- (b) 对 AstroSpectroSB1 比较 a1_astro 与 a1_spec；
- (c) 参考样本的视差测量由 T-081 取代，放弃。

双闸审查：
- 第一闸第 1 轮有一处严重问题：rho 用改正后视差，绑定的解会得到 parallax/(parallax − bias) ≠ 1，绑定检验会误判。已改为用档案视差的 rho_raw 判断是否绑定，绑定时改正后的 rho 不含信息；README 规则同日修订，仍在运行之前。
- 次要意见已改：没有有限 rho 时的读法；记录偏心率取 0 的行；FLAME 回退的 persists 单独计数；BH3 也按同一规则判断；输出说明；None 防护；e = 1 时返回 NaN。
- 第 2 轮与 Codex 两轮都无严重问题，通过。

### 用 DR4 视差偏差改正的事后分析：审稿与收尾（T-081）

收尾的双闸审查：第一闸与 Codex 都无严重问题；次要意见已改（AstroSpectroSB1 幸存候选为 33 个而非审稿人说的 30 个、Wiki 加"事后"并改正关于主星质量的说法、日志措辞、"原论文的 9.62"）。

独立审稿（README 第 6g 节）没有发现错误，并指出我们的改正后视差与 DR4 论文相符（2.112/0.847/1.706 对 2.114/0.848/1.715 mas）。

主要意见："9 个 persists 中 4 个"由 M1 决定，而不是由视差决定。为什么偏移从 0.03 加到约 0.06 mas 后仍剩 4 个：两种偏移下都是同样这 4 个刚好高于 3 M☉（改正后 3.33、3.22、3.20、3.13），其中 3 个的 M1 很大（DR4 FLAME 4.59、4.54、6.50 M☉），视差多改 0.03 mas 还不足以把它们降到 3 以下。4 个中 3 个 M2 < M1，不能排除普通伴星；第 4 个（5296919570584886016）的 M1 从 DR3 的 3.30 变为 DR4 的 1.54。

对 AstroSpectroSB1 解按视差缩放 f_M 可能与联合拟合不自洽，用 K、P、e、i 做不依赖视差的检查并入 T-079。

### 用 DR4 视差偏差改正的事后分析：运行（T-081）

`python -m astrolab run 001`（9 秒；一次查询取 82 个源的 `tentative_parallax_bias`）。`summary.dr4` 与其他事后读数都与已提交的运行相同。

目标（改正后视差，加 0.007 mas 下限；事后，预注册的 R1–R3 仍为不可评估）：

| 目标 | 偏差 | M2 | 相对原论文 | 相对 DR4 论文 | 事后标签 |
|---|---|---|---|---|---|
| BH1 | −0.054 mas | 9.70（+0.82/−0.79）M☉ | +0.10σ | +1.22σ | 通过 |
| BH2 | −0.061 mas | 8.55（±0.37）M☉ | −0.74σ | −0.85σ | 通过 |
| BH3 | −0.046 mas | 31.88（+0.76/−0.74）M☉ | −0.74σ | +0.79σ | 通过 |

幸存候选：偏差中位数 −0.060 mas，50 个都有偏差值。用改正后的视差，M2 > 3 M☉ 的有 4 个，都是 persists（9 个中 4 个），mass-below 中 0 个；改用 DR3 的 M1 时有 27 个。

与预期相比：三个目标都在 2σ 内，符合预期；BH1 相对 DR4 论文为 +1.22σ，不是预期的约 3σ，因为档案解的 σ 较大；persists 剩 4 个，不是预期的"少于 4 个"。

### 用 DR4 视差偏差改正的事后分析：计划与双闸审查（T-081）

先按文献核实技能核对两项：
- DR4 文档逐字写明改正后视差 = parallax − tentative_parallax_bias（减号）。
- DR4 休眠黑洞论文 arXiv:2612.04279 的作者、标题与 Table 1 也已逐字核实：BH1 改正后视差 2.114 ± 0.012 mas、M2 8.69 ± 0.20；BH2 0.848 ± 0.007、8.89 ± 0.15；BH3 1.715 ± 0.012、31.11 +0.62/−0.60 M☉。论文按 Fabricius 等 2026 的验证把该改正用于天体测量双星，并加 7 μas 的高斯噪声。

据此在 README 第 2 节写下事后分析（中英文，运行之前）：三个目标沿用 T-077 的规则，但用改正后的视差并加 0.007 mas 下限，与原论文比较；同时描述性地与 DR4 论文比较。幸存候选用改正后的视差重算 M2。

双闸审查：第一闸与 Codex 都无严重问题。两者都指出比较 DR4 论文时，BH3 的非对称误差取错了一侧，已改；另补了数据量说明、引文出处与测试。

### 事后 R1-R3：审稿与收尾（T-077）

独立审稿（README 第 6f 节）没有发现代码错误：抽样离散与发表误差相同，按行读取上三角不正定，相关模式合乎物理。

主要意见：三个中心值偏高，主要因为没有做视差零点改正。DR4 发布了 `tentative_parallax_bias`，已确认 TAP_SCHEMA 中有此列。据审稿人转述，DR4 休眠黑洞论文（arXiv:2612.04279，尚未核实）的改正后视差比我们的大 0.055–0.061 mas，用它们三个目标都会在 2σ 之内。所以 BH2 的"事后不通过"反映的是只用天体测量的解在未改正视差下的结果，不是与原论文的张力。另外，BH3 的 σ 依赖 a0 与周期 1.00 的相关。

这些提醒补写到了上面运行条目的读法中（README 第 5d 节）。后续登记 T-081：零点改正加视差下限后重做，并核实 DR4 论文的数字。

收尾的双闸审查：第一闸（子智能体）与 Codex 都无严重问题；次要意见已改（BH1 的不确定度 ±0.86、2.45 注明为审稿人重算、视差解释改为"很可能、待 T-081 核实"、比较基准写明）。

### 用 DR4 协方差做事后 R1-R3：运行（T-077）

`python -m astrolab run 001`（24 秒；坎贝尔列使 DR4 查询文本改变，解重新取数，91 行）。与已提交的运行相比，`summary.dr4`、T-078 的读数与 `survivors_dr4.json` 的内容完全相同，只多了 `post_hoc_dr4.r_dr4_covariance` 与 `reproduction.json` 中的事后字段。

事后结果（预注册的 R1-R3 仍为不可评估）：
- BH1：M2 = 10.37（+0.88/−0.85）M☉，相对论文 9.62 为 +0.85σ，事后通过；
- BH2：10.27（+0.38/−0.37）M☉，相对 8.9 为 +2.86σ，事后不通过；
- BH3：34.50（+0.72/−0.70）M☉，相对 32.70 为 +1.65σ，事后通过。
与运行前写下的预期一致（BH2 不通过、BH3 通过、BH1 难以预料）。

### 用 DR4 协方差做事后 R1-R3：计划与双闸审查（T-077）

核心库 `astrolab/orbits.py` 加入 DR4 坎贝尔根数的协方差：
- 参数顺序按 DR4 数据模型 `bit_index` 表，Circular 与 Faceon 行的位算术证实了位约定与角度、偏心率的位置；
- 从 `correlations` 按列存储上三角重建协方差，对 (parallax, semi_major_axis, period) 抽样。
研究 001 的 DR4 视图加入坎贝尔列，README 第 2 节写下事后 R1-R3 的规则（中英文，运行之前）。预注册的 R1-R3 按信息隔离规定仍为"不可评估"，所以这里只能是事后检查。探索脚本查过三个目标：BH1、BH2 为 Orbital Elliptical，12 个参数、66 个相关系数；BH3 为 AstroSpectroSB1，14 个、91 个。

双闸审查：第一闸（子智能体）与第二闸（Codex）都无严重问题。采纳的次要意见：
- 正定检查只针对用到的 3 × 3 子块；
- 全长相关向量按位置取拟合参数对，防止缓存把被遮蔽的值变成有限数；
- 捕获 TypeError；
- 去掉未经文档核实的 OrbitalPoorlyConstrained 顺序；
- README 写明位算术证实的范围、BH1 的预期（难以预料）与重跑会重新取数；
- 输出加 `label` 字段；
- 补充测试。

### DR4 结果的事后分解：结果与审稿（T-078）

**结果**（`summary.json` 的 `post_hoc_dr4`，判定不变）：
- 2 × 2 分解：50 个匹配的幸存候选中 M2 > 3 的数目为 50（DR3 轨道 + DR3 M1）、11（DR3 轨道 + DR4 M1）、41（DR4 轨道 + DR3 M1）、9（DR4 轨道 + DR4 M1）。
- 41 个 mass-below：按计划为 32 个"M1 驱动"、9 个"轨道驱动"；与顺序无关的四分表（审稿后加入，事后）为只靠 M1 29、只靠轨道 2、两者单独都够 7、需要两者一起 3。
- 视差 +0.03 mas 时 9 个 persists 中 4 个仍高于 3 M☉；BH1、BH2 换用 DR3 视差为 9.89、8.26 M☉。
- 巨星 M1 取 1.0、1.5 M☉ 时 9 个 persists 中 1、2 个仍高于 3 M☉。
- 视向速度有信息（G_RVS ≤ 12）的对照只有 3 个（偏弱）；幸存候选 22 个，无一被否决。
- 去掉 VIMO 与 AstroSpectroSB2 后筛选为 134,035 行。

**独立审稿**（见 README 第 6d 节）：所有读数重算一致。接受的意见：
- 原计划的 M1/轨道划分取决于顺序，已加四分表；
- 视差分支不是零点检验（偏移在被选样本上量出；`AstroSpectroSB1` 的 a1 受视向速度约束）；
- 幸存候选的视向速度读数反映的是选择方式；
- 巨星分支几乎覆盖全部样本且只读 persists。

后续登记为 T-079：9 个 persists 的独立 M1，以及在参考样本上测量视差差异。

收尾的双闸审查：两闸都指出同一处严重错误："9 个 persists 中除一个外在 M1 ≤ 1.5 时都降到 3 以下"不对，M1 = 1.5 时 5595854104759609728 仍为 3.03，已改正（README 中英文与 TODO）。次要意见已改：只有轨道变化才够的是 2 个（单靠 DR4 轨道会降下 9 个）的措辞统一到各处；视差差异的数字注明来自审稿人；第 8 节前补空行。改正后第二闸复查。

### DR4 结果的事后分解：计划与双闸审查（T-078）

按审稿意见（README 第 6c 节）在 README 第 2 节写下事后分析的计划（中英文），写于分析运行之前；只有读数，不改变任何 DR4 判定。内容：幸存候选 M2 的 2 × 2 分解（{DR3、DR4 轨道} × {DR3、DR4 M1}）、视差 ±0.03 mas 分支（含三个目标与 BH1/BH2 换用 DR3 视差）、巨星 M1 取 1.0 与 1.5 M☉ 的分支、按 `grvs_mag` ≤ 12 判断视向速度否决是否有信息、去掉 VIMO 与 AstroSpectroSB2 后的筛选计数。

双闸审查：第一闸（子智能体）与第二闸（Codex）都无严重问题。采纳的次要意见：
- 幸存候选行带上 `veto_rv`，信息量读数只数视向速度否决；
- `grvs_mag` 不同时不再连带把视向速度幅度视为缺失（否则可能改变判定）；
- 部分覆盖的 `post_hoc` 参数与默认值合并；
- README 写明这些读数不是盲测（审稿人已用缓存数据估计过），并写明视差偏移的符号；
- TODO 计划与实现对齐；
- 补充测试。

### DR4 正式运行与独立审稿（T-002）

**运行**（`python -m astrolab run 001 --refresh`，126 秒，结果文件都 < 21 kB）：
- 编号解析：109/109（107 个直接解析，2 个经 `dr3_neighbourhood`）。
- R1–R3：不可评估（协方差不可信）。中心值 M2：BH1 10.36（论文 9.62 ± 0.18）、BH2 10.28（8.9 ± 0.3）、BH3 34.50（32.70 ± 0.82）M☉。BH2 的 DR4 主解是只用天体测量的 `Orbital`；BH3 是 `AstroSpectroSB1`，P = 4142.9 ± 96.4 d（论文 4253.1 d）。
- S1-DR4 不通过（筛选 134,063 行，未取）；S2-DR4 通过（20/20）；V-DR4 通过（23 个对照无一被否决，18 个视向速度否决适用）。
- F-DR4（51 个幸存候选）：9 个 persists、41 个 mass-below、1 个 solution-gone；S3-DR4 不可评估。

**独立审稿（referee）**：子智能体只看预注册、代码与结果。分拣见 README 第 6c 节：
1. `mass-below` 是 M1 效应：DR3 FLAME 给巨星 3–6 M☉，DR4 FLAME（`ap_xp`）多在 1 M☉ 附近；用 DR4 轨道加 DR3 的 M1，41 个中 32 个仍高于 3 M☉。已用探索脚本 `explore/dr4_mass_below.py` 核实（a0 中位比 0.98、P 1.00、f_M 1.10、M1 0.45）。接受，写入 5b；标签按预注册不变。
2. 视向速度否决失去效力：DR4 的 `rv_amplitude_robust` 覆盖到 G_RVS ≤ 14，噪声放大了幅度；23 个对照中 12 个比值 > 3。接受，事后把 V-DR4 的视向速度一半报告为偏弱。
3. BH1/BH2 的中心值因 DR4 视差变小而偏高（BH2 0.859 → 0.787 mas），没有做视差零点改正；BH3 的 a1 一致。作为局限接受，视差偏差检验列入 T-078。
4. VIMO 与 AstroSpectroSB2 不该作为暗伴星的输入：接受，对现有判定没有影响，列入 T-078。
5. 报告方面的缺项（结果文件中缺 DR4 的 M1、视差与 f_M；DR4 已知问题列表未核对）：列入 T-078。

审稿也确认：换算、编号解析与信息隔离（提交时间与缓存取数时间）无误。

**收尾的双闸审查**：第一闸（子智能体）无严重问题，次要意见已改（DR4 M1 的描述改为中位数 1.3、约一半接近 1 M☉；"41 个中 32 个"的限定与事后标注加到网页、总表、STATUS 与结论条目；中文标题；8–16%；审稿人数的 8 个与我们的 9 个并列；探索脚本字段改名）。第二闸（Codex）无严重问题，一处注释已改，通过。

**收尾**：README 5b、6c、第 7 节（中英文），`study.yaml`（DR4 数据表、BH3 概述），结论条目，`STATUS.md` 与根目录总表，网页横幅，Wiki。新登记 T-077（DR4 协方差）与 T-078（审稿建议的分解与报告改进）。

### DR4 发布日决定（T-002，信息隔离下，在取任何单个源的 DR4 数据之前）

依据：TAP_SCHEMA（`dr4_query.py schemas/tables/columns`）、只返回计数的聚合查询，以及 DR4 官方文档（数据模型 `nss_two_body_orbit`、`dr3_neighbourhood`、`all_source_rvs`、`ap_xp` 各页，第 11.2.4.3 节，DR4 NSS 工具页与已知问题页，均为只读网页）。没有查看任何单个源的行或数值。

- **模式**：TAP_SCHEMA 列出 `gaiadr4`；`nss_two_body_orbit`、`gaia_source` 存在。
- **参考历元**：`gaia_source.ref_epoch` 的最小与最大值都是 2017.5，`epoch_gap_yr` = 1.5，与预设相同。
- **轨道表的列**：DR4 把 `nss_solution_type` 改名为 `solution_type`（另有 `subtype`），`goodness_of_fit` 改为 `gof`，`corr_vec` 改为 `correlations`，没有 C/H。文档写明天体测量轨道发布坎贝尔根数（Campbell elements）而不是 Thiele-Innes 常数。
  - 处理：`screen.orbit_from` 视图恢复 DR3 列名，按 DR3 约定换算 A、B、F、G。
  - 换算的聚合检查：全部 132,616 个 `OrbitalAlternative` 上换算值与发布值的最大绝对差为 3e-13 mas（常数最大约 467 mas）；所有类型上 AG − BF = a0² cos i，最大相对差 7e-16；六个类型都没有角度为空的解，合计 4,339,110 与逐类型计数相符。（第一次检查报告的"相对差为 0"是除以 a0 后的数值，经第一闸审查指出后重做，结论不变。）
  - 档案馆的 ADQL 不接受 `NULL` 常量与 `CASE`，所以 DR4 查询不选 C/H，缺的列在 pandas 中补 NaN。
- **天体测量类型（预注册改动）**：
  - 字面规则（原表中 `COUNT(a_thiele_innes) > 0`）只给出 `OrbitalAlternative`：`Orbital`（3,411,353）、`AstroSpectroSB1`（253,233）等发布的是坎贝尔根数。
  - 规则写作时假定 DR4 沿用 DR3 的参数化，所以改为在视图上执行同一计数：得到 `AstroSpectroSB1`、`AstroSpectroSB2`、`Orbital`、`OrbitalAlternative`、`OrbitalPoorlyConstrained`、`VIMO`，共 4,339,110 个解。
  - 这是对预注册的改动，在源级数据之前作出，记于 README 第 2 节 DR4 附录。
- **未验证类型**（正式参数 `PARAMS["unvalidated_types"]`，改为 `["OrbitalAlternative", "OrbitalPoorlyConstrained"]`）：
  - 文档没有对任何类型使用"未验证"一词。
  - `OrbitalPoorlyConstrained` 是显著性 < 5 的"附加"解，文档说其中相当一部分可能只是噪声；`OrbitalAlternative` 描述为"主要用于低信噪比系统"，也是 DR3 的未验证类型。两者都属于"可靠性较低"。
  - DR4 没有 `OrbitalTargetedSearch`。
  - 按用户 2026-11-29 授权，依其判断习惯代为决定：两者都否决（保守、可逆的选项；文档不足以把 `OrbitalAlternative` 判为已验证）。
- **FLAME**：DR4 没有 `astrophysical_parameters` 表（预注册规定缺表即停）。FLAME 列（同名，以 GSP-Phot 参数为输入的 FLAME，与 DR3 相同）在 `ap_xp` 中，作为其后继表（`screen.AP_TABLES`）。
- **视向速度幅度列**：`rv_amplitude_robust`（文档定义：去除离群值后视向速度时间序列的总幅度，只对 `rv_nb_stat_transits_robust` ≥ 2 的亮星给出）从 `gaia_source` 移到 `all_source_rvs`。这是定义相同的已文档化后继，按预注册使用（`RELEASES["dr4"]["rv_amplitude_table"]`）。`all_source_rvs` 是否每个源一行没有找到说明，所以重复的连接行把视向速度幅度视为缺失。
- **交叉匹配表**：`dr3_neighbourhood`，DR4 编号在 `source_id`（预设的 `dr4_source_id` 有误，已改），`angular_distance` 以 mas 为单位；文档说一个 DR4 源可能有零个、一个或多个 DR3 对应。
- **协方差**：`correlations` 的参数顺序在 `bit_index` 表中有文档，DPAC 也发布了 DR4 版 nsstools；但参数是坎贝尔根数，`astrolab.orbits` 传播的是 Thiele-Innes 协方差。所以 `covariance_trusted` 保持 False，R1–R3 不可评估。扩展 `orbits.py` 属于核心库改动，另行登记。
- **DR4 新表 `bh_two_body_orbit`**：DR4 性能验证论文中的休眠黑洞与候选（文档）。不在预注册中，本次不使用。

- **计数（运行手册第 2 步，聚合）**：DR4 屏选 134,063 行（Orbital 96,017、AstroSpectroSB1 18,723、OrbitalPoorlyConstrained 17,053、OrbitalAlternative 2,242、VIMO 27、AstroSpectroSB2 1），超过 50,000 行，按预注册 S1-DR4 不通过、屏选不取数、S3-DR4 不可评估。去掉两个否决类型仍有 114,768 行，结果不取决于类型规则的修订。第一次计数时视图套在三层子查询里，档案馆报 `obtainedDataType is null`；改为 DR4 第一层直接读原表后通过。
- **第一闸审查**（子智能体）：无严重问题。采纳：FLAME 表与视向速度表的替换明确标为预注册修订；视向速度表重复行单独计数（`ambiguous_rv_sources`），不再连带清空 FLAME；可用列检查加入 `all_source_rvs.source_id`；换算复核（见上）；DR3 查询文本的 sha256 固定测试（与 `main` 逐字节相同）。

- **第二闸审查**（Codex）：无严重问题、无次要问题，第二闸通过。
- **第 3 步**：`results/` 的 DR3 文件存档到 `results/dr3/`（16 个文件）；正式参数 `PARAMS["release"]` 改为 `"dr4"`（2026-12-03）；`argument/Argument.lean` 中 `num_astro1` 的绑定改为 `results/dr3/summary.json`（来源 T-010 的备注）。

代码：`screen.py`（`orbit_from`、`AP_TABLES`、`ORBIT_RAW_COLUMNS`、`ORBIT_ERR_PARAMS`、DR4 类型）、`run.py`（`core_columns`，按发布选择 AP 表与视向速度表、邻域列、`PARAMS`）、技能脚本 `dr4_query.py`（`types`/`count` 走视图），以及测试（DR3 查询文本不变、换算往返、DR4 查询结构）。

## 2026-11-14

### 论证的独立审稿（argument referee）与修订（T-010，设计计划 009 环节 2）

独立审稿子智能体只看到三篇论文、`argument/Argument.lean` 与 Lean 测试生成的"引文—类型—内容"对照表，不看我们的文章。2 个严重问题，均成立：

- **统一的 5 M☉ 阈值让引文承担了它们没有说的内容**：BH2、BH3 的句子讲的是 8.9 与 32.7 M☉ 的伴星，BH1 摘要写的是严格的"> 5"。改为按系统设定阈值（BH1 `> 5`、BH2 `≥ 8.0`、BH3 `≥ 30` M☉），NUM 绑定改为 `> 5.0`。
- **`mod_ns3` 强于引文**：BH3 的句子只排除中子星，没有排除白矮星。`mod_ns3` 改为推出新原子 `NoNS3`，新增 `lit_wd3`（LIT [implied]，钱德拉塞卡极限（Chandrasekhar limit））完成到 BH3 的一步。

次要意见采纳：`mod_fit3` 改为 [implied]（论文给出方法，没有给出从估计值到下限的一步）；文章写明 BH1 三条质量路径都依赖同一批后续视向速度，"多余"不等于对视向速度数据出问题也稳健；写明 `num_astro1` 是多余前提、绑定的是低显著性 DR3 解的中位数；`Faint2` 的说明收窄到蓝端约 2% 的限制；BH3 结论改用摘要原文；`lit_ns1` 注明中子星最大质量约 2.3–2.5 M☉，且不考虑奇异致密天体。

双闸审查中又补了两处：`lit_wd3` 加上前件 `NoStar3`（否则一颗 30 M☉ 的普通恒星就是反例）；`mod_dark2` 改为 [implied]，因为引文只说 9 M☉ 的单星。

修订后的 Lean 结论：`explicit_insufficient`（GAP `gap_few3`）、`stated_insufficient`，BH1 质量路径的 8 个前提为多余。审稿表见 `README.md` 第 6b 节。

### 为 DR4 做准备：按数据发布参数化与 DR4 预注册（T-011，设计计划 008）

**预注册（pre-registration）**：`README.md` 第 2–4 节加入注明日期的 DR4 附录，写于 DR4 发布之前。要点如下。

- **信息隔离（information barrier）**：发布日要做几项决定——天体测量类型、非验证类型、`corr_vec` 顺序、RV 列、交叉匹配表、参考历元。这些决定只凭元数据与文档做出，记入本日志并提交之后，才取任何单个源的 DR4 数据。
- **主解规则（R-sel）**：逐源统一使用，并列规则一直排到 Thiele-Innes 常数，选择结果与行序无关。
- **BH3 的判据 R3**：M1 = 0.76 ± 0.05 M☉，比较值 32.70 ± 0.82 M☉，均取自 Panuzzo et al. 2024 并对照 arXiv 全文核实。
- **S1/S2/V 在 DR4 上的含义**：都有最小样本量，样本不足时判为"不可评估"，不会空洞地通过。
- **F-DR4**：51 个 DR3 幸存候选（survivors）各得到 8 个有序标签之一。
- **S3-DR4**：新候选设有先计数的停止规则。

**代码**：

- `run.py` 加入 `PARAMS` 与 `RELEASES`，所有 DR4 判据都由代码计算；
- 新增纯函数模块 `selection.py`，以及不联网的测试 `test_selection.py`、`test_dr4_criteria.py`、`test_run_guard.py`；
- 保护机制：结果先存档再切换发布，每个结果文件小于 1 MB，全部算完才写出；
- 发布日的辅助脚本 `dr4_query.py` 加入 `archive` 命令。

**DR3 重跑**（在 2026-11-25 数据库下线之前）：

- **新增**：`reference_ids.json`（109 个 DR3 编号的位置与星等），以及 `bh_candidates` 中的 `period_error`。
- **数值不变**：除下一条外，DR3 的预注册与事后数值全部不变。
- **例外**：BH2 的蒙特卡罗（Monte Carlo）中位数由 8.521 变为 8.517 M☉（−0.575σ → −0.581σ），判定不变。原因是 BH2 所用协方差（covariance）块的条件数（condition number）约 1.8e7，新环境的 LAPACK 给出另一种等价分解；变化约为一个中位数标准误（standard error of the median，约 0.005 M☉）。
- **结论**：DR3 的蒙特卡罗数值不能在不同机器之间逐位复现。

**环境**：本机用户目录里的 numpy 2 与 Anaconda 的 astropy 不兼容。为此在 `%LOCALAPPDATA%\astrolab\venv` 建了虚拟环境，用法写在不入库的 `CLAUDE.local.md`。

**DR4 演练（rehearsal）**：在暂存目录（scratchpad）中把 DR4 的模式（schema）临时指向 DR3 数据，跑通整条 DR4 路径。结果符合预期：

- 109/109 个编号解析成功；
- R1–R3 不可评估（协方差未确认可信），S1、S2、V 通过；
- 51 个幸存候选全部为 `persists`，S3 为 0。

**审查中抓到的真错误**（修复前代码从未在 DR4 上运行，所以没有造成实际影响）：

- 有一个编号未解析时，pandas 把 19 位的 Gaia 编号转成 float64，所有编号都会被悄悄改错；
- 去重让服务器的行序决定保留哪个解；
- 未经计数的候选取数绕过了 S3 的停止规则；
- 有几个文件可能超过 1 MB 的上限。

**网页**：`web/index.html` 按 `summary.release` 显示 DR3 或 DR4 的判据；`results/dr3/` 存在时提供 DR4/DR3 切换。

**双闸审查（dual-gate review）**：三个环节都已通过，过程见计划 008 的执行记录。

## 2026-11-11

### 准备工作

**确定数据结构**
- 用表访问协议（TAP, Table Access Protocol）查询 `TAP_SCHEMA`，取得 `nss_two_body_orbit` 的列说明。说明中只写了"`bit_index` 是对上面各字段的掩码（mask）"。`TAP_SCHEMA` 返回的列顺序并不可靠，例如 ra、dec 排在了最后，所以无法据此确定参数顺序。
- 让网页读取子智能体（subagent）阅读官方文档，再以 Gaia 数据处理与分析联盟（DPAC, Data Processing and Analysis Consortium）的官方包 `nsstools` 源码为准，确定了相关矩阵（correlation matrix）`corr_vec` 的参数顺序：
  - `Orbital` 解：ra, dec, parallax, pmra, pmdec, A, B, F, G, e, P, T
  - `AstroSpectroSB1` 解：在 e, P, T 之前加入 C, H, γ
  - 存储方式：上三角，按列优先（column-major）
- **死路（dead end）**：文档子智能体曾经推断"把参数列表倒过来读就是比特顺序"，这个推断与官方实现不符。教训是 packed 字段的顺序只能以官方实现为准，并且要写单元测试（unit test）。现在 `tests/test_orbits.py` 会逐元素对照 `nsstools`。
- 实测：BH1 是 12 参数的 `Orbital` 解，`corr_vec` 长 66；BH2 是 15 参数的 `AstroSpectroSB1` 解，`corr_vec` 长 105。所以 `corr_vec` 只覆盖拟合了的参数。BH3 在 DR3 的轨道表中确实没有解。

**服务器端查询的两个坑**
1. Gaia 的 `/sync` 端点间歇性返回 HTTP 503。在核心库 `fetch` 中加入了退避重试（backoff retry），并在必要时自动改用异步（async）端点。
2. 把质量函数（mass function）整个内联进 WHERE 子句会解析失败。逐项探测后发现，每个函数单独都能用，于是改成嵌套子查询（nested subqueries），逐层计算 a₀ 和 f_M。

以上两点已经写进技能 `.claude/skills/server-side-query/SKILL.md`。

**先计数，再下载**
- DR3 共有 169,227 个天体测量轨道解（astrometric orbital solutions）。
- 预注册（pre-registered）切割：f_M > 0.25 M☉，视差信噪比（parallax S/N）> 5。满足条件的有 3,343 个，在服务器端完成计算后下载。
- 作为对照：f_M > 0.1 时有 22,512 个。

### 结果（对照 README 中的预注册判据）

| 判据 | 结果 | 结论 |
|---|---|---|
| R1：BH1 | 只用 DR3 天体测量，M₂ = 13.3 (+2.9/−2.3) M☉；论文值 9.62 ± 0.18，偏差 +1.4σ | 通过 |
| R2：BH2 | M₂ = 8.52 (+0.61/−0.56) M☉；论文值 8.9 ± 0.3，偏差 −0.6σ | 通过 |
| S1：筛选规模与已知黑洞 | 3,343 行，结果文件约 0.4 MB；BH1、BH2 都在 M₂ > 3 的候选中 | 通过 |
| S2：中子星候选召回率 | 21/21，召回率（recall）100%；它们的 f_M 最小为 0.41 | 通过 |
| S3：M₂ > 3 的候选（探索性） | 87 个，其中已知 2 个，无质量标记的未知天体 5 个 | 待审稿 |
| D1：DR4 就绪 | 完整的 DR4 查询保存在 `results/dr4_screen_query.json` | 通过 |

R1 的补充说明：
- BH1 的 DR3 解中，Thiele–Innes 常数 G 的误差很大（±0.55 mas），所以只用天体测量时质量的不确定度大。
- 论文值结合了视向速度（radial velocity）随访，因而精度高得多。

S3 中 5 个无标记的未知天体：
- 4 个是 `OrbitalAlternative` 解，周期 20–90 d，给出 30–130 M☉ 这种物理上不合理的质量。这类解是 Gaia 为"有问题的源"提供的备选模型。不过它们没有被我们的预注册标记覆盖，**如果要排除，只能作为事后（post-hoc）标记，并注明理由**。
- 1 个是 Gaia DR3 6281177228434199296：`Orbital` 解，P = 154 d，距离 233 pc，类太阳主序星，M₂ ≈ 12 M☉。它的形态与 BH1 相似。我对它有"文献中做过随访、结论是假解"的模糊印象，但**没有核实之前不下任何结论**，已交给审稿子智能体查证。

### 独立审稿（referee）之后

审稿人找出了 10 个问题。我们逐条核对了代码、结果或论文原文，分类处理的明细见 README 第 6 节。最重要的几条如下。

**1. 预注册的质量标记（quality labels）本身没有经过验证**
- 这套标记把 BH1 标成了"低显著性（low-significance）"，把 BH2 标成了"巨星（giant）"。也就是说，如果盲目使用，两个真黑洞都会被当成可疑对象排除掉。
- 教训：**任何否决规则（veto）在使用之前，都必须先在已知的正样本（positive controls）上验证**，确认不会误杀真天体。

**2. S1 的执行与预注册不一致**
- README 中写的是"用论文中的 M₁"，代码里实际用的却是 FLAME 质量。
- 已改为按预注册的写法计算。两个黑洞的结论不变：BH1 M₂ = 12.8，BH2 M₂ = 8.5，都大于 3 M☉。

**3. R1 的检验力（statistical power）太弱**
- 合并误差约 2.6 M☉，即使代码有 40% 的误差也能通过。
- 事后（post-hoc）补充了 R1b：与 El-Badry 等人论文中**只用天体测量的解**比较。结果是 a₀ 偏差 0.09σ，M₂ 偏差 0.23σ，吻合得很好。

**4. 文献核实**
- 6281177228434199296 已在 El-Badry et al. 2023a 附录 E 中被视向速度随访排除。这一点我们对照论文原文核实过，不是只听审稿人转述。

**事后否决规则与验证**
- 规则 (i)：排除未经验证的 `OrbitalAlternative` 和 `OrbitalTargetedSearch` 解。
- 规则 (ii)：如果观测到的视向速度幅度 `rv_amplitude_robust` 小于轨道预测幅度的一半，则否决。预测的视向速度全幅为 2K，其中轨道倾角（inclination）由 cos i = (AG − BF)/a₀² 求出。
- **公式验证**：我们预测的幅度与论文表 E1 中 6 个源的值全部吻合，例如 167 对 171 ± 10、49 对 50 ± 2 km/s。
- **正样本验证**：23 个已知天体（BH1、BH2 和 21 个中子星候选）一个都没有被否决。不过其中只有 4 个有视向速度幅度数据，所以规则 (ii) 在正样本上的检验还偏弱。
- **与文献一致**：凡是有视向速度数据的源，规则 (ii) 的判定都与文献结论一致。

**否决之后的结果**
- 剩下 51 个未知候选，全部是巨星或低显著性的解，**没有一个是没有任何标记的主序星宿主**。不宣称任何发现。

**新发现的数据特性**
- 同一个天体可以有多条 NSS 解。关联表格时必须以（source_id, nss_solution_type）为键。

**页面检查**
- 用 `node --check` 检查网页脚本，发现一个变量重复声明（`labels`），已修复。
- 页面还没有在浏览器中做视觉检查。

### 结论

- BH1、BH2 只用 DR3 的复现成立。
- 服务器端筛选和否决规则已在正样本与文献上得到验证，可以用于 DR4。
- BH3 要等 DR4 才能复现，因此结论条目状态设为 `partial`。
