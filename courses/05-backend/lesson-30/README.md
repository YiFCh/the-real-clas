# 30｜查单、核对政策，再由人确认工单

同一名坐席需要查看订单、政策，再决定要不要转人工。把已验证的四段路径组合起来。

**先试写**　写 accepted(data)，仅在 Approval 结构合法且 yes 是布尔真时返回 True。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

uuid4 创建随机标识，hex 返回 32 位文本。closing 保证退出后调用 close，事务仍要明确提交。先读 [调用脚本](../../../workbench/api_demo.py) 看客户实际操作顺序。

[打开实验](experiment.py)　`python courses/05-backend/lesson-30/experiment.py`

```text
32
(1,)
```

## 从业务要求推到程序

第一轮只读 order 和 policy，后者先取本店有效版本，再检索并核对引用。第二轮读 make_app 的 draft，订单先验权，再生成不可由用户指定的草稿编号。第三轮只读 confirm，明确同意后按本人和店铺找原草稿，检查过期，重新查单，再用 26 的唯一键写入。看见 201 只有草稿，只有 created 为真才新增工单。

[本课实现](../../../workbench/api.py)　`python -m workbench.api`

**故障实验**　让 mei 使用 lin 的草稿编号，必须 404。还原 lin 重复确认，第二次 created 为假。检查真实文件并重建 app 再试。

**交付边界**　固定教学政策日期和合成订单用于复测，草稿按真实时钟五分钟失效。SQLite 演示不等于高并发生产部署。

## 独立交付

1. 基础　为什么提交不带订单号？
2. 模仿　把 yes 改为 False。
3. 独立　写 accepted(data)，仅在 Approval 结构合法且 yes 是布尔真时返回 True。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　换同店另一个用户重放。

把第 3 题写入 `answers/30.py`，运行 `python -m reviews.workshop 30 answers/30.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-30/README.md) · [技术复核](../../../reviews/lesson-30.md)

S08 让坐席在长任务期间看到分段进度。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 S08](../lesson-S08/README.md)
