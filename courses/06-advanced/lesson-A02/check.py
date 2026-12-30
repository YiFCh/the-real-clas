import asyncio
import sys
from mcp import StdioServerParameters
from workbench.remote import dispatch, proposal, SERVER

who = ("lin","north")


def test_budget(w):
    b = {"left":0,"seen":set()}
    msg = proposal("query_order","A7","1")
    assert w.admit(who,"1",set(),1)
    assert not w.admit(who,"1",{"1"},1)
    assert not w.admit(who,"1",set(),0)
    assert not w.admit(("mei","north"),"1",set(),1)
    assert asyncio.run(dispatch(msg,who,b)) == "耗尽"
    assert asyncio.run(dispatch(msg,("mei","north"),b)) == "拒绝"
    assert asyncio.run(dispatch({},who,b)) == "参数错误"
    assert asyncio.run(dispatch(proposal("refund","A7","2"),who,b)) == "参数错误"


def test_recover(w):
    b = {"left":4,"seen":set()}
    dead = StdioServerParameters(command=sys.executable, args=["-c","pass"])
    def run(key,code="A7",server=SERVER,timeout=15):
        return asyncio.run(dispatch(proposal("query_order",code,key),who,b,server,timeout))
    assert run("1",server=dead) == "工具不可用"
    assert run("2",timeout=0) == "超时"
    assert run("3") == {"role":"tool","tool_call_id":"3","content":"未发货"}
    assert run("3") == "重复"
    assert run("4","B2")["content"] == "不可查询"
    assert b["left"] == 0
