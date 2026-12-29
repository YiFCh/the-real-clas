# 可选联网实验｜把消息真的送回模型

> 此页仅面向已经完成离线版且拥有千问开发者接口权限的学员。默认关闭网络请求。真实接口可能计费，模型的选择和回答有不确定性。当前只用模拟服务器响应验证过程序，**未在真实千问服务跑通**。不具备权限可直接返回[练习](04-exercises.md)。

先完成[微实验 F](syntax.md)和[离线评估](evaluation.md)。

## 先看区别

[第 5 步](examples/step05.py) 中助手消息是我们提前写好的。列表加了一项只改变本地内存。运行 [step06_live.py](examples/step06_live.py) 的联网模式后，第一次响应才由模型生成。仍只查询本地虚构订单，模型本身没有数据库权限。

```mermaid
sequenceDiagram
    participant P as 本地程序
    participant M as 模型服务
    participant T as 本地只读函数
    P->>M: 第一次请求，用户问题和两份工具说明
    M-->>P: 助手建议，含调用编号和参数文本
    P->>P: 检查工具名、参数、授权订单
    P->>T: 通过后只执行一次
    T-->>P: 查询结果
    P->>M: 第二次请求，原问题、原建议、工具结果
    M-->>P: 自然语言回答，供人工核对
```

## 读网络代码之前

HTTP 是客户端与服务端交换请求和响应的规则。HTTPS 为传输增加加密和服务身份验证。POST 在这里表示把问题等数据交给服务处理。接口地址说明送到哪里，headers 是携带凭据和内容类型的请求头，body 是要传的内容。环境变量是本机进程可读取的外部配置。密钥只进认证请求头，不放到问题里。

- 入口 main 看命令行参数。sys.argv 第一个元素是脚本路径，后面的部分由 [1:] 取出。只有明确指定 --live 才继续。os.environ.get 读取当前进程的配置。导入 step05 的 handle_one 不会运行那份示例。
- 先读 run。创建用户消息、两个工具说明，再调用 post。describe 返回工具名、用途和参数约束。这种约束描述叫 JSON Schema。object 要求对象，properties 列出字段，required 指定必填字段。服务端仍须独立校验。
- 再读 post。固定主机，json.dumps 把字典变成文本，encode 转成网络传输的字节。response.status 为 200 表示本次请求被正常处理，不能证明模型建议正确。json.loads 读取响应，再从 choices 列表的第一项拿到 message。finally 在成功或失败后都关闭连接。
- 任务固定为发货状态，先用 read_call 取出请求。即使 query_eta 在通用白名单里，这里仍会在执行前停止。只有工具符合任务，才调用本课原函数，返回一条工具消息。只有查询成功才在 messages 里依次放入原助手消息和工具消息。第二次 post 不再提供工具列表。出现新工具请求时停止，避免自动继续。连续调用的预算管理会在第 16 课实现。
- 实验只支持一个函数请求。模型没有选择工具、同时选择两个工具、接口返回的工具字段不符合本课格式时会结束。此行为是教学限制。

## 配置与运行

用 Python 3.14 标准库，无需另装 SDK。先在本课目录运行 `python examples/step06_live.py`。看到“离线保护已开启”表示未发请求。普通目录里的 .env 文件不会自动读取。

真实调用只适用于阿里云百炼中国内地兼容接口。先在 [百炼控制台](https://bailian.console.aliyun.com/) 确认地域、模型支持工具调用、费用和访问权限。示例采用 qwen-plus-latest 别名，它可能随时间更新。可通过 DASHSCOPE_MODEL 指定账户支持的非思考工具调用模型。复现实验时记录实际返回的模型版本或控制台版本信息。未确认费用前不要联网。

在个人 Windows PowerShell 中，下面的命令会为当前窗口设置临时密钥并尝试真实调用，最多发送两次模型请求。已有环境变量时可直接运行最后的 Python 命令，不要覆盖已有配置。不要把密钥写进代码、命令历史、截图或对话。

```powershell
$secret = Read-Host "输入个人百炼 API Key" -AsSecureString
$env:DASHSCOPE_API_KEY = [System.Net.NetworkCredential]::new("", $secret).Password
try {
    python examples/step06_live.py --live
} finally {
    Remove-Item Env:DASHSCOPE_API_KEY
    Remove-Variable secret
}
```

有密钥时它会短暂存在于进程环境里，不要在共享终端使用。若 Python 命令为 py，按入口说明替换。不要将个人密钥提交到公开仓库。

**成功判据**　问题固定为“A7 的发货状态”。实际检查选择了 query_order 且只执行一次，打印的工具结果为“未发货”，模型回答不擅自补充日期。若选了 query_eta、跳过工具或给出错误事实，记录为失败样本。以上为预期，未宣称获得真实回复。

|现象|先检查什么|
|---|---|
|缺少 DASHSCOPE_API_KEY|是否在设置变量的同一个终端运行；聊天产品登录不等于接口授权|
|HTTP 401 或 403|密钥归属地域、账户授权、网络策略；不要打印认证请求头|
|HTTP 400 或 404|模型是否可用、是否支持工具、请求消息顺序与编号是否正确|
|HTTP 429|检查额度、限速和实际调用记录，先停下，避免自动重试产生费用|
|网络或 TLS 错误|检查地址、代理、证书信任和时间。不要关闭证书校验，先回离线版|
|模型回答与工具矛盾|先查原始工具选择和结果，再核对回传时的编号与信息。不能仅凭语气认定成功|

## 对照来源与验证范围

- [CPython 3.14 的 JSON 文档源文件](https://github.com/python/cpython/blob/3.14/Doc/library/json.rst) 对照 loads、解码异常和重复键行为。
- [千问团队的函数调用指南](https://github.com/QwenLM/Qwen3/blob/7a2f61ffc7a20d47efcd2bf97f6f2bf52729042e/docs/source/framework/function_call.md) 对照兼容接口消息的顺序和调用编号。文中也有本地推理服务示例，不能据此保证云端某个模型当前可用。
- [Qwen-Agent 示例](https://github.com/QwenLM/Qwen-Agent/blob/31a4d36d123688581a9e9744427272b33ce940e0/examples/function_calling.py) 对照模型别名和兼容地址；[OpenAI 客户端字段定义](https://github.com/openai/openai-python/blob/main/src/openai/types/chat/chat_completion_message_function_tool_call.py) 对照参数为字符串及必须验证的说明。两者都不是本课安装依赖。
- 云端演示机没有检测到百炼密钥，访问百炼文档与模型列表被网络策略拒绝。在线响应、模型权限、计费和 Windows 实机行为均待验证。离线测试模拟了两次 HTTP 响应，不代表服务实测。
