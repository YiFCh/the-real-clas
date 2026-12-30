"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys


if sys.argv[1] == 'role':
    desk = "guest"
    if desk == "leader" or "member":
        print("放行")
    print(desk == "leader" or desk == "member")

if sys.argv[1] == 'guard':
    desk = "leader"
    quota = int("0")
    member = desk == "leader" or desk == "member"
    print(member)
    print(member and quota > 0)
    print(desk == "leader" or desk == "member" and quota > 0)
