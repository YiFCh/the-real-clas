# 07｜做完后核对

**基础**　不会，虚拟环境隔离 Python 包。

**模仿**　输入包含合成凭据，DASHSCOPE_MODEL 取空格。

**独立**　缺键与键值空白要分开处理。参考只读取 MODEL。

**排错**　当前窗口设置的进程变量不会更新已有的其他窗口。

**拓展**　用指定路径运行 env.py 和 -m pip show pydantic。

**面试与追问**　为什么传 env？测试可给极小字典，追问凭据泄漏怎么办，先撤销并轮换，再排查日志和访问记录。

[独立题实现](work.py) · [回到题面](../../courses/02-model-api/lesson-07/README.md)　项目目录运行 `python check.py 07` 可验证参考解。

## V2

[题面](../../courses/02-model-api/lesson-07/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/02-model-api/lesson-07/independent/check.py)

先根据 MODE 决定是否需要任何其他配置。示例中的 5 是默认秒数，01 和 30 也必须成功。工厂返回的对象应原样交给上层，不能把构造参数字典当成功结果。真实密钥不应随日志打印。

**面试追问**　有凭据就应自动连接吗？不应。回放依赖固定输入，误用进程中残留的配置会引入费用和不可重放性。激活虚拟环境也只能解决解释器选择问题。

`python -m reviews.independent 07` 单独核对教师材料。
