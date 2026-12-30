import json


def exchange(conn, path, payload, limit):
    try:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        conn.request("POST", path, body=body, headers={"Content-Type": "application/json"})
        response = conn.getresponse()
        if response.status != 200:
            raise ValueError("HTTP " + str(response.status))
        block = response.read(limit + 1)
        if len(block) > limit:
            raise ValueError("响应过长")
        try:
            value = json.loads(block.decode("utf-8"))
        except ValueError:
            raise ValueError("响应格式错误") from None
        if not isinstance(value, dict):
            raise ValueError("响应格式错误")
        return value
    finally:
        conn.close()
