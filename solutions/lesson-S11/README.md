# S11｜用请求轨迹定位慢查询 · 参考

[题面](../../courses/07-delivery/lesson-S11/README.md) · [独立实现](work.py) · [回归样例](../../courses/07-delivery/lesson-S11/check.py)

第 23 位。小样本用 load(4,1)。拓展保持总请求与延时相同，只变 workers。

**故障定位**　把注入点从数据库移到模型，找相同编号下耗时最大的叶节点。先确认没有失败和漏记，再解释分位数。

**面试与追问**　P95 改善能否说明质量提高？需一起核对失败率与证据正确性，短路错误也会更快。

从仓库根运行 `python -m reviews.workshop S11` 仅检查参考解。
