import json


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("同名键")
        result[key] = value
    return result


def identifier(value):
    return isinstance(value, str) and bool(value) and value.strip() == value


def decode(message, used):
    if not isinstance(message, dict) or message.get("role") != "assistant":
        raise ValueError("角色")
    calls = message.get("tool_calls")
    if not isinstance(calls, list) or len(calls) != 1:
        raise ValueError("数量")
    call = calls[0]
    if not isinstance(call, dict) or call.get("type") != "function":
        raise ValueError("协议")
    number = call.get("id")
    if not identifier(number) or number in used:
        raise ValueError("调用编号")
    fields = {"query_order":"status", "query_eta":"eta"}
    fn = call.get("function")
    if not isinstance(fn, dict):
        raise ValueError("函数")
    name, raw = fn.get("name"), fn.get("arguments")
    if not isinstance(name, str) or name not in fields or not isinstance(raw, str):
        raise ValueError("工具或参数")
    try:
        data = json.loads(raw, object_pairs_hook=unique)
    except RecursionError:
        raise ValueError("嵌套过深") from None
    if not isinstance(data, dict) or set(data) != {"order_id"}:
        raise ValueError("必填且不允许附加字段")
    code = data["order_id"]
    if not identifier(code):
        raise ValueError("单号")
    return {"id":number, "field":fields[name], "code":code}
