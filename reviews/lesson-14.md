# 14｜给模型两种选择，逐层读回工具请求

[讲义](../courses/03-agent-development/lesson-14/README.md) · [实验](../courses/03-agent-development/lesson-14/experiment.py) · [断言](../courses/03-agent-development/lesson-14/regression.py) · [项目模块](../workbench/protocol.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　OpenAI 官方 SDK 把消息封装成对象。沿用 11 的 model_dump，exclude_none=True 省去缺省空值。这一步只实例化消息，不请求网络。
2. 工程视角 · 技术正确性　结构说明不能替代程序校验。额外参数、未知名和越权留给分发器，调用编号只在本次会话内使用。
3. 讲师视角 · 知识衔接　接[第 15 课](../courses/03-agent-development/lesson-15/README.md)跑通一次执行和回执，再给调用加上限。
4. 面试官视角 · 就业与面试　为什么 SDK 解析成功还需审查？消息模型不能决定店铺权限。追问缺参时怎么办，先澄清，不能发起查询。

- 代码与运行　`python -m reviews.workshop 14` 核对实验输出和 2 组断言。测试覆盖 `pair`、`shape`。
- 独立实践　[分离参考](../solutions/lesson-14/legacy.py)验证如下任务。写 fresh(messages)，检查每条助手消息的请求结构，未知工具、重复编号或坏结构返回 False，全通过返回 True。
- 文档完整性　入口含运行路径与可证伪的故障实验。把 tool_calls 改成空列表或两项。此路由每轮只处理一个建议，数量错误在访问下标前停止。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。

## V2 作者复核｜拆开助手消息，拒绝重复编号和假参数

**首版缺口**　旧 fresh 只测有无 order_id，缺少值类型、重名键、字段夹带、同单多次合法查询和未知容器测试，且解析借用了 read。

1. 学生视角（可理解性 25）　[分步运行](../courses/03-agent-development/lesson-14/steps.py)的第一处观察是“工具名藏在哪一层”。列表允许多个建议。这里的 r3 用来匹配回执，arrival 才是动作。去掉外层方括号后数据变成字典，不能继续按位置取值。先查容器，再查数量，最后才取第一项。
2. 工程视角（技术正确性 20、代码与运行 15）　[检查](../courses/03-agent-development/lesson-14/check.py)直接执行作答。[负对照](../solutions/lesson-14/mutations.py)覆盖忽略复用编号、同名键后者覆盖、允许附带身份、默认取多项的首个、送达也查发货。用 `python -m reviews.workshop 14` 复测，[原始输出](evidence/v2/14.txt)区分参考与显式传入文件。后者仍使用教师制作的样本。
3. 讲师视角（知识衔接 15、独立实践 10）　13 的 lookup 接收可信账号与字段。现在把不可信的助手建议转换成这两个只读字段之一，身份仍由服务端给出。15 再组装可追踪的回执。 [空白题](../courses/03-agent-development/lesson-14/practice.md)再换条件。允许同一消息提出两个不同字段的查询，要求先全部验证再交给执行层。补测两个请求共用编号及第二条坏参数时的零调用。
4. 面试官视角（就业与面试 10、文档完整性 5）　[复盘](../solutions/lesson-14/README.md#v2)追问。限制了工具名还需要防什么？授权应在真实读取点完成。解析通过的单号可能属于另一账号，调用编号也无法替代订单归属验证。

以上数字为原权重。未据自动运行评分。无提示独写、试学复测、目标系统与正式逐项复核待核。
