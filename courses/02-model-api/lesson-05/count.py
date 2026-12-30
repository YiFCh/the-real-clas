total = 0
for row in [{"state": "done", "minutes": "4"}]:
    if row["state"] == "done":
        total = total + int(row["minutes"])
print(total)
