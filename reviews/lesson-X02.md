# X02｜同一问题为什么会有两种意图标签

[讲义](../courses/02-model-api/lesson-X02/README.md) · [回归](../courses/02-model-api/lesson-X02/test_unit.py) · [参考](../solutions/lesson-X02/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　把归一化单独演示，再引入取指数与温度。
2. 工程视角 · 技术正确性　相等边界必须包含当前项，测试零温度拒绝和不足阈值。
3. 讲师视角 · 知识衔接　分开截断与抽样，明确教学标签不能代替真实分词。
4. 面试官视角 · 就业与面试　拒绝用两次输出推断确定性，要求控制变量。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py X02`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-X02/checks.json) 一致，3 项测试通过。
- 独立实践　写 prefix(values, p)，已降序排列的概率列表，0 < p <= 1。返回首次达到 p 所需项数；若没有达到，返回列表长度。空列表返回 0。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。
