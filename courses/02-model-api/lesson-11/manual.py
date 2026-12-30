import json


def check(text):
    data = json.loads(text)
    if not isinstance(data, dict):
        return False
    if "intent" not in data:
        return False
    return data["intent"] in ["shipment", "return", "unknown"]


print(check('{"intent":"refund_now"}'))
print(check('{"intent":"return","approved":true}'))
print(json.loads("null"))
