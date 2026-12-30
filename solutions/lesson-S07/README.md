# S07｜把门店隔离放进向量查询 · 参考

[题面](../../courses/05-backend/lesson-S07/README.md) · [独立实现](work.py) · [回归样例](../../courses/05-backend/lesson-S07/check.py)

方向越接近距离越小。运费应把 N3 提到首位。空候选不能取下标。

**故障定位**　把 day 改为 2025 年，确认只能取出 N1。去掉 WHERE 会使跨店文档参与竞争。

**面试与追问**　为何不先取全库前三再过滤？有权限的记录可能被挤出，且无权数据已经离开检索边界。

从仓库根运行 `python -m reviews.workshop S07` 仅检查参考解。
