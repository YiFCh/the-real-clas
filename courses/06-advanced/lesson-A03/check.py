from tempfile import TemporaryDirectory
import pytest
from workbench.memory import preference

a=("lin","north")


def test_scope(w):
    assert w.usable(a,a,2,1)
    with TemporaryDirectory() as d:
        p=d+"/m"
        preference(p,a,1,"save","详细",True)
        for other in [("lin","south"),("mei","north")]:
            assert preference(p,other,2) is None
            assert not w.usable(a,other,3,2)
        assert preference(p,a,2)==("详细","本人设置",86401)
        assert preference(p,a,3,"forget") is None
        assert preference(p,a,4) is None


def test_consent(w):
    assert not w.usable(a,a,2,2)
    with TemporaryDirectory() as d:
        p=d+"/m"
        for style,yes in [("已发货",True),("简短",False)]:
            with pytest.raises(ValueError):
                preference(p,a,1,"save",style,yes)
        preference(p,a,1,"save","简短",True)
        assert preference(p,a,86401) is None
