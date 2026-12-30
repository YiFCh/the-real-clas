"""只验调用方传来的作答。工作台图的回归另见 regression.py。"""
from copy import deepcopy
from secrets import token_hex
from unittest.mock import Mock

from langchain_core.messages import AIMessage, ToolMessage
from langgraph.graph import END, START
from langgraph.graph.state import CompiledStateGraph
import pytest


def task(left=3):
    return {"request_id": token_hex(6), "code": "T" + token_hex(4), "left": left}


def suggestion(s):
    return {"id": s["request_id"], "name": "status", "args": {"code": s["code"]}}


def receipt(update, original, text):
    assert set(update) == {"reply", "left"}
    assert isinstance(update["reply"], ToolMessage)
    assert update["reply"].tool_call_id == original["request_id"]
    assert update["reply"].content == text
    assert type(update["left"]) is int and update["left"] == original["left"] - 1


def test_nodes(w):
    s = task(8)
    before = deepcopy(s)
    delta = w.plan(s)
    assert s == before and set(delta) == {"request"}
    message = delta["request"]
    assert isinstance(message, AIMessage) and message.content == ""
    assert message.tool_calls == [dict(suggestion(s), type="tool_call")]
    s.update(delta)
    before = deepcopy(s)
    text = "转运站" + token_hex(3)
    tool = Mock(return_value=text)
    receipt(w.read(s, tool), s, text)
    tool.assert_called_once_with(before["code"])
    assert s == before


def test_graph(w):
    tool = Mock(return_value="已分拣")
    app = w.build(tool)
    assert isinstance(app, CompiledStateGraph)
    edges = [(edge.source, edge.target) for edge in app.get_graph().edges]
    assert sorted(edges) == sorted([(START, "plan"), ("plan", "read"), ("read", END)])
    for left in (1, 5):
        s = task(left)
        before = deepcopy(s)
        tool.reset_mock()
        events = list(app.stream(s, stream_mode="updates"))
        assert [list(event) for event in events] == [["plan"], ["read"]]
        assert set(events[0]["plan"]) == {"request"}
        assert events[0]["plan"]["request"].tool_calls == [dict(suggestion(before), type="tool_call")]
        receipt(events[1]["read"], before, "已分拣")
        tool.assert_called_once_with(before["code"])
        assert s == before


def test_budget(w):
    tool = Mock(return_value="不应取得")
    app = w.build(tool)
    broken = [task(x) for x in (True, False, 1.5, "1", None, -3, 0)]
    for key in ("request_id", "left", "code"):
        s = task()
        del s[key]
        broken.append(s)
    for key in ("request_id", "code"):
        broken.extend(dict(task(), **{key: value}) for value in ("  ", False, None))
    for s in broken:
        with pytest.raises(ValueError):
            app.invoke(s)
        with pytest.raises(ValueError):
            w.plan(s)
        base = dict(task(), **s)
        if not isinstance(base["request_id"], str):
            base["request_id"] = "valid-id"
        message = AIMessage(content="", tool_calls=[suggestion(base)])
        with pytest.raises(ValueError):
            w.read(dict(s, request=message), tool)
        tool.assert_not_called()


def test_tamper(w):
    s = task()
    call = suggestion(s)
    tool = Mock(return_value="禁止")
    altered = [[], [call, call], [dict(call, name="refund")], [dict(call, id="other")],
               [dict(call, args={})], [dict(call, args={"code": "B2"})],
               [dict(call, args={"code": s["code"], "owner": "admin"})]]
    messages = [None, {}, *[AIMessage(content="", tool_calls=calls) for calls in altered],
                AIMessage(content="", tool_calls=[call], invalid_tool_calls=[
                    {"name": "bad", "id": "other", "args": "{", "error": "broken"}])]
    for msg in messages:
        with pytest.raises(ValueError):
            w.read(dict(s, request=msg), tool)
        tool.assert_not_called()


def test_failure(w):
    for fault, expected in [(TimeoutError("私有异常"), "暂不可用"),
                            (PermissionError("私有账号"), "不可查询"),
                            (None, "暂不可用"), ("   ", "暂不可用"), (True, "暂不可用")]:
        tool = Mock(side_effect=[fault])
        s = task(4)
        result = w.build(tool).invoke(s)
        assert result["code"] == s["code"] and result["request_id"] == s["request_id"]
        receipt({"reply": result["reply"], "left": result["left"]}, s, expected)
        tool.assert_called_once_with(s["code"])
    with pytest.raises(RuntimeError, match="缺陷"):
        w.build(Mock(side_effect=RuntimeError("缺陷"))).invoke(task())


def test_reuse(w):
    s = task(2)
    other = dict(s, request_id=token_hex(6))
    first = Mock(side_effect=["等待拣货", "出库"])
    a = w.build(first)
    b = w.build(lambda code: "不可查询")
    for graph, state, text in ((a, s, "等待拣货"), (b, s, "不可查询"), (a, other, "出库")):
        result = graph.invoke(state)
        assert result["reply"].content == text
        assert result["reply"].tool_call_id == state["request_id"]
        assert result["left"] == 1
    assert first.call_count == 2
