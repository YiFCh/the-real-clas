from types import MappingProxyType

roles = {"a":"读写"}
view = MappingProxyType(roles)
roles["a"] = "只读"
print(view["a"])
