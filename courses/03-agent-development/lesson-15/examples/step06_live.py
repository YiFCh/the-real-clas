# 可选网络实验。默认不联网；显式启用时最多调用两次千问兼容接口。
import http.client
import json
import os
import sys

from step05 import handle_one
from step05a_request import read_call


def post(payload, key):
    # 固定 HTTPS 主机，不跟随重定向。只用合成数据，日志不打印密钥或响应正文。
    client = http.client.HTTPSConnection("dashscope.aliyuncs.com", timeout=30)
    try:
        headers = {"Authorization": "Bearer " + key, "Content-Type": "application/json"}
        client.request("POST", "/compatible-mode/v1/chat/completions",
                       body=json.dumps(payload).encode("utf-8"), headers=headers)
        response = client.getresponse()
        if response.status != 200:
            raise ValueError("接口返回 HTTP " + str(response.status))
        body = json.loads(response.read())
        message = body["choices"][0]["message"]
        if not isinstance(message, dict) or message.get("role") != "assistant":
            raise ValueError("未得到助手消息")
        return message
    finally:
        client.close()


def describe(name, description):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {"order_id": {"type": "string", "description": "订单号"}},
                "required": ["order_id"],
            },
        },
    }


def run(key, model):
    messages = [{"role": "user", "content": "请调用工具查询订单 A7 的发货状态，仅依据查询结果回答。"}]
    tools = [describe("query_order", "查询是否发货"), describe("query_eta", "查询预计送达时间")]
    first = post({"model": model, "messages": messages, "tools": tools}, key)
    # 模型可以不选工具。没有查询时不能把生成文本当成订单事实。
    call = read_call(first)
    if call["function"].get("name") != "query_order":
        raise ValueError("工具与发货问题不匹配，未执行")
    reply = handle_one(first, "A7")
    print("工具返回", reply["content"])
    if reply["content"].startswith(("拒绝：", "查询失败：")):
        raise ValueError("已停止，不发送第二次请求")
    messages.append(first)
    messages.append(reply)

    # 第二次只让模型组织文字，不再次开放工具。
    final = post({"model": model, "messages": messages}, key)
    answer = final.get("content")
    if final.get("tool_calls") or not isinstance(answer, str) or not answer.strip():
        raise ValueError("未得到最终文本，已停止")
    print("模型回答（需人工核对）", answer)


def main():
    if sys.argv[1:] != ["--live"]:
        print("离线保护已开启。使用 step05.py 练习；真实请求需显式指定 --live。")
        return 0
    key = os.environ.get("DASHSCOPE_API_KEY", "").strip()
    if not key:
        print("缺少 DASHSCOPE_API_KEY，未发送请求。")
        return 2
    model = os.environ.get("DASHSCOPE_MODEL", "qwen-plus-latest")
    try:
        run(key, model)
    except (OSError, http.client.HTTPException):
        print("网络或 TLS 连接失败，已停止。")
        return 1
    except (KeyError, IndexError, TypeError, UnicodeError, json.JSONDecodeError):
        print("接口响应结构或编码异常，已停止。")
        return 1
    except ValueError as error:
        print("实验停止", error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
