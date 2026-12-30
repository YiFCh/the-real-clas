# 真实小模型实验｜18 的两条入口

[官方 Python SDK](https://github.com/openai/openai-python)兼容聊天接口，禁用隐式重试。先在根目录执行 `python -m workbench.replay`，这是固定样本。再选择一种已具备条件的方式。课程包不含权重和密钥。

- 本机方式。使用 Docker Hub 的 [ai/qwen3](https://hub.docker.com/r/ai/qwen3) 0.6B-Q4_K_M，实测模型清单摘要 18e5114fc13b1abd44b7fa36e24c951ab31c66d4aeccf3f6836a97f99f339923，GGUF 层 SHA256 为 ebfd42b196c529c3b692c549585e62cc6e817b5a5aff8375b3724cdfbafa651a。下载时核对许可和摘要。若已持有该 GGUF，可用 [llama.cpp](https://github.com/ggml-org/llama.cpp) 的 llama-server 运行 `llama-server -m qwen.gguf --alias qwen-local -t 3 -c 4096 --parallel 1 --host 127.0.0.1 --port 18283 --jinja --reasoning off`。仅本机合成数据。等待 /health 返回 ok 后再运行 `python -m workbench.replay --local`。本次使用官方 server 镜像摘要 78a923e719db95803ffc5d1ab7f2c34e75eaebf12aad0d22e4eeb2ecc6d1c97c。
- 云端方式。仅在核对百炼中国内地兼容接口权限、费用和模型后，复用 [09 临时配置](../courses/02-model-api/lesson-09/README.md)，将 try 块中的命令换成 `.venv\Scripts\python.exe -m workbench.replay --live`。固定合成问题，最多两次，密钥只在本机设置。未实测账号、地域和费用。不要启用任何第三方追踪上传。

## 如何复核

固定六句原话与两道工具题。以下三组命令仅连接 127.0.0.1。每组最多十次推理。示例提示使用不同的合成编号。第二组只换提示，第三组沿用第二组提示，增加 JSON 约束。工具题沿用原提示，因此同一组工具样本重复三次，不扩大样本量。

```powershell
python -m workbench.measure
python -c "from workbench.measure import benchmark,GUIDED; benchmark(GUIDED)"
python -c "from workbench.measure import benchmark,GUIDED; benchmark(GUIDED,True)"
```

|输出记录|可解 JSON|意图命中|编号命中|回电命中|三字段全对|
|---|---|---|---|---|---|
|[简短提示](../reviews/evidence/qwen-v1.jsonl)|6/6|5/6|3/6|2/6|1/6|
|[增加样例](../reviews/evidence/qwen-v2.jsonl)|0/6|0/6|0/6|0/6|0/6|
|[再约束 JSON](../reviews/evidence/qwen-v3.jsonl)|6/6|6/6|3/6|5/6|2/6|

分母固定为所有六句，解析失败所有字段计错。第二组全部多出代码围栏，不擅自删除后重算。第三组的三个无订单请求都生成了文本 "null"，与 JSON null 不等，不能查单。第一句仍把明确的“请回电”识别为 false，应由坐席确认。两道工具题中工具和订单都选对，第一句多了句号，严格匹配仅通过 1/2。人工核对该句号不改变事实，不能把它记成事实矛盾。不要从这个小型开发题集外推线上效果。

[评分程序](measure.py)的第一组循环只让模型读原话。grade 先看键是否存在，只有存在才比较类型，最后比值。逐题的四个布尔值分别代表三项和整体。工具题四项则为选对工具、参数正确、逐字一致、含标准事实的全程通过。

## 从一次函数调用接到两个不同的图

1. `python -m workbench.tool_graph --local` 用 LangGraph 跑真实建议 → 受限读取 → 让模型看回执。先对照[逐题四个判据](../reviews/evidence/tool-graph.jsonl)。再去 [S03](../courses/03-agent-development/lesson-S03/README.md) 用故意选错工具的替身做反证。
2. `python -m workbench.live_graph` 与 `python -m workbench.live_graph --guided` 分别跑五句合成问题。每句正常调用一次，超时最多再试一次。模型只提议意图，图验证后走固定读取，不把模型生成的状态写入响应。比较[无示例](../reviews/evidence/live-graph.jsonl)和[加示例](../reviews/evidence/live-guided.jsonl)。
3. `python -m workbench.contest --local` 对比同一套固定复合任务下的三种架构。详见[第六阶段](../reviews/stage-06.md)。严禁把这组受限计划成绩与上一组意图准确率相加。

## V2 环境复核首版

[本次原始日志](../reviews/evidence/v2/local-baseline.txt) 保留模型启动失败和随后合成数据推理。Linux x86_64、Python 3.12.14、llama.cpp build 13810，使用上方生成 GGUF 与[第四阶段嵌入 GGUF](../reviews/stage-04.md)，SHA256 见日志。官方镜像内二进制与本机 libc 版本不同，在隔离目录使用同一镜像的加载器与库，显式指定对应的 CPU 后端后，两个回环端口 /health 均返回 ok。本机 2 线程，单 slot，生成上下文 4096、嵌入 2048。仅处理合成文本，未调用付费 API。

- 真实两轮工具图选择和编号均正确 2/2，逐字与全链路 1/2，多出句号。相同题目重复运行不扩大分母。
- 实际嵌入后首位命中 4/4，固定证据与全程引用各 4/4。无答案 1 题错误排到 N2，最后拒答。候选少，程序过滤也参与。
- 加示例的旧分类图整体正确 3/5。单问寄回邮费误判综合、综合意图漏了退货。旧图先计算规则结果，模型只能同意或使之澄清。
- 约束 JSON 的旧六题意图 6/6，单号 3/6，回电 5/6，三字段同对 2/6。保留三个字符串 "null" 和一次漏回电。此组为重跑的首版开发数据，未用 V2 留出题。
