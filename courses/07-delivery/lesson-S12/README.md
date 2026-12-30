# S12｜让业务回归阻止错误版本发布

故意撤掉邮费改写。程序依旧能启动，怎样让交付流程发现三个业务结果退步？

**先试写**　写 publish(tests, business)，两个进程退出码均为 0 才能返回 True。 已能独写就用下方反例复测，否则先做最小实验。[环境与作答说明](../../../workbench/README.md)适用于本课。全部命令在仓库根执行。

## 先单独验证机制

进程退出码 0 表示正常完成。raise SystemExit 传非零数或错误文本会使当前命令失败。流水线按上一步退出码决定能否执行构建。

[打开实验](experiment.py)　`python courses/07-delivery/lesson-S12/experiment.py`

```text
3
```

## 从业务要求推到程序

先让 35 检查真实字段。release 对照题数、分组底线与唯一已知错误。--inject 只在 with 内把改写临时换成原样返回。执行 `python -m workbench.release --inject` 应停止；再运行正常版本。[本地流水线](../../../ci/check.py)用 check=True 在任一子进程失败时中止。

[本课实现](../../../workbench/release.py)　`python -m workbench.release`

**故障实验**　将错误版排在 Docker 构建之前，检查没有执行构建。撤掉注入再运行。回退按 [34 实操](../../../workbench/deploy.md) 切换上次验证的镜像。

**交付边界**　日常集成不填任何模型凭据。门槛仅针对教学候选版。旗舰验收另需真实试学、技术记录和正式复核。

## 独立交付

1. 基础　写出两个退出码
2. 模仿　手工复跑正常版
3. 独立　写 publish(tests, business)，两个进程退出码均为 0 才能返回 True。
4. 排错　重现上面的故障，保留输入、第一处分歧和修复后证据。
5. 拓展　去掉已知例外并观察失败

把第 3 题写入 `answers/S12.py`，运行 `python -m reviews.workshop S12 answers/S12.py`。过关需通过测试、解释失败路径、换一组输入独立复测。

[分题参考与面试追问](../../../solutions/lesson-S12/README.md) · [技术复核](../../../reviews/lesson-S12.md)

36 现场修改角色权限并给面试官展示证据。

[本阶段目录](../README.md) · [验收证据](../../../reviews/stage-07.md) · [下一课 36](../lesson-36/README.md)

## 打开持续集成记录

[GitHub Actions 配置](../../../.github/workflows/course.yml)里的矩阵表示用两个 Python 版本各跑一次。先在仓库根运行 `python ci/check.py`，再用 `python ci/check.py --inject --build` 模拟回归。第二条必须以非零状态结束。若失败位置早于“出现业务回归”，先修复环境或更早的测试，不能当成注入成功。

打开[运行列表](https://github.com/YiFCh/the-real-clas/actions/workflows/course.yml)，先核对提交编号，再看 verify 两个版本。candidate 依赖两者成功。合入 main 后它会构建临时镜像，在同一卷上创建草稿、重建容器、确认两次。预期第一次写入，第二次无新增。此流程不发布镜像、不改线上服务，也不需要云模型密钥。回退仍需演练 [34 的旧版切换](../../../workbench/deploy.md)。
