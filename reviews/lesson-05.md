# 05｜一条坏工单不能吞掉整批记录

[讲义](../courses/02-model-api/lesson-05/README.md) · [回归](../courses/02-model-api/lesson-05/test_unit.py) · [参考](../solutions/lesson-05/work.py)

作者四轮检查，按[统一权重](README.md)列证据。

1. 学生视角 · 可理解性　trace 分开触发缺键和坏文本，避免一次认识两种报错却不会定位。
2. 工程视角 · 技术正确性　布尔值也能被 int 转为数，先限制文本，测试保留 1、3、4、5 行。
3. 讲师视角 · 知识衔接　从 count 中断到每行恢复，06 接 JSON 文件。
4. 面试官视角 · 就业与面试　解释日志脱敏与错误行追溯。

- 代码与运行　在 `courses/02-model-api` 执行 `python check.py 05`。Linux Python 3.12、3.14 的 5 个程序输出与 [checks.json](../courses/02-model-api/lesson-05/checks.json) 一致，3 项测试通过。
- 独立实践　实现 invalid(rows)，输入字典列表。仅对 state 为 done 的记录检查 minutes。返回缺 state 或应检查但缺 minutes、非文本或非十进制数字的行号列表，从 1 开始。 仅验证参考解。
- 文档完整性　入口给出命令、输出、错误变式和下一个业务问题。终端说明见[项目入口](../courses/02-model-api/README.md)。

复核分数 待复评

试学复测 待真实独写和换题

关键技术验收 已验证离线行为，Windows 和涉及的真实服务另验。

复核返工　独立 AI 复查后修订。给出 4、x、6 三行对照，区分 try 边界。
