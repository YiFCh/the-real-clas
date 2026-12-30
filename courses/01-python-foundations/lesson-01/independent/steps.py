"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys


if sys.argv[1] == 'early':
    free = 9
    print(free)
    free = free - 4

if sys.argv[1] == 'reuse':
    free = 9
    free = free - 4
    print(free)
    free = free + 2
    print(free)
