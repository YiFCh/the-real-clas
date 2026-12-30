import os

options = {"color": "  red "}
print(options.get("color", "").strip())
print(options.get("size", "small"))
print(isinstance(os.environ.get("PATH", ""), str))

print(not "  ".strip())
print(not "red")
