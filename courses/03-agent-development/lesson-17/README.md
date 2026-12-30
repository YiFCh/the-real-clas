# 17｜把人工确认绑定到具体动作

**独写入口**　[从被批准的快照重新核对当前权限](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

坐席刚批准创建工单，提交时单号变了。要拒绝被换掉的动作。

**首版跟练**　写 valid(saved, submitted, now)，只检查完全相等和未到 expires。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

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

## 首版分题练习

1. 基础　为什么要保存原件？
2. 模仿　把当前身份换为 mei。
3. 跟练　写 valid(saved, submitted, now)，只检查完全相等和未到 expires。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　模型提出取消怎么办？

原第 3 题可用于熟悉接口。正式独写改交[本课新题](practice.md)，验收命令以新题为准。

[分题参考与面试追问](../../../solutions/lesson-17/README.md) · [技术复核](../../../reviews/lesson-17.md)

18 将真实模型接入只读路径，确认仍独立。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 18](../lesson-18/README.md)

## V2 · 把确认与当前业务条件绑在一起

16 的循环只读。写工单会改变业务数据，需要一次明确、可撤回、会过期的确认。S04 学习恢复流程，26 再验证持久化防重。

[打开分步程序](steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　把原件复制一份为何仍会被改

`python courses/03-agent-development/lesson-17/steps.py alias`

copy 只复制外层。a 和原件仍引用同一个 target。deepcopy 会递归复制这份只包含普通数据的结构，适合在展示前保留快照。数据库并发一致性仍靠事务。

```text
N5 K4
```

### 2　版本 1 和同意是同一件事吗

`python courses/03-agent-development/lesson-17/steps.py type`

字典比较使用值相等，1 和 True 在这种比较下相等。已知结构可以分别检查整数位置的实际类型。不能用 bool('false') 判断是否确认。

```text
True
False
```

### 3　确认截止秒是否算在内

`python courses/03-agent-development/lesson-17/steps.py deadline`

expires 是第一个不可用的时刻，当前时间由服务端提供。两台机器时钟不同会造成边界争议，实际系统要统一时间来源。

```text
59 True
60 False
61 False
```

### 4　为什么同意后还会拒绝

`python courses/03-agent-development/lesson-17/steps.py refresh`

等待确认期间订单可能已发货。即使页面原样送回版本 3，也不能把它当作当前版本。重新读到 4 时提示用户复核新状态。

```text
3 3 True
3 4 False
```

对照项目 [Store.decide](../../../projects/desk/store.py)。项目用状态快照做最小演示，若允许状态变回原值还应加入单调递增的版本号。

[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-17/README.md#v2)
