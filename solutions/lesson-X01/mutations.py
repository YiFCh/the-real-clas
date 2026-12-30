CHANGES = [('只复制最外层', 'test_alias', 'copy.deepcopy(row["tags"])', 'row["tags"].copy()'),
 ('转交内部备注', 'test_minimum', ' and row["public"]', ''),
 ('跨会话携带正文', 'test_minimum', 'row["session"] == session and ', '')]
