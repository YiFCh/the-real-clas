# S03｜用条件边重放手写循环

用同一份建议序列比较手写版和图版。先明确哪些输入根本不能进执行节点。

**先试写**　实现 run(s,queue)，调用图返回完整 session 字典，不改变输入。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

分支函数只返回一个路由名，映射再把它变成下一节点。回忆 X01 的深拷贝，防止改到上一轮状态。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-S03/experiment.py`

```text
run
end
```

## 从业务要求推到程序

START 和每轮执行后都调用 choose。先看是否终止，再看余额，再看队列。每次 advance 只取第一项并把剩余切片交回图。step 复用 16 的校验与拒绝。收尾不能用结束覆盖需澄清等已有原因。两次同请求最终 trace 为 query_order、重复。

[本课实现](../../../workbench/router.py)　`python -m workbench.router`

**故障实验**　将 START 改为固定执行，空队列会访问不存在的第零项。恢复条件边。

**交付边界**　图步数上限只防流程失控，工具预算仍由 step 检查。

## 独立交付

1. 基础　谁决定下一节点？
2. 模仿　改成空队列。
3. 独立　实现 run(s,queue)，调用图返回完整 session 字典，不改变输入。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　把未知工具和缺单号分别放进回放。

把第 3 题写入 `answers/S03.py`，运行 `python -m reviews.workshop S03 answers/S03.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-S03/README.md) · [技术复核](../../../reviews/lesson-S03.md)

G02 分开两个只读分支，练习合并。
