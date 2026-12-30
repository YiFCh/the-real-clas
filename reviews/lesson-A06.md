# A06｜同题比较固定流程、单助手与协作版

[讲义](../courses/06-advanced/lesson-A06/README.md) · [实验](../courses/06-advanced/lesson-A06/experiment.py) · [断言](../courses/06-advanced/lesson-A06/check.py) · [项目模块](../workbench/contest.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　perf_counter 用于取耗时差。zip 的 strict=True 会在长度不一致时报错，避免只比较较短的一份名单。计时会波动，所以实验只验证时间顺序。
2. 工程视角 · 技术正确性　提示中给了动作模板，衡量的是受限流程遵循度，不能推断开放意图识别能力。cost 为 null 表示本机资源未计价。单次耗时只用于定位。
3. 讲师视角 · 知识衔接　31 保留简单路径，把意图和证据组合为坐席可核对的答案。
4. 面试官视角 · 就业与面试　全对是否应上线协作？收益相同，多轮带来开销和新故障点，保留简单版。

- 代码与运行　`python -m reviews.workshop A06` 核对实验输出和 2 组断言。测试覆盖 `compare`、`counterexample`。
- 独立实践　[分离参考](../solutions/lesson-A06/work.py)验证如下任务。写 prefer(simple, team)，两参数是相同顺序的布尔成绩列表，协作严格多过题且不丢旧题时返回 True；长度不同报 ValueError。
- 文档完整性　入口含运行路径与可证伪的故障实验。把订单期望故意改成相反状态。程序仍然退出成功，passed 应为假。再检查越权时协作是否保留可公开政策。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
