# S09｜缓存命中前仍然检查当前权限

[讲义](../courses/05-backend/lesson-S09/README.md) · [实验](../courses/05-backend/lesson-S09/experiment.py) · [断言](../courses/05-backend/lesson-S09/check.py) · [项目模块](../workbench/cache.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　把多个字段直接用冒号拼接会产生歧义。把列表编码为 JSON 可保留边界。Redis 客户端用 decode_responses=True 取回文本。
2. 工程视角 · 技术正确性　本例只吞缓存层异常，主数据源失败必须上报。换版要更新版本键，权限判定必须实时。
3. 讲师视角 · 知识衔接　S10 将文档处理从请求中拆出来。
4. 面试官视角 · 就业与面试　缓存能保证业务一致吗？不能，明确失效事件并确认能容忍的过期时间。

- 代码与运行　`python -m reviews.workshop S09` 核对实验输出和 2 组断言。测试覆盖 `isolation`、`withdraw`。
- 独立实践　[分离参考](../solutions/lesson-S09/work.py)验证如下任务。写 distinct(a,b)，输入两份 [shop,user,version,topic] 列表，比较缓存键是否不同。
- 文档完整性　入口含运行路径与可证伪的故障实验。让权限回调第二次返回 False。若先 get 就能越过撤权。再让 get 抛连接错误，仍应回到权威读取。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
