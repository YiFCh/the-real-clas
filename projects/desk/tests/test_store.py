from concurrent.futures import ThreadPoolExecutor
import sqlite3

import pytest

from projects.desk.store import Store, Conflict, Invisible


@pytest.fixture
def store(tmp_path):
    result = Store(tmp_path)
    result.setup(seed=True)
    return result


def test_read_scope(store):
    assert store.shipping("lin", "A7") == "未发货"
    assert store.shipping("yan", "A7") == "已发货"
    for actor, code in [("mei","A7"), ("lin","na"), ("ghost","D41")]:
        with pytest.raises(Invisible):
            store.shipping(actor, code)
    assert store.policy("lin","returns") == {"id":"N2","text":"未拆封商品签收后7天内可退货。"}
    assert store.policy("yan","returns")["id"] == "S1"
    assert store.policy("yan","freight") is None
    with store.connection(write=True) as db:
        db.execute("UPDATE policies SET end='2027-01-01' WHERE ref='N1'")
    assert store.policy("lin","returns") is None


def test_recheck_each_read_and_each_write(store):
    with pytest.raises(Invisible):
        store.draft("mei","B2","已发货","readonly",0)
    with pytest.raises(Conflict):
        store.draft("lin","A7","已发货","wrong",0)
    key = store.draft("lin","A7","未发货","t",0)
    with pytest.raises(Invisible):
        store.inspect("yan",key,1)
    with pytest.raises(Conflict):
        store.decide("lin",key,True,300)
    with pytest.raises(ValueError):
        store.decide("lin",key,"false",1)
    with store.connection(write=True) as db:
        db.execute("UPDATE orders SET status='已发货' WHERE shop='north' AND code='A7'")
    with pytest.raises(Conflict):
        store.decide("lin",key,True,1)
    with store.connection(write=True) as db:
        db.execute("UPDATE members SET enabled=0 WHERE actor='lin'")
    store.setup()
    with pytest.raises(Conflict):
        store.setup(seed=True)
    with pytest.raises(Invisible):
        store.policy("lin","returns")
    with pytest.raises(Invisible):
        store.decide("lin",key,True,1)


def test_parallel_commit_exactly_once_per_draft(store):
    key = store.draft("lin","A7","未发货","t",0)
    def commit(_):
        return Store(store.root).decide("lin",key,True,20)
    with ThreadPoolExecutor(max_workers=4) as workers:
        assert list(workers.map(commit, range(8))) == ["submitted"]*8
    with pytest.raises(Conflict):
        store.decide("lin",key,False,21)
    with store.connection() as db:
        assert db.execute("SELECT COUNT(*) FROM tickets").fetchone()[0] == 1
        assert db.execute("SELECT COUNT(*) FROM events WHERE stage='approval'").fetchone()[0] == 1


def test_rollback_if_audit_fails(store):
    key = store.draft("lin","D41","已发货","t",0)
    with store.connection(write=True) as db:
        db.execute("""CREATE TRIGGER no_audit BEFORE INSERT ON events
                      BEGIN SELECT RAISE(ABORT, 'injected'); END""")
    with pytest.raises(sqlite3.IntegrityError):
        store.decide("lin",key,True,10)
    assert store.inspect("lin",key,10)["decision"] == "pending"
    with store.connection(write=True) as db:
        assert db.execute("SELECT COUNT(*) FROM tickets").fetchone()[0] == 0
        db.execute("DROP TRIGGER no_audit")
    assert store.decide("lin",key,False,11) == "rejected"
    with pytest.raises(Conflict):
        store.decide("lin",key,True,12)
