import json
from workbench.measure import CASES, agent_grade
from workbench.replay import demo
from workbench.agent import run


def test_fields(w):
    expected={"intent":"return","order_id":None,"needs_callback":True}
    assert w.exact(CASES[2],json.dumps(expected))
    for data in [dict(expected,needs_callback=1),dict(expected,intent="unknown"),
                 dict(expected,more=False),{"intent":"return","needs_callback":True}]:
        assert not w.exact(CASES[2],json.dumps(data))
    assert not w.exact(CASES[2],"{")


def test_wrong_fact(w):
    state=demo("offline")
    assert agent_grade(state,"query_order","未发货")==[True]*4
    state["answer"]="已发货"
    assert agent_grade(state,"query_order","未发货")==[True,True,False,False]
    assert run("查",lambda m,t:{})["requests"]==1
