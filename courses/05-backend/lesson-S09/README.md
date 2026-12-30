# S09｜缓存命中前仍然检查当前权限

同一客户连续两次问退货条款，重复读取成本高。只缓存可重新获得的政策文本。

**先试写**　写 distinct(a,b)，输入两份 [shop,user,version,topic] 列表，比较缓存键是否不同。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

把多个字段直接用冒号拼接会产生歧义。把列表编码为 JSON 可保留边界。Redis 客户端用 decode_responses=True 取回文本。

[打开实验](experiment.py)　`python courses/05-backend/lesson-S09/experiment.py`

```text
False
north
```

## 从业务要求推到程序

先用 permitted 重新检查访问。key 同时含店、用户、版本和主题。get 未命中才调用 read，set 的 ex 表示 30 秒后失效。例子显示键结构，实际连 Redis 见服务实验。

[本课实现](../../../workbench/cache.py)　`python -m workbench.cache`

**故障实验**　让权限回调第二次返回 False。若先 get 就能越过撤权。再让 get 抛连接错误，仍应回到权威读取。

**交付边界**　本例只吞缓存层异常，主数据源失败必须上报。换版要更新版本键，权限判定必须实时。

## 独立交付

1. 基础　为什么不能只用订单号作键？
2. 模仿　单独修改版本。
3. 独立　写 distinct(a,b)，输入两份 [shop,user,version,topic] 列表，比较缓存键是否不同。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　测试缓存不可用。

把第 3 题写入 `answers/S09.py`，运行 `python -m reviews.workshop S09 answers/S09.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-S09/README.md) · [技术复核](../../../reviews/lesson-S09.md)

S10 将文档处理从请求中拆出来。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 S10](../lesson-S10/README.md)
