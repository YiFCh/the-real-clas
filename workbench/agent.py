from workbench.loop import start, step
from workbench.protocol import TOOLS


def run(question, ask):
    state = start(question, "lin", "north", "A7", 1)
    system = {"role":"system", "content":"按问题选一个只读工具，缺单号先问。拿到结果后只输出工具原文。"}
    state["messages"] = [system] + state["messages"]
    state["requests"] = 0
    for turn in range(2):
        state["requests"] = state["requests"] + 1
        if turn == 0:
            suggestion = ask(state["messages"], TOOLS)
            state["proposal"] = suggestion
            step(state, suggestion)
            if state["state"] != "继续":
                return state
        else:
            final = ask(state["messages"], None)
            state["state"] = "待核对"
            if not isinstance(final, dict) or final.get("role") != "assistant":
                state["state"] = "无效回复"
                return state
            if not isinstance(final.get("content"), str) or not final["content"].strip():
                state["state"] = "无效回复"
                return state
            if final.get("tool_calls"):
                state["state"] = "再次请求工具"
            state["answer"] = final.get("content")
    return state
