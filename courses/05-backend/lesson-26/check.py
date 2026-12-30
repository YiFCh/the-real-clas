import sqlite3,pytest
from workbench.transactions import setup,submit


def test_atomic(w):
    db=sqlite3.connect(":memory:")
    setup(db)
    with pytest.raises(RuntimeError):
        submit(db,"k","u","a",True)
    assert w.total(db)==[0,0]
    db.close()


def test_duplicate(w):
    db=sqlite3.connect(":memory:")
    setup(db)
    for i in range(2):
        submit(db,"k","u","a")
    with pytest.raises(ValueError):
        submit(db,"k","u","b")
    assert w.total(db)==[1,1]
    db.close()
