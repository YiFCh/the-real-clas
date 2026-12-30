import time
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from workbench.orders import lookup, public


class Shipping(TypedDict):
    code: str
    lag: float
    eta: str


class View(TypedDict):
    left: int
    code: str
    lag: float
    status: str
    eta: str
    summary: str


def reserve(s):
    if type(s["left"]) is not int or s["left"] < 1:
        raise ValueError("缺额度")
    return {"left": s["left"]-1}


def status(s):
    time.sleep(0.01)
    return {"status":public(lookup("lin","north",s["code"],"status"))}


def eta(s):
    if s["lag"] > 0.05:
        return {"eta":"超时"}
    time.sleep(s["lag"])
    return {"eta":public(lookup("lin","north",s["code"],"eta"))}


def merge(s):
    return {"summary":s["status"] + " / " + s["eta"]}


def build():
    child = StateGraph(Shipping)
    child.add_node("物流",eta)
    child.add_edge(START,"物流")
    child.add_edge("物流",END)
    g = StateGraph(View)
    g.add_node("预算",reserve)
    g.add_node("状态",status)
    g.add_node("到达",child.compile())
    g.add_node("汇总",merge)
    g.add_edge(START,"预算")
    g.add_edge("预算","状态")
    g.add_edge("预算","到达")
    g.add_edge(["状态","到达"],"汇总")
    g.add_edge("汇总",END)
    return g.compile()


if __name__ == "__main__":
    print(build().invoke({"code":"A7","left":1,"lag":0.1})["summary"])
