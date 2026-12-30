import json
from workbench.policy import DOCS, DAY, visible
from workbench.lexical import rank


def snapshot(rows):
    index = {}
    for row in rows:
        if row["id"] in index:
            raise ValueError("重复版本")
        index[row["id"]] = row.copy()
    return json.dumps(index,ensure_ascii=False)


def search(saved,shop,day,q):
    rows=visible(json.loads(saved).values(),shop,day)
    ready=[]
    for topic in ["退货","运费"]:
        group=[r for r in rows if r["topic"]==topic]
        if len(group)==1:
            ready.append(group[0])
    return rank(q,ready)


if __name__=="__main__":
    print(search(snapshot(DOCS),"north",DAY,"退货"))
