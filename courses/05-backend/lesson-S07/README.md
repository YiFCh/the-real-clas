# S07｜把门店隔离放进向量查询

同样的 A7，北店和南店适用不同条款。用 21 的余弦作对照，检验数据库是否把其他店的更近结果带了回来。

**先试写**　写 first(shop,day,v)，返回基线首个可见编号，空结果返回 None。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

Vector 包装数值列表，dimensions 给出维度。数据库列 vector(2) 也只接受两维。

[打开实验](experiment.py)　`python courses/05-backend/lesson-S07/experiment.py`

```text
2
[1.0, 0.0]
```

## 从业务要求推到程序

用退货 [1,0]、运费 [0,1] 隔离变量。install 在课程库建立扩展和会话临时表。register_vector 让驱动知道怎样传向量。先按店和生效期过滤，<=> 算余弦距离，从小到大，相同距离按编号稳定排序。北店应为 N2、N3。真实数据库对照见[服务实验](../../../workbench/services.md)。

[本课实现](../../../workbench/pgsearch.py)　`python -m workbench.pgsearch`

**故障实验**　把 day 改为 2025 年，确认只能取出 N1。去掉 WHERE 会使跨店文档参与竞争。

**交付边界**　这里用可解释的两维向量和精确扫描。生产模型维度、距离算子与索引配置必须一致，不能把两维输入冒充神经嵌入。

## 独立交付

1. 基础　距离为何升序？
2. 模仿　把查询换成 [0,1]。
3. 独立　写 first(shop,day,v)，返回基线首个可见编号，空结果返回 None。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　加入另一份同分文档。

把第 3 题写入 `answers/S07.py`，运行 `python -m reviews.workshop S07 answers/S07.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-S07/README.md) · [技术复核](../../../reviews/lesson-S07.md)

27 将查询交给有输入约束的 HTTP 接口。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 27](../lesson-27/README.md)
