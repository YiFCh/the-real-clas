"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_types():
    print(int(True), int("０３"))
    print("０３".isdecimal(), "０３".isascii())
    print("03".isdecimal(), "03".isascii())


def step_order():
    for text in ["", "50000", "0003", "9"]:
        if len(text) > 4:
            print("太长")
        elif not text.isdecimal():
            print("非数字")
        else:
            print(int(text))


def step_resume():
    total = 0
    line = 0
    for row in [{"n": 3}, {}, {"n": 8}]:
        line = line + 1
        try:
            total = total + row["n"]
        except KeyError:
            print("缺键", line)
    print(total)


if __name__ == "__main__":
    steps = {'types': step_types, 'order': step_order, 'resume': step_resume}
    steps[sys.argv[1]]()
