# G01｜把查单和回执接成两节点图

[讲义](../courses/03-agent-development/lesson-G01/README.md) · [实验](../courses/03-agent-development/lesson-G01/experiment.py) · [断言](../courses/03-agent-development/lesson-G01/check.py) · [项目模块](../workbench/first_graph.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　TypedDict 给字典键加类型说明，不执行值校验。HumanMessage 把用户文本放进对象。AIMessage 对应助手，ToolMessage 对应执行结果。
2. 工程视角 · 技术正确性　固定身份仅供本地练习，工具不暴露任意账号参数。15 的原始协议与这里的消息对象不可直接混用。
3. 讲师视角 · 知识衔接　S03 把固定边改成条件路由。
4. 面试官视角 · 就业与面试　何时用图？多个分支需要跟踪状态时。单次固定按钮直接调用函数更容易审计。

- 代码与运行　`python -m reviews.workshop G01` 核对实验输出和 3 组断言。测试覆盖 `messages`、`zero`。
- 独立实践　[分离参考](../solutions/lesson-G01/work.py)验证如下任务。写 show(code)，调用 build 后返回 [回执编号, 文本, 剩余额度]，初始额度 1。
- 文档完整性　入口含运行路径与可证伪的故障实验。先把 left 改成 0。若删掉 query 前的检查就会多执行一次。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。

返工前从消息对象直接跳到编译图，难以观察状态交接。补了单节点数值实验、手动合并和图事件三个入口。`test_handoff` 核对两条授权结果与调用编号。
