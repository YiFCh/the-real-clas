from workbench.vectors import nearest
import pytest


def test_geometry(w):
    assert w.similarity([1,0],[3,4])==0.6
    assert w.similarity([0],[3])==0
    with pytest.raises(ValueError):
        w.similarity([1],[1,2])


def test_words(w):
    assert nearest("退货",[{"id":"1","text":"退货"}])[0][1]=="1"
    assert nearest("查",[])==[]
