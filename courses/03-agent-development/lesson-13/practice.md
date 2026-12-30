# 13｜实现按店铺和账号隔离的只读查询

关闭讲义和补全，从仓库根新建空文件 `answers/13.py`。只使用本课已学的语言和指定库，不导入教材、工作台与参考模块。

实现 lookup(read, actor, code, field) 和 public(result)。actor 是受信接口给出的字典，含 user、shop、active。active 必须严格为 True。code 是已选中的订单编号，要求非空且首尾没有空白。field 只允许 status 或 eta。禁止把模型提供的参数当身份。

顺序很重要。先检查 active，不活跃返回 {"state":"拒绝"}。再检查 code 或 field，不符合返回 {"state":"参数"}。两种情况 read 都不得被调。通过后调用一次 read(shop, code)，可能返回 None（无记录）或含 owner、status、eta 和其他私有字段的字典。无记录返回 {"state":"缺失"}，owner 不是当前 user 返回 {"state":"拒绝"}。只在归属正确时读取指定字段，返回 {"state":"成功","value":该字段的文本}。超时返回 {"state":"故障"}，其他异常上抛。不可修改数据。

public 将成功变成原值、故障变成“暂不可用”、其余统一变成“不可查询”。先用同号不同店铺两条数据，再换账号、字段和记录是否存在。核对对外不可见时的文本是否一致。

## 如何验收

先用自己的数据写出预期，保留一次失败与修复。运行 `python -m reviews.workshop 13 answers/13.py`。解释一处中间值，说明哪条反例能推翻你的错误写法。通过自动检查只代表所测行为符合约定。

**改需求**　增加只读字段 pickup。若字段缺失返回故障，不能因此回传整笔订单。写一条拒绝读取 owner 的测试。 这是公开练习。试学时另换输入和规则，记录独写、查语法或求助的程度。

[返回讲义](README.md) · [环境](../../../workbench/README.md)
