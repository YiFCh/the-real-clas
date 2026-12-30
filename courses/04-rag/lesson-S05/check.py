from workbench.fusion import fuse


def test_once(w):
    assert fuse([[(3,"x"),(2,"x")]])==[(1/61,"x")]


def test_k(w):
    values=[(4,"a"),(3,"b"),(2,"c"),(1,"d")]
    assert w.hit(values,"c") and not w.hit(values,"d")
