"""显式启动两个本机端点后运行。"""
import json
from workbench.rag import QUESTIONS,evaluate
from workbench.sdk import connect, complete
from workbench.vectors import nearest


def dense(q,rows):
    return nearest(q,rows,True)


def answer(client,q,rows):
    if not rows:
        return {}
    messages = [{"role":"system","content":"用JSON返回支持问题的原文，字段 id 和 quote，quote完整逐字复制text。无关时返回空对象。"},
                {"role":"user","content":json.dumps([q,rows],ensure_ascii=False)}]
    text=complete(client,"local",messages,structured=True)["content"]
    try:
        return json.loads(text)
    except ValueError:
        return {}


if __name__=="__main__":
    with connect("local") as client:
        for question,key in QUESTIONS:
            def predict(rows):
                return answer(client,question,rows)
            print(json.dumps([question,key,evaluate(question,key,dense,predict)],ensure_ascii=False),flush=True)
