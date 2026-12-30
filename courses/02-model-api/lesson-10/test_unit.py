import unittest
from check import load_work

work = load_work("lesson-10")


from copy import deepcopy
from support.prompt import messages


class Context(unittest.TestCase):
    def test_order(self):
        rows = [{"ticket":2,"text":"A7"},{"ticket":1,"text":"B2"},{"ticket":2,"text":"ok"}]
        original = deepcopy(rows)
        items = messages(rows, 2, "现在呢")
        self.assertEqual(items[0]["role"],"system")
        self.assertEqual([x["content"] for x in items[1:]],["A7","ok","现在呢"])
        self.assertEqual(work.select(rows,2),["A7","ok"])
        self.assertEqual(rows,original)

    def test_different_rows(self):
        from fields import measure
        self.assertEqual(measure([{"order_id":"A7"},{"intent":"shipment"}]),[2,0,1,1,0])
        self.assertEqual(measure([]),[0,0,0,0,0])

    def test_blank(self):
        self.assertEqual(work.select([{"ticket":1,"text":" "},{"ticket":1,"text":" A7 "}],1), ["A7"])

    def test_no_leak(self):
        first = messages([],1,"B2")
        second = messages([],2,"A7")
        self.assertNotIn("B2",str(second))
        self.assertNotIn("A7",str(first))
        self.assertEqual(work.select([],1),[])
