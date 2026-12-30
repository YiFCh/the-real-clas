# S10｜文档入队、查询进度与失败重跑 · 参考

[题面](../../courses/05-backend/lesson-S10/README.md) · [独立实现](work.py) · [回归样例](../../courses/05-backend/lesson-S10/check.py)

写入文档与 done 同时提交。新版本用新键。进程重启要用文件库代替内存库。

**故障定位**　令 parse 第一次返回空，观察 failed，修复解析器重试两次。articles 只能有一条。

**面试与追问**　为什么只靠队列不够？消息可能重复送达，业务表仍需要唯一键。

从仓库根运行 `python -m reviews.workshop S10` 仅检查参考解。
