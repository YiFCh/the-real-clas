from workbench.rag import evaluate


def test_attr(w):
    assert evaluate("退货几天","N2")==["N3","N2",None]
    assert evaluate("保修多久",None)==[None,None,None]


def test_denominator(w):
    assert w.correct([[None,None],["N2",None],["N3","N3"]])==2
    assert w.correct([])==0
