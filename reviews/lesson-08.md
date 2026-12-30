# 08｜一条消息怎样经过 HTTP

[讲义](../courses/02-model-api/lesson-08/README.md) · [回归](../courses/02-model-api/lesson-08/test_unit.py) · [参考](../solutions/lesson-08/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　先拆 bytes 与连接对象，再发回环 POST，避免把模拟模型说成真实调用。
2. 工程视角 · 技术正确性　回环服务接收真实请求，另用替身确认超时仍关闭，状态错误优先于坏正文。
3. 讲师视角 · 知识衔接　06 的 loads 接 08 的字节，09 复用 send 和 unpack。
4. 面试官视角 · 就业与面试　要求区分静态超时、未知执行状态和重试风险。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 08`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-08/checks.json) 一致，4 项测试通过。
- 独立实践　实现 action(status)。200 返回 read，401 返回 auth，429 或 503 返回 later，None 代表超时返回 unknown，其余 stop。先写两个独立判断再合并。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

复核返工　独立 AI 复查后修订。副本必须同时复制本机服务模块。

## V2 作者复核｜向本机网关发送一条受限请求

**首版缺口**　原 action 只把数字映射成文本，真实 POST、超时关闭和坏响应优先级全由工作台完成。

1. 学生视角（可理解性 25）　[分步运行](../courses/02-model-api/lesson-08/independent/steps.py)的第一处观察是“为什么字符数不等于传输量”。这里每个汉字编码后占三个字节，limit 约束的是连接实际交出的字节数。不能用解码后的文本长度代替。
2. 工程视角（技术正确性 20、代码与运行 15）　[检查](../courses/02-model-api/lesson-08/independent/check.py)直接执行作答。[负对照](../solutions/lesson-08/mutations.py)覆盖漏读探针字节、超时忘记关闭、先读取鉴权错误页。用 `python -m reviews.independent 08` 复测，[原始输出](evidence/v2/08.txt)区分参考与显式传入文件。后者仍使用教师制作的样本。
3. 讲师视角（知识衔接 15、独立实践 10）　06 的 JSON 输入来自文件，08 换成网络字节。保留类型检查。09 把消息和模型名称放进同一个请求对象。 [空白题](../courses/02-model-api/lesson-08/practice.md)再换条件。增加一种允许空正文的 204 响应。它必须得到独立的无内容结果，200 的空正文依然算格式错误。
4. 面试官视角（就业与面试 10、文档完整性 5）　[复盘](../solutions/lesson-08/README.md#v2)追问。能确认超时请求从未被处理吗？不能。服务端可能已经接收。只读、幂等且有预算时再考虑重试。这里仅关闭连接并交给上层决定。

以上数字为原权重。未据自动运行评分。无提示独写、试学复测、目标系统与正式逐项复核待核。
