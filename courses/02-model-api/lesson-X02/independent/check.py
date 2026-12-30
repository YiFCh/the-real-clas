import math
from secrets import randbelow
import pytest


def test_threshold(w):
    scores = [7,7,7,7]
    for x, index in [(0,0), (0.4999,0), (0.5,1), (0.98,1)]:
        got = w.draw(scores, 1, 0.5, x)
        assert got == {"probabilities":[0.5,0.5], "index":index}
        assert type(got["index"]) is int
    assert scores == [7,7,7,7]


def test_shape(w):
    high = 8000 + randbelow(2000)
    for t in (0.5, 1, 3.5):
        x = math.exp(-1/t)
        mass = 1+x
        scores = [high,high-1,high-7]
        got = w.draw(scores, t, 0.9, 0.95)
        assert got["probabilities"] == pytest.approx([1/mass, x/mass], abs=1e-10)
        assert got["index"] == 1
    assert w.draw([1], 1, 1, 0.999) == {"index":0,"probabilities":[1.0]}


def test_reject(w):
    for args in [([],1,1,0), ([1],0,1,0), ([1],True,1,0), ([1],1,0,0), ([1],1,1,1),
                 ([1],1,1,-0.1), ([1],1,None,0.1), ([1],1,0.1,float("nan"))]:
        with pytest.raises(ValueError):
            w.draw(*args)
