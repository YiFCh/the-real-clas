# 16｜手写一个有停止条件的 Agent · 参考

[题面](../../courses/03-agent-development/lesson-16/README.md) · [独立实现](legacy.py) · [回归样例](../../courses/03-agent-development/lesson-16/regression.py)

失败也耗资源。第二轮改名并换编号，两种工具各执行一次。计数只认两个登记动作。模型和工具应分别限额。

**故障定位**　用新编号再提完全相同的动作。若只比较编号，就会多查询一次。再将上限设为零，连第一条建议也不应读取。

**面试与追问**　为何框架的最大步数不够？图的一个节点可以调用多次接口，预算必须检查到具体动作之前。

从仓库根运行 `python -m reviews.workshop 16` 检查教师演示与独立参考。

## V2

[题面](../../courses/03-agent-development/lesson-16/practice.md) · [参考程序](work.py) · [行为检查](../../courses/03-agent-development/lesson-16/check.py)

把 next 和 decode 放进两个很窄的 try，避免把工具内部的 ValueError 当成模型格式错误。先判额度再拉取，给解码器传递当时已用编号的副本。最后一条失败时保留回执，避免把业务失败误报成额度耗尽。

**面试追问**　为什么限制图步数仍会超额？节点内部可能多次调用模型或工具。应按被消耗的资源设置不同的计数点，保留每次尝试的证据。

`python -m reviews.workshop 16` 单独核对教师材料。
