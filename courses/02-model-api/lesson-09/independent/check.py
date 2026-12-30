from copy import deepcopy
from secrets import token_hex
from unittest.mock import Mock
import pytest


def packet(text):
    return {"model":" service-3 ", "choices":[{"finish_reason":"stop",
            "message":{"role":"assistant", "content":" "+text+" "}}]}


def test_request(w):
    for n in (None, 0, 317):
        events = []
        times = iter([90, 90.125])
        name, question, answer = token_hex(4), "问题"+token_hex(3), token_hex(7)
        data = packet(answer)
        if n is not None:
            data["usage"] = {"total_tokens":n}
        before = deepcopy(data)

        def counter():
            events.append("clock")
            return next(times)

        def send(body):
            events.append(deepcopy(body))
            return data

        got = w.ask(" "+name, question+" ", send, counter)
        assert events == ["clock", {"model":name, "messages":[{"role":"user","content":question}], "max_tokens":96}, "clock"]
        assert got == {"model":"service-3","text":answer,"tokens":n,"ms":125}
        assert data == before


def test_broken(w):
    good = packet("private")
    bad = [None, [], {}, dict(good, model=1), dict(good, model=" ")]
    bad += [dict(good, choices=c) for c in [[],[None],{},["a"],[{}], [{"finish_reason":"stop","message":1}]]]
    bad += [dict(good, usage=u) for u in [False,{},[],{"total_tokens":True},{"total_tokens":-1},{"total_tokens":"2"}]]
    for item in [{"content":None},{"content":" "},{"role":"user"},{"tool_calls":[{}]},{"tool_calls":False}]:
        p = packet("private")
        p["choices"][0]["message"].update(item)
        bad.append(p)
    broken = packet("private")
    broken["choices"][0]["finish_reason"] = "length"
    broken["choices"].extend(good["choices"])
    bad.append(broken)
    for data in bad:
        send = Mock(return_value=data)
        with pytest.raises(ValueError) as err:
            w.ask("model", "q", send, lambda:1)
        assert "private" not in str(err.value)
        send.assert_called_once()


def test_budget(w):
    send = Mock(side_effect=TimeoutError)
    clock = Mock(return_value=2)
    for name,q in [("","ok"), ("a",None), (True,"ok"), ("ok","   ")]:
        with pytest.raises(ValueError):
            w.ask(name,q,send,clock)
    clock.assert_not_called()
    send.assert_not_called()
    with pytest.raises(TimeoutError):
        w.ask("test","query",send,clock)
    send.assert_called_once()
