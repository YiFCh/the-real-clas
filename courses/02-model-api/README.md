# 客服工作台｜从一条消息到工单草稿

客服收到“A7 发货了吗？请回电”。坐席需要订单号、诉求和是否回电。程序提取候选字段，人工核对后才能进入下一环节。本阶段不发货、不查真实订单、不向客户发送消息。用自编样本做可重复的验收。

## 本机运行

1. Windows 11 用 IDEA 打开仓库，底部新建 PowerShell 终端，执行 `cd courses/02-model-api`。本阶段所有命令都在这里执行，包含课号的目录名区分大小写。先用 `python --version` 检查 3.12 或 3.14。命令找不到时试 `py -3.14`，或参看[环境排错](../01-python-foundations/README.md)。
2. 07 之前只需标准库，07 教你建立隔离环境。若想一次备齐，请运行下方命令。安装依赖要访问软件源。Windows 不必更改脚本执行策略，后文的 python 可直接替换为 `.venv\Scripts\python.exe`。IDEA 可选该文件作为解释器。
3. 第一次运行 `mkdir answers`。在里面建 UTF-8 文件，修改副本。教学文件包含固定输入，先预测，再按课内命令运行。`python -m support.xxx` 从当前目录找到 support 文件夹，运行其中的 xxx.py。各文件底部演示提供输入。不要进 support 子目录直接启动。
4. 每课第三题是独立任务。先做后看参考，`python check.py 课号 answers/课号.py` 只加载自己信任的作答。省略作答路径会检查课程参考，不能作为你的成绩。check.py、test_unit.py 和 checks.json 是教师工具，初学无需阅读。

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Linux 或 macOS 将解释器路径换成 `.venv/bin/python`。依赖固定在 [requirements.txt](requirements.txt)。从仓库根复跑全部验收时可用 `courses/02-model-api/.venv/Scripts/python.exe reviews/verify.py`。

## 按需练习

已会 01–04 直接进入模型项目。只在具体任务不确定时做桥接题。新知识先做独立实验，卡住时只追踪第一处不符合预期的值。真实调用默认关闭，不要把真实客户消息、密钥或输出日志提交到仓库。
