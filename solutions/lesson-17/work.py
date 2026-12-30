from copy import deepcopy


def freeze(draft):
    return deepcopy(draft)


def allow(saved, submitted, actor, now, yes, current):
    if yes is not True or saved["user"] != actor or now >= saved["expires"]:
        return False
    if saved["action"] != "创建工单" or submitted != saved:
        return False
    if type(submitted["expires"]) is not int or type(submitted["target"]["version"]) is not int:
        return False
    target = saved["target"]
    try:
        version = current(actor, saved["shop"], target["code"])
    except TimeoutError:
        return False
    return type(version) is int and version == target["version"]
