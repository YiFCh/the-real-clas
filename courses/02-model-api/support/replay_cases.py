# 模拟模型和坐席上下文，真实执行消息构造、协议解析与分流。
import json
import sys
from support.decision import decide
from support.prompt import messages
from support.protocol import payload
from support.sample import sample


def inspect_case(row):
    items = messages([], 1, row["question"])
    outgoing = payload("offline-v1", items)
    incoming = sample(row["answer"])
    packet = {"status": 200, "body": json.dumps(incoming)}
    outcome = decide(packet, "A7")
    return {"request": outgoing, "result": outcome}


def report(rows):
    hits = 0
    for row in rows:
        checked = inspect_case(row)
        actual = checked["result"]["state"]
        print(row["id"], actual)
        if actual == row["expected"]:
            hits = hits + 1
    print("分流符合预期", hits, "/", len(rows))
    return hits


if __name__ == "__main__":
    path = "cases.json"
    if len(sys.argv) == 2:
        path = sys.argv[1]
    with open(path, encoding="utf-8") as file:
        report(json.loads(file.read()))
