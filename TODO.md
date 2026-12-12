# TODO · 待办清单（to-do list）

所有要做的事先登记在这里再动手。规则见 `AGENTS.md` 第二条"待办清单"，设计见 [006 号计划](design/006-plan_todo-list-and-done-log-mechanism.md)。完成或放弃的条目移到 [DONE.md](DONE.md)。

条目格式：`- [ ] **T-NNN** 标题 · 登记 YYYY-MM-DD`（`NNN` 为三位数字，不足补零；标题中不要出现 ` · ` 或 ` — `），后面按需加 `· 截止 YYYY-MM-DD`、`· 分支 名称`、`· 计划 […](design/…)`、`· 前置 T-NNN`、`· 来源 T-NNN`（多个编号用 `、` 分隔）；简单任务在子条目 `计划：` 里写步骤，进度与说明写在 `备注：` 里。新编号取 `TODO.md` 与 `DONE.md` 中最大编号加 1，永不复用。

## 进行中（Doing）

- [ ] **T-100** 零预设 Z11：天空的几何与时间（第一个主线单元） · 登记 2026-12-12 · 分支 feat/t100-z11-sky-geometry-and-time · 计划 [030](design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md)
  - 计划：按总纲 v1 与 `new-study` 技能建研究（`astrolab new z11-...`，中英合写 README）；开工前核实 K01、K02 的 [U] 证据（实验室对光速恒定与各向同性的检验）；预注册目标：恒星的相对位置与周日、周年运动，由恒星位置自己测得的光行差加光速推出天文单位（不用 IAU 导出常数）；写出 `ledger/` 与 `results/ledger.json`；双闸；与用户讨论排除法是否在本单元首次用到。

## 下一步（Next）

按优先级排序，最重要的在最上面。

## 待办池（Backlog）

未排序，暂不安排的事都放这里，新条目加在末尾。工作中发现、但不属于当前分支的问题也登记在这里，并写明 `来源 T-NNN`；其他条目不必写来源。
- [ ] **T-099** 缓存测试 test_prune_skips_entry_used_since_snapshot 偶发失败 · 登记 2026-12-12 · 来源 T-098
  - 备注：2026-12-12 全量 `pytest -x` 中失败一次，单独重跑与整文件重跑均通过；可能与文件修改时间（mtime）精度或 Dropbox 同步时序有关，待查。
