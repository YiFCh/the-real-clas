# 阶段一复核｜交班汇总与会话隔离

范围为原 01–04 回归和 [X01](lesson-X01.md)、[05](lesson-05.md)、[06](lesson-06.md) 项目桥接。个人免修决定保持，以下仅记录教材行为。

- **衔接**　01–04 原 25 个微实验、20 项脚本检查和 6 项变式复跑通过。回查 05 发现入口判断先于教学，已加 entry 实验，再由 06 演示导入。X01 可在首次涉及多轮状态前单独补。
- **程序**　在 courses/02-model-api 用两个隔离环境分别运行 `python check.py X01`、`python check.py 05`、`python check.py 06`。共 13 个输出与 8 个测试通过。用 06 的 shift.json 和 support.batch 交付统计，总数 6，错误行 2、3，撤销不计。把最后一条换成 8 得 12，错误位置不动。空输入、全跳过、缺字段、坏数字、顶层形状错误均覆盖。
- **边界**　字典列表按内存加载，损坏整份 JSON 与单条坏记录处理不同。尚无真实工作负载验证。X01 只解决对象隔离，不能用于跨用户鉴权。
- **验收**　真实独写任务是从空文件做另一份汇总，现场增加“撤销不计”。尚未观察学习表现，Windows 与旗舰分数待复核。下一阶段可独立研发。

## V2｜作答文件串接

01–04 自述掌握继续免修。想定位具体问题时从[打印时机](../courses/01-python-foundations/lesson-01/practice.md)、[暂停与角色](../courses/01-python-foundations/lesson-02/practice.md)、[批量处理](../courses/01-python-foundations/lesson-03/practice.md)、[返回与复用](../courses/01-python-foundations/lesson-04/practice.md)选一项。首次三课直接在学员脚本的语法树中替换输入首次赋值，保留后续执行和输出。[X01](../courses/02-model-api/lesson-X01/practice.md) 追查嵌套共享。

**阶段题**　先分别实现 [05](../courses/02-model-api/lesson-05/practice.md) 与 [06](../courses/02-model-api/lesson-06/practice.md)。从仓库根执行 `python -m reviews.stages 1 answers`，以 05.py 的 audit 作为 06.py 的回调，未提供作答目录时检查教师文件。实际磁盘文件覆盖换班、更正、坏行和空批。自己再改成“跨日工时单独标记”，留一组能揭露整批提前终止的输入，口述一行坏数据从读取到错误报告的去向。临时目录保护的只有实验文件，演示不负责实际财务处理。

[联调记录](evidence/v2/stage-01.txt) 中总数依次 6、12、7、0，整批损坏时统计为零次。把 05 换成恒返回零的文件后第一份报告对比失败，恢复后通过。带路径的文件由教师模拟，不能替代学员交付。全量记录见 [3.12](evidence/v2/ci-stage-01-312.txt) 与 [3.14](evidence/v2/ci-stage-01-314.txt)。首版和 V2 对非法行使用不同命名，分别按各自契约回归。
