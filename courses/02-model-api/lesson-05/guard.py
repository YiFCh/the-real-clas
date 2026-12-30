def parse(value):
    if not isinstance(value, str):
        raise ValueError("类型")
    if not value.isdecimal():
        raise ValueError("格式")
    return int(value)


assert parse("7") == 7
try:
    parse(False)
except ValueError as error:
    print(str(error))
