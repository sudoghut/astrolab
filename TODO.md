# TODO · 待办清单（to-do list）

所有要做的事先登记在这里再动手。规则见 `AGENTS.md` 第二条"待办清单"，设计见 [006 号计划](design/006-plan_todo-list-and-done-log-mechanism.md)。完成或放弃的条目移到 [DONE.md](DONE.md)。

条目格式：`- [ ] **T-NNN** 标题 · 登记 YYYY-MM-DD`（`NNN` 为三位数字，不足补零；标题中不要出现 ` · ` 或 ` — `），后面按需加 `· 截止 YYYY-MM-DD`、`· 分支 名称`、`· 计划 […](design/…)`、`· 前置 T-NNN`、`· 来源 T-NNN`（多个编号用 `、` 分隔）；简单任务在子条目 `计划：` 里写步骤，进度与说明写在 `备注：` 里。新编号取 `TODO.md` 与 `DONE.md` 中最大编号加 1，永不复用。

## 进行中（Doing）

- [ ] **T-106** Wiki 图示设计语言与研究 014 第 3 节配图 · 登记 2026-12-23 · 分支 docs/z11-sec3-figures · 计划 [031](design/031-plan_wiki-figure-design-language-and-animated-svg-figures.md)
  - 备注：2026-12-23 设计语言、`figstyle.py`、技能 `wiki-figures` 与第 3 节样稿 6 张已完成，草稿 PR #116，等用户审阅样稿；其他节与其他零预设文章的配图另行登记。

## 下一步（Next）

按优先级排序，最重要的在最上面。

## 待办池（Backlog）

未排序，暂不安排的事都放这里，新条目加在末尾。工作中发现、但不属于当前分支的问题也登记在这里，并写明 `来源 T-NNN`；其他条目不必写来源。
- [ ] **T-099** 缓存测试 test_prune_skips_entry_used_since_snapshot 偶发失败 · 登记 2026-12-12 · 来源 T-098
  - 备注：2026-12-12 全量 `pytest -x` 中失败一次，单独重跑与整文件重跑均通过；可能与文件修改时间（mtime）精度或 Dropbox 同步时序有关，待查。
