from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from secrets import token_hex
from unittest.mock import Mock
import pytest


class Trap(dict):
    def get(self, key, *default):
        assert key == "MODE"
        return super().get(key, *default)

    def __getitem__(self, key):
        assert key == "MODE"
        return super().__getitem__(key)


def test_offline(w):
    make = Mock()
    for env in (Trap(), Trap(MODE="replay", KEY="forbidden")):
        assert w.prepare(env, make) is None
    make.assert_not_called()


def test_construct(w):
    for extra, expected in (({},5), ({"TIMEOUT":"01"},1), ({"TIMEOUT":"30"},30)):
        name, key = token_hex(3), token_hex(9)
        make = Mock(return_value=object())
        cfg = dict(MODE="local", MODEL=f" {name}", KEY=key+" ", **extra)
        before = cfg.copy()
        with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
            assert w.prepare(cfg, make) is make.return_value
        assert not out.getvalue()+err.getvalue() and before == cfg
        make.assert_called_once_with(name, key, expected)


def test_reject(w):
    key = token_hex(12)
    good = dict(MODE="local", MODEL="tiny", KEY=key)
    make = Mock()
    for field, values in {"MODE":["", "cloud", None], "MODEL":[None, "  ", 7],
                          "KEY":["", None, False], "TIMEOUT":["31","-1","0","001",True,"２"," " ]}.items():
        for value in values:
            env = {**good, field:value}
            with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                with pytest.raises(ValueError) as exc:
                    w.prepare(env, make)
            assert key not in str(exc.value) and not out.getvalue()+err.getvalue()
    for missing in ("MODEL", "KEY"):
        with pytest.raises(ValueError):
            w.prepare({k:v for k,v in good.items() if k!=missing}, make)
    make.assert_not_called()
