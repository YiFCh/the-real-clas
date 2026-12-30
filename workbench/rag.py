from workbench.policy import DOCS,DAY,visible
from workbench.lexical import rank
from workbench.evidence import suggestion,validate

QUESTIONS = [
    ("签收后几天可退货","N2"),
    ("退货几天","N2"),
    ("退货运费谁出","N3"),
    ("寄回邮费谁付","N3"),
    ("保修多久",None)
]


def classify(q):
    for phrase in ["运费","邮费"]:
        if phrase in q:
            return "运费"
    if "退货" in q:
        return "退货"
    return "未知"


def evaluate(q, expected, retriever=rank, generate=suggestion):
    rows=visible(DOCS,"north",DAY)
    scores=retriever(q,rows)
    by_id={r["id"]:r for r in rows}
    candidates=[by_id[key] for score,key in scores[:1]]
    fixed=[r for r in rows if r["id"]==expected]
    topic=classify(q)
    fixed_answer=validate(DOCS,"north",DAY,topic,generate(fixed))
    answer=validate(DOCS,"north",DAY,topic,generate(candidates))
    top=None
    if candidates:
        top=candidates[0]["id"]
    return [top,(fixed_answer or {}).get("id"),(answer or {}).get("id")]


if __name__=="__main__":
    for q,key in QUESTIONS:
        print(q,key,evaluate(q,key))
