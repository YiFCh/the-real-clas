# S04｜跨进程恢复审批，重放也只登记一次

[讲义](../courses/03-agent-development/lesson-S04/README.md) · [实验](../courses/03-agent-development/lesson-S04/experiment.py) · [断言](../courses/03-agent-development/lesson-S04/check.py) · [项目模块](../workbench/pause.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　connect 打开数据库，:memory: 只在本进程有效。execute 执行表定义或写入。primary key 保证编号唯一，? 绑定单元素元组，重复插入被忽略。commit 保存，fetchone 取一行。25 再展开 SQL。
2. 工程视角 · 技术正确性　此处是可信内部驱动，thread_id 不能直接当访问令牌。业务回执和图快照分别落盘，使用唯一键防重。
3. 讲师视角 · 知识衔接　19 开始查退货政策，先找有效且可见的证据。
4. 面试官视角 · 就业与面试　检查点能保证外部操作只发生一次吗？需要独立业务唯一键；进程可能在写入后保存快照前崩溃。

- 代码与运行　`python -m reviews.workshop S04` 核对实验输出和 2 组断言。测试覆盖 `restart`、`withdraw`。
- 独立实践　[分离参考](../solutions/lesson-S04/work.py)验证如下任务。实现 allowed(draft, actor, active, now)，明确确认时复用 17 的授权逻辑。
- 文档完整性　入口含运行路径与可证伪的故障实验。测两条独立会话，暂停后只恢复其中一条。另一次先撤权再确认，结果应拒绝。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
