# 04｜把筛选结果交给下一个计算

本课保留免修，只在项目卡住时做这道变式。**独写入口**　[交付能被排班程序复用的录音时长函数](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

上午、下午各收一批工单。每批要交待办编号，还要算全天总数。如果只在屏幕上打印清单，后面那段程序从哪儿拿到它？今天要独立写一个能被调用两次的函数，解释它接收什么、何时结束、结果交给谁。

**开工**　从 [03](../lesson-03/README.md) 的多张版挑一轮不追加的记录，解释之前的编号为什么还在。若不清楚，重画那张表。照[运行指南](../README.md)，从仓库根执行 `cd courses/01-python-foundations/lesson-04`，建 answers。每个实验单独保存成 answers/lab.py，执行 `python answers/lab.py`。

## 1　写好一段动作，什么时候才做？

函数（function）是能用名字调用的一段程序。def 表示定义，接着写名字、括号和冒号。缩进部分叫函数体。写下定义后，程序先记住如何做。看到名字后面加括号，才调用它。print 和 len 是 Python 已经提供的函数。

```python
def greet():
    print("里面")

print("之前")
greet()
print("之后")
```
```text
之前
里面
之后
```

删掉 greet() 那一行再运行，哪一行消失？保留完整定义。再把调用写两遍。两次都从函数体的第一行开始。

## 2　每次要用不同的数据

定义括号里的名字叫形参，相当于给每次收到的值留个位置。调用括号里实际交给它的值叫实参。调用它的那段代码叫调用方。多个位置按从左到右配对。

```python
def label(color, size):
    print(color, size)

choice = "蓝"
label(choice, 3)
label("红", 1)
```
```text
蓝 3
红 1
```

第一次调用先把 choice 换成它的值，里面的 color 指向 "蓝"，size 指向 3。名字可以不同。去掉第二次调用的 1 和逗号，观察 TypeError 提醒缺哪个参数。

## 3　用完的名字还在吗？

作用域指一个名字在哪些代码里能直接使用。函数里的参数和在里面创建的名字是局部的。这里同名的两个 total 分属不同地方。

```python
def count(start):
    total = start + 1
    print(total)

total = 100
count(2)
count(7)
print(total)
```
```text
3
8
100
```

在最后另起一行 print(start)，会报 NameError。每次调用都有自己的局部名字。名字分开不保证传进去的列表自动复制，下一单元会专门实验。

## 4　把值带回调用处

return 表示立刻结束当前函数，把后面的值交回这一次调用的位置。第一次看赋值先读等号右侧。右侧如果有调用，就等它返回。

```python
def add_one(number):
    inside = number + 1
    return inside

answer = add_one(3)
print(answer)
print(answer + 10)
```
```text
4
14
```

把 `answer = add_one(3)` 在纸上替换成 `answer = 4`。外面接到的是数值，inside 这个名字只在里面使用。换成下面一版，看见 4 后能继续相加吗？

```python
def show_one(number):
    print(number + 1)

answer = show_one(3)
print(answer)
```
```text
4
None
```

函数走到末尾没有执行带值的 return 时，默认返回 None，表示这里没有提供结果。第一行 4 来自函数内部的 print。尝试追加 `print(answer + 10)`，报 TypeError。修复时让函数返回计算值，把展示动作交给外面。

## 5　提前结束会错过什么？

```python
def collect(colors):
    bag = []
    for color in colors:
        bag.append(color)
        return bag
    print("走完")

print(collect(["蓝", "红"]))
print(collect([]))
```
```text
['蓝']
走完
None
```

第一次在第一轮已经返回，第二轮和“走完”都没机会执行。第二次一轮都没有，执行“走完”后隐式返回 None。只把 return 移到“走完”之后，与 print 同样缩进。运行前写下第二次拿到的值，注意空列表也能交给 len。

## 6　从脚本提取自己的函数

**停笔，先定输入输出**。把两批工单画在左右两栏。圈出不同的输入，框住重复的处理。我们要在外面算总数，所以每批必须交出一份能取长度的列表。先写调用方的意图“上午清单等于对上午工单做筛选”。再想函数名、括号里的数据和返回值。

1. `python examples/01_script.py` 运行[原脚本](examples/01_script.py)，显示 ['T1', 'T3']。圈出从建空列表到追加的几行。若把清单建在两批之外，下午可能带上上午的结果。
2. `python examples/02_print.py` 运行[提取版](examples/02_print.py)。将重复行整体右移四格，放进 def 下方，原脚本把这批数据叫 tickets，现在把具体数据放在函数外，改名 morning。函数里面保留形参 tickets。调用 pending_ids(morning) 时才把这一批交进去。原来的 print 留在里面。现在外面收到 None，不能交付。
3. `python examples/03_return.py` 运行[交付版](examples/03_return.py)。从外往里跟下表。先预测上午两项、下午一项，最后验证总数 3。函数只负责筛选，调用方负责展示与汇总，日后可以改成写文件。
4. `python examples/04_early.py` 运行[故障版](examples/04_early.py)。预测中间一张 closed 会不会被读到。把 return 分别放到 if 内、for 内但 if 外、for 外，用三张卡依次为 X1 closed、X2 open、X3 open 的输入区分三种结果。再试去掉第三张，哪两种错误或正确的写法看起来会一样？

|正在执行的语句|里面发生了什么|外面得到什么|
|---|---|---|
|first = pending_ids(morning)|tickets 接到三张卡，新建 result，逐轮变成 ['T1']、['T1']、['T1','T3']|赋值尚在等待|
|return result|结束第一次调用|first 接住 ['T1','T3']|
|count = len(first)|len 读取外面保存的列表|count 为 2|
|second = pending_ids(afternoon)|新建空清单，选中 T4 后返回|second 是 ['T4']，first 仍含两项|
|count = count + len(second)|右边先算 2 加 1|count 更新为 3|

区别三件事。`"T1"` 是一个编号，`result` 是本次调用内的名字，`first` 是外面接收列表的名字。无法通过打印一个编号替代返回整份列表。

## 7　撤掉提示再试

1. 基础　给一个整数返回减一后的值，在外面打印。删除 return 换成 print，预测调用方接到什么。
2. 模仿　写 closed_ids，连续处理一批全 open 和一批全 closed，证明第二次从空清单开始。
3. 跟练　两批录音，每条记录有 state 和文本分钟数 minutes。只算 ready 的总分钟数。请自己决定函数名、输入和输出。先用第一次返回值加上 5 分钟整理时间，再加第二批返回值。测试空批、全跳过、夹着一条跳过、连续两条有效。不要先看参考。
4. 排错　修复 04_early。分别解释它为什么有时返回短列表，有时返回 None。
5. 拓展　单次计算再接收一个目标状态。用同一批输入统计 ready 和 hold，检查两个返回值能否相加。假设有效记录的分钟文本都能转整数。

[练习参考](../../../solutions/lesson-04/README.md)　**过关**　从空白文件写第 3 题，用两组自选数据验证，说清缺少 return 的后果。次日换成“只算已支付的金额”再写一次。通过后再做[路线中的 X01](../../../docs/curriculum.md)，研究两个会话为什么可能改到同一份列表。

<details><summary>面试回讲与追问</summary>

为什么返回列表而非只返回数量？调用方还要展示编号，列表可同时满足两种用途。为什么空批返回空列表？它和非空批的结果支持同样的操作。return 可以写在循环里吗？若任务是找到第一项就结束，允许提前返回。若要全部，就必须让循环有机会检查最后一条。

</details>

## V2 · 先跟踪两次返回，再合并工作量

把 03 的循环收进函数。缺失字段只在明确跳过时允许，真实坏输入的分类在 05 单练。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　屏幕出现数字，调用方拿到什么

`python courses/01-python-foundations/lesson-04/independent/steps.py returning`

print 先把 2 显示出来。函数走到末尾没有 return，外层 result 接到 None。若把这份结果继续用于加法，错误实际源于上一层。

```text
2
None
```

### 2　同一函数两次接收新列表

`python courses/01-python-foundations/lesson-04/independent/steps.py combine`

第一次的形参 items 绑定两条，返回 2 后调用就结束。第二次 items 重新绑定空列表，返回 0。first 仍在调用方，第二次调用不会把它覆盖。

```text
2 0 2
```

### 3　返回时机决定最后一条能否入账

`python courses/01-python-foundations/lesson-04/independent/steps.py indent`

把 return 右移四格，两个结果就会变成 0 和 None。第一批刚读完首项就结束，第二批连一次循环也没有进入。

```text
7 0
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-04/README.md#v2)
