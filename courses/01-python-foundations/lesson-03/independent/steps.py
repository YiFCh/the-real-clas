"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys


if sys.argv[1] == 'count':
    queue = [{"id": "甲", "n": 2}, {"id": "甲", "n": 4}]
    names = []
    pieces = 0
    for row in queue:
        names.append(row["id"])
        pieces = pieces + row["n"]
        print(names, pieces)

if sys.argv[1] == 'skip':
    queue = [{"id": "甲", "n": 2}, {"id": "乙", "n": 0}, {"id": "丙", "n": 4}]
    names = []
    pieces = 0
    for row in queue:
        if row["n"] > 0:
            names.append(row["id"])
            pieces = pieces + row["n"]
        print(row["id"], names, pieces)
