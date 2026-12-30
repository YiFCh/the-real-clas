def count(trace):
    total = 0
    for name in trace:
        if name in ["query_order", "query_eta"]:
            total = total + 1
    return total
