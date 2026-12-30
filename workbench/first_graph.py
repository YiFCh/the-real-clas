from typing_extensions import TypedDict
from langchain_core.messages import AIMessage, ToolMessage
from langchain_core.tools import StructuredTool
from langgraph.graph import StateGraph, START, END
from workbench.orders import public, lookup


class State(TypedDict):
    code: str
    left: int
    request: AIMessage
    reply: ToolMessage


def status(code: str) -> str:
    return public(lookup("lin","north",code,"status"))


tool = StructuredTool.from_function(status, description="查发货状态")


def propose(s):
    call = {"name":"status","args":{"code":s["code"]},"id":"c1","type":"tool_call"}
    return {"request":AIMessage(content="", tool_calls=[call])}


def query(s):
    if type(s["left"]) is not int or s["left"] < 1:
        raise ValueError("没有额度")
    call = s["request"].tool_calls[0]
    value = tool.invoke(call["args"])
    return {"reply":ToolMessage(content=value, tool_call_id=call["id"]), "left":s["left"]-1}


def build():
    graph = StateGraph(State)
    graph.add_node("plan", propose)
    graph.add_node("read", query)
    graph.add_edge(START,"plan")
    graph.add_edge("plan","read")
    graph.add_edge("read",END)
    return graph.compile()


if __name__ == "__main__":
    out = build().invoke({"code":"A7","left":1})
    print(out["reply"].tool_call_id, out["reply"].content, out["left"])
