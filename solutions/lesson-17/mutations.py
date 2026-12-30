CHANGES = [('浅复制', 'test_copy', 'deepcopy(draft)', 'draft.copy()'),
 ('整数冒充批准', 'test_deny', 'yes is not True', 'not yes'),
 ('过期多一秒', 'test_deny', 'now >= saved', 'now > saved'),
 ('嵌套类型放宽', 'test_deny', 'or type(submitted["target"]["version"]) is not int', ''),
 ('版本只检查非空', 'test_refresh', 'type(version) is int and version == target["version"]', 'version is not None'),
 ('身份不再匹配', 'test_deny', 'saved["user"] != actor', 'False')]
