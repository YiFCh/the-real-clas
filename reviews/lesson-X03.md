# X03｜从 PDF 和 Word 取出可追溯的条款

[讲义](../courses/04-rag/lesson-X03/README.md) · [实验](../courses/04-rag/lesson-X03/experiment.py) · [断言](../courses/04-rag/lesson-X03/check.py) · [项目模块](../workbench/extract.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　BytesIO 在内存模拟文件，seek(0) 把位置移回开头。enumerate 从指定值开始同时提供编号和元素。
2. 工程视角 · 技术正确性　空白页只模拟无文字层，未做 OCR。Word 这里只保留最近标题，复杂嵌套与跨页表格需人工校对。
3. 讲师视角 · 知识衔接　20 比较两种切分方式。
4. 面试官视角 · 就业与面试　为什么要存来源？索引编号可能改变，文件版本和页码才能支持人工复审。

- 代码与运行　`python -m reviews.workshop X03` 核对实验输出和 2 组断言。测试覆盖 `pages`、`columns`。
- 独立实践　[分离参考](../solutions/lesson-X03/work.py)验证如下任务。写 usable(rows)，只保留 PDF 中非待识别且非空的原始行。
- 文档完整性　入口含运行路径与可证伪的故障实验。第二页没有文字层，若直接入库将误认为没有限制。过滤前先标记待识别。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
