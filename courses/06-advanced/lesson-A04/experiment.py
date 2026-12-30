from graphlib import TopologicalSorter, CycleError

for deps in [{"c":["a","b"]},{"a":["b"],"b":["a"]}]:
    try:
        print(list(TopologicalSorter(deps).static_order()))
    except CycleError:
        print("循环")
