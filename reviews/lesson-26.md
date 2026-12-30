# 26｜并发确认时只写一张工单

[讲义](../courses/05-backend/lesson-26/README.md) · [实验](../courses/05-backend/lesson-26/experiment.py) · [断言](../courses/05-backend/lesson-26/check.py) · [项目模块](../workbench/transactions.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　rollback 撤销本事务未提交的写。x if 条件 else y 表示条件成立选 x，否则选 y。except 中单独 raise 将原异常交还调用方。
2. 工程视角 · 技术正确性　一个请求用一个独立连接。捕获所有异常只为回滚并原样抛出，不能把异常伪装成成功。
3. 讲师视角 · 知识衔接　X04 对照 ORM 发出的 SQL。
4. 面试官视角 · 就业与面试　重复执行等于幂等吗？只有相同业务动作重复提交不产生额外副作用才算。

- 代码与运行　`python -m reviews.workshop 26` 核对实验输出和 2 组断言。测试覆盖 `atomic`、`duplicate`。
- 独立实践　[分离参考](../solutions/lesson-26/work.py)验证如下任务。写 total(db)，返回 [工单行数,审计行数]。
- 文档完整性　入口含运行路径与可证伪的故障实验。把 fail 设为 True，检查两表行数都为零。千万别在第一条写入后提交。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
