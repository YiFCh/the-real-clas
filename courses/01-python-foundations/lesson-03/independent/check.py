from secrets import randbelow, token_hex


def batch(code, qty, state="ready"):
    return dict(code=code, qty=qty, state=state)


def check(w, rows, expected, units):
    state, lines = w.run(rows=rows)
    assert state["rows"] == rows
    assert state["codes"] == expected
    assert type(state["total"]) is int and state["total"] == units
    assert lines == [str(expected), str(units)]


def test_mixed(w):
    a, b = token_hex(6), "乙" + token_hex(4)
    n = 10 + randbelow(100)
    rows = [batch(b, 3), batch(a, n), batch(b, 8, "hold"), batch("丙", 0), batch(b, 1)]
    check(w, rows, [b, a, b], n+4)
    check(w, rows[1:], [a, b], n+1)


def test_empty(w):
    for rows in ([], [batch("A", 0)], [batch("B", 100, "hold")]):
        check(w, rows, [], 0)
