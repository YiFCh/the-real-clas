import json


def query_order(order_id):
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders[order_id]


# 模拟一条工具请求。arguments 的值是 JSON 文本。
call = {
    "id": "c17",
    "type": "function",
    "function": {
        "name": "query_order",
        "arguments": '{"order_id":"A7"}',
    },
}

function = call["function"]
raw = function["arguments"]
print("解码前", type(raw), raw)
arguments = json.loads(raw)
print("解码后", type(arguments), arguments)

if function["name"] == "query_order":
    status = query_order(arguments["order_id"])
    print("查询结果", status)
else:
    print("拒绝未知工具")
