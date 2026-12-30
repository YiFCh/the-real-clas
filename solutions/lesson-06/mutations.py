CHANGES = [('悄悄覆盖旧文件', 'test_preserve', 'open(dst, "x"', 'open(dst, "w"'),
 ('把所有批次换成空列表', 'test_transfer', 'report = audit(rows)', 'report = audit([])'),
 ('忽略顶层结构', 'test_failure', 'if not isinstance(rows, list):', 'if False:')]
