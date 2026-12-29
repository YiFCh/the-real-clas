tickets = [
    {"id": "T1", "status": "open"},
    {"id": "T2", "status": "closed"},
    {"id": "T3", "status": "open"},
]
for ticket in tickets:
    result = []
    if ticket["status"] == "open":
        result.append(ticket["id"])
print(result)
