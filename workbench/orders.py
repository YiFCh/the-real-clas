ORDERS = {
    ("north", "A7"): {"owner": "lin", "status": "未发货", "eta": "待更新"},
    ("north", "B2"): {"owner": "mei", "status": "已发货", "eta": "明日"},
    ("south", "A7"): {"owner": "lin", "status": "已发货", "eta": "周五"},
}


def lookup(user, shop, order_id, field):
    if field not in ["status", "eta"]:
        return {"state": "未知工具"}
    row = ORDERS.get((shop, order_id))
    if row is None:
        return {"state": "无记录"}
    if row["owner"] != user:
        return {"state": "无权限"}
    return {"state": "成功", "value": row[field]}


def public(result):
    if result["state"] != "成功":
        return "不可查询"
    return result["value"]


if __name__ == "__main__":
    for code in ["A7", "B2", "X9"]:
        print(code, public(lookup("lin", "north", code, "status")))
