# 17｜把人工确认绑定到具体动作

坐席刚批准创建工单，提交时单号变了。要拒绝被换掉的动作。

**先试写**　写 valid(saved, submitted, now)，只检查完全相等和未到 expires。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

整数 1 与 True 比较相等。is 要求同一个对象，确认位必须是布尔真。copy 只适合本例的扁平字段。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-17/experiment.py`

```text
True
True
True
```

## 从业务要求推到程序

从实际写入倒推检查。服务端保留 saved，界面交回 submitted。先查明确确认和当前权限，再比对原始草稿，当前人、截止时间、动作与订单归属依次检查。第 99 秒通过，第 100 秒已经过期。

[本课实现](../../../workbench/approval.py)　`python -m workbench.approval`

**故障实验**　仅修改 submitted 的单号。若两边指向同一个可变字典就无法发现修改。保持服务端快照独立。

**交付边界**　授权判断只给出许可，持久化和防重放要交给 S04、26。当前只允许创建工单。

## 独立交付

1. 基础　为什么要保存原件？
2. 模仿　把当前身份换为 mei。
3. 独立　写 valid(saved, submitted, now)，只检查完全相等和未到 expires。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　模型提出取消怎么办？

把第 3 题写入 `answers/17.py`，运行 `python -m reviews.workshop 17 answers/17.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-17/README.md) · [技术复核](../../../reviews/lesson-17.md)

18 将真实模型接入只读路径，确认仍独立。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 18](../lesson-18/README.md)
