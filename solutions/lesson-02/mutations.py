CHANGES = [('裸字符串放过陌生角色', 'test_denied', 'role == "editor"', '"editor"'),
 ('漏查暂停', 'test_eligible', 'paused == False and ', ''),
 ('零余额也放行', 'test_eligible', 'left > 0', 'left >= 0')]
