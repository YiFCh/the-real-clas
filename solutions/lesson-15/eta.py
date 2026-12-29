import json


def query_order(order_id):
    return {"A7": "未发货", "B2": "已发货"}[order_id]


def query_eta(order_id):
    return {"A7": "待发货后更新", "B2": "预计明日送达"}[order_id]


tools = {"query_order": query_order, "query_eta": query_eta}
for name in ["query_eta", "query_order", "other"]:
    raw = '{"order_id":"B2"}'
    arguments = json.loads(raw)
    if name in tools:
        selected = tools[name]
        print(selected(arguments["order_id"]))
    else:
        print("拒绝未知工具")
