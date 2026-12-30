# 15｜把授权、执行和配对回执连起来

关闭讲义和补全，从仓库根新建空文件 `answers/15.py`。只使用本课已学的语言和指定库，不导入教材、工作台与参考模块。

仓库根的 answers 与本课目录的 answers 分开存放。完成原来的自提柜台题后，再为售后团队实现 dispatch(item, actor, allowed, lookup, public)。本次上游已用 14 解出 item，例如 `{"id":"n7","field":"eta","code":"K2"}`。actor 为登录系统交来的身份对象。allowed 是本次会话允许查询的唯一单号或 None。禁改任何输入。

只允许 status 和 eta 两个字段。未授权（含缺少范围）、单号不完全相同或其他字段，内部状态均为“拒绝”，不执行 lookup。通过时只调用一次 lookup(actor, code, field)。第 13 课的 read 已由调用者绑定。工具返回包含 state 的字典，成功时有 value，可能有不能公开的其他字段。超时变成 `{"state":"故障"}`，其余异常继续上抛。

拒绝时构造 `{"state":"拒绝"}`。把实际得到或构造的字典原样且仅一次传给 public(result)，它返回顾客可见的文案。返回对象只含 state 和 receipt。state 取内部状态。receipt 必须恰为 `{"role":"tool","tool_call_id":"n7","content":"公开文案"}`，编号和文案随调用变化。拒绝与失败也须配对。

## 如何验收

先用自己的数据写出预期，保留一次失败与修复。运行 `python -m reviews.independent 15 answers/15.py`。解释一处中间值，说明哪条反例能推翻你的错误写法。通过自动检查只代表所测行为符合约定。

**改需求**　临时下线预计送达查询。保留原 lookup 函数，要求 eta 仍有拒绝回执但查询次数为零。再让调用方换成英文 public。 这是公开练习。试学时另换输入和规则，记录独写、查语法或求助的程度。

[返回讲义](README.md) · [环境](../../../workbench/README.md)
