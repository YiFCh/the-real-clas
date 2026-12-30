# 本地服务实验

只在自己的开发机用合成数据。Docker Desktop 启用 Linux 容器。compose.yaml 定义数据库、缓存和后续 API。服务仅向本机回环地址发布端口。数据库有命名卷，停止容器后保留记录。先运行 `docker compose version`。以下临时变量只适用于此终端。生成工具使用标准库随机数，不在命令中填写真实凭据。

```powershell
$env:DESK_PASSWORD = python -c "import secrets; print(secrets.token_hex(24))"
$env:DESK_SECRET = python -c "import secrets; print(secrets.token_hex(32))"
docker compose up -d --wait database cache
docker compose ps
```

首次创建的数据库卷会记住初始密码。复用卷时从个人安全存储恢复原值，不重复生成。不要上传密钥。端口 15439 是 PostgreSQL，16389 是仅限本机演示的 Redis。连接失败先看健康状态与端口。数据库操作仅用于隔离课程库。结束后 `docker compose down` 保留数据卷。
