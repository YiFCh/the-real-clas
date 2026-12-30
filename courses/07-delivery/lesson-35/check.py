import pytest
from workbench.benchmark import evaluate,total


def test_business(w):
    a,b=evaluate(False),evaluate(True)
    assert len(a)==len(b)==30
    assert [r["q"] for r in a]==[r["q"] for r in b]
    assert total(b)["hits"]>total(a)["hits"]
    assert total(b)["supported"]>=10
    for row in b:
        if row["group"]!="policy":
            assert row["passed"] and row["source"] is None
    assert w.compare([True,False,False],[False,True,True])==[2,1]


def test_denominator(w):
    with pytest.raises(ValueError):
        w.compare([True],[])
    assert w.compare([],[])==[0,0]
