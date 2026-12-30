# S03｜用条件边重放手写循环

[讲义](../courses/03-agent-development/lesson-S03/README.md) · [实验](../courses/03-agent-development/lesson-S03/experiment.py) · [断言](../courses/03-agent-development/lesson-S03/check.py) · [项目模块](../workbench/router.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　分支函数只返回一个路由名，映射再把它变成下一节点。回忆 X01 的深拷贝，防止改到上一轮状态。
2. 工程视角 · 技术正确性　图步数上限只防流程失控，工具预算仍由 step 检查。
3. 讲师视角 · 知识衔接　G02 分开两个只读分支，练习合并。
4. 面试官视角 · 就业与面试　如何验证迁移无回归？比较全状态、回执与实际调用数，不能只看最终文本。

- 代码与运行　`python -m reviews.workshop S03` 核对实验输出和 2 组断言。测试覆盖 `parity`、`no_call`。
- 独立实践　[分离参考](../solutions/lesson-S03/work.py)验证如下任务。实现 run(s,queue)，调用图返回完整 session 字典，不改变输入。
- 文档完整性　入口含运行路径与可证伪的故障实验。将 START 改为固定执行，空队列会访问不存在的第零项。恢复条件边。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。

追加 `test_live_boundary`，三节点图检查建议、查单、回读与最终回答，错工具即使照抄也不能业务通过。[真实运行记录](evidence/tool-graph.jsonl)。
