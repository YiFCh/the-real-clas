# 09｜做完后核对

**基础**　send 内的 conn.request。

**模仿**　用量缺失只表示未知。

**独立**　可复用 protocol.reply，把本题约定的 ValueError 转为 None。再试自己从头写一次。

**排错**　网络层成功，数据契约失败。

**拓展**　从 request 前到 reply 后，包含网络和解析，不含事前配置。

**面试与追问**　为何有固定样本仍需在线验收？字段和账号权限可能变化，追问如何比较两轮结果，记录模型版本与相同输入，分开统计传输和业务正确率。

[独立题实现](work.py) · [回到题面](../../courses/02-model-api/lesson-09/README.md)　项目目录运行 `python check.py 09` 可验证参考解。
