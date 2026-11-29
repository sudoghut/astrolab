# 029 · 计划：过大来源记录的摘要格式（T-071）

登记 2026-11-29 · 待办 T-071 · 来源 T-021（研究 012）

## 1. 问题

研究 012 的正式运行向 Gaia DR3 发了 235 次 `source_id IN (...)` 查询，来源记录（provenance）即使用 T-033 的模板格式（templated-v1）仍有 9.9 MB：可变参数就是 469,041 个 `source_id`，模板格式无法再压缩。结果文件应在 1 MB 以下、5 MB 为警告线（AGENTS.md 1.1）。用户 2026-11-29 在对话中选择方案 A：在核心库里压缩，完整文件留在缓存目录，入库文件不再能单独逐字还原这些查询。

## 2. 设计

- **触发条件**：只在正式运行（`study.run`）中，且模板格式仍超过 `SIZE_WARN_BYTES`（1 MB）时启用；小记录与探索运行不变（探索输出不入库）。
- **完整文件**：模板格式的全文按原字节写到缓存目录 `provenance_full/<研究 id>/<文件名>-<generated_at>.json`（`write_bytes`，不做换行转换，所以记录的 sha256 与文件字节一致）。
- **摘要格式**（`templated-v1-digested`）：保留每条记录、每个字段、模板与 `defaults`；可变参数不少于 `DIGEST_MIN_PARAMS`（100）个的记录，用 `request_params_digest` = {count、参数以换行连接后的 sha256、first、last} 代替 `request_params`。文件头 `digested_from` 记完整文件相对于缓存目录的位置（不含本机路径）、sha256、字节数与阈值。
- **还原**：`expand(doc, full=text)` 先用 `matches_digest` 核对（字节 sha256 一致即通过；否则逐条比较内容与指纹，容许换行符被改写），再展开完整文件；没有 `full` 时报错并给出位置。
- **保留字段**：`request_params_digest` 加入 `_RESERVED`，原始记录里出现它时不做压缩。

## 3. 不做的事

- 不改模板格式本身，不改 `COMPACT_ABOVE_BYTES`，不改任何研究的取数。
- 不对已入库的其他研究文件做转换（研究 004 的 `provenance_r5.json` 约 1.0 MB，没有超过警告线后再触发的必要）。

## 4. 检查

`tests/test_provenance.py`：写出摘要时归档完整文件且字节 sha256 与记录一致；位置是相对路径、文件里没有临时目录路径；每条记录的非请求字段保留；`expand(..., full=)` 还原到原始记录；没有 `full` 时报错；改动一个参数或一个字段的完整文件被拒绝；换行符改写后仍能核对；低于 1 MB 或没有归档位置时不生成摘要；短参数列表在摘要中保持原样。研究 012 的 `provenance.json` 由运行自己的记录（缓存副本）生成，并核对 `expand(摘要, full=归档文件) == expand(原记录)`。

## 执行记录

- 2026-11-29：实现与测试（`astrolab/provenance.py`、`astrolab/study.py`、`tests/test_provenance.py`）；研究 012 的 `results/provenance.json` 改为摘要格式（146 kB，234/237 条为指纹，完整文件 10,405,257 字节在缓存目录）。随研究 012 的 PR #58 走双闸审查。
