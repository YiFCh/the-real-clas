# 16｜手写一个有停止条件的 Agent

[讲义](../courses/03-agent-development/lesson-16/README.md) · [实验](../courses/03-agent-development/lesson-16/experiment.py) · [断言](../courses/03-agent-development/lesson-16/check.py) · [项目模块](../workbench/loop.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　while 每轮重查条件。初值 2 进入两次，变 0 后退出。下标 -1 取末项，加号连接列表。elif 相当于在上一条 if 不成立时再问一次。
2. 工程视角 · 技术正确性　这里预算统计工具尝试，最后一次成功也可能因用完额度停在额度耗尽。需要看 trace 和回执判定业务成败。
3. 讲师视角 · 知识衔接　17 给写操作另建确认流程，模型建议不能直接改业务数据。
4. 面试官视角 · 就业与面试　为何框架的最大步数不够？图的一个节点可以调用多次接口，预算必须检查到具体动作之前。

- 代码与运行　`python -m reviews.workshop 16` 核对实验输出和 2 组断言。测试覆盖 `budget`、`repeated`。
- 独立实践　[分离参考](../solutions/lesson-16/work.py)验证如下任务。写 count(trace)，只统计 query_order 与 query_eta 两种实际成功的动作。
- 文档完整性　入口含运行路径与可证伪的故障实验。用新编号再提完全相同的动作。若只比较编号，就会多查询一次。再将上限设为零，连第一条建议也不应读取。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
