# 07｜验证配置后再创建模型客户端

关闭讲义和补全，从仓库根新建空文件 `answers/07.py`。只使用本课已学的语言和指定库，不导入教材、工作台与参考模块。

同事在断网电脑演示消息提取，另一位同事联调本机模型。实现 prepare(env, factory)。env 是调用方传来的映射，factory(model, key, timeout) 是测试提供的构造函数。全程不得访问真实网络或真实进程配置。

缺 MODE 或其值恰为 replay 时，直接返回 None。不能访问 KEY，也不能调用 factory。仅当 MODE 恰为 local，读取 MODEL、KEY 和可选的 TIMEOUT。任何其他 MODE 均抛 ValueError，不能静默切换模式。MODEL、KEY 必须是字符串，去掉两端空白后非空。TIMEOUT 缺失时用文本 "5"，否则必须是 1 到 2 位 ASCII 数字文本，转成整数后在 1 至 30 秒之内。

所有检查通过后才调用 factory 一次，返回它创建的对象。失败时抛 ValueError 且零次构造，不得修改映射、打印配置或把原值写入错误。举例，MODE 为 local、MODEL 为 " tiny "、KEY 为合成的 " sample " 时，应把 tiny、sample 和整数 5 交给构造器。仅用虚构值，不创建 .env，不上传凭据。

## 如何验收

先用自己的数据写出预期，保留一次失败与修复。运行 `python -m reviews.independent 07 answers/07.py`。解释一处中间值，说明哪条反例能推翻你的错误写法。通过自动检查只代表所测行为符合约定。

**改需求**　增加只校验、不实例化的配置诊断模式。它应能区分缺少模型和时限非法，且返回中不包含原始凭据。 这是公开练习。试学时另换输入和规则，记录独写、查语法或求助的程度。

[返回讲义](README.md) · [环境](../../../workbench/README.md)
