from secrets import randbelow, token_hex


def check(w, role, count, paused, allowed):
    s, lines = w.run(role=role, pages="0" + str(count), paused=paused)
    assert s["allowed"] is allowed
    expected = count - 1 if allowed else count
    assert type(s["left"]) is int and s["left"] == expected
    assert lines == [str(allowed), str(expected)]


def test_eligible(w):
    for role in ("owner", "editor"):
        for number in (1, 11 + randbelow(300)):
            check(w, role, number, False, True)
            check(w, role, number, True, False)
        check(w, role, 0, False, False)


def test_denied(w):
    for role in ("", "visitor", "Owner", "owner ", token_hex(5)):
        check(w, role, 3, False, False)
        check(w, role, 0, True, False)
