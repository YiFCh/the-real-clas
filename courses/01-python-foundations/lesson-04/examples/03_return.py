def pending_ids(tickets):
    result = []
    for ticket in tickets:
        if ticket["status"] == "open":
            result.append(ticket["id"])
    return result


morning = [
    {"id": "T1", "status": "open"},
    {"id": "T2", "status": "closed"},
    {"id": "T3", "status": "open"},
]
afternoon = [{"id": "T4", "status": "open"}]
first = pending_ids(morning)
count = len(first)
second = pending_ids(afternoon)
count = count + len(second)
print(first)
print(second)
print(count)
