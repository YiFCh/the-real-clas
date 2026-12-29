# 04 参考与复测

1. 在 `def reduce_one(n):` 下缩进写 `return n - 1`。外面 print(reduce_one(3)) 得 2。内部改为 print 后会多显示 None。
2. 将交付版的函数名（包括调用处）改为 closed_ids，比较字符串改为 closed。全 open 返回 []，全 closed 返回所有编号。
3. [work.py](work.py) 的第一版返回整数。分别得到 17、0，整理时间只加一次，最后为 22。全跳过与空批均返回 0。
4. 原 return 在 for 内与 if 对齐，首条 closed 会返回 []，首条 open 会返回单项列表，空输入则返回 None。把 return 退到与 for 对齐。三张卡的对照实验中，放在 if 内得 ['X2']，放在 for 内与 if 对齐得 []，放在 for 外得 ['X2', 'X3']。少了第三张，第一种和最后一种都会交出 ['X2']。
5. 在本目录运行 `python work.py`。第二版多传一个目标状态，最后 17 加 8 得 25。把最后一条改为 hold，再分别检查两个分项。
