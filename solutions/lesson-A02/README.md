# A02｜用标准输入输出接通订单进程 · 参考

[题面](../../courses/06-advanced/lesson-A02/README.md) · [独立实现](work.py) · [回归样例](../../courses/06-advanced/lesson-A02/check.py)

基础为 SDK 读 10 秒和外围 15 秒。模仿用 query_eta 得待更新。拓展在会话创建时初始化 set。

**故障定位**　让子进程直接退出，确认收到工具不可用。换回 SERVER，用新编号验证恢复。传 B2 时即使客户端通过，服务端仍返回不可查询。

**面试与追问**　为什么先扣？进程失败也消耗资源。重试要经过剩余额度与新编号检查。

从仓库根运行 `python -m reviews.workshop A02` 仅检查参考解。
