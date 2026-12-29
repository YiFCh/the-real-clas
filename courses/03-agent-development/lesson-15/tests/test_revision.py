"""教学顺序、模块接口、失败归因。所有输入离线。"""
import contextlib
import io
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"
sys.path.insert(0, str(EXAMPLES))
import evaluate
import step05
import step06_live
from step05b_decode import decode
from step05c_scope import checked_order


def run(*args):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    env.pop("COURSE_DEMO_UNSET_15", None)
    env.pop("DASHSCOPE_API_KEY", None)
    return subprocess.run([sys.executable, *args], env=env, text=True, cwd=ROOT,
                          encoding="utf-8", capture_output=True, timeout=10, check=True).stdout.strip()


class TeachingSteps(unittest.TestCase):
    def test_minimal_experiments(self):
        page = (ROOT / "syntax.md").read_text(encoding="utf-8")
        pairs = re.findall(r"```python\n(.*?)```\s*```text\n(.*?)\n```", page, re.S)
        self.assertEqual(len(pairs), page.count("```python"))
        self.assertGreaterEqual(len(pairs), 17)
        for i, (code, answer) in enumerate(pairs, 1):
            with self.subTest(lab=i):
                self.assertEqual(run("-c", code), answer)

    def test_import_guard(self):
        self.assertEqual(run("labs/palette.py"), "直接运行")
        self.assertEqual(run("labs/use_palette.py"), "蓝")
        self.assertEqual(run("-c", "import sys; sys.path.insert(0,'examples'); import step05"), "")

    def test_each_step_runs_in_isolation(self):
        scripts = {
            "step05a_request.py": "c17",
            "step05b_decode.py": "{'order_id': 'A7'}",
            "step05c_scope.py": "A7",
            "step05d_dispatch.py": "执行工具 query_order A7\n未发货",
            "step05e_reply.py": "{'role': 'tool', 'tool_call_id': 'c17', 'content': '未发货'}",
        }
        for script, answer in scripts.items():
            with self.subTest(script=script), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / script
                path.write_bytes((EXAMPLES / script).read_bytes())
                self.assertEqual(run(str(path)), answer)

    def test_short_circuit_before_lookup(self):
        self.assertEqual(step05.execute([], "bad json", "A7"), "拒绝：工具未开放")

    def test_decode_limit_and_shape_are_separate(self):
        self.assertEqual(decode("[]" + " " * 254), [])
        with self.assertRaisesRegex(ValueError, "256"):
            decode("[]" + " " * 255)
        with self.assertRaisesRegex(ValueError, "order_id"):
            checked_order(decode("[]"), "A7")

    def test_refusal_preserves_id(self):
        original = (EXAMPLES / "step05.py").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "guard.py"
            for source in EXAMPLES.glob("step05?_*.py"):
                (path.parent / source.name).write_bytes(source.read_bytes())
            path.write_text(original.replace("c17", "c88").replace('{"order_id":"A7"}',
                            '{"order_id":"B2"}'), encoding="utf-8")
            text = run(str(path))
            self.assertIn("c88", text)
            self.assertIn("拒绝：不在本次授权范围", text)
            self.assertNotIn("执行工具", text)


class Evaluation(unittest.TestCase):
    def test_wrong_tool_even_if_answer_matches(self):
        self.assertEqual(evaluate.replay("query_eta", "待发货后更新"), "选错工具")
        self.assertEqual(evaluate.replay("query_eta", "未发货"), "选错工具")

    def test_contradiction(self):
        self.assertEqual(evaluate.replay("query_order", "已发货"), "回答矛盾")
        self.assertEqual(evaluate.replay("query_order", "未发货"), "通过")

    def test_compare_against_actual_reply(self):
        with patch.object(step05, "run_tool", return_value="已发货"):
            self.assertEqual(evaluate.replay("query_order", "未发货"), "回答矛盾")
        with patch.object(step05, "run_tool", return_value="查询失败：没有可用记录"):
            self.assertEqual(evaluate.replay("query_order", "已发货"), "无有效结果")

    def test_not_substring_matching(self):
        for answer in ["未发货，明天到", "还没发货", "", None]:
            self.assertEqual(evaluate.replay("query_order", answer), "待人工复核")

    def test_metric_denominators(self):
        self.assertEqual(run("examples/evaluate.py").splitlines()[-3:], [
            "选对工具 3 / 4", "有状态证据且严格一致 1 / 3", "端到端通过 1 / 4"])
        extra = [{"id": "E", "name": "query_eta", "answer": "未发货"},
                 {"id": "F", "name": "query_order", "answer": ""}]
        with contextlib.redirect_stdout(io.StringIO()) as out:
            evaluate.report(evaluate.cases + extra)
            evaluate.report(extra[:1])
        self.assertIn("选对工具 4 / 6\n有状态证据且严格一致 1 / 4\n端到端通过 1 / 6", out.getvalue())
        self.assertIn("有状态证据且严格一致 0 / 0", out.getvalue())

    def test_live_wrong_tool_stops_before_lookup(self):
        call = {"type": "function", "id": "f1", "function": {
            "name": "query_eta", "arguments": '{"order_id":"A7"}'}}
        msg = {"role": "assistant", "tool_calls": [call]}
        with patch.object(step06_live, "post", return_value=msg) as post, \
                patch.object(step05, "run_tool") as tool:
            with self.assertRaisesRegex(ValueError, "不匹配"):
                step06_live.run("offline", "offline")
            post.assert_called_once()
            tool.assert_not_called()
