# 客服工作台实战环境

所有命令从**仓库根**执行，避免把同名模块导入到错误的课。使用 Windows 11、PowerShell 和单独的 Python 3.14 或 3.12 环境。把实验、项目代码和教师检查器分开读。项目只处理合成订单，不取消订单、不退款。

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe -m pip check
.venv\Scripts\python.exe -m reviews.workshop 13
```

后面的 python 都指这个解释器。IDEA 可以选 .venv 下的解释器。Linux 将路径改为 `.venv/bin/python`。依赖安装需要软件源，固定版本见[清单](../requirements.txt)。若只改一行看不出变化，确认执行路径和已保存的文件。默认不需要模型凭据。

**怎样跳过已会的知识**　每课先看独立题，能写就只交付变式和失败证据。遇到不认识的机制先运行 experiment.py，预测后修改一个值，再看项目函数。到根目录新建受忽略的 answers，把 13 的独立作答放在 answers/13.py。只执行自己核实过的代码。

```powershell
python -m reviews.workshop 13 answers/13.py
```

不传答案路径检查参考解。全部新单元可运行 `python -m reviews.workshop`，完整仓库回归用 `python reviews/verify.py`。不要带 -O，否则断言会被移除。检查器为教师工具。每课留下预测、实测、第一次不同的值和新输入复测。不以看过代码或完成自动化测试推断独立能力。

## 真实与回放

|目的|命令与准备|
|---|---|
|手写循环和框架对照|`python -m workbench.replay`、`python -m workbench.tool_graph`，默认固定回放。第二题故意展示工具选错。|
|本地官方 SDK 调用|按[模型说明](model.md)启动本机模型，再给上面两条命令分别追加 `--local`。`python -m workbench.live_graph` 与 `python -m workbench.live_graph --guided` 比较意图。|
|真实向量与生成|按[第四阶段记录](../reviews/stage-04.md)启动两个模型。|
|数据库和缓存|按[独立服务验收](services.md)操作。|
|最后的项目交接|[部署与回退](deploy.md)和[复核记录](../reviews/stage-07.md)。|

日常全量验收用 `python ci/check.py`。新增单元按讲义运行最小实验、项目模块、独立题和故障输入。需要对照文件时从课程中的链接跳转。`python -m reviews.workshop` 只覆盖采用该格式的 43 个新单元。
