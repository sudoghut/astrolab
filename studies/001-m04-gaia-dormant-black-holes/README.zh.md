# M4：Gaia 休眠黑洞——DR3 复现与面向 DR4 的筛选

> English: [README.md](README.md)。以英文 `README.md` 为准（预注册与判据的权威文本）；本文件是它的中文译本，节号与表格一一对应，英文改动时在同一个 PR 中同步修改。网页在线版：[https://sudoghut.github.io/astrolab/studies/001-m04-gaia-dormant-black-holes/web/](https://sudoghut.github.io/astrolab/studies/001-m04-gaia-dormant-black-holes/web/)。

> 第 1–4 节写于 2026-11-11，在 run.py 之前（预注册，pre-registration）。
> 此后对这几节的修改必须附带注明日期的说明。

## 1. 问题

1. 仅凭 Gaia DR3 NSS（Non-Single Stars，非单星）天体测量轨道（astrometric orbits）（不做视向速度（RV, radial velocity）后续观测），能否复现
   El-Badry et al. (2023a,b) 发表的 Gaia BH1 与 BH2 暗伴星（dark companion）质量？
2. 对全部 DR3 天体测量轨道解做完全在服务器端的筛选（screen），能否找回
   已知的休眠致密天体（dormant compact objects）（BH1、BH2，以及 El-Badry et al. 2024 的 21 个中子星候选体（neutron-star candidates）），
   同时只下载 MB 量级的数据？
3. 这一筛选能否只改一个参数，就在 Gaia DR4（2026-12-02）上运行？

## 2. 假设与判据

**R1（BH1）。** 源 4373465352415301632 的 DR3 `Orbital` 解，取
M1 = 0.93 +/- 0.05 Msun（El-Badry et al. 2023a, Sec. 2.1），给出的 M2 与
发表值 9.62 +/- 0.18 Msun 相符：|M2_ours - 9.62| < 2 sigma_combined。

**R2（BH2）。** 源 5870569352746779008 的 DR3 `AstroSpectroSB1` 解，取
M1 = 1.07 +/- 0.19 Msun（El-Badry et al. 2023b, Sec. 3.5），给出的 M2 在 2 sigma 内与
8.9 +/- 0.3 Msun 相符。*事先记下的预期：* DR3 周期
（1352 +/- 45 d）与视向速度约束的 1277 d 不同，所以出现中等程度的偏差并不
意外；如果 R2 不通过，我们报告偏差及其原因，而不是调参。

**S1（筛选规模与黑洞找回）。** 服务器端筛选返回 < 50,000 行
（< 20 MB），并且用各自发表的 M1 时，BH1 与 BH2 都以 M2 > 3 Msun 出现。

**S2（中子星候选体召回率，recall）。** El-Badry et al. (2024) 的 21 个候选体中至少 19 个
（>= 90%）通过服务器端预选（pre-selection）（`f_M > 0.25 Msun`）。召回率低于此值
意味着预选对 DR4 来说过于激进，必须放宽。

**S3（新候选体，探索性）。** 以 Gaia FLAME（`astrophysical_parameters.mass_flame`，缺失时取 1 Msun）
估计 M1 时 M2 > 3 Msun 的解的数目，不带先验预期地报告。每个解都打上标签：已知（文献）/ 可能
虚假（质量标志，quality flags）/ 无法解释。本研究不作任何发现声明（discovery claim）。

**D1（DR4 就绪，DR4 readiness）。** 同一套代码对 `release="dr4"`（schema
`gaiadr4`）生成有效的 ADQL（Astronomical Data Query Language，天文数据查询语言），并对 `release="dr3"` 端到端运行。
*说明 2026-11-14（设计计划 008）：* 现在的检查使用 `screen.SCHEMAS` 中映射到 `dr4` 的 schema
（除非发布日显示另有名称，否则为 `gaiadr4`），而不是写死的名字；D1 的
含义不变。D1 是 DR3 运行的判据，在 DR4 运行中为"不适用"。

### 第 2 节的 DR4 补充（2026-11-14，写于 DR4 发布之前；预注册）

只在 DR4 运行（`PARAMS["release"] = "dr4"`）上评估。上面的 DR3 判据不
改变，继续对照 `results/dr3/` 中归档的 DR3 结果检查。所有 DR4
判据都由 `run.py` 计算（设计计划 008），不在发布当天手工计算。

**下文使用的定义。**
- *信息屏障（information barrier）*：下面的发布日决定（天体测量类型、未验证类型、
  `covariance_trusted`、用于 `epoch_gap_yr` 的 DR4 参考历元（reference epoch），以及——说明 2026-11-14，
  发布之前——视向速度幅度列和 DR3-DR4 交叉匹配（cross-match）表的说明，或
  "未发布"）只根据元数据和文档作出（TAP_SCHEMA、
  服务器端的类型计数、只返回每种类型计数的聚合查询、DR4 数据模型
  与发布论文；不查看任何源级（source-level）的行或数值），记录在 `log.md` 中，并在
  获取任何源级 DR4 数据（目标、对照、幸存者（survivors）、筛选）之前提交
  `PARAMS` / `RELEASES` / `screen.py` 的改动。看到这些数据之后再改动这些决定，
  必须作为事后（post-hoc）改动报告。
- *天体测量类型（astrometric types）*：机械地定义为服务器端计数
  `SELECT nss_solution_type, COUNT(*), COUNT(a_thiele_innes) ... GROUP BY nss_solution_type` 中
  带有 Thiele-Innes 常数（COUNT(a_thiele_innes) > 0）的 DR4 解类型；`screen.py` 中的 `ASTROMETRIC_TYPES["dr4"]`
  （自 2026-11-14 起每个发布版本一份列表，因此 DR3 查询不受影响）恰好设为这份列表
  （运行手册第 1 步）。
- *未验证类型（non-validated types）*：`PARAMS["unvalidated_types"]`。对 DR4 而言，指
  DR4 文档（数据模型或发布论文）描述为未经验证或可靠性较低的解类型，
  根据文档决定，在获取审核（vetting）查询之前写入 `log.md` 和 `PARAMS` 并注明日期。
  改动这个正式参数就是改动本预注册，并按此记录。
- *解析（resolution）*：一个 DR3 source_id "可解析"，是指它出现在 DR4 `gaia_source` 中且通过
  身份核对；否则，如果 DR4 发布了 DR3-DR4 交叉匹配（邻域，neighbourhood）表，且该表
  把它映射到某个 DR4 源（取角距离最小的邻居；两个邻居的角距离相差不超过 0.1 arcsec，
  或身份核对失败，都视为无匹配），则也算可解析；此时使用映射得到的
  DR4 id。身份核对：对照为本研究用到的全部 109 个 DR3 id（87 个 M2 > 3 Msun 的 DR3 行、
  21 个中子星候选体、BH3 和带文献标签的源；`results/dr3/reference_ids.json`）归档的 DR3 位置和 G 星等，
  把 DR3 位置用 DR4 自行（proper motion）推算到 DR4 参考历元（DR4 没有自行时不推算），
  偏差 < 2 arcsec 且 |G_DR4 - G_DR3| < 0.3 mag。不可解析的源报告为
  `unresolved`（未解析），并写明原因（未找到 / 有歧义：同一 id 有多行 / 位置偏差 / 星等），
  并且永远不计为
  科学结果。大幅度变星巨星（variable giants）可能通不过星等核对；这种偏差倾向于
  `unresolved`，并报告其数目。
- *缺失数据*（说明 2026-11-14，设计计划 008，发布之前）：FLAME 值为
  NULL、发布版本缺少 FLAME 列、以及 FLAME 值有歧义（同一源有多行
  FLAME）都算作缺失。缺少 `gaia_source` 或 `astrophysical_parameters` 表（或
  TAP_SCHEMA 查询两者都未列出）时，在获取任何源级数据之前停止运行：
  这需要一个在信息屏障下记录的发布日决定。
- *主解（primary solution）（R-sel）*，对每个源处处适用（目标、对照、幸存者、新
  候选体）：在该源的天体测量类型解中，已验证优先于
  未验证；其中 `AstroSpectroSB1` 优先，其次 `Orbital`，再次其他类型；平局时
  依次取 `significance` 最高者、|`goodness_of_fit`| 最小者、字典序
  最小的 `nss_solution_type`、最小的 `period`、再按 Thiele-Innes 常数 A、B、F、
  G 升序（缺失值排在最后；这些量全部相同的行视为同一个解），因此选择
  从不依赖行的顺序。所有解都会保存；
  判据使用主解。
- *否决（vetoes）*：(i) 类型否决：主解属于未验证类型；(ii) 视向速度否决：DR4
  `rv_amplitude_robust` < `PARAMS["rv_ratio_min"]`（0.5）x 由主轨道预测的
  视向速度最小到最大范围（2K，其中 cos i = (AG - BF)/a0^2，与第 5 节相同）。在 DR4 上，视向速度否决只在
  P < 1000 d（在约 66 个月的 DR4 基线（baseline）内至少两个轨道周期）且 e < 0.8（短暂的
  近星点尖峰可能落在稀疏的视向速度历元之间）、并且该列存在时才适用；否则
  为"不适用"，绝不算否决。偏心率缺失意味着伪圆（pseudo-circular）解，Gaia 对其固定
  e = 0（说明 2026-11-14，发布之前；DR3 代码在这种情况下已经使用 e = 0）。即便在这些限制之内，采样稀疏的轨道也可能显示
  比预测更小的范围，所以视向速度否决是证据，不是证明。如果 DR4 给该列改名，
  就使用其文档中定义相同的后继列（`RELEASES[...]["rv_amplitude_column"]`；
  配置的列名不在 TAP_SCHEMA 中时停止运行，以免拼写错误把否决关掉），在审核查询之前
  决定并记录在 `log.md` 中（与类型列表一样）；如果没有后继列，视向速度否决不适用。
- *不确定度（uncertainties）*：`run.py` 中 `RELEASES` 的 DR4 条目在发布日
  只凭文档（DR4 数据模型，或 DPAC（Data Processing and Analysis Consortium，数据处理与分析联盟）面向 DR4 发布的 `nsstools`）
  确认 `corr_vec` 参数顺序（运行手册第 1.5 步）之前，`covariance_trusted = False`，并在
  第一次正式 DR4 运行之前记录这一改动；为 False 期间，R1-R3 为"无法评估"，只报告
  中心值。如果在任何一次正式 DR4 运行之后才改动它，较早那次运行也一并报告。
  信息屏障之后，对 BH1 的 `corr_vec` 长度检查只能把它改回 False（并报告），
  绝不能改为 True。
  `RELEASES` 是本预注册的一部分：对它的任何其他改动都按此记录。

*发布日决定（2026-12-03，T-002；信息隔离：只依据 TAP_SCHEMA、聚合计数与 DR4 文档，在取任何单个源的
DR4 数据之前提交）。* DR4 与 DR3 的差别只有一部分在附录的预料之中：
- 模式（schema）为 `gaiadr4`；参考历元（reference epoch）2017.5（`epoch_gap_yr` = 1.5，与预设相同）。
- `nss_two_body_orbit` 把 `nss_solution_type` 改名为 `solution_type`，`goodness_of_fit` 改为 `gof`，
  `corr_vec` 改为 `correlations`，并且没有 Thiele-Innes 常数 C/H。天体测量轨道发布的是坎贝尔根数
  （Campbell elements：`semi_major_axis` a0 [mas]、`inclination`、`arg_periastron`、`pos_ascending_node`；
  DR4 文档 11.2.4.3.1），只有 `OrbitalAlternative` 保留 Thiele-Innes 常数。运行通过一个视图
  （`screen.orbit_from`）读取该表：恢复 DR3 列名，并按 DR3 的约定把坎贝尔根数换算成 Thiele-Innes 常数。
  在全部 132,616 个 `OrbitalAlternative` 行上，换算值与发布值的最大绝对差为 3e-13 mas（常数最大约
  467 mas）；所有类型上 AG - BF = a0^2 cos i 成立到 1e-15（聚合检查）。这六个类型没有角度为空的解
  （聚合计数），所以换算不会丢掉解。
- **天体测量类型规则的修订（预注册改动，在源级数据之前）。** 照字面执行规则（计数显示有已发布
  Thiele-Innes 常数的类型）只得到 `OrbitalAlternative`，因为 DR4 为其他天体测量轨道发布坎贝尔根数；
  规则写作时假定 DR4 沿用 DR3 的参数化。改为在视图上执行（已发布或换算得到的 Thiele-Innes 常数），
  得到 `AstroSpectroSB1`、`AstroSpectroSB2`、`Orbital`、`OrbitalAlternative`、
  `OrbitalPoorlyConstrained`、`VIMO`（共 4,339,110 个解）。
- 未验证类型（`PARAMS["unvalidated_types"]`，正式参数）：`OrbitalPoorlyConstrained`（文档称之为
  显著性 < 5 的"附加"解，其中相当一部分可能只是噪声）与 `OrbitalAlternative`（"主要用于低信噪比系统"；
  DR3 中的未验证类型）。DR4 没有 `OrbitalTargetedSearch` 类型。DR3 的取值保存在 `results/dr3/summary.json`。
- **修订（FLAME 表）。** 附录规定缺少 `astrophysical_parameters` 表时运行停止，等待发布日决定。DR4 没有
  这张表；FLAME 列（同名；与 DR3 一样以 GSP-Phot 参数为输入）在 `ap_xp` 中，由它替代
  （`screen.AP_TABLES`）。与停止相比，这一决定改变了 M1（因而改变 M2 与 `mass-below` 标签）。
- **修订（视向速度表）。** `rv_amplitude_robust`（名称与定义相同）从 `gaia_source` 移到了
  `all_source_rvs`；附录的"已文档化后继"条款针对改名的列，这里扩展到移表的列：从 `all_source_rvs` 读取
  （`RELEASES["dr4"]["rv_amplitude_table"]`）。一个源有多行视向速度记录时，其视向速度幅度视为缺失
  （计入 `ambiguous_rv_sources`），视向速度否决对它不适用。
- 交叉匹配：`dr3_neighbourhood`，含 `dr3_source_id`、DR4 编号列 `source_id`（不是预设的
  `dr4_source_id`）与以 mas 为单位的 `angular_distance`。
- `covariance_trusted` 保持 False：`correlations` 的参数顺序有文档（`bit_index`），但它针对坎贝尔根数，
  而 `astrolab.orbits` 传播的是 Thiele-Innes 协方差；扩展它属于核心库改动，需要单独审查。
  因此 R1–R3 为"不可评估"，只报告中心值。

**R1-DR4、R2-DR4。** 规则与 DR3 相同（|M2_ours - M2_paper| < 2 sigma_combined），使用
BH1 与 BH2 的 DR4 主解和第 2 节的 M1 值。没有 DR4 解或未解析：
"无法评估"。R1b（与已发表的仅 DR3 解比较）是只针对 DR3 的检查，
不在 DR4 上评估。

**R3（BH3）。** 如果 BH3（4318465066420528000）可解析且有天体测量类型的 DR4 解，
M1 = 0.76 +/- 0.05 Msun（Gaia Collaboration, Panuzzo et al. 2024, arXiv:2404.10486v2, Table 3）
给出的 M2 与发表值 32.70 +/- 0.82 Msun 相符：|M2_ours - 32.70| < 2 sigma_combined。
没有 DR4 解："无法评估"，不算失败。
*事先记下的预期：* 发表的质量来自同一流水线（pipeline）在相同约 66 个月数据上的
发布前运行（NSS 4.1），使用天体测量 + 视向速度联合（`AstroSpectroSB1`）
解：f_M = 31.23 +/- 0.81 Msun，P = 4253.1 +/- 98.5 d。对 `AstroSpectroSB1` 解而言，我们的
f_M = (a0/parallax)^3 / P^2 与他们基于 a1 的 f_M 是同一个量（该解的视差为 a0/a1），
因此不预期有方法上的偏差；他们的仅天体测量解给出 f_M =
32.03 +/- 0.64 Msun，主要由于周期较短（4194.7 d），会使 M2 高出约
0.8 Msun。因此 R3 是检验 NSS 4.1 与最终 DR4 流水线之间的一致性，
不是一次独立测量。

**S1-DR4。** DR4 筛选返回 < 50,000 行（先在服务器端计数；>= 50,000 时 S1-DR4
不通过，不获取筛选结果，依赖筛选的 S3-DR4 为"无法评估"，其余照常
计算；此后再跑的收紧筛选属于事后，其 S3 数字
绝不作为预注册结果解读），并且 BH1、BH2、BH3 中每个可解析且有
DR4 解的目标，用其发表的 M1 在主解上得到 M2 > 3 Msun；缺失的目标在这一部分中
列为"无法评估"。这一部分要通过，3 个目标中至少 2 个必须可评估；少于 2 个时，S1-DR4 为"无法评估"（绝不因缺数据而算通过）。

**S2-DR4。** 在 El-Badry et al. (2024) 的 21 个候选体中，N_eval 是可解析且有
天体测量类型 DR4 解的那些；候选体的主解满足筛选
切割（天体测量类型、视差信噪比（S/N, signal-to-noise ratio）> 5、f_M > 0.25 Msun；含义与 DR3 上的 `in_screen` 相同）即算通过，
在获取的解上评估，因此 S2-DR4 不依赖于获取筛选结果。
通过：N_eval >= 15 且通过数 >= ceil(0.9 N_eval)。N_eval < 15："无法评估"。星表
召回率（21 个中有多少有任何 DR4 解）单独报告。与 DR3 一样，这项检验
很弱（DR3 上最弱的 f_M 为 0.41，切割为 0.25）。

**V-DR4（对照上的否决）。** 对照（controls）：BH1、BH2、BH3 与 21 个中子星候选体。对照的主解
被 (i) 或 (ii) 否决时，该对照即被否决。没有 DR4 解或
未解析的对照列出但不计数；N_ctrl 是计入的数目。通过：N_ctrl >= 15 且计入的对照
无一被否决；N_ctrl < 15："无法评估"。同时报告视向速度否决适用的计入对照数目
（DR3 上为 23 个中的 4 个）：少于 5 时，检验的视向速度部分
报告为弱。对照被否决意味着否决规则在 DR4 上失效；予以报告，不
重新调参。

**F-DR4（51 个 DR3 幸存者）。** 51 个既非已知、未被否决、
也未被驳倒的 DR3 候选体，每个恰好得到一个标签，取第一个适用者：
1. `unresolved`（见"解析"）；
2. `solution-gone`：没有天体测量类型的 DR4 解；
3. `type-vetoed`：主解属于未验证类型；
4. `insufficient`：主解的视差 <= 0 或视差信噪比 <= 5，或缺少
   周期、周期误差或 a0（DR4 主解的，或归档 DR3 值的；说明
   2026-11-14，发布之前）；
5. `rv-vetoed`：视向速度否决适用且触发；
6. `mass-below`：M2 <= 3 Msun，其中 M1 = DR4 FLAME `mass_flame`（若对该源是有限数值；缺列或
   NULL 值算作缺失），否则取 DR3 的 `m1_used`；
7. `period-changed`：|P_DR4 - P_DR3| >= 3 sqrt(sigma_P,DR3^2 + sigma_P,DR4^2)；
8. `persists`：以上都不符合。
另外报告、但不用于打标签的：P_DR4/P_DR3（接近 0.5 或 2 的值标记为可能的
混叠（aliases））与 a0_DR4/a0_DR3。P_DR3 > ~1000 d（超出 DR3 基线）时周期检验很弱。
结果是各标签的计数，以及视向速度否决适用的幸存者数目
（51 个中有 28 个 P_DR3 > 1000 d，对它们来说 `persists` 只依赖周期和质量）。不作
发现声明：`persists` 的意思是"仍是候选体"。

**S3-DR4（新候选体，探索性）。** 成员资格：至少有一条
M2 > 3 Msun（FLAME M1，缺失时取 1 Msun）筛选行、且解析之后不属于 87 个 M2 > 3 Msun 的 DR3 行的 DR4 源。
它们的主解在其全部 DR4 解中选择（为这些源专门获取，不只是筛选行）；
标签、否决和报告的"主解 M2 > 3"计数都使用
主解。它们的 id 完整保存（放在各自的结果文件中，使每个文件都在 1 MB 以下）。对照
DR3 之后发表的文献（包括 Gaia DR4 发布论文）核查它们。没有先验
预期，也不作发现声明。

### DR4 结果的事后分解（T-078；写于 2026-12-03，在 DR4 结果与审稿之后、本分析运行之前）

不是判据：DR4 附录的任何判定与标签都不改变。它用运行前在此定义的读数回答审稿人的问题（第 6c 节）；这些读数不是盲测：审稿人已经用缓存数据估计过 (a)-(c)，
偏移量与 G_RVS 上限也是看到数据后选的，所以它们是可复现的读数，不是检验。由 `run.py`
在 DR4 运行中计算，所用数据都是运行本来就取的（另加 `all_source_rvs` 的 `grvs_mag` 与一次服务器端计数），保存在
`summary.json` 的 `post_hoc_dr4` 下，并给 `survivors_dr4.json` 加上逐个幸存候选的列。旋钮：`PARAMS["post_hoc"]`。

- *样本*：51 个 DR3 幸存候选（F-DR4）；匹配集是有 DR4 主解的那些。
- *(a) 2 x 2 分解*：对每个匹配的幸存候选，在四个格子中计算 M2：{DR3 轨道、DR4 轨道} x {DR3 M1、DR4 M1}。DR3 轨道：存档的
  DR3 f_M（`results/dr3/bh_candidates.json`）；DR4 轨道：DR4 主解的 f_M；DR3 M1：存档的 `m1_used`；DR4 M1：与 F-DR4 相同
  （DR4 FLAME 为有限值时用它，否则用 DR3 的 `m1_used`）。读数：每个格子中 M2 > 3 Msun 的数目；在 F-DR4 为 `mass-below`
  的幸存候选中，"M1 驱动"= M2(DR4 轨道、DR3 M1) > 3，其余为"轨道驱动"。
- *(b) 视差分支*：DR4 轨道与 DR4 M1，视差分别加 +delta 与 -delta（`plx_shift_mas` = 0.03 mas：DR4 视差比 DR3 中位小 0.03 mas，
  所以 +delta 朝 DR3 方向移动；两个符号都计算；f_M 与视差的 -3 次方成正比）。读数：每种偏移下 M2 > 3 的匹配幸存候选数与 F-DR4 `persists` 数；BH1、BH2、BH3
  在每种偏移下的中心值 M2，以及 BH1、BH2 用 DR3 视差时的中心值 M2。
- *(c) 外部 M1 分支*：对按本研究现有规则标为巨星的匹配幸存候选（DR4 FLAME 半径 > 3 Rsun，或 M_G < 3 且 BP-RP > 0.9），
  M1 分别取 `giant_m1` 中的每个值（1.0 与 1.5 Msun），用 DR4 轨道。读数：每个取值下 M2 > 3 的 F-DR4 `persists` 数；
  以及 M2 > M1（DR4 轨道与 M1）的 `persists` 数。
- *(d) 视向速度的信息量*：视向速度否决适用的对照或幸存候选，若其 `all_source_rvs.grvs_mag` <= `rv_grvs_max`（12.0，
  约为 DR3 中 `rv_amplitude_robust` 的覆盖范围），记为"视向速度有信息"。读数：有信息的对照数、其中被视向速度否决的数目，
  有信息的不足 5 个时记"视向速度一半偏弱"（V-DR4 的阈值）；幸存候选给出同样的计数。
- *(e) 类型排除*：去掉 `exclude_types` 中类型后筛选的服务器端计数（VIMO：半长轴是变星分量的；AstroSpectroSB2：发光伴星）。
  仅作描述；S1-DR4 不重新判定。
- DR4 已知问题列表（560 个应排除的解、686 个主次分量对调的解）只在 DPAC 以档案表或小文件形式发布时核对；否则报告"未核对"。

### 用 DR4 协方差做事后 R1-R3（T-077；写于 2026-12-03，在 DR4 运行之后、本分析运行之前）

不是判据。DR4 附录规定在 `corr_vec` 顺序得到确认之前 `covariance_trusted = False`，并且在信息隔离之后只允许把它从 True 改为 False，
不允许改为 True。所以预注册的 R1-R3 永远是"不可评估"。本节以事后检查的形式做同样的比较，协方差按 DR4 文档给出的顺序构建。

- *顺序。* DR4 数据模型（`nss_two_body_orbit` 的 `bit_index` 字段）按类型列出相关参数。Orbital：ra、dec、parallax、pmra、pmdec、
  semi_major_axis、arg_periastron、pos_ascending_node、inclination、eccentricity、period、t_periastron。AstroSpectroSB1：前九个，
  然后 semi_amplitude_primary、center_of_mass_velocity、eccentricity、period、t_periastron。`bit_index` 开头的 1 之后的各位就是这些
  参数，按此顺序排列（最后一个对应最低位）；为 0 的位是固定参数，其相关系数为 NaN。数据模型中 Circular 与 Faceon 的行（8155、
  8167、32635）恰好清掉预期的位，这不依赖数据地证实了位的约定以及几个角度与偏心率的位置；其余参数的顺序依据数据模型的列表。`correlations` 是对拟合参数的按列存储上三角
  （`astrolab.orbits.dr4_covariance`）。
- *写作之前已看到的。* DR4 运行的中心值 M2（BH1 10.36、BH2 10.28、BH3 34.50），T-078 的读数（换用 DR3 视差时 BH1 9.89、BH2 8.26），
  以及审稿人的粗略预期（R1 约 2 sigma，R2 超过 2.5 sigma）。还有三个目标的 `bit_index` 与有限相关系数的个数（BH1 与 BH2 为 12 个参数、
  66 个，Orbital Elliptical；BH3 为 14 个、91 个，AstroSpectroSB1 Elliptical；探索脚本 `dr4_target_correlations.py`）。还没有算过任何
  基于协方差的 M2。
- *规则。* 与 R1-R3 相同：从 DR4 的联合协方差抽取 20,000 组 (parallax, semi_major_axis, period)，M1 ~ N(M1, sigma_M1) 取第 2 节的值
  （种子 42，与 DR3 相同）；sigma_ours 取 16-84% 区间的一半；若 |M2_中位数 - M2_paper| < 2 sigma_combined 则通过，
  sigma_combined = hypot(sigma_ours, sigma_paper)。标签：BH1、BH2、BH3 各为"事后通过"或"事后不通过"；协方差无法构建时（长度不对、
  某个拟合参数没有误差、(parallax, semi_major_axis, period) 子块不正定）为"不可评估（原因）"。
- *预期（现在写明）。* 由中心值与 T-078 的视差读数：BH3 在 2 sigma 之内（其中心值约比论文高 2 个 sigma_paper，sigma_ours 以平方和加入）；
  BH2 偏高，最可能事后不通过；
  BH1 难以预料（中心值约比论文高 4 个 sigma_paper，但它在 DR4 的 sigma_ours 还不知道）。无论哪种结果，解读都要说明 BH2 在 DR4 的主解只用天体测量，而论文的质量用了视向速度，
  并且没有做视差零点改正。
- *重跑。* 加入坎贝尔列会改变每条 DR4 查询的文本，所以重跑会重新取 DR4 的解（计数与筛选计数在服务器端完成；解的查询不到 100 行）。
  提交结果之前，把预注册的 DR4 判定、标签与计数与已提交的运行比较，任何差别都写入 log.md。
- 输出：`summary.json` 的 `post_hoc_dr4.r_dr4_covariance` 与 `reproduction.json`（每个目标的 `post_hoc_dr4_covariance`）。
  `summary.dr4.R` 中的预注册判定不变。

### 用 DR4 视差偏差改正做事后 R1-R3 与幸存候选质量（T-081；写于 2026-12-03，在 T-077 之后、本分析运行之前）

不是判据；预注册的内容都不变。T-077 的审稿认为，事后质量偏高很可能来自未改正的 DR4 视差。这里用偏差改正重做 T-077 的规则与幸存候选的质量。

- *改正（[V]，2026-12-03 读取）。* DR4 视差偏差页面说，改正后视差为 parallax 减去 `tentative_parallax_bias`（"note the minus sign!"；
  https://www.cosmos.esa.int/web/gaia/dr4-parallax-bias-correction）。该偏差是为单星计算的，但 DR4 休眠黑洞论文（Gaia 合作组 Mazeh 等，
  arXiv:2612.04279，第 2.1 节）把它用于天体测量双星，并引用了一项验证（Fabricius 等 2026），说明这样做能改善它们的视差；论文还加了 7 微角秒的高斯噪声，
  用来计入偏差本身的不确定度。我们照此处理：轨道解的视差减去同一个源的 `gaia_source.tentative_parallax_bias`，并在视差方差上以平方和加
  0.007 mas（`PARAMS["post_hoc"]["plx_floor_mas"]`）。没有偏差值的源如实报告，不做改正。
- *目标。* 沿用 T-077 的规则（20,000 次抽样，种子 42，第 2 节的 M1，与原论文比较的 2 sigma 规则），标签为"事后通过"或"事后不通过"。
  同时描述性地报告与 DR4 论文 Table 1 质量的偏差（BH1 8.69 ± 0.20、BH2 8.89 ± 0.15、BH3 31.11 +0.62/−0.60 Msun；[V]，取自 arXiv HTML）。
  这些质量用的是改进轨道和论文自己的 M1（0.93、0.97、0.81），所以与它们有差别是预料之中的，不是检验。
- *幸存候选。* 对每个匹配上的 DR3 幸存候选，用偏差改正后的视差计算 M2（DR4 轨道，f_M 按视差的 -3 次方缩放，M1 与 F-DR4 相同）。
  读数：M2 > 3 Msun 的数目，分别在 9 个 `persists` 与 41 个 `mass-below` 中统计，以及改用 DR3 M1 时的数目。F-DR4 的标签不变。
- *写作之前已看到的。* T-077 的结果与审稿（论文的改正后视差比我们的原始视差大 0.055-0.061 mas；审稿人重算的中心值 M2 为 9.67、8.53、
  31.41）；T-078 的读数（+0.03 mas 时 9 个 persists 中剩 4 个）。还没有取过任何偏差值。
- *预期（现在写明）。* 三个目标都在原论文的 2 sigma 之内；BH1 约比 DR4 论文的 8.69 高 3 sigma（轨道与 M1 都不同）；偏差中位数约 −0.06 mas，
  幸存候选的质量会进一步降低，9 个 persists 中仍高于 3 Msun 的少于 4 个。
- *数据。* 一次查询：已取 DR4 解的源的 `tentative_parallax_bias`（在 S3 停止规则生效时约 60 个，与现在相同；否则至多为 S3 候选的编号，
  每 500 个一组，几 MB）。
- 输出：`summary.json` 的 `post_hoc_dr4.r_dr4_bias_corrected` 与 `post_hoc_dr4.f_bias_corrected`；每个目标在 `reproduction.json` 中的
  `post_hoc_dr4_bias_corrected`；每个幸存候选在 `survivors_dr4.json` 中的 `parallax_bias`、`m2_dr4_corrected`。

### 对 persists 的 M1 与 a1 的事后检查（T-079；写于 2026-12-03，在 T-081 之后、本分析运行之前）

不是判据；预注册的内容都不变。T-078 与 T-081 的审稿发现，F-DR4 的 9 个 `persists` 依赖 DR4 FLAME 给出的较大 M1（用偏差改正后的视差，有 4 个
仍高于 3 Msun，其中 3 个 M2 < M1）；并发现对 AstroSpectroSB1 解按视差缩放 f_M 可能不自洽。全程使用 T-081 的偏差改正后视差：

- *(a) Gaia DR4 内的其他 M1。* 对每个匹配的幸存候选，用 FLAME（XP）的 16% 与 84% 界（`mass_flame_lower/upper`）以及以 RVS 光谱参数为输入的
  FLAME 质量（`ap_rvs.mass_flame_spec`，若有）作 M1 计算 M2；记录 `ap_xp.flags_flame` 与 `evolstage_flame`。在 9 个 persists 上的读数：各种 M1
  下 M2 > 3 Msun 的数目、有 FLAME-spec 质量的数目，以及 M2 > M1（FLAME 与 FLAME-spec）的数目。不做（现在写明）：等龄线质量或 APOGEE/GALAH
  质量，它们需要 Gaia 档案之外的数据。
- *(b) 由天体测量与由视向速度轨道得到的 a1（AstroSpectroSB1）。* rho = a1_astro / a1_spec，其中 a1_astro = a0 / 改正后视差（AU），
  a1_spec = K P sqrt(1 − e²) / (2 pi sin i)（AU，由 `semi_amplitude_primary`、周期、偏心率与倾角得到）；对视差自洽的暗伴星 rho = 1。
  读数：AstroSpectroSB1 幸存候选（50 个中 33 个）与 BH3：rho 计算两次，用档案视差（rho_raw）与用改正后视差；各给出中位数、范围与在 5% 以内的
  数目，rho_raw 在 0.1% 以内的数目，以及偏心率缺失而取 0 的行（伪圆轨道）。现在固定解读（同日按第一闸审查修订，仍在运行之前）：若所有有限的
  rho_raw 都在 1 的 0.1% 以内，则拟合把 a0 / 视差与视向速度轨道绑定在一起，rho 不是独立的检查，用改正后视差的 rho 恒等于
  parallax / (parallax − bias)，不含任何信息；6g 第 3 条关于按视差缩放的疑问作为建模问题保留。否则把改正后的 rho 作为对视差的检查报告
  （发光伴星会使 rho < 1）。没有有限的 rho_raw 时为"no finite rho"。
- *(c) 放弃（现在写明）。* 原 T-079 中在参考样本上测量视差差异，已由 T-081 的官方偏差改正取代（改正后视差与 DR4 论文相差 ≤ 0.009 mas）。
- *写作之前已看到的。* T-078、T-077 与 T-081 的结果与审稿（特别是 4 个高于 3 Msun 的 persists，其 M1 为 4.59、4.54、6.50 与 1.54）。还没有
  算过任何 FLAME-spec 值、标志或 rho。
- *预期（现在写明）。* (a) 在 FLAME 16% 界下，仍高于 3 Msun 的 persists 更少；这些巨星中只有部分有 FLAME-spec 质量。(b) rho_raw 绑定在 1
  （Gaia 的 AstroSpectroSB1 模型在天体测量与视向速度两部分之间共用轨道），所以不是独立检查。没有有限 FLAME 质量的 persists（M1 退回 DR3 的值）
  单独计数。
- *数据。* 两次查询：已取 DR4 解的源的 `ap_xp` 标志与 `ap_rvs` FLAME-spec（S3 停止规则生效时约 60 个，与现在相同；否则至多为 S3 候选的编号，
  每 500 个一组，几 MB）。
- 输出：`summary.json` 的 `post_hoc_dr4.t079`（其中 `a1_ratio_targets` 给出 BH3 的原始与改正后 rho，以及按同一规则得到的它自己的绑定解读）；
  每个幸存候选的新字段在 `survivors_dr4.json`；BH3 的 `a1_ratio_raw` 与 `a1_ratio_bias_corrected` 在 `reproduction.json`。

### 对 rho 与不依赖视差的 M2 的事后蒙特卡罗（T-082；写于 2026-12-03，在 T-079 之后、本分析运行之前）

不是判据；预注册的内容都不变。T-079 的审稿要求给出决定性的、不依赖视差的量及其不确定度。对每个有偏差值的 AstroSpectroSB1 幸存候选以及 BH3：

- *抽样。* 从 DR4 联合协方差（`astrolab.orbits.dr4_covariance`，取这六个参数的子块）中抽取 4,000 组（种子 42）(parallax, semi_major_axis,
  inclination, semi_amplitude_primary, eccentricity, period)；视差用 T-081 的偏差改正并加 0.007 mas 下限；固定的偏心率（伪圆轨道）取 0。
- *量。* rho = (a0 / 改正后视差) / a1_spec，其中 a1_spec = K P sqrt(1 − e²) / (2 pi sin i)；不依赖视差的 M2 由光谱质量函数
  f = 1.0361e-7 (1 − e²)^1.5 K³ P / sin³ i（Msun，K 以 km/s、P 以天为单位）得到，M1 取 {FLAME、FLAME-spec、0.7 FLAME、1.3 FLAME}（幸存候选）
  或论文的 M1（BH3）。
- *与暗伴星相容（现在固定的规则，来自审稿）：* (i) rho 的 2.3-97.7% 区间包含 1；(ii) 对每个可用的 M1，不依赖视差的 M2 中位数都大于 M1；
  (iii) 逐次抽样、对每个可用的 M1，发光成分比例 beta = B (1 − rho)（B = M2 / (M1 + M2)）小于由两颗 M2/2 主序星组成的内层双星会给出的比例
  beta_pair = L_pair / (L_pair + L_giant)（L_pair = 2 (M2/2)^4 Lsun，热光度，粗略的主序关系；对冷巨星而言相对 G 波段是保守的；L_giant = `ap_xp.lum_flame`）的
  抽样至少占 97.725%。三条都须成立。（同日按双闸审查修订，仍在运行之前：初稿只用中位数 M2 与 FLAME 的 M1。）L_giant 依赖距离，所以 (iii) 不是不依赖视差的，
  其不确定度也没有传播。rho 非有限或视差 ≤ 0 的抽样会被去掉并记录数目（`n_ok`）；在 (iii) 中被去掉的抽样算作未排除（比例对全部抽样计算）；
  没有有效抽样的源为"不可评估"；没有 `lum_flame` 的源不能满足 (iii)。
- *已知答案（BH3）。* 用论文的 M1（0.76）：若 rho 的区间包含 1，且不依赖视差的 M2 与 32.70 相差在 2 sigma_paper 之内，则通过（32.70 是原论文的值，与 R3 相同；DR4 论文的 31.11
  用的是改进轨道）。`post_hoc_dr4.t082.reading` 为"ok"、"known answer failed"或"known answer not evaluable"；只有为"ok"时才解读幸存候选的读数。
- *读数。* 对 AstroSpectroSB1 幸存候选：评估的数目、rho 与 1 相容的数目、与暗伴星相容的数目；其中每个 persist 给出完整记录。
- *写作之前已看到的。* T-079 的结果与审稿（中心值 rho、审稿人线性传播的 sigma_rho 约 0.04、由 K 得到的 BH3 约 32.4 Msun）。还没有对 rho 或不依赖视差的
  M2 做过蒙特卡罗。
- *预期（现在写明）。* BH3 通过已知答案。与暗伴星相容的幸存候选很少；persists 中至多 5296919570584886016（rho 0.97），而除非它的巨星相对于 2 × 1.7 Msun
  的内层双星非常亮，它会在 (iii) 上不通过。
- *数据。* 在 T-079 的 `ap_xp` 查询中加入 `lum_flame`（TAP_SCHEMA 中 `gaiadr4.ap_xp` 列有此列；同样约 60 个源；查询文本改变，所以会有一次新的小查询，
  不是只用缓存）。
- 输出：`summary.json` 的 `post_hoc_dr4.t082`（含 `known_answer`）；每个幸存候选在 `survivors_dr4.json` 中的 `t082`；BH3 在 `reproduction.json`
  中的 `t082_known_answer`。

### T-082 规则的事后校准与 DR4 中 K 的参数化（T-083；写于 2026-12-03，在 T-082 之后、校准运行之前）

不是判据；预注册的内容都不变。

- *(A) DR4 AstroSpectroSB1 模型中的 K（文档，2026-12-03 读取）。* DR4 文档 11.8.3 在天体测量模型的基础上构建联合解，并写出
  K1 = kappa P a1 sin i / sqrt(1 − e²)，其中 a1 = （角半长轴 a1）/ 视差（式 11.110）；数据模型的 `bit_index` 表列出 AstroSpectroSB1 的列为 ra、dec、
  parallax、pmra、pmdec、semi_major_axis、arg_periastron、pos_ascending_node、inclination、semi_amplitude_primary、center_of_mass_velocity、eccentricity、
  period、t_periastron，32767 时全部拟合（逐字），与我们所用的顺序一致。所以顺序没有错（这是可以确定的部分）。K 与倾角、视差的相关与"联合拟合共享 i、P、e 与视差"相容，但具体如何产生是推断（若 K 按 a1/视差导出，
  它与视差应为负相关，而缓存的 42 行全为正）。K 是独立拟合的值，并不恒等地绑定于光心：rho 不等于 1（例如 6058017496664039168 为 0.81-0.89）。rho 仍是对视差
  与光心的联合检查，蒙特卡罗已经使用了完整协方差。（同日按第一闸审查修订，仍在校准运行之前。）
- *(C) 已知问题列表。* DR4 的两份 NSS 列表（约 560 个应排除的解、686 个主次分量对调）只涉及 EclipsingSpectroSBx 解，与 AstroSpectroSB1 和 Orbital 无关；不下载。
- *(B) 注入校准。* 对每个被 T-082 判为与暗伴星相容的幸存候选：用它自己的轨道（改正后视差、周期、偏心率、倾角）与协方差子块构造模拟，其真实的 a0 与 K
  来自质量为 M1（其 FLAME M1，FLAME 缺失时用 DR3 的 M1）、光度为 `lum_flame` 的巨星，加上总质量为 M2（用该 M1 得到的不依赖视差的 M2）的伴星，分四种配置：
  暗（一个暗天体）；主序双星（两颗 M2/2）；主序三星（三颗 M2/3）；1.4 Msun 中子星加一颗 M2 − 1.4 的主序星（仅当 M2 > 1.5 Msun）；以及为扫描边界，把双星的光分别乘以 0.5、1.5 与 2。等质量
  双星的光恰好落在规则 (iii) 的边界上，所以它的比例按构造约为 2.3%，不是测出的假阳性率；缩放后的双星测量规则在边界两侧的表现。主序光度 L = M^4 Lsun，与规则相同（所以这一
  校准检验的是规则对其自身光度模型的表现，而不是对真实恒星）。光心 a0 = a (B − beta)，主星轨道 a1 = a B。每种配置 200 个模拟（`PARAMS["post_hoc"]["t083_n_mocks"]`），
  每个模拟从协方差子块中抽一次噪声（加上视差下限：真实视差也带有偏差改正的不确定度，rho_mc 随后像对数据一样为它建模），然后像数据一样套用 T-082 的全部规则（rho_mc 用 4,000 次抽样、
  dark_consistency）。模拟没有系统项（多数幸存候选的数据 rho 中位数低于 1），没有发光伴星谱线混合导致的 K 偏低，并且用热光度（bolometric，全波段总光度）而不是 G 波段光度，所以暗配置
  的比例是功效的上限，这一校准只是检验规则对其自身光度模型的表现。
- *读数。* 每种配置被判为相容的比例与通过每条条件的比例。规则的功效是暗配置的比例；对某种配置的假阳性率是该配置的比例。处在边界或边界以上的双星（等质量双星、1.5 倍、2 倍）被判为相容的比例名义上至多约 2.3%（规则 (iii) 是该水平的单侧检验），
  所以它们的比例检验的是实现，而不是规则的区分能力。现在固定解读（运行前两次修订）：功效：若暗配置的比例至少 0.5，则"对这个源，规则对暗伴星有功效"；否则"对这个源，规则缺乏功效"。
  光度模型敏感度（light-model sensitivity）：若 0.5 倍双星的比例至少 0.5，则"亮度为 L = M^4 一半的双星会被判为相容"；否则"亮度为 L = M^4 一半的双星多数不会被判为相容"；只在功效读数为"有功效"时解读，否则报告为"不提供信息"（not informative）。
  三星与中子星配置只报告，不设门槛。
- *写作之前已看到的。* T-082 的结果及其审稿人对这个源的数字（内层三星排除比例 0.62，中子星加主序星不能排除）。还没有运行任何模拟。
- *预期（现在写明）。* 暗配置比例高；等质量双星约 0.02（按构造）；0.5 倍高，1.5 倍与 2 倍低；三星相当可观（其光约为双星的 0.3）；中子星加主序星低，与双星
  相近（对 5296919570584886016，它的光约为双星的 0.9）。（运行前改正：初稿预期中子星情形比例高，把"数据不能排除它"与"它的模拟被判为相容"混为一谈。）
- 输出：`summary.json` 的 `post_hoc_dr4.t083`（按源）；`survivors_dr4.json` 中每个幸存候选的 `t083`。

## 3. 数据（附大小估计）

| 输入 | 来源 | 选择条件 | 预估行数 / 大小 |
|---|---|---|---|
| BH1、BH2 的完整 NSS 行，含 `corr_vec` | `gaiadr3.nss_two_body_orbit`（TAP gaia） | 3 个 source_id | 2 行，< 10 kB |
| 黑洞坐标/测光 | `gaiadr3.gaia_source` | 3 个 source_id | 3 行 |
| 筛选 | `nss_two_body_orbit` JOIN `gaia_source` LEFT JOIN `astrophysical_parameters` | 天体测量轨道类型，`parallax_over_error > 5`，`f_M > 0.25`（在 ADQL 中计算） | 先用 COUNT 核对；预计 10^3-10^4 行，< 5 MB |
| 中子星候选体 | El-Badry et al. 2024 Table 1（21 个 source_id、M2、P） | 从 arXiv:2405.00089v2 HTML 版转录 | 21 行，在 `ns_candidates_elbadry2024.json` 中 |

*说明 2026-11-14（设计计划 008）：* DR3 重跑增加一项输入，即本研究用到的
109 个 DR3 id 的 DR3 位置和 G（`gaiadr3.gaia_source`，< 200 行，< 50 kB），归档为
`reference_ids.json`，用于 DR4 身份核对。

DR3 表共有约 443k 个解；我们从不下载它。质量
函数（mass function）在服务器端计算。

### 第 3 节的 DR4 补充（2026-11-14，DR4 发布之前）

| 输入 | 来源 | 选择条件 | 预估行数 / 大小 |
|---|---|---|---|
| DR4 的 schema、表、列、解类型 | `TAP_SCHEMA`；对 `nss_two_body_orbit` 做 GROUP BY | 元数据 | 每项 < 1,000 行 |
| DR3 id 的解析 | DR4 `gaia_source`（以及已发布时的 DR3-DR4 交叉匹配表） | 109 个不重复的 DR3 source_id（87 个 M2 > 3 的 DR3 行，含 BH1、BH2 与 51 个幸存者；21 个中子星；BH3；带文献标签的源） | < 300 行 |
| 筛选候选体的全部解（S3-DR4，以及 DR4 候选体表的否决列） | DR4 `nss_two_body_orbit` JOIN `gaia_source` LEFT JOIN `astrophysical_parameters`，按 id 分块，每块 <= 500 | 有 M2 > 3 筛选行、且尚未作为目标、对照或已解析 id 获取过的源 | 先在服务器端计数；预计几 x 10^3 行。停止规则：超过 50,000 行（约 15 MB，按每行约 300 字节）时 S3-DR4 为"无法评估"，什么也不获取；不做事后收窄。无论如何其上限为筛选行数（< 50,000 行）乘以每个源的解数 |
| 目标、对照与幸存者的解 | DR4 `nss_two_body_orbit` JOIN `gaia_source` LEFT JOIN `astrophysical_parameters` | 已解析的 id | < 500 行 |
| 筛选 | 与 DR3 相同的查询，用于 DR4 schema | 相同的切割 | 发布日计数；DR3 为 3,343。超过 50,000：S1-DR4 不通过并首先记录（运行手册第 2 步） |
| DR3 参考值 | `results/dr3/`（归档的 DR3 运行：周期及其误差、a0、所用 M1；`reference_ids.json` 含 109 个 id 的 DR3 位置和 G，在 2026-11-25 之前的 DR3 重跑中获取） | 已提交的文件 | < 1 MB |

发布日的计数及其大小估计（行数 x 约 300 字节）在获取筛选结果之前
写入此表。结果文件保持在 1 MB 以下（AGENTS.md 第 1 节）：筛选很大时，
`run.py` 会对筛选点做抽稀（设计计划 008，第 2.4 节）。

*发布日计数（2026-12-03，运行手册第 2 步，只用服务器端聚合）：* DR4 屏选（通过轨道视图的六个天体测量类型、
`parallax_over_error > 5`、`f_M > 0.25`）共 **134,063 行**（按每行约 300 字节约 40 MB），天体测量解总数
4,339,110。超过 50,000，因此按预注册规则 S1-DR4 不通过，屏选不取数，S3-DR4 为"不可评估"；不做事后收窄。
按类型（描述性）：Orbital 96,017、AstroSpectroSB1 18,723、OrbitalPoorlyConstrained 17,053、
OrbitalAlternative 2,242、VIMO 27、AstroSpectroSB2 1。去掉两个被否决的类型仍有 114,768 行，所以这一结果
不取决于类型规则的修订。

## 4. 方法

- 由 Thiele-Innes 常数求 a0（DR3 文档式 7.15）；对于没有 G 的伪圆解，
  在筛选查询中通过 COALESCE 使用 G = -AF/B（DR3 文档）。
- f_M = (a0 / parallax)^3 / P_yr^2 假定伴星是暗的（光心（photocentre）=
  主星）。发光的伴星会缩小光心轨道，因此在那种情况下这个 M2 是
  下限；三体系统（triple）可以伪装成大质量暗伴星。
- M2 由 M2^3 = f_M (M1 + M2)^2 求解。
- 不确定度（R1、R2）：对由 `corr_vec` 按官方 `nsstools` 顺序重建的
  (parallax, A, B, F, G, P) 完整协方差（covariance）做蒙特卡罗（Monte Carlo）抽样
  （已用单元测试对照 nsstools 核实），并取 M1 ~ N(M1, sigma_M1)。
- 筛选：逐行计算 M2 中心值，M1 取自 FLAME（缺失时标记；有条件时用
  绝对星等和 FLAME 半径标记巨星）。

### 第 4 节的 DR4 补充（2026-11-14，DR4 发布之前）

- 方法不变；发布版本是参数 `PARAMS["release"]`（设计计划 008）。DR4 上使用的否决
  和解的选择在第 2 节补充中定义。
- 正式运行拒绝覆盖另一发布版本未归档在
  `results/<release>/` 中的结果（两个方向都如此）。
- DR4 类型名称、未验证类型和 `corr_vec` 顺序（`covariance_trusted`）在
  发布日确认（运行手册第 1.4-1.5 步），并在第一次正式 DR4 运行之前记录。

## 5. 结果（2026-11-11）

预注册判据：

| | 结果 | 判定 |
|---|---|---|
| R1 | BH1：M2 = 13.3 +2.9/-2.3 Msun（仅 DR3 天体测量）对比 9.62 +/- 0.18（天体测量 + 视向速度）：+1.4 sigma | 通过（检验功效低，见 s6） |
| R2 | BH2：M2 = 8.52 +0.61/-0.56 Msun 对比 8.9 +/- 0.3：-0.6 sigma | 通过 |
| S1 | 169,227 个天体测量解中的 3,343 行（0.4 MB）；用发表的 M1，BH1 M2 = 12.8，BH2 M2 = 8.5（> 3） | 通过 |
| S2 | 21/21 个中子星候选体通过 `f_M > 0.25`（最弱 f_M = 0.41） | 通过（弱检验，见 s6） |
| S3 | 87 个 M2 > 3 Msun 的解：2 个已知；5 个没有预注册标签 | 报告 |
| D1 | 已生成 DR4 ADQL（`results/dr4_screen_query.json`）；schema 名称待发布日确认 | 通过（仅生成） |

事后补充（在独立审稿之后，**不是**预注册的；在网页上以 * 标记）：

- **R1b**：对照 El-Badry et al. 2023a 自己的*仅天体测量*解（a0 = 3.00 +/- 0.22 mas，
  M2 = 12.8 +/- 2.0 Msun），我们得到 a0 = 3.02 mas（+0.09 sigma）和 M2 = 13.3 Msun（+0.23 sigma）。
- 由天体测量轨道得到的**预测视向速度范围**（2K，其中 cos i = (AG - BF)/a0^2）与
  El-Badry et al. Table E1 中列出的全部六个源相符（例如 167 对比 171 +/- 10，49 对比 50 +/- 2 km/s）。
- **否决**：(i) 未验证的 `OrbitalAlternative`/`OrbitalTargetedSearch` 解；(ii)
  `rv_amplitude_robust` < 0.5 x 预测视向速度范围。在 23 个阳性对照（positive controls）（BH1、BH2、21 个中子星）上：
  0 个被否决——但 23 个中只有 4 个有 `rv_amplitude_robust`，所以否决 (ii) 在阳性样本上的检验很弱。
- 在有 `rv_amplitude_robust` 的情况下，否决 (ii) 在每一例中都与文献结论一致
  （否决 3640889032890567040、6281177228434199296、3664684869697065984；保留 BH2）。
- 经过否决与文献比对之后：**剩下 51 个未知候选体，全部是巨星和/或低显著性
  解；没有未加标签的主序（main-sequence）宿主星幸存。** 不声称任何发现。
- 4 个经审核的源有不止一个 NSS 解；现在的连接（join）使用 (source_id, nss_solution_type)。
- *说明 2026-11-14（设计计划 008）：* 从现在起，对照的主解
  （R-sel，第 2 节的 DR4 补充）被否决时才算该对照被否决，DR3 与 DR4 一样，而不是它的任何一行
  被否决即算。在 DR3 上这不改变任何数字：没有对照行被否决，BH1/BH2 各只有一个解。
- 服务器端计算中因 a0 为 NULL 丢失的行为 0。

### 5b. DR4 运行（2026-12-03，T-002）

DR4 附录的正式运行（`results/`；DR3 结果存档在 `results/dr3/`），采用第 2 节注明 2026-12-03 的发布日决定与修订。
用时 126 秒；所有结果文件 < 21 kB。

| 判据 | 判定 | 数字 |
|---|---|---|
| 编号解析 | 109/109 解析 | 107 个按编号直接解析，2 个通过 `dr3_neighbourhood`；0 个未解析 |
| R1-R3 | 不可评估 | `covariance_trusted` = False（DR4 的相关系数针对坎贝尔根数）。中心值 M2：BH1 10.36（论文 9.62 +/- 0.18）、BH2 10.28（8.9 +/- 0.3）、BH3 34.50（32.70 +/- 0.82）Msun |
| S1-DR4 | 不通过 | 筛选 134,063 行 >= 50,000（未取筛选结果）；目标部分成立（三个 M2 都 > 3） |
| S2-DR4 | 通过 | 有 DR4 解的 20/20 个中子星候选通过切割（需要 18；21 个中有 20 个有解） |
| V-DR4 | 通过 | 23 个对照无一被否决；视向速度否决适用于 18 个（见 6c 第 2 条） |
| F-DR4（51 个幸存候选） | 9 个 persists、41 个 mass-below、1 个 solution-gone | unresolved、type-vetoed、insufficient、rv-vetoed、period-changed 均为 0 |
| S3-DR4 | 不可评估 | 未取筛选结果（S1-DR4 上限） |

数据特殊情况：`rows_dropped_null_a0` = 0；没有含糊的 FLAME 或视向速度行；没有一个源有两个同类型的解。
BH2 在 DR4 的主解是只用天体测量的 `Orbital` 解（另有一个 `SB1` 解；DR3 为 `AstroSpectroSB1`）；BH3 的主解是
`AstroSpectroSB1`，P = 4142.9 +/- 96.4 d（论文 4253.1 d）。

*解读（事后，2026-12-03，审稿之后；不是判据）：* 41 个 `mass-below` 标签几乎完全来自 M1，而不是轨道。
对匹配上的幸存候选，DR4 轨道的 a0（中位比 0.98）与 P（1.00）基本不变，f_M 上升 10%，但 DR4 FLAME（`ap_xp`）给出的
M1 中位数只有 DR3 FLAME 值的 0.45 倍（这 41 个中：DR3 的 M1 多为 3-6 Msun，DR4 的 M1 中位数 1.3 Msun，范围 0.84-3.1，约一半在 1 Msun 附近）。用 DR4 轨道加 DR3 的 M1，
41 个中有 32 个仍高于 3 Msun（`explore/dr4_mass_below.py`）；另外 9 个用哪种 M1 都低于 3 Msun。因此 F-DR4 主要是在比较两个 FLAME 版本；`mass-below`
与 `persists` 都不是关于暗伴星的证据。BH1 与 BH2 的中心值 M2 比发表值高 8-16%，主要原因是 DR4 视差变小（第 6c 节第 3 条）。

### 5c. DR4 结果的事后分解（2026-12-03，T-078）

第 2 节计划的读数（`summary.json` 的 `post_hoc_dr4`；逐个幸存候选的列在 `survivors_dr4.json`）。事后且非盲（第 2 节）；
DR4 的判定与标签都没有改变。

| 读数 | 结果 |
|---|---|
| (a) 各格子中 M2 > 3 的数目，50 个匹配的幸存候选 | DR3 轨道 + DR3 M1：50；DR3 轨道 + DR4 M1：11；DR4 轨道 + DR3 M1：41；DR4 轨道 + DR4 M1：9 |
| (a) 41 个 `mass-below`，按计划 | 32 个"M1 驱动"，9 个"轨道驱动" |
| (a) 这 41 个，与顺序无关（审稿后加入） | 只有 M1 变化单独就够：29；只有轨道变化单独就够：2；两者单独都够：7；需要两者一起：3 |
| (b) 视差 +0.03 / -0.03 mas | 仍高于 3 的 persists：9 个中 4 / 9；匹配集中高于 3：4 / 13 |
| (b) 目标的中心值 M2 [Msun] | BH1 10.36（+0.03：9.98；DR3 视差：9.89；论文 9.62）；BH2 10.28（9.36；8.26；论文 8.9）；BH3 34.50（32.77；无 DR3 轨道；论文 32.70） |
| (c) 巨星 M1 = 1.0 / 1.5 Msun（50 个匹配中 48 个标为巨星） | 仍高于 3 的 persists：9 个中 1 / 2；M2 > M1 的 persists：5 |
| (d) 视向速度有信息（适用且 G_RVS <= 12） | 对照：18 个适用中 3 个，0 个被视向速度否决（"视向速度一半偏弱"）；幸存候选：27 个中 22 个，0 个被否决（1 个适用者缺 `grvs_mag`） |
| (e) 去掉 VIMO 与 AstroSpectroSB2 后的筛选 | 134,035 行（少 28 行） |

解读（结合审稿，6d）：DR4 FLAME 对巨星 M1 的修订是 DR3 幸存候选降到 3 Msun 以下的主要原因（29 个只有 M1 变化才够，7 个两种变化单独都够，3 个需要两者一起）；只有轨道变化才够的只有 2 个（单靠 DR4 轨道会降下 9 个）。9 个 `persists` 中，8 个依赖 1.85-6.5 Msun 的 DR4 FLAME M1；M1 = 1.0 Msun 时除一个外都降到 3 Msun 以下，
1.5 Msun 时除两个外都降到以下（5595854104759609728 为 3.03）。在每个分支中都保持的是 5296919570584886016（M1 1.54，f_M 2.27），
在 M1 = 1.0 与 +0.03 mas 下都仍高于 3 Msun。视差分支与视向速度
读数只是近似指标，不是检验（6d）。

### 5d. 用 DR4 协方差做事后 R1-R3（2026-12-03，T-077）

按第 2 节"用 DR4 协方差做事后 R1-R3"的规则，用 DR4 档案的解及其原始视差；`summary.json` 的 `post_hoc_dr4.r_dr4_covariance`。
预注册的 R1-R3 仍为"不可评估"。

| 目标 | DR4 解 | M2 [Msun]（16/50/84%） | 论文 | 偏差 | 事后标签 |
|---|---|---|---|---|---|
| BH1 | Orbital（只用天体测量） | 9.52 / 10.37 / 11.25 | 9.62 ± 0.18 | +0.85 sigma | 通过 |
| BH2 | Orbital（只用天体测量） | 9.90 / 10.27 / 10.65 | 8.9 ± 0.3 | +2.86 sigma | 不通过 |
| BH3 | AstroSpectroSB1 | 33.80 / 34.50 / 35.22 | 32.70 ± 0.82 | +1.65 sigma | 通过 |

与运行前写下的预期一致（BH2 不通过、BH3 通过、BH1 难以预料）。加入坎贝尔列后重跑重新取了 DR4 的解；预注册的 DR4 判定、T-078 的读数与
幸存候选的标签都与已提交的运行相同。

*解读（结合审稿 6f；事后）。* 三个中心值都偏高，主要因为 DR4 的原始视差偏小：我们没有做视差零点改正。DR4 发布了
`gaia_source.tentative_parallax_bias`，DR4 休眠黑洞论文（Gaia 合作组 Mazeh 等，arXiv:2612.04279；数字取自审稿人的转述，尚未对照原文核实）
使用的改正后视差比我们的大 0.055-0.061 mas。用这些视差，中心值 M2 约为 9.67、8.53、31.41 Msun，都在 2 sigma 之内（审稿人重算）。
所以 BH2 的"事后不通过"不应读作与 El-Badry 等 2023b 存在张力的证据，它很可能反映的是只用天体测量的解在未改正视差下的结果（待 T-081 核实）。
BH1 的通过依赖 DR4 档案解的不确定度（±0.86），约为发表的质量不确定度的 4-5 倍（El-Badry 等 2023a 为 0.18，DR4 论文据转述为 0.20）；
BH3 的 sigma_ours（0.71）依赖 a0 与周期之间 1.00 的相关（不计相关时为 2.45，审稿人重算）。
做零点改正并加视差下限的重跑登记为 T-081。

### 5e. 用 DR4 视差偏差改正做事后 R1-R3 与幸存候选质量（2026-12-03，T-081）

第 2 节（T-081）的计划；`summary.json` 的 `post_hoc_dr4.r_dr4_bias_corrected` 与 `f_bias_corrected`。取到 82 个偏差值，没有缺失；
预注册的 DR4 判定与其他事后读数都不变。

| 目标 | tentative_parallax_bias | 改正后视差（我们 / DR4 论文） | M2 [Msun] | 相对原论文 | 相对 DR4 论文 | 事后标签 |
|---|---|---|---|---|---|---|
| BH1 | −0.054 mas | 2.112 / 2.114 | 9.70（+0.82/−0.79） | +0.10 sigma | +1.22 sigma | 通过 |
| BH2 | −0.061 mas | 0.847 / 0.848 | 8.55（±0.37） | −0.74 sigma | −0.85 sigma | 通过 |
| BH3 | −0.046 mas | 1.706 / 1.715 | 31.88（+0.76/−0.74） | −0.74 sigma | +0.79 sigma | 通过 |

幸存候选（中心值，不加下限）：偏差中位数 −0.060 mas（范围 −0.046 到 −0.069，与目标相近）。用改正后的视差，50 个匹配幸存候选中 4 个
M2 > 3 Msun，4 个都是 `persists`（共 9 个）；41 个 `mass-below` 中没有。改用 DR3 的 M1 时有 27 个。

与预期相比：三个目标都在 2 sigma 内，符合预期；BH1 相对 DR4 论文为 +1.22 sigma，不是预期的"约 3 sigma"（预期大约只用了 sigma_paper；
档案解的 sigma 约 0.8 Msun）；persists 剩 4 个，不是"少于 4 个"。

*解读（结合审稿 6g；事后）。* 偏差改正消除了 T-077 的偏移：我们的改正后视差与 DR4 论文在 BH1、BH2 上相差 ≤ 0.002 mas（BH3 为 0.009，
其改进轨道改变了视差本身），T-077 中"BH2 事后不通过"也消失了。BH1 的事后通过很弱：其 sigma（约 0.8）区分不了原论文的 9.62 与 DR4 论文的 8.69。
"9 个 persists 中 4 个"是由 M1 决定、而不是由视差决定的脆弱中心值计数：4 个都只是刚好高于 3 Msun（3.33、3.22、3.20、3.13），其中 3 个
M2 < M1（DR4 FLAME 的 M1 为 4.59、4.54、6.50 Msun），所以不能排除普通伴星；第 4 个（5296919570584886016）的 M1 在 DR3 与 DR4 之间从 3.30
变为 1.54 Msun。persists 的独立 M1 见 T-079。

### 5f. 对 persists 的 M1 与 a1 的事后检查（2026-12-03，T-079）

第 2 节（T-079）的计划；`summary.json` 的 `post_hoc_dr4.t079`。预注册的 DR4 判定与其他事后读数都不变。

*(a) 9 个 persists，偏差改正后视差。* M1 取 FLAME 中值、16% 界与 84% 界时，M2 > 3 Msun 的分别为 4、4、4 个（9 个都有有限的 FLAME 界，没有
退回 DR3 的 M1）。9 个中 8 个有 FLAME-spec 质量；用它时，检验的 8 个中 1 个仍高于 3 Msun（5296919570584886016：M1 1.90、M2 3.41），
5312973707356934016 没有 FLAME-spec 质量、未检验。M2 > M1：用 FLAME 为 3 个，用 FLAME-spec 为 2 个。FLAME 标志：9 个中 7 个带输出警告位
（C = 1，即 "ABCD" 的第三位）；6058017496664039168 为 '2012'（输入信噪比低，演化阶段与年龄被移除）。

| persist | FLAME M1（16-84%） | FLAME-spec M1 | M2 FLAME | M2 FLAME-spec | rho 原始 / 改正后 |
|---|---|---|---|---|---|
| 2165818043058152576 | 4.54 (4.46-4.61) | 3.46 | 3.22 | 2.79 | – |
| 2168144330479387008 | 3.78 (3.70-4.03) | 4.09 | 2.52 | 2.63 | 0.78 / 0.68 |
| 2183428714641582976 | 2.09 (1.90-2.30) | 2.90 | 2.44 | 2.87 | 1.09 / 0.91 |
| 5296919570584886016 | 1.54 (1.46-1.59) | 1.90 | 3.13 | 3.41 | 1.13 / 0.97 |
| 5312973707356934016 | 6.50 (6.35-6.65) | – | 3.20 | – | – |
| 5353676837544003200 | 1.85 (1.75-2.01) | 1.12 | 2.15 | 1.71 | 1.19 / 0.95 |
| 5595854104759609728 | 4.59 (4.07-4.85) | 3.10 | 3.33 | 2.71 | 1.16 / 0.88 |
| 5968984130270654208 | 2.98 (2.85-3.29) | 3.45 | 2.67 | 2.87 | – |
| 6058017496664039168 | 4.76 (4.50-5.10) | 4.48 | 2.87 | 2.77 | 0.89 / 0.85 |

*(b) a1（AstroSpectroSB1）。* rho **没有绑定**：33 个幸存候选的 rho_raw 没有一个在 1 的 0.1% 以内（中位数 1.050，范围 0.78-1.27；5% 以内 10 个）；
用改正后视差，中位数为 0.945（0.68-1.06；5% 以内 14 个）。BH3：rho_raw 1.021，改正后 0.993。解读："not tied: rho with the corrected parallax is
reported as a check of the parallax"。运行前写下的预期（绑定）是错的。

*解读（结合审稿 6h；事后）。* DR4 的 AstroSpectroSB1 模型中 K1 与 a0 分别拟合（14 个参数都自由），所以 DR4 附录中"基于 a0 的 f_M 与基于 a1 的
f_M 是同一个量"在 DR4 上不成立；对 BH3，用由 K 得到的 a1（不依赖视差）算出的 M2 约 32.4 Msun（审稿人；约为原始视差下的 34.50 乘以 rho_raw^-3），接近发表的 32.70。改正后的 rho 上包络约为 1，
低于 1 的一侧有单向的尾巴，在亮巨星中最强（6058017496664039168 约 −10 sigma，审稿人）：这是发光伴星或三体系统的特征，也独立地支持了偏差改正的方向
与大致大小（审稿人）。FLAME 的 16-84% 界是模型内部的（相对中值 −11% 到 +11%，多数更窄），而同一批星的 FLAME 与 FLAME-spec 相差 6-40%（8 个中 5 个
相差 20% 以上），所以"4/4/4"说明不了稳健性。没有一个 persist 得到确认：高于 3 Msun 的 4 个中 3 个 M2 < M1（其中 5595854104759609728 在 rho 中也显示出
发光成分，0.88），第 4 个（5296919570584886016：用每种 M1 都 M2 高于 3 Msun，M2 > M1，rho 0.97，在 1 sigma 内与暗伴星相容）不能
排除由两颗约 1.7 Msun 恒星组成的内层双星（标准的三体假阳性）。对 rho（及发光成分上限 1 − rho）与不依赖视差的 M2 做完整协方差的蒙特卡罗、以 BH3
为已知答案，登记为 T-082。

### 5g. 对 rho 与不依赖视差的 M2 的事后蒙特卡罗（2026-12-03，T-082）

第 2 节（T-082）的计划；`summary.json` 的 `post_hoc_dr4.t082`。预注册的 DR4 判定与其他事后读数都不变。

*已知答案。* BH3：rho 0.956-1.035（2.3-97.7%），不依赖视差的 M2 为 32.52 Msun（相对 32.70 为 −0.21 sigma_paper）：通过；`reading` 为"ok"。

*幸存候选。* 33 个 AstroSpectroSB1 幸存候选全部可评估（没有抽样被去掉）；23 个 rho 与 1 相容；**按规则与暗伴星相容的有 1 个**：5296919570584886016
（rho 0.775 / 0.965 / 1.193；不依赖视差的 M2 用 FLAME M1 为 3.34、FLAME-spec 为 3.63、0.7 FLAME 为 2.93、1.3 FLAME 为 3.71，都大于 M1；lum_flame 126 Lsun；
对每种 M1，排除内层双星的抽样占 99.8-100%）。另外 5 个 AstroSpectroSB1 persists 不相容：4 个不能排除内层双星（2168144330479387008、
2183428714641582976、5353676837544003200、5595854104759609728，最后一个还不是每种 M1 下都 M2 > M1），6058017496664039168 的 rho 为 0.81-0.89，也不满足 (ii)。
运行前写下的预期（5296919570584886016 会在 (iii) 上不通过）是错的：K 大的抽样 rho 低而 M2 也大，需要的内层双星更亮（corr(rho, M2) = −0.95，审稿人）。

*解读（结合审稿 6i；事后）。* 这里的"与暗伴星相容"只意味着：在所述假设下，一颗巨星有一个约 3 Msun 的看不见的伴星，其光度低于一对等质量的主序星。它不能
排除由三颗主序星组成的内层系统（排除比例 0.62，审稿人）、中子星加主序星，或被混合伴星谱线压低的 K；(iii) 没有经过已知答案或假阳性率的校准；lum_flame
没有传播不确定度（光度取 2 L 时比例降到 0.977，3 L 时 0.69，审稿人）；rho 依赖视差偏差改正（用原始视差为 1.13）。2.9-3.7 Msun 的伴星落在质量间隙，低于
DR4 休眠黑洞论文 5 Msun 的门槛（该源不在这篇论文中）。不作任何黑洞或发现的声明。审稿人还发现，DR4 AstroSpectroSB1 中 K 与倾角、K 与视差的相关有一种若 K
只来自视向速度就不应出现的规律：要么模型中 K 与天体测量绑定，要么假定的 K 附近的参数顺序有误；在把任何 rho 区间当作已校准之前要核实（T-083）。用注入来
校准 (iii) 与上述核实登记为 T-083；高分辨率光谱（第二套谱线）能一锤定音，但超出本项目范围。

## 6. 审稿意见（独立子智能体，2026-11-11）

审稿报告的处置（triage）（已核实 = 我们对照代码、结果或论文原文检查过）：

| # | 要点 | 已核实 | 处理 |
|---|---|---|---|
| 1 | 预注册的质量控制（qc）标签打中了两个真实黑洞（BH1 `low-significance`，BH2 `giant`）；`significance<20` 在 OA 行上从不触发 | 是 | 作为教训接受：标签在使用前必须在阳性对照上验证（现已对否决这样做）。 |
| 2 | 对巨星用 FLAME M1 会高估 M2；巨星的 3-4 Msun 主序伴星会被掩盖，所以对巨星而言 M2 > 3 不是黑洞特征 | 是 | 作为局限接受；巨星单独作为一类报告。 |
| 3 | 按书面写法的 S1（"发表的 M1"）不是代码实际评估的内容 | 是 | 已修正：S1 现在使用发表的 M1。 |
| 4 | R1 功效很低（sigma_comb ~ 2.6 Msun），且比较对象是联合拟合 | 是 | 增加 R1b，对照已发表的仅 DR3 解（事后）。 |
| 5 | S2 不可能不通过（最弱 f_M 0.41） | 是 | 接受；已记录。S2 不能说明该切割适合 DR4。 |
| 6 | 6281177228434199296 已被视向速度后续观测排除（El-Badry+23a App. E） | 是（论文原文） | 已加入文献标签（`data/literature_vetting.json`）。 |
| 7 | OA 解大多是虚假的；周期位于 63 d 进动（precession）的谐波上 | 部分（OA 的说法由审稿人引自 Arenou+23 / Holl+23；我们未读原文） | 事后加入类型否决，已在对照上验证。未采用周期混叠否决（没有经过验证的规则）。 |
| 8 | 没有针对三体系统的 AMRF（astrometric mass ratio function，天体测量质量比函数）处置；低信噪比下的视差（Eddington）偏差；P > 基线 | 是 | 列入开放问题（s7）。 |
| 9 | D1 未评估；169,227 写死在代码中 | 是 | 已修正：D1 字段 + 完整的 DR4 查询；计数现在来自服务器。 |
| 10 | 不加截断的 ADQL SQRT 可能丢行 | 是 | 已测量：丢失 0 行；保留为一项测试。 |

### 6b. 论证审稿（Lean 论证与 Wiki 文章，2026-11-14，T-010）

一个独立子智能体看了三篇论文、`argument/Argument.lean` 以及来自 `tests/test_lean_arguments.py` 的引文—类型—内容对照表，
没有看我们的文章。处置：

| # | 要点 | 已核实 | 处理 |
|---|---|---|---|
| 1 | 共用一个阈值"质量 >= 5 Msun"，使 BH2 与 BH3 的引文（关于约 8.9 和 32.7 Msun 的伴星）承载了它们并未讨论的质量的断言；BH1 的摘要写的是"> 5" | 是 | 按系统分设阈值：BH1 `> 5`、BH2 `>= 8.0`、BH3 `>= 30` Msun；NUM 绑定现为 `> 5.0`。 |
| 2 | `mod_ns3` 强于其引文：BH3 那句话只排除了中子星，没有排除白矮星 | 是 | `mod_ns3` 现在的结论是 `NoNS3`；新增 `lit_wd3`（LIT [implied]，钱德拉塞卡极限（Chandrasekhar limit））把它推到 BH3。 |
| 3 | `mod_fit3` [stated] 涵盖的是方法，而不是从估计值到界限的那一步 | 是 | `mod_fit3` 改为 [implied]，与 `mod_fit1`/`mod_fit2` 一样。 |
| 4 | BH1 质量的几条"多余"路径都依赖同一批后续视向速度 | 是 | 文章说明：多余性是指对去掉单个前提的稳健性，而不是对视向速度数据本身问题的稳健性。 |
| 5 | `num_astro1` 是多余的，并且绑定的是一个低显著性 DR3 解的中位数 | 是 | 已在文章中说明；没有任何 Lean 判定依赖于它。 |
| 5b | （来自对修正的审查）`lit_wd3` 缺少 `NoStar3`；`mod_dark2` 的引文只提到一颗 9 Msun 的单星 | 是 | `lit_wd3` 加上 `NoStar3`；`mod_dark2` 改为 [implied]（质光关系，mass-luminosity relation）。 |
| 6 | 次要措辞（`Faint2` 的范围、BH3 结论的引文、`lit_ns1` 中子星最大质量 2.3-2.5 Msun） | 是 | 已修正。 |

修正后的判定：`explicit_insufficient`（GAP `gap_few3`）、`stated_insufficient`，8 个 BH1 质量路径
前提为多余。

### 6c. DR4 运行的审稿（独立子智能体，2026-12-03）

审稿人看到的是预注册、代码与结果，没有看到我们的解读。分拣：

1. *F-DR4 的 `mass-below` 是 M1 效应*（DR3 FLAME 的巨星质量为 3-6 Msun，Creevey 等 2023，arXiv:2206.05870 认为
   2 Msun 以上不可靠；DR4 FLAME 约一半接近 1 Msun；审稿人数出 8 个幸存候选的 DR4 质量为 1.02-1.05 Msun 而半径 27-68 Rsun，
   可能是网格或先验的边缘；我们的探索在这一质量范围内找到 9 个；半径与边缘未核实）。**接受，已核实**（`explore/dr4_mass_below.py`：用 DR3 的 M1，41 个中 32 个仍高于 3 Msun）；写入 5b。幸存候选是刚好高于
   3 Msun 时被选中的，重新估计预期会下降（赢家诅咒，winner's curse）。标签不变（按预注册）。
2. *视向速度否决失去效力*：DR4 给出 `rv_amplitude_robust` 到 G_RVS <= 14（DR3 只给亮星），单次过境的噪声会放大幅度；
   23 个对照中有 12 个观测与预测幅度之比大于 3（最高 15），对它们否决不可能触发。**接受，已核实**（`vetting_controls.json`）。
   事后（2026-12-03）：V-DR4 的视向速度一半报告为偏弱，尽管形式上有 18 个对照适用（按计算 `rv_half_weak` = False）；
   视向速度修订中"定义相同"的说法由这一覆盖范围的变化补全。
3. *BH1/BH2 中心值 M2 因视差偏高*：DR4 视差更小（BH1 2.095 -> 2.058，BH2 0.859 -> 0.787 mas；匹配上的幸存候选中位比 0.96）；
   f_M 与视差的 -3 次方成正比，两次运行都没有做视差零点改正。BH3 的 a1 一致，偏高只因为周期更短（P 约 1 sigma）。
   **作为局限接受**；视差偏差的检验分支属于 T-078。R1-R3 按预注册仍为"不可评估"（协方差见 T-077）；中心值不能读作"一致"。
4. *VIMO（变星分量的半长轴）与 AstroSpectroSB2（发光伴星）不是暗伴星 f_M 的合适输入*，但修订后的类型规则包含了它们。
   **接受**；不影响任何判定（未取筛选结果；目标、对照与幸存候选都没有用到它们）。以后的筛选运行之前要排除（T-078）。
5. *报告方面*：`survivors_dr4.json` 缺少 DR4 的 M1、视差与 f_M（接受，T-078；探索脚本可以复现）；标签顺序把 `mass-below`
   排在 `period-changed` 之前（按预注册，记录在此）；DR4 已知问题（560 个应排除的解、686 个主次分量对调的解）未与 9 个
   `persists` 与目标交叉核对（T-078）。坎贝尔到 Thiele-Innes 的换算、编号解析与信息隔离（提交时间与缓存取数时间）经检查无误。

审稿人认为最重要的进一步检验：把每个幸存候选的 M2 分解为 {DR3、DR4 轨道} x {DR3、DR4 M1} 的 2 x 2 网格，加上视差偏差分支与外部
M1 分支（T-078）。

### 6d. 事后分解的审稿（独立子智能体，2026-12-03，T-078）

审稿人从结果文件重新计算了所有读数，全部一致。分拣：

1. *计划中的"M1 驱动 / 轨道驱动"划分取决于反事实的顺序。* **接受，已核实，已修改（事后）：** 在 `post_hoc_dr4` 与 5c 中加入与顺序
   无关的四分表（29 / 2 / 7 / 3）；另计 DR4 M1 退回 DR3 值的源数（0）。"轨道"一轴包含视差的变化。
2. *视差分支不是零点检验*：0.03 mas 是在同一个被选样本上量出的（审稿人用缓存的 DR3 与 DR4 行算出的数字：DR4 - DR3 中位数 -0.035 mas，约为 DR3 误差的 -2 倍，范围 -0.18 到
   +0.12；不在结果文件中）；`AstroSpectroSB1` 解中视向速度约束 a1，按视差 -3 次方缩放 f_M 会高估其敏感度（BH3 也是）；统一偏移忽略了零点随星等与颜色的
   变化；换用 DR3 视差混合了两种拟合（BH2 的 8.26 比 8.9 低约 2 sigma）。**作为局限接受**；在参考样本上测量见 T-079。
3. *(d) 对幸存候选测的是它们的选择方式*：它们按构造已通过 DR3 的视向速度否决，所以"0 个被否决"是预期的；G_RVS <= 12 只是粗略指标
   （信息量取决于预测幅度与噪声之比）；缺 `grvs_mag` 算作无信息（现已计数：1 个幸存候选）；`dr4.V.rv_half_weak`（False，按预注册）与
   `post_hoc_dr4.d_controls.rv_half_weak`（True，近似指标）并存，须如此理解。**接受**（局限；已加计数）。
4. *(c) 既不专门针对巨星（50 个中 48 个），也不是双向的*（只在 `persists` 上读；M1 = 2.0 时 6 个匹配幸存候选高于 3 Msun，其中 2 个为
   `mass-below`）；1.0-1.5 Msun 对明亮巨星偏低；没有用 `mass_flame_lower/upper` 与 FLAME 标志。**作为局限接受**；9 个 `persists` 的独立
   M1 见 T-079。
5. *`persists` 依赖一个很弱的周期检验*（2168144330479387008：P 1253 -> 1826 d 仍为 persists；DR3 周期超出 DR3 基线）。**接受**（按预注册；
   记录在此）。
6. *表述*：顺序相关的划分用了带因果意味的标签，"视向速度一半偏弱"基于近似指标。**接受**：5c 报告四分表，并称 (b) 与 (d) 为近似指标。

审稿人认为最重要的下一步：独立核对 9 个 `persists` 的 DR4 M1（`mass_flame_lower`、FLAME/GSP-Phot 标志、赫罗图质量、已有的光谱或星震
质量）；然后在未经选择的参考样本上测量 DR3 -> DR4 的 NSS 视差差异（T-079）。

### 6f. 事后 R1-R3 的审稿（独立子智能体，2026-12-03，T-077）

1. *协方差与蒙特卡罗没有错误*；抽样得到的视差、a0 与周期的离散与发表的误差相同；按行读取上三角对任何目标都不正定，相关模式也合乎物理
   （arg_periastron 与 t_periastron 为 0.98/0.59/0.79；BH3 的 a0 与 P 为 1.00）。对 BH1 与 BH2，3 × 3 子块的相关无关紧要（相关置零时
   M2 相同）；BH3 的 sigma 依赖 a0 与 P 的相关。**记录**（第 5d 节）。
2. *缺少视差零点改正是主导因素*：DR4 的 `tentative_parallax_bias`（该列已在 TAP_SCHEMA 中确认）；DR4 休眠黑洞论文的改正后视差比我们的
   大 0.055-0.061 mas，会使三个目标都在 2 sigma 之内。**接受**（主要局限）；T-081。
3. *没有视差下限*（DR4 论文加约 7 微角秒）。**接受**；T-081。
4. *只用天体测量的解与改进的联合轨道*：BH2 在 DR4 的主解只用天体测量（没有联合解）；DR4 论文的改进轨道用了视向速度，精度高 3-4 倍。
   **作为局限接受。**
5. *M1 取值*（DR4 论文：0.93 ± 0.08、0.97 ± 0.06、0.81 ± 0.05）：次要。**记录。**
6. *BH3 的周期差别并不是其 +1.8 Msun 的原因*（a0 与 P 沿脊线一起变化）。**接受**；预期中关于周期的那句话低估了这一点。
7. *log.md 有遗漏造成的夸大*（只写了标签，没有写只用天体测量与零点两条提醒）。**接受**：日志与第 5d 节已写上。
8. *文献*：Gaia 合作组 Mazeh 等，arXiv:2612.04279（DR4 休眠黑洞：改进轨道给出 BH1 8.69 ± 0.20、BH2 8.89 ± 0.15、BH3 31.11（+0.62/−0.60）
   Msun；使用前需对照原文核实，T-081）；arXiv:2612.02782 与 2612.04307 只在搜索结果中见到。审稿人没有在该论文中找到 `gaiadr4.bh_two_body_orbit`
   表（档案中列有此表；它与论文的关系未核实）。

### 6g. 偏差改正后事后分析的审稿（独立子智能体，2026-12-03，T-081）

1. *没有错误*：符号按 DR4 页面（"parallax - tentative_parallax_bias"），目标与幸存候选的处理一致；我们的改正后视差与 DR4 论文相符
   （2.112/0.847/1.706 对 2.114/0.848/1.715 mas），这是很强的外部检验。下限只进入目标的蒙特卡罗；幸存候选用中心值（按计划）。**记录**（5e）。
2. *"9 个 persists 中 4 个"由 M1 而不是视差决定*（用 DR3 的 M1 有 27 个；这 4 个都刚好高于 3 Msun；4 个中 3 个 M2 < M1；第 4 个的 M1 从 3.30
   变为 1.54）。**接受**（5e）；T-079。
3. *对 AstroSpectroSB1 解（BH3、50 个幸存候选中 33 个（审稿人说 30，已重数）、9 个 persists 中 6 个），固定 a0 按视差 -3 次方缩放 f_M 可能与联合拟合不自洽*
   （a0 与 K 是否绑定尚未核实）。**作为局限接受**；用 K、P、e、i 做不依赖视差的检查已加入 T-079。
4. *把单星的偏差用于轨道解的视差*：DR4 论文（Fabricius 等 2026）为双星提供了依据，对目标无关紧要（相差 ≤ 0.002 mas），对 G 10-13 的巨星
   较不确定。**作为局限接受。**
5. *幸存候选的偏差分布与目标相近*（−0.046 到 −0.069）。**记录。**
6. *与 DR4 论文剩余的差别在轨道上*（BH1：视差与 M1 相同，但档案 a0 与 P 给出 9.70，对 8.69）；M1 的差别（BH2 1.07 对 0.97）不改变标签。**记录。**
7. *预期落空之处如实报告了*；日志应说明为什么偏移加倍（0.03 → 0.06 mas）后仍剩 4 个 persists，以及 4 个中 3 个 M2 < M1。**接受**：5e 与日志。
8. *文献*：Lindegren 等 2026（DR4 视差偏差方法；ESA 页面引用，没有 arXiv 编号；未核实）；Fabricius 等 2026（arXiv:2612.04279 引用；未核实）。

### 6h. 对 persists 的 M1 与 a1 检查的审稿（独立子智能体，2026-12-03，T-079）

1. *a1 公式与单位正确*（对全部 42 个 AstroSpectroSB1 行重算，完全一致）。**记录。**
2. *DR4 的 AstroSpectroSB1 模型没有绑定*（14 个参数都拟合；`semi_major_axis` 是光心 a0），所以运行前的预期是错的，DR4 附录中"同一个量"的说法在 DR4 上
   不成立；对 BH3，由 K 得 a1 的途径在原始视差下给出约 32.4 Msun。**接受**（5f）。
3. *rho 的离散大于给出的误差*（线性传播、不计相关，sigma_rho 中位数 0.037；33 个上 chi² 原始 290、改正后 390）；改正后的 rho 上包络约为 1，低于 1 一侧有单向
   尾巴，在亮巨星中最强：是发光伴星或三体，而不是视差错误；"运动学视差"减原始视差的中位数为 +0.031 mas（G > 11.5 时 +0.044 到 +0.048），偏差为 +0.060。
   **接受**（审稿人的计算；5f）；README 中"对视差的检查"其实是对视差与"是否暗"的联合检查。
4. *FLAME 的 16/84% 界是模型内部的*（审稿人说 ±2-5%；重数：−11% 到 +11%，多数更窄），而 FLAME 与 FLAME-spec 相差 6-40%（审稿人说 20-40%；
   8 个中 5 个在此范围）；persists 是在 M1 偏高的条件下选出的。**接受**："4/4/4"不是稳健性的陈述。
5. *FLAME-spec*（以 GSP-Spec 为输入；初步校准值；模型从主序到红巨星支顶端）对巨星可能更好，但在合成的 RVS 光谱中会被发光伴星污染（审稿人的判断）。
   `flags_flame` 为 "ABCD"：9 个 persists 中 7 个 C = 1（审稿人说 8 个；已重数）；'2012' 表示输入信噪比低、演化阶段与年龄被移除（6058017496664039168）。**记录。**
6. *没有一个 persist 得到确认*（审稿人写的是"不是候选"；第一闸审查：对第 4 个说过了头）；5296919570584886016 是"质量在质量间隙范围、在 1 sigma 内与暗伴星相容、未确认"的伴星；5312973707356934016 的 M1 = 6.50
   落在主序上（BP−RP 1.17、R 5.6 Rsun），可疑。**接受**（5f）。
7. *次要*：同一个源有多行 `ap_xp`/`ap_rvs` 时会被静默覆盖（缓存中没有）；"9 个中 1 个"应为"检验的 8 个中 1 个，1 个未检验"。**接受**（5f）；前者记录。
8. *文献*：本次已核实：DR4 数据模型（`nss_two_body_orbit`、`ap_xp`）、DR4 FLAME 文档（16.3.5）、arXiv:2612.04279（要求 M2 > M1；查过的 persists 都不在其中）。
   未核实：Halbwachs 等 2023（2206.05726）、Creevey 等 2023（2206.05864）、Fouesneau 等 2023（2206.05992）、Recio-Blanco 等 2023（2206.05541）、
   Shahaf 等 2023（2209.00828）、El-Badry 等 2024（2403.12146）。

### 6i. 对 rho 蒙特卡罗的审稿（独立子智能体，2026-12-03，T-082）

1. *逐次抽样的规则正确*（用缓存复现：rho 0.775/0.965/1.193，FLAME M1 下比例 1.0）；corr(rho, M2) = −0.95，经由 K/sin i，所以排除实际上取决于 a0 与改正后视差；对角协方差
   给出同样的结论。**记录**（5g）。
2. *DR4 AstroSpectroSB1 中 K 附近的相关看起来异常*（corr(i, K) 在 90 度处变号并随 |cos i| 增大；corr(parallax, K) 在全部 42 行中为正，最高 0.97）：要么 K
   与天体测量绑定，要么 K 附近的顺序有误；这使该源的 rho 变宽（0.775-1.193，对角时为 0.834-1.115）。**接受**：待核实（T-083）。
3. *(iii) 只排除一对等质量主序星*：内层三星（比例 0.62）、四星（0.45）或中子星加主序星都不能排除；BH3 已知答案从未检验 (iii)，所以 (iii) 没有假阳性率校准。
   **接受**：在 T-083 中用注入校准。
4. *被混合伴星谱线压低的 K* 会使 rho 偏向 1、使不依赖视差的 M2 偏低（约 13% 的压低，即 RVS 波段 f 约 0.09，就能把内层双星的 rho 0.84 变成 0.965）。**作为局限接受。**
5. *lum_flame 的误差*：2 L 时比例 0.977，3 L 时 0.69；消光（b 约 −9 度）与偏蓝的伴星可能使其偏低；其他偏差（原始视差的距离、伴星的光）使其偏高。**作为局限接受。**
6. *热光度（bolometric）M^4 关系对内层双星是保守的*（G 波段 beta_pair 0.151，对 0.11），但对第 3 条不是。**记录。**
7. *rho 依赖偏差改正*（用原始视差为 1.13）；(iii) 在视差偏移 +0.01 到 +0.06 mas 时仍成立。**记录。**
8. *标签*："在所述假设下，一颗巨星有一个约 3 Msun 的看不见的伴星，其光度低于一对等质量主序星"；不作黑洞声明；低于 DR4 论文 5 Msun 的门槛；该源不在
   arXiv:2612.04279 中（[V]，确认不在）。SIMBAD 无法查询；Shahaf 等（2209.00828、2309.15143）、El-Badry 等（2402.06722）、Arenou 等（2206.05595）未核实。
   **接受**（5g）。

## 7. 开放问题

- *已于 2026-12-03 完成（5b）：* DR4 发布日（2026-12-02）：通过 TAP_SCHEMA 确认 schema，运行筛选与否决，并
  用 DR4 历元天体测量/视向速度检验 51 个幸存（巨星 / 低显著性）候选体。
- 加入 AMRF 处置（Shahaf et al.），区分三体系统与发光伴星；在对照上验证。
- 在筛选中把视差不确定度传递到 f_M（视差信噪比 5-20 时的 Eddington 偏差）。
- 为短周期解建立经过验证的周期混叠否决（Gaia 扫描规律（scanning law）的谐波）。
- BH2：与其已发表的仅 DR3 解（arXiv:2302.07880）比较，作为类似 R1b 的严格检验。

- *2026-12-03（DR4 运行；除已知问题列表外已在 5c 完成）：* 幸存候选 M2 的 2 x 2 分解（{DR3、DR4 轨道} x {DR3、DR4 M1}），加视差偏差分支与外部 M1 分支；
  在 `survivors_dr4.json` 中给出每个幸存候选的 DR4 M1、视差与 f_M；把 VIMO 与 AstroSpectroSB2 移出筛选类型；视向速度否决考虑
  G_RVS 覆盖范围；DR4 已知问题列表（T-078）。基于坎贝尔根数的协方差，使 R1-R3 可以评估（T-077）。

- *2026-12-03（T-078 审稿）：* 9 个 `persists` 的独立 M1（FLAME 下限与标志、赫罗图质量、光谱或星震质量），以及在按 G 与 P 匹配、
  未经选择的参考样本上测量 DR3 -> DR4 的 NSS 视差差异（T-079）。*2026-12-03 已完成（5f）：M1 部分用 FLAME 界、标志与 FLAME-spec 完成（其他质量途径未尝试）；参考样本部分由 T-081 的偏差改正取代而放弃；后续 T-082。*

- *2026-12-03（T-077 审稿）：* 用 DR4 的 `tentative_parallax_bias` 与视差下限重做事后 R1-R3 与 T-078 的视差读数，并与原论文和 DR4 休眠黑洞论文
  （arXiv:2612.04279，先核实）比较（T-081）。*2026-12-03 已完成（5e）：三个目标都在 2 sigma 内。*

- *2026-12-03（T-079 审稿）：* 对 AstroSpectroSB1 幸存候选与 BH3，用 DR4 的完整协方差做 rho（及发光成分上限 1 − rho）与由 K1、P、e、i 得到的不依赖视差的
  M2 的蒙特卡罗（已知答案：BH3 的 rho 约为 1、M2 约 32-33 Msun）；一个 persist 只有在 rho 与 1 在 2 sigma 内相容、M2 在 {FLAME、FLAME-spec、±30%} 下都 > M1、
  且发光成分上限能排除质量为 M2 的主序伴星或内层双星时，才算与暗伴星相容（T-082）。*2026-12-03 已完成（5g）：有一个源满足规则；校准见 T-083。*

- *2026-12-03（T-082 审稿）：* 向 AstroSpectroSB1 幸存候选的 DR4 协方差中注入"巨星 + 主序双星"、"巨星 + 三星"、"巨星 + 中子星 + 主序星"的光心信号，统计各自被判为
  与暗伴星相容的频率，以校准条件 (iii)；核实 DR4 AstroSpectroSB1 中 K 附近的参数化与相关顺序（异常的 corr(i, K) 与 corr(parallax, K)）；核对幸存候选是否在 DR4
  已知问题列表中（T-083）。5296919570584886016 的高分辨率光谱能一锤定音，但超出本项目范围。

## 8. 对话探索

编程智能体如何在不碰 `results/` 的前提下回答关于本研究的"如果……会怎样"问题
（规则：AGENTS.md 第 2 节）。添加于 2026-11-14（T-010，实现之后）。

| 旋钮（`PARAMS`） | 含义 | 安全范围 | 只用缓存，还是需要新数据（大小）？ |
|---|---|---|---|
| `release` | Gaia 数据发布版本（`dr3`；发布后的 `dr4`） | `dr3`、`dr4` | `dr4`：新查询（运行手册 `gaia-dr4-release-day`，先计数） |
| `fm_min` | 天体测量质量函数的服务器端切割 [Msun] | 0.1-1.0 | 新的筛选与审核查询；0.1 给出 22,512 行（约 3 MB，见 log.md），先计数 |
| `plx_snr_min` | 视差信噪比切割 | 3-20 | 新的筛选与审核查询；先计数 |
| `m2_bh_min` | 筛选行成为候选体的 M2 下限 [Msun] | 2-10 | 新的审核查询（候选体 id 列表改变），数据量小 |
| `rv_ratio_min` | 视向速度否决阈值（观测 / 预测视向速度范围） | 0.2-1.0 | 只用缓存 |
| `unvalidated_types` | 作为未验证而否决的解类型 | `screen.ASTROMETRIC_TYPES[release]` 的任意子集（DR3：Orbital、AstroSpectroSB1、OrbitalTargetedSearch(Validated)、OrbitalAlternative(Validated)） | 只用缓存 |
| `post_hoc` | DR4 事后分解的旋钮（T-078；只有读数）：`plx_shift_mas`、`giant_m1`、`rv_grvs_max`、`exclude_types` | 偏移 0-0.05 mas；巨星 M1 0.8-2 Msun；G_RVS 10-14；DR4 类型的任意子集 | 只用缓存，`exclude_types` 除外（一次服务器端计数） |

- 带覆盖值重跑：`python -m astrolab explore 001 --tag <topic> --set KEY=VALUE`
  （输出在 `explore/<date>-<topic>/`，不入库；从缓存运行只需几秒）。列表以 JSON 传入，
  例如在 bash 中 `--set 'unvalidated_types=["OrbitalAlternative"]'`。
- `run.py` 未涵盖的分析：写一个带 `def main(ctx)` 的脚本 `explore/<name>.py`，用
  `python -m astrolab explore 001 --tag <topic> --script explore/<name>.py` 运行。
- 结果文件与键（每次运行都写出全部文件；不适用于某个发布版本的文件只含
  简短的占位内容）：`summary.json`（`R1_BH1`、`R2_BH2`、`S1_*`、`S2_*`、`S3_*`、`post_hoc`；在 DR4 上还有
  `dr4`、`screen_descriptive`），`reproduction.json` 与 `targets.json`（三个黑洞），
  `bh_candidates.json`（M2 > 3 Msun 的行，带标签与否决），`screen_points.json`、`ns_recall.json`、
  `vetting_controls.json`、`reference_ids.json` 与 `dr4_screen_query.json`（DR3 运行），
  `survivors_dr4.json`、`new_candidates_dr4.json`、`new_candidate_ids_dr4_a/_b.json`（DR4 运行），
  `release.json`。
- 示例问题：
  - "如果视向速度否决更严格，会剩下多少候选体？" -> `--set rv_ratio_min=0.8`（只用缓存）。
  - "收紧预选后还能找回中子星候选体吗？" -> `--set fm_min=0.5`（先计数）。
  - "5 Msun 的阈值会留下哪些 DR3 候选体？" -> `--set m2_bh_min=5.0`（小规模新查询）。
- 改变我们认识的发现写进 `log.md` 和 Wiki 文章
  （[Study-001-gaia-dormant-black-holes](https://github.com/sudoghut/astrolab/wiki/Study-001-gaia-dormant-black-holes)），
  在分支上进行。

*脚本（2026-12-03，T-002）：* `python -m astrolab explore 001 --tag dr4-mass-below --script
explore/dr4_mass_below.py` 把 51 个 DR3 幸存候选的 DR3 参考行与它们的 DR4 主解并排比较（M1、视差、a0、P、f_M，以及分别用两种 M1
算出的 M2）；一次很小的 DR4 查询（约 54 行）。
