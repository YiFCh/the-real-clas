# 12｜把失败分流，交付一份可核对的草稿

[讲义](../courses/02-model-api/lesson-12/README.md) · [回归](../courses/02-model-api/lesson-12/test_unit.py) · [参考](../solutions/lesson-12/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　把函数值、次数与首个故障分开。两个 503 的日志显示终点。
2. 工程视角 · 技术正确性　测试越权不返回正文、六类异常、网络替身全链路与零预算零调用。
3. 讲师视角 · 知识衔接　从 08–11 复用真实模块，重放与联网预算分开。
4. 面试官视角 · 就业与面试　说明收费接口、写入及只读重试差异。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 12`。Linux Python 3.12、3.14 的 6 个程序输出与 [checks.json](../courses/02-model-api/lesson-12/checks.json) 一致，6 项测试通过。
- 独立实践　实现 once_more(fetch)，fetch 无参数，每次返回状态码，超时抛 TimeoutError。仅首次 503 或超时再试一次，返回两次以内遇到的状态列表，超时位置用字符串 timeout。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

复核返工　独立 AI 复查发现 True 误触发调用，浮点 1.0 会使 range 报错。现对九组非法预算验证零调用。空白订单号独立归为字段非法。
