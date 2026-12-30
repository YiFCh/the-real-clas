def slow(rows):
    return max(rows,key=lambda row:row["ms"])["stage"]
