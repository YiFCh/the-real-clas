# 第 15 课：自己实现 Agent 的工具调用

**你要学会的事：** 不用 LangGraph，自己用 Python 执行大模型建议的工具，并把查询结果交回模型。

## 先看你要实现的业务

用户问：「A7 订单发货了吗？」大模型没有订单数据。它只能提出查单请求，你的程序去查询，再把结果交给模型回答。

```text
用户提问 → 模型提出请求 → Python 检查并执行 → 返回结果 → 模型回答
                         └──── 本课要实现 ────┘
```

本课只讲一次工具调用，不需要构建完整 Agent，也不需要连接真实大模型。直接使用你已经配置好的 PyCharm 和 Python 3.14 环境。以下示例只用标准库，不用安装新依赖。[环境有问题再看这里](../../../workbench/README.md)。

## 1. 模型说要查单，程序是怎样执行的？

打开 [step02.py](examples/step02.py)，阅读并点击运行。核心代码如下：

```python
def query_order(order_id):
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders[order_id]

# 模拟模型返回的请求，不是执行结果
suggestion = {"name": "query_order", "order_id": "A7"}

if suggestion["name"] == "query_order":
    result = query_order(suggestion["order_id"])
    print(result)
```

模型只给出了建议字典。执行到 `query_order(...)` 那一行，才真正调用查单函数。示例用本地字典模拟订单系统。

**你来做：** 把订单号改成 B2，预测结果再运行；把工具名改成不存在的名称再运行。观察第二次有没有进入查询函数（实验文件已有打印提示）。建议修改副本，不提交原始示例。

懂了就继续，不用补基础课。

## 2. 读取模型请求的参数

模型接口实际返回的结构可能是这样：

```python
call = {
    "id": "c17",               # 这一次调用的编号
    "type": "function",
    "function": {
        "name": "query_order", # 选哪个工具
        "arguments": '{"order_id":"A7"}', # JSON 文本
    },
}
```

这里 `arguments` 是字符串，用 `json.loads` 才能转换成 Python 字典；然后就可以取出订单号。

**你来做：** 打开 [step03.py](examples/step03.py)，运行，观察解码前后的类型。修改订单号，验证结果变化。仍不懂数据怎么传递时，只看[这一步的逐行讲解](01-walkthrough.md)。

## 3. 让程序根据工具名选择函数

如果工具有两个，不能每次都固定调用查单函数。Agent 可以用字典保存已经开放的工具：

```python
tools = {"query_order": query_order, "query_eta": query_eta}
selected = tools[name]    # 取出函数对象，还没有执行
result = selected("A7")   # 现在才执行
```

这叫工具分发（dispatch）。程序根据名字选择函数，同时只允许已登记的工具。

**你来做：** 打开并运行 [step04.py](examples/step04.py)。将 name 从 `query_eta` 改为 `query_order`，不修改调用那一行，看结果是否变成发货状态。这个例子暂时假设参数可信。

## 4. 加上权限检查与结果回传

实际业务中，即使模型建议查询 B2，如果服务端只允许查 A7，程序也不能执行。成功或拒绝之后，都需要告诉模型是哪一次请求的结果。

**先打开并运行 [step05_simple.py](examples/step05_simple.py)。** 这是单文件中文注释版，按 1 定义工具 → 2 模拟模型消息 → 3 提取参数 → 4 判断权限并执行 → 5 生成回执 的顺序读就行。每个变量的作用和数据来源都写在对应代码旁边。本例假设输入消息结构正确，先不引入其他模块。输出中的回执是：

```python
{"role": "tool", "tool_call_id": "c17", "content": "未发货"}
```

它的执行顺序：读取请求 → 校验工具、参数、授权 → 执行查询 → 生成带原调用编号的回执。

**你来做：** 在单文件示例副本中将 function 的参数订单号改为 B2，保持授权订单号 A7 不变。确认没有「执行工具」的打印，并得到拒绝回执。再试一个未登记的工具名。理解这条链之后，可以阅读[带中文注释的工程拆分版 step05.py](examples/step05.py)，对照同样的流程如何分成多个函数。实际读取层还会检查身份与资源归属。

为什么用 c17 而不是 A7？因为同一订单可以查询多次，编号是为了将结果对应到本次请求。这里是 Chat Completions 的消息形式，Responses API 的字段不同。需要深入每个校验函数时再看[分步讲解](02-dispatch.md)和[排错示范](03-debugging.md)。

## 5. 现在关掉讲义，自己实现

本课的正式作业只有一个：打开 [practice.md](practice.md)，从空白文件写出工具分发函数。

你需要做到合法查询才执行、未授权则拒绝、故障能正确返回、回执与原请求编号一致。不需要重写模型接口或数据库。题面会告诉你接收哪些参数、应该输出什么、怎么验证。

如果你已经能完成作业，可以直接做第 5 步，前四步按需跳过。不要因为旧版示例太多而从头全部复习。

<details>
<summary>卡住再看：补课、工程深入与完整验收材料</summary>

- [基础补课](00-before.md) · [最小语法实验](syntax.md) · [第 14 课：参数解码](../lesson-14/README.md)
- 不理解作业中的函数参数？从仓库根目录运行 `python courses/03-agent-development/lesson-15/independent/steps.py dependency`；同一文件的 `scope` 和 `receipt` 分别验证先授权、后调用及公开回执。[实验代码](independent/steps.py)
- [同名 JSON 键处理](bridge.py) · [项目分发器](../../../workbench/dispatch.py) · [数据库权限](../../../projects/desk/store.py)。教学例子只走单次调用，不能直接当生产实现。
- [原五层练习](04-exercises.md) · [模型失败评估](evaluation.md) · [面试与完整验收](05-checklist.md)。原材料仍用于能力复核；不作为首次阅读任务。
- [真实接口实验](06-live.md)需预先确认权限和费用，默认不联网。
- 完成独立题后阅读[参考](../../../solutions/lesson-15/README.md#v2)及[技术证据](../../../reviews/lesson-15.md)。自动检查不能替代独立实做与试学验收。

</details>

学完后进入 [第 16 课：手写 Agent 循环](../lesson-16/README.md)，学习多次工具调用如何停止。

教学结构参考 [Hugging Face Agents Course：Tools](https://huggingface.co/learn/agents-course/en/unit1/tools)，技术流程参考 [OpenAI Function calling](https://developers.openai.com/api/docs/guides/function-calling)。
