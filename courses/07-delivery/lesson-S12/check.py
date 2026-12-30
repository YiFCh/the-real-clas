from workbench.release import release


def test_injected(w):
    assert not release(True)
    assert not w.publish(1,0) and not w.publish(0,1)


def test_repaired(w):
    assert release()
    assert w.publish(0,0)
