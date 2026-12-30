def dispatch(item, actor, allowed, lookup, public):
    code, field = item["code"], item["field"]
    if allowed is None or code != allowed or field not in ("status","eta"):
        result = {"state":"拒绝"}
    else:
        try:
            result = lookup(actor, code, field)
        except TimeoutError:
            result = {"state":"故障"}
    receipt = {"role":"tool", "tool_call_id":item["id"], "content":public(result)}
    return {"state":result["state"], "receipt":receipt}
