# S03｜用条件边重放手写循环 · 参考

[题面](../../courses/03-agent-development/lesson-S03/README.md) · [独立实现](work.py) · [回归样例](../../courses/03-agent-development/lesson-S03/check.py)

choose 只选路。空队列进入收尾。invoke 后取 session。未知名和缺参都进入需澄清且无工具回执。

**故障定位**　将 START 改为固定执行，空队列会访问不存在的第零项。恢复条件边。

**面试与追问**　如何验证迁移无回归？比较全状态、回执与实际调用数，不能只看最终文本。

从仓库根运行 `python -m reviews.workshop S03` 仅检查参考解。
