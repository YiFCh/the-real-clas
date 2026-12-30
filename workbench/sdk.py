"""模型网关。仅两个固定端点，绝不自动切换供应商。"""
import os
from openai import OpenAI


def connect(mode):
    if mode == "local":
        return OpenAI(base_url="http://127.0.0.1:18283/v1", api_key="local",
                      timeout=60, max_retries=0)
    if mode != "cloud":
        raise ValueError("未知环境")
    key = os.environ.get("DASHSCOPE_API_KEY", "").strip()
    if not key:
        raise ValueError("缺少百炼凭据")
    return OpenAI(base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
                  api_key=key, timeout=25, max_retries=0)


def complete(client, mode, messages, tools=None, structured=False):
    model = "qwen-local"
    if mode == "cloud":
        model = os.environ.get("DASHSCOPE_MODEL", "qwen-plus-latest")
    if structured:
        result = client.chat.completions.create(
            model=model, messages=messages, temperature=0, max_tokens=128,
            response_format={"type":"json_object"})
    else:
        result = client.chat.completions.create(
            model=model, messages=messages, temperature=0, max_tokens=128, tools=tools)
    choice = result.choices[0]
    if choice.finish_reason not in ["stop", "tool_calls"]:
        raise ValueError("非完整回复")
    return choice.message.model_dump(exclude_none=True)
