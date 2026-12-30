expected = "shipment"
replies = ["shipment", "unknown", "shipment"]
hits = 0
for value in replies:
    if value == expected:
        hits = hits + 1
print(hits, "/", len(replies))
