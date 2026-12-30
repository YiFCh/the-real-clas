# 34｜V4 容器启动、持久化和回退

[讲义](../courses/07-delivery/lesson-34/README.md) · [实验](../courses/07-delivery/lesson-34/experiment.py) · [断言](../courses/07-delivery/lesson-34/check.py) · [项目模块](../workbench/launch.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　PurePosixPath 只解析 Linux 路径，Windows 上也能看分解结果。项目换用 Path 操作本机文件系统。容器中的 /data 是挂载点，和源码目录分开。
2. 工程视角 · 技术正确性　只监听宿主机回环端口，教学 SQLite 单实例。回退要先核实表结构兼容，变更前保存两库一致快照。
3. 讲师视角 · 知识衔接　S11 比较请求在不同节点停留的时间。
4. 面试官视角 · 就业与面试　容器删了为何记录还在？卷与容器生命周期独立。删卷或换项目名会改变结果。

- 代码与运行　`python -m reviews.workshop 34` 核对实验输出和 2 组断言。测试覆盖 `config`、`health`。
- 独立实践　[分离参考](../solutions/lesson-34/work.py)验证如下任务。写 deployable(path)，仅接受 /data 下一级以 .db 结尾且文件主名非空的规范 Linux 绝对路径，拒绝 .. 和重复斜杠。
- 文档完整性　入口含运行路径与可证伪的故障实验。故意换一个 Compose 项目名，空卷里找不到旧草稿。还原原项目名和密钥后重试。不能以健康检查通过代替业务复测。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
