import unittest
from check import load_work

work = load_work("lesson-06")


from pathlib import Path
from tempfile import TemporaryDirectory
from support.batch import from_file


class FileBatch(unittest.TestCase):
    def test_file(self):
        path = Path("lesson-06/shift.json")
        expected = {"total":6,"errors":[[2,"缺键"],[3,"坏数字"]]}
        self.assertEqual(from_file(path), expected)
        self.assertEqual(work.replay(path.read_text(encoding="utf-8")), expected)

    def test_bad_shape(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "test.json"
            for data in ["{}", "[1]", "{"]:
                p.write_text(data, encoding="utf-8")
                with self.assertRaises(ValueError):
                    from_file(p)
                self.assertIsNone(work.replay(data))

    def test_skip(self):
        for text in ['[{"state":"cancelled"}]', '[]']:
            self.assertEqual(work.replay(text), {"total":0,"errors":[]})
