import json


def show(pairs):
    for key, value in pairs:
        print(key, value)
    return {}


print(json.loads('{"x":1,"x":2}', object_pairs_hook=show))
print(list({"order_id": "A7"}))
