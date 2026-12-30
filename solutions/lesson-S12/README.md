# S12｜让业务回归阻止错误版本发布 · 参考

[题面](../../courses/07-delivery/lesson-S12/README.md) · [独立实现](work.py) · [回归样例](../../courses/07-delivery/lesson-S12/check.py)

正常 0，文本错误 1。先看业务错误再看流水线退出码。移除例外后应在否定句被修好前阻止发布。

**故障定位**　将错误版排在 Docker 构建之前，检查没有执行构建。撤掉注入再运行。回退按 [34 实操](../../../workbench/deploy.md) 切换上次验证的镜像。

**面试与追问**　为什么不只查通过总数？一次退步可能被另一项修复抵消，权限项必须逐条通过。

从仓库根运行 `python -m reviews.workshop S12` 仅检查参考解。
