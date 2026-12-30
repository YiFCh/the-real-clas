"""逐步运行。每个入口重新造输入，无需上一步留下的变量。"""
import sys
from typing_extensions import NotRequired, TypedDict
from langchain_core.messages import AIMessage, ToolMessage
from langgraph.graph import END, START, StateGraph


class Pickup(TypedDict):
    station: str
    capacity: NotRequired[int]


def schema():
    # 注解不会替调用方拦住类型错误。
    row = Pickup(station="东站")
    print(row.get("capacity"))
    row.update({"capacity": True})  # 故意把开关误作柜数
    print(isinstance(row["capacity"], int), type(row["capacity"]) is int)


def messages():
    call = {"name": "free", "args": {"station": "东站"}, "id": "r8"}
    note = AIMessage(content="", tool_calls=[call])
    selected = note.tool_calls[0]
    print(selected["name"], selected["args"]["station"])
    reply = ToolMessage(content="空柜 3", tool_call_id=selected["id"])
    print(reply.tool_call_id, reply.content)


def bind(directory):
    # 返回函数本身，图稍后只需给它传入一份状态。
    def count(state):
        station = state["station"]
        return {"capacity": directory[station]}
    return count


def binding():
    morning = bind({"东站": 3})
    evening = bind({"东站": 0})
    print(morning({"station": "东站"}), evening({"station": "东站"}))


def events():
    graph = StateGraph(Pickup)
    graph.add_node("盘点", bind({"东站": 3}))
    graph.add_edge(START, "盘点")
    graph.add_edge("盘点", END)
    app = graph.compile()
    initial = {"station": "东站"}
    print(list(app.stream(initial, stream_mode="updates")))
    print(app.invoke(initial))  # 第二次执行，不是读取上次的结果


def failure():
    def slow():
        raise TimeoutError("内部地址，不能展示")

    attempts = 1
    attempts -= 1
    try:
        value = slow()
    except TimeoutError:
        value = "待核实"
    print(value, attempts)


if __name__ == "__main__":
    steps = {"schema": schema, "messages": messages, "bind": binding, "events": events, "fail": failure}
    steps[sys.argv[1]]()
