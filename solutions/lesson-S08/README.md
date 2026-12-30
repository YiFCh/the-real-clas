# S08｜让进度逐段到达，断开时关闭上游 · 参考

[题面](../../courses/05-backend/lesson-S08/README.md) · [独立实现](work.py) · [回归样例](../../courses/05-backend/lesson-S08/check.py)

列表等全部完成才可交付。每段需独立边界，拒绝换行避免插入额外事件。

**故障定位**　把第二条 yield 改为 raise ValueError，必须看到 failed 而非 done。断开回调为真时不再转发帧。

**面试与追问**　客户端关闭后会停吗？取决于断开检测、任务取消和上游清理是否真正传播。

从仓库根运行 `python -m reviews.workshop S08` 仅检查参考解。
