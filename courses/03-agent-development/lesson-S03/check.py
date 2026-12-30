from copy import deepcopy
from workbench.loop import start, manual
from workbench.protocol import proposal
from unittest.mock import patch


def test_parity(w):
    a = proposal("query_order","A7","x")
    for seq,n in [([a],2),([],1),([{}],1),([a,a],2),([a],0),
                  ([proposal("cancel","A7","y")],2),([proposal("query_eta","B2","z")],1)]:
        s=start("查","lin","north","A7",n)
        before=deepcopy(s)
        assert w.run(s,seq)==manual(deepcopy(s),seq)
        assert s==before


def test_no_call(w):
    with patch("workbench.loop.execute") as spy:
        w.run(start("查","lin","north","A7",0),[proposal("query_order","A7","x")])
        spy.assert_not_called()
