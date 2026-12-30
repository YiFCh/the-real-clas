def missing(reply):
    out=[]
    kind=reply["intent"]
    if kind in ("查单","综合") and reply["status"] is None:
        out.append("status")
    if kind in ("政策","综合") and reply["source"] is None:
        out.append("source")
    return out
