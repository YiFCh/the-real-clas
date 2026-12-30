# 当前定位与历史证据

已接触 Agent 开发，具备基本编程能力，独立开发与工程实战经验不足。01–04 按自述掌握直接免修。以项目变式确定局部补习需求。以下为早期诊断记录。

## 入学时的背景

软件工程背景，Java 学到 SSM（Spring、Spring MVC、MyBatis），深度有限。看完指定视频，仅跟写过视频内容，未提供独立作品。不能据此授予 Python、Java 后端或项目经验等级。目标是尽快在中国大陆大城市独立交付 AI 应用、智能体、检索问答或相关 Python 后端。求职筛选以毕业生可投为先，先查在读限制、毕业届别、学历及经验。学历层次未核实。学习时间不固定，先用实际耗时估计节奏。

Windows 11、IDEA、Python 3.14；自述能用终端和 Git，Docker 需铺垫。先做免费离线实验；DeepSeek、千问均仅为候选，尚未验证开发者接口权限或预算。优先短练习、可观察数据流、先提示后解答。个人细节留在本机。

## 对照已学材料

2026-12-18 UTC 核查。[YouTube 原片](https://www.youtube.com/watch?v=Zy7EXDONlTY)直连返回 403，未核对音视频或字幕。时间码来自[明确引用同一视频 ID 的第三方章节表](https://github.com/webmakaka/Agentic-AI-Complete-Course-for-Beginners/blob/afe2162c0ff667721a9b945666790009491a1e25/Readme.md)，仅作定位。下列文件均相对[作者配套仓库固定版本](https://github.com/entbappy/Complete-Agentic-AI-Course/tree/b129361b79730713cfa9f38485af7f666ff15303)，做了静态阅读，未运行第三方代码。仓库可能晚于录像。

|章节线索|代码中实际看到的机制|最容易被跟写掩盖的能力，如何验证|
|---|---|---|
|00:08:33 大模型到智能体，00:41:26 组件|概念来自章节表|能否区分固定流程、模型选择和程序实际执行，见 E|
|01:33:18 异步；02:08:00 数据校验|Asynchronous Programming/asynchronous.ipynb 用 gather 等待天气和新闻；Pydantic-Validation/pydantic for Agent.ipynb 从参数注解过渡到 PatientData 数据模型|类型注解是否自动纠错、并发时谁等待谁。D 只测数据问题，异步另测|
|03:27:08 单智能体；04:50:13 多智能体|Langchain-Single-Agent/main.py 交给 AgentExecutor；LangChain-Multi-Agent-Research-System/src/pipelines/pipeline.py 按搜索、阅读、撰写、批评顺序传递结果|画出谁决定下一步，手写不依赖框架的转换，见 A、C、E|
|06:31:06 两框架比较，07:45:21 图组件，08:29:45 顺序，09:19:42 并行，10:16:05 条件，11:06:40 迭代|LangGraph-Code 下 1_Temperature_Conversion_workflow 先换算后打标签；8_Iterative_Workflows 按评价走结束或优化|能否跟踪每次更新、说明停止条件，见 A、E。并行分支未逐项验证|
|11:36:30 对话，12:44:40 持久化，13:51:38 流式，14:10:40 会话，14:42:40 SQLite，15:17:08 监控|同目录 9_Persistence 用 thread_id 区分执行记录，按 checkpoint_id 取历史状态|会话隔离、数据库事务、断线行为和日志脱敏都需要另外用实验确认|
|15:41:02 工具；16:55:22 检索增强生成（RAG）；17:51:05 人工介入|同目录 Agentic-Chatbot-using-LangGraph/agentic_chatbot_tool_backend.py 第218–262行绑定工具、按条件进入工具节点再回到对话；agentic_chatbot_rag_backend.py 第38–81行切分文档、建 FAISS 向量索引、取4段；10_HITL.ipynb 用 interrupt 暂停、Command 恢复|能否处理错误请求、阻止重复执行、区分检索失败与生成失败，见 D、E。框架熟练度仍未测|

作者仓库另有进阶检索示例，不能据此推定视频覆盖。LangGraph-Code/README.md 用 Python 3.11；该目录依赖文件不能直接套给其他子项目。工具例子的 eval 与检索例子的危险反序列化开关不能照搬到不可信输入环境。入学无需安装这些依赖。

**当前应用**　视频中的框架经验用项目内改需求和排错来验证。遇到新机制先做小实验。
