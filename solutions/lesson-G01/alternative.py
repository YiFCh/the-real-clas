"""第二种独立写法。用偏函数固定工具参数，先校验再创建回执。"""
from functools import partial
from typing_extensions import TypedDict, NotRequired

from langchain_core.messages import AIMessage, ToolMessage
from langgraph.graph import START, END, StateGraph


class State(TypedDict):
    code: str
    request_id: str
    left: int
    request: NotRequired[AIMessage]
    reply: NotRequired[ToolMessage]


def check_input(data):
    count = data.get("left")
    if type(count) != int or count <= 0:
        raise ValueError("额度")
    for item in (data.get("request_id"), data.get("code")):
        if not isinstance(item, str) or not item.strip():
            raise ValueError("标识")


def plan(state):
    check_input(state)
    action = dict(id=state["request_id"], args=dict(code=state["code"]), name="status")
    return dict(request=AIMessage("", tool_calls=[action]))


def read(state, lookup):
    check_input(state)
    proposed = state.get("request")
    if not isinstance(proposed, AIMessage) or proposed.invalid_tool_calls:
        raise ValueError("没有有效建议")
    if len(proposed.tool_calls) != 1:
        raise ValueError("数量")
    command, = proposed.tool_calls
    if (command["id"], command["name"], command["args"]) != (
            state["request_id"], "status", dict(code=state["code"])):
        raise ValueError("不匹配")
    try:
        summary = lookup(command["args"]["code"])
    except (TimeoutError, PermissionError) as failure:
        summary = "不可查询" if isinstance(failure, PermissionError) else None
    if not isinstance(summary, str) or not summary.strip():
        summary = "暂不可用"
    message = ToolMessage(summary, tool_call_id=state["request_id"])
    return dict(left=state["left"] - 1, reply=message)


def build(lookup):
    flow = StateGraph(State)
    flow.add_sequence([("plan", plan), ("read", partial(read, lookup=lookup))])
    flow.add_edge(START, "plan")
    flow.add_edge("read", END)
    return flow.compile()
