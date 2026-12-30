import pytest
from workbench.planning import schedule, run, FIXED


def test_prerequisites(w):
    assert w.ready({"订单","政策"})
    assert not w.ready({"政策"})
    assert not w.ready({"订单"})
    for plan in [{},dict(FIXED,退款=[]),dict(FIXED,草稿=["订单"]),
                 dict(FIXED,订单=["草稿"]),dict(FIXED,政策=["未知"])]:
        with pytest.raises(ValueError):
            schedule(plan,3)
    with pytest.raises(ValueError):
        schedule(FIXED,2)


def test_draft(w):
    assert run(FIXED,("lin","north"),"A7",3)["草稿"] == ["A7","未发货","N2"]
    assert run(FIXED,("mei","north"),"A7",3)=={"缺失":"订单"}
