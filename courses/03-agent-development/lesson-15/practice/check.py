"""从本地指定文件载入自己编写的函数。只运行可信代码。"""
import runpy
import sys


def check(filename):
    code = runpy.run_path(filename)
    cases = [
        ("query_carrier", '{"order_id":"A7"}', "A7", "未交运"),
        ("query_pickup", '{"order_id":"A7"}', "A7", "不可自提"),
        ("query_carrier", '{"order_id":"B2"}', "B2", "青鸟快递"),
        ("query_pickup", '{"order_id":"B2"}', "B2", "可以自提"),
        ("query_carrier", '{"order_id":"B2"}', "A7", "无权查询"),
        ("cancel", '{"order_id":"A7"}', "A7", "工具未开放"),
        ("query_carrier", "not JSON", "A7", "参数错误"),
        ("query_pickup", "[]", "A7", "参数错误"),
        ("query_pickup", '{"order_id":7}', "A7", "参数错误"),
        ("query_carrier", '{"order_id":"  "}', "A7", "参数错误"),
        ("query_pickup", '{"id":"B2"}', "B2", "参数错误"),
        ("query_carrier", '{"order_id":"A7","user":"admin"}', "A7", "参数错误"),
        ("query_carrier", '{"order_id":"Z9"}', "Z9", "没有记录"),
    ]
    count = 0
    for number, (name, raw, allowed, expected) in enumerate(cases, start=1):
        call = {"id": "task-" + str(number), "name": name, "arguments": raw}
        before = call.copy()
        try:
            result = code["route"](name, raw, allowed)
            if result != expected:
                print("route 未通过", number, call, allowed, "期望", expected, "实际", result)
                continue
            reply = code["respond"](call, allowed)
            target = {"role": "tool", "tool_call_id": before["id"], "content": expected}
            if reply != target or call != before:
                print("respond 未通过", number, "原输入", before, "当前输入", call,
                      "期望", target, "实际", reply)
                continue
        except NotImplementedError as error:
            print(error)
            return 1
        count += 1
    print("通过", count, "/", len(cases))
    return 0 if count == len(cases) else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("用法：python practice/check.py answers/student.py")
    sys.exit(check(sys.argv[1]))
