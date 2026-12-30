from workbench.protocol import read, FIELDS


def fresh(messages):
    seen = []
    for message in messages:
        try:
            item = read(message)
        except ValueError:
            return False
        if not isinstance(item["name"], str) or item["name"] not in FIELDS:
            return False
        if item["id"] in seen:
            return False
        seen.append(item["id"])
    return True
