# S02｜限制并发，超时和取消都要还名额

[讲义](../courses/02-model-api/lesson-S02/README.md) · [回归](../courses/02-model-api/lesson-S02/test_unit.py) · [参考](../solutions/lesson-S02/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　先手动 borrow/release，再引入异步上下文，峰值更新单独运行。
2. 工程视角 · 技术正确性　5 个任务共享 2 个名额，测试取消执行者、取消排队者、超时后再进及其他异常。
3. 讲师视角 · 知识衔接　S01 接实际任务，06 的 with 引出 async with。
4. 面试官视角 · 就业与面试　能解释排队等待不在超时内，多进程需额外协调。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py S02`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-S02/checks.json) 一致，5 项测试通过。
- 独立实践　实现 async def guarded(gate, fetch, seconds)，fetch 为无参协程函数。取得名额后才开始限时，超时返回 timeout，外部取消和其他异常继续传递。所有路径都要归还名额。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

## V2 作者复核｜交付可取消的限流批量读取器

**首版缺口**　旧 guarded 的单路取消已有实测，但峰值测试只调用 support.limited，不能确认学员会在批量任务之间共享名额。

1. 学生视角（可理解性 25）　[分步运行](../courses/02-model-api/lesson-S02/independent/steps.py)的第一处观察是“到底有几个信号量”。进入 async with 时已借走一个名额。临时新建的信号量仍可进入，因为它根本没参与计数。共享对象必须创建在每项任务之外。
2. 工程视角（技术正确性 20、代码与运行 15）　[检查](../courses/02-model-api/lesson-S02/independent/check.py)直接执行作答。[负对照](../solutions/lesson-S02/mutations.py)覆盖每路自建名额、布尔容量误通过、吞掉非超时异常。用 `python -m reviews.independent S02` 复测，[原始输出](evidence/v2/S02.txt)区分参考与显式传入文件。后者仍使用教师制作的样本。
3. 讲师视角（知识衔接 15、独立实践 10）　从 S01 的两路并发扩展到多笔任务。用 06 的资源生命周期解释 async with。再进入 13，限制并发不负责限定数据权限。 [空白题](../courses/02-model-api/lesson-S02/practice.md)再换条件。将信号量改由调用者提供，让两批同时共用一份额度。验证合计峰值和取消其中一批后的另一批结果。
4. 面试官视角（就业与面试 10、文档完整性 5）　[复盘](../solutions/lesson-S02/README.md#v2)追问。控制同时运行数就能装下无限队列吗？不能，gather 仍会为长列表准备许多待执行对象。长批次应考虑分批或有界队列。多个进程各自限流也不能代表全局上限。

以上数字为原权重。未据自动运行评分。无提示独写、试学复测、目标系统与正式逐项复核待核。
