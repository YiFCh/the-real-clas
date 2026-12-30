# 14｜给模型两种选择，逐层读回工具请求

[讲义](../courses/03-agent-development/lesson-14/README.md) · [实验](../courses/03-agent-development/lesson-14/experiment.py) · [断言](../courses/03-agent-development/lesson-14/check.py) · [项目模块](../workbench/protocol.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　OpenAI 官方 SDK 把消息封装成对象。沿用 11 的 model_dump，exclude_none=True 省去缺省空值。这一步只实例化消息，不请求网络。
2. 工程视角 · 技术正确性　结构说明不能替代程序校验。额外参数、未知名和越权留给分发器，调用编号只在本次会话内使用。
3. 讲师视角 · 知识衔接　接[第 15 课](../courses/03-agent-development/lesson-15/README.md)跑通一次执行和回执，再给调用加上限。
4. 面试官视角 · 就业与面试　为什么 SDK 解析成功还需审查？消息模型不能决定店铺权限。追问缺参时怎么办，先澄清，不能发起查询。

- 代码与运行　`python -m reviews.workshop 14` 核对实验输出和 2 组断言。测试覆盖 `pair`、`shape`。
- 独立实践　[分离参考](../solutions/lesson-14/work.py)验证如下任务。写 fresh(messages)，检查每条助手消息的请求结构，未知工具、重复编号或坏结构返回 False，全通过返回 True。
- 文档完整性　入口含运行路径与可证伪的故障实验。把 tool_calls 改成空列表或两项。此路由每轮只处理一个建议，数量错误在访问下标前停止。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
