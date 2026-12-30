import asyncio
from workbench.discovery import view
from workbench.mcp_tools import server


def test_two_clients(w):
    a=asyncio.run(view(server,"query_order","A7"))
    b=asyncio.run(view(server,"query_eta","A7"))
    assert w.accepts(a["schema"]) and a["value"]=="未发货"
    assert b["value"]=="待更新"


def test_other(w):
    assert asyncio.run(view(server,"query_order","B2"))["value"]=="不可查询"
    assert not w.accepts({"required":["user"]})
