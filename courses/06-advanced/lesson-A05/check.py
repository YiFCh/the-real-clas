from workbench.team import collaborate, stub


def test_scope(w):
    assert w.merge("未发货",{"id":"N2"})==["未发货","N2"]
    seen=[]
    def ask(role,q):
        seen.append(q)
        return {"action":"订单"}
    out,log=collaborate(("lin","north"),"A7","退货几天",ask)
    assert out=={"订单":"未发货"} and "A7" not in seen[1]
    assert len(collaborate(("lin","north"),"A7","退货几天",stub,1)[1])==1


def test_partial(w):
    assert w.merge(None,{"id":"N2"}) is None
    assert w.merge("已发货",None) is None
    def ask(role,q):
        if role=="订单":
            raise TimeoutError
        return stub(role,q)
    out,log=collaborate(("lin","north"),"A7","退货几天",ask)
    assert list(out)==["政策"] and log[0]["state"]=="失败"
