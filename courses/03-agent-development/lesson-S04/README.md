# S04｜跨进程恢复审批，重放也只登记一次

坐席明天才能确认，不能让程序睡一夜。用 SQLite 保存图检查点，重新创建图后再恢复。

**先试写**　实现 allowed(draft, actor, active, now)，明确确认时复用 17 的授权逻辑。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

connect 打开数据库，:memory: 只在本进程有效。execute 执行表定义或写入。primary key 保证编号唯一，? 绑定单元素元组，重复插入被忽略。commit 保存，fetchone 取一行。25 再展开 SQL。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-S04/experiment.py`

```text
1
```

## 从业务要求推到程序

thread_id 由服务端给每次审批分配唯一值。第一次触发 interrupt 返回待审快照，进程可退出。用相同文件与编号重建图，Command(resume=True) 使节点从头再跑，interrupt 此时返回确认值。恢复只接受布尔值，订单始终从快照读。身份、当前时间和权限取新调用，授权通过才写入。with 数据库块正常结束提交。

[本课实现](../../../workbench/pause.py)　`python -m workbench.pause`

**故障实验**　测两条独立会话，暂停后只恢复其中一条。另一次先撤权再确认，结果应拒绝。

**交付边界**　此处是可信内部驱动，thread_id 不能直接当访问令牌。业务回执和图快照分别落盘，使用唯一键防重。

## 独立交付

1. 基础　为什么不能在 interrupt 前发通知？
2. 模仿　把 active 改为 False。
3. 独立　实现 allowed(draft, actor, active, now)，明确确认时复用 17 的授权逻辑。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　恢复已完成线程时该返回什么？

把第 3 题写入 `answers/S04.py`，运行 `python -m reviews.workshop S04 answers/S04.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-S04/README.md) · [技术复核](../../../reviews/lesson-S04.md)

19 开始查退货政策，先找有效且可见的证据。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md)
