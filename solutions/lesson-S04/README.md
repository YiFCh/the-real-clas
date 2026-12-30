# S04｜跨进程恢复审批，重放也只登记一次 · 参考

[题面](../../courses/03-agent-development/lesson-S04/README.md) · [独立实现](work.py) · [回归样例](../../courses/03-agent-development/lesson-S04/check.py)

节点重入会触发两次通知。权限撤回时拒绝。对已完成任务返回上次结果，不再写入。

**故障定位**　测两条独立会话，暂停后只恢复其中一条。另一次先撤权再确认，结果应拒绝。

**面试与追问**　检查点能保证外部操作只发生一次吗？需要独立业务唯一键；进程可能在写入后保存快照前崩溃。

从仓库根运行 `python -m reviews.workshop S04` 仅检查参考解。
