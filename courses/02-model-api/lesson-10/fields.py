def measure(replies):
    complete = 0
    order_hits = 0
    intent_hits = 0
    passed = 0
    for row in replies:
        if "order_id" in row:
            if "intent" in row:
                complete = complete + 1
        if row.get("order_id") == "A7":
            order_hits = order_hits + 1
            if row.get("intent") == "shipment":
                passed = passed + 1
        if row.get("intent") == "shipment":
            intent_hits = intent_hits + 1
    return [len(replies), complete, order_hits, intent_hits, passed]


if __name__ == "__main__":
    samples = [
        {"order_id": "A7", "intent": "shipment"},
        {"order_id": "A7"},
        {"order_id": "B2", "intent": "shipment"},
    ]
    print(measure(samples))
