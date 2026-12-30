def sample(text):
    message = {"role": "assistant", "content": text}
    first = {"message": message, "finish_reason": "stop"}
    return {"model": "offline-v1", "choices": [first], "usage": {"total_tokens": 24}}


if __name__ == "__main__":
    from support.protocol import reply
    print(reply(sample(" 需要查单 ")))
