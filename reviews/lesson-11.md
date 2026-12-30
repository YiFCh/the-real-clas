# 11｜把模型文本变成可拒绝的工单草稿

[讲义](../courses/02-model-api/lesson-11/README.md) · [回归](../courses/02-model-api/lesson-11/test_unit.py) · [参考](../solutions/lesson-11/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　hint 与 classes 分别拆开注解、继承，fields 先练颜色后用订单。
2. 工程视角 · 技术正确性　手写版放过 approved，严格版拒绝。另测布尔值误转换和缺字段位置。
3. 讲师视角 · 知识衔接　将 10 的自然语言变成协议，12 处理业务边界。
4. 面试官视角 · 就业与面试　区分字段、权限和空值的真实含义。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 11`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-11/checks.json) 一致，3 项测试通过。
- 独立实践　实现 callback(data)，在 Draft 上新增必填布尔字段 needs_callback。合法返回三字段字典，坏字段、额外键、空白单号或缺字段返回 None。允许订单号为 None，字符串 true 和数字 1 都不能充当布尔值。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。
