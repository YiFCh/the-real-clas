CHANGES = [('订单归属未检查', 'test_hidden', 'if row["owner"] != actor["user"]:', 'if False:'),
 ('公开内部失败原因', 'test_hidden', 'return "不可查询"', 'return result["state"]'),
 ('违规提前读库',
  'test_early',
  'return {"state":"参数"}\n    try:',
  'read("a", code)\n        return {"state":"参数"}\n    try:'),
 ('所有字段都读成状态', 'test_scope', 'row[field]', 'row["status"]')]
