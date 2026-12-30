import os,secrets
from tempfile import TemporaryDirectory
from unittest.mock import patch
from fastapi.testclient import TestClient
import pytest
from workbench.launch import application


def test_config(w):
    assert w.deployable("/data/a.db")
    for name in ("/data/.db","a.db","/data//a.db","/data/../a.db","/tmp/a.db"):
        assert not w.deployable(name)
    with patch.dict(os.environ,DESK_SECRET=""):
        with pytest.raises(RuntimeError):
            application()


def test_health(w):
    with TemporaryDirectory() as d, patch.dict(os.environ,DESK_SECRET=secrets.token_hex(32),DESK_PATH=d+"/db"):
        with TestClient(application()) as c:
            assert c.get("/health").json()=={"ready":True,"version":"v5"}
            assert c.get("/orders/A7").status_code==401
