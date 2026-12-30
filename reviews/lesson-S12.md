# S12｜让业务回归阻止错误版本发布

[讲义](../courses/07-delivery/lesson-S12/README.md) · [实验](../courses/07-delivery/lesson-S12/experiment.py) · [断言](../courses/07-delivery/lesson-S12/check.py) · [项目模块](../workbench/release.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　进程退出码 0 表示正常完成。raise SystemExit 传非零数或错误文本会使当前命令失败。流水线按上一步退出码决定能否执行构建。
2. 工程视角 · 技术正确性　日常集成不填任何模型凭据。门槛仅针对教学候选版。旗舰验收另需真实试学、技术记录和正式复核。
3. 讲师视角 · 知识衔接　36 现场修改角色权限并给面试官展示证据。
4. 面试官视角 · 就业与面试　为什么不只查通过总数？一次退步可能被另一项修复抵消，权限项必须逐条通过。

- 代码与运行　`python -m reviews.workshop S12` 核对实验输出和 2 组断言。测试覆盖 `injected`、`repaired`。
- 独立实践　[分离参考](../solutions/lesson-S12/work.py)验证如下任务。写 publish(tests, business)，两个进程退出码均为 0 才能返回 True。
- 文档完整性　入口含运行路径与可证伪的故障实验。将错误版排在 Docker 构建之前，检查没有执行构建。撤掉注入再运行。回退按 [34 实操](../../../workbench/deploy.md) 切换上次验证的镜像。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
