# 22｜先筛权限再排相似度

去年政策不能回答今天的问题。把每次发布做成可重建的快照。

**先试写**　写 candidates(shop,day,q)，返回 search 结果中的编号列表。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

dict(d,rev=2) 复制外层再替换字段。values() 只遍历字典值。

[打开实验](experiment.py)　`python courses/04-rag/lesson-22/experiment.py`

```text
1
{'rev': 2}
```

## 从业务要求推到程序

用 id 建反查表，拒绝同键覆盖。快照先按店和日期缩小范围，同主题有且只有一个版本才参与排序。尝试 N1 的失效日，N2 应取代 N1。

[本课实现](../../../workbench/index.py)　`python -m workbench.index`

**故障实验**　复制 N2 为 N4 并保持有效期相同。两份都要隔离，不能挑分数高的。

**交付边界**　单主题只允许一份有效政策是本课数据约定。实际索引应另存版本与切片，切换整批快照。

## 独立交付

1. 基础　为何先筛后排？
2. 模仿　查南店。
3. 独立　写 candidates(shop,day,q)，返回 search 结果中的编号列表。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　测试过期编号直搜。

把第 3 题写入 `answers/22.py`，运行 `python -m reviews.workshop 22 answers/22.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-22/README.md) · [技术复核](../../../reviews/lesson-22.md)

23 只让可验证的原句出现在结果中。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-04.md) · [下一课 23](../lesson-23/README.md)
