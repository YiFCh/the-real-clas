def pick(env):
    name = env.get("MODEL", "offline").strip()
    if not name:
        raise ValueError("模型名为空")
    return name
