# the-real-clas

AI 应用与智能体开发 · 以售后查单和政策问答为主线，从普通函数练到可部署服务。

## 从客服工作台进入实战

已能独立处理模型请求，可直接从 [16 手写有界循环](courses/03-agent-development/lesson-16/README.md) 开始。再接 [18 官方 SDK](courses/03-agent-development/lesson-18/README.md)、[S03 真实图内工具调用](courses/03-agent-development/lesson-S03/README.md)、[S04 暂停与恢复](courses/03-agent-development/lesson-S04/README.md)。先试写，卡住再回查前置。

[环境与作答](workbench/README.md) · [真实模型记录](workbench/model.md) · [交接演示](workbench/deploy.md) · [现场题](assessments/interview.md)

|阶段|项目入口|
|---|---|
|1 · 7 课|[按需补课](docs/knowledge-map.md) · [阶段复核](reviews/stage-01.md)|
|2 · 9 课|[客服消息转草稿](courses/02-model-api/README.md) · [阶段复核](reviews/stage-02.md)|
|3 · 10 课|[查单助手与 LangGraph](courses/03-agent-development/README.md) · [阶段复核](reviews/stage-03.md)|
|4 · 9 课|[检索、引用与拒答](courses/04-rag/README.md) · [阶段复核](reviews/stage-04.md)|
|5 · 11 课|[把核验流程交付成服务](courses/05-backend/README.md) · [阶段复核](reviews/stage-05.md)|
|6 · 6 课|[MCP、偏好、计划与协作](courses/06-advanced/README.md) · [阶段复核](reviews/stage-06.md)|
|7 · 8 课|[从坐席原型到交付与面试](courses/07-delivery/README.md) · [阶段复核](reviews/stage-07.md)|

## 不装依赖先试一次

01–04 已会直接跳过。第一步从仓库根运行两行，无需密钥或第三方依赖。

```powershell
cd courses/02-model-api
python -m support.gateway
```

这是模拟模型回复。接着在项目里改一条数据，跟踪消息、校验、重试和并发。新机制先做微实验，已有基础只在卡住时回查。

|想做什么|从这里开始|
|---|---|
|快速进入模型 API|[09 一次往返](courses/02-model-api/lesson-09/README.md) · [12 工单草稿](courses/02-model-api/lesson-12/README.md) · [独立项目验收](courses/02-model-api/assessment.md)|
|查漏 Python 基础|[01 赋值](courses/01-python-foundations/lesson-01/README.md) → [02 条件](courses/01-python-foundations/lesson-02/README.md) → [03 列表与字典](courses/01-python-foundations/lesson-03/README.md) → [04 返回值](courses/01-python-foundations/lesson-04/README.md)|
|提前体验工具调用|[第 15 课](courses/03-agent-development/lesson-15/README.md) · [Step 05 分步推导](courses/03-agent-development/lesson-15/02-dispatch.md) · [错选工具与事实矛盾](courses/03-agent-development/lesson-15/evaluation.md)|
|核查整改和试学|[整改前后、逐课证据与复跑命令](reviews/README.md) · [试学记录](reviews/trial.md)|
|查看七阶段、60 单元和 384 小时估算|[路线](docs/learning-roadmap.md) · [逐课大纲](docs/curriculum.md) · [知识依赖](docs/knowledge-map.md)|
|看工作要求和作品标准|[岗位原帖与能力证据](docs/job-market-research.md) · [毕业项目与五版验收](docs/project.md)|
|查看教学依据与状态|[背景与视频对照](docs/student-profile.md) · [进度](docs/progress.md) · [标杆课审查](reviews/lesson-15.md)|
|重做入学诊断|[试题](assessments/entry/README.md) · [检查记录](reviews/entry.md)|

七阶段 60 个单元均有试学材料。研发、学员掌握与旗舰验收分别见[进度](docs/progress.md)。作答放在本地 answers 目录，密钥、私人笔记和答卷不上传。
