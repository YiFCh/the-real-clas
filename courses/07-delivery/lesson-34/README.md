# 34｜V4 容器启动、持久化和回退

交给另一位同学后，数据库不能随进程一起消失。先验证工厂函数，再把同一入口放进容器。

**先试写**　写 deployable(path)，仅接受 /data 下一级以 .db 结尾且文件主名非空的规范 Linux 绝对路径，拒绝 .. 和重复斜杠。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

PurePosixPath 只解析 Linux 路径，Windows 上也能看分解结果。项目换用 Path 操作本机文件系统。容器中的 /data 是挂载点，和源码目录分开。

[打开实验](experiment.py)　`python courses/07-delivery/lesson-34/experiment.py`

```text
True /data desk.db
```

## 从业务要求推到程序

先看 [Dockerfile](../../../Dockerfile)。FROM 选择解释器，COPY 仅装入固定清单和模块，RUN 安装依赖，USER 降权，CMD 启动一个 uvicorn 进程。--factory 调用 application，先核对配置，初始化幂等建表，再开放健康端点。按[交付实操](../../../workbench/deploy.md)分别请求、重建、回退。

[本课实现](../../../workbench/launch.py)　`python -m workbench.launch`

**故障实验**　故意换一个 Compose 项目名，空卷里找不到旧草稿。还原原项目名和密钥后重试。不能以健康检查通过代替业务复测。

**交付边界**　只监听宿主机回环端口，教学 SQLite 单实例。回退要先核实表结构兼容，变更前保存两库一致快照。

## 独立交付

1. 基础　指出端口方向
2. 模仿　在临时目录验证工厂
3. 独立　写 deployable(path)，仅接受 /data 下一级以 .db 结尾且文件主名非空的规范 Linux 绝对路径，拒绝 .. 和重复斜杠。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　模拟遗漏配置

把第 3 题写入 `answers/34.py`，运行 `python -m reviews.workshop 34 answers/34.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-34/README.md) · [技术复核](../../../reviews/lesson-34.md)

S11 比较请求在不同节点停留的时间。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-07.md) · [下一课 S11](../lesson-S11/README.md)
