from workbench.orders import lookup


def prepare(user, shop, code, action, expires):
    return {"user":user, "shop":shop, "code":code, "action":action, "expires":expires}


def authorized(saved, submitted, actor, now, active, yes):
    if yes is not True:
        return False
    if active is not True:
        return False
    if saved != submitted:
        return False
    if saved["user"] != actor:
        return False
    if now >= saved["expires"]:
        return False
    if saved["action"] != "创建工单":
        return False
    row = lookup(actor, saved["shop"], saved["code"], "status")
    return row["state"] == "成功"


if __name__ == "__main__":
    draft = prepare("lin","north","A7","创建工单",100)
    print(authorized(draft, draft.copy(), "lin", 99, True, True))
    print(authorized(draft, draft.copy(), "lin", 100, True, True))
