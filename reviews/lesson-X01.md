# X01｜两个会话为什么看见同一条消息

[讲义](../courses/02-model-api/lesson-X01/README.md) · [回归](../courses/02-model-api/lesson-X01/test_unit.py) · [参考](../solutions/lesson-X01/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　只比较两个字典会掩盖泄漏。names 先对照 is 与 ==。
2. 工程视角 · 技术正确性　leak 复现乙收到 A7，fresh 保持乙为空，测试另改内层 tags。
3. 讲师视角 · 知识衔接　先追到列表再选复制策略，后续 10 复用会话隔离。
4. 面试官视角 · 就业与面试　要求说明空会话与有历史分支的内存取舍。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py X01`。Linux Python 3.12、3.14 的 4 个程序输出与 [checks.json](../courses/02-model-api/lesson-X01/checks.json) 一致，2 项测试通过。
- 独立实践　实现 branch(history)，输入消息字典列表，返回独立副本。修改副本里某条消息的 tags 列表时原历史必须不变。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

## V2 作者复核｜给质检员一份可改标签的脱敏副本

**首版缺口**　旧题只要求对 history 做 deepcopy，未检查多份副本双向隔离，也没有区分复制数据与准许携带哪些字段。

1. 学生视角（可理解性 25）　[分步运行](../courses/02-model-api/lesson-X01/independent/steps.py)的第一处观察是“外壳独立，标签为何一起变”。先找到 append 左侧最后一个对象。两份字典地址不同，最后一个列表却相同。修改它，两份字典都能看到。
2. 工程视角（技术正确性 20、代码与运行 15）　[检查](../courses/02-model-api/lesson-X01/independent/check.py)直接执行作答。[负对照](../solutions/lesson-X01/mutations.py)覆盖只复制最外层、转交内部备注、跨会话携带正文。用 `python -m reviews.independent X01` 复测，[原始输出](evidence/v2/X01.txt)区分参考与显式传入文件。后者仍使用教师制作的样本。
3. 讲师视角（知识衔接 15、独立实践 10）　把 03 的筛选与 04 的函数组合，给后续 10 的历史隔离和 16 的状态副本打基础。先复现共享引用，再决定复制多少。 [空白题](../courses/02-model-api/lesson-X01/practice.md)再换条件。增加对回访员的交接模式，只允许带标签，不带正文。用两份不同副本演示一处修改绝不会改变另一处。
4. 面试官视角（就业与面试 10、文档完整性 5）　[复盘](../solutions/lesson-X01/README.md#v2)追问。这是否能作为身份验证？不能。session 由调用方给出，真实服务要先鉴权和确认作用域。即使副本完全独立，错误传递正文照样泄露。

以上数字为原权重。未据自动运行评分。无提示独写、试学复测、目标系统与正式逐项复核待核。
