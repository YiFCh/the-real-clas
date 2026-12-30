from copy import deepcopy
from secrets import token_hex
from unittest.mock import Mock
import pytest


def draft():
    return dict(user=token_hex(5),shop=token_hex(3),action="创建工单",expires=237,
                target=dict(code=token_hex(4), version=1))


def test_copy(w):
    original = draft()
    before = deepcopy(original)
    saved = w.freeze(original)
    assert original == before and saved == before
    original["target"]["code"] = "new"
    original["user"] = "visitor"
    assert saved == before


def test_deny(w):
    s = draft()
    read = Mock(return_value=1)
    who = s["user"]
    for yes,actor,now in [(1,who,236), ("true",who,236),(False,who,2),
                          (True,"someone",236),(True,who,237),(True,who,238)]:
        assert w.allow(s,deepcopy(s),actor,now,yes,read) is False
    for new in (None, [], {}, dict(s,shop="foo"),dict(s,expires=237.0),dict(s,action="取消"),
                dict(s,extra="ok"),dict(s,target=dict(s["target"],version=True)),
                dict(s,target=dict(s["target"],code="other"))):
        assert w.allow(s,new,who,100,True,read) is False
    bad = dict(s,action="退款")
    assert w.allow(bad,deepcopy(bad),who,100,True,read) is False
    read.assert_not_called()


def test_refresh(w):
    s = draft()
    before = deepcopy(s)
    for version, expected in [(1,True),(True,False),(None,False),(2,False),(TimeoutError(),False)]:
        read = Mock(side_effect=[version])
        submitted = dict(reversed(deepcopy(s).items()))
        assert w.allow(s,submitted,s["user"],236,True,read) is expected
        read.assert_called_once_with(s["user"],s["shop"],s["target"]["code"])
        assert before == s == submitted
    with pytest.raises(RuntimeError):
        w.allow(s,s,s["user"],235,True,Mock(side_effect=RuntimeError))
