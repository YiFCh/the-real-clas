from workbench.extract import fixtures, pdf, word


def test_pages(w):
    rows=pdf(fixtures()[0])
    assert rows[1]==[2,"待识别"]
    assert w.usable(rows+[[3," "]])==[[1,"N2: 7 days"]]


def test_columns(w):
    rows=word(fixtures()[1])
    assert rows[0][0]=="退货" and rows[1][1]==["","7天"]
