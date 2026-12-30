def transient(code):
    if code == 429:
        return True
    if code == 503:
        return True
    return False


for code in [401, 429, 503]:
    print(transient(code), code in [429, 503])
print(None is None)

print(True == 1)
print(type(True) is not int)
print(type(1.0) is not int)
