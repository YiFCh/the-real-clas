item = {"items": [{"value": " 蓝 "}]}
rows = item.get("items")
if isinstance(rows, list):
    if len(rows) > 0:
        value = rows[0].get("value")
        print(value.strip())

print(not [])
print(not ["x"])
