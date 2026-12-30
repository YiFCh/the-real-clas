# S07｜把门店隔离放进向量查询

[讲义](../courses/05-backend/lesson-S07/README.md) · [实验](../courses/05-backend/lesson-S07/experiment.py) · [断言](../courses/05-backend/lesson-S07/check.py) · [项目模块](../workbench/pgsearch.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　Vector 包装数值列表，dimensions 给出维度。数据库列 vector(2) 也只接受两维。
2. 工程视角 · 技术正确性　这里用可解释的两维向量和精确扫描。生产模型维度、距离算子与索引配置必须一致，不能把两维输入冒充神经嵌入。
3. 讲师视角 · 知识衔接　27 将查询交给有输入约束的 HTTP 接口。
4. 面试官视角 · 就业与面试　为何不先取全库前三再过滤？有权限的记录可能被挤出，且无权数据已经离开检索边界。

- 代码与运行　`python -m reviews.workshop S07` 核对实验输出和 2 组断言。测试覆盖 `access`、`date`。
- 独立实践　[分离参考](../solutions/lesson-S07/work.py)验证如下任务。写 first(shop,day,v)，返回基线首个可见编号，空结果返回 None。
- 文档完整性　入口含运行路径与可证伪的故障实验。把 day 改为 2025 年，确认只能取出 N1。去掉 WHERE 会使跨店文档参与竞争。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
