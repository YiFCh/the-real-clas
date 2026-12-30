# 16｜手写一个有停止条件的 Agent

**独写入口**　[让手写执行器在下一次读取之前停住](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

把第 15 课的单次查单变成可停止的多轮执行器。先用建议列表代替模型，18 再把每次观察交还模型。

**首版跟练**　写 count(trace)，只统计 query_order 与 query_eta 两种实际成功的动作。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

while 每轮重查条件。初值 2 进入两次，变 0 后退出。下标 -1 取末项，加号连接列表。elif 相当于在上一条 if 不成立时再问一次。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-16/experiment.py`

```text
[1, 0]
0
[1, 0, 3]
```

## 从业务要求推到程序

从 start 写清三个来源，问题来自客户，身份与允许订单来自服务端，额度来自应用。step 入场先扣一次，解析失败也算。先查编号，再查动作是否相同，合成 or 后编号重复直接停止。成功才把原建议和回执按顺序追加。运行例子第一次剩 1，第二次剩 0，trace 只含一次 query_order 和重复。

[本课实现](../../../workbench/loop.py)　`python -m workbench.loop`

**故障实验**　用新编号再提完全相同的动作。若只比较编号，就会多查询一次。再将上限设为零，连第一条建议也不应读取。

**交付边界**　这里预算统计工具尝试，最后一次成功也可能因用完额度停在额度耗尽。需要看 trace 和回执判定业务成败。

## 首版分题练习

1. 基础　为什么先扣再解析？
2. 模仿　把第二轮换成预计到达时间。
3. 跟练　写 count(trace)，只统计 query_order 与 query_eta 两种实际成功的动作。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　区分工具次数和模型请求次数。

原第 3 题可用于熟悉接口。正式独写改交[本课新题](practice.md)，验收命令以新题为准。

[分题参考与面试追问](../../../solutions/lesson-16/README.md) · [技术复核](../../../reviews/lesson-16.md)

17 给写操作另建确认流程，模型建议不能直接改业务数据。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 17](../lesson-17/README.md)

## V2 · 让停止条件在读取之前生效

14 和 15 交付的是单条约定。本次将它们作为参数传进来。17 会把涉及写入的确认放到只读循环之外。

[打开分步程序](steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　为什么不能先取完所有建议

`python courses/03-agent-development/lesson-16/steps.py pull`

iter 返回迭代器，每次 next 才取下一项。双参数版第二个值只在耗尽时返回。真实来源可能在读取时调用模型，转换成 list 会提前取完，甚至永远不结束。

```text
m1
m2
结束
```

### 2　一个额度究竟能取几项

`python courses/03-agent-development/lesson-16/steps.py boundary`

无默认值的 next 在没有下一条时抛 StopIteration。break 退出最近一层循环。这里先看 left 再取，最后一行是测试探针，证明 b 留在流里。改成 for 内部才判额度，观察哪条被多读。

```text
a 0
未消费 b
```

### 3　换编号还会执行相同动作吗

`python courses/03-agent-development/lesson-16/steps.py effect`

r2 的编号没有重复，但业务动作相同。r1 正相反。两个检查只要一个命中就停。动作键用元组，列表不能作为集合成员。

```text
False True
True False
False False
```

### 4　坏建议为什么也扣次数

`python courses/03-agent-development/lesson-16/steps.py charge`

模型已返回内容，计算资源已花掉。扣费点放在收到建议之后、解析之前。把扣减移到 break 之后会高估余额。

```text
澄清 1
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-16/README.md#v2)
