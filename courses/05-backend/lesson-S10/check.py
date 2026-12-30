import sqlite3,pytest
from workbench.jobs import enqueue,status,worker


def test_replay(w):
    db=sqlite3.connect(":memory:")
    enqueue(db,"a","1")
    with pytest.raises(ValueError):
        worker(db,"a",lambda t:"")
    assert w.retryable(status(db,"a"))
    for i in range(2):
        worker(db,"a",str.strip)
    assert db.execute("select count(*) from articles").fetchone()[0]==1
    assert not w.retryable(status(db,"a"))
    db.close()


def test_states(w):
    assert w.retryable("queued") and not w.retryable("running")
