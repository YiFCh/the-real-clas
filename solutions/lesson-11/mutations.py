CHANGES = [('允许数字充当布尔', 'test_types', 'strict=True', 'strict=False'),
 ('重复字段取最后一个', 'test_protocol', 'object_pairs_hook=unique', 'object_pairs_hook=dict'),
 ('宽松接受伪空值', 'test_types', 'if code is not None and', 'if code not in [None, "null"] and'),
 ('静默忽略越权字段', 'test_types', 'extra="forbid"', 'extra="ignore"')]
