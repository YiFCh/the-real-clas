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
print(pending_ids(morning))
print(pending_ids([]))
