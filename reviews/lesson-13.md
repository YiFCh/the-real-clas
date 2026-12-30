# 13｜从工单草稿到第一把只读工具

[讲义](../courses/03-agent-development/lesson-13/README.md) · [实验](../courses/03-agent-development/lesson-13/experiment.py) · [断言](../courses/03-agent-development/lesson-13/check.py) · [项目模块](../workbench/orders.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　元组 tuple 用逗号把值按顺序组合。这里两个元素都是字符串，元组可作字典键。分别试换第一项和第二项，看 get 在何时返回 None。
2. 工程视角 · 技术正确性　这里的 user、shop 来自可信练习调用方。对外接口不能接收模型自报的身份；28 再接令牌。
3. 讲师视角 · 知识衔接　14 把普通函数描述给模型，观察它提出的建议。
4. 面试官视角 · 就业与面试　能否告诉用户订单存在但不属于你？这会暴露存在性。内部保留错误类型，面向客户统一回应。

- 代码与运行　`python -m reviews.workshop 13` 核对实验输出和 2 组断言。测试覆盖 `isolation`、`hidden`。
- 独立实践　[分离参考](../solutions/lesson-13/work.py)验证如下任务。写 visible(user, shop, code)，只返回可见的发货状态，其他统一返回不可查询。
- 文档完整性　入口含运行路径与可证伪的故障实验。把字典改成只按订单号索引，再放入第二笔 A7。后面的店铺会覆盖前面的值。恢复联合键并验证两家结果。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
