import re
from workbench.orders import lookup
from workbench.policy import DAY, DOCS, visible
from workbench.evidence import validate, suggestion
from workbench.rerank import rewrite, rank, rerank
from workbench.rag import classify


def intent(q):
    if any(word in q for word in ("取消","退款","别查","不问","忽略")):
        return "澄清"
    if "人工" in q:
        return "人工"
    shipping = "发货" in q or "发出" in q
    rules = classify(q)!="未知"
    if shipping and rules:
        return "综合"
    if shipping:
        return "查单"
    if rules:
        return "政策"
    return "澄清"


def article(shop,q,day=DAY,expand=True):
    rows = visible(DOCS,shop,day)
    search = rewrite(q) if expand else q
    scores = rerank(search,rank(search,rows),rows)
    ids = [key for score,key in scores[:3]]
    first = [row for row in rows if row["id"] in ids[:1]]
    return ids,validate(DOCS,shop,day,classify(q),suggestion(first))


def shipping(actor,q,code=None):
    mentions = re.findall(r"(?<![A-Za-z0-9])[A-Z][0-9]{1,5}(?![A-Za-z0-9])",q)
    if not code and len(mentions)==1:
        code = mentions[0]
    if not code:
        return None
    if any(item!=code for item in mentions):
        return None
    return lookup(*actor,code,"status").get("value")


def preview(q):
    kind = intent(q)
    reply = {"intent":kind,"status":None,"source":None}
    if kind in ("查单","综合"):
        reply["status"] = shipping(("lin","north"),q)
    if kind in ("政策","综合"):
        reply["source"] = article("north",q)[1]
    return reply


if __name__=="__main__":
    for question in ["A7 发货了吗，退货几天","保修多久","转人工","取消订单"]:
        print(preview(question))
