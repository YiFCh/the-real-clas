# 05｜一条坏工单不能吞掉整批记录

仅在需要补这个机制时做。**独写入口**　[分行核销工时并留下可重放的错误清单](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

交班时统计已解决工单分钟数。状态缺失、分钟写错都要保留原始行号，后续有效行继续计入。只接受非负的十进制分钟文本，数据源保证每行是字典。

**进场短任务**　写两条记录，一条缺 minutes，另一条为文本 x。能分别抓到两类错误并保留行号，就用独立题验证。需要时回看[类型转换](../../01-python-foundations/lesson-02/README.md)。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 先触发，再区分错误

先在副本单独运行 print(int({}["n"]))，读回溯 Traceback 最后一行的 KeyError，再向上找文件和具体行。改为 int("x") 变成 ValueError。try 试运行缩进内容，抛错后只执行匹配的 except。把 try 放进循环，每一轮都有自己的恢复机会。

[lesson-05/trace.py](../lesson-05/trace.py)　`python lesson-05/trace.py`

```text
缺键
坏数字
2
```

### 把假设写成可验证的规则

isinstance 问类型，not 取反。isdecimal 检查非空且全部是十进制数字。raise 主动报告错误，as 给异常对象起名，str 取可显示文字。assert 断言要求表达式成立，改 7 为 8 看 AssertionError。断言可能随优化关闭，业务拒绝用显式判断。

[lesson-05/guard.py](../lesson-05/guard.py)　`python lesson-05/guard.py`

```text
类型
```

### 先写最短成功路径

暂停。把输入前面插入 {}。旧版在第一条就终止。若把 try 放在整个循环外，能否仍然取到原来的 4？需要先想清恢复点，再看下一步。

[lesson-05/count.py](../lesson-05/count.py)　`python lesson-05/count.py`

```text
4
```

### 区分入口和复用

Python 把直接启动的文件叫 __main__，用特殊变量 `__name__` 保存它。if 下的演示只在直接启动时运行。06 会把文件作为模块导入，到时这个名字就变成模块名，演示不会跟着执行。

[entry.py](entry.py)　`python lesson-05/entry.py`

```text
__main__
直接启动
```

### 让函数交付两类结果

调用方提供 rows。第 1 行从 1 开始计数，先查 state，非 done 不读取分钟。缺字段时追加行号而不改 total。分钟文本通过才累加。函数在循环外返回两个字段，运行下面的演示核查。

[support/totals.py](../support/totals.py)　`python -m support.totals`

```text
{'total': 4, 'errors': [[2, '缺键'], [3, '坏数字']]}
```

## 交给坐席之前

实测第 2、3 行失败后第 1 行的 4 仍保留。再加第 4 行 done、分钟为 6，应该变成 10。未知状态本例统一跳过，正式导入时应另行核对允许的状态。只保存行号和类别，日志不记录原文。

## 合上示例做五个任务

**基础**　空批次的 total 是多少？

**模仿**　在错误行后加正常行，验证仍会计入。

**独立**　实现 invalid(rows)，输入字典列表。仅对 state 为 done 的记录检查 minutes。返回缺 state 或应检查但缺 minutes、非文本或非十进制数字的行号列表，从 1 开始。

**排错**　将 count 输入换成三条 state 为 done 的记录，分钟依次为 "4"、"x"、"6"。在整个循环外包 try，验证第三行没执行。再把处理移到循环内，比较得到 4 还是 10。

**拓展**　若 cancelled 缺分钟，是否报错？

**验收**　第三题写到 `answers/05.py`，运行 `python check.py 05 answers/05.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-05/README.md) · [本课审查](../../../reviews/lesson-05.md)

下一步 06，把同一个函数接到一份能复现问题的 JSON 文件。

## V2 · 从一次转换走到整批错误分流

继承 04 的调用与返回，先约定能接受的文本再做转换。06 的文件入口需要把整份文件无法解码和单行校验失败分开。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　可转换不等于符合约定

`python courses/02-model-api/lesson-05/independent/steps.py types`

True 可以转成 1。isdecimal 接受全角数字，isascii 检查字符是否都属于 ASCII。接口只接收半角数字时要分别检查，先确认是字符串才能调用这些方法。

```text
1 3
True False
True True
```

### 2　先检查再转换，避免多报

`python courses/02-model-api/lesson-05/independent/steps.py order`

elif 只有前一个条件为假才会检查，else 只接住剩下的情况。先限制长度可避免超长数字触发解释器的整数转换限制。

```text
非数字
太长
3
9
```

### 3　一条报错之后怎样继续

`python courses/02-model-api/lesson-05/independent/steps.py resume`

第 2 次取键失败，total 仍保留 3。处理完 KeyError，循环进入第 3 行。若把整个循环放进 try，遇错会直接走到循环之后。

```text
缺键 2
11
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-05/README.md#v2)
