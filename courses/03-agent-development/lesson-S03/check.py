from copy import deepcopy
from workbench.loop import start, manual
from workbench.protocol import proposal
from unittest.mock import patch


def test_parity(w):
    a = proposal("query_order","A7","x")
    for seq,n in [([a],2),([],1),([{}],1),([a,a],2),([a],0),
                  ([proposal("cancel","A7","y")],2),([proposal("query_eta","B2","z")],1)]:
        s=start("查","lin","north","A7",n)
        before=deepcopy(s)
        assert w.run(s,seq)==manual(deepcopy(s),seq)
        assert s==before


def test_no_call(w):
    with patch("workbench.loop.execute") as spy:
        w.run(start("查","lin","north","A7",0),[proposal("query_order","A7","x")])
        spy.assert_not_called()

        for msg in [{},proposal("query_order","B2","x")]:
            w.run(start("查","lin","north","A7",1),[msg])
        spy.assert_not_called()
    from workbench.dispatch import execute
    with patch("workbench.loop.execute",wraps=execute) as spy:
        w.run(start("查","lin","north","A7",2),[proposal("query_order","A7",x) for x in ["x","y"]])
        spy.assert_called_once()

def test_live_boundary(w):
    from workbench.tool_graph import run
    from workbench.replay import scripted
    from workbench.measure import agent_grade
    ok = run("A7 发货了吗？",scripted)
    assert ok["requests"]==2 and all(agent_grade(ok,"query_order","未发货"))
    wrong = run("A7 什么时候到",scripted)
    assert agent_grade(wrong,"query_eta","待更新")==[False,True,True,False]
    def contradict(messages,tools):
        if tools:
            return scripted(messages,tools)
        return {"role":"assistant","content":"已发货"}
    assert run("A7 发货了吗",contradict)["state"]=="需人工复核"
    with patch("workbench.loop.execute") as spy:
        bad = run("A7",lambda m,t:proposal("query_order","B2","c1"))
        assert bad["requests"]==1 and bad["state"]=="拒绝"
        spy.assert_not_called()

