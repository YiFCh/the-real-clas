# 17｜把人工确认绑定到具体动作

[讲义](../courses/03-agent-development/lesson-17/README.md) · [实验](../courses/03-agent-development/lesson-17/experiment.py) · [断言](../courses/03-agent-development/lesson-17/check.py) · [项目模块](../workbench/approval.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　整数 1 与 True 比较相等。is 要求同一个对象，确认位必须是布尔真。copy 只适合本例的扁平字段。
2. 工程视角 · 技术正确性　授权判断只给出许可，持久化和防重放要交给 S04、26。当前只允许创建工单。
3. 讲师视角 · 知识衔接　18 将真实模型接入只读路径，确认仍独立。
4. 面试官视角 · 就业与面试　为什么恢复后还查身份？等待期间可能撤权。前端按钮不能充当服务端证据。

- 代码与运行　`python -m reviews.workshop 17` 核对实验输出和 2 组断言。测试覆盖 `scope`、`expiry`。
- 独立实践　[分离参考](../solutions/lesson-17/work.py)验证如下任务。写 valid(saved, submitted, now)，只检查完全相等和未到 expires。
- 文档完整性　入口含运行路径与可证伪的故障实验。仅修改 submitted 的单号。若两边指向同一个可变字典就无法发现修改。保持服务端快照独立。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
