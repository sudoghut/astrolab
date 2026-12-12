# 研究日志（research log）· 零预设 Z00 · 总纲

按时间倒序追加：做了什么、发现什么、走过哪些死路（dead ends）、下一步。
术语第一次出现时，在括号中注明英文原文。

## 2026-12-12

- 创建研究文件夹（T-098，计划 030）。按用户决定，零预设系列的 README 中英合写（一段英文接一段中文），不另设 `README.zh.md`；`AGENTS.md` 与 `tests/test_bilingual_readmes.py` 相应加入系列例外。
- 文献核实（literature verification）（子智能体只读，读原始页面，2026-12-12）：
  - CODATA 2022（NIST CUU 页面）：G = 6.674 30(15) × 10⁻¹¹ m³ kg⁻¹ s⁻²（相对标准不确定度 2.2 × 10⁻⁵）；c = 299 792 458 m/s（精确）；斯特藩–玻尔兹曼常数（Stefan–Boltzmann constant）5.670 374 419… × 10⁻⁸ W m⁻² K⁻⁴（精确）[V]。
  - IAU 2012 决议 B2（IAU Transactions XXVIIIB，doi:10.1017/S1743921315005463，第 38 页）：天文单位（AU, astronomical unit）"149 597 870 700 m exactly" [V]。
  - IAU 2015 决议 B3（Prša 等，arXiv:1510.07674v1，HTML）：R⊙ = 6.957 × 10⁸ m、S⊙ = 1361 W m⁻²、L⊙ = 3.828 × 10²⁶ W、T_eff⊙ = 5772 K、(GM)⊙ = 1.327 124 4 × 10²⁰ m³ s⁻²（名义值，按定义精确）；文中引用的实测 TSI 为 1361 (±1) W m⁻²（2σ）[V]。期刊出处 AJ 152, 41 未在 arXiv 页面上核对。
  - Kopp & Lean 2011（GRL 38, L01706）：2008 年太阳活动极小期的总太阳辐照度（TSI, Total Solar Irradiance）1360.8 ± 0.5 W m⁻²（误差类型未写明）；摘要读自 NASA ESPO 转载页（出版社页面 403）[V，来源为转载]。
  - Connelly 等 2012（Science 338, 651）：富钙铝包体（CAI, Calcium–Aluminium-rich Inclusion）年龄 4567.30 ± 0.16 Myr（误差类型未写明，按 C2 视作 1σ）[V]。
  - Jaffey 等 1971（Phys. Rev. C 4, 1889）：U-238 半衰期 (4.4683 ± 0.0024) × 10⁹ yr，U-235 (7.0381 ± 0.0048) × 10⁸ yr（统计误差）[V]。
  - **更正**：Lee 等 2020（PRL 124, 101101，arXiv:2002.11761）的 52 μm 是实验的最小间距，强度为引力级别的汤川项（Yukawa interaction）在 95% 置信度下被限制到 < 38.6 μm 的力程；计划中"检验到约 52 μm"改为"间距小至 52 μm"。
  - **更正**：Rainville 等 2005（Nature 438, 1096）的结果为 1 − Δ(mc²)/E = (−1.4 ± 4.4) × 10⁻⁷（原先记成 +1.4）。
  - Bertotti、Iess 与 Tortora 2003（Nature 425, 374）：γ = 1 + (2.1 ± 2.3) × 10⁻⁵ [V]。
  - 光行差常数（constant of aberration）κ = 20.495 52″（USNO Circular 163，IAU 1976 常数系统，导出常数第 14 项；该体系后被 IAU 1997/2000 取代）[V]，留给 Z11 使用。
- 写出 README 第 1–4 节（总纲 v1，预注册）与 `framework.yaml`。排除法按用户要求先设计暂行工作方法（2.5），在实际单元中再定稿。
