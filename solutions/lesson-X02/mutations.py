CHANGES = [('恰好到阈值却多保留一项', 'test_threshold', 'mass >= p * total', 'mass > p * total'),
 ('抽样边界落入前一项', 'test_threshold', 'point < edge', 'point <= edge'),
 ('截断后仍除以原总数', 'test_shape', 'value / mass', 'value / total')]
