def trust(expected,raw):
    if raw=={"intent":expected}:
        return expected
    return "澄清"
