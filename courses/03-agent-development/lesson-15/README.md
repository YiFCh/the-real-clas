# 第 15 课：自己实现 Agent 的工具调用

**完成目标：** 不用 LangGraph，理解并实现「模型提出工具请求 → 程序执行 → 结果交回模型」的过程。

本课只需要这一页。以下代码是同一个完整示例，按顺序读，不需要跳到其他讲义。使用已配置的 PyCharm 和 Python 3.14 环境。示例只使用标准库，不联网、不收费。

## 一、先看需求

用户问：「A7 订单发货了吗？」模型没有订单数据，所以它建议程序调用查单函数。Python 查询后把结果返回给模型。

```text
用户提问 → 模型选择工具 → Python 检查并执行 → 工具返回结果 → 模型回答
                         └── 本课的开发目标 ──┘
```

下面 1–5 步都是一份程序的组成部分，依次在同一个文件中运行。你也可以在 PyCharm 一次性打开已写好的 `examples/step05_simple.py` 对照，无需在多个文件间切换。先理解代码，再做第二部分的独立作业。

### 1. 定义工具：程序能做哪些事情？

我们先给客服助手两个只读能力：查发货状态、查预计到达时间。

```python
import json

def query_order(order_id):
    print("执行工具", "query_order", order_id)
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders.get(order_id, "没有记录")

def query_eta(order_id):
    print("执行工具", "query_eta", order_id)
    estimates = {"A7": "待发货后更新", "B2": "预计明日送达"}
    return estimates.get(order_id, "没有记录")

tools = {"query_order": query_order, "query_eta": query_eta}
```

tools 是一个字典：键是工具名，值是对应的 Python 函数本身。右边没有括号，所以不会立即执行函数。它也限定了程序允许执行哪些工具。

### 2. 模拟模型消息：这些变量从哪里来？

如果用 LangChain，你见过 HumanMessage、AIMessage 和 ToolMessage。它们分别对应底层消息的 user、assistant、tool 角色。这里不重新发明角色，只用 OpenAI Chat Completions 的消息字典演示底层流程。

```python
# 用户发出的消息（HumanMessage 的角色）
user = {"role": "user", "content": "A7 发货了吗？"}

# 模拟模型选中的工具和参数；function 是字典，不是 Python 函数。
# arguments 是 JSON 字符串，不是已经转换好的字典。
function = {"name": "query_order", "arguments": '{"order_id":"A7"}'}

# 一次工具调用的编号（c17），用于后面把结果配回来。
call = {"id": "c17", "type": "function", "function": function}

# 模型的消息（AIMessage 的角色），tool_calls 装所有工具请求。
assistant = {"role": "assistant", "tool_calls": [call]}

# 对话历史，现在有用户问题和模型建议两条消息。
messages = [user, assistant]
```

**为什么手写这些数据？** 实际在调用 API 时应用会构造 user，模型会返回 assistant。教学中不发网络请求，所以用固定数据模拟，不是要你以后永远手写这些字段。使用 LangChain 时通常直接使用它封装的消息类型，理解概念即可。

本课只演示一条形状正确的工具请求；还未处理真实模型可能返回的非法结构。不同 API（例如 Responses API）或框架的具体字段并不完全相同。

### 3. 读出工具名和参数

模型的回复里还没有查询结果。我们的 Python 程序需要从回复中取出要执行的工具和订单号。

```python
request = assistant["tool_calls"][0]       # 列表中第一条工具请求
tool_name = request["function"]["name"]    # "query_order"
raw = request["function"]["arguments"]     # 字符串 '{"order_id":"A7"}'
arguments = json.loads(raw)                # Python 字典 {"order_id": "A7"}
order_id = arguments["order_id"]           # 字符串 "A7"

print("模型建议", tool_name, order_id)
```

运行到这里，只知道模型想查哪个订单，并没有执行查单函数。

### 4. 检查权限，再选择并执行函数

模型可能提出错误或越权的请求。假设当前登录用户只允许查询 A7，由程序提供可信授权值。

```python
allowed_order = "A7"  # 来自应用自身，而非模型

if tool_name not in tools:
    result = "拒绝：工具未开放"
elif order_id != allowed_order:
    result = "拒绝：不在本次授权范围"
else:
    selected = tools[tool_name]  # 从字典中找到工具函数
    result = selected(order_id)  # 这里才真正调用函数
```

如果 tool_name 是 query_order，selected 就相当于 query_order 这个函数变量。执行 selected(order_id) 就等价于执行 query_order("A7")。

这叫工具分发（dispatch）。对 B2 的请求必须被拒绝，哪怕 B2 在订单系统中确实存在。真实系统的工具还须在数据库读取时检查身份与归属。

### 5. 把工具结果交回模型

模型可能在同一个订单上提出多次调用。我们用调用编号 c17 关联本次回复，而不能只用订单号。

```python
reply = {
    "role": "tool",
    "tool_call_id": request["id"],  # 原本模型提出的调用编号
    "content": result,
}
messages.append(reply)

print("待回传", reply)
print("消息条数", len(messages))
```

现在 messages 有三条消息：用户问题、模型的工具请求、程序的工具结果。这就对应你在 LangChain 中见过的 HumanMessage、带 tool_calls 的 AIMessage、ToolMessage 三种消息。实际程序会再次请求模型来组织最终回答；本课暂不真的发出第二次请求。

把前面 1–5 段代码连续运行，应该看到：

```text
模型建议 query_order A7
执行工具 query_order A7
待回传 {'role': 'tool', 'tool_call_id': 'c17', 'content': '未发货'}
消息条数 3
```

### 现在动手：只改三次，验证你已经懂了

在示例副本中，每次只改第 2 步的 tool 请求，然后运行整个示例。不需要修改工具实现或服务端授权值。

| 改动 | 应该发生什么？ |
|---|---|
| 工具名改成 query_eta | 执行预计到达查询，结果为待发货后更新 |
| 参数的订单号改成 B2 | 拒绝，无「执行工具」输出 |
| 工具名改成 cancel_order | 拒绝，无「执行工具」输出 |

前面的固定样例为了学习原理暂不处理缺键、坏 JSON 等格式错误。工程化版本会在执行之前校验请求、参数和权限；发生查询故障也应返回正确的公开结果。现在你准备好独立实现这个受限执行部分了。

## 二、独立开发作业：实现受限工具分发器

如果前面的内容你已经掌握，直接做这个任务。不要抄参考实现。

**业务需求：** 上游程序已经解析出请求编号、单号和字段。你负责决定是否执行、执行查询并把公开结果按原编号返回。

在仓库根创建空文件 `answers/15.py`，实现下面这个函数：

```python
def dispatch(item, actor, allowed, lookup, public):
    ...
```

### 输入

| 参数 | 含义 | 示例 |
|---|---|---|
| item | 已经解析好的工具请求 | `{"id":"n7","field":"eta","code":"K2"}` |
| actor | 登录系统提供的可信身份 | `{"user":"demo"}` |
| allowed | 允许查询的唯一订单号 | `"K2"` 或没有授权时的 `None` |
| lookup | 已有业务查询函数 | 调用 `lookup(actor, code, field)` |
| public | 已有的公开文案函数 | 调用 `public(result)` |

lookup 和 public 都是调用方传进来的 Python 函数，本题不需要实现它们。就像上文 tools 字典中的函数对象一样，只有加括号调用它才真正执行。第 13、14 课分别负责真实读取与请求解析；你只做本节的分发。

### 按需求自己实现

1. 只允许 status（发货状态）、eta（预计送达）两个字段。无授权、订单号与 allowed 不完全相同或字段不允许时，内部结果为 `{"state":"拒绝"}`，不调用 lookup。
2. 检查通过时恰好调用一次 lookup(actor, code, field)。返回字典包含 state，成功时有 value，其他字段可能不公开。捕获 TimeoutError 并将内部结果设为 `{"state":"故障"}`；其他异常原样抛出。
3. 将实际得到或构造的内部结果原样且仅一次传给 public(result)，获取顾客可见的文案。
4. 新建返回字典，外层只包含 state 和 receipt，state 为内部结果中的状态；receipt 只含 role=tool、tool_call_id=原编号、content=公开文案。所有输入与查询结果均不得修改。

例如查询结果是 `{"state":"成功","value":"明日送达","debug":"内部信息"}`，public 返回「明日送达」，你的函数应返回：

```python
{
    "state": "成功",
    "receipt": {
        "role": "tool",
        "tool_call_id": "n7",
        "content": "明日送达",
    },
}
```

以上只是示例，实际测试会更换请求数据和文案，不能写死答案。

### 验收

先自己实现合法路径，再加拒绝和故障分支。至少验证：

- K2、授权 K2、查询 eta：查询一次，回执配对。
- K2、授权 K 或 None：不查询。
- 合法查询超时：产生故障回执，不暴露内部异常文本。
- 合法查询遇到其他程序错误：异常应继续抛出。
- 查询结果含 debug：回执不泄露该字段。

从 PyCharm 的仓库根目录终端使用现有解释器运行：

```powershell
python -m reviews.independent 15 answers/15.py
```

完成后提交自己的代码、一次失败与修复记录、一次新输入预测与实际结果。**换需求复测：** 临时下线 eta（保留 lookup，eta 得到拒绝回执且零查询），再将 public 改成英文文案函数。试学用另换的输入和规则核验独写能力。自动检查通过不是最终课程验收。

## 三、学习结束

独立作业完成后，你应该能够说明：谁提供请求，谁有权决定执行工具，哪一行执行查询，以及怎样把结果配回原请求。接下来才学习第 16 课的多轮 Agent 循环。

<details>
<summary>仅用于卡点或完整验收的资料（首次学完前无需打开）</summary>

本页已包含正式独立题，独立题单独页面 [practice.md](practice.md) 保留供检查器和复习时查阅。原有自提柜台题与分项练习在完整验收前补齐或以等价的独写及零执行反例复核。旗舰验收标准不变。

- [单文件示例](examples/step05_simple.py) · [工程拆分版](examples/step05.py) · [详细推导](01-walkthrough.md) · [校验与分发](02-dispatch.md) · [排错](03-debugging.md)
- [基础补课](00-before.md) · [最小语法实验](syntax.md) · [统一环境](../../../workbench/README.md) · [第14课](../lesson-14/README.md)
- 函数传入、授权与回执的额外实验：根目录运行 `python courses/03-agent-development/lesson-15/independent/steps.py dependency`，另有 scope 和 receipt。[实验代码](independent/steps.py)
- [拒绝重复 JSON 键](bridge.py) · [项目分发器](../../../workbench/dispatch.py) · [数据库权限](../../../projects/desk/store.py)
- [原五层练习](04-exercises.md) · [模型失败评估](evaluation.md) · [面试与完整验收](05-checklist.md) · [可选真实接口实验（先确认权限费用）](06-live.md)
- [参考答案（先完成作业）](../../../solutions/lesson-15/README.md#v2) · [技术证据](../../../reviews/lesson-15.md)
- 教学结构参考 [Hugging Face Agents Course：Tools](https://huggingface.co/learn/agents-course/en/unit1/tools)，技术流程参考 [OpenAI Function calling](https://developers.openai.com/api/docs/guides/function-calling)。

</details>

[下一课：第 16 课](../lesson-16/README.md)
