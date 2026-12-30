def minutes_of(rows):
    total = 0
    for row in rows:
        if row["state"] == "ready":
            total = total + int(row["minutes"])
    return total


def shift(first, second, prep):
    morning = minutes_of(first)
    afternoon = minutes_of(second)
    return morning + afternoon + prep
