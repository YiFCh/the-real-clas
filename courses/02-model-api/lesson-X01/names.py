a = []
b = a
b.append("蓝")
print(a)
print(a is b)
c = a.copy()
print(a == c)
print(a is c)
