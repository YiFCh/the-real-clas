CHANGES = [('布尔也当额度', 'test_stop', 'type(limit) is not int', 'not isinstance(limit, int)'),
 ('坏建议不扣费', 'test_stop', 'reason = "需澄清"', 'left += 1\n            reason = "需澄清"'),
 ('只比编号', 'test_repeat', 'key in used or action in actions', 'key in used'),
 ('只比业务动作', 'test_repeat', 'key in used or action in actions', 'action in actions'),
 ('总是空历史', 'test_order', 'used.copy()', 'set()'),
 ('丢弃失败回执',
  'test_failed_receipt',
  'reason = result["state"]',
  'receipts.pop()\n            reason = result["state"]')]
