# V2 研发交接

仅记录课程研发，不能据此改变学员成绩。先看 [进度](progress.md)、[验收规则](../reviews/README.md)、[试学表](../reviews/trial.md)。不沿用聊天中的约 84 分作任何单元评分。

## 当前断点

- 2026-12-30 UTC。云端原分支 work 为 a7ba9eef2c8a7d5ffab81f84dc87339ae70f6e40，git status 干净，保留原分支。git ls-remote --symref origin HEAD refs/heads/main、git fetch origin main、git switch --track origin/main 后基线及本次落盘前已核远端均为 ce587c7783c862c8335663c23a1e33cc6b091ac0。无遗留未提交修改。
- 本次提交含协作规则、进度和断点。最新提交本身用 git rev-parse HEAD 读取，核对 git status -sb、git log -5 --oneline、git ls-remote origin refs/heads/main。先检查差异再快进或安全合并，不改写历史。本页每次记入上一次已确认 SHA，避免提交自引用。
- 断点见下方执行日志末条，优先按阶段顺序复测其余单元。仅表中已完成栏代表本轮教学研发复测，不代表合格。旧版模型与部署缺口见验收队列。
- 每次新环境先从仓库根建 .venv，安装 requirements.txt。执行 python -m reviews.workshop G01、python -m reviews.probe_g01 及 python ci/check.py。工作目录外的临时工具不作为依赖。

## 分阶段清单

|阶段|已完成 V2 研发复测|待整改或复测|
|---|---|---|
|一 Python|01 02 03 04 X01 05 06|无|
|二 模型|07 08 09 X02 10 11 12 S01 S02|无|
|三 Agent|G01 13 14 15 16 17|18 S03 G02 S04|
|四 RAG|无|19 X03 20 21 22 23 24 S05 S06|
|五 后端|无|25 26 X04 S07 27 28 29 30 S08 S09 S10|
|六 进阶|无|A01 A02 A03 A04 A05 A06|
|七 交付|无|31 32 33 34 S11 35 S12 36|

## 验收队列

1. P0 每课先查盲区，再交付中文可运行推导、空白实现契约、独立测试、变更题和负对照。先单课再全量，阶段末做工程联调与故障验证，证据归档 reviews/evidence/v2/。按单元单独提交、普通推送 main 并核 SHA。01–04 继续免修，X01、05、06 按需补。
2. P0 保留售后确定性基线，另交付模型驱动的有界工具、证据和审批图、持久化 API、部署和冻结评测。P0 增设可独立交付的企业文档 RAG，从原文到检索与生成、权限、更新、故障、服务、部署及分段练习。
3. P1 逐课按 25/20/15/15/10/10/5 与全部否决项复核，真实模型、回放、模拟分列。旧评分与失败记录原样保留。无证据不评分。真人试学复测、Windows 11 与未授权付费云端待核，不能以本地检查替代或宣告达到 95 分。

## 执行日志

- 上一已核推送 40ec0561f0cf7cc445d04dc020ab9b3219996dfe（交接规则）。[基线复现](../reviews/evidence/v2/baseline.txt) 保留依赖尚在安装时的 ModuleNotFoundError，等根 requirements 安装完再跑 pip check、G01 参考、两行硬编码作答、python ci/check.py 均退出 0。硬编码通过 3 组，说明存在漏检。
- python reviews/baseline_audit.py 从原 Git 快照读取 [43 课检查清单](../reviews/evidence/v2/baseline-audit.tsv)，89 个函数中 20 个未读取 w，涉及 19 课。仅为静态排查，19 个导入工作台的参考也需分别判断。其余 17 课使用别的检查入口，逐课核对。下一步 G01 优先，保留首版示例回归，实测新检查拒绝常量和逻辑变异。
- Linux Python 3.12.14，隔离环境 .venv。Docker 29.9.2 可用。课程所列两个 GGUF 下载至受忽略的 .runtime，摘要与原记录相符，尚未推理。无付费调用。
- 上一已核推送 2b900edf23d3b7214c6ecfb1752acd8a2488ee29。额度中断后核实未提交的 G01 原文件仍在，沿用并补[第二实现与探针记录](../reviews/evidence/v2/G01-retest.txt)。Python 3.12.14、3.14.10 两套环境同过 6 组和 6 个负对照，首次夹具与代理失败均已保留。[G01 复核](../reviews/lesson-G01.md)与检查器随本次提交。下一课 01，原 test_transfer.py 仅替换示例的变量，需在不提前要求函数的前提下实际验学员脚本。
- 上一已核 b817b8e0bc57ddd2744ce37d5a4e3a6f3cefb308。本次 [01 检查与修订](../reviews/lesson-01.md)、[单课](../reviews/evidence/v2/01.txt)、[全量](../reviews/evidence/v2/ci-01.txt) 已复跑并一起提交。下步 02 核对角色、余额和暂停反例。
- 上一已核 b85d372cdfc4411633975d285ae5baf8d6ab8408。本次 [02 检查与修订](../reviews/lesson-02.md)、[单课](../reviews/evidence/v2/02.txt)、[全量](../reviews/evidence/v2/ci-02.txt) 已复跑并一起提交。下步 03 逐条检查列表的筛选与累计。
- 上一已核 798ab84e66b8d8806d1b97a3ab1fb3b0ac1e7b7a。本次 [03 检查与修订](../reviews/lesson-03.md)、[单课](../reviews/evidence/v2/03.txt)、[全量](../reviews/evidence/v2/ci-03.txt) 已复跑并一起提交。下步 04 核实函数两次调用的返回和作用域。
- 上一已核 bf2a5369ca36b1c09cbf224d597c9b8f05d0e534。本次 [04 检查与修订](../reviews/lesson-04.md)、[单课](../reviews/evidence/v2/04.txt)、[全量](../reviews/evidence/v2/ci-04.txt) 已复跑并一起提交。下步 X01 验会话分支和最小字段传递。
- 上一已核 2845c15cacbc60482f7fadc02995f50cf4620cf0。本次 [X01 检查与修订](../reviews/lesson-X01.md)、[单课](../reviews/evidence/v2/X01.txt)、[全量](../reviews/evidence/v2/ci-X01.txt) 已复跑并一起提交。下步 05 按行定位无效值并保留批次统计。
- 上一已核 c2a700048e1d46a522c284d4ff4f647bcfc7e871。本次 [05 检查与修订](../reviews/lesson-05.md)、[单课](../reviews/evidence/v2/05.txt)、[全量](../reviews/evidence/v2/ci-05.txt) 已复跑并一起提交。下步 06 接入真实文件与 05 汇总函数。
- 上一已核 4dcb49845cc4a64a8a9d9c78bc8243e83f34c53e。本次 [06 检查与修订](../reviews/lesson-06.md)、[单课](../reviews/evidence/v2/06.txt)、[全量](../reviews/evidence/v2/ci-06.txt) 已复跑并一起提交。下步 阶段一联调 05 与 06 的实际作答，复跑双版本与失败测试。
- 上一已核 cdef580f9c7cb97e89d46e8b637a50f63440ca2e。先独立冻结[坐席 24 题和企业文档 20 题](../assessments/v2/README.md)，JSON 解析、题号和问句各自去重、sha256sum --check assessments/v2/SHA256SUMS 通过。作者可见，未运行，禁止作训练样例。阶段一两份程序的联调与双版本 CI 正在收证，未提交。模型端点已在回环地址 18283、18284 启动，正在复跑 workbench 首版实测。
- 上一已核 d4b2c9e45dbfab6e5fadac0bcc9415f9804b9356，留出题尚未运行。[阶段一复核](../reviews/stage-01.md) 双版本 CI 退出 0，05→06 真实文件交接、恒零拒绝与恢复通过。[首版推理复跑](../workbench/model.md) 确认分类 3/5、三字段同对 2/6，明确回电漏提、字符串 null 等问题复现。GitHub Actions 已核 G01 提交 success。随本次提交联调入口与证据。下一课 07，逐步把配置、传输、模型协议与后续两个项目接通。
- 上一已核 471e1a8a984c18786e5e91032808c444998f30be。本次 [07 检查与修订](../reviews/lesson-07.md)、[单课](../reviews/evidence/v2/07.txt)、[全量](../reviews/evidence/v2/ci-07.txt) 已复跑并一起提交。下步 08 通过本机 HTTP 验证真实报文、异常与连接释放。
- 上一已核 0fb7b280eea5b3e4f567927047d6ad9d37686808。本次 [08 检查与修订](../reviews/lesson-08.md)、[单课](../reviews/evidence/v2/08.txt)、[全量](../reviews/evidence/v2/ci-08.txt) 已复跑并一起提交。下步 09 从消息、用量、模型协议到一次受控请求。
- 上一已核 9c0ee52e16d2908cf78cf097d506b591cccb7f0b。本次 [09 检查与修订](../reviews/lesson-09.md)、[单课](../reviews/evidence/v2/09.txt)、[全量](../reviews/evidence/v2/ci-09.txt) 已复跑并一起提交。下步 X02 比较温度、累计阈值、抽样边界与真实模型重复实验。
- 上一已核 d10777fc9758764f3fb545db49c0763928164467。本次 [X02 检查与修订](../reviews/lesson-X02.md)、[单课](../reviews/evidence/v2/X02.txt)、[全量](../reviews/evidence/v2/ci-X02.txt) 已复跑并一起提交。下步 10 处理跨账号历史、角色和上下文预算。
- 上一已核 89684df3a6e903aa4ae49b6b1a423a9b036ba198。本次 [10 检查与修订](../reviews/lesson-10.md)、[单课](../reviews/evidence/v2/10.txt)、[全量](../reviews/evidence/v2/ci-10.txt) 已复跑并一起提交。下步 11 阻断伪 null、重复键、越权字段与错误布尔。
- 上一已核 cbcb874d5b9d5089085368ff6a498894c2e0f3c5。本次 [11 检查与修订](../reviews/lesson-11.md)、[单课](../reviews/evidence/v2/11.txt)、[全量](../reviews/evidence/v2/ci-11.txt) 已复跑并一起提交。下步 12 将严格校验接到受限重试和范围验证。
- 上一已核 a685adddad481fac1452759999c1694da6a75214。本次 [12 检查与修订](../reviews/lesson-12.md)、[单课](../reviews/evidence/v2/12.txt)、[全量](../reviews/evidence/v2/ci-12.txt) 已复跑并一起提交。下步 S01 保留并发事件验证，补局部失败和取消清理。
- 上一已核 e47a58bb1bdb679b79818b79a4b770c3ad4056f1。本次 [S01 检查与修订](../reviews/lesson-S01.md)、[单课](../reviews/evidence/v2/S01.txt)、[全量](../reviews/evidence/v2/ci-S01.txt) 已复跑并一起提交。下步 S02 观察实际峰值、排队取消与超时后的名额归还。
- 上一已核 e36aabb49fbc804fb8ea051ab43e7f7c066880a6。本次 [S02 检查与修订](../reviews/lesson-S02.md)、[单课](../reviews/evidence/v2/S02.txt)、[全量](../reviews/evidence/v2/ci-S02.txt) 已复跑并一起提交。下步 阶段二串接受限 HTTP 本地回放和学生协议，复跑双版本 CI。
- 上一已核 f9860479eba8a80695dd143904f01d80e3bd9ac8。中断后保留工作区，核实[阶段二联调](../reviews/stage-02.md)及双版本 CI 退出 0。8 份代码串接，真实回环 HTTP 配固定模型，S02 每路独建信号量被 test_peak 拒绝。17/60 已作本轮研发复测。当前待提交 projects/desk/model.py 已生成开发样本，发现漏选第二项、编造单号、引文编号夹带原文。下步保存这组原始失败及严格接口，再接 Agent 工具与审批，继续 13–18。
- 上一已核 c04555334445d456fa086160c0c6783f88fdf94b。[坐席模型提议接口](../projects/desk/README.md)与[开发样本原始失败](../reviews/evidence/v2/agent-dev-1.txt)随本次提交。python -m pytest -q projects/desk/tests/test_model.py 两版 [15 项通过](../reviews/evidence/v2/agent-protocol.txt)。下一步 13–18，从模型提议到只读工具和授权，项目落库并对订单号、重复工具与回执语义做强校验，禁用伪造事实。首轮留出题未跑。
- 上一已核 e1298c130bcc7e1c0c8708ef2af3ff8c2c00d957。本次 [13 检查与修订](../reviews/lesson-13.md)、[单课](../reviews/evidence/v2/13.txt)、[全量](../reviews/evidence/v2/ci-13.txt) 已复跑并一起提交。下步 14 核对模型工具协议、唯一编号和参数约束。
- 上一已核 feb7dd3ec3c2f46fb66f2b62ceef75af847616a2。本次 [14 检查与修订](../reviews/lesson-14.md)、[单课](../reviews/evidence/v2/14.txt)、[全量](../reviews/evidence/v2/ci-14.txt) 已复跑并一起提交。下步 15 串接解码器、授权查询和配对回执。
- 上一已核 76897640a033a08c4ec8958bb72e59117a63edba。新增[数据库授权和审批事务](../projects/desk/store.py)，模拟账号和南店同号数据见项目 README。两版 [19 项](../reviews/evidence/v2/agent-store.txt)通过，含并发确认与审计失败回滚。下步 15、16 让学员组合解码、调用与额度。项目待接真实模型和图。
- 上一已核 5563e0d78a8ab8add3c85fbd14e5d47a2e8ea22c。本次 [15 检查与修订](../reviews/lesson-15.md)、[单课](../reviews/evidence/v2/15.txt)、[全量](../reviews/evidence/v2/ci-15.txt) 已复跑并一起提交。下步 16 从空文件实现有预算和重复保护的执行器。
- 上一已核 06d40d4df857338c86402a231159bf7c109df5ee。本次 [16 检查与修订](../reviews/lesson-16.md)、[单课](../reviews/evidence/v2/16.txt)、[全量](../reviews/evidence/v2/ci-16.txt) 已复跑并一起提交。下步 17 为待确认操作绑定身份、期限和业务快照。
- 上一已核 aa75a41ad6ceaa3e3c0b03cc51ba5bc8bf7242e3。本次 [17 检查与修订](../reviews/lesson-17.md)、[单课](../reviews/evidence/v2/17.txt)、[全量](../reviews/evidence/v2/ci-17.txt) 已复跑并一起提交。下步 18 实测两轮模型请求、独立验证工具选择和事实一致。
