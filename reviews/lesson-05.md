# 05｜一条坏工单不能吞掉整批记录

[讲义](../courses/02-model-api/lesson-05/README.md) · [回归](../courses/02-model-api/lesson-05/test_unit.py) · [参考](../solutions/lesson-05/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　trace 分开触发缺键和坏文本，避免一次认识两种报错却不会定位。
2. 工程视角 · 技术正确性　布尔值也能被 int 转为数，先限制文本，测试保留 1、3、4、5 行。
3. 讲师视角 · 知识衔接　从 count 中断到每行恢复，06 接 JSON 文件。
4. 面试官视角 · 就业与面试　解释日志脱敏与错误行追溯。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 05`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-05/checks.json) 一致，3 项测试通过。
- 独立实践　实现 invalid(rows)，输入字典列表。仅对 state 为 done 的记录检查 minutes。返回缺 state 或应检查但缺 minutes、非文本或非十进制数字的行号列表，从 1 开始。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

复核返工　独立 AI 复查后修订。给出 4、x、6 三行对照，区分 try 边界。

## V2 作者复核｜分行核销工时并留下可重放的错误清单

**首版缺口**　旧检查把统计总数交给 support.totals，学员只返回无效行号。未知状态被静默跳过，布尔值和超长数字不利于定位。

1. 学生视角（可理解性 25）　[分步运行](../courses/02-model-api/lesson-05/independent/steps.py)的第一处观察是“可转换不等于符合约定”。True 可以转成 1。isdecimal 接受全角数字，isascii 检查字符是否都属于 ASCII。接口只接收半角数字时要分别检查，先确认是字符串才能调用这些方法。
2. 工程视角（技术正确性 20、代码与运行 15）　[检查](../courses/02-model-api/lesson-05/independent/check.py)直接执行作答。[负对照](../solutions/lesson-05/mutations.py)覆盖漏查全角、误拒上限、静默跳过未知状态、错误行从零起算。用 `python -m reviews.independent 05` 复测，[原始输出](evidence/v2/05.txt)区分参考与显式传入文件。后者仍使用教师制作的样本。
3. 讲师视角（知识衔接 15、独立实践 10）　继承 04 的调用与返回，先约定能接受的文本再做转换。06 的文件入口需要把整份文件无法解码和单行校验失败分开。 [空白题](../courses/02-model-api/lesson-05/practice.md)再换条件。将时长上限改成按合同传入的参数，用恰好等于上限和多一分钟的记录，验证错误位置保持不变。
4. 面试官视角（就业与面试 10、文档完整性 5）　[复盘](../solutions/lesson-05/README.md#v2)追问。报错日志为什么不存整行？行号和错误类别可由有权访问原文件的同事复核，减少在公共日志中复制个人内容的风险。文件换版后还应绑定批次号。

以上数字为原权重。未据自动运行评分。无提示独写、试学复测、目标系统与正式逐项复核待核。
