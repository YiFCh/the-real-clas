import json

FIELDS = {"query_order": "status", "query_eta": "eta"}


def describe(name, purpose):
    schema = {"type": "object", "required": ["order_id"],
              "properties": {"order_id": {"type": "string"}},
              "additionalProperties": False}
    return {"type": "function", "function": {
        "name": name, "description": purpose, "parameters": schema}}


TOOLS = [describe("query_order", "是否发货"), describe("query_eta", "预计哪天到")]


def proposal(name, code, number):
    fn = {"name": name, "arguments": json.dumps({"order_id": code})}
    call = {"id": number, "type": "function", "function": fn}
    return {"role": "assistant", "tool_calls": [call]}


def read(message):
    if not isinstance(message, dict) or message.get("role") != "assistant":
        raise ValueError("消息")
    calls = message.get("tool_calls")
    if not isinstance(calls, list) or len(calls) != 1:
        raise ValueError("数量")
    call = calls[0]
    if not isinstance(call, dict) or call.get("type") != "function":
        raise ValueError("类型")
    key = call.get("id")
    if not isinstance(key, str) or not key.strip():
        raise ValueError("编号")
    fn = call.get("function")
    if not isinstance(fn, dict):
        raise ValueError("描述")
    return {"id": key, "name": fn.get("name"), "raw": fn.get("arguments")}


if __name__ == "__main__":
    print(read(proposal("query_order", "A7", "c1")))
