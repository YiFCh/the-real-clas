# 07｜做完后核对

**基础**　不会，虚拟环境隔离 Python 包。

**模仿**　输入包含合成凭据，DASHSCOPE_MODEL 取空格。

**独立**　缺键与键值空白要分开处理。参考只读取 MODEL。

**排错**　当前窗口设置的进程变量不会更新已有的其他窗口。

**拓展**　用指定路径运行 env.py 和 -m pip show pydantic。

**面试与追问**　为什么传 env？测试可给极小字典，追问凭据泄漏怎么办，先撤销并轮换，再排查日志和访问记录。

[独立题实现](work.py) · [回到题面](../../courses/02-model-api/lesson-07/README.md)　项目目录运行 `python check.py 07` 可验证参考解。
