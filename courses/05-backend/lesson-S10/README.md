# S10｜文档入队、查询进度与失败重跑

文件导入要耗时，HTTP 请求先拿任务编号。把重复投递和失败重跑分开处理。

**先试写**　写 retryable(state)，只有 queued、failed 可领取。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

rowcount 是本次数据库动作影响的行数。第二次插入相同主键返回零。将 str.strip 当成函数传入，调用时再交给它原文。

[打开实验](experiment.py)　`python courses/05-backend/lesson-S10/experiment.py`

```text
1
0
```

## 从业务要求推到程序

enqueue 以店铺和版本组成稳定编号，插入后检查内容一致性。worker 只认 queued 或 failed，条件更新成功才取得执行权。解析在事务外，文档与完成状态在同一事务中保存。运行脚本可见排队和完成。

[本课实现](../../../workbench/jobs.py)　`python -m workbench.jobs`

**故障实验**　令 parse 第一次返回空，观察 failed，修复解析器重试两次。articles 只能有一条。

**交付边界**　示例显式驱动 worker，未部署常驻队列。若领取后进程崩溃，生产需要租约到期、认领者校验和告警，不能直接重放所有 running。

## 独立交付

1. 基础　何时写 done？
2. 模仿　换新版本入队。
3. 独立　写 retryable(state)，只有 queued、failed 可领取。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　如何在进程退出后重新读取状态？

把第 3 题写入 `answers/S10.py`，运行 `python -m reviews.workshop S10 answers/S10.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-S10/README.md) · [技术复核](../../../reviews/lesson-S10.md)

A01 让两个客户端通过同一份工具协议查询。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md)
