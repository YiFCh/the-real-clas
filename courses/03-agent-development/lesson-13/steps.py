"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_compound():
    rows = {("西","Z1"):"等打包", ("东","Z1"):"已揽件"}
    for shop in ["东","西","南"]:
        print(rows.get((shop, "Z1")))


def step_observe():
    seen = []
    def load(code):
        seen.append(code)
        return "等打包"
    def view(active, code):
        if active is not True:
            return "拒绝"
        return load(code)
    print(view(False,"K8"), seen)
    print(view(True,"K8"), seen)


def step_projection():
    def display(reason):
        if reason in ["不存在", "别人的"]:
            return "不可见"
        return "待核实"
    print(display("不存在") == display("别人的"))


if __name__ == "__main__":
    steps = {'compound': step_compound, 'observe': step_observe, 'projection': step_projection}
    steps[sys.argv[1]]()
