# 08｜一条消息怎样经过 HTTP

**独写入口**　[向本机网关发送一条受限请求](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

业务说“调不通模型”。先分清请求没回来、服务拒绝、正文读不懂。用本机回环地址真的发一次 POST，模型仍由固定响应代替，费用为零。

**进场短任务**　对照 200、401、429 和超时，写一个分流函数。说不清正文与状态码区别就从实验开始。先备见 [06 JSON](../lesson-06/README.md)和 [07 环境](../lesson-07/README.md)。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 先看线上到底传什么

HTTP 是请求与响应的约定。正文 body 在网络上传输字节。json.dumps 把字典转换成文本，encode 按 UTF-8 编码成 bytes。反向 loads 也能接收字节。headers 是元数据，Content-Type 指明这里的正文用 JSON 表达。

[lesson-08/bytes_demo.py](../lesson-08/bytes_demo.py)　`python lesson-08/bytes_demo.py`

```text
<class 'bytes'>
3
```

### 创建连接对象，先不发请求

http.client 是标准库。HTTPConnection 根据主机、端口和超时秒数创建一个能执行请求的对象，只有后续请求才会尝试连接。对象上的 timeout 是属性，close() 是操作。TimeoutError 表示等待超时。finally 即使函数提前返回也会执行，适合清理连接。

[lesson-08/close.py](../lesson-08/close.py)　`python lesson-08/close.py`

```text
3
未及时返回
已关闭
```

### 第一次真正发送

127.0.0.1 只到本机，端口由系统分配。start_demo 是配套测试服务器，内部实现暂不用读。POST 表示提交数据，路径 /demo 指明操作。request 负责发送，getresponse 等待响应并取得状态码，read 取正文，decode 把字节转回文本。改路径为 /other 会得到 404。做副本时把 local.py 和 local_server.py 一起复制到 answers，保证 from 导入能找到同伴。服务器源码是配套测试工具，不要求先读。

[lesson-08/local.py](../lesson-08/local.py)　`python lesson-08/local.py`

```text
200
{"ok":true}
```

### 分开传输和读正文

调用者提供连接、路径、请求头和字典。send 最多读上限再多一字节，用来发现超过 1 MiB 的响应，关闭后仍可分析结果。unpack 先检查状态，防止把错误页当作模型答案。非 200 不回显可能含隐私的正文。只有 200 才按大小与格式检查。

[support/wire.py](../support/wire.py)　`python -m support.wire`

```text
{}
HTTP 401
HTTP 429
```

## 交给坐席之前

真实服务用 HTTPSConnection，加密并校验服务身份。401 检查凭据，429 限流应先停，503 可能稍后恢复。超时表示没及时拿到结果，服务端可能已处理。固定 socket 等待超时并不限制整段任务总时长。严禁对计费写入盲目重发。协议参考 [Python 官方源码文档](https://github.com/python/cpython/blob/3.14/Doc/library/http.client.rst)。

## 合上示例做五个任务

**基础**　响应 200 能证明内容正确吗？

**模仿**　把本地路径改错，观察状态与正文。

**独立**　实现 action(status)。200 返回 read，401 返回 auth，429 或 503 返回 later，None 代表超时返回 unknown，其余 stop。先写两个独立判断再合并。

**排错**　用 401 加上坏 JSON，确认应优先提示哪一个问题。

**拓展**　设计一个超过 1 MiB 的响应，指出先查长度的原因。

**验收**　第三题写到 `answers/08.py`，运行 `python check.py 08 answers/08.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-08/README.md) · [本课审查](../../../reviews/lesson-08.md)

09 把 /demo 的空对象换为模型和消息列表。

## V2 · 按失败先后顺序拆 HTTP

06 的 JSON 输入来自文件，08 换成网络字节。保留类型检查。09 把消息和模型名称放进同一个请求对象。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　为什么字符数不等于传输量

`python courses/02-model-api/lesson-08/independent/steps.py byte`

这里每个汉字编码后占三个字节，limit 约束的是连接实际交出的字节数。不能用解码后的文本长度代替。

```text
2 6
退货
```

### 2　多读一个字节能区分什么

`python courses/02-model-api/lesson-08/independent/steps.py probe`

BytesIO 用内存字节模拟可读流。上限 3，若只读 3，三种输入看起来完全相同。多取一字节就能拒绝过大输入，无需读完巨大正文。

```text
3 False
4 True
4 True
```

### 3　提前返回时由谁关闭资源

`python courses/02-model-api/lesson-08/independent/steps.py close`

finally 是离开这段受保护代码时必经的清理。成功要等清理完成才把结果交给 print。异常也先清理，外层才决定是否处理。

```text
关闭
读到
关闭
交上游
```

重新抛出通用错误可用 `raise ValueError("格式错误") from None`。from None 抑制默认回溯里附带的原始异常，避免错误页细节直接进入演示输出。

[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-08/README.md#v2)
