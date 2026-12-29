"""离线实验。一次只接受一个工具请求，只允许查询当前订单。"""
import json


def query_order(order_id):
    print("执行工具 query_order", order_id)
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders[order_id]


def query_eta(order_id):
    print("执行工具 query_eta", order_id)
    estimates = {"A7": "待发货后更新", "B2": "预计明日送达"}
    return estimates[order_id]


tools = {"query_order": query_order, "query_eta": query_eta}


def execute(name, raw, allowed_order):
    # 先验证再执行。allowed_order 由应用传入，不从模型建议里读取。
    if not isinstance(name, str) or name not in tools:
        return "拒绝：工具未开放"
    if not isinstance(raw, str) or len(raw) > 256:
        return "拒绝：参数需为不超过 256 个字符的文本"
    try:
        arguments = json.loads(raw)
    except json.JSONDecodeError:
        return "拒绝：参数不是有效 JSON"

    if not isinstance(arguments, dict):
        return "拒绝：只接受 order_id"
    if len(arguments) != 1 or "order_id" not in arguments:
        return "拒绝：只接受 order_id"
    order_id = arguments["order_id"]
    if not isinstance(order_id, str) or not order_id.strip():
        return "拒绝：订单号需为非空文本"
    if order_id != allowed_order:
        return "拒绝：不在本次授权范围"

    selected = tools[name]
    try:
        return selected(order_id)
    except KeyError:
        return "查询失败：没有可用记录"


def handle_one(message, allowed_order):
    # 没有可配对的编号时停止，不能伪造一条工具结果。
    if not isinstance(message, dict) or message.get("role") != "assistant":
        raise ValueError("需要助手消息")
    calls = message.get("tool_calls")
    if not isinstance(calls, list) or len(calls) != 1:
        raise ValueError("本课只处理一个工具请求")
    call = calls[0]
    if not isinstance(call, dict) or call.get("type") != "function":
        raise ValueError("需要函数调用")
    call_id = call.get("id")
    if not isinstance(call_id, str) or not call_id.strip():
        raise ValueError("缺少有效调用编号")
    function = call.get("function")
    if not isinstance(function, dict):
        raise ValueError("缺少函数描述")

    content = execute(function.get("name"), function.get("arguments"), allowed_order)
    return {"role": "tool", "tool_call_id": call_id, "content": content}


if __name__ == "__main__":
    # 用固定输入重放。假设服务端已核实当前会话只允许查 A7。
    user = {"role": "user", "content": "A7 发货了吗？"}
    assistant = {
        "role": "assistant",
        "tool_calls": [{
            "id": "c17",
            "type": "function",
            "function": {"name": "query_order", "arguments": '{"order_id":"A7"}'},
        }],
    }
    messages = [user, assistant]
    reply = handle_one(assistant, "A7")
    messages.append(reply)
    print("待回传", messages[2])
    print("消息条数", len(messages))
