CHANGES = [('漏读探针字节', 'test_limit', 'response.read(limit + 1)', 'response.read(limit)'),
 ('超时忘记关闭', 'test_cleanup', 'conn.close()', 'pass'),
 ('先读取鉴权错误页',
  'test_status',
  'if response.status != 200:',
  'if response.status != 200:\n            response.read(1)')]
