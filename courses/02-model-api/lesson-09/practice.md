# 09｜封装一次可核对成本的消息请求

关闭讲义和补全，从仓库根新建空文件 `answers/09.py`。只使用本课已学的语言和指定库，不导入教材、工作台与参考模块。

业务需要一次可审计的消息提取。实现 ask(model, text, send, clock)。model 和 text 必须是非空白字符串，清理首尾空白。非法输入抛 ValueError，计时和发送均为零次。send 是调用者提供的函数，本题只用本地替身。clock 每次返回以秒为单位的单调读数。

依次读开始时间、调用一次 send(payload)、读结束时间。payload 只含 model、messages 和 max_tokens。模型名来自参数。消息只有一条，role 为 user、content 为清理后的原话，生成上限为 96。传输异常原样上抛，不自动重发。

只接受字典响应，model 必须是非空白字符串。choices 是非空列表。只读第一项，要求字典、finish_reason 恰为 stop、message 为 role 等于 assistant 的字典、content 是非空白文本，不能同时建议工具（tool_calls 缺失、null 或空列表才行）。不合格统一抛 ValueError，不回显原文。顶层 usage 缺失或为 None 则记未知，有值时要求是字典且 total_tokens 是非负整数，拒绝布尔值。

返回字典恰含 text（清理后的回复）、model（响应中实际模型名去空白）、tokens（实际用量或 None）、ms（时间差乘 1000 后 round 为整数）。例如服务把请求别名解析为 demo-v2，回复 " 申请核实 "，未报告用量，开始 8 秒、结束 8.125 秒，应得到 {"text":"申请核实","model":"demo-v2","tokens":None,"ms":125}。

## 如何验收

先用自己的数据写出预期，保留一次失败与修复。运行 `python -m reviews.independent 09 answers/09.py`。解释一处中间值，说明哪条反例能推翻你的错误写法。通过自动检查只代表所测行为符合约定。

**改需求**　新增独立的输入和输出 token 记录。缺其中一项时保留缺失，不凭总数编造其余分类。 这是公开练习。试学时另换输入和规则，记录独写、查语法或求助的程度。

[返回讲义](README.md) · [环境](../../../workbench/README.md)
