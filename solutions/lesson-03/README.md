# 03 练习对照

1. cards = [{"id": "A"}, {"id": "B"}]，下一行 print(cards[1]["id"], len(cards)) 得到 B 2。
2. 只把判断右边换成 "closed"，最终只含 T2。
3. 见 [work.py](work.py)，先遮住 total 两行及最后一行。依次留下风、跳过云、再收风。空输入与全零均应得到 []。
4. 将 result = [] 提到 for 前，退掉四个空格。一张 open 会让旧版通过。两张 open 时旧版只留下第二张。
5. 在本目录运行 `python work.py`。总数依次为 10、10、23。把页数转成整数后才加，库存数量只决定选不选。

## V2

[题面](../../courses/01-python-foundations/lesson-03/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/01-python-foundations/lesson-03/independent/check.py)

先在循环外准备空列表和零总数。每轮只在同一个判断内追加编号与累加数量。冻结的 Q 不能改动任一结果。将 total 更新移到条件外会得到 14，名单却仍像正确答案。

**面试追问**　为什么不能先把编号去重？一条记录代表一次待处理批次，重复编号不等于重复交付。需要去重时必须先约定真正的批次键。

`python -m reviews.independent 03` 单独核对教师材料。
