def pending_ids(tickets):
    result = []
    for ticket in tickets:
        if ticket["status"] == "open":
            result.append(ticket["id"])
    return result


tickets = [
    {"id": "T1", "status": "open"},
    {"id": "T2", "status": "closed"},
    {"id": "T3", "status": "open"},
]
ids = pending_ids(tickets)
print(ids)
print(len(tickets))
