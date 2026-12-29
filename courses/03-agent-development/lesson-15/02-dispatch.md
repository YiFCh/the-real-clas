# 第二段｜根据名字选择函数，把结果送回正确的位置

## 4　函数名、函数本身、函数执行结果

先完成[微实验 C](syntax.md)，能说出“已选”和“开始”的先后，再继续。

第三步把调用对象写死成 query_order。再加一个预计送达时间工具 query_eta，写两个 if 也很清楚。可一旦每个分支都要解码、检查、打包结果，就容易漏掉某个检查。这里试着让两个工具共用一条执行路径。

先看这三行。它们是 [step04.py](examples/step04.py) 的局部摘录，运行原文件 `python examples/step04.py`。

```python
tools = {"query_order": query_order, "query_eta": query_eta}
selected = tools[name]
result = selected("A7")
```

1. 左边的 `"query_eta"` 有引号，只是字典的键。冒号右边的 `query_eta` 无引号、无括号，代表 Python 已经定义好的函数本身。把它存起来时，函数体还没运行。
2. 运行示例时 name 的值是 `"query_eta"`。`name in tools` 检查字典里是否有这个键。找到后，selected 指向对应函数，这一步也没执行查询。
3. 第三行出现调用括号。现在相当于执行 `query_eta("A7")`，进入函数，先打印执行记录，再查 estimates 并返回。外层 result 收到文本。两个工具都接收一个订单号并返回文本，才能这样共用调用代码。

程序应该打印：

```text
执行工具 query_eta A7
查询结果 待发货后更新
```

**只改一个变量**。请把 name 换成 query_order 对应的字符串，不改最后的调用语句。先预测两行输出，再运行副本。能说清为什么 selected 这次指向了另一个函数，就掌握了分发的关键。

这里的 tools 也是白名单，程序只开放明确登记的函数。把用户或模型给的文字直接当代码执行，会让原本没有开放的操作也能运行。因此本课只在固定字典里查名字。

## 5　给出完整需求，先自己划分工作

客服提出“每次只按一条请求查询本会话有权看的订单，结果要能对上请求”。合上代码，写下你愿意交给下一步的东西。先考虑反例，再决定每个函数的输入和输出。

- 收到两条请求却只交一份结果，会漏掉另一条。先检查外层能否取得唯一请求和可靠编号。
- 参数长得像字典却是文本。先解码，解码成功也可能拿到列表。
- B2 的确存在，当前会话只允许 A7。将可信的 allowed_order 从程序单独传入。模型只负责建议参数。
- 只有已登记的工具能被调用。把名称检查放在解码前，把真正调用放在核对权限后。
- 同一订单可以问两次。回执用调用编号配对，不能拿订单号顶替。

**先做[微实验 D](syntax.md)**。从这里起每一步都有自己的输入，不需要先运行上一份文件。只在 answers 中改副本。一个文件能独跑，不代表它单独具备整套安全检查。

|消息或字段|谁提供|在这一次做什么|
|---|---|---|
|role 为 user|应用记录用户输入|保留“A7 发货了吗”|
|role 为 assistant|模型响应，本实验手写模拟|提出查询建议，尚未查询|
|tool_calls|助手消息内的列表|装请求，每条都有自己的 id 和 function|
|id|模型接口返回的请求编号|本次是 c17，不能用订单号替换|
|role 为 tool|程序生成|用 tool_call_id 带回 c17 和这次处理结果|

### 05a　哪一条请求可以配对？

运行 `python examples/step05a_request.py`，查看 [read_call](examples/step05a_request.py)。先不看函数体，写下为什么不能一开始就取 calls[0]。试把底部的 [item] 改成 []，再试 [item, item]。

从外向内。message 必须是字典，才能 get 角色。tool_calls 必须是列表且长度为一，才能取第一项。call 需要是函数请求，id 必须是非空白文本，function 必须是字典。任一步不满足就抛出 ValueError，停止处理。要求是返回整条 call，底部为了观察只打印它的 id **c17**。此时还没查单。

### 05b　把文本读成值

先做[微实验 E](syntax.md)。运行 `python examples/step05b_decode.py`，查看 [decode](examples/step05b_decode.py)。文本长度上限取 256 个字符，先判文本再求长度。try 中 loads 成功，return 交出 `{'order_id': 'A7'}`。少一个右花括号，except 把解码失败改成 ValueError。独跑没有外层处理，所以看到报错。稍后组合时由 execute 接住。

停笔。换成 `"[]"` 会直接报错吗？这里能成功得到空列表。判定它能不能用来查单的责任在下一步。

### 05c　这笔订单允许查吗？

运行 `python examples/step05c_scope.py`，看 [checked_order](examples/step05c_scope.py)。先草拟“只允许 order_id”。仅检查键存在会放过额外字段。仅检查长度为一又会放过 {"other": "A7"}。因此先确认是字典，再分别检查长度和键。最后才取出 order_id，逐条确认是文本、不是空白、和可信订单号完全相等。原版返回并打印 **A7**。

依次把第一个参数换成 []、{"order_id": 7}、{"order_id": "B2"}。分别会停在容器类型、字段类型、授权检查。第二个参数始终保留 "A7"。如果两边都从模型取值，相当于让提出请求的人自己批准。

### 05d　执行一次已经批准的查询

运行 `python examples/step05d_dispatch.py`，看 [run_tool](examples/step05d_dispatch.py)。假定前几步已经通过。selected 是查表选出的函数，执行 `selected(order_id)` 才打印“执行工具 query_order A7”。内层返回“未发货”，run_tool 再把它还给调用方，最后由 print 显示。

改为 Z9，仍有进入记录，却变为“查询失败：没有可用记录”。本地字典查不到键才会走 KeyError。将来接数据库要按实际错误类型处理。这个文件不接收未经检查的外部请求。

### 05e　哪一个编号写进回执？

运行 `python examples/step05e_reply.py`，看 [make_reply](examples/step05e_reply.py)。固定角色 tool 表明是程序结果。调用编号 c17 来自 05a，content 来自 05d 或拒绝原因。只改成 c18，输出只有 tool_call_id 跟着变。若传 A7，同一订单的两次请求就分不清了。

### 组合前先手写工具名检查

模型可能给未知名称，也可能给列表。列表不能当字典的键。按[微实验 D](syntax.md)的顺序先写拆分版。下面是 execute 内部片段，先放在纸上推演。

```python
if not isinstance(name, str):
    return "拒绝：工具未开放"
if name not in tools:
    return "拒绝：工具未开放"
```

两处拒绝相同。合并后是 `if not isinstance(name, str) or name not in tools:`。先执行 isinstance 再取反，最后才考虑 or 右边。

|输入|左边|右边|后续|
|---|---|---|---|
|[]|真|跳过，避免用列表查键|拒绝|
|"cancel"|假|真|拒绝|
|"query_order"|假|假|继续解码|

反过来先查键，给 [] 就会报 TypeError。判断顺序保护了后面的操作。对照独立文件中的拆分写法，练习把 05b 的两个检查合并，再用 None 和超长字符串复测。不同失败原因需要分别反馈时，保留分开的判断。

### 最后才组装

**合上代码**。在纸上写出调用顺序，再画两条岔路。没编号时没有对象可配对，立即停止。有可靠编号却未通过授权时，生成带编号的拒绝消息，不能执行。尝试自己写出 handle_one 的四行，再运行 `python examples/step05.py`，对照[组合程序](examples/step05.py)。

|从哪里开始|本次得到什么|交给谁|
|---|---|---|
|底部演示|user 与 assistant 装在列表里。服务端已确认 A7|handle_one 收到 assistant 和 A7|
|read_call|一条带 c17 的 call|handle_one 取 function；交给 execute 的是名称、参数文本、授权值|
|execute 先查名称|query_order 已登记|decode 得字典，checked_order 得 A7。其间若抛出 ValueError，直接返回拒绝文本|
|run_tool|实际查询后返回未发货|execute 返回给 handle_one 的 content|
|make_reply|构造带 c17 的结果字典|handle_one 返回给外层 reply|
|messages.append(reply)|原有两项，末尾增加第三项|messages[2] 可用于下次请求|

```text
执行工具 query_order A7
待回传 {'role': 'tool', 'tool_call_id': 'c17', 'content': '未发货'}
消息条数 3
```

现在还没有发网络请求。将来要按“原问题、助手的工具请求、配对的结果”送回模型。只传一段答案会丢失对应关系。实际应用还需处理不调用、多个调用等情况。

接下来做[拒绝与排错实验](03-debugging.md)，再检验[模型是否选对、是否说对](evaluation.md)。
