import json


def decode(raw):
    if not isinstance(raw, str):
        raise ValueError("参数需为不超过 256 个字符的文本")
    if len(raw) > 256:
        raise ValueError("参数需为不超过 256 个字符的文本")
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        raise ValueError("参数不是有效 JSON")


if __name__ == "__main__":
    print(decode('{"order_id":"A7"}'))
