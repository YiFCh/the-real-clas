def expected_reads(status):
    if status==422:
        return 0
    if status in [200,404]:
        return 1
    raise ValueError("未约定")
