# G02｜一次扣费后并行读取两个摘要

[讲义](../courses/03-agent-development/lesson-G02/README.md) · [实验](../courses/03-agent-development/lesson-G02/experiment.py) · [断言](../courses/03-agent-development/lesson-G02/check.py) · [项目模块](../workbench/parallel.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　线程池 submit 接收函数与参数，result 等待返回。LangGraph 可以调度同一轮的独立同步节点。
2. 工程视角 · 技术正确性　lag 大于 0.05 是注入的超时标记，真实 I/O 仍要使用 S02 的期限。
3. 讲师视角 · 知识衔接　S04 处理需要跨进程等待的工单审批。
4. 面试官视角 · 就业与面试　并行适用什么条件？输入已齐全且无依赖；合并不能按完成快慢选择事实。

- 代码与运行　`python -m reviews.workshop G02` 核对实验输出和 2 组断言。测试覆盖 `order`、`timeout`。
- 独立实践　[分离参考](../solutions/lesson-G02/work.py)验证如下任务。写 read(lag) 返回 A7 的 [summary,left]，初始额度 1。
- 文档完整性　入口含运行路径与可证伪的故障实验。让两个分支都写 left，框架无法确定以哪个为准。恢复单一扣减点。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
