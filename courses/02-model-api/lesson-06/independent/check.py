import json
from pathlib import Path
from tempfile import TemporaryDirectory
from secrets import token_hex
from unittest.mock import Mock
import pytest


def test_transfer(w):
    with TemporaryDirectory() as temp:
        root = Path(temp)
        src = root / "输入 空格.json"
        for rows in ([], [None, {"工单":token_hex(4)}, {}, False]):
            src.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf8")
            dst = root / (token_hex(4)+".json")
            answer = {"未知字段": token_hex(7), "errors": [[1, "结构"]]}
            audit = Mock(return_value=answer)
            assert w.convert(src, dst, audit) == answer
            audit.assert_called_once_with(rows)
            assert json.loads(dst.read_text(encoding="utf8")) == answer
            assert json.loads(src.read_text(encoding="utf8")) == rows


def test_failure(w):
    with TemporaryDirectory() as temp:
        src = Path(temp) / "a"
        dst = Path(temp) / "b"
        audit = Mock(return_value={})
        with pytest.raises(FileNotFoundError):
            w.convert(src, dst, audit)
        for raw in ("{", "null", "{}", "false", '"[]"' ):
            src.write_text(raw, encoding="utf8")
            with pytest.raises(ValueError):
                w.convert(src, dst, audit)
            assert not dst.exists()
            audit.assert_not_called()
        src.write_text("[]", encoding="utf8")
        with pytest.raises(RuntimeError, match="故障"):
            w.convert(src, dst, Mock(side_effect=RuntimeError("故障")))
        assert not dst.exists()


def test_preserve(w):
    with TemporaryDirectory() as temp:
        src = Path(temp) / "one.json"
        dst = Path(temp) / "two.json"
        src.write_text("[1]", encoding="utf8")
        dst.write_text("保留", encoding="utf8")
        for target in (dst, src):
            with pytest.raises(FileExistsError):
                w.convert(src, target, lambda items: {"n":len(items)})
            assert src.read_text(encoding="utf8") == "[1]"
            assert dst.read_text(encoding="utf8") == "保留"
