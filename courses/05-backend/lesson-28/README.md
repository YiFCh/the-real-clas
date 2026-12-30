# 28｜每次请求都重新核对身份和店铺

客户在请求正文里填了别人的账号。接口必须自己确定身份，随后再核对订单归属。

**先试写**　写 shop(header)，传入完整 Authorization 文本，解析成功只返回店铺，认证或授权失败返回 None。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

先显式传入 current() 返回值。partition 按第一个空格切成三段，解包交给三个名字。FastAPI 的 Depends(identity) 会在进入业务函数前代为调用。

[打开实验](experiment.py)　`python courses/05-backend/lesson-28/experiment.py`

```text
访客 lin
('Bearer', ' ', 'xyz')
```

## 从业务要求推到程序

Header 取 Authorization。课堂签发器用 PyJWT 生成合成身份，sub 表示主体，exp 是到期时间，iss 与 aud 分别限定签发者与接收方。库按固定算法校验，成功后才从服务端账户表找店铺。脚本用临时配置，输出 lin、north，不打印令牌。

[本课实现](../../../workbench/identity.py)　`python -m workbench.identity`

**故障实验**　给 issue 传负有效期，应得到 401。令牌仍有效却从账户表撤权则返回 403。

**交付边界**　课堂签发器仅由本机教师驱动使用，永远不要提供按用户名签发的公共端点。正式部署接成熟身份服务，认证成功后仍需做资源授权。

## 独立交付

1. 基础　谁决定店铺？
2. 模仿　换成 mei。
3. 独立　写 shop(header)，传入完整 Authorization 文本，解析成功只返回店铺，认证或授权失败返回 None。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　如何让旧会话立即失效？

把第 3 题写入 `answers/28.py`，运行 `python -m reviews.workshop 28 answers/28.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-28/README.md) · [技术复核](../../../reviews/lesson-28.md)

29 把上述行为迁到可重复的 pytest 测试。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 29](../lesson-29/README.md)
