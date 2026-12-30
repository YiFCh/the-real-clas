# S06｜把改写与重排分开测

召回了正确段但排第二，与根本没召回需要不同修复。

**先试写**　写 improve(q,rows)，先 rewrite，再 rank，最后 rerank，交付编号列表。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

replace 替换精确短语并返回新文本。split 不传分隔符时按空白拆分。

[打开实验](experiment.py)　`python courses/04-rag/lesson-S06/experiment.py`

```text
A7 运费
['A7', '邮费']
```

## 从业务要求推到程序

固定候选分成同主题与其余两个列表，保留各自内部顺序。运行第一题 N2 应从第二移到首位。另一路只替换邮费再重新检索，可以补回空候选。A7 原样保留。

[本课实现](../../../workbench/rerank.py)　`python -m workbench.rerank`

**故障实验**　最后一题含否定词，简单主题规则会错误优先运费。记录此失败，不把规则当语义理解。

**交付边界**　错误的主题规则可能让本来正确的第一名退化。禁止改写订单、金额与时间，未覆盖的表达请求澄清。

## 独立交付

1. 基础　空列表能重排出答案吗？
2. 模仿　改写 B2 邮费。
3. 独立　写 improve(q,rows)，先 rewrite，再 rank，最后 rerank，交付编号列表。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　比较单项和组合收益。

把第 3 题写入 `answers/S06.py`，运行 `python -m reviews.workshop S06 answers/S06.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-S06/README.md) · [技术复核](../../../reviews/lesson-S06.md)

25 开始让业务记录能在程序重启后恢复。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-04.md)
