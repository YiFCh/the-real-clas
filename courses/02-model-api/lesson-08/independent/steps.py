"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_byte():
    text = "退货"
    binary = text.encode("utf-8")
    print(len(text), len(binary))
    print(binary.decode("utf-8"))


def step_probe():
    from io import BytesIO
    for data in [b"abc", b"abcd", b"abcdef"]:
        stream = BytesIO(data)
        block = stream.read(4)
        print(len(block), len(block) > 3)


def step_close():
    def read(ok):
        try:
            if ok:
                return "读到"
            raise TimeoutError
        finally:
            print("关闭")

    print(read(True))
    try:
        read(False)
    except TimeoutError:
        print("交上游")


if __name__ == "__main__":
    steps = {'byte': step_byte, 'probe': step_probe, 'close': step_close}
    steps[sys.argv[1]]()
