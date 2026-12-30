a = ("北", "A7")
b = ("南", "A7")
rows = {a: 1}
print(rows.get(a))
print(rows.get(b))
print(rows.get(("北", "A7")))
