CHANGES = [('只比工单', 'test_scope', 'row["user"] != user or ', ''),
 ('接受历史伪造的角色', 'test_scope', 'if row["role"] != "user":', 'if False:'),
 ('跳过超长消息接入过期上下文', 'test_suffix', '            break', '            continue'),
 ('恰好装下却丢弃', 'test_suffix', 'len(text) > budget', 'len(text) >= budget')]
