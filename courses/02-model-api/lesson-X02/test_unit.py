import unittest
from check import load_work

work = load_work("lesson-X02")


import contextlib
import io
with contextlib.redirect_stdout(io.StringIO()):
    from softmax import probabilities
    from nucleus import keep


class Sampling(unittest.TestCase):
    def test_temperature(self):
        self.assertGreater(probabilities([2,1,0],0.5)[0], probabilities([2,1,0],1)[0])
        with self.assertRaises(ValueError):
            probabilities([1],0)

    def test_threshold(self):
        self.assertEqual(keep([{"label":"a","prob":0.5},{"label":"b","prob":0.5}],0.5),["a"])
        self.assertEqual(work.prefix([0.5,0.5],0.5),1)
        self.assertEqual(work.prefix([0.5,0.5],0.8),2)

    def test_end(self):
        self.assertEqual(work.prefix([],1),0)
        self.assertEqual(work.prefix([0.3,0.2],1),2)
