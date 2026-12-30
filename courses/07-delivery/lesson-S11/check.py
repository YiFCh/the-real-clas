from workbench.timing import load


def test_trace(w):
    rows=[{"stage":"模型","ms":1},{"stage":"检索","ms":3}]
    assert w.slow(rows+[{"stage":"数据库","ms":3}])=="检索"
    report=load(6,2,0.002)
    assert report["failed"]==0 and len(set(report["ids"]))==6
    for key in report["ids"]:
        events=[r for r in report["trace"] if r["id"]==key]
        assert len(events)==5 and {e["stage"] for e in events}=={"分类","模型","订单","数据库","检索"}
        assert all(set(r)=={"id","stage","ms"} for r in events)


def test_time(w):
    r=load(2,1,0.01)
    assert r["p95"]>=r["p50"]>=10
    assert w.slow([{"stage":"订单","ms":0}])=="订单"
