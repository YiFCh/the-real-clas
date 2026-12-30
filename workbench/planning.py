from graphlib import TopologicalSorter
from workbench.orders import lookup
from workbench.api import policy

FIXED = {"订单":[], "政策":[], "草稿":["订单","政策"]}


def schedule(plan, limit):
    if type(limit) is not int or limit < 3:
        raise ValueError("额度不足")
    if not isinstance(plan,dict) or set(plan) != set(FIXED):
        raise ValueError("步骤不完整或越界")
    for deps in plan.values():
        if not isinstance(deps,list) or len(deps)>2:
            raise ValueError("依赖格式")
        for name in deps:
            if not isinstance(name,str) or name not in FIXED:
                raise ValueError("未知依赖")
        if len(set(deps))!=len(deps):
            raise ValueError("重复依赖")
    sequence = list(TopologicalSorter(plan).static_order())
    if set(plan["草稿"]) != {"订单","政策"}:
        raise ValueError("草稿缺少前置")
    return sequence


def run(plan, actor, code, limit):
    result = {}
    for action in schedule(plan, limit):
        if action == "订单":
            result[action] = lookup(*actor,code,"status").get("value")
        elif action == "政策":
            result[action] = policy(actor[1],"退货几天")
        else:
            result[action] = [code,result["订单"],result["政策"]["id"]]
        if result[action] is None:
            return {"缺失":action}
    return result


if __name__ == "__main__":
    print(run(FIXED, ("lin","north"), "A7", 3))
