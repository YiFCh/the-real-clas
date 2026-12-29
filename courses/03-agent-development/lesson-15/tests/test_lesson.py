"""教师回归测试。网络请求全部替换成本地响应。"""
import contextlib
import copy
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples"))
import step05
import step06_live as live


def request(name="query_order", raw='{"order_id":"A7"}', call_id="c17"):
    return {"role": "assistant", "tool_calls": [{
        "id": call_id, "type": "function", "function": {"name": name, "arguments": raw},
    }]}


class ToolTests(unittest.TestCase):
    def test_id_is_not_order(self):
        message = request(call_id="c99")
        original = copy.deepcopy(message)
        spy = Mock(wraps=step05.query_order)
        with patch.dict(step05.tools, query_order=spy):
            reply = step05.handle_one(message, "A7")
        self.assertEqual(reply, {"role": "tool", "tool_call_id": "c99", "content": "未发货"})
        spy.assert_called_once_with("A7")
        self.assertEqual(message, original)

    def test_second_tool(self):
        reply = step05.handle_one(request("query_eta", '{"order_id":"B2"}'), "B2")
        self.assertEqual(reply["content"], "预计明日送达")

    def test_missing_record(self):
        reply = step05.handle_one(request(raw='{"order_id":"Z9"}'), "Z9")
        self.assertEqual(reply["content"], "查询失败：没有可用记录")

    def test_declines_before_running_either_tool(self):
        one, two = Mock(), Mock()
        with patch.dict(step05.tools, query_order=one, query_eta=two):
            for data in [None, 3, {}, "x" * 257, "{", "null", "3", "[]", "{}",
                         '{"order_id":false}', '{"order_id":" "}', '{"order_id":7}',
                         '{"order_id":"B2"}', '{"order_id":"A7","admin":true}']:
                with self.subTest(data=data):
                    reply = step05.handle_one(request(raw=data), "A7")
                    self.assertTrue(reply["content"].startswith("拒绝："))
                    self.assertEqual(reply["tool_call_id"], "c17")
            for name in ["cancel_order", "QUERY_ORDER", None, []]:
                self.assertEqual(step05.handle_one(request(name), "A7")["content"], "拒绝：工具未开放")
            one.assert_not_called()
            two.assert_not_called()

    def test_wrong_envelope_stops_before_dispatch(self):
        call = request()["tool_calls"][0]
        with patch.object(step05, "execute") as execute:
            for item in [None, {}, {"role": "user"}, request(call_id="  "), request(call_id=3),
                         *[{"role": "assistant", "tool_calls": calls} for calls in
                           (None, [], [call, call], [None], [{}], [{"type": "function", "id": "x"}])]]:
                with self.subTest(item=item), self.assertRaises(ValueError):
                    step05.handle_one(item, "A7")
            execute.assert_not_called()


class ScriptTests(unittest.TestCase):
    def run_file(self, name, *args):
        env = dict(os.environ, PYTHONIOENCODING="utf-8")
        env.pop("DASHSCOPE_API_KEY", None)
        return subprocess.run([sys.executable, name, *args], cwd=ROOT, capture_output=True,
                              env=env, encoding="utf-8", timeout=10)

    def test_five_steps(self):
        for n, expected in enumerate(["未发货", "进入查询函数 A7", "解码后 <class 'dict'>",
                                      "待发货后更新", "消息条数 3"], 1):
            r = self.run_file("examples/step%02d.py" % n)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn(expected, r.stdout)

    def test_intentional_first_failure(self):
        r = self.run_file("practice/broken.py")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("TypeError", r.stderr)

    def test_practice_checker_rejects_template(self):
        r = self.run_file("practice/check.py", "practice/student.py")
        self.assertEqual(r.returncode, 1)
        self.assertIn("分发逻辑", r.stdout)

    def test_practice_checker_accepts_reference(self):
        r = self.run_file("practice/check.py", "../../../solutions/lesson-15/reference.py")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("通过 13 / 13", r.stdout)


class OptionalNetworkLabTests(unittest.TestCase):
    def test_default_no_network(self):
        with patch.object(live, "post") as post, patch.object(sys, "argv", ["step06_live.py"]):
            self.assertEqual(live.main(), 0)
            post.assert_not_called()

    def test_missing_key(self):
        with patch.object(live, "post") as post, patch.dict(os.environ, {}, clear=True), \
                patch.object(sys, "argv", ["step06_live.py", "--live"]):
            self.assertEqual(live.main(), 2)
            post.assert_not_called()

    def test_http_simulation_round_trip(self):
        responses = []
        for msg in [request(), {"role": "assistant", "content": "订单还没发货。"}]:
            responses.append(Mock(status=200, read=Mock(return_value=json.dumps(
                {"choices": [{"message": msg}]}).encode())))
        with patch("http.client.HTTPSConnection") as ctor:
            conn = ctor.return_value
            conn.getresponse.side_effect = responses
            live.run("test-only", "offline")
        self.assertEqual(conn.request.call_count, 2)
        self.assertEqual(conn.close.call_count, 2)
        first, second = [json.loads(c.kwargs["body"]) for c in conn.request.call_args_list]
        self.assertEqual(len(first["tools"]), 2)
        self.assertEqual(len(first["messages"]), 1)
        self.assertNotIn("tools", second)
        self.assertEqual(second["messages"][1], request())
        self.assertEqual(second["messages"][2],
                         {"role": "tool", "tool_call_id": "c17", "content": "未发货"})

    def test_no_second_request_on_refusal_or_no_tool(self):
        for msg in [request("cancel"), {"role": "assistant", "content": "猜测已发货"}]:
            with patch.object(live, "post", return_value=msg) as post:
                with self.assertRaises(ValueError):
                    live.run("test-only", "offline")
                self.assertEqual(post.call_count, 1)

    def test_unauthorized_does_not_expose_headers(self):
        with patch("http.client.HTTPSConnection") as ctor, \
                patch.dict(os.environ, DASHSCOPE_API_KEY="test-only"), \
                patch.object(sys, "argv", ["step06_live.py", "--live"]), \
                contextlib.redirect_stdout(io.StringIO()) as output:
            conn = ctor.return_value
            conn.getresponse.return_value.status = 401
            self.assertEqual(live.main(), 1)
            self.assertIn("401", output.getvalue())
            self.assertNotIn("test-only", output.getvalue())
            conn.close.assert_called_once()


class ExerciseReviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.path.insert(0, str(ROOT.parents[2] / "solutions" / "lesson-15"))
        import batch
        cls.exercise = batch

    def test_invalid_last_id_blocks_entire_batch(self):
        first = {"id": "r1", "name": "query_pickup", "arguments": '{"order_id":"A7"}'}
        for last in [{}, {"id": 3}, {"id": " "}, {"id": "r1"}]:
            with patch.object(self.exercise, "respond") as respond:
                with self.assertRaises(ValueError):
                    self.exercise.batch([first, last], "A7")
                respond.assert_not_called()

    def test_batch_order_and_empty(self):
        first = {"id": "r2", "name": "query_pickup", "arguments": '{"order_id":"A7"}'}
        second = dict(first, id="r1", name="query_carrier")
        self.assertEqual(self.exercise.batch([], "A7"), [])
        self.assertEqual(self.exercise.batch([first, second], "A7"), [
            {"role": "tool", "tool_call_id": "r2", "content": "不可自提"},
            {"role": "tool", "tool_call_id": "r1", "content": "未交运"},
        ])

    def test_reference_does_not_read_unauthorized_orders(self):
        import reference
        with patch.object(reference, "query_pickup") as pickup:
            result = reference.route("query_pickup", '{"order_id":"B2"}', "A7")
            self.assertEqual(result, "无权查询")
            pickup.assert_not_called()

    def test_two_minimal_repairs(self):
        broken = (ROOT / "practice" / "broken.py").read_text(encoding="utf-8")
        first = broken.replace('arguments = call["arguments"]',
                               'arguments = json.loads(call["arguments"])')
        with self.assertRaisesRegex(ValueError, "编号"):
            exec(first, {})
        fixed = first.replace('"tool_call_id": order_id', '"tool_call_id": call["id"]')
        for call_id in ["c17", "r88"]:
            scope = {}
            exec(fixed.replace("c17", call_id), scope)
            self.assertEqual(scope["reply"],
                             {"role": "tool", "tool_call_id": call_id, "content": "未发货"})
