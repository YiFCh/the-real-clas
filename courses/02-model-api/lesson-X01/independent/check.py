from copy import deepcopy
from secrets import token_hex


def test_minimum(w):
    key, label = token_hex(6), token_hex(4)
    base = dict(session=key, public=True, body=label, tags=[["x"]], email="private")
    rows = [dict(base, session="other"), base, dict(base, public=False), dict(base, body="末条")]
    snap = deepcopy(rows)
    assert w.handoff(rows, key) == [{"body":label, "tags":[["x"]]}, {"body":"末条", "tags":[["x"]]}]
    assert w.handoff(rows, "missing") == []
    assert rows == snap


def test_alias(w):
    tags = [{"flags":["old"]}]
    batch = [dict(session="S", public=True, body=b, tags=tags) for b in ["a","b"]]
    first = w.handoff(batch, "S")
    second = w.handoff(batch, "S")
    first[0]["tags"][0]["flags"].append("new")
    assert first[1]["tags"] == second[0]["tags"] == tags == [{"flags":["old"]}]
    tags[0]["flags"].clear()
    assert second[1]["tags"] == [{"flags":["old"]}]
    assert first[0]["tags"] == [{"flags":["old","new"]}]
    assert w.handoff([], "S") is not w.handoff([], "S")
