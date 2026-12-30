import os, secrets, sqlite3
from contextlib import closing
from tempfile import TemporaryDirectory
from unittest.mock import patch
from fastapi.testclient import TestClient
from workbench.identity import headers
from workbench.interview import restricted


def test_revoke(w):
    roles={"lin":"读写"}
    assert w.can_write(roles,"lin")
    with TemporaryDirectory() as d, patch.dict(os.environ,DESK_SECRET=secrets.token_hex(32)):
        h=headers("lin")
        with TestClient(restricted(d+"/db",roles)) as c:
            key=c.post("/drafts",headers=h,json={"code":"A7"}).json()["id"]
            roles["lin"]="只读"
            assert not w.can_write(roles,"lin")
            assert c.get("/orders/A7",headers=h).status_code==200
            assert c.post("/drafts",headers=h,json={"code":"A7"}).status_code==403
            assert c.post("/drafts/"+key+"/confirm",headers=h,json={"yes":True}).status_code==403
        with closing(sqlite3.connect(d+"/db")) as db:
            for t in ("audits","tickets"):
                assert db.execute("SELECT count(*) FROM "+t).fetchone()==(0,)


def test_unknown(w):
    assert not w.can_write({},"mei")
    assert not w.can_write({"lin":"其他"},"lin")
