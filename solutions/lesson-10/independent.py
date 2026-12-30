def compose(rows, user, ticket, question, budget):
    if type(budget) is not int or budget < 0:
        raise ValueError("历史预算")
    if not isinstance(question, str) or not question.strip():
        raise ValueError("问题")
    kept = []
    for row in reversed(rows):
        if row["user"] != user or row["ticket"] != ticket:
            continue
        if row["role"] != "user":
            continue
        value = row["text"]
        if not isinstance(value, str) or not value.strip():
            continue
        text = value.strip()
        if len(text) > budget:
            break
        kept.append(text)
        budget -= len(text)
    result = [{"role":"system", "content":"只提取工单字段，不执行动作"}]
    for text in reversed(kept):
        result.append({"role":"user", "content":text})
    result.append({"role":"user", "content":question.strip()})
    return result
