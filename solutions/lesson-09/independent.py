def clean(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("需要文本")
    return value.strip()


def ask(model, text, send, clock):
    body = {"model": clean(model), "messages": [{"role":"user", "content":clean(text)}],
            "max_tokens":96}
    start = clock()
    data = send(body)
    end = clock()
    if not isinstance(data, dict):
        raise ValueError("响应格式")
    actual = clean(data.get("model"))
    options = data.get("choices")
    if not isinstance(options, list) or not options:
        raise ValueError("缺少候选")
    first = options[0]
    if not isinstance(first, dict) or first.get("finish_reason") != "stop":
        raise ValueError("候选未完成")
    message = first.get("message")
    if not isinstance(message, dict) or message.get("role") != "assistant":
        raise ValueError("角色不符")
    calls = message.get("tool_calls")
    if calls is not None and calls != []:
        raise ValueError("不接受工具")
    reply = clean(message.get("content"))
    info = data.get("usage")
    tokens = None
    if info is not None:
        if not isinstance(info, dict):
            raise ValueError("用量类型")
        tokens = info.get("total_tokens")
        if type(tokens) is not int or tokens < 0:
            raise ValueError("用量非法")
    return {"text": reply, "model": actual, "tokens": tokens, "ms": round((end-start)*1000)}
