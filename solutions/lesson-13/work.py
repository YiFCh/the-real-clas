def lookup(read, actor, code, field):
    if actor["active"] is not True:
        return {"state":"拒绝"}
    if not isinstance(code, str) or not code or code.strip() != code:
        return {"state":"参数"}
    if field not in ("status", "eta"):
        return {"state":"参数"}
    try:
        row = read(actor["shop"], code)
    except TimeoutError:
        return {"state":"故障"}
    if row is None:
        return {"state":"缺失"}
    if row["owner"] != actor["user"]:
        return {"state":"拒绝"}
    return {"state":"成功", "value":row[field]}


def public(result):
    if result["state"] == "成功":
        return result["value"]
    if result["state"] == "故障":
        return "暂不可用"
    return "不可查询"
