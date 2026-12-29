# 第一轮作答后的提示

先保留[原题](README.md)的第一版回答。下面每次只挑一小步，写一句预测，再试着运行。看过提示的题标记为「提示后」。

## A、B · 这一轮做了什么，手里还剩什么

假设你把待办事项写在纸上。第二件事不用做，你没有动笔。第一件事还留在纸上。程序里也可以把「这一轮没有新增」和「目前完整的列表」分开记。

```python
def collect(words):
    result = []
    for word in words:
        if word == "留":
            result.append(word)
        print(word, result)  # 在循环里、判断外，每轮都能看到列表
    return result

saved = collect(["留", "略过", "留"])
print(saved)
```

保存为 try_a.py，执行 `python try_a.py`。先看第二行输出。result 只在进入循环前被设为空列表一次。append 在原列表末尾添加元素。return 把当前列表交回调用处并结束整个函数。调用完成后，外面的 saved 指向这个列表。

改成 collect(["略过", "留"]) 再预测。回到 B，把改好的判断放回函数中，检查函数名和调用处是否同步修改。传入空列表时，想想哪一行给 result 初值。

## C · 先只做一次扣减

```python
left = 3
left = left - 1
print(left)
```

保存为 try_c.py，执行 `python try_c.py`。等号表示赋值。右边先读旧值 3，算出 2，再用 2 更新左边的 left。下一步从 2 继续。一次跳过意味着保留原值。

现在只写数字。起始 2 次，依次遇到 skip、error、ok、ok。成功和失败各扣一次，跳过不扣，最低为 0。每次结束后剩多少？最后一次能继续扣吗？

## D · 把数据从字典里取出来看

```python
item = {"count": "5"}
print(item["count"])
print(type(item["count"]))
print(type(5))
```

保存为 try_d.py，执行 `python try_d.py`。item["count"] 取出 count 对应的值。单独打印时数字和文本可能看起来一样。type 可查看值的类型，其中 str 表示字符串（文本），int 表示整数。试着预测 5 + 2 和 "5" + "2" 的结果。

再读 D 报错的最后一行，找出加号左右两个类型。要求是数值求和，哪一边需要转换？先说思路，不必写出函数。
