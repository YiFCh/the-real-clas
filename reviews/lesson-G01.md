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

## V2 作者复核｜旧题保留为回归

1. 学生视角（可理解性 25）　[五次独立运行](../courses/03-agent-development/lesson-G01/steps.py)用自提柜分别解释暂缺字段、消息、闭包、事件和超时。晨晚两份表分别读出 3、0。仍要观察学习者能否自己画出状态表。
2. 工程视角（技术 20、运行 15）　[首轮失败和修复](evidence/v2/G01.txt)记录了夹具把 False 塞进消息编号时先报错的问题。改为给消息合法编号，状态仍保留错误值。[复测](evidence/v2/G01-retest.txt)含第一次记录代理漏传关键字失败及修复，确认 False 到达 plan 和 read，工具未调。常量实现能过原 3 组，却对陌生的可见订单错误拒绝。运行 `python -m reviews.probe_g01` 重现。[全量](evidence/v2/ci-G01.txt) 退出 0。
3. 讲师视角（衔接 15、独立实践 10）　[新契约](../courses/03-agent-development/lesson-G01/practice.md)要求从空文件交付两个节点和真实连线。04 函数、15 消息配对、16 预算再到 S03 路由。教师回归与学员文件分开。[第二种实现](../solutions/lesson-G01/alternative.py)用 partial 绑定工具，用 add_sequence 连线。两种写法均过 6 组，6 个[错误变体](../solutions/lesson-G01/mutations.py)被指定断言拒绝。两种写法都由作者提供，不能代替真人独写。
4. 面试官视角（就业 10、文档 5）　追问同一订单多次查询的配对、超时是否计费、并发图能否共享可变工具。题面、[参考](../solutions/lesson-G01/README.md)、[检查](../courses/03-agent-development/lesson-G01/check.py)分开。现场加不同费率并核对零读取。图固定单步，跨进程幂等和撤权仍需 S04 与后端验证。

分值均为权重。逐项独立打分、Windows 和试学复测待核。首版 show 题不再作为独立验收。
