# 27｜把普通查询函数接到 FastAPI

[讲义](../courses/05-backend/lesson-27/README.md) · [实验](../courses/05-backend/lesson-27/experiment.py) · [断言](../courses/05-backend/lesson-27/check.py) · [项目模块](../workbench/web.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　@remember 等价于定义后执行 hello=remember(hello)。装饰器在定义时登记函数，访问页面时才运行函数体。
2. 工程视角 · 技术正确性　这里固定了练习身份，不应作为对外服务。HTTPException 中的说明会返回客户，不放内部记录。
3. 讲师视角 · 知识衔接　28 从受信任凭据解析真实调用者。
4. 面试官视角 · 就业与面试　如何证明参数检查有效？看返回状态，再确认下游根本没被调用。

- 代码与运行　`python -m reviews.workshop 27` 核对实验输出和 2 组断言。测试覆盖 `before`、`access`。
- 独立实践　[分离参考](../solutions/lesson-27/work.py)验证如下任务。写 valid(data)，使用 Input.model_validate 判断请求体，返回布尔值。
- 文档完整性　入口含运行路径与可证伪的故障实验。加入 owner 字段，若没禁止额外键，错误输入可能悄悄被忽略。使用替身计数，断言 422 时零查询。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
