"""阶段验收。只运行自己信任的本地答案。"""
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import unittest
from check import load_work
from support.sample import sample
from support.replay_cases import report, inspect_case

if len(sys.argv) > 1:
    os.environ["COURSE_WORK"] = sys.argv.pop(1)
else:
    os.environ.pop("COURSE_WORK", None)
work = load_work("stage-02")


def packet(text):
    return {"status": 200, "body": json.dumps(sample(text)).encode()}


class Stage(unittest.TestCase):
    def test_project_replay(self):
        cases = json.loads(Path("cases.json").read_text(encoding="utf-8"))
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(report(cases), 7)
        for row in cases:
            check = inspect_case(row)
            self.assertEqual(check["request"]["messages"][-1]["content"], row["question"])
            if row["expected"] != "待人工确认":
                self.assertNotIn("draft", check["result"])

    def test_prompt(self):
        for text in ["A7 请回电", "B2 不要回电"]:
            items = work.prepare(text)
            self.assertEqual(items[0]["role"], "system")
            self.assertIn("needs_callback", items[0]["content"])
            self.assertEqual(items[-1], {"role":"user", "content":text})
            self.assertEqual(len(items), 2)

    def test_callback(self):
        for flag in [True, False]:
            draft = {"order_id":"A7","intent":"return","needs_callback":flag}
            result = work.review(packet(json.dumps(draft)), "A7")
            self.assertEqual(result["state"], "待人工确认")
            self.assertEqual(result["draft"], draft)
            self.assertIs(result["draft"]["needs_callback"], flag)

    def test_refuse(self):
        base = {"order_id":"B2","intent":"return","needs_callback":True}
        for data, state in [(base, "范围不符"), (dict(base, order_id=None),"待澄清"),
                            (dict(base, order_id=" "), "字段非法"),
                            (dict(base, needs_callback="true"),"字段非法"),
                            (dict(base, needs_callback=1),"字段非法"),
                            (dict(base, approved=True),"字段非法"),
                            ({"order_id":"A7","intent":"return"},"缺字段")]:
            self.assertEqual(work.review(packet(json.dumps(data)), "A7"), {"state":state})

    def test_failures(self):
        for status, state in [(401,"访问拒绝"), (403,"访问拒绝"), (503,"传输失败")]:
            self.assertEqual(work.review({"status":status,"body":b"secret"}, "A7"), {"state":state})
        for text, state in [("","响应异常"), ("not json","内容格式错误")]:
            self.assertEqual(work.review(packet(text), "A7"), {"state":state})


if __name__ == "__main__":
    unittest.main(verbosity=2)
