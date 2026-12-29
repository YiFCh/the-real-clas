# 04｜参数、返回与调用方

[讲义及示例](../courses/01-python-foundations/lesson-04/README.md) · [分离答案](../solutions/lesson-04/README.md) · [命令与权重](README.md)

新增于 `d3ff734`，复核含 `e4fa296`、`e6465ac`。作者四视角检查，另由基础课 AI 复核者只读审阅。未由真人试学。

1. 学生视角　把 print 与 return 分成两次实验。修正原脚本 tickets 与调用时 morning 的命名说明。
2. 工程视角　复核发现两张卡时两种缩进表现相同。新增 X3，用三个输出区分提前结束与完整遍历。
3. 讲师视角　先从重复脚本圈出需要复用的行，再画函数内外两个名字，最后才写两次调用。
4. 面试官视角　根据下游还需展示编号的要求解释为何交付列表，追问何时可以提前返回。

|审查项|可复核依据|
|---|---|
|可理解性|第 4 节两次都能看到 4，只有返回数值时外部才能继续加 10。|
|技术正确性|test_04_three_indentations 使用 closed、open、open，12、8、4 空格分别得 ['X2']、[]、['X2','X3']。|
|代码与运行|test_04_wrong_indent 验证空输入错误返回 None。test_04_independent_calls 验证两批间结果不串、空批为 []。|
|知识衔接|从 03 的筛选脚本提取函数，交给调用方求长度。共享对象留到 X01。|
|独立实践|录音题包含文本分钟数、两批、跳过。参考首次计算含整理时间得 22，拓展总计 25。|
|就业与面试|要求解释要第一项与要全部时的返回位置差异，换支付记录复测。|
|文档完整性|第 6 节给出四版命令和调用表。函数短测移到本课后。|

从仓库根运行 `python courses/01-python-foundations/check_examples.py`，本课 6 段实验及 5 项脚本检查符合预期。运行 `python courses/01-python-foundations/test_transfer.py -v`，本课 test_04 开头的用例通过。Linux 下 Python 3.12.14 和 3.14.10 结果一致。

复核分数 待逐项复评

试学复测 待[无提示变式](trial.md)、卡点修订和实际复测

关键技术验收 Linux 离线已验证，Windows 11 与 IDEA 实机待验证
