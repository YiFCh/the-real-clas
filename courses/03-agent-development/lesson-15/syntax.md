# 随用随学的微实验

按讲义提示分段来做。先完成 [01–04](../../01-python-foundations/README.md) 的赋值、分支、容器、函数实验。特别是 03 的字典取值和 04 的返回值。每个框都是独立程序，在 lesson-15 下把一个框写入 answers/lab.py，先遮住输出，再运行 `python answers/lab.py`。每次只改一个值。测试器是教师工具，无需先学它的写法。

## A　进门前，先练从里向外读

单引号和双引号都能包住文本。字典能装另一本字典，键的顺序从外面读起。第一项先取出整本字典，下一对方括号才能查里面的值。把中间两行合成一次取值，结果应该相同。

```python
box = {"pen": {"color": '蓝'}}
pen = box["pen"]
print(pen["color"])
print(box["pen"]["color"])
print({"X": 4}["X"])
```
```text
蓝
蓝
4
```

## B　Step 03 前，分清文本和结构

import 导入一个模块，也就是一组可复用的功能。json 是 Python 自带的模块。外层用单引号，里面 JSON 的双引号就是文本内容。loads 把这种文本解码成 Python 值。

```python
import json
raw = '{"n":2}'
print(type(raw))
print(json.loads(raw)["n"])
print(json.loads("[2]"))
```
```text
<class 'str'>
2
[2]
```

改成 `raw = '{"n":2'`，看见 JSONDecodeError 后还原。能解码出列表或数字，所以还要检查形状。

## C　Step 04 前，先找名字再做动作

字典的 in 检查有没有这个键，列表的 in 检查有没有这个值。not in 表示不在。get 缺键默认给 None，也可传第二个值做默认值。

```python
box = {"color": "蓝"}
print("蓝" in box)
print("蓝" in ["蓝", "绿"])
print("size" not in box)
print(box.get("size"))
print(box.get("size", 3))
```
```text
False
True
True
None
3
```

函数也可以交给另一个名字，或放进字典。下面哪一行才会打印“开始”？先删最后一行再验证。再试把 add_one 改成 add_one(3) 存进去，得到的是数字，后面无法再把数字当函数调用。

```python
def add_one(n):
    print("开始")
    return n + 1

actions = {"加一": add_one}
chosen = actions["加一"]
print("已选")
print(chosen(3))
```
```text
已选
开始
4
```

## D　05a 前，先把坏输入挡住

isinstance 检查值的类型，第二个位置放类型名。not 把真与假反过来。strip 产生去掉首尾空白的新文本。空串、空列表、None 用作条件都为假。

```python
print(isinstance([], list))
print(not isinstance(None, dict))
print(" 蓝 ".strip())
print(not "  ".strip())
print(not [])
print(not None)
```
```text
True
True
蓝
True
True
True
```

**先拆开**。遇到不合格的输入就提前返回。若没先查类型，直接对 None 调 strip 会出错。

```python
def empty(x):
    if not isinstance(x, str):
        return True
    if not x.strip():
        return True
    return False

for value in [None, " ", "蓝"]:
    print(empty(value))
```
```text
True
True
False
```

**再合并**。两次失败的处理完全相同才能直接这样写。先比较左边，None 已满足第一项，or 跳过右边。空白文本左假右真。蓝字两边都假。交换次序会让 None 先遇到 strip。

```python
for value in [None, " ", "蓝"]:
    print(not isinstance(value, str) or not value.strip())
```
```text
True
True
False
```

**什么时候整个动作都要停？** raise 主动抛出错误，当前函数不会继续。try 试着运行，指定类型的错误才走对应的 except。as 留下错误对象，str 把它变成能拼接的文本。没有匹配的处理时，错误会沿调用路径向外传，直到被处理或程序终止。练习模板里的 NotImplementedError 同理，表示这一段留给你实现。

```python
def nonzero(n):
    if n == 0:
        raise ValueError("不能为零")
    return n

try:
    print(nonzero(0))
    print("继续")
except ValueError as error:
    print("停止 " + str(error))
print("结束")
```
```text
停止 不能为零
结束
```

字典的长度是键的个数。我们用文本作键。列表会变，Python 不允许用列表作字典的键。先试一次报错，再看如何避开。

```python
box = {"red": 1, "blue": 2}
print(len(box))
try:
    print([] in box)
except TypeError:
    print("列表不能作键")
```
```text
2
列表不能作键
```

沿用刚才的字典规则。先拆出类型检查，类型不对时连查找都不做。再合并，两行输出应该一致。前面的实验已说明为什么要把类型检查写在左边。

```python
box = {"red": 1}
key = []
valid = False
if isinstance(key, str):
    valid = key in box
print(valid)
print(isinstance(key, str) and key in box)
```
```text
False
False
```

**为什么同一个文件可以演示又可以复用？** 在课目录依次运行下面两句。先打开 [palette](labs/palette.py)，再看 [use_palette](labs/use_palette.py)。

```powershell
python labs/palette.py
python labs/use_palette.py
```

第一句打印“直接运行”。Python 给直接启动的文件设置特殊名字 `__main__`。第二句只打印“蓝”。`from palette import paint` 从同目录的 palette.py 取出 paint，导入时该文件的 `__name__` 是 palette，所以底部 if 没进。定义仍可用。复制文件做实验时也要把它导入的同伴一起复制过去。

## E　05b 前，区分两种失败

```python
import json
for raw in ["{", "{}", '{"n":2}']:
    try:
        data = json.loads(raw)
        print(data["n"])
    except json.JSONDecodeError:
        print("读不懂")
    except KeyError:
        print("缺键")
```
```text
读不懂
缺键
2
```

第一轮连 data 都没拿到。第二轮有字典，缺 n。第三轮顺利取值。不认识的错误不要一概吞掉。下一步在 except 里也能用 raise 把难懂的错误换成业务说明。

## F　可选联网版之前，全部离线

先用课堂文件本身观察配置入口。sys.argv 是运行时参数列表，`[1:]` 表示从位置 1 取到最后。此处没有附加参数。environ 像字典，只查一个假设未设置的教学变量，绝不打印凭据。

```python
import os
import sys
print(sys.argv[1:])
print(os.environ.get("COURSE_DEMO_UNSET_15", "未设置"))
```
```text
[]
未设置
```

再给命令末尾加一个空格和 --demo，第一行会变成 ['--demo']。sys.exit(0) 会让程序以成功状态退出，非零表示失败。这个实验说明退出后的代码不运行。

```python
import sys
print("完成")
sys.exit(0)
print("不会出现")
```
```text
完成
```

json.dumps 把对象变回文本。encode 再将文本变成字节，网络传输使用字节。loads 也能读取这些字节。

```python
import json
text = json.dumps({"n": 2})
body = text.encode("utf-8")
print(type(body))
print(json.loads(body)["n"])
```
```text
<class 'bytes'>
2
```

用圆括号和逗号把多个选项组成元组（tuple）。startswith 接受多个可能的开头。except 也可以用元组接住多种错误。finally 在正常完成和报错时都会运行，适合释放连接。

```python
print("缺水".startswith(("缺", "停")))
for data in [[2], []]:
    try:
        print(data[0])
    except (IndexError, KeyError):
        print("取不到")
    finally:
        print("清理")
```
```text
True
2
清理
取不到
清理
```

最后试一个只创建对象、不连接的实验。点号也能读取对象上的属性。调用时用 `timeout=3` 按参数名传值，单位为秒。网络版还会用同样写法指定 body 和 headers。

```python
import http.client
client = http.client.HTTPSConnection("example.org", timeout=3)
print(client.timeout)
client.close()
```
```text
3
```

网络版遇到三个停止条件时先想象三行连续检查。若又要工具就停，若答案不是文本就停，若去掉空白后为空也停。合并后从左往右，第一个真就跳过其余检查。下面用三个提前返回代替复杂表达式，先预测四次结果。

```python
def stop(more, answer):
    if more:
        return True
    if not isinstance(answer, str):
        return True
    if not answer.strip():
        return True
    return False

print(stop([1], "蓝"))
print(stop([], None))
print(stop([], " "))
print(stop([], "蓝"))
```
```text
True
True
True
False
```
