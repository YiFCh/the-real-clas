# A01｜用官方 MCP SDK 发布只读工具

[讲义](../courses/06-advanced/lesson-A01/README.md) · [实验](../courses/06-advanced/lesson-A01/experiment.py) · [断言](../courses/06-advanced/lesson-A01/check.py) · [项目模块](../workbench/mcp_tools.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　MCP 指模型上下文协议。@server.tool() 通过函数名、参数类型和第一行文档字符串登记工具，原函数仍可直接调用。使用 [Python SDK 2.x](https://github.com/modelcontextprotocol/python-sdk) 的 MCPServer。
2. 工程视角 · 技术正确性　默认进程内传输，--stdio 用于下一课。固定身份只允许本机合成实验。标准输出留给协议帧，不打印客户日志。
3. 讲师视角 · 知识衔接　A02 在独立进程复用这两个函数。
4. 面试官视角 · 就业与面试　MCP 能代替权限吗？它统一发现和调用，访问范围仍在服务端核对。

- 代码与运行　`python -m reviews.workshop A01` 核对实验输出和 2 组断言。测试覆盖 `two_clients`、`other`。
- 独立实践　[分离参考](../solutions/lesson-A01/work.py)验证如下任务。写 accepts(schema)，只在 required 为仅含 order_id 的列表且该属性类型为 string 时返回真，输入为标准工具 schema。
- 文档完整性　入口含运行路径与可证伪的故障实验。把 A7 换成 B2。协议正常仍应返回不可查询。尝试传入未知工具时在发现阶段拒绝。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
