# 21｜先手算余弦，再比较两种向量模型

用户问寄回邮费谁付，没有出现原词运费。比较词项统计和神经向量。

**先试写**　写 similarity(a,b)，空或零向量返回 0，长度不同抛 ValueError。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

zip 逐对取值，较短的列表用完就停，所以先验维数。sqrt 开平方。列表推导式 [r["text"] for r in rows] 等价于建空列表、逐条 append。

[打开实验](experiment.py)　`python courses/04-rag/lesson-21/experiment.py`

```text
3.0
[(1, 3), (2, 4)]
0.6
```

## 从业务要求推到程序

用 [1,0] 和 [3,4]，点积 3，两条长度 1 和 5，除后 0.6。零向量约定返回零。TfidfVectorizer 在文档上学习单字与双字的重要性，fit 不含问题，transform 把查询和段落映射到同一坐标。toarray 后转普通列表。可选 neural 用 SDK 请求本机 Qwen3-Embedding，第一项为问题。

[本课实现](../../../workbench/vectors.py)　`python -m workbench.vectors`

**故障实验**　把维数改成 1 和 2，应抛错。再试全新词，词表没见过的字可能得到零向量。

**交付边界**　TF-IDF 是稀疏词项基线，不能冒充神经嵌入。真实向量实测见阶段复核。

## 独立交付

1. 基础　为何不用长度比大小？
2. 模仿　把向量放大两倍。
3. 独立　写 similarity(a,b)，空或零向量返回 0，长度不同抛 ValueError。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　记录两种模型的第一名。

把第 3 题写入 `answers/21.py`，运行 `python -m reviews.workshop 21 answers/21.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-21/README.md) · [技术复核](../../../reviews/lesson-21.md)

22 保存来源并验证换版。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-04.md) · [下一课 22](../lesson-22/README.md)
