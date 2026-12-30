CHANGES = [('让 True 触发请求', 'test_limits', 'type(limit) is not int', 'not isinstance(limit, int)'),
 ('多试一次', 'test_transient', 'limit + 1', 'limit + 2'),
 ('擅自重试限流', 'test_stop', '[503, "timeout"]', '[503, 429, "timeout"]'),
 ('越权返回草稿', 'test_scope', '{"state":"范围不符"}', '{"state":"范围不符","draft":draft}')]
