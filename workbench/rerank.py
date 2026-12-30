from workbench.rag import classify
from workbench.lexical import rank
from workbench.fusion import POOL


def rewrite(q):
    return q.replace("邮费","运费")


def rerank(q,scores,rows):
    topics={r["id"]:r["topic"] for r in rows}
    first=[]
    rest=[]
    for pair in scores:
        if topics[pair[1]]==classify(q):
            first.append(pair)
        else:
            rest.append(pair)
    return first+rest


if __name__=="__main__":
    for q in ["退货几天","A7 寄回邮费","退货运费","退货不问运费，只问几天"]:
        base=rank(q,POOL)
        print(q,base,rerank(q,base,POOL),rank(rewrite(q),POOL))
