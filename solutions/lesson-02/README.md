# 02 参考｜看能否用反例排除错误规则

1. 文本拼接得 "81"，整数相加得 9。
2. 先令有效颜色标志为 False。红、绿各一条 if 把它设为 True。标志成立才检查库存。合并条件为 `(color == "red" or color == "green") and stock > 0`。
3. [work.py](work.py) 同时演示拓展规则。去掉暂停条件时，要将减一那行退回一层。editor 有两页剩一页，viewer 有两页仍剩两页。
4. 将裸字符串换成 `event == "error"`。只测 ok 时第一项就为真，错误被短路隐藏。把合并版去括号后，ok 配零余额会错误变为 -1。
5. 单独改 paused 为 True 后，editor 也剩 2 页。保留 allowed 中间量便于单步调试。

## V2

[题面](../../courses/01-python-foundations/lesson-02/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/01-python-foundations/lesson-02/independent/check.py)

先让 editor 的 03 变成整数 3。角色通过、没有暂停、余额正数三个条件都成立时，才让 left 变为 2。用 owner、0、False 区分漏括号。用 guest、5、False 抓裸字符串，用 owner、1、True 抓漏查暂停。

**面试追问**　测 owner 成功和 guest 拒绝够吗？还缺有权却停用、有权却无余额、刚好一次以及第二个合法角色。线上权限来自服务端，脚本里的角色只是练习输入。

`python -m reviews.independent 02` 单独核对教师材料。
