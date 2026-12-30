def action(status):
    if status == 200:
        return "read"
    if status == 401:
        return "auth"
    if status == 429 or status == 503:
        return "later"
    if status == None:
        return "unknown"
    return "stop"
