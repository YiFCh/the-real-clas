from copy import deepcopy
from secrets import randbelow
from contextlib import redirect_stdout
from io import StringIO


def done(value):
    return {"state":"done", "minutes":value}


def test_recover(w):
    n = 11 + randbelow(1000)
    rows = [done("0"), None, {}, {"state":"cancelled"}, done(str(n)), {"state":"done"},
            {"state":"pending"}, done("1450"), done("0009")]
    orig = deepcopy(rows)
    with redirect_stdout(StringIO()) as out:
        result = w.audit(rows)
    assert result == {"total":n+9, "errors":[[2,"结构"],[3,"缺键"],[6,"缺键"],[7,"状态"],[8,"超限"]]}
    assert type(result["total"]) is int
    assert rows == orig and not out.getvalue()
    assert w.audit([]) == {"total":0,"errors":[]}


def test_strict(w):
    bad = ["", "-1", "1 ", "²", "０３", True, 10, 1.5, None, "00000", "9"*5000]
    result = w.audit([done(v) for v in bad] + [done("1440"), done("1441")])
    errors = [[i+1,"格式"] for i in range(len(bad))] + [[len(bad)+2,"超限"]]
    assert result == {"total":1440, "errors":errors}


def test_cancel(w):
    assert w.audit([{"state":"cancelled"}, {"state":"cancelled","minutes":True}, done("42")]) == {"total":42,"errors":[]}
