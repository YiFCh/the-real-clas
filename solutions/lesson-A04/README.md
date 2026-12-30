# A04｜在执行前检查模型的任务计划 · 参考

[题面](../../courses/06-advanced/lesson-A04/README.md) · [独立实现](work.py) · [回归样例](../../courses/06-advanced/lesson-A04/check.py)

两种顺序仅前两项互换，草稿恒在末尾。模仿后核对字段不变。拓展用执行前求和代替计数。

**故障定位**　令订单依赖草稿，出现 CycleError。删除这个反向依赖，再试把草稿的政策依赖删掉，即便不成环也应失败。

**面试与追问**　拓扑序能保证业务安全吗？缺失依赖时也能排出序，所以另查业务前置。

从仓库根运行 `python -m reviews.workshop A04` 仅检查参考解。
