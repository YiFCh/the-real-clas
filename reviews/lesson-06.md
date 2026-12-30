# 06｜用同一份文件重放交班故障

[讲义](../courses/02-model-api/lesson-06/README.md) · [回归](../courses/02-model-api/lesson-06/test_unit.py) · [参考](../solutions/lesson-06/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　manual 和 auto 显示文本和关闭状态，补上直接导入实验。
2. 工程视角 · 技术正确性　同时用真实临时文件与内存文本测试坏 JSON、数组元素错误、顶层错误。
3. 讲师视角 · 知识衔接　用 05 的汇总，保持撤销不计时。
4. 面试官视角 · 就业与面试　要求展示差异和重放能力，明确整批失败的业务边界。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 06`。Linux Python 3.12、3.14 的 4 个程序输出与 [checks.json](../courses/02-model-api/lesson-06/checks.json) 一致，3 项测试通过。
- 独立实践　实现 replay(text)，输入 JSON 文本。仅接受字典列表，错误结构或坏 JSON 返回 None。正常时复用 support.totals.summarize 返回完整结果。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

复核返工　独立 AI 复查后修订。用独立 sandbox.json 改值，避免修改核心验收样本。

## V2 作者复核｜接收一份文件，交付可重放的班次报告

**首版缺口**　原作答只解析文本，真实文件由参考函数读取，没有观察学员何时交给统计函数，或失败时是否覆盖已有报告。

1. 学生视角（可理解性 25）　[分步运行](../courses/02-model-api/lesson-06/independent/steps.py)的第一处观察是“参数为什么可以是另一个函数”。传入 count 时没有括号，函数本身被交给形参 check。进入 accept 之后才用括号执行，整数 2 先回到 accept 再传给 print。替换统计办法时不必改读文件流程。
2. 工程视角（技术正确性 20、代码与运行 15）　[检查](../courses/02-model-api/lesson-06/independent/check.py)直接执行作答。[负对照](../solutions/lesson-06/mutations.py)覆盖悄悄覆盖旧文件、把所有批次换成空列表、忽略顶层结构。用 `python -m reviews.independent 06` 复测，[原始输出](evidence/v2/06.txt)区分参考与显式传入文件。后者仍使用教师制作的样本。
3. 讲师视角（知识衔接 15、独立实践 10）　沿用 05 的 audit 并让调用者决定使用哪套统计规则。先校验文件结构，再让行内错误留在报告，下一阶段照此区分网络、格式和字段错误。 [空白题](../courses/02-model-api/lesson-06/practice.md)再换条件。再支持含批次编号和 rows 数组的包装对象，旧格式仍可运行。写一个不能在顶层形状错误时生成文件的回归测试。
4. 面试官视角（就业与面试 10、文档完整性 5）　[复盘](../solutions/lesson-06/README.md#v2)追问。统计执行后才发现报告已经存在怎么办？课堂假定统计是纯计算，不自行发送或记账。跨服务写入需要单独设计重试和幂等，不能把文件存在当成业务已完成。

以上数字为原权重。未据自动运行评分。无提示独写、试学复测、目标系统与正式逐项复核待核。
