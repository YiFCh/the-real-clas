from workbench.lexical import split,rank,DOCS


def test_offset(w):
    s=DOCS[1]["text"]
    assert w.restore(split(s,8))==s and w.restore([])==""


def test_fee(w):
    assert rank("退货运费", DOCS)[0]==(2,"N3")
