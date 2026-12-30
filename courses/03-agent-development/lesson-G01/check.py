from workbench.first_graph import build
import pytest


def test_messages(w):
    assert w.show("A7")==["c1","未发货",0]
    assert w.show("B2")[1]=="不可查询"


def test_zero(w):
    with pytest.raises(ValueError):
        build().invoke({"code":"A7","left":0})

    from workbench.first_graph import query
    for value in [True,1.5,0]:
        with pytest.raises(ValueError):
            query({"left":value})

def test_handoff(w):
    from workbench.graph_steps import tiny, manual, trace
    assert tiny()==[{"加一":{"number":3}}]
    for code,expected in [("A7","未发货"),("B2","不可查询")]:
        out=manual(code)
        assert out["code"]==code and out["reply"].content==expected
        assert trace(code)==[["建议","c1",code],["回执","c1",expected,0]]
        assert w.show(code)==["c1",expected,0]
