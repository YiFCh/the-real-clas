def edges(kind):
    if kind=="综合":
        return ["查单","检索"]
    if kind=="查单":
        return ["查单"]
    if kind=="政策":
        return ["检索"]
    return []
