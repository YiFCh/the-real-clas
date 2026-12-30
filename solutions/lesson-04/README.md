# 04 参考与复测

1. 在 `def reduce_one(n):` 下缩进写 `return n - 1`。外面 print(reduce_one(3)) 得 2。内部改为 print 后会多显示 None。
2. 将交付版的函数名（包括调用处）改为 closed_ids，比较字符串改为 closed。全 open 返回 []，全 closed 返回所有编号。
3. [work.py](work.py) 的第一版返回整数。分别得到 17、0，整理时间只加一次，最后为 22。全跳过与空批均返回 0。
4. 原 return 在 for 内与 if 对齐，首条 closed 会返回 []，首条 open 会返回单项列表，空输入则返回 None。把 return 退到与 for 对齐。三张卡的对照实验中，放在 if 内得 ['X2']，放在 for 内与 if 对齐得 []，放在 for 外得 ['X2', 'X3']。少了第三张，第一种和最后一种都会交出 ['X2']。
5. 在本目录运行 `python work.py`。第二版多传一个目标状态，最后 17 加 8 得 25。把最后一条改为 hold，再分别检查两个分项。

## V2

[题面](../../courses/01-python-foundations/lesson-04/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/01-python-foundations/lesson-04/independent/check.py)

早班返回 8+4，晚班返回 0，shift 中的局部变量保存这两个值。函数没有改全局总数，再算一次仍是 15。若先把 minutes 取出来再判状态，缺字段的 skip 会让整个批次中断。

**面试追问**　总分钟正确能证明复用了组件吗？用能记下入参、返回另一组时长的临时替身代替 minutes_of。若总数完全没变，调用方可能重新算了一遍或忽略返回值。

`python -m reviews.independent 04` 单独核对教师材料。
