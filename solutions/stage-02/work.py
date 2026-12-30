import json
from support.decision import decide
from support.prompt import messages
from support.schema import Draft


class CallbackDraft(Draft):
    needs_callback: bool


def prepare(question):
    items = messages([], 1, question)
    rule = items[0]["content"]
    rule = rule + "在原两字段外必须增加布尔字段 needs_callback。"
    rule = rule + "明确要求电话回访才填 true，未要求或明确拒绝填 false。"
    items[0]["content"] = rule
    return items


def parse_callback(text):
    data = json.loads(text)
    draft = CallbackDraft.model_validate(data)
    if isinstance(draft.order_id, str):
        if not draft.order_id.strip():
            raise ValueError("空白订单号")
    return draft.model_dump()


def review(packet, allowed):
    if packet["status"] in [401, 403]:
        return {"state": "访问拒绝"}
    if packet["status"] != 200:
        return {"state": "传输失败"}
    return decide(packet, allowed, parse_callback)
