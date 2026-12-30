# S02｜限制并发，超时和取消都要还名额

[讲义](../courses/02-model-api/lesson-S02/README.md) · [回归](../courses/02-model-api/lesson-S02/test_unit.py) · [参考](../solutions/lesson-S02/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　先手动 borrow/release，再引入异步上下文，峰值更新单独运行。
2. 工程视角 · 技术正确性　5 个任务共享 2 个名额，测试取消执行者、取消排队者、超时后再进及其他异常。
3. 讲师视角 · 知识衔接　S01 接实际任务，06 的 with 引出 async with。
4. 面试官视角 · 就业与面试　能解释排队等待不在超时内，多进程需额外协调。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py S02`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-S02/checks.json) 一致，5 项测试通过。
- 独立实践　实现 async def guarded(gate, fetch, seconds)，fetch 为无参协程函数。取得名额后才开始限时，超时返回 timeout，外部取消和其他异常继续传递。所有路径都要归还名额。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。
