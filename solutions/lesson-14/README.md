# 14｜给模型两种选择，逐层读回工具请求 · 参考

[题面](../../courses/03-agent-development/lesson-14/README.md) · [独立实现](legacy.py) · [回归样例](../../courses/03-agent-development/lesson-14/regression.py)

编号标识模型请求，订单号标识业务资源。改工具时只变名称。先 read，检查名称和编号，末尾再记录 seen。业务动作仍可能相同。

**故障定位**　把 tool_calls 改成空列表或两项。此路由每轮只处理一个建议，数量错误在访问下标前停止。

**面试与追问**　为什么 SDK 解析成功还需审查？消息模型不能决定店铺权限。追问缺参时怎么办，先澄清，不能发起查询。

从仓库根运行 `python -m reviews.workshop 14` 检查教师演示与独立参考。

## V2

[题面](../../courses/03-agent-development/lesson-14/practice.md) · [参考程序](work.py) · [行为检查](../../courses/03-agent-development/lesson-14/check.py)

先认消息外壳和会话编号，接着把允许的工具映射到字段，最后检查内嵌 JSON。used 由外层更新，避免在校验失败时把编号耗掉。重复键必须在字典形成之前阻断。

**面试追问**　限制了工具名还需要防什么？授权应在真实读取点完成。解析通过的单号可能属于另一账号，调用编号也无法替代订单归属验证。

`python -m reviews.workshop 14` 单独核对教师材料。
