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

## V2 作者复核｜交付能被排班程序复用的录音时长函数

**首版缺口**　旧题只有文字约定，test_transfer.py 实际调用的是示例里的 pending_ids，没有验证学员能否把两个返回值交给排班程序。

1. 学生视角（可理解性 25）　[分步运行](../courses/01-python-foundations/lesson-04/independent/steps.py)的第一处观察是“屏幕出现数字，调用方拿到什么”。print 先把 2 显示出来。函数走到末尾没有 return，外层 result 接到 None。若把这份结果继续用于加法，错误实际源于上一层。
2. 工程视角（技术正确性 20、代码与运行 15）　[检查](../courses/01-python-foundations/lesson-04/independent/check.py)直接执行作答。[负对照](../solutions/lesson-04/mutations.py)覆盖第一轮提前返回、重复传入早班、遗漏整理时间。用 `python -m reviews.independent 04` 复测，[原始输出](evidence/v2/04.txt)区分参考与显式传入文件。后者仍使用教师制作的样本。
3. 讲师视角（知识衔接 15、独立实践 10）　把 03 的循环收进函数。缺失字段只在明确跳过时允许，真实坏输入的分类在 05 单练。 [空白题](../courses/01-python-foundations/lesson-04/practice.md)再换条件。整理时间改为每个有正时长的批次收一次。给出一组能证明不能只看全天总时长的反例。
4. 面试官视角（就业与面试 10、文档完整性 5）　[复盘](../solutions/lesson-04/README.md#v2)追问。总分钟正确能证明复用了组件吗？用能记下入参、返回另一组时长的临时替身代替 minutes_of。若总数完全没变，调用方可能重新算了一遍或忽略返回值。

以上数字为原权重。未据自动运行评分。无提示独写、试学复测、目标系统与正式逐项复核待核。
