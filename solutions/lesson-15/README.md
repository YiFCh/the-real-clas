# 第 15 课参考｜完成尝试后再读

[回到题面](../../courses/03-agent-development/lesson-15/04-exercises.md)。命令从该课目录执行。对照时找出你的程序第一次与参考行为不同的地方，先改那里。

## 基础

call 是 dict，arguments 是 str，解码后的订单号也是 str。name 决定选择，A7 决定查询对象，r9 决定结果配对。换一次调用即使订单和工具相同，结果编号也要改为新请求的 r10。给字典赋值没有调用工具。

## 模仿

[eta.py](eta.py) 保留原来的 JSON 解码，把工具选择单独替换为字典。用 `python ../../../solutions/lesson-15/eta.py` 运行。B2 两个成功结果分别是“预计明日送达”和“已发货”，最后拒绝未知工具。这里只测试可信参数，不能用作正式接入。

## 独立

[reference.py](reference.py) 将决定“能否查询”的 route 与“回复给哪次调用”的 respond 分开。字段检查的拆分形式见 [05c](../../courses/03-agent-development/lesson-15/examples/step05c_scope.py)。先判字典，再问键数量，最后问键名。合并后前一项失败就不再检查下一项。每次只执行一个选中的工具，返回值直接交给 content。授权检查放在查表前，避免先访问再拒绝。`try` 只包住可能出错的那一步，避免把参数错误误报成没有记录。

```powershell
python practice/check.py ../../../solutions/lesson-15/reference.py
```

另试两例。工具查 B2，授权只给 A7，哪怕 B2 存在也应返回无权查询。允许查 X9 且确实请求 X9，应返回没有记录。前者工具调用次数为 0，后者为 1。可临时在工具入口打印，或读下方扩展测试的替身计数方式。

## 排错

第一处应把获取参数的那一行改为 `arguments = json.loads(call["arguments"])`。第二处保留 role 和 content，只把 tool_call_id 的值改成 `call["id"]`。第一处故障在查询前，第二处在查询成功后。若你把 c17 写成常量，换成 r88 就会再次失败。

## 拓展

[batch.py](batch.py) 第一轮把出现过的编号存进列表，发现错误立即停止。第二轮才执行工具，因此最后一项出错也不会查询前面那些订单。小批量先用直观列表，大批次可换集合来降低查重成本。运行 `python ../../../solutions/lesson-15/batch.py` 检查回执顺序与拒绝行为。

三条检查分开写清楚后，若要合并，拒绝条件可以写成 `not isinstance(call_id, str) or not call_id.strip() or call_id in seen`。None 在第一项停止，空白文本在第二项停止，重复编号走到第三项才失败。新编号三项全假才被记下。

## 临场变更

只允许自提时，工具映射中只放 query_pickup。原来的承运商成功案例现在应被拒绝，需按新需求另建测试。保留原版验收以防混淆两个版本。

## 评估题对照

E 仍选错，猜中了事实也没有合适的工具证据。F 有正确状态证据，空文本需复核。把两条字典依次加入 cases，三个结果是 4 / 6、1 / 4、1 / 6。单独跑 E 得 0 / 1、0 / 0、0 / 1。中间没有可评样本。“未发货，保证明早签收”虽含正确状态，承诺没有依据。

原四条只修 C，依次得到 3 / 4、2 / 3、2 / 4。原四条只修 B 的工具名，得到 4 / 4、1 / 4、1 / 4，旧回答仍不是允许的状态。还应重新生成并核验最终回答。

## V2

[题面](../../courses/03-agent-development/lesson-15/practice.md) · [参考程序](independent.py) · [行为检查](../../courses/03-agent-development/lesson-15/independent/check.py)

item 已是解码器产物，范围仍独立来自已验证会话。先判断范围与字段，再决定是否调用。public 只运行在取得内部结果后。没有配对的编号应由 14 终止，不能自行创造编号。

**面试追问**　为什么失败也需要 tool 消息？原助手消息已经提出请求。若要把这一轮交给下一次推理，就必须让每条请求有配对的观察。实际程序还可直接停止并转人工。

`python -m reviews.independent 15` 单独核对教师材料。
