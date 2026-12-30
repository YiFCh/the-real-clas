from workbench.rerank import POOL,rewrite


def test_code(w):
    assert rewrite("A7 邮费")=="A7 运费"
    assert w.improve("B2 邮费",POOL)[0]=="N3"


def test_reorder(w):
    assert w.improve("退货几天",POOL)[0]=="N2"
    assert w.improve("天气",POOL)==[]
