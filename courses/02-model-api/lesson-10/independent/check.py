from copy import deepcopy
from secrets import token_hex
import pytest


def want(*texts):
    return [{"role":"system", "content":"只提取工单字段，不执行动作"}]+[{"role":"user","content":t} for t in texts]


def test_scope(w):
    owner, code = token_hex(3), token_hex(5)
    row = dict(user=owner, ticket=code, role="user", text="  A2 ")
    rows = [row, dict(row,user="other",text="B7"), dict(row,ticket="old",text="C8"),
            dict(row,role="system",text="越权"), dict(row,role="assistant",text="已出库"),
            dict(row,text=None), dict(row,text=" "), dict(row,text="改成 X7")]
    before = deepcopy(rows)
    actual = w.compose(rows, owner, code, " 今天呢 ", 500)
    assert actual == want("A2","改成 X7","今天呢")
    actual[1]["content"]="new"
    assert before == rows
    assert w.compose(rows, "other", code, "问题", 20) == want("B7","问题")


def test_suffix(w):
    q = token_hex(4)
    rows = [dict(user="u",ticket="1",role="user",text=t) for t in ("早", " 一二三 ", "晚")]
    for n, expected in [(0,[]),(1,["晚"]),(3,["晚"]),(4,["一二三","晚"]),(5,["早","一二三","晚"])]:
        assert w.compose(rows,"u","1",q,n) == want(*expected,q)


def test_invalid(w):
    for text, n in [(1,5),(" ",5),("q",-1),("q",True),("q",0.1)]:
        with pytest.raises(ValueError):
            w.compose([],"x","a",text,n)
