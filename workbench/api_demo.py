import os
import secrets
import sqlite3
from contextlib import closing
from tempfile import TemporaryDirectory
from unittest.mock import patch
from fastapi.testclient import TestClient
from workbench.identity import headers


def drive(factory):
    with TemporaryDirectory() as folder, patch.dict(os.environ,DESK_SECRET=secrets.token_hex(32)):
        file=folder+"/desk.db"
        lin=headers("lin")
        mei=headers("mei")
        with TestClient(factory(file)) as c:
            out=[c.get("/orders/A7").status_code,
                 c.get("/orders/A7",headers=lin).status_code,
                 c.get("/orders/A7",headers=mei).status_code,
                 c.get("/policy",params={"q":"签收后几天退货"},headers=lin).json()["source"]["id"]]
            draft=c.post("/drafts",json={"code":"A7"},headers=lin)
            out.append(draft.status_code)
            path="/drafts/"+draft.json()["id"]+"/confirm"
            out.append(c.post(path,headers=mei,json={"yes":True}).status_code)
            out.append(c.post(path,headers=lin,json={"yes":False}).status_code)
            out.append(c.post(path,headers=lin,json={"yes":True}).json()["created"])
        with TestClient(factory(file)) as c:
            out.append(c.post(path,headers=lin,json={"yes":True}).json()["created"])
        with closing(sqlite3.connect(file)) as db:
            out.append(db.execute("SELECT count(*) FROM tickets").fetchone()[0])
        return out
