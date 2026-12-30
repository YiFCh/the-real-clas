"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_alias():
    from copy import deepcopy
    original = {"target":{"code":"K4"}}
    a = original.copy()
    b = deepcopy(original)
    original["target"]["code"] = "N5"
    print(a["target"]["code"], b["target"]["code"])


def step_type():
    a = {"version":1}
    b = {"version":True}
    print(a == b)
    print(type(a["version"]) is type(b["version"]))


def step_deadline():
    for now in [59,60,61]:
        print(now, now < 60)


def step_refresh():
    versions = {"P9":3}
    saved = 3
    for change in [0,1]:
        versions["P9"] += change
        print(saved,versions["P9"],saved == versions["P9"])


if __name__ == "__main__":
    steps = {'alias': step_alias, 'type': step_type, 'deadline': step_deadline, 'refresh': step_refresh}
    steps[sys.argv[1]]()
