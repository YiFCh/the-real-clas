# 09｜做完后核对

**基础**　send 内的 conn.request。

**模仿**　用量缺失只表示未知。

**独立**　可复用 protocol.reply，把本题约定的 ValueError 转为 None。再试自己从头写一次。

**排错**　网络层成功，数据契约失败。

**拓展**　从 request 前到 reply 后，包含网络和解析，不含事前配置。

**面试与追问**　为何有固定样本仍需在线验收？字段和账号权限可能变化，追问如何比较两轮结果，记录模型版本与相同输入，分开统计传输和业务正确率。

[独立题实现](work.py) · [回到题面](../../courses/02-model-api/lesson-09/README.md)　项目目录运行 `python check.py 09` 可验证参考解。

## V2

[题面](../../courses/02-model-api/lesson-09/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/02-model-api/lesson-09/independent/check.py)

先从内向外组消息和请求，再用一次计时包住发送。回复按相反方向拆开，每次取键前先保证上一层类型。用量缺失仍可保留有效文本，但统计成本时必须保留未知标记。

**面试追问**　为什么请求 model 和响应 model 不一定相同？请求可能使用别名，服务返回的实际版本才是回放线索。即使版本相同也不能把候选文本当订单事实。

`python -m reviews.independent 09` 单独核对教师材料。
