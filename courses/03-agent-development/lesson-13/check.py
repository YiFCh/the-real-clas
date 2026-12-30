from copy import deepcopy
from secrets import token_hex
from unittest.mock import Mock
import pytest


def test_scope(w):
    owner, key = token_hex(5), token_hex(4)
    records = {(s,key):dict(owner=owner, status=s+key, eta=token_hex(4), private="隐藏")
               for s in ("east", "west")}
    before = deepcopy(records)
    for s in ("east", "west"):
        actor = dict(user=owner,shop=s,active=True)
        for field in ("status","eta"):
            read = Mock(side_effect=lambda a,b: records.get((a,b)))
            got = w.lookup(read,actor,key,field)
            read.assert_called_once_with(s,key)
            assert got == {"state":"成功","value":records[(s,key)][field]}
            assert w.public(got) == records[(s,key)][field]
        assert records == before


def test_early(w):
    read = Mock(return_value=None)
    for code, field, active, expected in [("X","status",1,"拒绝"), ("","eta",False,"拒绝"),
        (" X","status",True,"参数"),(None,"eta",True,"参数"), ("","eta",True,"参数"),
        ("X","owner",True,"参数"),("X","cancel",True,"参数")]:
        got = w.lookup(read,dict(user="u",shop="a",active=active),code,field)
        assert got == {"state":expected} and w.public(got) == "不可查询"
    read.assert_not_called()


def test_hidden(w):
    actor = dict(user="u", shop="a", active=True)
    for outcome, why in [(None,"缺失"), (dict(owner="v",status="不应显示",eta="隐私"),"拒绝"),
                         (TimeoutError("内部"),"故障")]:
        read = Mock(side_effect=[outcome])
        got = w.lookup(read,actor,"X1","status")
        assert got == {"state":why}
        assert w.public(got) == ("暂不可用" if why=="故障" else "不可查询")
        read.assert_called_once_with("a","X1")
    with pytest.raises(RuntimeError):
        w.lookup(Mock(side_effect=RuntimeError),actor,"X1","status")
