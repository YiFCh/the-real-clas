def run(suggestions, limit, decode, send):
    if type(limit) is not int or not 0 <= limit <= 4:
        raise ValueError("额度")
    left = limit
    used, actions = set(), set()
    receipts = []
    reason = "额度耗尽"
    stream = iter(suggestions)
    while left > 0:
        try:
            msg = next(stream)
        except StopIteration:
            reason = "结束"
            break
        left -= 1
        try:
            item = decode(msg, used.copy())
        except ValueError:
            reason = "需澄清"
            break
        key = item["id"]
        action = (item["code"], item["field"])
        if key in used or action in actions:
            reason = "重复"
            break
        used.add(key)
        actions.add(action)
        result = send(item)
        receipts.append(result["receipt"])
        if result["state"] != "成功":
            reason = result["state"]
            break
    return dict(left=left, reason=reason, receipts=receipts)
