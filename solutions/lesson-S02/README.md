# S02｜做完后核对

**基础**　三条，每条都有自己的名额。

**模仿**　共用一把 gate 时峰值为 1。

**独立**　把 wait_for 放到 async with 内，只捕获 TimeoutError。

**排错**　return 结束后其余语句不执行。手工释放放在 finally。

**拓展**　先让一笔持有，再取消排队者。持有者未退出前 locked 仍应为真，退出后应能重新取得。

**面试与追问**　为什么不能只看总时长？快慢受机器影响，峰值与取消后再次进入才是直接证据。追问多进程限制，需要共享配额或网关。

[独立题实现](work.py) · [回到题面](../../courses/02-model-api/lesson-S02/README.md)　项目目录运行 `python check.py S02` 可验证参考解。

## V2

[题面](../../courses/02-model-api/lesson-S02/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/02-model-api/lesson-S02/independent/check.py)

所有 one 共享外层的 shared，同一个编号出现两次也要调用两次。先获取名额再创建并等待 fetch。超时后退出上下文，下一项仍有自己的完整限时。取消时由 gather 传给子任务，不把取消翻译成成功。

**面试追问**　控制同时运行数就能装下无限队列吗？不能，gather 仍会为长列表准备许多待执行对象。长批次应考虑分批或有界队列。多个进程各自限流也不能代表全局上限。

`python -m reviews.independent S02` 单独核对教师材料。
