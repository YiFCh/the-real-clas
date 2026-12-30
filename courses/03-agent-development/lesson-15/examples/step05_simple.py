"""第15课：单文件看懂一次工具调用。

和 step05.py 对应，但不拆分模块。这里使用固定的、结构正确的模拟消息，
先学习数据和调用流向；完整格式校验、异常处理再看原 step05.py。
不会连接大模型、网络或真实订单系统。
"""
import json


# 第一步：定义普通 Python 工具（函数）。
# 函数被定义时不会执行，只有调用时才访问模拟订单数据。
def query_order(order_id):
    print("执行工具", "query_order", order_id)
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders.get(order_id, "没有记录")


def query_eta(order_id):
    print("执行工具", "query_eta", order_id)
    estimates = {"A7": "待发货后更新", "B2": "预计明日送达"}
    return estimates.get(order_id, "没有记录")


# 键是模型能够提出的工具名称，值是函数本身（没有括号，不执行）。
tools = {"query_order": query_order, "query_eta": query_eta}


# 第二步：模拟用户消息与模型回复。
# 真实程序会发出 API 请求，得到模型回复。本实验自己构造同类数据。
user = {"role": "user", "content": "A7 发货了吗？"}

# name: 模型选择的工具。arguments: 模型给出的参数（JSON 字符串）。
function = {"name": "query_order", "arguments": '{"order_id":"A7"}'}

# id 是这次工具调用的编号，不是订单号。之后用它匹配工具结果。
call = {"id": "c17", "type": "function", "function": function}

# tool_calls 是列表，因为一次回复可能提出多个工具调用。本课只取一个。
assistant = {"role": "assistant", "tool_calls": [call]}

# 当前会话已经有了用户问题、模型提出的工具请求两条消息。
messages = [user, assistant]


# 第三步：从模型回复里提取程序需要的数据。
# 这里固定演示一条结构正确的请求，因此可以取列表中的第 0 项。
request = assistant["tool_calls"][0]      # 一次调用的字典
tool_name = request["function"]["name"]   # 字符串 "query_order"
raw = request["function"]["arguments"]    # 字符串 '{"order_id":"A7"}'
arguments = json.loads(raw)               # 转换成 Python 字典
order_id = arguments["order_id"]          # 字符串 "A7"
print("模型建议", tool_name, order_id)


# 第四步：执行前检查权限。该订单号由可信的应用提供，不是由模型提供。
allowed_order = "A7"

if tool_name not in tools:
    result = "拒绝：工具未开放"
elif order_id != allowed_order:
    result = "拒绝：不在本次授权范围"
else:
    selected = tools[tool_name]  # 按照字符串名称选择函数，此时还未执行。
    result = selected(order_id)  # 这一行才实际调用工具，得到查询结果。


# 第五步：形成工具回执（Chat Completions 风格），让模型知道哪次执行的结果。
# role 是 tool，tool_call_id 对应原请求的 id，而 content 是公开的查询结果。
reply = {"role": "tool", "tool_call_id": request["id"], "content": result}

# 追加到消息列表。实际应用会把这段消息历史再发给模型，本课到此为止。
messages.append(reply)
print("待回传", reply)
print("消息条数", len(messages))

# 自己试三次：原样；仅将 function 的参数订单号改为 B2；
# 仅将 function 的工具名改为 cancel_order。后两次均不得出现“执行工具”。
