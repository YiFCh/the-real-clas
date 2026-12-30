"""S03 加练。把 18 的两次模型调用接进图，工具最多执行一次。"""
from copy import deepcopy
import json
import sys
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from workbench.loop import start, step
from workbench.protocol import TOOLS
from workbench.replay import scripted
from workbench.measure import agent_grade
from workbench.sdk import complete, connect


class Turn(TypedDict):
    session: dict


def build(ask):
    def propose(turn):
        s = deepcopy(turn["session"])
        s["proposal"] = ask(s["messages"],TOOLS)
        s["requests"] += 1
        return {"session":s}

    def observe(turn):
        s = deepcopy(turn["session"])
        step(s,s["proposal"])
        return {"session":s}

    def after(turn):
        if turn["session"]["state"] == "继续":
            return "核对"
        return END

    def verify(turn):
        s = deepcopy(turn["session"])
        final = ask(s["messages"],None)
        s["requests"] += 1
        s["state"] = "无效回复"
        if isinstance(final,dict) and final.get("role")=="assistant":
            if not final.get("tool_calls") and isinstance(final.get("content"),str):
                s["answer"] = final["content"]
                s["state"] = "待核对"
                if s["answer"] != s["messages"][-1]["content"]:
                    s["state"] = "需人工复核"
        return {"session":s}

    g = StateGraph(Turn)
    g.add_node("建议",propose)
    g.add_node("读取",observe)
    g.add_node("核对",verify)
    g.add_edge(START,"建议")
    g.add_edge("建议","读取")
    g.add_conditional_edges("读取",after)
    g.add_edge("核对",END)
    return g.compile()


def run(question, ask):
    s = start(question,"lin","north","A7",1)
    system = {"role":"system","content":"按问题选一个只读工具，缺单号先问。拿到结果后只输出工具原文。"}
    s["messages"].insert(0,system)
    s["requests"] = 0
    return build(ask).invoke({"session":s})["session"]


def report(ask):
    for question, tool, expected in [("A7 发货了吗？","query_order","未发货"),
                                     ("订单 A7 预计哪天到？","query_eta","待更新")]:
        s = run(question,ask)
        print(json.dumps([question,s["requests"],s["trace"],s.get("answer"),s["state"],
                          agent_grade(s,tool,expected)],ensure_ascii=False))


if __name__=="__main__":
    if sys.argv[1:]==["--local"]:
        with connect("local") as client:
            report(lambda msgs,tools:complete(client,"local",msgs,tools))
    else:
        report(scripted)
