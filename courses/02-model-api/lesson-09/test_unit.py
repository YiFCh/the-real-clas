import unittest
from check import load_work

work = load_work("lesson-09")


from unittest.mock import patch, Mock
import json
import os
from support.gateway import live
from support.protocol import reply
from support.sample import sample


class API(unittest.TestCase):
    def test_response(self):
        result = sample(" x ")
        del result["usage"]
        self.assertIsNone(reply(result)["usage"])
        self.assertEqual(work.first_text(result), "x")

    def test_bad_data(self):
        for data in [{}, {"choices":[]}, {"choices":[1]}, sample(None), sample("  "),
                     {"choices":[{"message":{"role":"user","content":"x"},"finish_reason":"stop"}]},
                     {"choices":[{"message":{"role":"assistant","content":"x"},"finish_reason":"length"}]}]:
            with self.assertRaises(ValueError):
                reply(data)
            self.assertIsNone(work.first_text(data))

    def test_no_key(self):
        with patch.dict(os.environ, {}, clear=True), patch("http.client.HTTPSConnection") as ctor:
            with self.assertRaises(ValueError):
                live([])
            ctor.assert_not_called()

    def test_https_mock(self):
        with patch.dict(os.environ, DASHSCOPE_API_KEY="demo-only"), patch("http.client.HTTPSConnection") as ctor:
            conn = ctor.return_value
            conn.getresponse.return_value = Mock(status=200, read=Mock(return_value=json.dumps(sample("ok")).encode()))
            inputs = [{"role":"user","content":"test"}]
            self.assertEqual(live(inputs)["text"],"ok")
            ctor.assert_called_once_with("dashscope.aliyuncs.com", timeout=15)
            conn.request.assert_called_once()
            body = json.loads(conn.request.call_args.kwargs["body"])
            self.assertEqual(body["messages"],inputs)
            self.assertNotIn("demo-only", str(body))
            conn.close.assert_called_once()
