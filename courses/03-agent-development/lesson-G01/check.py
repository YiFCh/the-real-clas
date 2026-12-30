from workbench.first_graph import build
import pytest


def test_messages(w):
    assert w.show("A7")==["c1","未发货",0]
    assert w.show("B2")[1]=="不可查询"


def test_zero(w):
    with pytest.raises(ValueError):
        build().invoke({"code":"A7","left":0})
