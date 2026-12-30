def merge(status,source):
    if status is None or source is None:
        return None
    return [status,source["id"]]
