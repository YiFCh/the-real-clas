# X03｜从 PDF 和 Word 取出可追溯的条款

同事上传带表格的政策，坐席需要回到原页。先生成两份内存测试文件，避免依赖私人文档。

**先试写**　写 usable(rows)，只保留 PDF 中非待识别且非空的原始行。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

BytesIO 在内存模拟文件，seek(0) 把位置移回开头。enumerate 从指定值开始同时提供编号和元素。

[打开实验](experiment.py)　`python courses/04-rag/lesson-X03/experiment.py`

```text
A7
[(1, 'N2')]
```

## 从业务要求推到程序

先看 fixtures 如何产生输入。Canvas 画一行文字，showPage 换页。PdfReader 提取页文本，空串用 or 回退到待识别。Document 的 paragraphs 给正文与段落样式，Heading 开头记录当前小标题。表格按行保留单元格。

[本课实现](../../../workbench/extract.py)　`python -m workbench.extract`

**故障实验**　第二页没有文字层，若直接入库将误认为没有限制。过滤前先标记待识别。

**交付边界**　空白页只模拟无文字层，未做 OCR。Word 这里只保留最近标题，复杂嵌套与跨页表格需人工校对。

## 独立交付

1. 基础　为什么页码从 1 开始？
2. 模仿　换 Word 标题。
3. 独立　写 usable(rows)，只保留 PDF 中非待识别且非空的原始行。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　如何标记合并单元格？

把第 3 题写入 `answers/X03.py`，运行 `python -m reviews.workshop X03 answers/X03.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-X03/README.md) · [技术复核](../../../reviews/lesson-X03.md)

20 比较两种切分方式。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-04.md) · [下一课 20](../lesson-20/README.md)
