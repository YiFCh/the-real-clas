# 34｜V4 容器启动、持久化和回退 · 参考

[题面](../../courses/07-delivery/lesson-34/README.md) · [独立实现](work.py) · [回归样例](../../courses/07-delivery/lesson-34/check.py)

宿主 18087 到容器 8000。模仿运行模块只写临时目录。删除 DESK_PATH 应在启动前失败。

**故障定位**　故意换一个 Compose 项目名，空卷里找不到旧草稿。还原原项目名和密钥后重试。不能以健康检查通过代替业务复测。

**面试与追问**　容器删了为何记录还在？卷与容器生命周期独立。删卷或换项目名会改变结果。

从仓库根运行 `python -m reviews.workshop 34` 仅检查参考解。
