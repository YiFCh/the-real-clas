import json
from copy import deepcopy
from secrets import token_hex
import pytest


def sample(key, name, raw):
    return dict(role="assistant", content=None, tool_calls=[dict(
        id=key, type="function", function=dict(name=name, arguments=raw))])


def test_pair(w):
    key, code = token_hex(6), token_hex(5)
    used = {code}
    for name, field in (("query_eta","eta"), ("query_order","status")):
        msg = sample(key,name,json.dumps({"order_id":code}))
        snapshot = deepcopy((msg,used))
        assert w.decode(msg,used) == {"id":key,"field":field,"code":code}
        assert (msg,used) == snapshot
        used.add(key)
        with pytest.raises(ValueError):
            w.decode(msg,used)
        key = token_hex(7)


def test_args(w):
    for raw in ['{"order_id":"J9","order_id":"J9"}','{"order_id":"X1","owner":"me"}',
                '{"id":"X1"}', 'null','[]','[["order_id","X1"]]', '{}','{', None, {"order_id":"Z"},
                *[json.dumps({"order_id":n}) for n in ["",None,True," X","K ",[],3]]]:
        msg = sample("i","query_order",raw)
        used = {"b"}
        snapshot = deepcopy(msg)
        with pytest.raises(ValueError):
            w.decode(msg,used)
        assert used == {"b"} and msg == snapshot


def test_envelope(w):
    raw = '{"order_id":"A9"}'
    good = sample("i","query_eta",raw)
    calls = good["tool_calls"]
    bad = [None, {}, [], dict(good,role="user")]
    for inc in ([], {}, None, [None], calls+calls, [dict(calls[0],type="write")],
                [dict(calls[0],function=None)], [dict(id="i",type="function",function={})]):
        bad.append(dict(good, tool_calls=inc))
    bad += [sample(k,"query_eta",raw) for k in (0,""," "," b",[])]
    bad += [sample("e",n,raw) for n in ("query_any","cancel",[],None)]
    for entry in bad:
        with pytest.raises(ValueError):
            w.decode(entry,set())
