# TODO · 待办清单（to-do list）

所有要做的事先登记在这里再动手。规则见 `AGENTS.md` 第二条"待办清单"，设计见 [006 号计划](design/006-plan_todo-list-and-done-log-mechanism.md)。完成或放弃的条目移到 [DONE.md](DONE.md)。

条目格式：`- [ ] **T-NNN** 标题 · 登记 YYYY-MM-DD`（`NNN` 为三位数字，不足补零；标题中不要出现 ` · ` 或 ` — `），后面按需加 `· 截止 YYYY-MM-DD`、`· 分支 名称`、`· 计划 […](design/…)`、`· 前置 T-NNN`、`· 来源 T-NNN`（多个编号用 `、` 分隔）；简单任务在子条目 `计划：` 里写步骤，进度与说明写在 `备注：` 里。新编号取 `TODO.md` 与 `DONE.md` 中最大编号加 1，永不复用。

## 进行中（Doing）

- [ ] **T-098** 从零建构的天文学：工作计划与第 0 章地基（研究 013） · 登记 2026-12-12 · 分支 feat/t098-ground-up-astronomy-plan · 计划 [030](design/030-plan_ground-up-astronomy-certainty-ledger-and-frontier-from-direct-observations.md)
  - 备注：2026-12-12 计划草案已写，按用户澄清加入"消解假设"（第 2.5 节）；排除法的工作方式先与用户讨论几轮、试做再定（D6）；等待用户对 D1–D5 的决定；之后按计划第 5 节推进（文献核实、账本 Lean 格式与测试、研究骨架、Wiki 首页）。

## 下一步（Next）

按优先级排序，最重要的在最上面。

## 待办池（Backlog）

未排序，暂不安排的事都放这里，新条目加在末尾。工作中发现、但不属于当前分支的问题也登记在这里，并写明 `来源 T-NNN`；其他条目不必写来源。
