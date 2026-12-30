# 31｜V1 把客服问题拆成可核实的字段 · 参考

[题面](../../courses/07-delivery/lesson-31/README.md) · [独立实现](work.py) · [回归样例](../../courses/07-delivery/lesson-31/check.py)

查单走 lookup，政策走 article。A7 发出了吗应命中查单。拓展让两个不同编号同时出现，不能默认首个。

**故障定位**　把 A7 换成 B2，status 应为空，仍可引用公开条款。若强行返回已发货，检查是不是跳过了 owner 检查。

**面试与追问**　为什么不用模型直接给结论？订单状态和原文都可精确读取，省去自由生成的事实风险。

从仓库根运行 `python -m reviews.workshop 31` 仅检查参考解。
