"""教师参考。外层完成授权，只给图一把限于当前会话的只读工具。"""
from typing_extensions import NotRequired, TypedDict
from langchain_core.messages import AIMessage, ToolMessage
from langgraph.graph import END, START, StateGraph


class State(TypedDict):
    code: str
    request_id: str
    left: int
    request: NotRequired[AIMessage]
    reply: NotRequired[ToolMessage]


def validate(state):
    left = state.get("left")
    if type(left) is not int or left < 1:
        raise ValueError("可用次数不足")
    for key in ("code", "request_id"):
        text = state.get(key)
        if not isinstance(text, str) or not text.strip():
            raise ValueError("缺少编号")


def plan(state):
    validate(state)
    call = {"name": "status", "id": state["request_id"], "args": {"code": state["code"]}}
    return {"request": AIMessage(content="", tool_calls=[call])}


def read(state, lookup):
    validate(state)
    message = state.get("request")
    if not isinstance(message, AIMessage) or message.invalid_tool_calls:
        raise ValueError("建议损坏")
    if len(message.tool_calls) != 1:
        raise ValueError("一次只读一单")
    call = message.tool_calls[0]
    if call["name"] != "status" or call["id"] != state["request_id"]:
        raise ValueError("工具或调用编号不符")
    if call["args"] != {"code": state["code"]}:
        raise ValueError("订单未绑定")
    # 一旦尝试，无论查询是否成功均占一次。只恢复约定的故障。
    remaining = state["left"] - 1
    try:
        value = lookup(state["code"])
    except PermissionError:
        value = "不可查询"
    except TimeoutError:
        value = "暂不可用"
    if not isinstance(value, str) or not value.strip():
        value = "暂不可用"
    reply = ToolMessage(content=value, tool_call_id=call["id"])
    return {"reply": reply, "left": remaining}


def build(lookup):
    def run_read(state):
        return read(state, lookup)

    graph = StateGraph(State)
    graph.add_node("plan", plan)
    graph.add_node("read", run_read)
    graph.add_edge(START, "plan")
    graph.add_edge("plan", "read")
    graph.add_edge("read", END)
    return graph.compile()
