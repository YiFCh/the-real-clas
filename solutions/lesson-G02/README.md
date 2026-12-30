# G02｜一次扣费后并行读取两个摘要 · 参考

[题面](../../courses/03-agent-development/lesson-G02/README.md) · [独立实现](work.py) · [回归样例](../../courses/03-agent-development/lesson-G02/check.py)

先扣避免竞争。零延迟仍保留固定输出顺序。超时只保留订单状态。

**故障定位**　让两个分支都写 left，框架无法确定以哪个为准。恢复单一扣减点。

**面试与追问**　并行适用什么条件？输入已齐全且无依赖；合并不能按完成快慢选择事实。

从仓库根运行 `python -m reviews.workshop G02` 仅检查参考解。
