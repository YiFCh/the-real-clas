# 10｜只把当前工单需要的上下文交给模型

[讲义](../courses/02-model-api/lesson-10/README.md) · [回归](../courses/02-model-api/lesson-10/test_unit.py) · [参考](../solutions/lesson-10/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　contrast 对照三条路径，不把代词缺失归因给温度。
2. 工程视角 · 技术正确性　首条 system、历史隔离、空历史和原输入不变都有断言。
3. 讲师视角 · 知识衔接　沿用 09 的消息结构，把字段约定交给 11。
4. 面试官视角 · 就业与面试　解释正确标签与正确订单独立统计，回放输入查错。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 10`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-10/checks.json) 一致，4 项测试通过。
- 独立实践　实现 select(rows, ticket)，返回匹配 ticket 的 text 列表，保持顺序，忽略空白，文本去两端空白。输入保证字段齐全，不能改写 rows。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

复核返工　独立 AI 复查指出只统计意图不足。增加逐字段计数和两列分别正确但整行零命中的反例。
