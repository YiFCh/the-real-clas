import pytest
from workbench.contest import CASES, trial


def test_compare(w):
    assert w.prefer([True,False],[True,True])
    assert not w.prefer([True,False,False],[False,True,True])
    assert not w.prefer([True],[True])
    with pytest.raises(ValueError):
        w.prefer([True],[])
    with pytest.raises(ValueError):
        w.prefer([True],[False,False])
    for case in CASES:
        for i,ver in enumerate(["固定","单助手","协作"]):
            row=trial(case,ver)
            assert row["passed"] and len(row["calls"])==i


def test_counterexample(w):
    assert not trial(("lin","A7","已发货"),"协作")["passed"]
