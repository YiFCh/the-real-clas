# 30｜查单、核对政策，再由人确认工单

[讲义](../courses/05-backend/lesson-30/README.md) · [实验](../courses/05-backend/lesson-30/experiment.py) · [断言](../courses/05-backend/lesson-30/check.py) · [项目模块](../workbench/api.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　uuid4 创建随机标识，hex 返回 32 位文本。closing 保证退出后调用 close，事务仍要明确提交。先读 [调用脚本](../../../workbench/api_demo.py) 看客户实际操作顺序。
2. 工程视角 · 技术正确性　固定教学政策日期和合成订单用于复测，草稿按真实时钟五分钟失效。SQLite 演示不等于高并发生产部署。
3. 讲师视角 · 知识衔接　S08 让坐席在长任务期间看到分段进度。
4. 面试官视角 · 就业与面试　怎样追踪重复确认？按同一个 id 查草稿、工单和审计，重启后仍能核对。

- 代码与运行　`python -m reviews.workshop 30` 核对实验输出和 2 组断言。测试覆盖 `contract`、`restart`。
- 独立实践　[分离参考](../solutions/lesson-30/work.py)验证如下任务。写 accepted(data)，仅在 Approval 结构合法且 yes 是布尔真时返回 True。
- 文档完整性　入口含运行路径与可证伪的故障实验。让 mei 使用 lin 的草稿编号，必须 404。还原 lin 重复确认，第二次 created 为假。检查真实文件并重建 app 再试。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
