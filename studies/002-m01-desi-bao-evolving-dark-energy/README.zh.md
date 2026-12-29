# DESI DR2 重子声学振荡与演化暗能量

> English: [README.md](README.md)。以英文 `README.md` 为准（预注册与判据的权威文本）；本文件是它的中文译本，节号与表格一一对应，英文改动时在同一个 PR 中同步修改。网页在线版：[https://sudoghut.github.io/astrolab/studies/002-m01-desi-bao-evolving-dark-energy/web/](https://sudoghut.github.io/astrolab/studies/002-m01-desi-bao-evolving-dark-energy/web/)。

> 第 1–4 节写于 2026-11-14，在 run.py 之前、也在获取任何数据之前
> （预注册（pre-registration）；由 Wiki 文章
> [Study-002](https://github.com/sudoghut/astrolab/blob/main/docs/wiki/Study-002-desi-bao-evolving-dark-energy.md)
> 的第 3 部分与设计计划 010 导出）。此后对这几节的修改必须附带注明日期的说明。

## 1. 问题

1. 公开的 DESI DR2 BAO（baryon acoustic oscillations，重子声学振荡）距离（均值向量与协方差（covariance））能否用本仓库自己的背景宇宙学（background）代码，
   复现论文中仅用 BAO 的 ΛCDM 约束（Ωm、h·r<sub>d</sub>；DESI Collaboration 2025, arXiv:2503.14738, Eq. 17）？
2. 使用论文对 (θ*, ωb, ωbc) 的压缩 CMB（cosmic microwave background，宇宙微波背景）先验（compressed CMB prior）（Appendix A, Eqs. 35-36），w0waCDM 的拟合比 ΛCDM
   好多少（Δχ²<sub>MAP</sub>，MAP 即最大后验（maximum a posteriori）；论文报告 −8.0、2.4σ，Table 6）？对先验中 ωbc 均值的两种解读
   （第 2 节，R2）分别回答。
3. 不用 CMB 时，单用 DESI，以及 DESI 分别结合 Pantheon+ 或 Union3 超新星，能否复现
   论文的 Δχ²<sub>MAP</sub>（−4.7、−4.9、−10.1；Table 6）？

完整 CMB 的数字（−12.5、3.1σ，以及 CMB + SN 各行）不在本研究范围内：它们需要完整的
Planck 与 ACT 似然（likelihood）。DES-SN5YR 不在范围内：它的协方差（53.5 MB）超过 50 MB 的
单次下载上限。

## 2. 假设与判据

共同定义。
- Δχ²<sub>MAP</sub> = χ²<sub>min</sub>(w0waCDM) − χ²<sub>min</sub>(ΛCDM)，每个极小值都在论文的先验范围内用有界多起点
  优化（bounded multi-start optimisation）求得（w0 ∈ [−3, 1]，wa ∈ [−3, 2]，w0 + wa < 0；平坦先验（flat priors），
  因此 MAP 就是受约束的最大似然；w0 + wa < 0 以
  w0 + wa ≤ −10⁻⁹ 实施）。显著性：取 N 使双侧
  高斯尾概率等于 −Δχ²<sub>MAP</sub> 处的 χ²(2 dof) 尾概率（论文 Eq. 22）。
- 容差在此、在任何结果出来之前固定，对每种解读与每种组合都相同。
  Δχ² 容差 1.0 背后的误差预算（error budget）（写于任何结果之前）：论文把
  Δχ² 四舍五入到 0.1（±0.05）；要求优化器收敛到 0.01（见下文拟合有效性）；Aubourg 公式给出的 r<sub>d</sub>
  相对 CAMB 精确到 0.02%，在 DESI 的精度下（合并 BAO 尺度约 0.3%）
  使 χ² 变化远小于 0.1；仅 BAO 近似（忽略辐射，
  在 z = 2.33 处 E(z) 约 5×10⁻⁴）最多使 χ² 变化约 0.1；θ* 校准因子 K 是最大的
  未知量，只由报告的 K 检查（第 2 节最后一项）界定，余下的
  容差（约 0.7）分配给它以及 z* 上 CAMB 与拟合公式的差异。对 R1，
  0.3σ 的容差在近似高斯的二参数后验上覆盖同样的实现差异。
- **拟合有效性（fit validity）（评估任何判据之前必须满足）。** 每一次拟合，包括 ΛCDM 基线，
  都必须通过下面的收敛与一致规则。每一次 w0waCDM 拟合还要
  从其嵌套的 ΛCDM 最优点（w0 = −1，wa = 0）以及论文报告的点（论文中该组合的
  w0、wa 后验均值，Table 5 / Eqs. 23-24，其他参数取
  ΛCDM 最优值）出发，因此
  必须满足 χ²<sub>min</sub>(w0waCDM) ≤ χ²<sub>min</sub>(ΛCDM) + 10⁻³；并且每个极小值至少有 3 个起点
  在 0.01 内一致，只计已收敛的起点（一个起点在其最后一次 Nelder-Mead 运行
  于评估次数上限内达到容差时算作收敛；一致是指 χ² 一致，一致起点之间最大的参数
  距离 `x_spread`（以先验宽度为单位）会报告但不
  作要求，因为预期存在简并方向（degenerate directions））。`n_conv`、`n_agree`、`x_spread` 和 `n_ok`
  随每次拟合保存。任一检查不通过的拟合报告为拟合失败（不作为结果），并
  优先于其他一切进行调查。
- 每条判据报告为**已复现**（reproduced）或**未复现**（not reproduced）；R2 另有
  **有条件复现**（conditionally reproduced）（见下文）。失败时报告其大小和我们最好的
  解释；事后不改动容差。

**R1（仅 BAO，ΛCDM）。** 用平坦 ΛCDM 拟合 DESI DR2 BAO（全部示踪体（ALL tracers）），对 Ωm 和
h·r<sub>d</sub> 抽样（平坦先验 Ωm ∈ [0.01, 0.99]，h·r<sub>d</sub> ∈ [50, 150] Mpc）：|Ωm − 0.2975| ≤ 0.0026（0.3σ）且 |h·r<sub>d</sub> − 101.54 Mpc| ≤ 0.22 Mpc（0.3σ），使用
后验均值；并且我们的 1σ 误差（emcee 样本中央 68% 边缘区间的半宽，
即论文的约定）在 0.0086 和 0.73 Mpc 的 20% 以内。*预期：* 数据相同，
后验近似高斯，因此应当通过；如果失败，问题指向距离代码。
R1 链在烧入（burn-in）之后的长度必须 ≥ 50 个积分自相关时间（integrated autocorrelation times）τ（取各
参数中的最大值）；每个均值的蒙特卡罗误差为 σ/√N<sub>eff</sub>，其中
N<sub>eff</sub> = walkers × 烧入后步数 / τ，并且必须低于 0.05σ。

**R2（DESI + 压缩 CMB 先验）。** |Δχ²<sub>MAP</sub> − (−8.0)| ≤ 1.0，分别在以下两种解读下评估：
- 解读 A（`R2.reading_A_with_nu`）：Eq. 35 的 ωbc 均值约束 ωb + ωc + ων
  （间接的数值证据，计划 010 第 2 节），以及
- 解读 B（`R2.reading_B_without_nu`）：它约束 ωb + ωc（论文在 Eq. 2 旁给出的定义）。

总体：两者都通过 → 已复现；恰好一个通过 → 有条件复现（写明是哪种
解读；结果取决于先验的参数定义）；都不通过 → 未复现。
我们不按哪种解读能命中 −8.0 来选择解读。次要项，报告但不起决定作用：
w0、wa 后验均值对比 −0.43 ± 0.22 和 −1.72 ± 0.64（Eq. 24）；它们通过雅可比（Jacobian）
依赖于抽样参数（第 4 节）。

**R3（不用 CMB）。** 对单用 DESI（目标 −4.7）、DESI + Pantheon+（−4.9）和
DESI + Union3（−10.1）中的每一项：|Δχ²<sub>MAP</sub> − target| ≤ 1.0。三项都通过时 R3 为已复现；三项
也分别报告。

**K 检查（仅作诊断；只报告，绝不用来改动容差）。** θ* 校准因子 K 固定在
Planck 2018 参考点（第 4 节），并视为常数。报告：K 改变 θ* 的 ±1 个先验 σ 时
R2 中 Δχ²<sub>MAP</sub> 的变化，以及我们在第二个参考点上的 100θ* 的偏差
（仅作合理性检查（sanity check））。

### 补充 2026-11-16：R2-CAMB（T-022，计划 020），在任何拟合点的 CAMB 值出来之前预注册

*为什么。* 审稿人（第 6 节，第 1 点）发现，R2 在解读 A 与 B 之间的分歧与
θ* 校准误差的大小相当，而且 Planck 参考点与 R2 拟合点之间校准对宇宙学的依赖
尚未测量。用户于 2026-11-16 同意安装 CAMB（`camb` 2.0.5 装在项目虚拟环境中；不属于数据下载）。

*本补充之前已经看到的。* 2026-11-14 的结果（第 5 节）。来自一次速度测试：使用下列
设置的 CAMB，只在两个点上：Planck 参考点（100θ* = 1.04116，对比 Planck 2018 Table 1 中的 1.041085，
即 +7.5×10⁻⁵ 或 100θ* 的 +0.29 个先验 σ），以及同一点取
w0 = −0.8、wa = −0.5（100θ* = 1.04711；两处 r<sub>drag</sub> 均为 147.06 Mpc）；公式 θ* 没有在第二个
点上计算，所以没有看到参考点之外公式与 CAMB 的差异。选择这些变体时已知的含义：
绝对的 CAMB θ* 比锚定值恒定地高 +0.29σ，而第 5 节
显示较高的 θ* 会把解读 A 推向 −8（K + 1σ：−6.98），所以预期原始变体相对锚定变体
使 A 移动约 −0.1。因此两个变体都纳入下面的
结论。

*问题。* 当 θ* 来自 CAMB 而不是校准后的拟合公式时，解读 A 和 B 的 R2 判定是否改变？

*改变什么。* 只改 MAP 拟合中 χ²<sub>R2</sub> 的 CMB 先验项里的 θ*；R2 的次要
后验链（MCMC，Markov chain Monte Carlo，马尔可夫链蒙特卡罗）不重跑。BAO 距离、r<sub>d</sub>（Aubourg 公式）、先验均值和
协方差、两种解读（解读 A 保持 ων = Σmν/93.14 eV；CAMB 自己的 ων 在 ωbc 上相差约 10⁻⁶，
可以忽略，并刻意不去"修正"）、边界、起点（`n_starts` 个随机起点，随机种子
`PARAMS["seed"]` 与 R2 相同，嵌套的 ΛCDM 最优点，论文点）、有效性检查和
容差都保持本节预注册的样子。已有的可行性检查（feasibility check；Ω<sub>DE</sub> ≤ 0 或
非有限值 → χ² = ∞）在任何 CAMB 调用之前运行，因此可行域与 R2 相同。

- **θ*_CAMB。** camb 2.0.5（版本随结果保存），所有 `CAMBparams` 取包的
  默认值，除了：`set_cosmology(H0=H0, ombh2=ombh2, omch2=omch2, mnu=PARAMS["mnu"],
  num_massive_neutrinos=1, nnu=3.044, TCMB=2.7255, YHe=None)`（氦丰度取 CAMB 的 BBN（Big Bang nucleosynthesis，大爆炸核合成）默认值；简并质量谱（degenerate hierarchy）；
  Recfast 复合（recombination）；默认精度）以及 `set_dark_energy(w=w0, wa=wa,
  dark_energy_model="ppf")`；`camb.get_background`，θ* = `get_derived_params()` 中的
  `thetastar`/100。复合类和 BBN 预测器随结果保存。
- **锚定变体（anchored variant）（针对审稿人问题的主变体）。** θ* = K<sub>C</sub> · θ*_CAMB，常数
  K<sub>C</sub> 固定为使第 4 节 Planck 参考点（ωb = 0.022383，
  ωc = 0.12011，H0 = 67.32，Σmν = `PARAMS["mnu"]`，w0 = −1，wa = 0）处 100θ* = 1.041085，CAMB 设置相同。它保留
  原来的锚点，只替换校准对宇宙学的依赖。
- **原始变体（raw variant）。** θ* = θ*_CAMB，不缩放：当前 CAMB 的绝对 θ*（即当前 Cobaya + CAMB 会
  算出的值），不是"Planck 的 θ*"（Planck 2018 使用较旧的 CAMB 和 N<sub>eff</sub> = 3.046）。
- **规则。** 对每个变体，本节的 R2 规则不变：每种解读
  |Δχ²<sub>MAP</sub> − (−8.0)| ≤ 1.0，总体判定由两种解读按上文得出。
- **T-022 的结论。**
  - 只有当两个变体给出的各解读判定都与
    2026-11-14 运行相同（A 未复现，B 已复现）时，才是"R2 robust to the θ* calibration"（R2 对 θ* 校准稳健）。
  - 如果锚定变体改变了某个解读的判定，则为"R2 depends on the cosmology dependence of the θ* calibration"（R2 依赖于 θ* 校准对宇宙学的依赖）
    （写明是哪种解读）。
  - 如果只有原始变体改变某个判定，则为"R2 depends on the absolute θ* calibration (anchor)"（R2 依赖于 θ* 的绝对校准（锚点））。
  - 对有拟合失败（有效性检查）的变体为"Inconclusive"（无定论）。优先顺序：拟合
    全部有效的变体按上面它自己的条目评估，即使另一个变体
    无定论；"robust"（稳健）标签要求两个变体都有效。事后允许的只有：
    有文档、注明日期的程序错误修正；不改动 CAMB 精度设置、起点或容差。
  在任何情况下，2026-11-14 的 R2 判定都保持为记录在案的判定（它是预注册的）；
  本补充增加一个敏感度（sensitivity）结果及其解读，并不取代 R2。
- **诊断量（只报告）。** 在每种解读和每个模型的最优点上：公式
  （K）给出的 100θ* 减去锚定 CAMB 给出的值，以 100θ* 的先验 σ 为单位；Aubourg r<sub>d</sub> 与 CAMB
  `rdrag` 之比；每种解读在公式与每个 CAMB 变体之间 Δχ² 的变化；被可行性检查
  拒绝的试探点数目，以及另外被 CAMB 错误（χ² = ∞）拒绝的数目。

### 补充 2026-11-17：R2-CAMB-RD（T-030），在我们做任何用 CAMB r<sub>drag</sub> 的拟合之前预注册

*原因。* R2-CAMB 的独立审稿（第 6 节第 2 点）指出 R2-CAMB 仍用 Aubourg 等 2015 的 r<sub>d</sub> 公式，所以那次检查不是完全与 CAMB 一致的。T-030 还要求查明 DESI 的代码拿式 35 的 ωbc 均值与哪个量比较。*一手来源查证，2026-11-17（只读网页）：* 论文的 arXiv HTML（取回的文本中没有附录 A）、先验的来源 `cmbant/PlanckEarlyLCDM`（README 与两个 Cobaya yaml 文件：高斯的输入参数是 `thetastar`、`ombh2`、`omch2`，链中 `mnu` 固定为 0.06）以及 `CobayaSampler/bao_data`（只有 BAO 的均值与协方差文件）。在这些来源中没有找到 DESI 对压缩先验的配置；尚未查看：附录 A 的全文（PDF）、压缩方法的文献 [111]，以及 DESI 可能发布的链及其输入文件。所以这里问题仍未解决。用来源的 `gaussian_mixture` 跑 Cobaya，约束的是 ωb + ωc 对 0.14143，在 Σmν = 0.06 eV 时等于解读 A（0.14208 − 0.06/93.14 = 0.141436），且 Cobaya 的 `thetastar` 是 CAMB 的绝对 θ*：所以下面的变体中，原始-RD 加解读 A 最接近来源自己的配置。*写本补充前已看到的：* R2 与 R2-CAMB 的全部结果与两张审稿表（第 5、6 节；其中：在各最优点 `Background` 的 BAO 距离与 CAMB 相差小于 8×10⁻⁶，原始与锚定之差主要来自 N<sub>eff</sub> 3.044 与 3.046）、每个最优点的诊断 Aubourg r<sub>d</sub> / CAMB r<sub>drag</sub> = 0.99971–0.99972，以及审稿人自己用 CAMB r<sub>drag</sub> 与公式 θ* 的重拟（A 的 Δχ² 为 −6.48，B 为 −7.90，约 +0.10；我们没有重跑）。所以预期判定不变。

*问题。* θ* 与 r<sub>d</sub> 都来自 CAMB 时，R2 各解读的判定是否改变？

*改动。* 相对于 R2-CAMB，只改 BAO 项中的声视界：r<sub>d</sub> 取 CAMB 的 `rdrag`，与给出 θ* 的同一次 `camb.get_background` 调用（同样的设置，`camb_theta.py`）。BAO 距离 D<sub>M</sub>、D<sub>H</sub> 仍由 `astrolab.cosmo.Background` 计算（与 R2、R2-CAMB 相同）。与 R2-CAMB 一样有两个变体：**锚定-RD（anchored-RD）**（θ* = K<sub>C</sub> · θ*_CAMB，用 R2-CAMB 的 K<sub>C</sub>）与**原始-RD（raw-RD）**（θ* = θ*_CAMB）。两个变体中 r<sub>d</sub> 都不缩放（K<sub>C</sub> 只乘 θ*）；θ* 或 `rdrag` 非有限时拒绝该点并计数，与 R2-CAMB 中非有限 θ* 的处理相同。CAMB 调用现在在 BAO 项之前，所以拒绝计数与 R2-CAMB 的不可比较；调用 CAMB 之前的可行性检查与边界不变（CAMB 错误仍可能拒绝点，与 R2-CAMB 相同）。"相对于 R2-CAMB 同一变体"的移动用同一次运行中重跑的 R2-CAMB。其他一切（解读 A 与 B，ων = Σmν/93.14 eV，先验均值与协方差，边界，起点，种子，在任何 CAMB 调用之前的可行性检查，CAMB 错误的拒绝，有效性检查，容差）与 R2-CAMB 相同。不做 MCMC。

*规则，现在固定。* 每个变体用不变的 R2 规则（每种解读 |Δχ²<sub>MAP</sub> − (−8.0)| ≤ 1.0）。
- 只有两个变体都有效、且都保持记录在案的各解读判定（A 未复现，B 复现）时，才写"R2 对 r<sub>d</sub> 公式稳健"。
- 有效变体改变了某个解读的判定时，写"R2 依赖于 r<sub>d</sub> 公式（解读 X）"（可归因于 r<sub>d</sub>，因为 R2-CAMB 的两个变体都保持了记录在案的判定）。
- 拟合失败的变体写"无法判断（变体：拟合失败）"；有效的变体仍按自己的规则判定，"稳健"需要两个变体都有效。
在任何情况下，2026-11-14 的 R2 判定仍是记录在案的判定；这是一个敏感度结果。报告：每种解读与变体的 Δχ²<sub>MAP</sub>、它相对于 R2-CAMB 同一变体的移动，以及解读 A 与 −8.0 的差距。事后只允许有记录、有日期的错误修正。

*运行时间。* 完整运行会重跑 R1–R3、R2-CAMB 并加上这些拟合：总共约 2 小时（上次完整运行 5,259 s）；不取数据。开关：`PARAMS["camb_rd_check"]`（需要 `camb_check`）。

## 3. 数据（附大小估计）

文件大小来自 GitHub API 元数据（未下载），2026-11-14。全部通过 `ctx.http`
获取到系统缓存中（不进项目目录）。所需输入合计约 34 MB（33.9 MB，几乎全是 Pantheon+ 协方差），低于
200 MB 的研究预算；每个文件都低于 50 MB 的单次下载上限。

| 输入 | 来源（服务 / URL） | 选择条件 | 预估行数 / 大小 |
|---|---|---|---|
| DESI DR2 BAO 均值 | `raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt` | 全部 7 种示踪体 | 13 行，0.5 kB |
| DESI DR2 BAO 协方差 | `raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt` | | 13 × 13，2.5 kB |
| Pantheon+ 距离 | `raw.githubusercontent.com/CobayaSampler/sn_data/master/PantheonPlus/Pantheon+SH0ES.dat` | zHD > 0.01 | 文件中 1701 行（切割后更少），0.58 MB |
| Pantheon+ 协方差 | `raw.githubusercontent.com/CobayaSampler/sn_data/master/PantheonPlus/Pantheon+SH0ES_STAT+SYS.cov` | zHD > 0.01 对应的子矩阵 | 1701²，33.3 MB |
| Union3 | `raw.githubusercontent.com/CobayaSampler/sn_data/master/Union3/lcparam_full.txt` 与 `.../Union3/mag_covmat.txt` | 全部节点 | 约 22 个分箱节点（binned nodes），1.6 kB + 9.2 kB |
| 压缩 CMB 先验 | 论文 Appendix A, Eqs. 35-36（θ* 均值的 6 位数字取自 `cmbant/PlanckEarlyLCDM`） | 写在代码中 | 3 个数 + 3 × 3 |

仅用于探索（README 第 8 节）：DES-Dovekie（`DES-Dovekie_HD.csv` 0.11 MB，
`covtot_inv_000.npz` 6.2 MB）以及按示踪体分开的 DESI 文件（约 1.2 kB）。

## 4. 方法

- **背景（`astrolab/cosmo.py`，新的核心模块）。** 平坦 w0waCDM，暗能量用 CPL（Chevallier-Polarski-Linder）参数化；
  光子（T_CMB = 2.7255 K），N<sub>eff</sub> = 3.044，其中一个 0.06 eV 的有质量中微子（费米-狄拉克（Fermi-Dirac）
  密度积分）和两个无质量中微子；距离 D<sub>M</sub>、D<sub>H</sub>、D<sub>V</sub> 由数值积分得到。
  变量名把 ωb + ωc（`ombc`）与 ωb + ωc + ων（`omm`）区分开。
- **仅 BAO（R1、R3）。** 参数 Ωm（含中微子）与 h·r<sub>d</sub>；在 z ≤ 2.33 处中微子
  按物质处理，忽略辐射（E(z) 的相对误差约 5×10⁻⁴）。
- **r<sub>d</sub>（R2）。** Aubourg et al. 2015 (arXiv:1411.1074) Eq. 16 拟合公式（输入 ω<sub>cb</sub> 与 ων
  分开）；使用前已对照原文核对公式；并与论文
  Eq. 2 以及一个声速积分做交叉检查（仅数量级）。
- **θ*（R2）。** θ* = r<sub>s</sub>(z*)/D<sub>M</sub>(z*)，z* 取自 Hu & Sugiyama 1996，r<sub>s</sub> 由数值积分得到，
  再乘以常数 K，K 固定为使 Planck 2018 最佳拟合点处 100θ* = 1.041085
  （Planck 2018 VI, arXiv:1807.06209, Table 1, Plik best fit：ωb = 0.022383，ωc = 0.12011，
  H0 = 67.32；单一代码、单一精确点）。原型需要 K ≈ 1 + 1.3×10⁻³（计划 010
  第 4 节）。第二个点上的合理性检查（只报告）：同一张表的 CamSpec 列
  （后验均值 0.02229、0.1197、67.39；100θ* = 1.04106）。同一个最佳拟合点也用来
  对照 r<sub>drag</sub> = 147.049 Mpc 检查 r<sub>d</sub> 公式（Planck 使用 N<sub>eff</sub> = 3.046）。
- **CMB 先验（R2）。** 在 (θ*, ωb, ωbc) 上取高斯分布，协方差取 Eq. 36，均值
  (0.0104103, 0.02223, 0.14208)；ωbc 与 ωb + ωc + ων 比较（解读 A，其中 ων = Σmν/93.14 eV，
  与论文 Eq. 7 相同）或与 ωb + ωc 比较（解读 B）。R2 中的 BAO 距离使用完整背景
  （包括辐射与中微子），而不是 R1、R3 的晚期近似。
  抽样参数：H0、ωb、ωc（+ w0、wa），平坦先验 H0 ∈ [20, 100]，
  ωb ∈ [0.005, 0.1]，ωc ∈ [0.001, 0.99]。
- **超新星（R3）。** χ² 中绝对星等以解析方式边缘化（marginalised analytically）：
  χ² = ΔᵀC⁻¹Δ − (1ᵀC⁻¹Δ)²/(1ᵀC⁻¹1)。Pantheon+：zHD > 0.01，先取协方差子矩阵再
  求逆，D<sub>L</sub> 使用 zHD 与 (1+zHEL) 因子，列 `m_b_corr`（不是 `MU_SH0ES`）。Union3：
  分箱节点配 `mag_covmat.txt`，遵循 Cobaya 似然的列约定
  （使用前已对照其 `.dataset` 文件核对；Cobaya 只读取 `zcmb` 与 `mb`，并设
  zhel = zcmb）。
- **拟合（`astrolab/infer.py`，新的核心模块）。** 用有界多起点优化求 χ²<sub>min</sub>：
  至少 20 个随机起点，加上嵌套的 ΛCDM 最优点和论文的点；在
  单位缩放坐标中用 Nelder-Mead，并做打磨重启（polish restarts）；非有限值和先验范围外的点
  被拒绝（有效性检查见第 2 节）；用 emcee 求后验均值（R1、R2 次要项），
  以积分自相关时间检查收敛（烧入后链长至少
  50 τ）；后验均值连同其蒙特卡罗误差 σ/√N<sub>eff</sub> 一起报告。
- **测试。** 对 `cosmo`（极限、Planck 参考点、K）和 `infer`
  （解析边缘化对照暴力网格、Δχ² → σ 转换：12.5 → 3.1σ，
  8.0 → 2.4σ）做离线单元测试。
- **来自 CAMB 的 θ*（补充 2026-11-16）。** 需要 `camb`（不在基础安装命令中；没有它时把
  `camb_check` 设为 false）。R2-CAMB 见第 2 节；代码在 `camb_theta.py`，结果
  在 `results/r2_camb.json`；由 `PARAMS["camb_check"]` 开关（必须已安装 CAMB）。
- **已知局限。** 没有完整的 CMB 似然；R2 本身的 θ* 通过校准后的拟合公式得到，不是 CAMB
  （CAMB 只进入 R2-CAMB 敏感度检查，补充 2026-11-16）；Wilks 校准
  （Wiki `gap_regular`）在此与论文一样是假定的，只作探索（第 8 节）。

## 5. 结果（2026-11-14）

2026-11-14 的运行（`python -m astrolab run 002`，最终一次运行 1717 s；输入 33.9 MB 来自缓存）。网页：
[`web/index.html`](web/index.html)（`python -m astrolab serve`）。数字：`results/summary.json`。
每次拟合都通过了预注册的有效性检查（已收敛；至少 3 个起点在
0.01 内一致；χ²(w0waCDM) ≤ χ²(ΛCDM) + 10⁻³；Pantheon+ 在 zHD > 0.01 之后使用 1590 颗超新星）。

| 判据 | 我们的值 | 论文 | 判定 |
|---|---|---|---|
| R1 Ωm（仅 BAO，ΛCDM） | 0.2979 ± 0.0086（+0.05σ） | 0.2975 ± 0.0086 | 已复现 |
| R1 h·r<sub>d</sub> [Mpc] | 101.52 ± 0.73（−0.03σ） | 101.54 ± 0.73 | 已复现 |
| R2 解读 A（ωbc 均值 = ωb + ωc + ων） | Δχ² = −6.59（2.1σ） | −8.0（2.4σ） | 未复现 |
| R2 解读 B（ωbc 均值 = ωb + ωc） | Δχ² = −8.01（2.4σ） | −8.0（2.4σ） | 已复现 |
| R2 总体 | | | **有条件复现（解读 B）** |
| R3 单用 DESI | −4.65（1.7σ） | −4.7（1.7σ） | 已复现 |
| R3 DESI + Pantheon+ | −4.86（1.7σ） | −4.9（1.7σ） | 已复现 |
| R3 DESI + Union3 | −10.03（2.7σ） | −10.1（2.7σ） | 已复现 |

- R1 链：烧入后长度 99 τ，蒙特卡罗误差 0.02σ。
- R2 次要项（后验均值，解读 B）：w0 = −0.437 ± 0.226，wa = −1.69 ± 0.66，对比
  −0.43 ± 0.22 和 −1.72 ± 0.64（Eq. 24）；解读 A 给出 −0.48 ± 0.23 和 −1.55 ± 0.66。
- K 检查（诊断）：K = 1.001141；把 K 移动 θ* 的 ±1 个先验 σ，Δχ² 变化约 ±0.4
  （A：−6.98 / −6.21；B：−8.44 / −7.59）：K 的常数平移不能弥合 1.4 的差距，
  但 K 在拟合点上对宇宙学的依赖没有测量（见下面的发现）。第二个参考点：Δ(100θ*) = 3.8×10⁻⁵（0.15 个先验 σ）。
- **发现及其局限。** 解读 B 复现了 Δχ² 和后验均值；解读 A 差了
  1.4。判定按预注册记录（有条件复现，解读 B），并且
  不在事后（post hoc）切换解读。但这一分歧并不稳健（审稿人，第 6 节）：θ*
  校准使 Δχ² 每个 θ* 先验 σ 变化约 0.4，而它在
  参考点与拟合点（ωc 0.117-0.120）之间对宇宙学的依赖未经测量，可能合理地达到约 1σ，
  足以让解读 A 通过。解读 B 也并非干干净净就是"论文的约定"：正文定义
  ωbc = ωb + ωc，但 Eq. 2 把 ωbc 归一化到 0.1432，这等于 Planck 包含
  0.06 eV 中微子的 ωm。因此我们不对 DESI 先验采用哪种约定下结论；在拟合点上用 CAMB 检查
  θ*（T-022，需要用户同意安装 CAMB；已于 2026-11-16 同意，
  见第 2 节的 R2-CAMB 补充）能显示 R2 到底是否依赖于约定；只有一手来源才能说明 DESI 用的是哪种约定。

### R2-CAMB（补充 2026-11-16，T-022）

2026-11-16 的运行（`python -m astrolab run 002`，5259 s，camb 2.0.5；R1、R2、R3 和 K 检查
精确复现了 2026-11-14 的数字）。数字：`results/r2_camb.json`。

| 变体 | 解读 A：Δχ²<sub>MAP</sub>（相对公式的变化） | 解读 B：Δχ²<sub>MAP</sub>（变化） | 判定 |
|---|---|---|---|
| 公式，K（2026-11-14） | −6.59 | −8.01 | A 未复现，B 已复现 |
| CAMB 锚定（K<sub>C</sub> = 0.999928） | −6.59（−0.007） | −8.01（−0.002） | A 未复现，B 已复现 |
| CAMB 原始（参考点处 100θ* 为 1.041160） | −6.71（−0.119） | −8.13（−0.125） | A 未复现，B 已复现 |

- **结论（预注册规则）：R2 robust to the θ* calibration（R2 对 θ* 校准稳健）。** 两个变体都有效
  （每次拟合都已收敛，≥ 3 个起点一致，嵌套关系成立），并保持了各解读的判定。
- 诊断：在全部十二个最优点（公式、锚定、原始 × 解读 × 模型）上，校准后
  公式的 100θ* 与锚定 CAMB 相差 −0.012 到 −0.048 个先验 σ，因此 K 在
  参考点与拟合点之间对宇宙学的依赖，比审稿人认为合理的约 1σ 小约 20 倍。在每个最优点上，Aubourg r<sub>d</sub> 是 CAMB r<sub>drag</sub> 的 0.99971–0.99972
  （r<sub>d</sub> 不属于这次检查）。每次拟合中被拒绝的试探点：32–60 个不可行（大多是随机
  起点抽样），每次 ΛCDM 拟合中有一个 CAMB 错误（`CAMBError`），没有非有限值。
- 正如第 2 节事先披露所预期的，原始变体使两种解读都移动约 −0.12；
  解读 A 仍在容差之外 0.29。
- **这改变了什么。** 解读 A 与 B 之间的 R2 分歧不是 θ*
  校准造成的假象（artefact）：R2 确实依赖于压缩先验的 ωbc 约定。记录在案的 R2
  判定不变。
- **先验的来源（审稿人 2026-11-16，经我们核实；事后）。** 先验的来源
  `cmbant/PlanckEarlyLCDM` README（2026-11-16 阅读）：Cobaya `gaussian_mixture`，`input_params: ['thetastar', 'ombh2', 'omch2']`，均值 `[1.04103e-2, 0.02223, 0.1192]`，变换到 (θ*, ωb, ωb + ωc) 后复现了 DESI Eq. 36 协方差的每一位印出的
  数字以及它的 θ* 与 ωb 均值，但给出 ωb + ωc = 0.14143，而 Eq. 35 印的是 0.14208；
  差值 0.00065 正是 0.06 eV 对应的 ων（ωbc 的 0.53σ）。所以**解读 A 是来源先验的忠实版本**，
  解读 B 是把该先验的 ωbc 均值移动了 +0.53σ。结合
  Eq. 2（第 6 节，第 2 点），证据现在倾向于 A。在 A 下我们的 Δχ² 为 −6.59（公式）、−6.59
  （CAMB 锚定）、−6.71（CAMB 原始），审稿人估计用 CAMB 的 r<sub>drag</sub> 代替 Aubourg r<sub>d</sub>
  还会再变化约 +0.1：约 −6.6，对比论文的 −8.0。预注册判定仍为
  "conditionally reproduced (reading B)"（有条件复现（解读 B）），但 B 的吻合可能是巧合，也可能反映了
  DESI 代码如何使用该均值；没有 DESI 的似然配置我们无法判断（T-030）。

### R2-CAMB-RD（补充 2026-11-17，T-030）

2026-11-18 的运行（`python -m astrolab run 002`，5189 s，camb 2.0.5；R1、R2、R3、K 检查与 R2-CAMB
的数字与此前完全相同）。θ* 与 r<sub>d</sub> 都取自 CAMB（`rdrag` 来自同一次 `get_background` 调用）。
数字：`results/r2_camb.json`。

| 变体 | 解读 A：Δχ²<sub>MAP</sub>（相对 R2-CAMB 的移动；相对公式） | 解读 B：Δχ²<sub>MAP</sub>（相对 R2-CAMB 的移动；相对公式） | 判定 |
|---|---|---|---|
| CAMB 锚定-RD（anchored-RD） | −6.49（+0.103；+0.096） | −7.90（+0.107；+0.105） | A 未复现，B 复现 |
| CAMB 原始-RD（raw-RD） | −6.60（+0.102；−0.016） | −8.03（+0.106；−0.019） | A 未复现，B 复现 |

- **结论（预注册规则）：R2 对 r<sub>d</sub> 公式稳健。** 两个变体都有效（每个拟合都收敛，16–20 个起点一致，
  嵌套关系成立），并保持各解读的判定。每个拟合被拒绝的试验点：每个 ΛCDM 拟合 33 个不可行、
  1 个 CAMB 错误，每个 w0waCDM 拟合 48–49 个不可行，没有非有限值。
- CAMB 的 r<sub>drag</sub> 在每个解读与变体中都使 Δχ² 变化约 +0.10，与 R2-CAMB 审稿人的估计一致（用公式 θ*
  时 A 为 −6.48、B 为 −7.90，我们的锚定-RD 用锚定的 θ*，为 −6.49、−7.90；两种 θ* 在 Δχ² 上相差不到 0.01）。审稿之后（第 6 节）：这是常数缩放，
  每个最优点上 Aubourg 的 r<sub>d</sub> 都是 CAMB r<sub>drag</sub> 的 0.99971–0.99972（审稿人的离线脚本；在 Planck 参考点，
  约 −0.020% 是公式本身的误差，−0.007% 来自 N<sub>eff</sub> 3.044 对 3.046，其余随宇宙学参数变化），它对两种解读的作用相同，所以不能解释 A/B 的分歧。对原始-RD，
  相对公式的移动（−0.016、−0.019）是 θ*（约 −0.12）与 r<sub>d</sub>（约 +0.10）相抵的结果。
- 解读 A 与论文 −8.0 的差距：1.51（锚定-RD）和 1.40（原始-RD）。解读 A 下的原始-RD 最接近当前
  Cobaya + CAMB 运行评估该先验的方式（第 2 节；它用 N<sub>eff</sub> = 3.044，而先验的链很可能用 3.046）：**−6.60**。
- **这改变了什么。** 判定都不变（"稳健"的意义是窄的：公式与 CAMB 的 r<sub>d</sub> 差别小到无关紧要）：θ* 与 r<sub>d</sub> 都取自 CAMB 时，解读 A 仍给出约 −6.5 到 −6.6，只有解读 B
  与 −8.0 吻合。DESI 代码拿哪个量与式 35 的均值比较仍未解决（2026-11-17 的一手来源查找没有找到 DESI
  的配置；第 2 节），在解读 A 下 Δχ² 剩下的约 1.4 从何而来也仍未解决（这是 R2-CAMB-RD 运行时的状态；随后 T-041 找到了 DESI 的配置，见下一小节）。

### DESI 对压缩先验的配置（T-041，事后，2026-11-18）

只读页面（没有下载链）。DESI 公开的 DR2 宇宙学发布（`data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/`）
包含"DESI BAO + CMB-compressed-theta-ombh2-ombch2"在 ΛCDM（`base`）与 w0waCDM（`base_w_wa`）下的 Cobaya 配置
（`chain.updated.yaml`，链接见英文版；ΛCDM 文件的相应行相同）：
- 似然（likelihood）`CMB_standard_compression_PR4` 的观测量（observables）是 `thetastar, ombh2, ombch2`，均值
  0.01041027、0.02223208、0.14207901，协方差给到 9 位有效数字（ωbc 为 1.48841714 × 10⁻⁶），它的 `input_params`
  只有 `ombh2` 和 `omch2`，所以观测量 `ombch2` 应是似然由它们构造的；
- `omch2` 是导出参数（derived parameter），定义为 `omm*(H0/100)**2 - mnu / 93.14 - ombh2`，即不含中微子密度；
  `mnu` 固定为 0.06；CAMB 1.5.4，一个有质量中微子，N<sub>eff</sub> = 3.044。

所以似然接收 ωb 与 ωc，但不接收 ων：**按配置的证据，解读 B 是 DESI 的约定**。似然的 Python 源码不公开，
构造 `ombch2` 的那一行没有看到，因此不能排除它在内部加上一个常数 ων（固定 0.06 eV 时为 0.000644），那就是解读 A。
我们的解读 B 复现了 −8.0（公式为 −8.01，CAMB 各变体为 −7.90 到 −8.13），这使 B 成为可能性大的解读。
事后；记录的判定"有条件复现（解读 B）"保持不变。

仍未解决的是先验均值本身。来源链 `cmbant/PlanckEarlyLCDM` 给出 ωb + ωc = 0.14143，而 DESI 的似然（名为"PR4"）
用 0.14208，高 0.00065（0.53σ），恰好是 0.06 eV 的 ων。DESI 的均值是来自不同的输入，还是在压缩这一步加上了
ων，从这些文件无法判断。论文为压缩引用文献 [111]，这里没有确认是哪篇：arXiv HTML 在参考文献与附录 A 之前
就中断了，PDF 又超过读取页面工具的大小上限。未查看：附录 A 正文、文献 [111]。

## 6. 审稿意见（独立子智能体，2026-11-14）

审稿人只看了 README 第 1-4 节、代码、结果、Lean 论证及其
引文 / 类型 / 内容对照表，以及论文。分诊（triage）（已核实 = 我们对照代码、结果或
论文检查过）：

| # | 要点 | 已核实 | 处理 |
|---|---|---|---|
| 1 | R2 的 A/B 分歧与 θ* 校准误差大小相当：K ± 1σ 使 Δχ² 变化约 0.4；在 K + 1σ 时解读 A 仅差 0.02 就落在容差内；K 在拟合点上对宇宙学的依赖未经测量（第二个点在 Δωc = 4×10⁻⁴ 处已偏离 0.15σ） | 是 | 作为局限接受；解读措辞放软（第 5 节）；CAMB 检查登记为 T-022（需要用户同意）。测试不再断言 K 检查的数值，只断言其有效性。 |
| 2 | Eq. 2 把 ωbc 归一化到 0.1432 = 包含 ων 的 Planck ωm，所以论文本身指向解读 A；B 并非干干净净就是"论文的定义" | 是（0.02236 + 0.1202 + 0.00064 = 0.1432） | 接受；已修改 README、日志、Wiki、结论条目中的措辞。 |
| 3 | 单用 DESI 的 w0wa MAP 位于 wa = −3 先验边缘附近（wa = −2.72）；Δχ² 及其 Wilks 校准依赖于先验范围（prior box） | 是 | 先验范围与论文相同，所以复现仍成立；已在 `gap_regular`（Wiki）和开放问题中注明。 |
| 4 | Wilks 校准在任何地方都没有检验（所有 σ 都来自 χ²(2)） | 是 | 开放问题（第 7 节）：零假设模拟（null-hypothesis mocks）；这正是 Wiki 中的 GAP `gap_regular`。 |
| 5 | 单用 DESI 的额外起点用的是论文的 68% 上限 wa = −1.34，而不是后验均值 | 是 | 无害（只是一个起点）；在此注明。 |
| 6 | 对 emcee 而言，N<sub>eff</sub> = walkers × steps / τ 偏乐观 | 是 | R1 的余量很大（蒙特卡罗误差 0.02σ，对比 0.05σ 的上限）；接受。 |
| 7 | 10 个 Pantheon+ 校准星（calibrators）在 zHD > 0.01 下保留了下来；Cobaya 很可能也保留它们（吻合：−4.86 对比 −4.9） | 部分（计数已核实；Cobaya 未离线检查） | 作为局限接受：未核实 Cobaya 的确切切割；我们保持预注册的切割。 |
| 8 | K 检查的拟合用了 10 个起点，而不是 ≥ 20 | 是 | 已修正（20 个起点）并重跑。 |
| 9 | Lean：`mod_sig` 依靠 Eq. 22 的单调性推广了一个引用的数值；`Challenged` 是从 "not trivially dismissed" 命名的；`gap_regular` 可以提到先验截断 | 是 | 已添加文档字符串（docstrings）和 Wiki 注释；判定不变。 |

没有发现会改变判定的代码错误；判据按预注册执行（README
第 1-4 节自提交 88cdacb 以来未变，该提交早于首次使用数据；截至 2026-11-14，
即 2026-11-16 的 R2-CAMB 补充之前）。

### 审稿，R2-CAMB（独立子智能体，2026-11-16）

审稿人看了 README 第 1-4 节（含 R2-CAMB 补充）、代码和结果，没有看
第 5-7 节；它用 camb 做了一些小型离线检查。

| # | 要点 | 已核实 | 处理 |
|---|---|---|---|
| 1 | 先验的来源（`cmbant/PlanckEarlyLCDM` README（2026-11-16 阅读）：Cobaya `gaussian_mixture`，`input_params: ['thetastar', 'ombh2', 'omch2']`，均值 `[1.04103e-2, 0.02223, 0.1192]`）精确变换为 Eq. 36，但其 ωb + ωc 均值为 0.14143，不是 0.14208；差值就是 ων（0.00065）。解读 A 是来源先验；B 把均值移动了 +0.53σ | 是：我们自己读了 README 并重算了变换（协方差 −1.19288、−94.0008、1488.417 ×10⁻⁹） | 接受；第 5 节与 Wiki 中的解读已修订（事后，已标注）。DESI 代码拿哪个量与 0.14208 比较，需要 DESI 的似然配置：登记为 T-030。判定不变。 |
| 2 | R2-CAMB 保留了 Aubourg r<sub>d</sub>；改用 CAMB 的 r<sub>drag</sub> 后，公式 θ* 的 Δχ² 变为 −6.48（A）、−7.90（B），即约 +0.10 | 部分：我们的诊断在每个最优点给出 Aubourg/CAMB = 0.99971，一致；重新拟合是审稿人做的，我们没有重跑 | 作为局限接受；在预注册检查之外；完全与 CAMB 一致的重跑随 T-030 进行。 |
| 3 | `cosmo.Background` 给出的 BAO 距离在 R2 最优点上与 CAMB 相差 < 8×10⁻⁶ | 未重跑 | 已记录；不采取行动。 |
| 4 | 原始/锚定之间的偏移（+0.29σ）几乎全部来自 N<sub>eff</sub> 3.044 对比 3.046（CAMB 取 3.046 时参考点给出 1.041089）；原始变体可能更接近先验 θ* 的计算方式，因此公式 R2 从其锚点带有 −0.29σ 的 θ* 偏差 | 部分（与事先披露一致；3.046 的数值未重跑） | 接受：两个变体已共同决定结论；原始变体使 Δχ² 变化 −0.12，不改变任何判定。 |
| 5 | 功效低：判定翻转需要约 0.5σ 的依赖宇宙学的 θ* 误差；这项检查测得 ≤ 0.05σ。它说明校准没有问题，但没有说明 A 为什么差 1.4 | 是 | 接受；已在第 5 节说明。 |
| 6 | 规则按预注册执行；补充在运行前唯一的一处改动使其更严格 | 是 | 无。 |
| 7 | 如果锚定变体无效而原始变体翻转，代码会给出 "depends on the absolute θ* calibration" | 是 | 不接受：这正是预注册的优先顺序（有效变体按其自身规则评估）；这种情况也没有发生。 |

### 审稿，R2-CAMB-RD（独立子智能体，2026-11-18）

给子智能体 README 第 1–4 节、第 6 节的表格、代码与结果文件（不给第 5 节）；用缓存的 DESI 文件做了小型
离线检查，没有重跑拟合。没有改变标签的错误；json 支持结论。处理：

| # | 意见 | 已核实 | 处理 |
|---|---|---|---|
| 1 | 代码与补充一致（r<sub>d</sub> 是同一次 `get_background` 调用给出的 `rdrag`，K<sub>C</sub> 只缩放 θ*，拒绝点计数，相对 R2-CAMB 的移动取自同一次运行，标签）；在保存的 8 个 RD 最优点上重算 χ²，与 json 完全相同 | 是（重跑审稿人的脚本：每个最优点差为 0） | 不处理。 |
| 2 | +0.10 的移动是 r<sub>d</sub> 的常数缩放（数字来自审稿人的离线脚本，没有保存在 `results/` 中）：每个最优点上 Aubourg / CAMB = 0.999712–0.999720；在固定参数下换 r<sub>d</sub>，不重新拟合就给出 Δχ² +0.103（锚定-RD，A），重新拟合后也是 +0.103 | 是 | 写入第 5 节。 |
| 3 | 0.029% 的来源：在 Planck 参考点，CAMB 的 `rdrag` 在 N<sub>eff</sub> = 3.044 时为 147.059 Mpc，3.046 时为 147.049（Planck 公布值 147.049），公式为 147.020；所以约 −0.020% 是公式本身的误差，−0.007% 来自 N<sub>eff</sub>。"锚定-RD"是混合的：θ* 锚定到 Planck 参考点，r<sub>d</sub> 没有（按预注册） | 是 | 写入第 5 节。 |
| 4 | 中微子：Σmν = 0.06 eV 时 CAMB 的 ων 为 6.449 × 10⁻⁴，Σmν/93.14 给出 6.442 × 10⁻⁴（ωbc 先验的 0.018σ）；Σmν 固定，所以没有 Σmν–r<sub>d</sub> 简并（degeneracy）传播 | 是 | 不处理。 |
| 5 | r<sub>d</sub> 对两种解读的作用相同（锚定-RD +0.103 / +0.107），所以不能解释 A/B 的分歧；检验的功效（power）低（使 A 翻转需约 −0.4，B 约 ±0.9），只检验了公式对 CAMB 的缩放，不是一般的 r<sub>d</sub> 系统误差 | 是（移动量） | **接受**；第 5 节按这种窄的意义解读"稳健"。 |
| 6 | 对 RD 变体，`dchi2_shift_vs_formula` 混合了两处改动：原始-RD 的 −0.016 是 θ*（−0.12）与 r<sub>d</sub>（+0.10）相抵 | 是 | 第 5 节以相对 R2-CAMB 的移动为主，并写明分解。 |
| 7 | RD 最优点上没有保存 r<sub>d</sub> 诊断（补充没有要求） | 是 | 不处理；第 2 条的比值记录在此。 |
| 8 | 拒绝点计数符合预期（每个 ΛCDM 拟合一个 CAMB 错误，没有非有限值） | 是 | 不处理。 |
| 9 | "解读 A 下的原始-RD 最接近来源的配置"只部分成立：原始-RD 用 N<sub>eff</sub> = 3.044 与 CAMB 2.0.5，而先验的链很可能用 3.046（R2-CAMB 原始变体的偏移） | 部分（N<sub>eff</sub> 的差别是；链的设置是审稿人的推断） | **接受**；第 5 节改为"最接近当前 Cobaya + CAMB 运行评估该先验的方式"。 |

## 7. 开放问题

- 压缩先验（Eq. 35）的 ωbc 约定：论文的代码拿哪个量与它
  比较？一手来源（作者的 Cobaya 配置，或
  压缩论文 ref. [111] 中的定义）能说明 DESI 用的是哪种约定；在拟合点上用 CAMB 检查 θ*（T-022；安装 CAMB
  需要用户同意，README 第 4 节没有计划这一点；已于 2026-11-16 同意，
  见第 2 节的 R2-CAMB 补充）能显示 R2 是否依赖于它。2026-11-16 已回答：
  分歧对 θ* 校准稳健（第 5 节，R2-CAMB），所以 R2 确实依赖于约定。
  先验的来源链与解读 A 吻合（第 5 节，审稿人；事后）；剩下的问题是
  DESI 代码拿哪个量与 0.14208 的均值比较，以及如果是 A，Δχ² 中剩下的约 1.4 从何
  而来（T-030）。R2-CAMB-RD（2026-11-18）排除了 r<sub>d</sub> 公式这一来源：θ* 与 r<sub>d</sub> 都取自 CAMB 时，
  解读 A 为 −6.49 到 −6.60。2026-11-18 部分回答（T-041，事后，第 5 节）：DESI 公开的链配置表明是解读 B（似然接收不含 ων 的 ωb 与 ωc；其源码不公开）。
  仍未解决：DESI 的均值为何比来源链的 ωb + ωc 高 0.00065（附录 A 正文与文献 [111] 尚未读到：PDF 超过读取页面工具的大小上限）。
- Wilks 校准（Wiki `gap_regular`）：在 DESI + 压缩 CMB 的 ΛCDM 最佳拟合下模拟 Δχ² 分布，
  并与 χ²(2) 比较。
- Δχ² 的逐个去掉示踪体（leave-one-tracer-out）敏感度（`drop_z`），以及把 DES-Dovekie 作为第三个超新星样本。
- 先验边缘：单用 DESI 的 w0waCDM MAP 位于 wa = −2.72，靠近 wa = −3 的先验边界，因此它的
  Δχ² 及其 Wilks 校准依赖于先验范围（与论文相同的范围）。

## 8. 对话探索

编程智能体如何在不碰 `results/` 的前提下回答关于本研究的"如果……会怎样"问题
（规则：AGENTS.md 第 2 节）。

| 旋钮（`PARAMS`） | 含义 | 安全范围 | 只用缓存，还是需要新数据（大小）？ |
|---|---|---|---|
| `drop_z` | 要去掉的 BAO 有效红移列表（逐个去掉示踪体） | 取自均值文件的值：0.295、0.51、0.706、0.934、1.321、1.484、2.33 | 只用缓存 |
| `sn_zmin` | Pantheon+ 最小 zHD | 0.01-0.1 | 只用缓存 |
| `mnu` | 中微子质量和 [eV]，一个有质量态 | 0.06-0.3 | 只用缓存 |
| `n_starts` | 每次拟合的随机起点数 | ≥ 10（更少会削弱有效性检查） | 只用缓存 |
| `r2_mcmc`、`k_check` | 运行 R2 后验链 / K 检查 | true、false（false：快得多） | 只用缓存 |
| `camb_check` | 运行 R2-CAMB 检查（补充 2026-11-16）；需要已安装 `camb`（不在基础安装命令中） | true、false（false：快得多，不需要 camb） | 只用缓存 |
| `camb_rd_check` | 同时运行 R2-CAMB-RD（补充 2026-11-17：r<sub>d</sub> 取自 CAMB 的 `rdrag`）；需要 `camb_check` | true、false | 只用缓存 |
| `r1_steps`、`r2_steps` | 链长 | 要达到预注册精度需 ≥ 4000 / ≥ 6000 | 只用缓存 |

- 带覆盖值重跑：`python -m astrolab explore 002 --tag <topic> --set KEY=VALUE`
  （输出在 `explore/<date>-<topic>/`，不入库；使用
  `--set r2_mcmc=false --set k_check=false` 约 1.5 分钟，全部运行约 25 分钟）。列表以
  JSON 传入，例如在 bash 中 `--set 'drop_z=[2.33]'`。
- `run.py` 未涵盖的分析：写一个带 `def main(ctx)` 的脚本 `explore/<name>.py`，用
  `python -m astrolab explore 002 --tag <topic> --script explore/<name>.py` 运行（例如 Wilks
  模拟，或 DES-Dovekie：通过 `ctx.http` 获取 `sn_data/master/DES-Dovekie/DES-Dovekie_HD.csv` 0.11 MB 和
  `covtot_inv_000.npz` 6.2 MB）。
- 结果文件与键（`results/summary.json`）：`R1`（`posterior.Om`、`posterior.hrd`、
  `checks`、`verdict`），`R2`（`reading_A_with_nu`、`reading_B_without_nu`：`dchi2`、`sigma`、
  `lcdm`、`w0wa`、`posterior`、`verdict`；`overall`、`K`、`K_check`），`R3`（`desi`、
  `desi_pantheonplus`、`desi_union3`：`dchi2`、`sigma`、`verdict`；`overall`），`params`、`targets`。
- 示例问题：
  - "去掉 Lyman-α 点后这种偏好还在吗？" -> `--set 'drop_z=[2.33]' --set r2_mcmc=false --set k_check=false`。
  - "如果中微子质量是 0.1 eV 会怎样？" -> `--set mnu=0.1`。
  - "这里的 Δχ² 真的服从 χ²(2) 分布吗？" -> 在 `explore/` 中写一个模拟脚本。
- 改变我们认识的发现写进 `log.md`（以及 Wiki 文章），在分支上进行。
