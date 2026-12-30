# G01｜把查单和回执接成两节点图

先把固定查单路径接进真实 LangGraph。模型建议仍由程序构造，便于观察框架究竟替你管理了什么。

**先试写**　只看[独立题](practice.md)，从空文件交付能查不同订单、校验额度、拒绝串单并处理超时的图。能做就直接跑变式。卡在函数传递时回看[04](../../01-python-foundations/lesson-04/README.md)，卡在调用配对时补[15](../lesson-15/README.md)，不会判断何时扣次先做[16](../lesson-16/README.md)。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

TypedDict 给字典键加类型说明，不执行值校验。HumanMessage 把用户文本放进对象。AIMessage 对应助手，ToolMessage 对应执行结果。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-G01/experiment.py`

```text
蓝
human
```

## 先搞清楚为什么要有两种编号

同一张订单上午和下午各查一次。订单号回答“查哪一笔”，调用号回答“这条回执归哪次请求”。只记录订单号，上午超时的迟到回执可能覆盖下午的新结果。把“准备查什么”和“实际读到什么”写成两次更新，才能追到错配发生在哪一步。只有固定单按钮、无需暂停和分支时，一个函数加调用记录就够。改成图要多维护状态字段、连线和执行方式。

先在自提柜小例里把新机制拆开。打开[五个入口](steps.py)，每次只看本行涉及的函数。每条命令都从根目录单独启动，先预测再执行。

|命令|从哪个值开始，哪一步会改变判断|
|---|---|
|`python courses/03-agent-development/lesson-G01/steps.py schema`|station 是已有信息，空柜数盘点后才有。NotRequired 表示键可以暂缺，get 看不到键时给 None。把 True 当作柜数，isinstance 会把它也算进整数，严格判断得到 False。|
|`python courses/03-agent-development/lesson-G01/steps.py messages`|free 表示可用的查询，args 指定东站，r8 是本次编号。先从 tool_calls 取一项，再从 args 取站名。AIMessage 只有建议，ToolMessage 用 tool_call_id 带回 r8。|
|`python courses/03-agent-development/lesson-G01/steps.py bind`|同一个站，早晚两份柜数表。bind 收到表后把内层函数作为返回值交出去。它记住各自那份表，这种保留外部变量的函数称为闭包。morning 再收到状态才查表。输出分别是 3、0。改一份表，验证另一份不变。|
|`python courses/03-agent-development/lesson-G01/steps.py events`|绑定完成的函数只需一个 state 参数，正好可交给框架。updates 只有新增的 capacity，invoke 返回 station 和 capacity。这里实际执行了两次。有调用成本时应选择一种观察方式。|
|`python courses/03-agent-development/lesson-G01/steps.py fail`|慢服务先消耗最后一个名额，再抛出异常。界面只有“待核实”和 0。把减法移到 slow 返回后，重跑，解释为何下次会多获一个名额。|

## 从业务要求推到程序

### 先用一个数看懂图

先预测运行 `python -m workbench.graph_steps tiny` 的结果。打开[分步代码](../../../workbench/graph_steps.py)，只看 Task、plus_one 和 tiny。把 2 写在纸上，调用 plus_one 后本次更新是 `{"number":3}`。StateGraph 保存的是节点与先后关系。把 plus_one 传进去时不加括号，让框架稍后传入状态。START 和 END 只表示边界，不会请求模型。compile 把定义变成可执行对象。stream 按执行顺序给出事件，这里的 list 把它们全部收齐，应看到 `[{'加一': {'number': 3}}]`。与 invoke 的区别是能看到中途哪一步写了什么。

### 暂时关掉调度

运行 `python -m workbench.graph_steps manual`。此处直接调用两个函数。字典的 update 把新键补进原字典，同名键会覆盖，原来没有被点名的键继续留下。先在解释器试 `s = {"a": 1, "b": 2}`，再分行执行 `s.update({"b": 0})` 和 `print(s)`。a 应仍为 1。回到任务，输入 code 和 left，第一步只补 request，第二步补 reply 并覆盖 left。若把第一步直接赋给 state，下一步连 left 都取不到。

|时刻|状态中新增或变化的内容|谁负责|
|---|---|---|
|收到任务|A7、额度 1|入口|
|形成建议|request 中有 c1 和参数字典|propose，不读订单|
|获得结果|reply 携带 c1 和未发货，额度 0|query 调用只读工具|

### 让框架接手并逐步打印

运行 `python -m workbench.graph_steps trace`。同一个编号应同时出现在建议和回执。只换成 B2，仍有回执，内容变成不可查询。任务开始时额度为 1，建议不扣费，真正读取后变 0。把上表与 trace 输出对齐，再运行完整入口观察最终状态。

先只写 propose 和 query 两个普通函数。plan 读 code，给出调用 c1。LangChain 的 args 已是字典，不能再 loads。StructuredTool 从带注解的现有函数推导参数，invoke 交给 status。read 只更新 reply 和 left，未返回的 code 由框架保留。START 和 END 是虚拟端点，add_edge 定顺序，compile 生成可运行图，invoke 输入初值。预期 c1 未发货 0。

[本课实现](../../../workbench/first_graph.py)　`python -m workbench.first_graph`

**故障实验**　运行 `python -c "from workbench.first_graph import build; build().invoke(dict(left=0,code='A7'))"`，预期在调用工具前抛出 ValueError。分清失败发生在计划还是读取。上面的教学图使用固定 c1，默认建议由自己的代码生成，不能直接信任来自外部的建议。独立题把调用编号和只读函数交给调用方，要求再核对一次建议。

**交付边界**　固定身份仅供本地练习，工具不暴露任意账号参数。15 的原始协议与这里的消息对象不可直接混用。

## 独立交付

1. 基础　哪些键由 plan 新增？
2. 模仿　把编号换为 B2。
3. 独立　按[独立题契约](practice.md)交付自己的状态、建议节点、读取节点和图。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　把人工构造的消息接到 18 的真实结果。

把第 3 题写入 `answers/G01.py`，运行 `python -m reviews.workshop G01 answers/G01.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-G01/README.md) · [技术复核](../../../reviews/lesson-G01.md)

S03 把固定边改成条件路由。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 S03](../lesson-S03/README.md)
