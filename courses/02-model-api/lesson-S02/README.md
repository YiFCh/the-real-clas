# S02｜限制并发，超时和取消都要还名额

**独写入口**　[交付可取消的限流批量读取器](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

坐席批量预览三笔已授权工单。上游最多允许两个请求同时在途。某笔超时后，排队的下一笔仍能启动。证明限制的是实际执行区间。

**进场短任务**　解释 [S01](../lesson-S01/README.md) 的 gather 为什么能让两条查询交错。分不清创建和运行时先重复 pause 小实验。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 手动借还一次，再缩短写法

Semaphore 是计数信号量。初值 1，acquire 没有名额时等待，拿到就减一。locked 为真表示无法立即取得名额。release 归还一个。和 06 的 with 类似，async with 进入时可以异步等待，退出时负责释放，抛错也会释放。

[lesson-S02/slot.py](../lesson-S02/slot.py)　`python lesson-S02/slot.py`

```text
True
False
True
False
```

### 给一次等待设期限

wait_for 等待一个操作，超过给定秒数会尝试取消它，并等待取消处理完成，然后报告 TimeoutError。因此真实返回可能比这个期限更晚。不要把另一个同步函数的阻塞当成可取消等待。

[lesson-S02/timeout.py](../lesson-S02/timeout.py)　`python lesson-S02/timeout.py`

```text
超时
```

### 有人关掉了预览窗口

create_task 把协程安排成可独立调度的任务。主动让出一次，让 wait 进入 try。cancel 请求取消，下一次可中断的等待点触发 CancelledError。由外层调用者确认结束。内部 finally 只清理，不伪造成功。

[lesson-S02/cancel.py](../lesson-S02/cancel.py)　`python lesson-S02/cancel.py`

```text
清理
调用者收到取消
```

### 先手算一次峰值

字典的键也能作为赋值目标。active 进入时加一，离开减一。peak 仅在新的 active 更大时更新。几个协程共享这一份统计表，更新过程中不要插入 await。

[lesson-S02/peak.py](../lesson-S02/peak.py)　`python lesson-S02/peak.py`

```text
{'active': 0, 'peak': 1}
```

### 让三个任务共用同一个限制

调用方创建一把 gate 和一份 stats。前两笔进去，第三笔在入口等待，active 依次达到 1、2。待一笔退出，第三笔取得名额。即使走 return 或收到取消，也先执行 finally，再退出 async with。fetch 是 S01 的异步只读函数，必须拿到名额后再启动。

[support/limited.py](../support/limited.py)　`python -m support.limited`

```text
['订单 A7', '订单 B2', '订单 C3']
{'active': 0, 'peak': 2}
```

## 交给坐席之前

只限制此事件循环中共享同一个 gate 的操作。每个任务单独新建信号量将没有全局约束。等待名额的时间未计入单次请求超时。若要限制从排队到返回的总时长，可在外层给 limited 再套 wait_for。并发上限也不等于每分钟请求上限。S01 使用的本地等待可以取消，但取消本地网络等待不保证远端停止。参见 [Python 信号量文档](https://github.com/python/cpython/blob/3.14/Doc/library/asyncio-sync.rst)。

## 合上示例做五个任务

**基础**　给三个任务各一把大小为一的 gate，最多几条能一起进入？

**模仿**　把共享名额改为 1，预测 peak。

**独立**　实现 async def guarded(gate, fetch, seconds)，fetch 为无参协程函数。取得名额后才开始限时，超时返回 timeout，外部取消和其他异常继续传递。所有路径都要归还名额。

**排错**　把 release 移到正常返回之后，说明第二笔为何会卡住。

**拓展**　如何验证取消一个等待名额的任务不会多还一个名额？

**验收**　第三题写到 `answers/S02.py`，运行 `python check.py S02 answers/S02.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-S02/README.md) · [本课审查](../../../reviews/lesson-S02.md)

完成阶段任务后，13 将把本地只读标记换成有明确授权边界的订单工具。

## V2 · 从每个请求到整批共享的上限

从 S01 的两路并发扩展到多笔任务。用 06 的资源生命周期解释 async with。再进入 13，限制并发不负责限定数据权限。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　到底有几个信号量

`python courses/02-model-api/lesson-S02/independent/steps.py gate`

进入 async with 时已借走一个名额。临时新建的信号量仍可进入，因为它根本没参与计数。共享对象必须创建在每项任务之外。

```text
True
False
False
```

### 2　怎样把一组等待对象交给调度器

`python courses/02-model-api/lesson-S02/independent/steps.py batch`

星号把列表展开成多个位置参数，等价于分别给 gather 三个协程。三次调用返回互相独立的协程，按输入位置取回结果，重复编号仍保留。

```text
[5, 8, 5]
```

### 3　谁先开始倒计时

`python courses/02-model-api/lesson-S02/independent/steps.py timeout`

先取得名额，进入后等待永远不会点亮的事件。到期取消等待，捕获异常时仍在上下文内，退出后才释放。把限时放在外层会连排队一起计时。

```text
超时 True
退出 False
```



[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-S02/README.md#v2)
