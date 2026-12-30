# S08｜让进度逐段到达，断开时关闭上游

[讲义](../courses/05-backend/lesson-S08/README.md) · [实验](../courses/05-backend/lesson-S08/experiment.py) · [断言](../courses/05-backend/lesson-S08/check.py) · [项目模块](../workbench/stream.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　yield 产生一项后暂停，next 取下一项。async def 中含 yield 就是异步生成器，async for 每次等待一项。aclose 使上游有机会执行清理。
2. 工程视角 · 技术正确性　只发固定的单行状态，不传客户内容。完整缓冲响应无法测首字延迟。真实网络断开还依赖服务器取消和上游超时。
3. 讲师视角 · 知识衔接　S09 对昂贵的重复读取做短期缓存。
4. 面试官视角 · 就业与面试　客户端关闭后会停吗？取决于断开检测、任务取消和上游清理是否真正传播。

- 代码与运行　`python -m reviews.workshop S08` 核对实验输出和 2 组断言。测试覆盖 `frames`、`disconnect`。
- 独立实践　[分离参考](../solutions/lesson-S08/work.py)验证如下任务。写 frame(text)，只接受无回车、无换行的文本，生成一条标准 SSE data 帧，非法输入抛 ValueError。
- 文档完整性　入口含运行路径与可证伪的故障实验。把第二条 yield 改为 raise ValueError，必须看到 failed 而非 done。断开回调为真时不再转发帧。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
