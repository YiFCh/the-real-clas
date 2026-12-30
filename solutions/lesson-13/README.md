# 13｜从工单草稿到第一把只读工具 · 参考

[题面](../../courses/03-agent-development/lesson-13/README.md) · [独立实现](legacy.py) · [回归样例](../../courses/03-agent-development/lesson-13/regression.py)

单号只在店内唯一。南店返回已发货。复用 lookup，再经 public。新增字段时先限制数据范围。

**故障定位**　把字典改成只按订单号索引，再放入第二笔 A7。后面的店铺会覆盖前面的值。恢复联合键并验证两家结果。

**面试与追问**　能否告诉用户订单存在但不属于你？这会暴露存在性。内部保留错误类型，面向客户统一回应。

从仓库根运行 `python -m reviews.workshop 13` 检查教师演示与独立参考。

## V2

[题面](../../courses/03-agent-development/lesson-13/practice.md) · [参考程序](work.py) · [行为检查](../../courses/03-agent-development/lesson-13/check.py)

active 在读业务数据之前检查。店铺和单号决定查哪条记录，owner 判断谁能看。先限定可公开的字段，再把结果压缩成状态和值。查不到与查到但不属于当前人对外同文。

**面试追问**　为什么保留内部原因？运维要区分接入故障和授权策略。但业务响应不应成为枚举订单的入口，日志也要控制可见范围。

`python -m reviews.workshop 13` 单独核对教师材料。
