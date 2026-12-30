# 25｜把每次查询写进可检索的时间线

[讲义](../courses/05-backend/lesson-25/README.md) · [实验](../courses/05-backend/lesson-25/experiment.py) · [断言](../courses/05-backend/lesson-25/check.py) · [项目模块](../workbench/tables.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　SQLite 的 ? 是值占位符。驱动单独绑定元组。fetchone 取一行，fetchall 取所有匹配行。
2. 工程视角 · 技术正确性　内存库关闭即丢弃。真实 SQLite 文件连接需开启外键与事务。索引额外占空间且增加写入成本。
3. 讲师视角 · 知识衔接　26 并发确认时原子写入工单和审计。
4. 面试官视角 · 就业与面试　能把参数拼入 SQL 吗？值由驱动绑定，列名由应用固定。

- 代码与运行　`python -m reviews.workshop 25` 核对实验输出和 2 组断言。测试覆盖 `range`、`absent`。
- 独立实践　[分离参考](../solutions/lesson-25/work.py)验证如下任务。写 actions(db,uid,since)，只返回事件名称列表。
- 文档完整性　入口含运行路径与可证伪的故障实验。去掉用户条件会混入同名坐席操作。添加另一条用户并验证。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
