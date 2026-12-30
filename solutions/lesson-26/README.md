# 26｜并发确认时只写一张工单 · 参考

[题面](../../courses/05-backend/lesson-26/README.md) · [独立实现](work.py) · [回归样例](../../courses/05-backend/lesson-26/check.py)

先查会有竞争窗口。重复请求不再新增。统计两张表，新内容冲突应拒绝。

**故障定位**　把 fail 设为 True，检查两表行数都为零。千万别在第一条写入后提交。

**面试与追问**　重复执行等于幂等吗？只有相同业务动作重复提交不产生额外副作用才算。

从仓库根运行 `python -m reviews.workshop 26` 仅检查参考解。
