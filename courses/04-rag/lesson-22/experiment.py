import json
d = {"rev":1}
print(json.loads(json.dumps(d))["rev"])
print(dict(d,rev=2))
