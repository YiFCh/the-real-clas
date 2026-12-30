# 07｜让没有密钥的同事也能跑项目

[讲义](../courses/02-model-api/lesson-07/README.md) · [回归](../courses/02-model-api/lesson-07/test_unit.py) · [参考](../solutions/lesson-07/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　env.py 用 True 和 False 定位解释器选错。
2. 工程视角 · 技术正确性　缺凭据与空模型抛错，测试确保合成密钥不进异常。
3. 讲师视角 · 知识衔接　把配置来源抽离，09 才从真实环境传入。
4. 面试官视角 · 就业与面试　追问解释器路径、版本和凭据泄漏响应。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 07`。Linux Python 3.12、3.14 的 3 个程序输出与 [checks.json](../courses/02-model-api/lesson-07/checks.json) 一致，3 项测试通过。
- 独立实践　实现 pick(env)，输入字符串字典，从 MODEL 取去掉两端空白的模型名。没这个键返回 offline，显式空白抛 ValueError。返回值与异常均不得带 KEY。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

复核返工　独立 AI 复查后修订。补空字符串真值实验。
