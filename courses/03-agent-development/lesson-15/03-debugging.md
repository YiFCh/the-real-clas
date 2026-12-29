# 把一个故障拆成两次修复

目标是让你先提出一个能被打印结果推翻的猜想，再改一行。每次都保留出错数据，复测时不要只换到容易成功的输入。

## 实验一　明明看见 order_id，为什么取不到？

在课目录使用 PowerShell，已建过 answers 就不必再建。如果同名文件已经存在，请另取文件名。

```powershell
Copy-Item practice/broken.py answers/fix.py
python answers/fix.py
```

[故障样本](practice/broken.py) 故意保留错误。第一次程序在 `order_id = arguments["order_id"]` 处停下。Python 版本不同，文字可能略有差异，重点看最后一行的 TypeError 和 string indices。

1. 找报错行。它需要 arguments 支持按名字取值。回到上一行，读到的究竟是什么？
2. 在故障行之前加 `print(type(arguments), arguments)`。如果显示 str，就排除“字典里拼错键名”这个猜想。字符串要用数字位置取字符，不能用字段名取值。
3. 回看[第三步](01-walkthrough.md)哪一个操作能把文字变成字典。只改 arguments 的赋值，不改原始 call。再运行。看到“进入查询函数”就证明越过了第一处故障。

## 实验二　为什么查对了却仍然报错？

现在最后一行应变成 `ValueError: 回传的编号和本次请求对不上`。这是样本主动做的一次检查。保留检查语句。

- 在判断前打印 `call["id"]` 和 `reply["tool_call_id"]`。各自对应请求还是订单？为什么查询结果正确也会配错？
- 只修建造 reply 的那一行。再把调用编号换成 r88，订单保持 A7。两次都要成功，输出编号跟着请求变而状态不变。不能把 c17 写死。

## 实验三　如何证明真的没有执行？

在课目录运行 `Copy-Item -Recurse examples answers/guard`，复制整个目录，保证导入时能找到五个同伴文件。若已有 guard，另取目录名。只改 answers/guard/step05.py 最下方演示区，每轮还原后只改一个值。保持 `handle_one(assistant, "A7")` 不变。运行 `python answers/guard/step05.py`。

|改动|先判断|核验依据|
|---|---|---|
|将工具名改为 cancel_order|是否有对应的白名单项|拒绝未知工具，无“执行工具”行|
|参数文本末尾少一个右大括号，保留 Python 引号|是不是合法 JSON|收到 JSON 格式拒绝，无执行记录|
|只把参数中的 A7 换成 B2|订单存在就可以查吗|授权拒绝，无执行记录，也看不到 B2 的状态|
|只把 id 改成空字符串|还能可靠配对吗|报告缺少有效调用编号，连结果字典都不构造|

打印只能辅助观察。自动测试还会换上能记录调用次数的替身函数。如果先执行再打印拒绝，测试仍会失败。想验证这一点，可以读 tests/test_lesson.py 中的 test_declines_before_running_either_tool，测试工具本身留到第 29 课。

## 排错交付

每个故障只需记录五项。保留输入、最后一行报错或异常现象、用于验证的打印、只改的那一行、换新数据后的结果。若第一步就出现 SyntaxError，先核对半角引号、行尾冒号和缩进，别同时改业务逻辑。

下一步用[两次失败重放](evaluation.md)检查程序运行成功后的模型错误。参考答案在练习和自测之后单独提供。
