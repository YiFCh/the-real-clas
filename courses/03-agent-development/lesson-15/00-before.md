# 进门小测｜一行里发生了几件事？

先做 [01–04 的微实验](../../01-python-foundations/README.md)，再完成[微实验 A](syntax.md)的嵌套取值。若分不清字典与一条文本，回 03。若内部已经打印却接不到值，回 04。

完整课程里，03 教字典，04 教函数，05 教异常，06 教 JSON，09 教模型消息，11 教数据检查，13–14 教工具与请求。[前置课位置](../../../docs/curriculum.md)是路线规划。试学时用本页和后面的随堂小实验补齐，不要求先去找其他教程。

把以下程序保存到 answers/before.py。先用手指按执行顺序指一遍，再运行 `python answers/before.py`。

```python
def read_state(code):
    table = {"X1": "待付款", "X2": "已付款"}
    result = table[code]
    return result

ticket = {"order_id": "X2"}
answer = read_state(ticket["order_id"])
print(answer)
```

先试答三个问题。函数体从哪行开始被调用？里面的 code 是什么值？外面谁收到了返回值？

<details>
<summary>卡住时展开，跟一遍实际数据</summary>

1. `def` 给一段操作起名。冒号下面多缩进四个空格的三行是函数体。读到定义只记住这段操作，尚未查询。
2. 大括号括着字典。冒号左边的键相当于标签，右边是对应的值。引号内是文本。方括号按标签取值，因此 `ticket["order_id"]` 得到 `"X2"`。
3. 赋值先算等号右边。现在相当于调用 `read_state("X2")`，参数 code 在本次调用中指向文本 X2。进入函数后才建立 table。
4. `table[code]` 相当于 `table["X2"]`，取到“已付款”。若写成 `table["code"]`，就会查字面标签 code，这个标签不存在。
5. result 暂存查到的文本。`return` 将它送回调用处，并结束这次函数执行。于是外面的 answer 得到“已付款”。最后一行才把它显示出来。把函数里的 return 换成 print 会在内部显示文字，但没有显式返回值时，answer 得到的是 None。

</details>

## 只改一个地方

把 ticket 里的 X2 改为 X1，预测哪一行取值会改变。再试 X9。报错时从最后一行开始读，KeyError 表示字典缺少这个键。向上找最近一行自己的代码，确认查的是哪个字典，再看传入的 code。不要把未知订单默认当成“未发货”。

## 读后面示例会碰到的符号

- `=` 是赋值，`==` 比较两个值是否相等，`!=` 比较是否不同。`if` 判断成立才运行下面的缩进块，否则走 `else`。多个条件用 `or` 连时，每边都写完整判断。
- `{"name": "query_order"}` 中右边只是文字。写 `query_order("A7")` 才是在调用一个函数。
- 列表用方括号装多项，第一项下标是 0。`items.append(x)` 在末尾加入 x，原来的内容保留。不要把 append 的返回值当作新列表。
- 程序运行时一段文字、一个字典、一个列表分别称为 str、dict、list。用 `print(type(value))` 检查。自己敲引号和冒号时使用英文半角字符。

若能说出哪个参数变了、谁接收返回值，就进入[第一段实验](01-walkthrough.md)。还不确定时只发一行看不懂的代码和你猜测的值。
