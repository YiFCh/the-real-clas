def test_order(w):
    assert w.read(0)==w.read(0.03)==["未发货 / 待更新",0]


def test_timeout(w):
    assert w.read(1)==["未发货 / 超时",0]

    import pytest
    from workbench.parallel import reserve
    for value in [True,1.5,0]:
        with pytest.raises(ValueError):
            reserve({"left":value})
