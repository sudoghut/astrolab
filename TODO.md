# TODO · 待办清单（to-do list）

所有要做的事先登记在这里再动手。规则见 `AGENTS.md` 第二条"待办清单"，设计见 [006 号计划](design/006-plan_todo-list-and-done-log-mechanism.md)。完成或放弃的条目移到 [DONE.md](DONE.md)。

条目格式：`- [ ] **T-NNN** 标题 · 登记 YYYY-MM-DD`（`NNN` 为三位数字，不足补零；标题中不要出现 ` · ` 或 ` — `），后面按需加 `· 截止 YYYY-MM-DD`、`· 分支 名称`、`· 计划 […](design/…)`、`· 前置 T-NNN`、`· 来源 T-NNN`（多个编号用 `、` 分隔）；简单任务在子条目 `计划：` 里写步骤，进度与说明写在 `备注：` 里。新编号取 `TODO.md` 与 `DONE.md` 中最大编号加 1，永不复用。

## 进行中（Doing）

- [ ] **T-098** 零预设天文学系列：工作计划与总纲研究 Z00 · 登记 2026-12-12 · 分支 feat/t098-zero-assumption-plan · 计划 [030](design/030-plan_zero-assumption-astronomy-series-framework-certainty-ledger-and-assumption-resolution.md)
  - 备注：2026-12-12 计划 030 定稿并合并（PR #106）：每个独立研究单独成为一个研究，另设总纲研究 Z00（`013-z00-zero-assumption-framework`），系列定名零预设、代号 `z`；排除法的工作方式先与用户讨论几轮、试做再定；D2–D4 待 Z00 预注册前确认。2026-12-12 加入对话线（计划第 3.4 节）与教学大纲 v0（第 3 节）。下一步按计划第 5 节在新分支上推进（文献核实、排除法讨论、Z00 骨架与预注册、账本规格与代码、Wiki 手册首页）。

## 下一步（Next）

按优先级排序，最重要的在最上面。

## 待办池（Backlog）

未排序，暂不安排的事都放这里，新条目加在末尾。工作中发现、但不属于当前分支的问题也登记在这里，并写明 `来源 T-NNN`；其他条目不必写来源。
