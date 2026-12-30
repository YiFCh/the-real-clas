from workbench.orders import lookup
from workbench.api import policy


def collaborate(actor, code, topic, ask, left=3):
    if type(left) is not int or left < 0:
        raise ValueError("额度")
    log, verified = [], {}

    def delegate(role, text, read):
        if len(log) >= left:
            return
        record = {"role":role,"state":"未采纳"}
        log.append(record)
        try:
            proposal = ask(role,text)
            if proposal != {"action":role}:
                return
            value = read()
        except (TimeoutError, ValueError):
            record["state"] = "失败"
            return
        if value is not None:
            verified[role] = value
            record["state"] = "已核实"

    def status():
        return lookup(*actor,code,"status").get("value")

    def clause():
        return policy(actor[1],topic)

    delegate("订单", "查发货 "+code, status)
    delegate("政策", topic, clause)
    if len(verified)==2:
        verified["草稿"] = [code,verified["订单"],verified["政策"]["id"]]
    return verified, log


def stub(role, text):
    return {"action":role}


if __name__ == "__main__":
    print(collaborate(("lin","north"),"A7","退货几天",stub))
