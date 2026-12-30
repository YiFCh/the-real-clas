from copy import deepcopy
from secrets import token_hex
from unittest.mock import Mock
import pytest


def test_once(w):
    for field, state in [("eta","成功"), ("status","成功"), ("eta","缺失"), ("status","拒绝")]:
        code, key, value, label = [token_hex(5) for _ in range(4)]
        actor = dict(user=token_hex(3), shop="east")
        item = dict(id=key, field=field, code=code)
        result = {"state":state, "value":value, "debug":"private"}
        original = deepcopy((item,actor,result))
        history = []
        def fetch(*args):
            history.append(("query",*args))
            return result
        def render(row):
            history.append(("redact",row))
            return label
        got = w.dispatch(item,actor,code,fetch,render)
        assert history == [("query",actor,code,field), ("redact",result)]
        assert got == dict(state=state, receipt=dict(role="tool",tool_call_id=key,content=label))
        assert (item,actor,result) == original


def test_scope(w):
    read = Mock(return_value={"state":"成功","value":"private"})
    for field, allowed in [("eta",None),("status","K"),("status","K2 "),("owner","K2")]:
        name = token_hex(4)
        project = Mock(return_value=name)
        got = w.dispatch(dict(id="b",code="K2",field=field),{"user":"u"},allowed,read,project)
        read.assert_not_called()
        project.assert_called_once_with({"state":"拒绝"})
        assert got == dict(state="拒绝",receipt=dict(role="tool",tool_call_id="b",content=name))


def test_fault(w):
    item = dict(id="x", code="Y8", field="status")
    read = Mock(side_effect=[TimeoutError("secret"),RuntimeError("bug")])
    project = Mock(return_value="稍等")
    assert w.dispatch(item,{}, "Y8",read,project) == dict(
        state="故障",receipt=dict(role="tool",tool_call_id="x",content="稍等"))
    project.assert_called_once_with({"state":"故障"})
    with pytest.raises(RuntimeError):
        w.dispatch(item,{}, "Y8",read,project)
    assert read.call_count == 2 and project.call_count == 1
