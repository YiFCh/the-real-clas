# 11｜从原始 JSON 拒绝同名字段和伪空值

关闭讲义和补全，从仓库根新建空文件 `answers/11.py`。只使用本课已学的语言和指定库，不导入教材、工作台与参考模块。

实现 parse(text)，从模型原始 JSON 文本开始，按以下顺序处理。成功返回普通字典，不增加默认值、不自动改写字段。失败统一抛 ValueError，消息限定为“格式”“重复键”“缺字段”或“字段非法”，不要回显原文。

1. 非字符串、语法损坏、代码围栏和 JSON 不允许的 NaN、Infinity 等字面量算格式错误。一个对象内任意重名键必须拒绝，即使两个值一样。独立测试一次只制造一种语法问题。
2. 顶层必须是对象，否则字段非法。只允许三个必填键 order_id、intent、needs_callback。缺键优先报缺字段，其余形状或取值不符报字段非法。
3. 使用 Pydantic 的严格模型和禁止额外字段配置，不能自动转换。order_id 是原生 null 或单个 ASCII 大写字母后接 1 至 5 个 ASCII 数字。intent 只能是 shipment、return 或 unknown。needs_callback 只能是 JSON 布尔值。

例如 {"order_id":null,"intent":"return","needs_callback":true} 有效。改成 "null"、把布尔换成数字 1、增加 approved 各自都应失败。问题是否真的要回电要另按原话核对。

## 如何验收

先用自己的数据写出预期，保留一次失败与修复。运行 `python -m reviews.independent 11 answers/11.py`。解释一处中间值，说明哪条反例能推翻你的错误写法。通过自动检查只代表所测行为符合约定。

**改需求**　增加必填的非负整数 priority，拒绝布尔并保持旧三字段协议可单独使用。用一条缺字段、一条同名覆盖、一条越权建议验证。 这是公开练习。试学时另换输入和规则，记录独写、查语法或求助的程度。

[返回讲义](README.md) · [环境](../../../workbench/README.md)
