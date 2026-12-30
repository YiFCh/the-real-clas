def prepare(env, factory):
    mode = env.get("MODE", "replay")
    if mode == "replay":
        return None
    if mode != "local":
        raise ValueError("MODE 未知")
    model = env.get("MODEL")
    key = env.get("KEY")
    raw = env.get("TIMEOUT", "5")
    if not isinstance(model, str) or not model.strip():
        raise ValueError("检查 MODEL")
    if not isinstance(key, str) or not key.strip():
        raise ValueError("检查 KEY")
    if not isinstance(raw, str) or len(raw) > 2 or not raw.isascii() or not raw.isdecimal():
        raise ValueError("TIMEOUT 格式错误")
    timeout = int(raw)
    if timeout < 1 or timeout > 30:
        raise ValueError("TIMEOUT 越界")
    return factory(model.strip(), key.strip(), timeout)
