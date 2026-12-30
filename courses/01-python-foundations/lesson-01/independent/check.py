from secrets import randbelow


def test_handover(w):
    start = 30 + randbelow(90)
    spent = 2 + randbelow(18)
    added = 21 + randbelow(30)
    state, lines = w.run(balance=start, spent=spent, added=added)
    assert lines == [str(start), str(start-spent), str(start-spent+added)]
    assert type(state["balance"]) is int and state["balance"] == start-spent+added


def test_empty(w):
    for start, spent, added in [(0, 0, 0), (8, 8, 0), (11, 0, 6), (7, 7, 3)]:
        state, lines = w.run(balance=start, spent=spent, added=added)
        assert lines == [str(start), str(start-spent), str(start-spent+added)]
        assert state["balance"] == start-spent+added
