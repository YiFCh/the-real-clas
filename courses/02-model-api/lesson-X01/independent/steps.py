"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_shared():
    shared = ["待核"]
    a = {"tags": shared}
    b = a.copy()
    print(a is b, a["tags"] is b["tags"])
    b["tags"].append("已看")
    print(a["tags"])


def step_batch():
    import copy
    labels = [["A"]]
    batch = [labels, labels]
    new = copy.deepcopy(batch)
    new[0][0].append("B")
    print(batch[0], new[1])


def step_each():
    import copy
    labels = [["A"]]
    a = copy.deepcopy(labels)
    b = copy.deepcopy(labels)
    a[0].append("B")
    print(labels, a, b)


if __name__ == "__main__":
    steps = {'shared': step_shared, 'batch': step_batch, 'each': step_each}
    steps[sys.argv[1]]()
