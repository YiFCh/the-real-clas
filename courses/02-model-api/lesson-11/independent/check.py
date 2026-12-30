import json
from secrets import randbelow
import pytest


def bad(w, text, category):
    with pytest.raises(ValueError) as error:
        w.parse(text)
    assert str(error.value) == category


def test_valid(w):
    for code in (None, "T0", "C"+str(10000+randbelow(89000))):
        for intent in ("shipment","return","unknown"):
            for cb in (False,True):
                data = dict(order_id=code, intent=intent, needs_callback=cb)
                got = w.parse(json.dumps(data))
                assert type(got) is dict and got == data and got["needs_callback"] is cb


def test_types(w):
    base = dict(order_id="A7", intent="return", needs_callback=True)
    for key, values in {"order_id":["null","NULL"," A7","A7 ",1,True,{}, "h2", "F８", "T123456"],
                        "intent":["cancel", "Return", None], "approved":[True],
                        "needs_callback":[1,0,"false","true",None]}.items():
        for value in values:
            bad(w, json.dumps({**base, key:value}), "字段非法")
    for key in base:
        bad(w, json.dumps({k:v for k,v in base.items() if k!=key}),"缺字段")


def test_protocol(w):
    for raw in [1,None,"{","```json{}```","NaN","-Infinity"]:
        bad(w,raw,"格式")
    for raw in ["[]","null","42"]:
        bad(w,raw,"字段非法")
    bad(w,'{"intent":"return","intent":"shipment","order_id":null,"needs_callback":true}',"重复键")
    bad(w,'{"x":{"k":1,"k":1}}',"重复键")
    bad(w,'{"approved":true}',"缺字段")
