import json


def convert(src, dst, audit):
    with open(src, encoding="utf-8") as source:
        rows = json.load(source)
    if not isinstance(rows, list):
        raise ValueError("顶层需要数组")
    report = audit(rows)
    with open(dst, "x", encoding="utf-8") as output:
        json.dump(report, output, ensure_ascii=False)
    return report
