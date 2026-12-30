from workbench.orm import example,codes


def test_read(w):
    e=example()
    assert codes(e,"lin")==["A7"]
    assert w.ids(e,"lin")==["d1"]


def test_other(w):
    assert w.ids(example(),"mei")==[]
