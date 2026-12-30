# 27｜把普通查询函数接到 FastAPI · 参考

[题面](../../courses/05-backend/lesson-27/README.md) · [独立实现](work.py) · [回归样例](../../courses/05-backend/lesson-27/check.py)

装饰器只登记。格式正常但未找到时 404。仅捕获 ValidationError。统一响应减少存在性泄漏。

**故障定位**　加入 owner 字段，若没禁止额外键，错误输入可能悄悄被忽略。使用替身计数，断言 422 时零查询。

**面试与追问**　如何证明参数检查有效？看返回状态，再确认下游根本没被调用。

从仓库根运行 `python -m reviews.workshop 27` 仅检查参考解。
