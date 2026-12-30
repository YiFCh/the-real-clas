import unittest
from check import load_work

work = load_work("lesson-X01")


class Session(unittest.TestCase):
    def test_branch(self):
        source = [{"tags": ["x"]}]
        result = work.branch(source)
        self.assertEqual(result, source)
        result[0]["tags"].append("y")
        self.assertEqual(source, [{"tags": ["x"]}])

    def test_empty(self):
        source = []
        result = work.branch(source)
        self.assertEqual(result, [])
        self.assertIsNot(result, source)
