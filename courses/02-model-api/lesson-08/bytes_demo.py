import json

text = json.dumps({"n": 3})
body = text.encode("utf-8")
print(type(body))
print(json.loads(body)["n"])
