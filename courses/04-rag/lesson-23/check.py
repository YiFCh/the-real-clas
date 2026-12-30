from workbench.evidence import DOCS,suggestion


def test_ground(w):
    good=suggestion([DOCS[1]])
    assert w.cite("退货",good)==good
    assert w.cite("退货",dict(good,quote="17天")) is None


def test_wrong_source(w):
    for i in [0,2,3]:
        assert w.cite("退货",suggestion([DOCS[i]])) is None
