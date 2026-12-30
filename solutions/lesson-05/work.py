def valid(raw):
    if not isinstance(raw, str):
        return False
    return raw.isdecimal()


def invalid(rows):
    errors = []
    line = 0
    for row in rows:
        line = line + 1
        try:
            if row["state"] == "done":
                if not valid(row["minutes"]):
                    errors.append(line)
        except KeyError:
            errors.append(line)
    return errors
