from time import perf_counter

start = perf_counter()
print(perf_counter() >= start)
print([x == y for x,y in zip([1,None],[1,2],strict=True)])
