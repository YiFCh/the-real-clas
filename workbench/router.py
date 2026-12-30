from copy import deepcopy
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from workbench.loop import start, step, finish
from workbench.protocol import proposal


class Frame(TypedDict):
    session: dict
    queue: list


def choose(frame):
    s = frame["session"]
    if s["state"] != "继续":
        return "stop"
    if s["left"] == 0:
        return "stop"
    if not frame["queue"]:
        return "stop"
    return "run"


def advance(frame):
    s = deepcopy(frame["session"])
    step(s, frame["queue"][0])
    return {"session":s, "queue":frame["queue"][1:]}


def close(frame):
    s = deepcopy(frame["session"])
    if s["state"] == "继续":
        if s["left"] == 0:
            finish(s,"额度耗尽")
        else:
            finish(s,"结束")
    return {"session":s}


def build():
    g = StateGraph(Frame)
    g.add_node("执行",advance)
    g.add_node("收尾",close)
    edges = {"run":"执行","stop":"收尾"}
    g.add_conditional_edges(START,choose,edges)
    g.add_conditional_edges("执行",choose,edges)
    g.add_edge("收尾",END)
    return g.compile()


if __name__ == "__main__":
    msg = proposal("query_order","A7","c17")
    result = build().invoke({"session":start("查","lin","north","A7",2),"queue":[msg,msg]})
    print(result["session"]["trace"])
