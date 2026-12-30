"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_identity():
    rows = [{"user":"甲","id":"X"}, {"user":"乙","id":"X"}]
    for row in rows:
        same = row["id"] == "X"
        owner = row["user"] == "甲"
        print(same, same and owner)


def step_suffix():
    history = ["短", "超过限制", "新"]
    kept = []
    left = 2
    for text in reversed(history):
        if len(text) > left:
            break
        kept.append(text)
        left -= len(text)
    print(kept, left)


def step_restore():
    newest_first = ["现在呢", "订单 K9"]
    items = []
    for text in reversed(newest_first):
        items.append({"role":"user","content":text})
    print(items[0]["content"], items[1]["content"])


if __name__ == "__main__":
    steps = {'identity': step_identity, 'suffix': step_suffix, 'restore': step_restore}
    steps[sys.argv[1]]()
