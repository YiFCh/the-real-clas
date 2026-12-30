# S09｜缓存命中前仍然检查当前权限 · 参考

[题面](../../courses/05-backend/lesson-S09/README.md) · [独立实现](work.py) · [回归样例](../../courses/05-backend/lesson-S09/check.py)

单号可跨店重复。按四项生成键，任何一项变化都应隔离。缓存故障应直接读取。

**故障定位**　让权限回调第二次返回 False。若先 get 就能越过撤权。再让 get 抛连接错误，仍应回到权威读取。

**面试与追问**　缓存能保证业务一致吗？不能，明确失效事件并确认能容忍的过期时间。

从仓库根运行 `python -m reviews.workshop S09` 仅检查参考解。
