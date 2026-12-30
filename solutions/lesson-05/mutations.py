CHANGES = [('漏查全角', 'test_strict', 'not text.isascii() or ', ''),
 ('误拒上限', 'test_strict', 'int(text) > 1440', 'int(text) >= 1440'),
 ('静默跳过未知状态', 'test_recover', 'elif state != "cancelled":', 'elif False:'),
 ('错误行从零起算', 'test_recover', 'line = 0', 'line = -1')]
