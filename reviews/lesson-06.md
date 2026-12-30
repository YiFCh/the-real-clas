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
