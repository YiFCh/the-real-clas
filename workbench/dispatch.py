import json
from workbench.protocol import read, FIELDS
from workbench.orders import lookup


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("重复字段")
        result[key] = value
    return result


def parse_call(message):
    item = read(message)
    name = item["name"]
    if not isinstance(name, str) or name not in FIELDS:
        raise ValueError("未知工具")
    raw = item["raw"]
    if not isinstance(raw, str) or len(raw) > 256:
        raise ValueError("参数")
    data = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(data, dict) or list(data) != ["order_id"]:
        raise ValueError("需补单号")
    code = data["order_id"]
    if not isinstance(code, str) or not code.strip():
        raise ValueError("需补单号")
    return {"id": item["id"], "name": name, "code": code}


def execute(item, user, shop):
    result = lookup(user, shop, item["code"], FIELDS[item["name"]])
    if result["state"] != "成功":
        raise ValueError("不可查询")
    return {"role": "tool", "tool_call_id": item["id"], "content": result["value"]}
