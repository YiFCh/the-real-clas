# 09｜从客服原话到第一次模型调用

[讲义](../courses/02-model-api/lesson-09/README.md) · [回归](../courses/02-model-api/lesson-09/test_unit.py) · [参考](../solutions/lesson-09/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　sample 从内向外组装，再让 reply 反向读取，计时单练。
2. 工程视角 · 技术正确性　替身核对一次 HTTPS 请求、正文无凭据、缺密钥零连接、非 stop 拒绝。
3. 讲师视角 · 知识衔接　08 返回的字节在 unpack 转为字典，再由协议层判定。
4. 面试官视角 · 就业与面试　能解释调用成功、有效回复与真实业务事实的差异。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 09`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-09/checks.json) 一致，4 项测试通过。
- 独立实践　实现 first_text(data)，输入字典，按本课单文本协议返回首个有效回复的去空白文本。仅检查第一项，空列表、格式错误、非助手、截断或空文本返回 None。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

复核返工　独立 AI 复查后修订。补空列表真值，先拆 request、unpack、reply 再合并。

## V2 作者复核｜封装一次可核对成本的消息请求

**首版缺口**　旧参考把解析全部交给 support.protocol.reply，HTTP 请求、模型名与计时未经过学员作答。

1. 学生视角（可理解性 25）　[分步运行](../courses/02-model-api/lesson-09/independent/steps.py)的第一处观察是“外层如何决定调用时刻”。这里用事件数当模拟时钟，差值 2 并非实测延迟。send 接收的是动作参数，传给它的函数只应出现一次，否则同一问题会发出两遍。
2. 工程视角（技术正确性 20、代码与运行 15）　[检查](../courses/02-model-api/lesson-09/independent/check.py)直接执行作答。[负对照](../solutions/lesson-09/mutations.py)覆盖丢失实际模型版本、缺用量补零、把布尔值计入成本、接受截断。用 `python -m reviews.independent 09` 复测，[原始输出](evidence/v2/09.txt)区分参考与显式传入文件。后者仍使用教师制作的样本。
3. 讲师视角（知识衔接 15、独立实践 10）　由 07 选择目标、08 处理连接。本层只构造协议并核对返回。X02 看同样请求为何可能得到不同文本，11 再核查文本中的业务字段。 [空白题](../courses/02-model-api/lesson-09/practice.md)再换条件。新增独立的输入和输出 token 记录。缺其中一项时保留缺失，不凭总数编造其余分类。
4. 面试官视角（就业与面试 10、文档完整性 5）　[复盘](../solutions/lesson-09/README.md#v2)追问。为什么请求 model 和响应 model 不一定相同？请求可能使用别名，服务返回的实际版本才是回放线索。即使版本相同也不能把候选文本当订单事实。

以上数字为原权重。未据自动运行评分。无提示独写、试学复测、目标系统与正式逐项复核待核。
