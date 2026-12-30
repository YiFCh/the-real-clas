# 13｜从工单草稿到第一把只读工具 · 参考

[题面](../../courses/03-agent-development/lesson-13/README.md) · [独立实现](work.py) · [回归样例](../../courses/03-agent-development/lesson-13/check.py)

单号只在店内唯一。南店返回已发货。复用 lookup，再经 public。新增字段时先限制数据范围。

**故障定位**　把字典改成只按订单号索引，再放入第二笔 A7。后面的店铺会覆盖前面的值。恢复联合键并验证两家结果。

**面试与追问**　能否告诉用户订单存在但不属于你？这会暴露存在性。内部保留错误类型，面向客户统一回应。

从仓库根运行 `python -m reviews.workshop 13` 仅检查参考解。
