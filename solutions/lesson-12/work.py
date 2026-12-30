def once_more(fetch):
    codes = []
    for attempt in range(2):
        try:
            code = fetch()
        except TimeoutError:
            code = "timeout"
        codes.append(code)
        if code not in [503, "timeout"]:
            return codes
    return codes
