CHANGES = [('每路自建名额', 'test_peak', 'async with shared:', 'async with asyncio.Semaphore(capacity):'),
 ('布尔容量误通过', 'test_config', 'type(capacity) is not int', 'not isinstance(capacity, int)'),
 ('吞掉非超时异常', 'test_release', 'except TimeoutError:', 'except Exception:')]
