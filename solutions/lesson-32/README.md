# 32｜V2 从授权问答到断点审批 · 参考

[题面](../../courses/07-delivery/lesson-32/README.md) · [独立实现](work.py) · [回归样例](../../courses/07-delivery/lesson-32/check.py)

综合走查单、检索。更换 service 的 day 参数再发同一问题。审计和工单按 id 对照，重复提交仍为一行。

**故障定位**　试着在请求体加入 shop，应 422。重开服务时仅复制工单库，漏掉检查点库，确认必须失败。

**面试与追问**　恢复后为何还要查库？快照不能证明当前授权，角色和时间都可能变化。

从仓库根运行 `python -m reviews.workshop 32` 仅检查参考解。
