# 12｜把失败分流，交付一份可核对的草稿

**独写入口**　[交付带预算、失败分流和回电标记的草稿流程](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

同事遇到空白回复就反复重发，费用增加却仍拿不到结果。改成三步，先决定是否允许重试，再核对协议和授权范围，最后只向坐席展示候选草稿。

**进场短任务**　写下 401、503、空消息、少 intent 各自应停在哪里。需要时回看 [08 传输](../lesson-08/README.md)、[09 协议](../lesson-09/README.md)、[11 字段](../lesson-11/README.md)。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 先把动作当成参数

double 没带括号时传递函数本身。operation 接到它，进入 use 后才调用。这样同一个流程可接模拟发送或真实发送。range(1, 3) 给出从 1 到 3 之前的整数，list 只为了把它显示出来。

[lesson-12/call.py](../lesson-12/call.py)　`python lesson-12/call.py`

```text
6
[1, 2]
```

### 先拆分哪些失败是暂时的

两条早返回对应两个暂时错误。合并为成员检查，只要匹配一个就成立。None 是唯一的空值标记，用 is None 判断它。对后面重试逻辑先在纸上分两行，第一行只问错误类别，第二行才问是否仍有预算。

[lesson-12/policy.py](../lesson-12/policy.py)　`python lesson-12/policy.py`

```text
False False
True True
True True
True
True
True
True
```

True 和 1 比较相等，1.0 也与 1 相等。但 type 返回的实际类型不同。is not 判断是否并非同一对象。只允许真正的整数作预算，先查类型再查范围。

### 给新需求留一个可替换的位置

[默认参数实验](inject.py)　`python lesson-12/inject.py`

```text
3
1
```

定义函数时在形参后面写等号，就能指定默认值。length 省略第二个参数时使用 keep，保留空格，长度 3。传入 clean 后先去空格，长度 1。默认值在定义时计算，别把可变的空列表当成每次调用独享的初值。下面 decide 的第三个参数 parser 默认是 11 的 parse，阶段任务可传另一个同样接收文本、返回字典的函数，保留已有授权检查。

### 200 之后还有四道检查

只对 200 的包调用。外层拿不到正常文本叫响应异常。内层文本不能解码归格式错误，能解码却缺键则看首个校验错误的 type。多个错误只报告首项。空白订单号属于字段非法。JSONDecodeError 是 ValueError 的一种，要先接住更具体的格式异常。订单为空先澄清，再比对服务端单独提供的 allowed。这里用 A7 模拟当前坐席可处理的唯一订单。未知意图也澄清。最后才输出草稿。

[support/decision.py](../support/decision.py)　`python -m support.decision`

```text
{'state': '响应异常'}
```

### 把次数限制放在调用之前

fetch 是已准备好参数的发送函数，只会返回 send 的包或抛出传输异常。events 是调用方新建的空列表，追加的摘要只有轮次与状态。第一次 503 不提前返回，自然进入下一轮。第二次仍然失败，range 已结束。200 即交给 decide，内容问题不重发。limit 为 1 或 2，以模拟只读接口练习。

[support/service.py](../support/service.py)　`python -m support.service`

```text
{'state': '次数耗尽'}
[{'attempt': 1, 'code': 503}, {'attempt': 2, 'code': 503}]
```

### 端到端走一次

从底部选 fetch，默认 replay 在模型返回处注入固定响应，跳过提示构建与网络。process 真正执行解析、字段与范围核对。若按 09 的授权方式把命令换成 python -m support.desk --live，online 使用真实提示与网络，仍限制一次。离线只测后半段，全链路用本课网络替身测试。

[support/desk.py](../support/desk.py)　`python -m support.desk`

```text
离线重放 {'state': '待人工确认', 'draft': {'order_id': 'A7', 'intent': 'shipment'}, 'model': 'offline-v1', 'usage': {'total_tokens': 24}}
[{'attempt': 1, 'code': 200}]
```

## 交给坐席之前

**作出工程取舍**　示例以总共两次尝试、至多一次重试演练离线暂时失败。真实调用只给一次机会，真实服务应识别响应中的等待要求、退避与总期限。超时后服务端仍可能计费。不要在新建工单等写操作上套这个循环。

这里的 events 是脱敏尝试记录，每次调用单独创建。排查时先看末次 code，再看 state。严禁记录请求头、凭据和完整客户话术。本版只提取两个字段，“请回电”仍需坐席自己读。阶段题会要求补齐第三个字段。

## 合上示例做五个任务

**基础**　合法 JSON 但 intent 缺失是否应该重试？

**模仿**　把 503 改为 401，观察 events 的长度。

**独立**　实现 once_more(fetch)，fetch 无参数，每次返回状态码，超时抛 TimeoutError。仅首次 503 或超时再试一次，返回两次以内遇到的状态列表，超时位置用字符串 timeout。

**排错**　把授权改成 B2，说明为什么不能把原始草稿也带回。

**拓展**　添加需回电字段时，提示、数据模型与验收分别要改哪里？

**验收**　第三题写到 `answers/12.py`，运行 `python check.py 12 answers/12.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-12/README.md) · [本课审查](../../../reviews/lesson-12.md)

S01 开始比较两个只读查询为什么会彼此等待。

## V2 · 先管尝试次数，再交付最少信息

把 08 的状态、09 的候选、11 的三字段校验接起来。先写下各分支的可观察副作用，再处理 S01 的并发。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　两次尝试和两次重试差多少

`python courses/02-model-api/lesson-12/independent/steps.py budget`

range 不含右端点。上限 2 含首次请求，第二次已经没有剩余额度，不允许额外再发一次。

```text
1 True
2 False
```

### 2　异常也消耗一次机会

`python courses/02-model-api/lesson-12/independent/steps.py record`

超时没有返回状态，所以先把它归成有限的错误类别。把记账放在两个分支之后，无论返回还是抛出已知异常都能留下摘要。

```text
[{'attempt': 1, 'code': 'timeout'}]
```

### 3　结构正确也不能自动转交

`python courses/02-model-api/lesson-12/independent/steps.py scope`

先检查允许范围，再决定返回结构。先构造完整响应再覆盖状态会留下不应返回的正文。

```text
{'state': '拦截'}
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-12/README.md#v2)
