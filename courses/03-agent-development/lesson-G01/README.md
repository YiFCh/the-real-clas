# G01｜把查单和回执接成两节点图

先把固定查单路径接进真实 LangGraph。模型建议仍由程序构造，便于观察框架究竟替你管理了什么。

**先试写**　写 show(code)，调用 build 后返回 [回执编号, 文本, 剩余额度]，初始额度 1。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

TypedDict 给字典键加类型说明，不执行值校验。HumanMessage 把用户文本放进对象。AIMessage 对应助手，ToolMessage 对应执行结果。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-G01/experiment.py`

```text
蓝
human
```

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

**故障实验**　先把 left 改成 0。若删掉 query 前的检查就会多执行一次。

**交付边界**　固定身份仅供本地练习，工具不暴露任意账号参数。15 的原始协议与这里的消息对象不可直接混用。

## 独立交付

1. 基础　哪些键由 plan 新增？
2. 模仿　把编号换为 B2。
3. 独立　写 show(code)，调用 build 后返回 [回执编号, 文本, 剩余额度]，初始额度 1。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　把人工构造的消息接到 18 的真实结果。

把第 3 题写入 `answers/G01.py`，运行 `python -m reviews.workshop G01 answers/G01.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-G01/README.md) · [技术复核](../../../reviews/lesson-G01.md)

S03 把固定边改成条件路由。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 S03](../lesson-S03/README.md)
