"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_default():
    for cfg in [{}, {"NAME":"  "}, {"NAME":" demo "}]:
        name = cfg.get("NAME","offline")
        print(name.strip() == "", "[" + name.strip() + "]")


def step_construct():
    def open_local(name):
        print("创建", name)
        return {"name": name}

    def enter(enabled, make):
        if not enabled:
            return None
        return make("校验机")

    print(enter(False, open_local))
    print(enter(True, open_local))


def step_redact():
    def validate(raw):
        if not isinstance(raw, str):
            raise ValueError("缺少名称")
        if not raw.strip():
            raise ValueError("名称为空")
        return raw.strip()

    try:
        validate("  ")
    except ValueError as error:
        print(str(error))


if __name__ == "__main__":
    steps = {'default': step_default, 'construct': step_construct, 'redact': step_redact}
    steps[sys.argv[1]]()
