CHANGES = [('每轮清空名单', 'test_mixed', 'for row in rows:', 'for row in rows:\n    codes = []'),
 ('混入零件批次', 'test_empty', 'row["qty"] > 0', 'row["qty"] >= 0'),
 ('只数行数', 'test_mixed', 'total + row["qty"]', 'total + 1')]
