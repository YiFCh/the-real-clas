def route(fetch, parse, allowed, limit, events):
    if type(limit) is not int or limit not in [1, 2]:
        return {"state":"预算无效"}
    for attempt in range(1, limit + 1):
        try:
            packet = fetch()
            code = packet["status"]
        except TimeoutError:
            code = "timeout"
        events.append({"attempt":attempt,"code":code})
        if code in [503, "timeout"]:
            continue
        if code in [401, 403]:
            return {"state":"拒绝"}
        if code == 429:
            return {"state":"限流"}
        if code != 200:
            return {"state":"传输失败"}
        raw = packet.get("text")
        if not isinstance(raw, str) or not raw.strip():
            return {"state":"响应异常"}
        try:
            draft = parse(raw)
        except ValueError as error:
            label = str(error)
            if label not in ["缺字段", "格式", "重复键", "字段非法"]:
                label = "字段非法"
            return {"state":label}
        if draft["order_id"] is None:
            return {"state":"待澄清"}
        if draft["order_id"] != allowed:
            return {"state":"范围不符"}
        if draft["intent"] == "unknown":
            return {"state":"待澄清"}
        return {"state":"待确认","draft":draft}
    return {"state":"次数耗尽"}
