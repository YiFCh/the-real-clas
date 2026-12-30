# A01｜用官方 MCP SDK 发布只读工具

桌面坐席与命令行客户端都要知道查单工具的参数。比较直接导入、手写 HTTP 约定与 MCP 的统一工具发现机制。

**先试写**　写 accepts(schema)，只在 required 为仅含 order_id 的列表且该属性类型为 string 时返回真，输入为标准工具 schema。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

MCP 指模型上下文协议。@server.tool() 通过函数名、参数类型和第一行文档字符串登记工具，原函数仍可直接调用。使用 [Python SDK 2.x](https://github.com/modelcontextprotocol/python-sdk) 的 MCPServer。

[打开实验](experiment.py)　`python courses/06-advanced/lesson-A01/experiment.py`

```text
蓝
```

## 从业务要求推到程序

先读 query_order，保留 13 的归属检查，参数没有 user。再读[客户端](../../../workbench/discovery.py)。Client 用 async with 建会话，list_tools 取得描述，按 input_schema 查必填参数，call_tool 执行。structured_content 中的 result 是业务结果。用两次新建会话模拟两个客户端。

[本课实现](../../../workbench/mcp_tools.py)　`python -m workbench.mcp_tools`

**故障实验**　把 A7 换成 B2。协议正常仍应返回不可查询。尝试传入未知工具时在发现阶段拒绝。

**交付边界**　默认进程内传输，--stdio 用于下一课。固定身份只允许本机合成实验。标准输出留给协议帧，不打印客户日志。

## 独立交付

1. 基础　谁创建参数定义？
2. 模仿　换工具查询预计到达。
3. 独立　写 accepts(schema)，只在 required 为仅含 order_id 的列表且该属性类型为 string 时返回真，输入为标准工具 schema。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　如何识别新增必填项？

把第 3 题写入 `answers/A01.py`，运行 `python -m reviews.workshop A01 answers/A01.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-A01/README.md) · [技术复核](../../../reviews/lesson-A01.md)

A02 在独立进程复用这两个函数。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-06.md) · [下一课 A02](../lesson-A02/README.md)
