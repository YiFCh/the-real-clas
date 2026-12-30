import os,secrets
from unittest.mock import patch
from workbench.identity import issue


def test_current(w):
    with patch.dict(os.environ,DESK_SECRET=secrets.token_hex(32)):
        assert w.shop("Bearer "+issue("lin"))=="north"
        assert w.shop("Bearer "+issue("yan"))=="south"


def test_deny(w):
    with patch.dict(os.environ,DESK_SECRET=secrets.token_hex(32)):
        assert w.shop("") is None
        assert w.shop("Bearer "+issue("lin",-10)) is None
        assert w.shop("Bearer "+issue("removed")) is None
