# 18｜把真实模型接到手写循环并定位错答

程序查了 A7，模型却多说一句明天到。让程序分别交付建议、观察、候选回答与判定。

**先试写**　写 exact(row,text)，按 measure.CASES 同样格式判断三个字段完全正确且无多余键，返回布尔值。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

all 要求每项都成立。列表乘整数重复元素，本课只重复不可变的布尔值。null 转成 None 后仍要查键是否存在。内部函数 ask 会记住外层的 client 和 mode，和 12 传入 fetch 的用法一致。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-18/experiment.py`

```text
False
[False, False]
{"id": null}
True
False
```

## 从业务要求推到程序

按 [SDK 网关](../../../workbench/sdk.py) → [两轮执行](../../../workbench/agent.py) → [评分](../../../workbench/measure.py) 依次读。第一轮给两个工具，固定重放中 step 把 c17 与未发货写入消息，函数本身不返回回执。第二轮不再提供工具，模型收到四条消息。先比工具名，再比单号，再比答复与工具，最后用独立标准事实复核。四项都真才通过。字段题先查键、再查类型、最后比较值。and 遇到假即停止，避免取缺键。

[本课实现](../../../workbench/replay.py)　`python -m workbench.replay`

**故障实验**　把 scripted 第二次回复改为已发货，前两项仍真，后两项失败。再把工具换成预计到达，原文照抄也未必答对问题。

**交付边界**　默认重放。参看[真实实验与限制](../../../workbench/model.md)。--local 指定本机，--live 只在自行核准百炼预算后用，最多两次模型请求，无自动重试。不记录令牌。

## 独立交付

1. 基础　为何缺键不能只用 get？
2. 模仿　把工具换成 query_eta。
3. 独立　写 exact(row,text)，按 measure.CASES 同样格式判断三个字段完全正确且无多余键，返回布尔值。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　把同义答复单列人工核对。

把第 3 题写入 `answers/18.py`，运行 `python -m reviews.workshop 18 answers/18.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-18/README.md) · [技术复核](../../../reviews/lesson-18.md)

G01 将成功回执变成 LangChain 消息和图状态。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 G01](../lesson-G01/README.md)
