from unittest.mock import patch
from workbench.loop import start, manual
from workbench.protocol import proposal


def run(seq, n=2):
    return manual(start("查单","lin","north","A7",n),seq)


def test_budget(w):
    msg = proposal("query_order","A7","a")
    bad = proposal("query_order","A7","b")
    bad["tool_calls"][0]["function"]["arguments"] = '{"order_id":"A7","order_id":"A7"}'
    with patch("workbench.loop.execute") as spy:
        assert run([msg],0)["trace"] == ["额度耗尽"]
        assert run([bad])["left"] == 1
        assert run([proposal("query_order","B2","c")])["state"] == "拒绝"
        spy.assert_not_called()


def test_repeated(w):
    s = run([proposal("query_order","A7",i) for i in ["a","b"]])
    assert s["trace"] == ["query_order","重复"]
    assert w.count(s["trace"]) == 1
    assert w.count(["query_eta","拒绝","query_order"]) == 2
