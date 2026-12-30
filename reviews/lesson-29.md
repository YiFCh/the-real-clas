# 29｜用失败的测试固定接口契约

[讲义](../courses/05-backend/lesson-29/README.md) · [实验](../courses/05-backend/lesson-29/experiment.py) · [断言](../courses/05-backend/lesson-29/check.py) · [项目模块](../workbench/test_contract.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　Mock 是替身，return_value 控制返回，call_count 记录次数。wraps 在计数同时运行真实函数。
2. 工程视角 · 技术正确性　这里测了真实路由和读函数。数据库事务需另外跑 pg_check，模型网络也不在这张表里。
3. 讲师视角 · 知识衔接　30 组合查单、政策与人工确认，端到端检查一次。
4. 面试官视角 · 就业与面试　mock 通过能证明上线可用吗？不能，还要验证连接、协议、数据迁移和故障恢复。

- 代码与运行　`python -m reviews.workshop 29` 核对实验输出和 2 组断言。测试覆盖 `reads`、`invalid`。
- 独立实践　[分离参考](../solutions/lesson-29/work.py)验证如下任务。写 expected_reads(status)，对本课的 422 返回 0，200 与 404 返回 1，其余抛 ValueError。
- 文档完整性　入口含运行路径与可证伪的故障实验。把 B2 的预期故意写成 200，观察失败行中的实际值 404，再还原。不要因为一次失败就修改访问控制。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
