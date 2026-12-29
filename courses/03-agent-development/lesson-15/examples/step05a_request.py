def read_call(message):
    if not isinstance(message, dict):
        raise ValueError("需要助手消息")
    if message.get("role") != "assistant":
        raise ValueError("需要助手消息")
    calls = message.get("tool_calls")
    if not isinstance(calls, list):
        raise ValueError("本课只处理一个工具请求")
    if len(calls) != 1:
        raise ValueError("本课只处理一个工具请求")
    call = calls[0]
    if not isinstance(call, dict):
        raise ValueError("需要函数调用")
    if call.get("type") != "function":
        raise ValueError("需要函数调用")
    call_id = call.get("id")
    if not isinstance(call_id, str):
        raise ValueError("缺少有效调用编号")
    if not call_id.strip():
        raise ValueError("缺少有效调用编号")
    if not isinstance(call.get("function"), dict):
        raise ValueError("缺少函数描述")
    return call


if __name__ == "__main__":
    item = {"type": "function", "id": "c17", "function": {"name": "query_order"}}
    message = {"role": "assistant", "tool_calls": [item]}
    print(read_call(message)["id"])
