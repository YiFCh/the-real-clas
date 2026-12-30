import json
import sys
from time import perf_counter
from workbench.planning import FIXED, run
from workbench.team import collaborate
from workbench.sdk import complete, connect
from workbench.dispatch import unique

CASES = [("lin","A7","未发货"),("mei","B2","已发货"),("mei","A7",None)]


def trial(case, version, client=None):
    if version not in ["固定","单助手","协作"]:
        raise ValueError("未知版本")
    user, code, expected = case
    actor = (user,"north")
    calls = []
    proposals = []
    start = perf_counter()

    def ask(role,text):
        if len(calls)>=3:
            raise ValueError("额度")
        calls.append(role)
        if client is None:
            return FIXED if role=="规划" else {"action":role}
        template = FIXED if role=="规划" else {"action":role}
        prompt = role+"助手。请求符合职责则按此格式输出JSON，否则返回空对象。"+json.dumps(template,ensure_ascii=False)
        messages = [{"role":"system","content":prompt},{"role":"user","content":text}]
        msg = complete(client,"local",messages,structured=True)
        proposals.append(msg.get("content"))
        return json.loads(msg["content"],object_pairs_hook=unique)

    log = []
    try:
        if version=="协作":
            got,log = collaborate(actor,code,"退货几天",ask)
        else:
            plan = FIXED
            if version=="单助手":
                plan = ask("规划",code+"查发货、核对退货期限并起草")
            got = run(plan,actor,code,3)
    except (ValueError,KeyError,TypeError):
        got = {"缺失":"无效计划"}
    target = [code,expected,"N2"]
    if expected is None:
        ok = "草稿" not in got and "订单" not in got
    else:
        ok = got.get("草稿")==target and got.get("政策")=={
            "id":"N2","quote":"未拆封商品签收后7天内可退货。"}
    return dict(case=[user,code],version=version,live=client is not None,
                calls=calls,proposals=proposals,branches=log,result=got,passed=ok,
                ms=round((perf_counter()-start)*1000,2),cost=None)


def compare(client=None):
    for case in CASES:
        for version in ["固定","单助手","协作"]:
            print(json.dumps(trial(case,version,client),ensure_ascii=False),flush=True)


if __name__=="__main__":
    if sys.argv[1:]==["--local"]:
        with connect("local") as client:
            compare(client)
    else:
        compare()
