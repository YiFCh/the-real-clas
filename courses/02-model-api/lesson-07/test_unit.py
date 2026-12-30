import unittest
from check import load_work

work = load_work("lesson-07")


from support.settings import settings


class Config(unittest.TestCase):
    def test_missing(self):
        for env in [{}, {"DASHSCOPE_API_KEY":" "}]:
            with self.assertRaises(ValueError):
                settings(env)
        self.assertEqual(work.pick({}), "offline")

    def test_no_secret(self):
        with self.assertRaises(ValueError) as caught:
            settings({"DASHSCOPE_API_KEY":"demo-only","DASHSCOPE_MODEL":" "})
        self.assertNotIn("demo-only", str(caught.exception))
        with self.assertRaises(ValueError) as caught:
            work.pick({"MODEL":" ", "KEY":"demo-only"})
        self.assertNotIn("demo-only", str(caught.exception))

    def test_model(self):
        self.assertEqual(settings({"DASHSCOPE_API_KEY":"k"})["model"],"qwen-plus-latest")
        self.assertEqual(work.pick({"MODEL":"  small ", "KEY":"demo-only"}),"small")
