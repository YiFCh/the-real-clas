import json
from support.totals import summarize


def from_file(path):
    with open(path, encoding="utf-8") as file:
        rows = json.loads(file.read())
    if not isinstance(rows, list):
        raise ValueError("需要数组")
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("每行应是对象")
    return summarize(rows)


if __name__ == "__main__":
    print(from_file("lesson-06/shift.json"))
