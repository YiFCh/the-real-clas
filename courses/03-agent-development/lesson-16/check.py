from secrets import token_hex
from unittest.mock import Mock
import pytest


def test_stop(w):
    seen = []
    def stream():
        for n in range(6):
            seen.append(n)
            yield n
    decode = Mock(return_value=dict(id="z", code="A", field="eta"))
    send = Mock(return_value=dict(state="成功", receipt={"content":"ok"}))
    for bad in (-1,5,True,False,2.0,"2",None):
        with pytest.raises(ValueError):
            w.run(stream(),bad,decode,send)
    assert w.run(stream(),0,decode,send) == dict(left=0,reason="额度耗尽",receipts=[])
    assert not seen
    assert w.run(iter(()),4,decode,send) == dict(left=4,reason="结束",receipts=[])
    decode.assert_not_called()
    send.assert_not_called()
    decode.side_effect = ValueError("bad")
    assert w.run(stream(),3,decode,send) == dict(left=2,reason="需澄清",receipts=[])
    assert seen == [0]
    send.assert_not_called()


def test_order(w):
    code = token_hex(3)
    ids = [token_hex(5) for _ in range(4)]
    items = [dict(id=k,code=c,field=f) for k,(c,f) in zip(
        ids,[(code,"eta"),(code,"status"),("other","status"),("other","eta")])]
    source = iter(range(5))
    def decode(n, used):
        assert used == set(ids[:n])
        return items[n]
    sent = []
    def send(item):
        sent.append(item.copy())
        return dict(state="成功",receipt={"receipt":item["id"]})
    got = w.run(source,4,decode,send)
    assert next(source) == 4 and sent == items
    assert got == dict(left=0,reason="额度耗尽",receipts=[{"receipt":k} for k in ids])


def test_repeat(w):
    a = dict(id="k",code=token_hex(3),field="eta")
    for b in (dict(a,id="j"), dict(a,field="status")):
        sent = Mock(return_value=dict(state="成功",receipt={"id":"k"}))
        last = dict(id="z",code="P1",field="status")
        source = iter([a,b,last])
        got = w.run(source,3,lambda msg,used: msg,sent)
        sent.assert_called_once_with(a)
        assert next(source) == last
        assert got == dict(left=1,reason="重复",receipts=[{"id":"k"}])


def test_failed_receipt(w):
    decode = Mock(return_value=dict(id="x",code="Z2",field="status"))
    for state in ("拒绝","故障","缺失"):
        source = iter([1,2])
        send = Mock(return_value=dict(state=state,receipt={"content":"不可见"}))
        assert w.run(source,2,decode,send) == dict(left=1,reason=state,receipts=[{"content":"不可见"}])
        assert next(source) == 2
        send.assert_called_once_with(decode.return_value)
    with pytest.raises(ValueError):
        w.run([1],1,decode,Mock(side_effect=ValueError("执行错误")))
