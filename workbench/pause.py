import sqlite3
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt, Command
from langgraph.checkpoint.sqlite import SqliteSaver
from workbench.approval import authorized, prepare


class Review(TypedDict):
    draft: dict
    result: str


def submit(path, thread, initial, actor, active, now, confirm=None, *, review_only=False):
    def review(s):
        saved = s["draft"]
        yes = interrupt(saved)
        if not authorized(saved, saved, actor, now, active, yes):
            return {"result":"拒绝"}
        if review_only:
            return {"result":"允许"}
        with sqlite3.connect(path) as db:
            db.execute("create table if not exists receipts(id text primary key, code text)")
            db.execute("insert or ignore into receipts values (?,?)", (thread, saved["code"]))
        db.close()
        return {"result":"已登记"}

    graph = StateGraph(Review)
    graph.add_node("人工",review)
    graph.add_edge(START,"人工")
    graph.add_edge("人工",END)
    config = {"configurable":{"thread_id":thread}}
    with SqliteSaver.from_conn_string(path) as saver:
        app = graph.compile(checkpointer=saver)
        snapshot = app.get_state(config)
        if initial is not None:
            if snapshot.values:
                raise ValueError("请勿复用审批编号")
            return app.invoke({"draft":initial},config)
        if not snapshot.next:
            return snapshot.values
        return app.invoke(Command(resume=confirm),config)


if __name__ == "__main__":
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        file = folder + "/demo.db"
        draft = prepare("lin","north","A7","创建工单",100)
        print("__interrupt__" in submit(file,"a",draft,"lin",True,1))
        print(submit(file,"a",None,"lin",True,2,True)["result"])
