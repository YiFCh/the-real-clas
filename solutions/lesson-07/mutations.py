CHANGES = [('离线提前取凭据', 'test_offline', 'mode = env.get', 'env.get("KEY")\n    mode = env.get'),
 ('错误放行零秒', 'test_reject', 'timeout < 1', 'timeout < 0'),
 ('写死等待时限', 'test_construct', 'key.strip(), timeout', 'key.strip(), 5')]
