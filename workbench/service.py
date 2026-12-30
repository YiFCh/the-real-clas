from threading import RLock
from uuid import uuid4
import time
from fastapi import Depends, HTTPException, Request
from pydantic import BaseModel, Field, ConfigDict
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from workbench.identity import identity
from workbench.api import make_app
from workbench.approval import prepare
from workbench.pause import submit
from workbench.desk import article, intent, shipping, DAY


class Question(BaseModel):
    model_config = ConfigDict(strict=True,extra="forbid")
    q: str = Field(min_length=1,max_length=160)
    code: str | None = Field(default=None,pattern="^[A-Z][0-9]{1,5}$")


class Frame(TypedDict):
    question: Question
    actor: tuple
    kind: str
    status: str | None
    source: dict | None


def graph(day, decide=intent, read=shipping, retrieve=article):
    def route(s):
        return {"kind":decide(s["question"].q)}

    def check(s):
        body = s["question"]
        return {"status":read(s["actor"],body.q,body.code)}

    def cite(s):
        _,shop = s["actor"]
        return {"source":retrieve(shop,s["question"].q,day)[1]}

    g = StateGraph(Frame)
    g.add_node("分类",route)
    g.add_node("查单",check)
    g.add_node("检索",cite)
    g.add_edge(START,"分类")
    g.add_conditional_edges("分类",lambda s:s["kind"],
        {"查单":"查单","综合":"查单","政策":"检索","人工":END,"澄清":END})
    g.add_conditional_edges("查单",lambda s:s["kind"],{"查单":END,"综合":"检索"})
    g.add_edge("检索",END)
    return g.compile()


def approval(path):
    lock = RLock()

    def gate(key,who,code,expires,resume):
        user = who["user"]
        saved = prepare(user,who["shop"],code,"创建工单",expires)
        initial = None if resume else saved
        with lock:
            out = submit(str(path)+".graph.sqlite",key,initial,user,True,
                         time.time(),resume,review_only=True)
        if out.get("draft") != saved:
            raise HTTPException(409,"草稿不一致")
        if resume and out.get("result")!="允许":
            raise HTTPException(409,"审批未通过")
        if not resume and not out.get("__interrupt__"):
            raise HTTPException(409,"暂停失败")
    return gate


def service(path,day=DAY,workflow=None,writer=identity):
    app = make_app(path,gate=approval(path),writer=writer,day=day)
    flow = workflow or graph(day)

    @app.post("/assist")
    def assist(request:Request,body:Question,who=Depends(identity)):
        actor = (who["user"],who["shop"])
        out = flow.invoke({"actor":actor,"question":body})
        return {"request_id":getattr(request.state,"rid",None) or uuid4().hex,"intent":out["kind"],
                "status":out.get("status"),"source":out.get("source")}
    return app


if __name__=="__main__":
    from workbench.api_demo import drive
    print(drive(service))
