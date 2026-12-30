from tempfile import TemporaryDirectory
from unittest.mock import patch
import os
import secrets
from fastapi.testclient import TestClient
from workbench.api_demo import drive
from workbench.service import service
from workbench.identity import headers


def test_scope(w):
    assert w.edges("综合")==["查单","检索"] and w.edges("人工")==[]
    with TemporaryDirectory() as root, patch.dict(os.environ,DESK_SECRET=secrets.token_hex(32)):
        for user,day,key in [("lin","2025-05-01","N1"),("lin","2026-06-01","N2"),("yan","2026-06-01","S1")]:
            with TestClient(service(root+"/db",day)) as c:
                h=headers(user)
                out=c.post("/assist",json={"q":"A7 发货了吗，退货几天"},headers=h).json()
                assert out["source"]["id"]==key
                assert out["status"]==("未发货" if user=="lin" else None)
                assert c.post("/assist",json={"q":"发货","shop":"north"},headers=h).status_code==422


def test_resume(w):
    assert w.edges("查单")==["查单"] and w.edges("政策")==["检索"]
    assert drive(service)==[401,200,404,"N2",201,404,409,True,False,1]
