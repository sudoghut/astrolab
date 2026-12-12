# TODO · 待办清单（to-do list）

所有要做的事先登记在这里再动手。规则见 `AGENTS.md` 第二条"待办清单"，设计见 [006 号计划](design/006-plan_todo-list-and-done-log-mechanism.md)。完成或放弃的条目移到 [DONE.md](DONE.md)。

条目格式：`- [ ] **T-NNN** 标题 · 登记 YYYY-MM-DD`（`NNN` 为三位数字，不足补零；标题中不要出现 ` · ` 或 ` — `），后面按需加 `· 截止 YYYY-MM-DD`、`· 分支 名称`、`· 计划 […](design/…)`、`· 前置 T-NNN`、`· 来源 T-NNN`（多个编号用 `、` 分隔）；简单任务在子条目 `计划：` 里写步骤，进度与说明写在 `备注：` 里。新编号取 `TODO.md` 与 `DONE.md` 中最大编号加 1，永不复用。

## 进行中（Doing）

- [ ] **T-098** 零预设天文学系列：工作计划与总纲研究 Z00 · 登记 2026-12-12 · 分支 feat/t098-z00-framework · 计划 [030](design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md)
  - 备注：2026-12-12 计划 030 定稿并合并（PR #106）：每个独立研究单独成为一个研究，另设总纲研究 Z00（`013-z00-zero-assumption-framework`），系列定名零预设、代号 `z`；2026-12-12 加入对话线（计划第 3.4 节）与教学大纲 v0（第 3 节）。2026-12-12 在本分支开工：排除法定为暂行工作方法（`provisional-v1`，用户决定在实际单元中定稿，不在 Z00 试做），D2–D4 按建议采纳，系列文档中英合写（D8）；Z00 预注册完成（总纲 v1，草稿 PR #109）。下一步：账本规格与代码、Z00 实现、Wiki 手册首页。

## 下一步（Next）

按优先级排序，最重要的在最上面。

## 待办池（Backlog）

未排序，暂不安排的事都放这里，新条目加在末尾。工作中发现、但不属于当前分支的问题也登记在这里，并写明 `来源 T-NNN`；其他条目不必写来源。
- [ ] **T-099** 缓存测试 test_prune_skips_entry_used_since_snapshot 偶发失败 · 登记 2026-12-12 · 来源 T-098
  - 备注：2026-12-12 全量 `pytest -x` 中失败一次，单独重跑与整文件重跑均通过；可能与文件修改时间（mtime）精度或 Dropbox 同步时序有关，待查。
