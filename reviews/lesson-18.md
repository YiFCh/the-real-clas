# 18｜把真实模型接到手写循环并定位错答

[讲义](../courses/03-agent-development/lesson-18/README.md) · [实验](../courses/03-agent-development/lesson-18/experiment.py) · [断言](../courses/03-agent-development/lesson-18/check.py) · [项目模块](../workbench/replay.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　all 要求每项都成立。列表乘整数重复元素，本课只重复不可变的布尔值。null 转成 None 后仍要查键是否存在。内部函数 ask 会记住外层的 client 和 mode，和 12 传入 fetch 的用法一致。
2. 工程视角 · 技术正确性　默认重放。参看[真实实验与限制](../../../workbench/model.md)。--local 指定本机，--live 只在自行核准百炼预算后用，最多两次模型请求，无自动重试。不记录令牌。
3. 讲师视角 · 知识衔接　G01 将成功回执变成 LangChain 消息和图状态。
4. 面试官视角 · 就业与面试　怎样区分检索错与生成错？固定同一证据重放生成，再替换工具调用，分开观察。

- 代码与运行　`python -m reviews.workshop 18` 核对实验输出和 2 组断言。测试覆盖 `fields`、`wrong_fact`。
- 独立实践　[分离参考](../solutions/lesson-18/work.py)验证如下任务。写 exact(row,text)，按 measure.CASES 同样格式判断三个字段完全正确且无多余键，返回布尔值。
- 文档完整性　入口含运行路径与可证伪的故障实验。把 scripted 第二次回复改为已发货，前两项仍真，后两项失败。再把工具换成预计到达，原文照抄也未必答对问题。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
