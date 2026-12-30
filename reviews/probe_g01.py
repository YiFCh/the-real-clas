"""证明旧常量答案会在新数据上答错，且非法输入实际到达被测节点。"""
from secrets import token_hex
from unittest.mock import Mock
from types import SimpleNamespace
import runpy

from reviews.independent import ROOT, load


def show(code):
    return ["c1", "未发货" if code == "A7" else "不可查询", 0]


def main():
    lesson = ROOT / "courses/03-agent-development/lesson-G01"
    old = SimpleNamespace(show=show)
    for name, test in runpy.run_path(str(lesson / "regression.py")).items():
        if name.startswith("test_"):
            test(old)
            print("常量通过旧检查", name)
    with load(ROOT / "solutions/lesson-G01/alternative.py") as student:
        order = "T" + token_hex(4)
        expected = "已到驿站" + token_hex(3)
        tool = Mock(return_value=expected)
        state = dict(code=order, request_id="c1", left=1)
        result = student.build(tool).invoke(state)
        tool.assert_called_once_with(order)
        got = [result["reply"].tool_call_id, result["reply"].content, result["left"]]
        assert got == ["c1", expected, 0]
        assert show(order) != got
        print("陌生订单", order, "旧常量", show(order), "正确", got)
        # 代理只记录调用，所有返回与异常由候选实现产生。
        seen = []
        for node in ("plan", "read"):
            def record(s, *args, target=getattr(student, node), label=node, **kwargs):
                if "request_id" in s and s["request_id"] is False:
                    seen.append((label, s["request_id"]))
                return target(s, *args, **kwargs)
            setattr(student, node, record)
        runpy.run_path(str(lesson / "check.py"))["test_budget"](student)
        assert ("plan", False) in seen and ("read", False) in seen
        print("非法 request_id 到达被测函数", seen, "工具未调用")


if __name__ == "__main__":
    main()
