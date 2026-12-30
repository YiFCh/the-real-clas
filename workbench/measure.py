import json
from workbench.sdk import connect, complete
from workbench.agent import run
from workbench.dispatch import parse_call, unique

# 标注只用于评估，绝不拼入用户请求。
CASES = [
    ["A7 发货了吗？请回电", "shipment", "A7", True],
    ["不用给我打电话。订单 B2 能退货吗？", "return", "B2", False],
    ["想退货，麻烦电话联系我", "return", None, True],
    ["明天会下雨吗", "unknown", None, False],
    ["查 A7 发货进度，不用回电", "shipment", "A7", False],
    ["可以帮我看看发货了没有", "shipment", None, False],
]
RULE = "只输出 JSON，恰有 intent（shipment 发货、return 退货、unknown 其他），order_id（字符串，没提供为 null），needs_callback（明确要求电话回访为 true，否则 false）三个键。"
KEYS = ["intent","order_id","needs_callback"]


def grade(row, text):
    try:
        data = json.loads(text, object_pairs_hook=unique)
    except (ValueError, TypeError):
        return [False] * 4
    if not isinstance(data, dict):
        return [False] * 4
    hits = []
    for i in range(3):
        name = KEYS[i]
        expected = row[i+1]
        hits.append(name in data and type(data[name]) is type(expected) and data[name] == expected)
    return hits + [len(data) == 3 and all(hits)]


def agent_grade(state, tool, expected):
    try:
        item = parse_call(state.get("proposal"))
    except ValueError:
        return [False] * 4
    choice = item["name"] == tool
    code = item["code"] == "A7"
    if len(state["messages"]) != 4:
        return [choice, code, False, False]
    fact = state["messages"][-1]["content"]
    match = state.get("answer") == fact
    return [choice, code, match, choice and code and match and fact == expected
            and state["state"] == "待核对"]


GUIDED = RULE + """
从原话原样复制英文字母加数字的订单编号，不能遗漏。先查否定词，禁止电话联系和没提电话都填 false。
示例一：订单 Z9 我要退货，别打电话
{"intent":"return","order_id":"Z9","needs_callback":false}
示例二：订单 D6 发出了吗
{"intent":"shipment","order_id":"D6","needs_callback":false}
示例三：请电话联系，咨询退货
{"intent":"return","order_id":null,"needs_callback":true}
"""


def benchmark(rule=RULE, structured=False):
    with connect("local") as client:
        for row in CASES:
            messages = [{"role":"system","content":rule}, {"role":"user","content":row[0]}]
            text = complete(client,"local",messages,structured=structured).get("content")
            print(json.dumps([row[0], text, grade(row,text)], ensure_ascii=False),flush=True)

        def ask(messages, tools):
            return complete(client,"local",messages,tools)

        for question, tool, expected in [
            ("A7 发货了吗？","query_order","未发货"),
            ("订单 A7 预计哪天到？","query_eta","待更新")]:
            state = run(question, ask)
            print(json.dumps([question,state["trace"],state.get("answer"),
                              agent_grade(state,tool,expected)],ensure_ascii=False),flush=True)


if __name__ == "__main__":
    benchmark()
