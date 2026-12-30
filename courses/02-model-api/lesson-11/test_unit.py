import unittest
from check import load_work

work = load_work("lesson-11")


import json
from support.schema import parse
from pydantic import ValidationError


class Fields(unittest.TestCase):
    def test_required(self):
        with self.assertRaises(ValidationError) as caught:
            parse('{"intent":"shipment"}')
        self.assertEqual(caught.exception.errors()[0]["loc"][0], "order_id")
        self.assertIsNone(parse('{"intent":"shipment","order_id":null}')["order_id"])

    def test_invalid(self):
        for extra in [{"intent":"cancel"}, {"order_id":1}, {"approved":True},{"order_id":" "}]:
            data = {"intent":"return","order_id":"A7"}
            data.update(extra)
            with self.assertRaises(ValueError):
                parse(json.dumps(data))
            self.assertIsNone(work.callback(dict(data, needs_callback=True)))

    def test_boolean(self):
        data = {"order_id":None,"intent":"unknown"}
        self.assertIsNone(work.callback(data))
        for value in [1,0,"true","false",None]:
            self.assertIsNone(work.callback(dict(data, needs_callback=value)))
        for value in [True,False]:
            valid = dict(data, needs_callback=value)
            self.assertEqual(work.callback(valid),valid)
