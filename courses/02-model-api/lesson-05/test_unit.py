import unittest
from check import load_work

work = load_work("lesson-05")


from support.totals import summarize


class Totals(unittest.TestCase):
    def test_keep_going(self):
        rows = [{}, {"state": "done"}, {"state": "done", "minutes": "x"},
                {"state": "done", "minutes": "3"}, {"state": "cancelled"}]
        self.assertEqual(summarize(rows), {"total": 3, "errors": [[1,"缺键"], [2,"缺键"], [3,"坏数字"]]})
        self.assertEqual(work.invalid(rows), [1, 2, 3])

    def test_empty(self):
        self.assertEqual(summarize([]), {"total": 0, "errors": []})
        self.assertEqual(work.invalid([]), [])

    def test_boolean(self):
        rows = [{"state":"done","minutes":x} for x in [False, "0", "-3", None, 4]]
        self.assertEqual(work.invalid(rows), [1, 3, 4, 5])
        self.assertEqual(len(summarize(rows)["errors"]), 4)
