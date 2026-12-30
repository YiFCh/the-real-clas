rows = [{"code": "P", "qty": 2, "state": "ready"},
        {"code": "Q", "qty": 9, "state": "hold"},
        {"code": "P", "qty": 3, "state": "ready"}]
codes = []
total = 0
for row in rows:
    if row["state"] == "ready" and row["qty"] > 0:
        codes.append(row["code"])
        total = total + row["qty"]
print(codes)
print(total)
