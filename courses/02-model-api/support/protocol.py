def payload(model, messages):
    return {"model": model, "messages": messages, "max_tokens": 150}


def reply(data):
    if not isinstance(data, dict):
        raise ValueError("响应外层错误")
    rows = data.get("choices")
    if not isinstance(rows, list):
        raise ValueError("缺少选项")
    if not rows:
        raise ValueError("没有候选")
    first = rows[0]
    if not isinstance(first, dict):
        raise ValueError("候选格式错误")
    message = first.get("message")
    if not isinstance(message, dict):
        raise ValueError("缺少消息")
    if message.get("role") != "assistant":
        raise ValueError("角色错误")
    text = message.get("content")
    if not isinstance(text, str):
        raise ValueError("回复类型错误")
    if not text.strip():
        raise ValueError("空回复")
    if first.get("finish_reason") != "stop":
        raise ValueError("未正常结束")
    return {"text": text.strip(), "model": data.get("model"), "usage": data.get("usage")}


if __name__ == "__main__":
    user = {"role": "user", "content": "A7 发货了吗？请回电"}
    print(payload("offline", [user]))
