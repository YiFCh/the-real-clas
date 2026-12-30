# 02｜只在该扣的时候扣一次

本课保留免修，只在项目卡住时做这道变式。**独写入口**　[导出队列暂停时谁都不能扣页数](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

上次剩余一次却扣了两次。今天收到新规则：成功或失败都会占用一次查询机会，跳过不占用。剩余为零时禁止继续扣。学完要能自己写出两种等价写法，并用一个输入揭穿看似正确的判断。

**开工**　先确认能解释 `left = left - 1` 右边用了哪个值。若不确定，回到 [01](../lesson-01/README.md)。按[运行指南](../README.md)从根目录执行 `cd courses/01-python-foundations/lesson-02`，创建 answers。微实验逐段保存为 answers/lab.py，运行 `python answers/lab.py`。

## 1　为什么余额不能直接拿来算？

带引号的值是字符串（str，文本）。没有引号的 2 是整数（int）。type 可以检查类型。即使 print 显示的字符相同，值可以属于不同类型。

```python
print(type("2"))
print(type(2))
```
```text
<class 'str'>
<class 'int'>
```

加号遇到两个字符串会按左右顺序拼接。整数相加则求和。`int("2")` 把表示整数的文本转换成整数。最里面的括号先算。

```python
print("5" + "2")
print(5 + 2)
print(5 + int("2"))
```
```text
52
7
7
```

只把最后一行的 int("2") 换成 "2"。运行后从最后一行找 TypeError，这是整数和文本不能直接相加。还原后，将 "2" 换为 "两"。现在是 ValueError，文本无法解释为整数。保留两次原始输入，区别混用类型与转换失败。

## 2　让 Python 回答一个是非问题

单等号给名字赋值。双等号比较两边是否相等。`!=` 表示不等，`>` 是大于。比较结果叫布尔值，True 表示成立，False 表示不成立。

```python
color = "blue"
print(color == "green")
print(color != "green")
print(0 > 0)
```
```text
False
True
False
```

`if` 后面写一个条件，末尾是英文冒号。成立就执行它下面多缩进四个空格的语句。`else` 表示否则。最后一行退回左边，两条路都会走到它。

```python
water = 0
if water > 0:
    print("可取水")
else:
    print("请加水")
print("结束")
```
```text
请加水
结束
```

先把 water 改成 1。再把最后一行移入 else，观察哪一行消失。缩进决定哪几行受条件控制。

## 3　先拆成两个简单问题，再尝试合并

门口有红、蓝两种有效票，且还要有座。先记“票有效吗”，再问“有座吗”。下面只用简单 if。嵌套表示外层成立后才检查内层。

```python
ticket = "blue"
seats = 0
valid = False
if ticket == "red":
    valid = True
if ticket == "blue":
    valid = True
if valid:
    if seats > 0:
        print("放行")
print(valid)
```
```text
True
```

票有效却没放行。现在用 or 表达任选其一，用 and 表达两项都满足。先让每个中间值都有名字。

```python
ticket = "blue"
seats = 0
valid = ticket == "red" or ticket == "blue"
can_enter = valid and seats > 0
print(valid)
print(can_enter)
```
```text
True
False
```

括号可以把两次比较圈成一个整体。把刚才的 valid 替换成它的右边，得到下一行的形式。先看括号内左边，若已成立就跳过 or 右边。整个括号不成立时又会跳过 and 右边。这叫**短路**。

```python
ticket = "red"
seats = 0
print((ticket == "red" or ticket == "blue") and seats > 0)
```
```text
False
```

怎么证明跳过了？下面的名字 missing 从未赋值。两行却都能正常执行。预测把第一行的 False 换成 True 会在哪儿失败。

```python
print(False and missing)
print(True or missing)
```
```text
False
True
```

## 4　从一句需求写出扣减规则

**先把答案盖住**。输入要记什么？只知道余额无法判断是否跳过，只知道事件又不知道是否已耗尽。于是需要两个变量，事件 event 和余额 left。输出是这一次结束后的余额。先用自然语言写三句：先假定不扣；成功或失败取得扣减资格；有资格且有余额才更新。今天每次运行只处理一件事。

|版本|运行与观察|为什么要改|
|---|---|---|
|[初版](examples/01_one.py)|`python examples/01_one.py` 输出 1|从 2 扣 1，事件是 ok。换成 skip 验证不扣。若换成 error 呢？还缺失败规则。|
|[拆分版](examples/02_split.py)|`python examples/02_split.py` 输出 True、1，各一行|用两个判断设置布尔标志，再嵌套检查余额。error 现在能扣。可逐行观察。|
|[合并版](examples/03_join.py)|`python examples/03_join.py` 输出 1|从拆分版去掉调试输出，用括号合并规则。若不好读，保留拆分版也正确。|

手算合并版。起点 left 是 2，event 是 error。先比较是否 ok 得到 False，继续比较是否 error 得到 True。括号整体成立，检查 2 > 0 成立，才执行扣减。运行到 print 时剩 1。换成 skip 后两次比较都失败，连余额条件都不会求值。

## 5　故障实验：哪组数据能揭露错误？

先试一个与业务无关的反例。非空文本作为条件会被当成真。or 会返回第一个为真的操作数，若都不成立就返回最后一个。只写一个名字不会自动把比较复制过去。

```python
print(False or "blue")
if "blue":
    print("进入")
```
```text
blue
进入
```

再试另一种看起来很像的写法。先算括号里的 or。第一个非空字符串已经为真，所以括号得到的总是 "red"。外层只比较了一次。

```python
color = "blue"
print("red" or "blue")
print(color == ("red" or "blue"))
print(color == "red" or color == "blue")
```
```text
red
False
True
```

迁移到事件。写成 `event == ("ok" or "error")` 会漏掉 error。写成 `event == "ok" or "error"` 又会放过 skip。只测 ok 时两处都看不出来。

运行 `python examples/04_bug.py`。这次没有异常，却在 skip 时扣了一次。先把括号左边替换成它的结果，再读右边到底是比较还是一段非空文字。修复副本，测试 skip 有额度、ok 没额度、error 有额度。另试去掉合并式的括号。and 比 or 先组合，第一项若为真就能绕过余额判断。找一组能把余额变负的输入。

## 6　练习与验收

1. 基础：预测 "8" + "1" 和 int("8") + 1 的结果与类型。
2. 模仿：只在颜色为红或绿、库存大于 0 时减一。先拆后合并。
3. 独立：内容导出仅开放给 owner 与 editor，且剩余页数必须大于零。输入角色和页数文本，输出剩余整数。自行设计能抓住错误 or 的反例，从空白文件写。
4. 排错：修复 04_bug.py，在说明里写明为什么只测 ok 发现不了它。
5. 拓展：加入暂停开关 paused，暂停时两类人都不能导出。先分三条判断，再考虑是否合并。

独写后测两种允许角色、一种陌生角色和零余额。两种写法结果相同且能解释跳过哪一次比较才过关。[练习参考](../../../solutions/lesson-02/README.md)

<details><summary>面试回讲：比较的是类型、顺序还是业务条件？</summary>

- 为什么 "5" + "2" 得到 52？两个操作数都是文本，按顺序拼接，结果仍是文本。考察类型判断。
- 为什么 or 后不能只写 "ok"？非空文本本身成立，即使第一个比较失败仍会进入。考察分支推演。
- 额度为零时，先发请求再不扣费行吗？若规则禁止调用，应在发送之前拦截。只保护计数器仍可能发生真实费用。考察业务执行顺序。

</details>

真实服务的余额必须从可信来源取得，演示只验证单次判断。接下来要连续处理多条数据，我们会在 [03](../lesson-03/README.md) 让程序记住上一轮结果。

## V2 · 让一条失败用例指向一个判断

承接 01 的余额。把角色、暂停、页数分开做真假预测，先解决一个动作，再到 03 处理多条记录。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　非空文本为何能蒙混过关

`python courses/01-python-foundations/lesson-02/independent/steps.py role`

第一条 or 左侧为假，右侧的非空文本被当作真。第二次两边都比较实际角色。把 guest 改成 member 后两种写法都会放行，所以只试允许的身份发现不了问题。

```text
放行
False
```

### 2　先拆出资格，再检查库存

`python courses/01-python-foundations/lesson-02/independent/steps.py guard`

int 先把文本变成数值。拆开的 member 为真，第二行才检查名额，零库存得到 False。最后一行中 and 比 or 结合得紧，左侧 leader 为真便停止，库存检查被绕过。

```text
True
False
True
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-02/README.md#v2)
