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

## V2 作者复核｜从原始 JSON 拒绝同名字段和伪空值

**首版缺口**　旧 callback 从已解析字典开始，重复键在进入作答前已经丢失。首版模型实测把空单号生成了字符串 null。

1. 学生视角（可理解性 25）　[分步运行](../courses/02-model-api/lesson-11/independent/steps.py)的第一处观察是“空值与长得像空值的文本”。打印时引号已经消失，类型名能区分 JSON 的 null 和字符串。若把字符串当作只要非空就有效，后续查单会得到错误参数。
2. 工程视角（技术正确性 20、代码与运行 15）　[检查](../courses/02-model-api/lesson-11/independent/check.py)直接执行作答。[负对照](../solutions/lesson-11/mutations.py)覆盖允许数字充当布尔、重复字段取最后一个、宽松接受伪空值、静默忽略越权字段。用 `python -m reviews.independent 11` 复测，[原始输出](evidence/v2/11.txt)区分参考与显式传入文件。后者仍使用教师制作的样本。
3. 讲师视角（知识衔接 15、独立实践 10）　从 09 的回复文本进入校验。10 的提示只约定了希望收到的内容，服务仍须核查。模型判断回电错误可能完全符合类型，留到语义评测。 [空白题](../courses/02-model-api/lesson-11/practice.md)再换条件。增加必填的非负整数 priority，拒绝布尔并保持旧三字段协议可单独使用。用一条缺字段、一条同名覆盖、一条越权建议验证。
4. 面试官视角（就业与面试 10、文档完整性 5）　[复盘](../solutions/lesson-11/README.md#v2)追问。严格校验能保证订单号属于当前账号吗？不能。它能拦住形状错误，无法证明真实订单存在。12 要与可信范围比较，13 再按账号和店铺读库。

以上数字为原权重。未据自动运行评分。无提示独写、试学复测、目标系统与正式逐项复核待核。
