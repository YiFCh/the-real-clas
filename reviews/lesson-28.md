# 28｜每次请求都重新核对身份和店铺

[讲义](../courses/05-backend/lesson-28/README.md) · [实验](../courses/05-backend/lesson-28/experiment.py) · [断言](../courses/05-backend/lesson-28/check.py) · [项目模块](../workbench/identity.py)

作者按[七项权重](README.md)自查，以下运行结果只适用于课程样例。

1. 学生视角 · 可理解性　先显式传入 current() 返回值。partition 按第一个空格切成三段，解包交给三个名字。FastAPI 的 Depends(identity) 会在进入业务函数前代为调用。
2. 工程视角 · 技术正确性　课堂签发器仅由本机教师驱动使用，永远不要提供按用户名签发的公共端点。正式部署接成熟身份服务，认证成功后仍需做资源授权。
3. 讲师视角 · 知识衔接　29 把上述行为迁到可重复的 pytest 测试。
4. 面试官视角 · 就业与面试　为什么不信任正文的账号？请求数据可由调用者填写，必须绑定已验证身份。

- 代码与运行　`python -m reviews.workshop 28` 核对实验输出和 2 组断言。测试覆盖 `current`、`deny`。
- 独立实践　[分离参考](../solutions/lesson-28/work.py)验证如下任务。写 shop(header)，传入完整 Authorization 文本，解析成功只返回店铺，认证或授权失败返回 None。
- 文档完整性　入口含运行路径与可证伪的故障实验。给 issue 传负有效期，应得到 401。令牌仍有效却从账户表撤权则返回 403。

复核分数 待逐项复评

试学复测 待无提示改题与反馈

关键技术验收 离线样例已验，真实服务、系统和未测边界以阶段记录为准。
