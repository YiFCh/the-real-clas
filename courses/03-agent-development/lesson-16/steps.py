"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_pull():
    stream = iter(["m1","m2"])
    print(next(stream))
    print(next(stream))
    print(next(stream, "结束"))


def step_boundary():
    stream = iter(["a","b"])
    left = 1
    while left > 0:
        try:
            msg = next(stream)
        except StopIteration:
            break
        left -= 1
        print(msg,left)
    print("未消费",next(stream))


def step_effect():
    numbers = {"r1"}
    actions = {("P3","eta")}
    for key, code, field in [("r2","P3","eta"), ("r1","P3","status"), ("r3","Z9","eta")]:
        print(key in numbers, (code,field) in actions)


def step_charge():
    left = 2
    for msg in ["", "next"]:
        left -= 1
        if not msg:
            print("澄清",left)
            break


if __name__ == "__main__":
    steps = {'pull': step_pull, 'boundary': step_boundary, 'effect': step_effect, 'charge': step_charge}
    steps[sys.argv[1]]()
