from workbench.fusion import compare, POOL
from workbench.rerank import rerank,rewrite,rank

TRIALS = [("N2","N2"), ("N3","N3"), ("退货几天","N2"), ("寄回邮费谁付","N3"),
          ("退货运费","N3"), ("签收后退货要几天","N2"), ("退货不问运费，只问几天","N2")]


def scores():
    totals = [[0,0] for i in range(5)]
    for q, key in TRIALS:
        lists = compare(q,POOL)
        lists.append(rerank(q,lists[0],POOL))
        lists.append(rank(rewrite(q),POOL))
        for i, result in enumerate(lists):
            ids=[item[1] for item in result]
            if key in ids[:1]:
                totals[i][0] += 1
            if key in ids[:3]:
                totals[i][1] += 1
    return totals


if __name__ == "__main__":
    print(scores())
