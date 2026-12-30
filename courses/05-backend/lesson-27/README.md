# 27｜把普通查询函数接到 FastAPI

客服页面要提交订单号。先在同一进程中跑通请求，错误输入不得调用查询。

**先试写**　写 valid(data)，使用 Input.model_validate 判断请求体，返回布尔值。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

@remember 等价于定义后执行 hello=remember(hello)。装饰器在定义时登记函数，访问页面时才运行函数体。

[打开实验](experiment.py)　`python courses/05-backend/lesson-27/experiment.py`

```text
收到
```

## 从业务要求推到程序

@app.post 登记路径和方法。Input 沿用 11 的约束，Field 的 pattern 从开头到结尾要求一个大写字母、1 至 5 个数字。框架把 JSON 验成实例后才进 preview。TestClient 在进程内发请求。A7 返回 200，B2 对当前人不可见为 404，整数无法解析为 422。

[本课实现](../../../workbench/web.py)　`python -m workbench.web`

**故障实验**　加入 owner 字段，若没禁止额外键，错误输入可能悄悄被忽略。使用替身计数，断言 422 时零查询。

**交付边界**　这里固定了练习身份，不应作为对外服务。HTTPException 中的说明会返回客户，不放内部记录。

## 独立交付

1. 基础　注册函数时是否查库？
2. 模仿　增加一个未知编号。
3. 独立　写 valid(data)，使用 Input.model_validate 判断请求体，返回布尔值。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　为什么不可见和不存在用同一响应？

把第 3 题写入 `answers/27.py`，运行 `python -m reviews.workshop 27 answers/27.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-27/README.md) · [技术复核](../../../reviews/lesson-27.md)

28 从受信任凭据解析真实调用者。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 28](../lesson-28/README.md)
