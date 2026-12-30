import os


def settings(env):
    key = env.get("DASHSCOPE_API_KEY", "").strip()
    if not key:
        raise ValueError("缺少接口凭据")
    model = env.get("DASHSCOPE_MODEL", "qwen-plus-latest").strip()
    if not model:
        raise ValueError("模型名为空")
    return {"model": model, "key": key}


if __name__ == "__main__":
    try:
        settings({})
    except ValueError as error:
        print(str(error))
    demo = settings({"DASHSCOPE_API_KEY": "sample"})
    print(demo["model"])
