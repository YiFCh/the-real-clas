# 本机交接实验

[34 讲义](../courses/07-delivery/lesson-34/README.md) · [Compose 文件](../compose.desk.yaml) · [实测脚本](smoke.py)

从根目录按[环境说明](README.md)安装，使用 Docker Desktop 的 Linux 容器模式和 Compose v2。先构建，首次会下载依赖。Linux amd64 离线依赖替代做法是在同平台 Python 3.12 上执行 `python -m pip download --only-binary=:all: -r requirements.txt -d wheelhouse`，放在根目录供构建时只读挂载。基础镜像仍需本地可用。不要放入别的平台包。

```powershell
docker build -t course-desk:v4 .
New-Item -Type Directory -Force .runtime | Out-Null
$env:DESK_SECRET = python -c "import secrets;print(secrets.token_hex(32))"
docker compose -p labdesk -f compose.desk.yaml up -d --wait
python -m workbench.smoke start
docker compose -p labdesk -f compose.desk.yaml up -d --force-recreate --wait
python -m workbench.smoke confirm
python -m workbench.smoke again
```

start 在 .runtime 保存本次合成草稿编号。仅对实验服务执行，confirm 明确批准建一张测试工单，again 预期不重复。请在五分钟内完成，过期就重新 start。每步还验证 A7 和 N2。主机端口占用可先用 `docker compose -p labdesk -f compose.desk.yaml ps` 查看状态。排错查服务退出码和日志，勿上传环境变量、令牌或原始请求。

**回退演练**　在 S12 完成后保留上次已验证的 v4 镜像，本次新源码另建 v5。两版都使用同一套建表函数，快照格式一致。始终在同一项目下操作。先在 v4 执行 start，再进行以下步骤。

```powershell
docker build -t course-desk:v5 .
$env:DESK_IMAGE = "course-desk:v5"
docker compose -p labdesk -f compose.desk.yaml up -d --wait
python -m workbench.smoke confirm
$env:DESK_IMAGE = "course-desk:v4"
docker compose -p labdesk -f compose.desk.yaml up -d --wait
python -m workbench.smoke again
docker compose -p labdesk -f compose.desk.yaml down
Remove-Item Env:DESK_SECRET,Env:DESK_IMAGE
```

在同一份源码上建立两个标签只能验证操作流程。真正回退可分别用课程仓库的 V4 交付提交和 V5 版本构建，可用 `git archive 03428b3` 与 `git archive 459d4f6` 分别导出两份源代码并独立构建。请在 start 前构建好两个版本，跳过上方流程中重复的构建步骤。down 默认保留数据卷。重开终端要重新配置密钥并签发新令牌。禁止在有业务数据的环境中练习。表结构有破坏性变化时，回退前要单独测试恢复方案。
