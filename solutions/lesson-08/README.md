# 08｜做完后核对

**基础**　不能，还要校验响应结构和事实。

**模仿**　/other 得到 404 与 ok 为 false 的对象。

**独立**　先分别对 429、503 返回 later。合并时先比较 status == 429，成立跳过第二个完整比较。

**排错**　优先 HTTP 401，先处理权限。

**拓展**　可用测试替身提供 1048577 字节，只检测超长，不尝试解码。

**面试与追问**　为什么单独区分超时？可能没有响应但请求已被执行。追问如何避免重复操作，需要幂等机制、请求记录和状态核实。

[独立题实现](work.py) · [回到题面](../../courses/02-model-api/lesson-08/README.md)　项目目录运行 `python check.py 08` 可验证参考解。

## V2

[题面](../../courses/02-model-api/lesson-08/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/02-model-api/lesson-08/independent/check.py)

报文头描述 JSON，正文携带真实字节。先处理状态码再做长度和内容验证。若改成 limit 个字节，尾部多一个空格时会误判成功。except ValueError 覆盖 JSON 解码错误和 UnicodeDecodeError。from None 避免沿异常链显示原始解析细节。

**面试追问**　能确认超时请求从未被处理吗？不能。服务端可能已经接收。只读、幂等且有预算时再考虑重试。这里仅关闭连接并交给上层决定。

`python -m reviews.independent 08` 单独核对教师材料。
