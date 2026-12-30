CHANGES = [('按订单号配对', 'test_once', 'item["id"]', 'code'),
 ('暴露内部数据', 'test_once', 'public(result)', 'str(result)'),
 ('只做前缀授权', 'test_scope', 'code != allowed', 'not code.startswith(allowed)'),
 ('错误开放字段', 'test_scope', 'field not in ("status","eta")', 'False'),
 ('吞掉程序异常', 'test_fault', 'except TimeoutError:', 'except Exception:')]
