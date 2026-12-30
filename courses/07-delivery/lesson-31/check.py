from workbench.desk import preview


def test_evidence(w):
    r=preview("A7 发货了吗，退货几天")
    assert r=={"intent":"综合","status":"未发货","source":{"id":"N2","quote":"未拆封商品签收后7天内可退货。"}}
    assert w.missing(r)==[]
    assert w.missing(preview("B2 发货了吗，退货几天"))==["status"]
    assert w.missing(dict(r,status=None,source=None))==["status","source"]


def test_refusal(w):
    for q in ["XA7 发货","A7 B2 发货","B2 发出了吗"]:
        assert w.missing(preview(q))==["status"]
    assert preview("保修多久")["source"] is None
    assert preview("转人工")["intent"]=="人工"
    assert preview("取消订单")["intent"]=="澄清"
