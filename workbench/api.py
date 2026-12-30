from contextlib import closing
import sqlite3
import time
from uuid import uuid4
from fastapi import FastAPI, Depends, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel,ConfigDict
from workbench.identity import identity
from workbench.web import Input
from workbench.orders import lookup
from workbench.evidence import validate, suggestion
from workbench.policy import DOCS,DAY,visible
from workbench.rag import classify
from workbench.rerank import rewrite,rerank,rank
from workbench.transactions import setup,submit


class Approval(BaseModel):
    model_config=ConfigDict(extra="forbid",strict=True)
    yes: bool


def order(who,code):
    row=lookup(who["user"],who["shop"],code,"status")
    if row["state"]!="成功":
        raise HTTPException(404,"不可查询")
    return row["value"]


def policy(shop,q,day=DAY):
    rows=visible(DOCS,shop,day)
    text=rewrite(q)
    scores=rerank(text,rank(text,rows),rows)
    if not scores:
        return None
    selected=[d for d in rows if d["id"]==scores[0][1]]
    return validate(DOCS,shop,day,classify(q),suggestion(selected))


def make_app(path, *, gate=None, writer=identity, day=DAY):
    with closing(sqlite3.connect(path)) as db:
        setup(db)
        db.execute("""CREATE TABLE IF NOT EXISTS drafts(
            id TEXT PRIMARY KEY, owner TEXT, shop TEXT, code TEXT, expires INTEGER)""")
        db.commit()
    app=FastAPI()

    @app.get("/orders/{code}")
    def read(code:str,who=Depends(identity)):
        return {"status":order(who,code)}

    @app.get("/policy")
    def rules(q:str,who=Depends(identity)):
        return {"source":policy(who["shop"],q,day)}

    @app.post("/drafts",status_code=201)
    def draft(body:Input,who=Depends(writer)):
        order(who,body.code)
        key=uuid4().hex
        expires = int(time.time())+300
        if gate:
            gate(key,who,body.code,expires,False)
        with closing(sqlite3.connect(path)) as db:
            db.execute("INSERT INTO drafts VALUES(?,?,?,?,?)",
                       (key,who["user"],who["shop"],body.code,expires))
            db.commit()
        return {"id":key,"code":body.code,"action":"创建工单"}

    @app.post("/drafts/{key}/confirm")
    def confirm(key:str,body:Approval,who=Depends(writer)):
        if not body.yes:
            raise HTTPException(409,"未确认")
        with closing(sqlite3.connect(path)) as db:
            row=db.execute("SELECT code,expires FROM drafts WHERE id=? AND owner=? AND shop=?",
                           (key,who["user"],who["shop"])).fetchone()
            if not row:
                raise HTTPException(404,"不可查询")
            if time.time()>=row[1]:
                raise HTTPException(409,"已过期")
            order(who,row[0])
            if gate:
                gate(key,who,row[0],row[1],True)
                order(who,row[0])
                if time.time()>=row[1]:
                    raise HTTPException(409,"已过期")
            added=submit(db,key,who["user"],row[0])
        return {"id":key,"created":bool(added)}

    return app


if __name__=="__main__":
    from workbench.api_demo import drive
    print(drive(make_app))
