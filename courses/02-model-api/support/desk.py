import json
import os
import sys
from support.gateway import request
from support.prompt import messages
from support.sample import sample
from support.service import process
from support.settings import settings


def replay():
    text = '{"order_id":"A7","intent":"shipment"}'
    return {"status": 200, "body": json.dumps(sample(text))}


def online():
    config = settings(os.environ)
    items = messages([], 1, "A7 发货了吗？请回电")
    return request(config, items)


if __name__ == "__main__":
    fetch = replay
    mode = "离线重放"
    if sys.argv[1:] == ["--live"]:
        fetch = online
        mode = "千问接口"
    events = []
    try:
        result = process(fetch, "A7", 1, events)
        print(mode, result)
        print(events)
    except ValueError:
        print("配置异常，已停止")
