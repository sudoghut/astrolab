# 研究日志（research log）· Zero-assumption Z21 · The sphere of geometric distances

按时间倒序追加：做了什么、发现什么、走过哪些死路（dead ends）、下一步。
术语第一次出现时，在括号中注明英文原文。

## 2026-12-30 · T-122：找数据、格式检查、预注册

- **用户的指示**：2026-12-30 用户说"sudoghut/astrolab/wiki 基于这个项目的纪律，撰写零预设的下一篇。完成之后直接 publish，huggingface 数据准备好之后也直接 publish"。按 AGENTS.md「长任务里不停下来问」，本该问的决定按以往偏好自动选，记在这里；数据集发布与合并按用户这句话直接做。
- **下一篇是 Z21**（总纲 v2 大纲第二部第一个单元：几何距离球，前置 Z11；无新知识块）。
- **找原始数据**：Gaia DR4（2026-12 发布，`gaiadr4` 模式）在档案中可匿名查询：`gaia_source` 有 `tentative_parallax_bias`、`random_index`；`gaia_crf4` 是类星体表（布尔列 `in_crf4`）；`nearest_stars_dynamics` 是近邻星表。逐历元天体测量只在 DataLink 中，本单元不用（自动决定 1：用拟合出的视差符号做"有限距离"的检验，而不是逐历元的环；理由：Gaia 把视差作为可正可负的自由参数拟合，符号已经是对候选 (i)/(ii) 的检验，且不需要逐源下载）。
- **格式检查（预注册之前看过的真实数据）**：`gaia_source`、`gaia_crf4`、`nearest_stars_dynamics` 的列名；`random_index < 1000000` 恰为 1 000 000 行；其中 `astrometric_params` 各代码的个数（31：40 716，95：884 595，3：71 154，其余少量）；`gaia_crf4` 中 `in_crf4` × `source_category` 的个数（`in_crf4` 为真的约 283 万）。没有计算任何视差、平均值、偏移、区间或半径。
- **档案的限制**：匿名作业约 55 秒被取消（"canceling statement due to user request"）；本机没有 Gaia 登录。用空选择（`phot_g_mean_mag > 99`）测过：一个 HEALPix 1 级天区的类星体联合聚合 27 秒，LMC 中心 0.5° 锥形 46 秒。ADQL 不支持 `CASE`，`GROUP BY` 要用别名。**自动决定 2**：类星体聚合分 48 块（按 `source_id` 的 1 级天区）后相加；LMC 用外盘 3.5° 处八个 0.3° 锥形；全星表计数 S6 在运行前删去，只作估计 X0。理由：不改上限、不绕开档案限制；样本计数 S5 已是确定陈述。
- **文献核实（子代理只读网页，要点已对照）**：
  - DR4 数据模型：`tentative_parallax_bias` "is to be subtracted from parallax"（改正后视差 = parallax − b）；已知问题 "LargeNegativeParallaxes"：有显著宿主星系流量的类星体与星系，改正后平均视差通常偏负 100 µas 以上。DR4 文档 §4.6.3：b 为 Z(G*, ν_eff, α, δ)，由 CRF4 类星体、LMC 与 4″ 以内的分辨双星标定（Lindegren 等 2026，A&A 已接受，未找到 arXiv 号）。
  - Hernández、Lindegren、Klioner 等 2026（arXiv:2612.03167）§3.5.3：DR4 视差零点约 −46 µas（定义为 CRF4 源的中位视差）；与基角项 δC₁,₀ 相关；观测 2014-07-25 至 2020-01-20（天体测量数据从 2014-10-11 起），参考历元 J2017.5。
  - arXiv:2612.03619 §2.1：偏差改正的不确定度"between 2 and 4.8 μas depending on the ecliptic latitude"；§3.8：比邻星 DR4 视差 768.063 ± 0.012 mas（该文在历元层面已做偏差改正，只作对话对照）；α Cen A、B 不在 DR4 全局解中。
  - CRF3 的选取（Klioner 等 2022，A&A 667, A148，式 2）：|(ϖ + 0.017 mas)/σ| < 5，即对测得视差有截断；CRF4 的判据未公开（论文预计 2027）。所以预注册变体 V1 用 `gaia_crf4` 全部行。
  - Butkevich 等 2017（A&A 603, A45）：某些基角扰动"observationally indistinguishable from a global shift of the parallaxes"。Butkevich 等 2022（A&A 663, A71）：PPN γ 的变化"results in a global shift of parallaxes"，在 45° 太阳方位角下光线偏折与视差效应的相关为 0.91。
  - Lindegren 等 2021（A&A 649, A4）：EDR3 类星体中位视差约 −17 µas；Z5 从 −94 到 +36 µas。
  - El-Badry、Rix、Heintz 2021（MNRAS 506, 2269）：亮星的误差低估平均约 1.3 倍（11 < G < 13，峰在 G ≈ 12.65），4″ 以内有伴星的可达约 1.8。
  - 昴星团：van Leeuwen 2009（A&A 497, 209）8.32 ± 0.13 mas（→ 120.2 ± 1.9 pc）；Melis 等 2014（Science 345, 1029）136.2 ± 1.2 pc；Alfonso 与 García-Varela 2023（A&A 677, A163，Gaia DR3）135.74 ± 0.10 pc（只有统计误差）。
- **由文献改设计（预注册之内，运行之前）**：**自动决定 3**：宿主星系的已知问题意味着类星体给出的偏移上限可能对点源偏低，所以 S2 同时用 LMC 外盘恒星（点源）并取两者中较大的上限；C_lo 仍只用类星体（额外的负偏差只会使它更低）。理由：上限必须对恒星成立；任何族群都给出有效上限，两者取宽者不需要知道哪个族群有偏差。**自动决定 4**：δ_c = 0.020 mas（DR4 自报 b 的不确定度最大 4.8 µas 的四倍），u_floor = 1.5（El-Badry 的 1.3 加宽）。
- **预注册**：README 第 1–4 节（2026-12-30）。

## 2026-12-30 · 运行

- **第一次运行**：类星体第 5 块在服务器上被中止（「Maximum execution time (60 s) reached」）。**自动决定 5**：run.py 对被中止的 source_id 区间对半再分（最多六层），只在服务器超时时分，网络错误照常重试；不改任何查询条件，结果与一次查完相同（和是可加的）。另外修正 D1 判定的代码缺失（按 README 2.4：0 落在 [C_lo, C_hi] 中判 `proved`，否则 `refuted`）。
- **与预注册对齐**：README 3 写昴星团天区半径 3°，run.py 原写 2.5°；改为 3°（以预注册为准），运行前改定。
- **账本措辞**：z21.sample_counts 只陈述 2 倍与 10 % 两个计数（有限距离的计数由 z21.finite_distances 陈述，只需要上限），这样每条确定条目的 Lean 模块与陈述一一对应。
- **网络**：本机代理反复断开（ProxyError），每个查询要等几分钟。为节省时间，另起三个进程经同一个受限的 `astrolab.fetch.tap` 预先跑完全相同的查询字符串，结果进同一个缓存，主运行命中缓存；数据量与限额不变（每个结果几百行）。
- **数据许可（公开数据集）**：ESA Gaia 许可页面写明 Gaia 数据按 CC BY-NC 3.0 IGO 发布；DR4 署名说明要求注明 ESA/Gaia/DPAC 并给出标准致谢段落与引用（Gaia Collaboration 2016《The Gaia mission》；2026《Gaia Data Release 4: content and properties》）。**自动决定 6**：本研究的表由 Gaia 数据导出，按同样的 CC BY-NC 3.0 IGO 共享（datasets.py 的 `licence_note`），而不是默认的 CC BY 4.0。核实日期 2026-12-30；页面：cosmos.esa.int/web/gaia-users/license、gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_credit_and_citation_instructions/。
- **修订 1（样本，README 4.9）**：按 `random_index` 取样本的查询全部在 60 秒处被中止，缩到 2 500 行也一样（`random_index` 无索引，要扫全表）。改为随机抽 2 000 个 HEALPix 第 10 层天区、按 `source_id` 区间取（测试：40 个天区 3 954 行，11 秒）。这时还没有读到任何样本行（被中止的查询没有返回数据）；测试查询的结果只看了行数与耗时（打印时还露出了一行的 G、解类型、RUWE 与银道坐标，没有视差）。

## 2026-12-30 · 审稿

- **读者审阅**（独立 agent，只读 Wiki 章节）：意见全部改进章节（术语定义、算例、措辞；详见章节本身）。
- **独立审稿**（另一个 agent，拿到代码、缓存数据、结果与 README 第 1–4、8 节，没有拿到结论）：八点意见与处理见 README 第 6 节。
- **自动决定 7（审稿后加入的出口）**：审稿人指出 c 只在 G ≥ 15.5 测过（类星体箱从 16.5、LMC 从 15.5 开始），而 S1、S5、S4 与昴星团对任何亮度都用了 b 与 C。接受：这几条陈述加上"或者对比 G = 15.5 更亮的源，Gaia 的偏差改正 b 的误差超过 0.020 mas（δ_c）"，Lean 账本加 Vocab 假定 `BiasBright`（FiniteDistances、Proxima、SampleCounts）。这是运行之后、看过结果才加的，所以明写为审稿后加入；它只让陈述变弱（多一个析取支），没有改变任何数。按用户"长任务里不停下来问"的偏好，选更弱但诚实的陈述，而不是去测亮端（亮端测量记为开放问题）。
- **诊断**：run.py 把按解类型计数、亮/暗分组计数和 17 个失败源存进 `results/sample.json` 的 diagnostics：解类型全是 95；G < 15.5 的 6 701 个源中 5 889 有限、0 个为负、3 332 在 2 倍内、165 在 10 % 内；17 个失败全是 G 19.1–21.4 的暗源，在银道面 10° 以内的拥挤天区。从缓存重跑，核查通过，账本一致。
