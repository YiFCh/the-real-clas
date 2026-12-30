# 08｜一条消息怎样经过 HTTP

[讲义](../courses/02-model-api/lesson-08/README.md) · [回归](../courses/02-model-api/lesson-08/test_unit.py) · [参考](../solutions/lesson-08/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　先拆 bytes 与连接对象，再发回环 POST，避免把模拟模型说成真实调用。
2. 工程视角 · 技术正确性　回环服务接收真实请求，另用替身确认超时仍关闭，状态错误优先于坏正文。
3. 讲师视角 · 知识衔接　06 的 loads 接 08 的字节，09 复用 send 和 unpack。
4. 面试官视角 · 就业与面试　要求区分静态超时、未知执行状态和重试风险。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 08`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-08/checks.json) 一致，4 项测试通过。
- 独立实践　实现 action(status)。200 返回 read，401 返回 auth，429 或 503 返回 later，None 代表超时返回 unknown，其余 stop。先写两个独立判断再合并。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

复核返工　独立 AI 复查后修订。副本必须同时复制本机服务模块。
