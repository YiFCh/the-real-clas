stats = {"active": 0, "peak": 0}
stats["active"] = stats["active"] + 1
if stats["active"] > stats["peak"]:
    stats["peak"] = stats["active"]
stats["active"] = stats["active"] - 1
print(stats)
