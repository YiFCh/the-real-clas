CHANGES = [('丢失实际模型版本', 'test_request', '"model": actual', '"model": model'),
 ('缺用量补零', 'test_request', 'tokens = None', 'tokens = 0'),
 ('把布尔值计入成本', 'test_broken', 'type(tokens) is not int', 'not isinstance(tokens, int)'),
 ('接受截断', 'test_broken', ' or first.get("finish_reason") != "stop"', '')]
