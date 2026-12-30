# S01｜两次只读查询何时可以一起等

**独写入口**　[同时取两个只读结果，保住成功的一路](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

工单已经过授权并由坐席确认。界面要同时展示订单摘要和物流摘要，两路彼此独立。观察串行与并发的执行顺序，避免把等待时间算成计算能力。

**进场短任务**　画出先等订单再等物流的顺序。若不清楚把函数作为参数交出去和立刻调用的区别，先做 [12 的 call](../lesson-12/call.py)。

按[运行指南](../README.md)进入 `courses/02-model-api`。下方每步先预测再运行，遇到陌生机制才做对应变式。

### 从一条暂停的动作开始

async def 定义协程函数。调用它会产生可等待的协程对象，此时函数体还未执行。asyncio.run 建立事件循环，负责调度并等待它结束。await 在协程内等待结果。sleep(0) 主动交还执行机会，当前没有其他任务时很快回来。每个协程对象只能完整等待一次。

[lesson-S01/pause.py](../lesson-S01/pause.py)　`python lesson-S01/pause.py`

```text
只得到协程
开始
继续
7
```

### 先让两次操作各自留下证据

顺序写两个 await，第一条已经结束才创建第二条。gather 将两条协程交给事件循环并等待结果，甲暂停时乙可以开始。这里固定本课默认调度与让出点，实际完成先后取决于响应速度。gather 的结果仍按传入顺序对应。

[lesson-S01/pair.py](../lesson-S01/pair.py)　`python lesson-S01/pair.py`

```text
['进甲', '出甲', '进乙', '出乙']
['进甲', '进乙', '出甲', '出乙']
['甲', '乙']
```

### 制造一次阻塞

time.sleep 暂停当前线程，事件循环也无法继续。把它换成 await asyncio.sleep(0.01)，再看“另一条”能否出现在中间。仅给同步请求外面加 async def 也会遇到同样问题。

[lesson-S01/blocking.py](../lesson-S01/blocking.py)　`python lesson-S01/blocking.py`

```text
占用
释放
另一条
```

### 把读操作接到同一笔业务

把 A7 传给两条模拟只读操作。分别等待约 20 和 10 毫秒，串行理论约 30，并发理想约 20，另有调度成本。物流先完成，也仍在列表第二项。两者只返回标记，不会查到真实交易。

[support/lookups.py](../support/lookups.py)　`python -m support.lookups`

```text
['订单 A7', '物流 A7']
['订单 A7', '物流 A7']
```

## 交给坐席之前

在 demo 内复用 [09 的计时方法](../lesson-09/clock.py)，把开始时间放在每次 await 前，拿到结果就记录差值。两版各测三次，保留原始值。不要写死毫秒数判断正确性，测试使用重叠证据。若第二路必须使用第一路给的授权，不能同时发起。同步的 08 网络库会阻塞循环，本实验绝不把它伪装成异步客户端。参见 [asyncio 官方任务文档](https://github.com/python/cpython/blob/3.14/Doc/library/asyncio-task.rst)。

## 合上示例做五个任务

**基础**　one() 与 asyncio.run(one()) 各得到什么？

**模仿**　把物流改成更慢的操作，验证列表次序。

**独立**　写 async def join(left, right)，参数是两个无参协程函数，同时启动并按传入顺序返回两项结果的列表。

**排错**　修复 blocking，解释为何另一个任务提前了。

**拓展**　若物流要用订单查询返回的快递单号，应如何排列？

**验收**　第三题写到 `answers/S01.py`，运行 `python check.py S01 answers/S01.py`。除通过用例外，交一组自选反例，解释修复前后第一处差异。

[参考与追问](../../../solutions/lesson-S01/README.md) · [本课审查](../../../reviews/lesson-S01.md)

S02 在同一组只读请求上增加并发上限、超时和取消。

## V2 · 不用固定耗时证明并发

12 保证一次调用能停止。这里引入两个独立等待。取消操作可先查 S02 的取消示例，再回到本题验证外层取消。

[打开分步程序](independent/steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　创建协程与真正启动的间隔

`python courses/02-model-api/lesson-S01/independent/steps.py overlap`

read() 产生一个要等待的对象。函数体在 await 推动它时才执行。若顺着写两次 await，第一次没有返回前，第二次还没有启动。

```text
已创建
执行
3
```

### 2　不用猜机器快慢也能观察重叠

`python courses/02-model-api/lesson-S01/independent/steps.py event`

Event 像一盏初始熄灭的信号灯。第一路要等第二路调用 set 才能继续。如果改成顺序等待，第一路会卡住。gather 按传入顺序返回，完成先后不改位置。

```text
['第一路', '第二路']
```

### 3　把已知故障转成局部缺失

`python courses/02-model-api/lesson-S01/independent/steps.py partial`

外层接收函数，在自己的 try 内等待。只吃掉约定的超时，程序缺陷和外层取消仍要交给调用者。不能把超时解释成无库存。

```text
None
```

取消是调用方在结果返回前放弃等待。asyncio 会把 CancelledError 传入正在等待的协程。处理资源的代码放在 finally 中，结束后让取消继续向外传递。接着运行 [S02 的取消实验](../lesson-S02/README.md)。

[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-S01/README.md#v2)
