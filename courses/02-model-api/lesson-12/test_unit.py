import unittest
from check import load_work

work = load_work("lesson-12")


import json
import os
from unittest.mock import patch, Mock
from support.service import process
from support.sample import sample
from support.desk import online, replay


def body(text):
    return {"status":200, "body":json.dumps(sample(text))}


class Flow(unittest.TestCase):
    def test_routes(self):
        for text, state in [(" ","响应异常"), ("{","内容格式错误"), ("{}","缺字段"),
                            ('{"order_id":"A7","intent":"pay"}',"字段非法"),
                            ('{"order_id":null,"intent":"return"}',"待澄清"),
                            ('{"order_id":"A7","intent":"unknown"}',"待澄清")]:
            fetch = Mock(return_value=body(text))
            self.assertEqual(process(fetch,"A7",2,[]),{"state":state})
            fetch.assert_called_once()
        self.assertEqual(process(replay,"B2",1,[]),{"state":"范围不符"})

    def test_limits(self):
        events = []
        fetch = Mock(side_effect=[TimeoutError, replay()])
        self.assertEqual(process(fetch,"A7",2,events)["state"],"待人工确认")
        self.assertEqual(events,[{"attempt":1,"code":"timeout"},{"attempt":2,"code":200}])
        for status in [401,403,400]:
            fetch = Mock(return_value={"status":status})
            process(fetch,"A7",2,[])
            fetch.assert_called_once()
        fetch = Mock()
        process(fetch, "A7", 0, [])
        fetch.assert_not_called()

    def test_invalid_budget_never_sends(self):
        for limit in [True, False, 1.0, 2.0, -1, 0, 3, "1", None]:
            fetch = Mock()
            self.assertEqual(process(fetch,"A7",limit,[]),{"state":"预算无效"})
            fetch.assert_not_called()

    def test_blank_identifier(self):
        fetch = Mock(return_value=body('{"order_id":" ","intent":"return"}'))
        self.assertEqual(process(fetch,"A7",2,[]),{"state":"字段非法"})
        fetch.assert_called_once()

    def test_fake_online(self):
        with patch.dict(os.environ,DASHSCOPE_API_KEY="demo-only"),patch("http.client.HTTPSConnection") as ctor:
            conn = ctor.return_value
            conn.getresponse.return_value = Mock(status=200, read=Mock(return_value=replay()["body"].encode()))
            events = []
            self.assertEqual(process(online,"A7",1,events)["draft"]["order_id"],"A7")
            sent = json.loads(conn.request.call_args.kwargs["body"])
            self.assertEqual(sent["messages"][0]["role"],"system")
            self.assertIn("A7",sent["messages"][1]["content"])
            self.assertNotIn("demo-only",str(events))
            conn.request.assert_called_once()

    def test_practice(self):
        for values, result in [([503,503],[503,503]),([401],[401]),([TimeoutError,200],["timeout",200]),([429],[429])]:
            fetch = Mock(side_effect=values)
            self.assertEqual(work.once_more(fetch),result)
            self.assertEqual(fetch.call_count,len(result))
