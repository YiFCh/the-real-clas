import sqlite3
from workbench.tables import setup


def test_range(w):
    db=sqlite3.connect(":memory:")
    setup(db)
    assert w.actions(db,"u",10)==["查询","转人工"]
    assert w.actions(db,"u",11)==["转人工"]
    db.close()


def test_absent(w):
    db=sqlite3.connect(":memory:")
    setup(db)
    assert w.actions(db,"v",1)==[]
    db.close()
