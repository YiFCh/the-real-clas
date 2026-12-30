# X01｜两个会话为什么看见同一条消息

[讲义](../courses/02-model-api/lesson-X01/README.md) · [回归](../courses/02-model-api/lesson-X01/test_unit.py) · [参考](../solutions/lesson-X01/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　只比较两个字典会掩盖泄漏。names 先对照 is 与 ==。
2. 工程视角 · 技术正确性　leak 复现乙收到 A7，fresh 保持乙为空，测试另改内层 tags。
3. 讲师视角 · 知识衔接　先追到列表再选复制策略，后续 10 复用会话隔离。
4. 面试官视角 · 就业与面试　要求说明空会话与有历史分支的内存取舍。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py X01`。Linux Python 3.12、3.14 的 4 个程序输出与 [checks.json](../courses/02-model-api/lesson-X01/checks.json) 一致，2 项测试通过。
- 独立实践　实现 branch(history)，输入消息字典列表，返回独立副本。修改副本里某条消息的 tags 列表时原历史必须不变。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。
