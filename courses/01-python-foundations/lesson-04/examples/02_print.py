def pending_ids(tickets):
    result = []
    for ticket in tickets:
        if ticket["status"] == "open":
            result.append(ticket["id"])
    print(result)


morning = [
    {"id": "T1", "status": "open"},
    {"id": "T2", "status": "closed"},
    {"id": "T3", "status": "open"},
]
first = pending_ids(morning)
print("外面收到", first)
