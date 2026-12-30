def keep(rows, p):
    total = 0
    chosen = []
    for row in rows:
        chosen.append(row["label"])
        total = total + row["prob"]
        if total >= p:
            return chosen
    return chosen


rows = [{"label": "发货", "prob": 0.665},
        {"label": "物流", "prob": 0.245},
        {"label": "其他", "prob": 0.09}]
print(keep(rows, 0.8))
print(keep(rows, 0.6))
