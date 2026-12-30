# 13｜从工单草稿到第一把只读工具

**独写入口**　[实现按店铺和账号隔离的只读查询](practice.md)。熟悉本课时先做需求，卡住再看下面的推导。下文原练习保留作分项训练。

第 12 课留下待核对的 A7。坐席核对后需要事实，而另一家店也有 A7。让程序只返回当前用户可见的一项字段。

**首版跟练**　写 visible(user, shop, code)，只返回可见的发货状态，其他统一返回不可查询。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

元组 tuple 用逗号把值按顺序组合。这里两个元素都是字符串，元组可作字典键。分别试换第一项和第二项，看 get 在何时返回 None。

[打开实验](experiment.py)　`python courses/03-agent-development/lesson-13/experiment.py`

```text
1
None
1
```

## 从业务要求推到程序

先把[上阶段的草稿](../../02-model-api/README.md)中的 order_id 抄到调用处。输入另有程序掌握的身份和店铺。先限定字段，避免把 owner 也交出去。接着用店和编号定位，找不到与无权分别记录，最后才取值。lin 在 north 查 A7 得未发货，B2 属于 mei，X9 不存在。public 把后两项都变成不可查询。

[本课实现](../../../workbench/orders.py)　`python -m workbench.orders`

**故障实验**　把字典改成只按订单号索引，再放入第二笔 A7。后面的店铺会覆盖前面的值。恢复联合键并验证两家结果。

**交付边界**　这里的 user、shop 来自可信练习调用方。对外接口不能接收模型自报的身份；28 再接令牌。

## 首版分题练习

1. 基础　为什么需要两个键？
2. 模仿　换到 south 查 A7。
3. 跟练　写 visible(user, shop, code)，只返回可见的发货状态，其他统一返回不可查询。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　增加一个字段的白名单。

原第 3 题可用于熟悉接口。正式独写改交[本课新题](practice.md)，验收命令以新题为准。

[分题参考与面试追问](../../../solutions/lesson-13/README.md) · [技术复核](../../../reviews/lesson-13.md)

14 把普通函数描述给模型，观察它提出的建议。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-03.md) · [下一课 14](../lesson-14/README.md)

## V2 · 定位、授权、投影分开验证

12 已拒绝与可信范围不同的模型编号。现在即使编号正确，也要在真实读取点核对归属。14 再把可选动作表述给模型。

[打开分步程序](steps.py)。每一步都从仓库根单独运行，先预测输出。

### 1　同一单号两家店如何存

`python courses/03-agent-development/lesson-13/steps.py compound`

get 只接收一个联合键。内层括号把 shop 和编号组成元组，交换顺序和换店都会改变查询目标。把店铺漏掉就可能拿到另一家的数据。

```text
已揽件
等打包
None
```

### 2　怎样证明函数没被调用过

`python courses/03-agent-development/lesson-13/steps.py observe`

拒绝发生在 load 之前，列表还是空的。若先取得整笔订单再检查，页面虽显示拒绝，内部已发生一次多余读取。

```text
拒绝 []
等打包 ['K8']
```

### 3　从内部原因到对外答复

`python courses/03-agent-development/lesson-13/steps.py projection`

两条内部记录有利于排障，但不同的对外错误会泄露某个单号是否存在。先写内部结果，再由最外层收敛为同一句。

```text
True
```

对应[坐席项目的提议接口](../../../projects/desk/model.py)，模型只能给建议。登录信息与读库函数都由服务端绑定。

[回到独立题](practice.md) · [完成后复盘](../../../solutions/lesson-13/README.md#v2)
