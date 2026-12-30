# 09｜从客服原话到第一次模型调用

**独写入口**　[封装一次可核对成本的消息请求](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

坐席粘贴“A7 发货了吗？请回电”。先取到模型返回的候选文本、版本、用量与耗时，后续才允许解析为工单。首次体验只跑离线命令 `python -m support.gateway`，然后从输入追到输出。

**进场短任务**　手写一行，从 choices 列表第一项取出 message 里的 content。若把正文当字典，回看 [08](../lesson-08/README.md)。部署配置见 [07](../lesson-07/README.md)。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 先在普通记录里走一遍路径

字典取键，列表取位置，再回到字典。试改成空列表，长度检查就阻止了越界。接口每多一层，都要先问该层可能缺什么。

[lesson-09/read.py](../lesson-09/read.py)　`python lesson-09/read.py`

```text
蓝
True
False
```

空列表作为条件是假，not [] 为真。非空列表作条件为真。

### 区分启动参数与计时

argv 是启动参数列表，位置 0 为脚本，切片 [1:] 取后面所有项。命令后加 --demo 观察变化。perf_counter 用于比较两次采样的差值，单位秒。>= 表示大于或相等。乘 1000 后 round 取整得到毫秒。

[lesson-09/clock.py](../lesson-09/clock.py)　`python lesson-09/clock.py`

```text
[]
True
125
```

### 先定输入和输出契约

API 是程序之间约定的调用方式。model 指定模型，messages 按时间保存角色和内容，user 代表提问者，assistant 是模型，max_tokens 限制生成长度。只读第一候选，先判类型再取值。finish_reason 是结束原因，当前只接受 stop，空回复和截断不能交付。顶层 usage 是服务返回的用量信息，缺失时保留 None，不推算费用。

[support/protocol.py](../support/protocol.py)　`python -m support.protocol`

```text
{'model': 'offline', 'messages': [{'role': 'user', 'content': 'A7 发货了吗？请回电'}], 'max_tokens': 150}
```

### 用手写响应检验解析

从最里面的文本开始组装，先 message，再 first，最后外层。reply 逆向解开这三层。24 为教学占位数字，没有模型计费。改成全空格观察 ValueError。

[support/sample.py](../support/sample.py)　`python -m support.sample`

```text
{'text': '需要查单', 'model': 'offline-v1', 'usage': {'total_tokens': 24}}
```

### 替换输入来源，保留解析器

先读最下面。参数精确匹配才走 live，否则直接读取固定样本。live 读取配置并计时。先看拆开的三行，request 返回 HTTP 状态和字节，unpack 得到字典，reply 产出可供下一步使用的记录。熟悉返回去向后可合成 `reply(unpack(request(config, messages)))`，先求最里面的调用。Authorization 头携带 Bearer 凭据，只发往固定主机。OSError 处理网络故障，HTTPException 处理协议异常。失败不打印原始响应。

[support/gateway.py](../support/gateway.py)　`python -m support.gateway`

```text
离线模拟 {'text': '查询发货状态并申请回电', 'model': 'offline-v1', 'usage': {'total_tokens': 24}}
```

## 交给坐席之前

**可选实测**　只支持中国内地百炼兼容接口，参见[千问官方示例](https://github.com/QwenLM/Qwen-Agent/blob/main/examples/function_calling.py)。先在控制台核对地域、模型权限、费用和非思考文本模型兼容性，别名可能更新。确认后在自己电脑的私有 PowerShell 窗口执行下方命令，最多一次计费请求。已有环境变量时仅运行 Python 那行。Read-Host 隐藏输入，try 后的 finally 在退出时清理本次设置。不要粘贴密钥到聊天、脚本或日志。

```powershell
$secret = Read-Host "百炼 API Key" -AsSecureString
$env:DASHSCOPE_API_KEY = [System.Net.NetworkCredential]::new("", $secret).Password
try {
    .venv\Scripts\python.exe -m support.gateway --live
} finally {
    Remove-Item Env:DASHSCOPE_API_KEY
    Remove-Variable secret
}
```

仅记录模式、模型、耗时、用量及是否正确提取“发货”和“回电”。没有回复就记失败。默认脚本只用合成问题。实验输出是模型候选，不能证明订单状态。

## 合上示例做五个任务

**基础**　哪一个步骤才会把数据发出？

**模仿**　在 sample 中删掉 usage，再解释为什么不能记零。

**独立**　实现 first_text(data)，输入字典，按本课单文本协议返回首个有效回复的去空白文本。仅检查第一项，空列表、格式错误、非助手、截断或空文本返回 None。

**排错**　伪造 HTTP 200 但没有 choices，指出问题层。

**拓展**　查明耗时覆盖了解码还是只有连接时间。

**验收**　第三题写到 `answers/09.py`，运行 `python check.py 09 answers/09.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-09/README.md) · [本课审查](../../../reviews/lesson-09.md)

X02 解释同一条消息为什么可能得到不同答案，再用 10 对照提示与上下文。

## V2 · 从发送次数推导可核对的返回契约

由 07 选择目标、08 处理连接。本层只构造协议并核对返回。X02 看同样请求为何可能得到不同文本，11 再核查文本中的业务字段。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　外层如何决定调用时刻

`python courses/02-model-api/lesson-09/independent/steps.py sequence`

这里用事件数当模拟时钟，差值 2 并非实测延迟。send 接收的是动作参数，传给它的函数只应出现一次，否则同一问题会发出两遍。

```text
['取时', '发送', '取时']
ok 2
```

### 2　为什么要先核对停止原因

`python courses/02-model-api/lesson-09/independent/steps.py first`

第一候选有文本却被截断。第二条看起来完整也不能偷换本轮约定。业务层应知道本轮回答不可用。

```text
已发
False
```

### 3　未知和零用量必须分开

`python courses/02-model-api/lesson-09/independent/steps.py usage`

缺失用量应单列，补零会压低成本估计。bool 在整数运算中可作 1，直接比较大小会把 True 误记成一个 token。

```text
None False
0 True
True False
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-09/README.md#v2)
