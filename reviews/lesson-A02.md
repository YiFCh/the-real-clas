# A02｜用标准输入输出接通订单进程

[讲义](../courses/06-advanced/lesson-A02/README.md) · [实验](../courses/06-advanced/lesson-A02/experiment.py) · [断言](../courses/06-advanced/lesson-A02/check.py) · [项目模块](../workbench/remote.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　stdio 指标准输入和输出。sys.executable 是当前解释器的路径，参数逐项传给子进程。PIPE 收集输出，communicate 等退出，0 是正常退出码。SDK 替我们处理管道与消息格式，不能往协议的标准输出打印日志。
2. 工程视角 · 技术正确性　跨进程增加启动开销。这里每次重启且使用可信单用户配置，多租户不能把同一专用进程共享给其他人。超时也计费于内部额度。
3. 讲师视角 · 知识衔接　A03 换会话后，哪些信息允许保留？
4. 面试官视角 · 就业与面试　为什么先扣？进程失败也消耗资源。重试要经过剩余额度与新编号检查。

- 代码与运行　`python -m reviews.workshop A02` 核对实验输出和 2 组断言。测试覆盖 `budget`、`recover`。
- 独立实践　[分离参考](../solutions/lesson-A02/work.py)验证如下任务。写 admit(who, key, seen, left)，仅北店 lin 的新编号且尚有额度返回 True，who 为二元组。
- 文档完整性　入口含运行路径与可证伪的故障实验。让子进程直接退出，确认收到工具不可用。换回 SERVER，用新编号验证恢复。传 B2 时即使客户端通过，服务端仍返回不可查询。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
