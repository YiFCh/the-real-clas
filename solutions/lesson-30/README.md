# 30｜查单、核对政策，再由人确认工单 · 参考

[题面](../../courses/05-backend/lesson-30/README.md) · [独立实现](work.py) · [回归样例](../../courses/05-backend/lesson-30/check.py)

原始操作保存在服务端。False 拒绝，附加 code 也应拒绝。身份或订单归属变化都要重新核实。

**故障定位**　让 mei 使用 lin 的草稿编号，必须 404。还原 lin 重复确认，第二次 created 为假。检查真实文件并重建 app 再试。

**面试与追问**　怎样追踪重复确认？按同一个 id 查草稿、工单和审计，重启后仍能核对。

从仓库根运行 `python -m reviews.workshop 30` 仅检查参考解。
