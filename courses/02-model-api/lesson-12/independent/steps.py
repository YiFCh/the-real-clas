"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_budget():
    limit = 2
    for attempt in range(1, limit + 1):
        print(attempt, attempt < limit)


def step_record():
    def slow():
        raise TimeoutError("内部信息")

    events = []
    try:
        code = slow()
    except TimeoutError:
        code = "timeout"
    events.append({"attempt":1, "code":code})
    print(events)


def step_scope():
    def preview(candidate, allowed):
        if candidate["code"] != allowed:
            return {"state":"拦截"}
        return {"state":"预览","draft":candidate}

    print(preview({"code":"P7","note":"内部记录"}, "P8"))


if __name__ == "__main__":
    steps = {'budget': step_budget, 'record': step_record, 'scope': step_scope}
    steps[sys.argv[1]]()
