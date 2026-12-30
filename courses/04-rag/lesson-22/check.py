from workbench.index import DOCS, DAY, search, snapshot


def test_version(w):
    assert w.candidates("north",DAY,"N1")==[]
    assert w.candidates("south",DAY,"退货")==["S1"]


def test_conflict(w):
    rows=DOCS+[dict(DOCS[1],id="N4")]
    assert search(snapshot(rows),"north",DAY,"N2")==[]
