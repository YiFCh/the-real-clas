def test_dates(w):
    assert w.ids("north","2025-12-31")==["N1"]
    assert w.ids("north","2026-01-01")==["N2","N3"]


def test_access(w):
    assert w.ids("south","2026-02-01")==["S1"]
    assert w.ids("other","2026-02-01")==[]
