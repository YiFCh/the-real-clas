# 固定问题为 A7 发货了吗。模型的两次输出由样本提供。
from step05 import handle_one


def replay(name, answer):
    function = {"name": name, "arguments": '{"order_id":"A7"}'}
    call = {"id": "c17", "type": "function", "function": function}
    message = {"role": "assistant", "tool_calls": [call]}
    reply = handle_one(message, "A7")
    fact = reply["content"]
    print("回执", reply["tool_call_id"], fact, "模拟回答", answer)
    if name != "query_order":
        return "选错工具"
    if fact not in ["已发货", "未发货"]:
        return "无有效结果"
    if answer not in ["已发货", "未发货"]:
        return "待人工复核"
    if answer != fact:
        return "回答矛盾"
    return "通过"


cases = [
    {"id": "A", "name": "query_order", "answer": "未发货"},
    {"id": "B", "name": "query_eta", "answer": "待发货后更新"},
    {"id": "C", "name": "query_order", "answer": "已发货"},
    {"id": "D", "name": "query_order", "answer": "未发货，明天到"},
]


def report(samples):
    chosen = 0
    evidence = 0
    passed = 0
    for sample in samples:
        name = sample["name"]
        verdict = replay(name, sample["answer"])
        print(sample["id"], verdict)
        if name == "query_order":
            chosen = chosen + 1
            if verdict != "无有效结果":
                evidence = evidence + 1
        if verdict == "通过":
            passed = passed + 1
    print("选对工具", chosen, "/", len(samples))
    print("有状态证据且严格一致", passed, "/", evidence)
    print("端到端通过", passed, "/", len(samples))


if __name__ == "__main__":
    report(cases)
