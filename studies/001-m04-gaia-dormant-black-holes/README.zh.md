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

**S2-DR4。** 在 El-Badry et al. (2024) 的 21 个候选体中，N<sub>eval</sub> 是可解析且有
天体测量类型 DR4 解的那些；候选体的主解满足筛选
切割（天体测量类型、视差信噪比（S/N, signal-to-noise ratio）> 5、f_M > 0.25 Msun；含义与 DR3 上的 `in_screen` 相同）即算通过，
在获取的解上评估，因此 S2-DR4 不依赖于获取筛选结果。
通过：N<sub>eval</sub> >= 15 且通过数 >= ceil(0.9 N<sub>eval</sub>)。N<sub>eval</sub> < 15："无法评估"。星表
召回率（21 个中有多少有任何 DR4 解）单独报告。与 DR3 一样，这项检验
很弱（DR3 上最弱的 f_M 为 0.41，切割为 0.25）。

**V-DR4（对照上的否决）。** 对照（controls）：BH1、BH2、BH3 与 21 个中子星候选体。对照的主解
被 (i) 或 (ii) 否决时，该对照即被否决。没有 DR4 解或
未解析的对照列出但不计数；N<sub>ctrl</sub> 是计入的数目。通过：N<sub>ctrl</sub> >= 15 且计入的对照
无一被否决；N<sub>ctrl</sub> < 15："无法评估"。同时报告视向速度否决适用的计入对照数目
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
- *(c) 外部 M1 分支*：对按本研究现有规则标为巨星的匹配幸存候选（DR4 FLAME 半径 > 3 Rsun，或 M<sub>G</sub> < 3 且 BP-RP > 0.9），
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
  下 M2 > 3 Msun 的数目、有 FLAME-spec 质量的数目，以及 M2 > M1（FLAME 与 FLAME-spec）的数目。不做（现在写明）：等龄线（isochrone）质量或 APOGEE/GALAH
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
  beta_pair = L<sub>pair</sub> / (L<sub>pair</sub> + L<sub>giant</sub>)（L<sub>pair</sub> = 2 (M2/2)^4 Lsun，热光度，粗略的主序关系；对冷巨星而言相对 G 波段是保守的；L<sub>giant</sub> = `ap_xp.lum_flame`）的
  抽样至少占 97.725%。三条都须成立。（同日按双闸审查修订，仍在运行之前：初稿只用中位数 M2 与 FLAME 的 M1。）L<sub>giant</sub> 依赖距离，所以 (iii) 不是不依赖视差的，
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
  K1 = kappa a1 sin i / (P sqrt(1 − e²))，其中 a1 = （角半长轴 a1）/ 视差（式 11.110；kappa = 2 pi au/天，约 10879 km/s，所以 P 在分母；2026-12-03 按审稿意见改正：第一次转录所据的提取文本丢了分数线，把 P 写在了分子）；数据模型的 `bit_index` 表列出 AstroSpectroSB1 的列为 ra、dec、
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

### T-082 规则在全样本上的事后发光零假设（T-084；写于 2026-12-03，在 T-083 之后、运行之前）

不是判据；预注册的内容都不变。它回应 T-083 的审稿意见（6j 第 1、2、4、11 条）：如果 33 个 AstroSpectroSB1 幸存候选个个都有一个合理的发光伴星，T-082 的规则会把其中多少个判为与暗伴星相容？
（运行之前按第一闸意见修订：初稿只用等质量拆分，那是最暗的拆分而不是最亮的，而且鉴于 T-083，它的解读按构造必然通过；第二稿让 c 在 [1, 2] 上均匀抽取，而不是由同龄的年龄决定。）

- *每个幸存候选的模拟*（T-082 中 33 个都可评估，都有 `lum_flame`）。每个模拟的真值是该源后验的一次抽样：像 `rho_mc` 一样，从带 0.007 mas 下限的协方差子块中抽取（改正后视差、K、P、e、i）。
  用该源的基准 M1（FLAME，缺失时用 DR3 的 M1），由分光质量函数得到真实的 M2。巨星的真实光度为 `lum_flame` × 10^N(0, 0.1 dex)。主序成员的光度 L = c m^4 L☉，
  c = 1 + (m / M1)^2.5：与巨星同龄的伴星已用掉其主序寿命的 (m / M1)^2.5（寿命正比于 M^−2.5），它的光度从零龄主序的 c = 1 大致线性增长到主序终点的 c = 2，
  所以质量为 M1 的成员处在主序终点（c = 2）。三种伴星模型，没有一个成员比巨星重：
  - *luminous_max*：floor(M2 / M1) 颗 M1 的星加一颗余量的星（若 M2 <= M1 则为一颗 M2 的星）。L 对 m 是凸的，所以在总质量固定时，这是恒星演化允许的最亮拆分；
  - *luminous_equal*：n = max(2, ceil(M2 / M1)) 颗 M2 / n 的星（成员个数取允许的最少值时的等质量拆分：在该成员个数下最暗；成员更多时还会更暗）；
  - *暗*：没有光（全样本的功效）。
  真实的 a0 = a (B − beta) 乘以真实视差，K 由开普勒定律得到（与 T-083 相同）。观测值是真值加上从带下限的协方差子块中抽的一次噪声，再加一个视差系统项
  delta ~ N(0, sigma_sys)（偏差改正误差），sigma_sys 取 {0, 0.02} mas。每个模拟像数据一样经过 `rho_mc`（4,000 次抽样、星表的 `lum_flame`、同样的四个 M1）与 `dark_consistency`。
- *规模。* 每个幸存候选、每种模型、每个 sigma_sys 取 200 个模拟（`PARAMS["post_hoc"]["t084_n_mocks"]`）：共 39,600 次规则评估（几分钟），只用缓存，没有新查询。
- *读数。* 对每种模型与 sigma_sys：可评估模拟中被判为相容的比例 p<sub>s</sub>（报告不可评估的个数），期望个数 lambda = sum p<sub>s</sub>，以及 P(N >= 1) = 1 − prod (1 − p<sub>s</sub>)，与观测到的 1 个比较。
- *两种发光模型给出合理发光伴星的范围*（luminous_max 是亮端，luminous_equal 是成员最少时的暗端；成员更多或含白矮星时还会更暗）。每个 luminous_max 配置都至少与规则自身所设的双星一样亮，
  所以按规则的构造（条件 (iii)），预期它的 P(N >= 1) 低于 0.05，这对一般的发光伴星说明不了什么；它只报告，不设门槛。
- *现在固定解读*（luminous_equal，sigma_sys = 0.02 mas；运行之前按第一闸第 3 轮意见修订）：若 P(N >= 1) >= 0.05，则"在全部幸存候选上，规则不能排除同龄、等质量拆分的发光伴星"；否则
  "即使是同龄、等质量拆分的发光伴星，也不太可能产生这个相容源（P < 0.05）"；没有可评估的源时为"不可评估"。暗模型同样能产生观测到的个数，所以两种结果都不是暗伴星的证据。
  luminous_max 与 sigma_sys = 0 只报告，不设门槛。鉴于 T-083（光度约为双星 0.42 的等质量三星低于 ×0.5 那一点的 0.11），"不能排除"在运行之前几乎是确定的；全样本零假设增加的是数字：
  lambda 与其他幸存候选的 p<sub>s</sub>、对 sigma_sys 与后验抽取真值的稳健性，以及范围的 luminous_max 一端。P(N >= 1) 还会在每个 p<sub>s</sub> 移动其二项误差（± sqrt(p (1 − p) / n)）后再报告一次，
  以便看出接近门槛的读数是否脆弱。
- *写作之前已看到的。* T-082（一个相容源：5296919570584886016，M2 3.34 M☉，M1 1.54 M☉）与 T-083（它的 1.11 M☉ 等质量三星有 0.49 的模拟通过；光度为规则所设一半的双星 0.11，与规则所设相同的 0.005）。数据中 33 个幸存候选有 25 个满足 (ii)。
- *预期（现在写明）。* 对 M2 不超过 2 M1 的幸存候选，luminous_max 是一颗星（M2 <= M1）或一颗 M1 的星加余量，至少与规则所设双星一样亮，p<sub>s</sub> 约为 0。对 5296919570584886016，
  luminous_max 是两颗 1.54 M☉（c = 2）加一颗 0.26 M☉，光度约为双星的 1.44 倍，所以 p<sub>s</sub> 低于 T-083 在 ×1 处的 0.005；预期 luminous_max 的 P(N >= 1) 低于 0.05（"不太可能"），
  不过 M2 较小或巨星较亮的后验抽样可能使它升高。luminous_equal：三颗 1.11 M☉，c 约 1.44，光度约为双星的 0.42，所以该源 p<sub>s</sub> 约 0.1–0.3，P(N >= 1) 高于 0.05。
- *没有模拟的。* M1 的误差（真值中 M1 固定为基准值）；G 波段光度（对冷巨星与更热的主序伴星，G 波段光度比大于热光度比，所以用热光度的零假设偏暗，偏向"不能排除"）；红团簇（red clump）巨星的初始质量可能高于现在的 M1（在红巨星支上损失了质量），
  这会允许稍重、更亮的成员（同样偏向"不能排除"）；
  谱线混合（K 被压低）；含白矮星的内层伴星与更高的重数（更暗）；巨星的年龄比 tau(M1) 多出主序后的时间，且 1–1.5 M☉ 的 L_TAMS / L_ZAMS 约为 2–2.5，所以接近 M1 的成员（以及 luminous_equal 中 1.11 M☉ 的成员）比模型略亮（对两种发光模型都偏向"不太可能"）；
  sigma_sys = 0.02 mas 是假定的尺度，不是测得的。用的是规则的二元结果，而不是连续统计量。
- 输出：`summary.json` 的 `post_hoc_dr4.t084`。

### T-082 规则误差模型的事后测量与全样本零假设重跑（T-085；写于 2026-12-03，在 T-084 之后、运行之前）

不是判据；预注册的内容都不变。它回应 T-084 的审稿意见（6k 第 1–3、7、8、11 条）：T-084 假定了视差改正误差（sigma_sys = 0.02 mas，各源独立）；这里实测规则的误差模型。

- *参考样本（新查询，先计数）。* 伴星光可忽略、因而 rho 应为 1 的 DR4 AstroSpectroSB1 巨星：`parallax / parallax_error > 10`、`bp_rp > 0.9`、用改正后视差算出的 M<sub>G</sub> < 2、
  用天体测量倾角的质量函数 f / sin³ i = FSPEC (1 − e²)^1.5 |K|³ P / |sin i|³ < 0.02 M☉（即 M2³ / (M1 + M2)² < 0.02：M1 约 1.5 M☉ 时伴星低于约 0.5 M☉，beta / B 低于约 0.005）、
  偏心率有拟合值（非 NULL），并取固定的 1/11 子样本 `MOD(source_id, 11) = 0`。服务器计数（2026-12-03，异步）：不取子样本 29,315 行，取子样本 **2,738** 行（含相关向量约 3 MB；见第 3 节表）。
  （在取任何一行之前按第一闸意见修订：初稿对 f 的截断没有除以 sin³ i，限制不了 M2，会放进带 1 M☉ 发光伴星的近正向系统；当时计数为 48,335 行，1/23 子样本 2,080 行。）列：AstroSpectroSB1 的 14 个参数及其误差、
  `bit_index`、`correlations`、`tentative_parallax_bias`、G、BP − RP。
- *测量。* 对每一行，`rho_mc`（1,000 次抽样，同样的偏差改正与 0.007 mas 下限）给出 rho 的中位数与 sigma_rho（16–84% 宽度的一半）；z = (rho − 1) / sigma_rho。
  用加权最小二乘拟合 rho − 1 = s + delta / parallax_c（权重 1 / sigma_rho²，排除相对中位数 |z| > 5 的行并报告排除比例），测出尺度偏移 s（K 或 a0 的）与共同的视差误差
  delta = parallax_true − parallax_c；超出的散布为残差 z 的 s<sub>z</sub> = 1.4826 MAD。95% 区间来自对行的 200 次自助重抽样（bootstrap）（沿用全样本的剔除掩码）。
  另按 a0 / sigma_a0 的三分位报告 rho − 1 的中位数，因为按显著性或在 f 截断附近按 K 的选择可能使 rho 有偏。
- *现在固定的解读。*
  1. 误差模型：每一部分若其 95% 区间包含 0，或在实用容差内（|s| <= 0.01，|delta| <= 0.005 mas），即为通过，另须 s<sub>z</sub> <= 1.2；全部通过则"规则的误差模型是充分的"，否则"规则的误差模型不充分"，并指出哪些部分不满足。
  2. 数据：用测得的模型（含下限的子块乘以 s<sub>z</sub>²，改正后视差的均值移动 delta 并加入 delta 的自助散布，rho 除以 1 + s）、星表的 `lum_flame`，对 33 个幸存候选重新套用 T-082 规则：
     "在测得的误差模型下，5296919570584886016 仍与暗伴星相容"、"不再相容"或"不可评估"；并报告相容的幸存候选个数。
  3. 全样本：T-084 的 luminous_equal 零假设，模拟中加入测得的模型（观测 a0 乘以 (1 + s)，含下限的噪声乘以 s<sub>z</sub>，第 k 个模拟中所有源共享一个 delta_k ~ N(delta, 其自助散布)），
     每个模拟都用与读数 2 中数据相同的改正后规则分析：在各次模拟实现上计算 P(N >= 1)（共模，不是各源乘积），沿用 T-084 的表述与门槛（0.05）。与 T-084 一样，鉴于 T-083，"不能排除"几乎是确定的。
     观测个数同时给出 T-082 的（1 个）与读数 2 的。
- *另外报告，不设门槛。* luminous_max 与暗模型；把巨星光度换算到改正后距离，lum × (parallax_raw / parallax_c)²，同时用于真值与规则（若 FLAME 用的是未改正视差），对数据与模拟都做；
  把 p<sub>s</sub> = 0 换成其 95% 上限 1 − 0.05^(1/n) 后的 P(N >= 1)；以及与 T-084 相同的各源乘积。各模型是配对的（同一源的每种模型用同样的真值与噪声抽样）。
- *规模。* 2,738 行（约 3 MB），测量用 2,738 次规则评估，全样本 3 种模型 × 2 种光度 × 33 × 200 = 39,600 次（几分钟）。
- *写作之前已看到的。* T-082–T-084（幸存候选的 rho 中位数 0.946，33 个中 28 个低于 1；5296919570584886016 的 rho 原始 1.13、改正后 0.965），以及上面的服务器计数；参考样本的任何一行都没有看过。
- *预期（现在写明）。* 若幸存候选 rho 偏低是系统项，参考样本会给出低于 0 的 s（几个百分点），模型"不充分"；那么改正 s 会提高数据的 rho，5296919570584886016 很可能仍然相容，除非 s<sub>z</sub> 明显大于 1。全样本读数仍是"不能排除"。
- *没有模拟的。* 参考样本与幸存候选不同（a0 更小，相对误差更大；巨星按颜色与 M<sub>G</sub> 而不是 FLAME 选取）；其中的层级三星会把 s 拉到 0 以下（是光而不是误差），而在截断附近按 K
  与按 a0 显著性的选择会把 rho 推高；rho 随距离的任何趋势都被当作视差误差；delta 是全天一个数；只传播了 delta 的自助散布（没有传播 s 的，也没有它们的协方差）；
  单个源的视差误差假定已被 s<sub>z</sub> 吸收，而 s<sub>z</sub> 缩放的是所有参数；T-084 关于 G 波段与谱线混合的告诫仍然成立。
- 输出：`summary.json` 的 `post_hoc_dr4.t085`（误差模型、数据重评、全样本）。

### 幸存候选所在区间的事后误差模型与重跑（T-086；写于 2026-12-03，在 T-085 之后、运行之前）

不是判据；预注册的内容都不变。它回应 T-085 的审稿意见（6l 第 1–3、6、7、13 条）。只用缓存：沿用 T-085 的参考样本（2,738 行），没有新查询。

- *匹配的参考行。* K 信噪比（|K| / sigma_K）与 a0 信噪比（a0 / sigma_a0）都不低于 33 个 AstroSpectroSB1 幸存候选中同一量的第 16 百分位的行（在 `run.py` 中由幸存候选的 DR4 解计算；报告截断值）。若匹配行少于 100，则把百分位依次降到 10、5、0，直到至少有 100 行（报告所用百分位）；
  降到 0 仍少于 100 时，读数 1 为"不可评估"，读数 2 与 3 改用 T-085 全部行的 (s, delta)。读数 1 旁报告区间宽度。
- *误差模型*（与 T-085 相同的 `error_model`）在匹配行上计算，分别含星表相关系数与把它们设为零；另在全部行上把相关系数设为零计算一次。
- *读数 2 与 3 的主模型：* 匹配行的 (s, delta)，不缩放噪声（s<sub>z</sub> = 1：不重新缩放散布，因为 s<sub>z</sub> < 1 依赖未解释的星表相关系数，且只在 rho 上测得；即使匹配行的 s<sub>z</sub> 大于 1，主模型仍取 s<sub>z</sub> = 1，这时会低估散布，并予以报告），与 T-085 相同的共模 delta_k ~ N(delta, 其自助散布)，
  再加单个源的视差零点项 N(0, sigma_ps)，每个源、每个模拟独立抽取，sigma_ps = 0.015 mas（`PARAMS["post_hoc"]["t086_ps_sd_mas"]`；零点随位置、星等与颜色变化的假定尺度，取自 T-085 审稿人所引文献，未核实）。
  规则把 sigma_ps² 与 delta 的自助方差加到视差方差上，把视差移动 delta，并把 rho 除以 1 + s；模拟用同一模型生成并分析（与 T-085 相同）。
- *现在固定的解读。*
  1. 误差模型（匹配行，含相关系数）：沿用 T-085 的读数 1 与容差。
  2. 数据："在匹配的误差模型下，5296919570584886016 仍与暗伴星相容"、"不再相容"或"不可评估"（星表 `lum_flame`）；并报告相容的幸存候选个数。
  3. 全样本：luminous_equal、主模型，共模 P(N >= 1) 与 0.05 比较，沿用 T-084 的表述（鉴于 T-083，"不能排除"几乎是确定的）。
- *另外报告，不设门槛。* luminous_max 与暗模型；sigma_ps = 0 时的同样结果；匹配行不含相关系数的误差模型，以及全部行不含相关系数的误差模型。
- *规模。* 误差模型约 2,738 × 3 次规则评估，全样本 2 种变体 × 3 种模型 × 33 × 200 = 39,600 次；只用缓存。
- *写作之前已看到的。* T-085 的结果与其审稿人的数字（K 信噪比 > 15 的 1,186 行：s = −0.0027，delta = +0.0022 mas，s<sub>z</sub> = 0.82；全部行把相关系数设为零时 s<sub>z</sub> 为 0.95）。
- *预期（现在写明）。* 匹配行的读数 1 为"充分"（接近审稿人在 K 信噪比 > 15 上的数字）；相关系数设为零时 s<sub>z</sub> 接近 1；5296919570584886016 很可能仍然相容，不过加上的视差方差
  （改正后视差约 0.41 mas，加 0.015 mas）会使其 rho 变宽，可能使条件 (iii) 低于 97.7%；全样本读数为"不能排除"，暗模型平均个数回到 T-084 的 2.7 附近。
- *没有模拟的。* sigma_ps 是假定的，不是测得的，而且部分重复计算了参考样本残差中已有的零点散布（保守：使 rho 变宽）；匹配行在 a0 与 K 本身上仍与幸存候选不同；T-084、T-085 的告诫（G 波段、谱线混合、光度）仍然成立。
- 输出：`summary.json` 的 `post_hoc_dr4.t086`。

### 幸存候选视差窗口内的事后规则偏移与选择模拟（T-087；写于 2026-12-03，在 T-086 之后、运行之前）

不是判据；预注册的内容都不变。它回应 T-086 的审稿意见（6m 第 1、3、9 条）。只用缓存（T-085 参考样本，2,738 行）。

- *窗口偏移。* 对 33 个幸存候选中的每一个，取改正后视差在其 ±30% 以内、K 信噪比至少 18.6（T-086 匹配的 K 截断；不加 a0 信噪比截断）的参考行。合格的行少于 30 时窗口放宽到 ±50%；
  仍少于 30 时该幸存候选为"不可评估"。偏移 o 为 rho − 1 的加权平均（权重 1 / sigma_rho²，即与 T-085 相同的每行 rho 测量不确定度；像 T-085 一样剔除 |z − median z| > 5 的行），
  其标准误差在伯奇比（Birge ratio）sqrt(chi² / dof) 大于 1 时按它放大；报告窗口的大小与中位数。K 与 a0 截断取 T-086 算出的值。
- *数据。* 对每个幸存候选重新套用 T-082 规则，rho 除以 1 + o（用其自己的窗口），其他不变（星表误差、0.007 mas 下限、星表 `lum_flame`）；另用 o ± 其标准误差各算一次。
- *选择模拟。* 把每个参考行当作 rho = 1 的真值（其 a0 换成由自身 K、P、e、i 算出的 a1_spec × 改正后视差），从带下限的协方差子块中抽一次噪声，再按带噪声的值重新选择：
  f / sin³ i < 0.02 且 K 信噪比 >= 18.6，分别加与不加 a0 信噪比 >= 40.7。保留星表误差（Gaia 的 a0 误差不随 a0 缩放，而且参考样本 rho 接近 1，真值 a0 与观测值相差不大）。
  做 20 次独立的噪声实现；对每组选出的模拟拟合 T-085 的误差模型。
- *现在固定的解读。*
  1. 数据："用其视差窗口偏移，5296919570584886016 仍与暗伴星相容"、"不再相容"或"不可评估"。
  2. 选择：若加 a0 信噪比截断的模拟在 20 次实现中 delta 的中位数 >= 0.009 mas（T-086 匹配值 +0.0178 的一半），且至少 19 次 delta > 0，则"T-086 匹配的 delta 能由参考样本的选择重现"；否则"不能重现"。
     这一读数不能单独归因于 a0 截断：不加截断的模拟作为对照。
- *另外报告，不设门槛。* 全部幸存候选的偏移（中位数、范围）；相容的幸存候选个数；不加 a0 截断的模拟；o ± 其标准误差时的数据读数；模拟在该源视差处预测的 rho 超出量 s + delta / 0.414（s 与 delta 简并），与 T-086 的 +0.033 比较。
- *规模。* 每行 rho 需 2,738 次规则评估，数据 33 × 3 次，两次模拟拟合；只用缓存，几分钟。
- *写作之前已看到的。* T-086 及其审稿人的快速窗口（视差 0.3–0.6 mas、K 信噪比 >= 18.6：rho − 1 = −0.0002 ± 0.0069，151 行；加 a0 信噪比 >= 40.7 截断时 +0.035 ± 0.019，23 行）。
- *预期（现在写明）。* 5296919570584886016 的窗口偏移接近 0，所以它仍然相容；加 a0 截断的选择模拟重现正的 delta（"能重现"），不加的则不能。
- *没有模拟的。* 模拟的真值是已按观测 f 选过的参考行（在带噪声的值上再选一次只是近似第一次选择：行只能被选出去而不能被选进来，所以 f 截断的那部分很可能被低估）；
  幸存候选本身也是按带噪声的 a0 选出的（经由 M2 > 3 M☉），窗口偏移没有包含这一偏差；窗口偏移假定参考巨星在同一视差处与幸存候选有相同的误差行为；每个窗口一个偏移，没有单个源的零点项。
- 输出：`summary.json` 的 `post_hoc_dr4.t087`。

### 5296919570584886016 的事后余量与公开星表记录（T-088；写于 2026-12-03，在 T-087 之后、运行之前）

不是判据；预注册的内容都不变。它回应 T-087 的审稿意见（6n 第 1、8、10 条）。

- *余量（margin，只用缓存）。* 对 5296919570584886016 与四个 M1，给出条件 (iii) 的内层双星排除比例：按 T-082 规则原样运行时、用 T-087 的窗口偏移 o 时、以及 o ± 其标准误差时。
  T-082 规则的翻转阈值（flip threshold；种子 42，4,000 次抽样，其他输入保持原样）：在区间上取 21 个格点，找到第一个不通过的格点，再在它与最后一个通过的格点之间二分
  （蒙特卡罗使响应不严格单调，尤其是散布；比一个格距（区间的 1/20）更窄的不通过区段可能被漏掉；阈值只对这个种子成立）：rho 偏移 o 在 [0, 0.1]，平均视差移动 delta 在 [0, 0.05] mas，额外视差散布在 [0, 0.05] mas，巨星光度因子在 [1, 3]；
  若整个格点上规则都通过，记为"区间内无翻转"。凡有其自身不确定度的，同时以该单位给出：o 以 T-087 的标准误差为单位，delta 与散布以该源的视差误差（含下限）为单位，光度因子以 dex 表示并与 T-084 假定的 0.1 dex 比较。
- *公开星表记录（单行查询，约 10 kB）。* 该源的 DR3 位置（`gaiadr3.gaia_source`，按 source_id）；5 角秒内的 GALEX GR6+7（VizieR `II/335/gr6x7`，只取位置、NUV 与 FUV 星等及误差）；
  SIMBAD 按标识符 `Gaia DR3 <id>` 查询，若查不到，再在其位置做 5 角秒锥形查询：天体类型、光谱型与参考文献数。
- *现在固定的解读*（描述性，不用模型）：
  1. 余量：四个阈值并列给出，附其不确定度单位；不排序（这些量单位不同，区间是我们选的）。
  2. 紫外："5 角秒内有 GALEX 的 NUV 探测（记录间距）"、"5 角秒内没有 GALEX 行（未观测或未探测；该星表只列探测）"、"5 角秒内有 GALEX 行但没有 NUV 星等"或"不可评估"（查询失败，或有行但没有 NUV 列）。
     保存每个 GALEX 行与 Gaia 位置的间距（GALEX 的分辨率约 5 角秒，所以某行可能是邻星）；SIMBAD 锥形查询的回退取最近的一行，并保存最近的至多五行及其间距。
     o 的阈值以 T-087 标准误差为单位，衡量的是它离 0 的距离，而不是离 T-087 的 o 的距离。不据此推断内层三星：
     定量的紫外检验需要冷巨星与伴星的恒星大气模型，不在本项目已核实的输入之内。
  3. SIMBAD："SIMBAD 给出光谱型"、"SIMBAD 收录了该源但没有光谱型"或"SIMBAD 没有收录该源"。
- *写作之前已看到的。* T-082 至 T-087 及其审稿人估计的翻转值（M1 = 0.7 × FLAME 时 o +0.017、delta +0.0073 mas、散布 0.0095 mas、光度 × 1.14）。没有看过该源的任何星表条目。
- *预期（现在写明）。* 各阈值接近审稿人的估计；GALEX 能否在 NUV 探测到不确定（G 约 12，银纬约 −9 度的冷巨星）；SIMBAD 收录了该源，很可能没有光谱型。
- 输出：`summary.json` 的 `post_hoc_dr4.t088`。

### 公开星表记录的事后重试与冻结（T-089；写于 2026-12-03，在 T-088 之后、运行之前）

不是判据；预注册的内容都不变。它回应 T-088 的审稿（6o；第 7 节：重试一次，然后冻结）。

- *端点探测（写这一节之前已做，2026-12-03 晚；通过 `astrolab.fetch`，对已知天体做单行查询）。* CDS 的端点仍然不可用：SIMBAD TAP（`simbad.cds.unistra.fr`）返回"Page unavailable — CDS"页面，VizieR TAP（`tapvizier.cds.unistra.fr`）超时（研究 010 已记录本机连不上该主机）。
  CfA 镜像可以访问：SIMBAD TAP 位于 `simbad.cfa.harvard.edu/simbad/sim-tap`（查到 M 31），VizieR 的 ASU 接口位于 `vizier.cfa.harvard.edu`（研究 010 的途径）。探测还发现 **T-088 的 GALEX 表名是错的**：
  `II/335/gr6x7` 不存在；II/335 中 GR6+7 的星表是 `II/335/galex_ais`（GUVcat_AIS，Bianchi et al. 2017，"the revised GALEX catalog of UV sources from GR6+7"）。所以即使 CDS 可用，T-088 的 GALEX 查询也会失败。
  还没有看过 5296919570584886016 附近的任何行。
- *重试（一次，经镜像，用 `ctx.http`）。* GALEX：在该源 DR3 位置 5 角秒内取 `II/335/galex_ais` 的 ASU TSV（`-c.rs=5`；列 RAJ2000、DEJ2000、NUVmag、e_NUVmag、FUVmag、e_FUVmag；与 Gaia 位置的角距由我们计算）。
  SIMBAD：T-088 的两条 ADQL 查询不变（先按标识符 `Gaia DR3 <id>`，再 5 角秒锥形查询），以 CSV 发送到 CfA 的 sim-tap 同步端点。DR3 位置沿用 T-088 的（已在记录中）。约 10 kB。
  不是预期表格的回复（缺少 RAJ2000、DEJ2000 与 NUVmag 的 ASU 回复；第一行不是 CSV 表头的 SIMBAD 回复，例如以 HTTP 200 返回的错误页面）算作查询失败；任何查询失败都会记录，只有下载上限的错误像本项目各处一样会停止运行。
  VizieR 的空结果（只有 `#Column` 行、没有数据）读为"no GALEX row"；`#INFO Error=` 行算作查询失败。探测的回复在缓存中（`astrolab.fetch`，注记"T-089 endpoint probe"），并在 `log.md` 中概述；
  对 M 31 的 GALEX 探测返回了表的说明而没有数据行（端点与表都有回应，但没有见到该表的数据行）。冻结的是运行收到的回复；若早先的探索或尝试已缓存了回复，会被重用（记录中的 `frozen_on` 是运行的日期）。
- *读数。* T-088 的读数 2（紫外）与读数 3（SIMBAD），不变；镜像查询失败或没有返回表格时为"not evaluable"。
- *冻结。* 运行写出 `results/catalogue_record.json`，内含已提交的 T-088 记录（从已提交的 `summary.json` 的 `post_hoc_dr4.t088.record` 复制，不重新查询；没有时为"not available"，T-089 为"not evaluable"）与 T-089 的记录，以及日期与端点。
  它与其他结果文件一起在整次运行成功后才写出，所以冻结在第一次成功运行时生效；无法读取的冻结文件会在写出任何内容之前停止运行。
  之后的每次运行都读取此文件、不发送星表查询，所以重跑不会改变 `summary.json`；`summary.json` 增加 `post_hoc_dr4.t089`（T-089 的记录），`post_hoc_dr4.t088.record` 保持原记录。若镜像也失败，冻结的就是"not evaluable"。修改冻结文件需要新的待办条目。
- *预期（现在写明，同 T-088）。* GALEX 的 NUV 探测不确定（G 约 11.5，b 约 −11° 的冷巨星；GALEX AIS 避开了银盘的部分区域）；SIMBAD 收录该源，可能没有光谱型。
- *范围。* 不对内层三星作推断（T-088 的读数 2 仍适用：定量的紫外检验需要本项目已核实输入之外的恒星大气模型）。

### 内层双星替代解释的事后近紫外检验（T-094；写于 2026-12-04，在 T-089 之后、运行之前）

不是判据；预注册的内容都不变，冻结的 `catalogue_record.json` 也不改动。它回应 T-089 的审稿（6p 第 1、2、9 点）：5296919570584886016 的 GALEX 近紫外（NUV, near-ultraviolet）探测（NUV = 19.22 ± 0.09 AB，角距 0.24 角秒，5n）是否与单颗巨星相容，它是否排除总质量为 M2 的主序内层双星（main-sequence inner pair）？
检验是经验的（empirical）：用同一天区、同一距离的场星的 NUV − G 代替恒星大气模型（model atmospheres）与紫外消光定律（ultraviolet extinction law），后两者不在本项目已核实的输入之中。

*第一闸修订，在任何查询之前（2026-12-04；审查计划与代码，未看任何数据）：* 失败的查询不冻结（冻结）；缺少 e<sub>NUV</sub> 时 (b) 为"not evaluable (no NUV error)"；(b) 增加演化模板变体，不再声称双星"在各方面都取偏暗"；DM<sub>far</sub> 取 DR4 原始视差与偏差改正后视差中较小者；(a) 在排除未探测与把未探测排为更红两种方式下判定；GUVcat 匹配必须一一对应；M2 键沿用 T-082 的键族；审稿人的估计改为引作 1–2.4 星等。

- *写这一节之前已看过的内容（2026-12-04）。* 冻结的 T-089 记录（一行 GUVcat_AIS，NUV 19.22 ± 0.09，没有 FUV 星等）与审稿人未经核实的估计（6p 第 1 点）。只看了文档，没有看过该天区星表的任何行：
  VizieR 对 `II/335/galex_ais` 的说明（在 `vizier.cfa.harvard.edu` 上阅读：存在 RAJ2000、DEJ2000、NUVmag、e_NUVmag、FUVmag、e_FUVmag、Nafl 与 Fafl（伪迹标记，artifact flags）、Nexf 与 Fexf（提取标记，extraction flags）、NUVexp 与 FUVexp（曝光时间，秒）、r.fov（到视场中心的距离，度）与 E(B-V)（Schlegel 等人的红化）这些列）；
  GUVcat 论文的摘要（Bianchi, Shiao & Thilker 2017, ApJS 230, 24, arXiv:1704.05903，已读：AIS 深度 NUV 约 20.8 AB，重复测量已去除）；Gaia 存档的 `TAP_SCHEMA`（元数据：`gaiadr3.gaia_source` 有 ag_gspphot、ebpminrp_gspphot、teff_gspphot、logg_gspphot、mh_gspphot、ruwe；`gaiadr3.astrophysical_parameters` 有 teff_gspspec、logg_gspspec、mh_gspspec、flags_gspspec）；
  以及 Mamajek 的在线矮星序列（dwarf sequence）`https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt`（通过网页读取工具阅读："Version 2022.04.16"，列 SpT、Teff、……、Bp-Rp、……、M<sub>G</sub>、……、Msun，缺失值记为"..."，以及 A5V–K0V 的 Teff、Bp-Rp 与 Msun，例如 F0V 7220 K、0.377、1.61 Msun；表中 Msun 随 Teff 不单调：A7V 1.77，A8V 1.81）。
  该表配合 Pecaut & Mamajek 2013（ApJS 208, 9；arXiv:1307.2657，只来自搜索结果，[S]）；文件的版本行与列为 [V]，表行由运行取得（见下），不手工转录。
  下面用到的该源数值来自已提交的结果：DR4 视差 0.3527 mas，暂定偏差（tentative bias）−0.0612 mas，所以偏差改正后的视差 ϖ<sub>s</sub> = 0.4139 mas（T-081），距离模数（distance modulus）11.92；不依赖视差的 M2（T-082 中位数）3.34（FLAME）、3.63（FLAME-spec）、2.93（0.7 x FLAME）与 3.71 Msun（1.3 x FLAME），所以等质量双星的每个成员为 1.46–1.85 Msun；DR3 位置、G = 11.485 与 BP − RP = 1.592（T-088）。
- *数据（新查询，各发送一次，然后冻结）。*
  1. GALEX：在 CfA 镜像（T-089 的途径，用 `ctx.http`）取该源 DR3 位置 1.5 度内 `II/335/galex_ais` 的 ASU TSV（`-c.rd=1.5`、`-sort=_r`、`-out.max=100000`），列 RAJ2000、DEJ2000、NUVmag、e_NUVmag、FUVmag、e_FUVmag、Nafl、Nexf、Fafl、NUVexp、FUVexp、r.fov、E(B-V)。若 VizieR 返回错误，去掉最后两列（可选、仅作描述）再发送一次。
     VizieR 的 ASU 没有行数统计，所以回复改为设上限而不是先计数：至多 100,000 行，`max_bytes` 20 MB（低于 50 MB 的上限）。预计约 20,000–45,000 行（GUVcat_AIS 平均每平方度约 3,300 个源；7.1 平方度），3–6 MB。
     若回复恰好 100,000 行，则视为被截断：此时各行必须按距离递增排列（用我们自己算的角距检查；否则"not evaluable"），分析半径变为返回的最大角距。
  2. Gaia DR3 窗口（Gaia 存档 TAP，异步）：`gaiadr3.gaia_source` 中 1.5 度以内、`phot_g_mean_mag < 17`、`parallax_over_error > 5`、`ruwe < 1.4`、`parallax` 在 0.75 ϖ<sub>s</sub> 与 1.25 ϖ<sub>s</sub> 之间（0.310–0.517 mas）的行，另加按 source_id 取该源本身；列 source_id、ra、dec、phot_g_mean_mag、bp_rp、parallax、parallax_error、ruwe、ag_gspphot、ebpminrp_gspphot、teff_gspphot、logg_gspphot、mh_gspphot。
     先在服务器端计数（`ctx.count`）；超过 50,000 行则整个检验为"not evaluable"，什么也不取（不收窄）。预计 2,000–15,000 行，2 MB 以下。DR3 视差直接使用（不做零点改正：DR3 的偏移约 −0.02 mas（Lindegren et al. 2021，[U]），不到窗口中心的 5%，也小于 ±25% 的窗口宽度）。
  3. 邻星（neighbours）：该源 6 角秒内 `gaiadr3.gaia_source` 的所有行（不设星等限制；source_id、ra、dec、phot_g_mean_mag、bp_rp、parallax），至多 50 行。
  4. 该源在 `gaiadr3.astrophysical_parameters` 中的行：teff_gspspec、logg_gspspec、mh_gspspec、flags_gspspec（一行；Gaia RVS 光谱参数，只报告）。
  5. Mamajek 的矮星表（上面的网址，用 `ctx.http`，1 MB 以下）；记录其版本行。
  合计约 5–10 MB，在研究预算之内。不查询 RAVE DR6：其列名在这里没有核实，少数几个历元无法约束 1,125 天轨道的内层双星，而第 4 项已给出该星的光谱参数。
- *匹配与覆盖（现在固定）。* M<sub>G,obs</sub> = G + 5 log10(ϖ / mas) − 10，用每颗星的 DR3 原始视差（该源用 ϖ<sub>s</sub>，M<sub>G,obs</sub> = −0.43）；M<sub>G,obs</sub> 与 BP − RP 都是观测的、含红化的量。Gaia 星的 GALEX 匹配是 3 角秒内最近的 GUVcat 行。
  若一颗星 3 角分内至少有 5 个 GUVcat 行（任何标记），且它在分析半径以内至少 3 角分处，则它是*被覆盖的*（covered）（GUVcat 只列探测到的源；以此区分未观测与未探测）。被覆盖而没有匹配的星是*未探测*（non-detection），在 NUV 上算作比所有探测都暗（在所有排序与分位数中 NUV − G = +无穷大）。
  若 Nafl = 0 且 Nexf 为 0 或 1，则匹配是*干净的*（clean）（Nexf 按 SExtractor 的 FLAGS 理解，1 = 有邻近源或坏像素，2 = 经过去混合（deblended），更高位更差；这一理解是我们的，[U]）；被覆盖但匹配不干净的星被剔除。
  该源自己的 GALEX 行是锥形查询中离其 DR3 位置 3 角秒内最近的 GUVcat 行；它的 NUV 与 e<sub>NUV</sub> 即观测值（若没有 NUV，所有读数为"not evaluable"；若有 NUV 而没有 e<sub>NUV</sub>，(b) 为"not evaluable (no NUV error)"）。
  匹配必须一一对应（one-to-one，第一闸）：同时是多颗窗口星之匹配的 GUVcat 行被标记，这些星从轨迹与模板中剔除，并报告其数目（下载窗口之外的星无法这样检查）。
- *(a) 单颗巨星。* 轨迹巨星（locus giants）：除该源外、满足 |BP − RP − 1.592| ≤ 0.15 与 |M<sub>G,obs</sub> − (−0.43)| ≤ 1.0、被覆盖、干净或未探测的窗口星。p 以两种方式计算（第一闸）：p<sub>red</sub> = 其中 NUV − G 小于（更蓝于）该源 NUV − G（19.22 − 11.485 = 7.73）的比例，未探测排为比所有探测都红；p<sub>det</sub> = 只在探测到的星中的同一比例。这样的巨星少于 10 颗、或其中没有探测时为"not evaluable"。
  读数（原文）：两种方式下都 p < 0.05 时为"NUV excess relative to the single-giant locus"；两种方式下都 p > 0.95 时为"NUV deficit relative to the single-giant locus"；否则为"consistent with the single-giant locus"。另外保存：n、未探测数、两个 p、轨迹 NUV − G 的中位数与第 16/84 百分位数。
- *(b) 内层双星。* 对每个 M2 键（T-082 不依赖视差的中位数，用 T-082 保存的键：flame、flame_spec、flame_x0.7、flame_x1.3，或在 T-082 的 FLAME 回退下为 dr3_m1、flame_spec、dr3_m1_x0.7、dr3_m1_x1.3；所用的键会记录），成员质量 m = M2 / 2（等分：总质量固定时它给出最少的主序光，因为光度随质量的增长远快于线性（[implied]，标准的恒星结构理论），所以是最难排除的双星）。
  由 Mamajek 的表（Teff 5,000–10,000 K 且 Msun、M<sub>G</sub> 与 Bp-Rp 有限的行，按 Msun 排序，相同质量取平均）：M<sub>G</sub>(m) 与 (BP − RP)_0(m) 按 Msun 线性插值，M<sub>G,faint</sub>(m) = |Msun − m| ≤ 0.1 的各行中最大的 M<sub>G</sub>（没有这样的行时用插值）。
  消光，两种变体：*窗口*（window）= 除该源外窗口星的 ag_gspphot 与 ebpminrp_gspphot 的中位数（只用有限值）；*源*（source）= 该源自己的 GSP-Phot A<sub>G</sub> 与 E(BP − RP)（缺失时该变体为"not evaluable"）。
  每个 m 有两种模板（第一闸）：*矮星*（dwarf）= Mamajek 的平均矮星，颜色 (BP − RP)_0(m)，模板窗口以 M<sub>G</sub>(m) 为中心，双星星等用 M<sub>G,faint</sub>(m)；*演化*（evolved）= 接近主序末端，颜色 (BP − RP)_0(m) + 0.15（更冷）、M<sub>G</sub> = M<sub>G,faint</sub>(m) − 0.75（更亮），模板窗口与双星都用它（偏移 +0.15 与 −0.75 为[reconstructed]，我们自定（是 1.5–1.9 Msun 恒星接近主序末端时的典型值；不来自核实过的等时线（isochrone）））。
  模板星（templates）：满足 |BP − RP − (颜色 + E)| ≤ 0.10 与 |M<sub>G,obs</sub> − (窗口 M<sub>G</sub> + A<sub>G</sub>)| ≤ 0.5、被覆盖、干净或未探测的窗口星。它们与该源距离相同，所以观测的 NUV − G 带有与该源相近的红化，不需要紫外消光系数。
  令 σ<sub>ϖ</sub> = 该源 DR4 视差误差与 0.007 mas 下限（floor，T-081）的合成，DM<sub>far</sub> = 5 log10(100 / (min(ϖ<sub>raw</sub>, ϖ<sub>s</sub>) − 2 σ<sub>ϖ</sub>))（ϖ<sub>raw</sub> = 偏差改正之前的 DR4 视差，0.3527 mas；第一闸）：G<sub>pair</sub> = 双星成员 M<sub>G</sub> + A<sub>G</sub> + DM<sub>far</sub> − 2.5 log10 2；NUV_pair = G<sub>pair</sub> + 模板星 NUV − G 的第 97.7 百分位数（线性插值，未探测以 +无穷大进入；插值触及未探测时——暗端少数几颗未探测就足以如此——该模板种类为"not evaluable"）。
  若 NUV_pair < NUV_obs − 2 e<sub>NUV</sub>，则该模板种类排除。保守的方面：距离（DM<sub>far</sub>）、矮星的星等（M<sub>G,faint</sub>）、模板分位数（第 97.7）以及被忽略的巨星自身 NUV；主序内的年龄与颜色只由两种模板近似覆盖。
  每个 M2 键与消光变体的读数（原文）：两种模板都排除时为"excluded at the registered threshold"；任一种不排除时为"not excluded"；否则为"not evaluable"（某种模板少于 10 颗、或分位数是未探测；或没有消光、没有 e<sub>NUV</sub>）。
  另外按模板种类保存：中心预测（窗口 M<sub>G</sub>、由 ϖ<sub>s</sub> 得的 DM、模板星的中位数）与 NUV_obs 减去它的差、模板星数目以及所用的 A<sub>G</sub> 与 E。
  汇总（原文）："excluded at every M2 value under every evaluable extinction variant"（窗口变体必须可评估）；"not excluded at some M2 value or extinction variant"；"not evaluable"（窗口变体不可评估；该源没有 e<sub>NUV</sub> 时为"not evaluable (no NUV error)"）。
- *(c) 混合（blending，审稿 6p 第 2 点）。* 读数（原文）："no other Gaia DR3 source within 6 arcsec"；"Gaia DR3 neighbours within 6 arcsec, none with G < 20.5 that is blue (BP − RP < 1.0) or lacks a colour"；"a Gaia DR3 neighbour within 6 arcsec with G < 20.5 that is blue (BP − RP < 1.0) or lacks a colour: the NUV may be blended"；"not evaluable"（查询失败）。保存邻星（G、BP − RP、视差、角距）。
- *(d) 该源的 GALEX 行。* "the source's GALEX row is clean (Nafl = 0, Nexf 0 or 1)"、"the source's GALEX row is flagged (values recorded)" 或 "not evaluable"；保存 NUVexp、FUVexp、r.fov 与 E(B-V)（FUVexp 为 0 可以解释没有 FUV 星等）。行被标记不改变读数 (a)–(b)；与它们一起报告。
- *(e) 参数（只报告）。* 该源的 GSP-Spec Teff、log g、[M/H] 与标记，以及 GSP-Phot 的 Teff、log g、[M/H]、A<sub>G</sub>、E(BP − RP)；没有读数。
- *失败。* 任何查询失败都会记录，需要它的读数为"not evaluable"；下载上限的错误像本项目各处一样会停止运行。
- *冻结。* 运行写出 `results/nuv_record.json`：查询元数据（端点、行数、截断、分析半径、Mamajek 的版本行）、该源的 GALEX 行、邻星、该源的 Gaia 参数、窗口消光中位数、所用的 Mamajek 表行、上面的该源输入，以及读数用到的逐星行（位于巨星窗口或任一模板窗口内的窗口星，连同其匹配、一一对应标记与覆盖），并记日期。
  只有完整的记录才冻结（第一闸）：若五个查询中任何一个失败（下载上限以外的错误：超时、HTTP 错误、主机不可用），文件以状态"not frozen (query failed: <哪个>)"写出，下一次运行会再次查询（重用 `astrolab.fetch` 已缓存的内容）；登记的 Gaia 计数停止规则（超过 50,000 行）是结果而不是失败，会被冻结。同样（第二闸），回复已收到但内容不可用（回退请求上的"#INFO Error"行、ASU 回复中没有表、缺列、未按距离排序的截断回复、没有表头的矮星表）也是结果：会被冻结，需要它的读数为"not evaluable (<原因>)"。
  它与其他结果文件一起在整次运行成功后才写出；无法读取的冻结文件会在写出任何内容之前停止运行。之后的每次运行都读取冻结的文件、不发送这些查询，并由它重算读数；`summary.json` 增加 `post_hoc_dr4.t094`（读数及其数值）。修改冻结文件需要新的待办条目。
- *预期（现在写明）。* (a) "consistent with the single-giant locus"；(b) "excluded at every M2 value under every evaluable extinction variant"，双星在 NUV 上比观测亮约 1–2.4 星等（审稿人的估计，6p 第 1 点）；(c) 没有蓝色邻星；(d) 干净，没有或只有很短的 FUV 曝光。
- *范围与局限。* (b) 只检验由两颗等质量、所述质量的主序星组成的内层双星；含演化成员或致密成员的不等质量双星不在检验之内，而比巨星更重的同龄（coeval）双星会先于巨星演化（这里不使用这一点）。排除只去掉这一种替代解释，不能确立致密天体。
  检验假设 ±25% 视差窗口内的场星与该源消光相同（b = −10.9 度，在银盘下约 0.46 kpc：大部分尘埃柱都在它们前方；是假设，未检验），模板星的金属丰度与年龄同可能的双星一致，GSP-Phot 中位数对双星的 A<sub>G</sub> 足够；未探测通过排序与分位数处理，不对 GALEX 深度建模。(a) 为"consistent"本身并不排除双星，(b) 为"not excluded"也不是双星的证据。
- 输出：`summary.json` `post_hoc_dr4.t094`；`results/nuv_record.json`。

### 近紫外检验的事后重导出与活动检查（T-096；写于 2026-12-04，在 T-094 之后、运行之前）

不是判据；预注册的内容都不变。冻结的 `nuv_record.json` 与 `catalogue_record.json` 不改动，T-094 的读数（5o）按原样保留。它回应 T-094 的审稿（6q 第 1–5、7、10 点）：对 T-094 的 (a) 与 (b) 做一次范围很窄的重导出——用能把 GALEX 拼块空隙（tile gap）与未探测区分开的覆盖规则、单调的质量序列、明确的 (b) 汇总规则，并列中心预测与保守预测且各自给出有无 DR4 视差偏差改正的版本——再加一个色球活动（chromospheric activity）判别量。之后这条线停止：无论 T-096 读出什么，都不再登记对这些数据的重新分析（新的待办条目必须带来新数据，例如紫外光谱）。

*第一闸修订，在任何查询之前（2026-12-04；审查计划与代码；没有新查询，查看了冻结的 T-094 行）：* 已知答案样本改为更蓝、更亮的框（BP − RP < 0.8、G < 14.5，至少 20 颗，无匹配者至多 max(1, floor(0.05 n)) 颗），这是在看到 T-094 旧框中已匹配星的 NUV 之后选的（见下文的披露）；T-094 的框保留为描述性样本；R<sub>cut</sub> 改为稳健值（第 99.9 百分位靠到 0.50 或 0.55 度），r.fov 检查用 0.02 度并保存差值的中位数与第 99 百分位；活动参考样本加上 log g 窗口，直方图超过行数上限时为"not evaluable (reference too large)"；写明 (b) 汇总之前各项检查的顺序；活动百分位保存为 q50、q84 与 q97_7；更正 Mamajek 成员的说法并写明另一种剔除选择的影响；预期改为说明检查可能不通过，以及偏差改正下的排除取决于消光的选择。`nuv_record.json` 的哈希比对改为先统一行尾。*第二闸修订，在任何查询之前（2026-12-04；没有新查询）：* 边缘余量取 max(0.02 度, 实测 r.fov 差值的第 99 百分位)；另一种 Mamajek 剔除选择对两对行都给出结果；已知答案检查的预期重新表述，并写出无匹配星的 GUVcat 行数。

- *写这一节之前已经看到的（2026-12-04；这是事后检验，post hoc）。* 5o 与 6q 中的全部内容：(a) "NUV excess relative to the single-giant locus"（n = 20 颗已覆盖巨星，17 颗未探测，3 颗探测到，NUV − G 为 9.07、9.57、9.96；p = p<sub>det</sub> = 0；该源 NUV − G 7.73；两颗共享匹配的巨星与一颗带标记的探测被剔除）；(b) 各格子如 5o，唯一可评估的格子 window:flame_x0.7（矮星类：12 颗模板，NUV − G 中位数 4.138，第 97.7 百分位 4.346），中心预测 18.46、暗端预测 19.35、阈值 19.035（NUV_obs 19.218 ± 0.092），DM 11.916（来自 ϖ<sub>s</sub>），DM<sub>far</sub> 12.380（来自 ϖ<sub>raw</sub> − 2σ_ϖ，σ<sub>ϖ</sub> = 0.00926 mas）；应用偏差改正（DM<sub>far</sub> 12.015）时暗端 NUV 为 18.99（6q 第 5 点，我们的算术）；汇总"not evaluable"；(c) 6 角秒内没有 Gaia 邻星；(d) Nafl = 1，r.fov 0.46 度，FUVexp = NUVexp = 189 秒；(e) GSP-Spec 4366 K、log g 1.63、[M/H] −0.17，GSP-Phot 4340 K、1.69、−0.47；窗口消光中位数 A<sub>G</sub> 0.280、E(BP − RP) 0.152，该源自己的 0.445、0.235；审稿人的计数（129 颗 BP − RP < 1.0、G < 15 的已覆盖星中 18 颗无匹配；234 个已覆盖匹配中 96 个 Nafl ≠ 0）以及 Mamajek 表中不单调的行。第一闸（S1）时审查者报告、我们在冻结的 T-094 逐星行（只含 T-094 各窗口中的星，不是整个 Gaia 窗口）中核对了旧的已知答案框中已匹配星的 NUV：129 颗已覆盖、不共享匹配的星中 18 颗无匹配；111 颗已匹配的星中 13 颗 NUV > 20（最暗 20.99；NUV − G 5.1–6.3，BP − RP 0.85–0.97，G 14.4–15，曝光 189 秒）；18 颗无匹配的星中 14 颗 G > 14.4 且 BP − RP > 0.75，它们 3 角分内都至少有 6 个 GUVcat 行；按审查者的颜色拟合预测比 NUV ≈ 19 亮的星中约 48 颗有 4 颗无匹配（审查者的数字，我们没有重算）。所以旧框已触及 AIS 深度，检验的是深度而不是覆盖。在同样的行中，新框（BP − RP < 0.8、G < 14.5）有 26 颗按 T-094 规则已覆盖的星，其中 3 颗无匹配（G 13.55–14.47，BP − RP 0.63–0.75，3 角分内有 11–30 个 GUVcat 行），已匹配者 NUV ≤ 18.96、NUV − G ≤ 4.89；BP − RP < 0.7 且 G < 14.5 则只有 14 颗（1 颗无匹配）。新框是在看到这些数字之后选的。由冻结的 `mamajek_rows`（没有新数据）可知，下面的单调规则剔除 A7V（7760 K，1.77 Msun）与 A3V（8600 K，1.86 Msun）：flame_x0.7（1.46 Msun）、flame（1.67 Msun）与 flame_spec（1.81 Msun）的成员不变；flame_x1.3（1.85 Msun）由 M<sub>G</sub> 1.78、(BP − RP)_0 0.135 变为 2.04、0.209（M<sub>G,faint</sub> 都是 2.27）。另一种选择，即每一对中剔除较冷的那一行（A8V，7590 K，1.81 Msun；A4V，8250 K，1.93 Msun；而不是 A7V 与 A3V），会使 flame_spec 的 M<sub>G</sub> 与 (BP − RP)_0 为 2.12 与 0.234（而不是 2.24 与 0.305），并使 flame_x1.3 回到 T-094 的 M<sub>G</sub> 1.78 与 (BP − RP)_0 0.135（M<sub>G,faint</sub> 为 2.19 而不是 2.27）：flame_x1.3 的变化完全取决于每对中剔除哪一行。不采用。只读了文档，没有新的星表行：VizieR 对 `II/335/galex_ais` 的列说明（CfA 镜像，2026-12-04 读）：RAfdeg 与 DEfdeg，"RA/DE of center of field (avaspra/avaspdec)"，度；tile，"Tile number (tilenum)"；img，"Image number"；r.fov，"Distance of the source from the center of the field (fov_radius)"，度，列出的取值范围上限 0.6；GUVcat 摘要（arXiv:1704.05903：有 GUVcat_AIS_fov055 与 GUVcat_AIS_fov050 两个版本；摘要没有说 VizieR 收录的是哪一个）；Gaia DR3 `astrophysical_parameters` 的数据模型（2026-12-04 读）：`activityindex_espcs` [nm]，"the excess equivalent width factor in the cores of the Ca II infrared triplet lines with respect to the template inactive spectrum"，`activityindex_espcs_uncertainty` [nm]，`activityindex_espcs_input`（"M1" 为 GSP-Spec 参数，"M2" 为 GSP-Phot 参数）；以及 Gaia DR3 对 ESP-CS 的文档（2026-12-04 读：处理的星为 G ≲ 13、Teff 3000–7000 K、log g 3.0–5.0、[M/H] −0.5 到 1.0，约 200 万颗；取值约 −0.1 到 1.0 nm；名义不确定度约 0.001 nm，只含像素噪声）。该源的 log g（GSP-Spec 1.63，GSP-Phot 1.69）在 ESP-CS 的范围之外，所以预计它的指数为空，(f) 预计只是走个形式（"not evaluable (no ESP-CS index for the source)"）；保留它是因为只花一行，而且若预期错了会有信息量。
- *该源的输入。* 取自冻结的 `nuv_record.json`（`source_inputs`，不重算）：DR3 位置、G 与 BP − RP，ϖ<sub>raw</sub> = 0.35268 mas（DR4 视差），ϖ<sub>s</sub> = 0.41389 mas（偏差改正后），σ<sub>ϖ</sub> = 0.00926 mas，M<sub>G,obs</sub> 与四个 M2 键；以及它的 `gspspec` 中的 GSP-Spec [M/H]。若该文件不是冻结的记录，T-096 读作"not evaluable (no frozen T-094 record)"，不发送任何查询。
- *数据（新查询，各发送一次，然后冻结在一个新文件中）。*
  1. GALEX：T-094 的 CfA ASU 请求（`II/335/galex_ais`，1.5 度，`-sort=_r`，`-out.max=100000`，至多 20 MB），加上四列：RAfdeg、DEfdeg、tile、img（共 17 列）。这是新网址，因此是一次新的下载，约 0.9 MB（T-094 的 13 列为 684,213 字节、6,947 行）。若 VizieR 回复错误行，就去掉这四列再发送一次（正是 T-094 的网址，`astrolab.fetch` 可能直接从缓存提供），覆盖改用下面的后备规则（fallback rule）。r.fov 是必需的（没有它的回复为"not evaluable"）。
  2. Gaia DR3 窗口：T-094 的计数与查询不变（相同的 ADQL，缓存可能直接提供；15,052 行，若重新获取约 1–2 MB）。这一次为比较巨星保存它的 mh_gspphot。
  3. Mamajek 表：T-094 的网址（55,680 字节；已缓存）。其版本行必须与 T-094 相同（"Version 2022.04.16"）；否则 (b) 的每个格子都是"not evaluable"（Mamajek 版本改变）。
  4. 该源的 `gaiadr3.astrophysical_parameters` 行：activityindex_espcs、activityindex_espcs_uncertainty、activityindex_espcs_input（一行，不到 1 kB）。
  5. 只有当该源的指数不为空时：在服务器端计算一个参考分布：`gaiadr3.astrophysical_parameters` JOIN `gaiadr3.gaia_source` 中 activityindex_espcs 不为空、teff_gspphot 在该源 GSP-Phot Teff ±250 K 之内、logg_gspphot 在该源 GSP-Phot log g ±0.5 之内（两者都来自第 2 项；第一闸：参考样本必须是与该源相似的巨星，因为 ESP-CS 只处理 log g 3.0–5.0，它很可能为空）、G 在 10.5 与 12.5 之间的星；先计数（`ctx.count`），再取 0.005 nm 一格的直方图（服务器端 GROUP BY，至多 2,000 行，几 kB）。直方图超过行数上限时为"not evaluable (reference too large)"，不使运行停止。
  合计约 1 MB 新数据（若缓存已不再保存 T-094 的回复，至多约 3 MB），在研究预算之内。XP 光谱不用：Ca II H 与 K 发射（393–397 nm）远比 BP 蓝端的 XP 分辨率窄，解读 330–400 nm 区域需要本项目已核实输入之外的模型光谱。
- *覆盖（取代 T-094 的规则；6q 第 1 点）。* 视场中心（field centre）：锥形查询各行的不同 (RAfdeg, DEfdeg)，四舍五入到 0.0001 度。R<sub>cut</sub>（第一闸，对个别异常行稳健）：锥形查询 r.fov 的第 99.9 百分位，若不超过 0.505 则取 0.50 度，否则若不超过 0.555 则取 0.55 度，否则取该百分位本身（GUVcat 的两个版本在 0.50 或 0.55 度截断）；连同 r.fov 的概况（行数、中位数、第 99 与第 99.9 百分位、最大值、超过 R<sub>cut</sub> 的行数）一起保存。一致性检查：在取值有限的行中，至少 99% 满足 |r.fov − 该行到自身视场中心的角距| ≤ 0.02 度（第一闸：视场中心是姿态解的指向，可能与探测器中心略有差别；差值的中位数与第 99 百分位也保存）；否则已知答案检查读作"not evaluable (field centres inconsistent with r.fov)"，(a) 与 (b) 为"not evaluable (coverage)"。边缘余量（第二闸）：m = max(0.02 度, 这些差值实测的第 99 百分位)；在 0.02 度的检查通过时，m 只可能略大于 0.02 度；予以保存。一颗 Gaia 星*已覆盖*，当它距至少一个视场中心不超过 R<sub>cut</sub> − m，并且位于分析半径以内至少 3 角分处（同 T-094）。后备规则（没有视场列时，无法测量差值，m = 0.02 度）：若在该星 3 角分之内有某个 GUVcat 行 j 满足 r.fov_j + sep_j ≤ R<sub>cut</sub> − m，则已覆盖（由三角不等式，该星距行 j 的视场中心不超过 R<sub>cut</sub> − m）。规则不取决于该星本身是否被探测到。匹配、干净与否、一一对应规则与未探测都沿用 T-094（3 角秒内最近的 GUVcat 行；干净 = Nafl 0 且 Nexf 为 0 或 1；共享匹配的星剔除；已覆盖而无匹配的星为未探测，NUV − G = +无穷）。每颗星也保存 T-094 规则下的覆盖（只作描述）。
- *已知答案检查（known-answer check；已登记，附通过判据；第一闸修订）。* KA 星：窗口中除该源外 BP − RP < 0.8 且 G < 14.5 的星（在冻结的 T-094 行中，它们已匹配的 NUV 至多 18.96，比 AIS 约 20.8 的深度亮约 1.8 星等；这个框是看到这些行之后选的，见上文），在新规则下已覆盖，且不共享匹配。读数（原文）："passed"，若至少有 20 颗且其中无匹配的不超过 max(1, floor(0.05 n)) 颗；否则"failed (k of n unmatched)"；"not evaluable (fewer than 20 stars)"。保存（只作描述）：新框在 T-094 覆盖下的同样计数，以及 T-094 的框（BP − RP < 1.0、G < 15）在两种覆盖下的计数（T-094 覆盖下预计如审稿人所得为 129 颗中 18 颗；新覆盖下受深度限制的红星仍无匹配）。除非检查读作"passed"，(a) 与 (b) 的每个汇总都是"not evaluable (coverage)"：(b) 的模板分位数与 (a) 的秩都用到未探测，一颗处于拼块空隙中的巨星"未探测"会改变该源的秩，所以覆盖不可靠时两者都不读。活动读数不依赖这项检查。
- *(a) 单颗巨星。* T-094 的 (a) 不变（轨迹巨星 |BP − RP − 1.592| ≤ 0.15 且 |M<sub>G,obs</sub> + 0.43| ≤ 1.0；p<sub>red</sub> 与 p<sub>det</sub>；读数"consistent with the single-giant locus"、"NUV excess relative to the single-giant locus"（两种方式都 p < 0.05）、"NUV deficit relative to the single-giant locus"（两种方式都 p > 0.95）；少于 10 颗巨星或没有探测："not evaluable"），只是改用新的覆盖。只作描述（6q 第 7 点）：比较巨星的 GSP-Phot [M/H]（有值的颗数、中位数、第 16 与第 84 百分位）与该源的值（GSP-Phot −0.47，GSP-Spec −0.17）并列，以及保留带标记探测时的 p。
- *(b) 内层双星。*
  - 成员（6q 第 4 点）：Mamajek 表中 Teff 5,000–10,000 K、Msun、M<sub>G</sub> 与 Bp-Rp 都有限的行，按 Teff 升序排列；一行只有在其 Msun 不小于此前保留的更冷各行的最大 Msun 时才保留（否则剔除并列出）；相同质量取平均；在保留的行上按 Msun 线性插值得到 M<sub>G</sub>(m) 与 (BP − RP)_0(m)；M<sub>G,faint</sub>(m) = 保留行中与 m 相差不超过 0.1 Msun 者的最大 M<sub>G</sub>。保留下来的序列对 Msun 与 Teff 都单调。
  - 消光：只用窗口变体（窗口星的 GSP-Phot 中位数，同 T-094）。去掉该源变体（6q 第 3 点：它的模板选择挑到本征更冷的星；正确的变体需要紫外消光系数，不在本项目已核实的输入之中）。该源自己的 A<sub>G</sub>（0.445）大于窗口的（0.280）；这会让双星更暗，即朝"not excluded"的方向起作用，作为局限报告。
  - 模板类别（矮星、演化）、各自的窗口与 M2 键：沿用 T-094。
  - 每个 M2 键与模板类别有四种预测，NUV_pair = G<sub>pair</sub> + 模板 NUV − G 的一个分位数，G<sub>pair</sub> = M<sub>G</sub> + A<sub>G</sub> + DM − 2.5 log10 2：
    - *中心，偏差改正（central, bias-corrected）*：M<sub>G</sub> = 模板窗口的 M<sub>G</sub>（矮星：M<sub>G</sub>(m)；演化：M<sub>G,faint</sub>(m) − 0.75），DM = 5 log10(100 / ϖ<sub>s</sub>)，模板的中位数；
    - *中心，原始视差（central, raw parallax）*：同上，DM = 5 log10(100 / ϖ<sub>raw</sub>)；
    - *保守，偏差改正（conservative, bias-corrected）*：M<sub>G</sub> = 双星成员的星等（矮星：M<sub>G,faint</sub>(m)；演化：M<sub>G,faint</sub>(m) − 0.75），DM = 5 log10(100 / (ϖ<sub>s</sub> − 2σ_ϖ))，模板的第 97.7 百分位；
    - *保守，原始视差（conservative, raw parallax）*：同上，DM = 5 log10(100 / (ϖ<sub>raw</sub> − 2σ_ϖ))（T-094 的选择，因为 ϖ<sub>raw</sub> < ϖ<sub>s</sub>）。
    对某一预测，若一个类别的模板少于 10 颗，或其分位数触及未探测，该类别为"not evaluable"（T-094 的规则）；否则若 NUV_pair < NUV_obs − 2 e_NUV 则排除（四种预测共用一个阈值 19.035）。
  - 每个 M2 键与预测的读数（T-094 的规则）：两个类别都排除则为"excluded at the registered threshold"；任一类别不排除则为"not excluded"；否则"not evaluable"。
  - 每种预测的汇总（明确规则；取代 T-094 的）：令 E 为读数不是"not evaluable"的键：每个键都被排除时为"excluded at every M2 key"；E 既非空也非全部键、且 E 中每个键都被排除时为"excluded at every evaluable M2 key (k of 4; not evaluable: <keys>)"；E 中有键未被排除时为"not excluded at some evaluable M2 key (<keys>)"；E 为空时为"not evaluable (no evaluable M2 key)"。在这些之前，按以下顺序检查：没有 e<sub>NUV</sub> 时为"not evaluable (no NUV error)"，然后已知答案检查未通过时为"not evaluable (coverage)"（(a) 不需要 e<sub>NUV</sub>，所以只要检查未通过，(a) 就是"not evaluable (coverage)"）。
  - 对偏差的依赖（中心与保守两组汇总各一个读数，原文）：两个汇总落在上面四类中的同一类时为"same with and without the DR4 parallax-bias correction"；否则为"depends on the DR4 parallax-bias correction"；任一不在这四类之中时为"not evaluable"。
  - 每个键、类别与预测保存：预测的 NUV、NUV_obs 减去它、DM、模板计数与分位数。
- *(f) 活动。* A = activityindex_espcs，s = 其不确定度（为空时取 0）；参考分布的 q50、q84 与 q97.7 取自直方图（格内线性插值；保存为 q50、q84 与 q97_7）。读数（原文）：A − 2s > q97.7 时为"active (Ca II IRT index above the 97.7th percentile of similar stars)"；A + 2s ≤ q84 时为"inactive (Ca II IRT index at or below the 84th percentile of similar stars)"；其余为"intermediate"；A 为空（或该源没有这一行）时为"not evaluable (no ESP-CS index for the source)"；"not evaluable (fewer than 100 reference stars)"；"not evaluable (reference too large)"；查询失败或回复无法读取时为"not evaluable (<error>)"。保存：A、s、输入标志、参考星数与百分位。注意：F 型伴星在 RVS 波段的光可能相对单颗巨星模板填充 Ca II 线心，所以"active"并不排除双星；它只是使双星不再是必需的解释。
- *组合读数（原文；T-096 的 (a) 与 (f)）。* (a)"excess"且 (f)"active"："the NUV excess has a chromospheric explanation (Ca II IRT active); it does not require an inner pair"；(a)"excess"且 (f)"inactive"："the NUV excess is not accompanied by Ca II IRT activity; an inner pair and metallicity remain"；(a)"excess"且 (f) 为 intermediate 或不可评估："the cause of the NUV excess is not determined by this test"；(a)"consistent"或"deficit"："no NUV excess to explain"；(a) 不可评估："not evaluable"。
- *失败与冻结。* 同 T-094：下载上限错误使运行停止；查询失败（网络、HTTP、超时）使记录为"not frozen (query failed: <which>)"，下次运行再查询（复用缓存）；回复到达但无法使用（后备请求上的 VizieR 错误行、没有表、缺列、未排序的截断回复、没有表头的矮星表）属于结果，予以冻结，需要它的读数为"not evaluable (<reason>)"。运行写出 `results/nuv2_record.json`（查询元数据、R<sub>cut</sub>、视场中心与一致性检查、该源的 GALEX 行、窗口消光、保留与剔除的 Mamajek 行及成员、活动行与参考直方图，以及读数用到的逐星行：巨星窗口、每个模板窗口与已知答案样本，含两种覆盖、匹配、一一对应标志与 [M/H]）并注明日期，只在整个运行成功后写出；无法读取的冻结文件使运行在写出任何东西之前停止。之后每次运行都读取它，不发送这些查询，并重算读数；`summary.json` 增加 `post_hoc_dr4.t096`。它在常规的 `python -m astrolab run 001` 路径中、T-094 之后运行（不需要临时开关）。修改冻结文件需要新的待办条目。
- *预期（现在写明；第一、二闸修订）。* 已知答案检查：不确定。只有在新覆盖下至少 20 颗框内星中至多剩 1 颗无匹配时才通过（新规则也可能加入 T-094 规则漏掉的星，n 也可能降到 20 以下，那时读作"not evaluable (fewer than 20 stars)"）。冻结的行中新框的 26 颗星有 3 颗在 T-094 覆盖下无匹配；其中两颗在 26 颗中 3 角分内 GUVcat 行数最少与第三少（11 与 18，中位数为 31），符合靠近拼块边缘的情形，第三颗为 30（旧框中预测比 NUV ≈ 19 亮的星也有相近的比例，48 颗中 4 颗）。若不通过，(a) 与 (b) 为"not evaluable (coverage)"：那时 T-096 无法区分拼块空隙与未探测，T-094 冻结的读数保持原样，这条线照样停止。若通过：(a) 仍为"NUV excess relative to the single-giant locus"（该源比每颗探测到的巨星都蓝；剔除空隙中的星只去掉未探测，而未探测从不排在更蓝的位置）。(b)：可评估的格子增多；两个中心汇总都为"excluded at every M2 key"或"... every evaluable M2 key"（1.46 Msun 的中心预测用 ϖ<sub>s</sub> 时比观测亮 0.76 星等，用 ϖ<sub>raw</sub> 时约亮 0.41 星等）；保守预测在偏差改正下被排除（flame_x0.7 约差 0.05 星等，更重的键差得更多），不改正时为"not excluded at some evaluable M2 key (flame_x0.7)"；因此保守的偏差读数为"depends on the DR4 parallax-bias correction"，中心的为"same with and without the DR4 parallax-bias correction"。保守、偏差改正下约 0.05 星等的排除余量远小于该源与窗口的 A<sub>G</sub> 之差（0.445 − 0.280 ≈ 0.16 星等，在 NUV 中更大），所以这样的"excluded"既取决于偏差，也取决于消光的选择（窗口中位数）。(f)"not evaluable (no ESP-CS index for the source)"；组合读数"the cause of the NUV excess is not determined by this test"。
- *范围与局限。* 同 T-094（只检验等质量的主序双星；假设 ±25% 视差窗口中的场星与该源有相同消光；假设模板与可能的双星有相同的金属丰度与年龄；未探测通过秩与分位数处理）。已覆盖的星仍可能落在其图像的掩蔽区域；已知答案检查只对亮蓝星测量这一点。双星用的是窗口消光，而该源自己的 A<sub>G</sub> 约大 0.16 星等：任何余量小于此的偏差改正排除都依赖消光。排除双星只排除这一种替代解释，不能确立致密天体；"not excluded"也不是双星的证据；无论哪种结果都不作黑洞声明。
- 输出：`summary.json` `post_hoc_dr4.t096`；`results/nuv2_record.json`。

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
| 事后 T-085 参考样本（2026-12-03） | DR4 `nss_two_body_orbit` JOIN `gaia_source`（异步） | f / sin³ i < 0.02 M☉ 的 AstroSpectroSB1 巨星，`MOD(source_id, 11) = 0`（第 2 节 T-085） | 已计数：2,738 行（不取子样本 29,315 行），约 3 MB |
| 事后 T-088 公开星表记录（2026-12-03；已由 T-089 取代：表名有误且 CDS 不可用） | 按编号查 `gaiadr3.gaia_source`；VizieR `II/335/gr6x7`（GALEX）5 角秒锥形查询；SIMBAD 按标识符（查不到时 5 角秒锥形查询） | 仅 5296919570584886016（第 2 节 T-088） | 3–4 次单行查询，约 10 kB |
| 事后 T-089 重试（2026-12-03） | CfA 镜像：VizieR ASU `II/335/galex_ais`（GALEX GUVcat_AIS GR6+7）5 角秒锥形查询；SIMBAD sim-tap（`simbad.cfa.harvard.edu`），T-088 的两条查询；之后冻结在 `results/catalogue_record.json` | 仅 5296919570584886016（第 2 节 T-089） | 2–3 次单行请求，约 10 kB，一次 |
| 事后 T-094 近紫外检验（2026-12-04） | CfA VizieR ASU `II/335/galex_ais` 1.5 度锥形查询（13 列，含标记与曝光时间）；Gaia DR3 `gaia_source` 1.5 度视差窗口（G < 17，先计数）与 6 角秒邻星锥形查询；该源的 `astrophysical_parameters` 行；Mamajek 矮星表（已读版本 2022.04.16）；之后冻结在 `results/nuv_record.json` | 5296919570584886016 周围的天区（第 2 节 T-094） | GALEX 约 20,000–45,000 行，3–6 MB（上限 100,000 行、20 MB）；Gaia 2,000–15,000 行（超过 50,000 则停止），2 MB 以下；其余不到 0.1 MB；一次 |
| 事后 T-096 近紫外重导出与活动检查（2026-12-04） | CfA VizieR ASU `II/335/galex_ais` 1.5 度锥形查询，加视场列 RAfdeg、DEfdeg、tile、img（17 列）；T-094 的 Gaia DR3 窗口与 Mamajek 表（相同的请求；可能来自缓存）；该源的 ESP-CS 活动指数（`astrophysical_parameters`）；只有该源有指数时，才在服务器端取相似星指数的直方图（先计数）；之后冻结在 `results/nuv2_record.json` | 5296919570584886016 周围的天区（第 2 节 T-096） | GALEX 6,947 行，约 0.9 MB（上限 100,000 行、20 MB）；活动 1 行，不到 1 kB；直方图至多 2,000 行，几 kB；新数据约 1 MB，若 T-094 的 Gaia 与 Mamajek 回复已不在缓存中，至多约 3 MB；一次 |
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
- f_M = (a0 / parallax)^3 / P<sub>yr</sub>^2 假定伴星是暗的（光心（photocentre）=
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
没有传播不确定度（光度取 2 L 时比例降到 0.977，3 L 时 0.69，审稿人；指 FLAME 的 M1：对 0.7 × FLAME，(iii) 约在 1.14 L 时不通过，审稿，5l）；rho 依赖视差偏差改正（用原始视差为 1.13）。2.9-3.7 Msun 的伴星落在质量间隙，低于
DR4 休眠黑洞论文 5 Msun 的门槛（该源不在这篇论文中）。不作任何黑洞或发现的声明。审稿人还发现，DR4 AstroSpectroSB1 中 K 与倾角、K 与视差的相关有一种若 K
只来自视向速度就不应出现的规律：要么模型中 K 与天体测量绑定，要么假定的 K 附近的参数顺序有误；在把任何 rho 区间当作已校准之前要核实（T-083）。用注入来
校准 (iii) 与上述核实登记为 T-083；高分辨率光谱（第二套谱线）能一锤定音，但超出本项目范围。

### 5h. T-082 规则的事后注入校准（2026-12-03，T-083）

按第 2 节（T-083）的计划；`summary.json` 的 `post_hoc_dr4.t083`。预注册的 DR4 判定与其他事后读数都不变。

*(A)、(C)。* DR4 AstroSpectroSB1 解的列顺序与数据模型的 `bit_index` 表一致，所以 6i 中 K 的相关不是顺序错误。它们怎样产生只是推断：式 11.110 用天体测量量写出模型中的 K，但这样得到的 K 应与视差负相关，而缓存的 42 行全部为正，这个符号仍未解释。DR4 已知问题列表不适用。

*(B) 5296919570584886016*（规则唯一判为相容的源；M1 1.54 M☉（FLAME），M2 3.34 M☉，lum_flame 126 L☉），每种配置 200 个模拟，下表为模拟的比例：

| 配置 | 真实 beta | 与暗伴星相容 | rho 与 1 相容 | 排除内层双星 |
|---|---|---|---|---|
| 暗 | 0 | 0.94 | 0.94 | 0.995 |
| 等质量双星（2 × 1.67 M☉） | 0.110 | 0.005 | 0.655 | 0.005 |
| 双星光度 ×0.5 | 0.058 | 0.11 | 0.885 | 0.12 |
| 双星光度 ×1.5 | 0.156 | 0 | 0.385 | 0 |
| 双星光度 ×2 | 0.197 | 0 | 0.11 | 0 |
| 三星（3 × 1.11 M☉） | 0.035 | 0.49 | 0.91 | 0.555 |
| 中子星 + 1.94 M☉ 恒星 | 0.101 | 0 | 0.685 | 0 |

每种配置的所有模拟都满足 M2 > M1；没有不可评估的模拟。运行前固定的读数：功效"对这个源，规则对暗伴星有功效"（0.94）；光度模型敏感度"亮度为 L = M^4 一半的双星多数不会被判为相容"（0.11）。
处在边界或边界以上的双星通过比例为 0.005、0、0，在名义 2.3% 以内（实现检查）。与运行前写明的预期相比：暗配置高、等质量双星约 0.02（0.005）、×1.5 与 ×2 低、三星相当可观（0.49）、
中子星加主序星低（0），都与预期一致；"×0.5 高"的预期错了（0.11）：只有伴星光度远低于边界时规则才判为相容，它对 beta 的分辨约为 0.04–0.05（审稿）。

*解读（结合审稿 6j；事后）。* 规则能把暗伴星与它所针对的等质量双星区分开，但这对双星（两颗 1.67 M☉ 的星，比 1.54 M☉ 的巨星还重）和中子星情形（一颗 1.94 M☉ 的星）
对与巨星同龄的主序伴星本来就不太可能。每个成员都低于 M1 的合理发光组合，即三颗 1.11 M☉ 的星，有 49% 的模拟被判为相容：规则不能把暗伴星与它区分开。
模拟以一个从 33 个中选出的源的观测值为中心（赢家诅咒（winner's curse）：功效与低比例都偏乐观；按每源名义 2.3%，33 个边界双星中至少一个通过的概率约为一半，审稿），
系统项（rho 的偏移、超出 0.007 mas 下限的偏差改正误差、lum_flame）没有注入。所以 5296919570584886016 仍然只是 5g 那种狭义的"按规则与暗伴星相容"，
规则不能排除内层三星，不作黑洞或发现声明。后续：受恒星演化限制、真值从后验抽取的发光零假设（luminous null），覆盖全部 33 个 AstroSpectroSB1 幸存候选（T-084）。

### 5i. 事后的全样本发光零假设（2026-12-03，T-084）

按第 2 节（T-084）的计划；`summary.json` 的 `post_hoc_dr4.t084`。预注册的 DR4 判定与其他事后读数都不变（已核对：除 `t084` 及其参数外，summary 完全相同）。
33 个幸存候选，每种模型、每个 sigma_sys 各 200 个模拟，没有不可评估的模拟。

| 模型 | sigma_sys（mas） | lambda | P(N >= 1)（二项误差范围，binomial band） | 5296919570584886016 的 p<sub>s</sub> |
|---|---|---|---|---|
| luminous_max | 0 | 0.025 | 0.025（0.000-0.049） | 0.005 |
| luminous_max | 0.02 | 0.125 | 0.118（0.046-0.186） | 0.02 |
| luminous_equal | 0 | 0.28 | 0.259（0.196-0.318） | 0.175 |
| luminous_equal | 0.02 | 0.46 | 0.391（0.293-0.477） | 0.23 |
| 暗 | 0 | 2.83 | 0.981 | 0.69 |
| 暗 | 0.02 | 2.70 | 0.969 | 0.62 |

运行前固定的解读（luminous_equal，sigma_sys 0.02 mas）：**"在全部幸存候选上，规则不能排除同龄、等质量拆分的发光伴星"**（P(N >= 1) = 0.39），与预期一致。与其他预期相比：
5296919570584886016 在 luminous_equal 下的 p<sub>s</sub>（0.175–0.23）符合预期；该源在 luminous_max 下的 p<sub>s</sub> 在两个 sigma_sys 下都不符合预期（0 时 0.005，0.02 mas 时 0.02，都没有低于 0.005）；luminous_max 的 P(N >= 1) 在 0 时符合（0.025），
在 0.02 mas 时不成立（0.118，没有低于 0.05；11 个源非零）；而且计划中"按规则的构造" luminous_max 会低于 0.05 的论证是错的：条件 (iii) 只把每个源限制在约 2.3%，而不是 33 个源的并集（最高约 0.53），
也不涉及 sigma_sys，后者在规则的误差模型之外（审稿）。

*解读（结合审稿 6k；事后）。* 在"每个幸存候选都有一个同龄的、等质量主序三星或双星"的零假设下，规则把至少一个幸存候选判为相容的概率为 0.26–0.39，所以观测到的 1 个并不罕见；
在暗模型下预期约 2.7 个。观测到的 1 个在两个方向上都没有判别力（sigma_sys 0.02 时泊松二项（Poisson-binomial）P(N = 1)：全暗 0.15，全 luminous_equal 0.33，审稿）。
零假设主要取决于一个源（5296919570584886016 占 lambda 的一半到八分之五；规则有功效（暗 p<sub>s</sub> > 0.25）的只有 33 个中的 4 个），也取决于假定的 sigma_sys：从 0 到 0.02 mas，luminous_max 的 P(N >= 1) 增大约五倍。
二项误差范围忽略了 p<sub>s</sub> = 0 的 19–28 个源（取它们的 95% 上限，P(N >= 1) 会达到 0.36–0.54，审稿）。真值从以被选数据为中心的后验抽取，所以这个仍在的源的暗功效从 0.94（T-083，以观测值为中心）降到 0.62–0.69。
不作黑洞或发现声明。后续：在伴星光可忽略（rho 应为 1）的 DR4 AstroSpectroSB1 巨星上测量规则的误差模型，再以测得的偏移与散布（共模（common-mode）与独立）、配对的模型重跑（T-085）。

### 5j. 事后实测的误差模型与全样本重跑（2026-12-03，T-085）

按第 2 节（T-085）的计划；`summary.json` 的 `post_hoc_dr4.t085`。预注册的 DR4 判定与其他事后读数都不变（已核对：除 `t085` 及其参数外，summary 完全相同）。

*误差模型*（2,738 行参考样本，全部可评估；拟合时剔除 0.07%）：rho − 1 中位数 +0.017；s = −0.0066（95% 区间 −0.0107 至 −0.0024）；delta = +0.0078 mas（0.0049 至 0.0108）；
s<sub>z</sub> = 0.78（0.74 至 0.81）。按 a0 信噪比三分位的 rho − 1 中位数：+0.036、+0.018、+0.009。读数 1：**"规则的误差模型不充分（共同的视差误差 delta）"**
（delta 超过 0.005 mas 的容差；s 只是凭其点值落在容差内才通过；s<sub>z</sub> 通过）。

*数据*（读数 2）：**"在测得的误差模型下，5296919570584886016 仍与暗伴星相容"**；无论用星表光度还是换算到改正后距离的光度，它都是 33 个幸存候选中唯一相容的。

*全样本*（读数 3，luminous_equal，星表光度）：共模 P(N >= 1) = 0.32（各源乘积 0.31；p<sub>s</sub> = 0 取上限时 0.51）：**"在全部幸存候选上，规则不能排除同龄、等质量拆分的发光伴星"**。
不设门槛的报告：luminous_max 0.09（换算光度时 0.03）；暗模型平均个数 3.5（换算光度时 4.5），观测为 1；5296919570584886016 的 p<sub>s</sub> 为 0.175（luminous_equal）、0.025（luminous_max）、0.775（暗）。

*与运行前写明的预期相比：* 该源仍相容与全样本读数符合预期；其余都不符合：s 为 −0.7%，不是几个百分点；模型不通过的是 delta 而不是 s；在约 1 mas 处合并的改正并没有提高数据的 rho
（s 使它升高约 0.7%，delta 使它降低约 0.8%；为算术估计，未存入结果）；参考样本的 rho 高于 1，与幸存候选的中位数 0.946 方向相反。

*解读（结合审稿 6l；事后）。* 参考样本没有重现幸存候选偏低的 rho，所以那个偏移不能用在这个参考样本上测得的规则定标误差来解释：它指向伴星的光，或幸存候选特有的效应。审稿人认为测得的 delta 是参考样本的选择效应，
而不是视差误差（待 T-086 检验）：rho − 1 随 K 的信噪比下降（低于 8、8–15、高于 15 时分别为 +0.075、+0.046、+0.006，审稿），越靠近 f 截断越低（所提的机制未经证实）；在 K 信噪比 > 15 的 1,186 行（幸存候选所处的区间）上，
拟合给出 s = −0.0027、delta = +0.0022 mas、s<sub>z</sub> = 0.82，读数会是"充分"（审稿）。s<sub>z</sub> < 1 取决于 DR4 星表的相关系数（把它们设为零时为 0.95，审稿）；T-083 已按数据模型核对了其顺序，
但视差与 K 的正相关仍未解释；s<sub>z</sub> 小于 1 会缩小幸存候选的误差，很可能使规则更果断（暗模型平均个数 3.5–4.5，T-084 为 2.7–2.8，而 T-084 还用了独立的 0.02 mas 视差误差），所以这里的全样本数字很可能偏乐观。
5296919570584886016 的状态不依赖 s<sub>z</sub>（在 T-082 的抽样中，它的内层双星在 99.8–100% 的抽样里被排除）。共模项只用了 delta 的自助误差（0.0016 mas），而不是随位置变化的零点散布，
所以 6k 第 2 条关于假阳性成簇的担忧仍未检验。不作黑洞或发现声明。后续：在幸存候选所处的区间测量误差模型，分别含与不含相关系数，另加单个源的零点项，并用它以及 s<sub>z</sub> = 1 重跑读数 2 与 3（T-086）。

### 5k. 幸存候选所在区间的事后误差模型与重跑（2026-12-03，T-086）

按第 2 节（T-086）的计划；`summary.json` 的 `post_hoc_dr4.t086`。预注册的 DR4 判定与其他事后读数都不变（已核对：除 `t086` 及其参数外，summary 完全相同）。

*匹配行：* 2,738 行中 308 行，取第 16 百分位（K 信噪比 >= 18.6，a0 信噪比 >= 40.7）。含相关系数的误差模型：s = −0.0100（95% 区间 −0.0171 至 −0.0028），delta = +0.0178 mas（0.0070 至 0.0298），s<sub>z</sub> = 0.80；
不含相关系数：s = −0.0097，delta = +0.0177 mas，s<sub>z</sub> = 0.98；全部行不含相关系数：s = −0.0059，delta = +0.0074 mas，s<sub>z</sub> = 0.95。读数 1：**"规则的误差模型不充分（共同的视差误差 delta）"**
（s 只凭其点值通过 0.01 的容差，|s| = 0.00999；其区间不含 0）。

*数据*（读数 2，主模型）：**"在匹配的误差模型下，5296919570584886016 不再与暗伴星相容"**；33 个幸存候选中相容的为 0，不加单个源零点项（sigma_ps = 0）时也是如此。

*全样本*（读数 3，luminous_equal，主模型）：共模 P(N >= 1) = 0.16（乘积 0.17，p<sub>s</sub> = 0 取上限时 0.42）：**"在全部幸存候选上，规则不能排除同龄、等质量拆分的发光伴星"**。
不设门槛：luminous_max 0.045（sigma_ps = 0 时 0.03）；暗模型平均个数 2.09（2.63）；5296919570584886016 的 p<sub>s</sub> 为 0.105（luminous_equal）、0.005（luminous_max）、0.61（暗）。
全样本仍与 T-082 观测到的 1 个比较，而同一模型在数据上给出 0 个（`n_observed_t086_data`）；在暗模型下 P(N >= 1) = 0.91，所以 0 个大约是 9% 的结果（审稿）。

*与运行前写明的预期相比：* 不含相关系数时 s<sub>z</sub> 接近 1（0.98）与全样本读数符合预期；读数 1（预期"充分"）、该源仍相容、暗模型平均个数回到 2.7 附近（含 sigma_ps 时 2.09，不含时 2.63）都不符合。

*解读（结合审稿 6m；事后）。* 读数 2 的变化并不稳健。只有条件 (iii) 不通过，且只在 M1 = 0.7 × FLAME（1.08 M☉）时：其内层双星排除比例从 0.998（T-082）降到不含 sigma_ps 时的 0.914、含时的 0.822，
门槛为 0.977；条件 (i) 与 (ii) 在所有变体中都成立（审稿）。只有平移（s、delta）时为 0.931，只有 sigma_ps 时为 0.940，只有 s 时为 0.999（审稿）。匹配行只在信噪比上匹配，视差上不匹配
（中位数 1.47 mas，低于 0.6 mas 的只有 5 行；该源为 0.414 mas），所以 delta / 视差 是外推（extrapolation）到该源的；视差 0.3–0.6 mas、K 信噪比 >= 18.6 的参考行给出 rho − 1 = −0.0002 ± 0.0069（151 行），
与匹配模型在那里预测的 +0.028 相差约 4 sigma，而且只有加上 a0 信噪比截断时偏移才出现，这与 f 截断和 a0 信噪比截断共同造成的选择效应（selection effect）一致（审稿，机制未经证实）。s 与 delta 简并（degeneracy）
（自助相关 −0.88；加入 delta 使 chi² 降低 7.2），而且 delta 的符号与 DR3 中对亮星报告的过度改正相反（审稿，未核实）。稳健的是：对 0.7 × FLAME 的 M1，条件 (iii) 处在 97.7% 的边缘，
rho 有 1–3% 的移动或视差多约 0.01 mas 的散布就能决定结果。因此 5296919570584886016 的状态仍未定：在 T-082–T-085 下"按规则与暗伴星相容"，在匹配模型下不相容，而匹配模型很可能有偏。
不作黑洞或发现声明。后续：在幸存候选的视差窗口内直接测量偏移，并模拟参考样本的选择以检验所提出的机制，重跑前先预注册（T-087）。

### 5l. 幸存候选视差窗口内的事后规则偏移与选择模拟（2026-12-03，T-087）

按第 2 节（T-087）的计划；`summary.json` 的 `post_hoc_dr4.t087`。预注册的 DR4 判定与其他事后读数都不变（已核对：除 `t087` 及其参数外，summary 完全相同）。

*窗口偏移*（截断 K 信噪比 >= 18.62，取 T-086 的值；33 个窗口都可评估，32 个在 ±30% 处，一个（5595854104759609728）在 ±50% 处）：中位数 +0.0008，范围 −0.0048 至 +0.0083。5296919570584886016：o = +0.0003 ± 0.0078（119 行，伯奇比 0.83，中位数 +0.0036）。

*数据*（读数 1）：**"用其视差窗口偏移，5296919570584886016 仍与暗伴星相容"**；它是唯一相容的幸存候选，在 o ± 其标准误差时也是如此。

*选择模拟*（读数 2）：加 a0 信噪比截断时，20 次实现的 delta 中位数为 +0.0036 mas，20 次中 14 次为正（在 0.414 mas 处预测的 rho 超出量为 +0.007，T-086 为 +0.033）；
不加截断时为 −0.0015 mas，6 次为正：**"T-086 匹配的 delta 不能由参考样本的选择重现"**。

*与运行前写明的预期相比：* 窗口偏移接近 0、该源仍相容，符合预期；不加 a0 截断的模拟不能重现，符合；加 a0 截断的模拟能重现，不符合（只重现了 T-086 超出量的约五分之一）。

*解读（结合审稿 6n；事后）。* 选择会产生一个小的正 delta，而 T-086 的 +0.0178 处在模拟实现的约第 95 百分位（20 次中 1 次高于它），所以最简单的解释是这个小偏差加上约 2 sigma 的涨落（审稿）；
星表误差被低估或 s 与 delta 的简并也可能有贡献。窗口偏移对这个源是公平的、甚至偏保守的定标（其 K 信噪比 19.4 与 sigma_rho 约 0.10 都与窗口匹配；参考样本中 rho 随 K 信噪比的陡峭趋势很可能是 f 截断的人为结果（据审稿人的模拟），
该幸存候选不受这一人为效应影响）。从 T-082 到 T-087，5296919570584886016 除了在 T-086 外推的模型下以外都按规则与暗伴星相容；最接近不通过的始终是 M1 = 0.7 × FLAME 时的条件 (iii)（比例 0.995–0.998，门槛 0.97725，审稿）。
它会在以下情况下不通过：rho 偏移 +0.017（距窗口值约 2 个标准误差；稳健）、平均视差移动 +0.0073 mas、单个源的视差额外散布 0.0095 mas（在文献讨论的 0.01–0.015 mas 范围内，未核实；脆弱）、
或巨星光度为 lum_flame 的 1.14 倍（+0.055 dex；脆弱；若 lum_flame 用的是未改正视差则约为 1.56 倍，未核实）（均为审稿，种子 42）。5g 与 6i 引用的光度敏感度（2 L 时 0.977）不适用于这个 M1，低估了其脆弱性。
所以它的状态是"按规则勉强与暗伴星相容"，而且规则不能把它与内层三星区分开（T-083）。在 Gaia 轨道星表上继续定标解决不了这个问题（它约束不了 0.01 mas 水平的单个源视差项、光度或三星这一替代解释，审稿）；
决定性的检验是光谱（发光伴星的谱线），超出本项目范围。不作黑洞或发现声明。力所能及的后续：保存条件 (iii) 的余量（margin）与翻转阈值（flip threshold），并用单行查询检查该源在公开测光中的紫外与能谱分布（T-088）。

### 5m. 5296919570584886016 的事后余量与公开星表记录（2026-12-03，T-088）

按第 2 节（T-088）的计划；`summary.json` 的 `post_hoc_dr4.t088`。预注册的 DR4 判定与其他事后读数都不变（已核对）。

*余量*（读数 1）。M1 = FLAME、FLAME-spec、0.7 × FLAME、1.3 × FLAME 时条件 (iii) 的比例：原样运行为 1.0、1.0、0.998、1.0；用 T-087 的 o 时相同；0.7 × FLAME 在 o ∓ 其标准误差时为 0.999 与 0.99325（门槛 0.97725）。
规则原样运行时的翻转阈值（种子 42）：rho 偏移 0.0175（离 0 有 2.23 个 T-087 标准误差）、平均视差移动 +0.0075 mas（按保存值为 0.81 个含下限的视差误差；审稿人指出，衡量这一零点移动的合适尺度是偏差改正，它是后者的 12%）、额外视差散布 0.0097 mas（1.05 个视差误差）、
巨星光度 × 1.1375（0.056 dex，T-084 假定 0.1 dex）。这四个阈值都由 0.7 × FLAME 的 M1（1.08 M☉）决定，它是唯一接近边缘的 M1：审稿人算得，用 FLAME 的 M1 时 rho 偏移在区间内不翻转，
其余为 0.047 mas、0.034 mas 与 × 2.0；用 FLAME-spec 时只有 × 2.86；用 1.3 × FLAME 时区间内都不翻转（审稿）。预期（各阈值接近审稿人在 T-087 的估计）成立。

*星表记录*（读数 2 与 3）：两者都是 **"不可评估"**：2026-12-03 VizieR 查询超时，SIMBAD 返回 HTTP 404 页面（"Page unavailable — CDS"）；DR3 位置已记录（银纬约 −10.9 度）。
本仓库此前没有任何研究完成过 VizieR 或 SIMBAD 查询，所以不能排除端点（endpoint）问题（审稿）。"不可评估"是紫外读数的登记结果，但不是 SIMBAD 读数的登记结果。GALEX 与 SIMBAD 的预期无法检验。
T-088 在运行之前已把内层三星问题划出范围，它仍未得到处理。

*解读（结合审稿 6o；事后）。* 公允的概括：按 T-082 规则，5296919570584886016 的最窄余量出现在所试的最低 M1（0.7 × FLAME）下的条件 (iii)，全部四个翻转阈值也由这个 M1 决定；在那里，巨星光度高 0.056 dex、
平均视差移动 +0.0075 mas（若光度随距离一起换算则为 +0.010 mas；是所用 −0.061 mas 偏差改正的 12%，所以这一判定要求 DR4 暂定偏差准确到约 7.5 µas）、额外散布 0.010 mas、或 rho 偏移 +0.018，
都会使它翻转；用名义的 FLAME M1 时，只有平均移动 0.047 mas、散布 0.034 mas 或光度约高一倍时才翻转（审稿）。阈值随蒙特卡罗种子的变化约为 10–12%，种子 42 下 0.7 × FLAME 的基准比例（0.998）比各种子的平均（0.9962）高约 1.5 sigma（审稿）。
规则不检验内层三星这一替代解释，所以不能得出致密天体或黑洞的结论。对该源的这条事后工作线到此为止：一切决定性的检验都需要高分辨率光谱或带模型的紫外测光，超出本项目范围。
登记一次星表记录的重试（T-089）：先探测端点，再取记录，然后冻结这些查询，使以后的运行不会改变它。

### 5n. 公开星表记录的重试与冻结（2026-12-04，T-089）

第 2 节的计划（T-089）；`results/catalogue_record.json`（2026-12-04 冻结）与 `summary.json` `post_hoc_dr4.t089`。运行一次（`python -m astrolab run 001`，551 秒）；两个星表查询各向 CfA 镜像发送一次（约 2.6 kB）；其他结果文件除行尾与运行记录外不变，T-088 的记录按已提交的内容复制（"not evaluable"）。

*GALEX*（读数 2）：**"GALEX has an NUV detection within 5 arcsec (separation recorded)"**：一行 GUVcat_AIS，距 Gaia 位置 0.24 角秒，NUV = 19.22 ± 0.09（AB），没有 FUV 星等。*SIMBAD*（读数 3，按编号 `Gaia DR3 5296919570584886016`）：**"SIMBAD lists the source without a spectral type"**：主编号 UCAC2 3641786，天体类型 SB*（分光双星），5 篇参考文献。SIMBAD 的预期成立；GALEX 的预期（"不确定"）现在由一次探测作答。

*解读（结合审稿，6p；事后）。*
- 这一距离与巨星本身一致：它的自行（约 7 mas/年）在 GALEX 观测历元与 2016.0 之间至多移动约 0.09 角秒，远小于 GALEX 的天体测量离散。5 角秒点扩散函数（PSF）内的 Gaia 邻星是否混入没有检查，GALEX 的标记与曝光时间也没有保存；缺少 FUV 可能只是没有 FUV 曝光，所以不带信息。
- 主编号为 UCAC2 的 SB* 最可能来自 SIMBAD 收录的 Gaia DR3 轨道本身；审稿人读 SIMBAD 页面时看到参考文献都是星表条目（Gaia、RAVE DR6 与天体测量星表），不是对这个天体的研究（未核实：运行只保存了参考文献的数目）。所以不把 SB* 当作对轨道的独立确认。
- 按登记，这里不对内层三星作推断。仅作记录：审稿人凭记忆中的 GALEX 颜色–温度网格作的量级估计（未核实）认为，单独一颗经红化的 K 巨星为 NUV ≈ 19.1–19.7（约 ±1 星等），2 × 1.5–1.7 Msun 的主序内层双星比观测亮 1–2.4 星等，2 × 1.1 Msun 的双星在不确定度之内。NUV 能否约束内层双星，留给使用核实输入的新预注册（该星的光谱参数，如果 RAVE DR6 等巡天有；尘埃图；紫外颜色定标），登记为 T-094。冻结的记录保持不变。

### 5o. 内层双星替代解释的事后近紫外检验（2026-12-04，T-094）

第 2 节的计划（T-094）；`results/nuv_record.json`（2026-12-04 冻结）与 `summary.json` `post_hoc_dr4.t094`。运行一次（`python -m astrolab run 001`，570.6 秒，提交 664c84b）；五个查询各发送一次。GALEX（CfA VizieR `II/335/galex_ais`，1.5 度）：6,947 行，684,213 字节，没有截断，13 列齐全。计划预估 20,000–45,000 行：这一天区的 GALEX AIS 覆盖稀疏。Gaia DR3 窗口：计数 15,051 行（连同该源返回 15,052 行）；6 角秒邻星锥形查询：0 行；GSP-Spec：1 行；Mamajek 表：55,680 字节，"Version 2022.04.16"。窗口消光中位数（14,237 颗星）：A<sub>G</sub> 0.280，E(BP − RP) 0.152；该源自己的：0.445、0.235。此前的事后读数不变，其他结果文件除运行记录外也不变：`run_info.json` 与 `provenance.json` 有改动；`provenance.json` 增加了 T-094 的查询条目，去掉了 T-089 的 GALEX 与 SIMBAD 查询条目，因为现在读取冻结的 `catalogue_record.json` 而不再查询（该文件自带端点、行数与回复行，不含请求网址）。`catalogue_record.json` 没有改动。

*读数（按登记，机械执行）。*
- (a) **"NUV excess relative to the single-giant locus"**：该源的 NUV − G 为 7.73；n = 20 颗比较巨星（已覆盖；17 颗未探测、3 颗干净探测），p = 0，p<sub>det</sub> = 0。三颗探测的 NUV − G 为 9.07、9.57 与 9.96（取自冻结的逐星行），所以该源至少蓝 1.3 星等；20 颗中 17 颗未探测，轨迹的中位数与百分位没有定义（存为 null）。两颗共用同一 GUVcat 匹配的巨星（NUV − G 8.1 与 8.6）与一颗带标记的探测按登记剔除。
- (b) 按 M2 键与消光变体：*window*：flame 为"not evaluable"（矮星：2 个模板；演化：模板百分位是未探测），flame_spec 为"not evaluable"（1 与 9 个模板），**flame_x0.7 为"not excluded"**，flame_x1.3 为"not evaluable"（0 与 1 个模板）；*source*：四个都是"not evaluable"（模板少于 10 个，或百分位是未探测）。在唯一可评估的格子（window、flame_x0.7，每个成员 m = 1.46 Msun）中，矮星模板（12 个，没有未探测）给出的暗端双星 NUV 为 19.35，阈值为 19.03（NUV_obs − 2 e<sub>NUV</sub>），所以不排除；它的中心预测为 18.46，比观测的 19.22 亮 0.76 星等；演化模板为"not evaluable"（百分位是未探测）。汇总：**"not evaluable"**（登记的规则：任何一个不可评估的 window 格子都使汇总为"not evaluable"；见 6q 第 2 点）。
- (c) **"no other Gaia DR3 source within 6 arcsec"**。
- (d) **"the source's GALEX row is flagged (values recorded)"**：Nafl = 1（Nexf 0，Fafl 0），NUV 19.218 ± 0.092，角距 0.24 角秒，r.fov 0.46 度，E(B-V) 0.20，没有 FUV 星等而 FUVexp = NUVexp = 189 秒：FUV 波段有曝光，所以缺少 FUV 是未探测，不是缺少曝光（5n 留下的问题）。
- (e) GSP-Spec Teff 4366 K、log g 1.63、[M/H] −0.17（GSP-Phot 4340 K、1.69、−0.47）；只报告。

*与预期（运行前写明）对比。* (c) 成立。(a) 不成立（预期"consistent"，读数"excess"）；(b) 不成立（预期处处排除、双星亮 1–2.4 星等；读数"not evaluable"，唯一可评估的格子"not excluded"，其中心预测亮 0.76 星等）；(d) 不成立（预期干净、没有或只有很短的 FUV 曝光；读数为带标记，FUV 曝光 189 秒）。

*解读（结合审稿，6q；事后，2026-12-04）。*
- 覆盖规则把 GALEX 拼块之间的空隙（tile gaps）算作未探测（6q 第 1 点，已核实：129 颗已覆盖、BP − RP < 1.0 且 G < 15 的星本应远亮于 AIS 深度，其中 18 颗没有匹配）。所以 (b) 中多数"模板百分位是未探测"的判定（8 个格子中的 5 个）以及 (a) 的 17 颗巨星未探测中大概 2–3 颗是覆盖的假象。冻结的读数保持计算结果不变。
- (a) 的超出在幅度上很大（该源比每颗探测到的轨迹巨星至少蓝 1.3 星等，而后者的 NUV 21.3–21.8 超出约 20.8 的 AIS 深度，因而偏亮），但在概率上很弱：该源在 21 颗中排第一（约 0.048），p<sub>det</sub> 只依赖 3 颗探测。GALEX 伪影标记在这一天区很常见（234 个已覆盖匹配中 96 个 Nafl ≠ 0：Nafl = 1 的 30 个、Nafl = 17 的 51 个、其他值 15 个），带标记的星的 NUV − G 看起来与干净的一样，但带标记的比较星被剔除而该源保留。不利于超出的：该源较大的 A<sub>G</sub>（0.445，窗口为 0.28）。有利于超出的：该源较低的金属丰度（[M/H] −0.17 / −0.47；比较巨星的 [M/H] 没有保存）。
- 这一超出的大小与假设的双星相当：减去一颗 NUV ≳ 21 的巨星后剩下约 19.3–19.5，接近暗端双星预测 19.35。这一吻合只对最轻键双星（2 × 1.46 Msun）的暗端预测成立；它的中心预测（18.46）与更重的键都会给出过多的 NUV。竞争解释是色球层 Mg II 发射（活跃巨星）与金属丰度；这里都没有检验。
- (b) 的"not excluded"建立在叠加的保守选择上（6q 第 5 点）：DM<sub>far</sub> 忽略 −0.061 mas 的 DR4 视差偏差并减去 2σ（+0.46 星等，其中约 0.35 来自忽略偏差），M<sub>G,faint</sub> 加 +0.22，第 97.7 百分位加 +0.21。按中心值，2 × 1.46 Msun 的双星应在 NUV 18.46，比观测亮 0.76 星等，即被排除；所以是否排除主要取决于 DR4 的暂定视差偏差（tentative parallax bias）是否真实。余量很薄：应用偏差改正后（DM<sub>far</sub> 由 ϖ<sub>s</sub> − 2σ_ϖ 算出，为 12.01 而不是 12.38），暗端双星 NUV 变为 18.99，阈值为 19.035，只以约 0.05 星等被排除（事后，由保存的数值算出）。较重的 M2 键无法评估，部分原因是 Mamajek 表中的质量随 Teff 不单调（6q 第 4 点）。
- 如实的总结（事后）：在这份记录中，该源相对单颗巨星轨迹有至少 1.3 星等的 NUV 超出，与最轻键双星（2 × 1.46 Msun）的暗端预测（19.35）相当（中心预测 18.46 与更重的键会给出过多 NUV）；内层双星替代解释没有被排除（按中心值会被排除，按保守值不会）。无论哪一方向都不得出黑洞声明，此前"按规则与暗伴星相容"的读数（5g、5m）维持原状。登记一次范围很窄、带色球活动判别的重导出为 T-096，之后这条线停止。

### 5p. 事后近紫外重导出与活动性检验（2026-12-04，T-096）

第 2 节的计划（T-096）；`results/nuv2_record.json`（2026-12-04 冻结）与 `summary.json` 的 `post_hoc_dr4.t096`。运行一次
（`python -m astrolab run 001`，590.0 秒；代码 b36b525，结果 6b7dee0）。带视场列的 GALEX（CfA VizieR `II/335/galex_ais`，1.5 度）：
6,947 行，913,859 字节；T-094 的 Gaia DR3 窗口与 Mamajek 表从缓存读取（请求相同）；查询了 ESP-CS 活动性行（1 行）；不需要参考
直方图。`nuv_record.json` 与 `catalogue_record.json` 不变；`provenance.json` 增加了 T-096 的条目、去掉了 T-094 的条目（其记录保留在
提交 e05105d 与 `nuv_record.json` 中）。

*覆盖。* 三个 GALEX 视场；全部 6,947 行的 r.fov 都与到其视场中心的距离一致（|Δ| 中位数 3 × 10⁻⁷ 度，第 99 百分位 9 × 10⁻⁷ 度）；
r.fov 的第 99.9 百分位为 0.5496，所以 R<sub>cut</sub> = 0.55 度、R<sub>edge</sub> = 0.53 度（余量 0.02 度）。Mamajek 版本 2022.04.16；单调规则去掉了
A7V 与 A3V。

*已知答案检验：* **"failed (2 of 29 unmatched)"**（允许 max(1, floor(0.05 × 29)) = 1）。两颗未匹配的星是 5296497564275129600
（G 14.47，BP − RP 0.63，距视场中心 0.477 度，3 角分内 30 行 GUVcat）与 5296846865377476992（G 13.81，BP − RP 0.73，0.491 度，18 行）。
描述性：新框在 T-094 覆盖下 31 颗中 3 颗未匹配（计划中的"26 颗中 3 颗"来自 T-094 冻结的行，其中只有新框的 139 颗星；T-096 的记录存了全部 161 颗）；T-094 的框在新覆盖下 125 颗中 7 颗，在 T-094 覆盖下 150 颗中 21 颗。

*读数（按登记，机械执行）。* 检验失败，所以：(a) **"not evaluable (coverage)"**；(b) 四个汇总都是 **"not evaluable (coverage)"**，
偏差依赖为"not evaluable"；(f) **"not evaluable (no ESP-CS index for the source)"**（该源没有 `activityindex_espcs`）；合并读数
**"not evaluable"**。各 M2 键的格子已计算并存于 `summary.json`，但按登记的检查顺序它们不是读数，不作为结果引用。T-094 冻结的读数（5o）
保持原样。

*与预期对照（运行前写明）。* 预期中已知答案检验"不确定"，并写明了失败分支（"T-096 此时不能区分拼块空隙与未探测，T-094 冻结的读数
保持不变，这条线照样停止"）；适用的正是这一分支。活动性为空在预期之中（ESP-CS 只覆盖 log g 3–5；该源 GSP-Spec 的 log g 为 1.63）。

*解读（结合审稿，6r；事后，2026-12-04）。*
- 失败不是拼块空隙、匹配问题或代码错误：两颗未匹配星都在有观测的视场内，33–57 角秒外有同一拼块、同一图像的探测；匹配间距（中位数
  0.5–0.6 角秒）不随到视场中心的距离变化（审稿；位置与计数已用记录核实）。
- 它是视场边缘亮近紫外源附近 GALEX 的局部不完备（探索性，审稿人的事后阈值）：锥内只有 4 行 NUV < 13，而 T-094 的框中 7 颗未匹配星
  有 3 颗在其中某一行的 90 角秒内，匹配星 118 颗中只有 1 颗（已用审稿人的只读脚本核实）。任何基于视场中心的规则都看不到这一点。
  排除这类星的规则会使检验通过（27 颗中 0 颗），但现在采用就是移动球门；不采用。
- 这个检验按构造就很严：n = 29、允许 1 颗时，每颗星真实丢失率为 2%、3%、5% 时失败概率为 0.11、0.22、0.43（二项分布，已核实）。
- 整条近紫外线索依赖的是什么（事后）：该源唯一一次 189 秒的探测带标记（Nafl = 1），位于边缘区（r.fov 0.46 度）；在这里 GALEX 的边缘
  标记（第 1 位）在 r.fov 0.40–0.45 的行中占 52%，0.45 以外占 98–99%，该源 3 角分内的 31 行中有 28 行带此标记。(a) 的规则还会丢掉带
  标记的探测而保留未探测（6r 第 2 点），在边缘附近把比较推向"未探测"。所以 T-094 的近紫外超出依赖于一次带标记的边缘探测，同一区域内
  没有干净的比较探测。
- 按登记，**这条线到此停止**：不再对这些数据做任何重新分析。要推进需要新的紫外数据（AIS 没有第二次 GALEX 观测；Swift/UVOT 图像或
  紫外光谱可以）。无论如何都不由此得出黑洞结论，"按规则与暗天体相容"的读数（5g、5m）保持原样。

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
5. *lum_flame 的误差*：2 L 时比例 0.977，3 L 时 0.69（指 FLAME 的 M1；对 0.7 × FLAME 约为 1.14 L，5l）；消光（b 约 −9 度）与偏蓝的伴星可能使其偏低；其他偏差（原始视差的距离、伴星的光）使其偏高。**作为局限接受。**
6. *热光度（bolometric）M^4 关系对内层双星是保守的*（G 波段 beta_pair 0.151，对 0.11），但对第 3 条不是。**记录。**
7. *rho 依赖偏差改正*（用原始视差为 1.13）；(iii) 在视差偏移 +0.01 到 +0.06 mas 时仍成立。**记录。**
8. *标签*："在所述假设下，一颗巨星有一个约 3 Msun 的看不见的伴星，其光度低于一对等质量主序星"；不作黑洞声明；低于 DR4 论文 5 Msun 的门槛；该源不在
   arXiv:2612.04279 中（[V]，确认不在）。SIMBAD 无法查询；Shahaf 等（2209.00828、2309.15143）、El-Badry 等（2402.06722）、Arenou 等（2206.05595）未核实。
   **接受**（5g）。

### 6j. 注入校准的审稿（独立子智能体，2026-12-03，T-083）

1. *规则排除的是不太可能的配置*：等质量双星的成员（1.67 M☉）与中子星情形中的恒星（1.94 M☉）都比 1.54 M☉ 的巨星重，同龄的主序星应已演化；合理的三星（3 × 1.11 M☉）有 49% 的模拟被判为相容。**接受**（5h 以此开头，而不是以功效开头）。
2. *选择与多重比较（look-elsewhere）*：33 个源中的 1 个，模拟以其观测（被选中的）K 与 M2 为中心；corr(rho, M2) = −0.95 使 K 向上涨落的可能性大（赢家诅咒）；按每源名义 2.3%，33 个边界双星中至少一个通过的概率约 0.5。**接受为局限**；登记全样本零假设（T-084）。
3. *对 beta 的分辨较粗*：×0.5 只有 11% 通过，beta 的分辨约 0.04–0.05。**已注明**（5h；×0.5 的预期错了）。
4. *没有注入系统项*：总体的 rho 偏移（多数幸存候选低于 1）与远大于 0.007 mas 的偏差改正误差（偏差 −0.061 mas；原始视差下 rho 1.13）会改变功效与比例。**接受为局限**（T-084）。
5. *lum_flame 在真值与分析中都固定*：用未改正视差得到的 L 偏高约 1.37 倍（保守方向）；单星视差可能偏向任一方（3 L 时比例 0.69，6i）；FLAME 标志 1010，FLAME 质量区间很窄（1.46–1.59）。**接受为局限。**
6. *光度模型*：与巨星同龄、接近主序终点（terminal-age main sequence）的伴星约比 L = M^4 亮一倍（对双星是保守的）；用热光度而不是 G 波段光度对冷巨星是保守的；没有模拟谱线混合。**已注明**（第 2 节已写明）。
7. *200 个模拟*：0.94 处二项分布 sigma 约 0.017，0.49 处约 0.035；等质量双星 1/200，期望约 4.6（泊松 P(<= 1) 约 0.06），提示规则偏保守，但没有测出比例。**已注明。**
8. *代码*：开普勒、光心与 K 的公式正确；视差下限在模拟噪声与分析中各进入一次，与数据相同；各配置用独立噪声（没有公共随机数，光度扫描可能因噪声不单调）；边界双星测试的界限（0.15）较松。**已注明**（不改）。
9. *文档*：README (A)、计划与日志把式 11.110 写成 P 在分子；K 与 a1/P 成正比。**已改正**（第 2 节与日志；代码本来正确）。
10. *文献*（凭记忆，未核实）：Shahaf 等 arXiv:2209.00828、2309.15143（以等质量内层双星为发光上限的分类，讨论了三星）；El-Badry 等 2209.06833、2302.07880、2402.06722；Halbwachs 等 2206.05726；Panuzzo 等 2404.10486；El-Badry 2403.12146。**已注明**（引用前核实）。
11. *最重要的补充检验*：受恒星演化限制的发光零假设（每个主序成员都不重于 M1，用等龄线的 G 波段光度，包括三星与含白矮星的内层系统），真值从 M2 与巨星光度的后验抽取，把连续统计量与观测值比较，并对全部 33 个幸存候选重复，得到假"相容"源的期望个数，与观测到的 1 个比较。**接受**：T-084。

### 6k. 全样本发光零假设的审稿（独立子智能体，2026-12-03，T-084）

1. *sigma_sys 是假定的，却左右结果*：暂定偏差改正为 −0.046 至 −0.067 mas（对 5296919570584886016 是视差的 17%，原始视差下 rho 1.13，改正后 0.97）；从 0 到 0.02 mas，luminous_max 的 P(N >= 1) 增大约 5 倍，luminous_equal 的 lambda 增大 1.6 倍。**接受为局限**；需测量（T-085）。
2. *delta 在每个模拟、每个源之间独立*，而偏差模型的误差是共模的（所有改正都约为 −0.06 mas），会使假阳性成簇出现。**接受**：T-085（共模情形）。
3. *没有模拟 rho 的偏移*（33 个的 rho 中位数 0.946，28 个低于 1）。**接受**：T-085。
4. *实际上是单源检验*：暗 p<sub>s</sub> > 0.25 的只有 33 个中的 4 个；5296919570584886016 占 lambda 0.46 中的 0.23；去掉它，luminous_equal 的 P(N >= 1) 为 0.21（0.02 mas）与 0.10（0）。**已注明**（5i）。
5. *观测到的 1 个没有判别力*：sigma_sys 0.02 时 P(N = 1) 全暗 0.148、全 luminous_equal 0.327，P(N <= 1) 0.18 与 0.94。**已注明**（5i：哪个方向都不是证据）。
6. *真值从以被选数据为中心的后验抽取*，再加一次噪声（后验预测（posterior predictive）），且没有以观测到的 a0 为条件：这个仍在的源的暗功效降到 0.62–0.69；净方向未定。**接受为局限。**
7. *lum_flame 的距离*：若 FLAME 用的是未改正的视差，5296919570584886016 的 L 偏高约 1.38 倍（0.14 dex，大于假定的 0.1 dex），使 p<sub>s</sub> 偏高。**接受**：T-085（巨星光度与改正后距离一致）。
8. *代码*：没有符号或公式错误；种子互不相同；但各模型没有配对（没有公共随机数：5272116340604356736 与 5616598899870232704 的 luminous_max 高于 luminous_equal，差 1–2/200，属噪声）；二项误差范围在 p<sub>s</sub> = 0 时宽度为零（19–28 个源；取 95% 上限时 P(N >= 1) 为 0.36–0.54）；lg 不随抽到的视差或 delta 缩放；真值保留了未截断的偏心率抽样；质量为 M1 的同龄成员本身也会在演化，所以 luminous_max 并非严格最亮。**已注明**；配对与误差范围在 T-085 中处理。
9. *预期*：luminous_equal 的符合；luminous_max 下该源的 p<sub>s</sub> 在两个 sigma_sys 下都不成立，P(N >= 1) 在 0.02 mas 时不成立，"按规则的构造"的论证是错的（每个源 2.3%，不是 33 个源合起来；sigma_sys 在规则的误差模型之外）。**接受**（5i）。
10. *文献*（凭记忆，未核实）：Lindegren 等 arXiv:2012.01742（零点残差约 0.015 mas）；Shahaf 等 2209.00828；Arenou 等 2206.05595；El-Badry 等 2402.06722；Eker 等 1807.02059（1–2.4 M☉ 时 L 约正比于 M^4.3）；5296919570584886016 的 evolstage_flame 1080 可能表示核心氦燃烧。**已注明**（引用前核实）。
11. *最重要的补充检验*：用服务器端查询、同样的偏差改正，在质量函数小（rho 应为 1）的 AstroSpectroSB1 巨星上测量误差模型，再以测得的偏移与散布（共模与独立）、与改正后距离一致的巨星光度重跑 T-084。**接受**：T-085。

### 6l. 实测误差模型的审稿（独立子智能体，2026-12-03，T-085）

1. *s<sub>z</sub> = 0.78 来自星表的相关系数*：用 `corr_vec` 时 sigma_rho 的中位数比把它设为零时大 1.18 倍，设为零时 s<sub>z</sub> 为 0.95（s、delta 几乎不变）；起主导作用的是视差与 K 的相关（中位数 +0.24）。若顺序有误，s<sub>z</sub> < 1 就是人为结果，会使规则约 22% 更果断。**接受为局限**：T-083 已按 DR4 数据模型逐字核对了顺序，但视差与 K 的正相关仍未解释；s<sub>z</sub> = 1 与相关系数设为零的情形在 T-086 中处理。
2. *s<sub>z</sub> 是在 rho 上测得的，却被施加到所有参数上*（它还会使不依赖视差的 M2 后验变窄）。**接受**：T-086。
3. *共模项实际上不是共模的*：delta_sd_boot（0.0016 mas）是均值的误差，而不是零点随位置、星等与颜色的变化（约 0.01–0.02 mas）；共模 P(N >= 1)（0.32）与乘积（0.31）几乎相同。**接受**：在 T-086 中另加单个源的、随位置变化的项。
4. *s 与 delta 反相关*（自助重抽样 −0.81），约束集中在 1/视差约 1 mas⁻¹ 附近；视差更小的幸存候选处在外推上。**已注明**（作为没有模拟的项写明；大小未量化）。
5. *读数 1 的容差用的是 s 的点值*（其区间延伸到 −0.0107）。**已注明**（5j 已写明）。
6. *delta 很可能是 K 噪声造成的选择效应*：按 K 信噪比 rho − 1 为 +0.075、+0.046、+0.006，且越靠近 f 截断越低（K 在 rho 的分母中，属爱丁顿型偏差（Eddington bias））；f < 0.01 时 s = −0.021、delta = +0.023 mas；K 信噪比 > 15（1,186 行）时 s = −0.0027 [−0.0070, +0.0011]、delta = +0.0022 [−0.0024, +0.0066] mas、s<sub>z</sub> = 0.82，读数为"充分"。**接受**（5j）；匹配区间在 T-086 中处理。
7. *参考样本不具代表性*（a0 与 K 小、信噪比低、按 rho 的分母选取）。**接受**：T-086。
8. *没有重现幸存候选偏低的 rho*（参考样本 +0.017）：这指向伴星的光，对带发光内层伴星、M2 > 3 M☉ 的幸存候选是预料之中的。**接受**（5j）。
9. *5296919570584886016 对此稳健*（在 T-082 的抽样中，四个 M1 下内层双星都在 99.8–100% 的抽样里被排除）。**已注明**（5j）。
10. *次要*：M<sub>G</sub> 没有改正消光；偏心率截断经由 NULL 运算隐式实现；种子原则上可能碰撞（33 个源中没有）；模拟真值取自未缩放的子块而噪声是缩放过的。**已注明。**
11. *预期*：该源与全样本读数符合；s 的大小、不通过的部分、改正的方向与参考样本 rho 的符号都不符合。**接受**（5j）。
12. *文献*（凭记忆，未核实）：Lindegren 等 arXiv:2012.01742 与 2012.03380；Zinn 2101.07252；Riess 等 2012.08534；Huang 等 2101.09691；Maíz Apellániz 2110.01475（视差误差被低估，k 约 1.1–1.4，空间下限约 10 µas）；Arenou 等 2206.05595、Babusiaux 等 2206.05989、Holl 等 2206.05439、Halbwachs 等 2206.05726（NSS 验证：不确定度被低估）；Shahaf 等 2209.00828；Lucy & Sweeney 1971, AJ 76, 544。**已注明**（引用前核实）。
13. *最重要的补充检验*：在与幸存候选的 K 与 a0 信噪比匹配的参考行上测误差模型，分别含与不含相关系数，再以 s<sub>z</sub> = 1 与匹配的 (s, delta) 重跑读数 2 与 3，另加约 0.01–0.02 mas 的单个源零点散布。**接受**：T-086。

### 6m. 匹配误差模型的审稿（独立子智能体，2026-12-03，T-086）

1. *匹配的 delta 很可能是选择效应，而读数 2 与 3 建立在它上面*：匹配行在信噪比上匹配，视差上不匹配（中位数 1.47 mas；该源 0.414 mas，超出它们的 1/视差 范围，模型在那里预测 rho − 1 = +0.033 ± 0.010）；视差 0.3–0.6 mas、K 信噪比 >= 18.6 的行给出 −0.0002 ± 0.0069（151 行），加 a0 信噪比 >= 20 时 +0.003 ± 0.009（63 行），只有加 a0 信噪比 >= 40.7 截断时才是 +0.035 ± 0.019（23 行）；所提机制：f 截断是对 K 的截断，所以在固定视差下的 a0 信噪比截断保留了 a0 相对 K 偏大的行。**接受**（5k）；直接测量与选择模拟在 T-087 中进行。
2. *s 与 delta 简并*（自助相关 −0.88；只拟合 s 得 +0.0007，只拟合 delta 得 +0.0048 mas；delta 使 chi² 降低 7.2；匹配行中 G 与 1/视差 的相关为 0.76）；delta 在各子样本中都存在（0.016–0.029），这正是内置选择效应应有的表现。**接受**（5k）。
3. *该源为何翻转*：只有 (iii)，只在 0.7 × FLAME 时；比例为 0.998（T-082）、只平移 0.931、只 delta 0.869、只 s 0.999、只自助方差 0.991、只加 sigma_ps 0.940、ps0 0.914、主模型 0.822；s = −0.010 时在 delta 约 0.012–0.013 mas 处翻转，s = 0 时在约 0.007 mas 处翻转；它取决于函数形式（functional form）（只拟合 s、只拟合 delta（+0.0048 mas）与直接窗口都保持相容）。**接受**（5k：不稳健；对该 M1，(iii) 处在边缘）。
4. *文献方向相反*：据报道 DR3 的改正对亮星过度改正（真值 − 改正值 < 0），与 delta > 0 相反。**已注明**（未核实；没有查阅 DR4 的偏差文档）。
5. *代码*：只传播了 delta 的自助散布，s 固定，忽略了 s 与 delta 的协方差（rho 散布 0.0138，含协方差时 0.010；偏向使 (iii) 不通过，与平移相比很小）；读数 1 的 s 只以 3e-6 之差落在容差内；`n_observed` 报告的是 T-082 的 1，而读数 2 给出 0；按 a0 信噪比匹配控制不了视差（设计缺陷）。**接受**（5k 写明了容差边缘与两个个数；设计在 T-087 中改进）。
6. *预期*：不含相关系数的 s<sub>z</sub> 与全样本读数符合；读数 1、该源与暗模型个数不符合；写明的风险是增加的方差，但只有平移也会使 (iii) 不通过。**接受**（5k）。
7. *读数 3 几乎失去意义*：同一模型在数据上观测到 0 个；在暗零假设下 0 个约为 9% 的结果。**已注明**（5k）。
8. *文献*（凭记忆，未核实）：Lindegren 等 arXiv:2012.01742；Riess 等 2012.08534；Zinn 2101.07252；Huang 等 2101.09691；Maíz Apellániz 2110.01475；Groenewegen 2106.08128；Arenou 等 2206.05595；Halbwachs 等 2206.05726。**已注明**（引用前核实）。
9. *最重要的补充检验*：在每个幸存候选的视差窗口内直接测量偏移（匹配 K 信噪比，不加 a0 信噪比截断，或用注入模拟截断的相互作用），并模拟参考样本的选择（f / sin³ i < 0.02 加 a0 信噪比截断），确认 +delta / 视差 的特征，重跑前先预注册。**接受**：T-087。

### 6n. 视差窗口偏移与选择模拟的审稿（独立子智能体，2026-12-03，T-087）

1. *没有保存条件 (iii) 的余量*：每个变体只存了通过与否；审稿人对 0.7 × FLAME 算得 o 处 0.998、o + 标准误差处 0.993。**接受**：T-088。
2. *代码*：`window_offset` 在剔除之前检查 min_n（无害：所有窗口 >= 49 行，最多剔除一行）；每个窗口的伯奇比都是 0.78–0.92，所以标准误差从未被放大；种子 1–5 给出 0.7 × FLAME 的比例为 0.9953–0.9973（余量约 0.02）；选择模拟的测试只检查真值 a0；各读数按所写的计算。**已注明。**
3. *窗口偏移对这个源是公平的，甚至偏保守*：K 信噪比 19.4、sigma_rho 约 0.10，窗口为 22.8 与 0.092；窗口偏移取决于 K 信噪比的选取（从 18.6–22 到 12–18.6，加权为 −0.003 至 +0.018，不加权为 +0.009 至 +0.044），这是 f 截断作用于带噪声的 K 造成的参考样本人为结果，模拟能重现，该幸存候选没有这一截断。**接受**（5l）。
4. *幸存候选自身的 a0 选择*（M2 3.13，接近 3 M☉ 的门槛）使 rho 偏高约 +0.3%（粗略估计，未运行），远低于使它不通过的 +1.7%。**已注明。**
5. *T-086 匹配的 delta*：处在模拟的约第 95 百分位（20 次中 1 次高于它），所以是小的选择偏差加约 2 sigma 的涨落；在 f < 0.01 处重新选择（真值可以散入）不支持 f × a0 机制（模拟 −0.0010 与 −0.0035 mas，数据 +0.024 与 +0.0125）；其余部分可能来自被低估的误差或 s 与 delta 的简并。**接受**（5l）。
6. *窗口检验不了决定 (iii) 的因素*：由视差驱动的 rho 散布（与 M2 无关）；加上 0–0.01 mas 的单个源项时窗口的 chi² / dof 几乎不变。**接受**（5l）。
7. *预期*：加 a0 截断的模拟能重现这一条不成立；其余成立。**接受**（5l）。
8. *5296919570584886016 的稳健性*：在 T-082 至 T-085 与 T-087 下相容，在 T-086 外推的模型下不相容；0.7 × FLAME 时的 (iii) 会在 o = +0.017、delta = +0.0073 mas、sigma_ps = 0.0095 mas 或 L × 1.14（若 lum_flame 用的是未改正视差则 × 1.56）时不通过；噪声 × 1.3 时仍为 0.9875；5g / 6i 的光度数字不可能适用于这个 M1。**接受**（5l；在那里改正了 5g / 6i 的数字）。
9. *文献*（凭记忆，未核实）：Lindegren 等 arXiv:2012.01742、2012.03380；Vasiliev & Baumgardt 2102.09568；Maíz Apellániz 2110.01475；Halbwachs 等 2206.05726；Arenou 等 2206.05595；Shahaf 等 2209.00828；El-Badry 等 2209.06833；Gaia Collaboration（BH3）2404.10486。**已注明**（引用前核实）。
10. *下一步*：继续在 Gaia 上定标不太可能改变结论；决定性的是多历元高分辨率光谱（超出本项目）；力所能及的是用单行查询检查紫外（GALEX 或 Swift）或能谱分布，看与 K 巨星相伴的约 1.1 M☉ 三星是否可见，并保存余量与翻转阈值。**接受**：T-088（光谱超出本项目）。

### 6o. 余量与星表记录的审稿（独立子智能体，2026-12-03，T-088）

1. *四个阈值都来自 0.7 × FLAME 的 M1*（分 M1：FLAME 为不翻转 / 0.047 mas / 0.034 mas / × 2.0；FLAME-spec 只有 × 2.86；1.3 × FLAME 都不翻转），保存的阈值没有写明这一点。**接受**（5m 写明决定性的 M1，并给出审稿人分 M1 的值）。
2. *用"含下限的视差误差"衡量平均移动不合适*：统计误差已在蒙特卡罗之中；移动是零点系统误差，为 −0.061 mas 偏差改正的 12%。**接受**（5m）。
3. *视差移动的阈值固定了光度*：让光度随距离换算时为 0.0103 mas（种子 42–46 为 0.0097–0.0103）。**接受**（5m）。
4. *蒙特卡罗噪声*：20 个种子下阈值变化至多约 10%（按所给范围为 10–12%）（rho 偏移 0.0156–0.0194，移动 0.0069–0.0084，散布 0.0097–0.0109，光度 1.1375–1.1625）；种子 42 的基准比例 0.998 比 40,000 次抽样的平均 0.9962 ± 0.0004 高约 1.5 sigma；每个阈值至多偏高一个分辨步长（resolution step）。**已注明**（5m）。
5. *次要*：来源记录中 DR3 位置查询的版本标为 "Gaia DR4"；"不可评估"不是 SIMBAD 读数的登记结果；rho 偏移的值是离 0 的距离（离 T-087 的 o 为 2.19 个标准误差）；银纬为 −10.9 度而不是约 −9 度。**已注明**（5m；来源记录的标签保持运行时原样）。
6. *读数与预期*：读数 1 按所写的计算；读数 2 与 3 为"不可评估"；本仓库此前没有研究完成过 CDS 查询，所以不能排除端点问题；阈值的预期成立；星表的预期无法检验；三星问题未处理。**接受**（5m）。
7. *结束这条线*：T-078 至 T-088 结论趋同；继续在 Gaia 上定标达不到起作用的水平（约 7 µas 的零点、约 0.05 dex 的光度）；至多再查一次 DR4 的质量与谱线展宽列（RUWE、ipd_frac_multi_peak、vbroad 等；DR4 列名未核实）。**接受**：这条线到此为止；质量列查询不登记（它也决定不了三星问题）。
8. *星表记录*：失败的查询不会被缓存，所以以后的运行会再次查询 CDS，可能改变 `summary.json`；建议重试一次（先对已知天体探测端点，再取记录，然后冻结），不作为结题的前提。**接受**：T-089。
9. *文献*（除注明外未核实）：Lindegren 等 arXiv:2012.01742（有把握）；Creevey 等 2206.05864（FLAME；其光度用的是哪个视差）；Panuzzo 等 2404.10486；Shahaf 等 2209.00828；El-Badry 2403.12146。**已注明**（引用前核实）。

### 6p. 星表记录重试的审稿（独立子智能体，2026-12-04，T-089）

1. *这一记录比"不作推断"所暗示的说得更多*：单独一颗经红化的 K 巨星预测 NUV ≈ 19.1–19.7（约 ±1 星等），2 × 1.5–1.7 Msun 的主序内层双星会比观测的 19.22 亮 1–2.4 星等，2 × 1.1 Msun 的双星在不确定度之内（审稿人凭记忆的估计，未核实）。**已注明**于 5n（标明未核实，不作推断）；定量比较登记为 T-094；登记的范围说明保留。
2. *没有检查混合*：GALEX 的点扩散函数约 5 角秒；没有查 Gaia 邻星，也没有保存 GALEX 的伪影标记、视场半径与曝光时间。**接受**：并入 T-094（冻结的记录不改）。
3. *历元*：自行约 7.4 mas/年，至多移动约 0.09 角秒；半正矢距离计算正确。**已注明**（5n）。
4. *运行提交中夹带了代码改动*（SIMBAD 表头检查）。**不接受**：运行提交只含结果文件；表头的改动在它之前的审查提交中，而且这次运行是唯一一次就这个源查询镜像的运行（来源记录的时间；此前的端点探测查的是 M 31）。
5. *解析的边界情况*：有表头但没有虚线行时返回零行，读为"no GALEX row"。**已注明**（列检查与 `#Name` 检查使其不太可能；本次不是这种情况）。
6. *SIMBAD*：SB* 最可能来自 Gaia DR3 自己的 NSS 解；文献码都是星表条目（其中有 RAVE DR6；审稿人在 SIMBAD 页面上看到的，运行没有保存）。**接受**（5n，标明未核实）。
7. *读数按登记执行*；计划在查询之前提交。**已注明**。
8. *文献*（未核实）：El-Badry 等 2209.06833；Tanikawa 等 2209.05632；Gaia 合作组 Arenou 等 2206.05595；Shahaf 等 2209.00828；Bianchi 等 1704.05903（GUVcat）。**已注明**（引用前核实）。
9. *最重要的检查*：该星的 RAVE DR6 参数与各历元视向速度，用三维尘埃图的 E(B−V) 预测巨星光球的 NUV，并与巨星加内层双星比较；再做一次带标记、曝光时间与 Gaia 邻星锥形检索的 GALEX 查询。**接受**：T-094。

### 6q. 近紫外检验的审稿（独立子智能体，2026-12-04，T-094）

我们对照代码与冻结记录核实了第 1、2、4、5 点。

1. *覆盖把 GALEX 巡天空隙算作未探测*（`nuv.py` 第 290–294 行；第 2 节的规则）：GUVcat 只保留 r.fov < 0.5 度，所以落在拼块之间空隙中的星可以在 3 角分内有 5 行以上 GUVcat 而本身没有数据。已核实：129 颗已覆盖、BP − RP < 1.0 且 G < 15（预期 NUV 远亮于 AIS 深度）的星中有 18 颗（14%）没有匹配。(b) 中多数"模板百分位是未探测"的判定（8 个格子中的 5 个）以及 (a) 的 17 颗巨星未探测中大概 2–3 颗是覆盖的假象。**接受**：修正覆盖并入 T-096；冻结的读数不变。
2. *(b) 的汇总*：window flame_x0.7 格子可评估且为"not excluded"，但汇总为"not evaluable"，因为任何一个不可评估的 window 格子都会覆盖它（`nuv.py` 第 571–574 行）。登记的文字（"not evaluable (window variant not evaluable)"）在"任何一个"与"全部" window 格子之间有歧义；经审查的代码按"任何一个"读。**接受**：登记的汇总按计算结果保留；事后报告唯一可评估的 window 格子读为"not excluded"（5o）；T-096 明确写出汇总规则。
3. *"source" 消光变体*按以 (BP − RP)_0 + E_source 为中心的观测颜色选模板，所以在窗口水平的消光下选到的是本征更冷的模板，而不是更热、更红化的模板；这使预测偏暗（偏向"not excluded"）。**接受**为设计局限；并入 T-096。
4. *Mamajek 质量插值不单调*（已核实：7400 K 为 1.75 Msun，7760 K 为 1.77，7590 K 为 1.81；8600 K 为 1.86，8100 K 为 1.88），造成跳变（m = 1.813 时 (BP − RP)_0 为 0.305，m = 1.853 时为 0.135），这就是 flame_x1.3 格子模板很少的原因。**接受**：在 T-096 中修正。
5. *(b) 的阈值叠加了保守选择*：DM<sub>far</sub> 忽略 −0.061 mas 的 DR4 视差偏差改正并减去 2σ（+0.46 星等，其中约 0.35 来自忽略偏差），M<sub>G,faint</sub>（+0.22），第 97.7 百分位（+0.21）。按中心值，1.46 Msun 的双星应在 NUV 18.46，比观测亮 0.76 星等：按中心值被排除。"not excluded"主要取决于 DR4 的暂定视差偏差是否真实。余量很薄：应用偏差改正后（DM<sub>far</sub> 由 ϖ<sub>s</sub> − 2σ_ϖ 算出，为 12.01 而不是 12.38），暗端双星 NUV 变为 18.99，阈值为 19.035，只以约 0.05 星等被排除（事后，由保存的数值算出）。**接受**，事后报告（5o）。
6. *次要*：模板的 M<sub>G</sub> 用原始 DR3 视差（零点约 −0.02 mas，约 0.1 星等）；没有 AB/Vega 问题（比较是经验的 NUV − G）；共用匹配的逻辑正确。**已注明**。
7. *系统误差*：(a) 的超出幅度大（该源比巨星轨迹至少蓝 1.3 星等；3 颗探测在巡天极限处，受埃丁顿偏差（Eddington bias）影响偏亮），但概率上弱（21 颗中排第一，约 0.048；p<sub>det</sub> 来自 3 颗探测）。伪影标记在这一天区很常见（234 个已覆盖匹配中 96 个 Nafl ≠ 0：Nafl = 1 的 30 个、Nafl = 17 的 51 个、其他值 15 个），带标记的星的 NUV − G 看起来与干净的一样，但带标记的比较星被剔除而该源保留（不对称）；该源靠近 r.fov 边缘（0.46 度）。金属丰度：该源 [M/H] 为 −0.17 / −0.47，更贫金属的巨星在 NUV 更亮；比较巨星的 [M/H] 没有保存。该源较高的 A<sub>G</sub>（0.445，窗口为 0.28）不利于超出。超出的大小与假设的双星相当：减去一颗 NUV ≳ 21 的巨星后剩下约 19.3–19.5，接近暗端双星预测 19.35；竞争解释：色球层 Mg II 发射、金属丰度。**接受**（5o）。
8. *如实的总结*（审稿人，事后）：相对巨星轨迹至少 1.3 星等的 NUV 超出，与最轻键双星（2 × 1.46 Msun）的暗端预测相当（中心预测与更重的键会给出过多）；内层双星替代解释没有被排除（按中心值会被排除，按保守值不会）；无论哪一方向都没有黑洞声明；此前"按规则与暗伴星相容"的读数维持原状。**接受**（5o）。
9. *文献*：Bianchi、Shiao 与 Thilker 2017，arXiv:1704.05903（第 2 节已核实）；未核实：Anguiano 等 2022（编号未核对）、El-Badry 等 2023（Gaia BH1）arXiv:2209.06833、GALEX GR6/7 伪影标记文档、RS CVn 型星色球 Mg II 文献。**已注明**（引用前核实）。
10. *最重要的检验*：一次范围很窄的重导出，然后停止：用邻近 GUVcat 行的 r.fov 定义覆盖（已知答案检查：亮 F 星的未探测消失），单调的 Mamajek 质量序列，明确的 (b) 汇总规则，中心预测与保守预测并列并写明它们对 DR4 视差偏差的依赖；再加一个独立判别：该源的 Gaia DR3 `activityindex_espcs`（Ca II 红外三重线色球指数，一行）和/或它在 330–400 nm 附近的 XP 光谱。**接受**：按用户 2026-11-29 授权，依其判断习惯代为决定：登记审稿人建议的最重要检验为 T-096（一次范围很窄的重导出加活动指数判别，之后该线停止）。

### 6r. 近紫外重导出的审稿（独立子智能体，2026-12-04，T-096）

审稿人看到的是 T-096 的计划、`nuv2.py`、`nuv.py`、`run.py` 的 `t096_record` 路径、测试与冻结记录（并在本地读取了缓存的 GALEX
回复；没有查询），没有看到第 5–7 节与 log.md。它没有发现改变读数的代码错误，认为规则按登记执行（失败没有被挽救）。我们用记录与缓存
回复核实了第 1、3、4 点。

1. *已知答案检验为何失败。* 不是拼块空隙（两颗星都在视场内，同一拼块的探测在 33–57 角秒外），不是匹配问题（间距不随半径变化，没有
   共用匹配），而是边缘亮近紫外源附近的抑制：第一颗星 57 角秒外有一行 NUV 11.70，它位于半径约 57 角秒的空洞中（预期约 7.6 行），第二颗
   83 角秒外有一行 NUV 11.96；T-094 的框中 7 颗未匹配星有 3 颗、118 颗匹配星有 1 颗在某一 NUV < 13 行的 90 角秒内（单侧 Fisher p 约
   4 × 10⁻⁴；阈值与半径是审稿人的事后选择）。**接受**为事后解释（5p）；登记的读数不变。
2. *不对称的标记规则（沿用 T-094）：* 干净探测要求 Nafl = 0，而未探测都保留；边缘附近几乎每个探测都带边缘标记，所以这条规则把模板
   分位数推向"未探测"，把 (a) 推向"超出"。在这里没有改变读数（`p_with_flagged_detections` = 0）。**接受为 T-094 规则的局限**；5p。
3. *检验很严：* 每颗星丢失率 2% / 3% / 5% 时 P(失败) 为 0.11 / 0.22 / 0.43；它检验的是"丢失率低于约 3%"。**接受**；5p。
4. *该源自己的行：* r.fov 0.46 处 Nafl = 1，3 角分内 31 行中 28 行带边缘标记；近紫外超出依赖于一次带标记的边缘探测。**接受**；5p 与
   第 7 节。
5. *诚实性：* 框是在看过 T-094 的行之后选的（已披露），仍然失败；各键的格子不能作为结果引用；排除亮邻星会使检验通过，但那是移动球门。
   **同意**；不采用。
6. 次要：`query_galex` 遇到任何 `#INFO ... Error=` 行都重试一次（这里无害）。**记下。**
7. 文献（审稿人均未核实）：Bianchi 等 2017（arXiv:1704.05903，GUVcat_AIS：r.fov 截断 0.50 与 0.55 度，不建议用边缘）；Morrissey 等
   2007（ApJS 173, 682：近紫外边缘标记，亮源附近的反射）；Bianchi 等 2014（Adv. Space Res. 53, 900）；Lanzafame 等 2023
   （arXiv:2206.05766，ESP-CS：log g 3.0–5.0，与空值一致）。**记下**（引用前须核实）。
8. *最重要的检验：* (a) 的边缘匹配、标记对称版本，或检查该源的近紫外流量是否为边缘反射（另一幅紫外图像）。审稿人建议**按登记停止
   这条线**，因为前者是对同一数据的新的事后分析。**接受：这条线停止**，不登记后续（按用户 2026-11-29 授权，依其判断习惯代为决定：计划与
   审稿都说停止）；新的紫外数据作为开放问题列在第 7 节，不排期。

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
  已知问题列表中（T-083）。5296919570584886016 的高分辨率光谱能一锤定音，但超出本项目范围。*2026-12-03 已完成（5h）：规则对暗伴星有功效，
  但不能把它与内层三星区分开；K 附近的列顺序无误（corr(parallax, K) 的符号未解释）；已知问题列表不适用。*

- *2026-12-03（T-083 审稿）：* 受恒星演化限制的发光零假设（主序成员都不重于 M1，等龄线 G 波段光度，包括三星与含白矮星的内层系统），真值取自后验，注入系统项
  （rho 偏移、偏差改正误差），覆盖全部 33 个 AstroSpectroSB1 幸存候选：假"相容"源的期望个数，与观测到的 1 个比较（T-084）。*2026-12-03 已完成（5i）：在全部幸存候选上，
  规则不能排除同龄、等质量拆分的发光伴星；观测到的 1 个在两个方向上都没有判别力。*

- *2026-12-03（T-084 审稿）：* 用服务器端查询，在质量函数小的 DR4 AstroSpectroSB1 巨星上测量规则的误差模型（rho 的偏移与超出形式误差的散布，包括共模的视差偏差误差），
  再以该误差模型、配对的模型（公共随机数）、p<sub>s</sub> = 0 的上限与和改正后距离一致的巨星光度重跑全样本零假设（T-085）。*2026-12-03 已完成（5j）：模型在 delta 上"不充分"，
  这很可能是参考样本的选择效应；5296919570584886016 仍然相容；全样本仍"不能排除"。*

- *2026-12-03（T-085 审稿）：* 在与幸存候选的 K 与 a0 信噪比匹配的参考行上测误差模型，分别含与不含星表相关系数，只缩放 rho 而不是所有参数，另加单个源的（随位置变化的）零点散布，
  并用它以及 s<sub>z</sub> = 1 重跑读数 2 与 3（T-086）。*2026-12-03 已完成（5k）：在匹配模型下 5296919570584886016 不再相容，但这一变化不稳健（delta 是外推到匹配行视差范围之外的，很可能是选择效应）。*

- *2026-12-03（T-086 审稿）：* 在每个幸存候选的视差窗口内直接测量规则的偏移（匹配 K 信噪比，不加 a0 信噪比截断），并模拟参考样本的选择（f / sin³ i < 0.02 加 a0 信噪比截断），
  检验截断本身是否产生 +delta / 视差 的特征；先预注册，再重跑读数 2（T-087）。*2026-12-03 已完成（5l）：用视差窗口偏移，该源仍相容；选择只重现了 T-086 delta 的一部分；
  Gaia 定标这条线到此结束（它解决不了该源的问题）。*

- *2026-12-03（T-087 审稿）：* 保存 5296919570584886016 的条件 (iii) 余量与翻转阈值（o、delta、sigma_ps、L）；用单行查询检查它在公开测光中的紫外（GALEX、Swift）与能谱分布，
  看是否有约 1.1 M☉ 的内层三星（T-088）。多历元高分辨率光谱会是决定性的，但超出本项目范围。*2026-12-03 已完成（5m）：余量已保存（都由 0.7 × FLAME 的 M1 决定）；
  星表记录不可评估（CDS 不可用）；对该源的事后工作线到此为止。*

- *2026-12-03（T-088 审稿）：* 把公开星表记录重试一次（先对已知天体探测端点，再取 GALEX 与 SIMBAD），然后冻结这些查询，使以后的运行不会改变 `summary.json`（T-089）。*2026-12-04 已完成（5n）：GALEX 在 0.24 角秒处 NUV 19.22，SIMBAD 为 SB*、没有光谱型；冻结在 `catalogue_record.json` 中。*

- *2026-12-04（T-089 审稿）：* 预注册 NUV 探测能否检查内层双星解释：该星的光谱参数与各历元视向速度（若 RAVE DR6 有）、用三维尘埃图的 E(B−V) 预测的光球 NUV 与巨星加 M2 范围内主序内层双星的比较，以及一次带标记、曝光时间与 Gaia 邻星锥形检索的 GALEX 查询（T-094）。*2026-12-04 已完成（5o；用经验的天区轨迹代替尘埃图与模型颜色，没有查询 RAVE）：(a) 相对单颗巨星轨迹有 NUV 超出，(b) "not evaluable"，唯一可评估的 window 格子为"not excluded"（按中心值被排除），(c) 6 角秒内没有 Gaia 邻星，(d) GALEX 行带标记；冻结在 `nuv_record.json` 中。*

- *2026-12-04（T-094 审稿）：* 对近紫外检验做一次范围很窄的重导出，然后停止：用邻近 GUVcat 行的 r.fov 定义覆盖（已知答案检查：亮 F 星的未探测消失），单调的 Mamajek 质量序列，明确的 (b) 汇总规则，中心预测与保守预测并列并写明它们对 DR4 视差偏差的依赖，再用该源的 Gaia DR3 `activityindex_espcs` 及/或 XP 光谱判别色球活动（T-096；新的事后预注册）。*2026-12-04 完成（5p）：已知答案检验失败（29 颗中 2 颗），所以全部读数为"not evaluable (coverage)"；该源没有 ESP-CS 指数；事后看，失败来自边缘亮源附近的不完备，近紫外超出依赖于一次带标记的边缘探测。这条线停止；只有新的紫外数据（UVOT 图像或光谱）才能推进（不排期）。*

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
