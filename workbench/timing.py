import json
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from math import ceil
from statistics import median
import os, secrets, sqlite3, time
from tempfile import TemporaryDirectory
from unittest.mock import patch
from fastapi.testclient import TestClient
from workbench.identity import headers
from workbench.harden import create, current
from workbench.desk import shipping, intent


def load(n=24, workers=4, delay=0.02):
    rows = []

    def observe(key,stage,fn,*args):
        start = time.perf_counter()
        try:
            return fn(*args)
        finally:
            ms = (time.perf_counter()-start)*1000
            rows.append({"id":key,"stage":stage,"ms":round(ms,3)})

    with TemporaryDirectory() as d, patch.dict(os.environ,DESK_SECRET=secrets.token_hex(32)):
        path = d+"/desk.db"

        def query():
            with closing(sqlite3.connect(path)) as db:
                time.sleep(delay)
                return db.execute("SELECT count(*) FROM tickets").fetchone()

        def reader(*args):
            observe(current.get(),"数据库",query)
            return shipping(*args)

        def model(q):
            return {"intent":intent(q)}

        app = create(path,observe=observe,reader=reader,model=model)
        h = headers("lin")
        with TestClient(app) as client, ThreadPoolExecutor(workers) as pool:
            def once(i):
                start = time.perf_counter()
                r = client.post("/assist",json={"q":"A7 发货了吗，退货几天"},headers=h)
                ms = (time.perf_counter()-start)*1000
                out = r.json()
                ok = out["status"]=="未发货" and out["source"]["id"]=="N2"
                return out["request_id"], ms, ok
            answers = list(pool.map(once,range(n)))
    times = sorted(ms for _,ms,_ in answers)
    return {"n":n,"workers":workers,"failed":sum(not ok for _,_,ok in answers),
            "p50":round(median(times),2),"p95":round(times[ceil(n*.95)-1],2),
            "ids":[key for key,_,_ in answers],"trace":rows}


if __name__=="__main__":
    print(json.dumps(load(),ensure_ascii=False))
