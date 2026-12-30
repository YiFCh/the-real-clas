import json
import pytest

from projects.desk.model import Answer, Proposal, Replay, parse


def plan(**overrides):
    return json.dumps(dict({"tools":["returns","freight"], "order_id":None, "callback":False}, **overrides))


@pytest.mark.parametrize("bad", [
    plan(order_id="null"), plan(callback=1), plan(callback="false"), plan(tools=["shipping"]*2),
    plan(role="admin"), plan(tools=["cancel"]), plan(order_id="A４"), plan(order_id=""),
    '{"tools":[],"order_id":null,"callback":true,"callback":false}',
    plan(status="已发货"), "null", "```json\n{}\n```", "{"*3000,
])
def test_strict(bad):
    with pytest.raises(ValueError):
        parse(bad, Proposal)


def test_proposal_is_not_a_fact():
    proposed = parse(plan(order_id="B17"), Proposal)
    assert proposed.tools == ["returns", "freight"] and proposed.order_id == "B17"
    assert proposed.callback is False
    assert parse('{"status":null,"citations":[]}', Answer).status is None
    with pytest.raises(ValueError):
        parse('{"status":"已发货，明天到","citations":[]}', Answer)


def test_replay_does_not_call_network():
    replay = Replay(plan(), TimeoutError())
    assert parse(replay("plan", "测试").raw, Proposal).order_id is None
    with pytest.raises(TimeoutError):
        replay("verify", {})
    with pytest.raises(AssertionError):
        replay("verify", {})
