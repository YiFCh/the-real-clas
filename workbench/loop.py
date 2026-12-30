from workbench.dispatch import parse_call, execute
from workbench.protocol import proposal


def start(question, user, shop, allowed, limit):
    if type(limit) is not int or limit not in [0, 1, 2]:
        raise ValueError("预算")
    return {"messages": [{"role": "user", "content": question}],
            "user": user, "shop": shop, "allowed": allowed,
            "left": limit, "seen": [], "trace": [], "state": "继续"}


def finish(s, label):
    s["state"] = label
    s["trace"].append(label)


def step(s, message):
    if s["left"] == 0:
        return finish(s, "额度耗尽")
    s["left"] = s["left"] - 1
    try:
        item = parse_call(message)
    except ValueError:
        return finish(s, "需澄清")
    action = [item["name"], item["code"]]
    if item["id"] in s["seen"] or action in s["seen"]:
        return finish(s, "重复")
    if item["code"] != s["allowed"]:
        return finish(s, "拒绝")
    s["seen"].append(item["id"])
    s["seen"].append(action)
    try:
        tool = execute(item, s["user"], s["shop"])
    except ValueError:
        return finish(s, "拒绝")
    s["messages"] = s["messages"] + [message, tool]
    s["trace"].append(item["name"])


def manual(s, suggestions):
    index = 0
    while s["state"] == "继续":
        if s["left"] == 0:
            finish(s, "额度耗尽")
        elif index == len(suggestions):
            finish(s, "结束")
        else:
            step(s, suggestions[index])
            index = index + 1
    return s


if __name__ == "__main__":
    msg = proposal("query_order", "A7", "c1")
    print(manual(start("发货了吗", "lin", "north", "A7", 2), [msg, msg])["trace"])
