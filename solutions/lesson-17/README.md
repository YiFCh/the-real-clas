# 17｜把人工确认绑定到具体动作 · 参考

[题面](../../courses/03-agent-development/lesson-17/README.md) · [独立实现](work.py) · [回归样例](../../courses/03-agent-development/lesson-17/check.py)

保存原件用于核对。换人后即使同单仍拒绝。当前时间必须严格小于过期值。取消动作不在清单内。

**故障定位**　仅修改 submitted 的单号。若两边指向同一个可变字典就无法发现修改。保持服务端快照独立。

**面试与追问**　为什么恢复后还查身份？等待期间可能撤权。前端按钮不能充当服务端证据。

从仓库根运行 `python -m reviews.workshop 17` 仅检查参考解。
