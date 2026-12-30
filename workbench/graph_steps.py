"""先把状态交接写在纸上，再让框架代劳。"""
import sys
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from workbench.first_graph import propose, query, build


class Task(TypedDict):
    number: int


def plus_one(state):
    return {"number":state["number"]+1}


def tiny():
    graph = StateGraph(Task)
    graph.add_node("加一",plus_one)
    graph.add_edge(START,"加一")
    graph.add_edge("加一",END)
    app = graph.compile()
    # updates 模式只给出本次节点返回的部分。
    return list(app.stream({"number":2},stream_mode="updates"))


def manual(code):
    state = {"code":code,"left":1}
    first = propose(state)
    state.update(first)
    second = query(state)
    state.update(second)
    return state


def trace(code):
    rows = []
    for change in build().stream({"code":code,"left":1},stream_mode="updates"):
        if "plan" in change:
            call = change["plan"]["request"].tool_calls[0]
            rows.append(["建议",call["id"],call["args"]["code"]])
        if "read" in change:
            reply = change["read"]["reply"]
            rows.append(["回执",reply.tool_call_id,reply.content,change["read"]["left"]])
    return rows


if __name__=="__main__":
    mode = sys.argv[1] if len(sys.argv)>1 else "tiny"
    if mode=="tiny":
        print(tiny())
    elif mode=="manual":
        state = manual("A7")
        print(state["code"],state["reply"].content,state["left"])
    elif mode=="trace":
        print(trace("A7"))
        print(trace("B2"))
    else:
        raise SystemExit("可选 tiny、manual、trace")
