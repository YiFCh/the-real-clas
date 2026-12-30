# 客服工作台｜从一条消息到工单草稿

客服收到“A7 发货了吗？请回电”。坐席需要订单号、诉求和是否回电。程序提取候选字段，人工核对后才能进入下一环节。本阶段不发货、不查真实订单、不向客户发送消息。用自编样本做可重复的验收。

## 先看一次结果

已经会写基本程序，直接跳过 01–04。用下面的命令先看 09 的响应结构，只需要 Python 标准库。第二行中的 -m 从当前目录按模块名运行程序。

```powershell
cd courses/02-model-api
python -m support.gateway
```

应该先看到“离线模拟”和含 text、model、usage 的字典。先猜测哪些字段缺失时不能继续。再读 [09](lesson-09/README.md)，改一条手写的模型响应。下文已在项目目录时不必再次 cd。想先跑完整草稿，在装好 07 依赖后用 `python -m support.desk`。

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


|你要解决的问题|先做哪项|
|---|---|
|没独立读过文件或排查过坏行|[05 错误与测试](lesson-05/README.md) → [06 JSON、模块与 Git](lesson-06/README.md)|
|多轮消息串到另一位客户|[X01 对象引用与隔离](lesson-X01/README.md)|
|第一次接模型|[07 依赖和密钥](lesson-07/README.md) → [08 真正发出本机 HTTP 请求](lesson-08/README.md) → [09 一次模型 API](lesson-09/README.md)|
|同一问题提取结果不同|[X02 生成和采样](lesson-X02/README.md) → [10 提示与上下文](lesson-10/README.md)|
|模型交出非法字段或服务失败|[11 手写和 Pydantic 校验](lesson-11/README.md) → [12 重试、日志与分流](lesson-12/README.md)|
|两路查询要一起等待|[S01 异步](lesson-S01/README.md) → [S02 限制与取消](lesson-S02/README.md)|
|自己接手一次业务变更|[阶段任务与本地重放](assessment.md) · [复核记录](../../reviews/stage-02.md)|

## 两条运行路径

1. **离线**　`python -m support.replay_cases` 将 [七个合成样本](cases.json) 送入消息构造和分流，使用预先写好的答案。`python -m support.desk` 再经过调用预算与尝试记录。两个入口均不收费。不要把样本标签当作真实模型表现。
2. **联网**　[09 的配置步骤](lesson-09/README.md)只在已确认账号和费用时使用。09 验证一次文本往返。12 的 `python -m support.desk --live` 传入受约束提示，要求结构化输出，固定测试 A7 一次，草稿须人工复核。不要向真实供应商提交客户信息。

## 第一次自己动手

用 5 分钟写 `answers/09.py`。收到 `{"choices":[{"finish_reason":"stop","message":{"role":"assistant","content":" A7 "}}]}`，实现 first_text(data) 返回 A7。若拿不到正常第一条文本则返回 None。再换成空列表、空白内容和截断回复，运行 `python check.py 09 answers/09.py`。会写就跳过取值练习，卡在哪一层才看那段讲义。这个短任务不阻塞后续研发。

每课作答独立，既可复用 support 公开函数，也可以自己重新实现。动作变式不要修改课程原始输入，单文件脚本复制到 answers。依赖同目录文件的程序按课内说明成组复制。改 support 模块时在个人练习分支操作，保留可还原的基线。
