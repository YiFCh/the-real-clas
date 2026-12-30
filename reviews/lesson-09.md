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
