from workbench.approval import prepare, authorized


def test_scope(w):
    d = prepare("lin","north","A7","创建工单",100)
    assert authorized(d,d.copy(),"lin",99,True,True)
    for who,active,yes in [("mei",True,True),("lin",False,True),("lin",True,1)]:
        assert not authorized(d,d,who,99,active,yes)


def test_expiry(w):
    d = prepare("lin","north","A7","创建工单",100)
    assert w.valid(d,d.copy(),99) and not w.valid(d,d,100)
    assert not w.valid(d,dict(d,code="B2"),99)
    assert not authorized(d,dict(d,action="取消"),"lin",90,True,True)
