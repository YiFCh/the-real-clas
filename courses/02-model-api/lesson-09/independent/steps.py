"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_sequence():
    events = []
    def read_clock():
        events.append("取时")
        return len(events)

    def transport():
        events.append("发送")
        return "ok"

    start = read_clock()
    message = transport()
    end = read_clock()
    print(events)
    print(message, end - start)


def step_first():
    items = [{"finish_reason":"length", "message":{"content":"已发"}},
             {"finish_reason":"stop", "message":{"content":"已发货"}}]
    first = items[0]
    print(first["message"]["content"])
    print(first["finish_reason"] == "stop")


def step_usage():
    for row in [{}, {"total_tokens":0}, {"total_tokens":True}]:
        n = row.get("total_tokens")
        print(n, type(n) is int)


if __name__ == "__main__":
    steps = {'sequence': step_sequence, 'first': step_first, 'usage': step_usage}
    steps[sys.argv[1]]()
