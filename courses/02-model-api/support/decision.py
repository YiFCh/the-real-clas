import json
from pydantic import ValidationError
from support.protocol import reply
from support.schema import parse
from support.wire import unpack


def decide(packet, allowed, parser=parse):
    try:
        result = reply(unpack(packet))
    except ValueError:
        return {"state": "响应异常"}
    try:
        draft = parser(result["text"])
    except ValidationError as error:
        issue = error.errors()[0]
        if issue["type"] == "missing":
            return {"state": "缺字段"}
        return {"state": "字段非法"}
    except json.JSONDecodeError:
        return {"state": "内容格式错误"}
    except ValueError:
        return {"state": "字段非法"}
    if draft["order_id"] is None:
        return {"state": "待澄清"}
    if draft["order_id"] != allowed:
        return {"state": "范围不符"}
    if draft["intent"] == "unknown":
        return {"state": "待澄清"}
    return {"state": "待人工确认", "draft": draft, "model": result["model"], "usage": result["usage"]}


if __name__ == "__main__":
    print(decide({"status": 200, "body": "{}"}, "A7"))
