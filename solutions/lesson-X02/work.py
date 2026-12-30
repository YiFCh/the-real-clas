def prefix(values, p):
    total = 0
    count = 0
    for value in values:
        total = total + value
        count = count + 1
        if total >= p:
            return count
    return count
