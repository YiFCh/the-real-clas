def choose(point):
    if point < 0.665 / 0.91:
        return "发货"
    return "物流"


print(choose(0.2))
print(choose(0.9))
