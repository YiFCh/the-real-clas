# 14｜给模型两种选择，逐层读回工具请求

**独写入口**　[拆开助手消息，拒绝重复编号和假参数](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

先看模型能看见什么。发给它的是名称、用途和参数约束，业务表仍然只在程序里。

**首版跟练**　写 fresh(messages)，检查每条助手消息的请求结构，缺少 order_id、未知工具、重复编号或坏结构返回 False，全通过返回 True。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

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

## 首版分题练习

1. 基础　id 与 order_id 有何差别？
2. 模仿　把 query_order 改成 query_eta。
3. 跟练　写 fresh(messages)，检查每条助手消息的请求结构，缺少 order_id、未知工具、重复编号或坏结构返回 False，全通过返回 True。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　两次同订单不同编号，是否同一动作？

原第 3 题可用于熟悉接口。正式独写改交[本课新题](practice.md)，验收命令以新题为准。

[分题参考与面试追问](../../../solutions/lesson-14/README.md) · [技术复核](../../../reviews/lesson-14.md)

接[第 15 课](../lesson-15/README.md)跑通一次执行和回执，再给调用加上限。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 15](../lesson-15/README.md)

## V2 · 把一次建议逐层拆到可验证的参数

13 的 lookup 接收可信账号与字段。现在把不可信的助手建议转换成这两个只读字段之一，身份仍由服务端给出。15 再组装可追踪的回执。

[打开分步程序](steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　工具名藏在哪一层

`python courses/03-agent-development/lesson-14/steps.py layers`

列表允许多个建议。这里的 r3 用来匹配回执，arrival 才是动作。去掉外层方括号后数据变成字典，不能继续按位置取值。先查容器，再查数量，最后才取第一项。

```text
list 1
r3 arrival
```

### 2　字典里的参数为什么还要再解一次

`python courses/03-agent-development/lesson-14/steps.py inner`

SDK 已把消息转为对象，arguments 仍然是字符串。传给 loads 的参数来自函数描述，返回值未必是字典。把内容改成 []，在访问 parcel 之前先判断容器。

```text
str
dict F4
```

### 3　两个相同键如何被悄悄覆盖

`python courses/03-agent-development/lesson-14/steps.py collision`

普通解析已经丢失 F4。object_pairs_hook 指定一个函数，解析器会把尚未合并的键值对列表交给它，再把它的返回值当成该层对象。此处 list 只用于观察，正式版应当在回调里检查重复并返回字典。

```text
{'parcel': 'K7'}
[('parcel', 'F4'), ('parcel', 'K7')]
```

### 4　同一单号可以有几次调用

`python courses/03-agent-development/lesson-14/steps.py scope`

集合记录会话用过的调用编号。相同的业务编号 F4 可以先查发货再查送达。把 F4 放入集合会错杀第二条合法请求，校验函数擅自修改集合也会让重放判断混乱。

```text
r3 True F4
r4 False F4
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-14/README.md#v2)
