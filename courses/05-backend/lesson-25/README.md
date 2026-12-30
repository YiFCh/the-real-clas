# 25｜把每次查询写进可检索的时间线

客服要按人和起始时间查操作。整份文件每次都要扫描，还很难保证同一个人只登记一次。

**先试写**　写 actions(db,uid,since)，只返回事件名称列表。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

SQLite 的 ? 是值占位符。驱动单独绑定元组。fetchone 取一行，fetchall 取所有匹配行。

[打开实验](experiment.py)　`python courses/05-backend/lesson-25/experiment.py`

```text
(8,)
```

## 从业务要求推到程序

先区分用户与事件，id 是用户主键，uid 引用它。executemany 一次写多行。JOIN 通过相同编号关联，WHERE 限定本人和时间，ORDER BY 按时间排序。给 15 只返回第 20 秒的转人工。联合索引先按人再按时间。

[本课实现](../../../workbench/tables.py)　`python -m workbench.tables`

**故障实验**　去掉用户条件会混入同名坐席操作。添加另一条用户并验证。

**交付边界**　内存库关闭即丢弃。真实 SQLite 文件连接需开启外键与事务。索引额外占空间且增加写入成本。

## 独立交付

1. 基础　主键为什么不能重复？
2. 模仿　把 15 换成 10。
3. 独立　写 actions(db,uid,since)，只返回事件名称列表。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　查看 EXPLAIN QUERY PLAN 是否出现 timeline。

把第 3 题写入 `answers/25.py`，运行 `python -m reviews.workshop 25 answers/25.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-25/README.md) · [技术复核](../../../reviews/lesson-25.md)

26 并发确认时原子写入工单和审计。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 26](../lesson-26/README.md)
