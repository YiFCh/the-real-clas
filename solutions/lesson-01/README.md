# 01 参考｜按时间观察

1. 交换后先显示 8，再显示 3。赋值没有要求终端输出。
2. 先写 `tickets = 7`，减 2 后显示 5，再用 tickets 当前值加 1，显示 6。
3. [交班记录](work.py) 的前五行先显示 12，变化为 17、13，再显示 13。换成 20 后应为 20、21。若第二次总显示 13，检查是否把 12 直接写进右侧计算。
4. 将 Left 改为 left。初值 3、9 分别得到 2、8。显示旧值不会触发异常，需要对照预期发现。
5. 文件最后两行转出两项，再显示 11。自测时从本课目录执行 `python ../../../solutions/lesson-01/work.py`，观察三行。

## V2

[题面](../../courses/01-python-foundations/lesson-01/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/01-python-foundations/lesson-01/independent/check.py)

三行是 18、11、14。上一次赋值后的 balance 正是下一次算式需要的旧值。用 7、7、0 应得到 7、0、0。只在 print 括号内做补发加法，屏幕正确，变量却仍为 11。

**面试追问**　页面余额正确就能证明状态正确吗？再读一次 balance，和第三行交叉核对。页面显示一次计算的结果，后续程序读到的是变量保存的值。

`python -m reviews.independent 01` 单独核对教师材料。
