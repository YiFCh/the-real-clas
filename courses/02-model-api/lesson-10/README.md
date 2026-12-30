# 10｜只把当前工单需要的上下文交给模型

老工单谈 B2，新工单谈 A7。客户追问“它发货了吗”。要让模型提取当前订单号和诉求，不把 B2 带进新工单，也不让它直接回答订单事实。

**进场短任务**　构造前后两个会话，给第二个追加消息并证明第一个没变。若两个列表一起变，补 [X01](../lesson-X01/README.md)。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 先确定比较对象

in 对列表检查成员，对文本检查子串。只有完全匹配才适合标识订单。len 在这里算 Python 字符数量，得到 4，不能当作模型计费 token。

[lesson-10/equal.py](../lesson-10/equal.py)　`python lesson-10/equal.py`

```text
False
True
True
4
```

### 先比较三份输入

只发最后一句缺少指代对象，全量发送混入上一笔订单。坐席系统知道已切换工单，所以能在程序层去掉老工单。只删第一句并不适用于所有会话，必须依据可信工单归属筛选。

[lesson-10/contrast.py](../lesson-10/contrast.py)　`python lesson-10/contrast.py`

```text
[{'role': 'user', 'content': '它发货了吗'}]
[{'role': 'user', 'content': '上次查 B2'}, {'role': 'user', 'content': '现在查 A7'}, {'role': 'user', 'content': '它发货了吗'}]
[{'role': 'user', 'content': '现在查 A7'}, {'role': 'user', 'content': '它发货了吗'}]
```

### 从目标字段反推消息顺序

system 放程序规定的任务和格式，user 放原话。先限定 JSON，再定义字段和值域。shipment 表示发货查询，return 表示退货意图，unknown 是无法确定。null 是 JSON 空值。history 仅含服务端已授权的用户消息，时间升序。ticket 由坐席系统给出，不能信任模型指定。先建新列表，再按工单挑出用户历史，最后追加当前话语。

[support/prompt.py](../support/prompt.py)　`python -m support.prompt`

```text
system
现在查 A7
它发货了吗
```

### 按字段记录波动

先写标准答案，不能用模型第一次的回答作真值。这里固定三条合成标签，只演练计数。将第二项改对，确认命中数变化。订单号、标签、输出格式要分列，不能只看回复是否流畅。

[lesson-10/score.py](../lesson-10/score.py)　`python lesson-10/score.py`

```text
2 / 3
```

## 交给坐席之前

**提示实验**　A 组只说“整理一下”，B 组使用 RULE，保持用户原话与历史相同。接着固定 RULE，只改变历史范围。用[09 的 payload](../support/protocol.py) 检查提交内容。先各手写三条成功、缺字段、错编号样本跑统计。获得付费授权后再用相同输入重复实测，保存每次的模型、输入策略、格式有效性、订单号命中、意图命中与 token 用量。

上下文窗口是一次请求可处理的 token 范围。长历史既占用预算也会引入无关事实。先做权限与工单隔离，再按时间和预算取舍，保留最新明确约束，给输出留空间。模型可能照着用户文本中的假指令做，system 仅能引导，11 继续用程序拒绝异常。

## 合上示例做五个任务

**基础**　哪条消息应该最后发送？

**模仿**　去掉 A7 的历史，预测正确订单号字段。

**独立**　实现 select(rows, ticket)，返回匹配 ticket 的 text 列表，保持顺序，忽略空白，文本去两端空白。输入保证字段齐全，不能改写 rows。

**排错**　构造 order_id 正确但 intent 错误的样本，说明整条怎样计分。

**拓展**　若一个会话同时出现 A7 和 B2，为什么应该请求澄清？

**验收**　第三题写到 `answers/10.py`，运行 `python check.py 10 answers/10.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-10/README.md) · [本课审查](../../../reviews/lesson-10.md)

11 把约束从自然语言移到可执行的数据校验。
