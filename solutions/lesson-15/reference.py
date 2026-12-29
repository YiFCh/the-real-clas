"""独立题参考实现。请在自己做过之后阅读。"""
import json


def query_carrier(order_id):
    return {"A7": "未交运", "B2": "青鸟快递"}[order_id]


def query_pickup(order_id):
    return {"A7": "不可自提", "B2": "可以自提"}[order_id]


def route(name, raw, allowed_order):
    tools = {"query_carrier": query_carrier, "query_pickup": query_pickup}
    if name not in tools:
        return "工具未开放"
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return "参数错误"
    if not isinstance(data, dict) or len(data) != 1 or "order_id" not in data:
        return "参数错误"
    order_id = data["order_id"]
    if not isinstance(order_id, str) or not order_id.strip():
        return "参数错误"
    if order_id != allowed_order:
        return "无权查询"
    selected = tools[name]
    try:
        return selected(order_id)
    except KeyError:
        return "没有记录"


def respond(call, allowed_order):
    result = route(call["name"], call["arguments"], allowed_order)
    return {"role": "tool", "tool_call_id": call["id"], "content": result}
