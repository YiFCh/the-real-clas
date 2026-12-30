# 18｜把真实模型接到手写循环并定位错答 · 参考

[题面](../../courses/03-agent-development/lesson-18/README.md) · [独立实现](work.py) · [回归样例](../../courses/03-agent-development/lesson-18/check.py)

缺键和显式 null 会混淆。换工具要同步换事实标签。复用 grade 的最后一项。自然语言同义需要另外评分。

**故障定位**　把 scripted 第二次回复改为已发货，前两项仍真，后两项失败。再把工具换成预计到达，原文照抄也未必答对问题。

**面试与追问**　怎样区分检索错与生成错？固定同一证据重放生成，再替换工具调用，分开观察。

从仓库根运行 `python -m reviews.workshop 18` 仅检查参考解。
