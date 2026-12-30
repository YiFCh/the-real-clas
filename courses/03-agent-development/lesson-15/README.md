# 第 15 课｜模型说要查订单，谁真正执行？

**独写入口**　[把授权、执行和配对回执连起来](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

> **01–04 已会直接跳过。** 用 15 分钟试改一个工具名。 只做下面的小实验和一次改动即可。完整单元约 6 小时，可分三次完成。所有订单均为虚构数据。默认离线，零依赖、零费用。

客服收到一句“A7 发货了吗？”屏幕已经显示 `query_order`。现在能告诉客户“未发货”吗？如果订单系统根本没被调用，这句话就没有查询依据。本节我们亲手找到执行查询的那一行，再让程序留下可以核对的证据。

## 第一次准备

在 Windows 11 的 IDEA 打开含 courses 和 docs 的仓库根目录。没有本地仓库时可从 GitHub 的 Code → Download ZIP 下载并解压。打开底部 Terminal，新开一个 PowerShell 窗口，依次运行前两行。第一次才需要第三行建目录，已有 answers 就保留。

```powershell
python --version
cd courses/03-agent-development/lesson-15
mkdir answers
```

推荐 Python 3.14，亦在 3.12 验证过离线代码。找不到 python 时试 `py -3.14 --version`，其余命令同样以 `py -3.14` 替换 python。两者都没有时从 [Python 官网](https://www.python.org/downloads/windows/) 安装 Python 3.14，重开终端。出现找不到文件先运行 `dir`，应能看见 examples、practice 和 tests。Windows 中文显示异常试 `python -X utf8 examples/step02.py`。IDEA 不需要先配插件。

## 先动手，不用读完所有文件

1. 从本课目录做[微实验 A](syntax.md)和[进门小测](00-before.md)，再打开 [step02.py](examples/step02.py)。先别运行。找出哪些地方只是写出了工具名，哪一行真正调用了它。预测“收到建议”和“进入查询函数”谁先打印。
2. 在本课目录运行下面三行。若已有作答请给副本换个名字。只在副本里把建议字典的工具名改成 cancel_order，保留函数定义。保存后再跑最后一句。
3. 记录哪一行消失、为什么。**试学先到这里就可以**，把预测、两次输出和最早卡住的一行发回聊天。

```powershell
python examples/step02.py
Copy-Item examples/step02.py answers/try02.py
python answers/try02.py
```

<details>
<summary>预测后展开，核对原版的三行输出</summary>

```text
收到建议 query_order
进入查询函数 A7
查询结果 未发货
```

第一行来自调用前；第二行在函数体内，说明已经进入查询；第三行打印拿到的返回值。进入函数后也可能报错，所以看到第二行还不能断言成功。

</details>

## 完整路线

|学习段|材料与任务|建议用时|
|---|---|---|
|第一段|[补课与自测](00-before.md) → [从直接调用到读取参数](01-walkthrough.md) · 预测、运行、改订单号|75 分钟|
|第二段|[分发、校验与回传](02-dispatch.md) → [两次排错和拒绝实验](03-debugging.md) · [两种模型失败](evaluation.md) · 手画调用顺序并评估|105 分钟|
|第三段|[五层练习](04-exercises.md) → [面试与验收](05-checklist.md) · 脱离示例、独立测试、回讲|180 分钟|

[可选真实接口实验](06-live.md) 需要另行确认模型权限、网络和预算。第 1–5 步没有调用大模型；第 5 步只构造下一次请求所需的数据。真实接口未完成在线验收。

## 过关时你应能做到

- 给出一条没见过的工具请求，逐层取出工具名、参数和调用编号，写出解码前后的数据类型。
- 从空白文件接入两个只读函数。缺字段、额外字段、未知工具和越权订单均不得进入工具函数。
- 在不改变原请求的前提下构造对应结果，能解释同一订单为什么会有两个不同的调用编号。
- 用报错和打印定位故障，再用新数据证明修复有效。最终能分开记录工具选择和回答一致性，指出这个单次演示离完整智能体还缺什么。

[课程总览](../../../docs/curriculum.md) · [研发与验证记录](../../../reviews/lesson-15.md)

## 接回工作台

独立审查反馈为旧版 91 分，继续补齐同名键漏洞。跑完 05a–e 后从仓库根运行 `python courses/03-agent-development/lesson-15/bridge.py`。先看 [bridge](bridge.py)。object_pairs_hook 接收尚未合成字典的键值对列表。for 后两个名字依次接住每对里的键和值，先显示 x 1、再显示 x 2。返回的空字典是本次解码结果。list(字典) 得到键列表。

[项目版分发器](../../../workbench/dispatch.py)复用 14 的 read。unique 保留首个键，再遇到相同键立刻拒绝。先检查容器为字典，之后才比较唯一键。parse_call 只产出已验证的请求。16 检查授权范围和预算后才调用 execute，后者复用 13 对店铺和身份的检查，再生成工具回执。用两个 order_id 都为 A7 的文本也应拒绝。

## V2 · 不用固定两行表也能证明执行顺序

14 保证编号和参数结构可用，13 负责真实归属和输出字段。这里用可替换的函数把两端接起来。16 再限制重复执行与总次数。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　把函数名传进去时查询发生了吗

`python courses/03-agent-development/lesson-15/independent/steps.py dependency`

use 的 fn 接住 get 函数本身。直到 fn(code) 才把 K5 传进去，返回的待打包经两次 return 到最外层。改成传 get('K5') 会抢先查询，之后拿到的是无法调用的文本。

```text
[]
待打包 ['K5']
```

### 2　权限在查询前还是查询后判断

`python courses/03-agent-development/lesson-15/independent/steps.py scope`

chosen 来自服务端会话，code 来自解码器。先处理没有范围，再做完整相等判断。K 是 K5 的前缀，不拥有查看 K5 的权限。

```text
拒绝 0
拒绝 0
已调用 1
```

### 3　为什么不能把整个结果发送给模型

`python courses/03-agent-development/lesson-15/independent/steps.py receipt`

服务内部要按故障统计，顾客只需要下一步。回执新建且只放公开字段，m4 来自请求编号。请再试把 debug 放入新字典，观察哪一项泄露。

```text
故障 {'tool_call_id': 'm4', 'content': '稍后再试'}
```

本节命令先回到仓库根。如果正处在 lesson-15 目录，可运行 `cd ../../..`。项目的实际数据库读取见 [Store](../../../projects/desk/store.py)，学习这一课只需理解函数边界。

[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-15/README.md#v2)
