"""仅供独立的课程数据库使用。并发样本使用全新的合成请求编号。"""
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from uuid import uuid4
from workbench.transactions import pg, setup, submit
from workbench.pgsearch import install, search, baseline, DAY


def check():
    key = uuid4().hex
    with pg() as db:
        setup(db)
        install(db)
        for shop in ["north", "south", "other"]:
            for date in [DAY, "2025-01-01"]:
                for v in [[1, 0], [0, 1]]:
                    assert search(db,shop,date,v) == baseline(shop,date,v)
        db.commit()
        try:
            submit(db,key,"lin","A7",True)
        except RuntimeError:
            pass
        assert not db.execute("SELECT 1 FROM tickets WHERE id=%s",(key,)).fetchone()
    ready = Barrier(2)

    def worker():
        with pg() as conn:
            ready.wait(timeout=5)
            return submit(conn,key,"lin","A7")

    with ThreadPoolExecutor(2) as pool:
        jobs = [pool.submit(worker) for _ in range(2)]
        assert sorted(job.result(timeout=15) for job in jobs) == [0,1]
    with pg() as db:
        rows = db.execute("SELECT count(*) FROM tickets JOIN audits USING(id) WHERE id=%s",(key,))
        assert rows.fetchone()[0] == 1
    print("pgvector 12 组一致，故障已回滚，并发两次提交只留下 1 对工单与审计")


if __name__ == "__main__":
    check()
