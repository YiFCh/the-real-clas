# A02｜用标准输入输出接通订单进程

把 A01 换成单独启动的进程。最难发现的回归是远端挂了，本地仍返回旧答案。

**先试写**　写 admit(who, key, seen, left)，仅北店 lin 的新编号且尚有额度返回 True，who 为二元组。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

stdio 指标准输入和输出。sys.executable 是当前解释器的路径，参数逐项传给子进程。PIPE 收集输出，communicate 等退出，0 是正常退出码。SDK 替我们处理管道与消息格式，不能往协议的标准输出打印日志。

[打开实验](experiment.py)　`python courses/06-advanced/lesson-A02/experiment.py`

```text
7 0
```

## 从业务要求推到程序

先把服务端限制在林的北店专用进程，主体由后端注入。逐个排除身份不符、坏参数、重复编号和额度为零。c1 首次调用前把 1 扣到 0，wait_for 给发现与执行合计 15 秒，超时会请求取消。取出未发货后填回 c1。再发同一编号先命中去重，不能多启动一次。

[本课实现](../../../workbench/remote.py)　`python -m workbench.remote`

**故障实验**　让子进程直接退出，确认收到工具不可用。换回 SERVER，用新编号验证恢复。传 B2 时即使客户端通过，服务端仍返回不可查询。

**交付边界**　跨进程增加启动开销。这里每次重启且使用可信单用户配置，多租户不能把同一专用进程共享给其他人。超时也计费于内部额度。

## 独立交付

1. 基础　读出两层超时
2. 模仿　换成预计到达工具
3. 独立　写 admit(who, key, seen, left)，仅北店 lin 的新编号且尚有额度返回 True，who 为二元组。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　给每个会话独立的计数器

把第 3 题写入 `answers/A02.py`，运行 `python -m reviews.workshop A02 answers/A02.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-A02/README.md) · [技术复核](../../../reviews/lesson-A02.md)

A03 换会话后，哪些信息允许保留？

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-06.md) · [下一课 A03](../lesson-A03/README.md)
