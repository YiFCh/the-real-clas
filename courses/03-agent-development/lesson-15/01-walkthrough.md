# 第一段｜从一个订单号到一条工具请求

先完成[进门小测](00-before.md)。

**工具**是应用愿意让模型建议使用的能力，本课用普通 Python 函数实现。**工具调用请求**（tool call）是模型建议“选哪个函数、传什么值”的数据。像仓库里的拣货单，写着要拿哪件货，货有没有拿到还得看执行记录。

本课没有框架代劳。我们用固定数据代替模型，先排除回复随机性、密钥和网络问题。所有实验只用 A7 和 B2 两条虚构订单。

## 1　直接调用，观察返回值

[step01.py](examples/step01.py) 是最小版本。运行 `python examples/step01.py`。

```python
def query_order(order_id):
    orders = {"A7": "未发货", "B2": "已发货"}
    return orders[order_id]

status = query_order("A7")
print(status)
```

先跳过函数体，直到读到调用行。把 A7 传给 order_id，执行字典查找，返回“未发货”。回到等号右边，外部变量 status 接到字符串，最后打印未发货。若只需一个固定按钮查单，这样已经足够，模型会额外增加成本和出错机会。

**停一下**。如果输入换成 B2，哪个变量最先拿到 B2？先写下名字，再对照[补课页](00-before.md)中 code 的作用。

## 2　把建议和执行分开

用户可以问“是否发货”，也可以问“预计何时送达”。这时要能根据建议选择操作。先只开放查单。运行 `python examples/step02.py`，对照[源码](examples/step02.py)。

|时刻|刚执行的语句|手上有什么|是否已经查到|
|---|---|---|---|
|1|定义 query_order|一个可调用的函数|没有|
|2|给 suggestion 赋值|字典，含名称和订单号|没有|
|3|读取 suggestion["name"]|文本 query_order|没有|
|4|比较名称，准备参数|文本 A7|没有|
|5|调用 query_order 并打印进入提示|函数内部 order_id 为 A7|尚未完成|
|6|执行 return orders[order_id]|返回文本“未发货”|有结果|
|7|回到 status 赋值，再打印|status 为“未发货”|有结果|

改副本里的建议名称为 cancel_order，函数内的打印应该消失。原因是名称比较失败。把建议改回来，再只改订单号为 X9。你会看到“进入查询函数”，但随后报错。**收到请求、进入函数、成功返回**是三个不同的观察点。

## 3　模型接口为什么又多了一层引号？

先运行[微实验 B](syntax.md)，能把数字从 JSON 文本里读出来再继续。

第二步用的是方便教学的扁平字典。现在换成兼容聊天接口中的一条函数调用样本，完整响应外壳留到可选实验。运行 `python examples/step03.py`，打开 [step03.py](examples/step03.py)。

```python
call = {
    "id": "c17",
    "type": "function",
    "function": {
        "name": "query_order",
        "arguments": '{"order_id":"A7"}',
    },
}
```

从外向内读。id 是调用编号。type 指明这是函数请求。function 下面还有一层字典。name 是工具名，arguments 是参数。注意最容易漏掉的一层，参数外面有一对单引号，里面是整段**文本**。这是本课选用的接口格式，别的模型接口可能已提供字典。

JSON 是一种用文本表示结构化数据的格式。Python 自带 json 模块，`import json` 使当前文件可以使用它。`json.loads(raw)` 读取 JSON 文本，按内容产生 Python 值。大括号对象对应字典，方括号数组对应列表。能解析不代表值符合我们的要求。类比你做过的 `int("12")`，人眼能读出内容，并不说明 Python 已经拿到目标类型。

|表达式|这次的值|类型|
|---|---|---|
|call["function"]|含 name 和 arguments 的内层记录|dict|
|function["arguments"]|整段 '{"order_id":"A7"}'|str|
|json.loads(raw)|{'order_id': 'A7'}|dict|
|arguments["order_id"]|'A7'|str|
|query_order(arguments["order_id"])|'未发货'|str|

实际输出如下，注意 print 打印单个字符串时通常不显示包住它的引号。

```text
解码前 <class 'str'> {"order_id":"A7"}
解码后 <class 'dict'> {'order_id': 'A7'}
查询结果 未发货
```

**小挑战**。两次都查 A7，第一次编号 c17，第二次 c18。订单状态没变时，哪一个值能区分这两次请求？请带着答案到[下一段](02-dispatch.md)。
