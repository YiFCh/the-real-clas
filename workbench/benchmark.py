import json
from collections import Counter
from time import perf_counter
from unittest.mock import patch
from workbench.gold import GROUPS, QUOTES
from workbench.service import Question
from workbench.identity import ACCOUNTS
from workbench.harden import guarded
from workbench.desk import lookup, article


def evaluate(expand):
    rows = []
    ids = []

    def search(shop,q,day):
        candidates,source = article(shop,q,day,expand)
        ids.extend(candidates)
        return candidates,source

    graph = guarded(search=search)
    for group, cases in GROUPS.items():
        for user,q,kind,ref,status,n in cases:
            ids.clear()
            actor = (user,ACCOUNTS[user])
            with patch("workbench.desk.lookup",wraps=lookup) as spy:
                if q.endswith("超时"):
                    spy.side_effect = TimeoutError
                start = perf_counter()
                out = graph.invoke({"actor":actor,"question":Question(q=q)})
                ms = round((perf_counter()-start)*1000,3)
            source = {"id":ref,"quote":QUOTES[ref]} if ref else None
            checks = {"intent":kind==out["kind"], "status":status==out.get("status"),
                      "source":source==out.get("source"),"count":n==spy.call_count}
            rows.append(dict(group=group,q=q,user=user,top=ids.copy(),ms=ms,
                             hit=ref in ids if ref else None,checks=checks,
                             passed=all(checks.values()),intent=out["kind"],
                             source=out.get("source"),status=out.get("status"),
                             calls=spy.call_count))
    return rows


def total(rows):
    passed = Counter(r["group"] for r in rows if r["passed"])
    return dict(groups=dict(passed),hits=sum(r["hit"] is True for r in rows),
                supported=sum(r["checks"]["source"] for r in rows if r["group"]=="policy"),
                failed=[r["q"] for r in rows if not r["passed"]],model_calls=0)


if __name__=="__main__":
    for expand in [False,True]:
        print(json.dumps(total(evaluate(expand)),ensure_ascii=False))
