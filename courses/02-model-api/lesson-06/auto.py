import json

with open("lesson-06/one.json", encoding="utf-8") as file:
    text = file.read()
print(file.closed)
data = json.loads(text)
print(data["n"] + 1)
print(json.dumps(data))
