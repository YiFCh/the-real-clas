# 26｜并发确认时只写一张工单

浏览器重复提交 d1，服务还可能在写完工单、没写审计时崩溃。两张表必须一起成功或一起失败。

**先试写**　写 total(db)，返回 [工单行数,审计行数]。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

rollback 撤销本事务未提交的写。x if 条件 else y 表示条件成立选 x，否则选 y。except 中单独 raise 将原异常交还调用方。

[打开实验](experiment.py)　`python courses/05-backend/lesson-26/experiment.py`

```text
(0,)
```

## 从业务要求推到程序

服务端为草稿生成稳定编号，重试复用。唯一键仲裁竞争，插入影响行数是 1 才写审计。冲突后比对原记录，只有同一内容可复用。提交后两次输出 1 和 0。SQLite 用问号，psycopg 用 %s，替换的是固定占位符。真实服务见[数据库实验](../../../workbench/services.md)。

[本课实现](../../../workbench/transactions.py)　`python -m workbench.transactions`

**故障实验**　把 fail 设为 True，检查两表行数都为零。千万别在第一条写入后提交。

**交付边界**　一个请求用一个独立连接。捕获所有异常只为回滚并原样抛出，不能把异常伪装成成功。

## 独立交付

1. 基础　为什么不先查再写？
2. 模仿　用 d1 提交第二次。
3. 独立　写 total(db)，返回 [工单行数,审计行数]。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　换相同编号不同单号。

把第 3 题写入 `answers/26.py`，运行 `python -m reviews.workshop 26 answers/26.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-26/README.md) · [技术复核](../../../reviews/lesson-26.md)

X04 对照 ORM 发出的 SQL。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 X04](../lesson-X04/README.md)
