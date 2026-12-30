CHANGES = [('伪并发实为顺序等待',
  'test_overlap',
  'await asyncio.gather(safe_read(stock, code), safe_read(parcel, code))',
  '[await safe_read(stock, code), await safe_read(parcel, code)]'),
 ('把数字当作授权', 'test_access', 'allowed is not True', 'not allowed'),
 ('错配不同来源的回执', 'test_overlap', '"stock": results[0]', '"stock": results[1]'),
 ('吞掉业务异常', 'test_failure', 'except TimeoutError:', 'except Exception:')]
