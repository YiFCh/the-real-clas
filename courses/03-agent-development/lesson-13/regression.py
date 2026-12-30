from workbench.orders import lookup


def test_isolation(w):
    assert w.visible("lin","north","A7") == "未发货"
    assert w.visible("lin","south","A7") == "已发货"


def test_hidden(w):
    assert w.visible("lin","north","B2") == w.visible("lin","north","X9") == "不可查询"
    assert lookup("lin","north","B2","status")["state"] == "无权限"
    assert lookup("lin","north","A7","owner")["state"] == "未知工具"
