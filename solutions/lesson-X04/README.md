# X04｜同一张工单，用原始 SQL 和 ORM 各读一次 · 参考

[题面](../../courses/05-backend/lesson-X04/README.md) · [独立实现](work.py) · [回归样例](../../courses/05-backend/lesson-X04/check.py)

查询在执行时才发生。mei 没有记录。会话内取出标量列表再返回。

**故障定位**　将 create_engine 加上 echo=True，看实际 SQL，再删掉 where 验证他人也读到了 A7。

**面试与追问**　为什么对象层仍要读 SQL？隐式查询、遗漏条件和连接占用都需要实测。

从仓库根运行 `python -m reviews.workshop X04` 仅检查参考解。
