# S01｜两次只读查询何时可以一起等

[讲义](../courses/02-model-api/lesson-S01/README.md) · [回归](../courses/02-model-api/lesson-S01/test_unit.py) · [参考](../solutions/lesson-S01/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　pause 先证明仅创建对象不执行，pair 显示两种顺序。
2. 工程视角 · 技术正确性　用事件让第一路等第二路启动，检测伪并发，另测结果排序与异常。
3. 讲师视角 · 知识衔接　09 计时复用到两次等待，单独演示阻塞。
4. 面试官视角 · 就业与面试　说明前置授权和互相独立的 I/O 边界。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py S01`。Linux Python 3.12、3.14 的 4 个程序输出与 [checks.json](../courses/02-model-api/lesson-S01/checks.json) 一致，3 项测试通过。
- 独立实践　写 async def join(left, right)，参数是两个无参协程函数，同时启动并按传入顺序返回两项结果的列表。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。
