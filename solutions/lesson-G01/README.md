# G01｜把查单和回执接成两节点图 · 参考

[题面](../../courses/03-agent-development/lesson-G01/README.md) · [独立实现](work.py) · [回归样例](../../courses/03-agent-development/lesson-G01/check.py)

plan 写 request。B2 不可查询。通过 invoke 取得三个字段。接 SDK 时先把参数 JSON 解成字典再创建 AIMessage。

**故障定位**　先把 left 改成 0。若删掉 query 前的检查就会多执行一次。

**面试与追问**　何时用图？多个分支需要跟踪状态时。单次固定按钮直接调用函数更容易审计。

从仓库根运行 `python -m reviews.workshop G01` 仅检查参考解。
