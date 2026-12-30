# X01｜两个会话为什么看见同一条消息

仅在需要补这个机制时做。**独写入口**　[给质检员一份可改标签的脱敏副本](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

打开两个客服窗口。只向甲追加 A7，乙的历史必须为空。目标是亲手复现串话，再用新建状态修复。

**进场短任务**　用两个字典各带一个空列表，写一次 append，证明另一边长度仍为 0。能解释共享内层对象时为何失败，可以直接做独立题。[列表操作](../../01-python-foundations/lesson-03/README.md)仅供查漏。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 先区分内容相等和同一对象

变量保存对对象的引用。赋值 b = a 让两个名字指向同一个列表。is 问是不是同一个对象，== 问内容是否相等。列表可变，append 就地追加。copy() 复制外层。把 b.append 换成 b = []，原列表会被谁改动？

[lesson-X01/names.py](../lesson-X01/names.py)　`python lesson-X01/names.py`

```text
['蓝']
True
True
False
```

### 把手指放到真正改变的位置

import 让当前文件能使用一个模块提供的功能。copy 是标准库模块，点号后面是功能名。先分别圈出字典和它指向的列表。浅拷贝只新建外壳，deepcopy 对这里的嵌套数据递归复制。先复制再改 outer，base 也变，deep 不变。

[lesson-X01/nested.py](../lesson-X01/nested.py)　`python lesson-X01/nested.py`

```text
{'colors': ['蓝']}
{'colors': []}
```

### 复现一条串话

把前一步颜色换成消息。模板创建列表一次，两次 copy 都留下同一条引用。停在追加前打印两边 messages 的 is，能在泄漏之前定位问题。不要用真实客户数据。

[lesson-X01/leak.py](../lesson-X01/leak.py)　`python lesson-X01/leak.py`

```text
['A7']
```

### 从生命周期推导修复

需求是每次打开一个空窗口。把创建动作移进函数，每次调用重新计算列表字面量。外部 a、b 分别接收两份状态。若要基于历史创建分支，先确定要复制哪些字段，再决定是否深拷贝。

[lesson-X01/fresh.py](../lesson-X01/fresh.py)　`python lesson-X01/fresh.py`

```text
['A7']
[]
```

## 交给坐席之前

复制整份长历史占用额外内存，也可能复制不该携带的信息。空会话直接新建最容易核对。真实多用户系统还需独立身份与存储权限，本实验只验证进程内对象。

## 合上示例做五个任务

**基础**　为什么两份空列表能相等却不同一？

**模仿**　用 deep 方案修复 leak。

**独立**　实现 branch(history)，输入消息字典列表，返回独立副本。修改副本里某条消息的 tags 列表时原历史必须不变。

**排错**　将 branch 改成仅复制外层，给出最小失败输入。

**拓展**　若只需要全新的空会话，还要复制历史吗？

**验收**　第三题写到 `answers/X01.py`，运行 `python check.py X01 answers/X01.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-X01/README.md) · [本课审查](../../../reviews/lesson-X01.md)

遇到某条历史缺字段时，接 05 练习只隔离坏记录。

## V2 · 一次复制究竟隔开了谁

把 03 的筛选与 04 的函数组合，给后续 10 的历史隔离和 16 的状态副本打基础。先复现共享引用，再决定复制多少。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　外壳独立，标签为何一起变

`python courses/02-model-api/lesson-X01/independent/steps.py shared`

先找到 append 左侧最后一个对象。两份字典地址不同，最后一个列表却相同。修改它，两份字典都能看到。

```text
False True
['待核', '已看']
```

### 2　整批深拷贝仍会保留哪些关系

`python courses/02-model-api/lesson-X01/independent/steps.py batch`

deepcopy 一次调用会记住复制过的对象。源数据与副本隔离了，但因两条记录原来共享列表，副本内部也共享。

```text
[['A']] [['A', 'B']]
```

### 3　两次复制的边界

`python courses/02-model-api/lesson-X01/independent/steps.py each`

每次复制处理各自的对象关系。深层标签可以随意批注，代价是额外内存。先选要交接的字段，减少不必要的复制。

```text
[['A']] [['A', 'B']] [['A']]
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-X01/README.md#v2)
