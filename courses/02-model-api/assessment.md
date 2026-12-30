# 阶段交付｜给坐席增加“需回电”

用[项目运行指南](README.md)准备解释器。所有命令在 courses/02-model-api 下执行，输入全部合成。客户“请回电”会影响坐席下一步动作，系统只标记草稿，不拨号、不落库。

## 先验收现有行为

```powershell
python -m support.desk
python -m support.replay_cases
python -m support.benchmark
```

第一条通过 12 的处理器，终点是待人工确认。第二条读取 [cases.json](cases.json)。[重放入口](support/replay_cases.py)把问题按 10 的约定交给 messages 和 payload，看见的 answer 是预先写好的模拟响应，绝不会据此判断真实模型答对率。上层 JSON 的 answer 是字符串，所以内部双引号写作 `\"`。换一句问题并不会使固定答案自动改变。

|编号|预期|首先核对什么|
|---|---|---|
|A|待人工确认|草稿字段与服务端范围都匹配|
|B|范围不符|当前只允许 A7，响应试图提交 B2|
|C|待澄清|明确承认没有订单号|
|D|缺字段|缺少必填意图|
|E|内容格式错误|候选是普通文本|
|F|字段非法|出现未授权的动作名|
|G|响应异常|助手给出空串|

**现场改一处**　复制 cases.json 为 answers/cases.json。将 B 中的订单号 B2 换成 A7，先不改预期。运行 `python -m support.replay_cases answers/cases.json`，预期 6/7。先解释原因，再同步修改期望。主样本应保持 7/7。

第三条运行[两路只读计时](support/benchmark.py)。measure 接收 serial 或 parallel 函数，每次只跑 A7，各三轮。记录两版原始毫秒数、返回顺序与异常值。再运行 `python check.py S02`，用峰值和取消后的行为解释为何有时两路能重叠但总耗时仍抖动。这里没有接实际订单系统。

## 独立开发题

在 answers/stage.py 从空白开始。先画出收到的 packet 怎么变成文本、字典和草稿。可以导入已经学过的 support 模块，不能改验收器。对输出状态先手写两个反例。以下表格是交付契约。

|接口|输入与输出|
|---|---|
|prepare(question)|返回只有 system、user 两项的消息列表。保留原问题，要求提取 order_id、intent 和布尔字段 needs_callback。仅在原话明确要求电话回访时为 true，明确拒绝或没有要求填 false。|
|review(packet, allowed)|接收 08 的响应包与可信的本次订单号。401 或 403 返回 `{"state":"访问拒绝"}`，其他非 200 返回传输失败。拒绝与错误只返 state。200 按 12 分流，但要使用新三字段协议。|
|三字段协议|沿用 11 的严格字段约束。needs_callback 必填，类型名 bool，不能用 1 或字符串替代布尔值。单号为 null 需澄清，未授权不得返回草稿。只有待人工确认才返回 draft，保留三个字段。|

```powershell
python stage_check.py answers/stage.py
```

核对时先看第一个失败的实际输入。5 项检查通过后，独立补交以下证据。

- “请回电”“不要回电”“发货了吗”三条消息的完整输入和候选文本，明确标记手写模拟或真实服务。模拟可验证程序能否保留布尔值，不能证明模型能读懂否定词。
- 访问拒绝、坏 JSON、缺字段各一条。解释哪个层次失败、最多发几次、哪条绝不能透露订单。
- 计时对照和一次取消后的继续执行证据。若把并发上限改成 1，先预测再运行。
- 临场变式，新增“回电时间段”仅在确实需要回电时允许出现。先写反例和判断顺序再动手。

<details><summary>仅卡住时看提示</summary>

复用 10 的消息列表，严禁把用户文字升格为系统指令。先扩展 11 的 Draft，再回看 12 的 inject 实验，思考哪些判断与新字段无关。输入 packet 的 body 是接口外层响应，不能直接当作三字段字典。

</details>

[独写后查看分离参考](../../solutions/stage-02/README.md) · [阶段复核](../../reviews/stage-02.md)

## V2 独立交接

在仓库根分别完成 [07 配置](lesson-07/practice.md)、[08 报文](lesson-08/practice.md)、[09 往返](lesson-09/practice.md)、[10 历史](lesson-10/practice.md)、[11 严格解析](lesson-11/practice.md)、[12 分流](lesson-12/practice.md)、[S01 双路](lesson-S01/practice.md)、[S02 限流](lesson-S02/practice.md)。全部保存到根目录 answers，执行 `python -m reviews.stages 2 answers`。这是实际回环 HTTP 加固定模型数据，另做 [X02](lesson-X02/practice.md) 控制变量实验。现场改变一项业务条件，如同账号转工单后旧号不得进入模型。先复现一次错误，再补一条能拦住它的测试，指出第一条错误消息来自哪里。
