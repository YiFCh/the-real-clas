import json


def send(conn, path, headers, payload):
    try:
        body = json.dumps(payload).encode("utf-8")
        conn.request("POST", path, body=body, headers=headers)
        response = conn.getresponse()
        return {"status": response.status, "body": response.read(1048577)}
    finally:
        conn.close()


def unpack(packet):
    if packet["status"] != 200:
        raise ValueError("HTTP " + str(packet["status"]))
    if len(packet["body"]) > 1048576:
        raise ValueError("响应太长")
    return json.loads(packet["body"])


if __name__ == "__main__":
    for code in [200, 401, 429]:
        try:
            print(unpack({"status": code, "body": "{}"}))
        except ValueError as error:
            print(str(error))
