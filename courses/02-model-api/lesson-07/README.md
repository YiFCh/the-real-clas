# 07｜让没有密钥的同事也能跑项目

**独写入口**　[验证配置后再创建模型客户端](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

客服工作台有两种环境。演示使用固定样本，联网必须显式开启并提供凭据。交付标准是换一台电脑能装出相同依赖，缺配置时在发请求之前停止。

**进场短任务**　用实际命令确认当前 python 是否属于独立环境。能在缺配置时给出明确错误且不输出密钥，就直接改独立题。模块导入可查 [06](../lesson-06/README.md)。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 先确定正在用哪个 Python

项目依赖是额外安装的软件包。虚拟环境用独立目录保存它们，避免项目间版本冲突。在本项目目录执行 `python -m venv .venv`，再执行 `.venv\Scripts\python.exe -m pip install -r requirements.txt`。-m 让这份解释器运行指定模块，pip 负责安装，-r 读取固定清单。下文 python 都用[运行指南](../README.md)的虚拟环境解释器。sys.prefix 是当前安装位置，base_prefix 是基础解释器位置。若下面得到 False，先检查解释器路径。

[lesson-07/env.py](../lesson-07/env.py)　`python lesson-07/env.py`

```text
True
```

### 从普通字典过渡到环境变量

get 有键取值，缺键取第二个参数。strip 去两端空白。os.environ 让程序读取进程环境。这里只显示类型判断。环境变量由启动程序的终端传给子进程，.env 文件不会被自动加载。不要把完整环境打印到日志。

[lesson-07/config.py](../lesson-07/config.py)　`python lesson-07/config.py`

```text
red
small
True
True
False
```

空文本在条件里为假，not 取反后为真。非空文本正好相反。

### 先让失败路径可控

凭据来源只有联网入口传来的 os.environ。为能测试，settings 只接收调用方给的映射。空串作条件时为假，not key 成立就抛错。演示用空字典先走失败，再传合成值只显示模型名。别 print(demo)。

[support/settings.py](../support/settings.py)　`python -m support.settings`

```text
缺少接口凭据
qwen-plus-latest
```

## 交给坐席之前

在 PowerShell 用 `.venv\Scripts\python.exe -m pip check` 检查依赖冲突。再运行 `.venv\Scripts\python.exe -m pip show pydantic`，版本应为 2.13.4。模型别名可能随服务更新，固定 Python 包版本不能固定模型行为。真实凭据只在个人机器临时设置，方式见 09。

## 合上示例做五个任务

**基础**　虚拟环境会自动提供模型账号吗？

**模仿**　用模型名空白的字典触发错误。

**独立**　实现 pick(env)，输入字符串字典，从 MODEL 取去掉两端空白的模型名。没这个键返回 offline，显式空白抛 ValueError。返回值与异常均不得带 KEY。

**排错**　解释为什么换终端后配置消失。

**拓展**　给同事写两条命令，确认解释器和安装版本一致。

**验收**　第三题写到 `answers/07.py`，运行 `python check.py 07 answers/07.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-07/README.md) · [本课审查](../../../reviews/lesson-07.md)

08 把一条消息编码成 HTTP 请求，再把服务响应拆回数据。

## V2 · 把启动模式和连接副作用拆开

06 已把统计函数当参数传入，这里同样由外层提供创建客户端的函数。08 只关心已经交到手里的连接。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　缺失与显式空白能否相同

`python courses/02-model-api/lesson-07/independent/steps.py default`

get 的默认值只对没有键生效。中间那份字典明确给出空白，清理后不能擅自换成另一个目标。

```text
False [offline]
True []
False [demo]
```

### 2　只在需要时创建对象

`python courses/02-model-api/lesson-07/independent/steps.py construct`

工厂函数就是按参数创建对象的函数。第一次调用提前返回，未打印创建。第二次才向 make 交付名称。外层调用者拿到构造结果，不必知道对象如何生成。

```text
None
创建 校验机
{'name': '校验机'}
```

### 3　定位字段，不回显内容

`python courses/02-model-api/lesson-07/independent/steps.py redact`

先判断类型，确认支持 strip 再调用。消息只标出哪个字段错，不能拼入完整配置。不要把 Python 转整数时报错的信息直接交给用户。

```text
名称为空
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-07/README.md#v2)
