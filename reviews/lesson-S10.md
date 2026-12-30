# S10｜文档入队、查询进度与失败重跑

[讲义](../courses/05-backend/lesson-S10/README.md) · [实验](../courses/05-backend/lesson-S10/experiment.py) · [断言](../courses/05-backend/lesson-S10/check.py) · [项目模块](../workbench/jobs.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　rowcount 是本次数据库动作影响的行数。第二次插入相同主键返回零。将 str.strip 当成函数传入，调用时再交给它原文。
2. 工程视角 · 技术正确性　示例显式驱动 worker，未部署常驻队列。若领取后进程崩溃，生产需要租约到期、认领者校验和告警，不能直接重放所有 running。
3. 讲师视角 · 知识衔接　A01 让两个客户端通过同一份工具协议查询。
4. 面试官视角 · 就业与面试　为什么只靠队列不够？消息可能重复送达，业务表仍需要唯一键。

- 代码与运行　`python -m reviews.workshop S10` 核对实验输出和 2 组断言。测试覆盖 `replay`、`states`。
- 独立实践　[分离参考](../solutions/lesson-S10/work.py)验证如下任务。写 retryable(state)，只有 queued、failed 可领取。
- 文档完整性　入口含运行路径与可证伪的故障实验。令 parse 第一次返回空，观察 failed，修复解析器重试两次。articles 只能有一条。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
