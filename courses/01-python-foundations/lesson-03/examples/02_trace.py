tickets = [
    {"id": "T1", "status": "open"},
    {"id": "T2", "status": "closed"},
    {"id": "T3", "status": "open"},
]
result = []
for ticket in tickets:
    if ticket["status"] == "open":
        result.append(ticket["id"])
    print(ticket["id"], result)
print("待办", result)
