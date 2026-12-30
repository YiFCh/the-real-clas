import copy

base = {"colors": []}
outer = base.copy()
deep = copy.deepcopy(base)
outer["colors"].append("蓝")
print(base)
print(deep)
