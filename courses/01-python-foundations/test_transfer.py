"""教师用变式。只替换仓库示例中的固定输入，不执行任何学员文件。"""
import ast
import contextlib
import io
from pathlib import Path
import unittest

BASE = Path(__file__).resolve().parent


def run_example(lesson, filename, **inputs):
    path = BASE / f"lesson-0{lesson}" / "examples" / filename
    tree = ast.parse(path.read_text(encoding="utf-8"))
    # 每个指定名字只替换第一次赋值，保留所有后续更新。
    for node in tree.body:
        if isinstance(node, ast.Assign):
            name = node.targets[0].id
            if name in inputs:
                node.value = ast.parse(repr(inputs.pop(name)), mode="eval").body
    if inputs:
        raise AssertionError(f"示例已改名，未替换 {list(inputs)}")
    scope = {}
    with contextlib.redirect_stdout(io.StringIO()) as output:
        exec(compile(tree, str(path), "exec"), scope)
    return output.getvalue().splitlines(), scope


class Transfer(unittest.TestCase):
    def test_01_value_and_time(self):
        lines, env = run_example(1, "01_early.py", left=9)
        self.assertEqual(lines, ["9"])
        self.assertEqual(env["left"], 8)
        self.assertEqual(run_example(1, "03_history.py", left=9)[0], ["9", "8", "7"])

    def test_02_conditions(self):
        for event, positive in [("ok", 1), ("error", 1), ("skip", 2), ("", 2)]:
            for left, expected in [(0, 0), (2, positive)]:
                for file in ("02_split.py", "03_join.py"):
                    with self.subTest(event=event, left=left, file=file):
                        _, env = run_example(2, file, event=event, left=left)
                        self.assertEqual(env["left"], expected)

    def test_03_skipped_and_empty(self):
        one = {"id": "X", "status": "open"}
        skip = {"id": "Y", "status": "closed"}
        for tickets, result in [([], []), ([skip], []), ([one, skip, one], ["X", "X"])]:
            _, env = run_example(3, "02_trace.py", tickets=tickets)
            self.assertEqual(env["result"], result)

    def test_04_independent_calls(self):
        _, env = run_example(4, "03_return.py")
        select = env["pending_ids"]
        one = {"id": "X", "status": "open"}
        skip = {"id": "Y", "status": "closed"}
        first = select([skip, one, one])
        self.assertEqual(select([skip]), [])
        self.assertEqual(select([]), [])
        self.assertEqual(first, ["X", "X"])
        self.assertEqual(len(first) + len(select([one])), 3)

    def test_04_three_indentations(self):
        original = (BASE / "lesson-04/examples/04_early.py").read_text(encoding="utf-8")
        tickets = [{"id": "X1", "status": "closed"}, {"id": "X2", "status": "open"},
                   {"id": "X3", "status": "open"}]
        for indent, want in [(12, ["X2"]), (8, []), (4, ["X2", "X3"])]:
            with self.subTest(indent=indent):
                scope = {}
                with contextlib.redirect_stdout(io.StringIO()):
                    exec(original.replace("        return result", " " * indent + "return result"), scope)
                self.assertEqual(scope["pending_ids"](tickets), want)

    def test_04_wrong_indent(self):
        _, env = run_example(4, "04_early.py")
        self.assertIsNone(env["pending_ids"]([]))
        self.assertEqual(env["pending_ids"](env["morning"]), ["T1"])


if __name__ == "__main__":
    unittest.main()
