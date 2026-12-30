# G02｜一次扣费后并行读取两个摘要

同时取订单和物流，坐席只扣一次组合查询额度。

**先试写**　写 read(lag) 返回 A7 的 [summary,left]，初始额度 1。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

线程池 submit 接收函数与参数，result 等待返回。LangGraph 可以调度同一轮的独立同步节点。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-G02/experiment.py`

```text
2
```

## 从业务要求推到程序

reserve 在分叉之前更新 left。状态节点写 status，子图只接触 Shipping 的键，写 eta。汇总的起点列表要求两路都结束。lag 取 0 或 0.03 交换完成次序，两次结果都应为未发货 / 待更新。

[本课实现](../../../workbench/parallel.py)　`python -m workbench.parallel`

**故障实验**　让两个分支都写 left，框架无法确定以哪个为准。恢复单一扣减点。

**交付边界**　lag 大于 0.05 是注入的超时标记，真实 I/O 仍要使用 S02 的期限。

## 独立交付

1. 基础　为何先扣额度？
2. 模仿　改 lag 为 0。
3. 独立　写 read(lag) 返回 A7 的 [summary,left]，初始额度 1。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　物流超时还能显示哪些事实？

把第 3 题写入 `answers/G02.py`，运行 `python -m reviews.workshop G02 answers/G02.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-G02/README.md) · [技术复核](../../../reviews/lesson-G02.md)

S04 处理需要跨进程等待的工单审批。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 S04](../lesson-S04/README.md)
