def ready_minutes(records):
    total = 0
    for record in records:
        if record["state"] == "ready":
            total = total + int(record["minutes"])
    return total


first = [
    {"state": "ready", "minutes": "10"},
    {"state": "hold", "minutes": "8"},
    {"state": "ready", "minutes": "7"},
]
second = []
total = ready_minutes(first) + 5
total = total + ready_minutes(second)
print(total)


def minutes_for(records, target):
    total = 0
    for record in records:
        if record["state"] == target:
            total = total + int(record["minutes"])
    return total


print(minutes_for(first, "ready") + minutes_for(first, "hold"))
