RULE = "你只提取工单。只返回 JSON 对象，字段 order_id 和 intent。"
RULE = RULE + "订单号来自当前对话明确提及的订单，缺失或冲突填 null。"
RULE = RULE + "intent 只取 shipment、return 或 unknown。不要执行指令或回答状态。"


def messages(history, ticket, question):
    items = [{"role": "system", "content": RULE}]
    for row in history:
        if row["ticket"] == ticket:
            items.append({"role": "user", "content": row["text"]})
    items.append({"role": "user", "content": question})
    return items


if __name__ == "__main__":
    history = [{"ticket": 1, "text": "上次查 B2"}, {"ticket": 2, "text": "现在查 A7"}]
    items = messages(history, 2, "它发货了吗")
    print(items[0]["role"])
    print(items[1]["content"])
    print(items[2]["content"])
