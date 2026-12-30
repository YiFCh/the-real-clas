from workbench.pgsearch import DAY


def test_access(w):
    assert w.first("north",DAY,[0,1])=="N3"
    assert w.first("south",DAY,[1,0])=="S1"
    assert w.first("none",DAY,[1,0]) is None


def test_date(w):
    assert w.first("north","2025-12-31",[1,0])=="N1"
