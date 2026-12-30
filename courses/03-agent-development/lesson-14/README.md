# 14｜给模型两种选择，逐层读回工具请求

先看模型能看见什么。发给它的是名称、用途和参数约束，业务表仍然只在程序里。

**先试写**　写 fresh(messages)，检查每条助手消息的请求结构，缺少 order_id、未知工具、重复编号或坏结构返回 False，全通过返回 True。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

OpenAI 官方 SDK 把消息封装成对象。沿用 11 的 model_dump，exclude_none=True 省去缺省空值。这一步只实例化消息，不请求网络。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-14/experiment.py`

```text
蓝
assistant
None
```

## 从业务要求推到程序

先写 describe 的最内层参数表。required 表示必填，additionalProperties 为假限制多余字段。proposal 模拟助手，外面 c1 用于配对，里面 arguments 仍是文本。读回时先单独判字典，再判角色。两种错误同样停止，才用 or 合并，左边为真时不会求右边的 get。read 只返回 id、name、raw，不能据此声称查过订单。

[本课实现](../../../workbench/protocol.py)　`python -m workbench.protocol`

**故障实验**　把 tool_calls 改成空列表或两项。此路由每轮只处理一个建议，数量错误在访问下标前停止。

**交付边界**　结构说明不能替代程序校验。额外参数、未知名和越权留给分发器，调用编号只在本次会话内使用。

## 独立交付

1. 基础　id 与 order_id 有何差别？
2. 模仿　把 query_order 改成 query_eta。
3. 独立　写 fresh(messages)，检查每条助手消息的请求结构，缺少 order_id、未知工具、重复编号或坏结构返回 False，全通过返回 True。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　两次同订单不同编号，是否同一动作？

把第 3 题写入 `answers/14.py`，运行 `python -m reviews.workshop 14 answers/14.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-14/README.md) · [技术复核](../../../reviews/lesson-14.md)

接[第 15 课](../lesson-15/README.md)跑通一次执行和回执，再给调用加上限。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 15](../lesson-15/README.md)
