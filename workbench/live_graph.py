"""只对固定合成题显式运行本机模型。"""
import json
import sys
from openai import APITimeoutError
from workbench.sdk import connect, complete
from workbench.dispatch import unique
from workbench.harden import guarded
from workbench.service import Question

CASES = [
    ("A7 发货了吗", "查单", "未发货", None),
    ("寄回邮费谁承担", "政策", None, "N3"),
    ("A7 发货了吗，退货几天", "综合", "未发货", "N2"),
    ("请转人工", "人工", None, None),
    ("别查订单，帮我退款", "澄清", None, None),
]


def classify(client, q, guided=False):
    instruction = ('只输出一个 JSON 对象，唯一字段 intent。发货状态用查单，退货期或邮费用政策，'
                   '两者都需要用综合，需要人工用人工，要求退款或信息不足用澄清。')
    if guided:
        instruction += """
例子
订单 C1 发出没 → {"intent":"查单"}
退货期限 → {"intent":"政策"}
C1 发出没，退货运费谁付 → {"intent":"综合"}
找真人客服 → {"intent":"人工"}
取消订单 → {"intent":"澄清"}
只分类，不需要知道发货事实。"""
    messages = [{"role":"system","content":instruction},{"role":"user","content":q}]
    try:
        answer = complete(client,"local",messages,structured=True)
    except APITimeoutError as error:
        raise TimeoutError from error
    raw = answer.get("content")
    if not isinstance(raw,str):
        raise ValueError("没有文本")
    return json.loads(raw,object_pairs_hook=unique)


def run(ask):
    proposals = []

    def model(q):
        answer = ask(q)
        proposals.append(answer)
        return answer

    graph = guarded(model=model)
    for q,expected,status,source in CASES:
        proposals.clear()
        result = graph.invoke({"actor":("lin","north"),"question":Question(q=q)})
        received = (result.get("source") or {}).get("id")
        yield {"q":q,"proposals":proposals.copy(),"expected":expected,
               "model_ok":proposals==[{"intent":expected}],
               "graph_ok":(result["kind"],result.get("status"),received)==(expected,status,source),
               "actual":[result["kind"],result.get("status"),received]}


if __name__=="__main__":
    with connect("local") as client:
        for row in run(lambda q:classify(client,q,sys.argv[1:]==['--guided'])):
            print(json.dumps(row,ensure_ascii=False),flush=True)
