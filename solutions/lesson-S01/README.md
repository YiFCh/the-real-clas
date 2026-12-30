# S01｜做完后核对

**基础**　前者得到协程对象，后者真正执行得到 7。

**模仿**　改延时不改 gather 参数次序。

**独立**　传给 gather 的是两个调用产生的协程，await 整个组合。

**排错**　异步 sleep 会在等待中把执行权还给循环。

**拓展**　先等订单，再用单号查物流。

**面试与追问**　并发是否等于多核并行？单事件循环可以交错等待，并不自动加速 CPU 计算。追问某一路报错，gather 默认向等待方传播首个异常，其他任务不会因此自动全部取消。

[独立题实现](work.py) · [回到题面](../../courses/02-model-api/lesson-S01/README.md)　项目目录运行 `python check.py S01` 可验证参考解。

## V2

[题面](../../courses/02-model-api/lesson-S01/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/02-model-api/lesson-S01/independent/check.py)

授权先于创建任务。gather 让库存和配送都能等待，按位置拿回结果。safe_read 限定单路超时时的处理范围。调用方取消 gather 时，未完的子任务也会被取消。普通异常和取消不同，gather 默认抛出第一个异常时其他任务可能继续执行。

**面试追问**　并发一定更好吗？有依赖的请求必须先拿到参数。互不依赖的请求也可能共享外部限额，额外占用资源。单看两次耗时无法证明真正重叠。

`python -m reviews.independent S01` 单独核对教师材料。
