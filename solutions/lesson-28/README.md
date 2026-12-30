# 28｜每次请求都重新核对身份和店铺 · 参考

[题面](../../courses/05-backend/lesson-28/README.md) · [独立实现](work.py) · [回归样例](../../courses/05-backend/lesson-28/check.py)

店铺来自 ACCOUNTS，mei 同店也不能读 A7。捕获 HTTPException。每次查询服务端授权记录以支持撤权。

**故障定位**　给 issue 传负有效期，应得到 401。令牌仍有效却从账户表撤权则返回 403。

**面试与追问**　为什么不信任正文的账号？请求数据可由调用者填写，必须绑定已验证身份。

从仓库根运行 `python -m reviews.workshop 28` 仅检查参考解。
