# X04｜同一张工单，用原始 SQL 和 ORM 各读一次

把 tickets 表映射为 Ticket，确认对象形式保留原筛选条件。

**先试写**　写 ids(engine,user)，返回本人按编号排序的工单 id 列表。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

Engine 管理数据库连接。with 控制归还。text 标记手写 SQL，scalar 只取第一行第一列。pass 留空类体，Mapped[str] 描述映射字段类型。

[打开实验](experiment.py)　`python courses/05-backend/lesson-X04/experiment.py`

```text
1
```

## 从业务要求推到程序

类继承声明基类，表名对齐 26。mapped_column 声明主键。Session 是数据库工作会话，begin 正常退出提交，异常回滚。select 先构造查询，scalars 执行并逐项返回单列。lin 得 A7。

[本课实现](../../../workbench/orm.py)　`python -m workbench.orm`

**故障实验**　将 create_engine 加上 echo=True，看实际 SQL，再删掉 where 验证他人也读到了 A7。

**交付边界**　生产日志要避免输出参数。示例只演示查询，不替换 26 的原子写入。

## 独立交付

1. 基础　构造语句是否已查库？
2. 模仿　换成 mei。
3. 独立　写 ids(engine,user)，返回本人按编号排序的工单 id 列表。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　关闭会话后怎样访问结果？

把第 3 题写入 `answers/X04.py`，运行 `python -m reviews.workshop X04 answers/X04.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-X04/README.md) · [技术复核](../../../reviews/lesson-X04.md)

S07 将政策向量交给 PostgreSQL。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-05.md) · [下一课 S07](../lesson-S07/README.md)
