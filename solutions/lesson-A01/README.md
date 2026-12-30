# A01｜用官方 MCP SDK 发布只读工具 · 参考

[题面](../../courses/06-advanced/lesson-A01/README.md) · [独立实现](work.py) · [回归样例](../../courses/06-advanced/lesson-A01/check.py)

注解产生字段定义，query_eta 返回待更新。核对 required 与 properties 两层，不能只认名称。

**故障定位**　把 A7 换成 B2。协议正常仍应返回不可查询。尝试传入未知工具时在发现阶段拒绝。

**面试与追问**　MCP 能代替权限吗？它统一发现和调用，访问范围仍在服务端核对。

从仓库根运行 `python -m reviews.workshop A01` 仅检查参考解。
