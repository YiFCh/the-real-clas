# A05｜只传必要信息的双助手协作 · 参考

[题面](../../courses/06-advanced/lesson-A05/README.md) · [独立实现](work.py) · [回归样例](../../courses/06-advanced/lesson-A05/check.py)

只传角色和政策问题。换角色后没有第二条证据。拓展在 ask 内抛 TimeoutError，检查结果不含草稿。

**故障定位**　让政策助手建议订单，观察未采纳。把 left 改为 1，第二个助手连提问都收不到。

**面试与追问**　为何不传整个会话？角色所需信息有限，原始历史可能包含标识和无关指令。

从仓库根运行 `python -m reviews.workshop A05` 仅检查参考解。
