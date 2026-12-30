# 35｜V5 用三十道题验证检索改动

[讲义](../courses/07-delivery/lesson-35/README.md) · [实验](../courses/07-delivery/lesson-35/experiment.py) · [断言](../courses/07-delivery/lesson-35/check.py) · [项目模块](../workbench/benchmark.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　Counter 按出现次数计数，读取不存在的项得到零。不能只数成功样本来设置分母。先通读[冻结题集](../../../workbench/gold.py)，把题数写在纸上。
2. 工程视角 · 技术正确性　这是固定意图规则和真实 LangGraph 的离线回归。模型调用为零，机器成本未计价。用过的题集不能再当盲测。真实模型能力另看 [18 的逐字段报告](../../../workbench/model.md)。
3. 讲师视角 · 知识衔接　S12 用确定性回归阻止错误发布。
4. 面试官视角 · 就业与面试　为什么全对字段不等于全链路安全？仍需独立测试授权、工具次数和写入副作用。

- 代码与运行　`python -m reviews.workshop 35` 核对实验输出和 2 组断言。测试覆盖 `business`、`denominator`。
- 独立实践　[分离参考](../solutions/lesson-35/work.py)验证如下任务。写 compare(before, after)，等长布尔列表返回 [新增通过数, 退步数]，不等长抛 ValueError。
- 文档完整性　入口含运行路径与可证伪的故障实验。“退货不问运费，只问几天”在分类时就被要求澄清，改写检索词也无效。定位第一处分歧，另开开发集处理否定范围，不准回填期望。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
