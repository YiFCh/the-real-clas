# 本地服务实验

只在自己的开发机用合成数据。Docker Desktop 启用 Linux 容器。compose.yaml 定义数据库和缓存。[后续 API](deploy.md) 使用单独的编排文件。服务仅向本机回环地址发布端口。数据库有命名卷，停止容器后保留记录。先运行 `docker compose version`。以下临时变量只适用于此终端。生成工具使用标准库随机数，不在命令中填写真实凭据。

```powershell
$env:DESK_PASSWORD = python -c "import secrets; print(secrets.token_hex(24))"
$env:DESK_SECRET = python -c "import secrets; print(secrets.token_hex(32))"
docker compose up -d --wait database cache
docker compose ps
```

首次创建的数据库卷会记住初始密码。复用卷时从个人安全存储恢复原值，不重复生成。不要上传密钥。端口 15439 是 PostgreSQL，16389 是仅限本机演示的 Redis。连接失败先看健康状态与端口。数据库操作仅用于隔离课程库。结束后 `docker compose down` 保留数据卷。

## S07 与 S09 实际服务验收

在配置变量仍有效的终端依次运行以下命令。只在独立课程库执行。首次创建 vector 扩展需要课程数据库管理员权限。正式服务请把迁移身份与普通业务身份分开。

```powershell
python -m workbench.pg_check
python -m workbench.cache_check
```

[pg_check](pg_check.py) 使用 26 的驱动，先把 S07 的临时表装进当前会话，三种店铺、两个时间和两个方向共十二次与内存结果核对。再注入一次中途故障，两个线程用独立连接同时确认同一张合成草稿。Barrier 等到两条连接都就绪才放行。每轮留下唯一的一对测试工单与审计，向量表随会话结束清除。

[cache_check](cache_check.py) 给本轮分配独立版本。连续两次同人同版只读一次，换人和换版各回源一次。命中后撤销访问也必须拒绝。只写有效期 30 秒的合成值。S10 可在文件库中分别运行 enqueue、worker 和 status，进程之间通过任务编号交接。
