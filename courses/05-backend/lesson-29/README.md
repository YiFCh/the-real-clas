# 29｜用失败的测试固定接口契约

页面正确返回拒绝提示，背后是否已经访问数据？既核对响应也核对副作用。

**先试写**　写 expected_reads(status)，对本课的 422 返回 0，200 与 404 返回 1，其余抛 ValueError。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

Mock 是替身，return_value 控制返回，call_count 记录次数。wraps 在计数同时运行真实函数。

[打开实验](experiment.py)　`python courses/05-backend/lesson-29/experiment.py`

```text
7
1
```

## 从业务要求推到程序

pytest 按参数名找到 fixture，每个例子获得新替身。parametrize 将一张输入表展开成三次执行。先写非法类型行，要求 422 且读取次数 0，再加两条业务数据。脚本的 __file__ 是文件路径，SystemExit 把测试退出状态交给终端。

[本课实现](../../../workbench/test_contract.py)　`python -m workbench.test_contract`

**故障实验**　把 B2 的预期故意写成 200，观察失败行中的实际值 404，再还原。不要因为一次失败就修改访问控制。

**交付边界**　这里测了真实路由和读函数。数据库事务需另外跑 pg_check，模型网络也不在这张表里。

## 独立交付

1. 基础　每次为什么要新建替身？
2. 模仿　增加未知编号。
3. 独立　写 expected_reads(status)，对本课的 422 返回 0，200 与 404 返回 1，其余抛 ValueError。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　写一个仅测 lookup 的单元测试。

把第 3 题写入 `answers/29.py`，运行 `python -m reviews.workshop 29 answers/29.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-29/README.md) · [技术复核](../../../reviews/lesson-29.md)

30 组合查单、政策与人工确认，端到端检查一次。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 30](../lesson-30/README.md)
