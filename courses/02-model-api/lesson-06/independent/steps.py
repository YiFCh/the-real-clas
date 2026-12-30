"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_passfn():
    def count(items):
        return len(items)

    def accept(items, check):
        return check(items)

    print(accept(["A", "B"], count))


def step_json():
    import json
    for text in ['[{"n": 2}]', '{"n": 2}', '[']:
        try:
            value = json.loads(text)
            print(isinstance(value, list))
        except json.JSONDecodeError:
            print("解码失败")


def step_create():
    import json
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "班次.json"
        for n in [8, 5]:
            try:
                with open(path, "x", encoding="utf-8") as f:
                    json.dump({"n": n}, f)
            except FileExistsError:
                print("已有记录")
        with open(path, encoding="utf-8") as f:
            print(json.load(f))


if __name__ == "__main__":
    steps = {'passfn': step_passfn, 'json': step_json, 'create': step_create}
    steps[sys.argv[1]]()
