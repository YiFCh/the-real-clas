# 17｜把人工确认绑定到具体动作 · 参考

[题面](../../courses/03-agent-development/lesson-17/README.md) · [独立实现](legacy.py) · [回归样例](../../courses/03-agent-development/lesson-17/regression.py)

保存原件用于核对。换人后即使同单仍拒绝。当前时间必须严格小于过期值。取消动作不在清单内。

**故障定位**　仅修改 submitted 的单号。若两边指向同一个可变字典就无法发现修改。保持服务端快照独立。

**面试与追问**　为什么恢复后还查身份？等待期间可能撤权。前端按钮不能充当服务端证据。

从仓库根运行 `python -m reviews.workshop 17` 检查教师演示与独立参考。

## V2

[题面](../../courses/03-agent-development/lesson-17/practice.md) · [参考程序](work.py) · [行为检查](../../courses/03-agent-development/lesson-17/check.py)

固定结构下，先比字典相等排除缺键和多键，再针对两处数值字段补类型判断。外界无法用同值浮点或布尔蒙混过关。授权回查留在最后，失败时没有写动作。

**面试追问**　检查完恰好发生撤权怎么办？将授权、版本条件和真正写入放进同一个事务。读取与写入分开的函数只适合教学或预检，不能单独保证一致。

`python -m reviews.workshop 17` 单独核对教师材料。
