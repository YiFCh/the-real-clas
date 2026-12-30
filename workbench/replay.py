import sys
from workbench.protocol import proposal
from workbench.agent import run
from workbench.sdk import connect, complete
from workbench.measure import agent_grade


def scripted(messages, tools):
    if tools:
        return proposal("query_order", "A7", "c17")
    return {"role":"assistant", "content":"未发货"}


def demo(mode):
    question = "A7 发货了吗？"
    if mode == "offline":
        return run(question, scripted)
    with connect(mode) as client:
        def ask(messages, tools):
            return complete(client, mode, messages, tools)
        return run(question, ask)


if __name__ == "__main__":
    mode = "offline"
    if sys.argv[1:] == ["--local"]:
        mode = "local"
    if sys.argv[1:] == ["--live"]:
        mode = "cloud"
    state = demo(mode)
    print(mode, state["requests"], state["trace"])
    print(agent_grade(state, "query_order", "未发货"))
