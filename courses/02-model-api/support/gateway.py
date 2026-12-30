import http.client
import os
import sys
import time
from support.protocol import payload, reply
from support.sample import sample
from support.settings import settings
from support.wire import send, unpack


def request(config, messages):
    conn = http.client.HTTPSConnection("dashscope.aliyuncs.com", timeout=15)
    headers = {"Authorization": "Bearer " + config["key"], "Content-Type": "application/json"}
    body = payload(config["model"], messages)
    return send(conn, "/compatible-mode/v1/chat/completions", headers, body)


def live(messages):
    config = settings(os.environ)
    start = time.perf_counter()
    packet = request(config, messages)
    data = unpack(packet)
    result = reply(data)
    elapsed = time.perf_counter() - start
    print("真实请求耗时毫秒", round(elapsed * 1000))
    return result


if __name__ == "__main__":
    if sys.argv[1:] == ["--live"]:
        question = "只提取意图，不回答订单事实。A7 发货了吗？请回电"
        try:
            print(live([{"role": "user", "content": question}]))
        except OSError:
            print("连接失败，停止")
        except http.client.HTTPException:
            print("协议错误，停止")
        except ValueError:
            print("配置、状态或响应异常，停止")
    else:
        print("离线模拟", reply(sample("查询发货状态并申请回电")))
