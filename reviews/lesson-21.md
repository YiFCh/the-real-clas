# 21｜先手算余弦，再比较两种向量模型

[讲义](../courses/04-rag/lesson-21/README.md) · [实验](../courses/04-rag/lesson-21/experiment.py) · [断言](../courses/04-rag/lesson-21/check.py) · [项目模块](../workbench/vectors.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　zip 逐对取值，较短的列表用完就停，所以先验维数。sqrt 开平方。列表推导式 [r["text"] for r in rows] 等价于建空列表、逐条 append。
2. 工程视角 · 技术正确性　TF-IDF 是稀疏词项基线，不能冒充神经嵌入。真实向量实测见阶段复核。
3. 讲师视角 · 知识衔接　22 保存来源并验证换版。
4. 面试官视角 · 就业与面试　相似度高就能答吗？仍要检查范围、版本、问题和条款是否相符。

- 代码与运行　`python -m reviews.workshop 21` 核对实验输出和 2 组断言。测试覆盖 `geometry`、`words`。
- 独立实践　[分离参考](../solutions/lesson-21/work.py)验证如下任务。写 similarity(a,b)，空或零向量返回 0，长度不同抛 ValueError。
- 文档完整性　入口含运行路径与可证伪的故障实验。把维数改成 1 和 2，应抛错。再试全新词，词表没见过的字可能得到零向量。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
