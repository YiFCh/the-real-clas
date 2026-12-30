# X04｜同一张工单，用原始 SQL 和 ORM 各读一次

[讲义](../courses/05-backend/lesson-X04/README.md) · [实验](../courses/05-backend/lesson-X04/experiment.py) · [断言](../courses/05-backend/lesson-X04/check.py) · [项目模块](../workbench/orm.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　Engine 管理数据库连接。with 控制归还。text 标记手写 SQL，scalar 只取第一行第一列。pass 留空类体，Mapped[str] 描述映射字段类型。
2. 工程视角 · 技术正确性　生产日志要避免输出参数。示例只演示查询，不替换 26 的原子写入。
3. 讲师视角 · 知识衔接　S07 将政策向量交给 PostgreSQL。
4. 面试官视角 · 就业与面试　为什么对象层仍要读 SQL？隐式查询、遗漏条件和连接占用都需要实测。

- 代码与运行　`python -m reviews.workshop X04` 核对实验输出和 2 组断言。测试覆盖 `read`、`other`。
- 独立实践　[分离参考](../solutions/lesson-X04/work.py)验证如下任务。写 ids(engine,user)，返回本人按编号排序的工单 id 列表。
- 文档完整性　入口含运行路径与可证伪的故障实验。将 create_engine 加上 echo=True，看实际 SQL，再删掉 where 验证他人也读到了 A7。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
