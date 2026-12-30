# G01｜参考与复盘

[题面](../../courses/03-agent-development/lesson-G01/practice.md) · [独立实现](work.py) · [行为验收](../../courses/03-agent-development/lesson-G01/check.py) · [错误版本](mutations.py)

1. plan 只写 request，没有扣额度。用 B2 跑演示，身份仍是北店 lin，结果不可查询。演示的固定编号只够跟踪一次。
2. 看参考的 build。函数参数 lookup 属于构图者。run_read 由图在运行时调用，只接收 state，通过闭包取得 lookup。把工具做成可变全局变量，会让第二张图改变第一张图的权限范围。
3. 输入 K5、m9、2，plan 形成一次 status 建议，返回的字典只有 request。合并后 read 能同时看到初始值与建议。只要 id、name、args 中有一个不匹配就抛错。即使工具返回“不可查询”，尝试也已经发生，余额 1。ToolMessage 把 m9 带回给调用方。
4. 余额零时若日志里已经有一次读取，先追到第一次调用 lookup 的位置，把验证移到之前。超时重试会花第二个名额，不能在节点里不记账地重试。RuntimeError 等未知缺陷应让测试暴露出来。
5. 第 18 课的外部响应先校验角色、建议数和参数 JSON，再转换成带 id 的消息对象。正式联调还应让服务端分配执行范围、检查归属。成本变成每工具定价时，成本来自受信任配置，验证和扣费都用同一个值。

**面试追问**　为什么还能用普通函数？单次固定查询靠函数即可完成。多分支需要恢复时，图的事件可以解释中间更新，但图不会保证恰好执行一次，跨进程扣费需幂等记录和事务。若图被重新调用，两次 invoke 会实际查两次。

从根目录执行 `python -m reviews.workshop G01`。原 show 包装只作为[旧演示](legacy.py)保留。
