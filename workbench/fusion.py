from workbench.lexical import rank
from workbench.vectors import nearest
from workbench.policy import clause,visible,DOCS,DAY

POOL=visible(DOCS,"north",DAY)+[
    clause("N4","north","2026-01-01","2027-01-01","包装","商品包装完好。"),
    clause("N5","north","2026-01-01","2027-01-01","发票","买家可申请发票。"),
    clause("N6","north","2026-01-01","2027-01-01","收货","签收后查验。")]


def fuse(lists):
    scores={}
    for ranking in lists:
        seen=[]
        for pos,pair in enumerate(ranking,1):
            key=pair[1]
            if key not in seen:
                seen.append(key)
                scores[key]=scores.get(key,0)+1/(60+pos)
    return sorted([(score,key) for key,score in scores.items()], reverse=True)


def compare(q,rows):
    a=rank(q,rows)
    b=nearest(q,rows)
    return [a,b,fuse([a,b])]


if __name__=="__main__":
    for q in ["N2","寄回邮费谁付","退货几天"]:
        print(q,compare(q,POOL))
