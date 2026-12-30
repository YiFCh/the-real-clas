"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_dependency():
    seen = []
    def get(code):
        seen.append(code)
        return "待打包"
    def use(fn, code):
        print(seen)
        return fn(code)
    print(use(get, "K5"), seen)


def step_scope():
    calls = []
    def route(code, chosen):
        if chosen is None or chosen != code:
            return "拒绝"
        calls.append(code)
        return "已调用"
    for key in (None, "K", "K5"):
        print(route("K5",key), len(calls))


def step_receipt():
    row = {"state":"故障", "debug":"内网地址"}
    def redact(row):
        return "稍后再试" if row["state"] == "故障" else "请核实"
    reply = {"tool_call_id":"m4", "content":redact(row)}
    print(row["state"], reply)


if __name__ == "__main__":
    steps = {'dependency': step_dependency, 'scope': step_scope, 'receipt': step_receipt}
    steps[sys.argv[1]]()
