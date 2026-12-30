from contextlib import redirect_stdout
from copy import deepcopy
from io import StringIO
from secrets import randbelow
from unittest.mock import patch


def test_return(w):
    n = 7 + randbelow(200)
    rows = [{"state": "skip"}, {"state": "ready", "minutes": "00"+str(n)},
            {"state": "draft", "minutes": "bad"}, {"state": "ready", "minutes": "2"}]
    before = deepcopy(rows)
    with redirect_stdout(StringIO()) as out:
        for data, expected in ((rows,n+2), ([],0), (rows[:1],0), (rows,n+2)):
            value = w.minutes_of(data)
            assert type(value) is int and value == expected
        assert w.shift(rows, rows[-1:], 13) == n+17
        assert w.shift([], [], 8) == 8
    assert out.getvalue() == "" and rows == before


def test_handoff(w):
    seen = []
    a, b = [{"state":"skip"}], []
    values = [randbelow(50)+1, 71+randbelow(90)]

    def measured(batch):
        seen.append(batch)
        return values[len(seen)-1]

    with patch.object(w, "minutes_of", measured):
        received = w.shift(a, b, 4)
    assert seen == [a, b]
    assert type(received) is int and received == sum(values)+4
